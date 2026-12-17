#!/usr/bin/env python3
"""Apply the minimal CarScreen product identity to an Open Headunit checkout.

The upstream protocol engine and its license notices are intentionally preserved.
"""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "open-headunit").resolve()
gradle = root / "app/build.gradle.kts"
strings = root / "app/src/main/res/values/strings.xml"

if not gradle.is_file() or not strings.is_file():
    raise SystemExit("Open Headunit source tree was not found; expected app/build.gradle.kts and strings.xml")

g = gradle.read_text(encoding="utf-8")
old_id = 'applicationId = "com.andrerinas.headunitrevived"'
new_id = 'applicationId = "com.carscreen.receiver"'
if old_id not in g:
    raise SystemExit("Expected upstream applicationId was not found; refusing an unsafe partial branding change.")
gradle.write_text(g.replace(old_id, new_id, 1), encoding="utf-8")

s = strings.read_text(encoding="utf-8")
replacements = {
    '<string name="app_name">Open Headunit</string>':
        '<string name="app_name">CarScreen</string>',
    '<string name="onb_welcome_title">Welcome to Open Headunit</string>':
        '<string name="onb_welcome_title">Chào mừng đến với CarScreen</string>',
}
for old, new in replacements.items():
    if old not in s:
        raise SystemExit(f"Expected branding string was not found: {old}")
    s = s.replace(old, new, 1)
strings.write_text(s, encoding="utf-8")

(root / "CARSCREEN-BUILD-NOTES.txt").write_text(
    "CarScreen build based on Open Headunit.\n"
    "Application ID: com.carscreen.receiver\n"
    "Branding changes are applied by scripts/brand.py in the CarScreen repository.\n"
    "Upstream source and license notices are preserved.\n",
    encoding="utf-8",
)
print("CarScreen branding applied successfully.")
