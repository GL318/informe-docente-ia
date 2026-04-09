import streamlit as st
from PIL import Image
import pytesseract
import os
from openai import OpenAI

st.title("📘 InformeDocente IA")

# API KEY desde entorno
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

uploaded_file = st.file_uploader("Subir imagen", type=["jpg", "png", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Imagen cargada")

    st.write("🔍 Analizando...")

    texto = pytesseract.image_to_string(image, lang='spa')

    st.subheader("Texto detectado:")
    st.write(texto)

    if st.button("Generar informe"):
        prompt = f"""
        Sos docente en Argentina. Redactá un informe pedagógico formal breve basado en:

        {texto}

        Incluí desempeño, dificultades y recomendaciones.
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        informe = response.choices[0].message.content

        st.subheader("📝 Informe:")
        st.write(informe)
