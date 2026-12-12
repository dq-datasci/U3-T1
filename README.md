# BI Simulator - Teoría de Decisiones (Unidad 3)

> **EN —** Decision-support simulator for a business case: how to liquidate 1,000 units of a stalled
> smartphone inventory through a Finance, Marketing or Commercial route. A Python engine runs a
> deterministic base case and a stochastic case (high/medium/low demand), builds the payoff matrix
> and applies decision rules under uncertainty and risk (EMV, Maximax, Maximin, Laplace, Savage);
> R/Quarto turns the results into executive PDF reports. Interactive CLI built with `rich`;
> reproducible environments with `uv` (Python) and `renv` (R). Result: the Commercial route has the
> highest expected value (EMV ≈ $199.7k), narrowly ahead of Marketing; Finance has a negative EMV.

![EMV por ruta](docs/img/vme_barplot.png)

📄 **Informes en línea:** https://dq-datasci.github.io/U3-T1/ (generados a partir de la simulación; ninguna cifra está escrita a mano)

Este proyecto aborda un Caso de Estudio sobre el vaciado de inventario de 1,000 unidades de un producto estancado (Smartphone). Para resolver el dilema de qué ruta tomar (Finanzas, Marketing o Comercial), el proyecto implementa un motor de simulación en Python y genera reportes ejecutivos en R (Quarto), abarcando tanto modelos deterministas como estocásticos (Teoría de Decisiones bajo Incertidumbre y Riesgo).

## 🚀 Instalación y Requisitos

Este proyecto requiere tener instalado Python (>=3.12), R, y Quarto CLI.

1. **Clonar este repositorio** vía SSH:
   ```bash
   git clone git@github.com:dq-datasci/U3-T1.git
   cd U3-T1
   ```
2. **Instalar dependencias de Python** (se recomienda usar `uv`):
   ```bash
   # Si no tiene uv instalado: curl -LsSf https://astral.sh/uv/install.sh | sh
   uv sync
   ```
   *Nota: Si no usa `uv`, instale las dependencias manualmente usando pip (pandas, numpy, rich, matplotlib, seaborn, ipython, tabulate).*
3. **Instalar dependencias de R**:
   Abra R o RStudio en la raíz del proyecto y ejecute:
   ```R
   # Si no tiene renv instalado: install.packages("renv")
   renv::restore()
   ```
4. **Instalar Quarto y LaTeX** (para compilar los reportes en PDF):
   - Instale [Quarto CLI](https://quarto.org/docs/get-started/).
   - Instale TinyTeX ejecutando en su terminal: `quarto install tinytex`

## 🛠 Arquitectura Híbrida

Este proyecto emplea Python para el **procesamiento matemático de matrices de decisión** y la Interfaz de Línea de Comandos (CLI). Emplea R (Quarto) para la **diagramación de reportes corporativos y gráficos**. Puede leer la justificación técnica detallada en: `docs/arquitectura_hibrida.md`.

## 🖥 Uso del Simulador Interactivo

El proyecto incluye un Menú Interactivo (CLI) programado con `rich`.

```bash
python main.py
```

Al ejecutarlo, verá un menú con las siguientes opciones:

1. **Ejecutar Caso Base (Determinista):** Ejecuta la simulación asumiendo que la demanda es constante. Genera un archivo CSV y compila el reporte básico (`reports/report_basico.qmd`) de 2 páginas respondiendo la tarea original, el cual se guardará en la carpeta `output/`.
2. **Ejecutar Caso Estocástico (Incertidumbre):** Ejecuta la simulación bajo Demanda Alta, Media y Baja. Calcula la Matriz de Pagos, VME, Maximax, Maximin, Laplace y Savage. Compila el reporte avanzado (`reports/report_avanzado.qmd`) y lo guarda en `output/`.
3. **Salir.**

## 📂 Estructura del Proyecto

```text
U3-T1/
├── README.md
├── main.py
├── pyproject.toml
├── uv.lock
├── renv.lock
├── data/
│   ├── processed/          # CSVs generados automáticamente por la simulación
│   └── raw/                # Datos en crudo
├── docs/
│   └── arquitectura_hibrida.md
├── notebooks/              
│   ├── report_avanzado.qmd # Análisis profundo y Teoría de Decisiones
│   └── report_basico.qmd   # Reporte Base de 2 Planas
├── output/                 
│   ├── figures/            # Gráficos y figuras exportadas por Quarto
│   └── reports/            # Reportes PDF generados listos para entregar
└── src/
    ├── __init__.py
    ├── motor_simulacion.py
    └── run_pipeline.py
```
## Licencia

[MIT](LICENSE) · Autor: [David Quintela](https://github.com/dq-datasci)
