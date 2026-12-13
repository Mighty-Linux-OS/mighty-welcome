#!/usr/bin/python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Explicit, interactive handoff to Debian's Core Fonts installer in Terminal."""
import argparse
import subprocess

LICENSE_URL = "https://corefonts.sourceforge.net/eula.htm"
FAMILIES = {"andale mono", "arial", "arial black", "comic sans ms", "courier new",
            "georgia", "impact", "times new roman", "trebuchet ms", "verdana", "webdings"}


def install(language):
    tr = lambda en, es: es if language == "es" else en
    print(tr("Microsoft Core Fonts — optional installation", "Microsoft Core Fonts — instalación opcional"))
    print(tr("Debian package: ttf-mscorefonts-installer (contrib). Fonts downloaded from its upstream mirrors.",
             "Paquete Debian: ttf-mscorefonts-installer (contrib). Descarga las fuentes desde sus espejos de origen."))
    print(tr("Includes Arial, Times New Roman, Verdana, Georgia and other Core Fonts.",
             "Incluye Arial, Times New Roman, Verdana, Georgia y otras Core Fonts."))
    print(tr("Does not include Calibri, Cambria or Segoe UI. Internet and administrator authentication required.",
             "No incluye Calibri, Cambria ni Segoe UI. Requiere Internet y autenticación de administrador."))
    print(tr("Proprietary font license — read before accepting:", "Licencia propietaria de las fuentes — leela antes de aceptar:"))
    print(LICENSE_URL)
    print(tr("Mighty's included fonts will remain available. Nothing has been installed yet.",
             "Las fuentes incluidas en Mighty seguirán disponibles. Todavía no se instaló nada."))
    answer = input(tr("If you agree to that license and want to install, type INSTALL. Enter cancels: ",
                      "Si aceptás esa licencia y querés instalar, escribí INSTALAR. Enter cancela: "))
    if answer.strip() != ("INSTALAR" if language == "es" else "INSTALL"):
        print(tr("Cancelled. No changes made.", "Cancelado. Sin cambios."))
        return 0
    # No automatic yes, license preseeding, custom repository or privileged script.
    # Only these fixed system executables run with elevated privileges.
    for command in (("/usr/bin/sudo", "/usr/bin/apt-get", "update"),
                    ("/usr/bin/sudo", "/usr/bin/apt-get", "install", "ttf-mscorefonts-installer")):
        if subprocess.run(command, check=False).returncode:
            print(tr("Installation did not finish. Review the output above. You can try again from Welcome.",
                     "La instalación no terminó. Revisá la salida de arriba. Podés reintentar desde la bienvenida."))
            return 1
    # The Debian package can remain configured even when font downloads failed.
    result = subprocess.run(("/usr/bin/fc-list", "--format", "%{family}\n"),
                            capture_output=True, text=True, check=False)
    present = {family.strip().casefold() for line in result.stdout.splitlines()
               for family in line.split(",")}
    if result.returncode or not FAMILIES.issubset(present):
        print(tr("Some fonts are missing. Check the download errors above and your Internet connection.",
                 "Faltan algunas fuentes. Revisá los errores de descarga de arriba y la conexión a Internet."))
        print(tr("To retry the Debian downloader: sudo dpkg-reconfigure ttf-mscorefonts-installer",
                 "Para reintentar el descargador Debian: sudo dpkg-reconfigure ttf-mscorefonts-installer"))
        return 1
    print(tr("Core Fonts are available. Reopen your document app if needed.",
             "Las Core Fonts están disponibles. Si hace falta, volvé a abrir la app de documentos."))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--language", choices=("en", "es"), default="en")
    args = parser.parse_args()
    status = 1
    try:
        status = install(args.language)
    except (EOFError, KeyboardInterrupt):
        print("\nCancelled / Cancelado.")
    except OSError as error:
        print(str(error))
    try:
        input("\nPress Enter to close / Enter para cerrar… ")
    except (EOFError, KeyboardInterrupt):
        pass
    return status


if __name__ == "__main__":
    raise SystemExit(main())
