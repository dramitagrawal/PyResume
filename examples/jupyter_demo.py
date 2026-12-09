"""PyResume – Jupyter demo. Run cell-by-cell."""

# %%
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from pyresume import load_resume, render_markdown, to_docx, to_pdf, DocStore

# %%
resume = load_resume(ROOT / "data" / "resume.yaml")
print(resume.basics.name)
print(resume.basics.label)

# %%
print(render_markdown(resume))

# %%
out = ROOT / "output"
out.mkdir(exist_ok=True)
to_docx(resume, out / "resume.docx")
to_pdf(resume, out / "resume.pdf")
print("Wrote DOCX + PDF")

# %%
store = DocStore(ROOT / "data" / "files")
print("Documents:", store.list_files())
