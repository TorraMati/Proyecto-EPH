from pathlib import Path
import csv
import math
import columnas
import constantes

# Funciones generales

def ruta_datasets():
    return Path.cwd()/".."/ "datasets"

def ruta_stremlit_datasets():
    return Path.cwd()/ "datasets"

def crear_total(ruta_dataset,nombre_total, nombre_archivos):
    """Crea un archivo con el nombre que esta en nombre_total 
    en base al nombre de los archivos recibido"""
    usu_total = ruta_dataset / nombre_total
    print_titulo = False
    with usu_total.open("w", newline ='') as total: 
        for tri in ruta_dataset.iterdir():
            for archivo in tri.glob(nombre_archivos):
                with archivo.open("r") as a:
                    encabezado = a.readline()
                    if (not print_titulo):
                        total.write(encabezado)
                        print_titulo = True
                    for line in a:
                        total.write(line)
    return usu_total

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

def escribir_archivo(archivo, encabezado, datos):
    """Escribe al archivo recibido el encabezado y datos recibidos"""
    with open(archivo,"w", newline = '') as archivo_abierto:
        csv_writer = csv.DictWriter(archivo_abierto,fieldnames= encabezado ,delimiter =";")
        csv_writer.writeheader()
        for fila in datos:
            if None in fila:
              del fila[None]
        csv_writer.writerows(datos)

def total_trimestre(archivo, año, trimestre):
    """retorna el total de la poblacion encuestada en el año y trimestre recibidos"""
    dict, encabezado = abrir_archivo_diccionario(archivo)
    total = 0
    for line in dict:
        if (line["ANO4"] == año and line["TRIMESTRE"] == trimestre):
            total += int(line["PONDERA"])
    return total

def porcentaje_del_trimestre(archivo, cantidad, año, trimestre):
    """retorna el porcentaje que representa la cantidad recibida 
    en relacion al total del archivo (truncado a 2 decimales)"""
    total = total_trimestre(archivo, año, trimestre)
    return porcentaje_universal(total, cantidad)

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

# Funciones del notebook 

def ruta_dataset_hogar():
    return Path("../datasets").resolve()

def crear_total_hogar(ruta_dataset):
    """Crea el archivo con los datos de hogares de todos 
    los trimestres en el directorio datasets"""
    return crear_total(ruta_dataset,"usu_hogar_total.csv","usu_hogar_*")

# Funciones del notebook individuos
def crear_total_individual(ruta_dataset):
    """Crea el archivo con los datos de individuos de todos 
    los trimestres en el directorio datasets"""
    
    return crear_total(ruta_dataset,"usu_individual_total.csv","usu_individual_*")


def tipo_de_ocupado (CAT_OCUP):
    """Recibe la celda CAT_OCUP y determina si el individuo es ocupado autonomo o dependiente"""
    CAT_OCUP = int(CAT_OCUP)
    if (CAT_OCUP <=2):
        return "Ocupado autónomo"
    else:
        return "Ocupado dependiente"

def condicion_universitario(edad, nivel, termino):
    if (edad >= 18) and (nivel >= 7 and nivel < 9) and (termino == 1):
        return 1 
    elif (edad >= 18) and (nivel >= 7 and nivel < 9) and (termino == 2):
        return 0  
    else:
        return 2  

# Funciones de consulta al dataset principal

def porcentaje_personas_alfabetas(archivo):
    """Informa el porcentaje de personas alfabetas 
    (que saben leer y escribir) mayores de 2 años en cada año"""
    cantidad_por_año = {}
    dict, encabezado = abrir_archivo_diccionario(archivo)
    for line in dict:
        if not (line["ANO4"] in cantidad_por_año):
            cantidad_por_año[line["ANO4"]] = 0
        if (line["CH09"] == "1") and (line["TRIMESTRE"] == "4"):
            cantidad_por_año[line["ANO4"]] += int(line["PONDERA"])
    for año in cantidad_por_año:
        print(f"El porcentaje de personas alfabetas en el año {año} es de: {porcentaje_del_trimestre(archivo, cantidad_por_año[año], año, "4")}%")


def porcentaje_curso_universidad(archivo):
    año, trimestre = input("Ingrese un año\n"), input("Ingrese un trimestre(1-4)\n")
    cantidad = 0
    dict, encabezado = abrir_archivo_diccionario(archivo)
    for line in dict:
        if (line["ANO4"] == año) and (line["TRIMESTRE"] == trimestre) and (line["NIVEL_ED_str"] == "Superior o universitario"):
            cantidad += int(line["PONDERA"])
    porcentaje = porcentaje_del_trimestre(archivo, cantidad, año, trimestre)
    if (porcentaje != None):
        print (f"El porcentaje de personas que han cursado la universidad en el trimestre {trimestre} del año {año} es de: {porcentaje}%")
    else:
        print (f"No se poseen datos del trimestre {trimestre} del año {año} ")
