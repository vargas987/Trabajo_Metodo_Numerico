"""
Método de Jacobi para resolver sistemas de ecuaciones lineales
Método iterativo que actualiza todas las variables simultáneamente
Incluye graficas, solución paso a paso, y exportación a CSV
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D
import pandas as pd
from tabulate import tabulate
import time
from typing import Tuple, Dict, List
import os


class JacobiMethod:
    """
    Implementación del Método de Jacobi para resolver sistemas de ecuaciones lineales Ax = b
    Con funcionalidades extendidas: gráficas, solución paso a paso, exportación, etc.
    """

    def __init__(self, max_iterations: int = 100, tolerance: float = 1e-6):
        """
        Parámetros:
        -----------
        max_iterations : int, número máximo de iteraciones
        tolerance : float, tolerancia para el criterio de convergencia
        """
        self.max_iterations = max_iterations
        self.tolerance = tolerance
        self.execution_time = 0
        self.iterations_history = []
        self.errors_history = []
        
        # Nuevos atributos para análisis detallado
        self.A = None
        self.b = None
        self.x0 = None
        self.n = 0
        self.solution = None
        self.iterations_count = 0
        self.converged = False
        self.T_j = None
        self.c_j = None
        self.D = None
        self.L = None
        self.U = None

    def is_diagonally_dominant(self, A: np.ndarray) -> Tuple[bool, List[int]]:
        """
        Verifica si la matriz es diagonalmente dominante

        Args:
            A: Matriz a verificar

        Returns:
            Tuple: (es_dominante, filas_no_dominantes)
        """
        n = A.shape[0]
        non_dominant_rows = []

        for i in range(n):
            diagonal = abs(A[i][i])
            sum_off_diagonal = sum(abs(A[i][j]) for j in range(n) if j != i)

            if diagonal <= sum_off_diagonal:
                non_dominant_rows.append(i)

        is_dominant = len(non_dominant_rows) == 0
        return is_dominant, non_dominant_rows

    def validate_matrix(self, A: np.ndarray, b: np.ndarray) -> Tuple[bool, str]:
        """
        Valida la matriz para el método de Jacobi

        Args:
            A: Matriz de coeficientes
            b: Vector de términos independientes

        Returns:
            Tuple: (es_valida, mensaje)
        """
        # Verificar dimensiones
        if A.shape[0] != A.shape[1]:
            return False, "La matriz A debe ser cuadrada"

        if A.shape[0] != b.shape[0]:
            return False, "Las dimensiones de A y b no coinciden"

        # Verificar que no hay ceros en la diagonal
        if np.any(np.diag(A) == 0):
            return False, "La matriz no debe tener ceros en la diagonal"

        # Advertir si no es diagonalmente dominante
        is_dominant, non_dominant = self.is_diagonally_dominant(A)
        if not is_dominant:
            warning = f"Advertencia: La matriz no es diagonalmente dominante (filas: {non_dominant}). "
            warning += "La convergencia no está garantizada."
            return True, warning

        return True, "Matriz válida para el método de Jacobi"

    def iterate(self, A: np.ndarray, b: np.ndarray, x: np.ndarray) -> np.ndarray:
        """
        Realiza una iteración del método de Jacobi

        Args:
            A: Matriz de coeficientes
            b: Vector de términos independientes
            x: Vector de aproximación actual

        Returns:
            x_new: Nuevo vector de aproximación
        """
        n = len(b)
        x_new = np.zeros_like(x, dtype=float)

        for i in range(n):
            # Suma de términos no diagonales
            sum_val = sum(A[i][j] * x[j] for j in range(n) if j != i)

            # Calcular nuevo valor
            x_new[i] = (b[i] - sum_val) / A[i][i]

        return x_new

    def calculate_error(self, x_new: np.ndarray, x_old: np.ndarray,
                       error_type: str = 'relative') -> float:
        """
        Calcula el error entre dos iteraciones

        Args:
            x_new: Vector de la iteración actual
            x_old: Vector de la iteración anterior
            error_type: Tipo de error ('relative', 'absolute', 'norm')

        Returns:
            float: Error calculado
        """
        if error_type == 'relative':
            # Error relativo usando norma infinito
            diff_norm = np.linalg.norm(x_new - x_old, ord=np.inf)
            x_norm = np.linalg.norm(x_new, ord=np.inf)
            return diff_norm / x_norm if x_norm > 1e-10 else diff_norm

        elif error_type == 'absolute':
            # Error absoluto máximo
            return np.max(np.abs(x_new - x_old))

        elif error_type == 'norm':
            # Norma del error
            return np.linalg.norm(x_new - x_old)

        return 0.0
    
    def decompose_matrix(self, A: np.ndarray = None):
        """
        Descompone A = D - L - U
        D: matriz diagonal
        L: matriz triangular inferior estricta
        U: matriz triangular superior estricta
        
        Returns:
            Tuple: (D, L, U)
        """
        if A is None:
            A = self.A
        
        D = np.diag(np.diag(A))
        L = -np.tril(A, -1)
        U = -np.triu(A, 1)
        return D, L, U
    
    def print_system(self):
        """Imprime el sistema de ecuaciones de forma legible"""
        if self.A is None or self.b is None:
            print("No hay sistema cargado")
            return
            
        print("\n" + "="*70)
        print("SISTEMA DE ECUACIONES: Ax = b")
        print("="*70)
        print("\nMatriz A:")
        print(self.A)
        print("\nVector b:")
        print(self.b)
        print("\nAproximación inicial x⁽⁰⁾:")
        print(self.x0)
        print("="*70 + "\n")
    
    def print_decomposition(self):
        """Imprime la descomposición de la matriz A = D - L - U"""
        if self.D is None:
            self.D, self.L, self.U = self.decompose_matrix()
        
        print("\n" + "="*70)
        print("PASO 1: DESCOMPOSICIÓN DE LA MATRIZ A = D - L - U")
        print("="*70)
        
        print("\nMatriz D (diagonal):")
        print(self.D)
        
        print("\nMatriz -L (triangular inferior estricta):")
        print(-self.L)
        
        print("\nMatriz -U (triangular superior estricta):")
        print(-self.U)
        
        print("\nVerificación: D - L - U =")
        print(self.D - self.L - self.U)
        print("="*70 + "\n")
    
    def print_iteration_formulas(self):
        """Imprime las fórmulas de iteración de Jacobi para cada variable"""
        if self.A is None or self.b is None:
            return
            
        print("\n" + "="*70)
        print("PASO 2: FÓRMULAS DE ITERACIÓN DE JACOBI")
        print("="*70)
        print("\nDespejando cada xᵢ de la ecuación i-ésima:\n")
        
        for i in range(self.n):
            formula = f"x{i+1}⁽ᵏ⁾ = (1/{self.A[i,i]:.0f}) * ["
            terms = []
            
            for j in range(self.n):
                if i != j and self.A[i, j] != 0:
                    sign = "-" if self.A[i, j] > 0 else "+"
                    coef = abs(self.A[i, j])
                    if coef == 1:
                        terms.append(f"{sign} x{j+1}⁽ᵏ⁻¹⁾")
                    else:
                        terms.append(f"{sign} {coef:.0f}x{j+1}⁽ᵏ⁻¹⁾")
            
            if self.b[i] != 0:
                if self.b[i] > 0:
                    terms.append(f"+ {self.b[i]:.0f}")
                else:
                    terms.append(f"- {abs(self.b[i]):.0f}")
            
            formula += " ".join(terms) + "]"
            print(f"  {formula}")
        
        print("\n" + "="*70 + "\n")
    
    def print_matrix_form(self):
        """Imprime la forma matricial x⁽ᵏ⁾ = Tⱼx⁽ᵏ⁻¹⁾ + cⱼ"""
        if self.T_j is None or self.c_j is None:
            D, L, U = self.decompose_matrix()
            D_inv = np.linalg.inv(D)
            self.T_j = D_inv @ (L + U)
            self.c_j = D_inv @ self.b
        
        print("\n" + "="*70)
        print("PASO 3: FORMA MATRICIAL x⁽ᵏ⁾ = Tⱼx⁽ᵏ⁻¹⁾ + cⱼ")
        print("="*70)
        
        print("\nMatriz de iteración Tⱼ = D⁻¹(L + U):")
        print(self.T_j)
        
        print("\nVector cⱼ = D⁻¹b:")
        print(self.c_j)
        
        print("\n" + "="*70 + "\n")
    
    def generate_iteration_table(self, show_all=False):
        """
        Genera una tabla con todas las iteraciones
        
        Parámetros:
        -----------
        show_all : bool, si es True muestra todas las iteraciones
        
        Returns:
            DataFrame con la tabla de iteraciones
        """
        if not self.iterations_history:
            return None
        
        history = np.array(self.iterations_history)
        
        # Preparar datos para la tabla
        data = []
        iterations_to_show = len(history) if show_all else min(10, len(history))
        
        for k in range(iterations_to_show):
            row = {'k': k}
            for i in range(self.n):
                row[f'x{i+1}'] = f"{history[k, i]:.8f}"
            
            if k > 0 and k - 1 < len(self.errors_history):
                row['Error Relativo'] = f"{self.errors_history[k-1]:.6e}"
            else:
                row['Error Relativo'] = "-"
            
            data.append(row)
        
        # Si no se muestran todas, agregar la última iteración
        if not show_all and len(history) > 10:
            row = {'k': len(history) - 1}
            for i in range(self.n):
                row[f'x{i+1}'] = f"{history[-1, i]:.8f}"
            row['Error Relativo'] = f"{self.errors_history[-1]:.6e}"
            data.append(row)
        
        df = pd.DataFrame(data)
        return df
    
    def print_iteration_table(self, show_all=False):
        """Imprime la tabla de iteraciones de forma formateada"""
        df = self.generate_iteration_table(show_all)
        if df is not None:
            print("\n" + "="*70)
            print("TABLA DE ITERACIONES")
            print("="*70 + "\n")
            print(tabulate(df, headers='keys', tablefmt='grid', showindex=False))
            
            if not show_all and len(self.iterations_history) > 11:
                print(f"\n... ({len(self.iterations_history) - 11} iteraciones omitidas) ...")
            
            print("\n" + "="*70 + "\n")
    
    def export_table_to_csv(self, filename="jacobi_iterations.csv"):
        """Exporta la tabla de iteraciones a un archivo CSV"""
        df = self.generate_iteration_table(show_all=True)
        if df is not None:
            df.to_csv(filename, index=False)
            print(f"✓ Tabla exportada a: {filename}")
            return True
        return False
    
    def print_detailed_iteration(self, k):
        """Imprime los detalles de una iteración específica"""
        if k >= len(self.iterations_history):
            print(f"Error: La iteración {k} no existe.")
            return
        
        print(f"\n{'='*70}")
        print(f"DETALLE DE LA ITERACIÓN k = {k}")
        print('='*70)
        
        if k == 0:
            print("\nIteración inicial (k=0):")
            print(f"x⁽⁰⁾ = {self.iterations_history[0]}")
        else:
            print(f"\nCalculando x⁽{k}⁾ a partir de x⁽{k-1}⁾:\n")
            x_prev = self.iterations_history[k-1]
            x_curr = self.iterations_history[k]
            
            for i in range(self.n):
                formula = f"x{i+1}⁽{k}⁾ = (1/{self.A[i,i]:.0f}) * ["
                terms = []
                calculation = []
                
                for j in range(self.n):
                    if i != j and self.A[i, j] != 0:
                        sign = "-" if self.A[i, j] > 0 else "+"
                        coef = abs(self.A[i, j])
                        terms.append(f"{sign} {coef:.0f}x{j+1}⁽{k-1}⁾")
                        calculation.append(f"{sign} {coef:.0f}*{x_prev[j]:.6f}")
                
                if self.b[i] != 0:
                    if self.b[i] > 0:
                        terms.append(f"+ {self.b[i]:.0f}")
                        calculation.append(f"+ {self.b[i]:.0f}")
                    else:
                        terms.append(f"- {abs(self.b[i]):.0f}")
                        calculation.append(f"- {abs(self.b[i]):.0f}")
                
                formula += " ".join(terms) + "]"
                calc_str = " ".join(calculation)
                
                print(f"  {formula}")
                print(f"     = (1/{self.A[i,i]:.0f}) * [{calc_str}]")
                print(f"     = {x_curr[i]:.8f}\n")
            
            if k > 0 and k - 1 < len(self.errors_history):
                print(f"Error relativo: {self.errors_history[k-1]:.6e}")
        
        print('='*70 + "\n")

    def solve(self, A: np.ndarray, b: np.ndarray,
             x0: np.ndarray = None, error_type: str = 'relative', 
             verbose: bool = False, show_steps: bool = False) -> Dict:
        """
        Resuelve el sistema Ax = b usando el método de Jacobi

        Args:
            A: Matriz de coeficientes
            b: Vector de términos independientes
            x0: Vector inicial (opcional, por defecto vector de ceros)
            error_type: Tipo de cálculo de error
            verbose: Si True, muestra información detallada
            show_steps: Si True, muestra los pasos del método

        Returns:
            Dict con los resultados del método
        """
        # Guardar datos del sistema
        self.A = np.array(A, dtype=float)
        self.b = np.array(b, dtype=float)
        self.n = len(b)
        
        # Reiniciar historiales
        self.iterations_history = []
        self.errors_history = []
        start_time = time.time()

        # Validar matriz
        is_valid, message = self.validate_matrix(A, b)
        if not is_valid:
            return {
                'success': False,
                'message': message,
                'execution_time': 0
            }

        # Vector inicial
        if x0 is None:
            self.x0 = np.zeros(len(b), dtype=float)
        else:
            self.x0 = np.array(x0, dtype=float)

        x = self.x0.copy()
        self.iterations_history.append(x.copy())
        
        # Mostrar sistema si verbose
        if verbose:
            self.print_system()
        
        # Verificar dominancia diagonal
        is_dominant, _ = self.is_diagonally_dominant(A)
        if verbose:
            print("\n" + "="*70)
            print("VERIFICACIÓN DE CONVERGENCIA")
            print("="*70)
            if is_dominant:
                print("✓ La matriz es DIAGONALMENTE DOMINANTE")
                print("  → Se garantiza la convergencia del método de Jacobi")
            else:
                print("⚠ ADVERTENCIA: La matriz NO es diagonalmente dominante")
                print("  → La convergencia no está garantizada")
            print("="*70 + "\n")
        
        # Mostrar descomposición y fórmulas si show_steps
        if show_steps:
            self.D, self.L, self.U = self.decompose_matrix()
            self.print_decomposition()
            self.print_iteration_formulas()
            self.print_matrix_form()

        # Descomponer matriz para iteración
        D, L, U = self.decompose_matrix()
        D_inv = np.linalg.inv(D)
        T_j = D_inv @ (L + U)
        c_j = D_inv @ self.b
        
        self.T_j = T_j
        self.c_j = c_j

        converged = False
        iteration = 0

        if verbose:
            print("\n" + "="*70)
            print("PROCESO ITERATIVO")
            print("="*70 + "\n")

        try:
            # Proceso iterativo
            for iteration in range(self.max_iterations):
                # Nueva iteración usando matriz de iteración
                x_new = T_j @ x + c_j

                # Calcular error
                error = self.calculate_error(x_new, x, error_type)
                self.errors_history.append(error)
                self.iterations_history.append(x_new.copy())

                # Verificar convergencia
                if error < self.tolerance:
                    converged = True
                    self.converged = True
                    self.iterations_count = iteration + 1
                    self.solution = x_new
                    x = x_new
                    
                    if verbose:
                        print(f"✓ Convergencia alcanzada en la iteración k = {iteration + 1}")
                        print(f"  Criterio: ||x⁽{iteration+1}⁾ - x⁽{iteration}⁾||∞ / ||x⁽{iteration+1}⁾||∞ < {self.tolerance}")
                        print(f"  Valor: {error:.6e} < {self.tolerance}\n")
                    
                    break

                x = x_new

            # Calcular tiempo de ejecución
            self.execution_time = time.time() - start_time
            
            # Si no convergió, guardar última solución
            if not converged:
                self.solution = x
                self.iterations_count = self.max_iterations

            # Calcular error residual
            residual = np.linalg.norm(A @ x - b)

            # Preparar mensaje de resultado
            if converged:
                result_message = f"Convergencia alcanzada en {iteration + 1} iteraciones"
            else:
                result_message = f"No convergió en {self.max_iterations} iteraciones. Error final: {error:.6e}"
                
                if verbose:
                    print(f"\n⚠ NO CONVERGIÓ después de {self.max_iterations} iteraciones")
                    print("="*70)
                    print("\nÚLTIMA APROXIMACIÓN:")
                    for i in range(self.n):
                        print(f"  x{i+1} = {x[i]:.10f}")
                    print(f"\nError relativo final: {error:.6e}")
                    print(f"Tolerancia especificada: {self.tolerance}")

            # Verificar si no es diagonalmente dominante
            if not is_dominant and not converged:
                result_message += " (Matriz no diagonalmente dominante)"
            
            # Mostrar tabla si verbose
            if verbose:
                self.print_iteration_table(show_all=False)
                
                if converged:
                    print("\n" + "="*70)
                    print("SOLUCIÓN FINAL")
                    print("="*70)
                    print(f"\nSolución obtenida en {iteration + 1} iteraciones:")
                    for i in range(self.n):
                        print(f"  x{i+1} = {x[i]:.10f}")
                    print(f"\nError relativo final: {error:.6e}")
                    print(f"Tolerancia especificada: {self.tolerance}")
                    print("="*70 + "\n")

            return {
                'success': True,
                'converged': converged,
                'message': result_message,
                'solution': x,
                'iterations': iteration + 1 if converged else self.max_iterations,
                'final_error': error if (converged or iteration < self.max_iterations) else self.errors_history[-1],
                'residual': residual,
                'execution_time': self.execution_time,
                'iterations_history': np.array(self.iterations_history),
                'errors_history': np.array(self.errors_history),
                'is_diagonally_dominant': is_dominant
            }

        except Exception as e:
            return {
                'success': False,
                'message': f'Error durante el cálculo: {str(e)}',
                'execution_time': time.time() - start_time
            }

    def plot_convergence(self):
        """Grafica la convergencia del método (error vs iteraciones)"""
        if not self.errors_history:
            print("No hay datos para graficar. Ejecute solve() primero.")
            return
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
        
        iterations = range(1, len(self.errors_history) + 1)
        
        # Gráfico 1: Error en escala logarítmica
        ax1.semilogy(iterations, self.errors_history, 'b-o', linewidth=2, markersize=6)
        ax1.axhline(y=self.tolerance, color='r', linestyle='--', linewidth=2, 
                   label=f'Tolerancia = {self.tolerance}')
        ax1.set_xlabel('Iteración (k)', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Error Relativo (escala log)', fontsize=12, fontweight='bold')
        ax1.set_title('Convergencia del Método de Jacobi\n(Escala Logarítmica)', 
                     fontsize=14, fontweight='bold')
        ax1.grid(True, alpha=0.3)
        ax1.legend(fontsize=10)
        
        # Gráfico 2: Error en escala lineal
        ax2.plot(iterations, self.errors_history, 'g-o', linewidth=2, markersize=6)
        ax2.axhline(y=self.tolerance, color='r', linestyle='--', linewidth=2, 
                   label=f'Tolerancia = {self.tolerance}')
        ax2.set_xlabel('Iteración (k)', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Error Relativo', fontsize=12, fontweight='bold')
        ax2.set_title('Convergencia del Método de Jacobi\n(Escala Lineal)', 
                     fontsize=14, fontweight='bold')
        ax2.grid(True, alpha=0.3)
        ax2.legend(fontsize=10)
        
        plt.tight_layout()
        plt.show()
    
    def plot_trajectories_2d(self):
        """Grafica las trayectorias de convergencia para sistemas 2x2"""
        if self.n != 2:
            print("Esta visualización solo está disponible para sistemas 2x2")
            return
        
        history = np.array(self.iterations_history)
        
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Graficar trayectoria
        ax.plot(history[:, 0], history[:, 1], 'b-o', linewidth=2, markersize=8,
               label='Trayectoria de convergencia', alpha=0.7)
        
        # Punto inicial
        ax.plot(history[0, 0], history[0, 1], 'go', markersize=15,
               label=f'Inicio: ({history[0, 0]:.2f}, {history[0, 1]:.2f})', zorder=5)
        
        # Punto final (solución)
        ax.plot(history[-1, 0], history[-1, 1], 'r*', markersize=20,
               label=f'Solución: ({history[-1, 0]:.4f}, {history[-1, 1]:.4f})', zorder=5)
        
        # Agregar números de iteración
        for i in range(0, len(history), max(1, len(history)//10)):
            ax.annotate(f'{i}', (history[i, 0], history[i, 1]),
                       xytext=(5, 5), textcoords='offset points', fontsize=9)
        
        ax.set_xlabel('x₁', fontsize=14, fontweight='bold')
        ax.set_ylabel('x₂', fontsize=14, fontweight='bold')
        ax.set_title('Trayectoria de Convergencia - Método de Jacobi (2D)',
                    fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=11)
        ax.set_aspect('equal', adjustable='box')
        
        plt.tight_layout()
        plt.show()
    
    def plot_trajectories_3d(self):
        """Grafica las trayectorias de convergencia para sistemas 3x3"""
        if self.n != 3:
            print("Esta visualización solo está disponible para sistemas 3x3")
            return
        
        history = np.array(self.iterations_history)
        
        fig = plt.figure(figsize=(12, 9))
        ax = fig.add_subplot(111, projection='3d')
        
        # Graficar trayectoria
        ax.plot(history[:, 0], history[:, 1], history[:, 2],
               'b-o', linewidth=2, markersize=6, label='Trayectoria', alpha=0.7)
        
        # Punto inicial
        ax.scatter(history[0, 0], history[0, 1], history[0, 2],
                  c='green', s=200, marker='o', label='Inicio', zorder=5)
        
        # Punto final (solución)
        ax.scatter(history[-1, 0], history[-1, 1], history[-1, 2],
                  c='red', s=300, marker='*', label='Solución', zorder=5)
        
        ax.set_xlabel('x₁', fontsize=12, fontweight='bold')
        ax.set_ylabel('x₂', fontsize=12, fontweight='bold')
        ax.set_zlabel('x₃', fontsize=12, fontweight='bold')
        ax.set_title('Trayectoria de Convergencia - Método de Jacobi (3D)',
                    fontsize=14, fontweight='bold')
        ax.legend(fontsize=11)
        
        plt.tight_layout()
        plt.show()
    
    def plot_all_variables(self):
        """Grafica la evolución de todas las variables a lo largo de las iteraciones"""
        if not self.iterations_history:
            print("No hay datos para graficar. Ejecute solve() primero.")
            return
        
        history = np.array(self.iterations_history)
        iterations = range(len(history))
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        colors = plt.cm.tab10(np.linspace(0, 1, self.n))
        
        for i in range(self.n):
            ax.plot(iterations, history[:, i], '-o', linewidth=2,
                   markersize=6, label=f'x₍{i+1}₎', color=colors[i])
        
        ax.set_xlabel('Iteración (k)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Valor de las variables', fontsize=12, fontweight='bold')
        ax.set_title('Evolución de las Variables - Método de Jacobi',
                    fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=11)
        
        plt.tight_layout()
        plt.show()

    def get_info(self) -> str:
        """Retorna información sobre el método"""
        return """
        MÉTODO DE JACOBI
        
        Descripción:
        El método de Jacobi es un método iterativo para resolver sistemas de ecuaciones
        lineales. En cada iteración, todas las variables se actualizan simultáneamente
        usando los valores de la iteración anterior.
        
        Fórmula de iteración:
        x_i^(k+1) = (b_i - Σ(a_ij * x_j^(k))) / a_ii,  para j ≠ i
        
        Requisitos para convergencia:
        - La matriz debe ser diagonalmente dominante:
          |a_ii| > Σ|a_ij| para todo i (j ≠ i)
        - No debe haber ceros en la diagonal
        
        Ventajas:
        - Fácil de implementar
        - Fácilmente paralelizable
        - Útil para matrices dispersas grandes
        - No modifica la matriz original
        
        Desventajas:
        - Convergencia puede ser lenta
        - No siempre converge
        - Requiere que la matriz sea diagonalmente dominante
        
        Complejidad por iteración:
        O(n²) operaciones
        
        Aplicaciones:
        - Ecuaciones diferenciales parciales
        - Análisis de circuitos eléctricos
        - Problemas de valores en la frontera
        - Sistemas dispersos grandes
        """