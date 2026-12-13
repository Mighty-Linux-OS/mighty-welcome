# SPDX-License-Identifier: GPL-3.0-or-later
"""Offline Welcome copy: English and Spanish."""

PAGES = [('welcome',
  ('Welcome', 'Bienvenida'),
  ('Welcome to Mighty', 'Te damos la bienvenida a Mighty'),
  ('Linux 4 everyone', 'Linux 4 everyone'),
  []),
 ('system',
  ('System & first steps', 'Sistema y primeros pasos'),
  ('Make yourself at home', 'Sentite en casa'),
  ('Press Super to find apps. Alt + Space opens Ulauncher. Super + Enter opens Terminal.',
   'Pulsá Super para buscar apps. Alt + Espacio abre Ulauncher. Super + Enter abre Terminal.'),
  [(('Adjust & maintain', 'Ajustes y mantenimiento'),
    [('Settings',
      ('Change your display, keyboard, sound, Wi-Fi and other preferences.',
       'Ajustá pantalla, teclado, sonido, Wi-Fi y otras preferencias.'),
      ['settings']),
     ('Energy and noise / Energía y ruido',
      ('Alpha utility to choose quiet or power-saving and balanced profiles. Availability depends on your hardware and energy manager.',
       'Utilidad Alpha para elegir perfiles silencioso o de ahorro y equilibrado. La disponibilidad depende del hardware y del gestor de energía.'),
      ['energy']),
     ('Software & updates',
      ('Find apps and check updates in Software. Review the source before installing, especially '
       'community Flatpak packages.',
       'Buscá apps y revisá actualizaciones en Software. Comprobá el origen antes de instalar, en '
       'especial los Flatpak comunitarios.'),
      ['software']),
     ('Ulauncher',
      ('Use Alt + Space to find apps and use the selected launcher extensions. Install updates '
       'manually from the official releases.',
       'Usá Alt + Espacio para buscar apps y acceder a las extensiones seleccionadas del lanzador. '
       'Instalá sus actualizaciones manualmente desde las versiones oficiales.'),
      ['ulauncher', 'ulauncher-updates']),
     ('Pika Backup',
      ('Back up your personal files to another drive or a supported remote destination. Choose a schedule and check that you can restore a file.',
       'Respaldá tus archivos personales en otro disco o un destino remoto compatible. Elegí una frecuencia y comprobá que podés recuperar un archivo.'),
      ['pika']),
     ('Timeshift',
      ('Create system snapshots before major changes and restore an earlier system state when needed.',
       'Creá instantáneas del sistema antes de cambios importantes y recuperá un estado anterior cuando lo necesites.'),
      ['timeshift']),
     ('Flatseal',
      ('Review and adjust Flatpak app permissions, such as access to folders, the microphone and the camera.',
       'Revisá y ajustá los permisos de las aplicaciones Flatpak, como el acceso a carpetas, micrófono y cámara.'),
      ['flatseal'])]),
   (('Hardware & connection', 'Hardware y conexión'),
    [('NVIDIA GPU check',
      ('Check whether Debian recommends a driver for your graphics card. An installed Mighty '
       'system can review and install the Debian recommendation with administrator authentication. '
       'Portable previews may only detect.',
       'Consultá si Debian recomienda un controlador para tu tarjeta. En Mighty instalado, revisá '
       'e instalá la recomendación Debian con autenticación de administrador. El portable puede '
       'limitarse a detectar.'),
      ['nvidia']),
     ('Mission Center',
      ('Monitor CPU, memory, disks and network usage. Extra monitoring tools are included; '
       'available readings depend on hardware and permissions.',
       'Revisá CPU, memoria, discos y red. Se incluyen las herramientas adicionales de monitoreo; '
       'las lecturas disponibles dependen del hardware y los permisos.'),
      ['mission-center']),
     ('Wi-Fi',
      ('Manage wireless connections in Settings. Wi-Fi Help diagnoses radio blocks and can '
       'reinstall supported firmware offline.',
       'Gestioná conexiones inalámbricas en Settings. Ayuda Wi-Fi diagnostica bloqueos de radio y '
       'permite reinstalar firmware compatible sin Internet.'),
      ['wifi', 'wifi-help'])])]),
 ('shortcuts',
  ('Keyboard shortcuts', 'Atajos de teclado'),
  ('Move around with your keyboard', 'Movete con el teclado'),
  ('Find Amanuensis dictation shortcuts and shortcuts for the desktop, screenshots, Files and Brave.',
   'Consultá Super+D para Amanuensis y los atajos de escritorio, capturas, Archivos y Brave.'),
  []),
 ('everyday',
  ('Everyday apps', 'Uso cotidiano'),
  ('A few good tools, ready to go', 'Herramientas útiles para empezar'),
  ('Browse, write and work with your files. Open any app to get started.',
   'Navegá, escribí y trabajá con tus archivos. Abrí una app para empezar.'),
  [(('Web browsers', 'Navegadores'),
    [('Brave',
      ('Based on Chromium, like Chrome. Shields blocks ads and trackers.',
       'Basado en Chromium, como Chrome. Shields bloquea publicidad y rastreadores.'),
      ['brave']),
     ('Floorp',
      ('Based on Firefox, with privacy and customization controls. Review its content-blocking '
       'settings.',
       'Basado en Firefox, con controles de privacidad y personalización. Revisá sus opciones de '
       'bloqueo.'),
      ['floorp'])]),
   (('Writing & email', 'Escritura y correo'),
    [('Amanuensis',
      ('First use: press Super+D to open Amanuensis, download the speech engine and model, and enable dictation in applications. Use the Enable dictation in applications button when shown, or enable Amanuensis Input in Extensions. Then place the cursor in your app, press Super+D to speak and press it again to stop and insert the text. Supports English and Spanish.',
       'Primera vez: pulsá Super+D para abrir Amanuensis, descargá el motor y el modelo y activá el dictado en aplicaciones. Usá el botón Activar dictado en aplicaciones cuando aparezca o activá Amanuensis Input en Extensiones. Después poné el cursor en tu aplicación, pulsá Super+D para hablar y volvé a pulsarlo para detener e insertar el texto. Admite inglés y español.'),
      ['dictation']),
     ('Geary',
      ('Read and send email with the native GNOME mail client. Add your account on first launch.',
       'Leé y enviá correo con el cliente nativo de GNOME. Agregá tu cuenta al abrirlo por primera '
       'vez.'),
      ['geary']),
     ('LibreOffice',
      ('Writer for documents, Calc for spreadsheets and Impress for presentations.',
       'Writer para documentos, Calc para planillas e Impress para presentaciones.'),
      ['writer', 'calc', 'impress'])]),
   (('Files & archives', 'Archivos y compresión'),
    [('Files · Mighty',
      ('Pin files and folders to the top, use colors and emblems, preview with Space, create '
       'documents from Templates, batch-rename with F2 and compare two files or folders with Meld. '
       'Bookmarks and Starred are separate from visual emblems.',
       'Fijá archivos y carpetas arriba, usá colores y emblemas, previsualizá con Espacio, creá '
       'documentos desde Templates, renombrá varios con F2 y compará dos archivos o carpetas con '
       'Meld. Los marcadores y Destacados son distintos de los emblemas visuales.'),
      ['files']),
     ('PeaZip',
      ('Browse compressed files, create archives and extract their contents. For split archives, keep all parts together and open the first one.',
       'Revisá archivos comprimidos, creá archivos y extraé su contenido. Si están divididos en partes, guardalas juntas y abrí la primera.'),
      ['archive-manager'])]),
   (('PDF documents', 'Documentos PDF'),
    [('PDFs',
      ('Read PDFs with Okular and rearrange pages with PDF Mix Tool.',
       'Leé PDF con Okular y reordená páginas con PDF Mix Tool.'),
      ['okular', 'pdfmixtool']),
     ('Xournal++',
      ('Annotate PDFs, draw a handwritten signature or insert its image, then export the result as PDF.',
       'Anotá PDF, dibujá tu firma manuscrita o insertá su imagen y exportá el resultado como PDF.'),
      ['xournalpp'])]),
   (('Notes & multimedia', 'Notas y multimedia'),
    [('Obsidian & VLC',
      ('Keep connected notes in Obsidian. Play audio and video with VLC: codecs for common formats '
       'such as MP3, AAC and H.264 are already included.',
       'Organizá notas enlazadas en Obsidian. Reproducí audio y video con VLC: los códecs para '
       'formatos habituales como MP3, AAC y H.264 ya están incluidos.'),
      ['obsidian', 'vlc'])])]),
 ('backups',
  ('Backups', 'Copias de seguridad'),
  ('Give your work a way back', 'Dale a tu trabajo una forma de volver'),
  ('Use both tools: one protects your files, the other helps restore your system.',
   'Usá ambas herramientas: una protege tus archivos y la otra ayuda a restaurar el sistema.'),
  [(('Two tools that complement each other', 'Dos herramientas que se complementan'),
    [('Personal environment / Entorno personal',
      ('Export SSH, GPG/pass, Conda recipes, selected settings and fonts to an encrypted backup; '
       'review components before restoring.',
       'Exportá SSH, GPG/pass, recetas Conda, configuraciones elegidas y fuentes a un respaldo '
       'cifrado; revisá los componentes antes de restaurar.'),
      ['personal-environment']),
     ('Pika Backup',
      ('Back up personal and work files to another drive or a supported remote destination. Set a '
       'schedule and try restoring a file.',
       'Copiá tus archivos personales y de trabajo a otro disco o a un destino remoto compatible. '
       'Programá las copias y probá recuperar un archivo.'),
      ['pika']),
     ('Timeshift',
      ('Create system snapshots before major changes. It is not a replacement for a backup of your '
       'personal files.',
       'Creá instantáneas del sistema antes de cambios importantes. No reemplaza la copia de tus '
       'archivos personales.'),
      ['timeshift'])])]),
 ('research',
  ('Research & development', 'Investigación y desarrollo'),
  ('Your workspace for ideas', 'Un espacio para tus ideas'),
  ('A quick introduction to Mighty’s research and development tools. Use the ones you need.',
   'Una presentación breve de las herramientas de investigación y desarrollo de Mighty. Usá las '
   'que necesites.'),
  [(('Research', 'Investigación'),
    [('Synthetic dataset / Dataset artificial',
      ('Create fictional CSV, TSV, Excel or Parquet data and standalone Python code locally. '
       'Review types, ranges, missing values and explicit relationships before sharing.',
       'Creá datos ficticios CSV, TSV, Excel o Parquet y código Python autónomo localmente. Revisá '
       'tipos, rangos, faltantes y relaciones explícitas antes de compartir.'),
      ['mock-data']),
     ('Zotero',
      ('Collect references and cite your sources. Install Zotero Connector yourself in your '
       'preferred browser.',
       'Reuní bibliografía y citá tus fuentes. Instalá Zotero Connector en tu navegador '
       'preferido.'),
      ['zotero', 'connector'])]),
   (('Coding', 'Programación'),
    [('R & RStudio',
      ('Mighty includes R and its development tools. Open RStudio to work with scripts, projects '
       'and packages.',
       'Mighty incluye R y sus herramientas de desarrollo. Abrí RStudio para trabajar con scripts, '
       'proyectos y paquetes.'),
      ['rstudio']),
     ('VSCodium',
      ('Extensible code editor with project navigation, debugging and extensions. Choose '
       'extensions compatible with VSCodium.',
       'Editor de código ampliable con navegación por proyectos, depuración y extensiones. Elegí '
       'extensiones compatibles con VSCodium.'),
      ['codium']),
     ('Zed',
      ('Fast code editor focused on responsive editing and collaborative work.',
       'Editor de código centrado en la rapidez y el trabajo colaborativo.'),
      ['zed']),
     ('Geany',
      ('Lightweight editor for scripts and small projects, with the Debian plugin collection. Enable plugins in Tools → Plugin Manager. Includes syntax highlighting and build '
       'commands.',
       'Editor liviano para scripts y proyectos pequeños, con el conjunto de complementos de Debian. Activá los que necesites en Herramientas → Gestor de complementos. Incluye resaltado de sintaxis y comandos de '
       'compilación.'),
      ['geany']),
     ('Meld',
      ('Compare files and folders visually and review differences before merging changes.',
       'Compará archivos y carpetas visualmente y revisá diferencias antes de combinar cambios.'),
      ['meld'])]),
   (('Also included · Terminal', 'También incluido · Terminal'),
    [('SSH · SCP · SFTP',
      ('Connect to other computers and transfer files from Terminal with the included OpenSSH '
       'client. Use ssh user@host, scp or sftp. No SSH server is installed or enabled.',
       'Conectate a otras computadoras y transferí archivos desde Terminal con el cliente OpenSSH '
       'incluido. Usá ssh usuario@equipo, scp o sftp. No se instala ni habilita un servidor SSH.'),
      []),
     ('Miniforge · Conda',
      ('Python via Conda, installed in ~/.miniforge3. Open Terminal to work with a separate '
       'environment for each project.',
       'Python mediante Conda, instalado en ~/.miniforge3. Abrí Terminal para trabajar con un '
       'entorno separado por proyecto.'),
      [])])]),
 ('remote',
  ('Remote access', 'Acceso remoto'),
  ('Remote access & file transfer', 'Acceso remoto y transferencia de archivos'),
  ('Connect to another computer or move files between systems.',
   'Conectate a otra computadora o transferí archivos entre equipos.'),
  [(('Included in Mighty', 'Incluido en Mighty'),
    [('Remmina',
      ("open remote desktops using RDP or VNC. You will need the remote computer's connection "
       'details.',
       'abrí escritorios remotos por RDP o VNC. Necesitás los datos de conexión del equipo '
       'remoto.'),
      ['remmina']),
     ('LocalSend',
      ('Share files with nearby devices on your local network. If receiving is blocked, allow the '
       'LocalSend profile in Firewall Configuration on a trusted network. Updates are available '
       'through Software.',
       'Compartí archivos con dispositivos cercanos en tu red local. Si se bloquea la recepción, '
       'permití el perfil LocalSend en Firewall Configuration en una red de confianza. Las '
       'actualizaciones están disponibles en Software.'),
      ['localsend']),
     ('FileZilla',
      ('transfer files using FTP, FTPS or SFTP. For an SSH server, choose SFTP.',
       'transferí archivos por FTP, FTPS o SFTP. Para un servidor SSH, elegí SFTP.'),
      ['filezilla'])]),
   (('Another option', 'Otra opción'),
    [('AnyDesk',
      ('Optional, not preinstalled. Flathub offers a community package. Receiving connections '
       'requires Xorg; check session compatibility first.',
       'Opcional, no preinstalado. Flathub ofrece un paquete comunitario. Recibir conexiones '
       'requiere Xorg; revisá la compatibilidad de tu sesión.'),
      ['anydesk'])])]),
 ('fonts',
  ('Fonts', 'Tipografías'),
  ('Beautiful type, already yours', 'Mighty ya tiene letras hermosas'),
  ('Five lovely Nerd Fonts, each with text and symbols. JetBrains uses the Mono variant; the '
   'others use their standard variants.',
   'Cinco Nerd Fonts, cada una con su propio diseño, texto y símbolos. JetBrains usa la variante '
   'Mono; las demás, sus versiones normales.'),
  [(('Your choice', 'Vos elegís'),
    [('Microsoft Core Fonts',
      ('Optional: Arial, Times New Roman, Verdana, Georgia and more. Requires Internet and an '
       'administrator password. Read the proprietary license before choosing to install. Calibri, '
       'Cambria and Segoe UI are not included; Mighty already has Carlito and Caladea as '
       'alternatives to Calibri and Cambria.',
       'Opcional: Arial, Times New Roman, Verdana, Georgia y otras. Requiere Internet y contraseña '
       'de administrador. Leé la licencia propietaria antes de elegir instalarlas. No incluye '
       'Calibri, Cambria ni Segoe UI; Mighty ya tiene Carlito y Caladea como alternativas a '
       'Calibri y Cambria.'),
      ['font-license', 'microsoft-fonts'])])]),
 ('optional',
  ('More apps', 'Más aplicaciones'),
  ('Add what you need', 'Sumá lo que necesites'),
  ('These apps are optional. Open Software to review availability, source, license and download '
   'size before installing.',
   'Estas apps son opcionales. Abrí Software para revisar disponibilidad, origen, licencia y '
   'tamaño antes de instalar.'),
  [(('Optional tools', 'Herramientas opcionales'),
    [('Zen Browser',
      ('Optional Firefox-based browser with vertical tabs and workspaces. Install it from Flathub.',
       'Navegador opcional basado en Firefox, con pestañas verticales y espacios de trabajo. Instalalo desde Flathub.'),
      ['zen']),
     ('Vibe',
      ('Transcribe audio and video files, process batches and export subtitles. The official download offers a Debian package. Its models download separately. If you enable a Vibe dictation shortcut, keep Super+D for Amanuensis.',
       'Transcribí archivos de audio y video, procesá lotes y exportá subtítulos. La descarga oficial ofrece un paquete Debian. Sus modelos se descargan aparte. Si activás un atajo de dictado en Vibe, reservá Super+D para Amanuensis.'),
      ['vibe']),
     ('Shutter',
      ('Optional screenshot and annotation tool from Debian. On Wayland some capture modes are limited; use GNOME to capture and open the saved image in Shutter to annotate it.',
       'Herramienta opcional de captura y anotación desde Debian. En Wayland algunos modos de captura tienen limitaciones; podés capturar con GNOME y abrir la imagen guardada en Shutter para anotarla.'),
      ['shutter']),
     ('Impression',
      ('Optional tool for writing operating-system images to USB drives. Writing an image erases '
       'the selected drive.',
       'Herramienta opcional para grabar imágenes de sistemas operativos en USB. La grabación '
       'borra la unidad elegida.'),
      ['impression']),
     ('BleachBit',
      ('Optional cleaning utility from Debian. Review its preview before deleting anything; Mighty '
       'does not schedule cleanups.',
       'Limpieza opcional desde Debian. Revisá la vista previa antes de borrar; Mighty no programa '
       'limpiezas.'),
      ['bleachbit']),
     ('Krita',
      ('Optional digital painting and image editing from Flathub.',
       'Pintura digital y edición de imágenes desde Flathub, como opcional.'),
      ['krita']),
     ('Google Chrome',
      ('Optional proprietary browser. Choose the community-maintained Flathub package in Software. '
       'Brave remains the default browser unless you change it.',
       'Navegador propietario opcional. Elegí en Software el paquete Flathub mantenido por la '
       'comunidad. Brave sigue como predeterminado hasta que vos lo cambies.'),
      ['chrome']),
     ('Zoom',
      ('Optional video meetings. Choose the community-maintained Flathub package. Camera, '
       'microphone and screen sharing depend on permissions and your session; some features may '
       'differ from other platforms.',
       'Videollamadas opcionales. Elegí el paquete Flathub mantenido por la comunidad. Cámara, '
       'micrófono y compartir pantalla dependen de permisos y sesión; algunas funciones pueden '
       'diferir de otras plataformas.'),
      ['zoom']),
     ('Solaar · Logitech',
      ('Optional Debian/GTK tool for supported Logitech keyboards and mice. Battery, pairing and '
       'settings vary by device and receiver; not every model or feature is supported. It is not a '
       'driver or a complete replacement for Logitech Options+. Reconnect the receiver or sign in '
       'again if device permissions need refreshing.',
       'Herramienta Debian/GTK opcional para teclados y ratones Logitech compatibles. Batería, '
       'emparejamiento y ajustes dependen del dispositivo y receptor; no admite todos los modelos '
       'ni funciones. No es un driver ni reemplaza por completo Logitech Options+. Reconectá el '
       'receptor o volvé a iniciar sesión si hace falta renovar permisos.'),
      ['solaar']),
     ('Kooha',
      ('Optional screen recorder for GNOME and Wayland, with microphone and system audio. Choose the screen or region through the sharing dialog. Install the Debian package from the selection below.',
       'Grabadora de pantalla opcional para GNOME y Wayland, con micrófono y audio del sistema. Elegí la pantalla o región mediante el diálogo de compartir. Instalá el paquete Debian desde la selección inferior.'),
      ['kooha']),
     ('Docker Engine + Compose',
      ('Optional container tools from Debian: docker.io, docker-cli and docker-compose. Opens an '
       'interactive installer in Terminal; Internet and administrator authentication required. '
       'Images and volumes use additional disk space.',
       'Herramientas opcionales para contenedores desde Debian: docker.io, docker-cli y '
       'docker-compose. Abre un instalador interactivo en Terminal; requiere Internet y '
       'autenticación de administrador. Las imágenes y volúmenes ocupan espacio adicional.'),
      ['docker']),
     ('Tailscale',
      ('Optional private networking to reach remote workstations. Open the official Linux '
       'installation guide, then sign in with the account authorized for your network. Once '
       'connected, use SSH or Remmina as appropriate; access also depends on the remote machine '
       'and network permissions.',
       'Red privada opcional para acceder a estaciones de trabajo remotas. Abrí la guía oficial de '
       'instalación en Linux e iniciá sesión con la cuenta autorizada para tu red. Una vez '
       'conectado, usá SSH o Remmina según corresponda; el acceso también depende del equipo '
       'remoto y los permisos de la red.'),
      ['tailscale']),
     ('Twingate Connector',
      ('Optional access to a private network. Open the official website and Docker Compose '
       'deployment guide to create a connector with your own account. Credentials are not migrated '
       'or included.',
       'Acceso opcional a una red privada. Abrí la página oficial y la guía de despliegue con '
       'Docker Compose para crear un conector con tu cuenta. Las credenciales no se migran ni se '
       'incluyen.'),
      ['twingate-site', 'twingate-docker']),
     ('JDownloader',
      ('Optional download manager from Flathub. This community package is unverified on Flathub; '
       'that badge concerns publisher identity. Open its listing to review and install it.',
       'Gestor de descargas opcional desde Flathub. Este paquete comunitario no está verificado en '
       'Flathub; esa marca se refiere a la identidad del publicador. Abrí su ficha para revisarlo '
       'e instalarlo.'),
      ['jdownloader']),
     ('gThumb & GIMP',
      ('Optional photo organization and simple adjustments with gThumb, or advanced image editing '
       'with GIMP. Find them in Software and choose Debian packages.',
       'Organización de fotos y ajustes sencillos con gThumb, o edición avanzada con GIMP, como '
       'opcionales. Buscalos en Software y elegí los paquetes Debian.'),
      ['gthumb', 'gimp']),
     ('JASP',
      ('A graphical environment for statistical analysis.',
       'Un entorno gráfico para análisis estadístico.'),
      ['jasp']),
     ('Video Downloader',
      ('Download videos with a simple interface. Respect the source’s terms and permissions.',
       'Descargá videos con una interfaz sencilla. Respetá los términos y permisos de la fuente.'),
      ['video-downloader'])]),
   (('Games, if you want them', 'Juegos, si te interesan'),
    [('RetroArch & PCSX2',
      ('Optional emulators. No games or BIOS are included.',
       'Emuladores opcionales. No se incluyen juegos ni BIOS.'),
      ['retroarch', 'pcsx2']),
     ('Steam',
      ('Proprietary software. Its Flathub package is community maintained; review its source and '
       'terms.',
       'Software propietario. Su paquete de Flathub lo mantiene la comunidad; revisá su origen y '
       'condiciones.'),
      ['steam'])])]),
 ('artcraft',
  ('ArtCraft', 'ArtCraft'),
  ('Open tools for creative work', 'Herramientas abiertas para crear'),
  ('Explore ArtCraft’s creative and productivity apps. Several are in alpha or development; check each app’s current status and supported platforms.',
   'Conocé las apps creativas y de productividad de ArtCraft. Varias están en alpha o en desarrollo; consultá el estado actual y las plataformas de cada una.'),
  [(('Discover the project', 'Descubrí el proyecto'),
    [('Crafting Apps',
      ('Edit images, create vector illustrations, work with video and photography, or explore tools for PDFs, documents, presentations and spreadsheets. Browse the official catalogue to find what fits your work.',
       'Editá imágenes, creá ilustraciones vectoriales, trabajá con vídeo y fotografía, o explorá herramientas para PDF, documentos, presentaciones y planillas. Recorré el catálogo oficial para encontrar lo que te sirva.'),
      ['artcraft-apps']),
     ('ArtCraft · GitHub',
      ('Follow development and explore the authors’ source repositories, documentation and published releases.',
       'Seguí el desarrollo y explorá los repositorios de código, la documentación y las versiones publicadas por sus autores.'),
      ['artcraft-code'])])]),
 ('support',
  ('Support Mighty', 'Apoyá Mighty'),
  ('Help Mighty grow', 'Ayudá a que Mighty siga creciendo'),
  ('Support Mighty with a voluntary contribution.',
   'Apoyá el desarrollo de Mighty con una contribución voluntaria.'),
  [])]

