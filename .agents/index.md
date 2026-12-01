# Objective

Following the guidelines in `./project-definition.md`, implement the iteration specified in `./iterations/current.conf`.

Paths in this document are relative to the directory containing this `index.md`, except Markdown links, which are relative to the file in which they appear.

# Documentation language

- The framework's language is independent of the project documentation language. Use the language explicitly selected by the user for project-specific documents; otherwise use the predominant language of existing project documentation, or the user's language if none exists. Exclude framework instructions, templates and bundled examples when inferring the language of a new project.
- Apply this to project definitions, intentions, plans, tasks, validation reports, code maps, exported reports and human-readable diagram labels. Preserve the language and content of existing records outside the requested changes; do not translate historical or approved documents merely to normalize their language. The plan approval rules remain unchanged.
- Template titles, headings and explanatory text may be translated, preserving section numbering, hierarchy, order and semantic meaning. Preserve technical identifiers, normative filenames, configuration keys, anchors, paths and code symbols. For custom templates, respect their normative structure. Automatic structural validation and report export are independent of the documentation language; the agent checks semantic equivalence and supplies localized report labels. Report any rendering limitations and verify manually where necessary.

# Iteration to implement

1. Read `./iterations/current.conf` and obtain the values of `iteration-name`, `intention-name`, `first-work-plan` and `approved-plan`.

2. Read `./project-definition.md` and the intention `./intention-catalog/<intention-name>/<intention-name>.md`.
   - Verify that every requirement in the project definition has a unique `REQ-XXX` identifier (three digits) and a unique explicit anchor `<a id="req-xxx"></a>` immediately before its heading, matching the identifier in lowercase.
   - Verify that the requirements referenced by the intention exist in the project definition. If any requirement identifier or anchor is missing, duplicated or inconsistent, stop before planning, report the problem and request correction of the project definition (for example, through the `project-definition` skill). Do not modify the project definition during iteration execution.

3. Retrieve the existing code map before planning:
   - If `./iterations/code-map.md` exists, read it as the cumulative map.
   - If it does not exist, create it from the `*.plan.md` and `*.tasks.md` files of previous iterations, using the format specified in step 8. If there are no previous iterations, initialize it as empty.
   - Use the map to identify reusable code and cross-check only the elements relevant to the intention against the source code.

4. Manage the plan `./iterations/<iteration-name>/<intention-name>.plan.md`:
   - If `first-work-plan=false`, create or update the plan and continue, regardless of `approved-plan`.
   - If `first-work-plan=true`:
     - If the plan does not exist, create it, save it and stop, even if `approved-plan=true`.
     - If it exists and `approved-plan=false`, check its consistency with the intention, update it if necessary, save it and stop for the user to review and approve it.
     - If it exists and `approved-plan=true`, check that it covers the intention and continue without modifying its content, except to normalize Markdown links and anchors or update the participation metadata described below. If functional changes are needed, stop and indicate that the user must set `approved-plan=false` to review and approve it again.
   - When creating or updating the plan, identify the use cases and the requirements each covers, assign `UC-XXX` and `T-XXX` identifiers to use cases and tasks, and consider reusable code. Preserve existing identifiers.
   - Record actual planning or plan review contributions in an `AI Agent Participation` section at the end of the plan, following the identification and preservation rules in step 7. Save this metadata before stopping at this step so another agent can recover it later. Participation metadata does not change the plan's functional content or approval status.
   - If you stop at this step, do not create or modify tasks, code or validations. Do not change `approved-plan`: its value is set by the user.

5. Create or update `./iterations/<iteration-name>/<intention-name>.tasks.md` with the tasks from the plan:
   - Associate each task with its use case and add an unchecked checkbox to each new task.
   - Implement the tasks and check each checkbox only upon completion, including its diagrams in `.puml` and `.svg` formats.
   - Below each completed task, record the components, implementation elements (classes, interfaces, modules, structures or equivalents) and public operations involved, using indentation and relative Markdown links to the corresponding source files.
   - For each public operation (method, function or procedure), link to its file and display its name; do not use line numbers.
   - For each completed task, create or update two PlantUML diagrams in `./iterations/<iteration-name>/artifacts/`: `T-XXX-components.puml` and `T-XXX-sequence.puml`. Always generate their SVG representations (`T-XXX-components.svg` and `T-XXX-sequence.svg`) in the same directory. The `.puml` files are editable sources and the `.svg` files are visual reference artifacts. Link all four files from the task in `*.tasks.md`.
   - **Component diagram:** always represent the components involved, even if there is only one. Within each component, show the actual implementation elements involved, their public operations and relevant exposed data (properties, attributes or fields, when present). Represent relationships within and between components; identify the public operation invoked in call relationships and add a brief explanation when helpful. Distinguish dependencies from actual calls. Do not invent constructs foreign to the language or elements not involved in the task.
   - **Sequence diagram:** represent the actual interactions that accomplish the task, with participants, calls to public operations, responses and relevant alternative paths. For configuration, generation or testing tasks, represent their actual workflow without inventing calls.
   - **Links to code:** PlantUML diagram elements corresponding to classes, modules, interfaces or other implementation units must include links to their source files. Use paths relative to the diagram directory and check their validity. Apply these links to sequence diagram participants when they correspond to code elements as well. Preserve relative links in the generated SVGs, without introducing absolute paths or dependencies on a particular viewer.
   - Check both diagrams for consistency with the code and validate their syntax by actually generating their SVGs with PlantUML. Regenerate the SVGs when their `.puml` sources change. Correct detected errors and verify that the SVGs are valid, do not display error messages and preserve relative code links. If an artifact cannot be generated or validated, report what remains pending without declaring it verified.
   - When revisiting a previous iteration to incorporate these links and diagrams, complete or update the artifacts of tasks already checked, including SVGs and their links, and normalize their use case references in the plan, tasks and cumulative map. Limit this update to documentation of the selected iteration; do not modify code, tests or task statuses, or implement pending tasks.

