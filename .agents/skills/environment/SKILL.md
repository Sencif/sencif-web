---
name: environment
description: Diagnose and prepare the development environment of Sencif projects based on their documents. Use when requesting /environment, checking tools, preparing a machine, changing editors or agents, or resolving environment issues. Identify OS, editor and agent; verify general, editor and project tools, PlantUML with SVG output and Playwright CLI where applicable; propose installations and validate their operation.
---

# Environment

Check the environment at any point in the project's lifetime. Adapt checks to the actual OS, editor, agent, language and architecture. Reuse existing installations and establish capabilities with actual tests.

## 1. Establish the project and environment context

1. Identify the project root. Read applicable `AGENTS.md` files and `.agents/index.md` if present. Respect their paths and constraints without starting iteration processing merely by invoking this skill.
2. Read the current `project-definition.md` and its necessary references. Locate it according to the contract; in Sencif it is usually in `.agents/`. Consult manifests, build scripts and environment documentation when they specify tools or versions. Avoid inspecting the entire codebase if documents already provide the necessary information.
3. Identify OS and version, architecture, shell, editor and version, agent and available capabilities. Distinguish the user's machine from the container, WSL, remote connection or agent execution environment. Associate each tool with the machine and profile where it will be used.
4. Obtain detectable information through read-only queries. Ask only for missing details affecting a decision; continue independent checks. If the project definition is missing, complete the general diagnosis and state which specific needs remain undetermined.

Recognize `/environment` as the agreed functional invocation. Use the skill mechanism supported by the agent; do not claim an editor or terminal command has been registered without doing so.

## 2. Determine what is needed

Classify each tool separately by **group**, **necessity** and **status**.

| Group | Scope | Reference |
| --- | --- | --- |
| General | Git, PlantUML and dependencies of the chosen rendering method | [common-tools.md](references/common-tools.md) |
| Editor | PlantUML preview and SVG viewer with relative link navigation | [editors.md](references/editors.md) |
| Project | SDK, runtime, compiler, dependency manager, testing, browsers, emulators and other tools required by the definition | [development-tools.md](references/development-tools.md) |

- Use **required**, **recommended** or **optional**, justifying classification by a specific capability or requirement.
- Consider SVG generation through PlantUML required for Sencif diagrams. Determine Java and Graphviz needs based on the installation and diagrams used; do not require separate installations when the capability is already covered.
- Recommend PlantUML preview and especially an interactive SVG viewer that opens relative code links. Choose according to capabilities and editor compatibility, without imposing VS Code extensions on other editors.
- For web projects with browser validation, consider Playwright CLI or its existing compatible local invocation required. Distinguish CLI, test library and browser binaries when checking them.
- Apply explicit project decisions, including authorized compilers and emulators. Do not introduce tools unrelated to project needs.

## 3. Inventory and verify

1. Look for executables, local installations, pinned versions and extensions in the relevant profile. Record effective path or invocation and version where obtainable. A tool accessible only from another host or profile requires verification in that context.
2. Run the minimum functional test described in the appropriate reference: generate SVG, open previews and links, compile or run a sample, or open and interact with a browser as applicable.
3. Reuse evidence from the current execution to avoid repeated checks. Treat old reports as guidance and reverify capabilities relevant to the current environment.
4. Use these statuses: **operational**, **missing**, **not operational**, **pending verification** and **not applicable**. A version command or listed extension establishes presence, not operation. If a capability cannot be checked, state the pending test and specific limitation.

Create samples in a temporary directory; use a temporary directory within the workspace when a viewer requires links to stay within it. Use the [test resources](#test-resources) and actual paths. Clean up only files and processes created by this execution after collecting evidence. Avoid commands that implicitly download packages during diagnosis.

## 4. Propose and apply missing items

1. First complete all possible diagnostics. Prepare a specific proposal for each gap: capability, compatible tool and version, official source, target machine/profile, local or global scope, action and who will perform it.
2. Review current official documentation before recommending a package, extension or installation command. Prefer the project's pinned version and minimum compatible solution; do not update working tools merely because a newer version exists.
3. Install or change configuration only with applicable user authorization. Reuse authorizations already granted for that action and scope. If a decision is missing, present the specific actions awaiting authorization together; keep diagnostic results available while waiting.
4. Execute authorized actions permitted by the agent. When the user must act, provide specific steps for their OS and editor. Respect project restrictions on downloads, emulators, MCP and tools.
5. Repeat affected functional tests after each installation or change. If the editor must be reloaded or another shell opened, state this and keep verification pending until evidence from the new context is available.

## 5. Deliver the diagnosis

Briefly report the verified context and present a table with:

| Group | Tool or capability | Necessity | Version and target | Status | Evidence or pending action |
| --- | --- | --- | --- | --- | --- |

Summarize blockers to required capabilities, editor recommendations and completed or pending actions. Delimit the result: an environment may support compilation while browser or editor validation remains pending.

Use existing documentation artifacts if the contract provides for environment recording; otherwise deliver the report in the conversation. Create an additional persistent report only if specified or requested. Do not modify `index.md`, approvals, plans, tasks, requirements or functional code as a result of this diagnosis.

Keep this skill's resources at relative paths so it can reside in `.agents/skills/environment/` or the agent's skills directory without changing the project procedure or recording untested capabilities.

## Test resources

- [assets/plantuml-check.puml](assets/plantuml-check.puml): generate an SVG with two classes and a relative link to its source; follow `common-tools.md` and `editors.md`.
- [assets/browser-check.html](assets/browser-check.html): serve over local HTTP and check text entry, clicking and the result using Playwright CLI; follow `development-tools.md`.
