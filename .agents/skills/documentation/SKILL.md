---
name: documentation
description: Export the requirements catalog and traceability matrix of a Sencif project in Markdown, CSV and PDF. Use when requesting a requirements report, documented coverage, pending tasks or evidence of implementation and verification from the project's version-controlled documents.
---

# Export Sencif requirements and traceability

1. Identify the project root and read applicable `AGENTS.md` and `.agents/index.md`. Apply the project's current paths and conventions. If several projects are candidates, resolve the appropriate one before mixing their documents. By default, cover all iterations and requirements. Apply any filter requested by the user and state it in the report.
   Resolve the report language using the project documentation language rule in `.agents/index.md`; if used standalone, prefer an explicit user choice, then existing project documents, then the user's language. Prepare report prose and status labels in that language, without changing source identifiers, paths or the meaning of evidence.

2. Read `.agents/project-definition.md` and any normative catalog it references. Inventory requirement declarations with ID, title, text and source. In a repository, use `git ls-files` to locate version-controlled documents and read their working copies. If a specific revision is requested, read all documents and check references in that revision. A copy supplied by the user may also be used, declaring its limitations.
3. Cross-reference the intention catalog documents with the relevant `*.plan.md`, `*.tasks.md` and `*.validation.md`. Consult `code-map.md` as an auxiliary index if present. Follow the [extraction guide and exporter contract](references/report-model.md). Derive relationships and statuses from explicit document references. Retain requirements without traces, incomplete branches and unchecked tasks.
4. Prepare a temporary UTF-8 JSON file with the cross-checked matrix. A passed test establishes only the criterion and conditions recorded in its evidence. Record discrepancies, broken links and missing sources at the corresponding scope. If the requirements catalog is missing, report the blocker instead of presenting the result as complete.
5. Run the included exporter. Use actual absolute paths for the script, JSON, root and output directory. Generate Markdown, CSV and PDF by default. Pass `--formats` if the user selects a subset.

   ```bash
   python3 /path/to/scripts/export_report.py /path/model.json \
     --project-root /path/project --out /path/output
   ```

   Supply all `labels` and `field_labels` in the JSON model in the resolved report language, including the output filename stem. The exporter validates the label maps and renders the supplied text; it does not translate or select a language. Use the same language for report content, status labels and headings.

   For PDF, use an interpreter with ReportLab available, for example `CODEX_PRIMARY_RUNTIME_PYTHON` if present. For scripts not covered by the default PDF fonts, use compatible TrueType fonts via `--font` and `--bold-font` and inspect the rendered PDF. For writing systems needing shaping, bidirectional layout or unsupported fonts, use a compatible PDF generator with the same model and verify equivalence. Do not deliver unreadable glyphs. If PDF remains unavailable, run the exporter for the other requested formats and state the limitation.

6. Check that the outputs contain the same requirements, rows and statuses. Review Markdown links from their final location, CSV using a CSV reader and PDF readability through a rendered view when available. Deliver the files and mention documentary limitations affecting interpretation of the report.

Keep consultation of project documents read-only. Generate only requested reports. The export reflects recorded evidence and does not run tests or change plans, tasks, validations or code maps.
