# Importación de librerías necesarias para el proyecto
import pandas as pd            # Manejo de datos y fechas
import numpy as np             # Operaciones numéricas y aleatorias
import matplotlib.pyplot as plt # Graficación de datos
import yfinance as yf          # Para descargar datos financieros

# Obtenemos la fecha actual
hoy = pd.Timestamp.today()

# Calculamos la fecha de hace 365 días
inicio = hoy - pd.Timedelta(days=365)

# Convertimos la fecha al formato AAAA-MM-DD
fecha_inicio = inicio.strftime('%Y-%m-%d')

# Definimos el símbolo bursátil a descargar
simbolo = "AAPL"

# Descargamos los datos históricos desde 'inicio' hasta 'hoy'
df_stock = yf.download(
    tickers = simbolo,   # Activo financiero
    start = inicio,      # Fecha inicial
    end = hoy,           # Fecha final
    progress = False,    # Quita la barra de progreso visual
    session = None       # Deja que yfinance maneje la sesión por defecto
)[["Close"]].copy()      # Solo nos quedamos con la columna "Close"

# Calculamos los retornos logarítmicos:
# ln(Precio_hoy / Precio_ayer)
df_stock["returns"] = np.log(df_stock["Close"] / df_stock["Close"].shift(1))

# Eliminamos la primera fila porque queda un NaN por el shift
df_stock = df_stock.iloc[1:]

# Calculamos la media del retorno diario (promedio)
promedio_retorno = df_stock["returns"].mean()

# Calculamos la desviación estándar del retorno diario (volatilidad)
desviacion_estandar = df_stock["returns"].std()

# ----------------------------------------------------------
# FUNCIÓN DE SIMULACIÓN MONTECARLO
# ----------------------------------------------------------

def simulacion_montecarlo(df_precios, n_simulaciones=10000, n_dias=30, mu=0, sigma=1):
    """
    Simula precios futuros usando el método de Montecarlo.
    
    Parámetros:
    - df_precios: serie de precios históricos
    - n_simulaciones: número de trayectorias simuladas
    - n_dias: días a simular
    - mu: retorno promedio diario
    - sigma: desviación estándar diaria
    """

    # Obtenemos el último precio como punto de partida
    precio_inicial = df_precios.iloc[-1]

    # Creamos una matriz donde cada fila es una simulación
    precios_simulados = np.zeros((n_simulaciones, n_dias))

    # Cada simulación inicia con el precio actual
    precios_simulados[:, 0] = precio_inicial
    
    # Generamos el precio simulado para cada día siguiente
    for i in range(1, n_dias):
        # Precio(t) = Precio(t-1) * (1 + retorno aleatorio)
        precios_simulados[:, i] = precios_simulados[:, i-1] * (1 + np.random.normal(mu, sigma, n_simulaciones))

    return precios_simulados

# Ejecutamos la simulación Montecarlo:
# 10,000 escenarios posibles a 30 días
precios_simulados = simulacion_montecarlo(
    df_stock["Close"],
    n_simulaciones=10000,
    n_dias=30,
    mu=promedio_retorno,
    sigma=desviacion_estandar
)

# Aplanamos todas las simulaciones EXCEPTO el día inicial
# Esto crea una lista enorme de precios futuros simulados
precios_simulados_flat = precios_simulados[:, 1:].flatten()

# Calculamos el percentil 5 => peor 5% de todos los precios simulados
limite_inferior_5 = np.percentile(precios_simulados_flat, 5)

# Imprimimos la fecha de inicio
print(f"Fecha de Inicio de la Simulación: {fecha_inicio}")

# Mostramos el resultado del análisis de riesgo general
print(f"El 95% de los precios simulados serán superiores a {limite_inferior_5:.2f}")

# Percentil 2.5% => límite inferior del intervalo de confianza del 95%
limite_inferior_2_5 = np.percentile(precios_simulados[:, -1], 2.5)

# Percentil 97.5% => límite superior del intervalo de confianza del 95%
limite_inferior_97_5 = np.percentile(precios_simulados[:, -1], 97.5)

# Mostramos intervalo de confianza del precio en el último día
print(f"95% de confianza de que el precio estará entre {limite_inferior_2_5:.2f} y {limite_inferior_97_5:.2f}")

# Calculamos el precio esperado (promedio) al final del día 30
precio_promedio = np.mean(precios_simulados[:, -1])

# Mostramos ese valor esperado
print(f"Precio promedio de la ultima simulacion: {precio_promedio:.2f}")

# -------------------------------
# Gráfica de la simulación
# -------------------------------

plt.figure(figsize=(12, 8))  # Tamaño grande de la figura

# Dibujamos todas las simulaciones transpuestas (cada simulación = una línea)
plt.plot(pd.DataFrame(precios_simulados.T), color="grey", alpha=0.5)  # Líneas grises semitransparentes

# Etiquetas de los ejes
plt.xlabel("Número de Días")
plt.ylabel(f"Precio de {simbolo}")

# Añadimos líneas horizontales con valores importantes
plt.axhline(limite_inferior_97_5, color="green", linestyle="--")   # Límite superior 95%
plt.axhline(limite_inferior_5, color="orange", linestyle="--")     # Percentil 5 general
plt.axhline(limite_inferior_2_5, color="red", linestyle="--")      # Límite inferior 95%
plt.axhline(precio_promedio, color="blue", linestyle="--")         # Precio promedio final

# Mostramos la gráfica
plt.show()
