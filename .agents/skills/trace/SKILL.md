---
name: trace
description: Query the traceability and knowledge of a Sencif project in natural language. Use this skill to locate and relate intentions, requirements, use cases, technical tasks, code, tests, validations, pending work, and historical records, and to analyze the potential impact of changes.
---

# Trace

## Purpose

Answer questions about a Sencif project using its documentation artifacts and, when necessary, its source code and tests. Queries may start from any traceability element and follow its relationships in either direction.

## Sencif Knowledge Model

The `.agents/` directory contains the project's instructions and documented knowledge. The current `index.md` and the actual artifacts are authoritative regarding their structure and relationships; in case of discrepancies, they take precedence over this summary. Selectively consult the relevant sections before assuming unverified relationships:

- `index.md`: Sencif's operating rules. Consult only the sections needed to resolve questions about the structure or relationships between documents; do not execute the development procedure.
- `project-definition.md`: project definition, objectives, scope, and overall context. Locate its actual path if it differs from the expected one.
- `intention-catalog/`: intentions and requirements expressing the user's needs.
- `iterations/current.conf`: current iteration configuration and its planning and approval flags. It does not establish that a task has been implemented or validated.
- `iterations/<iteration-name>/<intention-name>.plan.md`: iteration plan, including use cases (`UC-XXX`), the requirements they cover, and tasks (`T-XXX`).
- `iterations/<iteration-name>/<intention-name>.tasks.md`: technical tasks (`T-XXX`) directly associated with their use cases, completion status recorded through checkboxes, and references to components, implementation elements, and public operations. Use references to the plan, code, and diagrams as appropriate for the query; do not open source files solely to retrieve already documented elements. Uncompleted tasks remain in the historical record even when development moves on to other iterations.
- `iterations/<iteration-name>/<intention-name>.validation.md`: success criteria, checks, and iteration validation results, including failed tests and tests that were not run.
- `iterations/<iteration-name>/artifacts/`: component and sequence diagrams associated with tasks; access them through their links when the query requires it.
- `iterations/code-map.md`: cumulative traceability map linking requirements, use cases, tasks, and code elements. It is an index for accessing project knowledge, not an independent guarantee of currency, coverage, or validation.
- Source code and tests: direct evidence of implementation and existing checks; execution results require specific evidence.

The fundamental relationship is intention → requirement → use case → technical task → code. Tests and validations provide evidence of compliance. These relationships may be many-to-many and span multiple iterations. Interpret identifiers within their documentary scope; do not assume they are globally unique.

## Query Strategy

Interpret the question and determine which sources and relationships are needed based on the knowledge model above. Do not impose a fixed reading sequence.

- Reuse relevant information already in context while it remains current; check for possible changes when they affect the answer.
- To locate code, components, classes, methods, or other implementation elements associated with a requirement, use case, or task (or to query the reverse relationship), prioritize the code map. Different phrasings of the same location query must retrieve the same documented relationships, adapting only the presentation to the requested level of detail. If the map is sufficient, answer without opening source code or other documents. Return the existing names and links of the associated elements so the user can navigate directly to their code.
- Search before reading: use the available tools to locate identifiers, symbols, terms, and sections. Limit search output and retrieve only the necessary excerpts, including enough surrounding context to interpret their relationships.
- If the map contains insufficient information for a location query, selectively consult the associated plans and tasks before considering source code. Do not inspect code merely to confirm, enumerate, or locate already documented elements. Inspect only the necessary portions of code or tests when the user requests an understanding of their internal behavior, verification of the actual implementation, or an answer that cannot be obtained from documentation artifacts. If no documented relationship exists, say so; do not automatically turn a location query into a repository-wide search for implementations.
- Progressively expand the search scope when encountering ambiguity, incomplete information, or inconsistencies. If the map is missing, selectively consult the original artifacts without reconstructing it.
- Stop searching as soon as the evidence is sufficient to answer. If an exhaustive query is requested, cover all relevant sources before claiming that the result is complete.

## Evidence and Accuracy

Distinguish what was requested, what was planned, what was recorded as implemented, and what was validated. An unchecked task means it remained pending in that iteration; it does not imply that it is still pending today. A checked task indicates that it was recorded as completed under Sencif's rules; it does not constitute independent verification of its current status or, by itself, establish the results of every validation in the iteration.

Distinguish documented, directly verified, and inferred relationships. Do not present inferences or historical results as currently verified facts. Report outdated references, contradictions, missing evidence, and coverage limitations. Do not invent identifiers, symbols, links, or test results.

Answer concisely and adapt the presentation to the question. Include direct references to the documents and code elements supporting the answer. Reuse documented links, identifiers, and operation names; do not open source code solely to add line numbers. For location queries, identify the results as documented traceability without claiming that they have been verified against the current source code. In impact analysis, distinguish verified dependencies from inferred potential consequences.

## Operating Constraints

- Operate exclusively in read-only mode: do not modify files, states, maps, or artifacts; do not perform actions that alter the project.
- Do not generate documentation or execute iterations. Report inconsistencies without correcting them.
- Continue applying these rules to traceability-related follow-up questions without requiring a new invocation while the skill remains available in context.
