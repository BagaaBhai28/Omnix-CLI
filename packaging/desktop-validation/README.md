# Windows 11 desktop validation candidate

This is a test build of PR #106 at commit 8661143345de60f9f4b539b66fc4b5989d7c5edf.
It is not an installer or a supported public Windows release.

Requirements: Windows 11 x64, Python 3.13 x64, and Windows Terminal.
Extract the ZIP into a writable folder. No Rust compiler or network access is required.
All runtime and sample workspace files stay inside the extracted folder.

## Prepare

From Windows Terminal in this folder, run:

    python prepare.py

This verifies the bundled SHA-256 entries, creates a local runtime, installs locked
dependencies from the bundled wheels, and checks the native launcher in plain mode.
The checksum manifest detects changes within this test bundle; it is not a signed
publisher identity. Confirm the source commit against the GitHub workflow.

## Interactive checks

Start:

    python launch.py --fixture

The fixture leaves the native full-screen Rust UI unchanged. The opt-in fixture replaces only
`/ping master` with a 60-second local process so Ctrl+C can be tested without model
credentials or API calls. Avoid model/account commands outside this probe.

Record actual results, including any failure:

1. Type /, navigate the catalog with arrows, insert /models, then run it.
2. Type and edit accented/Unicode text without submitting it. Try multiline input;
   record what survives Escape and navigation.
3. Resize the terminal down and up. Check the composer, recent output, and catalog.
4. Run /ping master. Once the offline probe starts, press Ctrl+C.
   Confirm the UI stays responsive; run /models afterward.
5. Use /exit. Confirm the shell prompt and keyboard input are usable.
6. Start again with the same command. Confirm the same project opens.

Report: Windows/Terminal/PowerShell/Python versions, source commit, each pass/fail,
and exact reproduction steps. No real credentials are needed.
The Python fixture validates process cancellation, not a real provider request.

## Scope

The bundle tests the native runtime and desktop interaction only. It does not
qualify installation, upgrades, uninstall, credential storage, or release support.
GitHub retains this artifact for seven days.
