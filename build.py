"""Generate a standalone Spanish CV from cv_entries.json."""
from pathlib import Path
from html import escape
import json

root = Path(__file__).resolve().parent
data = json.loads((root / "cv_entries.json").read_text(encoding="utf-8"))
profile = {k: escape(v) for k,v in data["profile"].items()}

def entry(row):
    date, title, detail = (escape(row[key]) for key in ("date","title","detail"))
    description = f"<p>{detail}</p>" if detail else ""
    return f"<article><span>{date}</span><div><h3>{title}</h3>{description}</div></article>"

def render(section, number):
    items = list(map(entry, section["entries"]))
    count = section["show"]
    content = "".join(items[:count])
    if len(items) > count:
        label = "Ver más" if count else "Ver registros"
        content += f'<details><summary><span>{label} ({len(items)-count})</span><b>Mostrar menos</b></summary>{"".join(items[count:])}</details>'
    return f'<section id="s{number}"><h2><i>{number:02}</i>{escape(section["name"])}</h2>{content}</section>'

sections = "\n".join(render(s,n) for n,s in enumerate(data["sections"],1))
html = (root / "template.html").read_text(encoding="utf-8")
html = html.format(**profile, sections=sections, css=(root/"styles.css").read_text(encoding="utf-8"))
(root/"index.html").write_text(html,encoding="utf-8")
