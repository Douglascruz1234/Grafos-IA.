from heapq import heappush, heappop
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

# Heurística Manhattan
def heuristica(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# Obtener vecinos válidos
def obtener_vecinos(posicion):
    fila, columna = posicion
    movimientos = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    vecinos = []

    for df, dc in movimientos:
        nf = fila + df
        nc = columna + dc

        if 0 <= nf < len(mapa) and 0 <= nc < len(mapa[0]):
            if mapa[nf][nc] != "#":
                vecinos.append((nf, nc))

    return vecinos

# Algoritmo A*
def astar(inicio, meta):
    frontera = []
    heappush(frontera, (0, inicio))

    padres = {inicio: None}
    costo = {inicio: 0}

    while frontera:
        _, actual = heappop(frontera)

        print("Nodo actual:", actual)

        if actual == meta:
            break

        for vecino in obtener_vecinos(actual):
            nuevo_costo = costo[actual] + 1

            if vecino not in costo or nuevo_costo < costo[vecino]:
                costo[vecino] = nuevo_costo
                prioridad = nuevo_costo + heuristica(vecino, meta)

                heappush(frontera, (prioridad, vecino))

                padres[vecino] = actual

    if meta not in padres:
        return None

    camino = []
    nodo = meta

    while nodo is not None:
        camino.append(nodo)
        nodo = padres[nodo]

    camino.reverse()
    return camino

camino = astar(inicio, meta)

print("\nCamino encontrado:")
print(camino)