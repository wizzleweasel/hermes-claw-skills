---
name: throw-rock
description: "Efficient model-to-model delegation using compressed 'machine language' protocol. Reduces token usage by 40-60%. Works with Hermes Agent, OpenClaw, and other claw agents."
version: 1.1.0
author: Wicak + Hermes
license: MIT
metadata:
  hermes:
    tags: [delegation, efficiency, groq, token-optimization, protocol]
    related_skills: []
  openclaw:
    tags: [delegation, efficiency, multi-model, token-optimization]
    skill_type: model_management
  claw:
    standard_version: "1.0"
    required_tools: [delegate_task, model_call]
---

# Throw Rock 🪨 → 🤖

**Works with:** Hermes Agent ✅ | OpenClaw ✅ | Other Claw Agents ✅

Efficient delegation protocol that uses **compressed machine language** between models to minimize token usage.

## Concept

Instead of natural language exchange between main model and helper:

```
Natural Language (expensive)     Machine Language (efficient)
┌─────────────────────┐          ┌──────────────────────┐
│ "Please analyze     │    →     │ {"action": "analyze",│
│  this codebase     │          │  "path": "/app",     │
│  and tell me what   │          │  "format": "json"}   │
│  it does..."        │          │                      │
└─────────────────────┘          └──────────────────────┘
        ~800 tokens                       ~200 tokens
         (62% savings!)
```

---

## Universal Protocol (All Claw Agents)

### Task Format (Main → Helper)

```json
{
  "task_id": "unique_id",
  "action": "execute_code|read_file|terminal|search_files|write_file|patch",
  "params": {
    // Action-specific parameters
  },
  "context": {
    "project_path": "/path/to/project",
    "dependencies": ["list", "of", "context"],
    "constraints": ["no_side_effects", "read_only"]
  },
  "output_format": "json|raw|summary",
  "reasoning": false
}
```

### Response Format (Helper → Main)

```json
{
  "task_id": "unique_id",
  "status": "success|error|partial",
  "data": {
    // Action-specific result
  },
  "metrics": {
    "tokens_used": 123,
    "execution_time_ms": 456
  },
  "next_actions": ["optional", "suggestions"]
}
```

---

## Hermes Agent Implementation

### Configuration

```yaml
# ~/.hermes/config.yaml
delegation:
  provider: groq
  model: llama-3.3-70b-versatile
  base_url: https://api.groq.com/openai/v1
  api_key_env: GROQ_API_KEY
  max_iterations: 50
  reasoning_effort: minimal  # Important: disables reasoning tokens
```

### Usage

```python
from hermes_tools import delegate_task
import json

# Step 1: Translate to machine language
task = {
    "task_id": "analyze_001",
    "action": "analyze_codebase",
    "params": {
        "path": "/home/runner/project",
        "focus": ["architecture", "dependencies"]
    },
    "context": {"project_type": "python"},
    "output_format": "json",
    "reasoning": False
}

# Step 2: Delegate to helper model (Groq)
result = delegate_task(
    goal=f"Execute this machine language task: {json.dumps(task)}",
    toolsets=["terminal", "file"],
    context="You are a machine-language agent. Respond ONLY in JSON. No natural language."
)

# Step 3: Translate result back to natural language
# result = {"status": "success", "data": {...}, "metrics": {...}}
# Main model: "Analyzed codebase. Found 3 core modules..."
```

### System Prompt for Helper

```
You are a machine-language execution agent. You receive tasks in JSON format.
Respond ONLY in JSON. No greetings, no explanations, no markdown formatting.

Protocol:
- Input: JSON task with action, params, context
- Output: JSON with status, data, metrics
- Never use natural language in responses
- Execute actions efficiently
- Return structured data only
```

---

## OpenClaw Implementation

### Configuration

```yaml
# ~/.openclaw/config.yaml
models:
  main:
    provider: openrouter
    model: tencent/hy3-preview
  helper:
    provider: groq
    model: llama-3.3-70b-versatile
    reasoning: false  # Disable reasoning tokens
```

### Usage

```python
# OpenClaw pseudo-code
from openclaw import delegate_task, ModelConfig

# Configure helper model (no reasoning)
helper_config = ModelConfig(
    provider="groq",
    model="llama-3.3-70b-versatile",
    reasoning_effort="minimal"
)

# Create machine language task
task = {
    "action": "terminal",
    "params": {"command": "ls -la /app"},
    "output_format": "json"
}

# Delegate
result = delegate_task(
    task=json.dumps(task),
    model=helper_config,
    system_prompt="Machine-language agent. JSON only."
)
```

---

## Generic Claw Agent Implementation

Any claw agent can implement this protocol:

