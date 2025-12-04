import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import random
import math
import os
from datetime import datetime

# ==================== CLASE PARA PRUEBAS ESTADÍSTICAS ====================
class StatisticalTests:
    @staticmethod
    def norm_ppf(p):
        """Aproximación del percentil de la distribución normal"""
        if p < 0.5:
            return -StatisticalTests.norm_ppf(1-p)
        else:
            t = math.sqrt(-2 * math.log(1-p))
            c0 = 2.515517
            c1 = 0.802853
            c2 = 0.010328
            d1 = 1.432788
            d2 = 0.189269
            d3 = 0.001308
            return t - (c0 + c1*t + c2*t**2) / (1 + d1*t + d2*t**2 + d3*t**3)
    
    @staticmethod
    def chi2_ppf(p, df):
        """Aproximación del percentil de chi-cuadrado"""
        if df == 1:
            return (-2 * math.log(1 - p)) ** 0.5
        else:
            return df * (1 - 2/(9*df) + StatisticalTests.norm_ppf(p) * math.sqrt(2/(9*df))) ** 3

    @staticmethod
    def media_test(numeros, confianza=0.95):
        n = len(numeros)
        media = np.mean(numeros)
        z_alpha = StatisticalTests.norm_ppf(1 - (1 - confianza) / 2)
        li = 0.5 - z_alpha * (1 / np.sqrt(12 * n))
        ls = 0.5 + z_alpha * (1 / np.sqrt(12 * n))
        pasa_prueba = li <= media <= ls
        return media, li, ls, z_alpha, pasa_prueba

    @staticmethod
    def varianza_test(numeros, confianza=0.95):
        n = len(numeros)
        varianza = np.var(numeros)
        alpha = 1 - confianza
        chi2_inf = StatisticalTests.chi2_ppf(alpha/2, n-1)
        chi2_sup = StatisticalTests.chi2_ppf(1-alpha/2, n-1)
        li = chi2_inf / (12 * (n - 1))
        ls = chi2_sup / (12 * (n - 1))
        pasa_prueba = li <= varianza <= ls
        return varianza, li, ls, chi2_inf, chi2_sup, pasa_prueba

    @staticmethod
    def uniformidad_test(numeros, intervalos=10, confianza=0.95):
        n = len(numeros)
        frec_obs, bins = np.histogram(numeros, bins=intervalos, range=(0, 1))
        frec_esp = n / intervalos
        chi2_calculado = np.sum((frec_obs - frec_esp)**2 / frec_esp)
        grados_libertad = intervalos - 1
        chi2_critico = StatisticalTests.chi2_ppf(confianza, grados_libertad)
        pasa_prueba = chi2_calculado <= chi2_critico
        return frec_obs, frec_esp, chi2_calculado, chi2_critico, grados_libertad, bins, pasa_prueba

# ==================== CLASE PARA GENERACIÓN DE NÚMEROS ====================
class NumberGeneration:
    @staticmethod
    def cuadrados_medios(semilla, n):
        numeros = []
        historial = []
        x = semilla
        
        for i in range(n):
            cuadrado = x * x
            str_cuadrado = str(cuadrado)
            
            # Asegurar que tenga longitud par
            if len(str_cuadrado) % 2 != 0:
                str_cuadrado = '0' + str_cuadrado
            
            # Extraer dígitos del medio (según el ejemplo)
            medio = len(str_cuadrado) // 2
            inicio = medio - 2
            fin = medio + 2
            
            if inicio < 0:
                inicio = 0
            if fin > len(str_cuadrado):
                fin = len(str_cuadrado)
            
            nuevo_num = int(str_cuadrado[inicio:fin])
            numero_aleatorio = nuevo_num / 10000.0
            
            historial.append({
                'iteracion': i+1,
                'yi': x,
                'yi_cuadrado': cuadrado,
                'yi_estrella': nuevo_num,
                'ri': numero_aleatorio
            })
            
            numeros.append(numero_aleatorio)
            x = nuevo_num
            if x == 0:
                break
        
        return numeros, historial

    @staticmethod
    def productos_medios(semilla1, semilla2, n):
        numeros = []
        historial = []
        x0 = semilla1
        x1 = semilla2
        
        for i in range(n):
            producto = x0 * x1
            str_producto = str(producto)
            
            # Asegurar longitud mínima de 4 dígitos
            if len(str_producto) < 4:
                str_producto = str_producto.zfill(4)
            
            # Extraer 4 dígitos del medio
            longitud = len(str_producto)
            inicio = (longitud - 4) // 2
            fin = inicio + 4
            
            if inicio < 0:
                inicio = 0
            if fin > len(str_producto):
                fin = len(str_producto)
            
            medio_str = str_producto[inicio:fin]
            nuevo_num = int(medio_str) if medio_str else 0
            numero_aleatorio = nuevo_num / 10000.0
            
            historial.append({
                'iteracion': i+1,
                'yi0': x0,
                'yi1': x1,
                'producto': producto,
                'yi_estrella': nuevo_num,
                'ri': numero_aleatorio
            })
            
            numeros.append(numero_aleatorio)
            x0 = x1
            x1 = nuevo_num
            if x1 == 0:
                break
        
        return numeros, historial

    @staticmethod
    def multiplicador_constante(semilla, constante, n):
        numeros = []
        historial = []
        x = semilla
        
        for i in range(n):
            producto = constante * x
            str_producto = str(producto)
            
            # Asegurar que tenga longitud par
            if len(str_producto) % 2 != 0:
                str_producto = '0' + str_producto
            
            # Extraer dígitos del medio (según el ejemplo)
            medio = len(str_producto) // 2
            inicio = medio - 2
            fin = medio + 2
            
            if inicio < 0:
                inicio = 0
            if fin > len(str_producto):
                fin = len(str_producto)
            
            nuevo_num = int(str_producto[inicio:fin])
            numero_aleatorio = nuevo_num / 10000.0
            
            historial.append({
                'iteracion': i+1,
                'yi': x,
                'constante': constante,
                'producto': producto,
                'yi_estrella': nuevo_num,
                'ri': numero_aleatorio
            })
            
            numeros.append(numero_aleatorio)
            x = nuevo_num
            if x == 0:
                break
        
        return numeros, historial

# ==================== CLASE PARA AUTÓMATAS CELULARES ====================
class CellularAutomata:
    @staticmethod
    def conway_next_generation(grid):
        """Calcula la siguiente generación del Juego de la Vida de Conway"""
        rows, cols = len(grid), len(grid[0])
        new_grid = [[0 for _ in range(cols)] for _ in range(rows)]
        
        for i in range(rows):
            for j in range(cols):
                # Contar vecinos vivos
                live_neighbors = 0
                for dx in [-1, 0, 1]:
                    for dy in [-1, 0, 1]:
                        if dx == 0 and dy == 0:
                            continue
                        ni, nj = i + dx, j + dy
                        if 0 <= ni < rows and 0 <= nj < cols:
                            live_neighbors += grid[ni][nj]
                
                # Aplicar reglas de Conway
                if grid[i][j] == 1:
                    if live_neighbors < 2 or live_neighbors > 3:
                        new_grid[i][j] = 0
                    else:
                        new_grid[i][j] = 1
                else:
                    if live_neighbors == 3:
                        new_grid[i][j] = 1
        
        return new_grid

    @staticmethod
    def rule_30(initial_state, generations):
        """Implementa la Regla 30"""
        current = initial_state.copy()
        results = [current.copy()]
        
        for _ in range(generations):
            new_state = [0] * len(current)
            for i in range(len(current)):
                left = current[i-1] if i > 0 else 0
                center = current[i]
                right = current[i+1] if i < len(current)-1 else 0
                
                # Regla 30: 111→0, 110→0, 101→0, 100→1, 011→1, 010→1, 001→1, 000→0
                pattern = (left, center, right)
                if pattern == (1, 1, 1): new_state[i] = 0
                elif pattern == (1, 1, 0): new_state[i] = 0
                elif pattern == (1, 0, 1): new_state[i] = 0
                elif pattern == (1, 0, 0): new_state[i] = 1
                elif pattern == (0, 1, 1): new_state[i] = 1
                elif pattern == (0, 1, 0): new_state[i] = 1
                elif pattern == (0, 0, 1): new_state[i] = 1
                elif pattern == (0, 0, 0): new_state[i] = 0
            
            current = new_state
            results.append(current.copy())
        
        return results

    @staticmethod
    def rule_90(initial_state, generations):
        """Implementa la Regla 90"""
        current = initial_state.copy()
        results = [current.copy()]
        
        for _ in range(generations):
            new_state = [0] * len(current)
            for i in range(len(current)):
                left = current[i-1] if i > 0 else 0
                right = current[i+1] if i < len(current)-1 else 0
                
                # Regla 90: XOR entre left y right
                new_state[i] = left ^ right
            
            current = new_state
            results.append(current.copy())
        
        return results

