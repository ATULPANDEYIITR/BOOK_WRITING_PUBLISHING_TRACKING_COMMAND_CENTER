# Production notes

## Current state

The 28-chapter narrative contains 160,261 words, measured from the content within the chapter Manuscript sections. Every chapter exceeds 4,500 words; the shortest chapter contains 5,031 words. The narrative minimum of 150,000 words and the 160,000-word working target have been met.

The repository contains the front matter, preface, introduction, 28 chapters, original SVG diagrams, research notes, annotated bibliography, glossary, metadata, and a repeatable typesetting process. The GitHub Actions build produced a 533-page PDF. PDF text extraction confirmed page numbers on all 533 pages, and representative pages were rendered and inspected.

## Print and publication limitations

The proposed interior trim is 5.5 × 8.5 inches, using TeX Gyre Pagella at 10 pt, 1.12 line spacing, and centered footer page numbers. The build must reject any chapter below 4,500 words, narrative below 150,000 words, or PDF below 500 pages.

This repository commit does not assign an ISBN, publisher, imprint, release date, or retail price. These details must not be invented. The vector cover art is a front-cover concept, not a printer-approved full-wrap cover. The final spine and bleed dimensions depend on the actual page count, paper, binding, and printer template.

## Editorial status

The full-length manuscript gates have passed, but automated typesetting does not certify literary quality or prove that the text needs no editing. Before commercial publication, arrange an independent literary copyedit, continuity review, proofread of the final PDF, final legal-reference verification, ISBN assignment, printer-specific cover preparation, and physical print proof. Correct any issues found and rebuild the PDF and EPUB.

## Build

The GitHub Actions workflow is named **Build CR-001 Print Package**. It runs on a push to main that changes this book folder, or by manual workflow dispatch in the GitHub Actions interface. It compiles the manuscript into PDF and EPUB and creates a metrics report. The workflow artifact includes the manuscript, PDF, EPUB, metrics, and cover image.

The PDF contains 534 pages. The exact count is read from the generated PDF using pdfinfo; the build also extracts each page and fails unless its final non-empty line is that page's own number.

## Rights and originality

The story's city, characters, events, records, and crime are original fictional creations. Public research references are listed in the annotated bibliography. The fictional events must not be described as a real case. Any quotations added in later revisions must be checked for copyright and attribution.
