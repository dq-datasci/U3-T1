# BI Simulator - Teoría de Decisiones (Unidad 3)

Este proyecto aborda un Caso de Estudio sobre el vaciado de inventario de 1,000 unidades de un producto estancado (Smartphone). Para resolver el dilema de qué ruta tomar (Finanzas, Marketing o Comercial), el proyecto implementa un motor de simulación en Python y genera reportes ejecutivos en R (Quarto), abarcando tanto modelos deterministas como estocásticos (Teoría de Decisiones bajo Incertidumbre y Riesgo).

## 🚀 Instalación y Requisitos

Este proyecto requiere tener instalado Python (>=3.12), R, y Quarto CLI.

1. **Clonar o descargar** este repositorio.
2. **Instalar dependencias de Python** (se recomienda usar `uv`):
   ```bash
   uv sync
   ```
   Si no usa `uv`, instale las dependencias desde `pyproject.toml` usando pip (pandas, numpy, rich, matplotlib, seaborn, ipython, tabulate).
3. **Instalar dependencias de R**:
   Abra R o RStudio en la raíz del proyecto y ejecute:
   ```R
   renv::restore()
   ```
4. **Instalar Quarto** (para compilar los reportes en PDF).

## 🛠 Arquitectura Híbrida

Este proyecto emplea Python para el **procesamiento matemático de matrices de decisión** y la Interfaz de Línea de Comandos (CLI). Emplea R (Quarto) para la **diagramación de reportes corporativos y gráficos**. Puede leer la justificación técnica detallada en: `docs/arquitectura_hibrida.md`.

## 🖥 Uso del Simulador Interactivo

El proyecto incluye un Menú Interactivo (CLI) programado con `rich`.

```bash
python main.py
```

Al ejecutarlo, verá un menú con las siguientes opciones:

1. **Ejecutar Caso Base (Determinista):** Ejecuta la simulación asumiendo que la demanda es constante. Genera un archivo CSV y compila el reporte básico (`reports/report_basico.qmd`) de 2 páginas respondiendo la tarea original.
2. **Ejecutar Caso Estocástico (Incertidumbre):** Ejecuta la simulación bajo Demanda Alta, Media y Baja. Calcula la Matriz de Pagos, VME, Maximax, Maximin, Laplace y Savage. Compila el reporte avanzado (`reports/report_avanzado.qmd`).
3. **Salir.**

## 📂 Estructura del Proyecto

- `src/motor_simulacion.py`: Contiene el simulador financiero y las fórmulas de la Unidad 3 de Teoría de Decisiones.
- `run_pipeline.py`: Scripts de orquestación de datos.
- `main.py`: Punto de entrada de la aplicación y Menú Interactivo.
- `reports/report_basico.qmd`: Plantilla Quarto para el Reporte Base de 2 Planas.
- `reports/report_avanzado.qmd`: Plantilla Quarto para el Reporte Analítico de Teoría de Decisiones.
- `docs/arquitectura_hibrida.md`: Explicación de la arquitectura del proyecto.
- `data/processed/`: Carpeta (autogenerada) donde se guardan los resultados matriciales.