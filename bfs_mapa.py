from collections import deque
from mapa import mapa

# Buscar inicio y meta
inicio = None
meta = None

for fila in range(len(mapa)):
    for columna in range(len(mapa[0])):
        if mapa[fila][columna] == "S":
            inicio = (fila, columna)
        elif mapa[fila][columna] == "G":
            meta = (fila, columna)

# Función para obtener vecinos válidos
def obtener_vecinos(posicion):
    fila, columna = posicion
    movimientos = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    vecinos = []

    for df, dc in movimientos:
        nf, nc = fila + df, columna + dc

        if 0 <= nf < len(mapa) and 0 <= nc < len(mapa[0]):
            if mapa[nf][nc] != "#":
                vecinos.append((nf, nc))

    return vecinos

# Algoritmo BFS
def bfs(inicio, meta):
    cola = deque([inicio])
    visitados = {inicio}
    padres = {inicio: None}

    while cola:
        actual = cola.popleft()
        print("Nodo actual:", actual)

        if actual == meta:
            break

        for vecino in obtener_vecinos(actual):
            if vecino not in visitados:
                visitados.add(vecino)
                padres[vecino] = actual
                cola.append(vecino)

    if meta not in padres:
        return None

    camino = []
    nodo = meta

    while nodo is not None:
        camino.append(nodo)
        nodo = padres[nodo]

    camino.reverse()
    return camino

camino = bfs(inicio, meta)

print("\nCamino encontrado:")
print(camino)