# ==================== CLASE PARA DISTRIBUCIONES DE PROBABILIDAD ====================
class ProbabilityDistributions:
    @staticmethod
    def uniforme(n, a=0, b=1):
        """Genera números con distribución uniforme"""
        return [random.uniform(a, b) for _ in range(n)]

    @staticmethod
    def exponencial(n, lambd=1.0):
        """Genera números con distribución exponencial"""
        return [-math.log(1 - random.random()) / lambd for _ in range(n)]

    @staticmethod
    def gamma(n, alpha=2.0, beta=1.0):
        """Genera números con distribución gamma usando el método de aceptación-rechazo"""
        results = []
        for _ in range(n):
            # Método simple para alpha entero
            if alpha == int(alpha):
                # Suma de exponenciales
                total = 0
                for _ in range(int(alpha)):
                    total += -math.log(1 - random.random())
                results.append(total / beta)
            else:
                # Método de aceptación-rechazo para alpha no entero
                while True:
                    u = random.random()
                    v = -math.log(1 - random.random())
                    if u <= (v ** (alpha - 1)) * math.exp(-v) / math.gamma(alpha):
                        results.append(v / beta)
                        break
        return results

    @staticmethod
    def normal(n, mu=0, sigma=1):
        """Genera números con distribución normal usando Box-Muller"""
        results = []
        for i in range(n):
            if i % 2 == 0:
                u1 = 1 - random.random()
                u2 = 1 - random.random()
                z0 = math.sqrt(-2 * math.log(u1)) * math.cos(2 * math.pi * u2)
                z1 = math.sqrt(-2 * math.log(u1)) * math.sin(2 * math.pi * u2)
                results.append(z0 * sigma + mu)
                if i + 1 < n:
                    results.append(z1 * sigma + mu)
        return results[:n]

    @staticmethod
    def weibull(n, alpha=1.0, beta=1.0):
        """Genera números con distribución Weibull"""
        return [alpha * (-math.log(1 - random.random())) ** (1/beta) for _ in range(n)]

    @staticmethod
    def bernoulli(n, p=0.5):
        """Genera números con distribución Bernoulli"""
        return [1 if random.random() < p else 0 for _ in range(n)]

    @staticmethod
    def binomial(n, trials=10, p=0.5):
        """Genera números con distribución Binomial"""
        results = []
        for _ in range(n):
            successes = 0
            for _ in range(trials):
                if random.random() < p:
                    successes += 1
            results.append(successes)
        return results

    @staticmethod
    def poisson(n, lambd=1.0):
        """Genera números con distribución Poisson"""
        results = []
        for _ in range(n):
            L = math.exp(-lambd)
            k = 0
            p = 1.0
            while p > L:
                k += 1
                p *= random.random()
            results.append(k - 1)
        return results

# ==================== CLASE PARA PRUEBA KERLAND ====================
class KerlandTest:
    @staticmethod
    def prueba_kerland(numeros, k=3):
        """
        Prueba de Kerland para detectar patrones en secuencias
        k: longitud de los patrones a buscar
        """
        n = len(numeros)
        if n < k:
            return "Secuencia demasiado corta para la prueba"
        
        # Convertir números a categorías (0-9)
        categorias = [int(num * 10) for num in numeros]
        
        # Contar patrones de longitud k
        patrones = {}
        for i in range(n - k + 1):
            patron = tuple(categorias[i:i+k])
            patrones[patron] = patrones.get(patron, 0) + 1
        
        # Calcular estadístico (simplificado)
        patron_esperado = n / (10 ** k)
        chi2 = sum((obs - patron_esperado) ** 2 / patron_esperado for obs in patrones.values())
        
        # Evaluar resultado
        if chi2 < 15:  # Valor aproximado para k=3
            return f"PRUEBA EXITOSA: Chi² = {chi2:.4f} - No se detectaron patrones significativos"
        else:
            return f"PRUEBA FALLIDA: Chi² = {chi2:.4f} - Se detectaron patrones en la secuencia"

