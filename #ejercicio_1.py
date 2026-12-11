stock_disponible=[]
nombre=[]
categoria=[]
subcategoria=[]
marca=[]
pais_origen=[]
es_electrica=[]
precio=[]
unidades=[]
herramientas = {
    'H001': ['taladro percutador', 'electrica', 'taladro', 'bosch', 'alemania', True],
    'H002': ['martillo carpintero', 'manual', 'martillo', 'stanley', 'USA', False],
    'H003': ['sierra circular', 'electrica', 'sierra', 'deWalt', 'USA', True],
    'H004': ['nivel laser', 'medicion', 'nivel', 'leica', 'suiza', True],
    'H005': ['juego llaves', 'manual', 'llave', 'tramontina', 'brazil', False],
    'H006': ['lijadora orbital', 'electrica', 'lijadora', 'makita', 'japon', True]
}

bodega = {
    'H001':[89990, 8],
    'H002':[12990, 15],
    'H003':[149990, 3],
    'H004':[199990,0],
    'H005':[34990, 6],
    'H006':[79990, 4],
}

def mostrar_menu():
    print("\n===== MENU PRINCIPAL =====")
    print("1. unidades por categoria")
    print("2. busqueda de herramientas por rango de precio")
    print("3. actualizar precio de herramienta")
    print("4. agregar herramienta")
    print("5. eliminar herramienta")
    print("6. salir")

def leer_opcion():
    while True:
        try:
            opcion = int(input("ingresa una opcion: "))
            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("debe seleccionar una opcion valida")
        except ValueError:
            print("debe ingresar un numero entero")

def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        if clave == codigo:
            return True
    return False

def unidades_categoria(herramientas, bodega, categoria):
    total = 0
    encontrada = False
    print("\nherramientas de la categoria", categoria)

    for codigo in herramientas:
        if herramientas[codigo][1].lower() == categoria.lower():
            nombre = herramientas[codigo][0]
            unidades = bodega[codigo][1]
            print(nombre, codigo, unidades)
            total = total + unidades
            encontrada = True

    if encontrada:
        print("total de unidades disponibles:", total)
    else:
        print("no hay herramientas en esta categoria")

def busqueda_precio(herramientas, bodega, p_min, p_max):
    encontrada = False
    print("\nherramientas encontradas:")

    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]

        if precio >= p_min and precio <= p_max and unidades > 0:
            nombre = herramientas[codigo][0]
            print(nombre, "-", codigo, "- $", precio)
            encontrada = True

    if encontrada == False:
        print("no hay herramientas en ese rango de precios")

def actualizar_precio(bodega, codigo, nuevo_precio):
    if buscar_codigo(bodega, codigo):
        bodega[codigo][0] = nuevo_precio
        return True
    else:
        return False

def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, pais_origen, es_electrica, precio, unidades):
    if buscar_codigo(herramientas, codigo):
        return False
    else:
        herramientas[codigo] = [nombre, categoria, subcategoria, marca, pais_origen, es_electrica]
        bodega[codigo] = [precio, unidades]
        return True

def eliminar_herramienta(herramientas, bodega, codigo):
    if buscar_codigo(herramientas, codigo):
        del herramientas[codigo]
        del bodega[codigo]
        return True
    else:
        return False

# --- PROGRAMA PRINCIPAL ---
while True:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        categoria = input("ingrese la categoria: ")
        unidades_categoria(herramientas, bodega, categoria)

    elif opcion == 2:
        while True:
            try:
                p_min = int(input("ingrese el precio minimo: "))
                p_max = int(input("ingrese el precio maximo: "))
                if p_min < 0 or p_max < 0:
                    print("debe ingresar valores mayores o iguales a cero")
                elif p_min > p_max:
                    print("el precio minimo debe ser menor o igual al maximo")
                else:
                    break
            except ValueError:
                print("debe ingresar numeros enteros")

        busqueda_precio(herramientas, bodega, p_min, p_max)

    elif opcion == 3:
        repetir = "s"
        while repetir == "s":
            codigo = input("ingrese el codigo de la herramienta: ").upper()
            if buscar_codigo(bodega, codigo):
                while True:
                    try:
                        nuevo_precio = int(input("ingrese el nuevo precio: "))
                        if nuevo_precio > 0:
                            break
                        else:
                            print("el precio debe ser mayor a cero")
                    except ValueError:
                        print("debe ingresar un numero entero")

                actualizar_precio(bodega, codigo, nuevo_precio)
                print("precio actualizado correctamente")
            else:
                print("el codigo no existe")

            repetir = input("desea actualizar otro precio (s/n)?: ").lower()

    elif opcion == 4:
        codigo = input("ingrese el codigo: ").upper()
        while codigo == "" or buscar_codigo(herramientas, codigo):
            if codigo == "":
                print("el codigo no puede estar vacio")
            else:
                print("el codigo ya existe")
            codigo = input("ingrese otro codigo: ").upper()

        nombre = input("ingrese el nombre: ")
        while nombre == "":
            print("el nombre no puede estar vacio")
            nombre = input("ingrese el nombre: ")

        categoria = input("ingrese la categoria: ")
        while categoria == "":
            print("la categoria no puede estar vacia")
            categoria = input("ingrese la categoria: ")

        subcategoria = input("ingrese la subcategoria: ")
        while subcategoria == "":
            print("la subcategoria no puede estar vacia")
            subcategoria = input("ingrese la subcategoria: ")

        marca = input("ingrese la marca: ")
        while marca == "":
            print("la marca no puede estar vacia")
            marca = input("ingrese la marca: ")

        pais_origen = input("ingrese el pais de origen: ")
        while pais_origen == "":
            print("el pais no puede estar vacio")
            pais_origen = input("ingrese el pais de origen: ")

        resp = input("es electrica (s/n)?: ").lower()
        while resp != "s" and resp != "n":
            print("debe ingresar s o n")
            resp = input("es electrica (s/n)?: ").lower()

        if resp == "s":
            es_electrica = True
        else:
            es_electrica = False

        while True:
            try:
                precio = int(input("ingrese el precio: "))
                if precio > 0:
                    break
                else:
                    print("el precio debe ser mayor a cero")
            except ValueError:
                print("debe ingresar un numero entero")

        while True:
            try:
                unidades = int(input("ingrese las unidades: "))
                if unidades >= 0:
                    break
                else:
                    print("las unidades no pueden ser negativas")
            except ValueError:
                print("debe ingresar un numero entero")

        if agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, pais_origen, es_electrica, precio, unidades):
            print("herramienta agregada correctamente")

    elif opcion == 5:
        codigo = input("ingrese el codigo de la herramienta a eliminar: ").upper()
        if eliminar_herramienta(herramientas, bodega, codigo):
            print("herramienta eliminada correctamente")
        else:
            print("el codigo no existe")

    elif opcion == 6:
        print("saliendo del programa...")
        break
