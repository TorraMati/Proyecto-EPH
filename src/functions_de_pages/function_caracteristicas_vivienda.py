import constantes
from pathlib import Path  
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

def cantidad_de_viviendas_encuestadas(anio:str):
    df = pd.read_csv(constantes.CSV_HOGAR, delimiter= ";")
    df = df[df["REALIZADA"] == "Sí"]
    if not (anio == "todos"):
        df = df[df["ANO4"] == anio]
    st.write(df["PONDERA"].sum())