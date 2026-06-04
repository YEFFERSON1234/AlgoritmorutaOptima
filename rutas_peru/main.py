import json
import folium
from src.haversine import calcular_distancia
from src.dijkstra import dijkstra

def cargar_datos():
    with open('data/coordenadas.json', 'r') as f:
        coords = json.load(f)
    with open('data/adyacencia.json', 'r') as f:
        adyacencia = json.load(f)
    return coords, adyacencia

def construir_grafo(coords, adyacencia):
    grafo = {}
    for nodo, vecinos in adyacencia.items():
        grafo[nodo] = {}
        for vecino in vecinos:
            lat1, lon1 = coords[nodo]['lat'], coords[nodo]['lon']
            lat2, lon2 = coords[vecino]['lat'], coords[vecino]['lon']
            dist = calcular_distancia(lat1, lon1, lat2, lon2)
            grafo[nodo][vecino] = dist
    return grafo

def generar_mapa(coords, camino):
    # Centrar el mapa en el punto de inicio
    inicio_lat = coords[camino[0]]['lat']
    inicio_lon = coords[camino[0]]['lon']
    mapa = folium.Map(location=[inicio_lat, inicio_lon], zoom_start=7)

    # Añadir marcadores
    for depto, coord in coords.items():
        folium.Marker(
            location=[coord['lat'], coord['lon']],
            popup=depto,
            icon=folium.Icon(color='blue' if depto not in camino else 'green')
        ).add_to(mapa)

    # Dibujar la ruta
    ruta_coords = [[coords[nodo]['lat'], coords[nodo]['lon']] for nodo in camino]
    folium.PolyLine(ruta_coords, color="red", weight=3.5, opacity=0.8).add_to(mapa)

    mapa.save("mapa_ruta.html")
    print("\n¡Éxito! Mapa generado y guardado como 'mapa_ruta.html'")

if __name__ == "__main__":
    coords, adyacencia = cargar_datos()
    grafo_pesado = construir_grafo(coords, adyacencia)
    
    origen = "Cusco"
    destino = "Tacna"
    
    print(f"Calculando ruta desde {origen} hasta {destino}...")
    distancia_total, ruta_optima = dijkstra(grafo_pesado, origen, destino)
    
    print(f"Ruta óptima: {' -> '.join(ruta_optima)}")
    print(f"Distancia total estimada: {distancia_total:.2f} km")
    
    generar_mapa(coords, ruta_optima)
