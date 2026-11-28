# Project-specific tools

## Derive needs

Obtain them from `project-definition.md`, its referenced contracts and relevant manifests or scripts. Associate each tool with a documented need. Distinguish tools for development, compilation, execution, testing and deployment; check only those necessary for the requested scope.

| Documented need | Minimum check |
| --- | --- |
| SDK, runtime or compiler | Compatible version and minimal build or execution using project configuration |
| Dependency manager | Executable and access to existing dependencies; separate restoration requiring downloads |
| Automated testing | Discovery or execution of a small relevant test, if available |
| Web development and browser validation | Local startup when appropriate, and opening, interaction and result verification through Playwright CLI |
| Retro platform or another specific target | Compilation for the target and minimal execution in the authorized emulator using its native mechanisms |

Reuse project scripts and tools. When a test involves downloading packages or browsers, changing configuration or altering permanent project files, separate those actions from diagnosis and apply the corresponding authorization. A disposable sample outside functional code may be used to check the toolchain. Do not replace project-selected compilers or emulators.

## Playwright CLI for web projects

Consider it required when a web project needs browser validation. Mark it not applicable for projects without that need. Use the compatible CLI invocation already installed in the environment; its presence on another machine does not establish agent access.

1. Detect Node.js, the manager used by the project and the actual CLI. Check available versions and `playwright-cli --help`, or help for the equivalent local invocation. Review documentation for that version to confirm commands, requirements and browser compatibility.
2. If only a local installation exists, use its binary directly or an invocation preventing implicit downloads, such as `npx --no-install playwright cli --help` when supported by that version. Test runner help alone does not verify the interactive CLI.
3. Check that a compatible browser exists and can be launched. Treat missing CLI, missing browser and launch failure separately. If the attempt triggers automatic installation, stop that action until download authorization is obtained.
4. Copy `assets/browser-check.html` to a temporary directory and serve it via HTTP on loopback with an available tool. Choose a free port. With Python available, for example, run `python3 -m http.server <port> --bind 127.0.0.1` in that directory.
5. Create a dedicated browser session for this check. Open the local URL, obtain a snapshot, fill the field labeled `Test text` with `environment-ok`, click the button labeled `Check` and verify that `Result: environment-ok` appears. Obtain element references from the current snapshot; do not invent them.
6. Close only the session and server created for this test. If application checking was also requested, use the project's prescribed startup and a relevant harmless interaction; distinguish that result from the sample result.

Illustrative sequence; substitute actual port, session and references, and adapt syntax to the available version:

```text
playwright-cli -s=environment-check-<id> open http://127.0.0.1:<port>/browser-check.html
playwright-cli -s=environment-check-<id> snapshot
playwright-cli -s=environment-check-<id> fill <ref-input> environment-ok
playwright-cli -s=environment-check-<id> click <ref-button>
playwright-cli -s=environment-check-<id> snapshot
playwright-cli -s=environment-check-<id> close
```

Retain interaction results and execution context. A browser that opens a page but does not complete the interaction leaves the test unpassed. Headless mode can establish automation if it meets project needs; state any pending visual verification.

Use official documentation to prepare installation of the CLI, browser binaries and any necessary system dependencies. Present actions and scope before requesting authorization not already granted. Do not install an MCP server as a consequence of needing web automation.

## Official sources

- [Microsoft Playwright CLI](https://github.com/microsoft/playwright-cli).
- [Playwright browsers](https://playwright.dev/docs/browsers).
- Consult official sources for the project's selected SDK, compiler or emulator before proposing installation or configuration.
