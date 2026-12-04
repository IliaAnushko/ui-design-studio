#!/usr/bin/env python3
"""Offline installer for pre-skinned Motion Primitives templates in ui-design-studio."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = SKILL_DIR / "templates"

COMPONENTS = {
    "animated-background": {"file": "animated-background.tsx", "hooks": [], "deps": ["motion", "clsx", "tailwind-merge"]},
    "transition-panel": {"file": "transition-panel.tsx", "hooks": [], "deps": ["motion", "clsx", "tailwind-merge"]},
    "sliding-number": {"file": "sliding-number.tsx", "hooks": [], "deps": ["motion", "clsx", "tailwind-merge", "react-use-measure"]},
    "text-morph": {"file": "text-morph.tsx", "hooks": [], "deps": ["motion", "clsx", "tailwind-merge"]},
    "morphing-popover": {"file": "morphing-popover.tsx", "hooks": ["useClickOutside.tsx"], "deps": ["motion", "clsx", "tailwind-merge"]},
    "morphing-dialog": {"file": "morphing-dialog.tsx", "hooks": ["useClickOutside.tsx"], "deps": ["motion", "clsx", "tailwind-merge"]},
    "disclosure": {"file": "disclosure.tsx", "hooks": [], "deps": ["motion", "clsx", "tailwind-merge"]},
    "toolbar-expandable": {"file": "toolbar-expandable.tsx", "hooks": ["useClickOutside.tsx"], "deps": ["motion", "clsx", "tailwind-merge", "react-use-measure"]},
    "tilt": {"file": "tilt.tsx", "hooks": [], "deps": ["motion"]},
    "sound-toggle": {"file": "sound-toggle.tsx", "hooks": ["useSoundEffect.ts"], "deps": ["clsx", "tailwind-merge"]},
}

UTILS_TS = """import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}
"""


def copy_if_needed(src: Path, dst: Path, force: bool, alias: str | None = None) -> str:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() and not force:
        return f"skipped (exists): {dst}"
    if alias and src.suffix in {".ts", ".tsx"}:
        prefix = alias if alias.endswith("/") else f"{alias}/"
        content = src.read_text(encoding="utf-8")
        content = content.replace("from '../../lib/", f"from '{prefix}lib/")
        content = content.replace("from '../../hooks/", f"from '{prefix}hooks/")
        dst.write_text(content, encoding="utf-8")
    else:
        shutil.copy2(src, dst)
    return f"copied: {dst}"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install token-calibrated Motion Primitives templates into a React project."
    )
    parser.add_argument("names", nargs="*", help="Template names (e.g. animated-background transition-panel)")
    parser.add_argument("--project", "-p", type=Path, help="Target React project root directory")
    parser.add_argument("--all", action="store_true", help="Install all available templates")
    parser.add_argument("--list", action="store_true", help="List available local templates")
    parser.add_argument("--force", action="store_true", help="Overwrite existing destination files")
    parser.add_argument(
        "--alias",
        help="Optional import alias prefix (e.g. '@/' or '~/') to rewrite relative '../../' imports",
    )
    args = parser.parse_args()

    if args.list:
        for name, meta in COMPONENTS.items():
            print(f"{name:20} -> templates/{meta['file']} (deps: {', '.join(meta['deps'])})")
        return 0

    if not args.project:
        parser.error("--project / -p is required unless --list is specified")

    selected = list(COMPONENTS.keys()) if args.all else args.names
    if not selected:
        parser.error("Specify one or more template names or pass --all")

    unknown = [name for name in selected if name not in COMPONENTS]
    if unknown:
        print(f"Unknown template(s): {', '.join(unknown)}", file=sys.stderr)
        print(f"Available: {', '.join(COMPONENTS.keys())}", file=sys.stderr)
        return 1

    project_root = args.project.resolve()
    components_dst = project_root / "src" / "components" / "motion-primitives"
    hooks_dst = project_root / "src" / "hooks"
    utils_file = project_root / "src" / "lib" / "utils.ts"

    needed_hooks: set[str] = set()
    needed_deps: set[str] = set()

    for name in selected:
        meta = COMPONENTS[name]
        src_file = TEMPLATES_DIR / meta["file"]
        print(copy_if_needed(src_file, components_dst / meta["file"], args.force, args.alias))
        needed_hooks.update(meta["hooks"])
        needed_deps.update(meta["deps"])

    for hook_name in sorted(needed_hooks):
        src_hook = TEMPLATES_DIR / "hooks" / hook_name
        print(copy_if_needed(src_hook, hooks_dst / hook_name, args.force))

    if not utils_file.exists():
        utils_file.parent.mkdir(parents=True, exist_ok=True)
        utils_file.write_text(UTILS_TS, encoding="utf-8")
        print(f"created: {utils_file}")

    print(f"npm install {' '.join(sorted(needed_deps))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
