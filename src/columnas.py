import csv
import constantes

def condicion_universitario(edad, nivel, termino):
    """Recibe la edad, el nivel educativo y el estado de la carrera universitaria
    y determina si el individuo es universitario"""
    if (edad >= 18) and (nivel >= 7 and nivel < 9) and (termino == 1):
        return 1 
    elif (edad >= 18) and (nivel >= 7 and nivel < 9) and (termino == 2):
        return 0  
    else:
        return 2    

def tipo_de_ocupado (CAT_OCUP):
    """Recibe la celda CAT_OCUP y determina si el individuo es ocupado autonomo o dependiente"""
    CAT_OCUP = int(CAT_OCUP)
    if (CAT_OCUP <=2):
        return "Ocupado autónomo"
    else:
        return "Ocupado dependiente"  

def agregar_columna(archivo, funcion):
    """Recibe un archivo y una funcion y escribe al archivo 
    los datos en base a la funcion recibida"""
    list_diccionarios, encabezado = constantes.abrir_archivo_diccionario(archivo)
    datos = funcion(list_diccionarios, encabezado)
    escribir_archivo (archivo, encabezado, datos)

def escribir_archivo(archivo, encabezado, datos):
    """Escribe al archivo recibido el encabezado y datos recibidos"""
    with open(archivo,"w", newline = '') as archivo_abierto:
        csv_writer = csv.DictWriter(archivo_abierto,fieldnames= encabezado ,delimiter =";")
        csv_writer.writeheader()
        for fila in datos:
            if None in fila:
              del fila[None]
        csv_writer.writerows(datos)

# Funciones para agregar columnas al archivo hogares

def agregar_columna_tipo_hogar(list_diccionarios, encabezado):
    """Recibe un diccionario y un encabezado y agrega la columna TIPO_HOGAR
    a cada fila del diccionario."""
    encabezado += ["TIPO_HOGAR"]
    datos = []
    for line in list_diccionarios:
        cantidad_de_habitantes = int(line["IX_TOT"])
        if (cantidad_de_habitantes == 1):
            line["TIPO_HOGAR"] = "Unipersonal"
        elif (cantidad_de_habitantes <= 4):
            line["TIPO_HOGAR"] = "Nuclear"
        else:
            line["TIPO_HOGAR"] = "Extendido"
        datos.append(line)
    return datos

def agregar_columna_material_techumbre(list_diccionarios, encabezado):
    """Recibe un diccionario y un encabezado y agrega la columna MATERIAL_TECHUMBRE
    a cada fila del diccionario."""
    encabezado += ["MATERIAL_TECHUMBRE"]
    datos = []
    for line in list_diccionarios:
        cantidad_de_habitantes = int(line["V4"])
        if (cantidad_de_habitantes <= 4):
            line["MATERIAL_TECHUMBRE"] = "Material durable"
        elif (cantidad_de_habitantes <= 7):
            line["MATERIAL_TECHUMBRE"] = "Material precario"
        else:
            line["MATERIAL_TECHUMBRE"] = "No aplica"
        datos.append(line)
    return datos

def agregar_columna_densidad_hogar(list_diccionarios, encabezado):
    """Recibe un diccionario y un encabezado y agrega la columna DENSIDAD_HOGAR
    a cada fila del diccionario."""
    encabezado += ["DENSIDAD_HOGAR"]
    datos = []
    for line in list_diccionarios:
        habitantes_por_habitaciones = -1 if not int(line["II1"]) else int(line["IX_TOT"]) / int(line["II1"])
        if (habitantes_por_habitaciones == -1):
            line["DENSIDAD_HOGAR"] = "No aplicable"
        elif (habitantes_por_habitaciones < 1):
            line["DENSIDAD_HOGAR"] = "Bajo"
        elif (habitantes_por_habitaciones <= 2):
            line["DENSIDAD_HOGAR"] = "Medio"
        else:
            line["DENSIDAD_HOGAR"] = "Alto"
        datos.append(line)
    return datos

