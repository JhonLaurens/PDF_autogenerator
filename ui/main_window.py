# ui/main_window.py
# Define la interfaz gráfica principal de la aplicación.

import os
import subprocess
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from logic.generator import PDFGenerator


class MainWindow:
    """Clase que construye y maneja la ventana principal de la aplicación."""

    def __init__(self, root):
        """Inicializa la ventana y sus componentes."""
        self.root = root
        self.root.title("PDF AutoGenerator - Coltefinanciera")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        self.generator = PDFGenerator()
        self.data_loaded = False

        # --- Estilos ---
        self.style = ttk.Style()
        self.style.configure("TButton", padding=6, relief="flat", font=("Segoe UI", 10))
        self.style.configure("TLabel", font=("Segoe UI", 10))
        self.style.configure("Header.TLabel", font=("Segoe UI", 12, "bold"))

        # --- Layout ---
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- Widgets ---
        # 1. Carga de datos
        ttk.Label(
            main_frame, text="Paso 1: Cargar Archivo de Datos", style="Header.TLabel"
        ).pack(fill=tk.X, pady=(0, 5))
        self.btn_load = ttk.Button(
            main_frame,
            text="Seleccionar Archivo (.csv, .xlsx)",
            command=self.load_data_file,
        )
        self.btn_load.pack(fill=tk.X, pady=(0, 15))

        # 2. Selección de plantilla
        ttk.Label(
            main_frame, text="Paso 2: Seleccionar Plantilla", style="Header.TLabel"
        ).pack(fill=tk.X, pady=(0, 5))
        self.template_var = tk.StringVar()
        self.combo_templates = ttk.Combobox(
            main_frame, textvariable=self.template_var, state="disabled"
        )
        self.combo_templates.pack(fill=tk.X, pady=(0, 15))

        # 3. Generación de PDFs
        ttk.Label(
            main_frame, text="Paso 3: Generar Documentos", style="Header.TLabel"
        ).pack(fill=tk.X, pady=(0, 5))
        self.btn_generate = ttk.Button(
            main_frame,
            text="Generar PDFs",
            command=self.generate_pdfs,
            state="disabled",
        )
        self.btn_generate.pack(fill=tk.X, pady=(0, 20))

        # 4. Abrir carpeta y estado
        self.btn_open_output = ttk.Button(
            main_frame, text="Abrir Carpeta de Salida", command=self.open_output_folder
        )
        self.btn_open_output.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))

        self.status_label = ttk.Label(
            main_frame, text="Listo para empezar.", anchor="center"
        )
        self.status_label.pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=(5, 0))

        self.update_template_list()

    def load_data_file(self):
        """Abre un diálogo para que el usuario seleccione un archivo de datos."""
        file_path = filedialog.askopenfilename(
            title="Seleccionar archivo de datos",
            filetypes=[
                ("Archivos de Excel", "*.xlsx"),
                ("Archivos CSV", "*.csv"),
                ("Todos los archivos", "*.*"),
            ],
        )
        if not file_path:
            return

        try:
            num_rows = self.generator.load_data(file_path)
            self.status_label.config(text=f"{num_rows} registros cargados con éxito.")
            self.data_loaded = True
            self.check_generation_readiness()
        except ValueError as e:
            messagebox.showerror("Error al Cargar", str(e))
            self.data_loaded = False

    def update_template_list(self):
        """Actualiza el combobox con las plantillas encontradas."""
        templates = self.generator.get_templates()
        if templates:
            self.combo_templates["values"] = templates
            # Selecciona la nueva plantilla por defecto si existe
            if "plantilla_iris_limpia.html" in templates:
                self.template_var.set("plantilla_iris_limpia.html")
            else:
                self.template_var.set(templates[0])
            self.combo_templates.config(state="readonly")
        else:
            self.template_var.set("")
            self.combo_templates["values"] = []
            self.combo_templates.config(state="disabled")
            self.status_label.config(
                text="Error: No se encontraron plantillas en la carpeta 'templates'."
            )
        self.check_generation_readiness()

    def check_generation_readiness(self):
        """Habilita el botón de generar si los datos y la plantilla están listos."""
        if self.data_loaded and self.template_var.get():
            self.btn_generate.config(state="normal")
        else:
            self.btn_generate.config(state="disabled")

    def generate_pdfs(self):
        """Inicia el proceso de generación de PDFs."""
        template_name = self.template_var.get()
        if not template_name:
            messagebox.showwarning(
                "Advertencia", "Por favor, seleccione una plantilla."
            )
            return

        self.status_label.config(text="Generando... por favor espere.")
        self.root.update_idletasks()  # Forzar actualización de la UI

        try:
            count = self.generator.generate_pdfs(template_name)
            messagebox.showinfo(
                "Proceso Completado",
                f"Se generaron {count} archivos PDF en la carpeta 'output'.",
            )
        except (ValueError, RuntimeError) as e:
            messagebox.showerror("Error de Generación", str(e))
        finally:
            self.status_label.config(text="Proceso finalizado.")

    def open_output_folder(self):
        """Abre la carpeta 'output' en el explorador de archivos del sistema."""
        output_path = os.path.abspath(self.generator.output_dir)
        try:
            os.makedirs(output_path, exist_ok=True)
            if sys.platform == "win32":
                os.startfile(output_path)
            elif sys.platform == "darwin":  # macOS
                subprocess.run(["open", output_path])
            else:  # Linux
                subprocess.run(["xdg-open", output_path])
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir la carpeta de salida: {e}")
