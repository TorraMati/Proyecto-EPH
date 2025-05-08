import os
import sys
import streamlit as st
# Construcción correcta de la ruta
ruta = os.path.abspath("../code/src")
sys.path.append(ruta)


import functions

st.title("CARGA DE DATOS")

fechaInicio = functions.get_fecha_archivo_antiguo()
fechaFin = functions.get_fecha_archivo_nuevo()

st.write(
    f"El sistema tiene información desde {fechaInicio} a {fechaFin}"
)

st.button("forzar actualizacion",on_clicks=functions.forzar_actualizacion(),key = "actualizacion")