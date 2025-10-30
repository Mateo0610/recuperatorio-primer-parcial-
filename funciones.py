centros_medicos = ["Buenos Aires", "San Juan", "Jujuy", "Neuquen"]
insumos_medicos = ["Guantes descartables", "Mascarilla quirurgica", "jeringas", "alcohol en gel", "test rapidos"]
lista_precios = [1500, 3000, 1000, 1800, 2000]
def inicializar_matriz (filas: int, columnas: int, valor: int = 0)-> list:
    matriz_retorno = []
    for i in range ((filas)):
        fila_nueva = [valor] * columnas
        matriz_retorno= matriz_retorno + [fila_nueva]
    return matriz_retorno
    '''
    Que hace?: Crea la matriz principal
    Que recibe?: filas, columnas y un valor
    Que retorna?: una lista 
    '''
def cargar_secuencial (matriz):
    for i in range (len(matriz)):
        for j in range (len(matriz[i])):
            matriz[i][j] = int(input(f"para el hospital {i}, ingrese la cantidad de insumos {insumos_medicos[j]} "))
'''
que hace?: permite cargar la matriz principal
que recibe? recibe una matriz
que retorna? la lista con los numeros de la matriz
'''
matriz_nueva = inicializar_matriz(4,5)
cargar_secuencial(matriz_nueva)

for i in range (len(matriz_nueva)):
     print(matriz_nueva[i])

def sumar_matriz (lista: list):
    acumulador = 0
    for i in range(len(lista)):
        acumulador += lista[i]
    return acumulador 
'''
que hace? suma todos los valores que estan dentro de la lista
que recibe? una lista
que retorna? la cantidad total de elementos en una lista
'''
def sumar_toda_matriz(matriz: list) -> int:
    acumulador = 0
    for fila in matriz:
        acumulador += sumar_matriz(fila)
    return acumulador
'''
que hace? suma todos los numeros de una matriz
que recibe? una matriz
que retorna?: cantidad total en la matriz
'''
def contar_centros_mayores (matriz, valor):
    for i in range (len(matriz)):
        total_centros = sumar_matriz(matriz[i])
        if total_centros > valor:
            print(f"el centro de {centros_medicos[i]} tiene mas de {valor} unidades")
contar_centros_mayores(matriz_nueva, 10000)
'''
que hace? muestra el nombre de los centros con mas de 10000 unidades
que recibe? recibe una matriz en este caso la matriz principal y un valor en este caso 10000
que retorna? el nombre de los centros con mas de 10000 unidades
'''
def contar_insumos (matriz, valor):
    for i in range (len(matriz)):
        total_insumos = sumar_matriz(matriz_nueva[i])
        if total_insumos > valor:
            print(f"el insumo: {insumos_medicos[i]} tiene mas de {valor} unidades")
contar_insumos(matriz_nueva, 7000)
'''
que hace?: calcula cuales insumos cuentan con mas de 7000 unidades
que recibe?: una matriz y un valor
que retorna?: el nombre del insumo que tiene mas de 7000 unidades 
'''
def buscar_maximo_en_cat (matriz: list, indice_categoria: int)-> int:
    maximo = matriz[0][indice_categoria]
    for i in range (1, len(matriz)):
        if matriz[i][indice_categoria] > maximo:
            maximo = matriz[i][indice_categoria]
    return maximo 
'''
que hace? busca que centro tiene mas cantidad por cada insumo
que recibe? una matriz y el indice de una categoria 
que retorna? que centro tiene mas cantidad por insumo
'''
for i in range (len(insumos_medicos)):
     print(buscar_maximo_en_cat(matriz_nueva, i))

def calcular_porcentaje (valor_parcial, valor_total):
    return (valor_parcial * 100) / valor_total
'''
que hace? calcula el %
que recibe? un valor parcial y un valor total
que retorna? el porcentaje
'''
total_insumos = sumar_toda_matriz(matriz_nueva)

for i in range (len(insumos_medicos)):
    total_categoria = 0
    for j in range(len(matriz_nueva)):
        total_categoria += matriz_nueva[j][i]
    print(f"para el insumo {insumos_medicos[i]} hay un porcentaje del {calcular_porcentaje(total_categoria, total_insumos)}")