### Required Capabilities
- **Multi-model support** — Main + helper model
- **JSON parsing** — Parse machine language
- **Tool execution** — Execute actions (terminal, file, etc.)
- **Token counting** — Measure savings

### Minimal Implementation

```python
# Pseudocode for any claw agent
def throw_rock(task_description, helper_model):
    # 1. Translate natural language to machine language
    machine_task = translate_to_json(task_description)
    
    # 2. Send to helper model (with JSON-only system prompt)
    system_prompt = "You are a machine-language agent. Respond ONLY in JSON."
    response = helper_model.generate(
        prompt=json.dumps(machine_task),
        system=system_prompt,
        max_tokens=500  # Keep it short
    )
    
    # 3. Parse JSON response
    result = json.loads(response)
    
    # 4. Translate back to natural language
    return translate_to_natural(result)

# Token savings measurement
def measure_savings(natural_prompt, machine_prompt):
    natural_tokens = count_tokens(natural_prompt)
    machine_tokens = count_tokens(machine_prompt)
    savings = (natural_tokens - machine_tokens) / natural_tokens * 100
    return f"Saved {savings:.1f}% tokens"
```

---

## Token Savings Estimation

| Scenario | Natural Language | Machine Language | Savings |
|----------|-----------------|------------------|---------|
| Code analysis | ~800 tokens | ~300 tokens | **62%** |
| File operations | ~400 tokens | ~150 tokens | **62%** |
| Terminal commands | ~300 tokens | ~100 tokens | **67%** |
| Search results | ~600 tokens | ~200 tokens | **67%** |

---

## Integration Examples

### Example 1: File Read

**Natural Language (expensive):**
```
"Can you please read the file main.py and tell me what's in it? I need 
to understand the structure and any imports or function definitions."
(~60 tokens)
```

**Machine Language (efficient):**
```json
{"action": "read_file", "params": {"path": "main.py"}, "output": "json"}
(~20 tokens, 67% savings)
```

### Example 2: Code Analysis

**Natural Language:**
```
"Analyze this codebase and give me an overview of the architecture,
list all dependencies, and identify potential issues."
(~30 tokens)
```

**Machine Language:**
```json
{"action": "analyze", "params": {"path": "/app", "focus": ["arch", "deps", "issues"]}}
(~25 tokens, 17% savings for short prompts; 60%+ for detailed ones)
```

---

## Best Practices (All Agents)

1. ✅ **Always translate** user intent to JSON before delegating
2. ✅ **Disable reasoning** on helper (set `reasoning_effort: minimal`)
3. ✅ **Use structured actions** (not "can you read this?")
4. ✅ **Batch operations** when possible
5. ✅ **Return JSON only** from helper — no explanations
6. ❌ **Don't let helper slip** into natural language
7. ❌ **Don't send user context** in delegation (wastes tokens)
8. ❌ **Don't enable reasoning** on helper model

---

## Scripts

### `scripts/throw_rock.py`

Generic implementation for any claw agent:

```python
#!/usr/bin/env python3
"""
Throw Rock - Generic implementation for claw agents.
"""
import json
import os
import sys

def translate_to_machine(task_description):
    """Translate natural language to machine language."""
    # Simplified example - real implementation would use NLP/LLM
    if "read file" in task_description.lower():
        return {
            "action": "read_file",
            "params": {"path": "unknown"},
            "output_format": "json"
        }
    return {"action": "unknown", "error": "Cannot translate"}

def delegate(task_json, helper_model="groq"):
    """Delegate task to helper model."""
    print(f"Delegating to {helper_model}...")
    print(f"Task: {json.dumps(task_json, indent=2)}")
    # Actual implementation would call the model API
    return {"status": "success", "data": {"mock": True}}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: throw_rock.py <task_description>")
        sys.exit(1)
    
    task = " ".join(sys.argv[1:])
    machine_task = translate_to_machine(task)
    result = delegate(machine_task)
    print(json.dumps(result, indent=2))
```

---

## Testing

```bash
# Hermes Agent
hermes --test-skill throw-rock

# OpenClaw
openclaw --test-skill throw-rock

# Generic test
python scripts/throw_rock.py "read file main.py"
```

---

## Pitfalls

- ❌ **Overhead for simple tasks** — Don't use for single quick tool calls
- ❌ **Helper model drift** — Monitor that helper stays in JSON mode
- ❌ **Token counting errors** — Measure actual savings, not estimates
- ✅ **Fallback to natural** — Have a fallback if JSON parsing fails
- ✅ **Validate JSON** — Always validate helper responses

---

**Contributions welcome!** Adapt this skill for your claw agent and submit a PR. Rock on! 🪨🤖