# SPDX-License-Identifier: GPL-3.0-or-later
"""State and fixed launch targets; no shell command strings."""
from dataclasses import dataclass
import json
import locale
import os
from pathlib import Path
import shutil
import tempfile


FONT_SAMPLES = ("Ubuntu Nerd Font", "JetBrainsMono Nerd Font Mono",
                "Terminess Nerd Font", "MesloLGS Nerd Font", "ZedMono Nerd Font")


def nerd_font_samples(families):
    """The five selected samples, only when that actual family is available."""
    available = set(families)
    return [name for name in FONT_SAMPLES if name in available]


@dataclass(frozen=True)
class Action:
    label: str
    desktops: tuple = ()
    commands: tuple = ()
    search: str = ""
    uri: str = ""


# Prefer registered desktop entries, including Flatpak exports, before a binary.
ACTIONS = {
    "artcraft-apps": Action("ArtCraft · Apps", uri="https://getartcraft.com/apps"),
    "artcraft-code": Action("ArtCraft · GitHub", uri="https://github.com/storytold"),
    "dictation": Action("Amanuensis", ("org.mighty.Dictation.desktop",), (("mighty-dictation",),)),
    "online-accounts": Action("Online Accounts", commands=(("gnome-control-center", "online-accounts"),)),
    "passwords-keys": Action("Passwords and Keys", ("org.gnome.seahorse.Application.desktop",), (("seahorse",),)),
    "geary": Action("Geary", ("org.gnome.Geary.desktop",), (("geary",),)),
    "bleachbit": Action("BleachBit", search="BleachBit"),
    "characters": Action("Characters", ("org.gnome.Characters.desktop",), (("gnome-characters",),)),
    "krita": Action("Krita · Flathub", uri="https://flathub.org/apps/org.kde.krita"),
    "personal-environment": Action("Personal environment", ("org.mighty.PersonalEnvironment.desktop",), (("mighty-personal",),)),
    "mock-data": Action("Synthetic dataset", ("org.mighty.SyntheticData.desktop",), (("mighty-mock-data",),)),
    "brave": Action("Brave", ("com.brave.Browser.desktop", "brave-browser.desktop"), (("brave-browser",),)),
    "floorp": Action("Floorp", ("one.ablaze.floorp.desktop", "floorp.desktop"), (("floorp",),)),
    "writer": Action("Writer", ("libreoffice-writer.desktop",), (("libreoffice", "--writer"),)),
    "calc": Action("Calc", ("libreoffice-calc.desktop",), (("libreoffice", "--calc"),)),
    "impress": Action("Impress", ("libreoffice-impress.desktop",), (("libreoffice", "--impress"),)),
    "archive-manager": Action("PeaZip", ("io.github.peazip.PeaZip.desktop",)),
    "xournalpp": Action("Xournal++", ("com.github.xournalpp.xournalpp.desktop",), (("xournalpp",),)),
    "zen": Action("Zen Browser · Flathub", uri="https://flathub.org/apps/app.zen_browser.zen"),
    "files": Action("Files", ("org.gnome.Nautilus.desktop",), (("nautilus",),)),
    "okular": Action("Okular", ("org.kde.okular.desktop",)),
    "obsidian": Action("Obsidian", ("md.obsidian.Obsidian.desktop", "obsidian.desktop"), (("obsidian",),)),
    "vlc": Action("VLC", ("org.videolan.VLC.desktop", "vlc.desktop"), (("vlc",),)),
    "remmina": Action("Remmina", ("org.remmina.Remmina.desktop", "remmina.desktop"), (("remmina",),)),
    "filezilla": Action("FileZilla", ("filezilla.desktop",), (("filezilla",),)),
    "flatseal": Action("Flatseal", ("com.github.tchx84.Flatseal.desktop",)),
    "pika": Action("Pika Backup", ("org.gnome.World.PikaBackup.desktop",)),
    "timeshift": Action("Timeshift", ("timeshift-gtk.desktop",), (("timeshift-launcher",),)),
    "zotero": Action("Zotero", ("zotero.desktop", "org.zotero.Zotero.desktop"), (("zotero",),)),
    "rstudio": Action("RStudio", ("rstudio.desktop",), (("rstudio",),)),
    "codium": Action("VSCodium", ("com.visualstudio.CodeOSS.desktop", "codium.desktop"), (("codium",),)),
    "zed": Action("Zed", ("dev.zed.Zed.desktop",), (("zed",),)),
    "geany": Action("Geany", ("geany.desktop",), (("geany",),)),
    "meld": Action("Meld", ("org.gnome.Meld.desktop",), (("meld",),)),
    "vibe": Action("Vibe · Download", uri="https://thewh1teagle.github.io/vibe/"),
    "terminal": Action("Terminal", ("org.gnome.Terminal.desktop",), (("gnome-terminal",),)),
    "settings": Action("Settings", ("org.gnome.Settings.desktop",), (("gnome-control-center",),)),
    "keyboard": Action("Keyboard shortcuts", commands=(("gnome-control-center", "keyboard"),)),
    "energy": Action("Energy and noise · Alpha", commands=(("mighty-energy",),)),
    "software": Action("Software", ("org.gnome.Software.desktop",), (("gnome-software",),)),
    "localsend": Action("LocalSend", ("org.localsend.localsend_app.desktop", "localsend_app.desktop"), (("localsend_app",),)),
    "mission-center": Action("Mission Center", ("io.missioncenter.MissionCenter.desktop",)),
    "shutter": Action("Shutter", ("shutter.desktop",), (("shutter",),), search="Shutter"),
    "impression": Action("Impression", ("io.gitlab.adhami3310.Impression.desktop",)),
    "pdfmixtool": Action("PDF Mix Tool", ("eu.scarpetta.PDFMixTool.desktop",), (("pdfmixtool",),)),
    "wifi-help": Action("Wi-Fi Help", commands=(("mighty-wifi",),)),
    "ulauncher-updates": Action("Ulauncher updates", uri="https://github.com/Ulauncher/Ulauncher/releases"),
    "wifi": Action("Wi-Fi Settings", commands=(("gnome-control-center", "wifi"),)),
    "sound": Action("Sound Settings", commands=(("gnome-control-center", "sound"),)),
    "display": Action("Display Settings", commands=(("gnome-control-center", "display"),)),
    "ulauncher": Action("Ulauncher", commands=(("ulauncher-toggle",),)),
    "nvidia": Action("Check GPU"),
    "microsoft-fonts": Action("Install Microsoft fonts…"),
    "font-license": Action("Read license", uri="https://corefonts.sourceforge.net/eula.htm"),
    "connector": Action("Zotero Connector", uri="https://www.zotero.org/download/connectors"),
    "anydesk": Action("AnyDesk", search="AnyDesk"),
    "docker": Action("Install Docker + Compose…"),
    "jdownloader": Action("JDownloader", uri="https://flathub.org/apps/org.jdownloader.JDownloader"),
    "loupe": Action("Photos", ("org.gnome.Loupe.desktop",), (("loupe",),)),
    "calculator": Action("Calculator", ("org.gnome.Calculator.desktop",), (("gnome-calculator",),)),
    "clocks": Action("Clocks", ("org.gnome.clocks.desktop",), (("gnome-clocks",),)),
    "disk-usage": Action("Disk Usage", ("org.gnome.baobab.desktop",), (("baobab",),)),
    "gthumb": Action("gThumb", search="gThumb"),
    "gimp": Action("GIMP", search="GIMP"),
    "mighty-info": Action("Mighty info", commands=(("gnome-terminal", "--", "mighty-info", "--wait"),)),
    "tailscale": Action("Tailscale · Linux installation", uri="https://tailscale.com/docs/install/linux"),
    "twingate-site": Action("Twingate website", uri="https://www.twingate.com/"),
    "twingate-docker": Action("Docker deployment guide", uri="https://www.twingate.com/docs/deploy-connector-with-docker-compose"),
    "jasp": Action("JASP", search="JASP"),
    "video-downloader": Action("Video Downloader", search="Video Downloader"),
    "kooha": Action("Kooha", search="Kooha"),
    "manual": Action("User guide"),
    "release-notes": Action("What changed"),
    "chrome": Action("Google Chrome", search="Google Chrome"),
    "zoom": Action("Zoom", search="Zoom"),
    "solaar": Action("Solaar", search="Solaar"),
    "retroarch": Action("RetroArch", search="RetroArch"),
    "pcsx2": Action("PCSX2", search="PCSX2"),
    "steam": Action("Steam", search="Steam"),
}


