
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import pandas as pd
from tabulate import tabulate
import seaborn as sns
import time

class CholeskyMethod:
  
    
    def __init__(self):
    
        self.A = None
        self.b = None
        self.n = None
        
        self.L = None
        self.y = None
        self.x = None
        self.execution_time = 0
        self.steps_L = []  
        self.steps_forward = []  
        self.steps_backward = []  
        
    def print_system(self):
       
        print("\n" + "="*70)
        print("SISTEMA DE ECUACIONES: Ax = b")
        print("="*70)
        print("\nMatriz A (debe ser simétrica y definida positiva):")
        print(self.A)
        print("\nVector b:")
        print(self.b)
        print("="*70 + "\n")
    
    def check_symmetric(self):
       
        return np.allclose(self.A, self.A.T)
    
    def check_positive_definite(self):
      
        try:
            eigenvalues = np.linalg.eigvals(self.A)
            return np.all(eigenvalues > 0)
        except:
            return False
    
    def check_leading_principal_minors(self):
      
        minors = []
        for i in range(1, self.n + 1):
            minor = np.linalg.det(self.A[:i, :i])
            minors.append((i, minor))
            if minor <= 0:
                return False, minors
        return True, minors
    
    def print_matrix_properties(self):
        """
        Imprime las propiedades de la matriz
        """
        print("\n" + "="*70)
        print("VERIFICACIÓN DE PROPIEDADES DE LA MATRIZ")
        print("="*70)
        
       
        is_symmetric = self.check_symmetric()
        print(f"\n1. ¿Es simétrica? (A = Aᵀ)")
        if is_symmetric:
            print("   ✓ SÍ - La matriz es simétrica")
        else:
            print("   ✗ NO - La matriz NO es simétrica")
            print("   ⚠ ADVERTENCIA: El método de Cholesky requiere matriz simétrica")
        
        is_positive_def = self.check_positive_definite()
        print(f"\n2. ¿Es definida positiva? (todos los valores propios > 0)")
        if is_positive_def:
            eigenvalues = np.linalg.eigvals(self.A)
            print("   ✓ SÍ - La matriz es definida positiva")
            print(f"   Valores propios: {eigenvalues}")
        else:
            print("   ✗ NO - La matriz NO es definida positiva")
            print("   ⚠ ADVERTENCIA: El método de Cholesky requiere matriz definida positiva")
       
        all_positive, minors = self.check_leading_principal_minors()
        print(f"\n3. Menores principales determinantes:")
        for size, det_value in minors:
            status = "✓" if det_value > 0 else "✗"
            print(f"   {status} det(A[1:{size}, 1:{size}]) = {det_value:.6f}")
        
        if all_positive:
            print("\n   ✓ Todos los menores principales son positivos")
        else:
            print("\n   ✗ Algunos menores principales NO son positivos")
        
       
        print("\n" + "-"*70)
        if is_symmetric and is_positive_def:
            print("✓ CONCLUSIÓN: La matriz cumple todas las condiciones")
            print("  → Se puede aplicar el método de Cholesky")
        else:
            print("✗ CONCLUSIÓN: La matriz NO cumple todas las condiciones")
            print("  → NO se puede aplicar el método de Cholesky de forma confiable")
        print("="*70 + "\n")
        
        return is_symmetric and is_positive_def
    
    def cholesky_factorization(self, verbose=True):
       
        if verbose:
            print("\n" + "="*70)
            print("PASO 1: FACTORIZACIÓN DE CHOLESKY A = LLᵀ")
            print("="*70)
            print("\nCalculando la matriz triangular inferior L tal que A = LLᵀ\n")
        
        L = np.zeros((self.n, self.n))
        
       
        for i in range(self.n):
            for j in range(i + 1):
                if i == j:
                    
                    sum_sq = sum(L[i, k]**2 for k in range(j))
                    value = self.A[i, i] - sum_sq
                    
                    if value <= 0:
                        raise ValueError(f"Error: A no es definida positiva (l_{i+1}{i+1} no es real)")
                    
                    L[i, j] = np.sqrt(value)
                    
                    if verbose:
                        formula = f"l_{i+1}{i+1} = √(a_{i+1}{i+1}"
                        if j > 0:
                            terms = " - " + " - ".join([f"l_{i+1}{k+1}²" for k in range(j)])
                            formula += terms
                        formula += ")"
                        print(f"{formula}")
                        print(f"       = √({self.A[i,i]:.4f}", end="")
                        if j > 0:
                            for k in range(j):
                                print(f" - {L[i,k]**2:.4f}", end="")
                        print(f") = {L[i,j]:.6f}\n")
                    
                    self.steps_L.append((i, j, L[i, j], "diagonal"))
                else:
                    
                    sum_prod = sum(L[i, k] * L[j, k] for k in range(j))
                    L[i, j] = (self.A[i, j] - sum_prod) / L[j, j]
                    
                    if verbose:
                        formula = f"l_{i+1}{j+1} = (a_{i+1}{j+1}"
                        if j > 0:
                            terms = " - " + " - ".join([f"l_{i+1}{k+1}·l_{j+1}{k+1}" for k in range(j)])
                            formula += terms
                        formula += f") / l_{j+1}{j+1}"
                        print(f"{formula}")
                        print(f"       = ({self.A[i,j]:.4f}", end="")
                        if j > 0:
                            for k in range(j):
                                print(f" - {L[i,k]:.4f}·{L[j,k]:.4f}", end="")
                        print(f") / {L[j,j]:.4f} = {L[i,j]:.6f}\n")
                    
                    self.steps_L.append((i, j, L[i, j], "off-diagonal"))
        
        self.L = L
        
        if verbose:
            print("\nMatriz L (triangular inferior):")
            print(L)
            print("\nMatriz Lᵀ (triangular superior):")
            print(L.T)
            print("\nVerificación: LLᵀ =")
            print(L @ L.T)
            print("\nError de reconstrucción: ||A - LLᵀ||∞ =", 
                  np.linalg.norm(self.A - L @ L.T, ord=np.inf))
            print("="*70 + "\n")
        
        return L
    
    def forward_substitution(self, verbose=True):
        """
        Resuelve Ly = b usando sustitución hacia adelante
        """
        if self.L is None:
            raise ValueError("Primero debe realizar la factorización de Cholesky")
        
        if verbose:
            print("\n" + "="*70)
            print("PASO 2: SUSTITUCIÓN HACIA ADELANTE (Ly = b)")
            print("="*70)
            print("\nResolviendo el sistema triangular inferior Ly = b\n")
        
        y = np.zeros(self.n)
        
        for i in range(self.n):
            sum_val = sum(self.L[i, j] * y[j] for j in range(i))
            y[i] = (self.b[i] - sum_val) / self.L[i, i]
            
            if verbose:
                formula = f"y_{i+1} = (b_{i+1}"
                if i > 0:
                    terms = " - " + " - ".join([f"l_{i+1}{j+1}·y_{j+1}" for j in range(i)])
                    formula += terms
                formula += f") / l_{i+1}{i+1}"
                print(f"{formula}")
                print(f"    = ({self.b[i]:.4f}", end="")
                if i > 0:
                    for j in range(i):
                        print(f" - {self.L[i,j]:.4f}·{y[j]:.4f}", end="")
                print(f") / {self.L[i,i]:.4f} = {y[i]:.6f}\n")
            
            self.steps_forward.append((i, y[i]))
        
        self.y = y
        
        if verbose:
            print("Vector solución y:")
            print(y)
            print("="*70 + "\n")
        
        return y
    
    def backward_substitution(self, verbose=True):

        if self.y is None:
            raise ValueError("Primero debe realizar la sustitución hacia adelante")
        
        if verbose:
            print("\n" + "="*70)
            print("PASO 3: SUSTITUCIÓN HACIA ATRÁS (Lᵀx = y)")
            print("="*70)
            print("\nResolviendo el sistema triangular superior Lᵀx = y\n")
        
        x = np.zeros(self.n)
        L_T = self.L.T
        
        for i in range(self.n - 1, -1, -1):
            sum_val = sum(L_T[i, j] * x[j] for j in range(i + 1, self.n))
            x[i] = (self.y[i] - sum_val) / L_T[i, i]
            
            if verbose:
                formula = f"x_{i+1} = (y_{i+1}"
                if i < self.n - 1:
                    terms = " - " + " - ".join([f"l_{j+1}{i+1}·x_{j+1}" for j in range(i + 1, self.n)])
                    formula += terms
                formula += f") / l_{i+1}{i+1}"
                print(f"{formula}")
                print(f"    = ({self.y[i]:.4f}", end="")
                if i < self.n - 1:
                    for j in range(i + 1, self.n):
                        print(f" - {L_T[i,j]:.4f}·{x[j]:.4f}", end="")
                print(f") / {L_T[i,i]:.4f} = {x[i]:.6f}\n")
            
            self.steps_backward.append((i, x[i]))
        
        self.x = x
        
        if verbose:
            print("Vector solución x:")
            print(x)
            print("="*70 + "\n")
        
        return x
    
    def solve(self, A, b, verbose=False, show_steps=False):
       
        # Inicializar
        self.A = np.array(A, dtype=float)
        self.b = np.array(b, dtype=float)
        self.n = len(b)
        
        # Reiniciar resultados
        self.L = None
        self.y = None
        self.x = None
        self.steps_L = []
        self.steps_forward = []
        self.steps_backward = []
        
        start_time = time.time()
        
        if verbose:
            self.print_system()
        
        # Verificar propiedades
        is_symmetric = self.check_symmetric()
        is_positive_def = self.check_positive_definite()
        
        if show_steps:
            is_valid = self.print_matrix_properties()
        else:
            is_valid = is_symmetric and is_positive_def
        
        if not is_symmetric:
            return {
                'success': False,
                'message': 'La matriz no es simétrica. El método de Cholesky requiere matriz simétrica.',
                'execution_time': 0
            }
        
        if not is_positive_def:
            return {
                'success': False,
                'message': 'La matriz no es definida positiva. El método de Cholesky requiere matriz definida positiva.',
                'execution_time': 0
            }
        
        try:
            
            self.cholesky_factorization(verbose=show_steps)
            
          
            self.forward_substitution(verbose=show_steps)
          
            self.backward_substitution(verbose=show_steps)
            
            self.execution_time = time.time() - start_time
            
            if verbose or show_steps:
                print("\n" + "="*70)
                print("VERIFICACIÓN DE LA SOLUCIÓN")
                print("="*70)
                print("\nSolución obtenida x:")
                for i in range(self.n):
                    print(f"  x{i+1} = {self.x[i]:.10f}")
                
                
                residual = self.b - self.A @ self.x
                print(f"\nResiduo (b - Ax):")
                print(residual)
                print(f"\nNorma del residuo: ||b - Ax||∞ = {np.linalg.norm(residual, ord=np.inf):.2e}")
                
                
                Ax = self.A @ self.x
                print(f"\nVerificación Ax = b:")
                print(f"  Ax = {Ax}")
                print(f"  b  = {self.b}")
                print(f"  Error relativo: {np.linalg.norm(Ax - self.b) / np.linalg.norm(self.b):.2e}")
                print("="*70 + "\n")
            
            
            residual = np.linalg.norm(self.A @ self.x - self.b)
            
            return {
                'success': True,
                'converged': True,
                'message': 'Factorización de Cholesky exitosa',
                'solution': self.x,
                'L_matrix': self.L,
                'residual': residual,
                'execution_time': self.execution_time,
                'is_symmetric': is_symmetric,
                'is_positive_definite': is_positive_def
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Error durante la factorización: {str(e)}',
                'execution_time': time.time() - start_time
            }
    
    def generate_factorization_table(self):
        
        if not self.steps_L:
            print("No hay datos disponibles. Ejecute solve() primero.")
            return None
        
        data = []
        for step, (i, j, value, tipo) in enumerate(self.steps_L, 1):
            data.append({
                'Paso': step,
                'Elemento': f'l_{i+1}{j+1}',
                'Fila': i+1,
                'Columna': j+1,
                'Valor': f'{value:.8f}',
                'Tipo': 'Diagonal' if tipo == 'diagonal' else 'Fuera diagonal'
            })
        
        return pd.DataFrame(data)
    
    def print_factorization_table(self):
       
        df = self.generate_factorization_table()
        if df is not None:
            print("\n" + "="*70)
            print("TABLA DE FACTORIZACIÓN DE CHOLESKY")
            print("="*70 + "\n")
            print(tabulate(df, headers='keys', tablefmt='grid', showindex=False))
            print("\n" + "="*70 + "\n")
    
    def export_results(self, filename_prefix="cholesky"):
       
        # Exportar factorización
        df_L = self.generate_factorization_table()
        if df_L is not None:
            df_L.to_csv(f"{filename_prefix}_factorization.csv", index=False)
            print(f"✓ Factorización exportada a: {filename_prefix}_factorization.csv")
            return True
        
        return False
    
    def export_matrices(self, filename_prefix="cholesky"):
        
        if self.L is not None:
            np.savetxt(f"{filename_prefix}_L.csv", self.L, delimiter=',', fmt='%.8f')
            print(f"✓ Matriz L exportada a: {filename_prefix}_L.csv")
        
        if self.x is not None:
            solution_df = pd.DataFrame({
                'Variable': [f'x{i+1}' for i in range(self.n)],
                'Valor': self.x
            })
            solution_df.to_csv(f"{filename_prefix}_solution.csv", index=False)
            print(f"✓ Solución exportada a: {filename_prefix}_solution.csv")
            return True
        
        return False
    
    def plot_matrices(self):
       
        if self.L is None:
            print("No hay datos para graficar. Ejecute solve() primero.")
            return
        
        fig, axes = plt.subplots(1, 3, figsize=(15, 4))
        
        # Matriz A
        im1 = axes[0].imshow(self.A, cmap='RdBu_r', aspect='auto')
        axes[0].set_title('Matriz A (Original)', fontsize=12, fontweight='bold')
        axes[0].set_xlabel('Columna')
        axes[0].set_ylabel('Fila')
        for i in range(self.n):
            for j in range(self.n):
                axes[0].text(j, i, f'{self.A[i,j]:.2f}', 
                           ha='center', va='center', fontsize=9)
        plt.colorbar(im1, ax=axes[0])
        
        # Matriz L
        im2 = axes[1].imshow(self.L, cmap='RdBu_r', aspect='auto')
        axes[1].set_title('Matriz L (Triangular Inferior)', fontsize=12, fontweight='bold')
        axes[1].set_xlabel('Columna')
        axes[1].set_ylabel('Fila')
        for i in range(self.n):
            for j in range(self.n):
                if i >= j:
                    axes[1].text(j, i, f'{self.L[i,j]:.2f}', 
                               ha='center', va='center', fontsize=9)
        plt.colorbar(im2, ax=axes[1])
        
        # Matriz Lᵀ
        im3 = axes[2].imshow(self.L.T, cmap='RdBu_r', aspect='auto')
        axes[2].set_title('Matriz Lᵀ (Triangular Superior)', fontsize=12, fontweight='bold')
        axes[2].set_xlabel('Columna')
        axes[2].set_ylabel('Fila')
        for i in range(self.n):
            for j in range(self.n):
                if i <= j:
                    axes[2].text(j, i, f'{self.L.T[i,j]:.2f}', 
                               ha='center', va='center', fontsize=9)
        plt.colorbar(im3, ax=axes[2])
        
        plt.tight_layout()
        plt.show()
    
    def plot_structure(self):
        
        if self.L is None:
            print("No hay datos para graficar. Ejecute solve() primero.")
            return
        
        fig, axes = plt.subplots(1, 3, figsize=(15, 4))
        
        # Estructura de A
        axes[0].spy(self.A, markersize=10, color='blue')
        axes[0].set_title('Estructura de A', fontsize=12, fontweight='bold')
        axes[0].set_xlabel('Columna')
        axes[0].set_ylabel('Fila')
        
        # Estructura de L
        axes[1].spy(self.L, markersize=10, color='green')
        axes[1].set_title('Estructura de L', fontsize=12, fontweight='bold')
        axes[1].set_xlabel('Columna')
        axes[1].set_ylabel('Fila')
        
        # Estructura de Lᵀ
        axes[2].spy(self.L.T, markersize=10, color='red')
        axes[2].set_title('Estructura de Lᵀ', fontsize=12, fontweight='bold')
        axes[2].set_xlabel('Columna')
        axes[2].set_ylabel('Fila')
        
        plt.tight_layout()
        plt.show()
    
    def plot_solution_verification(self):
      
        if self.x is None:
            print("No hay datos para graficar. Ejecute solve() primero.")
            return
        
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        
        # Gráfico 1: Solución x
        ax1 = axes[0, 0]
        ax1.bar(range(1, self.n + 1), self.x, color='steelblue', alpha=0.7, edgecolor='black')
        ax1.set_xlabel('Variable', fontsize=11, fontweight='bold')
        ax1.set_ylabel('Valor', fontsize=11, fontweight='bold')
        ax1.set_title('Solución del Sistema', fontsize=12, fontweight='bold')
        ax1.set_xticks(range(1, self.n + 1))
        ax1.set_xticklabels([f'x{i}' for i in range(1, self.n + 1)])
        ax1.grid(True, alpha=0.3, axis='y')
        for i, v in enumerate(self.x):
            ax1.text(i + 1, v, f'{v:.4f}', ha='center', va='bottom' if v >= 0 else 'top')
        
        # Gráfico 2: Comparación b vs Ax
        ax2 = axes[0, 1]
        Ax = self.A @ self.x
        x_pos = np.arange(self.n)
        width = 0.35
        ax2.bar(x_pos - width/2, self.b, width, label='b (original)', 
               color='orange', alpha=0.7, edgecolor='black')
        ax2.bar(x_pos + width/2, Ax, width, label='Ax (calculado)', 
               color='green', alpha=0.7, edgecolor='black')
        ax2.set_xlabel('Componente', fontsize=11, fontweight='bold')
        ax2.set_ylabel('Valor', fontsize=11, fontweight='bold')
        ax2.set_title('Verificación: b vs Ax', fontsize=12, fontweight='bold')
        ax2.set_xticks(x_pos)
        ax2.set_xticklabels([f'b{i+1}' for i in range(self.n)])
        ax2.legend()
        ax2.grid(True, alpha=0.3, axis='y')
        
        # Gráfico 3: Residuo
        ax3 = axes[1, 0]
        residual = self.b - Ax
        ax3.bar(range(1, self.n + 1), residual, color='red', alpha=0.7, edgecolor='black')
        ax3.set_xlabel('Componente', fontsize=11, fontweight='bold')
        ax3.set_ylabel('Residuo', fontsize=11, fontweight='bold')
        ax3.set_title('Residuo (b - Ax)', fontsize=12, fontweight='bold')
        ax3.set_xticks(range(1, self.n + 1))
        ax3.set_xticklabels([f'r{i}' for i in range(1, self.n + 1)])
        ax3.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
        ax3.grid(True, alpha=0.3, axis='y')
        for i, v in enumerate(residual):
            ax3.text(i + 1, v, f'{v:.2e}', ha='center', va='bottom' if v >= 0 else 'top', fontsize=8)
        
        # Gráfico 4: Información resumen
        ax4 = axes[1, 1]
        ax4.axis('off')
        
        summary_text = f"""
        RESUMEN DE LA SOLUCIÓN
        {'='*40}
        
        Dimensión: {self.n} × {self.n}
        
        Norma de la solución:
          ||x||₂ = {np.linalg.norm(self.x, ord=2):.6f}
          ||x||∞ = {np.linalg.norm(self.x, ord=np.inf):.6f}
        
        Error de reconstrucción:
          ||A - LLᵀ||∞ = {np.linalg.norm(self.A - self.L @ self.L.T, ord=np.inf):.2e}
        
        Norma del residuo:
          ||b - Ax||₂ = {np.linalg.norm(residual, ord=2):.2e}
          ||b - Ax||∞ = {np.linalg.norm(residual, ord=np.inf):.2e}
        
        Error relativo:
          {np.linalg.norm(Ax - self.b) / np.linalg.norm(self.b):.2e}
        
        Condición de la matriz:
          cond(A) = {np.linalg.cond(self.A):.2e}
        """
        
        ax4.text(0.1, 0.5, summary_text, fontsize=10, family='monospace',
                verticalalignment='center')
        
        plt.tight_layout()
        plt.show()
