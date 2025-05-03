import streamlit as st
import os
import sys
sys.path.append(os.path.abspath("../../src"))
import functions

st.title("CARGA DE DATOS")

fechaInicio = functions.get_fecha_archivo_antiguo()
fechaFin = functions.get_fecha_archivo_nuevo()

st.write(
    f"el sistema tiene informacion desde {fechaInicio} a {fechaFin}"
)