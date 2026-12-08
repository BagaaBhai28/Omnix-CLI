"""Create the desktop test runtime from bundled wheels without network access."""
from __future__ import annotations

import hashlib
import json
import struct
import subprocess
import sys
import venv
from pathlib import Path

root = Path(__file__).resolve().parent
if sys.platform != "win32" or sys.version_info[:2] != (3, 13) or struct.calcsize("P") != 8:
    raise SystemExit("Use 64-bit Windows Python 3.13 for this validation bundle.")
for name, expected in json.loads((root / "checksums.json").read_text()).items():
    path = (root / name).resolve()
    if root not in path.parents or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise SystemExit(f"Checksum verification failed: {name}")
runtime = root / "runtime"
venv.EnvBuilder(with_pip=True).create(runtime)
python = runtime / "Scripts/python.exe"
wheels = root / "wheelhouse"
subprocess.run([str(python), "-m", "pip", "install", "--no-index", "--find-links",
                str(wheels), "--require-hashes", "-r", str(root / "requirements.txt")], check=True)
engine = next(wheels.glob("omnix_cli-*.whl"))
subprocess.run([str(python), "-m", "pip", "install", "--no-index", "--no-deps",
                str(engine)], check=True)
subprocess.run([sys.executable, str(root / "launch.py"), "--check"], check=True)
print("Offline runtime prepared. Run: python launch.py --fixture")
