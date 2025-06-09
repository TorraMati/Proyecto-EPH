import streamlit as st
import os
import sys

# Construcción correcta de la ruta
ruta = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src'))
if ruta not in sys.path:
    sys.path.append(ruta)
from functions_de_pages import p4_Caracteristicas_vivienda as function
import constantes

titulo = st.title("Características de la vivienda")
st.write("En esta sección se visualizará información relacionada a las características de las viviendas de la población argentina según la EPH")
st.markdown('---')

st.write("ingrese el año a seleccionar ")
anios_disponibles = constantes.aniosDisponibles()
for x in anios_disponibles : str(x)
anios_disponibles.append("todos")
anio = st.selectbox("seleccione aqui su año a consultar",anios_disponibles) 

with st.container(border = True):
    st.write("Se mostrará la cantidad total de viviendas incluidas en la encuesta para el año " \
    "seleccionado.")
    if st.button("mostrar"):
        function.cantidad_de_viviendas_encuestadas(anio)

with st.container(border = True):
    st.write("mostrar la cantidad total de viviendas incluidas en la encuesta para el año" \
    "seleccionado.")
    if st.button("mostrar grafico de tipo de viviendas y su cantidad"):
        function.mostrar_proporcion_de_viviendas_por_tipo(anio)

with st.container(border = True):
    st.write("mostrar cuál es el material predominante en los pisos" \
    "interiores de las viviendas.")
    if st.button("material predominante por anglomerado"):
        function.informar_material_predominante_por_aglomerado(anio)

with st.container(border = True):
    st.write("mostrar  cuál es el material predominante en los pisos " \
    "interiores de las viviendas por anglomerado")
    if st.button("mostrar proporcion de viviendas con baño dentro del hogar"):
        function.mostrar_proporcion_de_viviendas_con_baño_en_hogar(anio)

with st.container(border = True):
    st.write("mostrar evolucion del regimen de tenencia")
    aglomerado = st.selectbox("selecccione un anglomerado", constantes.AGLOMERADO_LIST)
    lista_de_tenencias = list(constantes.TIPO_DE_TENENCIA.values())
    tipo_de_tenencia = st.multiselect("seleccione  el tipo de tenencia", lista_de_tenencias)
    if st.button("mostrar evolucion"):
        if len(tipo_de_tenencia) == 0:
            st.write("ingrese un tipo de tenencia")
        else:
            function.mostrar_evolucion_del_regimen_de_tenencia_del_anglomerado(anio,aglomerado,tipo_de_tenencia)