LIVE_HARDWARE_PAGE = (
    "test-computer",
    ("Test this computer", "Probar este equipo"),
    ("Test this computer", "Probar este equipo"),
    ("Check your devices in the live session before installing Mighty.",
     "Comprobá tus dispositivos en la sesión live antes de instalar Mighty."),
    [(("Hardware checks", "Pruebas de hardware"), [
        (("Wi-Fi", "Wi-Fi"),
         ("Check whether your network appears. Connect to it if you want to test the connection.",
          "Fijate si aparece tu red. Conectate si querés comprobar la conexión."),
         ["wifi"]),
        (("Speakers or headphones", "Parlantes o auriculares"),
         ("Under Output, select the device you want to hear and choose Test.",
          "En Salida, elegí el dispositivo que querés escuchar y pulsá Probar."),
         ["sound"]),
        (("Microphone", "Micrófono"),
         ("Under Input, select your microphone. Speak and check that the level indicator moves.",
          "En Entrada, elegí tu micrófono. Hablá y fijate si se mueve el indicador de nivel."),
         ["sound"]),
        (("Display", "Pantalla"),
         ("Check whether your monitor, resolution and refresh rate appear. Connect an external display if you plan to use one.",
          "Comprobá que aparezcan el monitor, la resolución y la frecuencia de actualización. Conectá una pantalla externa si pensás usarla."),
         ["display"]),
    ])],
)


def available_pages(live=False):
    return [PAGES[0], LIVE_HARDWARE_PAGE, *PAGES[1:]] if live else PAGES


def text(value, language="en"):
    return value[1 if language == "es" else 0]


def validate_content(action_ids):
    pages = available_pages(live=True)
    names = [page[0] for page in pages]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate page ID")
    for page in pages:
        for _, cards in page[4]:
            for name, description, actions in cards:
                if not all(description) or (not actions and name not in {"SSH · SCP · SFTP", "Miniforge · Conda"}):
                    raise ValueError("Empty card")
                if not set(actions) <= action_ids:
                    raise ValueError("Unknown action in welcome content")
