# Sencif

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Lightweight, intention-driven software development framework with AI agents and document-based traceability.**

Sencif organizes project development into iterations. The user defines what they want to achieve and the conditions the result must meet; the AI agent plans, implements, tests and documents each increment following a set of version-controlled instructions.

It is not a programming library, an application generator or a CLI tool. It adds no dependencies to application code and requires no particular architecture, language or AI provider. Its core consists of Markdown documents and configuration files incorporated into the project's own repository.

## 1. Prerequisites

- A new or existing project and an AI coding agent capable of reading and modifying project files and running the necessary development and testing tools.
- The tools for the chosen language and technology (SDK, compiler, interpreter, etc.).
- Working PlantUML to generate each task's SVG diagrams. Java and Graphviz requirements depend on the installation method and diagrams used.
- Git, recommended for versioning code and documentation together. If the project already has a repository, use that same repository.

An editor with PlantUML preview and an SVG viewer that supports navigation through relative code links is recommended. For web projects requiring browser testing, also check Playwright CLI or its compatible local invocation.

The [`environment`](.agents/skills/environment/SKILL.md) skill helps identify, prepare and check these tools. Python need not be installed for every project simply because it uses Sencif: SimpleCalc uses it, and certain skills include auxiliary Python scripts.

## 2. Installation in an existing project

1. Download the Sencif ZIP package from the **Releases** section of the GitHub distribution repository.
2. Extract it into a temporary directory, not directly over your project. The package contains `AGENTS.md`, `.agents/`, this README, `CHANGELOG.md`, `LICENSE` and `TRADEMARK.md`, without its own `.git` repository.
3. Copy the entire `.agents/` directory and `AGENTS.md` to your project root. If either already exists, review and merge their contents: do not overwrite existing instructions, configuration or iteration documentation. In particular, your project's `AGENTS.md` must include the instruction to consult `.agents/index.md`, preserving other applicable rules and resolving any contradictions.
4. Keep your application's README if one exists. This README is the Sencif guide; consult it from the package or save it under another name, such as `SENCIF.md`.
5. Keep a copy of the Sencif `LICENSE` and `TRADEMARK.md` alongside the framework (for example as `.agents/LICENSE-Sencif` and `.agents/TRADEMARK-Sencif.md`). Do not overwrite the application’s own license or brand policy.
6. Open the project root in your editor or coding agent. Check that the hidden `.agents/` directory has been copied correctly and that the agent can read it.

The result will resemble the following (application files are illustrative):

```text
my-project/
├── .git/                 # Project's own Git repository, if present
├── src/                  # Application code
├── tests/                # Application tests
├── README.md             # Application documentation
├── AGENTS.md
└── .agents/
    ├── index.md
    ├── project-definition.md
    ├── project-definition.template.md
    ├── arch.puml
    ├── intention-catalog/
    ├── iterations/
    └── skills/
```

Do not run `git init` for Sencif inside a project that already uses Git. Version `AGENTS.md` and `.agents/` alongside the code, including iteration documents and `.puml` and `.svg` diagrams. Check that Git ignore rules do not exclude these files and review changes before committing them.

### Adapt the package to the actual project

The package includes a Python console calculator called **SimpleCalc**, solely as a documentation example. It does not include its implementation. If incorporating Sencif into another project, make these changes **before requesting execution of an iteration**:

- Replace the contents of [project-definition.md](.agents/project-definition.md) with your application's actual definition. Start from [its template](.agents/project-definition.template.md) or use the `project-definition` skill. If you want the skill to create a document from scratch, first remove the example definition (only if it is still the packaged example); if you already have your own definition, keep it and ask the skill to complete or review it.
- Adapt or remove [arch.puml](.agents/arch.puml), and update its references. SimpleCalc's architecture is not a framework rule.
- Remove the example intention if it does not apply to your application and define your own using the [intention template](.agents/intention-catalog/intention.template.md) or the `intention` skill.
- Adjust [current.conf](.agents/iterations/current.conf) with the intention and iteration you want to develop. Do not delete actual iterations or their pending tasks.

In a project with existing code, describe its purpose, requirements, architecture and starting state in the definition. There is no need to rewrite it or claim that previous features were developed using Sencif. If there are no previous iterations, the code map starts empty: existing code will be linked to the tasks in which it is involved. The map is not an automatic inventory of the entire repository.

### Project documentation language

The distribution language does not determine the language of your project. For example, you can install the English version of Sencif and write your project definition, intentions, plans, tasks, validation reports, code map and diagram labels in Spanish. The reverse is also supported.

