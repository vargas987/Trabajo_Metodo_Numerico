"""
Página Comparador - Compara los tres métodos numéricos
Inspirado en el dashboard de FuseDash con visualizaciones avanzadas
"""

from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                               QFrame, QPushButton, QTextEdit, QTableWidget,
                               QTableWidgetItem, QGroupBox, QScrollArea,
                               QGridLayout, QMessageBox, QCheckBox)
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QFont, QColor
import numpy as np
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from methods.cholesky import CholeskyMethod
from methods.jacobi import JacobiMethod
from methods.gauss_seidel import GaussSeidelMethod


class ComparisonThread(QThread):
    """Thread para ejecutar comparaciones"""
    finished = Signal(dict)
    progress = Signal(str)

    def __init__(self, A, b, methods_to_run):
        super().__init__()
        self.A = A
        self.b = b
        self.methods_to_run = methods_to_run

    def run(self):
        results = {}

        if self.methods_to_run['cholesky']:
            self.progress.emit("Ejecutando Cholesky...")
            cholesky = CholeskyMethod()
            results['cholesky'] = cholesky.solve(self.A, self.b)

        if self.methods_to_run['jacobi']:
            self.progress.emit("Ejecutando Jacobi...")
            jacobi = JacobiMethod(max_iterations=1000, tolerance=1e-6)
            results['jacobi'] = jacobi.solve(self.A, self.b)

        if self.methods_to_run['gauss_seidel']:
            self.progress.emit("Ejecutando Gauss-Seidel...")
            gauss = GaussSeidelMethod(max_iterations=1000, tolerance=1e-6)
            results['gauss_seidel'] = gauss.solve(self.A, self.b)

        self.progress.emit("Comparación completada")
        self.finished.emit(results)


