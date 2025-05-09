import constantes

def crear_total_hogar(ruta_dataset):
    """Crea el archivo con los datos de hogares de todos 
    los trimestres en el directorio datasets"""
    return crear_total(ruta_dataset,"usu_hogar_total.csv","usu_hogar_*")

def crear_total_individual(ruta_dataset):
    """Crea el archivo con los datos de individuos de todos 
    los trimestres en el directorio datasets"""
    return crear_total(ruta_dataset,"usu_individual_total.csv","usu_individual_*")

def crear_total(ruta_dataset,nombre_total, nombre_archivos):
    """Crea un archivo con el nombre que esta en nombre_total 
    en base al nombre de los archivos recibido"""
    usu_total = ruta_dataset / nombre_total
    print_titulo = False
    with usu_total.open("w", newline ='') as total: 
        for tri in constantes.path_inputs.iterdir():
            for archivo in tri.glob(nombre_archivos):
                with archivo.open("r") as a:
                    encabezado = a.readline()
                    if (not print_titulo):
                        total.write(encabezado)
                        print_titulo = True
                    for line in a:
                        total.write(line)
    return usu_total