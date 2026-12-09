# PyResume

**Standalone Resume Maker & Document Organizer**

Edit a simple YAML (or JSON) file → generate polished resumes in HTML, Markdown, DOCX and PDF.  
Keep certificates, papers, offer letters and other documents organised alongside your resume.

- **No cloud, no account** – everything stays on your machine
- **Python 3.11+**
- **CLI · Jupyter · Streamlit web UI**

---

## Quick start

```bash
cd PyResume
pip install -r requirements.txt

# Generate all formats
python -m pyresume -i data/resume.yaml -o output --format all

# Web UI
streamlit run streamlit_app.py
```

### Outputs

| File | Purpose |
|------|---------|
| `output/resume.html` | Browser / print-ready |
| `output/resume.md` | Markdown (GitHub, Notion…) |
| `output/resume.docx` | Microsoft Word |
| `output/resume.pdf` | PDF |

---

## Data model

Your source of truth is `data/resume.yaml`:

- `basics` – name, title, contact, summary, profiles
- `experience` – jobs / positions
- `education`
- `skills`
- `projects`
- `publications`
- `awards`
- `certificates` (can link to files in the document store)
- `languages`, `interests`

Edit the YAML in any text editor. The sample file is ready to customise.

---

## Document organizer

```python
from pyresume import DocStore

store = DocStore("data/files")
store.store("/path/to/certificate.pdf", preferred_name="ATLS_2020.pdf")
print(store.list_files())
```

CLI:

```bash
python -m pyresume --list-files
```

In the Streamlit UI use the **Documents** tab to upload and download files.

---

## Library usage (Jupyter)

```python
from pyresume import load_resume, render_html, render_markdown, to_docx, to_pdf

resume = load_resume("data/resume.yaml")
print(resume.basics.name)

html = render_html(resume)
md = render_markdown(resume)
to_docx(resume, "output/resume.docx")
to_pdf(resume, "output/resume.pdf")
```

---

## CLI

```bash
python -m pyresume -h

  -i, --input     resume YAML/JSON (default: data/resume.yaml)
  -o, --outdir    output folder
  --format        all | html | markdown | docx | pdf
  --list-files    show documents in data/files/
```

---

## Project layout

```
PyResume/
├── data/
│   ├── resume.yaml          # your resume
│   └── files/               # certificates, papers, letters…
├── pyresume/                # package
├── streamlit_app.py
├── examples/
├── output/
├── requirements.txt
└── README.md
```

---

## License

MIT
