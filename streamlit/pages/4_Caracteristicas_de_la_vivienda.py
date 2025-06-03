import streamlit as st
import os
import sys


# Construcción correcta de la ruta
ruta = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src'))
if ruta not in sys.path:
    sys.path.append(ruta)
from functions_de_pages import function_caracteristicas_vivienda as function
titulo = st.title("Características de la vivienda")