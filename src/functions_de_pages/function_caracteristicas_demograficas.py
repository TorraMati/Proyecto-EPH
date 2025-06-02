import constantes
import creacion_csv as cc   
from pathlib import Path  
import columnas
import streamlit as st
import pandas as pd

def aniosDisponibles(ruta=constantes.PATH_INPUTS):
    path_datasets = Path(ruta)
    archivosEPH = path_datasets.rglob("*.txt")
    anios = set()
    for f in archivosEPH:
            df = pd.read_csv(f, sep=';', usecols=['ANO4'])
            anios.update(df['ANO4'].unique())
    return sorted(anios)

#def distribucion_de_la_poblacion_por_grupos_de_edad_y_sexo(anio,trimestre):
 #  df=pd.read_csv(constantes.csvINDIVIDUO())
   
   
    
    
        