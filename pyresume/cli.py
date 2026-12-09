"""CLI for PyResume."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __app_name__, __version__
from .loader import load_resume
from .renderer import render_html, render_markdown
from .exporters.docx_resume import to_docx
from .exporters.pdf_resume import to_pdf
from .storage import DocStore


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="pyresume",
        description=f"{__app_name__} v{__version__} – Standalone Resume Maker & Document Organizer",
    )
    parser.add_argument("-i", "--input", default="data/resume.yaml", help="Resume YAML/JSON file")
    parser.add_argument("-o", "--outdir", default="output", help="Output directory")
    parser.add_argument(
        "--format",
        choices=["all", "html", "markdown", "md", "docx", "pdf"],
        default="all",
        help="Output format(s)",
    )
    parser.add_argument("--list-files", action="store_true", help="List documents in the store")
    parser.add_argument("--version", action="version", version=f"{__app_name__} {__version__}")

    args = parser.parse_args(argv)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    if args.list_files:
        store = DocStore("data/files")
        files = store.list_files()
        print(f"{len(files)} file(s) in data/files/:")
        for f in files:
            print(f"  {f}")
        return 0

    try:
        resume = load_resume(args.input)
    except Exception as e:
        print(f"Error loading resume: {e}", file=sys.stderr)
        return 1

    print(f"Loaded resume for: {resume.basics.name}")
    fmt = args.format
    written = []

    if fmt in ("all", "html"):
        p = outdir / "resume.html"
        p.write_text(render_html(resume), encoding="utf-8")
        written.append(p)

    if fmt in ("all", "markdown", "md"):
        p = outdir / "resume.md"
        p.write_text(render_markdown(resume), encoding="utf-8")
        written.append(p)

    if fmt in ("all", "docx"):
        p = outdir / "resume.docx"
        to_docx(resume, p)
        written.append(p)

    if fmt in ("all", "pdf"):
        p = outdir / "resume.pdf"
        to_pdf(resume, p)
        written.append(p)

    for p in written:
        print(f"  wrote {p}")
    print("Done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
