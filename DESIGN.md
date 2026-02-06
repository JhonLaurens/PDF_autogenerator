# Diseño Funcional y Técnico: PDF AutoGenerator

## 1. Resumen

Este documento detalla el diseño y la arquitectura de **PDF AutoGenerator**, una aplicación de escritorio desarrollada en Python para automatizar la generación de cartas corporativas en formato PDF para Coltefinanciera. La aplicación utiliza plantillas predefinidas y datos de entrada (CSV/Excel) para producir documentos personalizados de forma masiva.

## 2. Arquitectura del Proyecto

La estructura de archivos está diseñada para ser modular y escalable, separando la lógica de la interfaz de usuario y los datos.

```
PDF_autogenerator/
├── .gitignore          # Ignora archivos y carpetas (cache, venv, output, etc.).
├── DESIGN.md           # Este documento de diseño.
├── README.md           # Manual de usuario e instrucciones.
├── requirements.txt    # Dependencias del proyecto.
├── main.py             # Punto de entrada de la aplicación.
├── logic/
│   └── generator.py    # Lógica de negocio para procesar datos y generar PDFs.
├── ui/
│   └── main_window.py  # Componentes de la interfaz gráfica (Tkinter).
├── templates/
│   └── carta_cobranza.html # Plantillas de cartas en formato HTML.
├── data/
│   └── datos_ejemplo.csv # Carpeta para los archivos de datos de entrada.
└── output/
    └──                   # Carpeta donde se guardan los PDFs generados.
```

## 3. Diseño Técnico

### 3.1. Stack Tecnológico
- **Lenguaje:** Python 3.11+
- **Interfaz Gráfica (GUI):** `tkinter` (librería estándar de Python).
- **Lectura de Datos:** `pandas` y `openpyxl` (para compatibilidad con `.xlsx`).
- **Motor de Plantillas:** `jinja2`.
- **Generación de PDF:** `xhtml2pdf` (para convertir HTML+CSS a PDF).

### 3.2. Flujo de Trabajo de la Aplicación
1.  **Inicio:** El usuario ejecuta `main.py`, que inicializa y muestra la ventana principal definida en `ui/main_window.py`.
2.  **Carga de Datos:** El usuario hace clic en "Cargar Archivo de Datos". La aplicación abre un diálogo para seleccionar un archivo `.csv` o `.xlsx`. La lógica en `logic/generator.py` utiliza `pandas` para cargar los datos en un DataFrame.
3.  **Selección de Plantilla:** El usuario selecciona una de las plantillas disponibles en el menú desplegable. Las plantillas se cargan desde la carpeta `templates/`.
4.  **Generación de PDFs:** Al pulsar "Generar PDFs", la aplicación itera sobre cada fila del DataFrame:
    a.  Crea un diccionario con los datos de la fila actual (ej: `{'nombre': 'Juan Pérez', 'saldo': 5000}`).
    b.  Usa `jinja2` para renderizar la plantilla HTML seleccionada, inyectando los datos del diccionario en los placeholders.
    c.  La librería `xhtml2pdf` toma el HTML renderizado y lo convierte en un archivo PDF.
    d.  El PDF se guarda en la carpeta `output/` con un nombre único (ej: `ID_12345_cobranza.pdf`).
5.  **Finalización:** Un mensaje notifica al usuario que el proceso ha terminado y cuántos archivos se generaron.

## 4. Guía de Creación de Plantillas

Las plantillas son archivos HTML que contienen placeholders especiales de `jinja2`.

### 4.1. Sintaxis
Los placeholders se definen con llaves dobles: `{{ nombre_de_la_columna }}`. El `nombre_de_la_columna` debe coincidir exactamente con el encabezado de la columna en el archivo CSV o Excel.

### 4.2. Ejemplo de Mapeo

**Archivo de datos (`datos.csv`):**
```csv
nombre,documento_id,ciudad,saldo_pendiente
Juan Pérez,12345,Bogotá,150000
Ana García,67890,Medellín,250000
```

**Plantilla (`plantilla.html`):**
```html
<html>
<head>
    <style>
        body { font-family: Arial, sans-serif; }
        .importante { font-weight: bold; color: #C00000; }
    </style>
</head>
<body>
    <p>Apreciado(a) <strong>{{ nombre }}</strong>,</p>
    <p>Le informamos que su saldo pendiente con número de documento {{ documento_id }} es de 
    <span class="importante">${{ saldo_pendiente }}</span>.</p>
    <p>Agradecemos su atención.</p>
    <p>Coltefinanciera</p>
</body>
</html>
```

### 4.3. Resultado
Al procesar la primera fila, `{{ nombre }}` será reemplazado por "Juan Pérez", `{{ documento_id }}` por "12345" y `{{ saldo_pendiente }}` por "150000", generando un PDF con ese contenido. Se pueden usar estilos CSS básicos dentro de la etiqueta `<style>` para dar formato al documento.
