from collections import deque

grafo = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["F"],
    "F": []
}

def bfs(grafo, inicio, meta):
    cola = deque([inicio])
    visitados = {inicio}
    padres = {inicio: None}

    while cola:
        actual = cola.popleft()
        print("Nodo actual:", actual)

        if actual == meta:
            print("¡Meta encontrada!")
            break

        for vecino in grafo[actual]:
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

camino = bfs(grafo, "A", "F")

print("\nCamino encontrado:")
print(camino)
        
