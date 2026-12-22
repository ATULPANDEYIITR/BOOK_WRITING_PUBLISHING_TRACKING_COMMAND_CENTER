#!/usr/bin/env python3
"""Build the CR-002 interior, editable manuscript, EPUB, and production metrics.

The script uses committed Markdown sources only. It verifies chapter presence and
main-text words using the same boundary as the repository progress audit:
    ## Manuscript
    ... until ...
    ## Chapter references

It deliberately does not certify editorial, legal, rights, or printer-proof review.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Iterable

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
CHAPTER_ROOT = ROOT / "05_CHAPTERS"
DIST = ROOT / "build" / "dist"
BUILD = ROOT / "build"
TITLE = "Criminal Networks Behind Hidden Markets"
SUBTITLE = "How illicit exchanges are organised, sustained, measured, and challenged"
AUTHOR = "Atul Pandey"
DATE = "22 December 2026"
MIN_WORDS = 150_000
MIN_PAGES = 500

CHAPTERS = [
    "A Theory of Hidden Markets",
    "Defining Illicit and Informal Exchange",
    "Why Legal and Criminal Markets Intersect",
    "Network Forms and Organisational Structure",
    "Brokers, Facilitators, and Professional Enablers",
    "Trust, Reputation, and Informal Governance",
    "Market Access, Exclusion, and Coercion",
    "Violence, Protection, and Control",
    "Corruption and Institutional Capture",
    "Drug Markets and Public Health",
    "Trafficking in Persons and Exploitation",
    "Counterfeit Goods and Intellectual Property",
    "Environmental and Wildlife Crime",
    "Cultural Property and Antiquities",
    "Illicit Arms Markets: Social and Regulatory Dimensions",
    "Cyber-Enabled Illicit Markets",
    "Online Brokerage and Platform Governance",
    "Logistics, Borders, and Commodity Flows",
    "Labour, Migration, and Vulnerability",
    "Gender and Unequal Exposure to Harm",
    "Communities Living with Illicit Markets",
    "State Capacity and Local Political Economies",
    "Measuring Hidden Markets and Estimating Harm",
    "Data Quality, Bias, and Missingness",
    "Comparative Regional Case Studies",
    "South Asia in Comparative Perspective",
    "Global Value Chains and Cross-Border Enforcement",
    "International Legal Cooperation",
    "Disruption, Prevention, and Market Resilience",
    "Victim-Centred Responses and Safeguards",
    "Evaluating Policy Outcomes",
    "Technology and the Changing Market Environment",
    "Methods for Studying Hidden Economies",
    "Synthesis and Research Agenda",
]

PARTS = [
    (1, "Part I: Concepts and foundations of hidden markets"),
    (10, "Part II: Networks, institutions, and market structures"),
    (19, "Part III: Human, social, and economic consequences"),
    (27, "Part IV: Evidence, prevention, and public response"),
]

INDEX_TERMS = [
    "asset recovery", "beneficial ownership", "border governance",
    "community resilience", "corruption", "criminal governance",
    "criminal networks", "cross-border cooperation", "data quality",
    "digital evidence", "digital platforms", "due diligence",
    "environmental crime", "forced criminality", "forced labour",
    "gender", "global value chains", "hidden markets",
    "human rights", "human trafficking", "illicit financial flows",
    "illicit markets", "intersectionality", "international cooperation",
    "labour migration", "market displacement", "market resilience",
    "mutual legal assistance", "organised crime", "platform governance",
    "public health", "risk-based regulation", "social protection",
    "supply chains", "technology", "victim-centred response",
    "victim protection", "wildlife crime",
]

def run(cmd: list[str], *, cwd: Path | None = None) -> None:
    print("+", " ".join(str(x) for x in cmd), flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)

def extract_section(text: str, heading: str) -> str:
    pattern = rf"(?ms)^## {re.escape(heading)}\s*\n(.*?)(?=^## |\Z)"
    m = re.search(pattern, text)
    return m.group(1).strip() if m else ""

def word_count(text: str) -> int:
    # Match the repository's Unicode letter/number tokenisation. Underscores
    # are not treated as words; apostrophes and hyphens may join a token.
    return len(re.findall(r"[^\W_]+(?:['’-][^\W_]+)*", text, flags=re.UNICODE))
def chapter_source(number: int) -> tuple[str, str, str, int]:
    folder = CHAPTER_ROOT / f"CHAPTER_{number:02d}"
    path = folder / f"CHAPTER_{number:02d}.md"
    if not path.is_file():
        raise FileNotFoundError(f"Missing chapter file: {path}")
    raw = path.read_text(encoding="utf-8")
    match = re.match(r"(?m)^# Chapter \d+:\s*(.+?)\s*$", raw)
    if not match:
        raise ValueError(f"Chapter {number} has no valid title heading")
    title = match.group(1).strip()
    manuscript = extract_section(raw, "Manuscript")
    references = extract_section(raw, "Chapter references")
    if not manuscript:
        raise ValueError(f"Chapter {number} has no substantive Manuscript section")
    if not references:
        raise ValueError(f"Chapter {number} has no Chapter references section")
    bad_markers = [
        "[Chapter Title]", "Write the completed chapter manuscript here",
        "Add chapter-specific references here", "TODO", "TBD",
    ]
    for marker in bad_markers:
        if marker.casefold() in manuscript.casefold():
            raise ValueError(f"Unresolved placeholder {marker!r} in Chapter {number}")
    count = word_count(manuscript)
    if count < 1_000:
        raise ValueError(f"Chapter {number} is implausibly short ({count} words)")
    # Source files use level-three headings for chapter sections. Promote these
    # to level two beneath the generated chapter title in the print interior.
    manuscript = re.sub(r"(?m)^### ", "## ", manuscript)
    manuscript = re.sub(r"(?m)^#### ", "### ", manuscript)
    return title, manuscript, references, count

def frontmatter_sections() -> dict[str, str]:
    path = ROOT / "01_FRONT_MATTER" / "FRONT_MATTER.md"
    raw = path.read_text(encoding="utf-8")
    sections: dict[str, str] = {}
    matches = list(re.finditer(r"(?m)^## (.+?)\s*$", raw))
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(raw)
        sections[m.group(1).strip()] = raw[m.end():end].strip()
    return sections

def load_plain(path: Path, expected_heading: str | None = None) -> str:
    if not path.is_file():
        raise FileNotFoundError(f"Missing required manuscript component: {path}")
    raw = path.read_text(encoding="utf-8").strip()
    if expected_heading:
        raw = re.sub(rf"(?m)^# {re.escape(expected_heading)}\s*\n?", "", raw, count=1)
    return raw

def raw_latex(text: str) -> str:
    return "\n\n" + text.strip() + "\n\n"

def build_base_markdown() -> tuple[str, list[dict[str, object]], int]:
    parts: list[str] = []
    audit: list[dict[str, object]] = []
    fm = frontmatter_sections()

    # Front matter uses Roman folios. The title page itself has a visible folio.
    parts.append(raw_latex(r"\frontmatter"))
    parts.append(raw_latex(r"""\begin{titlepage}
