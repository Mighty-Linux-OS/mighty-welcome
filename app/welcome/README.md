> Segunda tanda 28/10, solo en fuente: frase corta aprobada; Tabliss ya incluido
> desactivado en nuevos perfiles Brave, Loupe/Calculadora/Relojes/Baobab, gThumb
> y GIMP opcionales y mighty-info. GUI revisada EN/ES, 32 casos de alineación.
> Ver docs/AJUSTES-APROBADOS-2026-10-28.md. ISO sin reconstruir.

> 28/10: acciones alineadas en una columna común para todas las páginas;
> Tabliss opcional junto a Brave. GUI EN/ES en 1000/820 px: 32 casos PASS.
> Fuente para próxima ISO; no se cambió aún el pitch pendiente de elección.
> Ver docs/DETALLES-2026-10-28.md.

> 28/10, solo en fuente: interruptor «Mostrar atajos · Blueprint» en Sistema y
> primeros pasos. Alterna fondo limpio/guía en español, solo cuando Blueprint
> está seleccionado; conserva otros fondos. Preview no escribe preferencias.
> Sin extensión ni nueva dependencia. Ver docs/FONDO-ATAJOS-2026-10-28.md.

> 28/10, solo en fuente: Tailscale agregado al catálogo opcional con enlace a
> su guía oficial Linux, sin instalar ni configurar redes/cuentas. Ver
> docs/TAILSCALE-2026-10-28.md. ISO sin reconstruir.

> Actualización 25/10, solo en fuente: opcionales Docker + Compose desde Debian
> con helper interactivo, JDownloader mediante ficha Flathub (no verificado),
> y enlaces oficiales Twingate Connector. 24 tests de bienvenida PASS;
> sin instalar apps ni reconstruir ISO. Ver docs/OPCIONALES-2026-10-25.md.
> La nota del 20/10 inferior es histórica.

> **Estado 20/10:** incluida en la ISO 0.4; autostart y manual offline observados en KVM.
> Los portables fechados conservan su contenido original. El manual revisión 1
> del 20/10 se entrega aparte, sin reconstruir ISO. Estado central: `docs/CONTINUIDAD.md`.

# Mighty Welcome

Bienvenida funcional nativa de GNOME: Python GI, GTK4 y libadwaita. Reutiliza
los widgets de navegación, preferencias y notificaciones de GNOME, con la
identidad gráfica existente de Mighty. Sin navegador embebido, toolkit nuevo,
servicio propio ni permisos administrativos en la bienvenida.

## Qué incluye

- Inicio con emblema Colectivo y recorrido opcional.
- Uso cotidiano: Brave/Floorp, LibreOffice, archivos/PDF, Obsidian y VLC.
  Guía offline de Nautilus y acceso a Archive Manager; colores, Sushi y
  plantillas incluidos en la 0.4. Alcance y límites en `docs/NAUTILUS.md`.
- Tipografías: cinco muestras Nerd Font reales de Ubuntu, JetBrainsMono,
  Terminess, MesloLGS y ZedMono, con texto e iconos. Solo JetBrains usa la
  variante Nerd Font Mono; las otras cuatro usan Nerd Font normal. Se cargan mediante
  Fontconfig solo dentro del proceso de la bienvenida cuando se ejecuta desde
  fuente o paquete portable: no instala fuentes ni cambia la terminal del equipo.
  Microsoft Core Fonts opcionales, enlace a licencia y botón
  que abre GNOME Terminal con `install_fonts.py`. Confirma escribiendo
  INSTALL/INSTALAR antes de ejecutar sudo + APT con argumentos fijos y sin `-y`.
  Requiere Internet, contrib y autenticación administrativa. No incluye Calibri,
  Cambria ni Segoe UI. Verifica las familias después: un paquete configurado
  no basta para dar por descargadas las fuentes. La vista previa nunca lo ejecuta.
- Acceso remoto y transferencia: Remmina, FileZilla y AnyDesk como opcional,
  con sus límites de origen/sesión indicados.
- Backups: Pika para archivos, Timeshift para el sistema y su diferencia.
- Investigación/desarrollo: Zotero/Connector, R/RStudio, Miniforge/Conda,
  VSCodium, Zed, Geany, Meld y explicación de los asistentes de IA.
- Sistema: Settings, Software, Ulauncher, chequeo NVIDIA de solo lectura y
  ajustes Wi-Fi y Ayuda Wi-Fi nativa (repositorio mighty-wifi-help).
- Añadidos PDF Arranger, LocalSend, Mission Center e Impression al recorrido.
- Catálogo opcional breve: JASP, Video Downloader, RetroArch, PCSX2 y Steam.
  Los botones abren **búsquedas en Software**, no instalan automáticamente ni
  garantizan disponibilidad en todas las configuraciones de la tienda.

Texto offline en inglés US por defecto (según idioma del sistema), con español.
No incluye selector Classic/Mighty/Standard ni modifica preferencias de GNOME.
El catálogo anterior `app/catalog/apps.json` es un antecedente de otro diseño
y no se usa para instalar: esta versión presenta y abre software, no aplica
aquella lista histórica de canales/selecciones.

