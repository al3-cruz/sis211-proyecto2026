class GrafoDerivaciones:
    """Grafo dirigido de servicios hospitalarios.

    Cada nodo es un servicio. Cada arista origen → destino es una derivación.
    La pregunta del dominio es: ¿desde 'admisión' se llega a un servicio X?
    """

    def __init__(self):
        self._adyacencia = {}  # servicio -> lista de servicios derivados

    def agregar_servicio(self, servicio):
        if servicio not in self._adyacencia:
            self._adyacencia[servicio] = []

    def agregar_derivacion(self, origen, destino):
        self.agregar_servicio(origen)
        self.agregar_servicio(destino)
        if destino not in self._adyacencia[origen]:
            self._adyacencia[origen].append(destino)

    def hay_camino(self, origen, destino):
        if origen not in self._adyacencia:
            raise KeyError(f"Servicio no registrado: {origen}")
        if destino not in self._adyacencia:
            raise KeyError(f"Servicio no registrado: {destino}")

        visitados = set()
        cola = [origen]
        while cola:
            actual = cola.pop(0)
            if actual == destino:
                return True
            if actual in visitados:
                continue
            visitados.add(actual)
            for vecino in self._adyacencia[actual]:
                if vecino not in visitados:
                    cola.append(vecino)
        return False

    def servicios(self):
        return list(self._adyacencia.keys())

    def __len__(self):
        return len(self._adyacencia)

    def __repr__(self):
        return f"GrafoDerivaciones({self._adyacencia!r})"