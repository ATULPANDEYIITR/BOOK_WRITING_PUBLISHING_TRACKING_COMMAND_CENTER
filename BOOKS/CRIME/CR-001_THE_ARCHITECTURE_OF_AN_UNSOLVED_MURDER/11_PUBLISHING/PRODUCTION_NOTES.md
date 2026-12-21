# Production notes

## Current state

The 28-chapter narrative draft is assembled in separate chapter files. The front matter, preface, introduction, original diagrams, research notes, bibliography, and glossary are maintained as source files. The repository contains a build script and a GitHub Actions workflow that compile the sources into a PDF and EPUB and publish them as workflow artifacts.

## Important publishing limitations

This repository commit does not assign an ISBN, publisher, imprint, release date, or retail price. These details must not be invented. The vector cover art is a front-cover concept, not a printer-approved full-wrap cover. The final spine and bleed dimensions depend on the actual page count, paper, binding, and printer template.

The previous narrative was 25,496 words and 116 pages, which did not meet the author's explicit minimum. That proof is superseded. All 28 chapters are being rewritten and expanded. The hard release requirements are at least 150,000 narrative words and at least 500 interior pages. The working narrative target is 160,000 words. The build must reject any PDF under 500 pages or manuscript under 150,000 words.

## Editorial status

The author requested a print-ready manuscript. The repository contains a structured first draft and a repeatable typesetting process, but no automated build can certify literary quality or replace a professional editorial review. Before commercial publication, arrange an independent copyedit, continuity review, proofread of the final PDF, fact-check of legal references, and physical print proof. Correct any issues found and rebuild the PDF and EPUB.

## Build

Run the GitHub Actions workflow named **Build CR-001 Print Package**, or run the build script in an environment with Pandoc, XeLaTeX, Poppler utilities, and librsvg installed. The artifact includes the assembled manuscript, print PDF, EPUB, and metrics report.

## Rights and originality

The story's city, characters, events, records, and crime are original fictional creations. Public research references are listed in the annotated bibliography. Do not describe the fictional events as a real case. Any quotations added in later revisions must be checked for copyright and attribution.
