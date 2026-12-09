"""Jinja2 renderers – HTML and Markdown resumes."""

from __future__ import annotations

from jinja2 import Template

from .models import Resume

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{{ r.basics.name }} – Resume</title>
<style>
  :root { --accent: #1e3a5f; --muted: #64748b; }
  * { box-sizing: border-box; }
  body {
    font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
    max-width: 820px; margin: 2rem auto; padding: 0 1.2rem;
    color: #1e293b; line-height: 1.5; font-size: 15px;
  }
  h1 { margin: 0; font-size: 1.9rem; color: var(--accent); }
  .label { color: var(--muted); font-size: 1.05rem; margin-top: .2rem; }
  .contact { margin: .6rem 0 1.2rem; font-size: .92rem; color: #334155; }
  .contact a { color: var(--accent); text-decoration: none; }
  h2 {
    font-size: 1.05rem; text-transform: uppercase; letter-spacing: .04em;
    color: var(--accent); border-bottom: 2px solid var(--accent);
    padding-bottom: .25rem; margin: 1.6rem 0 .7rem;
  }
  .item { margin-bottom: 1rem; }
  .item-header { display: flex; justify-content: space-between; flex-wrap: wrap; gap: .3rem; }
  .org { font-weight: 600; }
  .dates { color: var(--muted); font-size: .9rem; }
  .pos { font-style: italic; color: #334155; }
  ul { margin: .3rem 0 0 1.1rem; padding: 0; }
  li { margin-bottom: .2rem; }
  .summary { margin: .8rem 0 1rem; color: #334155; }
  .skills span {
    display: inline-block; background: #e2e8f0; border-radius: 4px;
    padding: .15rem .5rem; margin: .15rem .25rem .15rem 0; font-size: .85rem;
  }
  .section-note { font-size: .85rem; color: var(--muted); }
  footer { margin-top: 2.5rem; font-size: .75rem; color: #94a3b8; text-align: center; }
</style>
</head>
<body>
  <header>
    <h1>{{ r.basics.name }}</h1>
    {% if r.basics.label %}<div class="label">{{ r.basics.label }}</div>{% endif %}
    <div class="contact">
      {% if r.basics.email %}{{ r.basics.email }}{% endif %}
      {% if r.basics.phone %} · {{ r.basics.phone }}{% endif %}
      {% if r.basics.location.city %} · {{ r.basics.location.city }}{% if r.basics.location.country %}, {{ r.basics.location.country }}{% endif %}{% endif %}
      {% if r.basics.url %}<br><a href="{{ r.basics.url }}">{{ r.basics.url }}</a>{% endif %}
      {% for p in r.basics.profiles %}
        · <a href="{{ p.url }}">{{ p.network }}</a>
      {% endfor %}
    </div>
  </header>

  {% if r.basics.summary %}
  <div class="summary">{{ r.basics.summary }}</div>
  {% endif %}

  {% if r.experience %}
  <h2>Experience</h2>
  {% for e in r.experience %}
  <div class="item">
    <div class="item-header">
      <span class="org">{{ e.organization }}</span>
      <span class="dates">{{ e.start_date }} – {{ e.end_date }}</span>
    </div>
    <div class="pos">{{ e.position }}</div>
    {% if e.summary %}<div>{{ e.summary }}</div>{% endif %}
    {% if e.highlights %}<ul>{% for h in e.highlights %}<li>{{ h }}</li>{% endfor %}</ul>{% endif %}
  </div>
  {% endfor %}
  {% endif %}

  {% if r.education %}
  <h2>Education</h2>
  {% for ed in r.education %}
  <div class="item">
    <div class="item-header">
      <span class="org">{{ ed.institution }}</span>
      <span class="dates">{{ ed.start_date }} – {{ ed.end_date }}</span>
    </div>
    <div>{{ ed.study_type }}{% if ed.area %}, {{ ed.area }}{% endif %}</div>
  </div>
  {% endfor %}
  {% endif %}

  {% if r.skills %}
  <h2>Skills</h2>
  {% for s in r.skills %}
  <div class="item">
    <strong>{{ s.name }}</strong>
    <div class="skills">{% for k in s.keywords %}<span>{{ k }}</span>{% endfor %}</div>
  </div>
  {% endfor %}
  {% endif %}

  {% if r.projects %}
  <h2>Projects</h2>
  {% for p in r.projects %}
  <div class="item">
    <div class="org">{{ p.name }}</div>
    {% if p.description %}<div>{{ p.description }}</div>{% endif %}
    {% if p.highlights %}<ul>{% for h in p.highlights %}<li>{{ h }}</li>{% endfor %}</ul>{% endif %}
  </div>
  {% endfor %}
  {% endif %}

  {% if r.publications %}
  <h2>Selected Publications</h2>
  {% for pub in r.publications %}
  <div class="item">
    <em>{{ pub.title }}</em>
    {% if pub.publisher %} — {{ pub.publisher }}{% endif %}
    {% if pub.release_date %} ({{ pub.release_date }}){% endif %}
  </div>
  {% endfor %}
  {% endif %}

  {% if r.awards %}
  <h2>Awards</h2>
  {% for a in r.awards %}
  <div class="item">
    <strong>{{ a.title }}</strong>
    {% if a.awarder %} — {{ a.awarder }}{% endif %}
    {% if a.date %} ({{ a.date }}){% endif %}
  </div>
  {% endfor %}
  {% endif %}

  {% if r.certificates %}
  <h2>Certificates</h2>
  {% for c in r.certificates %}
  <div class="item">
    {{ c.name }}{% if c.issuer %} — {{ c.issuer }}{% endif %}{% if c.date %} ({{ c.date }}){% endif %}
    {% if c.file %}<span class="section-note"> [file: {{ c.file }}]</span>{% endif %}
  </div>
  {% endfor %}
  {% endif %}

  {% if r.languages %}
  <h2>Languages</h2>
  <div>{% for lang in r.languages %}{{ lang.language }}{% if lang.fluency %} ({{ lang.fluency }}){% endif %}{% if not loop.last %} · {% endif %}{% endfor %}</div>
  {% endif %}

  <footer>Generated by PyResume</footer>
</body>
</html>
"""

MD_TEMPLATE = """\
# {{ r.basics.name }}
{% if r.basics.label %}*{{ r.basics.label }}*{% endif %}

{% if r.basics.email %}{{ r.basics.email }}{% endif %}{% if r.basics.phone %} · {{ r.basics.phone }}{% endif %}{% if r.basics.location.city %} · {{ r.basics.location.city }}{% endif %}

{% if r.basics.summary %}{{ r.basics.summary }}{% endif %}

{% if r.experience %}
## Experience
{% for e in r.experience %}
**{{ e.organization }}** — {{ e.position }}  
{{ e.start_date }} – {{ e.end_date }}
{% if e.summary %}{{ e.summary }}{% endif %}
{% for h in e.highlights %}- {{ h }}
{% endfor %}
{% endfor %}
{% endif %}

{% if r.education %}
## Education
{% for ed in r.education %}
**{{ ed.institution }}** — {{ ed.study_type }}{% if ed.area %}, {{ ed.area }}{% endif %}  
{{ ed.start_date }} – {{ ed.end_date }}
{% endfor %}
{% endif %}

{% if r.skills %}
## Skills
{% for s in r.skills %}
- **{{ s.name }}**: {{ s.keywords | join(", ") }}
{% endfor %}
{% endif %}

{% if r.projects %}
## Projects
{% for p in r.projects %}
**{{ p.name }}**  
{{ p.description }}
{% for h in p.highlights %}- {{ h }}
{% endfor %}
{% endfor %}
{% endif %}

{% if r.publications %}
## Selected Publications
{% for pub in r.publications %}
- *{{ pub.title }}*{% if pub.publisher %} — {{ pub.publisher }}{% endif %}{% if pub.release_date %} ({{ pub.release_date }}){% endif %}
{% endfor %}
{% endif %}

{% if r.awards %}
## Awards
{% for a in r.awards %}
- **{{ a.title }}**{% if a.awarder %} — {{ a.awarder }}{% endif %}{% if a.date %} ({{ a.date }}){% endif %}
{% endfor %}
{% endif %}

{% if r.certificates %}
## Certificates
{% for c in r.certificates %}
- {{ c.name }}{% if c.issuer %} — {{ c.issuer }}{% endif %}{% if c.date %} ({{ c.date }}){% endif %}
{% endfor %}
{% endif %}

---
*Generated by PyResume*
"""


def render_html(resume: Resume) -> str:
    return Template(HTML_TEMPLATE).render(r=resume)


def render_markdown(resume: Resume) -> str:
    return Template(MD_TEMPLATE).render(r=resume)
