import os
import sys
import streamlit as st
ruta = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src'))
if ruta not in sys.path:
    sys.path.append(ruta)

import function_streamlit as functions

st.title("CARGA DE DATOS")

fechaInicio = functions.get_fecha_archivo_antiguo()
fechaFin = functions.get_fecha_archivo_nuevo()

st.write(
    f"El sistema tiene información desde {fechaInicio} a {fechaFin}"
)

if st.button("Cargar datos de hogar"):
    functions.forzar_actualizacion()
    st.write("Datos cargados correctamente.")
