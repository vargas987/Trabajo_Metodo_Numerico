

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QPushButton,
    QTextEdit, QTableWidget, QTableWidgetItem, QGroupBox, QScrollArea,
    QGridLayout, QMessageBox, QSpinBox, QDoubleSpinBox, QComboBox, QLineEdit
)
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QFont
import numpy as np
import os
import sys


CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(CURRENT_DIR)
if ROOT_DIR not in sys.path:
    sys.path.append(ROOT_DIR)

from methods.gauss_seidel import GaussSeidelMethod  
class CalculationThread(QThread):
    """Ejecuta el método en segundo plano para no bloquear la interfaz"""
    finished = Signal(dict)

    def __init__(self, method: GaussSeidelMethod, A: np.ndarray, b: np.ndarray):
        super().__init__()
        self.method = method
        self.A = A
        self.b = b

    def run(self):
        result = self.method.solve(self.A, self.b)
        self.finished.emit(result)



class GaussSeidelPage(QWidget):
    """Interfaz interactiva para el Método de Gauss-Seidel"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.method = GaussSeidelMethod()
        self.result = None
        self.n = 3  
        self.inputs_a = []  
        self.inputs_b = []  
        self.setup_ui()

    
    def setup_ui(self):
        """Crea la interfaz principal con scroll"""
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        container = QWidget()
        main_layout = QVBoxLayout(container)
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(25)

        
        main_layout.addWidget(self.create_header())

        content_layout = QHBoxLayout()
        content_layout.setSpacing(25)
        content_layout.addWidget(self.create_input_panel(), 3)
        content_layout.addWidget(self.create_info_panel(), 2)
        main_layout.addLayout(content_layout)

        
        self.results_panel = self.create_results_panel()
        self.results_panel.setVisible(False)
        main_layout.addWidget(self.results_panel)

        scroll.setWidget(container)
        layout = QVBoxLayout(self)
        layout.addWidget(scroll)

    
    def create_header(self) -> QFrame:
        """Encabezado principal"""
        header = QFrame()
        layout = QVBoxLayout(header)
        layout.setSpacing(10)

        title = QLabel("⚡ Método de Gauss-Seidel")
        title.setStyleSheet("font-size: 32px; color: #7c3aed; font-weight: bold;")
        layout.addWidget(title)

        desc = QLabel("Método iterativo con actualización inmediata de variables.")
        desc.setStyleSheet("font-size: 15px; color: #666;")
        layout.addWidget(desc)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet(
            "background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #7c3aed, stop:1 #56ccf2); max-height: 2px;")
        layout.addWidget(line)

        return header

    def create_input_panel(self) -> QGroupBox:
        """Panel para ingresar datos con interfaz visual editable"""
        panel = QGroupBox("🧮 Entrada de Sistema de Ecuaciones")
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
        scroll_equations.setStyleSheet("QScrollArea { border: 1px solid #7c3aed; border-radius: 5px; background-color: rgba(124, 58, 237, 0.05); }")
        
        equations_container = QWidget()
        self.equations_grid = QGridLayout(equations_container)
        self.equations_grid.setSpacing(8)
        scroll_equations.setWidget(equations_container)
        layout.addWidget(scroll_equations)
        
        # Inicializar la grilla de ecuaciones
        self.update_equations_grid()

        # Parámetros del método
        params_box = QGroupBox("⚙️ Parámetros del Método")
        params_layout = QGridLayout(params_box)

        params_layout.addWidget(QLabel("Máx. Iteraciones:"), 0, 0)
        self.max_iter_spin = QSpinBox()
        self.max_iter_spin.setRange(1, 10000)
        self.max_iter_spin.setValue(100)
        params_layout.addWidget(self.max_iter_spin, 0, 1)

        params_layout.addWidget(QLabel("Tolerancia:"), 1, 0)
        self.tolerance_spin = QDoubleSpinBox()
        self.tolerance_spin.setDecimals(10)
        self.tolerance_spin.setRange(1e-15, 1e-1)
        self.tolerance_spin.setValue(1e-6)
        params_layout.addWidget(self.tolerance_spin, 1, 1)

        params_layout.addWidget(QLabel("Tipo de Error:"), 2, 0)
        self.error_type_combo = QComboBox()
        self.error_type_combo.addItems(["Relativo", "Absoluto", "Norma"])
        params_layout.addWidget(self.error_type_combo, 2, 1)

        layout.addWidget(params_box)

        # Botones inferiores
        btn_layout = QHBoxLayout()
        example_btn = QPushButton("🧾 Cargar Ejemplo")
        example_btn.clicked.connect(self.load_example)
        btn_layout.addWidget(example_btn)

        clear_btn = QPushButton("🗑️ Limpiar")
        clear_btn.clicked.connect(self.clear_inputs)
        btn_layout.addWidget(clear_btn)
        layout.addLayout(btn_layout)

        # Botón principal
        solve_btn = QPushButton("🚀 Resolver con Gauss-Seidel")
        solve_btn.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            padding: 10px;
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #7c3aed, stop:1 #9b59b6);
            color: white;
        """)
        solve_btn.clicked.connect(self.solve_system)
        layout.addWidget(solve_btn)

        return panel

    def create_info_panel(self) -> QGroupBox:
        """Panel explicativo del método"""
        panel = QGroupBox("📘 Información del Método")
        layout = QVBoxLayout(panel)

        info = QTextEdit()
        info.setReadOnly(True)
        info.setHtml("""
        <h3 style='color:#7c3aed;'>⚡ Método de Gauss-Seidel</h3>
        <p><b>Descripción:</b> Mejora del método de Jacobi con actualización inmediata de valores.</p>
        <p><b>Ventajas:</b> Convergencia rápida y bajo uso de memoria.</p>
        <p><b>Requisitos:</b> Matriz diagonalmente dominante y sin ceros en la diagonal.</p>
        <p style='background-color:rgba(124,58,237,0.1);padding:10px;border-radius:5px;'>
        💡 Ideal para sistemas grandes donde Jacobi converge lentamente.</p>
        """)
        info.setStyleSheet("border: none; background: transparent;")
        layout.addWidget(info)

        return panel

    def create_results_panel(self) -> QGroupBox:
        """Panel de visualización de resultados"""
        panel = QGroupBox("📊 Resultados del Cálculo")
        layout = QVBoxLayout(panel)
        layout.setSpacing(20)

        # Estadísticas
        self.stats_layout = QGridLayout()
        self.stats_layout.setSpacing(15)
        layout.addLayout(self.stats_layout)

        # Tabla de solución
        sol_box = QGroupBox("Vector Solución (x)")
        sol_layout = QVBoxLayout(sol_box)
        self.solution_table = QTableWidget()
        self.solution_table.setMaximumHeight(300)
        sol_layout.addWidget(self.solution_table)
        layout.addWidget(sol_box)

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

    # ------------------------------------------------------
    # FUNCIONALIDAD
    # ------------------------------------------------------
    def update_equations_grid(self):
        """Actualiza la grilla de ecuaciones según el tamaño del sistema"""
        
        while self.equations_grid.count():
            item = self.equations_grid.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        self.inputs_a = []
        self.inputs_b = []
        self.n = self.size_spin.value()

       
        for j in range(self.n):
            header = QLabel(f"<b>x<sub>{j+1}</sub></b>")
            header.setAlignment(Qt.AlignCenter)
            header.setStyleSheet("color: #7c3aed; font-size: 12px;")
            self.equations_grid.addWidget(header, 0, j*2)

        
        for i in range(self.n):
            row_inputs = []
            
            
            eq_label = QLabel(f"<b>Ec. {i+1}:</b>")
            eq_label.setStyleSheet("color: #7c3aed;")
            self.equations_grid.addWidget(eq_label, i+1, 0)
            
            col_offset = 1
            for j in range(self.n):
                
                coef = QLineEdit("0")
                coef.setFixedWidth(60)
                coef.setAlignment(Qt.AlignCenter)
                coef.setToolTip(f"Coeficiente a[{i+1}][{j+1}]")
                coef.setStyleSheet("""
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
                row_inputs.append(coef)
                self.equations_grid.addWidget(coef, i+1, col_offset)
                col_offset += 1

                
                if j < self.n - 1:
                    label = QLabel(f"x<sub>{j+1}</sub> +")
                else:
                    label = QLabel(f"x<sub>{j+1}</sub> =")
                label.setAlignment(Qt.AlignCenter)
                label.setStyleSheet("font-size: 11px;")
                self.equations_grid.addWidget(label, i+1, col_offset)
                col_offset += 1

           
            b_val = QLineEdit("0")
            b_val.setFixedWidth(60)
            b_val.setAlignment(Qt.AlignCenter)
            b_val.setToolTip(f"Término independiente b[{i+1}]")
            b_val.setStyleSheet("""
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
        """Carga un sistema de ejemplo 4x4"""
        example_a = [
            [10, -1, 2, 0],
            [-1, 11, -1, 3],
            [2, -1, 10, -1],
            [0, 3, -1, 8]
        ]
        example_b = [6, 25, -11, 15]
        
        
        self.size_spin.setValue(4)
        
       
        for i in range(4):
            for j in range(4):
                self.inputs_a[i][j].setText(str(example_a[i][j]))
            self.inputs_b[i].setText(str(example_b[i]))

    def clear_inputs(self):
        """Limpia campos y oculta resultados"""
        for row in self.inputs_a:
            for field in row:
                field.setText("0")
        for field in self.inputs_b:
            field.setText("0")
        self.results_panel.setVisible(False)

    def solve_system(self):
        """Ejecuta el cálculo en un hilo separado"""
        try:
           
            A = [[float(self.inputs_a[i][j].text()) for j in range(self.n)] for i in range(self.n)]
            A = np.array(A)
            
            b = np.array([float(self.inputs_b[i].text()) for i in range(self.n)])

            self.method.max_iterations = self.max_iter_spin.value()
            self.method.tolerance = self.tolerance_spin.value()

            error_map = {"Relativo": "relative", "Absoluto": "absolute", "Norma": "norm"}
            error_type = error_map[self.error_type_combo.currentText()]

            self.calc_thread = CalculationThread(self.method, A, b)
            self.calc_thread.finished.connect(lambda r: self.on_calculation_finished(r, error_type))
            self.calc_thread.start()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error en los datos:\n{e}")

    def on_calculation_finished(self, result: dict, error_type: str):
        if not result.get("success", False):
            QMessageBox.warning(self, "Advertencia", result.get("message", "Error en el cálculo"))
            return

        self.result = result
        self.display_results(result)
        self.results_panel.setVisible(True)

    def display_results(self, result: dict):
        """Muestra las estadísticas y la solución"""
       
        for i in reversed(range(self.stats_layout.count())):
            widget = self.stats_layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        
        color = "#27ae60" if result["converged"] else "#eb5757"
        text = "✓ Convergió" if result["converged"] else "✗ No convergió"
        stats = [
            ("Iteraciones", str(result["iterations"]), "#7c3aed"),
            ("Error Final", f"{result['final_error']:.2e}", "#9b59b6"),
            ("Tiempo", f"{result['execution_time'] * 1000:.2f} ms", "#1dd3b0"),
            ("Estado", text, color)
        ]

        for i, (label, value, c) in enumerate(stats):
            stat = QLabel(f"<b>{label}</b><br><span style='font-size:18px; color:{c};'>{value}</span>")
            stat.setAlignment(Qt.AlignCenter)
            stat.setStyleSheet(
                f"background-color: rgba(124,58,237,0.1); padding: 15px; border-radius: 8px; border-left: 4px solid {c};")
            self.stats_layout.addWidget(stat, 0, i)

     
        x = result["solution"]
        self.solution_table.setRowCount(len(x))
        self.solution_table.setColumnCount(1)
        self.solution_table.setHorizontalHeaderLabels(["x"])
        for i, val in enumerate(x):
            item = QTableWidgetItem(f"{val:.8f}")
            item.setTextAlignment(Qt.AlignCenter)
            item.setFont(QFont("Courier New", 11, QFont.Bold))
            self.solution_table.setItem(i, 0, item)
        self.solution_table.resizeColumnsToContents()

        if result["converged"]:
            msg = f"✅ El método convergió en {result['iterations']} iteraciones."
            bg = "rgba(39,174,96,0.2)"
            border = "#27ae60"
        else:
            msg = f"⚠ No convergió. Error final: {result['final_error']:.2e}"
            bg = "rgba(235,87,87,0.2)"
            border = "#eb5757"

        if not result.get("is_diagonally_dominant", True):
            msg += "\n⚠️ La matriz no es diagonalmente dominante."

        self.convergence_label.setText(msg)
        self.convergence_label.setStyleSheet(f"""
            padding: 15px;
            border-radius: 8px;
            background-color: {bg};
            border-left: 4px solid {border};
            font-weight: bold;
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
                "gauss_seidel_iterations.csv",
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
           
            print("\n" + "="*70)
            print("TABLA COMPLETA DE ITERACIONES - GAUSS-SEIDEL")
            print("="*70)
            self.method.print_iteration_table(show_all=True)
            
       
            df = self.method.generate_iteration_table(show_all=True)
            if df is not None:
                from tabulate import tabulate
                table_text = tabulate(df, headers='keys', tablefmt='grid', showindex=False)
             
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
            print("█" + "  PASOS DETALLADOS DEL MÉTODO DE GAUSS-SEIDEL".center(68) + "█")
            print("█"*70)
            
        
            self.method.print_system()
            
          
            self.method.print_decomposition()
            
            self.method.print_iteration_formulas()
            
            
            self.method.print_matrix_form()
            
            
            print("\n" + "="*70)
            print("MOSTRANDO DETALLES DE ITERACIONES ESPECÍFICAS")
            print("="*70)
            
        
            max_to_show = min(3, len(self.method.history))
            for k in range(max_to_show):
                self.method.print_detailed_iteration(k)
            
      
            if len(self.method.history) > 3:
                self.method.print_detailed_iteration(len(self.method.history) - 1)
            
            print("\n" + "█"*70 + "\n")
            
            QMessageBox.information(self, "Información", 
                                  "Los pasos detallados se han impreso en la consola.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al generar pasos:\n{str(e)}")
