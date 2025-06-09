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

st.subheader("DISTRIBUCIÓN DE LA POBLACIÓN POR GRUPOS DE EDAD Y SEXO")
with st.expander("Ver detalles"):
    st.write("Seleccione un año y mes para visualizar un gráfico de barras con la información relevante de ese período de la distribución de la población por grupos de edad (cada 10 años)")


InfoAnios=function.aniosDisponibles()
trimestre = st.selectbox("Ingrese el trimestre", [1, 2, 3, 4])
anio = st.selectbox("Seleccione un año", InfoAnios)


if st.button("Mostrar distribución"):
    function.distribucion_de_la_poblacion_por_grupos_de_edad_y_sexo(anio, trimestre)
st.markdown('---')

st.subheader("EDAD PROMEDIO POR AGLOMERADO EN EL ULTIMO TRIMESTRE CARGADO")
with st.expander("Ver detalles"):   
    st.write("Se visualizara la edad promedio de personas por aglomerado para el último trimestre y año del cual se tenga información")

if st.button("Mostrar edad promedio por aglomerado (último trimestre)"):
    function.edad_promedio_por_aglomerado_ultimo_trimestre()
st.markdown('---')

st.subheader("EVOLUCION DE LA DEPENDENCIA DEMOGRAFICA ")
with st.expander("Ver detalles"):       
    st.write("Esta sección permite seleccionar un aglomerado y visualizar cómo ha evolucionado la dependencia demográfica en los distintos años y trimestres registrados en el sistema.")

aglomerado = st.selectbox("selecccione un anglomerado", constantes.AGLOMERADO_LIST)
if st.button("Mostrar Evolucion"):
    function.evolucion_de_la_dependencia_demografica(aglomerado)
st.markdown('---')

st.subheader("MEDIA Y MEDIANA DE LA EDAD DE LA POBLACIÓN POR AÑO Y TRIMESTRE")
with st.expander("Ver detalles"):       
        st.write("Al desplegar esta sección, se muestra un gráfico con la media y mediana de la edad de la población, diferenciadas por año y trimestre.")
    
    
if st.button("VER"):
    function.mediaYmediana_Edad(InfoAnios)  
st.markdown('---')  
