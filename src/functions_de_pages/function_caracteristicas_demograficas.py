import constantes
import creacion_csv as cc   
from pathlib import Path  
import columnas
import streamlit as st

def validarAnio(anio):
    if not anio.isdigit():
        st.error("Solo se permiten números.")
    elif len(anio) < 4:
        st.error("El año debe tener exactamente 4 dígitos. Faltan dígitos.")
    elif len(anio) > 4:
        st.error("El año debe tener exactamente 4 dígitos. Hay dígitos de más.")
    else:
        st.success("Año válido.")

def distribucion_de_la_poblacion_por_grupos_de_edad_y_sexo(anio,trimestre):
   print()
   
    
    
        