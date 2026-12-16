"""Render the static GitHub Pages site from a shared academic record."""

from datetime import date
from pathlib import Path
import json
import re

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from diagrams import diagram
from bs4 import BeautifulSoup
from markdownify import markdownify

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs"
D = json.loads((ROOT / "data/public_cv.json").read_text())
env = Environment(
    loader=FileSystemLoader(ROOT / "templates"),
    autoescape=True,
    undefined=StrictUndefined,
    trim_blocks=True,
    lstrip_blocks=True,
)
PAPERS = {p["url"].split("/")[-1]: p for p in D["publications"]}
for p in PAPERS.values():
    journal = re.split(r" \d", p["citation"])[0]
    p["venue"] = (
        "Preprint"
        if p["status"] == "Preprint"
        else {"Physical Review B": "PRB", "Physical Review Letters": "PRL"}.get(journal, journal)
    )
if len(PAPERS) != len(D["publications"]):
    raise ValueError("Duplicate publication identifiers")
TOOLS = {p["name"]: p for p in D["software"]}
NAV = [
    ("Home", "/"),
    ("Publications", "/research/publications/"),
    ("Talks", "/talks/"),
    ("Posters", "/posters/"),
    ("Notes", "/blog/"),
    ("CV", "/cv/"),
]


def display_date(value):
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return date.fromisoformat(value).strftime("%d %b %Y").lstrip("0")
    return value


env.filters["date"] = display_date
env.globals.update(
    d=D,
    nav=NAV,
    papers=PAPERS,
    tools=TOOLS,
    preprints=[p for p in D["publications"] if p["status"] == "Preprint"],
    journals=[p for p in D["publications"] if p["status"] == "Published"],
    profile="https://github.com/qiyang-ustc",
    scholar="https://t.ly/P9R_s",
    orcid="https://orcid.org/0000-0002-7325-3100",
    email="q.yang2@uva.nl",
    version="20261217a",
)


def render(route, template, name, description, **kw):
    page = OUT / route.lstrip("/")
    if route.endswith("/"):
        page = page / "index.html"
    page.parent.mkdir(parents=True, exist_ok=True)
    active = "/blog/" if route.startswith("/blog/") else route
    html = env.get_template(template + ".html").render(
        path=route, active=active, title=name, description=description, **kw
    )
    page.write_text(html.rstrip() + "\n")

    if route in ("/", "/talks/", "/research/publications/", "/cv/", "/posters/", "/blog/"):
        # Keep the original Markdown URLs useful to readers of the repository.
        tree = BeautifulSoup(html, "html.parser")
        article = tree.main
        for node in article.select("figure.diagram, .finder, nav, .status, .authors summary"):
            node.decompose()
        for node in article.select("svg, button"):
            node.decompose()
        for node in article.select(
            ".date, .related span, .timeline time, .entry time, .tools h3, .updated"
        ):
            node.name = "p"
        for node in article.select("small, .actions a, .jumplist a, .contact a, .related span"):
            node.insert_before(" ")
        for node in article.select(".poster"):
            link = tree.new_tag("a", href=node["href"])
            link.string = node.h2.get_text() + " (" + node.span.get_text() + ", PDF)"
            block = tree.new_tag("p")
            block.append(link)
            node.replace_with(block)
        for node in article.select(".timeline a"):
            node.wrap(tree.new_tag("h3"))
        for node in article.select("sup"):
            if node.string == "1+σ":
                node.replace_with("^(1+σ)")
            elif node.string and node.string.isdigit():
                node.replace_with(node.string.translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")))
            else:
                node.unwrap()
        for node in article.select(".record-abstract em"):
            node.unwrap()
        text = markdownify(
            str(article), heading_style="ATX", bullets="-", strip=["details", "summary"]
        )
        text = re.sub(r"\n{3,}", "\n\n", text).strip()
        target = OUT / (
            "index.md"
            if route == "/"
            else "blog/index.md" if route == "/blog/" else route.strip("/") + ".md"
        )
        target.write_text(
            "---\ntitle: "
            + ("Qi Yang" if route == "/" else name.split(" | ")[0])
            + "\n---\n\n"
            + text
            + "\n"
        )


def main():
    render(
        "/",
        "home",
        "Qi Yang | Tensor networks and quantum many-body physics",
        "Qi Yang, postdoctoral researcher at the University of Amsterdam. Tensor networks for long-range spin chains, continuum systems and frustrated quantum magnets.",
        sheet=diagram(),
        chain=diagram(True),
    )
    render(
        "/research/publications/",
        "publications",
        "Publications | Qi Yang",
        "Journal articles and preprints by Qi Yang. Find papers, code, data and citations.",
    )
    render(
        "/talks/",
        "talks",
        "Talks | Qi Yang",
        "Seminars, lectures, conference talks and slides by Qi Yang.",
    )
    render(
        "/posters/",
        "posters",
        "Posters | Qi Yang",
        "Research posters on iPEPS and quantum matter by Qi Yang.",
    )
    render(
        "/cv/",
        "cv",
        "Curriculum vitae | Qi Yang",
        "Academic CV, publications, software and research experience of Qi Yang.",
    )
    render(
        "/blog/",
        "notes",
        "Notes | Qi Yang",
        "Notes on computational physics, algorithms and scientific software.",
    )
    for note in D["notes"]:
        render(
            "/blog/" + note["slug"] + "/",
            "article",
            note["title"] + " | Qi Yang",
            note["summary"],
            note=note,
        )
    render("/404.html", "404", "Page not found | Qi Yang", "Page not found.")


if __name__ == "__main__":
    main()
