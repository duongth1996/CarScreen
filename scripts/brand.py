#!/usr/bin/env python3
"""Apply CarScreen identity and the first motorcycle-focused visual theme.

The Open Headunit protocol engine, connection logic and license notices are preserved.
"""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "open-headunit").resolve()
gradle = root / "app/build.gradle.kts"
if not gradle.is_file():
    raise SystemExit("Open Headunit source tree was not found; expected app/build.gradle.kts")

def replace_once(path: Path, old: str, new: str) -> None:
    if not path.is_file():
        raise SystemExit(f"Required resource is missing: {path}")
    data = path.read_text(encoding="utf-8")
    if old not in data:
        raise SystemExit(f"Expected source text was not found in {path}: {old}")
    path.write_text(data.replace(old, new, 1), encoding="utf-8")

def set_resource(path: Path, tag: str, name: str, value: str) -> None:
    if not path.is_file():
        raise SystemExit(f"Required resource is missing: {path}")
    data = path.read_text(encoding="utf-8")
    pattern = rf'(<{tag}\\s+name="{re.escape(name)}">).*?(</{tag}>)'
    updated, count = re.subn(pattern, lambda m: m.group(1) + value + m.group(2), data, count=1, flags=re.S)
    if count != 1:
        raise SystemExit(f"Expected <{tag} name=\"{name}\"> in {path}")
    path.write_text(updated, encoding="utf-8")

# Keep the application ID stable so this build updates the existing CarScreen install.
replace_once(
    gradle,
    'applicationId = "com.andrerinas.headunitrevived"',
    'applicationId = "com.carscreen.receiver"',
)

# Product name and onboarding title in the default and Vietnamese resource sets.
for locale in ("values", "values-vi"):
    strings = root / f"app/src/main/res/{locale}/strings.xml"
    set_resource(strings, "string", "app_name", "CarScreen")
    if locale == "values":
        set_resource(strings, "string", "title", "CarScreen")
        set_resource(strings, "string", "onb_welcome_title", "Welcome to CarScreen")
    else:
        set_resource(strings, "string", "title", "CarScreen")
        set_resource(strings, "string", "onb_welcome_title", "Chào mừng đến với CarScreen")

# High-contrast Rider Amber palette: dark cockpit surfaces, warm action accent,
# and distinct connection colors that remain readable outdoors.
base_colors = root / "app/src/main/res/values/colors.xml"
base_palette = {
    "brand_primary": "#F5A623",
    "color_projection_blue": "#35BCEB",
    "home_panel": "#111B25",
    "home_panel_stroke": "#263747",
    "home_tile": "#1B2A38",
    "home_tile_pressed": "#2A4052",
    "home_tile_stroke": "#314557",
    "home_slot_stroke": "#405568",
    "home_text": "#F7FAFC",
    "home_text_muted": "#AFC0CE",
    "home_apps_tile": "#087E78",
    "home_apps_tile_pressed": "#06645F",
    "home_apps_icon": "#FFFFFF",
    "home_usb": "#F5A623",
    "home_wifi": "#9275E8",
    "home_self": "#2588D8",
    "home_monochrome": "#526879",
}
for key, value in base_palette.items():
    set_resource(base_colors, "color", key, value)

night_colors = root / "app/src/main/res/values-night/colors.xml"
night_palette = {
    "brand_primary": "#FFC15A",
    "home_panel": "#0B1219",
    "home_panel_stroke": "#1D2A36",
    "home_tile": "#131F2A",
    "home_tile_pressed": "#203342",
    "home_tile_stroke": "#263846",
    "home_slot_stroke": "#344858",
    "home_text": "#F2F6F9",
    "home_text_muted": "#9EAFBD",
    "home_apps_tile": "#123B3A",
    "home_apps_tile_pressed": "#1A5551",
    "home_apps_icon": "#71D6C9",
    "home_usb": "#F2AD4C",
    "home_wifi": "#B19AF4",
    "home_self": "#79B8F0",
    "home_monochrome": "#8FA1AF",
}
for key, value in night_palette.items():
    set_resource(night_colors, "color", key, value)

(root / "CARSCREEN-BUILD-NOTES.txt").write_text(
    "CarScreen build based on Open Headunit.\\n"
    "Application ID: com.carscreen.receiver\\n"
    "Rider Amber visual theme is applied by scripts/brand.py.\\n"
    "Upstream protocol engine and license notices are preserved.\\n",
    encoding="utf-8",
)
print("CarScreen Rider Amber branding applied successfully.")
