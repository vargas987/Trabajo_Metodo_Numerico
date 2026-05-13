"""
Sidebar - Barra lateral de navegación
Diseño inspirado en Learning Portal con animaciones modernas
"""

from PySide6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel,
                               QFrame, QSpacerItem, QSizePolicy, QHBoxLayout)
from PySide6.QtCore import Signal, Qt, QPropertyAnimation, QEasingCurve, QRect
from PySide6.QtGui import QIcon, QPixmap, QPainter, QColor


class SidebarButton(QPushButton):
    """Botón personalizado para el sidebar con animaciones"""

    def __init__(self, text, icon_text="", parent=None):
        super().__init__(parent)
        self.setText(f"  {icon_text}  {text}")
        self.setCheckable(True)
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedHeight(50)

        # Estilo del botón
        self.setStyleSheet("""
            SidebarButton {
                background-color: transparent;
                color: #a0aec0;
                border: none;
                border-left: 4px solid transparent;
                text-align: left;
                padding-left: 20px;
                font-size: 15px;
                font-weight: 500;
            }

            SidebarButton:hover {
                background-color: #424769;
                color: #1dd3b0;
                border-left: 4px solid #1dd3b0;
            }

            SidebarButton:checked {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 rgba(29, 211, 176, 0.2),
                    stop:1 rgba(86, 204, 242, 0.2));
                color: #1dd3b0;
                border-left: 4px solid #1dd3b0;
                font-weight: 600;
            }
        """)


class Sidebar(QFrame):
    """Barra lateral de navegación principal"""

    # Señales
    page_changed = Signal(int)
    theme_changed = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_page = 0
        self.setup_ui()
        self.apply_styles()

    def setup_ui(self):
        """Configura la interfaz del sidebar"""
        # Layout principal
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Header del sidebar
        header = self.create_header()
        layout.addWidget(header)

        # Separador
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setStyleSheet("background-color: #424769;")
        separator.setFixedHeight(2)
        layout.addWidget(separator)

        # Sección de navegación
        nav_label = QLabel("  NAVEGACIÓN")
        nav_label.setStyleSheet("""
            color: #718096;
            font-size: 12px;
            font-weight: bold;
            padding: 20px 0px 10px 20px;
        """)
        layout.addWidget(nav_label)

        # Botones de navegación
        self.buttons = []

        # Botón Home
        btn_home = SidebarButton("Inicio", "🏠")
        btn_home.setChecked(True)
        btn_home.clicked.connect(lambda: self.change_page(0))
        self.buttons.append(btn_home)
        layout.addWidget(btn_home)

        # Botón Cholesky
        btn_cholesky = SidebarButton("Método Cholesky", "📐")
        btn_cholesky.clicked.connect(lambda: self.change_page(1))
        self.buttons.append(btn_cholesky)
        layout.addWidget(btn_cholesky)

        # Botón Jacobi
        btn_jacobi = SidebarButton("Método Jacobi", "🔄")
        btn_jacobi.clicked.connect(lambda: self.change_page(2))
        self.buttons.append(btn_jacobi)
        layout.addWidget(btn_jacobi)

        # Botón Gauss-Seidel
        btn_gauss = SidebarButton("Método Gauss-Seidel", "⚡")
        btn_gauss.clicked.connect(lambda: self.change_page(3))
        self.buttons.append(btn_gauss)
        layout.addWidget(btn_gauss)

        # Separador
        layout.addWidget(self.create_separator())

        # Sección de herramientas
        tools_label = QLabel("  HERRAMIENTAS")
        tools_label.setStyleSheet("""
            color: #718096;
            font-size: 12px;
            font-weight: bold;
            padding: 20px 0px 10px 20px;
        """)
        layout.addWidget(tools_label)

        # Botón Comparador
        btn_compare = SidebarButton("Comparador", "📊")
        btn_compare.clicked.connect(lambda: self.change_page(4))
        self.buttons.append(btn_compare)
        layout.addWidget(btn_compare)

        # Espaciador
        spacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)
        layout.addSpacerItem(spacer)

        # Footer con controles
        footer = self.create_footer()
        layout.addWidget(footer)

    def create_header(self):
        """Crea el header del sidebar con logo y título"""
        header = QFrame()
        header.setFixedHeight(100)

        layout = QVBoxLayout(header)
        layout.setAlignment(Qt.AlignCenter)

        # Logo/Título
        title = QLabel("MÉTODOS\nNUMÉRICOS")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            QLabel {
                color: #1a5490;
                font-size: 20px;
                font-weight: bold;
                line-height: 1.2;
            }
        """)
        layout.addWidget(title)

        # Versión
        version = QLabel("v1.0.0")
        version.setAlignment(Qt.AlignCenter)
        version.setStyleSheet("color: #718096; font-size: 11px;")
        layout.addWidget(version)

        return header

    def create_separator(self):
        """Crea un separador visual"""
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setStyleSheet("background-color: #424769; margin: 10px 20px;")
        separator.setFixedHeight(1)
        return separator

    def create_footer(self):
        """Crea el footer con controles adicionales"""
        footer = QFrame()
        footer.setFixedHeight(120)

        layout = QVBoxLayout(footer)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(10)

        # Botón de tema
        theme_btn = QPushButton("🌙  Cambiar Tema")
        theme_btn.setCursor(Qt.PointingHandCursor)
        theme_btn.setFixedHeight(45)
        theme_btn.clicked.connect(self.theme_changed.emit)
        theme_btn.setStyleSheet("""
            QPushButton {
                background-color: #424769;
                color: #ffffff;
                border: none;
                border-radius: 8px;
                font-size: 13px;
                font-weight: 500;
            }
            QPushButton:hover {
                background-color: #525a7f;
            }
        """)
        layout.addWidget(theme_btn)

        # Info del usuario
        user_info = QLabel("Usuario: Estudiante\n📧 estudiante@mail.com")
        user_info.setStyleSheet("""
            color: #718096;
            font-size: 11px;
            padding: 5px;
            background-color: rgba(66, 71, 105, 0.3);
            border-radius: 6px;
        """)
        layout.addWidget(user_info)

        return footer

    def change_page(self, page_index):
        """Cambia la página actual"""
        # Desmarcar todos los botones
        for btn in self.buttons:
            btn.setChecked(False)

        # Marcar el botón actual
        self.buttons[page_index].setChecked(True)
        self.current_page = page_index

        # Emitir señal
        self.page_changed.emit(page_index)

    def apply_styles(self):
        """Aplica estilos al sidebar"""
        self.setStyleSheet("""
            Sidebar {
                background-color: #2d3250;
                border-right: 2px solid #424769;
            }
        """)