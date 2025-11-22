# ===============================
#   CLASE MINHEAP (OBLIGATORIA)
# ===============================

class MinHeap:
    def __init__(self):
        self.heap = []
        self.size = 0

    def parent(self, i): return (i - 1) // 2
    def left(self, i): return 2 * i + 1
    def right(self, i): return 2 * i + 2

    def has_left(self, i): return self.left(i) < self.size
    def has_right(self, i): return self.right(i) < self.size

    def swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def insert(self, value):
        self.heap.append(value)
        self.size += 1
        self.heapify_up(self.size - 1)

    def heapify_up(self, i):
        while i > 0 and self.heap[i] < self.heap[self.parent(i)]:
            self.swap(i, self.parent(i))
            i = self.parent(i)

    def delete_min(self):
        if self.size == 0:
            return None

        root = self.heap[0]
        self.heap[0] = self.heap[-1]
        self.heap.pop()
        self.size -= 1
        self.heapify_down(0)

        return root

    def heapify_down(self, i):
        smallest = i
        left = self.left(i)
        right = self.right(i)

        if self.has_left(i) and self.heap[left] < self.heap[smallest]:
            smallest = left

        if self.has_right(i) and self.heap[right] < self.heap[smallest]:
            smallest = right

        if smallest != i:
            self.swap(i, smallest)
            self.heapify_down(smallest)

    def is_empty(self):
        return self.size == 0


# ===============================
#   EJERCICIO 1 – SISTEMA DE EMERGENCIAS
# ===============================

class Paciente:
    def __init__(self, nombre, edad, prioridad, sintomas):
        self.nombre = nombre
        self.edad = edad
        self.prioridad = prioridad
        self.sintomas = sintomas

    def __lt__(self, other):
        return self.prioridad < other.prioridad

    def __repr__(self):
        return f"{self.nombre} (Prioridad {self.prioridad})"


class SistemaEmergencias:
    def __init__(self):
        self.heap = MinHeap()

    def registrar_paciente(self, nombre, edad, prioridad, sintomas):
        paciente = Paciente(nombre, edad, prioridad, sintomas)
        self.heap.insert(paciente)

    def atender_siguiente(self):
        if self.heap.is_empty():
            return "No hay pacientes."
        return self.heap.delete_min()

    def mostrar_cola_espera(self):
        print("\n--- COLA DE ESPERA (min-heap interno) ---")
        for p in self.heap.heap:
            print(p)
        print("-----------------------------------------")


# --------------------
# PRUEBA DEL SISTEMA
# --------------------
print("\n========= EJERCICIO 1 – SISTEMA DE EMERGENCIAS =========")

sistema = SistemaEmergencias()

sistema.registrar_paciente("María", 45, 3, "Dolor abdominal")
sistema.registrar_paciente("Juan", 28, 1, "Trauma craneal")
sistema.registrar_paciente("Ana", 62, 2, "Infarto")
sistema.registrar_paciente("Pedro", 35, 5, "Resfriado")
sistema.registrar_paciente("Lucía", 19, 1, "Hemorragia severa")

sistema.mostrar_cola_espera()

print("\n--- ORDEN DE ATENCIÓN ---")
while not sistema.heap.is_empty():
    print("Atendiendo →", sistema.atender_siguiente())
