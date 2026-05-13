

from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                               QFrame, QGridLayout, QPushButton, QScrollArea)
from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve
from PySide6.QtGui import QFont


class FeatureCard(QFrame):
    """Tarjeta de característica con animación"""

    def __init__(self, icon, title, description, color, parent=None):
        super().__init__(parent)
        self.setProperty("class", "card")
        self.color = color
        self.setup_ui(icon, title, description)
        self.setup_animation()

    def setup_ui(self, icon, title, description):
        """Configura la interfaz de la tarjeta"""
        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        layout.setContentsMargins(25, 25, 25, 25)

        # Icono
        icon_label = QLabel(icon)
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setStyleSheet(f"""
            font-size: 48px;
            color: {self.color};
            background-color: rgba(29, 211, 176, 0.1);
            border-radius: 50%;
            min-width: 80px;
            max-width: 80px;
            min-height: 80px;
            max-height: 80px;
        """)
        layout.addWidget(icon_label, alignment=Qt.AlignCenter)

        # Título
        title_label = QLabel(title)
        title_label.setProperty("class", "subtitle")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setWordWrap(True)
        layout.addWidget(title_label)

        # Descripción
        desc_label = QLabel(description)
        desc_label.setProperty("class", "description")
        desc_label.setAlignment(Qt.AlignCenter)
        desc_label.setWordWrap(True)
        layout.addWidget(desc_label)

        self.setFixedHeight(280)

    def setup_animation(self):
        """Configura animación hover"""
        self.setCursor(Qt.PointingHandCursor)

    def enterEvent(self, event):
        """Animación al pasar el mouse"""
        self.setStyleSheet(f"""
            QFrame[class="card"] {{
                background-color: #2d3142;
                border: 2px solid {self.color};
                transform: translateY(-5px);
            }}
        """)
        super().enterEvent(event)

    def leaveEvent(self, event):
        """Animación al quitar el mouse"""
        self.setStyleSheet("")
        super().leaveEvent(event)


class StatCard(QFrame):
    """Tarjeta de estadística"""

    def __init__(self, value, label, icon, color, parent=None):
        super().__init__(parent)
        self.setProperty("class", "card")
        self.setup_ui(value, label, icon, color)
        self.setFixedHeight(140)

    def setup_ui(self, value, label, icon, color):
        """Configura la interfaz"""
        layout = QHBoxLayout(self)
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)

        # Icono
        icon_label = QLabel(icon)
        icon_label.setStyleSheet(f"""
            font-size: 42px;
            color: {color};
            background-color: rgba(29, 211, 176, 0.15);
            border-radius: 12px;
            padding: 15px;
            min-width: 70px;
            max-width: 70px;
        """)
        icon_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(icon_label)

        # Contenido
        content_layout = QVBoxLayout()
        content_layout.setSpacing(8)

        value_label = QLabel(value)
        value_label.setStyleSheet(f"""
            font-size: 32px;
            font-weight: bold;
            color: {color};
        """)
        content_layout.addWidget(value_label)

        label_label = QLabel(label)
        label_label.setProperty("class", "description")
        label_label.setStyleSheet("font-size: 14px;")
        content_layout.addWidget(label_label)

        layout.addLayout(content_layout)


