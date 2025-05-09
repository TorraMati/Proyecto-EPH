import constantes
import creacion_csv
from pathlib import Path
#funciones streamlit
path_output = (Path.cwd() / "datasets" / "archivo_output").resolve()
def get_fecha_archivo_antiguo():
    anio = 9999
    trimestre = 9999
    path_datasets = path_output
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
    path_datasets = path_output
    for a in path_datasets.glob("EPH*"):
        print(a)
        aux_anio = int(a.name.split("_")[4])
        if aux_anio >= anio:
            anio = aux_anio
            aux_tri =int(a.name.split("_")[2][0])
            if aux_tri > trimestre:
                trimestre = aux_tri
    return (f"{trimestre}/{anio}")

def forzar_actualizacion():
    creacion_csv.crear_total_hogar(constantes.path_output)
    creacion_csv.crear_total_individual(constantes.path_output)