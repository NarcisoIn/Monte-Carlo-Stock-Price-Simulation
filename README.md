# Monte Carlo Stock Price Simulation
![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-blue?logo=numpy)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-purple?logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange)
![yfinance](https://img.shields.io/badge/API-Yahoo%20Finance-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
---

Este proyecto implementa una **simulación Monte Carlo** en Python para estimar posibles escenarios futuros del precio de una acción, utilizando datos históricos obtenidos desde Yahoo Finance.

El objetivo principal es **analizar el riesgo y el comportamiento esperado del precio** en un horizonte de corto plazo, a partir de retornos logarítmicos y simulaciones estadísticas.

---

## Características

- Descarga automática de datos históricos con `yfinance`
- Cálculo de retornos logarítmicos
- Estimación de volatilidad y retorno promedio
- Simulación Monte Carlo con miles de escenarios
- Cálculo de intervalos de confianza
- Visualización gráfica de trayectorias simuladas

---

## Metodología

1. Se descargan los precios históricos de cierre de la acción.
2. Se calculan los retornos logarítmicos diarios.
3. Se estima la media y desviación estándar del retorno.
4. Se simulan miles de trayectorias futuras usando el método de Monte Carlo.
5. Se analizan percentiles e intervalos de confianza del precio futuro.
6. Se visualizan los resultados mediante gráficas.

---

## Ejemplo de análisis

- Percentil 5% del precio simulado (escenario pesimista)
- Intervalo de confianza del 95% del precio final
- Precio promedio esperado al final del periodo de simulación

---

## Tecnologías utilizadas

- Python 3
- pandas
- numpy
- matplotlib
- yfinance

---

## Ejecución

1. Instalar dependencias:
   ```bash
   pip install pandas numpy matplotlib yfinance
2. Ejecutar el script
    ```bash
    python3 ./Monte-Carlo-Stock-Price-Simulation.py