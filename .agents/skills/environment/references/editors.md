# Editor tools

Check the capabilities of the editor and profile used by the user. Distinguish local installation, remote profile, WSL and container. With an agent lacking editor access, complete terminal checks and leave visual ones pending; ask the user only for the specific check that cannot be performed.

| Capability | Necessity | Functional test |
| --- | --- | --- |
| PlantUML preview | Recommended | Open the test source and confirm its diagram appears and a temporary edit updates the preview |
| Interactive SVG viewer | Especially recommended | Open the SVG, zoom and pan, and click its relative link to open the correct source in the editor |
| Language or framework integrations | According to project definition | Check the required capability, such as compilation or debugging, in the actual context |

To test links, place the sample and its SVG in a temporary directory within the workspace if the viewer restricts navigation to its files. Verify the destination from the SVG's final location. Check an existing code link if the project already has linked diagrams. If the viewer does not support fragments or line numbers used by the project, state that limitation separately.

An image embedded in Markdown or a viewer that only displays the drawing does not establish link navigation. Leave uncheckable items pending.

## VS Code

If its CLI is available in the correct context, run:

```text
code --version
code --list-extensions --show-versions
```

Check the active profile and whether the extension is enabled. For other profiles or editor variants, adapt the invocation according to documentation.

Examples of extensions covering the agreed capabilities:

| Capability | Extension | Identifier |
| --- | --- | --- |
| PlantUML | [PlantUML](https://marketplace.visualstudio.com/items?itemName=jebbs.plantuml) | `jebbs.plantuml` |
| SVG with workspace links | [Clickable SVG Viewer](https://marketplace.visualstudio.com/items?itemName=Maxiik.clickable-svg-vscode) | `Maxiik.clickable-svg-vscode` |

Reuse an equivalent operational extension. Verify availability, compatibility and current requirements in its official listing before recommending installation. Use `code --install-extension <identifier>` only for an authorized installation in the agreed target profile. Preserve existing configuration and limit changes to the authorized scope.

## Other editors

Find equivalent capabilities in the editor's official catalog or plugin catalog. Verify compatibility, rendering method and relative navigation before proposing integration. Do not automatically transfer VS Code identifiers or commands to Visual Studio, JetBrains, Eclipse or other editors.

If no suitable integration exists, propose a compatible viewer or external workflow and explicitly state the capability it covers. Verify that links open code with the behavior the user needs.

## Official sources

- [VS Code: extensions and CLI management](https://code.visualstudio.com/docs/configure/extensions/extension-marketplace).
- Also consult the official listing and documentation for the chosen integration.
