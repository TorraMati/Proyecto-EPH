import constantes
import creacion_csv as cc   
from pathlib import Path  
import columnas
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
def forzar_actualizacion():
    cargar_hogar()
    cargar_individuo()