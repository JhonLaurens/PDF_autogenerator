# logic/generator.py
# Contiene la lógica de negocio para la generación de PDFs.

import os

import pandas as pd
from jinja2 import Environment, FileSystemLoader
from xhtml2pdf import pisa


class PDFGenerator:
    """Encapsula la lógica para generar PDFs a partir de datos y plantillas."""

    def __init__(self, templates_dir="templates", output_dir="output"):
        """Inicializa el generador con las rutas necesarias."""
        self.templates_dir = templates_dir
        self.output_dir = output_dir
        self.df = None

        # Configura Jinja2 para cargar plantillas desde el directorio de plantillas
        self.jinja_env = Environment(loader=FileSystemLoader(self.templates_dir))

    def load_data(self, file_path):
        """Carga datos desde un archivo CSV o Excel y devuelve el número de filas."""
        try:
            if file_path.endswith(".csv"):
                self.df = pd.read_csv(file_path)
            elif file_path.endswith((".xls", ".xlsx")):
                self.df = pd.read_excel(file_path)
            else:
                raise ValueError("Formato de archivo no soportado. Use CSV o Excel.")

            return len(self.df)
        except Exception as e:
            # Propaga la excepción para que la UI la maneje
            raise ValueError(f"Error al cargar el archivo: {e}")

    def get_templates(self):
        """Devuelve una lista de plantillas HTML disponibles."""
        try:
            return [
                f
                for f in os.listdir(self.templates_dir)
                if f.endswith((".html", ".htm"))
            ]
        except FileNotFoundError:
            return []

    def fetch_resources(self, uri, rel):
        """
        Resuelve la ruta de los recursos (imágenes, CSS) para xhtml2pdf.
        Maneja tanto URLs web como rutas de archivos locales.
        """
        # Si la URI es una URL web, la devuelve directamente para que la librería la descargue.
        if uri.startswith("http://") or uri.startswith("https://"):
            return uri

        # De lo contrario, la trata como un archivo local relativo al directorio de plantillas.
        path = os.path.join(self.templates_dir, uri)
        return path

    def generate_pdfs(self, template_name):
        """Genera un PDF por cada fila del DataFrame usando la plantilla especificada."""
        if self.df is None:
            raise ValueError("No se han cargado datos.")

        try:
            template = self.jinja_env.get_template(template_name)
            generated_count = 0

            for index, row in self.df.iterrows():
                # Convierte la fila a un diccionario para el renderizado
                data_dict = row.to_dict()

                # Renderiza la plantilla HTML con los datos de la fila
                html_content = template.render(data_dict)

                # Aplica formato profesional corporativo con mejores prácticas
                # 1. Configura márgenes y estructura base
                html_content = html_content.replace(
                    "<body>",
                    '<body style="margin: 2.5cm; font-family: Arial, sans-serif; font-size: 11pt; line-height: 1.5; color: #333;">',
                )

                # 2. Sin espaciado adicional entre párrafos (espaciado natural)
                # html_content = html_content.replace("</p>", "</p><br>")  # Deshabilitado

                # 3. Evita espaciado excesivo en listas (las mantiene como están)
                # html_content = html_content.replace("</li></p><br>", "</li>")  # No necesario
                # html_content = html_content.replace("</ul></p><br>", "</ul>\n")  # No necesario

                # 4. Formato base para párrafos con margen y padding visible
                html_content = html_content.replace(
                    "<p>",
                    '<p style="text-align: justify; line-height: 1.5; margin: 0 0 8px 0; padding-bottom: 3px;">',
                )

                # 5. Espaciado especial para elementos importantes
                html_content = html_content.replace(
                    '<p class="reference">',
                    '<p style="text-align: justify; line-height: 1.5;">',
                )

                # 6. Formato para listas (mantenerlas como están - ya funcionan bien)
                html_content = html_content.replace(
                    "<ul>", '<ul style="padding-left: 20pt;">'
                )
                html_content = html_content.replace(
                    "<li>", '<li style="line-height: 1.4;">'
                )

                # 5. Espaciado adicional después de secciones importantes
                html_content = html_content.replace(
                    "</ul>", '</ul><div style="margin-bottom: 6pt;"></div>'
                )

                # 6. Formato especial para encabezados y fechas
                html_content = html_content.replace(
                    '<div class="header">', '<div style="margin-bottom: 18pt;">'
                )

                # 7. Espaciado especial entre párrafos específicos
                html_content = html_content.replace(
                    "derecho para el cobro de la obligación.</p>",
                    'derecho para el cobro de la obligación.</p><div style="margin-bottom: 12pt;"></div>',
                )

                # Define el nombre del archivo de salida
                # Se usa el 'documento_id' si existe, sino el índice de la fila
                doc_id = data_dict.get("documento_id", f"registro_{index + 1}")
                output_filename = os.path.join(
                    self.output_dir, f"{doc_id}_{template_name.split('.')[0]}.pdf"
                )

                # Crea el PDF
                with open(output_filename, "w+b") as pdf_file:
                    pisa_status = pisa.CreatePDF(
                        html_content.encode("utf-8"),
                        dest=pdf_file,
                        encoding="utf-8",
                        link_callback=self.fetch_resources,
                    )

                if not pisa_status.err:
                    generated_count += 1

            return generated_count
        except Exception as e:
            raise RuntimeError(f"Error durante la generación de PDFs: {e}")
