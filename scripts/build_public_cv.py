"""Render the public CV and publication list from the website data."""

import json
import re
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urljoin
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT / "data/public_cv.json").read_text())
OUTPUT = ROOT / "docs/files"
OUTPUT.mkdir(exist_ok=True, parents=True)
WEB = "https://qiyang-ustc.github.io/"
FONTS = Path("/System/Library/Fonts/Supplemental")
for face, family in [("Serif", "Times New Roman"), ("Sans", "Arial")]:
    if not (FONTS / (family + ".ttf")).exists():
        from reportlab.pdfbase.pdfmetrics import Font

        base = (
            ["Times-Roman", "Times-Bold", "Times-Italic", "Times-BoldItalic"]
            if face == "Serif"
            else ["Helvetica", "Helvetica-Bold", "Helvetica-Oblique", "Helvetica-BoldOblique"]
        )
        for variant, font in zip(["", "Bold", "Italic", "BoldItalic"], base):
            pdfmetrics.registerFont(Font(face + variant, font, "WinAnsiEncoding"))
        pdfmetrics.registerFontFamily(
            face,
            normal=face,
            bold=face + "Bold",
            italic=face + "Italic",
            boldItalic=face + "BoldItalic",
        )
        continue
    for variant in ("", " Bold", " Italic", " Bold Italic"):
        pdfmetrics.registerFont(
            TTFont(face + variant.replace(" ", ""), str(FONTS / (family + variant + ".ttf")))
        )
    pdfmetrics.registerFontFamily(
        face,
        normal=face,
        bold=face + "Bold",
        italic=face + "Italic",
        boldItalic=face + "BoldItalic",
    )
W, H = A4
INK, BLUE, LIGHT, ACCENT, RULE = ("#152635", "#173E5C", "#465D70", "#155E72", "#BED0D9")
PRE = [x for x in D["publications"] if x["status"] == "Preprint"]
JOURNAL = [x for x in D["publications"] if x["status"] == "Published"]


def link(label, url):
    return f'<link color="{ACCENT}" href="{escape(urljoin(WEB, url), quote=True)}">{escape(label)}</link>'


def fmt_date(value):
    return (
        date.fromisoformat(value).strftime("%d %b %Y").lstrip("0")
        if re.fullmatch("\\d{4}-\\d{2}-\\d{2}", value)
        else value
    )


def contacts():
    return " &nbsp;·&nbsp; ".join(
        (
            link("q.yang2@uva.nl", "mailto:q.yang2@uva.nl"),
            link("qiyang-ustc.github.io", WEB),
            link("GitHub", "https://github.com/qiyang-ustc"),
            link("ORCID 0000-0002-7325-3100", "https://orcid.org/0000-0002-7325-3100"),
        )
    )


class Page:

    def __init__(self, canvas, page, total):
        self.c, self.num, self.total = (canvas, page, total)
        self.margin = 46
        self.width = W - 2 * self.margin
        self.y = H - 39

    def line(self, y):
        self.c.setStrokeColor(HexColor(RULE))
        self.c.setLineWidth(0.6)
        self.c.line(self.margin, y, W - self.margin, y)

    def draw(self, text, x, y, width, size=11, leading=None, font="Serif", color=INK):
        style = ParagraphStyle(
            "cv",
            fontName=font,
            fontSize=size,
            leading=leading or size * 1.22,
            textColor=HexColor(color),
            splitLongWords=False,
        )
        entry = Paragraph(text, style)
        _, height = entry.wrap(width, 1000)
        entry.drawOn(self.c, self.margin + x, y - height)
        return height

    def para(self, text, *args, after=0, **kw):
        self.y -= self.draw(text, 0, self.y, self.width, *args, **kw) + after

    def row(self, left, right, off=100, after=6, labelsize=9.2, labelfont="Sans", labelcolor=LIGHT):
        height = self.draw(
            left, 0, self.y - 1, off - 6, labelsize, labelsize * 1.22, labelfont, labelcolor
        )
        ry = self.y
        for text, size, leading, font, color, space in right:
            ry -= self.draw(text, off, ry, self.width - off, size, leading, font, color) + space
        self.y = min(ry, self.y - height) - after

    def title(self, name, side=""):
        size = 25
        if side:
            self.c.setFont("Sans", 10)
            self.c.setFillColor(HexColor(LIGHT))
            self.c.drawRightString(W - self.margin, self.y - size + 2, side)
        self.para(name, size, size + 4, "SerifBold", after=3)

    def section(self, label, before=None, after=None):
        self.y -= 12 if before is None else before
        size = 13.8
        self.para(label, size, size + 3, "SerifBold", BLUE, after=6 if after is None else after)

    def finish(self):
        print("page", self.num, "body ends", round(self.y, 1), "pt from bottom")
        if self.y < 47:
            raise ValueError("Text would overlap the footer")
        self.line(37)
        self.c.setFont("Sans", 8.6)
        self.c.setFillColor(HexColor(LIGHT))
        self.c.drawString(self.margin, 22, "Qi Yang   /   University of Amsterdam")
        right = D["updated"] + (f"      ·      {self.num} / {self.total}" if self.total > 1 else "")
        self.c.drawRightString(W - self.margin, 22, right)
        self.c.showPage()