## Ejecutar desde la fuente

En Mighty o un entorno con las dependencias indicadas:

```sh
# Ejecutar desde la raíz de este repositorio
/usr/bin/python3 app/welcome/welcome.py
```

**Vista previa segura**, sin abrir aplicaciones ni guardar preferencias:

```sh
# Ejecutar desde la raíz de este repositorio
/usr/bin/python3 app/welcome/welcome.py --preview
```

Opciones: `--language en`, `--language es`, `--page backups` (u otra sección).
No se instalan dependencias automáticamente para ejecutar la fuente.

También se generó `artifacts/welcome-preview/mighty-welcome.tar.gz`, un paquete
portable de archivos, no un instalador `.deb`. Tras extraerlo, `start.sh
--preview` abre la vista previa; `start.sh` abre el modo normal en un equipo
con las dependencias presentes. No instala nada ni configura autostart por sí solo.

Paquete actualizado de las cinco muestras:
`artifacts/extensions-refinement-2026-10-16/mighty-welcome.tar.gz`, con la ayuda
de aplicación predeterminada y los canales corregidos. Extraer y ejecutar
`sh ./start.sh --preview --language es --page fonts` para ver las fuentes.
Se genera con `scripts/package-welcome-preview.py --output <archivo.tar.gz>`.
Incluye las licencias de las muestras y permite verlas aunque la VM todavía
no tenga esas Nerd Fonts instaladas. La ISO 0.4 las incluye en
su directorio de fuentes; UbuntuMono 12 sigue siendo el default de Terminal.

Las cinco variantes finales se comprobaron con Pango y GUI en Debian; captura
en `artifacts/extensions-refinement-2026-10-16/fonts-five-es.png`. VLC reconoce
su export Flatpak; FileZilla sigue nativa. La política Flatpak de apps comunes
no se aplica a RStudio, editores/IDE, escritorio remoto o herramientas técnicas.

## Accesos y preferencias

Los accesos prefieren entradas de escritorio registradas, incluidas las
exportadas por Flatpak; si corresponde, usan un comando fijo de respaldo.
Los botones de herramientas no disponibles se deshabilitan y lo explican en
su tooltip. Los errores de lanzamiento se notifican. Se abre una app solo
al pulsar su botón; no se ejecutan instalaciones, configuraciones de red ni
CLI de IA de forma oculta. Los asistentes de IA se explican y se ofrece abrir
Terminal, sin ejecutar su instalación al abrir la bienvenida.

El chequeo NVIDIA abre la herramienta existente **sin modo demo**. Detectar
es de solo lectura; instalar, si hay recomendación compatible y helper,
requiere otra confirmación y autenticación. Abrirla no instala drivers.

Inicio automático elegido para esta primera implementación:

- Primera sesión del sistema instalado; no apertura automática en Live.
- Casilla **Show this welcome at sign-in**, desmarcada por defecto. Al cerrar,
  se guarda la preferencia: si queda desmarcada, no vuelve a abrirse al iniciar.
- Siempre reabrible desde **Mighty Welcome** en el menú; volver a marcar la
  casilla permite abrirla en inicios posteriores.
- Estado exclusivamente por usuario en `$XDG_CONFIG_HOME/mighty/welcome.json`
  (normalmente `~/.config/mighty/welcome.json`). No modifica dconf ni los archivos
  de autostart personales. Un estado inexistente/corrupto se trata como primer uso.

La navegación es libre o secuencial mediante Back/Next/Done. La ayuda no exige
completar el recorrido antes de usar el equipo.

## Integración incluida en la ISO 0.4

`scripts/stage-welcome.py --target <directorio-de-construcción>` prepara:

- `/usr/local/bin/mighty-welcome`.
- Código y Colectivo en `/usr/local/share/mighty/welcome/`.
- Herramienta NVIDIA y backend privilegiado en `/usr/local/share/mighty/nvidia/`.
- Entrada de menú y autostart GNOME con comprobación de Live/primer uso.

Rechaza `/` como destino y enlaces simbólicos en las rutas de preparación.
Se añadió su llamada a `builder/build-inside.sh` y se declararon explícitamente
`python3-gi`, `gir1.2-gtk-4.0`, `gir1.2-adw-1` (ya presentes en el manifiesto
0.3) y `nvidia-detect` para que el acceso de diagnóstico tenga su herramienta.
No instala `nvidia-driver` por defecto.

La 0.4 incluye bienvenida, NVIDIA y Wi-Fi. En KVM se observaron autostart,
manual offline y detector sin GPU; no se instaló un controlador físico.
No se modificó el anfitrión o VirtualBox. Abrir Software no demuestra que
muestre todos los paquetes ni acredita instalaciones opcionales por Internet.

## Validación

```sh
# Ejecutar desde la raíz de este repositorio
python3 -m unittest discover -s tests -p 'test_*.py' -v
# La validación de la ISO se ejecuta en el proyecto principal.
```

