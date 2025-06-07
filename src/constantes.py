from pathlib import Path
import creacion_csv as cc
import csv
import math
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
PATH_INPUTS = BASE_DIR  / "datasets" / "archivo_inputs"
PATH_OUTPUT= BASE_DIR / "datasets" / "archivo_output"
CSV_INDIVIDUO= PATH_OUTPUT / "usu_individual_total.csv"
CSV_HOGAR= PATH_OUTPUT / "usu_hogar_total.csv"

STR_PROVINCIA = {
    "2": "Gran La Plata",
    "3": "Bahía Blanca - Cerri",
    "4": "Gran Rosario",
    "5": "Gran Santa Fé",
    "6": "Gran Paraná",
    "7": "Posadas",
    "8": "Gran Resistencia",
    "9": "Comodoro Rivadavia - Rada Tilly",
    "10": "Gran Mendoza",
    "12": "Corrientes",
    "13": "Gran Córdoba",
    "14": "Concordia",
    "15": "Formosa",
    "17": "Neuquén – Plottier",
    "18": "Santiago del Estero - La Banda",
    "19": "Jujuy - Palpalá",
    "20": "Río Gallegos",
    "22": "Gran Catamarca",
    "23": "Gran Salta",
    "25": "La Rioja",
    "26": "Gran San Luis",
    "27": "Gran San Juan",
    "29": "Gran Tucumán - Tafí Viejo",
    "30": "Santa Rosa – Toay",
    "31": "Ushuaia - Río Grande",
    "32": "Ciudad Autónoma de Buenos Aires",
    "33": "Partidos del GBA",
    "34": "Mar del Plata",
    "36": "Río Cuarto",
    "38": "San Nicolás – Villa Constitución",
    "91": "Rawson – Trelew",
    "93": "Viedma – Carmen de Patagones"
}
PISOS_INTERIORES = {
    1: "mosaico / baldosa / madera / cerámica / alfombra",
    2 : "cemento / ladrillo fijo",
    3 : "adrillo suelto / tierra",
    4 : "otros"
}
TIPO_DE_TENENCIA = {
    1 : "Propietario de la vivienda y el terreno",
    2 : "Propietario de la vivienda solamente",
    3 : "Inquilino / arrendatario de la vivienda",
    4 : "Ocupante por pago de impuestos / expensas",
    5 : "Ocupante en relación de dependencia",
    6 : "Ocupante gratuito (con permiso)",
    7 : "Ocupante de hecho (sin permiso)",
    8 : "Está en sucesión"
}

def porcentaje_universal(total,cantidad):
    """recibe los valores total y cantidad y retorna el porcentaje 
    que representa cantidad sobre total (truncado a 2 decimales)"""
    try:
        porcentaje = (cantidad / total) * 100
        #trunca el total a 2 decimales
        porcentaje = math.trunc(porcentaje * 100) / 100
    except ZeroDivisionError:
        porcentaje = None
    return porcentaje

def abrir_archivo_diccionario(archivo):
    """Abre el archivo recibido y retorna su contenido en forma de una lista de 
    diccionarios y su encabezado"""
    with open(archivo,"r") as archivo_abierto:
        csv_reader = csv.DictReader(archivo_abierto, delimiter = ';')
        encabezado = csv_reader.fieldnames
        list_diccionarios = []
        for line in csv_reader:
            list_diccionarios.append(line)
    return list_diccionarios, encabezado

def trimestre_y_año_existente(año:str, trimestre:str):
    """Busca que el trimestre y el año este cargado 
    en el sistema y devuele true o false si se encuentra """
    esta_el_archivo = False
    for carpeta in PATH_INPUTS.glob("EPH*"):
        if año in carpeta.name.split("_")[4] and (trimestre in carpeta.name.split("_")[2][0]):
            esta_el_archivo = True 
            break
    return esta_el_archivo

def aniosDisponibles(ruta=PATH_INPUTS):
    path_datasets = Path(ruta)
    archivosEPH = path_datasets.rglob("*.txt")
    anios = set()
    for f in archivosEPH:
            df = pd.read_csv(f, sep=';', usecols=['ANO4'])
            anios.update(df['ANO4'].unique())
    return sorted(anios)

def buscar_codigo_aglomerado(aglomerado:str):
    """esta funcion retorna el codigo de aglomerado
        en base al valor enviado por parametro, 
        retorna none si no lo encuentra"""
    for codigo,str_aglomerado in STR_PROVINCIA.items():
        if (str_aglomerado == aglomerado):
            return codigo
    return None

AGLOMERADO_LIST = list(STR_PROVINCIA.values())