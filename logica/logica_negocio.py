import csv
import re
from pathlib import Path
from modelos.usuario import Usuario


class LogicaNegocio:

    PATRON_CORREO = re.compile(
        r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    )

    def __init__(self, ruta_csv: str = "usuarios.csv") -> None:
        self.ruta_csv = Path(ruta_csv)
        self._inicializar_archivo_pruebas()

    def _inicializar_archivo_pruebas(self) -> None:
        if not self.ruta_csv.exists():
            with self.ruta_csv.open(
                "w", newline="", encoding="utf-8"
            ) as archivo:

                escritor = csv.writer(archivo)

                escritor.writerow(["correo", "contrasenia"])
                escritor.writerow(["admin@andesexpress.com", "Admin123*"])
                escritor.writerow(["usuario@andesexpress.com", "Usuario123*"])

    def validar_formato_correo(self, correo: str) -> bool:
        return bool(self.PATRON_CORREO.fullmatch(correo))

    def validar_seguridad_contrasenia(self, contrasenia: str) -> bool:
        return (
            len(contrasenia) >= 8
            and any(c.isupper() for c in contrasenia)
            and any(c.islower() for c in contrasenia)
            and any(c.isdigit() for c in contrasenia)
            and any(c in "!@#$%&*?_-." for c in contrasenia)
        )

    def verificar_credenciales(self, usuario_ingresado: Usuario) -> bool:
        with self.ruta_csv.open(
            "r", newline="", encoding="utf-8"
        ) as archivo:

            lector = csv.DictReader(archivo)

            for fila in lector:
                if (
                    fila["correo"] == usuario_ingresado.correo
                    and fila["contrasenia"] == usuario_ingresado.contrasenia
                ):
                    return True

        return False