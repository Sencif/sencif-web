---
name: project-definition
description: Create, consult, complete or modify project-definition.md through a guided conversation, preserving the project template. Use when invoking /project-definition or requesting help defining a project's purpose, requirements, concepts, quality, technology, architecture, incremental development and deployment. If the file exists, build on its contents; otherwise create it from the template and complete it with the user's answers.
---

# Project Definition

Obtain a global project definition through brief questions and save the answers in `project-definition.md`. Resolve the project documentation language according to `.agents/index.md` (explicit user choice, existing project documentation, then user's language). When used standalone, apply the same precedence. Keep the conversation focused on the project, without requiring the user to know or fill out a template.

## 1. Locate the document and its template

1. Read applicable project instructions, starting with `AGENTS.md` and the normative documents it specifies. Consult `.agents/index.md` if present. Use explicit decisions from the conversation and relevant documentation; avoid inspecting the entire codebase.
2. Resolve the file specified by the user. If none is specified, look first for `.agents/project-definition.md`, then `project-definition.md` at the root and other locations prescribed by project instructions. If not found, conduct a bounded search by name within the project, excluding dependencies and generated artifacts. Do not confuse an attachment supplied as a sample with the document to modify.
3. Resolve the template in this order: template explicitly specified by the user; normative project template; [included template](assets/project-definition.md). For an existing definition, preserve its structure and extensions unless the user requests migration to a different template.
4. Read the selected template before drafting. Use the sample as a structural reference, not as decisions applicable to every project. Do not automatically copy technologies, requirements, names, style rules, security standards or testing policies from an example project.
5. If several projects or candidate files exist and the destination cannot be inferred, ask which one to work on. If no repository is accessible, work with a deliverable file; do not treat the attachments directory as the project root. Do not block the interview over a path not yet needed.

## 2. Open or resume the conversation

### If the file does not exist

- Create the destination directory and `project-definition.md` from the selected template, translating its human-readable text into the resolved documentation language, **before starting the questions**. In a repository, use `.agents/project-definition.md` unless instructed otherwise. Without a repository, create a deliverable file and save it through the environment's available persistent mechanism.
- Remove the included template's requirement-format comment when instantiating it. Replace all `{{...}}` placeholders: use known information and, for unknowns, the stable marker `[PENDING: specific issue]`, describing the issue in the project language (see section 5). Do not invent requirements to fill the document.
- Briefly report that the draft has been started and ask for the first missing essential detail, normally the purpose and intended users. Use any initial description from the user.

### If the file exists

- Read it in full and summarize purpose, scope, main decisions and relevant uncertainties.
- If the invocation merely requests information or does not specify a modification, ask what the user wants to review and wait before changing it. A consultation does not authorize rewriting the file.
- If a specific modification has already been requested, apply it within that scope without asking permission again. Ask only about missing information or contradictions affecting the change.
- If it is a draft, locate pending issues and continue from the first relevant one. Do not restart an interview already answered.

## 3. Conduct the interview

Consult the [question guide](references/interview-guide.md) to cover the template sections without turning it into a mandatory questionnaire.

- Normally ask one or two related questions per turn; never exceed three. Use the environment's question tool when available and appropriate; otherwise ask in the conversation.
- Ask only about undecided issues. Accept free-form, partial and out-of-order answers; place each detail in its section and continue from the appropriate point.
- Explain technical options clearly when the user needs help. Offer reasoned recommendations without presenting them as settled decisions. Verify versions or compatibility in official sources when recommending them is necessary.
- Distinguish explicit decisions, proposals and pending issues. Do not interpret silence, elapsed time or an inference as acceptance. If a substantive answer is needed, wait; continue only independent work meanwhile.
- Resolve purpose and scope first, then behavior and concepts, and finally cross-cutting constraints. Adapt the order to known information.
- Do not invent authentication, roles, databases, cloud hosting, layered architecture, a specific accessibility level or other features. Ask about them only when relevant.
- If decisions contradict each other, identify the specific conflict and ask how to resolve it. Do not silently choose which to discard. If the user defers a decision, record it without blocking independent sections.
- Save the draft after each substantive block of answers. When pausing, indicate what is defined and the next issue; preserve progress in the document itself without a parallel state file.

## 4. Draft within the agreed structure

For new documents using the included template, preserve the title, introductory paragraph and these eight headings, with the same numbering and order. The headings below are canonical meanings, not mandatory English strings; translate them and the title into the resolved documentation language:

1. Purpose
2. Functional Requirements
3. Key Concepts
4. Quality and Security
5. Technology
6. Architecture
7. Incremental Development
8. Deployment

- Put included scope and agreed exclusions within the purpose, without adding a ninth section. Preserve the numbering and hierarchy of a different normative template if supplied by the user.
- Write requirements as `### REQ-001 — Meaningful name`, followed by observable behavior. In new files, number from `REQ-001`; allow as many requirements as needed, without adopting the sample's count.
- Immediately precede each requirement heading with a standalone HTML anchor `<a id="req-001"></a>`, using the exact requirement identifier in lowercase, independently of the documentation language or heading title. For example:

  ```markdown
  <a id="req-001"></a>
  ### REQ-001 — Meaningful name
  ```

- Whenever creating or saving an authorized modification to a definition, ensure that **all** requirements have their corresponding unique explicit anchors, including unchanged requirements and those in drafts. Add missing anchors as a technical correction without changing requirement content or identifiers. Preserve valid existing anchors; report any conflicting or duplicated anchors and resolve them without breaking existing links. If resolution would require changing an established identifier or link target, obtain the user's decision first. Do not modify a file during a read-only consultation; report missing or invalid anchors instead.
- Preserve existing identifiers even when there are gaps. For a new one, use the next number above the current maximum; do not reuse retired identifiers found in consulted documentation. Do not renumber or remove requirements outside the requested change.
- Separate functional results from technical mechanisms. Describe relevant conditions, rules and results without anticipating tasks, use cases, classes or code to be specified in iterations.
- Define in Key Concepts the terms needed to understand the project. Do not automatically turn every screen or capability into a persistent entity.
- Include only agreed decisions or those inherited from applicable normative documents. For unresolved issues, use `[PENDING: ...]`, describing the issue in the project language (see section 5). Use “Not applicable” only when justified and consistent with agreements.
- Keep paths relative to the directory containing `project-definition.md`. Do not reference nonexistent files such as `./arch.puml` as if available; record their absence if part of the agreed objective.
- Respect the project development procedure. Avoid duplicating operational rules already centralized in other documents; reference them where appropriate.
- Do not generate intentions, plans, tasks, diagrams, code, application tests or configuration changes merely by defining the project. Do not run installations or deployments.
- Do not interpret a documented requirement as implemented or validated. Preserve history and pending tasks from other iterations.

## 5. Review, save and deliver

1. Check that answers are reflected, terms are consistent and requirements do not contradict or duplicate each other. Ensure decisions outside the scope of the change have not been lost.
2. Check structure, identifiers and requirement anchors with the included validator if Python is available:

   ```bash
   python3 <skill-path>/scripts/validate_project_definition.py <document-path>
   ```

   The validator checks numbering, order, heading levels, title format, nonempty sections, requirement IDs and their placement in section 2, the presence, exact correspondence, placement and uniqueness of explicit requirement anchors (also in draft mode), unresolved placeholders and pending markers. It does not compare heading wording or require a translated template. The agent must verify that the title and each heading convey the meaning of the selected template and that the content is coherent, in any language. Use `[PENDING: ...]` for new unresolved decisions, with the description in the project language; also recognize existing pending markers and unresolved decisions semantically. Add `--draft` if decisions remain pending. For another compatible numbered template, pass `--template <template-path>`. If Python is unavailable or the project uses a different structure, check it manually against its normative template, including all requirement anchors. Do not treat structural validation as semantic approval.

3. Provide a brief summary of the result and pending issues. If a substantive decision remains open, ask the next question; if the user requested a stop, deliver the draft and identify it as such. Do not call a definition complete with pending decisions.
4. Save authorized decisions without a routine second approval. Request a decision only when necessary information is missing, contradictions exist or an applicable rule requires approval; in that case, first present the specific change to review.
5. Deliver `project-definition.md` at its authorized destination. In a repository, edit the existing file and respect the project's saving rules; do not commit or publish merely by invoking this skill. Outside a repository, persist the file through the available environment mechanism. If working from an existing persistent file, update that same file while preserving its identity.
6. Provide a link to the document and summarize what was created or modified. If it cannot be saved, say so and deliver the available content without claiming it was saved.
