"""Application de démonstration (Streamlit).

Lancement : `docker compose up app` puis http://localhost:8501
"""
import numpy as np
import streamlit as st
from PIL import Image

from app.registry import MODULES, load

st.set_page_config(page_title="ADAS · Computer Vision", layout="wide")
st.title("ADAS · démonstration Computer Vision")
st.caption("Maquette pédagogique : ce n'est pas un système de sécurité opérationnel.")

selected = st.sidebar.multiselect("Modules à exécuter", list(MODULES), default=list(MODULES)[:1])
upload = st.file_uploader("Image", type=["jpg", "jpeg", "png"])

if upload is not None:
    rgb = np.array(Image.open(upload).convert("RGB"))
    frame = rgb[:, :, ::-1].copy()  # RGB -> BGR (convention OpenCV)
    st.image(rgb, caption="Entrée", use_container_width=True)

    for label in selected:
        st.subheader(label)
        try:
            result = load(MODULES[label])(frame)
        except Exception as exc:  # un module en erreur ne bloque pas les autres
            st.error(f"Erreur : {exc}")
            continue
        left, right = st.columns(2)
        if result.annotated is not None:
            left.image(result.annotated[:, :, ::-1], use_container_width=True)
        right.json(result.data)
else:
    st.info("Chargez une image pour lancer les modules sélectionnés.")
