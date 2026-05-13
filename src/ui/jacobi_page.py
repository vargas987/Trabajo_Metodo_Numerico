"""
Página de interfaz para el Método de Jacobi
Similar a la página de Cholesky pero adaptada para método iterativo
"""

from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                               QFrame, QPushButton, QTextEdit, QTableWidget,
                               QTableWidgetItem, QGroupBox, QScrollArea,
                               QGridLayout, QMessageBox, QSpinBox, QDoubleSpinBox,
                               QComboBox, QLineEdit)
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QFont
import numpy as np
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from methods.jacobi import JacobiMethod


class CalculationThread(QThread):
    finished = Signal(dict)

    def __init__(self, method, A, b):
        super().__init__()
        self.method = method
        self.A = A
        self.b = b

    def run(self):
        result = self.method.solve(self.A, self.b)
        self.finished.emit(result)


class JacobiPage(QWidget):
    """Página para el método de Jacobi"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.method = JacobiMethod()
        self.result = None
        self.n = 3  # tamaño inicial del sistema
        self.inputs_a = []  # Matriz de inputs para coeficientes
        self.inputs_b = []  # Lista de inputs para vector b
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

        # Layout horizontal
        content_layout = QHBoxLayout()
        content_layout.setSpacing(25)

        input_panel = self.create_input_panel()
        content_layout.addWidget(input_panel, 3)

        info_panel = self.create_info_panel()
        content_layout.addWidget(info_panel, 2)

        main_layout.addLayout(content_layout)

        # Panel de resultados
        self.results_panel = self.create_results_panel()
        self.results_panel.setVisible(False)
        main_layout.addWidget(self.results_panel)

        scroll.setWidget(container)

        page_layout = QVBoxLayout(self)
        page_layout.setContentsMargins(0, 0, 0, 0)
        page_layout.addWidget(scroll)

    def create_header(self):
        """Crea el header"""
        header = QFrame()
        layout = QVBoxLayout(header)
        layout.setSpacing(10)

        title = QLabel("🔄 Método de Jacobi")
        title.setProperty("class", "title")
        title.setStyleSheet("font-size: 32px; color: #56ccf2;")
        layout.addWidget(title)

        desc = QLabel("Método iterativo que actualiza todas las variables simultáneamente")
        desc.setProperty("class", "description")
        desc.setStyleSheet("font-size: 15px;")
        layout.addWidget(desc)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet(
            "background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #56ccf2, stop:1 #1dd3b0); max-height: 2px;")
        layout.addWidget(line)

        return header

    def create_input_panel(self):
        """Crea el panel de entrada con interfaz visual editable"""
        panel = QGroupBox("🧮 Entrada de Sistema de Ecuaciones")
        panel.setProperty("class", "card")
        layout = QVBoxLayout(panel)
        layout.setSpacing(15)

        # Selector de tamaño del sistema
        size_layout = QHBoxLayout()
        size_label = QLabel("Tamaño del sistema (n×n):")
        size_label.setStyleSheet("font-weight: bold;")
        size_layout.addWidget(size_label)
        
        self.size_spin = QSpinBox()
        self.size_spin.setRange(2, 10)
        self.size_spin.setValue(self.n)
        self.size_spin.setMinimumWidth(80)
        self.size_spin.valueChanged.connect(self.update_equations_grid)
        size_layout.addWidget(self.size_spin)
        size_layout.addStretch()
        layout.addLayout(size_layout)

        # Contenedor scrollable para las ecuaciones
        scroll_equations = QScrollArea()
        scroll_equations.setWidgetResizable(True)
        scroll_equations.setMinimumHeight(200)
        scroll_equations.setMaximumHeight(400)
        scroll_equations.setFrameShape(QFrame.Box)
        scroll_equations.setStyleSheet("QScrollArea { border: 1px solid #56ccf2; border-radius: 5px; background-color: rgba(86, 204, 242, 0.05); }")
        
        equations_container = QWidget()
        self.equations_grid = QGridLayout(equations_container)
        self.equations_grid.setSpacing(8)
        scroll_equations.setWidget(equations_container)
        layout.addWidget(scroll_equations)
        
        # Inicializar la grilla de ecuaciones
        self.update_equations_grid()

        # Parámetros del método
        params_group = QGroupBox("⚙️ Parámetros del Método")
        params_layout = QGridLayout(params_group)
        params_layout.setSpacing(10)

        # Max iteraciones
        params_layout.addWidget(QLabel("Máx. Iteraciones:"), 0, 0)
        self.max_iter_spin = QSpinBox()
        self.max_iter_spin.setRange(1, 10000)
        self.max_iter_spin.setValue(100)
        self.max_iter_spin.setMinimumWidth(120)
        params_layout.addWidget(self.max_iter_spin, 0, 1)

        # Tolerancia
        params_layout.addWidget(QLabel("Tolerancia:"), 1, 0)
        self.tolerance_spin = QDoubleSpinBox()
        self.tolerance_spin.setDecimals(10)
        self.tolerance_spin.setRange(1e-15, 1e-1)
        self.tolerance_spin.setValue(1e-6)
        self.tolerance_spin.setSingleStep(1e-6)
        self.tolerance_spin.setMinimumWidth(120)
        params_layout.addWidget(self.tolerance_spin, 1, 1)

        # Tipo de error
        params_layout.addWidget(QLabel("Tipo de Error:"), 2, 0)
        self.error_type_combo = QComboBox()
        self.error_type_combo.addItems(["Relativo", "Absoluto", "Norma"])
        self.error_type_combo.setMinimumWidth(120)
        params_layout.addWidget(self.error_type_combo, 2, 1)

        layout.addWidget(params_group)

        # Botones
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(10)

        example_btn = QPushButton("📝 Cargar ejemplo")
        example_btn.clicked.connect(self.load_example)
        buttons_layout.addWidget(example_btn)

        clear_btn = QPushButton("🗑️ Limpiar")
        clear_btn.setProperty("class", "secondary")
        clear_btn.clicked.connect(self.clear_inputs)
        buttons_layout.addWidget(clear_btn)

        layout.addLayout(buttons_layout)

        # Botón principal
        calc_btn = QPushButton("🚀 Resolver con Jacobi")
        calc_btn.setFixedHeight(50)
        calc_btn.setStyleSheet("font-size: 16px; font-weight: bold; margin-top: 15px;")
        calc_btn.clicked.connect(self.solve_system)
        layout.addWidget(calc_btn)

        return panel

    def create_info_panel(self):
        """Crea el panel de información"""
        panel = QGroupBox("Información del Método")
        panel.setProperty("class", "card")
        layout = QVBoxLayout(panel)

        info_text = QTextEdit()
        info_text.setReadOnly(True)
        info_text.setHtml("""
        <h3 style='color: #56ccf2;'>🔄 Método de Jacobi</h3>
        <p><b>Descripción:</b><br/>
        Método iterativo que actualiza todas las variables simultáneamente.
        En cada iteración k:</p>
        <code>x<sub>i</sub><sup>(k+1)</sup> = (b<sub>i</sub> - Σa<sub>ij</sub>x<sub>j</sub><sup>(k)</sup>) / a<sub>ii</sub></code>

        <p><b>Requisitos para convergencia:</b></p>
        <ul>
            <li>✓ Matriz <b>diagonalmente dominante</b></li>
            <li>✓ Sin ceros en la diagonal</li>
            <li>✓ |a<sub>ii</sub>| &gt; Σ|a<sub>ij</sub>| (j≠i)</li>
        </ul>

        <p><b>Ventajas:</b></p>
        <ul>
            <li>🔀 Fácilmente paralelizable</li>
            <li>💾 Eficiente en memoria</li>
            <li>🎯 Simple de implementar</li>
            <li>📊 Útil para matrices dispersas</li>
        </ul>

        <p><b>Desventajas:</b></p>
        <ul>
            <li>🐌 Convergencia puede ser lenta</li>
            <li>⚠️ No siempre converge</li>
        </ul>

        <p style='background-color: rgba(86, 204, 242, 0.1); padding: 10px; border-radius: 5px;'>
        <b>💡 Tip:</b> Para garantizar convergencia, asegúrate de que la matriz
        sea diagonalmente dominante.
        </p>
        """)
        info_text.setStyleSheet("border: none; background: transparent;")
        layout.addWidget(info_text)

        return panel

    def create_results_panel(self):
        """Crea el panel de resultados"""
        panel = QGroupBox("Resultados de la Iteración")
        panel.setProperty("class", "card")
        layout = QVBoxLayout(panel)
        layout.setSpacing(20)

        # Estadísticas
        self.stats_layout = QGridLayout()
        self.stats_layout.setSpacing(15)
        layout.addLayout(self.stats_layout)

        # Tabla de solución
        sol_group = QGroupBox("Vector Solución x")
        sol_layout = QVBoxLayout(sol_group)
        self.solution_table = QTableWidget()
        self.solution_table.setMaximumHeight(300)
        sol_layout.addWidget(self.solution_table)
        layout.addWidget(sol_group)

        # Mensaje de convergencia
        self.convergence_label = QLabel()
        self.convergence_label.setWordWrap(True)
        self.convergence_label.setStyleSheet("""
            padding: 15px;
            border-radius: 8px;
            font-weight: bold;
        """)
        layout.addWidget(self.convergence_label)
        
        # Botones para visualizaciones y exportación
        viz_group = QGroupBox("Visualizaciones y Exportación")
        viz_layout = QGridLayout(viz_group)
        viz_layout.setSpacing(10)
        
        # Primera fila de botones
        self.btn_plot_convergence = QPushButton("📊 Gráfica de Convergencia")
        self.btn_plot_convergence.clicked.connect(self.plot_convergence)
        viz_layout.addWidget(self.btn_plot_convergence, 0, 0)
        
        self.btn_plot_variables = QPushButton("📈 Evolución de Variables")
        self.btn_plot_variables.clicked.connect(self.plot_all_variables)
        viz_layout.addWidget(self.btn_plot_variables, 0, 1)
        
        # Segunda fila de botones
        self.btn_plot_trajectory = QPushButton("🎯 Trayectoria 2D/3D")
        self.btn_plot_trajectory.clicked.connect(self.plot_trajectory)
        viz_layout.addWidget(self.btn_plot_trajectory, 1, 0)
        
        self.btn_export_csv = QPushButton("💾 Exportar a CSV")
        self.btn_export_csv.clicked.connect(self.export_to_csv)
        viz_layout.addWidget(self.btn_export_csv, 1, 1)
        
        # Tercera fila de botones
        self.btn_show_table = QPushButton("📋 Ver Tabla Completa")
        self.btn_show_table.clicked.connect(self.show_full_table)
        viz_layout.addWidget(self.btn_show_table, 2, 0)
        
        self.btn_show_steps = QPushButton("🔍 Ver Pasos Detallados")
        self.btn_show_steps.clicked.connect(self.show_detailed_steps)
        viz_layout.addWidget(self.btn_show_steps, 2, 1)
        
        layout.addWidget(viz_group)

        return panel

    def update_equations_grid(self):
        """Actualiza la grilla de ecuaciones según el tamaño del sistema"""
        # Limpiar grilla anterior
        while self.equations_grid.count():
            item = self.equations_grid.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        self.inputs_a = []
        self.inputs_b = []
        self.n = self.size_spin.value()

        # Crear encabezado con nombres de variables
        for j in range(self.n):
            header = QLabel(f"<b>x<sub>{j+1}</sub></b>")
            header.setAlignment(Qt.AlignCenter)
            header.setStyleSheet("color: #56ccf2; font-size: 12px;")
            self.equations_grid.addWidget(header, 0, j*2)

        # Crear entradas tipo "a_ij xj + ... = bi"
        for i in range(self.n):
            row_inputs = []
            
            # Label de la ecuación
            eq_label = QLabel(f"<b>Ec. {i+1}:</b>")
            eq_label.setStyleSheet("color: #56ccf2;")
            self.equations_grid.addWidget(eq_label, i+1, 0)
            
            col_offset = 1
            for j in range(self.n):
                # Input para coeficiente
                coef = QLineEdit("0")
                coef.setFixedWidth(60)
                coef.setAlignment(Qt.AlignCenter)
                coef.setToolTip(f"Coeficiente a[{i+1}][{j+1}]")
                coef.setStyleSheet("""
                    QLineEdit {
                        border: 2px solid #56ccf2;
                        border-radius: 5px;
                        padding: 5px;
                        background-color: white;
                        color: #2c3e50;
                        font-weight: bold;
                    }
                    QLineEdit:focus {
                        border: 2px solid #1dd3b0;
                        background-color: #f0f9ff;
                        color: #2c3e50;
                    }
                """)
                row_inputs.append(coef)
                self.equations_grid.addWidget(coef, i+1, col_offset)
                col_offset += 1

                # Label de variable y operador
                if j < self.n - 1:
                    label = QLabel(f"x<sub>{j+1}</sub> +")
                else:
                    label = QLabel(f"x<sub>{j+1}</sub> =")
                label.setAlignment(Qt.AlignCenter)
                label.setStyleSheet("font-size: 11px;")
                self.equations_grid.addWidget(label, i+1, col_offset)
                col_offset += 1

            # Input para término independiente b
            b_val = QLineEdit("0")
            b_val.setFixedWidth(60)
            b_val.setAlignment(Qt.AlignCenter)
            b_val.setToolTip(f"Término independiente b[{i+1}]")
            b_val.setStyleSheet("""
                QLineEdit {
                    border: 2px solid #7c3aed;
                    border-radius: 5px;
                    padding: 5px;
                    background-color: white;
                    color: #2c3e50;
                    font-weight: bold;
                }
                QLineEdit:focus {
                    border: 2px solid #9b59b6;
                    background-color: #faf5ff;
                    color: #2c3e50;
                }
            """)
            self.equations_grid.addWidget(b_val, i+1, col_offset)
            
            self.inputs_a.append(row_inputs)
            self.inputs_b.append(b_val)

    def parse_matrix(self, text):
        """Parsea matriz desde texto (mantenido para compatibilidad)"""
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
        """Parsea vector desde texto (mantenido para compatibilidad)"""
        try:
            values = text.strip().replace('\n', ' ').split()
            return np.array([float(x) for x in values])
        except Exception as e:
            raise ValueError(f"Error al parsear vector: {str(e)}")

    def load_example(self):
        """Carga ejemplo diagonal dominante 4x4"""
        example_a = [
            [10, -1, 2, 0],
            [-1, 11, -1, 3],
            [2, -1, 10, -1],
            [0, 3, -1, 8]
        ]
        example_b = [6, 25, -11, 15]
        
        # Ajustar tamaño
        self.size_spin.setValue(4)
        
        # Rellenar valores
        for i in range(4):
            for j in range(4):
                self.inputs_a[i][j].setText(str(example_a[i][j]))
            self.inputs_b[i].setText(str(example_b[i]))

    def clear_inputs(self):
        """Limpia los campos de entrada"""
        for row in self.inputs_a:
            for field in row:
                field.setText("0")
        for field in self.inputs_b:
            field.setText("0")
        self.results_panel.setVisible(False)

    def solve_system(self):
        """Resuelve el sistema obteniendo datos de la grilla"""
        try:
            # Obtener matriz A desde los inputs
            A = [[float(self.inputs_a[i][j].text()) for j in range(self.n)] for i in range(self.n)]
            A = np.array(A)
            
            # Obtener vector b desde los inputs
            b = np.array([float(self.inputs_b[i].text()) for i in range(self.n)])

            # Actualizar parámetros del método
            self.method.max_iterations = self.max_iter_spin.value()
            self.method.tolerance = self.tolerance_spin.value()

            error_types = {'Relativo': 'relative', 'Absoluto': 'absolute', 'Norma': 'norm'}
            error_type = error_types[self.error_type_combo.currentText()]

            # Crear thread
            self.calc_thread = CalculationThread(self.method, A, b)
            self.calc_thread.finished.connect(lambda r: self.on_calculation_finished(r, error_type))
            self.calc_thread.start()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error en datos:\n{str(e)}")

    def on_calculation_finished(self, result, error_type):
        """Maneja resultados"""
        if not result['success']:
            QMessageBox.warning(self, "Advertencia", result['message'])
            return

        self.result = result
        self.display_results(result)
        self.results_panel.setVisible(True)

    def display_results(self, result):
        """Muestra resultados"""
        # Limpiar estadísticas
        for i in reversed(range(self.stats_layout.count())):
            self.stats_layout.itemAt(i).widget().setParent(None)

        # Estadísticas
        converged_color = "#27ae60" if result['converged'] else "#eb5757"
        converged_text = "✓ Convergió" if result['converged'] else "✗ No convergió"

        stats = [
            ("🔄 Iteraciones", str(result['iterations']), "#56ccf2"),
            ("📉 Error Final", f"{result['final_error']:.2e}", "#7c3aed"),
            ("⏱️ Tiempo", f"{result['execution_time'] * 1000:.2f} ms", "#1dd3b0"),
            ("Estado", converged_text, converged_color)
        ]

        for i, (label, value, color) in enumerate(stats):
            stat_label = QLabel(f"<b>{label}</b><br/><span style='font-size:18px; color:{color};'>{value}</span>")
            stat_label.setAlignment(Qt.AlignCenter)
            stat_label.setStyleSheet(
                f"background-color: rgba(86, 204, 242, 0.1); padding: 15px; border-radius: 8px; border-left: 4px solid {color};")
            self.stats_layout.addWidget(stat_label, 0, i)

        # Mostrar solución
        x = result['solution']
        self.solution_table.setRowCount(len(x))
        self.solution_table.setColumnCount(1)
        self.solution_table.setHorizontalHeaderLabels(["Valor"])
        self.solution_table.setVerticalHeaderLabels([f"x{i + 1}" for i in range(len(x))])

        for i in range(len(x)):
            item = QTableWidgetItem(f"{x[i]:.8f}")
            item.setTextAlignment(Qt.AlignCenter)
            item.setFont(QFont("Courier New", 11, QFont.Bold))
            self.solution_table.setItem(i, 0, item)

        self.solution_table.resizeColumnsToContents()

        # Mensaje de convergencia
        if result['converged']:
            msg = f"✓ El método convergió exitosamente en {result['iterations']} iteraciones."
            bg_color = "rgba(39, 174, 96, 0.2)"
            border_color = "#27ae60"
        else:
            msg = f"⚠ El método no convergió. Error final: {result['final_error']:.2e}"
            bg_color = "rgba(235, 87, 87, 0.2)"
            border_color = "#eb5757"

        if not result['is_diagonally_dominant']:
            msg += "\n⚠️ La matriz no es diagonalmente dominante."

        self.convergence_label.setText(msg)
        self.convergence_label.setStyleSheet(f"""
            padding: 15px;
            border-radius: 8px;
            background-color: {bg_color};
            border-left: 4px solid {border_color};
        """)
    
    def plot_convergence(self):
        """Muestra la gráfica de convergencia"""
        if self.result is None:
            QMessageBox.warning(self, "Advertencia", "Primero debe resolver un sistema.")
            return
        
        try:
            self.method.plot_convergence()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al generar gráfica:\n{str(e)}")
    
    def plot_all_variables(self):
        """Muestra la gráfica de evolución de todas las variables"""
        if self.result is None:
            QMessageBox.warning(self, "Advertencia", "Primero debe resolver un sistema.")
            return
        
        try:
            self.method.plot_all_variables()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al generar gráfica:\n{str(e)}")
    
    def plot_trajectory(self):
        """Muestra la trayectoria 2D o 3D según el tamaño del sistema"""
        if self.result is None:
            QMessageBox.warning(self, "Advertencia", "Primero debe resolver un sistema.")
            return
        
        try:
            n = self.method.n
            if n == 2:
                self.method.plot_trajectories_2d()
            elif n == 3:
                self.method.plot_trajectories_3d()
            else:
                QMessageBox.information(self, "Información", 
                                      "La visualización de trayectorias solo está disponible para sistemas 2x2 o 3x3.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al generar gráfica:\n{str(e)}")
    
    def export_to_csv(self):
        """Exporta la tabla de iteraciones a CSV"""
        if self.result is None:
            QMessageBox.warning(self, "Advertencia", "Primero debe resolver un sistema.")
            return
        
        try:
            from PySide6.QtWidgets import QFileDialog
            
            filename, _ = QFileDialog.getSaveFileName(
                self,
                "Guardar como CSV",
                "jacobi_iterations.csv",
                "CSV Files (*.csv)"
            )
            
            if filename:
                if self.method.export_table_to_csv(filename):
                    QMessageBox.information(self, "Éxito", 
                                          f"Tabla exportada exitosamente a:\n{filename}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al exportar:\n{str(e)}")
    
    def show_full_table(self):
        """Muestra la tabla completa de iteraciones en consola"""
        if self.result is None:
            QMessageBox.warning(self, "Advertencia", "Primero debe resolver un sistema.")
            return
        
        try:
            # Mostrar en consola
            print("\n" + "="*70)
            print("TABLA COMPLETA DE ITERACIONES")
            print("="*70)
            self.method.print_iteration_table(show_all=True)
            
            # También mostrar en un diálogo
            df = self.method.generate_iteration_table(show_all=True)
            if df is not None:
                from tabulate import tabulate
                table_text = tabulate(df, headers='keys', tablefmt='grid', showindex=False)
                
                # Crear un diálogo con scroll para mostrar la tabla
                dialog = QMessageBox(self)
                dialog.setWindowTitle("Tabla Completa de Iteraciones")
                dialog.setText("La tabla completa se ha impreso en la consola.")
                dialog.setDetailedText(table_text)
                dialog.setIcon(QMessageBox.Information)
                dialog.exec()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al generar tabla:\n{str(e)}")
    
    def show_detailed_steps(self):
        """Muestra los pasos detallados del método"""
        if self.result is None:
            QMessageBox.warning(self, "Advertencia", "Primero debe resolver un sistema.")
            return
        
        try:
            print("\n" + "█"*70)
            print("█" + "  PASOS DETALLADOS DEL MÉTODO DE JACOBI".center(68) + "█")
            print("█"*70)
            
            # Mostrar sistema
            self.method.print_system()
            
            # Mostrar descomposición
            self.method.print_decomposition()
            
            # Mostrar fórmulas
            self.method.print_iteration_formulas()
            
            # Mostrar forma matricial
            self.method.print_matrix_form()
            
            # Mostrar algunas iteraciones en detalle
            print("\n" + "="*70)
            print("MOSTRANDO DETALLES DE ITERACIONES ESPECÍFICAS")
            print("="*70)
            
            # Mostrar las primeras 3 iteraciones
            max_to_show = min(3, len(self.method.iterations_history))
            for k in range(max_to_show):
                self.method.print_detailed_iteration(k)
            
            # Mostrar la última iteración si hay más de 3
            if len(self.method.iterations_history) > 3:
                self.method.print_detailed_iteration(len(self.method.iterations_history) - 1)
            
            print("\n" + "█"*70 + "\n")
            
            QMessageBox.information(self, "Información", 
                                  "Los pasos detallados se han impreso en la consola.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al generar pasos:\n{str(e)}")