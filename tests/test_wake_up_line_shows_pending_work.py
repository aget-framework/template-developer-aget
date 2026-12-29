"""The developer template's wake-up protocol tells the agent to show what the newest session note leaves open."""
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def test_the_wake_up_protocol_shows_the_newest_pending_work():
    """requirement-pending: no requirement ID exists yet for the developer template's wake-up line (v3.41.1)"""
    version = json.loads((ROOT / ".aget" / "version.json").read_text(encoding="utf-8"))
    if not str(version.get("agent_name", "")).startswith("template-"):
        pytest.skip("reads the template's own guide; an agent made from it keeps its AGENTS.md")
    text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert "Show what stands under `## Pending Work` in the newest `sessions/` note" in text
