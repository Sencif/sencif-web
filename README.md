# Sencif-Web

**Official website of Sencif — built using Sencif itself.**

Sencif is a lightweight, intention-driven software development framework for AI agents, with iterative development and document-based traceability. This repository contains the source code of its official website and the complete documentation and development artifacts produced using the framework.

The website serves both as an introduction to Sencif and as a real-world example of its use in a software project.

## Project scope

- Present Sencif, its principles and its development workflow.
- Explain its installation, document structure and supporting skills.
- Provide practical examples and access to official resources and releases when available.
- Offer equivalent English and Spanish content, with responsive and accessible navigation.

## Technology

HTML5, native CSS and JavaScript only where needed. The website uses independent HTML pages for each language and shared visual resources, without frontend or CSS frameworks, a backend, a database or a production build step.

PlantUML and Playwright CLI are development and verification tools, not website runtime dependencies.

## Repository structure

| Path | Purpose |
| --- | --- |
| `AGENTS.md` | Entry point for AI agent instructions. |
| [`.agents/`](.agents/) | Sencif instructions, project documentation, intentions, iterations and traceability artifacts. |
| [`.agents/project-definition.md`](.agents/project-definition.md) | Approved global project definition. |
| [`.agents/resources/`](.agents/resources/) | Approved desktop and mobile mockups and brand assets. |
| `docs/` | Static website and shared assets; GitHub Pages publication root. |
| `docs/es/` | Spanish pages; English pages are located directly under `docs/`. |
| `tests/` | Automated tests, as required by the implemented increments. |

The website and test directories will be populated as the project evolves. The entire `.agents/` directory is retained in the repository to make the development process inspectable; it is not part of the website's publication root.

## Development with Sencif

The project follows the procedure defined in [`AGENTS.md`](AGENTS.md) and [`.agents/index.md`](.agents/index.md), respecting the global project definition.

Each iteration develops a selected intention, creates the corresponding plan and technical tasks, implements and verifies the increment, records the validation results and updates the cumulative code map according to Sencif's rules.

To prepare the environment and select the next intention, use the [`environment`](.agents/skills/environment/SKILL.md) and [`intention`](.agents/skills/intention/SKILL.md) skills through your AI agent. Select and configure the iteration in [`.agents/iterations/current.conf`](.agents/iterations/current.conf) before requesting its execution. Skill invocation depends on the agent; these are not automatically registered terminal commands.

The historical iteration documents and code map will provide traceability from requirements to implemented code as development progresses.

## Running locally

Once the first website increment is implemented, serve the `docs/` directory using a static HTTP server. For example, if Python 3 is installed, run from the repository root:

```sh
python -m http.server 8000 --directory docs
```

Open `http://localhost:8000/` for English or `http://localhost:8000/es/` for Spanish. No frontend build is required.

## Official resources and publication status

- Framework: <https://github.com/Sencif/Sencif>
- Framework releases: <https://github.com/Sencif/Sencif/releases>
- Website source: <https://github.com/Sencif/sencif-web>
- Planned public website: <https://sencif.github.io/sencif-web/>

The repositories are currently private. The website will be published through GitHub Pages from `docs/` after authorization. The first Sencif release is planned after completion of Sencif Web; the releases URL is not a link to an available distribution package yet.

## License and brand

See [LICENSE](LICENSE) for the MIT license and [TRADEMARK.md](TRADEMARK.md) for the Sencif name and logo policy. The approved visual resources are documented in [brand.md](.agents/resources/brand/brand.md).

**Simplicity · Iteration · Traceability**