Las pruebas cubren preferencias por usuario, primer uso/Live, salida sin GUI
cuando se deshabilita autostart, contenido/acciones, desktop entries ausentes,
fallback de comandos, búsqueda sin instalación y preparación idempotente sin
escapes por enlaces. `--preview --smoke-test` recorre páginas y accesos sin
ejecutarlos ni guardar preferencias; solo para validación.

Resultados del 15 de octubre de 2026:

- 15 tests de bienvenida PASS; 10 NVIDIA y 7 de la iteración 0.3 PASS.
- Prueba gráfica sobre la copia preparada para instalación: siete páginas y
  33 accesos en inglés y español PASS, sin guardar preferencias en preview.
- Lanzamiento real de tres destinos de prueba (desktop entry, Settings y
  búsqueda Software) PASS; los destinos solo registraron argumentos en un
  directorio temporal, sin abrir apps personales. Cierre y omisión de autostart
  posterior con preferencia desmarcada: PASS.
- Preparación repetible, validación de `.desktop`, sintaxis del launcher y de
  configuración: PASS. Enlaces de documentación y `git diff --check`: PASS.

Evidencia en `artifacts/welcome-preview/`: `gui-checks.json`,
`launchers-checks.json`, logs y capturas nativas de las siete páginas.
Prueba gráfica con GTK 4.14/libadwaita 1.5 en pantalla virtual aislada;
bindings extraídos en `/tmp`, sin instalar paquetes en el sistema. La ISO 0.3
registra GTK 4.18/libadwaita 1.7. Esos resultados del 15/10 son históricos:
el primer inicio y manual se comprobaron después en la 0.4; no todos los
lanzadores y flujos de aplicaciones están probados exhaustivamente.
Las tres pruebas antiguas de permisos se ejecutaron después durante el
afinado dentro del constructor Debian: PASS. Registro en
`artifacts/refinement-2026-10-15/image-permissions.log`.

Referencias estudiadas: mintwelcome como antecedente de recorrido, sin traer
sus dependencias específicas de Mint; GTK StackSidebar, libadwaita ActionRow/
PreferencesGroup/Clamp y los lanzadores de escritorio GIO. Código propio
GPL-3.0-or-later; assets y créditos del proyecto conservados.

- https://github.com/linuxmint/mintwelcome
- https://github.com/linuxmint/mintwelcome/blob/master/debian/control
- https://docs.gtk.org/gtk4/class.StackSidebar.html
- https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1-latest/class.ActionRow.html
- https://docs.gtk.org/gio-unix/class.DesktopAppInfo.html

## Confirmación en una VM de prueba (16 de octubre)

Se confirmó con captura que el paquete portable abre correctamente usando:

```sh
cd $HOME/Downloads/mighty-welcome
sh ./start.sh
```

El lanzador ya usa `/usr/bin/python3`; ejecutar `python3` a mano puede elegir
Conda sin GI. El portable tiene `welcome/welcome.py`, no `app/welcome/welcome.py`.
Esta confirmación acredita apertura de la app, no todos los botones ni el
inicio automático de la futura integración en la ISO.


## Actualización 29/10/2026 — fuente para próxima ISO

Catálogo opcional con búsqueda, selección múltiple, estado instalado (metadatos
locales, en hilo) y revisión/instalación interactiva desde Terminal. Catálogo
permitido en `catalog.py`; no acepta nombres arbitrarios. Debian mediante APT,
Flathub para el usuario con URL de remoto comprobada. No autoacepta los planes
de los gestores ni modifica grupos/servicios de Docker. Enlaces externos
Tailscale/Twingate conservan configuración manual. Reabrir la bienvenida después
de instalar para actualizar estados. BleachBit, KeePassXC completo y Krita son
opcionales; Kooha ya estaba. KeePassXC no configura automáticamente el puente
con Brave Flatpak. PDF Mix Tool de Flathub reemplaza PDF Arranger.

Guía nativa de atajos buscable, sin conexión, con defaults de Mighty. Capturas:
Print = selector GNOME, Shift+Print = pantalla,
Alt+Print = ventana, Ctrl+Print = selector nativo. El usuario puede personalizar
esos atajos. Flats y GNOME/Wayland pueden pedir permisos de captura.

Aportes exclusivamente a Mighty: `community.json` contiene solo destinos
**públicos**, nunca claves privadas, tokens ni credenciales. Campos vacíos:
Bitcoin y PayPal desactivados. El botón BTC copia la dirección; PayPal abre el
enlace público HTTPS. Esos destinos siguen pendientes. Sin web propia.
Proyectos prometedores queda **pendiente y fuera de la interfaz**; Artcraft
(https://getartcraft.com/apps) es la única sugerencia, sin selección activa.
No añadir Drawing ni revisión/limpieza automática de espacio. Calc descartado.

04/11: capturas nativas GNOME (Print selector, Shift+Print pantalla, Alt+Print ventana).
Flameshot retirado por decisión expresa; Shutter opcional Debian con límites Wayland.
R/RStudio en Coding y editores separados; Impression opcional, Mission Center solo.

Vibe pasa a More apps con enlace a descarga oficial del .deb. Amanuensis queda
incluido para dictado. Kooha es la grabadora de pantalla opcional Debian/Wayland.
