# En el módulo debe ir:
# --> La lista que será la BD
# --> Funciones de validación
# --> Funciones de transacción(agregar, listar, etc)

autos_list = []  # BD vacia!!!


# -------- funciones validadores ----------------------------
# Regla:  " La marca y el modelo NO pueden ser
# textos vacios"
def validar_texto_vacio(texto):
    if len(texto.strip()) > 0:
        return True  # --> valido!!!
    else:
        print("ERROR no puede ser texto vacio")
        return False  # --> NO valido!!!!


# -----------------------------------------------------
def validar_año(año):
    if año > 1970:
        return True
    else:
        print("Error, el año debe ser mayor a 1970")
        return False


def validar_precio(precio):
    if precio > 0:
        return True
    else:
        print("ERROR debe ser mayor a cero!!")
        return False


# ---------------------------------------------------------
def validar_patente(patente):
    if len(patente.strip()) != 6:
        print("Error debe tener 6 caracteres")
        return False

    # la patente los primeros 4 caracteres son letras
    # los ultimos dos caracteres son N°

    # partimos en dos trozos el str de la patente
    parte_1 = patente[:4]  # -> primeros 4 caracteres
    parte_2 = patente[4:]  # -> ultimos 2 caracteres

    # evalúa una cadena de texto y devuelve True solo si todos los caracteres son letras
    if not parte_1.isalpha():
        print("Error no posee las letras!!")
        return False

    # método integrado de cadena (string) que verifica si todos los caracteres en una cadena son dígitos
    if not parte_2.isdigit():
        print("Error no posee los N°")
        return False

    return True  # -> Si llega hasta este punto es Valido!


# ----------------------------------------------------------------------------
def imprimir_auto(auto):
    es_usado = "Si" if auto["usado"] == True else "No"
    print(f"""
        ----------------------------
        Patente: {auto["patente"]}  
        Marca: {auto["marca"]}
        Modelo: {auto["modelo"]}
        Año: {auto["año"]}
        Es usado: {es_usado}
        Precio ${auto["precio"]}  """)


# -------- funciones transacciones ----------------------------
def agregar_auto():
    # -- pedimos los datos al usuario -------
    patente = str(input("""
        Ingrese patente: """)).strip().upper()
    while not validar_patente(patente):
        patente = str(input("""
        Ingrese patente: """)).strip().upper()

    marca = str(input("Ingrese marca:")).strip()
    while not validar_texto_vacio(marca):
        marca = str(input("Ingrese marca:")).strip()

    modelo = str(input("Ingrese modelo:")).strip()
    while not validar_texto_vacio(modelo):
        modelo = str(input("Ingrese modelo:")).strip()

    while True:
        try:
            año = int(input("Ingrese año: "))
            while not validar_año(año):
                año = int(input("Ingrese año: "))

            break  # -> detiene el while True
        except:
            print("Error debe ser un N°")

    es_usado = str(input("""
        ¿Es usado?  S/N  """)).strip().upper()
    while not (es_usado in ["S", "N"]):
        print("Error es valido S o N")
        es_usado = str(input("""
        ¿Es usado?  S/N  """)).strip().upper()

    usado = True if es_usado == "S" else False

    while True:
        try:
            precio = int(input("Ingrese precio $"))
            while not validar_precio(precio):
                precio = int(input("Ingrese precio $"))
            break
        except:
            print("Error debe ser un N°")

    # ----- armamos el json auto con los datos ------
    auto = {
        "patente": patente,
        "marca": marca,
        "modelo": modelo,
        "año": año,
        "usado": usado,
        "precio": precio,
    }
    # ---- cargamos el json a la lista (BD) -------
    autos_list.append(auto)
    print("...registro almacenado!!!")


# ----------------------------------------------
def listar_autos():
    if len(autos_list) == 0:
        print("NO hay datos para listar!!!")
    else:
        for auto in autos_list:
            imprimir_auto(auto)


# -----------------------------------------------------
def cargar_data_test():
    # vamos a crear 3 json auto
    auto_1 = {
        "patente": "AABB11",
        "marca": "Kia",
        "modelo": "Rio",
        "año": 2002,
        "usado": True,
        "precio": 6_000_000,
    }
    auto_2 = {
        "patente": "CCDD22",
        "marca": "Toyota",
        "modelo": "Yaris",
        "año": 2013,
        "usado": True,
        "precio": 8_000_000,
    }
    auto_3 = {
        "patente": "EEFF33",
        "marca": "Kia",
        "modelo": "Morning",
        "año": 2026,
        "usado": False,
        "precio": 7_500_000,
    }
    # --- ahora cargarmos estos json a la lista -----
    autos_list.append(auto_1)
    autos_list.append(auto_2)
    autos_list.append(auto_3)
    print("\n <<< data test cargado exitosamente >>>")


# ------------------------------------------------------------
def buscar_por_marca():
    marca = str(input("Ingrese marca:")).strip()
    while not validar_texto_vacio(marca):
        marca = str(input("Ingrese marca:")).strip()

    encontrado = False
    for auto in autos_list:
        if auto["marca"] == marca:
            encontrado = True
            imprimir_auto(auto)
    if encontrado == False:
        print(f"No hay autos en la marca {marca}")

# ----------------------------------------------------------------
def buscar_por_rango_precio():
    min = int(input("Ingrese valor mínimo: "))
    max = int(input("Ingrese valor mánimo: "))

    encontrado = False
    for auto in autos_list:
        if min <= auto["precio"] <= max:
            encontrado = True
            imprimir_auto(auto)
    if encontrado == False:
        print("No hay autos en rango!!!!")

#-------------------------------------------------------------------
def eliminar_auto():
    patente = str(input("""    
        Ingrese patente: """)).strip().upper()
    while not validar_patente(patente):
        patente = str(input("""
        Ingrese patente: """)).strip().upper()
    
    encontrado = False
    for auto in autos_list:
        if auto["patente"] == patente:
            encontrado = True
            autos_list.remove(auto)
            print("<< Registro eliminado de la BD >>")
    if encontrado == False:
        print(f"No hay auto con la patente {patente}")
        
        
    