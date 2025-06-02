import streamlit as st
import os
import sys
import streamlit as st
# Construcción correcta de la ruta
ruta = os.path.abspath("../../src")
sys.path.append(ruta)


from functions_de_pages import function_caracteristicas_demograficas as function

st.title("Características demográficas")

st.write("DISTRIBUCION DE LA POBLACION POR GRUPOS DE EDAD Y SEXO ")

InfoAnios=function.aniosDisponibles()
trimestre = st.selectbox("Ingrese el trimestre", [1, 2, 3, 4])
anio = st.selectbox("Seleccione un año", InfoAnios)


if st.button("Mostrar distribución"):
    function.distribucion_de_la_poblacion_por_grupos_de_edad_y_sexo(anio, trimestre)
