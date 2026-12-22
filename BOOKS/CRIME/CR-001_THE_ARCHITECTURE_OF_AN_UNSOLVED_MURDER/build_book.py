from __future__ import annotations

import math
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
CHAPTERS = ROOT / "05_CHAPTERS"
WORD_RE = re.compile(r"\b[\w'-]+\b", re.UNICODE)
EXPECTED_CHAPTERS = 28
TARGET_WORDS = 160000
MIN_NARRATIVE_WORDS = 150000
MIN_PRINT_PAGES = 500
MIN_CHAPTER_WORDS = 4500


def word_count(text: str) -> int:
    return len(WORD_RE.findall(text))


def read_text(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"Required book source is missing: {path}")
    return path.read_text(encoding="utf-8")


def extract_chapter(path: Path) -> tuple[str, str, int]:
    text = read_text(path)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    if not title_match:
        raise ValueError(f"Chapter title not found: {path}")
    if "## Manuscript" not in text:
        raise ValueError(f"Manuscript section not found: {path}")
    body = text.split("## Manuscript", 1)[1]
    body = re.split(r"^---\s*$", body, maxsplit=1, flags=re.MULTILINE)[0].strip()
    count = word_count(body)
    if count < MIN_CHAPTER_WORDS:
        raise ValueError(
            f"Chapter is below the full-length minimum ({count} words; requires at least {MIN_CHAPTER_WORDS}): {path}"
        )
    return title_match.group(1).strip(), body, count


def render_svg(svg_path: Path, output_path: Path, width: int) -> None:
    tool = shutil.which("rsvg-convert")
    if not tool:
        raise RuntimeError("rsvg-convert is required. Install librsvg2-bin.")
    subprocess.run(
        [tool, "-f", "png", "-o", str(output_path), "-w", str(width), str(svg_path)],
        check=True,
    )


def write_manuscript() -> tuple[Path, int, list[tuple[str, int]]]:
    chapter_paths = sorted(CHAPTERS.glob("CHAPTER_*/CHAPTER_*.md"))
    if len(chapter_paths) != EXPECTED_CHAPTERS:
        raise ValueError(
            f"Expected {EXPECTED_CHAPTERS} chapter files, found {len(chapter_paths)}."
        )

    chapter_data = [extract_chapter(path) for path in chapter_paths]
    narrative_words = sum(row[2] for row in chapter_data)
    if narrative_words < MIN_NARRATIVE_WORDS:
        raise ValueError(
            f"Narrative word gate failed: {narrative_words:,} words; requires at least {MIN_NARRATIVE_WORDS:,}."
        )

    if narrative_words < TARGET_WORDS:
        raise ValueError(
            f"Working narrative target failed: {narrative_words:,} words; target is {TARGET_WORDS:,}."
        )


    cover_svg = ROOT / "07_TABLES_AND_FIGURES" / "FIGURES" / "cover.svg"
    plan_svg = ROOT / "07_TABLES_AND_FIGURES" / "FIGURES" / "kesar-house-plan.svg"
    cover_png = DIST / "cover.png"
    cover_figure_png = ROOT / "07_TABLES_AND_FIGURES" / "FIGURES" / "cover.png"
    plan_png = ROOT / "07_TABLES_AND_FIGURES" / "FIGURES" / "kesar-house-plan.png"
    render_svg(cover_svg, cover_png, 1650)
    shutil.copyfile(cover_png, cover_figure_png)
    render_svg(plan_svg, plan_png, 1800)

    front = read_text(ROOT / "01_FRONT_MATTER" / "FRONT_MATTER.md")
    copyright_start = front.find("## Copyright")
    if copyright_start < 0:
        raise ValueError("Copyright section is missing from front matter.")
    front = front[copyright_start:]
    front = re.sub(r"^## Copyright", "# Copyright", front, count=1, flags=re.MULTILINE)

    # Keep standard front-matter elements on distinct, deliberately numbered pages.
    for heading in ("Dedication", "Epigraph", "Reading note"):
        front = front.replace(
            f"## {heading}",
            f"\\newpage\n\n## {heading}",
            1,
        )

    preface = read_text(ROOT / "03_PREFACE" / "PREFACE.md")
    introduction = read_text(ROOT / "04_INTRODUCTION" / "INTRODUCTION.md")
    figure_notes = read_text(ROOT / "07_TABLES_AND_FIGURES" / "FIGURE_NOTES.md")
    figure_notes = figure_notes.replace(
        "FIGURES/kesar-house-plan.png",
        "07_TABLES_AND_FIGURES/FIGURES/kesar-house-plan.png",
    )
    bibliography = read_text(ROOT / "09_SOURCES" / "ANNOTATED_BIBLIOGRAPHY.md")
    glossary = read_text(ROOT / "10_GLOSSARY" / "GLOSSARY.md")

    parts = [
        r"\newpage",
        front,
        r"\newpage",
        preface,
        r"\newpage",
        r"\tableofcontents",
        r"\newpage",
        introduction,
        r"\newpage",
    ]

    chapter_titles = []
    chapter_metrics = []
    part_headings = {
        1: "Part I: The room",
        8: "Part II: The record",
        15: "Part III: The architecture of silence",
        22: "Part IV: The unfinished case",
    }
    for index, (title, body, count) in enumerate(chapter_data, start=1):
        chapter_titles.append(title)
        chapter_metrics.append((title, count))
        if index > 1:
            parts.append(r"\newpage")
        if index in part_headings:
            parts.append(f"# {part_headings[index]}")
        parts.append(f"## {title}\n\n{body}")

    parts.extend([
        r"\newpage",
        figure_notes,
        r"\newpage",
        bibliography,
        r"\newpage",
        r"\small",
        glossary,
    ])

    manuscript = "\n\n".join(parts).strip() + "\n"
    output = DIST / "MANUSCRIPT.md"
    output.write_text(manuscript, encoding="utf-8")
    return output, narrative_words, chapter_metrics



