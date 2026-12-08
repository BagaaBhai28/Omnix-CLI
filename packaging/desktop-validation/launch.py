"""Launch the actual native binary in a disposable desktop validation workspace."""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
python = root / "runtime/Scripts/python.exe"
binary = root / "omnix.exe"
if not python.exists():
    raise SystemExit("Run python prepare.py first.")
args = sys.argv[1:]
check = "--check" in args
fixture = "--fixture" in args
args = [arg for arg in args if arg not in {"--check", "--fixture"}]
env = {**os.environ, "OMNIX_PYTHON": str(python), "PYTHONIOENCODING": "utf-8"}
if fixture:
    env["OMNIX_DESKTOP_FIXTURE"] = "1"
    env["PYTHONPATH"] = os.pathsep.join(filter(None, [str(root / "fixtures"), env.get("PYTHONPATH", "")]))
workspace = root / "validation-workspace" / "Caf\u00e9"
workspace.mkdir(parents=True, exist_ok=True)
if not (workspace / ".project/project.blueprint.json").exists():
    subprocess.run([str(binary), "init", "--workspace", str(workspace),
                    "--project-name", "Windows desktop validation"], env=env, check=True)
command = [str(binary), "--workspace", str(workspace)]
if check:
    result = subprocess.run([*command, "--plain"], input=b"/models\n/exit\n",
                            capture_output=True, env=env, timeout=30)
    if result.returncode or "provider" not in result.stdout.decode("utf-8").lower():
        raise SystemExit(repr(result.stderr))
    print("Local native launcher, bridge, workspace and command smoke check passed.")
else:
    raise SystemExit(subprocess.call([*command, *args], env=env))
