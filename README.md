# Hermes OSS - 100% Open Source Local Agent Orchestrator (99.9% Hardened)

**Hermes** is the open source meta-orchestrator / control plane for running a powerful, multi-model, multi-tool agent system on your local machine with maximum security ("blinda o local").

It is designed to be **100% open source with zero artificial limitations**. You own the code, the routing logic, the security model, and the data. Fork it, modify the model preferences, add your own tools, run 100% locally with open weights — no vendor lock-in in the glue layer.

This repo contains the **custom open glue** (the parts that make everything work together securely and conveniently on macOS). It works on top of battle-tested components like OpenClaw (multi-channel gateway + skills, MIT) and direct model providers.

## Core Philosophy (what makes it 99.9% + 100% OSS)

- **Secrets**: Everything sensitive lives **only in macOS Keychain**. Never in files, .env, json, scripts, or git. The code fetches at runtime via `security find-generic-password`.
- **Local only**: Dashboard server, APIs, everything binds to 127.0.0.1. No unnecessary network exposure.
- **Integrity & Audit**: `hermes doctor` includes file hash verification, permission audits, secret-leak scans in custom text, bind checks, etc.
- **Strict permissions**: 700/600 on custom files and dirs by default.
- **Full control**: You decide which key for which provider, which model for "Hermes" vs "all agents", when to fallback. No hard-coded closed decisions in the orchestrator.
- **Open models first**: Designed to work beautifully with Ollama + open weights (DeepSeek, Qwen, Gemma, Llama, etc.). The "Novas" keys are for when you want frontier performance; the system degrades gracefully to local.
- **No limitations**: The code is MIT. You can remove any provider, add any OpenAI-compatible endpoint, run without any cloud keys at all.

## What is included (the open source parts)

- `bin/hermes` — the main CLI wrapper, subcommands (dashboard, doctor with 99.9% checks, hierarchy, guardian, etc.), Keychain loader (prefers your "Novas").
- `dashboard/` — self-contained cinematic professional minimal HTML/JS dashboard + generator script (pure stdlib python server when served). Shows hierarchy, posture, agents, channels, models config, redacted credential status.
- `scripts/` — pure-python xlsx creator (no pandas/openpyxl needed), example PDF table extractors (from the Casa da Cópia price lists).
- `brand/` — extracted brand kit (colors with HEX/RGB/CMYK, versions) from the Visual Identity Manual, ready for theme-factory / design skills.
- `docs/` — additional reference (skills inventory, etc.).
- Example LaunchAgent plist and hardening notes.

Previous extractions (price tables for Mapel/Salvador, full brand rules) are examples of what you can build on top.

## Security Model (blinda o local ao máximo — 99.9%)

- All API keys, tokens, passwords, DB strings, SSH creds, GitHub PATs etc. → Keychain only.
- `hermes doctor` now runs extended 99.9% checks on every invocation:
  - Strict perms audit.
  - SHA256 integrity of the critical custom files (tamper detection).
  - Grep for common secret patterns in the custom text files we control (should always be 0).
  - Local services must listen only on 127.0.0.1.
  - Plist / launch agent sanity.
- Dashboard and local server are localhost-only.
- The .app bundle + Desktop icon + guardian LaunchAgent give you "always there" without weakening security.
- You can run with zero cloud keys (pure Ollama) and still have the full orchestration, dashboard, sub-agents, skills, channels (via local bridges if you build them), etc.

This is as close to "99,9%" local blind as practical on a macOS user machine without going full air-gapped or SELinux-style (which mac doesn't have).

## 100% Open Source, No Limitations — How to achieve it

1. Use only open weights via Ollama for as much as possible (the system already supports local models in the OpenClaw config).
2. The orchestration/routing/dashboard/glue in this repo is fully yours (MIT).
3. Model routing is explicit in `openclaw.json` (agents list + defaults) + the preference logic in the hermes wrapper. Change it however you want.
4. Add any new provider by editing the fetch in `load_hermes_keys` / the gateway wrapper and the provider block in openclaw.json. No closed gates.
5. The dashboard HTML/JS is auditable and modifiable. The server is ~50 lines of stdlib python.
6. All the PDF → structured data (price tables, brand kit) extractors are included as open examples.

You are not locked to any specific runtime or cloud. This is the "de um jeito" — a clean, hardened, fully owned local control plane.

## Quick Start (on a fresh Mac)

1. Clone this repo.
2. `./bin/hermes doctor` (will record initial hashes, apply recommendations).
3. Store your keys in Keychain (the script supports many; see `load_hermes_keys`).
4. Configure your providers in `~/.openclaw/openclaw.json` (or whatever runtime you use) pointing to env names like `DEEPSEEK_API_KEY`, `ANTHROPIC_API_KEY`, `XAI_API_KEY`, and local Ollama.
5. `~/hermes-oss/bin/hermes dashboard --serve` (or install the .app).
6. Enjoy the control center. All model decisions, all secret handling, all the glue is open and under your control.

For the heavy runtime (channels, sub-agents, skills execution), it currently layers on OpenClaw (which itself is open source per its repository license). You can swap the execution backend if you want — the Hermes layer just decides *which* model/key to use and provides the unified dashboard + security gate + orchestration helpers.

## The "Novas" vs old keys philosophy

The code prefers keys stored under `-new` service names (deepseek-new, claude-anthropic-new-*, xai-grok-new, etc.). If a "new" key has no balance/credits, it falls back to the old one you also stored. This matches the "se n tiver saldo, troca para q tem" requirement while keeping everything in Keychain.

## Previous work that is now open (examples)

- Full extraction + structured CSVs + minimal valid XLSX of the two price tables (Mapel equipment, Salvador services).
- Brand kit JSON + MD from the Visual Identity Manual (colors, versions).
- The pure-python XLSX generator used to produce them.

These live in the repo as `scripts/` and `brand/`.

## Contributing / Forking

MIT. Do whatever. The goal is maximum local power + maximum transparency + zero limitations in the parts you control.

If you improve the doctor checks, the dashboard, add cross-platform Keychain alternatives (secret-tool, pass + age, 1Password CLI), or make it even easier to run 100% local — PRs welcome (or just fork).

## Disclaimer

This is a personal power-user setup. It gives you enormous capability and also requires you to be responsible with the keys you store and the agents you run. The 99.9% refers to the *local machine surface* for the orchestration layer (Keychain + perms + integrity + local-only). Cloud providers, the models themselves, and the base runtime still have their own security models.

Run `hermes doctor` often. It is your friend.

---

Made to be owned by you.
EOF
echo "Main OSS README.md written (comprehensive, explains 99.9% hardening + 100% open source no limitations philosophy, Ollama path, Keychain model, etc.)."