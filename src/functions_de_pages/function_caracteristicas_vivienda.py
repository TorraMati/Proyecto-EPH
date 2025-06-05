import constantes
from pathlib import Path  
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

def retornar_csv_filtrado_por_año(anio:str = "todos"):
    """se envia un año de tipo String con los 4 digitos o la clave "todos"
    y de vuelve un dataframe filtrado por el año o todos el dataframe"""
    df = pd.read_csv(constantes.CSV_HOGAR, delimiter= ";")
    df = df[df["REALIZADA"] == 1]
    if not (anio == "todos"):
        df = df[df["ANO4"] == anio]
    return df

def cantidad_de_viviendas_encuestadas(anio:str):
    """
    se envia un año de tipo String con los 4 digitos
    y este imprime en streamlit la cantidad de encuentas 
    realizadas en los archivos cargados
    """
    df = retornar_csv_filtrado_por_año(anio)
    st.write("la cantidad de viviendas encuestadas es de: ")
    st.write(df["PONDERA"].sum())

def mostrar_proporcion_de_viviendas_por_tipo(anio: str):
    df = retornar_csv_filtrado_por_año(anio)
    df = df["TIPO_HOGAR"].value_counts()
    fig, ax = plt.subplots()
    df.plot(kind = "pie",autopct= lambda cant: f"{int(round(cant*df.sum()/100))}",ax = ax)
    plt.xlabel("grafico de tipo de viviendas")
    plt.ylabel("")
    st.pyplot(fig)