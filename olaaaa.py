import streamlit as st
import base64
import requests # <-- Esta es la herramienta nueva que manda los mensajes

# --- 🔑 TUS CLAVES DE TELEGRAM 🔑 ---
# Pega tu token y tu ID aquí adentro de las comillas:
TOKEN = "8632097497:AAEqlVRWC3wqGiABy97LPWKWqCL9wBrrQkA"
CHAT_ID = "8241463569"

# Función mágica para enviar el mensaje a tu celular
def enviar_alerta(mensaje):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    datos = {"chat_id": CHAT_ID, "text": mensaje}
    try:
        requests.post(url, json=datos)
    except:
        st.error("Hubo un error de conexión, no se pudo enviar.")

# --- CONFIGURACIÓN DE PÁGINA ---
st.set_page_config(page_title="Mi Comunicador 🐾", layout="wide")

def configurar_fondo(imagen):
    try:
        with open(imagen, 'rb') as f:
            data = f.read()
        b64 = base64.b64encode(data).decode()
        st.markdown(
            f"""
            <style>
            .stApp {{
                background-image: url("data:image/jpg;base64,{b64}");
                background-size: cover;
                background-position: center;
                background-attachment: fixed;
            }}
            </style>
            """,
            unsafe_allow_html=True
        )
    except FileNotFoundError:
        st.warning("⚠️ Asegúrate de tener la imagen de fondo como 'olaaa.jpg' en esta carpeta.")

configurar_fondo('olaaa.jpg')

# --- TÍTULO Y MENSAJE PERSONALIZADO ---
st.title("🐾 Mi Comunicador de Gatitos")

mensaje_personalizado = st.text_area("¿Quieres decirme algo más?", placeholder="Escribe tu mensaje aquí (opcional)...", help="Aquí puedes escribir un mensaje corto.")

if st.button("🚨 ENVIAR ALERTA / MENSAJE 🚨", type="primary", use_container_width=True):
    if mensaje_personalizado:
        enviar_alerta(f"🚨 ALERTA: Leo escribió esto: '{mensaje_personalizado}'")
        st.success("¡Aviso enviado a Karla!")
    else:
        enviar_alerta("🚨 ALERTA GENERAL: Leo necesita tu atención.")
        st.success("¡Alerta general enviada a Karla!")

st.divider()

# --- PANEL DE GATITOS ---
st.subheader("O selecciona un gatito para decirme cómo te sientes:")
col1, col2, col3 = st.columns(3)

# --- FILA 1 ---
with col1:
    st.image("gato feliz.jpg", caption="tqm", use_container_width=True)
    if st.button("😊 Gato feliz", use_container_width=True):
        enviar_alerta("😊 Leo se siente: Tranquilo y feliz (Gato feliz).")
        st.success("¡Enviado a Karla!")

with col2:
    st.image("gato asi de ahh.jpg", caption="Sobreestimuladooo", use_container_width=True)
    if st.button("🤪 Gato aaaaahhh", use_container_width=True):
        enviar_alerta("🤪 Leo se siente: Sobreestimulado (Gato aaaaahhh).")
        st.warning("¡Enviado a Karla!")

with col3:
    st.image("gato pispe.jpg", caption="sí abrazo", use_container_width=True)
    if st.button("😢 Gato pispe", use_container_width=True):
        enviar_alerta("😢 Leo se siente: Pispe / abrumado, necesita espacio o abrazo.")
        st.error("¡Enviado a Karla!")

# --- FILA 2 ---
with col1:
    st.image("gato sorprendido.jpg", caption="Gato sorprendido ", use_container_width=True)
    if st.button("😲 Gato sorprendido", use_container_width=True):
        enviar_alerta("😲 Leo se siente: Sorprendido.")
        st.warning("¡Enviado a Karla!")

with col2:
    st.image("gato escucha musica.jpg", caption="me relajooo", use_container_width=True)
    if st.button("🎧 Gato música", use_container_width=True):
        enviar_alerta("🎧 Leo está: Escuchando música / Regulándose.")
        st.info("¡Enviado a Karla!")

with col3:
    st.image("gato dormido.png", caption="descansando/necesito calma", use_container_width=True)
    if st.button("😴 Gato dormido", use_container_width=True):
        enviar_alerta("😴 Leo está: Descansando, necesita calma.")
        st.info("¡Enviado a Karla!")

# --- FILA 3 ---
with col1:
    st.image("gato cansado.jpg", caption="quiero descansar", use_container_width=True)
    if st.button("😩 Gato cansado", use_container_width=True):
        enviar_alerta("😩 Leo se siente: Cansado, con poca batería.")
        st.warning("¡Enviado a Karla!")

with col2:
    st.image("gato asustado.jpg", caption="asustado/ansioso", use_container_width=True)
    if st.button("😨 Gato asustado", use_container_width=True):
        enviar_alerta("😨 Leo se siente: Asustado / Ansioso.")
        st.error("¡Enviado a Karla!")

with col3:
    st.image("gato aburrido.jpg", caption="Gato aburrido ", use_container_width=True)
    if st.button("😑 Gato aburrido", use_container_width=True):
        enviar_alerta("😑 Leo se siente: Aburrido.")
        st.warning("¡Enviado a Karla!")

# --- FILA 4 ---
with col1:
    st.image("gato nojado.jpg", caption="dame unos momentos", use_container_width=True)
    if st.button("😡 Gato enojado", use_container_width=True):
        enviar_alerta("😡 Leo se siente: Enojado. Dale unos momentos.")
        st.error("¡Enviado a Karla!")

with col2:
    st.image("gato triste.jpg", caption="no me toques, necesito espacio", use_container_width=True)
    if st.button("😭 Gato triste", use_container_width=True):
        enviar_alerta("😭 Leo se siente: Muy triste.")
        st.error("¡Enviado a Karla!")

with col3:
    st.image("gato asii.jpg", caption="Gato asiiii 🤪", use_container_width=True)
    if st.button("te dire que pasa pero espera", use_container_width=True):
        enviar_alerta("🤪 Leo se siente: Asiiii (Raro/Saturado).")
        st.info("¡Enviado a Karla!")

# --- FILA 5 ---
with col1:
    st.image("danonino.png", caption="Gato Danonino 🍓", use_container_width=True)
    if st.button("🍓 quieroo unoo", use_container_width=True):
        enviar_alerta("🍓 Leo quiere: Un Danonino o algo dulce.")
        st.success("¡Enviado a Karla!")


with col3:
    pass

st.write("---")
st.caption("Creado con mucho ❤️ para mi novio.")
