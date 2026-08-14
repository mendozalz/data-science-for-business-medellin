# Proyecto Data Science con IA: Simulador de Ventas con Forecasting y Streamlit

Este proyecto representa mi primer desarrollo integral en Data Science aplicado a un caso de negocio. La solución parte de un problema realista de retail deportivo en Medellín: estimar ventas futuras por producto y convertir ese análisis en una herramienta interactiva que permita simular escenarios comerciales.

Más que entrenar un modelo, el objetivo fue recorrer un flujo completo de trabajo: preparación de datos, ingeniería de variables, entrenamiento, evaluación, generación de predicciones y despliegue de resultados en una aplicación usable.

El proyecto fue desarrollado con apoyo de Inteligencia Artificial para acelerar tareas de codificación, documentación y ajuste de componentes. Aun así, su construcción no consistió en aceptar código de forma automática: requirió criterio para plantear el problema, validar resultados, corregir errores, decidir qué soluciones eran adecuadas y adaptar cada parte al objetivo del negocio. Por eso, más que "usar IA", este trabajo refleja una práctica de Data Science con IA bien utilizada y supervisada.

## Resumen del proyecto

Construí un modelo de predicción de ventas diarias por producto y lo integré en un dashboard interactivo hecho con Streamlit. La aplicación permite analizar cómo cambian las proyecciones cuando se modifica el descuento aplicado o cuando varía el precio de la competencia.

El proyecto incluye:

- limpieza y transformación de datos
- creación de variables temporales y rezagos (`lag_1` a `lag_7`)
- incorporación de variables de negocio como precio, descuento y competencia
- entrenamiento de un modelo de Machine Learning
- proyección de ventas para un periodo futuro
- despliegue en una interfaz interactiva para simulación de escenarios

## ¿De dónde salió la data?

La data utilizada proviene de archivos CSV construidos para este proyecto dentro del repositorio:

- `data/raw/entrenamiento/ventas_medellin.csv`
- `data/raw/entrenamiento/competencia_medellin.csv`
- `data/raw/inferencia/ventas_2025_inferencia_medellin.csv`

El caso simula ventas de productos deportivos en Medellín, junto con precios de competidores de referencia como marketplaces y retailers del sector. En el dataset aparecen variables como:

- producto
- categoría y subcategoría
- precio base y precio de venta
- unidades vendidas e ingresos
- variables calendario
- eventos comerciales como Black Friday y Cyber Monday
- precios de competencia

## ¿Por qué la data es sintética?

La data es sintética porque este proyecto fue planteado como ejercicio de aprendizaje y portafolio, no como trabajo sobre información empresarial real. Tomé esta decisión por tres razones principales:

- para practicar un caso de negocio completo sin depender de datos privados o restringidos
- para evitar problemas de confidencialidad y uso de información sensible
- para controlar mejor variables clave del ejercicio, como estacionalidad, promociones, competencia y eventos comerciales

Esto me permitió enfocarme en la lógica analítica, el modelado y la presentación de resultados, manteniendo un contexto realista de negocio.

## Objetivo de mi aprendizaje

El propósito principal de este proyecto fue aprender a construir una solución de Data Science de punta a punta. En concreto, busqué desarrollar experiencia en:

- estructuración de un problema predictivo
- limpieza y preparación de datos para modelado
- feature engineering con variables temporales y comerciales
- evaluación comparativa de modelos
- generación de forecasting para periodos futuros
- despliegue de resultados en una aplicación interactiva
- comunicación de hallazgos en formato entendible para negocio
- uso responsable de IA como apoyo técnico, manteniendo validación y criterio propio

En otras palabras, no quise quedarme solo en el notebook: quise llevar el modelo hasta una herramienta visible y funcional.

## Lo que hice técnicamente

Durante el desarrollo trabajé un pipeline que incluye:

1. integración de datos de ventas y precios de competencia
2. creación de variables de calendario, festivos y eventos comerciales
3. generación de variables autoregresivas como `lag_1` a `lag_7` y `media_movil_7`
4. cálculo de variables de negocio como `precio_competencia` y `ratio_precio`
5. codificación de variables categóricas para dejar el dataset listo para modelado
6. entrenamiento del modelo `HistGradientBoostingRegressor`
7. evaluación contra una línea base simple
8. uso del modelo para proyectar ventas futuras
9. construcción de un dashboard en Streamlit para simular escenarios de precio y competencia

