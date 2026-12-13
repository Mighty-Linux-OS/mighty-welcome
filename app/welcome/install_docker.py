#!/usr/bin/python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Optional Debian Docker installation, explicitly confirmed in Terminal."""
import argparse
import subprocess


def install(language):
    tr = lambda en, es: es if language == "es" else en
    print(tr("Docker Engine + Compose — optional Debian installation",
             "Docker Engine + Compose — instalación opcional desde Debian"))
    print("docker.io · docker-cli · docker-compose")
    print(tr("Requires Internet and administrator authentication. APT shows download/disk sizes and asks before installing.",
             "Requiere Internet y autenticación de administrador. APT muestra tamaños de descarga/disco y pide confirmar antes de instalar."))
    print(tr("Debian may start Docker and enable it at boot. Images and volumes need additional disk space.",
             "Debian puede iniciar Docker y habilitarlo al arrancar. Las imágenes y volúmenes requieren espacio adicional."))
    print(tr("No external repository, user group changes, images or containers are added by this helper. Use sudo for Docker administration.",
             "Este asistente no agrega repositorios externos, cambios de grupos, imágenes ni contenedores. Usá sudo para administrar Docker."))
    answer = input(tr("Type INSTALL to continue. Enter cancels: ",
                      "Escribí INSTALAR para continuar. Enter cancela: "))
    if answer.strip() != ("INSTALAR" if language == "es" else "INSTALL"):
        print(tr("Cancelled. No changes made.", "Cancelado. Sin cambios."))
        return 0
    for command in (("/usr/bin/sudo", "/usr/bin/apt-get", "update"),
                    ("/usr/bin/sudo", "/usr/bin/apt-get", "install", "docker.io", "docker-cli", "docker-compose")):
        if subprocess.run(command, check=False).returncode:
            print(tr("Installation did not finish. Review APT output above.",
                     "La instalación no terminó. Revisá la salida de APT de arriba."))
            return 1
    print(tr("APT finished. To check the tools: docker --version; docker compose version.",
             "APT terminó. Para comprobar las herramientas: docker --version; docker compose version."))
    print(tr("This does not test a running container or configure Twingate.",
             "Esto no prueba un contenedor en ejecución ni configura Twingate."))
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
