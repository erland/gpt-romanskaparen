#!/usr/bin/env python3
"""Static parity of canonical target declarations and generated contract state."""
from pathlib import Path
import json,yaml
ROOT=Path(__file__).resolve().parents[1]
cfg=yaml.safe_load((ROOT/"gpt-project.yaml").read_text())
parity=yaml.safe_load((ROOT/"runtime-parity.yaml").read_text())
expected={v["runtime_id"] for v in cfg["build_system"]["runtime_targets"].values()}
assert set(parity["registered_runtimes"])==expected==set(cfg["runtime_parity"]["registered_runtimes"])
assert set(parity["compared_categories"])=={"behavior","capability","artifact","workspace_state","tool"}
assert cfg["runtime"]["custom_gpt"]["enabled"] is False
assert all(v["host_execution_verified"] is False for v in parity["runtimes"].values())
for file in [
    "chat/assistant/runtime-contract.json",
    "claude/project/runtime-contract.json",
    "claude-skills/runtime-contract.json",
    "claude-plugin/runtime-contract.json",
    "opencode/.opencode/runtime-contract.json",
    "plugin/runtime-contract.json",
]:
    data=json.loads((ROOT/"build"/file).read_text())
    state=data["workspace_state"]
    assert state["state"]["authority"]=="project_manifest", file
    assert state["workspace"]["source_rule"]=="exactly_one_explicit_input_zip", file
    assert state["transaction"]["mutation"]["revision_increment"]=="exactly_one", file
    assert state["resume"]["reconstruct_from_chat"] is False, file
print("STATIC RUNTIME PARITY: PASS (host execution not verified)")
