#!/usr/bin/env python3
"""Playwright v1.65.2 Ubuntu 24.04 x64 package inventory.
Source: nativeDeps.ts blob e02d6478c70b6344f700f014a57b1a0d538df931.
"""
import json
import os
import platform
import subprocess
import sys

GROUPS = {
    "tools": [
        "xvfb",
        "fonts-noto-color-emoji",
        "fonts-unifont",
        "libfontconfig1",
        "libfreetype6",
        "xfonts-cyrillic",
        "xfonts-scalable",
        "fonts-liberation",
        "fonts-ipafont-gothic",
        "fonts-wqy-zenhei",
        "fonts-tlwg-loma-otf",
        "fonts-freefont-ttf"
    ],
    "chromium": [
        "libasound2t64",
        "libatk-bridge2.0-0t64",
        "libatk1.0-0t64",
        "libatspi2.0-0t64",
        "libcairo2",
        "libcups2t64",
        "libdbus-1-3",
        "libdrm2",
        "libgbm1",
        "libglib2.0-0t64",
        "libnspr4",
        "libnss3",
        "libpango-1.0-0",
        "libx11-6",
        "libxcb1",
        "libxcomposite1",
        "libxdamage1",
        "libxext6",
        "libxfixes3",
        "libxkbcommon0",
        "libxrandr2"
    ],
    "firefox": [
        "libasound2t64",
        "libatk1.0-0t64",
        "libavcodec60",
        "libcairo-gobject2",
        "libcairo2",
        "libdbus-1-3",
        "libfontconfig1",
        "libfreetype6",
        "libgdk-pixbuf-2.0-0",
        "libglib2.0-0t64",
        "libgtk-3-0t64",
        "libpango-1.0-0",
        "libpangocairo-1.0-0",
        "libx11-6",
        "libx11-xcb1",
        "libxcb-shm0",
        "libxcb1",
        "libxcomposite1",
        "libxcursor1",
        "libxdamage1",
        "libxext6",
        "libxfixes3",
        "libxi6",
        "libxrandr2",
        "libxrender1"
    ],
    "webkit": [
        "gstreamer1.0-libav",
        "gstreamer1.0-plugins-bad",
        "gstreamer1.0-plugins-base",
        "gstreamer1.0-plugins-good",
        "libicu74",
        "libatomic1",
        "libatk-bridge2.0-0t64",
        "libatk1.0-0t64",
        "libcairo-gobject2",
        "libcairo2",
        "libdbus-1-3",
        "libdrm2",
        "libenchant-2-2",
        "libepoxy0",
        "libevent-2.1-7t64",
        "libflite1",
        "libfontconfig1",
        "libfreetype6",
        "libgbm1",
        "libgdk-pixbuf-2.0-0",
        "libgles2",
        "libglib2.0-0t64",
        "libgstreamer-gl1.0-0",
        "libgstreamer-plugins-bad1.0-0",
        "libgstreamer-plugins-base1.0-0",
        "libgstreamer1.0-0",
        "libgtk-4-1",
        "libharfbuzz-icu0",
        "libharfbuzz0b",
        "libhyphen0",
        "libjpeg-turbo8",
        "liblcms2-2",
        "libmanette-0.2-0",
        "libopus0",
        "libpango-1.0-0",
        "libpangocairo-1.0-0",
        "libpng16-16t64",
        "libsecret-1-0",
        "libvpx9",
        "libwayland-client0",
        "libwayland-egl1",
        "libwayland-server0",
        "libwebp7",
        "libwebpdemux2",
        "libwoff1",
        "libx11-6",
        "libxkbcommon0",
        "libxml2",
        "libxslt1.1",
        "libx264-164",
        "libavif16"
    ]
}
PACKAGES = sorted(set(sum(GROUPS.values(), [])))


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("missing", "status"):
        return 125
    if platform.machine() != "x86_64":
        return 125
    missing = set()
    for package in PACKAGES:
        result = subprocess.run(
            ["dpkg-query", "-W", "-f=${Status}", package],
            capture_output=True, text=True, timeout=2,
            env={**os.environ, "LC_ALL": "C"},
        )
        # Only the canonical dpkg-query "not found" diagnostic permits
        # classification as missing. All ambiguous database errors fail closed.
        if result.returncode == 1:
            diagnostic = result.stderr.strip()
            expected = f"dpkg-query: no packages found matching {package}"
            if result.stdout or diagnostic != expected:
                return 125
            missing.add(package)
        elif result.returncode != 0:
            return 125
        else:
            fields = result.stdout.strip().split()
            # dpkg Status = selection / error / state.
            selections = {"unknown", "install", "hold", "deinstall", "purge"}
            errors = {"ok", "reinstreq"}
            states = {"not-installed", "config-files", "half-installed",
                      "unpacked", "half-configured", "triggers-awaited",
                      "triggers-pending", "installed"}
            if (len(fields) != 3 or fields[0] not in selections
                    or fields[1] not in errors or fields[2] not in states):
                return 125
            if fields[1] != "ok" or fields[2] != "installed":
                missing.add(package)
    if sys.argv[1] == "missing":
        for package in sorted(missing):
            print(package)
    else:
        for engine in ("chromium", "firefox", "webkit"):
            required = set(GROUPS["tools"] + GROUPS[engine])
            print(engine + "\t" + ("BLOCKED" if missing & required else "PASS"))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, subprocess.SubprocessError):
        sys.exit(125)
