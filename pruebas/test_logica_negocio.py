import unittest
from tempfile import TemporaryDirectory
from pathlib import Path

from modelos.usuario import Usuario
from logica.logica_negocio import LogicaNegocio


class TestLogicaNegocio(unittest.TestCase):

    def setUp(self):
        carpeta = TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)

        ruta = Path(carpeta.name) / "usuarios.csv"
        self.logica = LogicaNegocio(str(ruta))

    def test_correo_valido(self):
        self.assertTrue(
            self.logica.validar_formato_correo(
                "admin@andesexpress.com"
            )
        )

    def test_correo_invalido(self):
        self.assertFalse(
            self.logica.validar_formato_correo("admin123")
        )

    def test_contrasenia_segura(self):
        self.assertTrue(
            self.logica.validar_seguridad_contrasenia("Admin123*")
        )

    def test_contrasenia_insegura(self):
        self.assertFalse(
            self.logica.validar_seguridad_contrasenia("123")
        )

    def test_credenciales_correctas(self):
        usuario = Usuario(
            "admin@andesexpress.com", "Admin123*"
        )
        self.assertTrue(
            self.logica.verificar_credenciales(usuario)
        )

    def test_credenciales_incorrectas(self):
        usuario = Usuario(
            "admin@andesexpress.com", "Error123*"
        )
        self.assertFalse(
            self.logica.verificar_credenciales(usuario)
        )


if __name__ == "__main__":
    unittest.main()