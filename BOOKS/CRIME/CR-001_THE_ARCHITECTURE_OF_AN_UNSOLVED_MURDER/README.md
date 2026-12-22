# The Architecture of an Unsolved Murder

**Author:** Atul Pandey  
**Book ID:** CR-001  
**Category:** Crime fiction  
**Edition:** First full-length manuscript edition, 2026  
**Status:** Full-length narrative and PDF page gates passed; interior PDF built and sampled for visual QA

## Book at a glance

| Measure | Verified value |
|---|---:|
| Narrative chapters | 28 / 28 |
| Narrative word count | 160,261 |
| Minimum narrative requirement | 150,000 |
| Working narrative target | 160,000 |
| Shortest chapter | 5,031 words |
| Minimum chapter requirement | 4,500 words |
| Required print interior | 500 pages minimum |
| Verified PDF page count | 534 |
| Page size | 5.5 × 8.5 inches, proposed |
| ISBN | To be assigned |
| Publisher/imprint | To be selected |

The narrative word count includes only the text inside each chapter's Manuscript section. It excludes front matter, back matter, chapter metadata, and production notes. The former 25,496-word, 116-page proof is superseded and is not the current manuscript.

## Premise

In the fictional city of Vardhigarh, municipal archivist Devendra Malik is found dead in Room Seventeen of Kesar House. The original investigation treats the room as locked from within. Eighteen years later, conservation architect Ira Rahman measures the building before its proposed demolition and finds a concealed records-return passage missing from the official plans. The discovery reopens questions about a missing register, a disputed compensation scheme, and the silence of her late father.

The story is entirely fictional. It does not retell an identifiable real murder.

## Contents and production files

- 01_FRONT_MATTER: title page, copyright, dedication, epigraph and reading note.
- 02_TABLE_OF_CONTENTS: chapter order and production contents.
- 03_PREFACE: author's preface.
- 04_INTRODUCTION: reader-facing introduction.
- 05_CHAPTERS: 28 individual manuscript chapters.
- 06_CASE_STUDIES: fictional continuity and character notes.
- 07_TABLES_AND_FIGURES: original cover concept, circulation diagram, chronology and evidence-status tables.
- 08_RESEARCH_NOTES: research dossier and chapter research mapping.
- 09_SOURCES: annotated bibliography.
- 10_GLOSSARY: key terms used in the story.
- 11_PUBLISHING: metadata, print specifications, typesetting configuration, QA and build notes.
- 12_EDITORIAL: editorial style sheet and continuity conventions.
- build_book.py: compiles the manuscript, PDF, EPUB and metrics report.
- dist/: generated outputs, produced in the GitHub Actions workflow.

## Plot and structure

The novel is divided into four narrative movements: The Room, The Record, The Architecture of Silence, and The Unfinished Case. Its central method is to distinguish observation, recollection, inference, and proof. The ending remains unresolved by design; a strong inference is not presented as a judicial finding.

## Build the print package

The GitHub Actions workflow is named **Build CR-001 Print Package**. A push to the main branch that changes this book folder triggers the build. The workflow creates:

- BOOK.pdf: proposed 5.5 × 8.5 inch interior PDF with centered footer page numbers on every page.
- BOOK.epub: digital reading edition with navigable contents.
- MANUSCRIPT.md: assembled reader-facing manuscript.
- BOOK_METRICS.md: measured narrative word count, whole-manuscript count, chapter-level counts, and exact PDF page count.

The workflow artifact is named CR-001-print-package and is retained for 30 days. The build rejects a manuscript below 150,000 narrative words, a chapter below 4,500 words, or a PDF below 500 pages.

## Editorial and publication status

The full-length narrative and chapter word-count gates have passed. The PDF build reports 534 pages. Page-number extraction verified 534/534 pages. Representative opening, chapter, figure, table, bibliography, and glossary pages were rendered and inspected. The manuscript has not undergone an independent literary copyedit or full-page-by-page proofread. Before commercial printing, complete an independent copyedit, continuity review, proofread of the final PDF, legal-reference review, ISBN and publisher metadata, printer-specific full-wrap cover, and physical proof.

## Research policy

Official guidance and public academic sources inform general principles of documentation, evidence continuity, forensic limitations, digital evidence, archival practice, architectural conservation, and eyewitness identification. See 09_SOURCES/ANNOTATED_BIBLIOGRAPHY.md. Research references do not turn the fictional case into a real one or substitute for legal advice.