Select the documentation language explicitly, or let the agent use the predominant language of your existing project documentation (or your language for a new project). Bundled examples do not establish this preference. You can translate template titles and headings while preserving their numbering, order and meaning. Technical IDs (`REQ-XXX`, `UC-XXX`, `T-XXX`), normative filenames, configuration keys and code references remain unchanged. Existing historical and approved documents are not automatically translated.

Both distributions validate the standard project definition structurally in any language, without requiring a translated template. The agent checks the semantic meaning of headings and supplies all report labels and content in the chosen language. The exporter renders the supplied text in Markdown, CSV and PDF without a fixed language catalog. PDF generation requires fonts and a renderer compatible with the writing system; the agent must verify readability and report any limitation.

## 3. How Sencif works

Sencif separates the definition of what should be built from planning, implementation and verification. [AGENTS.md](AGENTS.md) refers to [.agents/index.md](.agents/index.md), which contains the normative execution procedure.

```mermaid
flowchart TD
    D[Global project definition] --> I[Selected intention]
    I --> C[Iteration configuration]
    C --> P[Plan: use cases and tasks]
    M[Existing code map] --> P
    P --> G{Is plan approval required?}
    G -->|Yes| A[User review and approval]
    A --> T[Task implementation]
    G -->|No| T
    T --> V[Testing and validation]
    V --> U[Code map update]
    U --> N[Next intention or continuation]
    N --> I
```

The diagram represents the two execution modes for an iteration, configured through `first-work-plan` in `current.conf`:

- **With prior approval (`first-work-plan=true`):** the agent stops at planning until a consistent, approved plan exists.
- **Continuous execution (`first-work-plan=false`):** the agent performs the entire iteration in a single request, from planning through implementation, testing, validation and code map updates, without stopping to request plan approval.

Both modes apply the same implementation, documentation and validation rules. If failures or pending work remain, implementation is not considered complete.

### Main documents

| File or directory | Purpose |
| --- | --- |
| `AGENTS.md` | Entry point for agent instructions. |
| `.agents/index.md` | Planning, execution, validation and traceability rules. |
| `.agents/project-definition.md` | Purpose, global requirements, concepts, quality, technology, architecture, increments and deployment. |
| `.agents/arch.puml` | Example architecture diagram, adaptable to the project. |
| `.agents/intention-catalog/` | Intention catalog: the desired result of each increment. |
| `.agents/iterations/current.conf` | Iteration and intention selection and plan approval policy. |
| `.agents/iterations/<iteration-name>/` | Plan, tasks, validation and diagrams for an iteration. |
| `.agents/iterations/code-map.md` | Cumulative traceability map between requirements and code. |
| `.agents/skills/` | Supporting skills for preparing, defining and documenting the project. |

An **intention** defines the desired result, its domain context, success criteria, planned validation, constraints and ethical considerations. It is not a list of programming instructions. An **iteration** is the specific work performed to implement the selected intention. Global requirements (`REQ-XXX`) can be covered across several iterations.

## 4. Supporting skills

Skills are optional: you can manually edit documents following their templates. They are included in `.agents/skills/` and help prepare work without executing a development iteration themselves.

| Functional invocation | What it does |
| --- | --- |
| `/project-definition` | Creates, reads, completes or modifies the global definition through questions to the user. |
| `/environment` | Diagnoses the environment, checks actual capabilities and proposes missing installations. Installs or changes configuration only with authorization. |
| `/intention` | Recommends subsequent intentions based on requirements, the catalog, code map, tasks and available validations. Does not create an intention until one is selected, unless expressly delegated. |
| `/intention <name>` | Creates a new intention and completes it through questions, or reads and allows modification of an existing one. Does not activate execution. |
| `/documentation` | Exports the requirements catalog and traceability matrix in Markdown, CSV and PDF. Reflects recorded evidence; does not run application tests. |
| `/trace` | Answers natural-language traceability questions in read-only mode. Prioritizes the code map and documented links, consulting source code only when needed. |

### Invocation from the AI agent

Skill syntax and discovery depend on the agent used. The invocations above are functional names, not terminal commands or commands automatically registered by Sencif. Use your agent's native skill mechanism when available (for example, `$environment`, `$project-definition`, `$intention`, `$documentation` or `$trace` references when supported).

If your agent does not automatically discover `.agents/skills/`, you can use their instructions directly without moving files. For example, ask it:

> Use the skill in `.agents/skills/project-definition/SKILL.md` to define the existing application. Do not execute the iteration yet.

