import streamlit as st
import os
import sys
import streamlit as st
# Construcción correcta de la ruta
ruta = os.path.abspath("../code/src")
sys.path.append(ruta)


import function_caracteristicas_demograficas as functions

st.title("Características demográficas")

st.write("DISTRIBUCION DE LA POBLACION POR GRUPOS DE EDAD Y SEXO ")

trimestre = st.text_input(" ingrese el trimeste")
anio = st.text_input("ingrese el año")

if not(trimestre == None and anio == None): 
    functions.distribucion_de_la_poblacion_por_grupos_de_edad_y_sexo(anio,trimestre)    
