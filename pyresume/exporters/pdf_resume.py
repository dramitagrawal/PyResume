"""PDF resume exporter using ReportLab."""

from __future__ import annotations

from pathlib import Path
from typing import Union

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem

from ..models import Resume


def to_pdf(resume: Resume, output_path: Union[str, Path]) -> Path:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=16 * mm,
        bottomMargin=16 * mm,
    )

    styles = getSampleStyleSheet()
    accent = HexColor("#1e3a5f")
    muted = HexColor("#64748b")

    styles.add(ParagraphStyle(name="Name", parent=styles["Title"], fontSize=18, textColor=accent, spaceAfter=2))
    styles.add(ParagraphStyle(name="Label", parent=styles["Normal"], fontSize=11, textColor=muted, spaceAfter=6))
    styles.add(ParagraphStyle(name="Contact", parent=styles["Normal"], fontSize=9, textColor=HexColor("#334155"), spaceAfter=8))
    styles.add(ParagraphStyle(name="Section", parent=styles["Heading2"], fontSize=11, textColor=accent, spaceBefore=12, spaceAfter=6))
    styles.add(ParagraphStyle(name="Org", parent=styles["Normal"], fontSize=10, fontName="Helvetica-Bold"))
    styles.add(ParagraphStyle(name="Pos", parent=styles["Normal"], fontSize=10, fontName="Helvetica-Oblique", textColor=HexColor("#334155")))
    styles.add(ParagraphStyle(name="Body", parent=styles["Normal"], fontSize=9.5, leading=13))
    styles.add(ParagraphStyle(name="ResBullet", parent=styles["Normal"], fontSize=9.5, leftIndent=12, leading=12))

    story = []
    b = resume.basics

    story.append(Paragraph(b.name, styles["Name"]))
    if b.label:
        story.append(Paragraph(b.label, styles["Label"]))

    contact = []
    if b.email:
        contact.append(b.email)
    if b.phone:
        contact.append(b.phone)
    if b.location.city:
        loc = b.location.city
        if b.location.country:
            loc += f", {b.location.country}"
        contact.append(loc)
    if contact:
        story.append(Paragraph(" · ".join(contact), styles["Contact"]))

    if b.summary:
        story.append(Paragraph(b.summary.replace("\n", " "), styles["Body"]))
        story.append(Spacer(1, 4))

    def add_section(title: str):
        story.append(Paragraph(title.upper(), styles["Section"]))

    if resume.experience:
        add_section("Experience")
        for e in resume.experience:
            story.append(Paragraph(f"{e.organization}  <font color='#64748b'>{e.start_date} – {e.end_date}</font>", styles["Org"]))
            story.append(Paragraph(e.position, styles["Pos"]))
            if e.summary:
                story.append(Paragraph(e.summary, styles["Body"]))
            for h in e.highlights:
                story.append(Paragraph(f"• {h}", styles["ResBullet"]))
            story.append(Spacer(1, 4))

    if resume.education:
        add_section("Education")
        for ed in resume.education:
            story.append(Paragraph(f"{ed.institution}  <font color='#64748b'>{ed.start_date} – {ed.end_date}</font>", styles["Org"]))
            line = ed.study_type
            if ed.area:
                line += f", {ed.area}"
            story.append(Paragraph(line, styles["Body"]))
            story.append(Spacer(1, 3))

    if resume.skills:
        add_section("Skills")
        for s in resume.skills:
            story.append(Paragraph(f"<b>{s.name}:</b> {', '.join(s.keywords)}", styles["Body"]))

    if resume.projects:
        add_section("Projects")
        for p in resume.projects:
            story.append(Paragraph(p.name, styles["Org"]))
            if p.description:
                story.append(Paragraph(p.description, styles["Body"]))
            for h in p.highlights:
                story.append(Paragraph(f"• {h}", styles["ResBullet"]))
            story.append(Spacer(1, 3))

    if resume.publications:
        add_section("Selected Publications")
        for pub in resume.publications:
            line = f"<i>{pub.title}</i>"
            if pub.publisher:
                line += f" — {pub.publisher}"
            if pub.release_date:
                line += f" ({pub.release_date})"
            story.append(Paragraph(f"• {line}", styles["ResBullet"]))

    if resume.awards:
        add_section("Awards")
        for a in resume.awards:
            line = a.title
            if a.awarder:
                line += f" — {a.awarder}"
            if a.date:
                line += f" ({a.date})"
            story.append(Paragraph(f"• {line}", styles["ResBullet"]))

    if resume.certificates:
        add_section("Certificates")
        for c in resume.certificates:
            line = c.name
            if c.issuer:
                line += f" — {c.issuer}"
            if c.date:
                line += f" ({c.date})"
            story.append(Paragraph(f"• {line}", styles["ResBullet"]))

    story.append(Spacer(1, 16))
    story.append(Paragraph("<font color='#94a3b8' size='8'>Generated by PyResume</font>", styles["Body"]))

    doc.build(story)
    return output_path