Consult [project-definition](.agents/skills/project-definition/SKILL.md), [environment](.agents/skills/environment/SKILL.md), [intention](.agents/skills/intention/SKILL.md), [documentation](.agents/skills/documentation/SKILL.md) and [trace](.agents/skills/trace/SKILL.md) for their complete procedures.

A supporting skill's instructions apply to that specific operation; reserve iteration execution for an explicit development request. Definition, intention recommendations and diagnostics do not imply approval or automatic execution of a plan.

## 5. First iteration: SimpleCalc tutorial

To try Sencif without touching an actual application, extract the package into a separate working directory and open it with your agent. Keep the example documents.

### Step 1. Read the global definition

Open [project-definition.md](.agents/project-definition.md). SimpleCalc defines addition (`REQ-001`), subtraction (`REQ-002`) and input validation (`REQ-003`), with a two-component architecture described in [arch.puml](.agents/arch.puml).

Run the `environment` skill to check Python, testing tools and SVG generation with PlantUML. Resolve blockers before developing.

### Step 2. Select the intention

Read [intention-example.md](.agents/intention-catalog/intention-example/intention-example.md). Its goal is to allow addition of two integers from the console, including input validation for the first increment. Subtraction is deferred.

The `.agents/iterations/current.conf` file is initially configured as follows:

```ini
iteration-name=iteration-1
intention-name=intention-example
first-work-plan=true
approved-plan=false
```

### Step 3. Generate the work plan

From the project root, ask the agent:

> Read AGENTS.md and execute the iteration specified in `.agents/iterations/current.conf` following Sencif's instructions.

The agent reads the definition and intention, retrieves or initializes the code map and generates this plan:

```text
.agents/iterations/iteration-1/intention-example.plan.md
```

The plan identifies the requirements covered by each use case (`UC-XXX`) and its tasks (`T-XXX`). With the above configuration, the agent stops after saving the plan. It must not create or modify tasks, code or validations at this stage.

### Step 4. Review and approve the plan

Check that the plan covers all success criteria, respects constraints and does not introduce features outside the intention. If you disagree, keep `approved-plan=false`, revise the definition or intention when the scope must change, and request planning again. You can also review and adjust the plan itself, preserving identifiers and consistency.

When satisfied with the plan, set `approved-plan` to `true` yourself:

```ini
iteration-name=iteration-1
intention-name=intention-example
first-work-plan=true
approved-plan=true
```

### Step 5. Execute implementation

Ask the agent again to execute the iteration specified in `current.conf`, using the same request from step 3. The agent checks the approved plan and continues with tasks if it is consistent. If functional changes to the approved plan are needed, it must stop and ask you to set `approved-plan=false` again.

During execution, tasks, code, tests, diagrams, validation and the cumulative map are created or updated. A task is checked only when complete, including its diagrams. If pending, it remains unchecked and the reason is recorded.

### Step 6. Check the result

Once the increment is implemented, run the following from the project root:

```bash
python main.py add 2 3
# Expected result: 5

python main.py add -4 1
# Expected result: -3

python main.py add 2 abc
# Clear error and nonzero exit code

python -m unittest discover -s tests
```

Use `python3` instead of `python` if that is how your interpreter is invoked. The outputs above are expectations of the intention, not results of tests already run: the package does not contain SimpleCalc's code.

Consult `intention-example.validation.md`, check all criteria and review code changes. The agent must identify failed or unexecuted tests; it cannot declare implementation complete with pending tasks, failed tests or unverified criteria.

### Step 7. Continue development

To decide on the next increment, use `intention` without specifying a name. The skill analyzes requirements and documented progress to recommend how to proceed. In SimpleCalc, after completing addition, a natural intention would be to add subtraction.

Define an intention, for example `subtract-integers`, and select a new iteration in `current.conf`:

```ini
iteration-name=iteration-2
intention-name=subtract-integers
first-work-plan=true
approved-plan=false
```

Repeat the same planning, review, execution and validation procedure. Do not delete previous iterations, their diagrams or incomplete tasks. To resume an existing iteration, select its original names and preserve its documents, identifiers and approval rules.

## 6. Iteration configuration

The four parameters in `.agents/iterations/current.conf` are:

| Parameter | Meaning |
| --- | --- |
| `iteration-name` | Name of the iteration directory within `.agents/iterations/`. |
| `intention-name` | Name of the intention directory and Markdown file, without extension. |
| `first-work-plan` | Selects execution mode: prior approval (`true`) or continuous (`false`). |
| `approved-plan` | User approval of the existing plan when `first-work-plan=true`. |

Exact planning behavior:

