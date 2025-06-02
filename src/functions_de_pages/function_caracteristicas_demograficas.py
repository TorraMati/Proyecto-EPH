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
    
def edad_promedio_por_aglomerado_ultimo_trimestre():
    """
    Muestra un gráfico con la edad promedio por aglomerado,
    usando el último año y trimestre disponibles.
    """
    df = pd.read_csv(constantes.CSV_INDIVIDUO, sep=';', encoding='latin1')
    
    # Nos aseguramos de que los valores sean enteros
    df['ANO4'] = df['ANO4'].astype(int)
    df['TRIMESTRE'] = df['TRIMESTRE'].astype(int)
    df['CH06'] = pd.to_numeric(df['CH06'], errors='coerce')

    # Eliminamos filas con edad NaN
    df = df.dropna(subset=['CH06'])

    # Obtenemos ultimo año y trimestre
    max_anio = df['ANO4'].max()
    max_tri = df[df['ANO4'] == max_anio]['TRIMESTRE'].max()

    # Filtro el DataFrame
    df_filtrado = df[(df['ANO4'] == max_anio) & (df['TRIMESTRE'] == max_tri)]

    # Agrupamos por aglomerado
    resultado = df_filtrado.groupby('AGLOMERADO')['CH06'].mean().reset_index()
    resultado.columns = ['Aglomerado', 'Edad Promedio']
    resultado['Edad Promedio'] = resultado['Edad Promedio'].round(2)

    # Grafico
    fig, ax = plt.subplots(figsize=(8, 6))
    resultado.sort_values('Edad Promedio', inplace=True)
    ax.barh(resultado['Aglomerado'], resultado['Edad Promedio'], color='skyblue')
    ax.set_xlabel('Edad Promedio')
    ax.set_ylabel('Aglomerado')
    ax.set_title('Edad promedio por aglomerado')
    st.pyplot(fig)        