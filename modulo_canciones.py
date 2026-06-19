canciones_list = []  # BD


# -------- validaciones ---------------------
# para el titulo y artista
def validar_texto_vacio(texto):
    if len(texto.strip()) > 0:
        return True
    else:
        print("Error NO puede ser vacio")
        return False  # --> NO valido!!


def validar_duracion(duracion):
    if duracion > 0:
        return True
    else:
        print("ERROR debe ser mayor a cero!")
        return False


def imprimir_cancion(cancion):
    es_favorita = "Si" if cancion["favorita"] == True else "No"
    print(f"""
    --------------------------  
    Titulo: {cancion["titulo"]}
    Artista: {cancion["artista"]}
    Duración: {cancion["duracion"]}
    Favorita: {es_favorita}      """)


# -------- transacciones ----------------------
def agregar_cancion():
    pass


def mostrar_canciones():
    # este es un listar!
    if len(canciones_list)==0:
        print('Error, no hay datos cargados')
    else:
        for cancion in canciones_list:
            imprimir_cancion(cancion)
    return False
def buscar_cancion():
    # se ingresa el título de la canción y 
    # se busca en la BD
    pass