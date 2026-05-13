
import sys
import numpy as np
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QStackedWidget)
from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve, Property
from PySide6.QtGui import QPalette, QColor, QFont
from ui.sidebar import Sidebar
from ui.home_page import HomePage
from ui.cholesky_page import CholeskyPage
from ui.jacobi_page import JacobiPage
from ui.gauss_seidel_page import GaussSeidelPage
from ui.comparator_page import ComparatorPage
from ui.theme_manager import ThemeManager


class MainWindow(QMainWindow):
    """Ventana principal de la aplicación"""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sistema de Métodos Numéricos")
        self.setMinimumSize(1400, 900)
        self.theme_manager = ThemeManager()
        self.setup_ui()
        self.apply_theme()
        self.showMaximized()

    def setup_ui(self):
        """Configura la interfaz de usuario"""
      
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

      
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        
        self.sidebar = Sidebar(self)
        self.sidebar.setFixedWidth(280)

        
        self.pages_widget = QStackedWidget()

        self.home_page = HomePage(self)
        self.cholesky_page = CholeskyPage(self)
        self.jacobi_page = JacobiPage(self)
        self.gauss_seidel_page = GaussSeidelPage(self)
        self.comparator_page = ComparatorPage(self)

        
        self.pages_widget.addWidget(self.home_page)
        self.pages_widget.addWidget(self.cholesky_page)
        self.pages_widget.addWidget(self.jacobi_page)
        self.pages_widget.addWidget(self.gauss_seidel_page)
        self.pages_widget.addWidget(self.comparator_page)

        main_layout.addWidget(self.sidebar)
        main_layout.addWidget(self.pages_widget)

        # Conectar señales
        self.sidebar.page_changed.connect(self.change_page)
        self.sidebar.theme_changed.connect(self.toggle_theme)

    def change_page(self, page_index):
        """Cambia la página actual con animación"""
        self.pages_widget.setCurrentIndex(page_index)

    def toggle_theme(self):
        """Alterna entre tema claro y oscuro"""
        self.theme_manager.toggle_theme()
        self.apply_theme()

    def apply_theme(self):
        """Aplica el tema actual a toda la aplicación"""
        theme = self.theme_manager.get_current_theme()
        self.setStyleSheet(theme)

        # Actualizar paleta de colores
        palette = QPalette()
        if self.theme_manager.is_dark_mode:
            palette.setColor(QPalette.Window, QColor("#1a1d2e"))
            palette.setColor(QPalette.WindowText, QColor("#ffffff"))
        else:
            palette.setColor(QPalette.Window, QColor("#f8f9fa"))
            palette.setColor(QPalette.WindowText, QColor("#333333"))

        self.setPalette(palette)


def main():
    """Función principal de la aplicación"""
    app = QApplication(sys.argv)

   
    font = QFont("Segoe UI", 10)
    app.setFont(font)

    
    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()