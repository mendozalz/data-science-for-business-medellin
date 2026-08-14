import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración de página
st.set_page_config(page_title="Simulador de Ventas", page_icon="📊", layout="wide")

# Estilos visuales de la app
st.markdown("""
<style>
    .reportview-container .main .block-container {
        padding-top: 2rem;
    }
    /* Estilo para simular tarjetas en las métricas */
    div[data-testid="metric-container"] {
        background-color: #ffffff;
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        padding: 15px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
</style>
""", unsafe_allow_html=True)

# Cargar modelo y datos
@st.cache_resource
def load_model():
    return joblib.load('models/modelo_final.joblib')

@st.cache_data
def load_data():
    df = pd.read_csv('data/processed/inferencia_df_transformado.csv')
    df['fecha'] = pd.to_datetime(df['fecha'])
    return df

try:
    model = load_model()
    df_base = load_data()
except Exception as e:
    st.error(f"Error cargando modelo o datos: {e}")
    st.stop()


def formatear_cop(valor):
    return f"COP {valor:,.2f}"


def formatear_delta_cop(valor):
    if valor > 0:
        return f"+COP {valor:,.2f}"
    if valor < 0:
        return f"-COP {abs(valor):,.2f}"
    return "COP 0.00"

# Ordenar para garantizar secuencia temporal
df_base = df_base.sort_values(by=['producto_id', 'fecha']).reset_index(drop=True)
productos = df_base['nombre'].unique().tolist()
productos.sort()

# ================= SIDEBAR =================
st.sidebar.title("📦 Selecciona el producto")
producto_seleccionado = st.sidebar.selectbox("", productos, label_visibility="collapsed")

st.sidebar.markdown("---")
descuento = st.sidebar.slider("🔥 Ajuste de Descuento", -50, 50, 0, 5, format="%d%%")

st.sidebar.markdown("---")
st.sidebar.markdown("**🏢 Escenario de Competencia**")
escenario_comp = st.sidebar.radio(
    "",
    ["Actual (0%)", "Competencia -5%", "Competencia +5%"],
    label_visibility="collapsed"
)

st.sidebar.markdown("---")
# El botón de simular se eliminó porque la app es reactiva y se actualiza automáticamente.

# ================= LÓGICA DE PREDICCIÓN =================
def predecir_escenario(df_prod, desc_val, esc_comp):
    df_sim = df_prod.copy().sort_values('fecha').reset_index(drop=True)
    
    # 1. Recalcular precios según descuento
    df_sim['precio_venta'] = df_sim['precio_base'] * (1 + desc_val / 100.0)
    df_sim['descuento_porcentaje'] = desc_val
    
    # 2. Ajustar escenario de competencia
    factor_comp = 1.0
    if esc_comp == "Competencia -5%":
        factor_comp = 0.95
    elif esc_comp == "Competencia +5%":
        factor_comp = 1.05
        
    df_sim['precio_competencia'] = df_sim['precio_competencia'] * factor_comp
    df_sim['ratio_precio'] = df_sim['precio_venta'] / df_sim['precio_competencia']
    
    # Variables que espera el modelo
    features = list(model.feature_names_in_)
    predicciones = []
    
    # Inicializar lags del día 1 (calculados desde octubre)
    lags_actuales = [
        df_sim.loc[0, 'lag_1'], df_sim.loc[0, 'lag_2'], df_sim.loc[0, 'lag_3'],
        df_sim.loc[0, 'lag_4'], df_sim.loc[0, 'lag_5'], df_sim.loc[0, 'lag_6'], df_sim.loc[0, 'lag_7']
    ]
    
    for i in range(len(df_sim)):
        # Inyectar lags actualizados a la fila
        for j in range(1, 8):
            df_sim.loc[i, f'lag_{j}'] = lags_actuales[j-1]
        
        # Calcular media móvil 7
        df_sim.loc[i, 'media_movil_7'] = np.mean(lags_actuales)
        
        # Extraer fila y predecir
        X_row = df_sim.loc[[i], features]
        pred = max(0, float(model.predict(X_row)[0]))
        predicciones.append(pred)
        
        # Actualizar lags con la prediccion continua para conservar sensibilidad
        lags_actuales = [pred] + lags_actuales[:-1]
        
    df_sim['prediccion_unidades'] = predicciones
    df_sim['ingresos_proyectados'] = df_sim['prediccion_unidades'] * df_sim['precio_venta']
    return df_sim

# ================= EJECUCIÓN REACTIVA =================
with st.spinner("Procesando predicciones..."):
    df_prod = df_base[df_base['nombre'] == producto_seleccionado].copy()
    
    # Simulación Principal
    df_res = predecir_escenario(df_prod, descuento, escenario_comp)
    
    # Simulaciones para comparativa
    df_res_0 = predecir_escenario(df_prod, descuento, "Actual (0%)")
    df_res_minus5 = predecir_escenario(df_prod, descuento, "Competencia -5%")
    df_res_plus5 = predecir_escenario(df_prod, descuento, "Competencia +5%")

# ================= MAIN DASHBOARD =================
st.title("📊 Dashboard de Predicción - Noviembre 2025")
st.subheader(f"Producto: {producto_seleccionado}")
st.markdown("<br>", unsafe_allow_html=True)

# --- KPIs ---
col1, col2, col3, col4 = st.columns(4)

total_unidades = df_res['prediccion_unidades'].sum()
total_ingresos = df_res['ingresos_proyectados'].sum()
precio_promedio = df_res['precio_venta'].mean()
desc_promedio = df_res['descuento_porcentaje'].mean()
total_unidades_base = df_res_0['prediccion_unidades'].sum()
total_ingresos_base = df_res_0['ingresos_proyectados'].sum()

