# How to Use ARVILO

This guide describes the ARVILO alpha as it is currently implemented. ARVILO is an early-stage, intent-driven AI Agent Platform; its full specialized-agent ecosystem is still under development.

The ARVILO command is the same on every supported operating system. After enabling the command in your terminal session, use `arvilo` for every operation. You do not need to use different command names or command prefixes for different operating systems.

## 1. Requirements

- Windows, Linux, or macOS on a platform supported by the runtime manifest.
- PowerShell on Windows, or Bash/Zsh on Linux and macOS for the current session activation helper.
- Permission to read and write inside the ARVILO project directory.
- Internet access for initial runtime preparation and Main update checks/downloads.
- A system-wide Python installation is not required for normal use. ARVILO prepares and manages its pinned Python runtime and tools inside the project.

## 2. Get the project

Clone or download the [ARVILO repository](https://github.com/Veriklar-Nexus/arvilo) and keep the project directory where you want it.

Open your terminal at the ARVILO project root. You only need to enable the command once in each new terminal session.

## 3. Enable the ARVILO command

ARVILO provides a session activation helper for each supported shell. This makes the same `arvilo` command available in the current terminal session. It does not permanently change your PATH, shell profile, registry, or system configuration.

Run the matching activation line once from the project root:

| Terminal | Session activation |
|---|---|
| Windows PowerShell | `. (Join-Path (Get-Location).Path 'core\launcher\windows\Enable-ARVILO.ps1')` |
| Linux or macOS (Bash/Zsh) | `. core/launcher/posix/activate.sh` |

After activation, the command is the same everywhere:

```text
arvilo help
arvilo version
arvilo setup
```

Keep using the same terminal session while working with ARVILO. When you open a new terminal, enable the command again. You can then run ARVILO commands from the project root or from any directory inside that project.

## 4. Prepare the environment

Run:

```text
arvilo setup
```

Setup identifies the host operating system and architecture, registers the project at its current location, prepares the pinned runtime and tools, creates the project virtual environment, synchronizes locked dependencies, and verifies the environment.

Run Setup again after moving the project or using it on a different operating system. Setup checks the current project location and host rather than relying on an old registration.

ARVILO keeps its managed runtime, tools, packages, caches, temporary files, and environment state under `essentials/runtime/`. Project registration and diagnostic logs are stored under `data/`.

## 5. Available commands

All commands use the same format on Windows, Linux, and macOS.

| Command | Behavior |
|---|---|
| `arvilo help` | Displays available commands and usage. |
| `arvilo version` | Displays the installed ARVILO version and release channel. |
| `arvilo setup` | Prepares or repairs the project environment. |
| `arvilo doctor` | Checks the prepared environment and reports detected issues. It does not repair them. |
| `arvilo start` | Checks readiness and starts Qivra. |
| `arvilo update` | Checks the official ARVILO `main` branch and offers an available update. |

## 6. Start ARVILO

After Setup has completed successfully, run:

```text
arvilo start
```

The current application entry point starts Qivra, ARVILO's CEO / Main Brain, and displays the initial welcome experience.

The full conversational agent runtime, model/provider connectivity, agent delegation, and the broader specialized-agent ecosystem are not yet implemented. The current Qivra welcome experience should not be mistaken for the completed platform.

## 7. Check and apply Main updates

Run:

```text
arvilo update
```

The command checks the exact latest commit on the official GitHub `main` branch. It requires this project to be a Git checkout whose `origin` points to `Veriklar-Nexus/arvilo`. The check is read-only until you explicitly select an available update.

- When the installed commit matches GitHub `main`, ARVILO reports that it is up to date.
- When a different Main commit is available, ARVILO displays an update prompt. Choose `1` to apply it or press `Esc` to cancel without changes.
- Channel flags such as `--main`, `--release`, and `--check` are not supported. The current CLI checks Main only.
- Release-package installation is deferred until the release workflow is implemented.

The Main updater downloads and validates the selected source snapshot, applies eligible application files, reconciles the environment through Setup, and runs post-update verification. It preserves Git metadata, `data/`, the local `dev/` workspace, the managed runtime, and locally modified files.

**Important:** a verified pre-update backup and automatic rollback are not available yet. An interruption or failed update may require manual repair. Do not interrupt the updater while it is applying files, and review the project-local logs under `data/logs/` when an error is reported.

## 8. Troubleshooting and project data

- Confirm that the current terminal session has been enabled using the activation step above.
- Run `arvilo setup` when the project environment has not been prepared or needs repair.
- Run `arvilo doctor` to identify Setup and environment issues.
- Run commands from the ARVILO project root or one of its subdirectories.
- Review diagnostic logs under `data/logs/`. Remove credentials and other sensitive information before sharing a log.
- Keep API credentials, private keys, and other secrets out of source files, examples, logs, and public issue reports.

ARVILO is currently an alpha project. It has no public stable release and should not be treated as production-ready software or relied upon to protect sensitive production data.
