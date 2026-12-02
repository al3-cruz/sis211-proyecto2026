# demo.py — Ejecución del flujo completo (v1 + v2 + v3)
from src.paciente import Paciente
from src.cola_espera import ColaEspera
from src.indice_pacientes import IndicePacientes
from src.historial_atenciones import HistorialAtenciones
from src.cola_prioridad import ColaPrioridad
from src.grafo_derivaciones import GrafoDerivaciones

print("=== DEMO SISTEMA DE ATENCIÓN DE PACIENTES ===\n")

# 1. Inicializar estructuras
indice = IndicePacientes()        # v1: Hash
cola_espera = ColaEspera()        # v1: Cola
historial = HistorialAtenciones() # v1: Lista
cola_triage = ColaPrioridad()     # v2: Heap
red_hospitalaria = GrafoDerivaciones() # v3: Grafo

# 2. Llegan pacientes (v1: Hash + Cola, v2: Heap)
p1 = Paciente("P001", "Ana", prioridad=3)
p2 = Paciente("P002", "Luis", prioridad=1) # Crítico
p3 = Paciente("P003", "Eva", prioridad=5)

for p in [p1, p2, p3]:
    indice.agregar(p)
    cola_espera.encolar(p)
    cola_triage.encolar(p)
    print(f"Ingresó: {p.nombre} (Prioridad {p.prioridad})")

print("\n--- Buscando a Ana en el índice (v1 Hash) ---")
print(f"Encontrada: {indice.buscar('P001')}")

print("\n--- Atendiendo por orden de llegada (v1 Cola) ---")
print(f"Atendido: {cola_espera.desencolar().nombre}")

print("\n--- Atendiendo por gravedad (v2 Heap) ---")
atendido_critico = cola_triage.desencolar()
print(f"Atendido primero: {atendido_critico.nombre} (el más grave)")
historial.registrar(atendido_critico.codigo, "Estabilización de urgencia")

print("\n--- Historial de Luis (v1 Lista) ---")
print(historial.obtener("P002"))

# 3. Derivaciones (v3 Grafo)
print("\n--- Red de derivaciones (v3 Grafo) ---")
red_hospitalaria.agregar_derivacion("Admisión", "Urgencias")
red_hospitalaria.agregar_derivacion("Urgencias", "Cardiología")
red_hospitalaria.agregar_derivacion("Urgencias", "Cirugía")

# Registramos Oncología como servicio aislado (existe, pero no recibe derivaciones)
red_hospitalaria.agregar_servicio("Oncología")

print("¿Se llega de Admisión a Cardiología?", red_hospitalaria.hay_camino("Admisión", "Cardiología"))
print("¿Se llega de Admisión a Oncología?", red_hospitalaria.hay_camino("Admisión", "Oncología"))

# Caso límite: servicio inexistente
print("\n--- Caso límite: servicio no registrado ---")
try:
    red_hospitalaria.hay_camino("Admisión", "Pediatría")
except KeyError as e:
    print(f"Error controlado: {e}")

print("\n=== FIN DEL DEMO ===")