\centering
\vspace*{1.35in}
{\Huge\bfseries Criminal Networks Behind Hidden Markets\par}
\vspace{0.35in}
{\Large How illicit exchanges are organised, sustained, measured, and challenged\par}
\vfill
{\Large Atul Pandey\par}
\vspace{0.35in}
{\large Research-led nonfiction\par}
{\large First-edition manuscript\par}
\vspace{0.35in}
{\large 22 December 2026\par}
\thispagestyle{plain}
\end{titlepage}"""))

    for heading in ["Copyright", "Disclaimer", "Dedication", "Acknowledgements", "Note on terminology"]:
        body = fm.get(heading, "")
        if not body:
            continue
        if heading == "Acknowledgements" and re.search(r"\b(TODO|TBD|to be added|placeholder)\b", body, re.I):
            body = ("The author acknowledges the researchers, public institutions, "
                    "international organisations, and civil-society bodies whose "
                    "published work and public records informed this research-led "
                    "manuscript. All interpretations and errors remain the author's.")
        parts.append(f"# {heading}\n\n{body}\n")

    preface = load_plain(ROOT / "03_PREFACE" / "PREFACE.md", "Preface")
    intro = load_plain(ROOT / "04_INTRODUCTION" / "INTRODUCTION.md", "Introduction")
    parts.extend([preface, intro])

    # A manual TOC is inserted here so it follows the preface and introduction.
    parts.append(raw_latex(r"\cleardoublepage\tableofcontents\cleardoublepage"))
    parts.append(raw_latex(r"\mainmatter"))

    for start, part_title in PARTS:
        parts.append(raw_latex(r"\part{" + part_title.replace("_", r"\_") + "}"))
        last = 34 if start == 27 else next((s - 1 for s, _ in PARTS if s > start), 34)
        for number in range(start, last + 1):
            title, manuscript, references, count = chapter_source(number)
            audit.append({"chapter": number, "title": title, "main_text_words": count})
            parts.append(f"# Chapter {number}: {title}\n\n{manuscript}\n\n## Chapter references\n\n{references}\n")

    bibliography = load_plain(ROOT / "09_SOURCES" / "ANNOTATED_BIBLIOGRAPHY.md", "Annotated Bibliography")
    glossary = load_plain(ROOT / "10_GLOSSARY" / "GLOSSARY.md", "Glossary")
    parts.append("# Annotated bibliography\n\n" + bibliography + "\n")
    parts.append("# Glossary\n\n" + glossary + "\n")

    total = sum(int(x["main_text_words"]) for x in audit)
    return "\n\n".join(parts), audit, total

def make_index(base_pdf: Path, main_text_start_phrase: str) -> str:
    reader = PdfReader(str(base_pdf))
    page_texts = [(p.extract_text() or "") for p in reader.pages]
    start = None
    for idx, text in enumerate(page_texts):
        if main_text_start_phrase in text:
            start = idx
            break
    if start is None:
        # Fallback: search the first unique chapter-one heading without punctuation.
        for idx, text in enumerate(page_texts):
            if "A Theory of Hidden Markets" in text and "The central question" not in text:
                start = idx
                break
    if start is None:
        raise RuntimeError("Could not locate the first Arabic-numbered chapter page for index generation")

    entries: dict[str, list[int]] = {}
    for term in INDEX_TERMS:
        escaped = re.escape(term)
        rx = re.compile(rf"(?i)(?<!\w){escaped}(?!\w)")
        pages: list[int] = []
        for physical_idx in range(start, len(page_texts)):
            if rx.search(page_texts[physical_idx]):
                # Main matter is reset to Arabic page 1 at the first chapter.
                pages.append(physical_idx - start + 1)
        if pages:
            entries[term] = pages

    buckets: dict[str, list[tuple[str, str]]] = {}
    for term, pages in sorted(entries.items(), key=lambda x: x[0].casefold()):
        page_ranges: list[str] = []
        a = b = pages[0]
        for page in pages[1:]:
            if page == b + 1:
                b = page
            else:
                page_ranges.append(str(a) if a == b else f"{a}–{b}")
                a = b = page
        page_ranges.append(str(a) if a == b else f"{a}–{b}")
        initial = term[0].upper()
        buckets.setdefault(initial, []).append((term.title(), ", ".join(page_ranges)))

    lines = ["# Index", "", "Page references use Arabic folios from the start of the main text."]
    for initial, items in sorted(buckets.items()):
        lines.extend(["", f"**{initial}**", ""])
        for term, refs in items:
            lines.append(f"{term}, {refs}")
    return "\n".join(lines) + "\n"

def pdf_header(path: Path) -> None:
    header = r"""\usepackage{fontspec}
