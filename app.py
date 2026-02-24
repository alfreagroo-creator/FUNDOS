import streamlit as st
import pandas as pd

st.set_page_config(page_title="Cuadratura Ganadera", layout="wide")

st.title("🚜 Control de Existencias - Cuadratura SAG")

# --- SECCIÓN 1: CARGA DE DATOS DEL SAG (SIPEC) ---
st.sidebar.header("1. Cargar Datos SIPEC (SAG)")
archivo_sag = st.sidebar.file_uploader("Sube el Excel o CSV del SAG", type=['csv', 'xlsx'])

# --- SECCIÓN 2: INGRESO DE ANIMALES EN TERRENO ---
st.header("2. Registro Físico en el Fundo")
diio_input = st.text_input("Ingresa el número de DIIO (o usa escáner):")
if 'fisico' not in st.session_state:
    st.session_state.fisico = []

if st.button("Registrar Animal"):
    if diio_input:
        st.session_state.fisico.append(diio_input)
        st.success(f"DIIO {diio_input} registrado localmente.")

# --- SECCIÓN 3: COMPARACIÓN Y RESULTADOS ---
if archivo_sag and st.session_state.fisico:
    st.header("📊 Resultado de la Cuadratura")
    
    # Leer datos del SAG
    df_sag = pd.read_csv(archivo_sag) if archivo_sag.name.endswith('csv') else pd.read_excel(archivo_sag)
    # Asumimos que la columna se llama 'DIIO'
    lista_sag = set(df_sag['DIIO'].astype(str))
    lista_fisica = set(st.session_state.fisico)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("❌ Faltantes (Están en SAG, no en terreno)")
        faltantes = lista_sag - lista_fisica
        if faltantes:
            st.error(f"Faltan {len(faltantes)} animales")
            st.write(list(faltantes))
        else:
            st.success("¡Todo coincide con el SAG!")

    with col2:
        st.subheader("⚠️ No Regularizados (En terreno, no en SAG)")
        sobrantes = lista_fisica - lista_sag
        if sobrantes:
            st.warning(f"Hay {len(sobrantes)} animales no registrados online")
            st.write(list(sobrantes))
        else:
            st.success("Sin animales extra.")
else:
    st.info("Sube el archivo del SAG y registra al menos un animal para ver la comparación.")