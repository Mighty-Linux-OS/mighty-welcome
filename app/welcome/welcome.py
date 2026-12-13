#!/usr/bin/python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Mighty Welcome: offline introduction and explicit launches of existing apps."""
import argparse
import json
import locale
from pathlib import Path
import subprocess
import sys
import ctypes

from content import LIVE_HARDWARE_PAGE, available_pages, text, validate_content
from wallpaper import state as wallpaper_state, set_visible as set_wallpaper_visible
from desktop_icons import add_panel as add_desktop_icons_panel
from model import ACTIONS, is_live, load_state, nerd_font_samples, resolve_action, save_state, should_autostart, state_path


def load_sample_fonts():
    """Register bundled samples only in this process; never install host fonts."""
    app_dir = Path(__file__).resolve().parent
    directory = app_dir / "fonts"
    if not directory.is_dir():
        directory = app_dir.parent.parent / "defaults/fonts"
    if not directory.is_dir():
        return
    fontconfig = ctypes.CDLL("libfontconfig.so.1")
    fontconfig.FcConfigGetCurrent.restype = ctypes.c_void_p
    fontconfig.FcConfigAppFontAddFile.argtypes = (ctypes.c_void_p, ctypes.c_char_p)
    fontconfig.FcConfigAppFontAddFile.restype = ctypes.c_int
    config = fontconfig.FcConfigGetCurrent()
    if not config:
        raise ValueError("Fontconfig configuration unavailable")
    for file in sorted(directory.rglob("*.ttf")):
        if not fontconfig.FcConfigAppFontAddFile(config, bytes(file)):
            raise ValueError("Could not load bundled font: " + file.name)


