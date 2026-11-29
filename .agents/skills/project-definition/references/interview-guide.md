# Interview guide

Use these questions as adaptable guidance. Do not ask all of them or repeat known answers. Formulate specific questions about the user's project, avoiding unnecessary jargon.

| Section | Information to obtain | Guiding question |
| --- | --- | --- |
| Title and purpose | Name, problem, intended users and expected result. | What do you want to build, for whom and what problem must it solve? |
| 1. Purpose | Target scope, exclusions and starting point. | Are we starting from an existing project, and what should be outside the scope? |
| 2. Functional Requirements | Observable capabilities and rules governing them. | What main actions must it support and what result do users expect? |
| 3. Key Concepts | Domain vocabulary and essential relationships. | What concepts must we distinguish and what does each mean in this project? |
| 4. Quality and Security | Verifiable constraints on reliability, data, access, performance, accessibility or maintenance where applicable. | What quality or protection conditions are mandatory and how will we know they are met? |
| 5. Technology | Existing decisions and constraints on language, platform, versions, dependencies or persistence. | Are any technologies or platforms mandatory, or do you need help choosing them? |
| 6. Architecture | Responsibilities, boundaries, dependencies and applicable design rules. | Is there an agreed architecture or restrictions on which parts may depend on others? |
| 7. Incremental Development | How functionality is delivered, checks and completion conditions. | How do you want to divide deliveries and what must be verified for each increment to be complete? |
| 8. Deployment | Local or external execution, targets and operational conditions. | Where must the project be built and run? Does it need publication outside the local environment? |

## Explore in depth only where necessary

- **Scope:** distinguish the global objective from the first delivery. Do not cut global requirements down to what is implemented first or turn the conversation into an iteration plan.
- **Requirements:** request a concrete example if the capability is ambiguous. Clarify actors, conditions, result, alternatives and errors only as far as needed to delimit global scope. Group related capabilities without losing distinct behaviors.
- **Identifiers:** preserve those already assigned. If a requirement's meaning changes, explain the change; do not reuse an identifier for an unrelated feature. Preserve the matching explicit lowercase anchors and add any missing ones when saving an authorized revision, as specified in SKILL.md.
- **Concepts:** use the user's terminology. Ask about ambiguous words or differing meanings; do not impose a data model before understanding the domain.
- **Quality:** turn “fast,” “secure” or “easy” into verifiable conditions where relevant. If the user cannot specify them yet, record the pending issue; do not invent thresholds or mandatory standards.
- **Technology:** distinguish obligations from preferences. If a decision is missing, offer options and explain their impact; document only the selected option or pending status.
- **Architecture:** use existing diagrams and contracts without replacing them with a preferred architecture. If a nonexistent diagram is required, document the need without claiming it has been created.
- **Development:** inherit applicable operational rules without copying them again. Ask about project-specific decisions such as platforms to verify or the meaning of a functional increment.
- **Deployment:** explicitly accept “local execution only” as sufficient if that is the goal. Do not infer external hosting because the product is a web application.

## Maintain progress

After each block of answers, incorporate the decisions. Replace the corresponding pending marker, leave others visible and ask the next necessary question.

If the user answers “I don't know,” help compare options or record a pending issue. If they answer “not applicable,” check consistency with the rest of the document without requiring an extensive justification.

During a revision, ask about affected sections and preserve the others. If the user only wants to consult the definition, summarize it and ask what they want to modify without saving changes.