def state_path():
    config = os.environ.get("XDG_CONFIG_HOME", "")
    base = Path(config) if config and Path(config).is_absolute() else Path.home() / ".config"
    return base / "mighty/welcome.json"


def load_state(path):
    try:
        data = json.loads(Path(path).read_text())
        if not isinstance(data, dict) or data.get("version") != 1:
            return None
        if type(data.get("show_on_login")) is not bool:
            return None
        return data
    except (OSError, ValueError):
        return None


def save_state(path, show_on_login):
    """Only write a small user preference; never touch autostart files or dconf."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    name = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as stream:
            name = stream.name
            json.dump({"version": 1, "show_on_login": bool(show_on_login)}, stream)
            stream.write("\n")
        os.replace(name, path)
    finally:
        if name and Path(name).exists():
            Path(name).unlink()


def is_live(cmdline=None):
    if cmdline is None:
        try:
            cmdline = Path("/proc/cmdline").read_text()
        except OSError:
            return False
    return "boot=live" in cmdline.split()


def should_autostart(state, live=False):
    return not live and (state is None or state["show_on_login"])


def resolve_action(key, desktop_lookup, which=shutil.which, app_dir=None, language=None):
    """Return a registered app, an argv tuple or a fixed URL; never shell text."""
    action = ACTIONS[key]
    if key in ("manual", "release-notes"):
        app_dir = Path(app_dir) if app_dir else Path(__file__).resolve().parent
        language = language or (locale.getlocale()[0] or "en")
        lang = "es" if language.startswith("es") else "en"
        source_root = Path(__file__).resolve().parents[2]
        candidates = ((app_dir.parent / "releases" / lang / "index.html",
                       source_root / "output/releases" / lang / "index.html") if key == "release-notes" else
                      (app_dir.parent / "manual" / lang / "index.html",
                       source_root / "output/manual" / f"mighty-manual-{lang}.html"))
        for guide in candidates:
            if guide.is_file():
                return ("uri", guide.resolve().as_uri())
        return None
    if key in ("microsoft-fonts", "docker"):
        app_dir = Path(app_dir) if app_dir else Path(__file__).resolve().parent
        helper = app_dir / ("install_docker.py" if key == "docker" else "install_fonts.py")
        terminal = which("gnome-terminal")
        if helper.is_file() and terminal:
            return ("command", (terminal, "--", "/usr/bin/python3", str(helper)))
        return None
    if key == "nvidia":
        app_dir = Path(app_dir) if app_dir else Path(__file__).resolve().parent
        for file in (app_dir.parent / "nvidia/mighty_nvidia.py",):
            if file.is_file() and Path("/usr/bin/python3").is_file():
                return ("command", ("/usr/bin/python3", str(file)))
        return None
    if action.uri:
        return ("uri", action.uri)
    if action.search:
        binary = which("gnome-software")
        return ("command", (binary, "--search=" + action.search)) if binary else None
    for name in action.desktops:
        try:
            desktop = desktop_lookup(name)
        except TypeError:
            # Older PyGObject raises when GDesktopAppInfo.new returns NULL.
            desktop = None
        if desktop:
            return ("desktop", desktop)
    for command in action.commands:
        binary = which(command[0])
        if binary:
            return ("command", (binary, *command[1:]))
    return None