col1.metric("🛒 Unidades Totales", f"{total_unidades:.2f}")
col2.metric("Ingresos Proyectados", formatear_cop(total_ingresos))
col3.metric("Precio Promedio", formatear_cop(precio_promedio))
col4.metric("🏷️ Descuento Promedio", f"{desc_promedio:.1f}%")

st.markdown("<br>", unsafe_allow_html=True)

# --- IMPACTO DEL ESCENARIO ACTIVO ---
st.markdown("### 🎯 Impacto del Escenario Activo")
st.caption("Comparativa del escenario seleccionado frente al escenario base Actual (0%).")

delta_unidades = total_unidades - total_unidades_base
delta_ingresos = total_ingresos - total_ingresos_base
precio_competencia_promedio = df_res['precio_competencia'].mean()
ratio_precio_promedio = df_res['ratio_precio'].mean()

e1, e2, e3, e4 = st.columns(4)

e1.metric("Escenario Activo", escenario_comp)
e2.metric("Precio Competencia Prom.", formatear_cop(precio_competencia_promedio))
e3.metric("Ratio Precio Prom.", f"{ratio_precio_promedio:.3f}")
e4.metric(
    "Delta Ingresos vs Actual",
    formatear_cop(total_ingresos),
    delta=formatear_delta_cop(delta_ingresos)
)

st.metric(
    "Delta Unidades vs Actual",
    f"{total_unidades:.2f}",
    delta=f"{delta_unidades:+.2f}"
)

st.markdown("<br>", unsafe_allow_html=True)

# --- GRÁFICO ---
st.markdown("### 📈 Predicción Diaria de Ventas")
fig, ax = plt.subplots(figsize=(12, 5))
sns.set_theme(style="whitegrid")

df_res['dia'] = df_res['fecha'].dt.day

# Línea principal
ax.plot(df_res['dia'], df_res['prediccion_unidades'], marker='o', color='#667eea', linewidth=2, label='Unidades Vendidas')

# Black Friday
bf_day = 28
bf_val = df_res.loc[df_res['dia'] == bf_day, 'prediccion_unidades'].values
if len(bf_val) > 0:
    bf_val = bf_val[0]
    # Punto rojo y línea vertical
    ax.plot(bf_day, bf_val, marker='o', color='#e53935', markersize=10, label='Black Friday', linestyle='None', zorder=5)
    ax.axvline(x=bf_day, color='#e53935', linestyle='--', alpha=0.7)
    
    # Anotación (Flecha y texto)
    y_max = ax.get_ylim()[1]
    y_text = y_max + (y_max * 0.05) if y_max > bf_val else bf_val + 1
    
    ax.annotate('🛍️ BLACK FRIDAY', 
                xy=(bf_day, bf_val), 
                xytext=(bf_day, y_text),
                color='#e53935', 
                fontweight='bold', 
                fontsize=10,
                ha='center',
                arrowprops=dict(facecolor='#e53935', edgecolor='#e53935', shrink=0.05, width=1.5, headwidth=6))

ax.set_title('Predicción de Ventas Diarias - Noviembre 2025', pad=15, fontweight='bold', fontsize=12)
ax.set_ylabel('Unidades Vendidas', fontweight='bold')
ax.set_xlabel('')
ax.legend(loc='upper left')

st.pyplot(fig)

st.markdown("<br>", unsafe_allow_html=True)

# --- TABLA DETALLADA ---
st.markdown("### 📋 Detalle Diario de Ventas")

df_tabla = df_res[['fecha', 'precio_venta', 'precio_competencia', 'descuento_porcentaje', 'prediccion_unidades', 'ingresos_proyectados', 'dia_semana']].copy()
df_tabla.columns = ['Fecha', 'Precio Venta', 'Precio Competencia', 'Descuento', 'Unidades', 'Ingresos', 'Día']
df_tabla['Fecha'] = df_tabla['Fecha'].dt.strftime('%Y-%m-%d')

st.dataframe(
    df_tabla.style.format({
        'Precio Venta': formatear_cop,
        'Precio Competencia': formatear_cop,
        'Descuento': '{:.1f}%',
        'Unidades': '{:.2f}',
        'Ingresos': formatear_cop
    }),
    use_container_width=True
)

st.markdown("<br>", unsafe_allow_html=True)

# --- COMPARATIVA ESCENARIOS ---
st.markdown("### 🔄 Comparativa de Escenarios de Competencia")
st.caption("Manteniendo el descuento seleccionado y variando solo los precios de la competencia")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("**Sin Cambios (0%)**")
    st.metric("Unidades", f"{df_res_0['prediccion_unidades'].sum():.2f}")
    st.metric("Ingresos", formatear_cop(df_res_0['ingresos_proyectados'].sum()))

with c2:
    st.markdown("**Competencia Baja (-5%)**")
    st.metric("Unidades", f"{df_res_minus5['prediccion_unidades'].sum():.2f}")
    st.metric("Ingresos", formatear_cop(df_res_minus5['ingresos_proyectados'].sum()))

with c3:
    st.markdown("**Competencia Alta (+5%)**")
    st.metric("Unidades", f"{df_res_plus5['prediccion_unidades'].sum():.2f}")
    st.metric("Ingresos", formatear_cop(df_res_plus5['ingresos_proyectados'].sum()))

st.markdown("<br>", unsafe_allow_html=True)
st.success("✅ Simulación completada con éxito")
