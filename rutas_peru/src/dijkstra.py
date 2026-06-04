import heapq

def dijkstra(grafo, inicio, fin):
    """
    grafo: diccionario de la forma {nodo: {vecino: distancia, ...}}
    Retorna la distancia total y la lista de nodos de la ruta más corta.
    """
    distancias = {nodo: float('inf') for nodo in grafo}
    distancias[inicio] = 0
    rutas = {nodo: None for nodo in grafo}
    cola_prioridad = [(0, inicio)]

    while cola_prioridad:
        distancia_actual, nodo_actual = heapq.heappop(cola_prioridad)

        if nodo_actual == fin:
            break

        if distancia_actual > distancias[nodo_actual]:
            continue

        for vecino, peso in grafo[nodo_actual].items():
            distancia_total = distancia_actual + peso

            if distancia_total < distancias[vecino]:
                distancias[vecino] = distancia_total
                rutas[vecino] = nodo_actual
                heapq.heappush(cola_prioridad, (distancia_total, vecino))

    # Reconstruir el camino
    camino = []
    nodo_paso = fin
    while nodo_paso is not None:
        camino.insert(0, nodo_paso)
        nodo_paso = rutas[nodo_paso]

    return distancias[fin], camino
