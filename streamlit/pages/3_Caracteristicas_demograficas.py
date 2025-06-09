import streamlit as st
import os
import sys

# Construcción correcta de la ruta
ruta = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src'))
if ruta not in sys.path:
    sys.path.append(ruta)

import constantes
from functions_de_pages import p3_CaracteristicasDemograficas as function

st.title("Características demográficas")
st.write("En esta sección se visualizará información relacionada a la características demográficas de la población argentina según la EPH")
st.markdown('---')

st.write("DISTRIBUCION DE LA POBLACION POR GRUPOS DE EDAD Y SEXO ")

InfoAnios=function.aniosDisponibles()
trimestre = st.selectbox("Ingrese el trimestre", [1, 2, 3, 4])
anio = st.selectbox("Seleccione un año", InfoAnios)


if st.button("Mostrar distribución"):
    function.distribucion_de_la_poblacion_por_grupos_de_edad_y_sexo(anio, trimestre)

st.write("EDAD PROMEDIO POR ANGLOMERADO EN EL ULTIMO TRIMESTRE CARGADO")
if st.button("Mostrar edad promedio por aglomerado (último trimestre)"):
    function.edad_promedio_por_aglomerado_ultimo_trimestre()

st.write("EVOLUCION DE LA DEPENDENCIA DEMOGRAFICA ")
aglomerado = st.selectbox("selecccione un anglomerado", constantes.AGLOMERADO_LIST)
if st.button("Mostrar Evolucion"):
    function.evolucion_de_la_dependencia_demografica(aglomerado)
    
st.write("MEDIA Y MEDIANA DE LA EDAD DE LA POBLACIÓN POR AÑO Y TRIMESTRE")
if st.button("VER"):
    function.mediaYmediana_Edad(InfoAnios)  