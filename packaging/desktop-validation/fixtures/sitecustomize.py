"""Opt-in fixture: /ping master becomes a deterministic offline cancellation probe."""
import os
import sys

if os.environ.get("OMNIX_DESKTOP_FIXTURE") == "1":
    from omnix_cli.tui import runner

    _original_invocation = runner.invocation

    def _invocation(args, workspace):
        if args[:2] == ["ping", "master"]:
            script = (
                "import time; print('Offline cancellation probe started; press Ctrl+C.', flush=True); "
                "time.sleep(60); print('Probe finished.', flush=True)"
            )
            return [sys.executable, "-u", "-c", script]
        return _original_invocation(args, workspace)

    runner.invocation = _invocation
