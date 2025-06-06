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


def distribucion_de_la_poblacion_por_grupos_de_edad_y_sexo(anio, trimestre):
    df = cargar_datos_filtrados(anio, trimestre, constantes.CSV_INDIVIDUO)
    if df.empty:
        print("No hay datos para ese año y trimestre.")
        return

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
    
#Creo funcion para pasar valores String a Int para comparar    
def pasarAint(df):
    columnas_a_convertir = ['CH06', 'PONDERA', 'AGLOMERADO', 'ANO4', 'TRIMESTRE']
    for col in columnas_a_convertir:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').astype('Int64')
        
# Busco aglomerado ingresado.        
def encuentroAglomerado(aglo):
    nombre_a_codigo = {v: int(k) for k, v in constantes.STR_PROVINCIA.items()}
    aglo_codigo = nombre_a_codigo.get(aglo)
    if aglo_codigo is None:
        st.error("Sin información para el aglomerado seleccionado.")
        return None
    return aglo_codigo
    
 # Funcionalidad y grafico de tabla   
def evolucion_de_la_dependencia_demografica(aglo_nombre):
    aglo_codigo = encuentroAglomerado(aglo_nombre)
    if aglo_codigo is None:
        return  

    df = pd.read_csv(constantes.CSV_INDIVIDUO, sep=';', encoding='latin1')
    pasarAint(df)
    df = df.dropna(subset=['CH06', 'PONDERA', 'ANO4', 'TRIMESTRE', 'AGLOMERADO'])

    mi_df = df[df['AGLOMERADO'] == aglo_codigo].copy()
    mi_df['dependientes'] = mi_df['CH06'].apply(lambda x: 1 if (x < 15 or x > 64) else 0) * mi_df['PONDERA']
    mi_df['activos'] = mi_df['CH06'].apply(lambda x: 1 if (15 <= x <= 64) else 0) * mi_df['PONDERA']

    agrupado = mi_df.groupby(['ANO4', 'TRIMESTRE']).agg({
        'dependientes': 'sum',
        'activos': 'sum'
    }).reset_index()

    agrupado['tasa_dependencia'] = agrupado.apply(
        lambda row: (row['dependientes'] / row['activos']) * 100 if row['activos'] > 0 else None,
        axis=1
    )

    st.subheader(f"Tasa de dependencia para el aglomerado {aglo_nombre}")
    st.dataframe(agrupado.rename(columns={
        'ANO4': 'Año',
        'TRIMESTRE': 'Trimestre',
        'tasa_dependencia': 'Tasa de dependencia (%)'
    }))

# Funcion que informa la media y mediana de la edad de la población. 
def mediaYmediana_Edad(aniosDisponibles):
    df = pd.read_csv(constantes.CSV_INDIVIDUO, sep=';', encoding='latin1')
    df['CH06'] = pd.to_numeric(df['CH06'], errors='coerce')
    df['ANO4'] = pd.to_numeric(df['ANO4'], errors='coerce')
    df['TRIMESTRE'] = pd.to_numeric(df['TRIMESTRE'], errors='coerce')
    
    df = df[df['ANO4'].isin(aniosDisponibles)]
    df = df.dropna(subset=['CH06', 'ANO4', 'TRIMESTRE'])
    
    resumen = df.groupby(['ANO4', 'TRIMESTRE'])['CH06'].agg(['mean', 'median']).reset_index()

    resumen = resumen.rename(columns={
        'ANO4': 'Año',
        'TRIMESTRE': 'Trimestre',
        'mean': 'Edad Media',
        'median': 'Edad Mediana'
    })

    plt.figure(figsize=(10, 6))

    for año in aniosDisponibles:
        datos_año = resumen[resumen['Año'] == año]
        plt.plot(datos_año['Trimestre'], datos_año['Edad Media'], marker='o', label=f'Edad Media {año}')
        plt.plot(datos_año['Trimestre'], datos_año['Edad Mediana'], marker='x', linestyle='--', label=f'Edad Mediana {año}')

    plt.title('Evolución de Edad Media y Mediana por Año y Trimestre')
    plt.xlabel('Trimestre')
    plt.ylabel('Edad (años)')
    
    plt.xticks([1, 2, 3, 4])
    plt.legend()
    plt.grid(True)
    st.pyplot(plt)