def header(p):
    p.title("Qi Yang, Ph.D.", "Postdoctoral researcher  ·  University of Amsterdam")
    p.para(contacts(), 9.6, 13, "Sans", after=8)
    p.line(p.y)
    p.y -= 10
    for para in D["profile"]:
        p.para(para, 11.35, 14.6, after=5)


def positions(p):
    p.section("Appointments and education")
    for i, (period, role, where) in enumerate(D["appointments"]):
        where = (
            where.replace("Supervisor: Philippe Corboz.", "<br/>Supervised by Philippe Corboz.")
            .replace("Advisor: ", "Advised by ")
            .replace(
                "Thesis: Construction and contraction of two-dimensional tensor networks.",
                "<br/>Thesis · <i>Construction and contraction of two-dimensional tensor networks</i>.",
            )
            .replace("GPA: ", "GPA ")
        )
        p.row(
            period,
            [(role, 11.65, 14, "SerifBold", INK, 1.5), (where, 10.95, 13.5, "Serif", INK, 0)],
            off=108,
            after=8,
        )


def grants(p):
    p.section("EuroHPC computing allocations · Principal investigator")
    for period, call, info in D["funding"]:
        call = call.removeprefix("EuroHPC ")
        amount, desc = re.split(" hours ", info, maxsplit=1)
        desc = desc.removeprefix("for ")
        p.row(
            period,
            [
                (f"<b>{amount} hours</b> · {call}", 11.35, 13.5, "Serif", INK, 1),
                (
                    desc[0].upper() + desc[1:] if not desc.startswith("iMPS") else desc,
                    10.8,
                    13,
                    "Serif",
                    LIGHT,
                    0,
                ),
            ],
            off=108,
            after=5,
            labelsize=9,
        )


def mentoring(p):
    p.section("Supervision and mentoring")
    p.para(
        "Joint supervision with Philippe Corboz at the University of Amsterdam.",
        10.8,
        13.8,
        after=5,
    )
    for period, name, degree in D["mentoring"]:
        p.row(
            period, [(f"<b>{name}</b> · {degree}", 11.1, 13.8, "Serif", INK, 0)], off=108, after=4
        )


def software(p):
    p.section("Open-source software and contributions")
    for s in D["software"]:
        p.row(
            link(s["name"], s["url"]),
            [(escape(s["description"]), 10.7, 13.5, "Serif", INK, 0)],
            off=108,
            after=5.5,
            labelsize=10.65,
            labelfont="SerifBold",
        )


def author_line(item):
    authors = item["authors"].replace("<strong>", "<b>").replace("</strong>", "</b>")
    if item["citation"].startswith("Science"):
        authors = (
            "Dian Wu, Riccardo Rossi, Filippo Vicentini, <i>et al.</i> (including <b>Qi Yang</b>)"
        )
    return authors.replace("<sup>†</sup>", "<super>†</super>").replace(
        "Michael P. Zaletel", "Michael&nbsp;P.&nbsp;Zaletel"
    )


