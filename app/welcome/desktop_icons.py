# SPDX-License-Identifier: GPL-3.0-or-later
"""Desktop shortcuts through DING and GNOME's own per-user settings.

No desktop files, mount commands, network connections or background service.
"""
EXTENSION='ding@rastersoft.com'
ITEMS=(
 ('show-home','Home folder','Carpeta personal'),
 ('show-trash','Trash','Papelera'),
 ('show-volumes','External drives','Unidades externas'),
 ('show-network-volumes','Network drives','Unidades de red'),
)
KEYS={item[0] for item in ITEMS}


def set_visible(desktop,shell,key,value,enable_extension=None):
    if key not in KEYS or type(value) is not bool:raise ValueError('Unknown desktop option')
    if not desktop.is_writable(key):raise ValueError('Desktop preference is locked')
    if value:
        if shell.get_boolean('disable-user-extensions'):raise ValueError('GNOME extensions are disabled globally')
        enabled=shell.get_strv('enabled-extensions');disabled=shell.get_strv('disabled-extensions')
        for setting in ('enabled-extensions','disabled-extensions'):
            if not shell.is_writable(setting):raise ValueError('GNOME extension preference is locked')
        if enable_extension is not None:
            enable_extension()
        shell.delay()
        try:
            if EXTENSION not in enabled and not shell.set_strv('enabled-extensions',enabled+[EXTENSION]):raise ValueError('Cannot enable desktop icons')
            if EXTENSION in disabled and not shell.set_strv('disabled-extensions',[item for item in disabled if item!=EXTENSION]):raise ValueError('Cannot enable desktop icons')
            shell.apply()
        except Exception:
            shell.revert();raise
    # Disabling one shortcut does not disable DING: it may show other user files
    # or the Live install shortcut. Keep all unrelated preferences untouched.
    if not desktop.set_boolean(key,value):raise ValueError('Cannot save desktop preference')


def enable_ding():
    """Ask the running Shell, rather than assuming a saved flag means success."""
    from gi.repository import Gio,GLib
    bus=Gio.bus_get_sync(Gio.BusType.SESSION,None)
    def call(method,reply):
        return bus.call_sync('org.gnome.Shell.Extensions','/org/gnome/Shell/Extensions',
            'org.gnome.Shell.Extensions',method,GLib.Variant('(s)',(EXTENSION,)),
            GLib.VariantType.new(reply),Gio.DBusCallFlags.NONE,5000,None).unpack()[0]
    info=call('GetExtensionInfo','(a{sv})')
    if not info:raise ValueError('missing')
    if not call('EnableExtension','(b)'):raise ValueError('enable-failed')
    info=call('GetExtensionInfo','(a{sv})')
    if info.get('state') in (3,4,99):raise ValueError('enable-failed')


def add_panel(window,column,language,preview):
    from gi.repository import Gio,Gtk,Adw,GLib
    es=language=='es';desktop=shell=None
    if not preview:
        source=Gio.SettingsSchemaSource.get_default()
        if source.lookup('org.gnome.shell.extensions.ding',True):
            desktop=Gio.Settings.new('org.gnome.shell.extensions.ding');shell=Gio.Settings.new('org.gnome.shell')
    group=Adw.PreferencesGroup(title='Iconos del escritorio' if es else 'Desktop icons')
    group.set_description('Elegí los accesos de Desktop Icons NG. Las unidades de red aparecen cuando están montadas.' if es else 'Choose Desktop Icons NG shortcuts. Network drives appear when mounted.')
    window.desktop_icon_switches={}
    for key,en,label_es in ITEMS:
        row=Adw.ActionRow(title=label_es if es else en)
        switch=Gtk.Switch(valign=Gtk.Align.CENTER);row.add_suffix(switch);row.set_activatable_widget(switch)
        switch.set_active(False if desktop is None else desktop.get_boolean(key))
        switch.set_sensitive(preview or (desktop is not None and desktop.is_writable(key)))
        def changed(widget,value,key=key):
            if preview:
                window.notify('Vista previa: no se cambia el escritorio' if es else 'Preview: desktop is unchanged');return False
            try:set_visible(desktop,shell,key,value,enable_ding);return False
            except (ValueError,GLib.Error) as error:
                missing=isinstance(error,ValueError) and str(error)=='missing'
                window.notify(('GNOME no encuentra Desktop Icons NG (DING) en esta sesión.' if es else 'GNOME cannot find Desktop Icons NG (DING) in this session.') if missing else ('GNOME no pudo activar Desktop Icons NG. Revisá su estado en Extensiones.' if es else 'GNOME could not enable Desktop Icons NG. Check its status in Extensions.'))
                return True
        switch.connect('state-set',changed);group.add(row);window.desktop_icon_switches[key]=switch
    column.append(group)
