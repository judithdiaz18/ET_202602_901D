#ejercicio_1
stock_disponible:[]
nombre=[]
categoria=[]
subcategoria=[]
marca=[]
pais_origen=[]
es_electrica=[]
precio=[]
unidades=[]
herramientas={
    'H001':['taladro percutador', 'electrica', 'taladro','bosch','alemania', True],
    'H002':['martillo carpintero','manual','martillo','stanley','USA', False],
    'H003':['sierra circular','electrica','sierra','deWalt','USA', True],
    'H004':['nivel laser','medicion','nivel','leica','suiza', True],
    'H005':['juego llaves','manual','llave','tramontina','brazil',False],
    'H006':['lijadora orbital','electrica','lijadora','makita','japon',True],
}

bodega={
    'H001':[89990, 8],
    'H002':[12990, 15],
    'H003':[149990, 3],
    'H004':[19990, 0],
    'H005':[34990, 6],
    'H006':[79990, 4]
}
def mostar_menu():
   print("n=====MENU PRINCIPAL=====")
   print("1. unidades por catalogo")
   print("2. busqueda de herramientas por rango de precio")
   print("3. actualizar precio de herramienta")
   print("4. agregar herramienta")
   print("5. eliminar herramienta")
   print("6. salir")

def leer_opcion():
 while True:
   try:
    opcion=int(input("ingresa una opcion:"))
    if opcion >= 1 and opcion <= 6 :
      return opcion
    else:
      print("debe seleccionar una opcion valida")
   except ValueError:
     print("debe ingresar un  numero entero")

def unidades_categoria(herramientas, bodega, categoria):
  total=0
  encontrada=False
  print("\n herramientas de la categoria",categoria)

  for codigo in herramientas:
    if herramientas[codigo][1].lower()== categoria.lower():
      nombre