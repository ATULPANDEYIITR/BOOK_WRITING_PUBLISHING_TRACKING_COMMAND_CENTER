# Print specification

**Book:** The Architecture of an Unsolved Murder  
**Author:** Atul Pandey  
**Book ID:** CR-001

## Proposed interior

| Element | Specification |
|---|---|
| Trim size | 5.5 × 8.5 inches |
| Interior | Black and white text; grayscale-compatible diagrams |
| Body typeface | TeX Gyre Pagella |
| Body size | 10 pt |
| Leading | 1.12 |
| Inner margin | 0.78 in plus 0.10 in binding allowance |
| Outer margin | 0.62 in |
| Top margin | 0.72 in |
| Bottom margin | 0.78 in |
| Chapter starts | New page |
| Page numbering | Centered footer, all pages including title and chapter-opening pages |
| Contents | Generated from manuscript headings during typesetting |
| Figures | Original SVG source, rasterized at high resolution during build |
| Output formats | PDF for print review; EPUB for digital review |

## Pagination

The earlier proof contained 116 pages and did not meet the required length. It is superseded. The revised book must contain at least **150,000 narrative words and 500 interior pages**. The working target is 160,000 narrative words to provide a buffer. The release build will enforce both thresholds against the assembled manuscript and rendered PDF. Any proof below either threshold is rejected.

The final cover's spine width must be calculated by the chosen printer from the approved interior PDF and paper stock. Do not use the current SVG as a print-ready full-wrap cover without adding bleed, spine, barcode, and printer-specific safe areas.

## Page-numbering rule

The LaTeX header defines a centered page number in the footer and applies the same style to normal and chapter-opening pages. The first page is numbered. Any later change to the typesetting template must preserve this requirement.

## Preflight requirements

- Confirm final trim size with the printer.
- Confirm paper stock, binding, bleed, gutter, and cover-template dimensions.
- Verify embedded fonts and image resolution.
- Check every page for widows, orphans, broken figures, and blank pages.
- Reconcile the final table of contents with actual pagination.
- Confirm ISBN, publisher/imprint, copyright data, and legal deposit requirements before release.
- Approve a physical proof before authorising a print run.


## Current manuscript audit

- Narrative words: **160,261**.
- Narrative chapters: **28 of 28**.
- Shortest chapter: **5,031 words**.
- Chapter minimum: **4,500 words**.
- Narrative minimum: **150,000 words**.
- Working narrative target: **160,000 words**.
- Interior page requirement: **500 pages minimum**.
- Actual PDF page count: **533** (GitHub Actions build).

The narrative and print-page gates have passed on the generated PDF. Footer page numbers were verified by text extraction on all 534 pages. Sampled rendered pages were visually inspected. A full-page-by-page proofread and printer-specific prepress approval remain outstanding.
