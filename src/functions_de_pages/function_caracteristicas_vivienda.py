import constantes
from pathlib import Path  
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

def cantidad_de_viviendas_encuestadas(anio:str):
    """
    se envia un año de tipo String con los 4 digitos
    y este imprime en streamlit la cantidad de encuentas 
    realizadas en los archivos cargados
    """
    df = pd.read_csv(constantes.CSV_HOGAR, delimiter= ";")
    df = df[df["REALIZADA"] == 1]
    if not (anio == "todos"):
        df = df[df["ANO4"] == anio]
    st.write("la cantidad de viviendas encuestadas es de: ")
    st.write(df["PONDERA"].sum())