\setmainfont{TeX Gyre Pagella}
\setsansfont{TeX Gyre Heros}
\setmonofont{Latin Modern Mono}
\usepackage{geometry}
\geometry{paperwidth=5.5in,paperheight=8.5in,inner=0.88in,outer=0.72in,top=0.72in,bottom=0.72in}
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
\fancypagestyle{plain}{\fancyhf{}\fancyfoot[C]{\thepage}\renewcommand{\headrulewidth}{0pt}\renewcommand{\footrulewidth}{0pt}}
\setlength{\headheight}{14pt}
\setlength{\parindent}{1.5em}
\setlength{\parskip}{0.25em}
\linespread{1.22}
\clubpenalty=10000
\widowpenalty=10000
\displaywidowpenalty=10000
\emergencystretch=2em
\usepackage{microtype}
\usepackage[hidelinks]{hyperref}
\usepackage{bookmark}
\hypersetup{pdftitle={Criminal Networks Behind Hidden Markets},pdfauthor={Atul Pandey},pdfsubject={Research-led nonfiction on illicit markets and organised crime}}
"""
    path.write_text(header, encoding="utf-8")

def render_pdf(markdown: Path, pdf: Path, header: Path) -> None:
    common = [
        "pandoc", str(markdown), "--from=markdown+raw_tex+smart",
        "--to=latex", "--standalone", "--top-level-division=chapter",
        "--pdf-engine=xelatex", "--variable=documentclass:book",
        "--variable=classoption:oneside", "--variable=fontsize:11.5pt",
        "--variable=linestretch:1.22", f"--include-in-header={header}",
        "--resource-path=.:..", "-o", str(pdf),
    ]
    # Two passes populate the table of contents and bookmarks.
    run(common)
    run(common)

def docx_markdown(base_md: str, index_md: str) -> str:
    title_page = (
        f"# {TITLE}\n\n**{SUBTITLE}**\n\n**{AUTHOR}**\n\n"
        "**First-edition manuscript — 22 December 2026**\n\n"
    )
    # Raw TeX controls are ignored by Word/EPUB writers. Put a readable title
    # block in front and retain the same substantive manuscript and references.
    clean = re.sub(r"(?s)\\frontmatter.*?\\end\{titlepage\}", "", base_md, count=1)
    clean = clean.replace(r"\mainmatter", "").replace(r"\cleardoublepage\tableofcontents\cleardoublepage", "")
    clean = re.sub(r"(?m)^\\part\{(.+?)\}$", r"# \1", clean)
    clean = re.sub(r"(?m)^\\.*$", "", clean)
    return title_page + clean.strip() + "\n\n" + index_md

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default=str(DIST))
    args = parser.parse_args()
    outdir = Path(args.output).resolve()
    outdir.mkdir(parents=True, exist_ok=True)
    BUILD.mkdir(parents=True, exist_ok=True)

    base_md, audit, total = build_base_markdown()
    if len(audit) != 34:
        raise RuntimeError(f"Expected 34 chapters, found {len(audit)}")
    if total < MIN_WORDS:
        raise RuntimeError(f"Main-text word count {total:,} is below {MIN_WORDS:,}")

    base_path = BUILD / "CR-002_BASE.md"
    base_path.write_text(base_md, encoding="utf-8")
    header = BUILD / "print-header.tex"
    pdf_header(header)

    base_pdf = BUILD / "CR-002_BASE.pdf"
    render_pdf(base_path, base_pdf, header)
    index_md = make_index(base_pdf, "Chapter 1: A Theory of Hidden Markets")
    final_md = base_md + "\n\n" + index_md
    manuscript = outdir / "CR-002_COMPLETE_MANUSCRIPT.md"
    manuscript.write_text(final_md, encoding="utf-8")

    final_pdf = outdir / "CR-002_PRINT_INTERIOR.pdf"
    render_pdf(manuscript, final_pdf, header)
    reader = PdfReader(str(final_pdf))
    page_count = len(reader.pages)

    # Verify that the PDF text includes all chapter titles and sample folios.
    pdf_text = "\n".join((p.extract_text() or "") for p in reader.pages)
    title_checks = all(title in pdf_text for title in CHAPTERS)
    folio_checks = sum(1 for p in reader.pages if re.search(r"\b\d+\b", (p.extract_text() or "")))
    min_page_pass = page_count >= MIN_PAGES

    # Editable Word and reflowable EPUB exports use the same assembled content.
    word_source = BUILD / "CR-002_WORD_SOURCE.md"
    word_source.write_text(docx_markdown(base_md, index_md), encoding="utf-8")
    docx = outdir / "CR-002_EDITABLE_MANUSCRIPT.docx"
    epub = outdir / "CR-002_READER_EDITION.epub"
    run(["pandoc", str(word_source), "--from=markdown+smart", "--to=docx", "-o", str(docx)])
    run(["pandoc", str(word_source), "--from=markdown+smart", "--to=epub3", "--metadata", f"title={TITLE}", "--metadata", f"author={AUTHOR}", "-o", str(epub)])

    metrics = {
        "book_id": "CR-002",
        "title": TITLE,
        "author": AUTHOR,
        "build_date": DATE,
        "main_text_words": total,
        "minimum_main_text_words": MIN_WORDS,
        "word_count_pass": total >= MIN_WORDS,
        "margin_above_minimum": total - MIN_WORDS,
        "working_target_words": 165000,
        "working_target_remaining": max(0, 165000 - total),
        "planned_chapters": 34,
        "substantive_draft_chapters": len(audit),
        "independently_reviewed_chapters": 0,
        "pdf_pages": page_count,
        "minimum_pdf_pages": MIN_PAGES,
        "page_count_pass": min_page_pass,
        "all_chapter_titles_found_in_pdf": title_checks,
        "pages_with_extractable_numeric_text": folio_checks,
        "index_entries": index_md.count("\n") - 3,
        "outputs": [p.name for p in [final_pdf, docx, epub, manuscript]],
        "release_status": "First-draft production package; independent editorial, legal, rights, and printer-proof gates remain open",
        "chapters": audit,
    }
    (outdir / "CR-002_BUILD_METRICS.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    report = f"""# CR-002 Build Report

- Main-text words: **{total:,}** (minimum {MIN_WORDS:,}; margin {total-MIN_WORDS:,})
- Chapters: **34 substantive first drafts**
- PDF pages: **{page_count}** (minimum {MIN_PAGES}; {'PASS' if min_page_pass else 'NOT YET MET'})
- All chapter titles found in PDF text: **{title_checks}**
- Pages with extractable numeric text: **{folio_checks}**
- Index terms generated: **{metrics['index_entries']}**
- Reviewed chapters: **0**
- Publication-ready: **No**

The PDF, DOCX, EPUB, assembled Markdown, and machine-readable metrics are build outputs. This report does not certify independent fact-checking, legal review, permissions, copy-editing, proofreading, or a physical printer proof.
"""
    (outdir / "CR-002_BUILD_REPORT.md").write_text(report, encoding="utf-8")
    print(report)
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"BUILD FAILED: {exc}", file=sys.stderr)
        raise