| `first-work-plan` | Situation | Agent action |
| --- | --- | --- |
| `true` | Plan does not exist | Creates the plan and stops, regardless of `approved-plan`. |
| `true` | Existing plan, `approved-plan=false` | Reviews, updates if necessary and stops. |
| `true` | Existing plan, `approved-plan=true` | Checks coverage and continues without changing functional content. Stops if functional changes are needed. |
| `false` | Any value of `approved-plan` | Creates or updates the plan and executes the complete iteration without stopping to request plan approval. |

Use `first-work-plan=true` and `approved-plan=false` when you want to review the plan before implementation. The agent does not set plan approval on the user's behalf. Approval of a plan does not mean implementation has been completed or validated.

### Execute a complete iteration without prior approval

If you prefer the agent to execute the iteration continuously, configure `current.conf`, for example, as follows:

```ini
iteration-name=iteration-1
intention-name=intention-example
first-work-plan=false
approved-plan=false
```

Ask the agent to execute the configured iteration following `AGENTS.md` and `.agents/index.md`. In this mode, with a single request and no need to manually approve the plan, the agent:

1. Retrieves or initializes the code map and creates or updates the work plan.
2. Creates or updates the tasks document and implements the planned tasks.
3. Generates the corresponding PlantUML and SVG diagrams.
4. Runs the necessary tests and validations, including regression tests.
5. Records results in the validation document and updates the cumulative code map.

The value of `approved-plan` is ignored when `first-work-plan=false`. No phase is skipped and no Sencif rules are relaxed: only the stop for plan approval is removed. If there are blockers, pending tasks or failed tests, the agent must record them without declaring implementation complete. This mode also does not remove permissions or confirmations required by the execution environment.

## 7. Artifacts and traceability

After completing the first iteration, the documentation structure will resemble the following (identifiers and actual number of tasks are determined by the plan):

```text
.agents/iterations/
├── current.conf
├── code-map.md
└── iteration-1/
    ├── intention-example.plan.md
    ├── intention-example.tasks.md
    ├── intention-example.validation.md
    └── artifacts/
        ├── T-001-components.puml
        ├── T-001-components.svg
        ├── T-001-sequence.puml
        ├── T-001-sequence.svg
        └── ...
```

- **Plan:** use cases, related requirements and planned tasks.
- **Tasks:** status through Markdown checkboxes and links to actual code (components, implementation elements and public operations), use cases and diagrams. Unperformed tasks remain unchecked.
- **Validation:** relates each success criterion to performed checks and results, including failures or unexecuted tests. Includes necessary regression tests.
- **Diagrams:** two per completed task, a component diagram and a sequence diagram. `.puml` files are editable sources and `.svg` files their navigable visual representations. They are actually generated with PlantUML and checked against code, with relative links to source files.
- **Code map:** cumulative index updated with each iteration's documentation. Preserves previous traceability and identifies reusable code without inspecting the whole repository.

The map must follow a hierarchy of nested Markdown lists:

```text
Requirement (REQ-XXX)
└── Use case (UC-XXX)
    └── Task (T-XXX)
        └── Associated code
            └── Relevant public operations
```

Use cases link to their corresponding plan through stable anchors; code is linked by file and the public operation is identified without line numbers. Tasks preserve history; the map represents current traceability.

For interactive traceability queries, use the `trace` skill. For example, ask which classes implement `REQ-001`, which requirements a method satisfies, or which tasks remain pending. Location queries use documented names and links without opening source code when the map is sufficient.

For a cross-project report, use the `documentation` skill. By default it generates Markdown, CSV and PDF with its exporter. The script requires Python and, for PDF generation with the included exporter, ReportLab in the selected interpreter. The skill provides alternatives and must declare limitations if a format cannot be produced.

## 8. Usage recommendations

- Maintain the global definition as the source of requirements and cross-cutting rules, and use intentions to specify functional increments.
- Channel scope changes through the corresponding documents, not improvised instructions that contradict planning. Preserve user approval and traceability.
- Review plans, validations, diagrams and generated code: agent involvement does not replace human verification.
- Keep historical documents and code in the same repository. When updating Sencif, review differences in its rules, templates and skills before incorporating them; never automatically replace your application's definition, catalog or iterations with another version's examples.

For the complete normative behavior, always consult [`.agents/index.md`](.agents/index.md). This README is an installation and usage guide, not a second source of framework rules.

## License and brand

Sencif is free for personal and commercial use under the [MIT License](LICENSE). Copyright (c) 2026 Antonio R. Padrón Ferrer. Projects developed with Sencif may retain their own license. Keep the MIT copyright and permission notice with copies or substantial portions of Sencif. The Sencif name and official logo are governed separately by the [brand policy](TRADEMARK.md).
