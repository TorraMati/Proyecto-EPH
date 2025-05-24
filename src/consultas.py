import csv
import constantes

#consultas generales

def total_trimestre(archivo, año, trimestre):
    """retorna el total de la poblacion encuestada en el año y trimestre recibidos"""
    list_diccionarios, encabezado = constantes.abrir_archivo_diccionario(archivo)
    total = 0
    for line in list_diccionarios:
        if (line["ANO4"] == año and line["TRIMESTRE"] == trimestre):
            total += int(line["PONDERA"])
    return total

def porcentaje_del_trimestre(archivo, cantidad, año, trimestre):
    """retorna el porcentaje que representa la cantidad recibida 
    en relacion al total del archivo (truncado a 2 decimales)"""
    total = total_trimestre(archivo, año, trimestre)
    return constantes.porcentaje_universal(total, cantidad)

# Funciones de consulta al dataset principal

def porcentaje_personas_alfabetas(archivo):
    """Informa el porcentaje de personas alfabetas 
    (que saben leer y escribir) mayores de 2 años en cada año"""
    cantidad_por_año = {}
    list_diccionarios, encabezado = constantes.abrir_archivo_diccionario(archivo)
    for line in list_diccionarios:
        if not (line["ANO4"] in cantidad_por_año):
            cantidad_por_año[line["ANO4"]] = 0
        if (line["CH09"] == "1") and (line["TRIMESTRE"] == "4"):
            cantidad_por_año[line["ANO4"]] += int(line["PONDERA"])
    for año in cantidad_por_año:
        print(f"El porcentaje de personas alfabetas en el año {año} es de: {porcentaje_del_trimestre(archivo, cantidad_por_año[año], año, "4")}%")

def porcentaje_curso_universidad(archivo):
    """Informa el porcentaje de personas que han cursado la universidad
    en el trimestre y año ingresados por el usuario"""
    año, trimestre = input("Ingrese un año\n"), input("Ingrese un trimestre(1-4)\n")
    cantidad = 0
    list_diccionarios, encabezado = constantes.abrir_archivo_diccionario(archivo)
    for line in list_diccionarios:
        if (line["ANO4"] == año) and (line["TRIMESTRE"] == trimestre) and (line["NIVEL_ED_str"] == "Superior o universitario"):
            cantidad += int(line["PONDERA"])
    porcentaje = porcentaje_del_trimestre(archivo, cantidad, año, trimestre)
    if (porcentaje != None):
        print (f"El porcentaje de personas que han cursado la universidad en el trimestre {trimestre} del año {año} es de: {porcentaje}%")
    else:
        print (f"No se poseen datos del trimestre {trimestre} del año {año} ")

def recorrer_archivo_desocupacion(list_diccionarios):
    """Recorre el archivo de desocupación y cuenta la cantidad de personas
    desocupadas por año y trimestre"""
    contador_dict = {}
    for line in list_diccionarios:
        if line["ESTADO"] == "2":
            anio = line["ANO4"]
            trimestre = line["TRIMESTRE"]
            if anio not in contador_dict:
                contador_dict[anio] = {}
            if trimestre not in contador_dict[anio]:
                contador_dict[anio][trimestre] = 0
            contador_dict[anio][trimestre] += 1
    return contador_dict

def el_menor_desocupacion(contador):
    """Recibe un diccionario con la cantidad de desocupados por año y trimestre
    y retorna el año y trimestre con menor cantidad de desocupados"""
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
    """Informa el año y trimestre con menor cantidad de desocupados"""
    list_diccionarios, encabezado = constantes.abrir_archivo_diccionario(archivo)
    contador_dict = recorrer_archivo_desocupacion(list_diccionarios)
    anio_c,tri_c = el_menor_desocupacion(contador_dict)
    print(f"el año con menor pobreza es {anio_c} en el trimestre {tri_c}")
        
def recorrer_archivo_codigo(archivo_diccionario):
    """Recorre el archivo de desocupación y cuenta la cantidad de personas
    desocupadas por año y trimestre"""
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

def filtrar_diccionario_con_estudio(ranking_dict):
    """Recibe un diccionario con los códigos de los hogares y la cantidad de
    personas con estudios universitarios y retorna un diccionario con el
    porcentaje de hogares con dos o más ocupantes con estudios universitarios
    o superiores finalizados por provincia"""
    filtrado = {}
    for provincia in ranking_dict:
        cumple = 0
        total = 0
        for codigo in ranking_dict[provincia]:
            if ranking_dict[provincia][codigo] >= 2:
                cumple+=1
            total += 1
        filtrado[constantes.STR_PROVINCIA[provincia]] = constantes.porcentaje_universal(total,cumple)
    return dict(sorted(filtrado.items(),key = lambda x: x[1],reverse= True))

def top5_anglo_con_hogares_con_estudio_uni(archivo):
    """Informa el ranking de los 5 aglomerados con mayor porcentaje de hogares
    con dos o más ocupantes con estudios universitarios o superiores finalizados"""
    list_diccionarios, encabezado = constantes.abrir_archivo_diccionario(archivo)
    ranking_dict = recorrer_archivo_codigo(list_diccionarios)
    filtrado = filtrar_diccionario_con_estudio(ranking_dict)
    print("Ranking de los 5 aglomerados con mayor porcentaje de hogares con dos o más\n" 
    "ocupantes con estudios universitarios o superiores finalizados")
    top_5 = list(filtrado.items())[:5]
    for i, (aglomerado, porcentaje) in enumerate(top_5, 1):
        print(f"{i}. {aglomerado}: {porcentaje}%")

