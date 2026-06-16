import os
import pandas as pd
from src.motor_simulacion import simular_escenario, calcular_matriz_pagos, analisis_teoria_decisiones

# Parámetros Globales (Extraídos del ERP virtual)
STOCK_BASE = 1000
CPA_BASE = 500.0
PVP_BASE = 800.0
COSTO_ALMACEN = 10.0
WACC = 0.01

PARAMETROS_RUTAS = {
    "Ruta A (Finanzas)": {"pvp": 480.0, "combo": 0.0},
    "Ruta B (Marketing)": {"pvp": 800.0, "combo": 70.0},
    "Ruta C (Comercial)": {"pvp": 800.0, "combo": 60.0}
}


def ejecutar_caso_base():
    """
    Ejecuta el caso determinista clásico (como en la tarea inicial).
    Demanda mensual estática asumida por el caso de estudio original.
    """
    df_a = simular_escenario("Ruta A (Finanzas)", STOCK_BASE, CPA_BASE, 480.0, 0.0, 500, COSTO_ALMACEN, WACC)
    df_b = simular_escenario("Ruta B (Marketing)", STOCK_BASE, CPA_BASE, 800.0, 70.0, 200, COSTO_ALMACEN, WACC)
    df_c = simular_escenario("Ruta C (Comercial)", STOCK_BASE, CPA_BASE, 800.0, 60.0, 150, COSTO_ALMACEN, WACC)

    df_consolidado = pd.concat([df_a, df_b, df_c], ignore_index=True)
    os.makedirs("data/processed", exist_ok=True)
    ruta_salida = "data/processed/simulacion_base.csv"
    df_consolidado.to_csv(ruta_salida, index=False)
    
    return ruta_salida


def ejecutar_caso_estocastico():
    """
    Ejecuta el caso con incertidumbre y riesgo (Unidad 3 Teoría de Decisiones).
    Calcula Matriz de Pagos, Maximax, Maximin, Laplace, Savage y VME.
    """
    escenarios_demanda = {
        "Demanda Alta": {"Ruta A (Finanzas)": 600, "Ruta B (Marketing)": 300, "Ruta C (Comercial)": 250},
        "Demanda Media": {"Ruta A (Finanzas)": 500, "Ruta B (Marketing)": 200, "Ruta C (Comercial)": 150},
        "Demanda Baja": {"Ruta A (Finanzas)": 300, "Ruta B (Marketing)": 100, "Ruta C (Comercial)": 80}
    }
    
    probabilidades = {
        "Demanda Alta": 0.3,
        "Demanda Media": 0.5,
        "Demanda Baja": 0.2
    }
    
    # 1. Calcular Matriz de Pagos
    df_matriz = calcular_matriz_pagos(
        PARAMETROS_RUTAS, escenarios_demanda, STOCK_BASE, CPA_BASE, COSTO_ALMACEN, WACC
    )
    
    # 2. Análisis de Teoría de Decisiones
    df_resultados, df_savage = analisis_teoria_decisiones(df_matriz, probabilidades, alpha_hurwicz=0.7)
    
    # 3. Exportar resultados
    os.makedirs("data/processed", exist_ok=True)
    ruta_matriz = "data/processed/matriz_pagos.csv"
    ruta_savage = "data/processed/matriz_savage.csv"
    ruta_resultados = "data/processed/analisis_decisiones.csv"
    
    df_matriz.to_csv(ruta_matriz)
    df_savage.to_csv(ruta_savage)
    df_resultados.to_csv(ruta_resultados)
    
    return ruta_matriz, ruta_savage, ruta_resultados
