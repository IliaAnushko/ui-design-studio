#!/usr/bin/env python3
"""Offline catalog searcher & detail extractor for DesignBookmark Motion."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = SKILL_DIR / "data" / "designbookmark-motion.json"
USER_AGENT = "ui-design-studio/1.4.0 (+https://github.com/TylerKks11/ui-design-studio)"


def load_catalog() -> dict:
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Catalog index missing: {DATA_FILE}")
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def cmd_list(args: argparse.Namespace) -> int:
    data = load_catalog()
    items = data.get("items", [])
    if args.category:
        cat_low = args.category.lower()
        items = [x for x in items if x["category"].lower() == cat_low]
    if args.free_only:
        items = [x for x in items if x["tier"] == "free"]

    for item in items:
        badge = "FREE" if item["tier"] == "free" else "PRO "
        kind = "page" if item["has_detail_page"] else "anchor"
        print(f"[{badge}] {item['name']:22} ({item['category']:10}, {kind:6}) -> {item['slug']} | {item['url']}")
    print(f"\nTotal shown: {len(items)}")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    data = load_catalog()
    terms = [t.lower() for t in re.split(r"\s+", args.query.strip()) if t]
    items = data.get("items", [])

    scored = []
    for item in items:
        if args.free_only and item["tier"] != "free":
            continue
        if args.category and item["category"].lower() != args.category.lower():
            continue

        hay = f"{item['name']} {item['slug']} {item['category']}".lower()
        score = sum(3 if t == item["slug"] else 2 if t in item["name"].lower() else 1 for t in terms if t in hay)
        if not terms or score > 0:
            # Prefer FREE + dedicated detail page cleanly when scores tie
            bonus = (2 if item["tier"] == "free" else 0) + (1 if item["has_detail_page"] else 0)
            scored.append((score, bonus, item))

    scored.sort(key=lambda pair: (-pair[0], -pair[1], pair[2]["position"]))
    results = [pair[2] for pair in scored[: args.limit]]

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0

    if not results:
        print("Ничего не найдено по запросу. Попробуй --list или английские ключевые слова (button, slider, card, menu, ai, text).")
        return 0

    for item in results:
        badge = "FREE" if item["tier"] == "free" else "PRO "
        note = "detail code page" if item["has_detail_page"] else "preview anchor on /motion"
        print(f"[{badge}] {item['name']} ({item['category']}, {note})")
        print(f"       slug: {item['slug']} | {item['url']}")
    return 0


def decode_rsc_string(raw: str) -> str:
    try:
        return json.loads(f'"{raw}"')
    except Exception:
        return raw.encode("utf-8", "ignore").decode("unicode_escape", "ignore")


def cmd_fetch(args: argparse.Namespace) -> int:
    data = load_catalog()
    target_slug = args.slug.strip().lower()
    matched = next((x for x in data["items"] if x["slug"].lower() == target_slug), None)

    if matched and not matched["has_detail_page"]:
        print(
            f"Виджет '{matched['name']}' не имеет отдельной страницы /motion/<slug> ({matched['url']}).\n"
            f"Доступен только live-пример на общей витрине {matched['url']}. Используй концепт как референс для React + Motion + tokens.css."
        )
        return 0

    if matched and matched["tier"] == "pro":
        print(
            f"Виджет '{matched['name']}' ({matched['url']}) помечен как PRO.\n"
            "Открытый код недоступен (обход платной стены запрещён). Можно ориентироваться только на концепт и описание с витрины."
        )
        return 0

    url = matched["url"] if matched else f"https://designbookmark.com/motion/{target_slug}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            page_html = resp.read().decode("utf-8", errors="ignore")
    except urllib.error.HTTPError as exc:
        print(f"HTTP error fetching {url}: {exc.code}", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"Network error fetching {url}: {exc.reason}", file=sys.stderr)
        return 1

    if "Unlock with Pro" in page_html and "Copy code" not in page_html:
        print(f"{url} помечен как PRO — исходник не выгружается.")
        return 0

    meta_desc = ""
    m_desc = re.search(r'<meta property="og:description" content="([^"]+)"', page_html)
    if m_desc:
        meta_desc = html.unescape(m_desc.group(1))

    # Extract code blocks rendered in Next.js RSC or <pre><code> blocks
    code_blocks = re.findall(r"<pre[^>]*><code[^>]*>(.*?)</code></pre>", page_html, re.S)
    decoded_blocks = [html.unescape(re.sub(r"<[^>]+>", "", blk)).strip() for blk in code_blocks]

    chunks = re.findall(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)</script>', page_html, re.S)
    js_spring_chunks = [
        decode_rsc_string(c)
        for c in chunks
        if "Motion." in c or "addEventListener" in c or "requestAnimationFrame" in c
    ]

    how_match = re.search(r"How the animation works\s*</h[^>]+>\s*<p[^>]*>(.*?)</p>", page_html, re.S)
    how_text = html.unescape(re.sub(r"<[^>]+>", "", how_match.group(1))).strip() if how_match else ""

    print(f"# {matched['name'] if matched else target_slug}")
    print(f"URL: {url}")
    if meta_desc:
        print(f"Summary: {meta_desc}")
    if how_text:
        print(f"How it works: {how_text}")

    labels = ["HTML", "CSS", "JS / Motion Snippet"]
    for idx, blk in enumerate(decoded_blocks[:3]):
        title = labels[idx] if idx < len(labels) else f"Snippet #{idx + 1}"
        print(f"\n## {title}\n```\n{blk}\n```")

    for j_idx, js_txt in enumerate(js_spring_chunks[:2]):
        if js_txt not in "\n".join(decoded_blocks):
            print(f"\n## Extracted JS Spring Logic #{j_idx + 1}\n```js\n{js_txt.strip()}\n```")

    print("\n> Porting rule: Перенеси механику в React + Motion + Tailwind или чистый CSS, перекрасив цвета в tokens.css и соблюдая AGENTS.md (без scale(0), без AI Tells).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Search & fetch DesignBookmark Motion UI widgets.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List bundled catalog entries")
    p_list.add_argument("--category", help="Filter by category (Buttons, Inputs, Navigation, Cards, AI, Text)")
    p_list.add_argument("--free-only", action="store_true", help="Show only FREE widgets")
    p_list.set_defaults(func=cmd_list)

    p_search = sub.add_parser("search", help="Search local catalog offline")
    p_search.add_argument("query", help="Keywords (e.g. 'copy button', 'slider', 'ai thinking')")
    p_search.add_argument("--category", help="Optional category filter")
    p_search.add_argument("--free-only", action="store_true", help="Restrict to FREE widgets")
    p_search.add_argument("--limit", type=int, default=8, help="Max results (default 8)")
    p_search.add_argument("--json", action="store_true", help="Output JSON")
    p_search.set_defaults(func=cmd_search)

    p_fetch = sub.add_parser("fetch", help="Fetch free widget implementation from designbookmark.com/motion/<slug>")
    p_fetch.add_argument("slug", help="Widget slug (e.g. copy-button, hold-button, odometer)")
    p_fetch.set_defaults(func=cmd_fetch)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
