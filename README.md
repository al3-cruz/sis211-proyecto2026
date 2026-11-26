# SIS-211 · Proyecto de curso (2/2026)

Un mismo software que **crece**: v1 (estructuras simples) → v2 (heap de prioridad) → v3 (grafo de derivaciones).
La branch actual es `v3`, creada desde `v2`; cada versión conserva lo implementado en las anteriores.

| | |
| --- | --- |
| **Estudiante** | Alejandro Cruz |
| **Dominio** | Sistema de atención de pacientes |
| **Repo** | [https://github.com/al3-cruz/sis211-proyecto2026](https://github.com/al3-cruz/sis211-proyecto2026/tree/v2) |

## Mapa v1 (mínimo tres familias distintas)

Familias: arreglo, lista, pila, cola, tabla hash.  
`dict` y `set` son **la misma** familia (hash). Sin árboles ni grafos en v1.

| Flujo del dominio | Qué llega / sale / se busca | Familia | La uso porque… |
| --- | --- | --- | --- |
| El siguiente paciente a atender | Sale el primero que llegó; se respeta orden de llegada | cola | La sala de espera atiende por orden FIFO. |
| Buscar un paciente por código o CI | Se busca por código/CI y se obtiene su ficha | tabla hash | Acceso rápido O(1) por clave única. |
| Historial de atenciones de un paciente | Se guardan y recorren atenciones en orden cronológico | lista | Mantiene el orden de los eventos y permite recorrerlos. |

Cómo probar un caso límite (vacío, no encontrado o duplicado):

> Caso vacío: si la cola de espera está vacía y se pide el siguiente paciente, `ColaEspera.desencolar()` lanza `ValueError`.  
> No encontrado: si se busca un código inexistente en `IndicePacientes.buscar()`, lanza `KeyError`.  
> Duplicado: si se registra un paciente con código ya existente, `IndicePacientes.agregar()` lanza `ValueError`.

## Organización del proyecto

- `src/` — clases del dominio (POO).
- `tests/` — pruebas de las estructuras y sus casos límite.

## Alcance

- v1: clases en `.py` (POO). Entrega Moodle: **2026-10-07 23:59**.
- v2: se agregó un heap de prioridad sobre la versión anterior.
- v3: se agrega un grafo sobre v2; este README **no** sustituye la entrega en Moodle.


## v2 — Jerarquía (heap de prioridad)

Branch: `v2` (desde `v1`). No se reescribe v1: se suma una jerarquía usada en un flujo.

| Flujo del dominio | Qué llega / sale / se busca | Familia | La uso porque… |
| --- | --- | --- | --- |
| El siguiente paciente a atender por gravedad | Sale el paciente más urgente (menor número de prioridad) | heap (min-heap) | La sala de urgencias atiende primero a los críticos, no por orden de llegada. |

**Clase nueva:** `ColaPrioridad` en `src/cola_prioridad.py`.  
**Prioridades:** 1 = crítico, 2 = grave, 3 = normal, 4 = leve, 5 = mínimo.  
**Empate:** se respeta el orden de llegada mediante un contador interno.

Cómo probar un caso límite v2:

> Si la `ColaPrioridad` está vacía y se llama `desencolar()`, lanza `ValueError`. Si se encolan prioridades 3, 1 y 5, el primero en salir es el 1. Si dos pacientes tienen la misma prioridad, sale primero el que llegó antes.



## v3 — Grafo de derivaciones (dirigido)

Branch: `v3` (desde `v2`). No se reescribe v2: se suma un grafo dirigido usado en un flujo.

| Flujo del dominio | Qué llega / sale / se busca | Familia | La uso porque… |
| --- | --- | --- | --- |
| ¿Desde admisión se llega a un servicio X siguiendo derivaciones? | Se recorre la red de servicios y se responde sí/no si existe camino | grafo (dirigido) | Las derivaciones son relaciones entre servicios (A→B, A→C, B→D). Ni el heap de v2 ni el árbol modelan "quién apunta a quién". |

**Clase nueva:** `GrafoDerivaciones` en `src/grafo_derivaciones.py`.

**Modelo:** grafo dirigido. Los servicios son nodos; cada derivación es una arista `origen → destino`.

**Búsqueda:** BFS desde el servicio de origen; devuelve `True` si se alcanza el destino.

Cómo probar un caso límite v3:

> Si se registran `Admision` y `Cardiologia` pero no hay derivaciones, `hay_camino("Admision", "Cardiologia")` devuelve `False`. También devuelve `False` si ambos servicios están registrados pero no existe una ruta entre ellos (por ejemplo, el destino está aislado). Si el origen o el destino no está registrado —incluido consultar un grafo completamente vacío—, lanza `KeyError`.
