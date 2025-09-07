import streamlit as st
import qrcode
from io import BytesIO
from PIL import Image

# --- Streamlit App ---
st.set_page_config(layout="wide", page_title="Generador de Código QR")

# CSS para mejorar el diseño visual
st.markdown('''
<style>
    .main {
        background-color: #f9f9f9;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.1);
    }
    .stButton > button {
        background-color: #4CAF50;
        color: white;
        border: none;
        padding: 10px 20px;
        text-align: center;
        text-decoration: none;
        display: inline-block;
        font-size: 16px;
        margin: 4px 2px;
        cursor: pointer;
        border-radius: 5px;
    }
    .stButton > button:hover {
        background-color: #45a049;
    }
</style>
''', unsafe_allow_html=True)

# Dividir el layout en 4 columnas de igual ancho
col1, col2, col3, col4 = st.columns(4)

# Inicializar el historial en session_state
if "url_history" not in st.session_state:
    st.session_state["url_history"] = []

# Título, descripción, entrada y botón en columnas 1-2 (UI principal)
with col1:
    st.title("Generador de Código QR para Enlaces Web")
    st.markdown("""
Esta aplicación genera un código QR para cualquier enlace web que proporciones. 
Puedes escanear el código QR generado para acceder rápidamente al enlace desde tu dispositivo móvil.
""")
    st.header("Introduce el enlace de la página web")
    url_input = st.text_input("Enlace (URL):", placeholder="https://ejemplo.com")
    generate_clicked = st.button("Generar QR")

# Renderizar historial SIEMPRE en la tercera columna
with col3:
    st.header("Historial de URLs")
    for i, url in enumerate(st.session_state["url_history"], start=1):
        st.write(f"{i}. {url}")

# Generación y resultado del QR
if 'generate_clicked' in locals() and generate_clicked:
    if url_input:
        try:
            # Crear el código QR
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=5,  # Reducir el tamaño del QR
                border=2,
            )
            qr.add_data(url_input)
            qr.make(fit=True)

            # Convertir a imagen
            img = qr.make_image(fill_color="black", back_color="white")

            # Guardar en el historial (máximo 10)
            if url_input not in st.session_state["url_history"]:
                st.session_state["url_history"].insert(0, url_input)
                if len(st.session_state["url_history"]) > 10:
                    st.session_state["url_history"].pop()

            # Preparar buffer PNG
            buffer = BytesIO()
            img.save(buffer, format="PNG")
            buffer.seek(0)

            # Mostrar resultados en las dos primeras columnas
            with col1:
                st.subheader("Código QR Generado")
                st.image(buffer, caption="Escanea este código QR para acceder al enlace", use_container_width=False, width=200)

            with col2:
                st.subheader("")
                st.download_button(
                    label="📥 Descargar Código QR",
                    data=buffer.getvalue(),
                    file_name="codigo_qr.png",
                    mime="image/png"
                )
                st.code(url_input, language="")
        except Exception as e:
            st.error(f"Error al generar el código QR: {e}")
    else:
        st.warning("Por favor, introduce un enlace válido para generar el código QR.")
