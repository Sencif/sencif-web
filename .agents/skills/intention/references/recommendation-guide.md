# Intention recommendation guide

## Reconstruct progress using available sources

- Read the project definition to understand expected results, requirements, boundaries, priorities and planned increments. Do not derive proposals from the skill's example or other projects.
- Locate the code or traceability map and check through which iteration it is up to date. Use it as an index into relevant documents, without rebuilding it or treating linked items as complete.
- Review the catalog to identify existing intentions, scope and pending decisions. Consult tasks and validations from related iterations to establish what has actually been done and what remains. Read plans only when they clarify status or dependencies.
- Keep evidence separate: an intention describes what is desired; a plan or approval allows work to be organized; tasks record what was done; validation indicates what was checked; explicit acceptance belongs to the user when required by the project. Do not infer the latter from mere document existence, `approved-plan` or an isolated checkbox.
- Retain unexecuted historical tasks as pending. Changing iterations does not complete them or require proposing them ahead of all other functionality.
- When records contradict one another, cross-check scope and evidence from original sources. If necessary, read only related code and test elements. Explain what remains undetermined without changing states or regenerating documents.
- If only the project definition is available, indicate that progress is not substantiated by the consulted sources. Request history or context needed to confirm the next step; provisional options may be presented without assuming a start from scratch. If the project cannot be identified, ask about it before recommending generic features.

## Select and prioritize proposals

Compare each candidate against global requirements and existing intentions. Prefer a bounded increment delivering observable value and verifiable with existing capabilities.

Consider explicit user priorities, dependencies, gaps preventing use of implemented work and the value of completing partial coverage. Also propose new capabilities when appropriate; do not turn the backlog into an obligation to close everything before moving forward.

Choose the appropriate action for each scope:

- **Resume or complete:** if an existing editable intention already encompasses the proposed result, recommend that intention rather than creating a duplicate.
- **Create:** if the result is not yet addressed, suggest a meaningful name and distinguish its scope from previous intentions. If addressing a gap in a protected intention, follow the project's evolution mechanism without reopening it.
- **Wait or unblock:** if essential dependencies or decisions are missing, identify them and recommend the step needed to resolve them first. Do not suggest a capability as immediately executable when it depends on pending work.

Avoid proposing infrastructure, refactoring or features outside the global definition without a need supported by the project's state. Do not invent requirements or identifiers to justify a recommendation. Respect agreed exclusions and deferrals.

## Present advice and continue

Explain in a few sentences what has been done and what is missing, linking relevant evidence. Present one proposal if sufficient; for multiple proposals, use an ordered list or brief comparison table. Indicate for each:

- Name and action: resume an existing intention or create a new one.
- Objective and boundaries of the increment.
- Related requirements or pending items, preserving actual identifiers and linking to verified requirement anchors when available. Report unresolved references without inventing links or editing the project definition.
- Reason for priority and dependencies or blockers.
- Sources supporting the status and any relevant uncertainty.

Finish by asking which the user wants to define or resume. Selection is a decision about work to address, not development approval. Until the user selects or delegates the choice, keep recommendations in the conversation without creating directories, drafts, plans or configuration changes.

If the user chooses several proposals, respect dependencies and start with the first; use common answers without repeating the interview. Continue with the creation or editing workflow and six template sections, keeping remaining proposals as proposals until it is time to address them.
