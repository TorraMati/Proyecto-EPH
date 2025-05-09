import os
import sys
import streamlit as st
# Construcción correcta de la ruta
ruta = os.path.abspath("../code/src")
sys.path.append(ruta)

import function_streamlit as functions

st.title("CARGA DE DATOS")

fechaInicio = functions.get_fecha_archivo_antiguo()
fechaFin = functions.get_fecha_archivo_nuevo()

st.write(
    f"El sistema tiene información desde {fechaInicio} a {fechaFin}"
)

if st.button("Cargar datos"):
    st.write("Cargando datos...")
    functions.forzar_actualizacion()
    st.write("Datos cargados correctamente.")
