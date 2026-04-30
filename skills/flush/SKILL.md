---
name: flush
description: "Archive session to MemPalace, then compress context to a 5% buffer. Compatible with Hermes Agent, OpenClaw, and other claw agents."
version: 1.2.0
author: Wicak + Hermes
license: MIT
metadata:
  hermes:
    tags: [memory, session, mempalace, compress, flush]
    related_skills: [recall]
  openclaw:
    tags: [memory, session, archive, compress]
    skill_type: session_management
  claw:
    standard_version: "1.0"
    required_tools: [file_write, shell_exec]
---

# /flush — Session Archive & Context Reset

**Works with:** Hermes Agent ✅ | OpenClaw ✅ | Other Claw Agents ✅

Archive the current session to long-term memory storage and compress the active context to a ~5% buffer for a fresh start.

## Universal Workflow (All Claw Agents)

1. **Archive** — Save session to persistent memory store
2. **Compress** — Reduce context to minimal buffer
3. **Restore** — Pull essential context for continuity
4. **Confirm** — Notify user of completion

---

## Hermes Agent Implementation

### Step 1 — Archive to MemPalace

```bash
python ~/.hermes/skills/flush/scripts/flush.py
```

Or via Hermes tools:
```python
from hermes_tools import terminal

terminal(command="/home/runner/workspace/hermes-agent/.venv/bin/python /home/runner/workspace/hermes-data/skills/flush/scripts/flush.py")
```

### Step 2 — Compress Context

Output `/compress` literal text (Hermes gateway intercepts this).

Or via terminal:
```bash
hermes --compress
```

### Step 3 — Restore Context

```bash
python ~/.hermes/skills/recall/scripts/recall.py "last conversation context"
```

---

## OpenClaw Implementation

### Step 1 — Archive Session

OpenClaw should implement a similar archival process. Example script location:
```
~/.openclaw/skills/flush/scripts/flush.py
```

The script should:
1. Locate active session JSONL file
2. Pipe into memory store (MemPalace-compatible format)
3. Print summary: `archived N messages -> M memories saved`

### Step 2 — Compress Context

OpenClaw command:
```bash
openclaw --compress-context
```

Or send compress signal via OpenClaw API.

### Step 3 — Restore Context

```bash
openclaw --recall "last conversation context"
```

---

## Generic Claw Agent Implementation

Any claw agent can implement this skill by following the contract:

### Required Capabilities
- **File Write** — Save archive files
- **Shell Exec** — Run archival scripts
- **Memory Store** — Persistent storage (MemPalace-compatible or equivalent)
- **Context Management** — Compress/reset active context

### Minimal Implementation

```python
# Pseudocode for any claw agent
def flush_skill():
    # 1. Archive
    result = shell_exec("python /path/to/flush.py")
    if result.exit_code != 0:
        return f"Error: {result.stderr}"
    
    # 2. Compress context
    compress_context()  # Agent-specific implementation
    
    # 3. Restore continuity
    context = recall_memory("last conversation")
    
    # 4. Confirm
    return f"Memory flushed. Archived messages to memory store. Context compressed."
```

---

## Configuration

### Hermes Agent
```yaml
# ~/.hermes/config.yaml
memory:
  store: mempalace
  path: ~/.hermes/mempalace
```

### OpenClaw
```yaml
# ~/.openclaw/config.yaml
session:
  archive: true
  memory_store: mempalace
```

### Generic Claw
Set environment variable:
```bash
export CLAW_MEMORY_STORE=mempalace
export CLAW_SKILLS_PATH=~/.claw/skills
```

---

## Scripts

### `scripts/flush.py`
Archive script (MemPalace-compatible). See Hermes Agent's implementation as reference.

### `scripts/flush_claw_generic.py`
Generic version for other claw agents:
```python
#!/usr/bin/env python3
"""
Generic flush script for claw agents.
Adapts to any agent with file/shell capabilities.
"""
import os
import json
import sys
from datetime import datetime

def archive_session(session_path, output_dir):
    """Archive session to JSONL format."""
    os.makedirs(output_dir, exist_ok=True)
    
    if not os.path.exists(session_path):
        print(f"Error: Session file not found: {session_path}", file=sys.stderr)
        return False
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output = os.path.join(output_dir, f"archive_{timestamp}.jsonl")
    
    # Copy session (implement actual archival logic)
    with open(session_path, 'r') as src, open(output, 'w') as dst:
        dst.write(src.read())
    
    print(f"archived session -> {output}")
    return True

if __name__ == "__main__":
    session = sys.argv[1] if len(sys.argv) > 1 else "session.jsonl"
    output = sys.argv[2] if len(sys.argv) > 2 else "./archives"
    success = archive_session(session, output)
    sys.exit(0 if success else 1)
```

---

## Pitfalls (All Agents)

- ❌ **Hardcoded paths** — Use `CLAW_HOME` or equivalent env var
- ❌ **Platform assumptions** — Check `CLAW_PLATFORM` env var (telegram, cli, discord, etc.)
- ❌ **Session detection** — Don't assume most recent = active; check `CLAW_SESSION_ID`
- ✅ **Error handling** — Always check script exit codes
- ✅ **Stderr for errors** — Keep error streams separate

---

## Testing

```bash
# Hermes Agent
hermes --test-skill flush

# OpenClaw
openclaw --test-skill flush

# Generic
python scripts/flush_claw_generic.py --test
```

---

**Contributions welcome!** Adapt this skill for your claw agent and submit a PR. 🦞