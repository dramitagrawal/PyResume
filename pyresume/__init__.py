"""
PyResume – Standalone Resume Maker & Document Organizer
=======================================================
Edit a simple YAML/JSON file → generate polished resumes (HTML, Markdown,
DOCX, PDF) and keep related documents (certificates, papers, letters)
organised in one place.

Python 3.11+ · CLI · Jupyter · Streamlit UI
"""

__version__ = "1.0.0"
__app_name__ = "PyResume"

from .models import Resume
from .loader import load_resume, save_resume
from .storage import DocStore
from .renderer import render_html, render_markdown
from .exporters.docx_resume import to_docx
from .exporters.pdf_resume import to_pdf

__all__ = [
    "Resume",
    "load_resume",
    "save_resume",
    "DocStore",
    "render_html",
    "render_markdown",
    "to_docx",
    "to_pdf",
    "__version__",
    "__app_name__",
]
