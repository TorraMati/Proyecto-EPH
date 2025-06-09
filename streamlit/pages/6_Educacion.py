import streamlit as st
import os
import sys
# Construcción correcta de la ruta
ruta = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src'))
if ruta not in sys.path:
    sys.path.append(ruta)
import constantes
from functions_de_pages import p6_Educacion as function

st.title("Educacion")
st.write("En esta sección se visualizará información relacionada al nivel de educación alcanzado por la población argentina según la EPH.")
st.markdown('---')

