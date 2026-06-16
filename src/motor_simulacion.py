import pandas as pd
import numpy as np

def simular_escenario(
    nombre_ruta,
    stock_inicial,
    cpa,
    pvp,
    costo_adicional_combo,
    demanda_mensual,
    costo_almacen_unitario,
    wacc_mensual=0.01,
):
    """
    Motor de simulación de Business Intelligence para la liquidación de inventarios.
    Calcula mes a mes el vaciado de stock, costos operativos y financieros.
    """
    inventario = stock_inicial
    meses = [
        "Abril",
        "Mayo",
        "Junio",
        "Julio",
        "Agosto",
        "Septiembre",
        "Octubre",
        "Noviembre",
        "Diciembre",
        "Enero",
        "Febrero",
        "Marzo"
    ]
    idx_mes = 0

    registros = []
    costo_total_unitario = cpa + costo_adicional_combo

    while inventario > 0:
        mes_actual = meses[idx_mes] if idx_mes < len(meses) else f"Mes_{idx_mes + 1}"

        # 1. Ventas reales del mes (restringidas por el stock disponible)
        ventas_mes = min(inventario, demanda_mensual)

        # 2. Costo Físico de Almacenamiento (según el stock con el que inicia el mes)
        costo_almacen_mes = inventario * costo_almacen_unitario

        # 3. Costo Financiero de Capital (WACC aplicado al capital atrapado en este stock inicial)
        capital_atrapado_mes = inventario * cpa
        costo_capital_mes = capital_atrapado_mes * wacc_mensual

        # 4. Flujo de Caja e Ingresos
        ingreso_bruto = ventas_mes * pvp
        costo_bienes_vendidos = ventas_mes * costo_total_unitario

        # Margen Operativo Neto del Mes (fórmula estándar de retail)
        margen_neto_mes = (ingreso_bruto - costo_bienes_vendidos) - costo_almacen_mes

        registros.append(
            {
                "Ruta": nombre_ruta,
                "Mes": mes_actual,
                "Stock Inicial": inventario,
                "Ventas": ventas_mes,
                "Precio Venta": pvp,
                "Ingreso Bruto": ingreso_bruto,
                "Costo Almacén": costo_almacen_mes,
                "Costo Capital": costo_capital_mes,
                "Margen Neto": margen_neto_mes,
                "Stock Final": inventario - ventas_mes,
            }
        )

        inventario -= ventas_mes
        idx_mes += 1

    if inventario == 0:
        mes_actual = meses[idx_mes] if idx_mes < len(meses) else f"Mes_{idx_mes + 1}"
        registros.append(
            {
                "Ruta": nombre_ruta,
                "Mes": mes_actual,
                "Stock Inicial": 0,
                "Ventas": 0,
                "Precio Venta": pvp,
                "Ingreso Bruto": 0,
                "Costo Almacén": 0,
                "Costo Capital": 0,
                "Margen Neto": 0,
                "Stock Final": 0,
            }
        )


    return pd.DataFrame(registros)


def calcular_matriz_pagos(parametros_rutas, escenarios_demanda, stock_base, cpa_base, costo_almacen, wacc):
    """
    Construye la matriz de pagos (Margen Neto Total) simulando cada ruta bajo cada estado de demanda.
    parametros_rutas: dict con { "Ruta": {"pvp": X, "combo": Y} }
    escenarios_demanda: dict con { "Alta": {"Ruta A": 600, ...}, "Media": {...}, "Baja": {...} }
    """
    matriz = []
    
    for ruta, params in parametros_rutas.items():
        fila = {"Alternativa": ruta}
        for escenario, demandas in escenarios_demanda.items():
            demanda = demandas[ruta]
            df_sim = simular_escenario(
                nombre_ruta=ruta,
                stock_inicial=stock_base,
                cpa=cpa_base,
                pvp=params["pvp"],
                costo_adicional_combo=params["combo"],
                demanda_mensual=demanda,
                costo_almacen_unitario=costo_almacen,
                wacc_mensual=wacc
            )
            # El pago es la suma del margen neto de todos los meses simulados
            pago_total = df_sim["Margen Neto"].sum()
            fila[escenario] = pago_total
        matriz.append(fila)
        
    df_matriz = pd.DataFrame(matriz).set_index("Alternativa")
    return df_matriz


def analisis_teoria_decisiones(df_matriz, probabilidades, alpha_hurwicz=0.7):
    """
    Aplica los criterios de decisión bajo incertidumbre y riesgo a la matriz de pagos.
    """
    resultados = pd.DataFrame(index=df_matriz.index)
    
    # 1. Optimista (Maximax)
    resultados["Maximax"] = df_matriz.max(axis=1)
    
    # 2. Pesimista / Wald (Maximin)
    resultados["Maximin"] = df_matriz.min(axis=1)
    
    # 3. Laplace (Probabilidades iguales)
    resultados["Laplace"] = df_matriz.mean(axis=1)
    
    # 4. Hurwicz
    resultados["Hurwicz"] = (alpha_hurwicz * resultados["Maximax"]) + ((1 - alpha_hurwicz) * resultados["Maximin"])
    
    # 5. Valor Monetario Esperado (VME - Riesgo)
    # probabilities es dict: {"Alta": 0.3, "Media": 0.5, "Baja": 0.2}
    vme = np.zeros(len(df_matriz))
    for col in df_matriz.columns:
        vme += df_matriz[col] * probabilidades[col]
    resultados["VME"] = vme
    
    # 6. Savage (Arrepentimiento / Pérdida de Oportunidad)
    df_max_columnas = df_matriz.max(axis=0)
    df_savage = df_max_columnas - df_matriz
    resultados["Savage (Max Arrepentimiento)"] = df_savage.max(axis=1)
    
    # Formatear matriz de Savage
    df_savage.index.name = "Alternativa"
    
    return resultados, df_savage
