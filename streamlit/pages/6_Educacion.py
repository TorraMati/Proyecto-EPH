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

st.subheader("CANTIDAD DE PERSONAS SEGUN NIVEL EDUCATIVO ")
with st.expander("Ver detalles"):
    st.write("Este gráfico presenta la cantidad de personas clasificadas según el nivel educativo máximo alcanzado, correspondiente al año seleccionado.")
    
InfoAnios=constantes.aniosDisponibles()
anio = st.selectbox("Seleccione un año", InfoAnios)    



st.markdown('---')
st.subheader("Nivel educativo modal en grupos de edad (20–30, 30–40, …, >60)")
with st.expander("Ver detalles"):
    st.write("Al desplegar esta sección, se muestra un intervalo de edad o varios (20–30, 30–40, 40–50, 50–60, >60) para conocer el nivel educativo más común en cada grupo. ")  
st.write("Puedes filtrar para ver solo un intervalo, varios simultáneamente o todos ellos.")


st.markdown('---')