def  porcentaje_por_aglomerado(aglo,totales,criterio):  
    """Recibe un aglomerado y dos diccionarios, totales y criterio, y calcula
    el porcentaje de personas que cumplen con el criterio en ese aglomerado"""
    total = totales[aglo]
    cumplenCriterio = criterio[aglo]
    porcentaje = (cumplenCriterio / total) * 100 if total > 0 else 0
    print(f"Aglomerado {constantes.STR_PROVINCIA[aglo]}: {porcentaje:.2f}% ({cumplenCriterio}/{total})") 

def procesar_columna(fila, campo, criterio, totales, cumplenCriterio,valor1,valor2):
    """Recibe una fila, un campo, un criterio y dos diccionarios, totales y cumplenCriterio,
    y procesa la columna correspondiente al campo en la fila, actualizando los diccionarios"""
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
    """Informa el porcentaje de viviendas ocupadas por sus propietarios
    por aglomerado"""
    list_diccionarios, encabezado = constantes.abrir_archivo_diccionario(archivo)
    totales = {}
    propietarios = {}
    campo="AGLOMERADO"
    for fila in list_diccionarios:
        tenencia = fila["II7"]
        procesar_columna(fila,campo,tenencia,totales,propietarios,"1","2")
    print("Porcentaje de viviendas ocupadas por sus propietarios por aglomerado:\n")
    for aglo in sorted(totales.keys()):
        porcentaje_por_aglomerado(aglo,totales,propietarios)

def aglomerado_con_mas_viviendas_sin_baño_y_mas_de_dos_ocupantes(archivo):
    """Informa el aglomerado con más viviendas con más de dos ocupantes y sin baño"""
    list_diccionarios, encabezado = constantes.abrir_archivo_diccionario(archivo)
    contador = {}

    for fila in list_diccionarios:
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
    """Informa el porcentaje de personas que han cursado nivel universitario o superior
    de cada aglomerado"""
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
    """Informa el porcentaje de inquilinos por región"""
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
    """Devuelve un diccionario con los niveles de estudios y sus nombres"""
    return {
        '1': 'Primario incompleto',
        '2': 'Primario completo',
        '3': 'Secundario Incompleto',
        '4': 'Secundario Completo',
        '5': 'Superior Universitario incompleto',
        '6': 'Superior universitario Completo'
    }       
        
def  imprimir_tabla_personas_mayores(conteo, niveles):
    print("Tabla de personas mayores según nivel de estudios:\n")
    headers = ["Año", "Trimestre"] + list(niveles.values())
    widths = [6, 10] + [33] * len(niveles)
    print("┌" + "┬".join("─" * (w + 2) for w in widths) + "┐")
    print("│ " + " │ ".join(f"{h:<{w}}" for h, w in zip(headers, widths)) + " │")
    print("├" + "┼".join("─" * (w + 2) for w in widths) + "┤")
    for clave, niveles_contados in conteo.items():
        anio, trimestre = clave
        fila = [anio, trimestre] + [niveles_contados.get(n, "") for n in niveles.values()]
        print("│ " + " │ ".join(f"{str(d):<{w}}" for d, w in zip(fila, widths)) + " │")
    print("└" + "┴".join("─" * (w + 2) for w in widths) + "┘")            
        
def tabla_de_personas_mayores_x_nivel(archivo):
    """Informa la cantidad de personas mayores de 18 años por nivel de estudios
    en un aglomerado determinado"""
    niveles = obtener_niveles_estudios()
    conteo = {}  # mi diccionario con claves tupla: año-trim.
    aglomeradoPedido = input("Ingrese aglomerado: ")
    with open(archivo, "r") as arch:
        lector = csv.DictReader(arch, delimiter=";")
        for fila in lector:
            if fila['AGLOMERADO'] == aglomeradoPedido:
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
    if(conteo):
        imprimir_tabla_personas_mayores(conteo, niveles)
    else:
        print("No se encuentra registrado el Aglomerado solicitado")

def tabla_personas_mayores_con_secundario_incompleto_dos_aglomerados(archivo):
    """Informa el porcentaje de personas mayores con secundario incompleto
    en dos aglomerados determinados"""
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
    """Informa el aglomerado con mayor y menor porcentaje de viviendas
    con material precario en el último trimestre de un año determinado"""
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
        
    archivo_individuos = '../datasets/archivo_output/usu_individual_total.csv' 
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

def cantidad_universitarios_en_viviendas_insuficientes(archivo):
    año_buscado = input("Ingrese el año a consultar: ").strip()
    habitabilidad = {}
    with open(archivo, 'r') as f:
        lector = csv.DictReader(f, delimiter=';')
        for fila in lector:
            if fila['CONDICION_DE_HABITABILIDAD'] == 'Insuficiente':
                habitabilidad[fila['CODUSU']] = True

    trimestres = set()
    ok=False
    archivo_individuos = '../datasets/archivo_output/usu_individual_total.csv'
    with open(archivo_individuos, 'r') as f:
        lector2 = csv.DictReader(f, delimiter=';')
        for fila in lector2:
            if fila['ANO4'] == año_buscado:
                ok=True
                trimestres.add(fila['TRIMESTRE'])
        if(ok):
            ultimo_trimestre = max(trimestres)
            cantidad = 0
            f.seek(0)  
            next(lector2)  
            for fila in lector2:
                if (
                    fila['ANO4'] == año_buscado and
                    fila['TRIMESTRE'] == ultimo_trimestre and
                    fila['NIVEL_ED'] in ("5", "6") and
                    fila['CODUSU'] in habitabilidad
                ):
                    cantidad += 1
            print(f"\nCantidad de personas con estudios universitarios o superiores que viven en viviendas con habitabilidad insuficiente en año: {año_buscado} (trimestre {ultimo_trimestre}) fueron: {cantidad}")
        else:
            print("No se encontraron datos para el año solicitado")