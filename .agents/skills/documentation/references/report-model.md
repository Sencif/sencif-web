# Traceability extraction

| Data | Source |
| --- | --- |
| Requirement and target scope | Declaration in `project-definition.md` or the normative catalog referenced by the project. |
| Intention and requested scope | Intention document. Preserve its name and documentary identifier if present. |
| Planned scope and requirement relationships | `*.plan.md`, using use cases and explicit references. Distinguish functional coverage from a mention as regression or reference. |
| Task and status | Plan relationship and checkbox in `*.tasks.md`. Preserve all use cases explicitly linked to a task. |
| Implementation evidence | Files and symbols recorded for the task. Cross-check references against their paths and use the cumulative map for support. |
| Verification evidence | Criterion, test, result and scope recorded in `*.validation.md` or evidence linked by it. |

- Recognize requirement declarations in headings, emphasized text, tables or lists, according to the project. Exclude mere mentions when inventorying requirements.
- Identify use cases and tasks in the context of their intention, iteration and source file. Preserve original IDs even if the same local ID appears across iterations. Resolve relative links from the documents containing them. Preserve the anchor when verifiable. Omit hyperlinks that cannot be resolved and record the textual reference in notes.
- Use `Completed` for checked tasks, `Pending` for unchecked tasks, `No record` for planned tasks without tracking entries, and `Not applicable` for branches without a task. If documents contradict each other, show the recorded status and describe the discrepancy.
- For verification, distinguish `Passed`, `Failed`, `Not run`, `Partial`, `No evidence` and `Not applicable`. Use `Partial` for a documented mix of checks, detailing their statuses; use `No evidence` when a document is absent or does not attribute the result to that branch. If evidence applies to the use case as a whole, say so rather than presenting it as individual proof for each task.
- Include one row per explicit requirement–intention–iteration–use case–task relationship, grouping corresponding files, symbols and criteria in that row. Preserve branches ending before a task and requirements with no branch. Do not duplicate a relationship because of multiple files or tests.
- Indicate which parts or variants of the requirement were outside scope when sources allow identification. Attribute every result to the documented scenario, check type and environment. Where appropriate, distinguish compilation, execution and visual checks per platform.
- For an intention or iteration filter, include only relationships within scope. If the user also requests the complete catalog, indicate which requirements lack traces within the filtered scope. Treat a search without matches as an empty result and describe the filter.

# Exporter model

The top-level object contains `project` (name), `scope` (scope, including the filter or revision if applicable), `rows` (list), `labels` (report labels) and `field_labels` (column labels). Each row uses the following keys. Values are text except `sources`, which is a list of paths. Leave nonapplicable fields empty.

| Key | Content |
| --- | --- |
| `requirement_id`, `requirement_title`, `requirement_text` | ID, title and normative text. Keep the same record across its rows. |
| `requirement_source` | Path to the requirement. |
| `iteration`, `intention` | Iteration name and intention ID or name. |
| `use_case_id`, `use_case_title` | Use case ID and title. |
| `task_id`, `task_title`, `task_status` | Task ID, title and documented status. |
| `implementation` | Documented implemented scope, relevant files and symbols. |
| `verification_status`, `verification` | Verification status and evidence with the criterion and scope it establishes. |
| `notes` | Missing requested or planned scope, reasons for pending tasks, discrepancies or gaps in evidence. |
| `sources` | Paths to the row's sources, excluding the requirement source already in `requirement_source`. |

Use POSIX paths relative to the project root with an optional `#anchor` fragment. Use existing paths for links. In CSV and PDF, paths are expressed relative to the root. The exporter constructs Markdown links relative to the output directory. To preserve navigation when moving Markdown, maintain its relative position within the project copy or export it to the final location. Sort rows by requirement, iteration, intention, use case and task, retaining unassigned elements without losing their identity.

The status strings above are semantic reference values. Write their equivalents in the resolved report language, consistently across rows, and preserve technical IDs. JSON keys are language-independent; translate values, never keys.

## Label maps (required)

The agent supplies every visible label in the requested language. `labels` must contain exactly these keys: `title`, `filename` (stem without extension, letters/digits/underscores/hyphens only), `project`, `scope`, `requirements`, `rows`, `no_task`, `no_trace`, `empty`, `page`. `field_labels` must contain one label for every row key in the table above (16 keys, including `sources`). Both maps require nonempty single-line strings. Their JSON order does not matter. Keep filenames portable and use the same stem across formats. For example, a French report can supply `"title": "Matrice de traçabilité"`, `"filename": "matrice-tracabilite"` and `"requirement_id": "ID de l’exigence"` in the respective maps. These are examples, not a partial model to pass to the exporter. The exporter uses the supplied labels without translating them.
