from pathlib import Path
import creacion_csv as cc
import csv
import math

path_archivos_individuos = Path.cwd() / ".." / "datasets" / "archivo_inputs"

path_archivos_hogares = Path.cwd() / ".." / "datasets" /  "archivo_inputs"

path_inputs = Path.cwd() / ".." / "datasets" / "archivo_inputs"

path_output= Path.cwd() / ".." / "datasets" / "archivo_output" 

archivo_hogares = cc.crear_total_hogar(path_output)

archivo_individuos= cc.crear_total_individual(path_output)

str_prov = {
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
        dict = []
        for line in csv_reader:
            dict.append(line)
    return dict, encabezado