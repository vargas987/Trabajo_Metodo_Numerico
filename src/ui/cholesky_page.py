"""
📘 Página de interfaz para el Método de Cholesky
-------------------------------------------------
Incluye entrada de datos, visualización y exportación de resultados.
Parte del Sistema Interactivo de Métodos Numéricos.
"""

import os
import sys

import numpy as np
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QPushButton,
    QTextEdit, QTableWidget, QTableWidgetItem, QGroupBox, QScrollArea,
    QGridLayout, QMessageBox, QFileDialog, QLineEdit, QSpinBox
)

# Agregar el directorio methods al path dinámicamente
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(CURRENT_DIR)
if ROOT_DIR not in sys.path:
    sys.path.append(ROOT_DIR)

from methods.cholesky import CholeskyMethod


# ==========================================================
# THREAD DE CÁLCULO
# ==========================================================
class CalculationThread(QThread):
    """Ejecuta el cálculo en un hilo separado para no bloquear la interfaz"""
    finished = Signal(dict)

    def __init__(self, method: CholeskyMethod, A: np.ndarray, b: np.ndarray):
        super().__init__()
        self.method = method
        self.A = A
        self.b = b

    def run(self):
        """Ejecuta el cálculo y emite la señal con los resultados"""
        result = self.method.solve(self.A, self.b)
        self.finished.emit(result)


