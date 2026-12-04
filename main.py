import tkinter as tk
from interfaz.interfaz import VentanaLogin

def main() -> None:
    raiz = tk.Tk()
    VentanaLogin(raiz)
    raiz.mainloop() 


if __name__ == "__main__":
    main()