# The Architecture of an Unsolved Murder

**Author:** Atul Pandey  
**Book ID:** CR-001  
**Category:** Crime fiction  
**Edition:** First manuscript edition, 2026  
**Status:** Full-length expansion in progress; the earlier 25,496-word proof is superseded and does not meet the required minimum

## Book at a glance

| Measure | Current value |
|---|---:|
| Narrative chapters | 28 / 28 |
| Previous narrative word count | 25,496 (below requirement) |
| Revised minimum narrative words | 150,000 |
| Working narrative target | 160,000 |

| Previous proof PDF | 116 pages (below requirement) |
| Required minimum interior | 500 pages |
| Page size | 5.5 × 8.5 inches |
| ISBN | To be assigned |
| Publisher/imprint | To be selected |

The narrative word count is the count of text inside each chapter's Manuscript section, excluding chapter metadata and production notes. The earlier 116-page proof is retained only as a baseline and is not an acceptable final edition. The manuscript is being expanded and all 28 chapters will be rewritten to meet at least 150,000 narrative words. The release build will fail its quality gate unless the final PDF contains at least 500 pages.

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
- 11_PUBLISHING: metadata, print specifications, typesetting configuration and build notes.
- build_book.py: compiles the manuscript, PDF, EPUB and metrics report.
- dist/: generated outputs, produced in the GitHub Actions workflow.

## Plot and structure

The novel is divided into four narrative movements: The Room, The Record, The Architecture of Silence, and The Unfinished Case. Its central method is to distinguish observation, recollection, inference, and proof. The ending remains unresolved by design; a strong inference is not presented as a judicial finding.

## Build the print package

Open the repository's Actions tab and run **Build CR-001 Print Package**, or push a change under this book folder. The workflow creates:

- BOOK.pdf: 5.5 × 8.5 inch interior PDF with page numbers in the footer on every page.
- BOOK.epub: digital reading edition with navigable contents.
- MANUSCRIPT.md: assembled reader-facing manuscript.
- BOOK_METRICS.md: measured narrative word count, assembled word count, chapter-level counts, and exact PDF page count.

The workflow artifact is named CR-001-print-package and is retained for 30 days.

## Editorial and publication status

The draft has not undergone a professional independent copyedit or proofread. The PDF build can verify file generation and pagination; it cannot certify that the book is free of editorial errors. Before commercial printing, obtain an independent copyedit, continuity review, proofread of the final PDF, legal-reference check, ISBN, publisher metadata, printer-specific cover template, and physical proof.

## Research policy

Official guidance and public academic sources inform general principles of documentation, evidence continuity, forensic limitations, digital evidence, and eyewitness identification. See 09_SOURCES/ANNOTATED_BIBLIOGRAPHY.md. Research references do not turn the fictional case into a real one or substitute for legal advice.
