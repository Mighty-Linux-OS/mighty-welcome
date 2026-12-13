#!/usr/bin/python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Interactive installation of a reviewed allowlisted selection, never at login."""
import argparse
import subprocess
from catalog import CATALOG, plan

def install(keys, language='en'):
    tr=lambda en,es: es if language=='es' else en
    selected=plan(keys)
    print(tr('Selected optional apps:', 'Aplicaciones opcionales seleccionadas:'))
    for key in keys:
        item=CATALOG[key];print(f'  {item.name} — {item.source}: '+', '.join(item.packages))
    print(tr('Internet required. Package managers will show sizes and request confirmation. Flathub apps are installed for this user.',
             'Requiere Internet. Los gestores mostrarán tamaños y pedirán confirmación. Las apps Flathub se instalan para este usuario.'))
    word=tr('INSTALL','INSTALAR')
    if input(tr(f'Type {word} to continue: ',f'Escribí {word} para continuar: ')).strip()!=word:return 0
    commands=[]
    if selected['Debian']:
        commands += [('/usr/bin/sudo','/usr/bin/apt-get','update'),
                     ('/usr/bin/sudo','/usr/bin/apt-get','install',*selected['Debian'])]
    if selected['Flathub']:
        # Separate remote name avoids silently reusing a different remote called flathub.
        remote='mighty-flathub'
        commands += [('/usr/bin/flatpak','remote-add','--user','--if-not-exists',remote,'https://dl.flathub.org/repo/flathub.flatpakrepo')]
        # Verify an existing remote with this name before using it.
    for command in commands:
        if subprocess.run(command,check=False).returncode:return 1
    if selected['Flathub']:
        result=subprocess.run(('/usr/bin/flatpak','remotes','--user','--columns=name,url'),capture_output=True,text=True,check=False)
        urls = [line.split('\t',1)[1].strip().rstrip('/') for line in result.stdout.splitlines() if line.startswith('mighty-flathub\t')]
        if result.returncode or len(urls)!=1 or urls[0] not in ('https://dl.flathub.org/repo','https://repo.flathub.org/repo'):
            print(tr('Unexpected repository URL; installation stopped.','Origen inesperado; instalación detenida.'));return 1
        if subprocess.run(('/usr/bin/flatpak','install','--user','mighty-flathub',*selected['Flathub']),check=False).returncode:return 1
    print(tr('Installation finished. Reopen Welcome to refresh installed status.', 'Instalación terminada. Volvé a abrir la bienvenida para actualizar el estado.'))
    return 0

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--language',choices=('en','es'),default='en')
    parser.add_argument('apps',nargs='+',choices=tuple(CATALOG))
    args=parser.parse_args()
    try:raise SystemExit(install(args.apps,args.language))
    except (OSError,EOFError,KeyboardInterrupt) as error:
        print(str(error));raise SystemExit(1)
