# 📘 Manual de Usuario - Sistema de Métodos Numéricos

## Sistema Interactivo para Resolver Sistemas de Ecuaciones Lineales

**Versión 1.0**  
**Autor:** Proyecto de Métodos Numéricos  
**Fecha:** Octubre 2025

---

## 📑 Tabla de Contenidos

1. [Introducción](#1-introducción)
2. [Requisitos del Sistema](#2-requisitos-del-sistema)
3. [Instalación](#3-instalación)
4. [Guía Rápida de Inicio](#4-guía-rápida-de-inicio)
5. [Método de Jacobi](#5-método-de-jacobi)
6. [Método de Gauss-Seidel](#6-método-de-gauss-seidel)
7. [Método de Cholesky](#7-método-de-cholesky)
8. [Interfaz de Usuario](#8-interfaz-de-usuario)
9. [Ejemplos Prácticos](#9-ejemplos-prácticos)
10. [Interpretación de Resultados](#10-interpretación-de-resultados)
11. [Preguntas Frecuentes](#11-preguntas-frecuentes)
12. [Solución de Problemas](#12-solución-de-problemas)

---

## 📸 Vista Previa de la Aplicación

<div align="center">

### Interfaz Visual del Sistema

![Vista General del Sistema](../img_2.png)

**El sistema ofrece una interfaz moderna y profesional con grillas editables para cada método numérico**

| Cholesky | Jacobi | Gauss-Seidel |
|:--------:|:------:|:------------:|
| ![](../img.png) | ![](../img_2.png) | ![](../img_4.png) |
| Factorización LLᵀ | Iteración Simultánea | Actualización Inmediata |

### ✨ Características Visuales Destacadas:
- 🎨 **Interfaz tipo formulario** con grilla editable
- 📏 **Tamaño ajustable** de 2×2 hasta 10×10
- 🎯 **Colores distintivos** por método
- 📊 **Resultados visuales** con gráficas interactivas
- 💾 **Exportación integrada** con un solo clic

</div>

---

## 1. Introducción

### 1.1 ¿Qué es este software?

Este sistema es una herramienta educativa y práctica diseñada para resolver sistemas de ecuaciones lineales mediante tres métodos numéricos clásicos:

- **Método de Jacobi**: Método iterativo con actualización simultánea
- **Método de Gauss-Seidel**: Método iterativo con actualización inmediata
- **Método de Cholesky**: Método directo para matrices simétricas y definidas positivas

### 1.2 ¿Para quién es este software?

- Estudiantes de ingeniería, matemáticas y ciencias computacionales
- Profesores que necesitan herramientas de enseñanza visual
- Profesionales que resuelven sistemas de ecuaciones en su trabajo
- Investigadores que necesitan verificar resultados numéricos

### 1.3 Características principales

✅ **Interfaz visual intuitiva** con entrada tipo formulario  
✅ **Visualizaciones en tiempo real** de convergencia y trayectorias  
✅ **Pasos detallados** de cada método  
✅ **Exportación de resultados** a CSV  
✅ **Múltiples ejemplos** predefinidos  
✅ **Comparación de métodos** iterativos  

---

## 2. Requisitos del Sistema

### 2.1 Requisitos de Software

- **Sistema Operativo**: Windows 10/11, macOS 10.14+, o Linux
- **Python**: Versión 3.8 o superior
- **Espacio en disco**: 500 MB mínimo
- **Memoria RAM**: 4 GB mínimo, 8 GB recomendado

### 2.2 Dependencias de Python

```
PySide6~=6.10.0
numpy~=2.3.3
matplotlib~=3.10.7
pandas~=2.3.3
tabulate~=0.9.0
seaborn~=0.13.2
```

---

## 3. Instalación

### 3.1 Instalación desde el código fuente

1. **Clone o descargue el repositorio**:
   ```bash
   cd Proyecto_SistemasEcuaciones
   ```

2. **Instale las dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Ejecute la aplicación**:
   ```bash
   python src/main.py
   ```

### 3.2 Ejecutable para Windows

Si dispone del archivo `MetodosNumericos.exe` en la carpeta `ejecutable/`:

1. Navegue a la carpeta `ejecutable`
2. Haga doble clic en `MetodosNumericos.exe`
3. La aplicación se iniciará automáticamente

---

## 3.3 Capturas de Pantalla de la Interfaz

### 📐 Método de Cholesky

![Interfaz Cholesky - Entrada](../img.png)  
**Figura 1**: Panel de entrada visual con grilla editable para el método de Cholesky. El usuario puede ajustar el tamaño del sistema y rellenar los coeficientes directamente en los campos.

![Resultados Cholesky - Factorización](../img_1.png)  
**Figura 2**: Resultados de la factorización mostrando la matriz L (triangular inferior), el vector solución y las opciones de visualización disponibles.

### 🔄 Método de Jacobi

![Interfaz Jacobi - Panel de Entrada](../img_2.png)  
**Figura 3**: Panel de entrada del método de Jacobi con grilla visual y configuración de parámetros (máximo de iteraciones, tolerancia y tipo de error).

![Gráficas Jacobi - Convergencia](../img_3.png)  
**Figura 4**: Visualizaciones del método de Jacobi mostrando gráficas de convergencia, evolución de variables y trayectorias de solución.

### ⚡ Método de Gauss-Seidel

![Interfaz Gauss-Seidel - Entrada](../img_4.png)  
**Figura 5**: Panel de entrada para Gauss-Seidel con la misma interfaz visual mejorada. Observe la actualización inmediata de variables durante el proceso iterativo.

![Resultados Gauss-Seidel - Comparación](../img_5.png)  
**Figura 6**: Resultados del método de Gauss-Seidel mostrando convergencia más rápida que Jacobi (~50% menos iteraciones) y todas las opciones de visualización.

### 🎨 Características Visuales

**Ventajas de la interfaz gráfica**:
- ✨ **Grilla editable**: Ingreso intuitivo de coeficientes
- 🎯 **Tooltips informativos**: Ayuda contextual en cada campo
- 🎨 **Colores distintivos**: 
  - Azul para coeficientes de A
  - Morado para términos independientes b
- 📏 **Tamaño ajustable**: De 2×2 hasta 10×10
- 🔄 **Actualización dinámica**: La grilla se ajusta automáticamente
- ✅ **Validación visual**: Bordes cambian al enfocar campos

---

## 4. Guía Rápida de Inicio

### 4.1 Primer uso

1. **Inicie la aplicación**
2. Seleccione un método en el menú lateral (Jacobi, Gauss-Seidel, o Cholesky)
3. Haga clic en "📝 Cargar ejemplo" para ver un sistema predefinido
4. Haga clic en "🚀 Resolver" para obtener la solución
5. Explore las visualizaciones y resultados

### 4.2 Flujo de trabajo típico

```
Seleccionar método → Ingresar sistema → Configurar parámetros 
     ↓
Resolver sistema → Analizar resultados → Visualizar gráficas
     ↓
Exportar datos → Comparar métodos (opcional)
```

---

## 5. Método de Jacobi

### 5.1 Fundamento Teórico

El **método iterativo de Jacobi** es una técnica clásica para resolver sistemas de ecuaciones lineales de la forma $A\mathbf{x} = \mathbf{b}$. Este método es especialmente eficiente para sistemas grandes y dispersos (con muchos ceros).

### 5.2 Descripción Matemática

#### 5.2.1 Idea principal

Para un sistema de ecuaciones lineales $A\mathbf{x} = \mathbf{b}$, el método de Jacobi resuelve la $i$-ésima ecuación para $x_i$:

$$x_i = \frac{1}{a_{ii}} \left[ b_i - \sum_{\substack{j=1 \\ j \neq i}}^{n} a_{ij}x_j \right], \quad \text{para } i = 1, 2, \ldots, n$$

#### 5.2.2 Algoritmo iterativo

Dada una aproximación inicial $\mathbf{x}^{(0)}$, se genera una sucesión de aproximaciones mediante:

$$x_i^{(k)} = \frac{1}{a_{ii}} \left[ b_i - \sum_{\substack{j=1 \\ j \neq i}}^{n} a_{ij}x_j^{(k-1)} \right], \quad k = 1, 2, 3, \ldots$$

**Característica clave**: Todos los valores de $\mathbf{x}^{(k)}$ se calculan simultáneamente usando solo los valores de $\mathbf{x}^{(k-1)}$.

#### 5.2.3 Forma matricial

Se descompone la matriz $A = D - L - U$ donde:
- $D$: matriz diagonal de $A$
- $-L$: parte triangular inferior estricta de $A$
- $-U$: parte triangular superior estricta de $A$

El método de Jacobi se expresa como:

$$\mathbf{x}^{(k)} = D^{-1}(L + U)\mathbf{x}^{(k-1)} + D^{-1}\mathbf{b}$$

O equivalentemente:

$$\mathbf{x}^{(k)} = T_j\mathbf{x}^{(k-1)} + \mathbf{c}_j$$

donde $T_j = D^{-1}(L + U)$ y $\mathbf{c}_j = D^{-1}\mathbf{b}$.

### 5.3 Condiciones de Convergencia

#### 5.3.1 Diagonal dominante (Condición suficiente)

El método converge si la matriz $A$ es **diagonalmente dominante**, es decir:

$$|a_{ii}| > \sum_{\substack{j=1 \\ j \neq i}}^{n} |a_{ij}|, \quad \text{para todo } i = 1, 2, \ldots, n$$

**En palabras**: El valor absoluto del elemento diagonal debe ser mayor que la suma de los valores absolutos de los demás elementos de la fila.

#### 5.3.2 Criterio de parada

La iteración se detiene cuando:

$$\frac{\|\mathbf{x}^{(k)} - \mathbf{x}^{(k-1)}\|_{\infty}}{\|\mathbf{x}^{(k)}\|_{\infty}} < \text{TOL}$$

donde TOL es la tolerancia deseada (típicamente $10^{-3}$ a $10^{-6}$).

### 5.4 Ejemplo Resuelto - Sistema 4×4

#### Sistema de ecuaciones:

$$\begin{align}
10x_1 - x_2 + 2x_3 &= 6 \\
-x_1 + 11x_2 - x_3 + 3x_4 &= 25 \\
2x_1 - x_2 + 10x_3 - x_4 &= -11 \\
3x_2 - x_3 + 8x_4 &= 15
\end{align}$$

**Solución exacta**: $\mathbf{x} = (1, 2, -1, 1)^t$

#### Paso 1: Verificar diagonal dominante

- Fila 1: $|10| > |-1| + |2| = 3$ ✓
- Fila 2: $|11| > |-1| + |-1| + |3| = 5$ ✓
- Fila 3: $|10| > |2| + |-1| + |-1| = 4$ ✓
- Fila 4: $|8| > |3| + |-1| = 4$ ✓

La matriz es diagonalmente dominante, por lo que el método convergerá.

#### Paso 2: Despejar cada variable

$$\begin{align}
x_1 &= \frac{1}{10}x_2 - \frac{1}{5}x_3 + \frac{3}{5} \\
x_2 &= \frac{1}{11}x_1 + \frac{1}{11}x_3 - \frac{3}{11}x_4 + \frac{25}{11} \\
x_3 &= -\frac{1}{5}x_1 + \frac{1}{10}x_2 + \frac{1}{10}x_4 - \frac{11}{10} \\
x_4 &= -\frac{3}{8}x_2 + \frac{1}{8}x_3 + \frac{15}{8}
\end{align}$$

#### Paso 3: Iteración con $\mathbf{x}^{(0)} = (0, 0, 0, 0)^t$

**Iteración 1**:
$$\begin{align}
x_1^{(1)} &= \frac{1}{10}(0) - \frac{1}{5}(0) + \frac{3}{5} = 0.6000 \\
x_2^{(1)} &= \frac{1}{11}(0) + \frac{1}{11}(0) - \frac{3}{11}(0) + \frac{25}{11} = 2.2727 \\
x_3^{(1)} &= -\frac{1}{5}(0) + \frac{1}{10}(0) + \frac{1}{10}(0) - \frac{11}{10} = -1.1000 \\
x_4^{(1)} &= -\frac{3}{8}(0) + \frac{1}{8}(0) + \frac{15}{8} = 1.8750
\end{align}$$

**Iteración 2**:
$$\begin{align}
x_1^{(2)} &= \frac{1}{10}(2.2727) - \frac{1}{5}(-1.1000) + \frac{3}{5} = 1.0473 \\
x_2^{(2)} &= \frac{1}{11}(0.6000) + \frac{1}{11}(-1.1000) - \frac{3}{11}(1.8750) + \frac{25}{11} = 1.7159 \\
x_3^{(2)} &= -\frac{1}{5}(0.6000) + \frac{1}{10}(2.2727) + \frac{1}{10}(1.8750) - \frac{11}{10} = -0.8052 \\
x_4^{(2)} &= -\frac{3}{8}(2.2727) + \frac{1}{8}(-1.1000) + \frac{15}{8} = 0.8852
\end{align}$$

#### Tabla de iteraciones:

| $k$ | $x_1^{(k)}$ | $x_2^{(k)}$ | $x_3^{(k)}$ | $x_4^{(k)}$ | Error Relativo |
|-----|-------------|-------------|-------------|-------------|----------------|
| 0   | 0.0000      | 0.0000      | 0.0000      | 0.0000      | -              |
| 1   | 0.6000      | 2.2727      | -1.1000     | 1.8750      | -              |
| 2   | 1.0473      | 1.7159      | -0.8052     | 0.8852      | 7.45×10⁻¹      |
| 3   | 0.9326      | 2.0530      | -1.0493     | 1.1309      | 3.37×10⁻¹      |
| ... | ...         | ...         | ...         | ...         | ...            |
| 10  | 1.0001      | 1.9998      | -0.9998     | 1.0000      | 4.00×10⁻⁴      |

**Convergencia alcanzada en 10 iteraciones** con tolerancia $10^{-3}$.

### 5.5 Ventajas y Desventajas

#### ✅ Ventajas:
- Fácil de implementar y entender
- Paralelizable (cálculos independientes)
- Eficiente en memoria
- Ideal para matrices dispersas

#### ❌ Desventajas:
- Convergencia más lenta que Gauss-Seidel
- No siempre converge (requiere diagonal dominante)
- Puede requerir muchas iteraciones

---

## 6. Método de Gauss-Seidel

### 6.1 Fundamento Teórico

El **método de Gauss-Seidel** es una mejora del método de Jacobi que utiliza los valores más recientes tan pronto como están disponibles, resultando típicamente en una convergencia más rápida.

### 6.2 Descripción Matemática

#### 6.2.1 Diferencia clave con Jacobi

A diferencia de Jacobi, Gauss-Seidel usa valores **ya actualizados** en la misma iteración:

$$x_i^{(k)} = \frac{1}{a_{ii}} \left[ b_i - \sum_{j=1}^{i-1} a_{ij}x_j^{(k)} - \sum_{j=i+1}^{n} a_{ij}x_j^{(k-1)} \right]$$

**Observación importante**: 
- Para $j < i$: se usan valores **nuevos** $x_j^{(k)}$ (ya calculados)
- Para $j > i$: se usan valores **antiguos** $x_j^{(k-1)}$ (aún no calculados)

#### 6.2.2 Forma matricial

Con la descomposición $A = D - L - U$:

$$(D - L)\mathbf{x}^{(k)} = U\mathbf{x}^{(k-1)} + \mathbf{b}$$

$$\mathbf{x}^{(k)} = (D - L)^{-1}U\mathbf{x}^{(k-1)} + (D - L)^{-1}\mathbf{b}$$

O equivalentemente:

$$\mathbf{x}^{(k)} = T_g\mathbf{x}^{(k-1)} + \mathbf{c}_g$$

donde $T_g = (D - L)^{-1}U$ y $\mathbf{c}_g = (D - L)^{-1}\mathbf{b}$.

### 6.3 Algoritmo

**ENTRADA**: 
- Matriz $A$ ($n \times n$)
- Vector $\mathbf{b}$ ($n \times 1$)
- Aproximación inicial $\mathbf{x}^{(0)}$
- Tolerancia TOL
- Máximo de iteraciones $N$

**PROCESO**:
```
Para k = 1, 2, 3, ..., N:
    Para i = 1, 2, ..., n:
        suma1 = Σ(a[i][j] * x[j]) para j = 1 hasta i-1
        suma2 = Σ(a[i][j] * x_old[j]) para j = i+1 hasta n
        x[i] = (b[i] - suma1 - suma2) / a[i][i]
        # x[i] se usa inmediatamente en las siguientes ecuaciones
    
    Si ||x - x_old|| / ||x|| < TOL:
        RETORNAR x (convergió)
    
    x_old = x

RETORNAR "No convergió"
```

### 6.4 Ejemplo Resuelto - Sistema 4×4

**Sistema** (el mismo que Jacobi):

$$\begin{align}
10x_1 - x_2 + 2x_3 &= 6 \\
-x_1 + 11x_2 - x_3 + 3x_4 &= 25 \\
2x_1 - x_2 + 10x_3 - x_4 &= -11 \\
3x_2 - x_3 + 8x_4 &= 15
\end{align}$$

#### Paso 1: Ecuaciones de iteración

$$\begin{align}
x_1^{(k)} &= \frac{1}{10}x_2^{(k-1)} - \frac{1}{5}x_3^{(k-1)} + \frac{3}{5} \\
x_2^{(k)} &= \frac{1}{11}x_1^{(k)} + \frac{1}{11}x_3^{(k-1)} - \frac{3}{11}x_4^{(k-1)} + \frac{25}{11} \\
x_3^{(k)} &= -\frac{1}{5}x_1^{(k)} + \frac{1}{10}x_2^{(k)} + \frac{1}{10}x_4^{(k-1)} - \frac{11}{10} \\
x_4^{(k)} &= -\frac{3}{8}x_2^{(k)} + \frac{1}{8}x_3^{(k)} + \frac{15}{8}
\end{align}$$

**Nota**: Observe cómo $x_1^{(k)}$ se usa para calcular $x_2^{(k)}$, y ambos se usan para $x_3^{(k)}$, etc.

#### Paso 2: Iteración con $\mathbf{x}^{(0)} = (0, 0, 0, 0)^t$

**Iteración 1**:
$$\begin{align}
x_1^{(1)} &= \frac{1}{10}(0) - \frac{1}{5}(0) + \frac{3}{5} = 0.6000 \\
x_2^{(1)} &= \frac{1}{11}(0.6000) + \frac{1}{11}(0) - \frac{3}{11}(0) + \frac{25}{11} = 2.3272 \quad \text{(usa } x_1^{(1)} \text{)} \\
x_3^{(1)} &= -\frac{1}{5}(0.6000) + \frac{1}{10}(2.3272) + \frac{1}{10}(0) - \frac{11}{10} = -0.9873 \quad \text{(usa } x_1^{(1)}, x_2^{(1)} \text{)} \\
x_4^{(1)} &= -\frac{3}{8}(2.3272) + \frac{1}{8}(-0.9873) + \frac{15}{8} = 0.8789 \quad \text{(usa } x_2^{(1)}, x_3^{(1)} \text{)}
\end{align}$$

#### Tabla de iteraciones:

| $k$ | $x_1^{(k)}$ | $x_2^{(k)}$ | $x_3^{(k)}$ | $x_4^{(k)}$ | Error Relativo |
|-----|-------------|-------------|-------------|-------------|----------------|
| 0   | 0.0000      | 0.0000      | 0.0000      | 0.0000      | -              |
| 1   | 0.6000      | 2.3272      | -0.9873     | 0.8789      | -              |
| 2   | 1.0300      | 2.0370      | -1.0140     | 0.9844      | 1.88×10⁻¹      |
| 3   | 1.0065      | 2.0036      | -1.0025     | 0.9983      | 2.34×10⁻²      |
| 4   | 1.0009      | 2.0003      | -1.0003     | 0.9999      | 2.81×10⁻³      |
| 5   | 1.0001      | 2.0000      | -1.0000     | 1.0000      | 4.00×10⁻⁴      |

**Convergencia alcanzada en 5 iteraciones** (la mitad que Jacobi).

### 6.5 Comparación Jacobi vs Gauss-Seidel

| Aspecto | Jacobi | Gauss-Seidel |
|---------|--------|--------------|
| **Actualización** | Simultánea | Inmediata |
| **Velocidad** | Más lento | Más rápido (~2x) |
| **Memoria** | Necesita $\mathbf{x}^{(k)}$ y $\mathbf{x}^{(k-1)}$ | Solo necesita $\mathbf{x}^{(k)}$ |
| **Paralelización** | Sí | No |
| **Iteraciones (ejemplo)** | 10 | 5 |

### 6.6 Ventajas y Desventajas

#### ✅ Ventajas:
- **Convergencia más rápida** que Jacobi (típicamente 2x)
- Menor uso de memoria
- Misma facilidad de implementación
- Requiere las mismas condiciones de convergencia

#### ❌ Desventajas:
- No paralelizable (cálculos secuenciales)
- La convergencia depende del orden de las ecuaciones
- No siempre converge sin diagonal dominante

---

## 7. Método de Cholesky

### 7.1 Fundamento Teórico

El **método de Cholesky** es un método directo (no iterativo) para resolver sistemas de ecuaciones lineales donde la matriz de coeficientes es **simétrica** y **definida positiva**. Es especialmente eficiente y numéricamente estable.

### 7.2 Descripción Matemática

#### 7.2.1 Factorización de Cholesky

Para una matriz $A$ simétrica y definida positiva, existe una **única** matriz triangular inferior $L$ tal que:

$$A = LL^T$$

donde $L^T$ es la transpuesta de $L$.

#### 7.2.2 Algoritmo de factorización

Los elementos de $L$ se calculan mediante:

**Elementos diagonales**:
$$l_{ii} = \sqrt{a_{ii} - \sum_{k=1}^{i-1} l_{ik}^2}, \quad i = 1, 2, \ldots, n$$

**Elementos fuera de la diagonal**:
$$l_{ij} = \frac{1}{l_{jj}} \left( a_{ij} - \sum_{k=1}^{j-1} l_{ik}l_{jk} \right), \quad i > j$$

#### 7.2.3 Solución del sistema

Una vez obtenida la factorización $A = LL^T$, el sistema $A\mathbf{x} = \mathbf{b}$ se resuelve en dos etapas:

1. **Sustitución hacia adelante**: Resolver $L\mathbf{y} = \mathbf{b}$ para $\mathbf{y}$
2. **Sustitución hacia atrás**: Resolver $L^T\mathbf{x} = \mathbf{y}$ para $\mathbf{x}$

### 7.3 Condiciones de Aplicabilidad

#### 7.3.1 Matriz simétrica

$$A = A^T \quad \Leftrightarrow \quad a_{ij} = a_{ji} \text{ para todo } i, j$$

#### 7.3.2 Matriz definida positiva

Una matriz $A$ es definida positiva si:

1. **Todos los valores propios son positivos**: $\lambda_i > 0$ para todo $i$
2. **Todos los menores principales son positivos**: $\det(A_k) > 0$ para $k = 1, 2, \ldots, n$
3. **Forma cuadrática positiva**: $\mathbf{x}^T A \mathbf{x} > 0$ para todo $\mathbf{x} \neq \mathbf{0}$

### 7.4 Ejemplo Resuelto - Sistema 3×3

#### Sistema de ecuaciones:

$$\begin{align}
4x_1 + 2x_2 + x_3 &= 8 \\
2x_1 + 5x_2 + 2x_3 &= 13 \\
x_1 + 2x_2 + 6x_3 &= 14
\end{align}$$

**Forma matricial**:

$$A = \begin{bmatrix} 4 & 2 & 1 \\ 2 & 5 & 2 \\ 1 & 2 & 6 \end{bmatrix}, \quad \mathbf{b} = \begin{bmatrix} 8 \\ 13 \\ 14 \end{bmatrix}$$

#### Paso 1: Verificar simetría

$$A^T = \begin{bmatrix} 4 & 2 & 1 \\ 2 & 5 & 2 \\ 1 & 2 & 6 \end{bmatrix} = A \quad \checkmark$$

#### Paso 2: Verificar definida positiva (menores principales)

$$\begin{align}
\det(A_1) &= 4 > 0 \quad \checkmark \\
\det(A_2) &= \begin{vmatrix} 4 & 2 \\ 2 & 5 \end{vmatrix} = 20 - 4 = 16 > 0 \quad \checkmark \\
\det(A_3) &= \det(A) = 4(30-4) - 2(12-2) + 1(4-5) = 104 - 20 - 1 = 83 > 0 \quad \checkmark
\end{align}$$

La matriz es simétrica y definida positiva. ✓

#### Paso 3: Factorización de Cholesky

**Cálculo de $l_{11}$**:
$$l_{11} = \sqrt{a_{11}} = \sqrt{4} = 2$$

**Cálculo de $l_{21}$ y $l_{31}$**:
$$\begin{align}
l_{21} &= \frac{a_{21}}{l_{11}} = \frac{2}{2} = 1 \\
l_{31} &= \frac{a_{31}}{l_{11}} = \frac{1}{2} = 0.5
\end{align}$$

**Cálculo de $l_{22}$**:
$$l_{22} = \sqrt{a_{22} - l_{21}^2} = \sqrt{5 - 1^2} = \sqrt{4} = 2$$

**Cálculo de $l_{32}$**:
$$l_{32} = \frac{1}{l_{22}}(a_{32} - l_{31}l_{21}) = \frac{1}{2}(2 - 0.5 \cdot 1) = \frac{1.5}{2} = 0.75$$

**Cálculo de $l_{33}$**:
$$l_{33} = \sqrt{a_{33} - l_{31}^2 - l_{32}^2} = \sqrt{6 - 0.25 - 0.5625} = \sqrt{5.1875} \approx 2.2776$$

**Matriz $L$ resultante**:
$$L = \begin{bmatrix} 2 & 0 & 0 \\ 1 & 2 & 0 \\ 0.5 & 0.75 & 2.2776 \end{bmatrix}$$

**Verificación**: $LL^T = A$

$$LL^T = \begin{bmatrix} 2 & 0 & 0 \\ 1 & 2 & 0 \\ 0.5 & 0.75 & 2.2776 \end{bmatrix} \begin{bmatrix} 2 & 1 & 0.5 \\ 0 & 2 & 0.75 \\ 0 & 0 & 2.2776 \end{bmatrix} = \begin{bmatrix} 4 & 2 & 1 \\ 2 & 5 & 2 \\ 1 & 2 & 6 \end{bmatrix} \quad \checkmark$$

#### Paso 4: Sustitución hacia adelante ($L\mathbf{y} = \mathbf{b}$)

$$\begin{bmatrix} 2 & 0 & 0 \\ 1 & 2 & 0 \\ 0.5 & 0.75 & 2.2776 \end{bmatrix} \begin{bmatrix} y_1 \\ y_2 \\ y_3 \end{bmatrix} = \begin{bmatrix} 8 \\ 13 \\ 14 \end{bmatrix}$$

$$\begin{align}
2y_1 &= 8 \quad \Rightarrow \quad y_1 = 4 \\
y_1 + 2y_2 &= 13 \quad \Rightarrow \quad 4 + 2y_2 = 13 \quad \Rightarrow \quad y_2 = 4.5 \\
0.5y_1 + 0.75y_2 + 2.2776y_3 &= 14 \quad \Rightarrow \quad 2 + 3.375 + 2.2776y_3 = 14 \quad \Rightarrow \quad y_3 = 3.842
\end{align}$$

$$\mathbf{y} = \begin{bmatrix} 4 \\ 4.5 \\ 3.842 \end{bmatrix}$$

#### Paso 5: Sustitución hacia atrás ($L^T\mathbf{x} = \mathbf{y}$)

$$\begin{bmatrix} 2 & 1 & 0.5 \\ 0 & 2 & 0.75 \\ 0 & 0 & 2.2776 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} = \begin{bmatrix} 4 \\ 4.5 \\ 3.842 \end{bmatrix}$$

$$\begin{align}
2.2776x_3 &= 3.842 \quad \Rightarrow \quad x_3 \approx 1.687 \\
2x_2 + 0.75x_3 &= 4.5 \quad \Rightarrow \quad 2x_2 + 1.265 = 4.5 \quad \Rightarrow \quad x_2 \approx 1.618 \\
2x_1 + x_2 + 0.5x_3 &= 4 \quad \Rightarrow \quad 2x_1 + 1.618 + 0.844 = 4 \quad \Rightarrow \quad x_1 \approx 0.769
\end{align}$$

**Solución**:
$$\mathbf{x} = \begin{bmatrix} 0.769 \\ 1.618 \\ 1.687 \end{bmatrix}$$

### 7.5 Complejidad Computacional

- **Factorización**: $O(n^3/3)$ operaciones
- **Sustituciones**: $O(n^2)$ operaciones cada una
- **Total**: $\approx \frac{1}{3}n^3$ (la mitad que eliminación gaussiana)

### 7.6 Ventajas y Desventajas

#### ✅ Ventajas:
- **Método directo** (no iterativo, solución exacta)
- **Numéricamente estable**
- **Eficiente** (~50% más rápido que eliminación gaussiana)
- No requiere diagonal dominante
- Garantiza convergencia para matrices apropiadas

#### ❌ Desventajas:
- **Solo para matrices simétricas y definidas positivas**
- No aplicable a sistemas generales
- Puede fallar si la matriz no es definida positiva
- Requiere cálculo de raíces cuadradas

---

## 8. Interfaz de Usuario

### 8.1 Galería de Capturas de Pantalla

Esta sección muestra capturas reales de la interfaz del sistema para que pueda familiarizarse visualmente con cada componente.

#### 8.1.1 Método de Cholesky - Vista Completa

![Cholesky - Panel de Entrada](../img.png)
**Figura 8.1**: Interfaz completa del método de Cholesky mostrando:
- Panel de entrada con grilla editable (2×2 hasta 10×10)
- Campos para coeficientes (azul/verde) y términos independientes (morado)
- Botones de "Cargar ejemplo" y "Limpiar"
- Botón principal "🚀 Resolver Sistema"
- Panel de información del método en el lado derecho

![Cholesky - Resultados y Visualizaciones](../img_1.png)
**Figura 8.2**: Panel de resultados del método de Cholesky mostrando:
- Matriz L (triangular inferior) con valores calculados
- Vector solución x con alta precisión
- Estadísticas de tiempo de ejecución y residuo
- 6 botones de visualización y exportación:
  - 📊 Visualizar Matrices A, L, Lᵀ
  - 🔷 Estructura de Matrices
  - ✅ Verificación de Solución
  - 💾 Exportar Resultados
  - 📋 Ver Tabla de Factorización
  - 🔍 Ver Pasos Detallados

#### 8.1.2 Método de Jacobi - Configuración y Entrada

![Jacobi - Panel de Configuración](../img_2.png)
**Figura 8.3**: Interfaz del método de Jacobi mostrando:
- Selector de tamaño del sistema (n×n)
- Grilla visual con etiquetas de ecuaciones (Ec. 1, Ec. 2, ...)
- Campos editables para cada coeficiente a[i][j]
- Variables claramente etiquetadas (x₁, x₂, x₃, ...)
- Parámetros del método:
  - Máx. Iteraciones (1-10000)
  - Tolerancia (1e-15 a 1e-1)
  - Tipo de Error (Relativo/Absoluto/Norma)
- Panel de información con requisitos de convergencia

![Jacobi - Resultados y Gráficas](../img_3.png)
**Figura 8.4**: Resultados del método de Jacobi mostrando:
- Estadísticas en tarjetas:
  - 🔄 Número de iteraciones
  - 📉 Error final
  - ⏱️ Tiempo de ejecución
  - Estado de convergencia (✓/✗)
- Vector solución con precisión de 8 decimales
- Mensaje de convergencia con código de colores
- 6 botones de visualización:
  - 📊 Gráfica de Convergencia
  - 📈 Evolución de Variables
  - 🎯 Trayectoria 2D/3D
  - 💾 Exportar a CSV
  - 📋 Ver Tabla Completa
  - 🔍 Ver Pasos Detallados

#### 8.1.3 Método de Gauss-Seidel - Interfaz Mejorada

![Gauss-Seidel - Panel de Entrada](../img_4.png)
**Figura 8.5**: Interfaz del método de Gauss-Seidel mostrando:
- Mismo diseño visual mejorado que Jacobi
- Selector de tamaño dinámico
- Grilla editable con scroll para sistemas grandes
- Parámetros configurables
- Color distintivo morado para el método
- Nota sobre actualización inmediata de variables

![Gauss-Seidel - Convergencia Comparada](../img_5.png)
**Figura 8.6**: Resultados de Gauss-Seidel mostrando:
- Convergencia típicamente en ~50% menos iteraciones que Jacobi
- Mismas visualizaciones y exportaciones que Jacobi
- Estadísticas comparativas
- Panel de resultados con todas las opciones

#### 8.1.4 Análisis Visual de las Capturas

**Elementos comunes en todas las interfaces**:
1. **Encabezado** con título del método y descripción
2. **Línea decorativa** con gradiente de color temático
3. **Panel de entrada** con grilla visual editable
4. **Panel de información** lateral con teoría del método
5. **Panel de resultados** (solo visible después de resolver)
6. **Botones de acción** con iconos intuitivos

**Paleta de colores por método**:
- 🔄 **Jacobi**: Azul cyan (#56ccf2) y verde azulado (#1dd3b0)
- ⚡ **Gauss-Seidel**: Morado (#7c3aed) y morado claro (#9b59b6)
- 📐 **Cholesky**: Verde azulado (#1dd3b0) y cyan (#56ccf2)

---

### 8.2 Componentes de la Interfaz

#### 8.2.1 Menú lateral

- **🏠 Inicio**: Página de bienvenida
- **🔄 Jacobi**: Método iterativo de Jacobi
- **⚡ Gauss-Seidel**: Método iterativo de Gauss-Seidel
- **📐 Cholesky**: Método directo de Cholesky
- **📊 Comparador**: Comparación entre métodos
- **🌓 Tema**: Cambiar entre modo claro/oscuro

### 8.3 Panel de Entrada

#### 8.3.1 Selector de tamaño
- Rango: 2×2 hasta 10×10
- Ajusta automáticamente la grilla de entrada

#### 8.3.2 Grilla de ecuaciones
- **Campos de coeficientes** (azul): Valores de la matriz $A$
- **Campos de términos independientes** (morado): Valores del vector $\mathbf{b}$
- **Formato visual**: Muestra las ecuaciones como $a_{11}x_1 + a_{12}x_2 + \ldots = b_1$

#### 8.3.3 Parámetros del método (Jacobi y Gauss-Seidel)
- **Máx. Iteraciones**: Límite de iteraciones (1-10000)
- **Tolerancia**: Precisión deseada ($10^{-15}$ a $10^{-1}$)
- **Tipo de Error**: Relativo, Absoluto, o Norma

#### 8.3.4 Botones de control
- **📝 Cargar ejemplo**: Carga un sistema predefinido
- **🗑️ Limpiar**: Limpia todos los campos
- **🚀 Resolver**: Inicia el cálculo

### 8.4 Panel de Resultados

#### 8.4.1 Estadísticas

**Para métodos iterativos**:
- 🔄 Número de iteraciones
- 📉 Error final
- ⏱️ Tiempo de ejecución
- ✓/✗ Estado de convergencia

**Para Cholesky**:
- ✓ Estado de factorización
- ⏱️ Tiempo de ejecución
- 📊 Residuo
- ✅ Método aplicado

#### 8.4.2 Tablas de solución

- **Matriz L** (solo Cholesky): Matriz triangular inferior
- **Vector solución**: Valores de $x_1, x_2, \ldots, x_n$

#### 8.4.3 Mensaje de convergencia

- **Verde**: Convergencia exitosa
- **Rojo**: No convergió o error
- **Advertencias**: Información sobre la matriz

### 8.5 Botones de Visualización

#### 8.5.1 Jacobi y Gauss-Seidel

| Botón | Descripción |
|-------|-------------|
| 📊 Gráfica de Convergencia | Error vs iteraciones (log y lineal) |
| 📈 Evolución de Variables | Cómo cambian todas las $x_i$ |
| 🎯 Trayectoria 2D/3D | Camino hacia la solución (2×2 o 3×3) |
| 💾 Exportar a CSV | Guarda tabla de iteraciones |
| 📋 Ver Tabla Completa | Muestra todas las iteraciones |
| 🔍 Ver Pasos Detallados | Imprime proceso en consola |

#### 8.5.2 Cholesky

| Botón | Descripción |
|-------|-------------|
| 📊 Visualizar Matrices | Muestra $A$, $L$ y $L^T$ con valores |
| 🔷 Estructura de Matrices | Patrón de dispersión |
| ✅ Verificación de Solución | 4 gráficas de verificación |
| 💾 Exportar Resultados | Guarda factorización, $L$ y solución |
| 📋 Ver Tabla de Factorización | Pasos de cálculo de $L$ |
| 🔍 Ver Pasos Detallados | Proceso completo en consola |

---

## 9. Ejemplos Prácticos

### 9.1 Ejemplo 1: Sistema Diagonal Dominante

**Sistema**:
$$\begin{align}
10x_1 - x_2 + 2x_3 &= 6 \\
-x_1 + 11x_2 - x_3 + 3x_4 &= 25 \\
2x_1 - x_2 + 10x_3 - x_4 &= -11 \\
3x_2 - x_3 + 8x_4 &= 15
\end{align}$$

**¿Qué método usar?**
- ✅ Jacobi o Gauss-Seidel (matriz diagonal dominante)
- ✅ Gauss-Seidel convergerá más rápido

**Pasos en el software**:
1. Seleccionar "Gauss-Seidel"
2. Clic en "📝 Cargar ejemplo"
3. Configurar tolerancia: $10^{-3}$
4. Clic en "🚀 Resolver"
5. Ver "📊 Gráfica de Convergencia"

**Resultado esperado**:
- Convergencia en ~5 iteraciones
- Solución: $(1, 2, -1, 1)^T$

### 9.2 Ejemplo 2: Sistema Simétrico y Definido Positivo

**Sistema**:
$$\begin{align}
4x_1 + 2x_2 + x_3 &= 8 \\
2x_1 + 5x_2 + 2x_3 &= 13 \\
x_1 + 2x_2 + 6x_3 &= 14
\end{align}$$

**¿Qué método usar?**
- ✅ Cholesky (matriz simétrica y definida positiva)
- ✅ Solución directa, más eficiente

**Pasos en el software**:
1. Seleccionar "Cholesky"
2. Ingresar manualmente o cargar ejemplo
3. Clic en "🚀 Resolver"
4. Ver "📊 Visualizar Matrices"
5. Ver "✅ Verificación de Solución"

**Resultado esperado**:
- Factorización exitosa
- Matriz $L$ triangular inferior
- Residuo muy pequeño ($< 10^{-10}$)

### 9.3 Ejemplo 3: Sistema 2×2 Simple

**Sistema**:
$$\begin{align}
4x_1 + x_2 &= 5 \\
x_1 + 3x_2 &= 6
\end{align}$$

**Todos los métodos aplicables**:
- Diagonal dominante ✓
- Simétrica ✓
- Definida positiva ✓

**Experimento**:
1. Resolver con Jacobi → Ver trayectoria 2D
2. Resolver con Gauss-Seidel → Comparar iteraciones
3. Resolver con Cholesky → Solución exacta
4. Ir a "Comparador" → Ver los 3 métodos juntos

---

## 10. Interpretación de Resultados

### 10.1 Métodos Iterativos

#### 10.1.1 Convergencia

**Indicadores de buena convergencia**:
- ✅ Error decrece rápidamente
- ✅ Menos de 50 iteraciones
- ✅ Gráfica de error suave y decreciente

**Indicadores de problemas**:
- ⚠️ Error oscilante
- ⚠️ Convergencia muy lenta (>100 iteraciones)
- ❌ No converge

**Posibles causas de no convergencia**:
- Matriz no diagonal dominante
- Tolerancia muy estricta
- Número máximo de iteraciones insuficiente
- Sistema mal condicionado

#### 10.1.2 Gráficas de Convergencia

**Escala logarítmica**:
- Muestra claramente la tasa de convergencia
- Línea recta → convergencia lineal
- Curva cóncava → convergencia superlineal

**Escala lineal**:
- Útil para ver el comportamiento inicial
- Muestra cuándo el error es prácticamente cero

#### 10.1.3 Trayectorias 2D/3D

**Interpretación**:
- **Puntos**: Cada iteración
- **Línea**: Camino hacia la solución
- **Estrella roja**: Solución final
- **Círculo verde**: Punto inicial

**Patrones**:
- **Espiral**: Convergencia oscilante
- **Línea recta**: Convergencia directa
- **Zigzag**: Posible mal condicionamiento

### 10.2 Método de Cholesky

#### 10.2.1 Verificación de Propiedades

**Mensajes del sistema**:
- ✓ "La matriz es simétrica" → Requisito cumplido
- ✓ "La matriz es definida positiva" → Método aplicable
- ✓ "Todos los menores principales son positivos" → Confirmación adicional

**Si falla**:
- ✗ "Matriz no simétrica" → Usar eliminación gaussiana
- ✗ "Matriz no definida positiva" → Usar LU o QR

#### 10.2.2 Matriz L

**Características**:
- Triangular inferior (ceros arriba de la diagonal)
- Elementos diagonales positivos
- Verifica: $LL^T = A$

#### 10.2.3 Gráficas de Verificación

**Panel 1 - Solución**:
- Valores de cada $x_i$
- Permite detectar valores anómalos

**Panel 2 - Comparación $\mathbf{b}$ vs $A\mathbf{x}$**:
- Barras deben ser casi idénticas
- Diferencias indican error numérico

**Panel 3 - Residuo**:
- Barras muy pequeñas ($< 10^{-10}$)
- Valores grandes indican problemas

**Panel 4 - Resumen**:
- Normas de la solución
- Error de reconstrucción
- Número de condición

### 10.3 Análisis de Errores

#### 10.3.1 Tipos de Error

**Error relativo**:
$$\text{Error relativo} = \frac{\|\mathbf{x}^{(k)} - \mathbf{x}^{(k-1)}\|}{\|\mathbf{x}^{(k)}\|}$$

**Error absoluto**:
$$\text{Error absoluto} = \|\mathbf{x}^{(k)} - \mathbf{x}^{(k-1)}\|$$

**Norma del error**:
$$\text{Norma} = \|\mathbf{x}^{(k)} - \mathbf{x}^{(k-1)}\|_2$$

#### 10.3.2 Residuo

El residuo mide qué tan bien se satisface el sistema:

$$\mathbf{r} = \mathbf{b} - A\mathbf{x}$$

**Interpretación**:
- $\|\mathbf{r}\| < 10^{-10}$ → Excelente
- $\|\mathbf{r}\| < 10^{-6}$ → Bueno
- $\|\mathbf{r}\| < 10^{-3}$ → Aceptable
- $\|\mathbf{r}\| > 10^{-3}$ → Revisar

---

## 11. Preguntas Frecuentes

### 11.1 Generales

**P: ¿Qué método debo usar?**

R: Depende de las propiedades de tu matriz:
- **Simétrica y definida positiva** → Cholesky (más eficiente)
- **Diagonal dominante** → Gauss-Seidel (converge rápido)
- **Dispersa y grande** → Jacobi o Gauss-Seidel
- **General** → Usar otro software (eliminación gaussiana, LU)

**P: ¿Por qué mi sistema no converge?**

R: Posibles razones:
1. Matriz no diagonal dominante
2. Valores propios del problema
3. Tolerancia muy estricta
4. Aproximación inicial mala

**P: ¿Cuántas iteraciones necesito?**

R: Depende de:
- Matriz del sistema
- Tolerancia deseada
- Método elegido (Gauss-Seidel ~50% menos que Jacobi)
- Típicamente: 10-100 iteraciones

### 11.2 Métodos Iterativos

**P: ¿Qué tolerancia debo usar?**

R: Recomendaciones:
- **Ingeniería**: $10^{-6}$ a $10^{-3}$
- **Científico**: $10^{-10}$ a $10^{-6}$
- **Educativo**: $10^{-3}$ (rápido)

**P: ¿Qué tipo de error es mejor?**

R:
- **Relativo**: Más común, independiente de escala
- **Absoluto**: Útil cuando se conoce la magnitud
- **Norma**: Para análisis matemático riguroso

**P: ¿Por qué Gauss-Seidel es más rápido que Jacobi?**

R: Gauss-Seidel usa valores actualizados inmediatamente, lo que proporciona mejor información en cada iteración.

### 11.3 Método de Cholesky

**P: ¿Qué significa "matriz no definida positiva"?**

R: La matriz tiene valores propios negativos o cero. Cholesky no puede aplicarse. Considere:
- Verificar entrada de datos
- Usar otro método
- Revisar formulación del problema

**P: ¿Por qué aparecen valores complejos en L?**

R: La matriz no es definida positiva. Los elementos diagonales de $L$ requieren raíces cuadradas de valores negativos.

**P: ¿Cómo verifico que mi matriz es simétrica?**

R: Verifique que $a_{ij} = a_{ji}$ para todo $i, j$. El software lo verifica automáticamente.

### 11.4 Visualizaciones

**P: ¿Por qué no veo la trayectoria 3D?**

R: Las trayectorias 3D solo están disponibles para sistemas 3×3. Para otros tamaños, use las gráficas de evolución de variables.

**P: ¿Qué significa la gráfica de convergencia?**

R: Muestra cómo disminuye el error con cada iteración. Una línea recta en escala logarítmica indica convergencia lineal.

**P: ¿Cómo interpreto la estructura de matrices (Cholesky)?**

R: Los puntos muestran elementos no ceros. Útil para ver el patrón de dispersión de la matriz.

---

## 12. Solución de Problemas

### 12.1 Errores Comunes

#### 12.1.1 "Error: La matriz tiene ceros en la diagonal"

**Causa**: $a_{ii} = 0$ para algún $i$.

**Solución**:
1. Verificar datos de entrada
2. Reordenar ecuaciones
3. Usar otro método

#### 12.1.2 "Error: La matriz no es simétrica"

**Causa**: $A \neq A^T$ (solo afecta a Cholesky).

**Solución**:
1. Verificar entrada de datos
2. Transponer si es necesario
3. Usar Jacobi o Gauss-Seidel

#### 12.1.3 "Advertencia: La matriz no es diagonalmente dominante"

**Causa**: No se cumple la condición de diagonal dominante.

**Efecto**: Posible no convergencia de Jacobi/Gauss-Seidel.

**Solución**:
1. Reordenar ecuaciones
2. Multiplicar ecuaciones por constantes
3. Aumentar iteraciones máximas
4. Usar Cholesky si es aplicable

#### 12.1.4 "No convergió en N iteraciones"

**Soluciones**:
1. Aumentar número máximo de iteraciones
2. Relajar tolerancia
3. Mejorar aproximación inicial
4. Verificar diagonal dominante
5. Considerar usar Cholesky

### 12.2 Problemas de Rendimiento

#### 12.2.1 "La aplicación es lenta"

**Para sistemas grandes (>100×100)**:
- Los métodos iterativos son preferibles
- Las visualizaciones pueden tardar
- Considere exportar datos y graficar externamente

**Solución**:
- Desactive visualizaciones automáticas
- Use tolerancia menos estricta
- Reduzca número máximo de iteraciones inicial

#### 12.2.2 "Las gráficas no se muestran"

**Verificar**:
1. matplotlib está instalado
2. Backend de matplotlib configurado
3. Suficiente memoria disponible

**Solución**:
```bash
pip install --upgrade matplotlib
```

### 12.3 Problemas de Instalación

#### 12.3.1 "ModuleNotFoundError"

**Solución**:
```bash
pip install -r requirements.txt
```

#### 12.3.2 "Error al importar PySide6"

**Solución**:
```bash
pip uninstall PySide6
pip install PySide6~=6.10.0
```

#### 12.3.3 "Versión incompatible de numpy"

**Solución**:
```bash
pip install --upgrade numpy~=2.3.3
```

### 12.4 Errores Numéricos

#### 12.4.1 "Overflow en cálculos"

**Causa**: Valores muy grandes en la matriz.

**Solución**:
- Escalar el sistema
- Normalizar matrices
- Usar precisión extendida

#### 12.4.2 "Underflow en tolerancia"

**Causa**: Tolerancia demasiado pequeña.

**Solución**:
- Usar tolerancia $\geq 10^{-15}$
- Para double precision, límite práctico es $10^{-14}$

#### 12.4.3 "División por cero"

**Causa**: Elemento diagonal cero.

**Solución**:
- Reordenar ecuaciones
- Verificar sistema no singular
- Multiplicar ecuación por constante

---

## 📚 Referencias y Recursos Adicionales

### Bibliografía

1. Burden, R. L., & Faires, J. D. (2010). *Numerical Analysis* (9th ed.). Brooks/Cole.
2. Golub, G. H., & Van Loan, C. F. (2013). *Matrix Computations* (4th ed.). Johns Hopkins University Press.
3. Stoer, J., & Bulirsch, R. (2002). *Introduction to Numerical Analysis* (3rd ed.). Springer.

### Recursos en Línea

- Documentación de NumPy: https://numpy.org/doc/
- Documentación de matplotlib: https://matplotlib.org/
- PySide6 Documentation: https://doc.qt.io/qtforpython/

### Videos Educativos

- MIT OpenCourseWare: Numerical Methods
- Khan Academy: Linear Algebra
- 3Blue1Brown: Essence of Linear Algebra

---

## 📞 Soporte y Contacto

### Reporte de Errores

Si encuentra un error o tiene una sugerencia:

1. Documente el problema claramente
2. Incluya capturas de pantalla
3. Proporcione el sistema de ecuaciones usado
4. Indique versión del software y sistema operativo

### Contribuciones

Este es un proyecto educativo. Las contribuciones son bienvenidas:
- Mejoras en la documentación
- Nuevas visualizaciones
- Optimizaciones de código
- Traducción a otros idiomas

---

## 📝 Notas Finales

### Limitaciones del Software

1. **Tamaño máximo**: Sistemas hasta 10×10 en la interfaz visual
2. **Métodos disponibles**: Solo Jacobi, Gauss-Seidel y Cholesky
3. **Precisión**: Limitada por precisión de punto flotante de doble precisión
4. **Velocidad**: No optimizado para sistemas muy grandes (>1000×1000)

### Propósito Educativo

Este software está diseñado principalmente con fines **educativos**. Para aplicaciones profesionales que requieren:
- Sistemas muy grandes
- Alta precisión
- Métodos avanzados
- Optimización de rendimiento

Se recomienda usar bibliotecas especializadas como:
- SciPy (scipy.linalg)
- LAPACK
- Intel MKL
- MATLAB

### Licencia y Uso

Este software se proporciona "tal cual" con fines educativos. No hay garantías sobre su exactitud o idoneidad para propósitos particulares.

---

## 🎓 Conclusión

Este manual proporciona una guía completa para usar el Sistema de Métodos Numéricos. Para aprovechar al máximo el software:

1. ✅ Comprenda la teoría detrás de cada método
2. ✅ Verifique las propiedades de su matriz
3. ✅ Seleccione el método apropiado
4. ✅ Interprete los resultados cuidadosamente
5. ✅ Use las visualizaciones para entender el comportamiento

**¡Feliz resolución de sistemas de ecuaciones!** 🚀

---

**Fin del Manual de Usuario**

*Versión 1.0 - Octubre 2025*