def agregar_columna_condicion_de_habitabilidad(list_diccionarios, encabezado):
    """Recibe un diccionario y un encabezado y agrega la columna CONDICION_DE_HABITABILIDAD
    a cada fila del diccionario."""
    encabezado += ["CONDICION_DE_HABITABILIDAD"]
    datos = []
    for line in list_diccionarios:
        tiene_agua = int(line["IV6"]) == 1
        tiene_banio = int(line["IV8"]) == 1
        banio_fuera_del_terreno = int(line["IV9"]) == 3
        desague_precario = int(line["IV11"]) in [3, 4]
        techo_precario = line["MATERIAL_TECHUMBRE"] == "Material precario"
        piso_precario = int(line["IV3"]) == 3
        if not tiene_agua or not tiene_banio or banio_fuera_del_terreno or desague_precario:
            line["CONDICION_DE_HABITABILIDAD"] = "Insuficiente"
        elif techo_precario or piso_precario:
            line["CONDICION_DE_HABITABILIDAD"] = "Regular"
        elif tiene_agua and tiene_banio and not techo_precario:
            line["CONDICION_DE_HABITABILIDAD"] = "Saludable"
        else:
            line["CONDICION_DE_HABITABILIDAD"] = "Buena"

        datos.append(line)
    return datos

# Funciones para agregar columnas al archivo individuos

def agregar_columna_CH04_str(list_diccionarios, encabezado):
    """Recibe la lista de diccionarios y un encabezado y agrega la columna CH04_str
    a cada fila del diccionario."""
    encabezado += ["CH04_str"]
    datos = []
    for line in list_diccionarios:
        if (line["CH04"] == "1"):
            line["CH04_str"] = "hombre"
        else:
            line["CH04_str"] = "mujer"
        datos.append(line)
    return datos

def agregar_columna_NIVEL_ED_str(list_diccionarios, encabezado):
    """Recibe un diccionario y un encabezado y agrega la columna NIVEL_ED_str
    a cada fila del diccionario."""
    encabezado += ["NIVEL_ED_str"]
    datos = []
    for line in list_diccionarios:
        match line["NIVEL_ED"]:
            case "1":
                line["NIVEL_ED_str"] = "Primario incompleto"
            case "2":
                line["NIVEL_ED_str"] = "Primario completo"
            case "3":
                line["NIVEL_ED_str"] = "Secundario incompleto"
            case "4":
                line["NIVEL_ED_str"] = "Secundario completo"
            case "5":
                line["NIVEL_ED_str"] = "Superior o universitario"
            case "6":
                line["NIVEL_ED_str"] = "Superior o universitario"
            case "7":
                line["NIVEL_ED_str"] = "Sin informacion"
            case "9":
                line["NIVEL_ED_str"] = "Sin informacion"
        datos.append(line)
    return datos

def agregar_columna_CONDICION_LABORAL(list_diccionarios, encabezado):
    """Recibe un diccionario y un encabezado y agrega la columna CONDICION_LABORAL
    a cada fila del diccionario."""
    encabezado += ["CONDICION_LABORAL"]
    datos = []
    for line in list_diccionarios:
        match line["ESTADO"]:
            case "1":
                line["CONDICION_LABORAL"] = tipo_de_ocupado(line["CAT_OCUP"])
            case "2":
                line["CONDICION_LABORAL"] = "Desocupado"
            case "3":
                line["CONDICION_LABORAL"] = "Inactivo"
            case "4":
                line["CONDICION_LABORAL"] = "Fuera de categoría/sin información"
            case "0":
                line["CONDICION_LABORAL"] = "Sin información"
        datos.append(line)
    return datos
    
def agregar_columna_UNIVERSITARIO(list_diccionarios,encabezado):
    """Recibe un diccionario y un encabezado y agrega la columna UNIVERSITARIO
    a cada fila del diccionario."""
    encabezado += ["UNIVERSITARIO"]
    datos = []
    for line in list_diccionarios:
        line["UNIVERSITARIO"] = condicion_universitario(int(line["CH06"]),int(line["CH12"]), int(line["CH13"]))
        datos.append(line)
    return(datos)

