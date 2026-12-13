# SPDX-License-Identifier: GPL-3.0-or-later
"""Offline bilingual shortcuts matching Mighty defaults; user overrides may differ."""
import re
import shlex
import unicodedata
from pathlib import Path
SHORTCUTS = [
 ('Dictation','Dictado','Super + D','Amanuensis · start or stop dictation','Amanuensis · iniciar o detener dictado'),
 ('Desktop','Escritorio','Super','Overview and search','Vista general y búsqueda'),
 ('Desktop','Escritorio','Super + A','Show apps','Mostrar aplicaciones'),
 ('Desktop','Escritorio','Alt + Space','Open Ulauncher','Abrir Ulauncher'),
 ('Desktop','Escritorio','Super + Enter','Open Terminal','Abrir Terminal'),
 ('Desktop','Escritorio','Alt + Tab','Switch windows','Cambiar de ventana'),
 ('Desktop','Escritorio','Super + Tab','Switch apps','Cambiar de aplicación'),
 ('Desktop','Escritorio','Super + Q','Close window','Cerrar ventana'),
 ('Desktop','Escritorio','Super + L','Lock screen','Bloquear pantalla'),
 ('Desktop','Escritorio','Ctrl + Alt + ← / →','Switch workspaces','Cambiar de escritorio'),
 ('Desktop','Escritorio','Super + F1…F4','Go to workspace 1…4','Ir al escritorio 1…4'),
 ('Desktop','Escritorio','Super + ↑ / ↓','Maximize / restore','Maximizar / restaurar'),
 ('Screenshots','Capturas','Print','GNOME: choose area, screen, window or recording','GNOME: elegir región, pantalla, ventana o grabación'),
 ('Screenshots','Capturas','Shift + Print','Capture whole screen','Capturar pantalla completa'),
 ('Screenshots','Capturas','Alt + Print','Capture active window','Capturar ventana activa'),
 ('Files','Archivos','Ctrl + L','Enter a path','Escribir una ruta'),
 ('Files','Archivos','Ctrl + T / Ctrl + W','Open / close tab','Abrir / cerrar pestaña'),
 ('Files','Archivos','Ctrl + Shift + N','New folder','Crear carpeta'),
 ('Files','Archivos','Ctrl + Alt + C','Copy selection to another tab','Copiar la selección a otra pestaña'),
 ('Files','Archivos','Ctrl + Alt + M','Move selection to another tab','Mover la selección a otra pestaña'),
 ('Files','Archivos','Ctrl + H','Show hidden files','Mostrar archivos ocultos'),
 ('Files','Archivos','Ctrl + D','Bookmark folder','Agregar carpeta a marcadores'),
 ('Files','Archivos','F2','Rename selection','Renombrar selección'),
 ('Files','Archivos','Space','Preview selection','Previsualizar selección'),
 ('Files','Archivos','Alt + ← / → / ↑','Back / forward / parent folder','Atrás / adelante / carpeta superior'),
 ('Brave','Brave','Ctrl + L','Address bar','Barra de direcciones'),
 ('Brave','Brave','Ctrl + T / Ctrl + W','Open / close tab','Abrir / cerrar pestaña'),
 ('Brave','Brave','Ctrl + Shift + T','Reopen closed tab','Recuperar pestaña cerrada'),
 ('Brave','Brave','Ctrl + Tab / Ctrl + Shift + Tab','Next / previous tab','Pestaña siguiente / anterior'),
 ('Brave','Brave','Ctrl + F','Find in page','Buscar en la página'),
 ('Brave','Brave','Ctrl + + / − / 0','Zoom in / out / reset','Aumentar / reducir / restablecer zoom'),
]

TASK_ALIASES = {
    'Super + D': 'dictar dictation voice typing',
    'Ctrl + Alt + C': 'copiar un archivo copy a file',
    'Ctrl + Alt + M': 'mover un archivo move a file',
}

def search_words(value):
    normalized = unicodedata.normalize('NFKD', value.casefold())
    folded = ''.join(char for char in normalized if not unicodedata.combining(char))
    return re.findall(r'\w+|[^\s\w+]', folded)


def matching(query='',language='en'):
    terms = search_words(query)
    es = language == 'es'
    results = []
    for row in SHORTCUTS:
        words = search_words(' '.join((*row, TASK_ALIASES.get(row[2], ''))))
        if all(any(word.startswith(term) for word in words) for term in terms):
            results.append((row[1] if es else row[0], row[2], row[4] if es else row[3]))
    return results


def accelerator_key(value):
    """Compare the aliases used in GNOME settings without requiring a display."""
    aliases = {'ctrl': 'control', 'primary': 'control', 'mod1': 'alt', 'mod4': 'super'}
    modifiers = frozenset(aliases.get(part.lower(), part.lower())
                          for part in re.findall(r'<([^>]+)>', value))
    key = re.sub(r'<[^>]+>', '', value).lower()
    return modifiers, key


def binding_conflicts(bindings, target):
    selected = accelerator_key(target)
    if not selected[1]:
        return []
    return [name for name, values in bindings.items()
            if any(accelerator_key(value) == selected for value in values)]


def dictation_bindings(settings_factory):
    """Read only registered GNOME shortcuts. Never change or persist preferences."""
    media = settings_factory('org.gnome.settings-daemon.plugins.media-keys', None)
    if media is None:
        return {'bindings': [], 'available': False}
    bindings = {}
    dictation = []
    schema = 'org.gnome.settings-daemon.plugins.media-keys.custom-keybinding'
    for path in media.get_strv('custom-keybindings'):
        if not path.startswith('/') or not path.endswith('/'):
            continue
        custom = settings_factory(schema, path)
        if custom is None:
            continue
        key = custom.get_string('binding')
        command = custom.get_string('command')
        argv = shlex.split(command)
        if argv and Path(argv[0]).name == 'mighty-dictation' and '--toggle' in argv[1:]:
            dictation.append(key)
        else:
            bindings[custom.get_string('name') or path] = [key]
    for schema in ('org.gnome.desktop.wm.keybindings', 'org.gnome.mutter.keybindings',
                   'org.gnome.mutter.wayland.keybindings', 'org.gnome.shell.keybindings',
                   'org.gnome.settings-daemon.plugins.media-keys'):
        settings = settings_factory(schema, None)
        if settings is None:
            continue
        for key in settings.props.settings_schema.list_keys():
            value = settings.get_value(key).unpack()
            if isinstance(value, str):
                value = [value]
            if isinstance(value, list) and all(isinstance(item, str) for item in value) and key != 'custom-keybindings':
                bindings[schema + '/' + key] = value
    result = []
    for index, key in enumerate(dictation):
        other = dict(bindings)
        for number, duplicate in enumerate(dictation):
            if number != index:
                other['Amanuensis ' + str(number + 1)] = [duplicate]
        result.append({'shortcut': key, 'conflicts': binding_conflicts(other, key)})
    return {'bindings': result, 'available': True}
