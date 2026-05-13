"""
Método de Gauss-Seidel para resolver sistemas de ecuaciones lineales
Implementación completa con visualización detallada de pasos y resultados
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import pandas as pd
from tabulate import tabulate
import time


class GaussSeidelMethod:
    """
    Implementación del Método de Gauss-Seidel para resolver sistemas de ecuaciones lineales Ax = b
    Incluye visualización detallada de pasos, tablas y gráficos
    """

    def __init__(self, max_iterations=100, tolerance=1e-6):
        """
        Parámetros:
        -----------
        max_iterations : int, número máximo de iteraciones
        tolerance : float, tolerancia para el criterio de convergencia
        """
        self.max_iterations = max_iterations
        self.tolerance = tolerance
        
        # Variables de estado
        self.A = None
        self.b = None
        self.n = None
        self.x0 = None
        
        # Almacenar resultados
        self.solution = None
        self.iterations_count = 0
        self.history = []
        self.errors = []
        self.converged = False
        self.execution_time = 0
        self.T_g = None
        self.c_g = None
        
        # Para compatibilidad con la interfaz anterior
        self.iterations_history = []
        self.errors_history = []

    def print_system(self):
        """
        Imprime el sistema de ecuaciones de forma legible
        """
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

    def check_diagonal_dominance(self):
        """
        Verifica si la matriz es diagonalmente dominante
        """
        for i in range(self.n):
            diagonal = abs(self.A[i, i])
            sum_off_diagonal = sum(abs(self.A[i, j]) for j in range(self.n) if j != i)
            if diagonal <= sum_off_diagonal:
                return False
        return True

    def decompose_matrix(self):
        """
        Descompone A = D - L - U
        D: matriz diagonal
        L: matriz triangular inferior estricta
        U: matriz triangular superior estricta
        """
        D = np.diag(np.diag(self.A))
        L = -np.tril(self.A, -1)
        U = -np.triu(self.A, 1)
        return D, L, U

    def print_decomposition(self):
        """
        Imprime la descomposición de la matriz A = D - L - U
        """
        D, L, U = self.decompose_matrix()

        print("\n" + "="*70)
        print("PASO 1: DESCOMPOSICIÓN DE LA MATRIZ A = D - L - U")
        print("="*70)

        print("\nMatriz D (diagonal):")
        print(D)

        print("\nMatriz -L (triangular inferior estricta):")
        print(-L)

        print("\nMatriz -U (triangular superior estricta):")
        print(-U)

        print("\nVerificación: D - L - U =")
        print(D - L - U)
        print("="*70 + "\n")

    def print_iteration_formulas(self):
        """
        Imprime las fórmulas de iteración de Gauss-Seidel para cada variable
        """
        print("\n" + "="*70)
        print("PASO 2: FÓRMULAS DE ITERACIÓN DE GAUSS-SEIDEL")
        print("="*70)
        print("\nDespejando cada xᵢ de la ecuación i-ésima:")
        print("(Nota: Se usan los valores ACTUALIZADOS xⱼ⁽ᵏ⁾ para j < i)\n")

        for i in range(self.n):
            formula = f"x{i+1}⁽ᵏ⁾ = (1/{self.A[i,i]:.0f}) * ["
            terms = []

            # Términos con valores actualizados (j < i)
            for j in range(i):
                if self.A[i, j] != 0:
                    sign = "-" if self.A[i, j] > 0 else "+"
                    coef = abs(self.A[i, j])
                    if coef == 1:
                        terms.append(f"{sign} x{j+1}⁽ᵏ⁾")
                    else:
                        terms.append(f"{sign} {coef:.0f}x{j+1}⁽ᵏ⁾")

            # Términos con valores antiguos (j > i)
            for j in range(i+1, self.n):
                if self.A[i, j] != 0:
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
        """
        Imprime la forma matricial x⁽ᵏ⁾ = Tᵍx⁽ᵏ⁻¹⁾ + cᵍ
        """
        D, L, U = self.decompose_matrix()
        D_L_inv = np.linalg.inv(D - L)

        self.T_g = D_L_inv @ U
        self.c_g = D_L_inv @ self.b

        print("\n" + "="*70)
        print("PASO 3: FORMA MATRICIAL x⁽ᵏ⁾ = Tᵍx⁽ᵏ⁻¹⁾ + cᵍ")
        print("="*70)

        print("\nMatriz de iteración Tᵍ = (D - L)⁻¹U:")
        print(self.T_g)

        print("\nVector cᵍ = (D - L)⁻¹b:")
        print(self.c_g)

        print("\n" + "="*70 + "\n")

    def generate_iteration_table(self, show_all=False):
        """
        Genera una tabla con todas las iteraciones
        """
        if not self.history:
            print("No hay datos disponibles. Ejecute solve() primero.")
            return None

        history = np.array(self.history)

        # Preparar datos para la tabla
        data = []
        iterations_to_show = len(history) if show_all else min(10, len(history))

        for k in range(iterations_to_show):
            row = {'k': k}
            for i in range(self.n):
                row[f'x{i+1}'] = f"{history[k, i]:.8f}"

            if k > 0 and k - 1 < len(self.errors):
                row['Error Relativo'] = f"{self.errors[k-1]:.6e}"
            else:
                row['Error Relativo'] = "-"

            data.append(row)

        # Si no se muestran todas, agregar la última iteración
        if not show_all and len(history) > 10:
            row = {'k': len(history) - 1}
            for i in range(self.n):
                row[f'x{i+1}'] = f"{history[-1, i]:.8f}"
            row['Error Relativo'] = f"{self.errors[-1]:.6e}"
            data.append(row)

        df = pd.DataFrame(data)
        return df

    def print_iteration_table(self, show_all=False):
        """
        Imprime la tabla de iteraciones de forma formateada
        """
        df = self.generate_iteration_table(show_all)
        if df is not None:
            print("\n" + "="*70)
            print("TABLA DE ITERACIONES - MÉTODO GAUSS-SEIDEL")
            print("="*70 + "\n")
            print(tabulate(df, headers='keys', tablefmt='grid', showindex=False))

            if not show_all and len(self.history) > 11:
                print(f"\n... ({len(self.history) - 11} iteraciones omitidas) ...")

            print("\n" + "="*70 + "\n")

    def export_table_to_csv(self, filename="gauss_seidel_iterations.csv"):
        """
        Exporta la tabla de iteraciones a un archivo CSV
        """
        df = self.generate_iteration_table(show_all=True)
        if df is not None:
            df.to_csv(filename, index=False)
            print(f"✓ Tabla exportada a: {filename}")
            return True
        return False

    def print_detailed_iteration(self, k):
        """
        Imprime los detalles de una iteración específica
        """
        if k >= len(self.history):
            print(f"Error: La iteración {k} no existe.")
            return

        print(f"\n{'='*70}")
        print(f"DETALLE DE LA ITERACIÓN k = {k} (GAUSS-SEIDEL)")
        print('='*70)

        if k == 0:
            print("\nIteración inicial (k=0):")
            print(f"x⁽⁰⁾ = {self.history[0]}")
        else:
            print(f"\nCalculando x⁽{k}⁾ a partir de x⁽{k-1}⁾:")
            print("(Los valores se actualizan INMEDIATAMENTE después de calcularlos)\n")

            x_prev = self.history[k-1].copy()
            x_curr = self.history[k]
            x_working = x_prev.copy()  # Vector de trabajo que se actualiza

            for i in range(self.n):
                formula = f"x{i+1}⁽{k}⁾ = (1/{self.A[i,i]:.0f}) * ["
                terms = []
                calculation = []

                # Términos con valores ya actualizados (j < i)
                for j in range(i):
                    if self.A[i, j] != 0:
                        sign = "-" if self.A[i, j] > 0 else "+"
                        coef = abs(self.A[i, j])
                        terms.append(f"{sign} {coef:.0f}x{j+1}⁽{k}⁾")
                        calculation.append(f"{sign} {coef:.0f}*{x_working[j]:.6f}")

                # Términos con valores antiguos (j > i)
                for j in range(i+1, self.n):
                    if self.A[i, j] != 0:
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
                print(f"     = {x_curr[i]:.8f}")

                # Actualizar el valor para la siguiente variable
                x_working[i] = x_curr[i]
                print(f"     → Actualizamos inmediatamente x{i+1} = {x_curr[i]:.8f}\n")

            if k > 0 and k - 1 < len(self.errors):
                print(f"Error relativo: {self.errors[k-1]:.6e}")

        print('='*70 + "\n")

    def solve(self, A, b, x0=None, verbose=False, show_steps=False):
        """
        Resuelve el sistema usando el método de Gauss-Seidel
        
        Args:
            A: Matriz de coeficientes
            b: Vector de términos independientes
            x0: Aproximación inicial (opcional)
            verbose: Mostrar información detallada
            show_steps: Mostrar pasos del método
            
        Returns:
            Dict con los resultados
        """
        # Inicializar
        self.A = np.array(A, dtype=float)
        self.b = np.array(b, dtype=float)
        self.n = len(b)
        self.x0 = np.zeros(self.n) if x0 is None else np.array(x0, dtype=float)
        
        # Reiniciar historiales
        self.history = []
        self.errors = []
        self.iterations_history = []
        self.errors_history = []
        
        start_time = time.time()
        
        if verbose:
            self.print_system()

        # Verificar que la diagonal no tenga ceros
        if any(self.A[i, i] == 0 for i in range(self.n)):
            return {
                'success': False,
                'message': "Error: La matriz tiene ceros en la diagonal. No se puede aplicar Gauss-Seidel.",
                'execution_time': 0
            }

        # Verificar dominancia diagonal
        is_diag_dom = self.check_diagonal_dominance()
        if verbose:
            print("\n" + "="*70)
            print("VERIFICACIÓN DE CONVERGENCIA")
            print("="*70)
            if is_diag_dom:
                print("✓ La matriz es DIAGONALMENTE DOMINANTE")
                print("  → Se garantiza la convergencia del método de Gauss-Seidel")
            else:
                print("⚠ ADVERTENCIA: La matriz NO es diagonalmente dominante")
                print("  → La convergencia no está garantizada")
            print("="*70 + "\n")

        # Mostrar descomposición y fórmulas
        if show_steps:
            self.print_decomposition()
            self.print_iteration_formulas()
            self.print_matrix_form()

        # Inicializar
        x = self.x0.copy()
        self.history.append(x.copy())
        self.iterations_history.append(x.copy())

        if verbose:
            print("\n" + "="*70)
            print("PROCESO ITERATIVO - GAUSS-SEIDEL")
            print("="*70)
            print("\nCaracterística clave: Los valores se actualizan INMEDIATAMENTE")
            print("después de ser calculados, usando los valores más recientes.\n")

        # Iteración de Gauss-Seidel
        for k in range(1, self.max_iterations + 1):
            x_old = x.copy()

            # Calcular cada componente usando valores actualizados inmediatamente
            for i in range(self.n):
                if abs(self.A[i, i]) < 1e-10:
                    return {
                        'success': False,
                        'message': f"Error: a[{i+1}][{i+1}] = 0, no se puede dividir",
                        'execution_time': time.time() - start_time
                    }

                # Suma de términos con valores ya actualizados (j < i)
                sum1 = sum(self.A[i, j] * x[j] for j in range(i))

                # Suma de términos con valores antiguos (j > i)
                sum2 = sum(self.A[i, j] * x_old[j] for j in range(i+1, self.n))

                # Actualizar inmediatamente
                x[i] = (self.b[i] - sum1 - sum2) / self.A[i, i]

            # Calcular error relativo
            diff_norm = np.linalg.norm(x - x_old, ord=np.inf)
            x_norm = np.linalg.norm(x, ord=np.inf)

            relative_error = diff_norm / x_norm if x_norm > 1e-10 else diff_norm

            self.history.append(x.copy())
            self.errors.append(relative_error)
            self.iterations_history.append(x.copy())
            self.errors_history.append(relative_error)

            # Criterio de convergencia
            if relative_error < self.tolerance:
                self.converged = True
                self.iterations_count = k
                self.solution = x
                self.execution_time = time.time() - start_time

                if verbose:
                    print(f"✓ Convergencia alcanzada en la iteración k = {k}")
                    print(f"  Criterio: ||x⁽{k}⁾ - x⁽{k-1}⁾||∞ / ||x⁽{k}⁾||∞ < {self.tolerance}")
                    print(f"  Valor: {relative_error:.6e} < {self.tolerance}\n")
                    
                    self.print_iteration_table(show_all=False)
                    
                    print("\n" + "="*70)
                    print("SOLUCIÓN FINAL")
                    print("="*70)
                    print(f"\nSolución obtenida en {k} iteraciones:")
                    for i in range(self.n):
                        print(f"  x{i+1} = {x[i]:.10f}")
                    print(f"\nError relativo final: {relative_error:.6e}")
                    print(f"Tolerancia especificada: {self.tolerance}")
                    print("="*70 + "\n")

                return {
                    'success': True,
                    'converged': True,
                    'message': f'Convergencia alcanzada en {k} iteraciones',
                    'solution': x,
                    'iterations': k,
                    'final_error': relative_error,
                    'residual': np.linalg.norm(self.A @ x - self.b),
                    'execution_time': self.execution_time,
                    'iterations_history': np.array(self.iterations_history),
                    'errors_history': np.array(self.errors_history),
                    'is_diagonally_dominant': is_diag_dom
                }

        # No convergió
        self.solution = x
        self.iterations_count = self.max_iterations
        self.execution_time = time.time() - start_time

        if verbose:
            self.print_iteration_table(show_all=False)

            print("\n" + "="*70)
            print(f"⚠ NO CONVERGIÓ después de {self.max_iterations} iteraciones")
            print("="*70)
            print("\nÚLTIMA APROXIMACIÓN:")
            for i in range(self.n):
                print(f"  x{i+1} = {x[i]:.10f}")
            print(f"\nError relativo final: {relative_error:.6e}")
            print(f"Tolerancia especificada: {self.tolerance}")
            print("\nSugerencias:")
            print("  - Aumente el número máximo de iteraciones")
            print("  - Verifique que la matriz sea diagonalmente dominante")
            print("  - El método Gauss-Seidel converge más rápido que Jacobi")
            print("="*70 + "\n")

        return {
            'success': True,
            'converged': False,
            'message': f'No convergió en {self.max_iterations} iteraciones',
            'solution': x,
            'iterations': self.max_iterations,
            'final_error': relative_error,
            'residual': np.linalg.norm(self.A @ x - self.b),
            'execution_time': self.execution_time,
            'iterations_history': np.array(self.iterations_history),
            'errors_history': np.array(self.errors_history),
            'is_diagonally_dominant': is_diag_dom
        }

    def plot_convergence(self):
        """
        Grafica la convergencia del método (error vs iteraciones)
        """
        if not self.errors:
            print("No hay datos para graficar. Ejecute solve() primero.")
            return

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

        iterations = range(1, len(self.errors) + 1)

        # Gráfico 1: Error en escala logarítmica
        ax1.semilogy(iterations, self.errors, 'b-o', linewidth=2, markersize=6)
        ax1.axhline(y=self.tolerance, color='r', linestyle='--', linewidth=2, label=f'Tolerancia = {self.tolerance}')
        ax1.set_xlabel('Iteración (k)', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Error Relativo (escala log)', fontsize=12, fontweight='bold')
        ax1.set_title('Convergencia del Método de Gauss-Seidel\n(Escala Logarítmica)',
                     fontsize=14, fontweight='bold')
        ax1.grid(True, alpha=0.3)
        ax1.legend(fontsize=10)

        # Gráfico 2: Error en escala lineal
        ax2.plot(iterations, self.errors, 'g-o', linewidth=2, markersize=6)
        ax2.axhline(y=self.tolerance, color='r', linestyle='--', linewidth=2, label=f'Tolerancia = {self.tolerance}')
        ax2.set_xlabel('Iteración (k)', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Error Relativo', fontsize=12, fontweight='bold')
        ax2.set_title('Convergencia del Método de Gauss-Seidel\n(Escala Lineal)',
                     fontsize=14, fontweight='bold')
        ax2.grid(True, alpha=0.3)
        ax2.legend(fontsize=10)

        plt.tight_layout()
        plt.show()

    def plot_trajectories_2d(self):
        """
        Grafica las trayectorias de convergencia para sistemas 2x2
        """
        if self.n != 2:
            print("Esta visualización solo está disponible para sistemas 2x2")
            return

        history = np.array(self.history)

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
        ax.set_title('Trayectoria de Convergencia - Método de Gauss-Seidel (2D)',
                    fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=11)
        ax.set_aspect('equal', adjustable='box')

        plt.tight_layout()
        plt.show()

    def plot_trajectories_3d(self):
        """
        Grafica las trayectorias de convergencia para sistemas 3x3
        """
        if self.n != 3:
            print("Esta visualización solo está disponible para sistemas 3x3")
            return

        history = np.array(self.history)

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
        ax.set_title('Trayectoria de Convergencia - Método de Gauss-Seidel (3D)',
                    fontsize=14, fontweight='bold')
        ax.legend(fontsize=11)

        plt.tight_layout()
        plt.show()

    def plot_all_variables(self):
        """
        Grafica la evolución de todas las variables a lo largo de las iteraciones
        """
        if not self.history:
            print("No hay datos para graficar. Ejecute solve() primero.")
            return

        history = np.array(self.history)
        iterations = range(len(history))

        fig, ax = plt.subplots(figsize=(12, 6))

        colors = plt.cm.tab10(np.linspace(0, 1, self.n))

        for i in range(self.n):
            ax.plot(iterations, history[:, i], '-o', linewidth=2,
                   markersize=6, label=f'x₍{i+1}₎', color=colors[i])

        ax.set_xlabel('Iteración (k)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Valor de las variables', fontsize=12, fontweight='bold')
        ax.set_title('Evolución de las Variables - Método de Gauss-Seidel',
                    fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=11)

        plt.tight_layout()
        plt.show()
