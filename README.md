# MANUAL DE USUARIO
## Calculadora de Numeros Pseudoaleatorios

## INTRODUCCION
Aplicacion para generar numeros pseudoaleatorios con diferentes metodos y distribuciones.

## REQUISITOS
- Python 3.8 o superior
- Librerias: numpy, matplotlib

## INSTALACION
1. Instalar Python desde python.org
2. Abrir terminal y ejecutar:
   pip install numpy matplotlib
3. Ejecutar el programa:
   python CALCULADORA_2.py

## INTERFAZ PRINCIPAL

### PESTAÑA 1: METODOS BASICOS
1. Cuadrados Medios - Genera numeros con semilla al cuadrado
2. Productos Medios - Usa dos semillas iniciales
3. Multiplicador Constante - Semilla por constante fija
4. Prueba Kerland - Detecta patrones en secuencias
5. Pruebas Estadisticas - Valida calidad de numeros

### PESTAÑA 2: AUTOMATAS CELULARES
6. Juego de la Vida - Simulacion de Conway
7. Regla de 30 - Generador de patrones
8. Regla de 90 - Automata simple

### PESTAÑA 3: DISTRIBUCIONES CONTINUAS
9. Uniforme - Numeros entre 0 y 1 igual probabilidad
10. Exponencial - Para tiempos entre eventos
11. Gamma - Suma de exponenciales
12. Normal - Distribucion en forma de campana
13. Weibull - Para analisis de confiabilidad

### PESTAÑA 4: DISTRIBUCIONES DISCRETAS
14. Bernoulli - Resultados si/no (0 o 1)
15. Binomial - Conteo de exitos en varios intentos
16. Poisson - Eventos en intervalo de tiempo

## COMO USAR CADA METODO

### CUADRADOS MEDIOS
1. Ingrese cantidad de numeros (n)
2. Ingrese semilla (4 digitos recomendado)
3. Click en "Generar Numeros"

Ejemplo:
n = 15
Semilla = 5115

### PRODUCTOS MEDIOS
1. Ingrese cantidad (n)
2. Ingrese Semilla 1 y Semilla 2
3. Click en "Generar Numeros"

### MULTIPLICADOR CONSTANTE
1. Ingrese cantidad (n)
2. Ingrese Semilla
3. Ingrese Constante
4. Click en "Generar Numeros"

## DISTRIBUCIONES

### BERNOULLI (14)
- n: cantidad de numeros
- p: probabilidad de exito (0 a 1)
Ejemplo: n=100, p=0.3

### BINOMIAL (15)
- n: cantidad de numeros
- Ensayos: numero de intentos
- p: probabilidad de exito
Ejemplo: n=50, ensayos=10, p=0.5

### POISSON (16)
- n: cantidad de numeros
- Lambda: tasa promedio de eventos
Ejemplo: n=100, lambda=2.5

### UNIFORME (9)
- Solo ingrese cantidad (n)
- Genera entre 0 y 1

### EXPONENCIAL (10)
- n: cantidad
- Lambda: parametro de tasa
Ejemplo: n=100, lambda=1.0

### NORMAL (12)
- n: cantidad
- Media: valor promedio
- Desviacion: dispersion
Ejemplo: n=100, media=0, desviacion=1

## AUTOMATAS CELULARES

### JUEGO DE LA VIDA (6)
1. Ingrese tamaño del grid (ej: 20)
2. Ingrese generaciones (ej: 50)
3. Click en "Generar Grid Aleatorio"
4. Use "Siguiente Generacion" para avanzar

### REGLA 30 (7)
1. Ingrese longitud inicial
2. Ingrese generaciones
3. Click en "Visualizar Regla 30"

### REGLA 90 (8)
Similar a Regla 30

## PRUEBAS ESTADISTICAS

### PRUEBA DE MEDIAS
Verifica si la media es 0.5
1. Ingrese nivel de confianza (0.95)
2. Click en "Ejecutar Prueba de Medias"

### PRUEBA DE VARIANZA
Evalua dispersion de numeros
1. Ingrese nivel de confianza
2. Click en "Ejecutar Prueba de Varianza"

### PRUEBA DE UNIFORMIDAD
Divide en intervalos y compara
1. Ingrese numero de intervalos (10)
2. Ingrese nivel de confianza (0.95)
3. Click en "Ejecutar Prueba de Uniformidad"

## VISUALIZACION

### HISTOGRAMA
Muestra distribucion de numeros
1. Genere numeros primero
2. Click en "Mostrar Histograma"
3. Nueva ventana muestra grafico

## EXPORTAR RESULTADOS

