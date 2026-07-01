grafo = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["F"],
    "F": []
}

def dfs(grafo, inicio, meta):
    pila = [inicio]
    visitados = {inicio}
    padres = {inicio: None}

    while pila:
        actual = pila.pop()
        print("Nodo actual:", actual)

        if actual == meta:
            print("¡Meta encontrada!")
            break

        for vecino in reversed(grafo[actual]):
            if vecino not in visitados:
                visitados.add(vecino)
                padres[vecino] = actual
                pila.append(vecino)

    if meta not in padres:
        return None

    camino = []
    nodo = meta

    while nodo is not None:
        camino.append(nodo)
        nodo = padres[nodo]

    camino.reverse()
    return camino

camino = dfs(grafo, "A", "F")

print("\nCamino encontrado:")
print(camino)