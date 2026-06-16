# Arquitectura Híbrida: Python vs R en Business Intelligence

Este proyecto utiliza un enfoque híbrido combinando Python y R para aprovechar las fortalezas únicas de cada ecosistema. A continuación, se detalla por qué se eligió esta arquitectura y en qué destaca cada lenguaje, aplicándolo al contexto específico de este caso de estudio.

## 🐍 El Rol de Python: Motor Computacional e Interfaz

En este proyecto, Python actúa como el **cerebro lógico y matemático**.

### ¿En qué destaca Python de forma general?
- **Programación Orientada a Objetos (OOP) y Estructuras de Datos:** Ideal para construir motores de simulación escalables y modulares.
- **Automatización e Integración (Backend):** Excelente para automatizar flujos de trabajo, crear interfaces de línea de comandos (CLI) o conectarse a APIs y bases de datos.
- **Procesamiento de Datos Complejo:** A través de bibliotecas como `pandas` o `numpy`, maneja transformaciones matriciales de gran volumen con rapidez.

### ¿Cómo se aplica Python en este proyecto específico?
1. **Motor de Simulación (`src/motor_simulacion.py`):** Python se encarga de simular mes a mes la caída del inventario, los costos de almacenaje y el margen neto para cada ruta estratégica.
2. **Matrices de Pago y Teoría de Decisiones:** Python construye la matriz de contingencia (Demanda Alta, Media, Baja frente a Rutas A, B, C) y ejecuta los cálculos iterativos para encontrar el Valor Monetario Esperado (VME), el Minimax (Wald) y la matriz de arrepentimiento (Savage). Estas operaciones matriciales se resuelven eficientemente con diccionarios y listas por comprensión en Python.
3. **Interfaz de Usuario (CLI):** Usando la librería `rich`, Python nos permite construir un menú interactivo en la terminal que orquesta todo el proyecto, brindando una experiencia "Backend" completa.

---

## 📊 El Rol de R: Visualización y Maquetación de Reportes

En este proyecto, R (mediante Quarto) actúa como el **comunicador ejecutivo**.

### ¿En qué destaca R de forma general?
- **Modelado Estadístico y Probabilístico:** Es el lenguaje por excelencia para inferencia estadística profunda.
- **Visualización de Datos:** Librerías como `ggplot2` permiten construir gráficos con una "gramática de gráficos" que es considerada el estándar de oro en estética y personalización.
- **Publicación Científica y Reportes (RMarkdown / Quarto):** R está intrínsecamente diseñado para tejer código y texto narrativo, generando documentos PDF, HTML o Word de calidad editorial (con tablas formateadas dinámicamente).

### ¿Cómo se aplica R en este proyecto específico?
1. **Renderizado del Caso de Estudio (`report_basico.qmd` y `report_avanzado.qmd`):** R toma los datos planos (CSV) generados por Python y los convierte en un reporte PDF estilizado.
2. **Gráficos Comparativos Elegantes:** Utilizamos R (`ggplot2`) para graficar la evolución del inventario y las comparativas de utilidades netas, ya que proporciona un control estético superior al de `matplotlib` en Python para reportes empresariales.
3. **Formateo de Tablas Financieras:** Los resultados matriciales calculados en Python (ej. Matriz de Savage) se importan en R y se renderizan usando paquetes como `knitr` o `gt` para producir cuadros comparativos profesionales que los directivos puedan leer con facilidad.

---

## Conclusión Estratégica

Intentar hacer todo en Python obligaría a usar librerías de reporte de menor calidad visual comparadas con Quarto/R. Por otro lado, intentar hacer todo en R haría que la construcción de la CLI interactiva y el motor iterativo fuera más rudimentario. **Al combinarlos, obtenemos lo mejor de ambos mundos: la potencia lógica y de automatización de Python, con la insuperable capacidad de reporte visual de R.**