def recorrer_archivo_desocupacion(dict):
    contador_dict = {}
    for line in dict:
        if line["ESTADO"] == "2":
            anio = line["ANO4"]
            trimestre = line["TRIMESTRE"]
            if anio not in contador_dict:
                contador_dict[anio] = {}
            if trimestre not in contador_dict[anio]:
                contador_dict[anio][trimestre] = 0
            contador_dict[anio][trimestre] += 1
    return contador_dict
def el_menor_desocupacion(contador:dict):
    cant_min = 9999999
    for a in contador:
            for t in contador[a]: 
                cantAux = contador[a][t]
                if cantAux < cant_min:
                    anio_c=a
                    tri_c = t
                    cant_min = cantAux
    return anio_c,tri_c
def menos_desocupacion(archivo):
    dict, encabezado = abrir_archivo_diccionario(archivo)
    contador_dict = recorrer_archivo_desocupacion(dict)
    anio_c,tri_c = el_menor_desocupacion(contador_dict)
    print(f"el año con menor pobreza es {anio_c} en el trimestre {tri_c}")
        
def recorrer_archivo_codigo(archivo_diccionario:dict):
    ranking ={}
    for line in archivo_diccionario:
        if (line["UNIVERSITARIO"] == "1"):
            anglomerado = line["AGLOMERADO"]
            codigo = line["CODUSU"]
            if anglomerado not in ranking:
                ranking[anglomerado] = {}
            if codigo not in ranking[anglomerado]:
                ranking[anglomerado][codigo] = 0
            ranking[anglomerado][codigo] +=1 
    return ranking
def filtrar_diccionario_con_estudio(ranking_dict:dict):
    filtrado = {}
    for provincia in ranking_dict:
        cumple = 0
        total = 0
        for codigo in ranking_dict[provincia]:
            if ranking_dict[provincia][codigo] >= 2:
                cumple+=1
            total += 1
        filtrado[constantes.str_prov[provincia]] = porcentaje_universal(total,cumple)
    return dict(sorted(filtrado.items(),key = lambda x: x[1],reverse= True))

def top5_anglo_con_hogares_con_estudio_uni(archivo):
    dict, encabezado = abrir_archivo_diccionario(archivo)
    ranking_dict = recorrer_archivo_codigo(dict)
    filtrado = filtrar_diccionario_con_estudio(ranking_dict)
    print("Ranking de los 5 aglomerados con mayor porcentaje de hogares con dos o más\n" 
    "ocupantes con estudios universitarios o superiores finalizados")
    top_5 = list(filtrado.items())[:5]
    for i, (aglomerado, porcentaje) in enumerate(top_5, 1):
        print(f"{i}. {aglomerado}: {porcentaje}%")

def  porcentaje_por_aglomerado(aglo,totales,criterio):  
        total = totales[aglo]
        cumplenCriterio = criterio[aglo]
        porcentaje = (cumplenCriterio / total) * 100 if total > 0 else 0
        print(f"Aglomerado {constantes.str_prov[aglo]}: {porcentaje:.2f}% ({cumplenCriterio}/{total})") 

def procesar_columna(fila, campo, criterio, totales, cumplenCriterio,valor1,valor2):
    columna = fila[campo]
    if columna.strip() != "" and criterio.strip() != "":
        if columna not in totales:
            totales[columna] = 0
            cumplenCriterio[columna] = 0
        totales[columna] += 1
# si valor2=0 es para filtrar solo por un valor.
        if valor2 != "0": 
            if criterio in [valor1, valor2]:
                cumplenCriterio[columna] += 1           
        else:
            if criterio in [valor1]:
                cumplenCriterio[columna]+=1
def porcentaje_propietarios_por_aglomerado(archivo):
    dict, encabezado = abrir_archivo_diccionario(archivo)
    totales = {}
    propietarios = {}
    campo="AGLOMERADO"
    for fila in dict:
        tenencia = fila["II7"]
        procesar_columna(fila,campo,tenencia,totales,propietarios,"1","2")
    print("Porcentaje de viviendas ocupadas por sus propietarios por aglomerado:\n")
    for aglo in sorted(totales.keys()):
        porcentaje_por_aglomerado(aglo,totales,propietarios)

