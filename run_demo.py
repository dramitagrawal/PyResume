#!/usr/bin/env python3
"""Smoke test for PyResume."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from pyresume import (
    __app_name__, __version__,
    load_resume, render_html, render_markdown, to_docx, to_pdf, DocStore,
)

def main():
    print(f"=== {__app_name__} v{__version__} ===\n")
    resume = load_resume(ROOT / "data" / "resume.yaml")
    print(f"✓ Loaded: {resume.basics.name} — {resume.basics.label}")
    print(f"  Experience: {len(resume.experience)} | Education: {len(resume.education)} | Skills: {len(resume.skills)}")

    out = ROOT / "output"
    out.mkdir(exist_ok=True)

    (out / "resume.html").write_text(render_html(resume), encoding="utf-8")
    print("✓ HTML")
    (out / "resume.md").write_text(render_markdown(resume), encoding="utf-8")
    print("✓ Markdown")
    to_docx(resume, out / "resume.docx")
    print("✓ DOCX")
    to_pdf(resume, out / "resume.pdf")
    print("✓ PDF")

    store = DocStore(ROOT / "data" / "files")
    print(f"✓ DocStore: {len(store.list_files())} file(s)")

    print("\nAll good. Outputs in output/")
    return 0

if __name__ == "__main__":
    sys.exit(main())
