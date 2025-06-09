import streamlit as st
import os
import sys

ruta = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src'))
if ruta not in sys.path:
    sys.path.append(ruta)
import constantes
from functions_de_pages import p7_Ingresos as functions

titulo = st.title("Ingresos")