class HomePage(QWidget):
    """Página principal de la aplicación"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        """Configura la interfaz de la página"""
        # Scroll area principal
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        # Widget contenedor
        container = QWidget()
        main_layout = QVBoxLayout(container)
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(30)

        # Header principal
        header = self.create_header()
        main_layout.addWidget(header)

        # Tarjetas de estadísticas
        stats_layout = QGridLayout()
        stats_layout.setSpacing(20)

        stat1 = StatCard("3", "Métodos Numéricos", "📐", "#1dd3b0")
        stat2 = StatCard("∞", "Sistemas Resolvibles", "🔢", "#56ccf2")
        stat3 = StatCard("Fast", "Cálculo Rápido", "⚡", "#7c3aed")
        stat4 = StatCard("100%", "Precisión", "✓", "#27ae60")

        stats_layout.addWidget(stat1, 0, 0)
        stats_layout.addWidget(stat2, 0, 1)
        stats_layout.addWidget(stat3, 0, 2)
        stats_layout.addWidget(stat4, 0, 3)

        main_layout.addLayout(stats_layout)

        # Sección de métodos
        methods_title = QLabel("Métodos Disponibles")
        methods_title.setProperty("class", "subtitle")
        methods_title.setStyleSheet("margin-top: 20px; font-size: 24px;")
        main_layout.addWidget(methods_title)

        # Grid de métodos
        methods_grid = QGridLayout()
        methods_grid.setSpacing(25)

        # Tarjeta Cholesky
        cholesky_card = FeatureCard(
            "📐",
            "Método de Cholesky",
            "Factoriza matrices simétricas positivas definidas. Ideal para sistemas que cumplen A = LLᵀ. Método directo con alta eficiencia.",
            "#1dd3b0"
        )

        # Tarjeta Jacobi
        jacobi_card = FeatureCard(
            "🔄",
            "Método de Jacobi",
            "Método iterativo que actualiza todas las incógnitas simultáneamente. Garantiza convergencia si la matriz es diagonal dominante.",
            "#56ccf2"
        )

        # Tarjeta Gauss-Seidel
        gauss_card = FeatureCard(
            "⚡",
            "Método de Gauss-Seidel",
            "Similar a Jacobi pero más eficiente. Usa valores actualizados inmediatamente, logrando convergencia más rápida.",
            "#7c3aed"
        )

        methods_grid.addWidget(cholesky_card, 0, 0)
        methods_grid.addWidget(jacobi_card, 0, 1)
        methods_grid.addWidget(gauss_card, 0, 2)

        main_layout.addLayout(methods_grid)

        # Sección de características
        features_title = QLabel("Características Principales")
        features_title.setProperty("class", "subtitle")
        features_title.setStyleSheet("margin-top: 20px; font-size: 24px;")
        main_layout.addWidget(features_title)

        features_grid = QGridLayout()
        features_grid.setSpacing(25)

        feature1 = FeatureCard(
            "📊",
            "Visualización en Tiempo Real",
            "Gráficos interactivos que muestran la convergencia del método en cada iteración.",
            "#f39c12"
        )

        feature2 = FeatureCard(
            "⚙️",
            "Comparador de Métodos",
            "Compara rendimiento, iteraciones y precisión entre los tres métodos simultáneamente.",
            "#e74c3c"
        )

        feature3 = FeatureCard(
            "💾",
            "Exportación de Resultados",
            "Exporta resultados, gráficos y análisis en formatos PDF, CSV y PNG.",
            "#9b59b6"
        )

        features_grid.addWidget(feature1, 0, 0)
        features_grid.addWidget(feature2, 0, 1)
        features_grid.addWidget(feature3, 0, 2)

        main_layout.addLayout(features_grid)

        # Botón de inicio rápido
        quick_start = QPushButton("🚀 Comenzar Ahora")
        quick_start.setFixedHeight(60)
        quick_start.setStyleSheet("""
            QPushButton {
                font-size: 18px;
                font-weight: bold;
                margin-top: 30px;
            }
        """)
        main_layout.addWidget(quick_start)

        # Espaciador final
        main_layout.addStretch()

        # Configurar scroll
        scroll.setWidget(container)

        # Layout principal de la página
        page_layout = QVBoxLayout(self)
        page_layout.setContentsMargins(0, 0, 0, 0)
        page_layout.addWidget(scroll)

    def create_header(self):
        """Crea el header de la página"""
        header = QFrame()
        layout = QVBoxLayout(header)
        layout.setSpacing(10)

        # Título principal
        title = QLabel("Sistema Interactivo de Métodos Numéricos")
        title.setProperty("class", "title")
        title.setStyleSheet("""
            font-size: 36px;
            font-weight: bold;
            color: #2c3e50;
        """)
        layout.addWidget(title)

        # Subtítulo
        subtitle = QLabel("Resuelve sistemas de ecuaciones lineales con algoritmos precisos y visualización avanzada")
        subtitle.setProperty("class", "description")
        subtitle.setStyleSheet("font-size: 16px; margin-bottom: 10px;")
        layout.addWidget(subtitle)

        # Línea decorativa
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #1dd3b0,
                stop:0.5 #56ccf2,
                stop:1 #7c3aed);
            max-height: 3px;
            border-radius: 2px;
        """)
        layout.addWidget(line)

        return header