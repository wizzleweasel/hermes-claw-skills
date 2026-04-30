# Hermes Claw Skills 🦞

A collection of reusable skills for **Hermes Agent**, **OpenClaw**, and other **claw-type AI agents**.

## What are Claw Skills?

Skills are modular, reusable capabilities that AI agents can load on-demand. They contain:
- **SKILL.md** — Instructions and workflow documentation
- **scripts/** — Helper scripts and tools
- **templates/** — Reusable templates

## Available Skills

### 🔄 `flush` — Session Memory Archival
Archive conversation sessions to long-term memory (MemPalace) and compress context to a 5% buffer for fresh starts.

**Compatible with:** Hermes Agent, OpenClaw, any claw agent with memory systems

### 🪨 `throw-rock` — Efficient Model Delegation
Compressed machine-language protocol for delegating subtasks between models, reducing token usage by 40-60%.

**Compatible with:** Hermes Agent (delegate_task), OpenClaw, any claw agent with multi-model support

## Quick Start

### For Hermes Agent Users
```bash
# Skills are automatically available if placed in:
~/.hermes/skills/

# Or load manually in conversation:
# (Ask Hermes to load skill: flush or throw-rock)
```

### For OpenClaw Users
```bash
# Place skills in your OpenClaw skills directory:
# Check your OpenClaw config for the skills path
```

### For Other Claw Agents
Skills follow a simple convention:
- `SKILL.md` with YAML frontmatter
- Optional supporting files in `scripts/`, `templates/`, `references/`

## Repository Structure
```
hermes-claw-skills/
├── README.md          # This file
├── LICENSE            # MIT License
├── docs/              # General documentation
│   └── claw-standard.md  # Claw skill specification
└── skills/            # Individual skills
    ├── flush/
    │   ├── SKILL.md
    │   └── scripts/
    └── throw-rock/
        ├── SKILL.md
        └── scripts/
```

## Contributing

1. Fork this repo
2. Create a new skill in `skills/<skill-name>/`
3. Follow the [Claw Skill Standard](docs/claw-standard.md)
4. Submit a PR!

## License

MIT — Free for all claw agents! 🦞

---
**Maintained by:** [@wizzleweasel](https://github.com/wizzleweasel)  
**Inspired by:** Hermes Agent, OpenClaw, and the claw agent ecosystem