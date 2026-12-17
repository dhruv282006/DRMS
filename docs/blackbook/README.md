# DRMS Group 54 blackbook

The current revised submission is **DRMS_Group_54_Blackbook_Report_Concise.docx**, with a matching **DRMS_Group_54_Blackbook_Report_Concise.pdf**. The original longer report is preserved under its original filename.

The concise edition reduces the user-supplied 78-page `Downloads/DRMS_Group_54_Blackbook_Report (1).pdf` to **49 pages**, including the added ICETMOMTM conference certificate and three signed review/evaluation images. It retains all eight chapters, 21 figures and 23 tables, reduces repeated prose and duplicate illustrations, and regenerates the chapter/section index, figure list and table list. The abstract is included in the index. Body text remains Times New Roman 12 pt, justified, with 1.5 line spacing. `validation_concise.json` records verification of all 100 generated index/list entries against the PDF's printed page numbers, with no errors.

Rebuild the concise DOCX with `python docs/blackbook/build_concise_report.py`. Export matching fields and PDF on Windows using `powershell.exe -NoProfile -ExecutionPolicy Bypass -File docs/blackbook/render_word.ps1 -FileName DRMS_Group_54_Blackbook_Report_Concise.docx`. Run `validate_concise_report.py` to inspect the PDF and produce contact sheets. PDF validation requires PyMuPDF; version 1.26.6 was used. The four supporting images are preserved as extracted original payloads in `assets/appendix_*`.

The notes below describe the original longer edition and its source evidence. The concise edition supersedes its statements that conference evidence and review sheets had not yet been supplied.

Prepared using the supplied VESIT Capstone Project–II template and DRMS research manuscript, the current repository, and local verification performed on 19 November 2026. The report includes the supplied Group 54 student and mentor details, all eight chapters, 30 numbered figures, 27 numbered tables, original application screenshots, implementation workflows, attributed research figures, references and an evidence appendix. Body formatting follows Times New Roman 12 pt, justified, with 1.5 line spacing; heading levels use 20/16/14 pt.

The manuscript's Assam study and the current React/FastAPI implementation are described separately. Research metric discrepancies are disclosed. The current model is not assigned a fabricated accuracy score. Local checks passed 23/23; the frontend production build completed with a bundle-size warning.

## Before submission

- Obtain authorized signatures, dates and institutional assessment entries.
- Attach issued publication/presentation evidence if applicable; the supplied manuscript alone does not establish publication.
- Attach the required plagiarism/AI-content reports and Progress Review Sheets 1 and 2.
- Add competition/industry certificates only if applicable, and insert the department-approved video link.
- After editing the Word document, update its contents, figure list and table list.

## Rebuild or inspect

`report_content.md` contains the chapter text. `build_report.py` rebuilds the DOCX using python-docx and Pillow. On Windows with Microsoft Word installed, `render_word.ps1` updates fields and exports the PDF through a dedicated hidden instance. `validate_report.py` checks the exported PDF and creates contact sheets in `preview`.

`collect_evidence.py` exercises the repository using its installed backend dependencies. It disables provider keys only inside its own process and does not retrain or replace the model. `evidence.json` records test results, timings and data counts. `make_assets.py` generates diagrams and extracts the supplied paper figures; it additionally needs matplotlib and PyMuPDF. `capture_ui.py` needs Playwright and Microsoft Edge and expects the local frontend and isolated backend preview to be running.

Original input PDFs are preserved in the parent `docs` directory. `sources/figure_manifest.json` maps extracted images to the research paper. `sources/runtime_snapshots.json` and `sources/ui_capture.json` document the verification context.
