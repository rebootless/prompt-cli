# Prompt-CLI

Terminal client for the [Google Gemini API](https://ai.google.dev) with markdown rendering.
Installed as `ask`.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Bash](https://img.shields.io/badge/Bash-5.0%2B-4EAA25?logo=gnubash&logoColor=white)](https://www.gnu.org/software/bash/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Debian](https://img.shields.io/badge/Debian-12%20%7C%2013-A81D33?logo=debian&logoColor=white)](https://www.debian.org)
[![Ubuntu](https://img.shields.io/badge/Ubuntu-22.04%20%7C%2024.04%20%7C%2026.04-E95420?logo=ubuntu&logoColor=white)](https://ubuntu.com)

## Why This Exists

A lightweight way to query Google Gemini from the terminal without installing a full agent.

- One command → one answer
- Free tier via Google AI Studio (no card required to start)
- Markdown rendered as ANSI in the terminal
- No conversation history, no tools, no file access — by design

If you need an agent that edits files, runs shell commands, or keeps chat context, use the official [Gemini CLI](https://github.com/google-gemini/gemini-cli) instead.

## Usage

### Syntax

```bash
ask [--model NAME] <text>      Send <text> as a prompt and print the response
ask --models                   List models that support generateContent
ask --setup                    Enter the API key (only if not set yet)
ask --reset                    Clear the stored API key and enter a new one
ask --help                     Show this help
```

### Examples

```bash
ask "explain bash syntax"
ask --model gemini-3.8-flash "review this diff"
```

## Structure

```text
prompt-cli/
├── ask            # entry point: argument parsing + orchestration only
├── install.sh     # copies files into place, sets up PATH, installs deps
├── uninstall.sh   # reverses install.sh
├── lib/
│   ├── paths.sh   # shared path/config constants (sourced by all three scripts above)
│   ├── ui.sh      # colors, box-drawing helpers
│   ├── config.sh  # API key setup/reset
│   ├── api.sh     # Gemini request + timing
│   └── render.py  # markdown -> ANSI renderer (rich)
└── README.md
```

## Quick Install

```bash
rm -rf /tmp/prompt-cli && git clone https://github.com/rebootless/prompt-cli /tmp/prompt-cli && cd /tmp/prompt-cli && chmod +x install.sh && ./install.sh && source ~/.bashrc && ask --setup
```

The installer sets up dependencies, copies the CLI files to `~/.local/lib/prompt-cli/`, creates a symlink at `~/.local/bin/ask`, and configures `PATH` in `~/.bashrc` using an idempotent marker block.

## Getting an API Key

1. Open [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with a Google account
3. Create an API key (free tier is available)
4. Run:

```bash
ask --setup
```

Paste the key when prompted. It is stored at ~/.config/prompt-cli/keys.env.

To replace the key later:

```bash
ask --reset
```

## Quick Uninstall

```bash
rm -rf /tmp/prompt-cli && git clone https://github.com/rebootless/prompt-cli /tmp/prompt-cli && cd /tmp/prompt-cli && chmod +x uninstall.sh && ./uninstall.sh
```

Removes the installed files and PATH block. Asks separately before deleting `~/.config/prompt-cli` (your stored API key), since that step is irreversible.

> [!NOTE]
> - The API key is stored in `~/.config/prompt-cli/keys.env` with `chmod 600` permissions.
> - `ask` resolves its own real path at runtime, so `lib/` is located relative to the installation directory without hardcoded paths.
> - `prompt` is already used by oh-my-bash.

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
