# OpenClone CLI Guide (v1.0.0)

`openclone` (and compatibility alias `aisdf`) provides both one-shot CLI commands and an interactive console.

## Essential Commands
- `openclone --version` -> `OpenClone 1.0.0`
- `openclone --help` -> Full command help
- `openclone doctor [--json]` -> 15-check diagnostic suite
- `openclone status [--json]` -> Workspace, registry, and integration summary
- `openclone setup` -> Initialize user configuration
- `openclone --desktop [--project <dir>]` -> Launch the dedicated OpenClone Desktop Terminal

## Interactive Console
Run `openclone` in a TTY terminal to enter the interactive shell (`OpenClone>`), supporting:
- Tab completion and command discovery (`help`, `help <group>`)
- Screen clear (`clear`, `cls`, `Ctrl+L`)
- Clean interrupt handling (`Ctrl+C`)
