---
name: intention
description: Recommend, create, consult, complete or modify project intentions. Use when invoking /intention with or without a name, when asking which intention to address next or when defining the objective, domain context, success criteria, validation, constraints and ethical considerations. Without a name, recommend subsequent intentions based on the project definition and substantiated progress. With an intention selected, read it if it exists or create its directory and draft, and complete its Markdown document through questions to the user.
---

# Intention

Help select the next intention and define it through a brief, progressive conversation. Resolve the project documentation language according to `.agents/index.md` (explicit user choice, existing project documentation, then user's language). When used standalone, apply the same precedence. Translate the selected template's human-readable text while preserving its structure. Turn the user's answers into a useful document without requiring them to draft it or know template terminology.

## 1. Locate the intention and its references

1. Read applicable project instructions, starting with `AGENTS.md` and the normative documents it specifies. Consult `.agents/index.md` if present. Use explicit decisions from the conversation without turning previous proposals into agreements.
2. Resolve the project. If a name, path or unambiguous reference to an intention already selected in the conversation is provided, look for it in the locations established by the project; by default, check `.agents/intention-catalog/<intention-name>/<intention-name>.md`. If not found, search by name within a bounded scope, excluding dependencies and generated files. **If no name is provided and no intention has already been selected, proceed to section 2 to recommend how to continue**, rather than first asking which intention the user wants or assigning a name and automatically creating one. Treat an objective described without a name as a preference for the recommendation.
3. Read the global project definition, normally `.agents/project-definition.md` or `project-definition.md`, and references needed for the requested scope. Use its concepts, requirements and constraints. If unavailable, proceed with existing information and ask only for necessary details; do not invent its contents or require creation as a prerequisite.
   - For every reference to a global requirement in a new or edited intention, use a relative Markdown link to its explicit, stable anchor. The anchor is `<a id="req-xxx"></a>` immediately before the corresponding `REQ-XXX` heading, with the same three digits and a lowercase prefix. From the default intention directory, use `[REQ-001](../../project-definition.md#req-001)`. Resolve the actual path relative to the intention file and verify the target and its uniqueness. Never infer an anchor from a heading slug.
   - If the definition, a referenced requirement or its anchor is missing, duplicated or inconsistent, report the issue and request the necessary correction (for example, through `project-definition`). Do not modify the global definition or invent a link. Keep affected references unresolved in the draft as explicit pending items and do not declare the intention complete until they are resolved. Independent drafting and read-only recommendations may continue with the limitation identified.
4. Choose the template in this order: the one explicitly specified by the user; the normative project template; [the included template](assets/intention.template.md). Read it before drafting. For an existing intention, preserve its structure and extensions unless migration is requested.
5. Use [the MIGROTE example](references/login-logout.md) only if it helps clarify the level of detail or distinguish success criteria from validation. Treat its requirement identifiers as illustrative, not as live links to a global definition. Treat it as a writing example: do not transfer fake authentication, roles, technologies, requirements or exclusions to other intentions.
6. Distinguish the target document from attachments offered as samples. Do not treat the attachments directory as the project root. If there are several plausible destinations and the choice affects the work, ask which to use; continue independent sections while resolving this.

## 2. Recommend intentions when no name is provided

Consult the [recommendation guide](references/recommendation-guide.md) to compare planned and developed work before proposing the next step.

1. Read the global definition and its incremental strategy. Review the intention catalog and documented progress: code or traceability map if available, iteration tasks and validations, and plans when needed to interpret pending work or dependencies. Use current configuration only to locate work in progress; plan approval does not establish implementation.
2. Identify uncovered requirements, partial coverage, work in progress and relevant pending items. Distinguish what is defined, planned, implemented, validated and accepted according to project evidence and rules. Start with available maps and records; if incomplete, outdated or contradictory, cross-check original documents and only relevant code or tests. Do not inspect the entire codebase or run application tests to prepare recommendations.
3. Propose one or more specific intentions, normally one to three, ordered by value, dependencies, explicit priorities and suitability for the current increment. Consider both completing useful pending work and advancing new capabilities, without requiring closure of all historical work or automatically resuming what the user deferred. If sources establish that the scope is already covered and no relevant pending items remain, say so without inventing new features.
4. For each proposal, specify suggested name, objective and brief scope, requirements or pending items addressed, reason for prioritizing it, and dependencies or blockers. Link the sources supporting the recommendation, including verified requirement anchors when available. Identify unresolved references without inventing links. Distinguish resuming an existing intention from creating another with a different scope; do not duplicate a pending or ongoing intention or reopen a protected one.
5. Briefly summarize developed work justifying the proposed order. Identify gaps or discrepancies affecting the recommendation: absence of records does not establish that a feature does not exist. If essential context is missing, seek it in accessible sources and ask only for the necessary information or document; identify provisional proposals as such.
6. Ask which proposals the user wants to define or resume and wait for their choice **without creating or modifying project files during recommendation**. If the user has expressly delegated the choice, select the best-supported option and continue. After one or more are selected, follow section 3 for each without another routine confirmation. Selection permits defining them, not executing their development.

## 3. Create, consult or resume

### If the intention does not exist

- Use the provided name or the name of the selected proposal. Preserve it if valid under project rules; if the user selects a proposal by objective, use its suggested name. If no intention has yet been selected, return to section 2 rather than creating a draft on your own initiative.
- Create its directory and file from the template in the resolved documentation language **before starting the interview**, once the intention and destination are identified. Respect project organization; by default, use `.agents/intention-catalog/<intention-name>/<intention-name>.md`. For a new name without an applicable convention, use lowercase and hyphens; do not interpret the name as an arbitrary path or overwrite another intention during normalization.
- If no repository is accessible, create a deliverable directory `<intention-name>/` and its document using the environment's available persistent mechanism. Do not block the interview over a path not yet needed.
- Replace the title and fill-in instructions with known information. Mark missing information as `[Pending definition: specific issue]` within its section. Do not use generic phrases to make it appear complete.
- Briefly report that the draft has been started and ask the first necessary question. Use the initial description to avoid asking again about already explained matters.

### If the intention exists

- Read it in full. Summarize the objective, scope, main criteria and pending items without claiming it is implemented or validated simply because it is documented.
- If the invocation is a consultation or specifies no changes, ask what the user wants to review and wait before modifying it. If a specific change or completion of the draft has already been requested, proceed within that scope without another routine confirmation.
- Resume from missing information; do not restart the interview. Preserve identifiers, references and decisions outside the requested change.
- Respect editing restrictions and states defined by the project. If the document is protected or accepted, follow the prescribed evolution mechanism without reopening it, changing its state or inventing an alternative procedure.

## 4. Conduct the conversation

Consult the [interview guide](references/interview-guide.md) to cover missing sections. Use its questions for guidance without presenting them as a mandatory questionnaire.

- Normally ask one or two related questions per turn, with a maximum of three. Use the available question tool when appropriate; otherwise ask in the conversation. Wait for necessary answers before deciding dependent content.
- Ask about decisions, not wording. Accept free-form, partial and out-of-order answers; place each detail in its appropriate section.
- Resolve desired result and scope first. Then clarify domain concepts and rules, verifiable results and ways to check them. Ask about constraints and effects on people as relevant to the case.
- Use what is already established in the global definition and previous answers. Reference cross-cutting rules rather than repeating them; ask about the specifics of this intention.
- Explain terms or alternatives when the user needs them. Distinguish recommendations from decisions; do not adopt options based on silence or elapsed time.
- When a conflict with the global definition arises, identify the specific contradiction and ask for the necessary decision. Do not change the global definition on your own initiative to resolve it. Record as pending what the user defers and continue with independent sections.
- Do not expand scope with features or constraints suggested by the example. If an intention is too broad to specify, propose a split and wait for a decision before creating additional intentions.
- Save the draft after each substantive block of answers. Keep progress and pending issues within the six sections, without a parallel state file. If the user asks to stop, save and deliver the draft, identifying what is missing.

## 5. Draft the six sections

For a new document using the included template, preserve the title `# Intention: <title>` and these headings, with their exact numbering and order. Translate the title, headings and pending markers into the resolved documentation language, preserving their semantic meaning:

1. `## 1. Intent`
2. `## 2. Domain Context`
3. `## 3. Success Criteria`
4. `## 4. Validation`
5. `## 5. Constraints`
6. `## 6. Ethical Considerations`

- **Intent:** express what is desired, why and for whom. Reference global requirements only if they exist and correspond to the objective, using the verified relative links specified in section 1; distinguish full and partial coverage where appropriate. Do not invent `REQ` identifiers or copy them from the example.
- **Domain Context:** describe concepts, relationships and rules necessary to understand this intention. Reference relevant global concepts without reproducing the entire domain or turning every concept into a database entity.
- **Success Criteria:** list observable, verifiable outcomes, specifying conditions that change their meaning. Include agreed relevant alternatives and errors. Replace vague expressions such as “works well” with concrete conditions, asking about necessary thresholds. Do not turn them into a programming task list.
- **Validation:** explain how criteria will be checked and what result will serve as evidence. Relate scenarios, tests, measurements or reviews to all criteria; group them when clear. Do not impose tools or a combination of manual and automated tests merely because the sample uses them. Do not claim they have been run.
- **Constraints:** specify intention-specific scope, technology, architecture or integration limits that have been agreed. Distinguish what is excluded now from what is prohibited throughout the project. Do not add technical decisions not yet made or duplicate general operational rules.
- **Ethical Considerations:** record specific effects on people, privacy and relevant risks. Use “No particular considerations additional to those of the project have been identified” only when supported by available information; if a relevant decision is missing, ask or mark it pending. Avoid a generic risk catalog.
- Preserve the structure of a different normative template where applicable. Use subheadings or lists within sections without adding new main sections on your own initiative.
- Include only explicit decisions or those inherited from applicable documents. Keep pending issues visible; do not present inferences or proposals as approved requirements. Keep links relative to the intention document and do not assume missing files exist.
- Limit changes to the intention document and its necessary directory. Do not generate or modify plans, tasks, use cases, code, application tests, maps, other intentions or iteration configuration merely by defining it. Do not activate execution or change `current.conf`, approvals or states. Preserve historical pending tasks.

## 6. Review, save and deliver

1. Check the title and six headings against the selected template by structure and semantic equivalence, not literal equality across languages. Ensure each section contains useful content or an explicit pending marker and no template fill-in instructions remain.
2. Check that answers are reflected, terms are consistent and criteria do not contradict constraints or the global definition. Verify that all criteria have a described validation method and that every requirement reference in the new or edited intention is a navigable relative Markdown link to the matching, unique explicit anchor in the actual global definition. Normalize existing requirement references only within an intention already authorized for editing and preserve their identifiers and meaning. Do not edit historical or protected intentions solely to normalize links; report any unresolved references.
3. When modifying an intention, review changes to preserve content outside the requested scope. Do not add a routine final approval; request a decision only if necessary information is missing, a contradiction exists or an applicable rule requires approval.
4. Save to the authorized destination. Within a project, respect its saving rules without publishing or committing merely by invoking this skill. Outside a repository, persist the document through the environment's mechanism. If working on an existing persistent file, update that same file while preserving its identity.
5. Summarize what is defined and pending, and provide a link to the document. If a substantive answer is missing and the user wants to continue, ask the next question. Do not declare an intention complete with pending decisions or confuse definition with implementation, executed validation or acceptance of results. If it could not be saved, say so without claiming it was saved.
