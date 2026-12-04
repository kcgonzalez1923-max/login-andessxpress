# Login AndesExpress

Aplicación de escritorio en Python (tkinter) que valida un inicio de sesión contra un archivo CSV.

## Cómo ejecutarla

1. Instalar Python 3.10 o superior.
2. Abrir la carpeta raíz y ejecutar:  ´python3 main.py´

## Cuentas de prueba

Están en usuarios.csv (datos inventados para el taller).

## Pruebas automáticas

´python3 -m unittest discover -s pruebas -t . -v´

## Estructura

- modelos/: clase Usuario
- logica/: clase LogicaNegocio
- interfaz/: clase VentanaLogin
- pruebas/: pruebas automáticas

## Pruebas del sistema

El sistema AndesExpress cuenta con 6 pruebas unitarias ejecutadas satisfactoriamente.
