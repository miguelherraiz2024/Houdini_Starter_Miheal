# main.py
# Este es el punto de entrada (entry point).
# Es lo que ejecutas con: python main.py
import sys  # sys.argv contiene argumentos de linea de comandos
from PySide6.QtWidgets import QApplication  # QApplication es obligatorio para cualquier app Qt
from ui import MainWindow  # Importamos nuestra ventana

def main() -> int:
    """
    Crea la aplicacion, muestra la ventana, y entra en el loop principal.
    """
    # QApplication gestiona:
    # - eventos de teclado/raton
    # - sistema de ventanas
    # - el "loop" principal
    app = QApplication(sys.argv)
    # Creamos la ventana
    win = MainWindow()
    # Ajustamos un tamaño inicial
    win.resize(420, 220)
    # Mostramos la ventana
    win.show()
    # app.exec() inicia el loop de eventos
    # La app se queda aqui hasta que cierras la ventana
    return app.exec()

# Este bloque significa:
# "Solo ejecuta main() si este archivo es el programa principal"
if __name__ == "__main__":
    raise SystemExit(main())