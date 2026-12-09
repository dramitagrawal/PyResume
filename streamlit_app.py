"""
PyResume – Streamlit UI
Run:  streamlit run streamlit_app.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from pyresume import (
    __app_name__, __version__,
    load_resume, save_resume, Resume,
    DocStore, render_html, render_markdown, to_docx, to_pdf,
)

st.set_page_config(page_title=f"{__app_name__}", page_icon="📄", layout="wide")

st.markdown("""
<style>
  .block-container { padding-top: 1.4rem; }
  div[data-testid="stMetricValue"] { font-size: 1.4rem; }
</style>
""", unsafe_allow_html=True)

resume_path = ROOT / "data" / "resume.yaml"
files_dir = ROOT / "data" / "files"
outdir = ROOT / "output"
outdir.mkdir(exist_ok=True)
files_dir.mkdir(exist_ok=True)


@st.cache_data(ttl=15)
def get_resume():
    if resume_path.exists():
        return load_resume(resume_path)
    return None


store = DocStore(files_dir)

with st.sidebar:
    st.markdown(f"## 📄 {__app_name__}")
    st.caption(f"v{__version__} · Resume Maker & Document Organizer")
    if st.button("🔄 Reload data"):
        st.cache_data.clear()
        st.rerun()
    st.divider()
    r = get_resume()
    if r:
        st.metric("Name", r.basics.name)
        st.caption(r.basics.label)
        st.metric("Experience entries", len(r.experience))
        st.metric("Documents stored", len(store.list_files()))

tab_preview, tab_export, tab_docs, tab_edit, tab_about = st.tabs([
    "👁 Preview", "📥 Export", "📁 Documents", "✏️ Data", "ℹ️ About"
])

resume = get_resume()

with tab_preview:
    st.subheader("Resume preview")
    if resume:
        view = st.radio("View as", ["HTML", "Markdown"], horizontal=True)
        if view == "HTML":
            st.components.v1.html(render_html(resume), height=900, scrolling=True)
        else:
            st.markdown(render_markdown(resume))
    else:
        st.warning("No resume found. Place a file at `data/resume.yaml`.")

with tab_export:
    st.subheader("Generate resume files")
    if not resume:
        st.warning("Load a resume first.")
    else:
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            if st.button("HTML", use_container_width=True, type="primary"):
                html = render_html(resume)
                (outdir / "resume.html").write_text(html, encoding="utf-8")
                st.download_button("Download HTML", html, "resume.html", "text/html")
        with c2:
            if st.button("Markdown", use_container_width=True):
                md = render_markdown(resume)
                (outdir / "resume.md").write_text(md, encoding="utf-8")
                st.download_button("Download MD", md, "resume.md", "text/markdown")
        with c3:
            if st.button("DOCX", use_container_width=True, type="primary"):
                path = outdir / "resume.docx"
                to_docx(resume, path)
                with open(path, "rb") as f:
                    st.download_button("Download DOCX", f, "resume.docx",
                        "application/vnd.openxmlformats-officedocument.wordprocessingml.document")
        with c4:
            if st.button("PDF", use_container_width=True, type="primary"):
                path = outdir / "resume.pdf"
                to_pdf(resume, path)
                with open(path, "rb") as f:
                    st.download_button("Download PDF", f, "resume.pdf", "application/pdf")

with tab_docs:
    st.subheader("Document organizer")
    st.caption("Store certificates, papers, offer letters, transcripts, etc.")
    files = store.list_files()
    if files:
        for name in files:
            col_a, col_b = st.columns([5, 1])
            col_a.code(name, language=None)
            with open(files_dir / name, "rb") as f:
                col_b.download_button("⬇️", f, file_name=name, key=f"dl_{name}")
    else:
        st.info("No documents stored yet.")

    st.divider()
    uploaded = st.file_uploader("Upload a document (PDF, DOCX, image…)", type=None)
    preferred = st.text_input("Preferred filename (optional)")
    if uploaded and st.button("Store document"):
        tmp = files_dir / f"_upload_{uploaded.name}"
        tmp.write_bytes(uploaded.getvalue())
        name = store.store(tmp, preferred_name=preferred or None, overwrite=True)
        if tmp.exists():
            tmp.unlink()
        st.success(f"Stored as `{name}`")
        st.rerun()

with tab_edit:
    st.subheader("Resume source data")
    st.caption("Edit `data/resume.yaml` in your editor for full control, or view the loaded structure below.")
    if resume:
        st.json(resume.model_dump(), expanded=False)
        st.download_button(
            "Download resume.yaml",
            resume_path.read_text(encoding="utf-8") if resume_path.exists() else "",
            file_name="resume.yaml",
            mime="text/yaml",
        )
    else:
        st.info("No data loaded.")

with tab_about:
    st.markdown(f"""
    ### {__app_name__} v{__version__}

    **Standalone Resume Maker & Document Organizer**

    - Edit one YAML/JSON file → generate **HTML, Markdown, DOCX, PDF**
    - Keep certificates, papers and other files organised in `data/files/`
    - Works as **CLI**, **Jupyter library**, and this **web UI**

    ```bash
    python -m pyresume -i data/resume.yaml -o output --format all
    streamlit run streamlit_app.py
    ```

    Your data stays local. No account, no cloud lock-in.
    """)