class ComparatorPage(QWidget):
    """Página de comparación de métodos"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.results = None
        self.setup_ui()

    def setup_ui(self):
        """Configura la interfaz"""
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        container = QWidget()
        main_layout = QVBoxLayout(container)
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(25)

        # Header
        header = self.create_header()
        main_layout.addWidget(header)

        # Panel de entrada
        input_panel = self.create_input_panel()
        main_layout.addWidget(input_panel)

        # Label de progreso
        self.progress_label = QLabel()
        self.progress_label.setStyleSheet("""
            padding: 15px;
            border-radius: 8px;
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 rgba(29, 211, 176, 0.2),
                stop:1 rgba(86, 204, 242, 0.2));
            border-left: 4px solid #1dd3b0;
            font-weight: bold;
            font-size: 14px;
        """)
        self.progress_label.setVisible(False)
        main_layout.addWidget(self.progress_label)

        # Panel de comparación
        self.comparison_panel = self.create_comparison_panel()
        self.comparison_panel.setVisible(False)
        main_layout.addWidget(self.comparison_panel)

        scroll.setWidget(container)

        page_layout = QVBoxLayout(self)
        page_layout.setContentsMargins(0, 0, 0, 0)
        page_layout.addWidget(scroll)

    def create_header(self):
        """Crea el header"""
        header = QFrame()
        layout = QVBoxLayout(header)
        layout.setSpacing(10)

        title = QLabel("📊 Comparador de Métodos Numéricos")
        title.setProperty("class", "title")
        title.setStyleSheet("""
            font-size: 32px;
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #1dd3b0,
                stop:0.5 #56ccf2,
                stop:1 #7c3aed);
            -webkit-background-clip: text;
            color: #1dd3b0;
        """)
        layout.addWidget(title)

        desc = QLabel("Compara rendimiento, precisión y velocidad de los tres métodos")
        desc.setProperty("class", "description")
        desc.setStyleSheet("font-size: 15px;")
        layout.addWidget(desc)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #1dd3b0, stop:0.5 #56ccf2, stop:1 #7c3aed);
            max-height: 3px;
        """)
        layout.addWidget(line)

        return header

    def create_input_panel(self):
        """Crea el panel de entrada"""
        panel = QGroupBox("Configuración de la Comparación")
        panel.setProperty("class", "card")
        layout = QVBoxLayout(panel)
        layout.setSpacing(20)

        # Instrucciones
        info = QLabel("""
        🎯 <b>Instrucciones:</b><br/>
        1. Ingrese una matriz A y vector b<br/>
        2. Seleccione qué métodos desea comparar<br/>
        3. Presione "Comparar" para ver los resultados<br/><br/>
        💡 <b>Tip:</b> Para obtener resultados de los 3 métodos, use una matriz que sea
        simétrica, definida positiva Y diagonalmente dominante.
        """)
        info.setWordWrap(True)
        info.setStyleSheet("""
            background-color: rgba(29, 211, 176, 0.1);
            padding: 15px;
            border-radius: 8px;
            border-left: 4px solid #1dd3b0;
        """)
        layout.addWidget(info)

        # Layout horizontal para entrada
        input_layout = QHBoxLayout()
        input_layout.setSpacing(20)

        # Matriz A
        matrix_group = QGroupBox("Matriz A")
        matrix_layout = QVBoxLayout(matrix_group)
        self.matrix_input = QTextEdit()
        self.matrix_input.setPlaceholderText("4 1 0\n1 3 1\n0 1 2")
        self.matrix_input.setMinimumHeight(150)
        self.matrix_input.setStyleSheet("font-family: 'Courier New'; font-size: 13px;")
        matrix_layout.addWidget(self.matrix_input)
        input_layout.addWidget(matrix_group)

        # Vector b
        vector_group = QGroupBox("Vector b")
        vector_layout = QVBoxLayout(vector_group)
        self.vector_input = QTextEdit()
        self.vector_input.setPlaceholderText("9\n8\n5")
        self.vector_input.setMinimumHeight(150)
        self.vector_input.setStyleSheet("font-family: 'Courier New'; font-size: 13px;")
        vector_layout.addWidget(self.vector_input)
        input_layout.addWidget(vector_group)

        layout.addLayout(input_layout)

        # Selección de métodos
        methods_group = QGroupBox("Métodos a Comparar")
        methods_layout = QHBoxLayout(methods_group)
        methods_layout.setSpacing(20)

        self.cholesky_check = QCheckBox("📐 Cholesky")
        self.cholesky_check.setChecked(True)
        self.cholesky_check.setStyleSheet("font-size: 14px; font-weight: bold;")
        methods_layout.addWidget(self.cholesky_check)

        self.jacobi_check = QCheckBox("🔄 Jacobi")
        self.jacobi_check.setChecked(True)
        self.jacobi_check.setStyleSheet("font-size: 14px; font-weight: bold;")
        methods_layout.addWidget(self.jacobi_check)

        self.gauss_check = QCheckBox("⚡ Gauss-Seidel")
        self.gauss_check.setChecked(True)
        self.gauss_check.setStyleSheet("font-size: 14px; font-weight: bold;")
        methods_layout.addWidget(self.gauss_check)

        methods_layout.addStretch()
        layout.addWidget(methods_group)

        # Botones
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(10)

        example_btn = QPushButton("📝 Cargar Ejemplo Óptimo")
        example_btn.clicked.connect(self.load_optimal_example)
        buttons_layout.addWidget(example_btn)

        clear_btn = QPushButton("🗑️ Limpiar")
        clear_btn.setProperty("class", "secondary")
        clear_btn.clicked.connect(self.clear_all)
        buttons_layout.addWidget(clear_btn)

        buttons_layout.addStretch()

        compare_btn = QPushButton("🚀 Comparar Métodos")
        compare_btn.setFixedHeight(50)
        compare_btn.setFixedWidth(250)
        compare_btn.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #1dd3b0, stop:1 #7c3aed);
        """)
        compare_btn.clicked.connect(self.compare_methods)
        buttons_layout.addWidget(compare_btn)

        layout.addLayout(buttons_layout)

        return panel

    def create_comparison_panel(self):
        """Crea el panel de comparación de resultados"""
        panel = QGroupBox("Resultados de la Comparación")
        panel.setProperty("class", "card")
        layout = QVBoxLayout(panel)
        layout.setSpacing(25)

        # Tabla de comparación general
        self.comparison_table = QTableWidget()
        self.comparison_table.setMaximumHeight(300)
        layout.addWidget(self.comparison_table)

        # Grid de detalles por método
        self.details_grid = QGridLayout()
        self.details_grid.setSpacing(20)
        layout.addLayout(self.details_grid)

        # Análisis y recomendación
        self.analysis_label = QLabel()
        self.analysis_label.setWordWrap(True)
        self.analysis_label.setStyleSheet("""
            padding: 20px;
            border-radius: 10px;
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 rgba(29, 211, 176, 0.2),
                stop:1 rgba(124, 58, 237, 0.2));
            border-left: 4px solid #1dd3b0;
            font-size: 14px;
        """)
        layout.addWidget(self.analysis_label)

        return panel

    def parse_matrix(self, text):
        try:
            lines = [line.strip() for line in text.strip().split('\n') if line.strip()]
            matrix = []
            for line in lines:
                row = [float(x) for x in line.split()]
                matrix.append(row)
            return np.array(matrix)
        except Exception as e:
            raise ValueError(f"Error al parsear matriz: {str(e)}")

    def parse_vector(self, text):
        try:
            values = text.strip().replace('\n', ' ').split()
            return np.array([float(x) for x in values])
        except Exception as e:
            raise ValueError(f"Error al parsear vector: {str(e)}")

    def load_optimal_example(self):
        """Carga un ejemplo óptimo que funciona con los 3 métodos"""
        # Matriz simétrica, definida positiva y diagonal dominante
        self.matrix_input.setPlainText("4 1 0\n1 3 1\n0 1 2")
        self.vector_input.setPlainText("9\n8\n5")

    def clear_all(self):
        """Limpia todos los campos"""
        self.matrix_input.clear()
        self.vector_input.clear()
        self.comparison_panel.setVisible(False)
        self.progress_label.setVisible(False)

    def compare_methods(self):
        """Ejecuta la comparación de métodos"""
        try:
            # Validar que al menos un método esté seleccionado
            methods_selected = {
                'cholesky': self.cholesky_check.isChecked(),
                'jacobi': self.jacobi_check.isChecked(),
                'gauss_seidel': self.gauss_check.isChecked()
            }

            if not any(methods_selected.values()):
                QMessageBox.warning(self, "Advertencia", "Selecciona al menos un método para comparar")
                return

            # Parsear datos
            A = self.parse_matrix(self.matrix_input.toPlainText())
            b = self.parse_vector(self.vector_input.toPlainText())

            # Mostrar progreso
            self.progress_label.setText("🔄 Iniciando comparación...")
            self.progress_label.setVisible(True)

            # Crear y ejecutar thread
            self.comp_thread = ComparisonThread(A, b, methods_selected)
            self.comp_thread.progress.connect(self.update_progress)
            self.comp_thread.finished.connect(self.on_comparison_finished)
            self.comp_thread.start()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error en datos:\n{str(e)}")

    def update_progress(self, message):
        """Actualiza el mensaje de progreso"""
        self.progress_label.setText(f"🔄 {message}")

    def on_comparison_finished(self, results):
        """Maneja los resultados de la comparación"""
        self.results = results
        self.progress_label.setVisible(False)
        self.display_comparison(results)
        self.comparison_panel.setVisible(True)

    def display_comparison(self, results):
        """Muestra la comparación de resultados"""
        # Configurar tabla de comparación
        methods = []
        for key in ['cholesky', 'jacobi', 'gauss_seidel']:
            if key in results and results[key]['success']:
                methods.append(key)

        if not methods:
            QMessageBox.warning(self, "Advertencia", "Ningún método pudo resolver el sistema")
            return

        self.comparison_table.setRowCount(len(methods))
        self.comparison_table.setColumnCount(5)
        self.comparison_table.setHorizontalHeaderLabels([
            "Método", "Tiempo (ms)", "Iteraciones", "Precisión", "Estado"
        ])
        self.comparison_table.setVerticalHeaderLabels([""] * len(methods))

        method_names = {
            'cholesky': '📐 Cholesky',
            'jacobi': '🔄 Jacobi',
            'gauss_seidel': '⚡ Gauss-Seidel'
        }

        method_colors = {
            'cholesky': '#1dd3b0',
            'jacobi': '#56ccf2',
            'gauss_seidel': '#7c3aed'
        }

        fastest_time = float('inf')
        least_iterations = float('inf')

        for i, method in enumerate(methods):
            result = results[method]

            # Nombre del método
            name_item = QTableWidgetItem(method_names[method])
            name_item.setFont(QFont("Segoe UI", 10, QFont.Bold))
            name_item.setForeground(QColor(method_colors[method]))
            self.comparison_table.setItem(i, 0, name_item)

            # Tiempo
            time_ms = result['execution_time'] * 1000
            time_item = QTableWidgetItem(f"{time_ms:.2f}")
            time_item.setTextAlignment(Qt.AlignCenter)
            self.comparison_table.setItem(i, 1, time_item)

            if time_ms < fastest_time:
                fastest_time = time_ms

            # Iteraciones
            if method == 'cholesky':
                iter_text = "N/A (directo)"
            else:
                iters = result.get('iterations', 0)
                iter_text = str(iters)
                if iters < least_iterations:
                    least_iterations = iters

            iter_item = QTableWidgetItem(iter_text)
            iter_item.setTextAlignment(Qt.AlignCenter)
            self.comparison_table.setItem(i, 2, iter_item)

            # Precisión
            residual = result.get('residual', result.get('final_error', 0))
            prec_item = QTableWidgetItem(f"{residual:.2e}")
            prec_item.setTextAlignment(Qt.AlignCenter)
            self.comparison_table.setItem(i, 3, prec_item)

            # Estado
            if method == 'cholesky':
                status = "✓ Resuelto"
                status_color = "#27ae60"
            else:
                if result.get('converged', False):
                    status = "✓ Convergió"
                    status_color = "#27ae60"
                else:
                    status = "✗ No convergió"
                    status_color = "#eb5757"

            status_item = QTableWidgetItem(status)
            status_item.setTextAlignment(Qt.AlignCenter)
            status_item.setForeground(QColor(status_color))
            status_item.setFont(QFont("Segoe UI", 10, QFont.Bold))
            self.comparison_table.setItem(i, 4, status_item)

        # Resaltar el más rápido
        for i, method in enumerate(methods):
            time_ms = results[method]['execution_time'] * 1000
            if abs(time_ms - fastest_time) < 0.01:
                for col in range(5):
                    item = self.comparison_table.item(i, col)
                    if item:
                        item.setBackground(QColor(39, 174, 96, 50))

        self.comparison_table.resizeColumnsToContents()

        # Generar análisis
        self.generate_analysis(results, methods, fastest_time, least_iterations)

    def generate_analysis(self, results, methods, fastest_time, least_iterations):
        """Genera análisis y recomendaciones"""
        analysis_text = "<h3 style='color: #1dd3b0;'>📊 Análisis Comparativo</h3>"

        # Encontrar el más rápido
        fastest_method = None
        for method in methods:
            time_ms = results[method]['execution_time'] * 1000
            if abs(time_ms - fastest_time) < 0.01:
                fastest_method = method
                break

        method_names = {
            'cholesky': 'Cholesky',
            'jacobi': 'Jacobi',
            'gauss_seidel': 'Gauss-Seidel'
        }

        if fastest_method:
            analysis_text += f"<p>⚡ <b>Método más rápido:</b> {method_names[fastest_method]} ({fastest_time:.2f} ms)</p>"

        # Comparar iterativos
        iterative_methods = [m for m in methods if m in ['jacobi', 'gauss_seidel']]
        if len(iterative_methods) == 2:
            jacobi_iters = results['jacobi'].get('iterations', 0) if 'jacobi' in results else 0
            gauss_iters = results['gauss_seidel'].get('iterations', 0) if 'gauss_seidel' in results else 0

            if jacobi_iters > 0 and gauss_iters > 0:
                speedup = jacobi_iters / gauss_iters
                analysis_text += f"<p>🔄 <b>Comparación iterativa:</b> Gauss-Seidel convergió {speedup:.2f}x más rápido que Jacobi "
                analysis_text += f"({gauss_iters} vs {jacobi_iters} iteraciones)</p>"

        # Recomendaciones
        analysis_text += "<p><b>💡 Recomendaciones:</b></p><ul>"

        if 'cholesky' in methods and results['cholesky']['success']:
            analysis_text += "<li><b>Cholesky:</b> Ideal para este tipo de sistema. Método directo sin iteraciones, "
            analysis_text += "perfecto para matrices simétricas y definidas positivas.</li>"

        if 'gauss_seidel' in methods and results['gauss_seidel'].get('converged', False):
            analysis_text += "<li><b>Gauss-Seidel:</b> Excelente opción para sistemas grandes. "
            analysis_text += "Converge más rápido que Jacobi gracias a la actualización inmediata.</li>"

        if 'jacobi' in methods and results['jacobi'].get('converged', False):
            analysis_text += "<li><b>Jacobi:</b> Útil cuando se necesita paralelización. "
            analysis_text += "Todas las actualizaciones son independientes.</li>"

        analysis_text += "</ul>"

        # Mejor método general
        analysis_text += "<p style='margin-top: 15px; padding: 15px; background-color: rgba(29, 211, 176, 0.2); "
        analysis_text += "border-radius: 8px; border-left: 4px solid #1dd3b0;'>"
        analysis_text += "<b>🎯 Conclusión:</b> "

        if 'cholesky' in methods and results['cholesky']['success']:
            analysis_text += "Para este sistema, <b>Cholesky</b> es la mejor opción por ser directo y eficiente. "
        elif 'gauss_seidel' in methods and results['gauss_seidel'].get('converged', False):
            analysis_text += "Para este sistema, <b>Gauss-Seidel</b> es la mejor opción iterativa. "
        else:
            analysis_text += "Revisa las condiciones de la matriz para mejorar la convergencia. "

        analysis_text += "</p>"

        self.analysis_label.setText(analysis_text)