def publications(p):
    legend = (
        f"{len(JOURNAL)} journal articles and {len(PRE)} preprints. &nbsp; † Equal contribution."
    )
    p.title("Publications", "Qi Yang   ·   University of Amsterdam" if p.total == 1 else "Qi Yang")
    p.para(legend, 10.4, 13.5, "Serif", LIGHT, after=6)
    p.line(p.y)
    for prefix, label, items in [("J", "Peer-reviewed articles", JOURNAL), ("P", "Preprints", PRE)]:
        p.section(label, before=11, after=7)
        for n, item in enumerate(items, 1):
            title = escape(item["title"])
            for tail in [
                "in the Continuum",
                "matrix product states",
                "renormalization group",
                "Infinite Boundary Conditions",
            ]:
                if title.endswith(tail):
                    title = title[: -len(tail)] + tail.replace(" ", "&nbsp;")
            authors = author_line(item)
            url = item["url"]
            cite = item["citation"]
            meta = (
                escape(cite) + " &nbsp;·&nbsp; " + link("doi:" + url.split("doi.org/")[-1], url)
                if prefix == "J"
                else link(cite, url)
            )
            parts = [
                (title, 11.35, 13.25, "SerifBold", INK, 1),
                (authors, 10.75, 12.8, "Serif", INK, 1),
                (meta, 10.35, 12.5, "Serif", LIGHT, 0),
            ]
            p.row(
                f"{prefix}{n}",
                parts,
                off=28,
                after=9.5,
                labelsize=9.1,
                labelfont="SansBold",
                labelcolor=ACCENT,
            )


def talks(p):
    p.title("Talks and awards", "Qi Yang")
    p.y -= 3
    p.line(p.y)
    for group, label in [
        ("invited", "Invited talks and lectures"),
        ("contributed", "Contributed talks"),
    ]:
        p.section(label, before=None)
        for talk in D["talks"]:
            if talk["category"] != group:
                continue
            venue = (
                talk["venue"]
                .replace("ETH Zurich", "ETH Zürich")
                .replace("Krakow", "Kraków")
                .replace("Ludwig Maximilian University of Munich", "LMU Munich")
                .replace(" (host: Prof. Youjin Deng)", ", hosted by Youjin Deng")
                .replace("RIKEN Center for Computational Science", "RIKEN R-CCS")
            )
            venue = escape(venue).replace(
                "RIKEN R-CCS, Kobe, Japan.", "RIKEN&nbsp;R-CCS,&nbsp;Kobe,&nbsp;Japan."
            )
            title = (
                escape(talk["title"])
                .replace("in Infinite Systems", "in&nbsp;Infinite&nbsp;Systems")
                .replace("iPEPS simulation", "iPEPS&nbsp;simulation")
            )
            for text, url in talk["links"]:
                venue += ("&nbsp;&nbsp;" if "TNSAA" in venue else " &nbsp; ") + link(text, url)
            parts = [
                (title, 11.45, 13.6, "SerifBold", INK, 2),
                (venue, 10.9, 13.4, "Serif", LIGHT, 0),
            ]
            p.row(fmt_date(talk["date"]), parts, off=88, after=11, labelsize=9.4)


def awards(p):
    p.section("Awards and scholarships")
    for year, award in D["awards"]:
        p.row(
            year, [(escape(award), 10.95, 13.6, "Serif", INK, 0)], off=88, after=4.5, labelsize=9.4
        )


def render(filename, pages):
    path = OUTPUT / filename
    print(path.name)
    c = Canvas(str(path), pagesize=A4, invariant=True)
    c.setTitle("Qi Yang | " + ("Publications" if len(pages) == 1 else "Curriculum Vitae"))
    c.setAuthor("Qi Yang")
    c.setSubject(D["updated"])
    for n, (label, builders) in enumerate(pages, 1):
        c.bookmarkPage(label)
        c.addOutlineEntry(label, label)
        p = Page(c, n, len(pages))
        for part in builders:
            part(p)
        p.finish()
    c.save()


if __name__ == "__main__":
    pubs = ("Publications", [publications])
    render(
        "Qi_Yang_CV.pdf",
        [
            ("Profile", [header, positions, grants, mentoring, software]),
            pubs,
            ("Talks and awards", [talks, awards]),
        ],
    )
    render("Qi_Yang_Publication_List.pdf", [pubs])
