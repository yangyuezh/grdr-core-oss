#!/usr/bin/env python3
"""Exercise GRDR planning and discovery using isolated, synthetic state."""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="grdr-oss-demo-") as temporary:
        state = Path(temporary) / "state"
        environment = {
            key: value for key, value in os.environ.items()
            if not key.startswith("GRDR_")
        }
        environment.update({
            "GRDR_ROOT": str(ROOT),
            "GRDR_STATE_ROOT": str(state),
            "GRDR_SNAPSHOT_CACHE_ROOT": str(state / "cache"),
        })

        def run(*arguments: str) -> dict:
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "grdr.py"), *arguments],
                cwd=ROOT,
                env=environment,
                capture_output=True,
                text=True,
                check=True,
            )
            return json.loads(result.stdout)

        stats = run("stats")
        index = run("global-index-status")
        plan_file = Path(temporary) / "sensor-plan.json"
        planned = run(
            "plan-database-deep-map",
            str(ROOT / "examples" / "intakes" / "sensor_stream.json"),
            "--output", str(plan_file),
        )
        audited = run("audit-database-deep-map-plan", str(plan_file))
        if any(stats["counts"].values()):
            raise RuntimeError("The demonstration registry was not empty")
        if index["source_count"] != 0 or not index["rebuildable"]:
            raise RuntimeError("Unexpected isolated discovery-index state")
        if not audited["valid"] or not planned["audit"]["valid"]:
            raise RuntimeError("Synthetic planning audit failed")
        print(json.dumps({
            "version": stats["registry_version"],
            "example": "synthetic_sensor_source",
            "registry_counts": stats["counts"],
            "index_status": index["status"],
            "plan_status": planned["plan"]["plan_status"],
            "selected_route_modules": planned["plan"]["selected_route_modules"],
            "plan_audit_valid": audited["valid"],
            "uses_temporary_external_state": True,
            "state_removed_on_exit": True,
        }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
