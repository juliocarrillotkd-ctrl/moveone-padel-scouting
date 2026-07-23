import streamlit as st
import pandas as pd
import datetime

st.set_page_config(page_title="MoveOne Padel Scouting", page_icon="🎾", layout="wide")

# Custom CSS styling
st.markdown("""
<style>
    .main-header {
        background-color: #1e3a2f;
        color: white;
        padding: 20px;
        border-radius: 8px;
        margin-bottom: 20px;
    }
    .metric-card {
        background-color: #f0fdf4;
        border: 1px solid #bbf7d0;
        padding: 15px;
        border-radius: 6px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h1>MoveOne &bull; Sistema de Análisis Táctico</h1>
    <p>App de Registro y Scouting en Vivo para Pistas de Pádel</p>
</div>
""", unsafe_allow_html=True)

# Initialize session state for matches
if 'matches' not in st.session_state:
    st.session_state.matches = []

# Sidebar for Match Setup & Data Entry
st.sidebar.header("⚙️ Configuración del Partido")
match_name = st.sidebar.text_input("Identificador del Partido", "Entrenamiento Táctico 1")
p1_name = st.sidebar.text_input("Jugador 1 (Propio)", "Jugador A")
p2_name = st.sidebar.text_input("Jugador 2 (Propio)", "Jugador B")
r1_name = st.sidebar.text_input("Rival 1", "Rival 1")
r2_name = st.sidebar.text_input("Rival 2", "Rival 2")

st.sidebar.markdown("---")
st.sidebar.header("📝 Registro Punto por Punto")

with st.sidebar.form("point_form", clear_on_submit=True):
    ganador = st.selectbox("Punto ganado por:", ["Propia Pareja", "Rival"])
    desenlace = st.selectbox("Desenlace:", ["Error No Forzado", "Ganador Limpio", "Error Forzado", "Saque Directo"])
    golpe = st.selectbox("Golpe / Situación:", ["Globo Corto", "Volea", "Bandeja / Víbora", "Smash / Por 3", "Bajada de Pared", "Peloteo / Transición"])
    responsable = st.selectbox("Implicado:", [p1_name, p2_name, r1_name, r2_name])
    critico = st.checkbox("¿Punto Crítico (Break / Oro)?")
    
    submit_point = st.form_submit_button("Registrar Punto ➕")
    
    if submit_point:
        point_data = {
            "Match": match_name,
            "Timestamp": datetime.datetime.now().strftime("%H:%M:%S"),
            "Ganador": ganador,
            "Desenlace": desenlace,
            "Golpe": golpe,
            "Implicado": responsable,
            "Critico": "Sí" if critico else "No"
        }
        st.session_state.matches.append(point_data)
        st.success("¡Punto registrado!")

# Main Dashboard Display
if len(st.session_state.matches) > 0:
    df = pd.DataFrame(st.session_state.matches)
    
    col1, col2, col3, col4 = st.columns(4)
    total_puntos = len(df)
    puntos_propios = len(df[df["Ganador"] == "Propia Pareja"])
    puntos_rivales = len(df[df["Ganador"] == "Rival"])
    enf_count = len(df[df["Desenlace"] == "Error No Forzado"])
    
    with col1:
        st.metric("Total Puntos", total_puntos)
    with col2:
        st.metric("Puntos Propios", puntos_propios)
    with col3:
        st.metric("Puntos Rivales", puntos_rivales)
    with col4:
        st.metric("Errores No Forzados", enf_count)
        
    st.markdown("---")
    
    col_tab1, col_tab2 = st.tabs(["📊 Historial de Puntos", "📈 Análisis Táctico"])
    
    with col_tab1:
        st.subheader("Registro Detallado")
        st.dataframe(df, use_container_width=True)
        
        if st.button("🗑️ Reiniciar Datos de Sesión"):
            st.session_state.matches = []
            st.rerun()

    with col_tab2:
        st.subheader("Desglose por Golpe / Situación")
        if not df.empty:
            golpes_counts = df["Golpe"].value_counts()
            st.bar_chart(golpes_counts)
            
            st.subheader("Errores o Causas por Jugador")
            enf_df = df[df["Desenlace"] == "Error No Forzado"]
            if not enf_df.empty:
                jugador_enf = enf_df["Implicado"].value_counts()
                st.bar_chart(jugador_enf)
            else:
                st.info("Aún no hay errores no forzados registrados para mostrar gráfico por jugador.")
else:
    st.info("👈 Utiliza el panel lateral para comenzar a registrar los puntos del partido en tiempo real.")