### GUARDAR EN TXT
1. Genere numeros
2. Click en "Exportar a TXT"
3. Seleccione ubicacion y nombre
4. Archivo incluye fecha, parametros y resultados

## SOLUCION DE PROBLEMAS

### ERROR: No module named 'numpy'
Solucion: Ejecute en terminal:
pip install numpy matplotlib

### ERROR: Valores no validos
Verifique:
- Numeros enteros donde se requieren
- Probabilidades entre 0 y 1
- Semillas positivas

### BOTONES NO RESPONDEN
1. Cierre y reinicie aplicacion
2. Verifique ventanas emergentes ocultas

## EJEMPLOS PRACTICOS

### EJEMPLO 1: LANZAMIENTO DE MONEDA
1. Seleccione Bernoulli (14)
2. n = 100, p = 0.5
3. Click "Generar Numeros Bernoulli"
4. Ver histograma

### EJEMPLO 2: CALIDAD DE GENERADOR
1. Use Cuadrados Medios (1)
2. n = 100, semilla = 1234
3. Click "Generar Numeros"
4. Click "Pruebas Estadisticas"
5. Ejecute las tres pruebas

### EJEMPLO 3: SIMULACION CONWAY
1. Seleccione Juego de la Vida (6)
2. Tamaño = 25, Generaciones = 30
3. Click "Generar Grid Aleatorio"
4. Click "Simular Multiple Generaciones"

## PARAMETROS RECOMENDADOS

### SEMILLAS
- Use numeros de 4 digitos
- Ejemplos: 1234, 5678, 9876

### CANTIDAD DE NUMEROS
- Pruebas basicas: 15-50
- Pruebas estadisticas: 100-1000
- Distribuciones: 100-500

### PROBABILIDADES
- Bernoulli: 0.3 a 0.7
- Binomial: 0.1 a 0.9
- Lambda Poisson: 1 a 5

## CONSEJOS

1. Siempre pruebe con diferentes semillas
2. Para analisis serio, genere al menos 100 numeros
3. Use pruebas estadisticas para validar calidad
4. Exporte resultados para documentacion
5. Experimente con diferentes parametros

## INTERPRETACION DE RESULTADOS

### PRUEBAS ESTADISTICAS
- EXITO: Los numeros pasan la prueba
- FALLO: Revise parametros o metodo

### HISTOGRAMA
- Distribucion uniforme: barras similares
- Distribucion normal: forma de campana
- Distribucion exponencial: decae rapido

### AUTOMATAS
- Celula viva: cuadro negro
- Celula muerta: cuadro blanco
- Generacion: cada fila muestra un paso

## FUNCIONES DE BOTONES

### EN CADA PANTALLA
- Generar Numeros: Crea la secuencia
- Mostrar Histograma: Grafica distribucion
- Pruebas Estadisticas: Valida calidad
- Exportar a TXT: Guarda resultados
- Atras: Regresa al menu principal

## FORMATO DE RESULTADOS

### EN PANTALLA
- Metodo usado
- Parametros ingresados
- Numeros generados
- Estadisticas basicas
- Resultado de pruebas

### EN ARCHIVO TXT
- Fecha y hora
- Metodo y parametros
- Resultados completos
- Lista de numeros

## LIMITACIONES

1. Metodos basicos pueden tener ciclos cortos
2. Distribuciones discretas solo generan numeros enteros
3. Histogramas para distribuciones discretas muestran conteos
4. Conway puede estabilizarse rapidamente

## USOS TIPICOS

### EDUCACION
- Demostrar metodos de generacion
- Enseñar distribuciones de probabilidad
- Mostrar automatas celulares

### INVESTIGACION
- Probar calidad de generadores
- Simular procesos aleatorios
- Analizar patrones en secuencias

### PRACTICA
- Ejercicios de estadistica
- Simulaciones Monte Carlo
- Analisis de datos

## TECLAS RAPIDAS

No hay teclas rapidas, solo uso de mouse
- Click izquierdo: seleccionar
- Scroll: desplazar en area de texto

## ACTUALIZACIONES

Para actualizar librerias:
pip install --upgrade numpy matplotlib

## CONTACTO

Equipo de desarrollo:
- Kevin William Fernandez
- Julio Cesa...
- Alan Yami...

## LICENCIA

Uso educativo y de investigacion.

## FIN DEL MANUAL

Para comenzar:
1. Ejecute el programa
2. Seleccione un metodo
3. Ingrese parametros
4. Genere numeros
5. Analice resultados

Recuerde: Los numeros son pseudoaleatorios, no verdaderamente aleatorios.
