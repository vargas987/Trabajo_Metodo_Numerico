"""
Gestor de temas de la aplicación
Inspirado en las paletas de SHAKIR, FuseDash y Learning Portal
"""


class ThemeManager:
    """Gestiona los temas claro y oscuro de la aplicación"""

    def __init__(self):
        self.is_dark_mode = True  # Iniciar en modo oscuro

        # Paleta de colores inspirada en las imágenes
        self.colors = {
            # Colores primarios (inspirados en SHAKIR)
            'primary_gradient_start': "#231dd3",  # Turquesa brillante
            'primary_gradient_end': "#091ceb",  # Azul celeste
            'accent_green': "#1127ea",  # Verde neón
            'accent_purple': "#1f08ec",  # Morado vibrante

            # Colores del sidebar (inspirado en Learning Portal)
            'sidebar_dark': '#2d3250',  # Morado oscuro
            'sidebar_hover': '#424769',  # Morado medio

            # Colores de dashboard (inspirado en FuseDash)
            'dashboard_dark': '#1a1d2e',  # Fondo oscuro principal
            'card_dark': '#252936',  # Tarjetas oscuras
            'card_hover': '#2d3142',  # Hover de tarjetas

            # Colores funcionales
            'success': '#27ae60',  # Verde éxito
            'warning': '#f39c12',  # Naranja advertencia
            'error': '#eb5757',  # Rojo error
            'info': '#2f80ed',  # Azul información

            # Colores de texto
            'text_primary_dark': '#ffffff',
            'text_secondary_dark': '#a0aec0',
            'text_primary_light': '#333333',
            'text_secondary_light': '#718096',

            # Fondos claros
            'bg_light': '#f8f9fa',
            'card_light': '#ffffff',
        }

    def toggle_theme(self):
        """Alterna entre tema claro y oscuro"""
        self.is_dark_mode = not self.is_dark_mode

    def get_current_theme(self):
        """Retorna el stylesheet del tema actual"""
        if self.is_dark_mode:
            return self._get_dark_theme()
        else:
            return self._get_light_theme()

    def _get_dark_theme(self):
        """Retorna el stylesheet del tema oscuro"""
        return f"""
        /* Estilo global */
        QMainWindow {{
            background-color: {self.colors['dashboard_dark']};
        }}

        QWidget {{
            color: {self.colors['text_primary_dark']};
            font-family: 'Segoe UI', sans-serif;
        }}

        /* Scrollbar personalizado */
        QScrollBar:vertical {{
            border: none;
            background: {self.colors['card_dark']};
            width: 10px;
            border-radius: 5px;
        }}

        QScrollBar::handle:vertical {{
            background: {self.colors['accent_purple']};
            border-radius: 5px;
            min-height: 20px;
        }}

        QScrollBar::handle:vertical:hover {{
            background: {self.colors['primary_gradient_end']};
        }}

        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}

        /* Botones principales */
        QPushButton {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {self.colors['primary_gradient_start']},
                stop:1 {self.colors['primary_gradient_end']});
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 8px;
            font-weight: 600;
            font-size: 14px;
        }}

        QPushButton:hover {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {self.colors['primary_gradient_end']},
                stop:1 {self.colors['primary_gradient_start']});
        }}

        QPushButton:pressed {{
            background: {self.colors['accent_purple']};
        }}

        QPushButton:disabled {{
            background: {self.colors['card_dark']};
            color: {self.colors['text_secondary_dark']};
        }}

        /* Botones secundarios */
        QPushButton[class="secondary"] {{
            background: {self.colors['card_dark']};
            color: {self.colors['text_primary_dark']};
            border: 2px solid {self.colors['primary_gradient_start']};
        }}

        QPushButton[class="secondary"]:hover {{
            background: {self.colors['card_hover']};
            border: 2px solid {self.colors['primary_gradient_end']};
        }}

        /* Campos de entrada */
        QLineEdit, QTextEdit, QSpinBox, QDoubleSpinBox {{
            background-color: {self.colors['card_dark']};
            border: 2px solid {self.colors['sidebar_dark']};
            border-radius: 8px;
            padding: 10px;
            color: {self.colors['text_primary_dark']};
            font-size: 13px;
        }}

        QLineEdit:focus, QTextEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {{
            border: 2px solid {self.colors['primary_gradient_start']};
        }}

        /* ComboBox */
        QComboBox {{
            background-color: {self.colors['card_dark']};
            border: 2px solid {self.colors['sidebar_dark']};
            border-radius: 8px;
            padding: 10px;
            color: {self.colors['text_primary_dark']};
            min-width: 150px;
        }}

        QComboBox:hover {{
            border: 2px solid {self.colors['primary_gradient_start']};
        }}

        QComboBox::drop-down {{
            border: none;
            padding-right: 10px;
        }}

        QComboBox::down-arrow {{
            image: none;
            border-left: 5px solid transparent;
            border-right: 5px solid transparent;
            border-top: 5px solid {self.colors['text_primary_dark']};
            width: 0px;
            height: 0px;
        }}

        QComboBox QAbstractItemView {{
            background-color: {self.colors['card_dark']};
            border: 2px solid {self.colors['primary_gradient_start']};
            border-radius: 8px;
            selection-background-color: {self.colors['accent_purple']};
            padding: 5px;
        }}

        /* Labels */
        QLabel {{
            color: {self.colors['text_primary_dark']};
            font-size: 13px;
        }}

        QLabel[class="title"] {{
            font-size: 28px;
            font-weight: bold;
            color: {self.colors['primary_gradient_start']};
        }}

        QLabel[class="subtitle"] {{
            font-size: 18px;
            font-weight: 600;
            color: {self.colors['text_primary_dark']};
        }}

        QLabel[class="description"] {{
            font-size: 14px;
            color: {self.colors['text_secondary_dark']};
        }}

        /* Tarjetas (Frame) */
        QFrame[class="card"] {{
            background-color: {self.colors['card_dark']};
            border-radius: 12px;
            border: 1px solid {self.colors['sidebar_dark']};
            padding: 20px;
        }}

        QFrame[class="card"]:hover {{
            background-color: {self.colors['card_hover']};
            border: 1px solid {self.colors['primary_gradient_start']};
        }}

        /* Tablas */
        QTableWidget {{
            background-color: {self.colors['card_dark']};
            alternate-background-color: {self.colors['dashboard_dark']};
            border: none;
            border-radius: 8px;
            gridline-color: {self.colors['sidebar_dark']};
        }}

        QTableWidget::item {{
            padding: 10px;
            color: {self.colors['text_primary_dark']};
        }}

        QTableWidget::item:selected {{
            background-color: {self.colors['accent_purple']};
            color: white;
        }}

        QHeaderView::section {{
            background-color: {self.colors['sidebar_dark']};
            color: {self.colors['text_primary_dark']};
            padding: 12px;
            border: none;
            font-weight: bold;
        }}

        /* Pestañas */
        QTabWidget::pane {{
            border: none;
            background-color: {self.colors['card_dark']};
            border-radius: 8px;
        }}

        QTabBar::tab {{
            background-color: {self.colors['sidebar_dark']};
            color: {self.colors['text_secondary_dark']};
            padding: 12px 24px;
            margin-right: 4px;
            border-top-left-radius: 8px;
            border-top-right-radius: 8px;
        }}

        QTabBar::tab:selected {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {self.colors['primary_gradient_start']},
                stop:1 {self.colors['primary_gradient_end']});
            color: white;
        }}

        QTabBar::tab:hover:!selected {{
            background-color: {self.colors['card_hover']};
        }}

        /* Barra de progreso */
        QProgressBar {{
            border: none;
            border-radius: 8px;
            background-color: {self.colors['sidebar_dark']};
            text-align: center;
            color: white;
            height: 24px;
        }}

        QProgressBar::chunk {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {self.colors['primary_gradient_start']},
                stop:1 {self.colors['primary_gradient_end']});
            border-radius: 8px;
        }}

        /* Tooltips */
        QToolTip {{
            background-color: {self.colors['card_dark']};
            color: {self.colors['text_primary_dark']};
            border: 2px solid {self.colors['primary_gradient_start']};
            border-radius: 6px;
            padding: 8px;
            font-size: 12px;
        }}
        """

    def _get_light_theme(self):
        """Retorna el stylesheet del tema claro"""
        return f"""
        /* Estilo global - Modo Claro */
        QMainWindow {{
            background-color: {self.colors['bg_light']};
        }}

        QWidget {{
            color: {self.colors['text_primary_light']};
            font-family: 'Segoe UI', sans-serif;
        }}

        /* Botones principales */
        QPushButton {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {self.colors['primary_gradient_start']},
                stop:1 {self.colors['primary_gradient_end']});
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 8px;
            font-weight: 600;
            font-size: 14px;
        }}

        QPushButton:hover {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {self.colors['primary_gradient_end']},
                stop:1 {self.colors['primary_gradient_start']});
        }}

        /* Campos de entrada */
        QLineEdit, QTextEdit, QSpinBox, QDoubleSpinBox {{
            background-color: white;
            border: 2px solid #e2e8f0;
            border-radius: 8px;
            padding: 10px;
            color: {self.colors['text_primary_light']};
        }}

        QLineEdit:focus, QTextEdit:focus {{
            border: 2px solid {self.colors['primary_gradient_start']};
        }}

        /* Tarjetas */
        QFrame[class="card"] {{
            background-color: white;
            border-radius: 12px;
            border: 1px solid #e2e8f0;
            padding: 20px;
        }}

        QFrame[class="card"]:hover {{
            border: 1px solid {self.colors['primary_gradient_start']};
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }}

        /* Labels */
        QLabel[class="title"] {{
            font-size: 28px;
            font-weight: bold;
            color: {self.colors['accent_purple']};
        }}

        QLabel[class="subtitle"] {{
            font-size: 18px;
            font-weight: 600;
            color: {self.colors['text_primary_light']};
        }}
        """