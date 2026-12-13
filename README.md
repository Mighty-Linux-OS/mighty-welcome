# Mighty Welcome

[**Mighty Linux OS**](https://github.com/Mighty-Linux-OS) · Linux 4 everyone

Pantalla de bienvenida de Mighty para conocer las aplicaciones, consultar atajos y acceder a las herramientas de configuración.

## Primeros pasos

Abrí la vista previa en una sesión gráfica con GTK sin guardar preferencias ni iniciar instalaciones.

```sh
/usr/bin/python3 app/welcome/welcome.py --preview --language es
```

Algunas acciones dependen de las aplicaciones de la distribución. La sección de aportes incluye los destinos públicos de Mighty para USDC en Base y USDT en Solana. Comprobá la moneda y la red antes de usar cada QR. Evitá incluir direcciones de pago o códigos QR personales en las contribuciones.

[Guía de desarrollo](app/welcome/README.md) · [Catálogo](app/welcome/catalog.py)

## Pruebas

Desde la raíz del proyecto, ejecutá `python3 -m unittest discover -s tests -v`.

## Licencia y responsabilidad

El [código propio](LICENSE) se distribuye bajo la [GPL versión 3 o posterior](COPYING). Cada aplicación opcional se instala por separado bajo sus propias condiciones.

Mighty es una distribución personal. La instalación y el uso quedan bajo la exclusiva responsabilidad de quien utiliza el software. Se ofrece sin garantías. En la medida permitida por la legislación aplicable, los autores y colaboradores no responden por daños derivados de su uso. Consultá los apartados 15 a 17 de la licencia.
