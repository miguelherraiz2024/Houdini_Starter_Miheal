# ui.py
# Este archivo contiene la interfaz grafica (GUI).
# Aqui si usamos PySide6: ventana, botones, inputs, etc.
#
# Regla importante:
# - ui.py NO deberia tener la logica de crear carpetas.
# - Solo llama a funciones de folders.py

# Importamos Path para manejar rutas de archivos de forma segura
# (funciona igual en Windows, Mac y Linux)
from pathlib import Path

# Importamos Qt para usar constantes como:
# - Qt.AlignCenter -> centrar elementos
# - Qt.KeepAspectRatio -> mantener proporcion de imagen
# - Qt.SmoothTransformation -> escalar imagen con suavizado
from PySide6.QtCore import Qt

# QPixmap se usa para cargar y mostrar imagenes en la interfaz
from PySide6.QtGui import QPixmap

# Importamos los widgets basicos de Qt para construir la interfaz
from PySide6.QtWidgets import (
    QFileDialog,    # Dialogo para elegir carpetas del sistema
    QLabel,         # Etiquetas de texto o imagen
    QLineEdit,      # Inputs de texto de una sola linea
    QMainWindow,    # Ventana principal de la aplicacion
    QMessageBox,    # Ventanas emergentes (errores, informacion)
    QPushButton,    # Botones clicables
    QVBoxLayout,    # Layout vertical (apila widgets de arriba a abajo)
    QWidget,        # Widget contenedor base
)

# Importamos la funcion que crea realmente el proyecto en disco
# La UI NO crea carpetas, solo llama a esta funcion
from folders import create_project

class MainWindow(QMainWindow):
    """
    Esta clase representa nuestra ventana principal.
    QMainWindow es un tipo de ventana muy comun en apps de escritorio.
    """
    def __init__(self) -> None:
        # Llamamos al constructor de la clase padre (QMainWindow)
        super().__init__()
        # Definimos el titulo de la ventana
        self.setWindowTitle("Houdini Starter")
        # ---------------------------------------------------------
        # Creamos el widget raiz que contendra toda la interfaz
        # ---------------------------------------------------------
        root_widget = QWidget()
        # Establecemos este widget como el contenido central de la ventana
        self.setCentralWidget(root_widget)
        # Creamos un layout vertical para organizar los elementos
        layout = QVBoxLayout(root_widget)
        # ---------------------------------------------------------
        # 0) Imagen / Logo arriba (PROJECT STARTER)
        # ---------------------------------------------------------
        # Creamos un QLabel que mostrara una imagen o texto
        self.image_label = QLabel()
        # Alineamos el contenido del label al centro
        self.image_label.setAlignment(Qt.AlignCenter)
        # Obtenemos la carpeta donde esta este archivo (ui.py)
        base_dir = Path(__file__).resolve().parent
        # Construimos la ruta a la imagen: ./assets/image.png
        image_path = base_dir / "assets" / "asset_01.jpg"
        # Comprobamos si la imagen existe en el disco
        if image_path.exists():
            # Cargamos la imagen en un QPixmap
            pix = QPixmap(str(image_path))
            # Escalamos la imagen para que encaje en la UI
            # Manteniendo proporciones y con suavizado
            pix = pix.scaled(360, 360, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            # Asignamos la imagen al QLabel
            self.image_label.setPixmap(pix)
        else:
            # Si la imagen no existe, mostramos un texto de aviso
            self.image_label.setText("PROJECT STARTER\n(missing image: assets/project_starter.png)")
            self.image_label.setAlignment(Qt.AlignCenter)
        # Añadimos el label (imagen o texto) al layout
        layout.addWidget(self.image_label)
        # ---------------------------------------------------------
        # 3) Root folder (label + input + boton browse)
        # ---------------------------------------------------------
        # Texto que indica que hay que elegir una carpeta raiz
        layout.addWidget(QLabel("Root folder:"))
        # Input de texto para mostrar la carpeta seleccionada
        self.root_edit = QLineEdit()
        # Texto que aparece cuando el input esta vacio
        self.root_edit.setPlaceholderText("Elige una carpeta con Browse...")
        # Añadimos el input al layout
        layout.addWidget(self.root_edit)
        # Creamos el boton Browse
        browse_btn = QPushButton("Browse")
        # Conectamos el evento de click con el metodo on_browse
        browse_btn.clicked.connect(self.on_browse)
        # Añadimos el boton al layout
        layout.addWidget(browse_btn)
        # ---------------------------------------------------------
        # 4) Project name (label + input)
        # ---------------------------------------------------------
        # Texto que indica que hay que escribir el nombre del proyecto
        layout.addWidget(QLabel("Project name:"))
        # Input de texto para el nombre del proyecto
        self.name_edit = QLineEdit()
        # Texto de ejemplo cuando esta vacio
        self.name_edit.setPlaceholderText("Ej: CityGen")
        # Añadimos el input al layout
        layout.addWidget(self.name_edit)
        # ---------------------------------------------------------
        # 5) Boton Create
        # ---------------------------------------------------------
        # Creamos el boton Create
        create_btn = QPushButton("Create")
        # Conectamos el click del boton con el metodo on_create
        create_btn.clicked.connect(self.on_create)
        # Añadimos el boton al layout
        layout.addWidget(create_btn)
    def on_browse(self) -> None:
        """
        Se ejecuta cuando el usuario pulsa el boton Browse.
        Abre un selector de carpetas del sistema.
        """
        # Abrimos el dialogo para elegir una carpeta
        directory = QFileDialog.getExistingDirectory(self, "Select root folder")
        # Si el usuario no cancela (la ruta no esta vacia)
        if directory:
            # Ponemos la ruta elegida dentro del input de texto
            self.root_edit.setText(directory)
    def on_create(self) -> None:
        """
        Se ejecuta cuando el usuario pulsa el boton Create.
        Llama a la funcion create_project para crear las carpetas.
        """
        # Leemos los valores que el usuario ha introducido
        root_text = self.root_edit.text()
        name_text = self.name_edit.text()
        try:
            # Llamamos a la funcion que realmente crea las carpetas
            project_dir = create_project(root_text, name_text)
        except Exception as e:
            # Si ocurre cualquier error, mostramos un popup de error
            QMessageBox.critical(self, "Error", str(e))
            return
        # Si todo va bien, mostramos un popup de confirmacion
        QMessageBox.information(self, "Done", f"Created: {project_dir}")