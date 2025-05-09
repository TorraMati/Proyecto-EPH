import constantes
import creacion_csv as cc   
from pathlib import Path  
import columnas
#funciones streamlit
def get_fecha_archivo_antiguo():
    anio = 9999
    trimestre = 9999
    path_datasets = constantes.path_inputs
    for a in path_datasets.glob("EPH*"):
       aux_anio = int(a.name.split("_")[4])
       if aux_anio < anio:
            anio = aux_anio
            aux_tri =int(a.name.split("_")[2][0])
            if aux_tri < trimestre:
                trimestre = aux_tri
    return (f"{trimestre}/{anio}")
def get_fecha_archivo_nuevo():
    anio = -1
    trimestre = -1
    path_datasets = constantes.path_inputs
    for a in path_datasets.glob("EPH*"):
        aux_anio = int(a.name.split("_")[4])
        if aux_anio >= anio:
            anio = aux_anio
            aux_tri =int(a.name.split("_")[2][0])
            if aux_tri > trimestre:
                trimestre = aux_tri
    return (f"{trimestre}/{anio}")
def cargar_hogar():
    a = cc.crear_total_hogar(constantes.path_output)
    columnas.agregar_columna(a, columnas.agregar_columna_TIPO_HOGAR)
    columnas.agregar_columna(a, columnas.agregar_columna_MATERIAL_TECHUMBRE)
    columnas.agregar_columna(a, columnas.agregar_columna_DENSIDAD_HOGAR) 
    columnas.agregar_columna(a, columnas.agregar_columna_CONDICION_DE_HABITABILIDAD) 
def cargar_individuo():
    a = cc.crear_total_individual(constantes.path_output)
    columnas.agregar_columna(a, columnas.agregar_columna_CH04_str)
    columnas.agregar_columna(a, columnas.agregar_columna_NIVEL_ED_str)
    columnas.agregar_columna(a, columnas.agregar_columna_CONDICION_LABORAL)
    columnas.agregar_columna(a,columnas.agregar_columna_UNIVERSITARIO)
def forzar_actualizacion():
    cargar_hogar()
    cargar_individuo()