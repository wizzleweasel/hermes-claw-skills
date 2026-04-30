#!/usr/bin/env python3
"""flush.py — archive the active Hermes session to MemPalace.

Locates the active session JSONL (via HERMES_SESSION_ID env or most
recently-modified file under $HERMES_HOME/sessions/), renders it as a
single Markdown chat transcript into a temp dir, and runs
`mempalace mine --mode convos` against that dir.  Prints one summary
line on success, exits non-zero on failure.

The original session JSONL is left untouched — Hermes' compress
handles in-place truncation as a separate, well-tested step.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

# Fix: Default to ~/.hermes, not relative hermes-data
HERMES_HOME = Path(os.environ.get("HERMES_HOME") or "~/.hermes").expanduser().resolve()
SESSIONS_DIR = HERMES_HOME / "sessions"
PALACE_DIR = HERMES_HOME / "mempalace"
PY = Path("/home/runner/workspace/hermes-agent/.venv/bin/python")


def detect_agent_name() -> str:
    """Detect the agent name from environment or default."""
    # Check explicit env var
    agent = os.environ.get("HERMES_PLATFORM")
    if agent:
        return f"hermes-{agent}"
    # Fallback: try to infer from session or use generic
    return "hermes-agent"


def get_active_session() -> Path | None:
    """Get the active session JSONL path."""
    # Fix: Check for explicit session ID first
    session_id = os.environ.get("HERMES_SESSION_ID")
    if session_id:
        # Try multiple possible paths
        candidates = [
            SESSIONS_DIR / f"{session_id}.jsonl",
            SESSIONS_DIR / session_id,
        ]
        for p in candidates:
            if p.is_file():
                return p

    # Fallback: most recently modified
    if not SESSIONS_DIR.is_dir():
        return None
    candidates = [p for p in SESSIONS_DIR.glob("*.jsonl") if p.is_file()]
    if not candidates:
        return None
    return max(candidates, key=lambda p: p.stat().st_mtime)


def render_transcript(jsonl: Path) -> tuple[str, int]:
    """Return (markdown, message_count)."""
    lines: list[str] = [f"# Hermes session: {jsonl.stem}", ""]
    n = 0
    with jsonl.open("r", encoding="utf-8") as fh:
        for raw in fh:
            raw = raw.strip()
            if not raw:
                continue
            try:
                rec = json.loads(raw)
            except json.JSONDecodeError:
                continue
            role = rec.get("role") or rec.get("type") or "msg"
            content = rec.get("content") or rec.get("text") or rec.get("message") or ""
            if isinstance(content, list):
                content = "\n".join(
                    (c.get("text") if isinstance(c, dict) else str(c)) or ""
                    for c in content
                )
            if not isinstance(content, str):
                content = json.dumps(content, ensure_ascii=False)
            content = content.strip()
            if not content:
                continue
            lines.append(f"## {role}")
            lines.append(content)
            lines.append("")
            n += 1
    return "\n".join(lines), n


def check_mempalace_installed() -> bool:
    """Check if mempalace is importable."""
    try:
        import mempalace.cli  # noqa: F401
        return True
    except ImportError:
        return False


def main() -> int:
    # Fix: Check MemPalace installation first
    if not check_mempalace_installed():
        print("ERROR: mempalace is not installed in the venv", file=sys.stderr)
        return 6

    if not PALACE_DIR.is_dir() or not (PALACE_DIR / "mempalace.yaml").is_file():
        print(f"ERROR: MemPalace not initialized at {PALACE_DIR}", file=sys.stderr)
        return 2

    jsonl = get_active_session()
    if jsonl is None:
        print(f"ERROR: no session JSONL found under {SESSIONS_DIR}", file=sys.stderr)
        return 3

    transcript, msg_count = render_transcript(jsonl)
    if msg_count == 0:
        # Fix: Send to stderr for consistency
        print(f"nothing to archive (session {jsonl.stem} is empty)", file=sys.stderr)
        return 0

    with tempfile.TemporaryDirectory(prefix="hermes-flush-") as td:
        td_path = Path(td)
        out = td_path / f"{jsonl.stem}.md"
        out.write_text(transcript, encoding="utf-8")

        agent_name = detect_agent_name()

        cmd = [
            str(PY), "-m", "mempalace.cli",
            "--palace", str(PALACE_DIR),
            "mine", str(td_path),
            "--mode", "convos",
            "--wing", "sessions",
            "--agent", agent_name,
        ]
        try:
            res = subprocess.run(
                cmd, capture_output=True, text=True, timeout=180,
            )
        except subprocess.TimeoutExpired:
            print("ERROR: mempalace mine timed out after 180s", file=sys.stderr)
            return 4

        if res.returncode != 0:
            print(f"ERROR: mempalace mine failed (exit {res.returncode})",
                  file=sys.stderr)
            print(res.stderr or res.stdout, file=sys.stderr)
            return res.returncode

    print(f"archived {msg_count} messages from {jsonl.name} to MemPalace "
          f"(wing 'sessions', agent '{agent_name}')")
    return 0


if __name__ == "__main__":
    sys.exit(main())
