# SPDX-License-Identifier: GPL-3.0-or-later
"""Native Welcome panels; no background services and no web dependency."""
from pathlib import Path
import subprocess
import threading
from catalog import CATALOG, installed_keys
from community import DONATION_METHODS, load as load_community
from shortcuts import matching

def add_shortcuts(window,column,language,preview=False):
    from gi.repository import Gtk, Adw, Gio, GLib
    es=language=='es'
    search=Gtk.SearchEntry(placeholder_text='Buscá una tarea o un atajo…' if es else 'Find a task or shortcut…')
    column.append(search)
    column.append(window.label('Atajos de Mighty: tus cambios personales pueden ser diferentes. Print también puede llamarse Impr Pant.' if es else 'Mighty defaults: your personal changes may differ. Print may be labelled PrtSc.','dim-label'))
    settings_button = Gtk.Button(label='Configurar atajos…' if es else 'Configure shortcuts…')
    settings_button.connect('clicked', window.launch, 'keyboard')
    column.append(settings_button)
    check = Gtk.Button(label='Comprobar atajo de Amanuensis' if es else 'Check Amanuensis shortcut')
    column.append(check)
    status = window.label('','dim-label')
    column.append(status)
    def check_binding(*_):
        if preview:
            status.set_text('Vista previa' if es else 'Preview')
            return
        from shortcuts import dictation_bindings
        def factory(schema, path):
            source = Gio.SettingsSchemaSource.get_default()
            definition = source.lookup(schema, True) if source else None
            return Gio.Settings.new_full(definition, None, path) if definition else None
        try:
            report = dictation_bindings(factory)
            if not report['available']:
                message = 'Configuración de GNOME no disponible.' if es else 'GNOME settings unavailable.'
            elif not report['bindings']:
                message = 'Amanuensis no tiene un atajo registrado. Podés configurarlo en Ajustes.' if es else 'Amanuensis has no registered shortcut. Configure it in Settings.'
            else:
                messages = []
                for row in report['bindings']:
                    key = row['shortcut'] or ('Sin asignar' if es else 'Unassigned')
                    text = ('Conflictos detectados' if es else 'Conflicts found') if row['conflicts'] else ('Sin conflictos en los atajos de GNOME revisados' if es else 'No conflicts in the checked GNOME shortcuts')
                    if row['conflicts']:
                        text += ' · ' + ', '.join(name.rsplit('/', 1)[-1] for name in row['conflicts'])
                    messages.append(key + ' · ' + text)
                message = '\n'.join(messages)
            status.set_text(message)
        except (GLib.Error, ValueError):
            status.set_text('No se pudo leer la configuración de atajos.' if es else 'Could not read shortcut settings.')
    check.connect('clicked', check_binding)
    rows=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=12);column.append(rows)
    def render(*_):
        while rows.get_first_child():rows.remove(rows.get_first_child())
        group=None;title=None
        for category,keys,description in matching(search.get_text(),language):
            if category!=title:
                title=category;group=Adw.PreferencesGroup(title=title);rows.append(group)
            row=Adw.ActionRow(title=description,subtitle=keys)
            row.set_use_markup(False);row.set_title_lines(0);row.set_subtitle_lines(0);group.add(row)
        if group is None:rows.append(window.label('Sin resultados' if es else 'No matches'))
    search.connect('search-changed',render);render()
    window.shortcut_search=search

def add_community(window,column,page,language,preview):
    from gi.repository import Gtk, Adw, Gio
    es=language=='es'
    try:data=load_community()
    except (OSError,ValueError,KeyError,TypeError):
        column.append(window.label('Configuración no disponible.' if es else 'Configuration unavailable.'));return
    if page=='projects':
        if not data['projects']:
            column.append(window.label('Estamos preparando nuestra selección. Cada proyecto tendrá una descripción y un enlace oficial.' if es else 'Our selection is being prepared. Each project will have a description and its official link.'))
        for project in data['projects']:
            group=Adw.PreferencesGroup()
            row=Adw.ActionRow(title=project['name'],subtitle=project['description_es' if es else 'description_en']);row.set_use_markup(False)
            button=Gtk.Button(label='Sitio oficial' if es else 'Official website',valign=Gtk.Align.CENTER)
            def open_url(_button,url=project['url']):
                if preview:window.notify('Vista previa' if es else 'Preview');return
                Gio.AppInfo.launch_default_for_uri_async(url,window.get_display().get_app_launch_context(),None,window.uri_finished)
            button.connect('clicked',open_url);action_rail(window,row,button);group.add(row);column.append(group)
    else:
        add_donations(window, column, data['donations'], es, preview)