def verify_page_numbers(pdf_path: str, expected_pages: int) -> int:
    pdftotext = shutil.which("pdftotext")
    if not pdftotext:
        raise RuntimeError("pdftotext is required to verify page numbers.")
    extracted = subprocess.run(
        [pdftotext, "-layout", pdf_path, "-"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    pages = extracted.split("\\f")
    if pages and not pages[-1].strip():
        pages.pop()
    if len(pages) != expected_pages:
        raise ValueError(
            f"Page-number audit found {len(pages)} text pages; PDF metadata reports {expected_pages}."
        )
    for page_number, page in enumerate(pages, start=1):
        visible_lines = [line.strip() for line in page.splitlines() if line.strip()]
        if not visible_lines or visible_lines[-1] != str(page_number):
            raise ValueError(
                f"Page number missing or misplaced on PDF page {page_number}."
            )
    return len(pages)


def run_build(manuscript: Path) -> tuple[int | None, str]:
    pandoc = shutil.which("pandoc")
    xelatex = shutil.which("xelatex")
    if not pandoc or not xelatex:
        raise RuntimeError("Pandoc and XeLaTeX are required for print output.")

    pdf_path = DIST / "BOOK.pdf"
    epub_path = DIST / "BOOK.epub"
    header = ROOT / "11_PUBLISHING" / "print-header.tex"
    geometry = (
        "paperwidth=5.5in,paperheight=8.5in,inner=0.78in,outer=0.62in,"
        "top=0.72in,bottom=0.78in,bindingoffset=0.10in"
    )

    common = [
        pandoc,
        str(manuscript),
        "--from=markdown+raw_tex+smart",
        "--standalone",
        "--metadata=title:The Architecture of an Unsolved Murder",
        "--metadata=author:Atul Pandey",
        "--resource-path=.",
    ]

    pdf_command = common + [
        "--pdf-engine=xelatex",
        f"--include-in-header={header}",
        f"--variable=geometry:{geometry}",
        "--variable=fontsize:10pt",
        "--variable=mainfont:TeX Gyre Pagella",
        "--variable=linestretch:1.12",
        "-o",
        str(pdf_path),
    ]
    subprocess.run(pdf_command, cwd=ROOT, check=True)

    epub_command = common + [
        "--toc",
        "--toc-depth=2",
        "--epub-cover-image=dist/cover.png",
        "-o",
        str(epub_path),
    ]
    subprocess.run(epub_command, cwd=ROOT, check=True)

    pages = None
    pdfinfo = shutil.which("pdfinfo")
    if pdfinfo:
        info = subprocess.run(
            [pdfinfo, str(pdf_path)],
            check=True,
            capture_output=True,
            text=True,
        ).stdout
        match = re.search(r"^Pages:\s+(\d+)", info, re.MULTILINE)
        if match:
            pages = int(match.group(1))
    return pages, str(pdf_path)


def main() -> None:
    DIST.mkdir(parents=True, exist_ok=True)
    manuscript, narrative_words, chapter_metrics = write_manuscript()
    pages, pdf_path = run_build(manuscript)
    if pages is None:
        raise RuntimeError("PDF page count could not be verified; release gate failed.")
    if pages < MIN_PRINT_PAGES:
        raise ValueError(
            f"Print page gate failed: {pages} pages; requires at least {MIN_PRINT_PAGES}."
        )
    verified_page_numbers = verify_page_numbers(pdf_path, pages)

    whole_book_words = word_count(manuscript.read_text(encoding="utf-8"))
    estimated_pages = math.ceil(whole_book_words / 250) + math.ceil(EXPECTED_CHAPTERS * 0.4) + 12
    page_value = str(pages) if pages is not None else f"Approximately {estimated_pages} (estimate only; PDF pagination unavailable)"

    report = [
        "# CR-001 build metrics",
        "",
        "**Title:** The Architecture of an Unsolved Murder",
        "**Author:** Atul Pandey",
        "**Build date:** Generated by GitHub Actions at build time",
        "",
        "## Measured manuscript",
        "",
        f"- Narrative word count: **{narrative_words:,}** (minimum required: {MIN_NARRATIVE_WORDS:,})",
        f"- Whole assembled manuscript word count (including front and back matter): **{whole_book_words:,}**",
        f"- Chapters: **{len(chapter_metrics)} of {EXPECTED_CHAPTERS}**",
        f"- Print PDF pages: **{page_value}** (minimum required: {MIN_PRINT_PAGES})",
        f"- PDF: {pdf_path}",
        f"- Page numbers: centered footer; verified on all {verified_page_numbers:,} pages, including title and chapter-opening pages.",
        "- Interior body type: TeX Gyre Pagella, 10 pt; line spacing 1.12.",
        "- Full-length release gates: each chapter at least 4,500 words; narrative at least 150,000 words; print PDF at least 500 pages.",
        "",
        "## Chapter word counts",
        "",
        "| Chapter | Words |",
        "|---|---:|",
    ]
    report.extend(f"| {title} | {count:,} |" for title, count in chapter_metrics)
    report.extend([
        "",
        "## Editorial and release status",
        "",
        "This is a manuscript build, not proof of publication readiness. Independent copyediting, proofreading against the final PDF, legal-reference verification, ISBN assignment, printer-specific cover preparation, and a physical proof remain required.",
        "",
    ])
    (DIST / "BOOK_METRICS.md").write_text("\n".join(report), encoding="utf-8")
    print(f"Narrative words: {narrative_words:,}")
    print(f"Print pages: {page_value}")
    print(f"Page numbers verified: {verified_page_numbers:,}/{pages:,}")
    print(f"PDF created: {pdf_path}")
    print(f"EPUB created: {DIST / 'BOOK.epub'}")


if __name__ == "__main__":
    main()