## Alcance de la data

- 24 productos analizados
- 3552 registros de entrenamiento
- ventana histórica desde `2021-10-25` hasta `2024-11-30`
- 888 registros preparados para inferencia
- horizonte de simulación desde `2025-10-25` hasta `2025-11-30`

## Modelo y resultados

El modelo principal entrenado fue `HistGradientBoostingRegressor`, seleccionado para capturar relaciones no lineales entre las variables del negocio y la demanda.

En la validación, el modelo obtuvo mejores resultados que una baseline basada en la media del entrenamiento:

- `MAE`: `1.7056`
- `RMSE`: `4.0269`
- `MAPE`: `24.18%`
- `R2`: `0.6379`

Estos resultados muestran que el proyecto no se quedó en una prueba superficial: hubo comparación contra un punto de referencia y validación cuantitativa del desempeño.

## Despliegue

El despliegue del proyecto se realizó en una aplicación construida con `Streamlit`, lo que permitió convertir el modelo en una herramienta interactiva de simulación.

La app:

- carga el modelo entrenado desde `models/modelo_final.joblib`
- consume los datos transformados desde `data/processed/inferencia_df_transformado.csv`
- permite seleccionar un producto
- permite modificar el descuento
- permite simular cambios en el precio de la competencia
- recalcula las predicciones de forma reactiva
- muestra KPIs, tabla diaria, gráfico de proyección y comparación de escenarios

Esto aporta mucho valor porque conecta el modelo con una experiencia de usuario clara, algo especialmente importante cuando se quiere presentar un proyecto a reclutadores o perfiles de negocio.

## Estructura del proyecto

```text
DataScience_for_business/
├── app.py
├── requirements.txt
├── models/
│   └── modelo_final.joblib
├── notebooks/
│   ├── entrenamiento.ipynb
│   └── forecasting.ipynb
├── data/
│   ├── raw/
│   │   ├── entrenamiento/
│   │   └── inferencia/
│   └── processed/
└── README.md
```

## Tecnologías utilizadas

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Jupyter Notebook

## ¿Qué aporta este proyecto a mi CV?

Este proyecto aporta valor a mi perfil porque demuestra capacidades que van más allá de entrenar un modelo aislado:

- desarrollo de un proyecto end-to-end de Data Science
- entendimiento de un problema de negocio y traducción a variables analíticas
- trabajo con forecasting y simulación de escenarios
- evaluación de modelos con métricas claras
- despliegue de una solución usable en Streamlit
- capacidad de comunicar resultados de forma visual y aplicada
- criterio para trabajar con IA como herramienta de apoyo y no como reemplazo del análisis técnico

En un CV, este proyecto puede presentarse como evidencia de que ya puedo construir una solución completa: desde la preparación de datos hasta una interfaz funcional orientada a la toma de decisiones.

## Nota sobre el uso de IA

Este proyecto no fue escrito completamente a mano y quiero dejarlo explícito. Fue desarrollado con ayuda de IA en distintas etapas de codificación, estructura y mejora del flujo de trabajo.

Sin embargo, el valor del proyecto no está solo en haber usado esa herramienta, sino en haber sabido usarla con criterio. Fue necesario:

- formular correctamente el problema
- revisar y adaptar el código sugerido
- detectar inconsistencias y errores
- validar que las variables, transformaciones y predicciones tuvieran sentido
- decidir qué mantener, qué corregir y qué descartar

En ese sentido, este proyecto representa mi aprendizaje en Data Science con IA: aprovechar la asistencia para acelerar el desarrollo, sin delegar el pensamiento analítico ni la responsabilidad técnica.

## Cómo ejecutar el proyecto

Instala las dependencias:

```bash
pip install -r requirements.txt
```

Ejecuta la aplicación:

```bash
streamlit run app.py
```

## Cierre

Este proyecto fue mi primer paso serio en Data Science aplicado. Me permitió entender cómo pasar de un dataset y un notebook a una solución con valor analítico, visual y práctico. También me dejó una base sólida para seguir creciendo en modelado predictivo, despliegue de soluciones y comunicación de resultados para negocio.
