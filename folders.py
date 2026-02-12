# folders.py
# Este archivo contiene la "logica de negocio":
# - Validar el nombre del proyecto
# - Crear la carpeta del proyecto
# - Crear subcarpetas dentro
#
# Importante: aqui NO hay botones ni ventanas.
# Eso va en ui.py
from pathlib import Path  # Path nos ayuda a manejar rutas de forma segura (Windows/Mac/Linux)
# Lista fija de carpetas que queremos crear para cada proyecto Houdini
SUBFOLDERS = [
    "brief",
    "geo",
    "hda",
    "hip",
    "input",
    "ref",
    "render",
    "scripts",
    "video",
]

def create_project(root_dir: str, project_name: str) -> Path:
    """
    Crea un proyecto Houdini dentro de 'root_dir' usando 'project_name'
    y genera las subcarpetas definidas en SUBFOLDERS.
    Parametros:
    - root_dir: ruta a la carpeta donde se creara el proyecto (string)
    - project_name: nombre del proyecto (string)
    Devuelve:
    - Path a la carpeta final del proyecto
    """
    # Convertimos el texto root_dir en un objeto Path
    # expanduser() permite rutas con "~" en sistemas tipo Unix
    root = Path(root_dir).expanduser()
    # Limpiamos espacios del nombre del proyecto
    name = project_name.strip()
    # 1) Validacion basica del root folder
    # Si no existe o no es una carpeta, lanzamos error
    if not root.exists() or not root.is_dir():
        raise ValueError("Root folder invalido (no existe o no es una carpeta).")
    # 2) Validacion basica del nombre
    if not name:
        raise ValueError("Project name vacio.")
    # 3) Evitamos caracteres tipicamente invalidos para nombres en Windows
    # (y en general mala idea en rutas)
    forbidden = '<>:"/\\|?*'
    for ch in forbidden:
        if ch in name:
            raise ValueError("Project name contiene caracteres invalidos.")
    # 4) Creamos la ruta final: root/name
    project_dir = root / name
    # 5) Creamos la carpeta del proyecto si no existe
    # parents=True crea carpetas intermedias si hiciera falta
    # exist_ok=True no da error si ya existe
    project_dir.mkdir(parents=True, exist_ok=True)
    # 6) Creamos cada subcarpeta dentro del proyecto
    for sf in SUBFOLDERS:
        folder_path = project_dir / sf
        folder_path.mkdir(parents=True, exist_ok=True)
    # 7) Devolvemos la ruta final para mostrarla en la UI
    return project_dir