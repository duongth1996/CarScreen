# CarScreen

CarScreen is an Android Auto receiver build configuration based on the open-source
[Open Headunit](https://github.com/andreknieriem/open-headunit) project.

## Build APK in GitHub Actions

Every push to `main` starts a build. A manual run is also available under
**Actions → Build CarScreen APK → Run workflow**.

When the workflow succeeds, open the run and download the
`CarScreen-debug-<run number>` artifact. The APK is a debug-signed test build.

## Current scope

- Android Auto receiver based on upstream Open Headunit.
- CarScreen application ID: `com.carscreen.receiver`.
- CarScreen app name and Vietnamese onboarding title.
- Upstream connection modes and protocol implementation are retained.

This initial pipeline does not yet prove wireless auto-reconnect on OPPO Find X8
(ColorOS 16, Android Auto 17.4+) and Vsmart Joy 2 Plus. That requires installing
and testing the APK on both physical devices. Wi-Fi Direct stability is also
subject to the Joy 2 Plus radio and firmware.

## Source and license

Open Headunit is licensed under **GNU AGPL-3.0**. This repository stores the
build workflow and the branding transformation script; the workflow checks out
the upstream source at build time and applies the documented transformation.
Any redistribution of modified binaries must comply with the upstream license,
including making the corresponding source and modifications available.

See the upstream repository and its license:
https://github.com/andreknieriem/open-headunit

## Public build

This repository is public. A push to `main` triggers the GitHub Actions APK build workflow.

Build pipeline recheck: 2026-12-17.
