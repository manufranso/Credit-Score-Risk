import streamlit as st

# --- Configuración de la página ---
st.set_page_config(
    page_title="Credit Risk Scoring",
    page_icon="📊",
    layout="wide"
)

# --- CSS Global para toda la aplicación ---
st.markdown("""
<style>
/* Centrar el contenido de TODAS las alertas (success, info, warning, error) */
div[data-testid="stAlert"] > div {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
}
div[data-testid="stAlert"] p {
    text-align: center;
}
/* Hacer que las listas sean bloques centrados, pero con su texto alineado a la izquierda para leerse bien */
div[data-testid="stAlert"] ul {
    display: inline-block;
    text-align: left;
    margin: 0 auto;
}
div[data-testid="stAlert"] li {
    text-align: left;
}
</style>
""", unsafe_allow_html=True)

# --- Sidebar: Navegación ---
st.sidebar.title("📌 Navegación")

secciones = [
    "1. 🏠 Portada",
    "2. 📑 Índice",
    "3. 🏦 Problema de Negocio",
    "4. 📋 Dataset",
    "5. 🧹 EDA y Limpieza",
    "6. 🧠 Estrategia de Modelado",
    "7. 📊 Comparativa de Modelos",
    "8. 🏆 Modelo Elegido",
    "9. 🔮 Predictor",
    "10. 📁 Dataset Externo",
    "11. 🎯 Conclusiones"
]

seccion = st.sidebar.radio("Ir a:", secciones)

