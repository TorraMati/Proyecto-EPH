import constantes
import creacion_csv as cc   
from pathlib import Path  
import columnas
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

def aniosDisponibles(ruta=constantes.PATH_INPUTS):
    path_datasets = Path(ruta)
    archivosEPH = path_datasets.rglob("*.txt")
    anios = set()
    for f in archivosEPH:
            df = pd.read_csv(f, sep=';', usecols=['ANO4'])
            anios.update(df['ANO4'].unique())
    return sorted(anios)

#Esta funcion me retorna un DataFrame solo con las filas que son del año y trimestre recibido
def cargar_datos_filtrados(anio, trimestre, archivo_csv):
    df = pd.read_csv(archivo_csv, sep=';')
    df_filtrado = df[(df['ANO4'] == anio) & (df['TRIMESTRE'] == trimestre)]
    return df_filtrado

# Creo gráfico de distribución por edad (cada 10 años) y sexo 
def distribucion_de_la_poblacion_por_grupos_de_edad_y_sexo(anio, trimestre):
    df = cargar_datos_filtrados(anio, trimestre, constantes.CSV_INDIVIDUO)
    if df.empty:
        print("No hay datos para ese año y trimestre.")
        return
  #borro lineas vacias con dropna
    df = df.dropna(subset=['CH04', 'CH06'])
    df['CH06'] = df['CH06'].astype(int)
    
    bins = list(range(0, 101, 10))
    labels = [f"{i}-{i+9}" for i in bins[:-1]]
    df['grupo_edad'] = pd.cut(df['CH06'], bins=bins, labels=labels, right=False)

    df['sexo'] = df['CH04'].replace({1: 'Varón', 2: 'Mujer'})
    tabla = df.groupby(['grupo_edad', 'sexo']).size().unstack(fill_value=0)

    fig, ax = plt.subplots()
    colors = ['green', 'blue']  
    tabla.plot(kind='bar', ax=ax, color=colors)
    ax.set_title(f'Año {anio} - Trimestre {trimestre}')
    plt.xticks(rotation=45)
    st.pyplot(fig)
    
        