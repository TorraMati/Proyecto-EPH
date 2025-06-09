import os
import sys
import streamlit as st
ruta = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src'))
if ruta not in sys.path:
    sys.path.append(ruta)

import function_streamlit as functions

st.title("CARGA DE DATOS")
st.write("En esta sección se visualizará la información almacenada con la que cuenta actualmente el sistema")

fechaInicio = functions.get_fecha_archivo_antiguo()
fechaFin = functions.get_fecha_archivo_nuevo()

st.markdown('---')

st.subheader(f"El sistema almacena datos desde:  0{fechaInicio}  a  0{fechaFin}")


with st.container(border = True):
    st.write("Corrobore que los datos almacenados esten completos")
    if st.button("Analizar"):
        functions.forzar_actualizacion()
        st.write("Esto comprueba que los archivos Hogar cuentan con sus correspondientes archivos Individuos ")
 
st.markdown('---')        