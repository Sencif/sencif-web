# General tools

## Detection without installations

- In POSIX shells, use `command -v <executable>`; in PowerShell, `Get-Command <executable> -ErrorAction SilentlyContinue`.
- Also check local paths and wrappers declared by the project. Absence from `PATH` does not establish that a tool is not installed.
- Check the version of the effective executable, not one on another host. Read only necessary variables; avoid dumping the entire environment or credentials.
- Run each test with a reasonable timeout and retain the command, target, exit code and relevant result. Distinguish incompatibility, permissions, network and missing installation when evidence permits.

## Git

Consider it required when the project uses version-controlled documents or code. Check `git --version`; in the project, run `git rev-parse --show-toplevel` and `git status --short` to confirm the working copy is accessible. If no repository exists, distinguish this from Git being absent. Do not initialize a repository, create commits or modify its configuration during diagnosis.

## PlantUML and SVG output

Consider the capability to convert Sencif's PlantUML sources to SVG required. Reuse the existing method: executable, JAR, editor integration, container or service already specified by the project. Validate agent access and editor preview separately when both must generate SVG.

1. Locate PlantUML and obtain its version with the option supported by the installation. For the classic CLI or JAR, `plantuml -version` or `java -jar /path/plantuml.jar -version` usually works.
2. Copy `assets/plantuml-check.puml` to a temporary directory. Preserve its name so the relative link to its source remains valid.
3. Generate SVG with the detected method. Examples for compatible local installations:

   ```text
   plantuml -tsvg /path/temporary/plantuml-check.puml
   java -jar /path/plantuml.jar -tsvg /path/temporary/plantuml-check.puml
   ```

4. Check the exit code and existence of `plantuml-check.svg`. Verify that it is XML with an SVG root, contains the literal labels `Source` and `Result`, and preserves an `href` or `xlink:href` link to `./plantuml-check.puml`. Reject error outputs even when they are valid SVGs.
5. Open the result when a viewer is available. If the project uses other diagram types or configuration, also check an existing representative source, generating temporary output without overwriting its artifacts.

Use Java only if the chosen method requires it. Check `java -version` and JAR execution; do not require a full JDK to run PlantUML when the available runtime suffices.

Check Graphviz when required by the engine and diagrams used. Locate `dot`, run `dot -V` and verify rendering. A distribution may include it or use another engine; do not duplicate an installation that already works.

An editor extension alone does not establish that the agent can render. A server must be accessible from the context requiring it and permitted by the project. Confirm authorization before sending project sources to a new external service.

## Official sources

Consult documentation corresponding to the effective version and method:

- [Git](https://git-scm.com/doc).
- [PlantUML: command line](https://plantuml.com/command-line).
- [PlantUML: SVG and links](https://plantuml.com/svg).
- [PlantUML: Graphviz](https://plantuml.com/graphviz-dot).
