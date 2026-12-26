"""Command-line interface for the Shorts SEO Studio metadata linter.

Exit codes:
    0  every file is READY
    1  at least one file is NEEDS FIX
    2  usage, path, or JSON error

Safety guards: reads only the paths given, skips hidden folders and files over 256 KiB, never
follows a symlink out of the given directory, and writes only when --out is provided.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import List, Tuple

from .limits import MAX_BATCH_FILES, MAX_INPUT_BYTES
from .linter import MetaError, lint_meta
from .models import LintResult
from .report import render_markdown, render_text, to_json_payload


def _iter_json_files(root: Path) -> Tuple[List[Path], List[str]]:
    """List .json files under root (sorted), returning (files, skipped notes)."""
    files: List[Path] = []
    skipped: List[str] = []
    root_resolved = root.resolve()
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames[:] = sorted(d for d in dirnames if not d.startswith("."))
        for name in sorted(filenames):
            if name.startswith(".") or not name.lower().endswith(".json"):
                continue
            path = Path(dirpath) / name
            # Never follow a symlink that leaves the chosen directory.
            if path.is_symlink():
                target = path.resolve()
                if root_resolved not in target.parents and target != root_resolved:
                    skipped.append(f"{path}: symlink outside folder")
                    continue
            try:
                size = path.stat().st_size
            except OSError as exc:
                skipped.append(f"{path}: unreadable ({exc.__class__.__name__})")
                continue
            if size > MAX_INPUT_BYTES:
                skipped.append(f"{path}: over 256 KiB")
                continue
            files.append(path)
            if len(files) >= MAX_BATCH_FILES:
                skipped.append(f"stopped at {MAX_BATCH_FILES} files")
                return files, skipped
    return files, skipped


def _lint_file(path: Path, strict: bool) -> LintResult:
    if path.stat().st_size > MAX_INPUT_BYTES:
        raise MetaError("file is larger than 256 KiB")
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise MetaError(f"invalid JSON: {exc.msg} (line {exc.lineno})") from exc
    if isinstance(raw, list):
        raise MetaError("metadata file must be a JSON object, not a list")
    return lint_meta(raw, slug=path.stem, path=str(path), strict=strict)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="shorts_seo_lint.py",
        description="Lint short-form metadata JSON (Shorts / Reels / TikTok) with the "
                    "Shorts SEO Studio rule set.",
    )
    p.add_argument("paths", nargs="+", help="JSON metadata file(s) or a folder of them")
    p.add_argument("--format", choices=("text", "json", "markdown"), default="text",
                   help="output format (default: text)")
    p.add_argument("--strict", action="store_true",
                   help="also block READY on Medium findings and require a score of 90+")
    p.add_argument("--out", help="write the report to this file instead of stdout")
    return p


def main(argv: List[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    strict = bool(args.strict)

    targets: List[Path] = []
    skipped: List[str] = []
    for raw in args.paths:
        path = Path(raw)
        if not path.exists():
            print(f"error: path not found: {raw}", file=sys.stderr)
            return 2
        if path.is_dir():
            found, notes = _iter_json_files(path)
            targets.extend(found)
            skipped.extend(notes)
        elif path.suffix.lower() == ".json":
            targets.append(path)
        else:
            print(f"error: not a .json file or folder: {raw}", file=sys.stderr)
            return 2

    if not targets:
        print("error: no JSON metadata files found", file=sys.stderr)
        return 2

    results: List[LintResult] = []
    had_error = False
    for path in targets:
        try:
            results.append(_lint_file(path, strict))
        except MetaError as exc:
            print(f"error: {path}: {exc}", file=sys.stderr)
            had_error = True
        except OSError as exc:
            print(f"error: {path}: {exc.__class__.__name__}", file=sys.stderr)
            had_error = True

    if not results:
        return 2

    if args.format == "json":
        payload = to_json_payload(results)
        if skipped:
            payload["skipped"] = skipped
        output = json.dumps(payload, ensure_ascii=False, indent=2)
    else:
        if args.format == "markdown":
            output = render_markdown(results)
        else:
            output = "\n\n".join(render_text(r) for r in results)
        if skipped:
            output += "\n\nskipped:\n" + "\n".join(f"- {s}" for s in skipped)
    if args.out:
        Path(args.out).write_text(output + "\n", encoding="utf-8")
        print(f"wrote {args.out}")
    else:
        print(output)

    if had_error:
        return 2
    return 0 if all(r.verdict == "READY" for r in results) else 1
