# SPDX-License-Identifier: GPL-3.0-or-later
"""Explicit optional installation catalogue. No arbitrary packages or shell commands."""
from dataclasses import dataclass
import shutil
import subprocess

@dataclass(frozen=True)
class OptionalApp:
    name: str
    source: str
    packages: tuple

CATALOG = {
 'zen': OptionalApp('Zen Browser', 'Flathub', ('app.zen_browser.zen',)),
 'shutter': OptionalApp('Shutter', 'Debian', ('shutter',)),
 'impression': OptionalApp('Impression', 'Flathub', ('io.gitlab.adhami3310.Impression',)),
 'bleachbit': OptionalApp('BleachBit', 'Debian', ('bleachbit',)),
 'chrome': OptionalApp('Google Chrome', 'Flathub', ('com.google.Chrome',)),
 'zoom': OptionalApp('Zoom', 'Flathub', ('us.zoom.Zoom',)),
 'solaar': OptionalApp('Solaar', 'Debian', ('solaar',)),
 'kooha': OptionalApp('Kooha', 'Debian', ('kooha',)),
 'docker': OptionalApp('Docker + Compose', 'Debian', ('docker.io', 'docker-cli', 'docker-compose')),
 'jdownloader': OptionalApp('JDownloader', 'Flathub', ('org.jdownloader.JDownloader',)),
 'gthumb': OptionalApp('gThumb', 'Debian', ('gthumb',)),
 'gimp': OptionalApp('GIMP', 'Debian', ('gimp',)),
 'krita': OptionalApp('Krita', 'Flathub', ('org.kde.krita',)),
 'jasp': OptionalApp('JASP', 'Flathub', ('org.jaspstats.JASP',)),
 'video-downloader': OptionalApp('Video Downloader', 'Flathub', ('com.github.unrud.VideoDownloader',)),
 'retroarch': OptionalApp('RetroArch', 'Flathub', ('org.libretro.RetroArch',)),
 'pcsx2': OptionalApp('PCSX2', 'Flathub', ('net.pcsx2.PCSX2',)),
 'steam': OptionalApp('Steam', 'Flathub', ('com.valvesoftware.Steam',)),
}

def plan(keys):
    if not keys or len(keys) != len(set(keys)) or any(key not in CATALOG for key in keys):
        raise ValueError('Choose distinct known optional apps')
    result = {'Debian': [], 'Flathub': []}
    for key in keys:
        item = CATALOG[key]
        result[item.source].extend(p for p in item.packages if p not in result[item.source])
    return result

def installed_keys(runner=subprocess.run):
    """Read package metadata once; never run installers or query the network."""
    deb, flat = set(), set()
    if shutil.which('dpkg-query'):
        try:
            result=runner(('dpkg-query','-W','-f=${binary:Package}\t${db:Status-Status}\n'),capture_output=True,text=True,timeout=8)
            if result.returncode == 0:
                deb={line.split('\t')[0].split(':')[0] for line in result.stdout.splitlines() if line.endswith('\tinstalled')}
        except (OSError,subprocess.TimeoutExpired):pass
    if shutil.which('flatpak'):
        try:
            result=runner(('flatpak','list','--app','--columns=application'),capture_output=True,text=True,timeout=8)
            if result.returncode == 0:flat=set(result.stdout.splitlines())
        except (OSError,subprocess.TimeoutExpired):pass
    return {k for k,v in CATALOG.items() if set(v.packages) <= (deb if v.source=='Debian' else flat)}
