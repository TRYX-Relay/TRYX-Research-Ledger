"""Build a static publication index exclusively from the public paper catalog."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAPERS = json.loads((ROOT / "papers.json").read_text())
EXPECTED = {"TRYX-PNP-MATHIC", "TRYX-Navier-Stokes-Mathic", "TRYX-Collatz-Mathic", "TRYX-Riemann-Mathic"}
if len(PAPERS) != len(EXPECTED) or {p["repo"] for p in PAPERS} != EXPECTED:
    raise ValueError("Incomplete public paper catalog")


def links(p):
    repo = "https://github.com/TRYX-Relay/" + p["repo"]
    for label, key in (("Paper PDF", "paper"), ("Mathic", "mathic"), ("Lean", "lean"), ("Verification record", "verification")):
        path = p[key]
        if not path or ":" in path or ".." in path or path.startswith("/"):
            raise ValueError("Invalid publication path")
        yield label, repo + "/blob/main/" + path
    yield "Source and verification", repo


rows = []
for paper in PAPERS:
    anchors = " ".join(f'<a href="{escape(url)}">{label}</a>' for label, url in links(paper))
    rows.append(f'<article><p>{escape(paper["subject"])}</p><h2>{escape(paper["title"])}</h2><nav>{anchors}</nav></article>')
output = ROOT / "public"
output.mkdir(exist_ok=True)
if set(p.name for p in output.iterdir()) - {"index.html", "papers.json", "catalog.js"}:
    raise ValueError("Unexpected publish files")
template = (ROOT / "template.html").read_text()
if template.count("{{papers}}") != 1:
    raise ValueError("Missing paper list")
(output / "index.html").write_text(template.replace("{{papers}}", "\n".join(rows)))
(output / "papers.json").write_text(json.dumps(PAPERS, indent=2) + "\n")

(output / "catalog.js").write_bytes((ROOT / "catalog.js").read_bytes())
