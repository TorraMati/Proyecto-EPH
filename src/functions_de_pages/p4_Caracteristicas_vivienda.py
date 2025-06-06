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

def informar_material_predominante_por_aglomerado(anio:str):
    df = retornar_csv_filtrado_por_año(anio)
    df = df.groupby("AGLOMERADO")["IV3"].max().reset_index()
    df["IV3"] = df["IV3"].map(constantes.PISOS_INTERIORES)
    df["AGLOMERADO"] = df["AGLOMERADO"].astype(str)
    df["AGLOMERADO"] = df["AGLOMERADO"].map(constantes.STR_PROVINCIA)
    st.dataframe(df)

def mostrar_proporcion_de_viviendas_con_baño_en_hogar(anio:str):
    df = retornar_csv_filtrado_por_año(anio)
    total_por_aglomerado = df.groupby("AGLOMERADO")["IV9"].count()
    con_banio = df.groupby("AGLOMERADO")["IV9"].sum()
    proporcion = (con_banio / total_por_aglomerado).reset_index()
    fig, ax = plt.subplots()
    proporcion.plot(kind = "pie",x = "AGLOMERADO", y = "IV9" ,ax = ax)
    plt.xlabel("grafico baño en hogar")
    plt.ylabel("")
    st.pyplot(fig)