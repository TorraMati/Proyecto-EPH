import constantes
from pathlib import Path  
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


def retornar_csv_filtrado_por_año(anio:str = "todos"):
    """se envia un año de tipo String con los 4 digitos o la clave "todos"
    y de vuelve un dataframe filtrado por el año o todos el dataframe"""
    df = pd.read_csv(constantes.CSV_HOGAR, delimiter= ";", low_memory = False)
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
    """se envia el año a evaluar en formato str con 
    los 4 digitos y muestra en streamlit un grafico de pie hecho 
    con matplotlib """

    #se filtra el csv por el año a buscar y se guarda el dataframe
    df = retornar_csv_filtrado_por_año(anio)
    
    #se consigue la cantidad de de los valores en TIPO_HOGAR decada categoria
    df = df["TIPO_HOGAR"].value_counts()

    #se imprime el grafico
    fig, ax = plt.subplots()
    df.plot(kind = "pie",autopct= lambda cant: f"{int(round(cant*df.sum()/100))}",ax = ax)
    plt.xlabel("grafico de tipo de viviendas")
    plt.ylabel("")
    st.pyplot(fig)

def informar_material_predominante_por_aglomerado(anio:str):
    """se envia el año a evaluar en formato str con 
    los 4 digitos y muestra en streamlit un grafico de pie hecho 
    con matplotlib """

    #se filtra el csv por el año a buscar y se guarda el dataframe
    df = retornar_csv_filtrado_por_año(anio)

    #se agrupa por anglomerado el tipo de piso de interior
    df = df.groupby("AGLOMERADO")["IV3"].max().reset_index()

    #se cambia los valores numericos por sus valor string
    df["IV3"] = df["IV3"].map(constantes.PISOS_INTERIORES)
    df["AGLOMERADO"] = df["AGLOMERADO"].astype(str)
    df["AGLOMERADO"] = df["AGLOMERADO"].map(constantes.STR_PROVINCIA)
    st.dataframe(df)

def mostrar_proporcion_de_viviendas_con_baño_en_hogar(anio:str):
    """se envia el año que se quiere evaluar y se imprime un dataframe en streamlit 
    que muestra la proporcion de viviendas que cuentan con un baño dentro de su hogar
    por anglomerado """

    #se filtra el csv por el año a buscar y se guarda el dataframe
    df = retornar_csv_filtrado_por_año(anio)

    #se consigue el total de ponderacion por anglomerado y se guarda en una nueva variable
    #para proximamente fusionar
    total_de_baños_encuestados = df.groupby("AGLOMERADO")["PONDERA"].sum().reset_index()

    #se filtra el dataframe por los hogares que tengan baño adentro de sus casas
    df = df[df["IV9"] == 1]

    #se agrupa el dataframe por anglomerado i por IV9, y se suma la ponderacion
    df_agrupado_con_baño_dentro = df.groupby(["AGLOMERADO","IV9"])["PONDERA"].sum().reset_index()

    #se fusiona los dos datasets, el que tiene filtrado por baño dentro de las casas 
    #y por el que tiene el total de baños para obtener la proporcion
    df_agrupado_con_baño_dentro = pd.merge(df_agrupado_con_baño_dentro,total_de_baños_encuestados,
                                           on= "AGLOMERADO", how= "left")
    
    #se calcula a proporcion
    df_agrupado_con_baño_dentro["IV9"] = (df_agrupado_con_baño_dentro["PONDERA_x"]/df_agrupado_con_baño_dentro["PONDERA_y"])*100 

    #se elimina las columnas que tienen las ponderaciones
    df_agrupado_con_baño_dentro.drop(columns = ["PONDERA_x","PONDERA_y"], inplace = True)

    #se cambia el nombre de la columna IV9 para que diga porcentaje
    df_agrupado_con_baño_dentro.rename(columns = {"IV9": "PORCENTAJE"}, inplace= True)

    #se cambia el codigo de anglomerado por su string
    df_agrupado_con_baño_dentro["AGLOMERADO"] = df_agrupado_con_baño_dentro["AGLOMERADO"].astype(str)
    df_agrupado_con_baño_dentro["AGLOMERADO"] = df_agrupado_con_baño_dentro["AGLOMERADO"].map(constantes.STR_PROVINCIA)
    
    #se imprime el dataframe
    st.dataframe(df_agrupado_con_baño_dentro)
def buscar_codigos_de_tenencia(tenencias:list):
    lista_de_codigos = []
    for codigo,str_tenencia in constantes.TIPO_DE_TENENCIA.items():
        if (str_tenencia in tenencias):
            lista_de_codigos.append(codigo)
    return lista_de_codigos
def mostrar_evolucion_del_regimen_de_tenencia_del_anglomerado(anio:str,aglomerado:str,tipo_de_tenencia:list):
    df = retornar_csv_filtrado_por_año(anio)
    df_filtrado = df[df["AGLOMERADO"] == constantes.buscar_codigo_aglomerado(aglomerado)]
    df_filtrado = df[df["II7"].isin(buscar_codigos_de_tenencia(tipo_de_tenencia))]
    st.dataframe(df_filtrado)
