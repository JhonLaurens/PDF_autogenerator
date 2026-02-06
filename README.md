# PDF AutoGenerator para Coltefinanciera

PDF AutoGenerator es una aplicación de escritorio diseñada para simplificar y automatizar la creación de cartas corporativas en formato PDF. La herramienta permite a los usuarios de oficina generar cientos de documentos personalizados a partir de plantillas y archivos de datos (CSV o Excel) con solo unos pocos clics.

## Características

- **Interfaz Gráfica Sencilla:** Diseñada para ser intuitiva y fácil de usar.
- **Carga de Datos Flexible:** Soporta archivos `.csv` y `.xlsx` de Microsoft Excel.
- **Basado en Plantillas:** Utiliza plantillas en formato HTML, que son fáciles de crear y modificar.
- **Generación Masiva:** Crea un archivo PDF por cada registro en el archivo de datos.
- **Organización Automática:** Guarda todos los PDFs generados en una carpeta de salida designada.

## Instalación

Para utilizar la aplicación, sigue estos pasos. Se recomienda crear un entorno virtual para aislar las dependencias del proyecto.

1.  **Clonar el Repositorio:**
    ```bash
    git clone <URL-del-repositorio>
    cd PDF_autogenerator
    ```

2.  **Crear y Activar un Entorno Virtual (Recomendado):**
    ```bash
    # Windows
    python -m venv venv
    venv\Scripts\activate
    ```

3.  **Instalar las Dependencias:**
    El siguiente comando instalará todas las librerías necesarias para que la aplicación funcione.
    ```bash
    pip install -r requirements.txt
    ```

## Uso de la Aplicación

1.  **Ejecutar la Aplicación:**
    Abre una terminal en la carpeta del proyecto y ejecuta:
    ```bash
    python main.py
    ```

2.  **Pasos en la Interfaz:**
    - **Paso 1: Cargar Archivo de Datos:** Haz clic en el botón "Cargar Datos" y selecciona tu archivo `.csv` o `.xlsx`. Un mensaje confirmará la carga y mostrará el número de registros encontrados.
    - **Paso 2: Seleccionar Plantilla:** Elige la plantilla de carta que deseas usar del menú desplegable. Las plantillas disponibles se encuentran en la carpeta `templates/`.
    - **Paso 3: Generar PDFs:** Haz clic en "Generar PDFs". La aplicación procesará cada registro y creará los archivos PDF correspondientes.
    - **Paso 4: Abrir Carpeta de Salida:** Una vez finalizado el proceso, puedes hacer clic en "Abrir Carpeta de Salida" para ver todos los documentos generados en la carpeta `output/`.

## Estructura del Proyecto

```
PDF_autogenerator/
├── main.py             # Script principal para iniciar la aplicación.
├── requirements.txt    # Lista de dependencias de Python.
├── logic/              # Contiene la lógica de negocio.
├── ui/                 # Contiene la interfaz gráfica.
├── templates/          # Almacena las plantillas de cartas en HTML.
├── data/               # Carpeta para guardar los archivos de datos.
└── output/             # Carpeta donde se guardan los PDFs generados.
```
