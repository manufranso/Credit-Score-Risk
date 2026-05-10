# 🏦 Credit Risk Scoring

**Predicción de Morosidad Bancaria con Machine Learning**

Este proyecto, desarrollado como parte del Bootcamp de Data Analytics (Febrero 2026), tiene como objetivo estratégico desarrollar un modelo predictivo capaz de identificar con alta precisión si un cliente incurrirá en impago (morosidad) durante los próximos dos años.

## 🎯 Problema de Negocio

El riesgo de crédito es la mayor amenaza para la rentabilidad de cualquier entidad financiera. Un modelo ineficiente de concesión de créditos genera dos problemas críticos:
- **Falsos Negativos (Riesgo Alto):** Aprobar un crédito a un futuro moroso resulta en pérdida directa de capital, altos costes de recobro y daño a las provisiones legales.
- **Falsos Positivos (Riesgo Comercial):** Rechazar a un buen pagador genera pérdida de ingresos por intereses y fuga de clientes hacia la competencia.

La solución pasa por encontrar un equilibrio matemático a través del Machine Learning que minimice las pérdidas financieras sin detener el flujo de negocio.

## 📋 Dataset y Análisis Exploratorio

Utilizamos el **Credit Risk Benchmark Dataset**. Tras un exhaustivo proceso de limpieza (tratamiento de outliers en ratios de uso y deuda, sin presencia de valores nulos), el análisis exploratorio reveló:
- **Historial de Retrasos:** Es el principal predictor. Un retraso previo triplica la probabilidad de morosidad.
- **Uso de Crédito:** Los clientes morosos utilizan en promedio el doble de su límite de crédito disponible.
- **Factor Edad:** Existe una correlación inversa entre edad y propensión al endeudamiento riesgoso.

## 🧠 Estrategia de Modelado y Selección

El modelado se optimizó priorizando el **Recall para la clase minoritaria (Morosos)**. En banca, el coste de un Falso Negativo es significativamente mayor que el de un Falso Positivo.

Se evaluaron múltiples algoritmos (Random Forest, Regresión Logística, Gradient Boosting, entre otros). 

### 🏆 Modelo Elegido: Decision Tree
Seleccionamos el **Árbol de Decisión** por su balance perfecto entre capacidad predictiva y requerimientos regulatorios:
- **Recall (Morosos):** 88.0% (Captura a la inmensa mayoría de los morosos).
- **Precision:** 72.0% (Mantiene una tasa de falsos positivos contenida, protegiendo las ventas).
- **Interpretabilidad Absoluta:** Cumple con la normativa bancaria al poder explicar matemáticamente cada denegación de crédito.

**Variables Críticas:**
1. Uso del Crédito Actual (~60%)
2. Retrasos de 30 a 59 días (~20%)
3. Retrasos >90 días (~20%)
*(Nota: La variable de retrasos 60-89 días fue descartada por el modelo debido a alta multicolinealidad).*

## 🚀 Uso de la Aplicación

El proyecto incluye una aplicación desarrollada en **Streamlit** (`app.py`) que proporciona:
1. **Dashboard Interactivo:** Exploración del EDA y comparativa de modelos.
2. **Predictor Individual:** Evaluación de riesgo en tiempo real ingresando los datos de un cliente.
3. **Predictor Masivo:** Capacidad de cargar un archivo CSV y predecir el riesgo de múltiples perfiles simultáneamente.

### Requisitos y Ejecución
Para ejecutar el dashboard localmente, asegúrate de tener instaladas las dependencias del proyecto y ejecuta:
```bash
streamlit run app.py
```
