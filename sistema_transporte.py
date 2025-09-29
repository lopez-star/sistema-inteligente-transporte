from collections import deque

# 1. Definir la base de conocimiento (grafo de estaciones)
conexiones = {
    'Estacion_A': ['Estacion_B', 'Estacion_C'],
    'Estacion_B': ['Estacion_D'],
    'Estacion_C': ['Estacion_E'],
    'Estacion_D': ['Estacion_F'],
    'Estacion_E': ['Estacion_F'],
    'Estacion_F': ['Estacion_G'],
    'Estacion_G': []
}

# 2. Definir la función de búsqueda en anchura
def buscar_ruta(conexiones, inicio, destino):
    visitados = set()
    cola = deque([[inicio]])  # Cola de rutas posibles

    while cola:
        ruta = cola.popleft()
        nodo = ruta[-1]

        if nodo == destino:
            return ruta  # Ruta encontrada

        if nodo not in visitados:
            for vecino in conexiones.get(nodo, []):
                nueva_ruta = list(ruta)
                nueva_ruta.append(vecino)
                cola.append(nueva_ruta)
            visitados.add(nodo)
    return None  # Si no se encuentra ruta

# 3. Ejecutar la búsqueda
inicio = 'Estacion_A'
destino = 'Estacion_G'
ruta = buscar_ruta(conexiones, inicio, destino)

# 4. Mostrar el resultado
if ruta:
    print("Ruta encontrada:")
    print(" -> ".join(ruta))
else:
    print("No se encontró una ruta.")