# ============================================================
# SECCIÓN 1: PORTADA
# ============================================================
if seccion == secciones[0]:
    st.markdown("<h1 style='text-align: center; color: #4A90E2;'>🏦 Credit Risk Scoring</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center;'>Predicción de Morosidad Bancaria con Machine Learning</h3>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Usamos columnas para presentar tu info de forma ordenada
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("<p style='text-align: center; color: #CBD5E1;'>👤 <b>Autor:</b> Manuel</p>", unsafe_allow_html=True)
    with col2:
        st.markdown("<p style='text-align: center; color: #CBD5E1;'>🎓 <b>Bootcamp:</b> Data Analytics</p>", unsafe_allow_html=True)
    with col3:
        st.markdown("<p style='text-align: center; color: #CBD5E1;'>📅 <b>Fecha:</b> Febrero 2026</p>", unsafe_allow_html=True)
        
    st.markdown("---")
    
    # Un cuadro destacado explicando el objetivo
    st.info("""
    ## 🎯 **Objetivo del Proyecto:**
    #### Desarrollar un modelo predictivo capaz de identificar con alta precisión si un cliente incurrirá en impago (morosidad) durante los próximos dos años, permitiendo así optimizar la concesión de créditos y reducir las pérdidas de la entidad bancaria.
    """)
    
    st.write("")
    st.write("")
    
    # Visualización minimalista centrada y pequeña
    col_img_1, col_img_2, col_img_3 = st.columns([1, 1, 1])
    with col_img_2:
        st.image("imagenes/portada_final.png", use_container_width=True)
  

# ============================================================
# SECCIÓN 2: ÍNDICE
# ============================================================
elif seccion == secciones[1]:
    st.markdown("<h1 style='text-align: center; font-size: 42px;'>📑 Índice del Proyecto</h1>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Creamos un bloque div con estilos para centrar el texto completo y hacerlo significativamente más grande
    st.markdown("""
    <div style='text-align: center; font-size: 28px; line-height: 2.2; max-width: 900px; margin: 80px auto; color: #F8FAFC;'>
        <p><b style='color: #60A5FA;'>1. Problema de Negocio</b> &mdash; ¿Por qué predecir la morosidad?</p>
        <p><b style='color: #60A5FA;'>2. Dataset</b> &mdash; Variables y origen de los datos</p>
        <p><b style='color: #60A5FA;'>3. EDA y Limpieza</b> &mdash; Preparación de los datos</p>
        <p><b style='color: #60A5FA;'>4. Estrategia de Modelado</b> &mdash; Modelos probados y métricas clave</p>
        <p><b style='color: #60A5FA;'>5. Comparativa</b> &mdash; Resultados de todos los modelos</p>
        <p><b style='color: #60A5FA;'>6. Modelo Elegido</b> &mdash; El ganador y por qué</p>
        <p><b style='color: #60A5FA;'>7. Predictor</b> &mdash; Demo en vivo</p>
        <p><b style='color: #60A5FA;'>8. Dataset Externo</b> &mdash; Prueba con tus propios datos</p>
        <p><b style='color: #60A5FA;'>9. Conclusiones</b> &mdash; Aprendizajes y próximos pasos</p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# SECCIÓN 3: PROBLEMA DE NEGOCIO
# ============================================================
elif seccion == secciones[2]:
    st.markdown("<h1 style='text-align: center; font-size: 42px;'>🏦 El Problema de Negocio</h1>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Texto principal centrado y más grande
    # Texto principal centrado y en tamaño de presentación real (24px+)
    st.markdown("""
    <div style='text-align: center; font-size: 26px; line-height: 1.8; max-width: 1000px; margin: 20px auto; color: #E2E8F0; font-weight: 300;'>
        El <b>riesgo de crédito</b> es la mayor amenaza para la rentabilidad de una entidad financiera.<br><br>
        Un modelo ineficiente para aprobar o rechazar préstamos tiene dos consecuencias gravísimas:
    </div>
    """, unsafe_allow_html=True)
    
    st.write("")
    st.write("")
    
    # Dos columnas para resaltar los problemas con tarjetas HTML custom gigantes
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div style="background-color: rgba(69, 10, 10, 0.4); border: 2px solid #991B1B; border-radius: 12px; padding: 40px; text-align: center; height: 100%; box-shadow: 0 4px 6px rgba(0,0,0,0.3);">
            <h1 style="color: #F87171; margin-bottom: 25px; font-size: 34px;">📉 Falsos Negativos</h1>
            <p style="color: #FECACA; font-size: 24px; margin-bottom: 25px;"><b>Aprobar un crédito a un futuro moroso.</b></p>
            <hr style="border-color: #7F1D1D; margin: 25px 0;">
            <p style="color: #F8FAFC; font-size: 20px; line-height: 1.6;"><b>Impacto:</b> Pérdida directa de capital prestado, altísimos costes logísticos de recobro y daño en las reservas y provisiones legales del banco.</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div style="background-color: rgba(66, 32, 6, 0.4); border: 2px solid #B45309; border-radius: 12px; padding: 40px; text-align: center; height: 100%; box-shadow: 0 4px 6px rgba(0,0,0,0.3);">
            <h1 style="color: #FBBF24; margin-bottom: 25px; font-size: 34px;">⛔ Falsos Positivos</h1>
            <p style="color: #FDE68A; font-size: 24px; margin-bottom: 25px;"><b>Rechazar un crédito a un buen pagador.</b></p>
            <hr style="border-color: #92400E; margin: 25px 0;">
            <p style="color: #F8FAFC; font-size: 20px; line-height: 1.6;"><b>Impacto:</b> Pérdida de cobro de los intereses, pérdida de oportunidad de venta cruzada y clientes insatisfechos que huyen frustrados a la competencia.</p>
        </div>
        """, unsafe_allow_html=True)
        
    st.write("")
    st.write("")
    st.markdown("---")
    
    # Tarjeta de "La Solución" ocupando todo el ancho abajo, con tamaño estelar
    st.markdown("""
    <div style='text-align: center; background-color: rgba(15, 23, 42, 0.5); border: 1px solid #1E293B; border-radius: 15px; padding: 40px; margin-top: 30px;'>
        <h2 style='color: #60A5FA; margin-bottom: 20px; font-size: 30px;'>La Solución Matemática</h2>
        <p style='font-size: 24px; color: #E2E8F0; font-weight: 300; max-width: 900px; margin: 0 auto; line-height: 1.6;'>Encontrar el equilibrio perfecto mediante <b>Machine Learning</b> para minimizar las pérdidas financieras sin frenar el motor de operaciones de negocio.</p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# SECCIÓN 4: DATASET
# ============================================================
elif seccion == secciones[3]:
    st.markdown("<h1 style='text-align: center; font-size: 42px;'>📋 El Dataset</h1>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div style='text-align: center; font-size: 28px; line-height: 1.8; margin: 0 auto; color: #E2E8F0; padding-bottom: 20px;'>
        Trabajamos con el <b>Credit Risk Benchmark Dataset</b>, un conjunto de datos anonimizado que contiene el historial financiero y personal de clientes bancarios.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    try:
        import pandas as pd
        import os
        base_dir = os.path.dirname(os.path.abspath(__file__))
        csv_path = os.path.join(base_dir, 'Datos', 'credit_risk_clean.csv')
        df = pd.read_csv(csv_path)
        
        # Recuadro con información de dimensiones en formato Gigante
        st.markdown(f"""
        <div style="background-color: rgba(30, 58, 138, 0.4); border: 1px solid #3B82F6; border-radius: 12px; padding: 25px; text-align: center; margin: 20px 0;">
            <p style="color: #93C5FD; font-size: 24px; margin: 0;">📊 <b>Dimensión de los datos limpios:</b> {df.shape[0]:,} clientes y {df.shape[1]} variables.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.write("")
        
        # Explicación de las variables clave en columnas con texto súper grande y centrado
        st.markdown("<h2 style='text-align: center; color: #F8B400; font-size: 36px; margin-bottom: 20px;'>🔑 Variables del Data Set</h2>", unsafe_allow_html=True)
        st.write("")
        # Fila 1 de variables
        col1_1, col1_2 = st.columns(2)
        with col1_1:
            st.markdown("<p style='text-align: center; font-size: 20px; line-height: 1.8;'>🔹 <b>Comportamiento Pasado:</b><br><code style='font-size: 18px;'>ult_30_59</code>, <code style='font-size: 18px;'>ult_60_89</code>, <code style='font-size: 18px;'>ult_90</code><br><span style='color:#94A3B8; font-size:18px;'>(Retrasos históricos en los pagos)</span></p>", unsafe_allow_html=True)
        with col1_2:
            st.markdown("<p style='text-align: center; font-size: 20px; line-height: 1.8;'>🔹 <b>Perfil del Cliente:</b><br><code style='font-size: 18px;'>edad</code>, <code style='font-size: 18px;'>ingreso_mensual</code>, <code style='font-size: 18px;'>dependientes</code></p>", unsafe_allow_html=True)
        
        st.write("") # Espacio entre filas
        
        # Fila 2 de variables
        col2_1, col2_2 = st.columns(2)
        with col2_1:
             st.markdown("<p style='text-align: center; font-size: 20px; line-height: 1.8;'>🔹 <b>Estrés Financiero:</b><br><code style='font-size: 18px;'>ratio_uso_credito</code>, <code style='font-size: 18px;'>ratio_deuda</code>, <code style='font-size: 18px;'>credito_abierto</code>, <code style='font-size: 18px;'>prest_inmob</code></p>", unsafe_allow_html=True)
        with col2_2:
            st.markdown("<p style='text-align: center; font-size: 20px; line-height: 1.8;'>🎯 <b>Variable Target:</b><br><code style='font-size: 18px;'>morosidad_2anios</code><br><span style='color:#94A3B8; font-size:18px;'>(1 = Moroso, 0 = Buen Pagador)</span></p>", unsafe_allow_html=True)
        
        st.write("")
        st.markdown("---")
        st.write("")
        
        st.markdown("<h2 style='color: #EF4444; font-size: 28px;'>👁️ Muestra de los Datos</h2>", unsafe_allow_html=True)
        st.write("")
        
        # Mostramos los primeros 5 registros de forma interactiva (se auto-ajusta al contenedor ancho)
        st.dataframe(df.head(), use_container_width=True)
        
    except Exception as e:
        st.error(f"⚠️ No se ha podido cargar el dataset. Verifica que la ruta `../Datos/credit_risk_clean.csv` sea correcta. Detalle: {e}")

# ============================================================
# SECCIÓN 5: EDA Y LIMPIEZA
# ============================================================
elif seccion == secciones[4]:
    st.markdown("<h1 style='text-align: center; font-size: 42px;'>🧹 Análisis Exploratorio y Limpieza</h1>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div style='text-align: center; font-size: 20px; line-height: 1.6;'>
        <p>Antes de aplicar algoritmos matemáticos, analizamos a fondo la calidad de los datos y las relaciones entre variables.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.write("")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div style="background-color: #0E3B20; border: 1px solid #14592F; border-radius: 12px; padding: 40px; height: 380px; display: flex; flex-direction: column; justify-content: center; text-align: left; color: white;">
            <h3 style="color: #4ADE80; margin-bottom: 25px; text-align: center;">✅ Calidad y Limpieza</h3>
            <ul style="font-size: 18px; line-height: 1.6; margin-left: -20px;">
                <li style="margin-bottom: 12px;"><b>Valores Nulos:</b> El dataset de origen presentaba una excelente calidad, <b>sin valores nulos</b> ni necesidad de imputación.</li>
                <li style="margin-bottom: 12px;"><b>Tratamiento de Outliers:</b> Se acotaron valores extremos irregulares (ratio_uso al 150%, ratio_deuda al 100%) y se eliminaron ingresos atípicos (>99%).</li>
                <li><b>Balance de Clases:</b> La variable objetivo venía <b>balanceada al 50/50</b>, simplificando enormemente el modelado inicial.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div style="background-color: #0c203b; border: 1px solid #14355e; border-radius: 12px; padding: 40px; height: 380px; display: flex; flex-direction: column; justify-content: center; text-align: left; color: white;">
            <h3 style="color: #64B5F6; margin-bottom: 25px; text-align: center;">📊 Hallazgos Clave</h3>
            <ul style="font-size: 18px; line-height: 1.6; margin-left: -20px;">
                <li style="margin-bottom: 12px;"><b>Historial de Retrasos:</b> Es la señal más fuerte. Tener un retraso previo multiplica por ~3 la probabilidad de morosidad.</li>
                <li style="margin-bottom: 12px;"><b>Uso de Crédito:</b> Los morosos utilizan en promedio el doble del límite disponible frente a los buenos pagadores.</li>
                <li><b>Factor Edad:</b> A menor edad, mayor morosidad. Los clientes jóvenes muestran mayor propensión al endeudamiento.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    st.write("---")
    st.markdown("<h3 style='text-align: center; margin-bottom: 30px;'>📈 Visualizaciones Clave</h3>", unsafe_allow_html=True)
    
    try:
        import pandas as pd
        import plotly.express as px
        import os
        
        # Cargar datos limpios
        base_dir = os.path.dirname(os.path.abspath(__file__))
        csv_path = os.path.join(base_dir, 'Datos', 'credit_risk_clean.csv')
        df_eda = pd.read_csv(csv_path)
        
        col_chart1, col_chart2 = st.columns(2)
        
        with col_chart1:
            st.markdown("<h4 style='text-align: center;'>Tasa de Morosidad por Edad</h4>", unsafe_allow_html=True)
            # Crear rangos de edad
            df_plot = df_eda.copy()
            df_plot['Rango Edad'] = pd.cut(df_plot['edad'], bins=[20, 30, 40, 50, 60, 70, 100], labels=['20-30', '31-40', '41-50', '51-60', '61-70', '71+'])
            morosidad_edad = df_plot.groupby('Rango Edad', observed=False)['morosidad_2anios'].mean().reset_index()
            morosidad_edad['Tasa (%)'] = morosidad_edad['morosidad_2anios'] * 100
            
            fig1 = px.bar(morosidad_edad, x='Rango Edad', y='Tasa (%)', 
                          color='Tasa (%)', color_continuous_scale='Reds',
                          text=morosidad_edad['Tasa (%)'].apply(lambda x: f'{x:.1f}%'))
            fig1.update_traces(textposition='outside')
            fig1.update_layout(coloraxis_showscale=False, margin=dict(t=20, b=0, l=0, r=0), height=380)
            st.plotly_chart(fig1, use_container_width=True)
            
        with col_chart2:
            st.markdown("<h4 style='text-align: center;'>Correlaciones Principales</h4>", unsafe_allow_html=True)
            cols_corr = ['morosidad_2anios', 'ult_30_59', 'ult_60_89', 'ult_90', 'ratio_uso_credito']
            corr_matrix = df_eda[cols_corr].corr()
            
            # Nombres más amigables en el gráfico
            nombres = ['Morosidad', 'Retraso 30-59d', 'Retraso 60-89d', 'Retraso >90d', 'Uso Crédito']
            
            fig2 = px.imshow(corr_matrix, 
                             x=nombres, y=nombres, 
                             color_continuous_scale='RdBu_r', 
                             zmin=-1, zmax=1, text_auto='.2f', aspect="auto")
            fig2.update_layout(margin=dict(t=20, b=0, l=0, r=0), height=380)
            st.plotly_chart(fig2, use_container_width=True)
            
    except Exception as e:
        st.error(f"⚠️ No se pudieron cargar los datos para las gráficas. Detalle: {e}")

# ============================================================
# SECCIÓN 6: ESTRATEGIA DE MODELADO
# ============================================================
elif seccion == secciones[5]:
    st.markdown("<h1 style='text-align: center; font-size: 42px;'>🧠 Estrategia de Modelado</h1>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Añadimos márgenes superiores robustos para empujar el contenido 
    # hacia el ecuador vertical de la pantalla (centrado Y de presentación ancha)
    st.markdown("<br><div style='margin-top: 140px;'></div>", unsafe_allow_html=True)
    st.write("")
    
    col1, col2 = st.columns(2)
    with col1:
        # Recuadro Amarillo (Métrica Recall)
        st.markdown("""
        <div style="background-color: rgba(66, 32, 6, 0.4); border: 1px solid #B45309; border-radius: 12px; padding: 25px 35px; height: 300px; margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.2); display: flex; flex-direction: column; justify-content: center;">
            <h2 style='color: #FBBF24; margin-bottom: 15px; font-size: 30px;'>🎯 Nuestra Métrica Estrella: El Recall</h2>
            <p style='font-size: 19px; line-height: 1.5; color: #E2E8F0;'>En el sector bancario, no todos los errores cuestan lo mismo.</p>
            <p style='font-size: 19px; line-height: 1.5; color: #E2E8F0; margin-bottom: 0;'>Si usamos la métrica habitual (<b>Accuracy</b>), el modelo podría acertar muchísimo simplemente diciendo que <i>'nadie es moroso'</i>, ya que la inmensa mayoría de los clientes lo son (pero nos arruinaríamos prestando a los que sí lo son).</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Recuadro Verde (Optimización)
        st.markdown("""
        <div style="background-color: #0E3B20; border: 1px solid #14592F; border-radius: 12px; padding: 25px 35px; height: 220px; box-shadow: 0 4px 6px rgba(0,0,0,0.2); display: flex; flex-direction: column; justify-content: center;">
            <p style="color: #4ADE80; font-size: 21px; margin: 0; line-height: 1.5;">
                <b>Por eso, optimizamos nuestros modelos basándonos en el Recall para la clase morosa.</b><br><br>
                Queremos que, de todos los morosos reales que existen, el modelo logre atrapar a la mayor cantidad posible, minimizando drásticamente los Falsos Negativos.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Recuadro Azul (Algoritmos)
        st.markdown("""
        <div style="background-color: #0c203b; border: 1px solid #14355e; border-radius: 12px; padding: 35px; height: 540px; box-shadow: 0 4px 6px rgba(0,0,0,0.2); display: flex; flex-direction: column; justify-content: center;">
            <h2 style='color: #64B5F6; margin-bottom: 20px; font-size: 30px;'>🤖 Algoritmos Evaluados</h2>
            <p style='font-size: 19px; line-height: 1.5; color: #E2E8F0; margin-bottom: 20px;'>Para encontrar el modelo perfecto, pusimos a competir a diversas familias de algoritmos de Machine Learning:</p>
            <ul style='font-size: 21px; line-height: 1.8; color: #CBD5E1; padding-left: 40px;'>
                <li>Decision Tree</li>
                <li>Random Forest</li>
                <li>K-Nearest Neighbors</li>
                <li>Regresión Logística</li>
                <li>Bagging & Pasting</li>
                <li>AdaBoost</li>
                <li>Gradient Boosting</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# SECCIÓN 7: COMPARATIVA DE MODELOS
# ============================================================
elif seccion == secciones[6]:
    st.markdown("<h1 style='text-align: center; font-size: 42px;'>📊 Comparativa de Modelos</h1>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.write("A continuación, presentamos los resultados obtenidos por los diferentes algoritmos. Recuerda: nuestro foco principal es maximizar el **Recall** (barra naranja).")
    
    import pandas as pd
    import plotly.express as px
    
    # Datos de los modelos (basados en las conclusiones y notebooks)
    datos_modelos = {
        'Modelo': ['Decision Tree', 'Random Forest', 'Random Forest (Pesos)', 'Bagging', 'Pasting', 'AdaBoost', 'Gradient Boosting', 'KNN (3 vars)', 'Regresión Logística'],
        'Accuracy': [0.76, 0.776, 0.73, 0.753, 0.687, 0.78, 0.77, 0.757, 0.783],
        'Recall (Morosos)': [0.88, 0.76, 0.92, 0.70, 0.66, 0.78, 0.80, 0.76, 0.73],
        'Precision (Morosos)': [0.72, 0.79, 0.66, 0.79, 0.71, 0.78, 0.76, 0.75, 0.81]
    }
    df_resultados = pd.DataFrame(datos_modelos)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### 📊 Tabla de Resultados")
        st.dataframe(df_resultados.style.highlight_max(subset=['Recall (Morosos)'], color='#ff4b4b').format({'Accuracy': '{:.2%}', 'Recall (Morosos)': '{:.2%}', 'Precision (Morosos)': '{:.2%}'}), height=350)
        
    with col2:
        st.markdown("### 📈 Gráfico Comparativo")
        df_melted = df_resultados.melt(id_vars='Modelo', value_vars=['Accuracy', 'Recall (Morosos)', 'Precision (Morosos)'], var_name='Métrica', value_name='Puntuación')
        fig = px.bar(df_melted, x='Modelo', y='Puntuación', color='Métrica', barmode='group', 
                     color_discrete_sequence=['#4A90E2', '#FF7F0E', '#2CA02C'])
        fig.update_layout(xaxis_tickangle=-45, yaxis_tickformat='.0%', margin=dict(b=0))
        st.plotly_chart(fig, use_container_width=True)
        
    st.info("""
    **🌲 ¿Qué es el Random Forest con Pesos?**
    Imagina un comité formado por 100 analistas (los árboles de decisión). Al aplicar pesos, los *multamos matemáticamente* si dejan escapar a un moroso. Su "pánico a la multa" hace que estén en alerta y atrapen a casi todos (92% Recall), pero a costa de rechazar por miedo a muchísimos clientes rentables (caída de la Precision).
    """)

    st.warning("""
    **💡 Justificación de la Elección:**
    Aunque el *Random Forest con pesos ajustados* logró el Recall más alto (92%), sacrificaba demasiada precisión (cayendo al 66% de Precision y 73% de Accuracy), lo que significa rechazar a demasiados buenos clientes por culpa de un exceso de Falsos Positivos. 
    Por otro lado, los potentes métodos de *Boosting* o la *Regresión Logística* tendían a equilibrar demasiado el acierto global y fallaban en priorizar el riesgo directo.
    
    Por ello, el ganador de este estudio es el **Decision Tree**:
    - Logra un **excelente Recall del 88%** (captura a la inmensa mayoría de los morosos).
    - **Protege el negocio (Precision 72%)**: Mantiene una buena tasa de verdaderos positivos en comparación con modelos más agresivos, evitando denegar créditos masivamente por error.
    - Mantiene una penalización aceptable en Accuracy global (76%).
    - Es un modelo extremadamente rápido y **100% interpretable** (podemos ver exactamente qué reglas matemáticas sigue para denegar un crédito, algo vital y exigido por auditorías en el sector bancario).
    """)

    st.markdown("---")
    
    # Matriz de confusión interactiva insertada debajo de la caja verde
    st.markdown("<h3 style='text-align: center;'>🎯 Matriz de Confusión - Decision Tree</h3>", unsafe_allow_html=True)
    
    # Datos de la Matriz extraídos de la captura
    z = [[946, 579], [186, 1313]]
    x = ['No Moroso', 'Moroso']
    y = ['No Moroso', 'Moroso']
    
    fig_cm = px.imshow(z, text_auto=True, 
                       x=x, y=y, 
                       labels=dict(x="Predicción", y="Real", color="Casos"),
                       color_continuous_scale="Blues",
                       aspect="auto")
    
    fig_cm.update_layout(
        margin=dict(t=20, l=20, b=20, r=20),
        height=400,
        coloraxis_showscale=True
    )
    fig_cm.update_traces(textfont_size=18)
    
    # Centrar la matriz con columnas para que no se desproporcione en pantallas grandes
    _, col_cm2, _ = st.columns([1, 2, 1])
    
    with col_cm2:
        st.plotly_chart(fig_cm, use_container_width=True)
        
        # Cuadro de leyenda explicativa de la matriz con idéntico estilo estético pero en color violeta oscuro
        st.markdown("""
<div style="background-color: #1E1A2D; border: 1px solid #3B3155; border-radius: 8px; padding: 25px; color: white; text-align: center; margin-top: 10px;">
<h4 style="color: #B39DDB; margin-bottom: 5px;">🔍 Desglose de la Predicción</h4>
<p style="color: #90A4AE; font-size: 16px; margin-bottom: 15px;">Muestra total evaluada: <b>3,024 clientes</b></p>
<div style="text-align: left; display: inline-block;">
    <p style="margin-bottom: 10px;">✅ <b>Verdaderos Negativos</b> (No moroso correcto): <span style="font-weight: bold; color: #A5D6A7;">946</span></p>
    <p style="margin-bottom: 10px;">⚠️ <b>Falsos Positivos</b> (Dijo moroso pero no lo era): <span style="font-weight: bold; color: #FFCC80;">579</span></p>
    <p style="margin-bottom: 10px;">❌ <b>Falsos Negativos</b> (Moroso que se escapó): <span style="font-weight: bold; color: #EF9A9A;">186</span></p>
    <p style="margin-bottom: 0px;">🎯 <b>Verdaderos Positivos</b> (Moroso detectado): <span style="font-weight: bold; color: #81D4FA;">1313</span></p>
</div>
<hr style="border-color: #3B3155; margin: 25px auto; width: 60%;">
<div style="text-align: left; display: inline-block; font-size: 18px; color: #E2E8F0;">
    <ul style="margin-top: 5px; margin-bottom: 0;">
        <li style="margin-bottom: 8px;">Solo <b>186 de 1,499 morosos</b> se escapan (12.4%)</li>
        <li>Se detectan <b>1,313 de 1,499 morosos</b> (87.6%)</li>
    </ul>
</div>
</div>
""", unsafe_allow_html=True)

# ============================================================
# SECCIÓN 8: MODELO ELEGIDO
# ============================================================
elif seccion == secciones[7]:
    st.markdown("<h1 style='text-align: center; font-size: 42px;'>🏆 El Modelo Ganador: Decision Tree</h1>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div style='text-align: center; font-size: 18px; line-height: 1.6;'>
        <p>Hemos seleccionado el <b>Árbol de Decisión</b> por su equilibrio perfecto entre <b>alta detección de riesgo</b> y <b>total transparencia bancaria</b>.</p>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    
    # Hemos optado por tarjetas en HTML puro inyectado dentro de st.markdown para asegurar 100% de simetría
    # y evitar los problemas de altura de st.info / st.success
    # Dividimos en dos columnas para colocarlas en paralelo
    col1, col2 = st.columns(2)
    
    # Caja Verde
    with col1:
        st.markdown("""
        <div style="background-color: #0E3B20; border: 1px solid #14592F; border-radius: 8px; padding: 25px; height: 350px; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; color: white;">
            <h3 style="color: #4CAF50; margin-bottom: 20px; text-align: center;">✅ ¿Por qué confiar en este modelo?</h3>
            <p style="margin-bottom: 10px;"><b>Interpretabilidad Absoluta:</b> Generamos reglas claras (ej: <i>"Si se retrasó 2 veces y debe X, descartar"</i>). Obligatorio por ley.</p>
            <p style="margin-bottom: 10px;"><b>Rendimiento Excelente:</b> Capturamos al <b>88%</b> de los morosos reales.</p>
            <p><b>Protección Comercial:</b> Mantenemos buena tasa de Precision (72%), denegando el mínimo de préstamos a buenos clientes por error.</p>
        </div>
        """, unsafe_allow_html=True)

    # Caja Azul
    with col2:
        st.markdown("""
        <div style="background-color: #0c203b; border: 1px solid #14355e; border-radius: 8px; padding: 25px; height: 350px; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; color: white;">
            <h3 style="color: #64B5F6; margin-bottom: 20px; text-align: center;">📊 Métricas Finales</h3>
            <p style="margin-bottom: 10px;"><b>Recall (Morosos):</b> <span style="color:#FFA726;">88.0%</span> <i>(El escudo principal del banco)</i></p>
            <p style="margin-bottom: 10px;"><b>Precision (Morosos):</b> 72.0% <i>(Eficiencia comercial)</i></p>
            <p style="margin-bottom: 10px;"><b>Accuracy Global:</b> 76.0% <i>(Acierto total del sistema)</i></p>
            <p><b>F1-Score:</b> 79.0% <i>(Balance acierto/error)</i></p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    
    # 2. Las Variables que mira el modelo (Importancia de Variables)
    st.markdown("<h3 style='text-align: center;'>🔍 ¿En qué se fija el modelo para decidir?</h3>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Las siguientes variables demostraron ser matemáticamente las más determinantes:</p>", unsafe_allow_html=True)
    
    st.write("")
    
    import pandas as pd
    import plotly.express as px
    
    # Datos extraídos directamente del Árbol de Decisión final entrenado con nombres descriptivos
    datos_importancia = {
        'Variable': ['Uso del Crédito Actual', 'Retrasos (30 a 59 días)', 'Retrasos Graves (>90 días)'],
        'Importancia (%)': [59.7, 20.2, 19.8]
    }
    df_importancia = pd.DataFrame(datos_importancia)
    
    # Gráfico circular (Pie/Donut chart) con las variables de importancia
    fig_imp = px.pie(
        df_importancia, 
        values='Importancia (%)', 
        names='Variable',
        color_discrete_sequence=['#1f77b4', '#aec7e8', '#e6f2ff'], # Tonos azules para mantener diseño
        hole=0.4 # Esto lo convierte en donut, si pones 0.0 es un pastel normal
    )
    
    # Formatear cómo se ven los textos en cada "quesito"
    fig_imp.update_traces(
        textposition='inside', 
        textinfo='label+percent',
        hovertemplate='%{label}: %{value:.1f}%'
    )
    
    # Adaptar estilo general y diseño de layout visual
    fig_imp.update_layout(
        showlegend=False, # Ocultamos la leyenda externa para limpiarlo, ya que está en las etiquetas
        margin=dict(t=20, b=20, l=0, r=0), 
        height=350,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )
    
    # Dividir el espacio: Gráfico a la izquierda, Explicación a la derecha
    col_graf, col_texto = st.columns([1.2, 1])
    
    with col_graf:
        st.plotly_chart(fig_imp, use_container_width=True)
        
    with col_texto:
        # Añadimos espaciado superior para alinear verticalmente el texto con el centro del donut
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.warning("""
        ### 🕵️‍♂️ ¿Dónde está la variable `ult_60_89`?
        A priori, los retrasos de 60 a 89 días parecen vitales. Sin embargo, su importancia en el Árbol de Decisión es prácticamente del **0%**.
        
        **¿Por qué ocurre esto? (Multicolinealidad):**
        Existe una altísima correlación entre retrasarse 30, 60 y 90 días. Matemáticamente, la información que aporta `ult_60_89` ya está "absorbida" o explicada por las otras dos (`ult_30_59` y `ult_90`). 
        
        Al ser redundante, el algoritmo la descarta inteligentemente para no sobreponderar los retrasos o "repetir" información.
        """)
        
    st.markdown("---")
    
    st.markdown("<h3 style='text-align: center;'>🧠 La \"mente\" del algoritmo al descubierto</h3>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Así es como el modelo encadena preguntas simples para llegar a una recomendación final de riesgo.</p>", unsafe_allow_html=True)
    
    st.write("")
    
    # Árbol de Decisión Vectorial Completo basado en la imagen original pero estilizado
    nodes = [
        # Nivel 1
        {"id": 1, "x": 695, "y": 20, "w": 220, "h": 90, "bg": "#1E293B", "border": "#334155",
         "lines": ["Uso de Crédito ≤ 40.4%", "gini = 0.5", "samples = 100%", "Predicción: No Moroso"]},
        # Nivel 2
        {"id": 2, "x": 355, "y": 160, "w": 200, "h": 90, "bg": "#064E3B", "border": "#166534",
         "lines": ["Retrasos 30-59 d ≤ 0.5", "gini = 0.407", "samples = 49.3%", "Predicción: No Moroso"]},
        {"id": 3, "x": 1035, "y": 160, "w": 200, "h": 90, "bg": "#450A0A", "border": "#991B1B",
         "lines": ["Retrasos >90 d ≤ 0.5", "gini = 0.42", "samples = 50.7%", "Predicción: Moroso"]},
        # Nivel 3
        {"id": 4, "x": 185, "y": 300, "w": 180, "h": 90, "bg": "#064E3B", "border": "#166534",
         "lines": ["Retrasos >90 d ≤ 0.5", "gini = 0.291", "samples = 40.6%", "Predicción: No Moroso"]},
        {"id": 5, "x": 525, "y": 300, "w": 180, "h": 90, "bg": "#450A0A", "border": "#991B1B",
         "lines": ["Retrasos >90 d ≤ 0.5", "gini = 0.493", "samples = 8.8%", "Predicción: Moroso"]},
        {"id": 6, "x": 865, "y": 300, "w": 180, "h": 90, "bg": "#450A0A", "border": "#991B1B",
         "lines": ["Retrasos 30-59 d ≤ 0.5", "gini = 0.477", "samples = 35.7%", "Predicción: Moroso"]},
        {"id": 7, "x": 1205, "y": 300, "w": 180, "h": 90, "bg": "#450A0A", "border": "#991B1B",
         "lines": ["Retrasos 60-89 d ≤ 0.5", "gini = 0.149", "samples = 14.9%", "Predicción: Moroso"]},
        # Nivel 4 (Hojas)
        {"id": 8, "x": 100, "y": 440, "w": 150, "h": 70, "bg": "#064E3B", "border": "#166534",
         "lines": ["gini = 0.293", "samples = 39.2%", "Predicción: No Moroso"]},
        {"id": 9, "x": 270, "y": 440, "w": 150, "h": 70, "bg": "#450A0A", "border": "#991B1B",
         "lines": ["gini = 0.395", "samples = 1.4%", "Predicción: Moroso"]},
        {"id": 10, "x": 440, "y": 440, "w": 150, "h": 70, "bg": "#450A0A", "border": "#991B1B",
         "lines": ["gini = 0.499", "samples = 7.4%", "Predicción: Moroso"]},
        {"id": 11, "x": 610, "y": 440, "w": 150, "h": 70, "bg": "#450A0A", "border": "#991B1B",
         "lines": ["gini = 0.194", "samples = 1.4%", "Predicción: Moroso"]},
        {"id": 12, "x": 780, "y": 440, "w": 150, "h": 70, "bg": "#450A0A", "border": "#991B1B",
         "lines": ["gini = 0.5", "samples = 22.7%", "Predicción: Moroso"]},
        {"id": 13, "x": 950, "y": 440, "w": 150, "h": 70, "bg": "#450A0A", "border": "#991B1B",
         "lines": ["gini = 0.352", "samples = 13.1%", "Predicción: Moroso"]},
        {"id": 14, "x": 1120, "y": 440, "w": 150, "h": 70, "bg": "#450A0A", "border": "#991B1B",
         "lines": ["gini = 0.187", "samples = 8.8%", "Predicción: Moroso"]},
        {"id": 15, "x": 1290, "y": 440, "w": 150, "h": 70, "bg": "#450A0A", "border": "#991B1B",
         "lines": ["gini = 0.081", "samples = 6.1%", "Predicción: Moroso"]},
    ]

    edges = [
        (1, 2, "TRUE"), (1, 3, "FALSE"),
        (2, 4, ""), (2, 5, ""),
        (3, 6, ""), (3, 7, ""),
        (4, 8, ""), (4, 9, ""),
        (5, 10, ""), (5, 11, ""),
        (6, 12, ""), (6, 13, ""),
        (7, 14, ""), (7, 15, "")
    ]

    svg_els = ['<svg width="1400" height="550" xmlns="http://www.w3.org/2000/svg">']
    
    # Dibujar líneas de conexión
    for pid, cid, lbl in edges:
        p = next(n for n in nodes if n["id"] == pid)
        c = next(n for n in nodes if n["id"] == cid)
        x1, y1 = p["x"], p["y"] + p["h"]
        x2, y2 = c["x"], c["y"]
        svg_els.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#94A3B8" stroke-width="2" />')
        if lbl:
            mx, my = (x1+x2)/2, (y1+y2)/2
            fill_col = "#4ADE80" if lbl == "TRUE" else "#F87171"
            svg_els.append(f'<rect x="{mx-25}" y="{my-12}" width="50" height="24" rx="4" fill="#0E1117"/>')
            svg_els.append(f'<text x="{mx}" y="{my+4}" fill="{fill_col}" font-size="13" font-weight="bold" font-family="sans-serif" text-anchor="middle">{lbl}</text>')
            
    # Dibujar cajas y textos
    for n in nodes:
        x, y, w, h = n["x"], n["y"], n["w"], n["h"]
        rx, ry = x - w/2, y
        svg_els.append(f'<rect x="{rx}" y="{ry}" width="{w}" height="{h}" rx="8" fill="{n["bg"]}" stroke="{n["border"]}" stroke-width="2" />')
        
        for i, text in enumerate(n["lines"]):
            is_root_cond = (i == 0 and len(n["lines"]) == 4)
            is_pred = (i == len(n["lines"]) - 1)
            fsize = "14" if is_root_cond else "13"
            fweight = "bold" if (is_root_cond or is_pred) else "normal"
            fcol = "#F8FAFC" if i == 0 else "#94A3B8"
            if is_pred:
                fcol = "#4ADE80" if "No Moroso" in text else "#F87171"
            svg_els.append(f'<text x="{x}" y="{ry + 22 + i*20}" fill="{fcol}" font-size="{fsize}" font-weight="{fweight}" font-family="sans-serif" text-anchor="middle">{text}</text>')

    svg_els.append('</svg>')
    
    st.markdown('<div style="overflow-x: auto; text-align: center; margin-top: 20px;">' + "".join(svg_els) + '</div><br><br>', unsafe_allow_html=True)

# ============================================================
# SECCIÓN 9: PREDICTOR
# ============================================================
elif seccion == secciones[8]:
    st.markdown("<h1 style='text-align: center; font-size: 42px;'>🔮 Predictor Individual de Riesgo</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 22px; color: #94A3B8;'>Introduce los datos de un cliente para predecir si será moroso o no en tiempo real.</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("<div style='margin-top: 50px;'></div>", unsafe_allow_html=True)
    
    import joblib
    import os
    import pandas as pd
    
    # Cargar el modelo
    modelo_path = os.path.join("Modelos", "modelo_riesgo_definitivo.pkl")
    try:
        modelo = joblib.load(modelo_path)
            
        # Inyectar CSS específico para centrar las etiquetas de los inputs numéricos y hacer los campos más compactos
        st.markdown("""
        <style>
        /* Centrar textos de las etiquetas (labels) de los inputs */
        div[data-testid="stNumberInput"] label p {
            text-align: center;
            width: 100%;
            font-size: 15px;
            color: #CBD5E1;
        }
        /* Opcional: Centrar también el texto que teclea el usuario */
        div[data-testid="stNumberInput"] input {
            text-align: center;
        }
        </style>
        """, unsafe_allow_html=True)
        
        # Crear formulario
        with st.form("predictor_form"):
            st.markdown("<h3 style='text-align: center; color: #E2E8F0;'>📊 Datos del Cliente</h3>", unsafe_allow_html=True)
            st.write("")
            
            # Usamos columnas para darle un "margen" lateral en blanco y comprimir el formulario en el centro
            col_spacer1, col_center, col_spacer2 = st.columns([1, 10, 1])
            
            with col_center:
                # Dentro de la columna central gruesa, dividimos en tres para los datos
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    ratio_uso = st.number_input("Ratio Uso Crédito (ej: 0.4 para 40%)", min_value=0.0, max_value=2.0, value=0.3, step=0.01)
                with col2:
                    retrasos_30_59 = st.number_input("Retrasos 30-59 días (cantidad)", min_value=0, max_value=20, value=0, step=1)
                with col3:
                    retrasos_90 = st.number_input("Retrasos >90 días (cantidad)", min_value=0, max_value=20, value=0, step=1)
                    
                st.write("")
                st.write("")
                submit_button = st.form_submit_button(label="🎯 Calcular Riesgo", use_container_width=True)
            
        if submit_button:
            # Preparar datos para predicción
            input_data = pd.DataFrame({
                'ratio_uso_credito': [ratio_uso],
                'ult_30_59': [retrasos_30_59],
                'ult_90': [retrasos_90]
            })
            
            # Predecir
            prediccion = modelo.predict(input_data)[0]
            probabilidad = modelo.predict_proba(input_data)[0]
            
            st.write("")
            st.markdown("<h3 style='text-align: center;'>⚡ Resultado de la Evaluación</h3>", unsafe_allow_html=True)
            
            # Mostrar resultado con estilo
            if prediccion == 1:
                # Moroso (Rojo)
                prob_str = f"{probabilidad[1]*100:.1f}%"
                st.markdown(f"""
                <div style="background-color: #450A0A; border: 2px solid #991B1B; border-radius: 12px; padding: 25px; text-align: center; margin: 20px auto; max-width: 600px; box-shadow: 0 4px 6px rgba(0,0,0,0.3);">
                    <h1 style="color: #F87171; margin-bottom: 5px;">🚨 ALTO RIESGO / MOROSO</h1>
                    <p style="color: #FECACA; font-size: 16px;">El sistema ha detectado un comportamiento financiero riesgoso.</p>
                    <hr style="border-color: #991B1B; margin: 15px 0;">
                    <h3 style="color: #F8FAFC; margin: 0;">Probabilidad de Impago: {prob_str}</h3>
                </div>
                """, unsafe_allow_html=True)
            else:
                # No Moroso (Verde)
                prob_str = f"{probabilidad[0]*100:.1f}%"
                st.markdown(f"""
                <div style="background-color: #064E3B; border: 2px solid #166534; border-radius: 12px; padding: 25px; text-align: center; margin: 20px auto; max-width: 600px; box-shadow: 0 4px 6px rgba(0,0,0,0.3);">
                    <h1 style="color: #4ADE80; margin-bottom: 5px;">✅ CLIENTE SEGURO</h1>
                    <p style="color: #A7F3D0; font-size: 16px;">El perfil del cliente cumple con las políticas de crédito.</p>
                    <hr style="border-color: #166534; margin: 15px 0;">
                    <h3 style="color: #F8FAFC; margin: 0;">Fiabilidad: {prob_str}</h3>
                </div>
                """, unsafe_allow_html=True)
                
    except FileNotFoundError:
        st.error(f"⚠️ No se ha encontrado el archivo en `{modelo_path}`. Falta guardar el pickle.")

# ============================================================
# SECCIÓN 10: DATASET EXTERNO
# ============================================================
elif seccion == secciones[9]:
    st.markdown("<h1 style='text-align: center; font-size: 42px;'>📁 Predictor Masivo (CSV)</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 22px; color: #94A3B8;'>Sube un archivo con múltiples clientes y procesa sus riesgos en segundos.</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("<div style='margin-top: 30px;'></div>", unsafe_allow_html=True)
    
    import joblib
    import os
    import pandas as pd
    
    # 1. Instrucciones de formato
    with st.expander("ℹ️ Ver formato de archivo requerido"):
        st.write("El archivo CSV debe contener exactamente estas columnas:")
        st.code("ratio_uso_credito, edad, ult_30_59, ratio_deuda, ingreso_mensual, credito_abierto, ult_90, prest_inmob, ult_60_89, dependientes")
        st.write("Nota: El modelo utilizará automáticamente las variables más importantes.")

    st.write("")
    
    uploaded_file = st.file_uploader("Sube tu archivo .csv", type=["csv"])
    
    if uploaded_file is not None:
        try:
            df_input = pd.read_csv(uploaded_file)
            
            # Cargar el modelo
            modelo_path = os.path.join("Modelos", "modelo_riesgo_definitivo.pkl")
            modelo = joblib.load(modelo_path)
            
            # Columnas que espera el modelo (basado en el entrenamiento anterior)
            # El modelo fue entrenado con: ratio_uso_credito, ult_30_59, ult_90
            features = ['ratio_uso_credito', 'ult_30_59', 'ult_90']
            
            # Verificar si las columnas existen
            missing_cols = [col for col in features if col not in df_input.columns]
            
            if missing_cols:
                st.error(f"❌ Faltan las siguientes columnas obligatorias: {', '.join(missing_cols)}")
            else:
                with st.spinner("Procesando predicciones..."):
                    # Preprocesamiento (Capping de outliers como en el entrenamiento)
                    df_proc = df_input[features].copy()
                    df_proc['ratio_uso_credito'] = df_proc['ratio_uso_credito'].clip(upper=1.5)
                    df_proc['ult_30_59'] = df_proc['ult_30_59'].clip(upper=20)
                    df_proc['ult_90'] = df_proc['ult_90'].clip(upper=20)
                    
                    # Predicciones
                    preds = modelo.predict(df_proc)
                    probs = modelo.predict_proba(df_proc)[:, 1]
                    
                    # Añadir resultados al dataframe original
                    df_input['Prediccion_Moroso'] = preds
                    df_input['Probabilidad_Riesgo'] = (probs * 100).round(2)
                    
                    # Resumen visual
                    num_morosos = preds.sum()
                    total = len(preds)
                    tasa_riesgo = (num_morosos / total) * 100
                    
                    st.write("---")
                    col_res1, col_res2, col_res3 = st.columns(3)
                    
                    with col_res1:
                        st.markdown(f"""
                            <div style="text-align: center; padding: 10px;">
                                <p style="color: #94A3B8; margin-bottom: 5px; font-size: 16px;">Clientes Procesados</p>
                                <h2 style="color: white; margin: 0; font-size: 42px;">{total}</h2>
                            </div>
                        """, unsafe_allow_html=True)
                        
                    with col_res2:
                        st.markdown(f"""
                            <div style="text-align: center; padding: 10px;">
                                <p style="color: #94A3B8; margin-bottom: 5px; font-size: 16px;">Posibles Morosos</p>
                                <h2 style="color: white; margin: 0; font-size: 42px;">{int(num_morosos)}</h2>
                            </div>
                        """, unsafe_allow_html=True)
                        
                    with col_res3:
                        st.markdown(f"""
                            <div style="text-align: center; padding: 10px;">
                                <p style="color: #94A3B8; margin-bottom: 5px; font-size: 16px;">Clientes Seguros</p>
                                <h2 style="color: white; margin: 0; font-size: 42px;">{int(total - num_morosos)}</h2>
                            </div>
                        """, unsafe_allow_html=True)
                    
                    st.write("")
                    st.markdown("<h3 style='text-align: center; color: #E2E8F0; margin-bottom: 20px;'>📋 Vista Previa de Resultados</h3>", unsafe_allow_html=True)
                    st.dataframe(df_input.style.apply(lambda x: ['background-color: #450A0A' if x.Prediccion_Moroso == 1 else 'background-color: #064E3B' for i in range(len(x))], axis=1), use_container_width=True)
                    
                    # Botón de descarga
                    csv = df_input.to_csv(index=False).encode('utf-8')
                    st.download_button(
                        label="📥 Descargar Resultados (CSV)",
                        data=csv,
                        file_name="predicciones_riesgo_masivo.csv",
                        mime="text/csv",
                        use_container_width=True
                    )
                    
        except Exception as e:
            st.error(f"Ocurrió un error al procesar el archivo: {e}")

# ============================================================
# SECCIÓN 11: CONCLUSIONES
# ============================================================
elif seccion == secciones[10]:
    st.markdown("<h1 style='text-align: center; font-size: 42px;'>🎯 Conclusiones y Próximos Pasos</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 20px; color: #94A3B8;'>Balance final del proyecto de detección de riesgo crediticio.</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("<div style='margin-top: 40px;'></div>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div style="background-color: #0E3B20; border: 1px solid #14592F; border-radius: 12px; padding: 25px; height: 380px; text-align: center; color: white; display: flex; flex-direction: column; justify-content: center;">
            <h3 style="color: #4ADE80; margin-bottom: 25px; font-size: 28px;">✅ Conclusiones del Proyecto</h3>
            <p style="font-size: 20px; line-height: 1.6; text-align: center;">
                <b>Alta Capacidad Predictiva:</b> Logramos detectar al 88% de los morosos (Recall), cumpliendo el objetivo principal.<br><br>
                <b>Variables Críticas:</b> El uso de crédito e impagos cortos son los motores principales del riesgo.<br><br>
                <b>Decisiones Explicables:</b> El modelo es transparente y permite justificar cada decisión ante público objetivo.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div style="background-color: #0c203b; border: 1px solid #14355e; border-radius: 12px; padding: 25px; height: 380px; text-align: center; color: white; display: flex; flex-direction: column; justify-content: center;">
            <h3 style="color: #64B5F6; margin-bottom: 20px; font-size: 28px;">🚀 Próximos Pasos</h3>
            <p style="font-size: 18px; line-height: 1.5; text-align: center;">
                <b>Variables de Estabilidad:</b> Antigüedad laboral y tipo de contrato.<br><br>
                <b>Variables de Estilo de Vida:</b> Tenencia de vivienda y nivel educativo.<br><br>
                <b>Variables de Buró Externo:</b> Consultas recientes y deudas en otras entidades.<br><br>
                <b>Variables de Perfil Transaccional:</b> Tendencia de ahorro y patrones de consumo.<br><br>
                <b>Monitorización:</b> Re-entrenamiento continuo para cambios del mercado.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<div style='margin-top: 140px;'></div>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; color: #4ADE80; font-size: 48px;'>🏆 Fin de la Presentación</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 24px; color: #94A3B8;'>¡Gracias por su tiempo y atención!</p>", unsafe_allow_html=True)
