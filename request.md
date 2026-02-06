Develop a **desktop application in Python** called **PDF AutoGenerator**.  
Its main function is to automatically complete corporate letters for **Coltefinanciera** using predefined templates and structured input data.

### General Objective

###todo en español###

Automate the generation of corporate letters in **PDF format**, dynamically filling in fields based on data files and predefined templates.

### Functional Requirements

- Load input data from **CSV or Excel** files with fields such as: name, ID, credit number, date, balance, and other custom fields.
- Allow the user to select a letter template (e.g., “Collection Letter”, “Information Letter”, “Termination Notice”).
- Dynamically complete template placeholders with values from each record.
- Automatically generate one PDF per record and save them in a configurable output folder.
- Provide a simple, user-friendly **GUI** for office staff with clear buttons:
  - Load data file
  - Select template
  - Generate PDFs
  - Open output folder

### Technical Requirements

- Language: **Python 3.11+**
- Recommended libraries:
  - `tkinter` or `PyQt5` → graphical interface
  - `pandas` → read and process CSV/Excel
  - `jinja2` → handle templates with placeholders
  - `reportlab` or `fpdf2` → generate PDF files
- Suggested modular architecture:
  - `main.py`: entry point
  - `ui/`: GUI components
  - `templates/`: letter templates
  - `data/`: input files (CSV/Excel)
  - `output/`: generated PDFs
- Best practices:
  - Separate business logic from the UI
  - Enable scalability to add new templates with minimal changes

### Additional Deliverables

- `README.md` with installation, setup, and usage instructions
- `requirements.txt` with dependencies
- Optionally: instructions to package as a standalone executable (.exe) with `pyinstaller`

### Output to Generate

- Initial project structure with all files and folders
- Example letter template with placeholders, e.g.:

- Guide showing how input data connects to templates to produce the PDFs

### Documentation First

Before coding the application, ensure the following documentation is generated:

- Functional and technical design document
- Preliminary `README.md` as user and developer manual
- Architectural decisions and file structure description
- Guide for template creation and data binding

This documentation is a **mandatory prerequisite** before writing any code.