# ==================== CLASE PRINCIPAL DE LA APLICACIÓN ====================
class AdvancedRandomNumberApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Avanzado de Generación de Números Pseudoaleatorios")
        self.root.geometry("1200x900")
        
        # Tema oscuro con verde neón
        self.colors = {
            "bg_dark": "#0a0a0a",
            "bg_medium": "#1a1a1a",
            "bg_light": "#2a2a2a",
            "accent": "#00ff00",  # Verde neón
            "neon": "#00ff88",    # Verde neón más suave
            "text": "#ffffff",
            "highlight": "#00ffff",
            "success": "#00ff00",
            "error": "#ff5555",
            "button_bg": "#1a3a1a",
            "button_hover": "#2a5a2a"
        }
        
        self.root.configure(bg=self.colors["bg_dark"])
        
        # Configurar estilo
        self.setup_styles()
        
        # Variables para almacenar parámetros
        self.n = tk.IntVar(value=15)
        self.confianza = tk.DoubleVar(value=0.95)
        self.intervalos_chi = tk.IntVar(value=10)
        
        # Variables específicas para métodos
        self.semilla1_cuadrados = tk.IntVar(value=5115)
        self.semilla1_medios = tk.IntVar(value=1234)
        self.semilla2_medios = tk.IntVar(value=5678)
        self.semilla_multiplicador = tk.IntVar(value=1234)
        self.constante_multiplicador = tk.IntVar(value=5678)
        
        # Variables para distribuciones
        self.lambda_exp = tk.DoubleVar(value=1.0)
        self.alpha_gamma = tk.DoubleVar(value=2.0)
        self.beta_gamma = tk.DoubleVar(value=1.0)
        self.mu_normal = tk.DoubleVar(value=0.0)
        self.sigma_normal = tk.DoubleVar(value=1.0)
        self.alpha_weibull = tk.DoubleVar(value=1.0)
        self.beta_weibull = tk.DoubleVar(value=1.0)
        
        # Variables para distribuciones discretas
        self.p_bernoulli = tk.DoubleVar(value=0.5)
        self.n_binomial = tk.IntVar(value=10)
        self.p_binomial = tk.DoubleVar(value=0.5)
        self.lambda_poisson = tk.DoubleVar(value=2.0)
        
        # Variables para autómatas
        self.grid_size = tk.IntVar(value=20)
        self.generations = tk.IntVar(value=50)
        
        # Lista para almacenar números generados
        self.numeros_generados = []
        self.historial_generacion = []
        self.metodo_actual = ""
        
        # Mostrar menú principal al inicio
        self.mostrar_menu_principal()
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar colores
        style.configure('TFrame', background=self.colors["bg_dark"])
        style.configure('TLabel', background=self.colors["bg_dark"], foreground=self.colors["text"], font=('Roboto', 10))
        style.configure('Title.TLabel', background=self.colors["bg_dark"], foreground=self.colors["neon"], font=('Roboto', 16, 'bold'))
        style.configure('Neon.TLabel', background=self.colors["bg_dark"], foreground=self.colors["neon"], font=('Roboto', 10, 'bold'))
        
        # Configurar botones con tema verde neón
        style.configure('Neon.TButton', 
                       background=self.colors["button_bg"],
                       foreground=self.colors["text"],
                       bordercolor=self.colors["neon"],
                       borderwidth=2,
                       relief="raised",
                       focuscolor=self.colors["button_hover"],
                       font=('Roboto', 10, 'bold'),
                       padding=(12, 6))
        style.map('Neon.TButton',
                 background=[('active', self.colors["button_hover"]), ('pressed', self.colors["accent"])],
                 foreground=[('active', self.colors["text"]), ('pressed', self.colors["text"])],
                 bordercolor=[('active', self.colors["accent"])])
        
        # Configurar entrada de texto
        style.configure('Neon.TEntry',
                       fieldbackground=self.colors["bg_light"],
                       foreground=self.colors["text"],
                       bordercolor=self.colors["neon"],
                       focuscolor=self.colors["neon"])
        
        # Configurar LabelFrame
        style.configure('Neon.TLabelframe', 
                       background=self.colors["bg_dark"],
                       foreground=self.colors["neon"],
                       bordercolor=self.colors["neon"],
                       relief="solid",
                       borderwidth=2)
        style.configure('Neon.TLabelframe.Label', 
                       background=self.colors["bg_dark"],
                       foreground=self.colors["neon"],
                       font=('Roboto', 10, 'bold'))
    
    def crear_boton(self, parent, text, command, width=25):
        return ttk.Button(parent, text=text, command=command, style='Neon.TButton', width=width)
    
    def crear_entrada(self, parent, textvariable, width=10):
        return ttk.Entry(parent, textvariable=textvariable, style='Neon.TEntry', width=width)
    
    def crear_etiqueta(self, parent, text, style='TLabel'):
        return ttk.Label(parent, text=text, style=style)
    
    def crear_frame_estilo(self, parent, text=None):
        if text:
            return ttk.LabelFrame(parent, text=text, style='Neon.TLabelframe')
        return ttk.Frame(parent, style='TFrame')
    
    def mostrar_menu_principal(self):
        # Limpiar ventana principal
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Frame principal
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        titulo = self.crear_etiqueta(frame_principal, 
                                    "CALCULADORAS DE NÚMEROS PSEUDOALEATORIOS", 
                                    'Title.TLabel')
        titulo.pack(pady=30)
        
        # Frame para botones organizados en categorías
        frame_categorias = self.crear_frame_estilo(frame_principal)
        frame_categorias.pack(pady=20, fill='both', expand=True)
        
        # Crear notebook para organizar por categorías
        notebook = ttk.Notebook(frame_categorias)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # ==================== PESTAÑA 1: MÉTODOS BÁSICOS ====================
        frame_basicos = self.crear_frame_estilo(notebook)
        notebook.add(frame_basicos, text="Métodos Básicos")
        
        # Botones para métodos básicos
        opciones_basicas = [
            ("1. Cuadrados Medios", self.mostrar_cuadrados_medios),
            ("2. Productos Medios", self.mostrar_productos_medios),
            ("3. Multiplicador Constante", self.mostrar_multiplicador_constante),
            ("4. Prueba Kerland", self.mostrar_kerland),
            ("5. Pruebas Estadísticas", self.mostrar_pruebas_estadisticas)
        ]
        
        for i, (texto, comando) in enumerate(opciones_basicas):
            btn = self.crear_boton(frame_basicos, texto, comando, width=30)
            btn.pack(pady=8, padx=20)
        
        # ==================== PESTAÑA 2: AUTÓMATAS CELULARES ====================
        frame_automatas = self.crear_frame_estilo(notebook)
        notebook.add(frame_automatas, text="Autómatas Celulares")
        
        opciones_automatas = [
            ("6. Juego de la Vida - Conway", self.mostrar_conway),
            ("7. Regla de 30", self.mostrar_regla_30),
            ("8. Regla de 90", self.mostrar_regla_90)
        ]
        
        for texto, comando in opciones_automatas:
            btn = self.crear_boton(frame_automatas, texto, comando, width=30)
            btn.pack(pady=8, padx=20)
        
        # ==================== PESTAÑA 3: DISTRIBUCIONES CONTINUAS ====================
        frame_continuas = self.crear_frame_estilo(notebook)
        notebook.add(frame_continuas, text="Distribuciones Continuas")
        
        opciones_continuas = [
            ("9. Uniforme", self.mostrar_uniformes),
            ("10. Exponencial", self.mostrar_exponenciales),
            ("11. Gamma", self.mostrar_gamma),
            ("12. Normal", self.mostrar_normales),
            ("13. Weibull", self.mostrar_weibull)
        ]
        
        for texto, comando in opciones_continuas:
            btn = self.crear_boton(frame_continuas, texto, comando, width=30)
            btn.pack(pady=8, padx=20)
        
        # ==================== PESTAÑA 4: DISTRIBUCIONES DISCRETAS ====================
        frame_discretas = self.crear_frame_estilo(notebook)
        notebook.add(frame_discretas, text="Distribuciones Discretas")
        
        opciones_discretas = [
            ("14. Bernoulli", self.mostrar_bernoulli),
            ("15. Binomial", self.mostrar_binomial),
            ("16. Poisson", self.mostrar_poisson)
        ]
        
        for texto, comando in opciones_discretas:
            btn = self.crear_boton(frame_discretas, texto, comando, width=30)
            btn.pack(pady=8, padx=20)
        
        # Footer con información del equipo
        footer = self.crear_frame_estilo(frame_principal)
        footer.pack(side='bottom', pady=20)
        
        self.crear_etiqueta(footer, "KEVIN WILLIAM FERNANDEZ ...", 'Neon.TLabel').pack(pady=5)
        self.crear_etiqueta(footer, "JP | EC", 'Neon.TLabel').pack(pady=2)
        self.crear_etiqueta(footer, "KEVIN WILLI... | JULIO CESA... | ALAN YAMI...", 'Neon.TLabel').pack(pady=2)
        
        # Botón de salida
        frame_salir = self.crear_frame_estilo(frame_principal)
        frame_salir.pack(side='bottom', pady=10)
        self.crear_boton(frame_salir, "X Salir", self.salir, width=20).pack()
    
    def salir(self):
        self.root.quit()
    
    def limpiar_ventana(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    # ==================== MÉTODOS DE GENERACIÓN BÁSICOS ====================
    
    def mostrar_cuadrados_medios(self):
        self.limpiar_ventana()
        self.metodo_actual = "Cuadrados Medios"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "MÉTODO DE CUADRADOS MEDIOS", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Cantidad de números (n):").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.n).grid(row=0, column=1, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Semilla inicial:").grid(row=0, column=2, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.semilla1_cuadrados).grid(row=0, column=3, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar Números", self.generar_cuadrados_medios).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Pruebas Estadísticas", self.mostrar_pruebas_estadisticas).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Mostrar Histograma", self.mostrar_histograma).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Exportar a TXT", self.exportar_txt).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    def mostrar_productos_medios(self):
        self.limpiar_ventana()
        self.metodo_actual = "Productos Medios"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "MÉTODO DE PRODUCTOS MEDIOS", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Cantidad de números (n):").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.n).grid(row=0, column=1, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Semilla 1:").grid(row=0, column=2, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.semilla1_medios).grid(row=0, column=3, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Semilla 2:").grid(row=1, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.semilla2_medios).grid(row=1, column=1, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar Números", self.generar_productos_medios).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Pruebas Estadísticas", self.mostrar_pruebas_estadisticas).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Mostrar Histograma", self.mostrar_histograma).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Exportar a TXT", self.exportar_txt).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    def mostrar_multiplicador_constante(self):
        self.limpiar_ventana()
        self.metodo_actual = "Multiplicador Constante"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "MÉTODO DEL MULTIPLICADOR CONSTANTE", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Cantidad de números (n):").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.n).grid(row=0, column=1, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Semilla:").grid(row=0, column=2, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.semilla_multiplicador).grid(row=0, column=3, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Constante:").grid(row=1, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.constante_multiplicador).grid(row=1, column=1, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar Números", self.generar_multiplicador_constante).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Pruebas Estadísticas", self.mostrar_pruebas_estadisticas).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Mostrar Histograma", self.mostrar_histograma).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Exportar a TXT", self.exportar_txt).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    # ==================== DISTRIBUCIONES DISCRETAS ====================
    
    def mostrar_bernoulli(self):
        self.limpiar_ventana()
        self.metodo_actual = "Distribución Bernoulli"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "GENERADOR DE NÚMEROS BERNOULLI", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Cantidad de números (n):").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.n).grid(row=0, column=1, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Probabilidad de éxito (p):").grid(row=0, column=2, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.p_bernoulli).grid(row=0, column=3, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar Números Bernoulli", self.generar_bernoulli).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Mostrar Histograma", self.mostrar_histograma).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    def mostrar_binomial(self):
        self.limpiar_ventana()
        self.metodo_actual = "Distribución Binomial"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "GENERADOR DE NÚMEROS BINOMIALES", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Cantidad de números (n):").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.n).grid(row=0, column=1, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Número de ensayos:").grid(row=0, column=2, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.n_binomial).grid(row=0, column=3, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Probabilidad de éxito (p):").grid(row=1, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.p_binomial).grid(row=1, column=1, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar Números Binomiales", self.generar_binomial).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Mostrar Histograma", self.mostrar_histograma).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    def mostrar_poisson(self):
        self.limpiar_ventana()
        self.metodo_actual = "Distribución Poisson"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "GENERADOR DE NÚMEROS POISSON", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Cantidad de números (n):").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.n).grid(row=0, column=1, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Lambda (λ):").grid(row=0, column=2, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.lambda_poisson).grid(row=0, column=3, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar Números Poisson", self.generar_poisson).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Mostrar Histograma", self.mostrar_histograma).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    # ==================== AUTÓMATAS CELULARES ====================
    
    def mostrar_conway(self):
        self.limpiar_ventana()
        self.metodo_actual = "Juego de la Vida - Conway"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "JUEGO DE LA VIDA - CONWAY", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Tamaño del grid:").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.grid_size).grid(row=0, column=1, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Generaciones:").grid(row=0, column=2, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.generations).grid(row=0, column=3, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar Grid Aleatorio", self.generar_conway_aleatorio).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Siguiente Generación", self.siguiente_generacion_conway).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Simular Multiple Generaciones", self.simular_conway).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
        
        # Grid actual de Conway
        self.grid_conway = None
    
    def mostrar_regla_30(self):
        self.limpiar_ventana()
        self.metodo_actual = "Regla de 30"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "REGLA DE 30", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Longitud inicial:").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.grid_size).grid(row=0, column=1, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Generaciones:").grid(row=0, column=2, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.generations).grid(row=0, column=3, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar Estado Inicial", self.generar_regla_30).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Visualizar Regla 30", self.visualizar_regla_30).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    def mostrar_regla_90(self):
        self.limpiar_ventana()
        self.metodo_actual = "Regla de 90"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "REGLA DE 90", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Longitud inicial:").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.grid_size).grid(row=0, column=1, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Generaciones:").grid(row=0, column=2, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.generations).grid(row=0, column=3, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar Estado Inicial", self.generar_regla_90).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Visualizar Regla 90", self.visualizar_regla_90).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    # ==================== DISTRIBUCIONES DE PROBABILIDAD ====================
    
    def mostrar_uniformes(self):
        self.limpiar_ventana()
        self.metodo_actual = "Distribución Uniforme"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "GENERADOR DE NÚMEROS UNIFORMES", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Cantidad de números (n):").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.n).grid(row=0, column=1, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar Números Uniformes", self.generar_uniformes).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Mostrar Histograma", self.mostrar_histograma).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Pruebas Estadísticas", self.mostrar_pruebas_estadisticas).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    def mostrar_kerland(self):
        self.limpiar_ventana()
        self.metodo_actual = "Prueba Kerland"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "PRUEBA KERLAND - K'ERLAND", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Cantidad de números (n):").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.n).grid(row=0, column=1, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar y Probar Secuencia", self.ejecutar_prueba_kerland).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Probar Secuencia Actual", self.probar_secuencia_actual).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    def mostrar_exponenciales(self):
        self.limpiar_ventana()
        self.metodo_actual = "Distribución Exponencial"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "GENERADOR DE NÚMEROS EXPONENCIALES", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Cantidad de números (n):").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.n).grid(row=0, column=1, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Lambda (λ):").grid(row=0, column=2, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.lambda_exp).grid(row=0, column=3, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar Números Exponenciales", self.generar_exponenciales).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Mostrar Histograma", self.mostrar_histograma).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    def mostrar_gamma(self):
        self.limpiar_ventana()
        self.metodo_actual = "Distribución Gamma"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "GENERADOR DE NÚMEROS GAMMA", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Cantidad de números (n):").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.n).grid(row=0, column=1, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Alpha (α):").grid(row=0, column=2, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.alpha_gamma).grid(row=0, column=3, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Beta (β):").grid(row=1, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.beta_gamma).grid(row=1, column=1, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar Números Gamma", self.generar_gamma).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Mostrar Histograma", self.mostrar_histograma).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    def mostrar_normales(self):
        self.limpiar_ventana()
        self.metodo_actual = "Distribución Normal"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "GENERADOR DE NÚMEROS NORMALES", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Cantidad de números (n):").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.n).grid(row=0, column=1, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Media (μ):").grid(row=0, column=2, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.mu_normal).grid(row=0, column=3, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Desviación (σ):").grid(row=1, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.sigma_normal).grid(row=1, column=1, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar Números Normales", self.generar_normales).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Mostrar Histograma", self.mostrar_histograma).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    def mostrar_weibull(self):
        self.limpiar_ventana()
        self.metodo_actual = "Distribución Weibull"
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "GENERADOR DE NÚMEROS WEIBULL", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Parámetros
        frame_params = self.crear_frame_estilo(frame_principal, "Parámetros")
        frame_params.pack(fill='x', padx=10, pady=10)
        
        self.crear_etiqueta(frame_params, "Cantidad de números (n):").grid(row=0, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.n).grid(row=0, column=1, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Alpha (α):").grid(row=0, column=2, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.alpha_weibull).grid(row=0, column=3, padx=5, pady=8)
        
        self.crear_etiqueta(frame_params, "Beta (β):").grid(row=1, column=0, padx=5, pady=8, sticky='e')
        self.crear_entrada(frame_params, self.beta_weibull).grid(row=1, column=1, padx=5, pady=8)
        
        # Botones
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        
        self.crear_boton(frame_botones, "Generar Números Weibull", self.generar_weibull).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Mostrar Histograma", self.mostrar_histograma).pack(side='left', padx=8)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(side='left', padx=8)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    def mostrar_pruebas_estadisticas(self):
        self.limpiar_ventana()
        
        frame_principal = self.crear_frame_estilo(self.root)
        frame_principal.pack(fill='both', expand=True, padx=15, pady=15)
        
        titulo = self.crear_etiqueta(frame_principal, "PRUEBAS ESTADÍSTICAS", 'Title.TLabel')
        titulo.pack(pady=15)
        
        # Prueba de Medias
        frame_medias = self.crear_frame_estilo(frame_principal, "Prueba de Medias")
        frame_medias.pack(fill='x', padx=10, pady=8)
        
        self.crear_etiqueta(frame_medias, "Nivel de Confianza:").grid(row=0, column=0, padx=5, pady=5, sticky='e')
        self.crear_entrada(frame_medias, self.confianza).grid(row=0, column=1, padx=5, pady=5)
        self.crear_boton(frame_medias, "Ejecutar Prueba de Medias", self.prueba_medias).grid(row=0, column=2, padx=5, pady=5)
        
        # Prueba de Varianza
        frame_varianza = self.crear_frame_estilo(frame_principal, "Prueba de Varianza")
        frame_varianza.pack(fill='x', padx=10, pady=8)
        
        self.crear_etiqueta(frame_varianza, "Nivel de Confianza:").grid(row=0, column=0, padx=5, pady=5, sticky='e')
        self.crear_entrada(frame_varianza, self.confianza).grid(row=0, column=1, padx=5, pady=5)
        self.crear_boton(frame_varianza, "Ejecutar Prueba de Varianza", self.prueba_varianza).grid(row=0, column=2, padx=5, pady=5)
        
        # Prueba de Uniformidad
        frame_uniformidad = self.crear_frame_estilo(frame_principal, "Prueba de Uniformidad")
        frame_uniformidad.pack(fill='x', padx=10, pady=8)
        
        self.crear_etiqueta(frame_uniformidad, "Número de intervalos:").grid(row=0, column=0, padx=5, pady=5, sticky='e')
        self.crear_entrada(frame_uniformidad, self.intervalos_chi).grid(row=0, column=1, padx=5, pady=5)
        self.crear_etiqueta(frame_uniformidad, "Nivel de Confianza:").grid(row=0, column=2, padx=5, pady=5, sticky='e')
        self.crear_entrada(frame_uniformidad, self.confianza).grid(row=0, column=3, padx=5, pady=5)
        self.crear_boton(frame_uniformidad, "Ejecutar Prueba de Uniformidad", self.prueba_uniformidad).grid(row=1, column=0, columnspan=4, padx=5, pady=5)
        
        # Botón Atrás
        frame_botones = self.crear_frame_estilo(frame_principal)
        frame_botones.pack(pady=12)
        self.crear_boton(frame_botones, "Atrás", self.mostrar_menu_principal).pack(pady=5)
        
        # Área de resultados
        self.configurar_area_resultados(frame_principal)
    
    def configurar_area_resultados(self, parent):
        frame_resultados = self.crear_frame_estilo(parent, "Resultados")
        frame_resultados.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.text_resultados = scrolledtext.ScrolledText(
            frame_resultados, 
            height=20,
            bg=self.colors["bg_light"],
            fg=self.colors["text"],
            insertbackground=self.colors["neon"],
            selectbackground=self.colors["accent"],
            font=('Consolas', 9)
        )
        self.text_resultados.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Configurar tags para colores
        self.text_resultados.tag_configure("title", foreground=self.colors["neon"])
        self.text_resultados.tag_configure("divider", foreground=self.colors["accent"])
        self.text_resultados.tag_configure("success", foreground=self.colors["success"])
        self.text_resultados.tag_configure("error", foreground=self.colors["error"])
        self.text_resultados.tag_configure("subtitle", foreground=self.colors["accent"])
        self.text_resultados.tag_configure("highlight", foreground=self.colors["highlight"])
    
    # ==================== MÉTODOS DE GENERACIÓN ====================
    
    def generar_cuadrados_medios(self):
        try:
            n = self.n.get()
            semilla = self.semilla1_cuadrados.get()
            
            self.numeros_generados, self.historial_generacion = NumberGeneration.cuadrados_medios(semilla, n)
            
            self.mostrar_resultados_generacion("CUADRADOS MEDIOS")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar números: {str(e)}")
    
    def generar_productos_medios(self):
        try:
            n = self.n.get()
            semilla1 = self.semilla1_medios.get()
            semilla2 = self.semilla2_medios.get()
            
            self.numeros_generados, self.historial_generacion = NumberGeneration.productos_medios(semilla1, semilla2, n)
            
            self.mostrar_resultados_generacion("PRODUCTOS MEDIOS")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar números: {str(e)}")
    
    def generar_multiplicador_constante(self):
        try:
            n = self.n.get()
            semilla = self.semilla_multiplicador.get()
            constante = self.constante_multiplicador.get()
            
            self.numeros_generados, self.historial_generacion = NumberGeneration.multiplicador_constante(semilla, constante, n)
            
            self.mostrar_resultados_generacion("MULTIPLICADOR CONSTANTE")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar números: {str(e)}")
    
    def mostrar_resultados_generacion(self, metodo):
        self.text_resultados.delete(1.0, tk.END)
        self.text_resultados.insert(tk.END, f"GENERANDO NÚMEROS POR {metodo}\n", "title")
        self.text_resultados.insert(tk.END, "="*70 + "\n", "divider")
        
        for item in self.historial_generacion:
            if 'yi_cuadrado' in item:  # Cuadrados Medios
                self.text_resultados.insert(tk.END, 
                    f"Iteración {item['iteracion']}: {item['yi']}² = {item['yi_cuadrado']} -> {item['yi_estrella']} -> {item['ri']:.4f}\n")
            elif 'producto' in item and 'constante' in item:  # Multiplicador Constante
                self.text_resultados.insert(tk.END, 
                    f"Iteración {item['iteracion']}: {item['constante']}×{item['yi']} = {item['producto']} -> {item['yi_estrella']} -> {item['ri']:.4f}\n")
            else:  # Productos Medios
                self.text_resultados.insert(tk.END, 
                    f"Iteración {item['iteracion']}: {item['yi0']}×{item['yi1']} = {item['producto']} -> {item['yi_estrella']} -> {item['ri']:.4f}\n")
        
        self.text_resultados.insert(tk.END, "="*70 + "\n", "divider")
        self.text_resultados.insert(tk.END, f"Generados {len(self.numeros_generados)} números pseudoaleatorios\n", "success")
        self.text_resultados.insert(tk.END, f"Números: {[f'{x:.4f}' for x in self.numeros_generados]}\n", "highlight")
    
    # ==================== GENERACIÓN DE DISTRIBUCIONES DISCRETAS ====================
    
    def generar_bernoulli(self):
        try:
            n = self.n.get()
            p = self.p_bernoulli.get()
            self.numeros_generados = ProbabilityDistributions.bernoulli(n, p)
            
            self.mostrar_resultados_distribucion_discreta("DISTRIBUCIÓN BERNOULLI", f"p = {p}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar números Bernoulli: {str(e)}")
    
    def generar_binomial(self):
        try:
            n = self.n.get()
            trials = self.n_binomial.get()
            p = self.p_binomial.get()
            self.numeros_generados = ProbabilityDistributions.binomial(n, trials, p)
            
            self.mostrar_resultados_distribucion_discreta("DISTRIBUCIÓN BINOMIAL", f"ensayos = {trials}, p = {p}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar números Binomiales: {str(e)}")
    
    def generar_poisson(self):
        try:
            n = self.n.get()
            lambd = self.lambda_poisson.get()
            self.numeros_generados = ProbabilityDistributions.poisson(n, lambd)
            
            self.mostrar_resultados_distribucion_discreta("DISTRIBUCIÓN POISSON", f"λ = {lambd}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar números Poisson: {str(e)}")
    
    def mostrar_resultados_distribucion_discreta(self, distribucion, parametros=""):
        self.text_resultados.delete(1.0, tk.END)
        self.text_resultados.insert(tk.END, f"{distribucion}\n", "title")
        if parametros:
            self.text_resultados.insert(tk.END, f"Parámetros: {parametros}\n", "subtitle")
        self.text_resultados.insert(tk.END, "="*60 + "\n", "divider")
        
        self.text_resultados.insert(tk.END, f"Cantidad generada: {len(self.numeros_generados)}\n")
        
        # Calcular estadísticas para distribuciones discretas
        valores_unicos = list(set(self.numeros_generados))
        valores_unicos.sort()
        
        self.text_resultados.insert(tk.END, f"Valores únicos: {valores_unicos}\n")
        self.text_resultados.insert(tk.END, f"Valor mínimo: {min(self.numeros_generados)}\n")
        self.text_resultados.insert(tk.END, f"Valor máximo: {max(self.numeros_generados)}\n")
        self.text_resultados.insert(tk.END, f"Media: {np.mean(self.numeros_generados):.4f}\n")
        self.text_resultados.insert(tk.END, f"Desviación estándar: {np.std(self.numeros_generados):.4f}\n")
        
        # Frecuencias
        self.text_resultados.insert(tk.END, "\nFRECUENCIAS:\n", "subtitle")
        for valor in valores_unicos:
            frecuencia = self.numeros_generados.count(valor)
            proporcion = frecuencia / len(self.numeros_generados)
            self.text_resultados.insert(tk.END, f"Valor {valor}: {frecuencia} ocurrencias ({proporcion:.2%})\n")
        
        self.text_resultados.insert(tk.END, "\nPrimeros 15 números:\n", "subtitle")
        for i, num in enumerate(self.numeros_generados[:15]):
            self.text_resultados.insert(tk.END, f"{i+1:2d}: {num}\n")
        
        if len(self.numeros_generados) > 15:
            self.text_resultados.insert(tk.END, f"... y {len(self.numeros_generados) - 15} más\n")
    
    # ==================== AUTÓMATAS CELULARES ====================
    
    def generar_conway_aleatorio(self):
        try:
            size = self.grid_size.get()
            self.grid_conway = [[random.randint(0, 1) for _ in range(size)] for _ in range(size)]
            
            self.mostrar_grid_conway("GRID INICIAL ALEATORIO - CONWAY")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar grid: {str(e)}")
    
    def siguiente_generacion_conway(self):
        if self.grid_conway is None:
            messagebox.showwarning("Advertencia", "Primero genere un grid inicial")
            return
        
        try:
            self.grid_conway = CellularAutomata.conway_next_generation(self.grid_conway)
            self.mostrar_grid_conway("SIGUIENTE GENERACIÓN - CONWAY")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al calcular siguiente generación: {str(e)}")
    
    def simular_conway(self):
        if self.grid_conway is None:
            messagebox.showwarning("Advertencia", "Primero genere un grid inicial")
            return
        
        try:
            generations = self.generations.get()
            self.text_resultados.delete(1.0, tk.END)
            self.text_resultados.insert(tk.END, f"SIMULACIÓN DE {generations} GENERACIONES - CONWAY\n", "title")
            self.text_resultados.insert(tk.END, "="*50 + "\n", "divider")
            
            for gen in range(generations):
                live_cells = sum(sum(row) for row in self.grid_conway)
                self.text_resultados.insert(tk.END, f"Generación {gen+1}: {live_cells} células vivas\n")
                self.grid_conway = CellularAutomata.conway_next_generation(self.grid_conway)
            
            self.text_resultados.insert(tk.END, "="*50 + "\n", "divider")
            self.text_resultados.insert(tk.END, "Simulación completada\n", "success")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error en simulación: {str(e)}")
    
    def mostrar_grid_conway(self, titulo):
        self.text_resultados.delete(1.0, tk.END)
        self.text_resultados.insert(tk.END, f"{titulo}\n", "title")
        self.text_resultados.insert(tk.END, "="*50 + "\n", "divider")
        
        for row in self.grid_conway:
            row_str = ''.join('■' if cell else '□' for cell in row)
            self.text_resultados.insert(tk.END, row_str + "\n")
        
        live_cells = sum(sum(row) for row in self.grid_conway)
        total_cells = len(self.grid_conway) * len(self.grid_conway[0])
        self.text_resultados.insert(tk.END, "="*50 + "\n", "divider")
        self.text_resultados.insert(tk.END, f"Células vivas: {live_cells}/{total_cells}\n", "highlight")
    

    def visualizar_regla_30(self):
        try:
            length = self.grid_size.get()
            generations = self.generations.get()
            
            # Estado inicial: un solo 1 en el centro
            initial = [0] * length
            initial[length // 2] = 1
            
            results = CellularAutomata.rule_30(initial, generations)
            
            self.mostrar_automatas_completo(results, "REGLA DE 30")

        except Exception as e:
            messagebox.showerror("Error", f"Error en Regla 30: {str(e)}")

    def generar_regla_90(self):
        try:
            length = self.grid_size.get()
            # Estado inicial: patrón simple
            initial = [0] * length
            initial[length // 2] = 1
            
            self.numeros_generados = initial
            self.mostrar_estado_automatas(initial, "ESTADO INICIAL - REGLA 90")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar estado inicial: {str(e)}")

    def visualizar_regla_90(self):
        try:
            length = self.grid_size.get()
            generations = self.generations.get()
            
            # Estado inicial: patrón simple
            initial = [0] * length
            initial[length // 2] = 1
            
            results = CellularAutomata.rule_90(initial, generations)
            
            self.mostrar_automatas_completo(results, "REGLA DE 90")

        except Exception as e:
            messagebox.showerror("Error", f"Error en Regla 90: {str(e)}")

    def mostrar_estado_automatas(self, estado, titulo):
        self.text_resultados.delete(1.0, tk.END)
        self.text_resultados.insert(tk.END, f"{titulo}\n", "title")
        self.text_resultados.insert(tk.END, "="*50 + "\n", "divider")
        
        estado_str = ''.join('■' if cell else '□' for cell in estado)
        self.text_resultados.insert(tk.END, estado_str + "\n")
        
        self.text_resultados.insert(tk.END, "="*50 + "\n", "divider")
        self.text_resultados.insert(tk.END, f"Longitud: {len(estado)} células\n", "highlight")

    def mostrar_automatas_completo(self, results, titulo):
        self.text_resultados.delete(1.0, tk.END)
        self.text_resultados.insert(tk.END, f"{titulo} - {len(results)} GENERACIONES\n", "title")
        self.text_resultados.insert(tk.END, "="*60 + "\n", "divider")
        
        for i, estado in enumerate(results):
            estado_str = ''.join('■' if cell else '□' for cell in estado)
            self.text_resultados.insert(tk.END, f"Gen {i:3d}: {estado_str}\n")
        
        self.text_resultados.insert(tk.END, "="*60 + "\n", "divider")
        self.text_resultados.insert(tk.END, f"Visualización completada - {len(results)} generaciones\n", "success")

    # ==================== DISTRIBUCIONES DE PROBABILIDAD ====================

    def generar_uniformes(self):
        try:
            n = self.n.get()
            self.numeros_generados = ProbabilityDistributions.uniforme(n)
            
            self.mostrar_resultados_distribucion("DISTRIBUCIÓN UNIFORME")

        except Exception as e:
            messagebox.showerror("Error", f"Error al generar números uniformes: {str(e)}")

    def ejecutar_prueba_kerland(self):
        try:
            n = self.n.get()
            # Generar números uniformes para la prueba
            self.numeros_generados = ProbabilityDistributions.uniforme(n)
            resultado = KerlandTest.prueba_kerland(self.numeros_generados)
            
            self.text_resultados.delete(1.0, tk.END)
            self.text_resultados.insert(tk.END, "PRUEBA KERLAND - K'ERLAND\n", "title")
            self.text_resultados.insert(tk.END, "="*50 + "\n", "divider")
            self.text_resultados.insert(tk.END, f"{resultado}\n", "highlight")
            self.text_resultados.insert(tk.END, "="*50 + "\n", "divider")
            self.text_resultados.insert(tk.END, f"Números generados: {n}\n")
            self.text_resultados.insert(tk.END, f"Primeros 10 números: {[f'{x:.4f}' for x in self.numeros_generados[:10]]}\n")

        except Exception as e:
            messagebox.showerror("Error", f"Error en prueba Kerland: {str(e)}")

    def probar_secuencia_actual(self):
        if not self.numeros_generados:
            messagebox.showwarning("Advertencia", "Primero genere una secuencia de números")
            return
        
        try:
            resultado = KerlandTest.prueba_kerland(self.numeros_generados)
            
            self.text_resultados.delete(1.0, tk.END)
            self.text_resultados.insert(tk.END, "PRUEBA KERLAND - SECUENCIA ACTUAL\n", "title")
            self.text_resultados.insert(tk.END, "="*50 + "\n", "divider")
            self.text_resultados.insert(tk.END, f"{resultado}\n", "highlight")
            self.text_resultados.insert(tk.END, "="*50 + "\n", "divider")
            self.text_resultados.insert(tk.END, f"Longitud de secuencia: {len(self.numeros_generados)}\n")

        except Exception as e:
            messagebox.showerror("Error", f"Error en prueba Kerland: {str(e)}")

    def generar_exponenciales(self):
        try:
            n = self.n.get()
            lambd = self.lambda_exp.get()
            self.numeros_generados = ProbabilityDistributions.exponencial(n, lambd)
            
            self.mostrar_resultados_distribucion("DISTRIBUCIÓN EXPONENCIAL", f"λ = {lambd}")

        except Exception as e:
            messagebox.showerror("Error", f"Error al generar números exponenciales: {str(e)}")

    def generar_gamma(self):
        try:
            n = self.n.get()
            alpha = self.alpha_gamma.get()
            beta = self.beta_gamma.get()
            self.numeros_generados = ProbabilityDistributions.gamma(n, alpha, beta)
            
            self.mostrar_resultados_distribucion("DISTRIBUCIÓN GAMMA", f"α = {alpha}, β = {beta}")

        except Exception as e:
            messagebox.showerror("Error", f"Error al generar números gamma: {str(e)}")

    def generar_normales(self):
        try:
            n = self.n.get()
            mu = self.mu_normal.get()
            sigma = self.sigma_normal.get()
            self.numeros_generados = ProbabilityDistributions.normal(n, mu, sigma)
            
            self.mostrar_resultados_distribucion("DISTRIBUCIÓN NORMAL", f"μ = {mu}, σ = {sigma}")

        except Exception as e:
            messagebox.showerror("Error", f"Error al generar números normales: {str(e)}")

    def generar_weibull(self):
        try:
            n = self.n.get()
            alpha = self.alpha_weibull.get()
            beta = self.beta_weibull.get()
            self.numeros_generados = ProbabilityDistributions.weibull(n, alpha, beta)
            
            self.mostrar_resultados_distribucion("DISTRIBUCIÓN WEIBULL", f"α = {alpha}, β = {beta}")

        except Exception as e:
            messagebox.showerror("Error", f"Error al generar números Weibull: {str(e)}")

    def mostrar_resultados_distribucion(self, distribucion, parametros=""):
        self.text_resultados.delete(1.0, tk.END)
        self.text_resultados.insert(tk.END, f"{distribucion}\n", "title")
        if parametros:
            self.text_resultados.insert(tk.END, f"Parámetros: {parametros}\n", "subtitle")
        self.text_resultados.insert(tk.END, "="*60 + "\n", "divider")
        
        self.text_resultados.insert(tk.END, f"Cantidad generada: {len(self.numeros_generados)}\n")
        self.text_resultados.insert(tk.END, f"Mínimo: {min(self.numeros_generados):.4f}\n")
        self.text_resultados.insert(tk.END, f"Máximo: {max(self.numeros_generados):.4f}\n")
        self.text_resultados.insert(tk.END, f"Media: {np.mean(self.numeros_generados):.4f}\n")
        self.text_resultados.insert(tk.END, f"Desviación estándar: {np.std(self.numeros_generados):.4f}\n")
        
        self.text_resultados.insert(tk.END, "\nPrimeros 15 números:\n", "subtitle")
        for i, num in enumerate(self.numeros_generados[:15]):
            self.text_resultados.insert(tk.END, f"{i+1:2d}: {num:.6f}\n")
        
        if len(self.numeros_generados) > 15:
            self.text_resultados.insert(tk.END, f"... y {len(self.numeros_generados) - 15} más\n")

    # ==================== PRUEBAS ESTADÍSTICAS ====================

    def prueba_medias(self):
        if not self.numeros_generados:
            messagebox.showwarning("Advertencia", "Primero genere números aleatorios")
            return
        
        try:
            confianza = self.confianza.get()
            media, li, ls, z_alpha, pasa_prueba = StatisticalTests.media_test(self.numeros_generados, confianza)
            
            self.text_resultados.delete(1.0, tk.END)
            self.text_resultados.insert(tk.END, f"=== PRUEBA DE MEDIAS ({self.metodo_actual}) ===\n", "title")
            self.text_resultados.insert(tk.END, f"{'Cantidad de números:':<25} {len(self.numeros_generados):>10}\n")
            self.text_resultados.insert(tk.END, f"{'Media calculada:':<25} {media:.6f}\n")
            self.text_resultados.insert(tk.END, f"{'Límite inferior:':<25} {li:.6f}\n")
            self.text_resultados.insert(tk.END, f"{'Límite superior:':<25} {ls:.6f}\n")
            self.text_resultados.insert(tk.END, f"{'Valor Z_alpha:':<25} {z_alpha:.4f}\n")
            self.text_resultados.insert(tk.END, f"{'Nivel de confianza:':<25} {confianza}\n")
            
            if pasa_prueba:
                self.text_resultados.insert(tk.END, "✅ CONCLUSIÓN: Los números pasan la prueba de medias\n", "success")
            else:
                self.text_resultados.insert(tk.END, "❌ CONCLUSIÓN: Los números NO pasan la prueba de medias\n", "error")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error en prueba de medias: {str(e)}")

    def prueba_varianza(self):
        if not self.numeros_generados:
            messagebox.showwarning("Advertencia", "Primero genere números aleatorios")
            return
        
        try:
            confianza = self.confianza.get()
            varianza, li, ls, chi2_inf, chi2_sup, pasa_prueba = StatisticalTests.varianza_test(self.numeros_generados, confianza)
            
            self.text_resultados.delete(1.0, tk.END)
            self.text_resultados.insert(tk.END, f"=== PRUEBA DE VARIANZA ({self.metodo_actual}) ===\n", "title")
            self.text_resultados.insert(tk.END, f"{'Cantidad de números:':<25} {len(self.numeros_generados):>10}\n")
            self.text_resultados.insert(tk.END, f"{'Varianza calculada:':<25} {varianza:.6f}\n")
            self.text_resultados.insert(tk.END, f"{'Límite inferior:':<25} {li:.6f}\n")
            self.text_resultados.insert(tk.END, f"{'Límite superior:':<25} {ls:.6f}\n")
            self.text_resultados.insert(tk.END, f"{'Chi² inferior:':<25} {chi2_inf:.4f}\n")
            self.text_resultados.insert(tk.END, f"{'Chi² superior:':<25} {chi2_sup:.4f}\n")
            self.text_resultados.insert(tk.END, f"{'Nivel de confianza:':<25} {confianza}\n")
            
            if pasa_prueba:
                self.text_resultados.insert(tk.END, "✅ CONCLUSIÓN: Los números pasan la prueba de varianza\n", "success")
            else:
                self.text_resultados.insert(tk.END, "❌ CONCLUSIÓN: Los números NO pasan la prueba de varianza\n", "error")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error en prueba de varianza: {str(e)}")

    def prueba_uniformidad(self):
        if not self.numeros_generados:
            messagebox.showwarning("Advertencia", "Primero genere números aleatorios")
            return
        
        try:
            intervalos = self.intervalos_chi.get()
            confianza = self.confianza.get()
            frec_obs, frec_esp, chi2_calculado, chi2_critico, gl, bins, pasa_prueba = StatisticalTests.uniformidad_test(
                self.numeros_generados, intervalos, confianza)
            
            self.text_resultados.delete(1.0, tk.END)
            self.text_resultados.insert(tk.END, f"=== PRUEBA DE UNIFORMIDAD (CHI-CUADRADA) ({self.metodo_actual}) ===\n", "title")
            self.text_resultados.insert(tk.END, f"{'Cantidad de números:':<25} {len(self.numeros_generados):>10}\n")
            self.text_resultados.insert(tk.END, f"{'Número de intervalos:':<25} {intervalos:>10}\n")
            self.text_resultados.insert(tk.END, f"{'Frecuencia esperada:':<25} {frec_esp:.2f}\n")
            self.text_resultados.insert(tk.END, f"{'Chi-cuadrado calculado:':<25} {chi2_calculado:.4f}\n")
            self.text_resultados.insert(tk.END, f"{'Chi-cuadrado crítico:':<25} {chi2_critico:.4f}\n")
            self.text_resultados.insert(tk.END, f"{'Grados de libertad:':<25} {gl:>10}\n")
            self.text_resultados.insert(tk.END, f"{'Nivel de confianza:':<25} {confianza}\n")
            
            # Mostrar tabla de frecuencias
            self.text_resultados.insert(tk.END, "\nTABLA DE FRECUENCIAS:\n", "subtitle")
            self.text_resultados.insert(tk.END, f"{'Intervalo':<15} {'Frec. Observada':<15} {'Frec. Esperada':<15} {'Diferencia':<15}\n")
            self.text_resultados.insert(tk.END, "-"*60 + "\n")
            
            for i in range(intervalos):
                intervalo = f"[{bins[i]:.2f}-{bins[i+1]:.2f})"
                diferencia = (frec_obs[i] - frec_esp)**2 / frec_esp
                self.text_resultados.insert(tk.END, f"{intervalo:<15} {frec_obs[i]:<15.0f} {frec_esp:<15.2f} {diferencia:<15.4f}\n")
            
            if pasa_prueba:
                self.text_resultados.insert(tk.END, "✅ CONCLUSIÓN: Los números pasan la prueba de uniformidad\n", "success")
            else:
                self.text_resultados.insert(tk.END, "❌ CONCLUSIÓN: Los números NO pasan la prueba de uniformidad\n", "error")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error en prueba de uniformidad: {str(e)}")

    # ==================== VISUALIZACIÓN ====================

    def mostrar_histograma(self):
        if not self.numeros_generados:
            messagebox.showwarning("Advertencia", "Primero genere números aleatorios")
            return
        
        try:
            # Crear una nueva ventana para el histograma
            ventana_hist = tk.Toplevel(self.root)
            ventana_hist.title(f"Histograma - {self.metodo_actual}")
            ventana_hist.geometry("1000x800")
            ventana_hist.configure(bg=self.colors["bg_dark"])
            
            # Crear figura de matplotlib
            fig = Figure(figsize=(10, 8), dpi=100)
            ax = fig.add_subplot(111)
            
            # Generar histograma
            n_bins = min(20, len(self.numeros_generados) // 5)  # Ajustar número de bins
            n_bins = max(5, n_bins)  # Mínimo 5 bins
            
            n, bins, patches = ax.hist(self.numeros_generados, bins=n_bins, color=self.colors["accent"], 
                   edgecolor=self.colors["neon"], alpha=0.7, density=True)
            
            # Personalizar el gráfico
            ax.set_title(f'Distribución - {self.metodo_actual}', 
                        color=self.colors["text"], fontsize=14, pad=20)
            ax.set_xlabel('Valor', color=self.colors["text"], fontsize=12)
            ax.set_ylabel('Densidad de Frecuencia', color=self.colors["text"], fontsize=12)
            ax.tick_params(colors=self.colors["text"])
            
            # Estadísticas en el gráfico
            stats_text = f'n = {len(self.numeros_generados)}\nMedia = {np.mean(self.numeros_generados):.4f}\nDesv = {np.std(self.numeros_generados):.4f}'
            ax.text(0.02, 0.98, stats_text, transform=ax.transAxes, verticalalignment='top',
                   bbox=dict(boxstyle='round', facecolor=self.colors["bg_light"], alpha=0.8),
                   fontsize=10, color=self.colors["text"])
            
            # Cambiar color del fondo
            ax.set_facecolor(self.colors["bg_light"])
            fig.patch.set_facecolor(self.colors["bg_dark"])
            
            # Añadir cuadrícula
            ax.grid(True, alpha=0.3, color=self.colors["neon"])
            
            # Integrar matplotlib con tkinter
            canvas = FigureCanvasTkAgg(fig, master=ventana_hist)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # Añadir botón de cerrar
            btn_cerrar = self.crear_boton(ventana_hist, "Cerrar", ventana_hist.destroy)
            btn_cerrar.pack(pady=10)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al mostrar histograma: {str(e)}")

    # ==================== EXPORTACIÓN ====================

    def exportar_txt(self):
        if not self.numeros_generados:
            messagebox.showwarning("Advertencia", "Primero genere números aleatorios")
            return
        
        try:
            # Obtener el contenido del área de texto
            contenido = self.text_resultados.get(1.0, tk.END)
            
            # Solicitar al usuario dónde guardar el archivo
            archivo = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
                title="Guardar resultados como"
            )
            
            if archivo:
                # Guardar el contenido en el archivo
                with open(archivo, 'w', encoding='utf-8') as f:
                    f.write(f"Resultados de {self.metodo_actual}\n")
                    f.write(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write("="*50 + "\n")
                    f.write(contenido)
                    f.write("\n" + "="*50 + "\n")
                    f.write("Números generados:\n")
                    for i, num in enumerate(self.numeros_generados):
                        f.write(f"{i+1}: {num:.6f}\n")
                
                messagebox.showinfo("Éxito", f"Resultados exportados correctamente a:\n{archivo}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar a TXT: {str(e)}")

# ==================== FUNCIÓN PRINCIPAL ====================

def main():
    try:
        root = tk.Tk()
        app = AdvancedRandomNumberApp(root)
        root.mainloop()
    except Exception as e:
        print(f"Error al ejecutar la aplicación: {e}")
        input("Presiona Enter para salir...")

if __name__ == "__main__":
    main()