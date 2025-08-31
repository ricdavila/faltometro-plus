import streamlit as st
import registro_manager

texto = registro_manager.carregar_registro()
st.json(texto)
