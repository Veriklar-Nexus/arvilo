# How to Use ARVILO

This guide describes the ARVILO alpha as it is currently implemented. ARVILO is an early-stage, intent-driven AI Agent Platform; its full agent ecosystem is still under development.

## 1. Requirements

- Windows, Linux, or macOS on a platform supported by the runtime manifest.
- Permission to read and write inside the ARVILO project directory.
- Internet access for initial runtime preparation and Main update checks/downloads.
- A system-wide Python installation is not required for normal use. ARVILO prepares its pinned, project-managed Python runtime and tools.

## 2. Get the project

Clone or download the [ARVILO repository](https://github.com/Veriklar-Nexus/arvilo) and keep the project directory where you want it.

Open a terminal inside the ARVILO project directory, or one of its subdirectories. The local entry point searches upward for the project and uses that installation's own launcher and runtime.

## 3. Prepare the environment

Run Setup through the project-local entry point.

**Windows PowerShell**

```powershell
.\arvilo.cmd setup
```

**Linux or macOS**

```sh
./arvilo setup
```

Setup identifies the host, registers the project at its current location, prepares the pinned runtime and tools, creates the project virtual environment, synchronizes locked dependencies, and verifies the environment.

Run Setup again after moving the project or using it on a different operating system. Setup checks the current project location and host rather than relying on an old registration.

ARVILO keeps its managed runtime, tools, packages, caches, temporary files, and environment state under `essentials/runtime/`. Project registration and diagnostic logs are stored under `data/`. The launcher does not add a global command to PATH or modify your shell profile.

## 4. Available commands

Run commands through the local entry point.

| Command | Behavior |
|---|---|
| `arvilo help` | Displays available commands. |
| `arvilo version` | Displays the installed ARVILO version and release channel. |
| `arvilo setup` | Prepares or repairs the project environment. |
| `arvilo doctor` | Runs Setup and environment diagnostics; it does not repair issues. |
| `arvilo start` | Checks readiness and starts Qivra. |
| `arvilo update` | Checks the official ARVILO `main` branch and offers an available update. |

Windows examples:

```powershell
.\arvilo.cmd help
.\arvilo.cmd version
.\arvilo.cmd doctor
.\arvilo.cmd start
.\arvilo.cmd update
```

Linux or macOS examples:

```sh
./arvilo help
./arvilo version
./arvilo doctor
./arvilo start
./arvilo update
```

On Windows, you can optionally enable the bare `arvilo` command for the current PowerShell session:

```powershell
. .\core\launcher\windows\Enable-ARVILO.ps1
```

This is session-only. It does not modify PATH or your PowerShell profile.

## 5. Start ARVILO

Run `arvilo start` after Setup has completed successfully. The current application entry point starts Qivra, ARVILO's CEO / Main Brain, and displays the initial welcome experience.

The full conversational agent runtime, model/provider connectivity, agent delegation, and the broader specialized-agent ecosystem are not yet implemented. The current Qivra welcome experience should not be mistaken for the completed platform.

## 6. Check and apply Main updates

Run:

```text
arvilo update
```

The command checks the exact latest commit on the official GitHub `main` branch. It requires this project to be a Git checkout whose `origin` points to `Veriklar-Nexus/arvilo`. The check is read-only until you explicitly select an available update.

- When the installed commit matches GitHub `main`, ARVILO reports that it is up to date.
- When a different Main commit is available, ARVILO displays an update prompt. Press `1` to apply it or `Esc` to cancel without changes.
- Channel flags such as `--main`, `--release`, and `--check` are not supported. The current CLI checks Main only.
- Release-package installation is deferred until the release workflow is implemented.

The Main updater downloads and validates the selected source snapshot, applies eligible application files, reconciles the environment through Setup, and runs post-update verification. It preserves Git metadata, `data/`, the local `dev/` workspace, the managed runtime, and locally modified files.

**Important:** a verified pre-update backup and automatic rollback are not available yet. An interruption or failed update may require manual repair. Do not interrupt the updater while it is applying files, and review the project-local logs under `data/logs/` if an error is reported.

## 7. Troubleshooting and project data

- Run commands from inside the ARVILO project directory, using `arvilo.cmd` on Windows or `./arvilo` on Linux/macOS.
- Run `arvilo setup` if the project environment has not been prepared or needs repair.
- Run `arvilo doctor` to identify Setup and environment issues.
- Review diagnostic logs under `data/logs/`. Remove credentials and other sensitive information before sharing a log.
- Keep API credentials, private keys, and other secrets out of source files, examples, logs, and public issue reports.

ARVILO is currently an alpha project. It has no public stable release and should not be treated as production-ready software or relied upon to protect sensitive production data.