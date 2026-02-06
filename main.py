# main.py
# Punto de entrada de la aplicación PDF AutoGenerator.

import tkinter as tk

from ui.main_window import MainWindow

if __name__ == "__main__":
    # Crea la ventana raíz de Tkinter
    root = tk.Tk()

    # Instancia la ventana principal de la aplicación
    app = MainWindow(root)

    # Inicia el bucle principal de la interfaz gráfica
    root.mainloop()