6. Run the necessary tests and validations, including regression tests. Check that the implemented mechanisms are actually active in the execution scenarios required by the intention; their mere presence in code or configuration does not demonstrate that they work.

7. Generate or update `./iterations/<iteration-name>/<intention-name>.validation.md`, relating each success criterion to its checks and results. Explicitly identify failed or unexecuted tests; do not declare them passed.
   - Maintain an **AI Agent Participation** section at the end of the validation document, in the project documentation language. Use a Markdown table with the columns Agent, Provider, Model, Activities and Date (YYYY-MM-DD). Include only activities actually performed in the selected iteration; optionally record the reasoning level when reliably known.
   - Consolidate the participation recorded in the plan with existing entries in the validation document and the current agent's contributions. Preserve previous entries; merge activities for the same reliably identified agent, provider, model and date, and avoid duplicate entries without conflating unidentified agents.
   - Record only identification and date information reliably available from the execution environment, the user's explicit information or existing participation records. Mark unavailable fields as unknown; do not infer identities from the code, the framework language or the agent's apparent behavior. This record is informational, not independent proof of identity, and missing identification data must not prevent iteration completion.
   - If execution stops after proceeding beyond step 4 into step 5 or later, but before this report is generated, save actual participation and the partial validation status in the validation document when possible. If execution stops at step 4, record participation only in the plan as specified in that step; do not create or modify the validation document. Do not record unexecuted checks as passed. Before finishing the iteration, update participation with any further activities actually performed, including the code map update in step 8. Do not modify previous iterations solely to add participation records.

8. Update `./iterations/code-map.md`:
   - The map must be organized as a **Markdown tree of nested lists: requirement (`REQ-XXX`) → use case (`UC-XXX`) → task (`T-XXX`) → associated code**. Do not create groupings by feature or subsystem. If the map has another format, convert it without losing current traceability.
   - Update the map created or retrieved in step 3 using the `*.plan.md` and `*.tasks.md` of the current iteration. Preserve previous traceability without reprocessing every iteration, and distinguish tasks through links to their source files.
   - Under each task, link the components and implementation elements involved and list their relevant public operations. Use relative, navigable Markdown links without line numbers.
   - When the same element is involved in several tasks, reference it in each without duplicating descriptions or detailed inventories.
   - Do not use tables, individual records per file, lengthy descriptions, inherited members or calls to external APIs as map elements.
   - Add new elements, update renamed or moved elements and remove deleted elements from the current map; preserve historical references in tasks.
   - Cross-check links and the map against the current source code. If previous traces lack links, convert them to valid links.

# Rules

- When continuing an iteration, reuse its existing plan, tasks and validation, preserving identifiers and traceability and respecting the approval procedure in step 4. Review all success criteria even when tasks are checked, and correct whatever is necessary.
- Do not implement features outside the intention.
- Maintain consistency between the plan, tasks, code and cumulative map.
- If a task cannot be completed, leave it unchecked and explain why.
- Do not declare implementation complete while there are pending tasks, failed tests or unverified success criteria.
- If a component, implementation element or public operation is renamed or moved, update its references and links in previous `*.tasks.md` files, `code-map.md` and affected existing diagrams, regenerating their SVGs. If it is deleted, record this in historical tasks and remove it from the current map, avoiding broken links. Internal changes that do not affect traceability or diagrams do not require updating them.
- **Requirement links:** all references to `REQ-XXX` identifiers in plans, tasks, validation reports and the cumulative code map that are created or updated must be relative Markdown links pointing directly to the corresponding explicit anchor in `./project-definition.md` (for example, `../../project-definition.md#req-001` from a plan in an iteration directory). Check that the links are navigable. Preserve requirement identifiers and anchors; do not rewrite historical documents solely to normalize requirement links.
- **Use case links:** all references to `UC-XXX` identifiers in `*.tasks.md` and `code-map.md` must be relative Markdown links pointing directly to the corresponding use case in its `*.plan.md` file. Each use case must have a stable anchor `<a id="uc-xxx"></a>`, independent of its title. Check that the links are navigable.
