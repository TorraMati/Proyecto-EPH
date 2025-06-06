import streamlit as st
import os
import sys

# Construcción correcta de la ruta
ruta = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src'))
if ruta not in sys.path:
    sys.path.append(ruta)
from functions_de_pages import function_caracteristicas_vivienda as function
import constantes

titulo = st.title("Características de la vivienda")

st.write("ingrese el año a seleccionar ")
anios_disponibles = constantes.aniosDisponibles()
for x in anios_disponibles : str(x)
anios_disponibles.append("todos")
anio = st.selectbox("seleccione aqui su año a consultar",anios_disponibles) 

if st.button("mostrar cantidad de viviendas encuestada"):
    function.cantidad_de_viviendas_encuestadas(anio)
if st.button("mostrar grafico de tipo de viviendas y su cantidad"):
    function.mostrar_proporcion_de_viviendas_por_tipo(anio)
if st.button("material predominante por anglomerado"):
    function.informar_material_predominante_por_aglomerado(anio)
if st.button("mostrar proporcion de viviendas con baño dentro del hogar"):
    function.mostrar_proporcion_de_viviendas_con_baño_en_hogar(anio)