def aglomerado_con_mas_viviendas_sin_baño_y_mas_de_dos_ocupantes(archivo):
    dict, encabezado = abrir_archivo_diccionario(archivo)
    contador = {}

    for fila in dict:
        aglo = fila["AGLOMERADO"]
        ocupantes = int(fila["IX_TOT"])
        tiene_baño = int(fila["IV8"]) == 1

        if ocupantes > 2 and not tiene_baño:
            if aglo in contador:
                contador[aglo] += 1
            else:
                contador[aglo] = 1

    if contador:
        aglo_max = max(contador, key=contador.get)
        cantidad = contador[aglo_max]
        print(f"Aglomerado con más viviendas con más de dos ocupantes y sin baño:")
        print(f"Aglomerado {aglo_max} con {cantidad} viviendas")
    else:
        print("No se encontraron viviendas con más de dos ocupantes y sin baño.")              

def  porcentaje_personas_nivel_universitario_superior(archivo):
    with open(archivo, "r") as arch:
        totalPersonas = {}
        estudiantes = {}
        lector = csv.DictReader(arch, delimiter=";")
        campo="AGLOMERADO"
        for fila in lector:
            nivel = fila["CH12"]
            procesar_columna(fila,campo,nivel,totalPersonas,estudiantes,"7","8")      
    print("Porcentaje de personas que cursaron nivel universitario o superior de cada aglomerado:\n")
    for aglo in sorted(totalPersonas.keys()):
        porcentaje_por_aglomerado(aglo,totalPersonas,estudiantes)                
                                            
def  ordenar_regiones_segun_porcentaje_inquilinos(archivo):
    with open(archivo, "r") as arch:
        lector = csv.DictReader(arch, delimiter=";")
        totales = {}
        inquilinos = {}
        campo="REGION"
        for fila in lector:
            tenencia = fila["II7"]
            procesar_columna(fila,campo,tenencia,totales,inquilinos,"3","0")
    porcentajes = []
    for region in totales:
        total = totales[region]
        inq = inquilinos[region]
        porcentaje = (inq / total) * 100 if total > 0 else 0
        porcentajes.append((region, porcentaje, inq, total))
    porcentajes.sort(key=lambda x: x[1], reverse=True)
       
       
def obtener_niveles_estudios():
    return {
        '1': 'Primario incompleto',
        '2': 'Primario completo',
        '3': 'Secundario Incompleto',
        '4': 'Secundario Completo',
        '5': 'Superior universitario incompleto',
        '6': 'Superior universitario Completo'
    }       
        
def tabla_de_personas_mayores_x_nivel(archivo):
    niveles = obtener_niveles_estudios()
    conteo = {}  # mi diccionario con claves tupla: año-trim.
    aglomeradoPedido = input("Ingrese aglomerado: ")
    ok=False
    with open(archivo, "r") as arch:
        lector = csv.DictReader(arch, delimiter=";")
        for fila in lector:
            if fila['AGLOMERADO'] == aglomeradoPedido:
                ok=True
                edad = int(fila['CH06'])
                if edad >= 18:
                    nivel = fila['NIVEL_ED']
                    if int(nivel) <= 6:
                        if nivel in niveles:
                            anio = fila['ANO4']
                            trimestre = fila['TRIMESTRE']
                            clave = (anio, trimestre)
                        if clave not in conteo:
                            conteo[clave] = {nombre: 0 for nombre in niveles.values()}               
                        aux_nivel = niveles[nivel]
                        conteo[clave][aux_nivel] += 1
    if(ok): 
        print("Tabla de personas mayores según nivel de estudios:")
        for clave, niveles_contados in conteo.items():
            anio, trimestre = clave
            print(f"Año: {anio}, Trimestre: {trimestre}")
            for nivel, cantidad in niveles_contados.items():
                print(f"{nivel}: {cantidad}")
            print() 
    else: print("No se encontra registrado el Aglomerado Pedido") 

def tabla_personas_mayores_con_secundario_incompleto_dos_aglomerados(archivo):
    niveles = obtener_niveles_estudios()  
    aglo1 = input("Ingrese primer aglomerado: ")
    aglo2 = input("Ingrese segundo aglomerado: ")

    datos = {aglo1: {'total_mayores': 0, 'sec_inc': 0}, aglo2: {'total_mayores': 0, 'sec_inc': 0}}

    with open(archivo, "r") as arch:
        lector = csv.DictReader(arch, delimiter=";")
        for fila in lector:
            aglo = fila['AGLOMERADO']
            if aglo == aglo1 or aglo == aglo2:
                edad = int(fila['CH06'])
                if edad >= 18:
                    datos[aglo]['total_mayores'] += 1
                    if fila['NIVEL_ED'] == "3":  
                        datos[aglo]['sec_inc'] += 1

    print("\nPorcentaje de personas mayores con secundario incompleto:")
    for aglo in [aglo1, aglo2]:
        total = datos[aglo]['total_mayores']
        sec_inc = datos[aglo]['sec_inc']
        if total > 0:
            porcentaje = (sec_inc / total) * 100
            print(f"Aglomerado {aglo}: {porcentaje:.2f}% ({sec_inc}/{total})")
        else:
            print(f"Aglomerado {aglo}: No se encontraron personas mayores.")    

