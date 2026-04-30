# Claw Skill Standard v1.0

This document defines the standard for creating skills compatible with **Hermes Agent**, **OpenClaw**, and other **claw-type AI agents**.

## Skill Structure

```
skill-name/
├── SKILL.md          # Main skill file (required)
├── scripts/          # Helper scripts (optional)
├── templates/        # Reusable templates (optional)
├── references/       # Reference docs (optional)
└── assets/          # Images, files (optional)
```

## SKILL.md Format

Skills use Markdown with YAML frontmatter:

```markdown
---
name: skill-name
description: "Brief description of what this skill does."
version: 1.0.0
author: Author Name
license: MIT
metadata:
  hermes:
    tags: [tag1, tag2]
    related_skills: [other-skill]
  openclaw:
    tags: [tag1, tag2]
    skill_type: category
  claw:
    standard_version: "1.0"
    required_tools: [tool1, tool2]
---

# Skill Title

Skill documentation in Markdown...
```

## Frontmatter Fields

| Field | Required | Description |
|-------|----------|-------------|
| `name` | ✅ | Skill identifier (lowercase, hyphens) |
| `description` | ✅ | Brief summary (max 200 chars) |
| `version` | ✅ | Semantic version (e.g., 1.0.0) |
| `author` | ✅ | Author name or org |
| `license` | ✅ | License (MIT, Apache-2.0, etc.) |
| `metadata` | ❌ | Agent-specific metadata |

## Metadata Sections

### `hermes` (Hermes Agent)
```yaml
hermes:
  tags: [list, of, tags]
  related_skills: [skill1, skill2]
```

### `openclaw` (OpenClaw)
```yaml
openclaw:
  tags: [list, of, tags]
  skill_type: category_name
```

### `claw` (Generic Claw Standard)
```yaml
claw:
  standard_version: "1.0"
  required_tools: [tool1, tool2]
  required_env: [ENV_VAR1]
```

## Skill Documentation Guidelines

1. **Clear title** — Use emoji + descriptive title
2. **Compatibility badge** — Show which agents are supported
3. **Step-by-step instructions** — Numbered steps with code blocks
4. **Examples** — Real-world usage examples
5. **Pitfalls** — Common mistakes to avoid
6. **Testing** — How to test the skill

## Example Template

```markdown
---
name: my-skill
description: "What this skill does."
version: 1.0.0
author: Your Name
license: MIT
metadata:
  hermes:
    tags: [category]
  openclaw:
    tags: [category]
  claw:
    standard_version: "1.0"
---

# My Skill 🎯

**Works with:** Hermes Agent ✅ | OpenClaw ✅ | Other Claw Agents ✅

Brief description of what this skill does.

## Workflow

1. **Step One** — Do something
2. **Step Two** — Do something else
3. **Step Three** — Finish up

## Usage

### Hermes Agent
\```bash
# Example command
\```

### OpenClaw
\```bash
# Example command
\```

### Generic Claw
\```python
# Pseudocode
\```

## Examples

\```bash
# Real example
\```

## Pitfalls

- ❌ **Don't do this**
- ✅ **Do this instead**

## Testing

\```bash
# Test command
\```
```

## Contributing

1. Fork the repo
2. Create your skill in `skills/skill-name/`
3. Follow this standard
4. Submit a PR!

---

**Questions?** Open an issue or ping [@wizzleweasel](https://github.com/wizzleweasel)