# ==========================================================
# CLASE PRINCIPAL DE LA PÁGINA
# ==========================================================
class CholeskyPage(QWidget):
    """Interfaz visual para el Método de Cholesky"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.method = CholeskyMethod()
        self.result = None
        self.n = 3  # tamaño inicial del sistema
        self.inputs_a = []  # Matriz de inputs para coeficientes
        self.inputs_b = []  # Lista de inputs para vector b
        self.setup_ui()

    # ------------------------------------------------------
    # CONFIGURACIÓN DE LA INTERFAZ
    # ------------------------------------------------------
    def setup_ui(self):
        """Crea la interfaz principal"""
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        container = QWidget()
        main_layout = QVBoxLayout(container)
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(25)

        # Secciones principales
        main_layout.addWidget(self.create_header())

        content_layout = QHBoxLayout()
        content_layout.setSpacing(25)
        content_layout.addWidget(self.create_input_panel(), 3)
        content_layout.addWidget(self.create_info_panel(), 2)
        main_layout.addLayout(content_layout)

        # Panel de resultados (oculto por defecto)
        self.results_panel = self.create_results_panel()
        self.results_panel.setVisible(False)
        main_layout.addWidget(self.results_panel)

        scroll.setWidget(container)
        layout = QVBoxLayout(self)
        layout.addWidget(scroll)

    # ------------------------------------------------------
    # COMPONENTES DE LA UI
    # ------------------------------------------------------
    def create_header(self) -> QFrame:
        """Encabezado principal"""
        header = QFrame()
        layout = QVBoxLayout(header)

        title = QLabel("📐 Método de Cholesky")
        title.setStyleSheet("font-size: 32px; color: #1dd3b0; font-weight: bold;")
        layout.addWidget(title)

        desc = QLabel("Factorización de matrices simétricas y definidas positivas")
        desc.setStyleSheet("font-size: 15px; color: #666;")
        layout.addWidget(desc)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("background-color: #1dd3b0; max-height: 2px;")
        layout.addWidget(line)

        return header

    def create_input_panel(self) -> QGroupBox:
        """Panel de entrada con interfaz visual editable"""
        panel = QGroupBox("🧮 Entrada de Sistema de Ecuaciones")
        layout = QVBoxLayout(panel)
        layout.setSpacing(15)

        # Información sobre el método
        info = QLabel(
            "⚠️ La matriz A debe ser simétrica y definida positiva.\n"
            "Ingrese los coeficientes del sistema Ax = b"
        )
        info.setWordWrap(True)
        info.setStyleSheet("""
            background-color: rgba(29, 211, 176, 0.08);
            padding: 10px;
            border-left: 3px solid #1dd3b0;
            border-radius: 5px;
        """)
        layout.addWidget(info)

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
        scroll_equations.setStyleSheet("QScrollArea { border: 1px solid #1dd3b0; border-radius: 5px; background-color: rgba(29, 211, 176, 0.05); }")
        
        equations_container = QWidget()
        self.equations_grid = QGridLayout(equations_container)
        self.equations_grid.setSpacing(8)
        scroll_equations.setWidget(equations_container)
        layout.addWidget(scroll_equations)
        
        # Inicializar la grilla de ecuaciones
        self.update_equations_grid()

        # Botones
        btns = QHBoxLayout()
        
        example_btn = QPushButton("🧾 Cargar ejemplo")
        example_btn.clicked.connect(self.load_example)
        btns.addWidget(example_btn)
        
        clear_btn = QPushButton("🗑️ Limpiar")
        clear_btn.clicked.connect(self.clear_inputs)
        btns.addWidget(clear_btn)
        
        layout.addLayout(btns)

        solve_btn = QPushButton("🚀 Resolver Sistema")
        solve_btn.setFixedHeight(50)
        solve_btn.setStyleSheet("font-size: 16px; font-weight: bold; padding: 10px;")
        solve_btn.clicked.connect(self.solve_system)
        layout.addWidget(solve_btn)

        return panel

    def create_info_panel(self) -> QGroupBox:
        """Panel informativo del método"""
        panel = QGroupBox("📘 Información del Método")
        layout = QVBoxLayout(panel)

        info = QTextEdit()
        info.setReadOnly(True)
        info.setHtml("""
        <h3 style='color:#1dd3b0;'>Cholesky</h3>
        <p>Descompone <b>A</b> en <b>L × L<sup>T</sup></b> (matriz triangular inferior).</p>
        <ul>
            <li>✅ A debe ser simétrica</li>
            <li>✅ A debe ser definida positiva</li>
            <li>⚡ Método directo y eficiente</li>
        </ul>
        <p><b>Complejidad:</b> O(n³/3)</p>
        """)
        layout.addWidget(info)
        return panel

    def create_results_panel(self) -> QGroupBox:
        """Panel donde se muestran los resultados"""
        panel = QGroupBox("📊 Resultados")
        layout = QVBoxLayout(panel)
        layout.setSpacing(20)

        # Estadísticas
        self.stats_layout = QGridLayout()
        self.stats_layout.setSpacing(15)
        layout.addLayout(self.stats_layout)

        # Tablas
        tables_group = QGroupBox("Matrices y Solución")
        table_layout = QHBoxLayout(tables_group)
        
        # Tabla L
        l_box = QGroupBox("Matriz L (Triangular Inferior)")
        l_layout = QVBoxLayout(l_box)
        self.l_table = QTableWidget()
        self.l_table.setMaximumHeight(300)
        l_layout.addWidget(self.l_table)
        table_layout.addWidget(l_box)
        
        # Tabla solución
        sol_box = QGroupBox("Vector Solución (x)")
        sol_layout = QVBoxLayout(sol_box)
        self.solution_table = QTableWidget()
        self.solution_table.setMaximumHeight(300)
        sol_layout.addWidget(self.solution_table)
        table_layout.addWidget(sol_box)
        
        layout.addWidget(tables_group)

        # Mensaje de resultado
        self.result_label = QLabel()
        self.result_label.setWordWrap(True)
        self.result_label.setStyleSheet("""
            padding: 15px;
            border-radius: 8px;
            font-weight: bold;
        """)
        layout.addWidget(self.result_label)

        # Botones de visualización y exportación
        viz_group = QGroupBox("Visualizaciones y Exportación")
        viz_layout = QGridLayout(viz_group)
        viz_layout.setSpacing(10)
        
        # Primera fila
        self.btn_plot_matrices = QPushButton("📊 Visualizar Matrices A, L, Lᵀ")
        self.btn_plot_matrices.clicked.connect(self.plot_matrices)
        viz_layout.addWidget(self.btn_plot_matrices, 0, 0)
        
        self.btn_plot_structure = QPushButton("🔷 Estructura de Matrices")
        self.btn_plot_structure.clicked.connect(self.plot_structure)
        viz_layout.addWidget(self.btn_plot_structure, 0, 1)
        
        # Segunda fila
        self.btn_plot_verification = QPushButton("✅ Verificación de Solución")
        self.btn_plot_verification.clicked.connect(self.plot_verification)
        viz_layout.addWidget(self.btn_plot_verification, 1, 0)
        
        self.btn_export_results = QPushButton("💾 Exportar Resultados")
        self.btn_export_results.clicked.connect(self.export_results)
        viz_layout.addWidget(self.btn_export_results, 1, 1)
        
        # Tercera fila
        self.btn_show_table = QPushButton("📋 Ver Tabla de Factorización")
        self.btn_show_table.clicked.connect(self.show_factorization_table)
        viz_layout.addWidget(self.btn_show_table, 2, 0)
        
        self.btn_show_steps = QPushButton("🔍 Ver Pasos Detallados")
        self.btn_show_steps.clicked.connect(self.show_detailed_steps)
        viz_layout.addWidget(self.btn_show_steps, 2, 1)
        
        layout.addWidget(viz_group)

        return panel

    # ------------------------------------------------------
    # LÓGICA DE CÁLCULO Y VISUALIZACIÓN
    # ------------------------------------------------------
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
            header.setStyleSheet("color: #1dd3b0; font-size: 12px;")
            self.equations_grid.addWidget(header, 0, j*2)

        # Crear entradas tipo "a_ij xj + ... = bi"
        for i in range(self.n):
            row_inputs = []
            
            # Label de la ecuación
            eq_label = QLabel(f"<b>Ec. {i+1}:</b>")
            eq_label.setStyleSheet("color: #1dd3b0;")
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
                        border: 2px solid #1dd3b0;
                        border-radius: 5px;
                        padding: 5px;
                        background-color: white;
                        color: #2c3e50;
                        font-weight: bold;
                    }
                    QLineEdit:focus {
                        border: 2px solid #56ccf2;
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

    def parse_matrix(self, text: str) -> np.ndarray:
        """Parsea matriz desde texto (mantenido para compatibilidad)"""
        lines = [line.strip() for line in text.strip().split('\n') if line.strip()]
        return np.array([[float(x) for x in line.split()] for line in lines])

    def parse_vector(self, text: str) -> np.ndarray:
        """Parsea vector desde texto (mantenido para compatibilidad)"""
        values = text.strip().replace('\n', ' ').split()
        return np.array([float(x) for x in values])

    def load_example(self):
        """Carga un sistema de ejemplo 3x3 simétrico y definido positivo"""
        example_a = [
            [4, 1, 2],
            [1, 5, 1],
            [2, 1, 3]
        ]
        example_b = [8, 10, 14]
        
        # Ajustar tamaño
        self.size_spin.setValue(3)
        
        # Rellenar valores
        for i in range(3):
            for j in range(3):
                self.inputs_a[i][j].setText(str(example_a[i][j]))
            self.inputs_b[i].setText(str(example_b[i]))

    def clear_inputs(self):
        """Limpia todos los campos de entrada"""
        for row in self.inputs_a:
            for field in row:
                field.setText("0")
        for field in self.inputs_b:
            field.setText("0")
        if hasattr(self, 'results_panel'):
            self.results_panel.setVisible(False)

    def load_from_file(self):
        """Carga datos desde un archivo de texto"""
        filename, _ = QFileDialog.getOpenFileName(self, "Abrir archivo", "", "Text Files (*.txt)")
        if filename:
            try:
                with open(filename, 'r') as file:
                    content = file.read()
                    # Parsear el archivo y llenar los campos
                    A = self.parse_matrix(content.split('\n\n')[0] if '\n\n' in content else content)
                    
                    if A.shape[0] != A.shape[1]:
                        QMessageBox.warning(self, "Error", "La matriz debe ser cuadrada")
                        return
                    
                    # Ajustar tamaño
                    self.size_spin.setValue(A.shape[0])
                    
                    # Rellenar valores
                    for i in range(A.shape[0]):
                        for j in range(A.shape[1]):
                            self.inputs_a[i][j].setText(str(A[i, j]))
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Error al cargar archivo:\n{str(e)}")

    def solve_system(self):
        """Resuelve el sistema obteniendo datos de la grilla"""
        try:
            # Obtener matriz A desde los inputs
            A = [[float(self.inputs_a[i][j].text()) for j in range(self.n)] for i in range(self.n)]
            A = np.array(A)
            
            # Obtener vector b desde los inputs
            b = np.array([float(self.inputs_b[i].text()) for i in range(self.n)])

            self.calc_thread = CalculationThread(self.method, A, b)
            self.calc_thread.finished.connect(self.on_calculation_finished)
            self.calc_thread.start()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error en los datos: {e}")

    def on_calculation_finished(self, result: dict):
        if not result.get("success", False):
            QMessageBox.warning(self, "Advertencia", result.get("message", "Error en el cálculo"))
            return

        self.result = result
        self.display_results(result)
        self.results_panel.setVisible(True)

    def display_results(self, result: dict):
        """Actualiza tablas con resultados"""
        # Limpiar estadísticas previas
        for i in reversed(range(self.stats_layout.count())):
            widget = self.stats_layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        # Estadísticas
        stats = [
            ("✓ Factorización", "Exitosa", "#27ae60"),
            ("⏱️ Tiempo", f"{result['execution_time'] * 1000:.2f} ms", "#1dd3b0"),
            ("📊 Residuo", f"{result['residual']:.2e}", "#7c3aed"),
            ("✅ Método", "Cholesky", "#56ccf2")
        ]

        for i, (label, value, color) in enumerate(stats):
            stat = QLabel(f"<b>{label}</b><br><span style='font-size:18px; color:{color};'>{value}</span>")
            stat.setAlignment(Qt.AlignCenter)
            stat.setStyleSheet(
                f"background-color: rgba(29,211,176,0.1); padding: 15px; border-radius: 8px; border-left: 4px solid {color};")
            self.stats_layout.addWidget(stat, 0, i)

        L = result["L_matrix"]
        x = result["solution"]

        # Matriz L
        self.l_table.setRowCount(L.shape[0])
        self.l_table.setColumnCount(L.shape[1])
        self.l_table.setHorizontalHeaderLabels([f"Col {j+1}" for j in range(L.shape[1])])
        self.l_table.setVerticalHeaderLabels([f"Fila {i+1}" for i in range(L.shape[0])])
        for i in range(L.shape[0]):
            for j in range(L.shape[1]):
                item = QTableWidgetItem(f"{L[i,j]:.6f}")
                item.setTextAlignment(Qt.AlignCenter)
                if i >= j:  # Solo triangular inferior
                    item.setFont(QFont("Courier New", 10, QFont.Bold))
                self.l_table.setItem(i, j, item)
        self.l_table.resizeColumnsToContents()

        # Vector solución
        self.solution_table.setRowCount(len(x))
        self.solution_table.setColumnCount(1)
        self.solution_table.setHorizontalHeaderLabels(["Valor"])
        self.solution_table.setVerticalHeaderLabels([f"x{i+1}" for i in range(len(x))])
        for i, val in enumerate(x):
            item = QTableWidgetItem(f"{val:.8f}")
            item.setTextAlignment(Qt.AlignCenter)
            item.setFont(QFont("Courier New", 11, QFont.Bold))
            self.solution_table.setItem(i, 0, item)
        self.solution_table.resizeColumnsToContents()

        # Mensaje de resultado
        msg = f"✓ Factorización de Cholesky completada exitosamente.\n"
        msg += f"✓ La matriz es simétrica y definida positiva.\n"
        msg += f"Residuo: ||b - Ax||₂ = {result['residual']:.2e}"
        
        self.result_label.setText(msg)
        self.result_label.setStyleSheet("""
            padding: 15px;
            border-radius: 8px;
            background-color: rgba(39,174,96,0.2);
            border-left: 4px solid #27ae60;
            font-weight: bold;
        """)
    
    def plot_matrices(self):
        """Visualiza las matrices A, L y Lᵀ"""
        if self.result is None:
            QMessageBox.warning(self, "Advertencia", "Primero debe resolver un sistema.")
            return
        
        try:
            self.method.plot_matrices()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al generar gráfica:\n{str(e)}")
    
    def plot_structure(self):
        """Visualiza la estructura de las matrices"""
        if self.result is None:
            QMessageBox.warning(self, "Advertencia", "Primero debe resolver un sistema.")
            return
        
        try:
            self.method.plot_structure()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al generar gráfica:\n{str(e)}")
    
    def plot_verification(self):
        """Visualiza la verificación de la solución"""
        if self.result is None:
            QMessageBox.warning(self, "Advertencia", "Primero debe resolver un sistema.")
            return
        
        try:
            self.method.plot_solution_verification()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al generar gráfica:\n{str(e)}")
    
    def export_results(self):
        """Exporta los resultados a CSV"""
        if self.result is None:
            QMessageBox.warning(self, "Advertencia", "Primero debe resolver un sistema.")
            return
        
        try:
            from PySide6.QtWidgets import QFileDialog
            
            filename, _ = QFileDialog.getSaveFileName(
                self,
                "Guardar como",
                "cholesky_results",
                "CSV Files (*.csv)"
            )
            
            if filename:
                # Remover extensión si existe
                if filename.endswith('.csv'):
                    filename = filename[:-4]
                
                # Exportar factorización y matrices
                if self.method.export_results(filename):
                    self.method.export_matrices(filename)
                    QMessageBox.information(self, "Éxito", 
                                          f"Resultados exportados exitosamente:\n"
                                          f"- {filename}_factorization.csv\n"
                                          f"- {filename}_L.csv\n"
                                          f"- {filename}_solution.csv")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al exportar:\n{str(e)}")
    
    def show_factorization_table(self):
        """Muestra la tabla de factorización en consola"""
        if self.result is None:
            QMessageBox.warning(self, "Advertencia", "Primero debe resolver un sistema.")
            return
        
        try:
            # Mostrar en consola
            print("\n" + "="*70)
            print("TABLA DE FACTORIZACIÓN DE CHOLESKY")
            print("="*70)
            self.method.print_factorization_table()
            
            # También mostrar en un diálogo
            df = self.method.generate_factorization_table()
            if df is not None:
                from tabulate import tabulate
                table_text = tabulate(df, headers='keys', tablefmt='grid', showindex=False)
                
                dialog = QMessageBox(self)
                dialog.setWindowTitle("Tabla de Factorización")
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
            print("█" + "  PASOS DETALLADOS DEL MÉTODO DE CHOLESKY".center(68) + "█")
            print("█"*70)
            
            # Mostrar sistema
            self.method.print_system()
            
            # Mostrar propiedades
            self.method.print_matrix_properties()
            
            # Mostrar factorización
            print("\n" + "="*70)
            print("FACTORIZACIÓN DETALLADA")
            print("="*70)
            self.method.cholesky_factorization(verbose=True)
            
            # Mostrar sustituciones
            self.method.forward_substitution(verbose=True)
            self.method.backward_substitution(verbose=True)
            
            # Verificación
            residual = self.method.b - self.method.A @ self.method.x
            print("\n" + "="*70)
            print("VERIFICACIÓN FINAL")
            print("="*70)
            print(f"\nNorma del residuo: ||b - Ax||∞ = {np.linalg.norm(residual, ord=np.inf):.2e}")
            print(f"Error de reconstrucción: ||A - LLᵀ||∞ = {np.linalg.norm(self.method.A - self.method.L @ self.method.L.T, ord=np.inf):.2e}")
            
            print("\n" + "█"*70 + "\n")
            
            QMessageBox.information(self, "Información", 
                                  "Los pasos detallados se han impreso en la consola.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al generar pasos:\n{str(e)}")