def material_precario_por_aglomerado_mayor_y_menor_porcentaje(archivo):
    año_buscado = input("Ingresá el año que querés analizar: ")
    trimestres = set()
    with open(archivo, "r") as f:
        lector = csv.DictReader(f, delimiter=";")
        for fila in lector:
            if fila["ANO4"] == año_buscado:
                trimestres.add(fila["TRIMESTRE"])
    if not trimestres:
        print(f"No hay datos para el año {año_buscado}.")
        return
    ultimo_trimestre = max(trimestres)
    totales = {}  
    precarios = {} 
    with open(archivo, "r") as f:
        lector = csv.DictReader(f, delimiter=";")
        for fila in lector:
            if fila["ANO4"] == año_buscado and fila["TRIMESTRE"] == ultimo_trimestre:
                aglo = fila["AGLOMERADO"]
                techo = int(fila["V4"])

                if aglo not in totales:
                    totales[aglo] = 0
                    precarios[aglo] = 0
                totales[aglo] += 1
                
                if 5 <= techo <= 7:
                    precarios[aglo] += 1
    porcentajes = {}
    for aglo in totales:
        porcentaje = (precarios[aglo] / totales[aglo]) * 100
        porcentajes[aglo] = porcentaje

    aglo_max = max(porcentajes, key=porcentajes.get)
    aglo_min = min(porcentajes, key=porcentajes.get)

    print(f"\nÚltimo trimestre del año {año_buscado}: {ultimo_trimestre}")
    print(f"Aglomerado con mayor porcentaje de viviendas precarias: {aglo_max} ({porcentajes[aglo_max]:.2f}%)")
    print(f"Aglomerado con menor porcentaje de viviendas precarias: {aglo_min} ({porcentajes[aglo_min]:.2f}%)") 

#A partir de la información del último trimestre almacenado en el sistema se debe
#retornar para cada aglomerado el porcentaje de jubilados que vivan en una vivienda
#con CONDICION_DE_HABITABILIDAD insuficiente.       
  # !!! el tema es que condicion habitabilidad esta en archivo hogar y cat_INAC(jubilados) esta en archivo individuos, consultar mañana -------
def  porcentaje_jubilados_habitabilidad_insuficiente_x_aglomerado(archivo):
    trimestres = set()       
    totalJubilados={}
    Insuficientes={} 
    habitabilidad={}
    with open(archivo, 'r') as f:
        lector = csv.DictReader(f, delimiter=';')
        for fila in lector:
            codigo = fila['CODUSU']
            if fila['CONDICION_DE_HABITABILIDAD'] == 'Insuficiente':
                habitabilidad[codigo] = fila['CONDICION_DE_HABITABILIDAD']
        
    archivo_individuos = '../datasets/archivo_output/usu_individual_total.csv'  # Ajusta la ruta
    with open(archivo_individuos, 'r') as f:
        lector2 = csv.DictReader(f, delimiter=';')
        for fila in lector2:
            trimestres.add(fila['TRIMESTRE'])
        ultimo_trimestre = max(trimestres)
        
        f.seek(0)  
        next(lector2)  
        for fila in lector2:
                if fila['TRIMESTRE'] == ultimo_trimestre and fila['CAT_INAC'] == '1':
                    aglo = fila['AGLOMERADO']
                    codigo = fila['CODUSU']
                    if aglo not in totalJubilados:
                        totalJubilados[aglo] = 0
                        Insuficientes[aglo] = 0
                    totalJubilados[aglo] += 1
                    if habitabilidad.get(codigo, False): 
                        Insuficientes[aglo] += 1
             
    porcentajes = {}
    print(f"\nÚltimo trimestre almacenado en sistema: {ultimo_trimestre}")
    for aglo in totalJubilados:
        porcentaje = (Insuficientes[aglo] / totalJubilados[aglo]) * 100 if totalJubilados[aglo] > 0 else 0
        porcentajes[aglo] = porcentaje
        print(f"Porcentaje de Aglomerado {aglo} es: {porcentaje:.2f}%")
#funciones streamlit

def get_fecha_archivo_antiguo():
    anio = 9999
    trimestre = 9999
    path_datasets = ruta_stremlit_datasets()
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
    path_datasets = ruta_stremlit_datasets()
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
    constantes.archivo_hogares = crear_total_hogar(constantes.path_archivo_hogares)