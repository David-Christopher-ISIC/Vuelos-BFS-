# Vuelos con búsqueda en amplitud.
from arbol import Nodo

CONEXIONES = {
    'Jiloyork': {'Celaya', 'CDMX', 'Querétaro'},
    'Sonora': {'Zacatecas', 'Sinaloa'},
    'Guanajuato': {'Aguascalientes'},
    'Oaxaca': {'Querétaro'},
    'Sinaloa': {'Celaya', 'Sonora', 'Jiloyork'},
    'Querétaro': {'Monterrey'},
    'Celaya': {'Jiloyork', 'Sinaloa'},
    'Zacatecas': {'Sonora', 'Monterrey', 'Querétaro'},
    'Monterrey': {'Zacatecas', 'Sinaloa'},
    'Tamaulipas': {'Querétaro'},
    'CDMX': {'Tamaulipas', 'Zacatecas', 'Sinaloa', 'Jiloyork', 'Oaxaca'},
}


def buscar_solucion_BFS(conexiones, estado_inicial, solucion):
    if estado_inicial not in conexiones or solucion not in conexiones:
        return None

    nodos_visitados = []
    nodos_frontera = []
    nodoInicial = Nodo(estado_inicial)
    nodos_frontera.append(nodoInicial)

    while nodos_frontera:
        nodo = nodos_frontera.pop(0)
        nodos_visitados.append(nodo)

        if nodo.get_datos() == solucion:
            return nodo

        dato_nodo = nodo.get_datos()
        for un_hijo in conexiones.get(dato_nodo, []):
            hijo = Nodo(un_hijo)
            if not hijo.en_lista(nodos_visitados) and not hijo.en_lista(nodos_frontera):
                hijo.set_padre(nodo)
                nodos_frontera.append(hijo)

    return None


def reconstruir_ruta(nodo):
    if nodo is None:
        return []
    ruta = []
    actual = nodo
    while actual is not None:
        ruta.append(actual.get_datos())
        actual = actual.get_padre()
    ruta.reverse()
    return ruta


if __name__ == "__main__":
    estado_inicial = 'Jiloyork'
    solucion = 'Zacatecas'
    nodo_solucion = buscar_solucion_BFS(CONEXIONES, estado_inicial, solucion)

    if nodo_solucion:
        resultado = reconstruir_ruta(nodo_solucion)
        print(resultado)
    else:
        print('No se encontró ruta')