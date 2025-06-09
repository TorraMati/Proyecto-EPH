import constantes
import creacion_csv as cc   
from pathlib import Path  
import columnas
import streamlit as st
#funciones streamlit
def get_fecha_archivo_antiguo():
    """
    Retorna la fecha (trimestre/año) del archivo EPH más antiguo en el directorio de salida.
    """
    path_datasets = constantes.PATH_INPUTS
    minimo = min(path_datasets.glob("EPH*"),key = lambda x: (int(x.name.split("_")[4]),int(x.name.split("_")[2][0])))
    return (f"{minimo.name.split("_")[2][0]} / {minimo.name.split("_")[4]}")

def get_fecha_archivo_nuevo():
    """
    Retorna la fecha (trimestre/año) del archivo EPH más reciente en el directorio de salida.
    """
    path_datasets = constantes.PATH_INPUTS
    maximo = max(path_datasets.glob("EPH*"),key = lambda x: (int(x.name.split("_")[4]),int(x.name.split("_")[2][0])))
    return (f"{maximo.name.split("_")[2][0]} / {maximo.name.split("_")[4]}")

def cargar_hogar():
    a = cc.crear_total_hogar(constantes.PATH_OUTPUT)
    columnas.agregar_columna(a, columnas.agregar_columna_tipo_hogar)
    columnas.agregar_columna(a, columnas.agregar_columna_material_techumbre)
    columnas.agregar_columna(a, columnas.agregar_columna_densidad_hogar) 
    columnas.agregar_columna(a, columnas.agregar_columna_condicion_de_habitabilidad) 
def cargar_individuo():
    a = cc.crear_total_individual(constantes.PATH_OUTPUT)
    columnas.agregar_columna(a, columnas.agregar_columna_CH04_str)
    columnas.agregar_columna(a, columnas.agregar_columna_NIVEL_ED_str)
    columnas.agregar_columna(a, columnas.agregar_columna_CONDICION_LABORAL)
    columnas.agregar_columna(a,columnas.agregar_columna_UNIVERSITARIO)
def control_de_archivos():
    hay_faltante = False
    for carpeta in constantes.PATH_INPUTS.glob('EPH*'):
        hay_hogar = False
        hay_individual = False
        for archivo in carpeta.glob("*"):
            if "hogar" in archivo.name.split('_'):
                hay_hogar = True
            elif ("individual" in archivo.name.split('_')):
                hay_individual = True
        if not(hay_hogar):
            st.write(f"falta el archivo HOGAR del trimestre {archivo.name.split('_')[2][1]} del "
                     f"año {archivo.name.split('_')[2][2:3]}")
        if not(hay_individual):
            st.write(f"falta el archivo INDIVUDUAL del trimestre {archivo.name.split('_')[2][1]} del "
                     f"año {archivo.name.split('_')[2][2:4]}")
        if not (hay_hogar and hay_individual) and not hay_faltante:
            hay_faltante = True
    return hay_faltante
def forzar_actualizacion():
    if (not control_de_archivos()):
        st.success("✔️ ¡El chequeo resulto exitoso")
        cargar_hogar()
        cargar_individuo()