def run(options, *, live=False):
    load_sample_fonts()
    import gi
    gi.require_version("Gtk", "4.0")
    gi.require_version("Adw", "1")
    from gi.repository import Adw, Gio, GLib, Gtk, Pango
    from extras import add_shortcuts, add_community, add_catalog
    from catalog import CATALOG

    language = options.language or ("es" if (locale.getlocale()[0] or "").startswith("es") else "en")
    tr = lambda en, es: es if language == "es" else en
    T = lambda pair: text(pair, language)
    validate_content(set(ACTIONS))
    pages = available_pages(live)
    app_dir = Path(__file__).resolve().parent
    source_root = app_dir.parent.parent
    logo = app_dir / "colectivo.png"
    if not logo.is_file():
        logo = source_root / "assets/branding/identity-v03/production/colectivo.png"

    class WelcomeWindow(Adw.ApplicationWindow):
        def __init__(self, application):
            super().__init__(application=application, title=tr("Welcome to Mighty", "Bienvenida a Mighty"))
            self.set_default_size(1000, 740)
            self.set_size_request(820, 580)
            self.hardware_checks = []
            self.actions_seen = []
            self.action_buttons = []
            self.font_samples = []
            self.action_column_sizes = Gtk.SizeGroup(mode=Gtk.SizeGroupMode.HORIZONTAL)
            self.state_file = state_path()
            self.saved = load_state(self.state_file)
            self.connect("close-request", self.on_close)

            self.overlay = Adw.ToastOverlay()
            root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
            self.overlay.set_child(root)
            self.set_content(self.overlay)
            header = Adw.HeaderBar()
            menu = Gio.Menu()
            for name, label, callback in (
                ('help', tr('User guide', 'Manual de uso'), lambda *_: self.launch(None, 'manual')),
                ('about', tr('About', 'Acerca de'), lambda *_: Adw.AboutWindow(transient_for=self, modal=True,
                    application_name=self.get_title(), application_icon='mighty-logo', developer_name='Mighty').present()),
                ('close', tr('Quit', 'Salir'), lambda *_: self.close()),
            ):
                action = Gio.SimpleAction.new(name, None)
                action.connect('activate', callback)
                self.add_action(action)
                menu.append(label, 'win.' + name)
            header.pack_end(Gtk.MenuButton(icon_name='open-menu-symbolic', menu_model=menu))
            header.set_title_widget(Adw.WindowTitle(title="Mighty", subtitle=tr("Welcome", "Bienvenida")))
            root.append(header)
            if options.preview:
                preview = Gtk.Label(label=tr("Preview · apps will not open and preferences will not be saved",
                                            "Vista previa · no se abren apps ni se guardan preferencias"))
                preview.add_css_class("dim-label")
                preview.set_margin_bottom(8)
                root.append(preview)

            body = Gtk.Box(vexpand=True)
            self.stack = Gtk.Stack(transition_type=Gtk.StackTransitionType.CROSSFADE, vexpand=True, hexpand=True)
            sidebar = Gtk.StackSidebar(stack=self.stack)
            sidebar.set_size_request(205, -1)
            body.append(sidebar)
            body.append(Gtk.Separator(orientation=Gtk.Orientation.VERTICAL))
            body.append(self.stack)
            root.append(body)
            for page in pages:
                self.stack.add_titled(self.make_page(page), page[0], T(page[1]))
            self.stack.connect("notify::visible-child-name", self.update_navigation)
            root.append(Gtk.Separator())
            footer = Gtk.Box(spacing=10)
            for side in ("top", "bottom", "start", "end"):
                getattr(footer, "set_margin_" + side)(12)
            self.on_login = Gtk.CheckButton(label=tr("Show this welcome at sign-in", "Mostrar esta bienvenida al iniciar sesión"))
            self.on_login.set_active(bool(self.saved and self.saved["show_on_login"]))
            footer.append(self.on_login)
            footer.append(Gtk.Box(hexpand=True))
            self.back = Gtk.Button(label=tr("Back", "Atrás"))
            self.back.connect("clicked", lambda *_: self.navigate(-1))
            footer.append(self.back)
            self.next = Gtk.Button(label=tr("Next", "Siguiente"))
            self.next.add_css_class("suggested-action")
            self.next.connect("clicked", lambda *_: self.navigate(1))
            footer.append(self.next)
            root.append(footer)
            self.stack.set_visible_child_name(options.page)
            self.update_navigation()

        def notify(self, message):
            self.overlay.add_toast(Adw.Toast(title=message, timeout=5))

        def on_close(self, *_):
            if options.preview:
                return False
            try:
                save_state(self.state_file, self.on_login.get_active())
            except OSError:
                # A read-only/unavailable home must never trap someone in Welcome.
                print(tr("Could not save the sign-in preference; Welcome may appear again.",
                         "No se pudo guardar la preferencia; la bienvenida puede volver a aparecer."),
                      file=sys.stderr)
            return False

        def update_navigation(self, *_):
            index = next(i for i, page in enumerate(pages) if page[0] == self.stack.get_visible_child_name())
            self.back.set_sensitive(index > 0)
            self.next.set_label(tr("Done", "Listo") if index == len(pages) - 1 else tr("Next", "Siguiente"))

        def navigate(self, step):
            index = next(i for i, page in enumerate(pages) if page[0] == self.stack.get_visible_child_name())
            target = index + step
            if target == len(pages):
                self.close()
            elif 0 <= target < len(pages):
                self.stack.set_visible_child_name(pages[target][0])

        def label(self, value, css=None):
            label = Gtk.Label(label=value, wrap=True, xalign=0)
            label.set_max_width_chars(70)
            if css:
                label.add_css_class(css)
            return label

        def make_page(self, page):
            column = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20)
            for side in ("top", "bottom", "start", "end"):
                getattr(column, "set_margin_" + side)(28)
            clamp = Adw.Clamp(maximum_size=760, tightening_threshold=560, child=column)
            scroll = Gtk.ScrolledWindow(hscrollbar_policy=Gtk.PolicyType.NEVER, child=clamp)
            if page[0] == "welcome":
                column.set_valign(Gtk.Align.CENTER)
                if logo.is_file():
                    picture = Gtk.Picture.new_for_filename(str(logo))
                    picture.set_size_request(170, 170)
                    picture.set_can_shrink(True)
                    picture.set_halign(Gtk.Align.CENTER)
                    column.append(picture)
                else:
                    image = Gtk.Image.new_from_icon_name("computer-symbolic")
                    image.set_pixel_size(80)
                    column.append(image)
                title = self.label(T(page[2]), "title-1")
                title.set_halign(Gtk.Align.CENTER)
                column.append(title)
                tagline = self.label(T(page[3]), "title-3")
                tagline.set_halign(Gtk.Align.CENTER)
                column.append(tagline)
                intro = self.label(tr("Meet your apps, protect your files and discover your new home.",
                                      "Conocé tus apps, protegé tus archivos y descubrí tu nuevo hogar."))
                intro.set_justify(Gtk.Justification.CENTER)
                intro.set_halign(Gtk.Align.CENTER)
                column.append(intro)
                start = Gtk.Button(label=tr("Explore your apps", "Conocé tus apps"), halign=Gtk.Align.CENTER)
                start.add_css_class("suggested-action")
                start.add_css_class("pill")
                start.connect("clicked", lambda *_: self.stack.set_visible_child_name("everyday"))
                welcome_actions = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL,
                                          spacing=12, halign=Gtk.Align.CENTER)
                welcome_actions.append(start)
                guide = Gtk.Button(label=tr("Mighty User Guide", "Manual de Mighty"))
                guide.add_css_class("pill")
                guide.connect("clicked", self.launch, "manual")
                welcome_actions.append(guide)
                column.append(welcome_actions)
                news = Gtk.Button(label=tr("What changed in this build", "Novedades de esta compilación"), halign=Gtk.Align.CENTER)
                news.connect("clicked", self.launch, "release-notes")
                column.append(news)
                if live:
                    self.hardware_entry = Gtk.Button(label=T(LIVE_HARDWARE_PAGE[1]), halign=Gtk.Align.CENTER)
                    self.hardware_entry.add_css_class("pill")
                    self.hardware_entry.connect("clicked", lambda *_: self.stack.set_visible_child_name(LIVE_HARDWARE_PAGE[0]))
                    column.append(self.hardware_entry)
                credit = self.label(tr("Mighty is Debian with GNOME, with selected apps and settings to make your workspace ready from the first start. You can close this guide and reopen Mighty Welcome from the app menu.",
                                       "Mighty es Debian con GNOME, con una selección de aplicaciones y ajustes para tener tu entorno listo desde el primer inicio. Podés cerrar esta guía y volver a abrir Mighty Welcome desde el menú."), "dim-label")
                credit.set_justify(Gtk.Justification.CENTER)
                credit.set_halign(Gtk.Align.CENTER)
                column.append(credit)
                return scroll

            column.append(self.label(T(page[2]), "title-1"))
            column.append(self.label(T(page[3]), "dim-label"))
            if page[0] == "shortcuts":
                self.add_wallpaper_switch(column)
                add_shortcuts(self, column, language, options.preview)
            if page[0] in ("projects", "support"):
                add_community(self, column, page[0], language, options.preview)
            if page[0] == "optional":
                add_catalog(self, column, language, options.preview, app_dir)
            if page[0] == "system":
                add_desktop_icons_panel(self,column,language,options.preview)
            if page[0] == "fonts":
                families = nerd_font_samples(family.get_name() for family in self.get_pango_context().list_families())
                self.font_samples = families
                for family in families:
                    sample = self.label(tr("Your next chapter. Aa 0123     ",
                                           "Tu próximo capítulo. Aa 0123     "))
                    attributes = Pango.AttrList()
                    attributes.insert(Pango.attr_font_desc_new(Pango.FontDescription.from_string(family + " 18")))
                    sample.set_attributes(attributes)
                    column.append(self.label(family, "caption"))
                    column.append(sample)
                if not families:
                    column.append(self.label(tr("No Nerd Fonts available on this computer.",
                                                "No hay Nerd Fonts disponibles en este equipo.")))
            for group_title, cards in page[4]:
                group = Adw.PreferencesGroup(title=GLib.markup_escape_text(T(group_title)))
                for name, description, actions in cards:
                    row = Adw.ActionRow()
                    row.set_use_markup(False)
                    localized_name = T(name) if isinstance(name, tuple) else name
                    row.set_title(localized_name)
                    row.set_subtitle(T(description))
                    row.set_title_lines(0)
                    row.set_subtitle_lines(0)
                    # One common action rail across every page, independent of label length.
                    flow = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6,
                                   valign=Gtk.Align.CENTER, halign=Gtk.Align.END)
                    flow.set_size_request(240, -1)
                    self.action_column_sizes.add_widget(flow)
                    for key in actions:
                        label = ACTIONS[key].label
                        translations = {
                            "Online Accounts": tr("Online Accounts", "Cuentas en línea"),
                            "Passwords and Keys": tr("Passwords and Keys", "Contraseñas y claves"),
                            "Characters": tr("Characters", "Caracteres"),
                            "Install Docker + Compose…": tr("Install Docker + Compose…", "Instalar Docker + Compose…"),
                            "Tailscale · Linux installation": tr("Tailscale · Linux installation", "Tailscale · Instalación en Linux"),
                            "Twingate website": tr("Twingate website", "Página de Twingate"),
                            "Docker deployment guide": tr("Docker deployment guide", "Guía de despliegue con Docker"),
                            "Photos": tr("Photos", "Fotos"),
                            "Calculator": tr("Calculator", "Calculadora"),
                            "Clocks": tr("Clocks", "Relojes"),
                            "Disk Usage": tr("Disk Usage", "Uso de disco"),
                            "Read license": tr("Read license", "Leer licencia"),
                            "Install Microsoft fonts…": tr("Install…", "Instalar…"),
                            "Files": tr("Files", "Archivos"),
                            "Files guide": tr("Files guide", "Guía de Archivos"),
                            "Archive Manager": tr("Archive Manager", "Gestor de archivadores"),
                            "Wi-Fi Help": tr("Wi-Fi Help", "Ayuda Wi-Fi"),
                            "Ulauncher updates": tr("Ulauncher updates", "Actualizar Ulauncher"), "Settings": tr("Settings", "Ajustes"),
                            "What changed": tr("What changed", "Qué cambió"),
                            "Energy and noise · Alpha": tr("Energy and noise · Alpha", "Energía y ruido · Alpha"),
                            "Wi-Fi Settings": tr("Wi-Fi Settings", "Ajustes Wi-Fi"),
                            "Sound Settings": tr("Sound Settings", "Ajustes de sonido"),
                            "Display Settings": tr("Display Settings", "Ajustes de pantalla"),
                            "User guide": tr("User guide", "Manual de uso"),
                            "Software": tr("Software", "Software"), "Check GPU": tr("Check GPU", "Revisar GPU"),
                        }
                        button = Gtk.Button(label=translations.get(label, label), hexpand=True,
                                            halign=Gtk.Align.FILL)
                        button.get_child().set_wrap(True)
                        button.get_child().set_max_width_chars(20)
                        button.get_child().set_justify(Gtk.Justification.CENTER)
                        if ACTIONS[key].search:
                            button.set_tooltip_text(tr("Find in Software — no automatic installation",
                                                      "Buscar en Software — sin instalación automática"))
                        target = resolve_action(key, Gio.DesktopAppInfo.new, app_dir=app_dir, language=language)
                        if target is None and not options.preview:
                            button.set_sensitive(False)
                            button.set_tooltip_text(tr("Not available on this computer", "No disponible en este equipo"))
                        button.connect("clicked", self.launch, key)
                        flow.append(button)
                        self.action_buttons.append((key, button))
                    if page[0] == "optional":
                        self.optional_rows.append((row, (localized_name + " " + T(description)).casefold()))
                        for key in actions:
                            if key in CATALOG:
                                check = Gtk.CheckButton(label=CATALOG[key].name + " · " + CATALOG[key].source)
                                check.connect("toggled", self.optional_changed)
                                self.optional_checks[key] = check
                                flow.prepend(check)
                    if page[0] == "test-computer":
                        choices = [tr("Not tested", "Sin probar"), tr("Works", "Funciona"), tr("Problem", "Con problemas")]
                        outcome = Gtk.DropDown.new_from_strings(choices)
                        outcome.update_property([Gtk.AccessibleProperty.LABEL], [localized_name])
                        self.hardware_checks.append((localized_name, outcome, choices))
                        flow.append(outcome)
                    if actions:
                        row.add_suffix(flow)
                    group.add(row)
                column.append(group)
            if page[0] == "test-computer":
                export = Gtk.Button(label=tr("Save my results…", "Guardar mis resultados…"), sensitive=not options.preview)
                export.connect("clicked", self.export_results)
                column.append(export)
            if page[0] == "optional":
                panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
                scroll.set_vexpand(True)
                panel.append(scroll)
                panel.append(self.optional_footer)
                return panel
            return scroll

        def export_results(self, *_):
            lines = [tr("Mighty · Manual hardware checks", "Mighty · Pruebas manuales de hardware")]
            for name, outcome, choices in self.hardware_checks:
                lines.append(f"{name} · {choices[outcome.get_selected()]}")
            dialog = Gtk.FileChooserNative.new(tr("Save results", "Guardar resultados"), self,
                Gtk.FileChooserAction.SAVE, tr("Save", "Guardar"), tr("Cancel", "Cancelar"))
            dialog.set_current_name("mighty-hardware.txt")

            def save(chooser, response):
                if response == Gtk.ResponseType.ACCEPT:
                    try:
                        chooser.get_file().replace_contents(("\n".join(lines) + "\n").encode(),
                            None, False, Gio.FileCreateFlags.PRIVATE, None)
                        self.notify(tr("Report saved.", "Informe guardado."))
                    except GLib.Error:
                        self.notify(tr("Could not save the report.", "No se pudo guardar el informe."))
                chooser.destroy()
            dialog.connect("response", save)
            dialog.show()

        def add_wallpaper_switch(self, column):
            group = Adw.PreferencesGroup(title=tr("Wallpaper", "Fondo de pantalla"))
            row = Adw.ActionRow()
            row.set_title(tr("Show shortcuts · Blueprint (English)", "Mostrar atajos · Blueprint (inglés)"))
            row.set_subtitle(tr("Switch between clean Blueprint and its English shortcut guide. Select Blueprint in Settings first. Other wallpapers are left unchanged.",
                                "Alterná entre Blueprint limpio y su guía de atajos en inglés. Elegí Blueprint en Ajustes primero. Otros fondos se conservan."))
            toggle = Gtk.Switch(valign=Gtk.Align.CENTER)
            settings = None
            if not options.preview:
                try:
                    settings = Gio.Settings.new("org.gnome.desktop.background")
                    active, available = wallpaper_state(settings)
                    toggle.set_active(active)
                    toggle.set_sensitive(available)
                except GLib.Error:
                    toggle.set_sensitive(False)
            row.add_suffix(toggle)
            row.set_activatable_widget(toggle)
            def changed(switch, requested):
                if options.preview:
                    self.notify(tr("Preview: wallpaper will not change", "Vista previa: no se cambia el fondo"))
                    return False
                try:
                    if settings is None:
                        return True
                    set_wallpaper_visible(settings, requested)
                    return False
                except (ValueError, GLib.Error):
                    self.notify(tr("Select Blueprint in Settings and reopen Welcome.",
                                   "Elegí Blueprint en Ajustes y volvé a abrir la bienvenida."))
                    return True
            toggle.connect("state-set", changed)
            group.add(row)
            column.append(group)

        def launch(self, _button, key):
            self.actions_seen.append(key)
            if options.preview:
                self.notify(tr("Preview: would open ", "Vista previa: se abriría ") + ACTIONS[key].label)
                return
            target = resolve_action(key, Gio.DesktopAppInfo.new, app_dir=app_dir, language=language)
            if target is None:
                self.notify(tr("This tool is not available on this computer.", "Esta herramienta no está disponible en este equipo."))
                return
            try:
                kind, value = target
                if kind == "desktop":
                    success = value.launch([], self.get_display().get_app_launch_context())
                    if not success:
                        raise OSError("Desktop launch failed")
                elif kind == "uri":
                    Gio.AppInfo.launch_default_for_uri_async(
                        value, self.get_display().get_app_launch_context(), None, self.uri_finished)
                else:
                    # Fixed argv only. Never pass a command string through a shell.
                    if key in ("microsoft-fonts", "docker"):
                        value = (*value, "--language", language)
                    subprocess.Popen(value, stdin=subprocess.DEVNULL,
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                     start_new_session=True)
            except (GLib.Error, OSError):
                self.notify(tr("Could not open this tool. Try opening it from the app menu.",
                               "No se pudo abrir la herramienta. Probá abrirla desde el menú."))

        def uri_finished(self, _source, result):
            try:
                Gio.AppInfo.launch_default_for_uri_finish(result)
            except GLib.Error:
                self.notify(tr("Could not open the link. Check your default browser.",
                               "No se pudo abrir el enlace. Revisá el navegador predeterminado."))

    class WelcomeApp(Adw.Application):
        def __init__(self):
            flags = Gio.ApplicationFlags.NON_UNIQUE if options.preview else Gio.ApplicationFlags.DEFAULT_FLAGS
            super().__init__(application_id="org.mighty.Welcome", flags=flags)
            self.window = None
            self.seen_pages = []
            self.test_index = 0

        def do_activate(self):
            if not self.window:
                self.window = WelcomeWindow(self)
            self.window.present()
            if options.smoke_test:
                GLib.timeout_add(450, self.exercise)

        def exercise(self):
            if self.test_index == 0:
                self.window.stack.set_visible_child_name("welcome")
                assert hasattr(self.window, "hardware_entry") == live
                if live:
                    self.window.hardware_entry.emit("clicked")
                    assert self.window.stack.get_visible_child_name() == LIVE_HARDWARE_PAGE[0]
                    self.window.back.emit("clicked")
                    assert self.window.stack.get_visible_child_name() == "welcome"
            if self.test_index < len(pages):
                page = pages[self.test_index]
                self.window.stack.set_visible_child_name(page[0])
                self.seen_pages.append(page[0])
                current = self.window.stack.get_visible_child()
                for _, button in self.window.action_buttons:
                    if button.is_ancestor(current):
                        button.emit("clicked")
                self.test_index += 1
                return True
            assert len(self.seen_pages) == len(pages)
            expected_actions = [key for page in pages for _, cards in page[4]
                                for _, _, keys in cards for key in keys]
            assert self.window.actions_seen == expected_actions
            # No disk writes and no launches in preview, including closing.
            self.window.on_login.set_active(True)
            self.window.on_close()
            print(json.dumps({"welcome_ui": "PASS", "language": language,
                              "pages": self.seen_pages,
                              "font_samples": self.window.font_samples,
                              "actions": sorted(set(self.window.actions_seen)),
                              "preview": True}), flush=True)
            self.quit()
            return False

    return WelcomeApp().run([sys.argv[0]])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true", help="Do not launch apps or save preferences")
    parser.add_argument("--language", choices=["en", "es"], help="Override the system language")
    parser.add_argument("--page", choices=[page[0] for page in available_pages(live=True)], default="welcome")
    parser.add_argument("--autostart", action="store_true", help="Respect first-run and Live-session rules")
    parser.add_argument("--smoke-test", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--preview-live", action="store_true", help="Show live-only pages in preview")
    options = parser.parse_args()
    if options.smoke_test and not options.preview:
        parser.error("--smoke-test requires --preview")
    if options.preview_live and not options.preview:
        parser.error("--preview-live requires --preview")
    live = is_live()
    if options.autostart and not should_autostart(load_state(state_path()), live):
        return 0
    show_live_pages = live or options.preview_live
    if options.page == LIVE_HARDWARE_PAGE[0] and not show_live_pages:
        parser.error("The hardware check is available in a live session or with --preview --preview-live")
    try:
        return run(options, live=show_live_pages)
    except (ImportError, ValueError) as exc:
        print(f"Mighty Welcome needs GTK4, libadwaita and Python GI: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
