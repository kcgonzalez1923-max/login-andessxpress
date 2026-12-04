import tkinter as tk
from tkinter import ttk, messagebox

from modelos.usuario import Usuario
from logica.logica_negocio import LogicaNegocio


class VentanaLogin:

    def __init__(self, raiz: tk.Tk) -> None:
        self.raiz = raiz
        self.logica = LogicaNegocio()

        self.var_correo = tk.StringVar()
        self.var_contra = tk.StringVar()

        self._construir_interfaz()

    def _construir_interfaz(self) -> None:
        self.raiz.title("Login AndesExpress")
        self.raiz.geometry("400x300")
        self.raiz.resizable(False, False)

        marco = ttk.Frame(self.raiz, padding=25)
        marco.pack(fill="both", expand=True)

        ttk.Label(
            marco,
            text="AndesExpress",
            font=("Arial", 20, "bold")
        ).pack(pady=10)

        ttk.Label(
            marco,
            text="Correo electrónico:"
        ).pack(anchor="w")

        self.txt_correo = ttk.Entry(
            marco,
            textvariable=self.var_correo,
            width=35
        )
        self.txt_correo.pack(fill="x", pady=5)

        ttk.Label(
            marco,
            text="Contraseña:"
        ).pack(anchor="w")

        self.txt_contra = ttk.Entry(
            marco,
            textvariable=self.var_contra,
            show="*",
            width=35
        )
        self.txt_contra.pack(fill="x", pady=5)

        ttk.Button(
            marco,
            text="Iniciar sesión",
            command=self.intentar_ingreso
        ).pack(pady=15)

        self.txt_correo.focus_set()

    def intentar_ingreso(self) -> None:
        correo = self.var_correo.get().strip()
        contrasenia = self.var_contra.get()

        if not correo or not contrasenia:
            messagebox.showwarning(
                "Campos vacíos",
                "Complete todos los campos."
            )
            return

        if not self.logica.validar_formato_correo(correo):
            messagebox.showerror(
                "Correo inválido",
                "Ingrese un correo electrónico válido."
            )
            return

        if not self.logica.validar_seguridad_contrasenia(contrasenia):
            messagebox.showerror(
                "Contraseña inválida",
                "La contraseña no cumple los requisitos de seguridad."
            )
            return

        usuario = Usuario(correo, contrasenia)

        if self.logica.verificar_credenciales(usuario):
            messagebox.showinfo(
                "Acceso concedido",
                "Bienvenido a AndesExpress."
            )
        else:
            messagebox.showerror(
                "Acceso denegado",
                "Correo o contraseña incorrectos."
            )