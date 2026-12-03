#!/usr/bin/env python3
"""Openverse Audio API helper for finding & downloading short UI SFX locally."""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API_BASE = "https://api.openverse.org/v1/audio/"
USER_AGENT = "ui-design-studio/1.4.0 (+https://github.com/TylerKks11/ui-design-studio)"


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        print(f"Openverse HTTP error {exc.code}: {exc.reason}", file=sys.stderr)
        raise SystemExit(1)
    except urllib.error.URLError as exc:
        print(f"Network error contacting Openverse API: {exc.reason}", file=sys.stderr)
        raise SystemExit(1)


def cmd_search(args: argparse.Namespace) -> int:
    params = {
        "q": args.query,
        "license": args.license,
        "length": "shortest",
        "page_size": str(max(args.limit * 3, 15)),
    }
    if args.filetype:
        params["extension"] = args.filetype
    url = f"{API_BASE}?{urllib.parse.urlencode(params)}"
    payload = fetch_json(url)
    raw_results = payload.get("results", [])

    filtered = []
    for item in raw_results:
        dur = item.get("duration")
        if dur is not None and dur > args.max_ms:
            continue
        if args.filetype and item.get("filetype") != args.filetype:
            continue
        filtered.append(
            {
                "id": item.get("id"),
                "title": item.get("title"),
                "duration_ms": dur,
                "filetype": item.get("filetype"),
                "license": item.get("license"),
                "creator": item.get("creator"),
                "attribution": item.get("attribution"),
                "url": item.get("url"),
                "source": item.get("source"),
            }
        )
        if len(filtered) >= args.limit:
            break

    if args.json:
        print(json.dumps(filtered, ensure_ascii=False, indent=2))
        return 0

    if not filtered:
        print(f"Звуки короче {args.max_ms} мс по запросу '{args.query}' не найдены. Попробуй увеличить --max-ms или сменить запрос.")
        return 0

    for i, item in enumerate(filtered, 1):
        dur_str = f"{item['duration_ms']}ms" if item["duration_ms"] is not None else "?ms"
        print(f"{i}. [{item['license']}] {item['title']} ({dur_str}, {item['filetype']}, {item['source']})")
        print(f"   id:  {item['id']}")
        print(f"   url: {item['url']}")
        print(f"   attribution: {item['attribution']}")
    return 0


def cmd_download(args: argparse.Namespace) -> int:
    target = args.source.strip()
    meta: dict | None = None

    if target.startswith("http://") or target.startswith("https://"):
        audio_url = target
    else:
        meta = fetch_json(f"{API_BASE}{urllib.parse.quote(target)}/")
        audio_url = meta.get("url") or ""
        if not audio_url:
            print(f"Track {target} has no downloadable URL.", file=sys.stderr)
            return 1

    out_path = Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    req = urllib.request.Request(audio_url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = resp.read()
    except urllib.error.URLError as exc:
        print(f"Failed downloading audio {audio_url}: {exc.reason}", file=sys.stderr)
        return 1

    out_path.write_bytes(data)
    print(f"Saved audio ({len(data)} bytes): {out_path}")

    if meta:
        lic = str(meta.get("license", "")).lower()
        attr = meta.get("attribution") or f"{meta.get('title')} by {meta.get('creator')} ({lic})"
        print(f"License: {lic} | Attribution: {attr}")
        if args.credits and lic not in ("cc0", "pdm"):
            credits_path = Path(args.credits).resolve()
            credits_path.parent.mkdir(parents=True, exist_ok=True)
            header = "# Audio Credits\n\n" if not credits_path.exists() else ""
            with credits_path.open("a", encoding="utf-8") as fh:
                fh.write(f"{header}- `{out_path.name}`: {attr}\n")
            print(f"Appended CC attribution to: {credits_path}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Search & download open-licensed UI SFX via Openverse API.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_search = sub.add_parser("search", help="Search Openverse audio tracks")
    p_search.add_argument("query", help="Search phrase (e.g. 'ui click', 'pop', 'toggle switch')")
    p_search.add_argument("--max-ms", type=int, default=3500, help="Max duration in ms (default 3500)")
    p_search.add_argument("--license", default="cc0,pdm,by", help="Comma-separated Openverse licenses")
    p_search.add_argument("--filetype", default="mp3", help="Preferred audio extension (mp3/wav/ogg, empty for any)")
    p_search.add_argument("--limit", type=int, default=6, help="Max results (default 6)")
    p_search.add_argument("--json", action="store_true", help="Output JSON")
    p_search.set_defaults(func=cmd_search)

    p_dl = sub.add_parser("download", help="Download a track by Openverse ID or direct audio URL")
    p_dl.add_argument("source", help="Openverse track UUID or direct MP3/WAV URL")
    p_dl.add_argument("--out", "-o", required=True, help="Output file path (e.g. public/audio/click.mp3)")
    p_dl.add_argument("--credits", help="Optional Markdown file path to append CC-BY attribution")
    p_dl.set_defaults(func=cmd_download)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
