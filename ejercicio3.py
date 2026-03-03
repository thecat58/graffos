# Función que implementa BFS para verificar si el grafo es conexo
def es_conexo(matriz_adyacencia):
    n = len(matriz_adyacencia)  # número de vértices
    visitados = [False] * n
    cola = []
    
    # Empezamos BFS desde el vértice 0
    cola.append(0)
    visitados[0] = True
    
    while cola:
        v = cola.pop(0)  # sacamos el primero de la cola
        for i in range(n):
            if matriz_adyacencia[v][i] == 1 and not visitados[i]:
                visitados[i] = True
                cola.append(i)
    
    # Si todos los vértices fueron visitados, es conexo
    return all(visitados)


# Cargar la matriz desde archivo (Como en la nota)

# --- Probar con el primer archivo ---
file_path = 'MatrizAdyacencia1.txt'
try:
    with open(file_path, 'r') as file:
        lineas = file.readlines()
except FileNotFoundError:
    print(f"Error: El archivo '{file_path}' no fue encontrado.")
    lineas = []

MatrizDeAdyacencia1 = []
for linea in lineas:
    MatrizDeAdyacencia1.append([int(x) for x in linea.strip().split(',')])

# Probar con el segundo archivo 
file_path = 'MatrizAdyacencia2.txt'
try:
    with open(file_path, 'r') as file:
        lineas = file.readlines()
except FileNotFoundError:
    print(f"Error: El archivo '{file_path}' no fue encontrado.")
    lineas = []

MatrizDeAdyacencia2 = []
for linea in lineas:
    MatrizDeAdyacencia2.append([int(x) for x in linea.strip().split(',')])


# Usar la función es_conexo para determinar si los grafos son conexos
if MatrizDeAdyacencia1:
    if es_conexo(MatrizDeAdyacencia1):
        print("El grafo en MatrizAdyacencia1.txt este Grafo es CONEXO.")
    else:
        print("El grafo en MatrizAdyacencia1.txt este Grafo es DISCONEXO.")

if MatrizDeAdyacencia2:
    if es_conexo(MatrizDeAdyacencia2):
        print("El grafo en MatrizAdyacencia2.txt este Grafo es CONEXO.")
    else:
        print("El grafo en MatrizAdyacencia2.txt este Grafo es DISCONEXO.")

# Para ejecutar el código python ejercicio3.py en la terminal, asegúrate de que los archivos MatrizAdyacencia1.txt y 
# MatrizAdyacencia2.txt estén en el mismo directorio que el script ejercicio3.py. Luego, puedes ejecutar el comando:
# python ejercicio3.py