def add_donations(window, column, addresses, es, preview):
    from gi.repository import Adw, GObject, Gtk

    methods = [key for key in DONATION_METHODS if key in addresses]
    if not methods:
        return

    labels = [' · '.join(DONATION_METHODS[key][:2]) for key in methods]
    group = Adw.PreferencesGroup()
    method = Adw.ComboRow(title='Moneda y red' if es else 'Currency and network')
    method.set_model(Gtk.StringList.new(labels))
    method.set_selected(0)
    group.add(method)
    column.append(group)
    column.append(window.label(
        'Elegí la misma moneda y red en la billetera desde la que enviás.' if es
        else 'Choose the same currency and network in the wallet you send from.',
        'dim-label',
    ))

    details = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
    minimum = window.label('')
    details.append(minimum)
    qr = Gtk.Picture()
    qr.set_size_request(200, 200)
    qr.set_halign(Gtk.Align.START)
    qr.set_can_shrink(True)
    details.append(qr)
    address = window.label('')
    address.set_selectable(True)
    address.add_css_class('monospace')
    details.append(address)
    copy = Gtk.Button(label='Copiar dirección' if es else 'Copy address',
                      halign=Gtk.Align.START)
    details.append(copy)
    column.append(details)

    def update(*_):
        selected = method.get_selected()
        key = methods[selected]
        currency, network, amount, _pattern = DONATION_METHODS[key]
        label = (f'Mínimo a recibir por {network}: {amount} {currency}' if es
                 else f'Minimum received over {network}: {amount} {currency}')
        minimum.set_text(label)
        qr.set_alternative_text(labels[selected] + ' QR')
        qr.set_filename(str(Path(__file__).with_name(key + '.png')))
        address.set_text(addresses[key])

    def copy_address(_button):
        if preview:
            window.notify('Vista previa' if es else 'Preview')
            return
        value = addresses[methods[method.get_selected()]]
        window.get_clipboard().set(GObject.Value(str, value))
        window.notify('Dirección copiada' if es else 'Address copied')

    method.connect('notify::selected', update)
    copy.connect('clicked', copy_address)
    update()

def add_catalog(window,column,language,preview,app_dir):
    from gi.repository import Gtk,GLib
    es=language=='es';window.optional_checks={};window.optional_rows=[]
    search=Gtk.SearchEntry(placeholder_text='Buscar aplicaciones…' if es else 'Search apps…');column.append(search)
    review=Gtk.Button(label='Revisar e instalar selección' if es else 'Review and install selection')
    review.set_sensitive(False);window.optional_review=review
    summary=window.label('Sin aplicaciones seleccionadas' if es else 'No apps selected','dim-label')
    footer=Gtk.ActionBar()
    footer.pack_start(summary);footer.pack_end(review)
    window.optional_footer=footer
    def changed(*_):
        selected=[key for key,button in window.optional_checks.items() if button.get_active()]
        review.set_sensitive(bool(selected));summary.set_text((f'{len(selected)} seleccionadas' if es else f'{len(selected)} selected') if selected else ('Sin aplicaciones seleccionadas' if es else 'No apps selected'))
        review.set_label((f'Revisar e instalar ({len(selected)})' if es else f'Review and install ({len(selected)})') if selected else ('Revisar e instalar selección' if es else 'Review and install selection'))
    def filtered(*_):
        query=search.get_text().casefold().strip()
        for row,haystack in window.optional_rows:row.set_visible(query in haystack)
    def install(*_):
        selected=[k for k,b in window.optional_checks.items() if b.get_active()]
        if preview:window.notify('Vista previa: no se instala software' if es else 'Preview: no software installed');return
        import shutil
        terminal=shutil.which('gnome-terminal')
        if not terminal:window.notify('Terminal no disponible' if es else 'Terminal unavailable');return
        try:subprocess.Popen((terminal,'--','/usr/bin/python3',str(Path(app_dir)/'install_optional.py'),'--language',language,*selected),start_new_session=True)
        except OSError:window.notify('No se pudo abrir el instalador' if es else 'Could not open installer')
    search.connect('search-changed',filtered);review.connect('clicked',install)
    window.optional_changed=changed;window.optional_search=search
    def refresh():
        def apply(found):
            for key,button in window.optional_checks.items():
                yes=key in found;button.set_active(False) if yes else None
                button.set_sensitive(not yes)
                button.set_label(CATALOG[key].name + ' · ' + (('Instalada' if es else 'Installed') if yes else CATALOG[key].source))
            changed();return False
        def query():GLib.idle_add(apply,installed_keys())
        threading.Thread(target=query,daemon=True).start();return False
    if not preview:GLib.idle_add(refresh)


def action_rail(window,row,button):
    from gi.repository import Gtk
    rail=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,halign=Gtk.Align.END,valign=Gtk.Align.CENTER)
    rail.set_size_request(240,-1);window.action_column_sizes.add_widget(rail)
    button.set_hexpand(True);button.set_halign(Gtk.Align.FILL)
    button.get_child().set_wrap(True);button.get_child().set_max_width_chars(20)
    button.get_child().set_justify(Gtk.Justification.CENTER)
    rail.append(button);row.add_suffix(rail)
