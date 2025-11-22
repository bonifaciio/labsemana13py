# ================================================
#   CLASE MIN HEAP  (OBLIGATORIA)
# ================================================

class MinHeap:
    def __init__(self):
        self.heap = []
        self.size = 0

    def parent(self, i): return (i - 1) // 2
    def left_child(self, i): return 2 * i + 1
    def right_child(self, i): return 2 * i + 2
    def has_left_child(self, i): return self.left_child(i) < self.size
    def has_right_child(self, i): return self.right_child(i) < self.size

    def minimum_child(self, i):
        left = self.left_child(i)
        right = self.right_child(i)
        if not self.has_right_child(i):
            return left
        return left if self.heap[left] < self.heap[right] else right

    def percolate_down(self, i):
        while self.has_left_child(i):
            mc = self.minimum_child(i)
            if self.heap[i] > self.heap[mc]:
                self.heap[i], self.heap[mc] = self.heap[mc], self.heap[i]
                i = mc
            else:
                break

    def percolate_up(self, i):
        parent = self.parent(i)
        while i > 0 and self.heap[i] < self.heap[parent]:
            self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
            i = parent
            parent = self.parent(i)

    def insert(self, value):
        self.heap.append(value)
        self.size += 1
        self.percolate_up(self.size - 1)

    def delete_min(self):
        if self.size == 0:
            raise IndexError("Heap vacío")

        min_value = self.heap[0]
        self.heap[0] = self.heap[-1]
        self.heap.pop()
        self.size -= 1

        if self.size > 0:
            self.percolate_down(0)

        return min_value

    def buildHeap(self):
        for i in range(self.size // 2, -1, -1):
            self.percolate_down(i)

    def is_empty(self):
        return self.size == 0


# ================================================
#   EJERCICIO 2 – BALANCEADOR DE CARGA
# ================================================

class Servidor:
    def __init__(self, id, capacidad, estado="activo"):
        self.id = id
        self.capacidad = capacidad
        self.carga = 0
        self.estado = estado  

    def __lt__(self, other):
        return self.carga < other.carga

    def __repr__(self):
        return f"{self.id}: {self.carga}/{self.capacidad}  Estado: {self.estado}"


class BalanceadorCarga:
    def __init__(self):
        self.heap = MinHeap()

    def agregar_servidor(self, id, capacidad):
        self.heap.insert(Servidor(id, capacidad))

    def asignar_solicitud(self):
        if self.heap.is_empty():
            print("No hay servidores disponibles.")
            return

        servidor = self.heap.delete_min()

        if servidor.estado == "inactivo":
            print(f"Servidor {servidor.id} está inactivo. No recibe solicitudes.")
            self.heap.insert(servidor)
            return

        servidor.carga += 1
        self.heap.insert(servidor)

    def completar_solicitud(self, servidor_id):
        for i in range(self.heap.size):
            if self.heap.heap[i].id == servidor_id:
                if self.heap.heap[i].carga > 0:
                    self.heap.heap[i].carga -= 1
                break

        self.heap.buildHeap()

    def mostrar_estado_cluster(self):
        print("\n========= ESTADO FINAL DEL CLUSTER =========")
        for servidor in self.heap.heap:
            print(servidor)
        print("=============================================")


# ===========================
# PRUEBA DEL EJERCICIO 2
# ===========================

print("\n========= EJERCICIO 2 – BALANCEADOR DE CARGA =========")

bc = BalanceadorCarga()


bc.agregar_servidor("A", 100)
bc.agregar_servidor("B", 150)
bc.agregar_servidor("C", 80)


for _ in range(25):
    bc.asignar_solicitud()

for _ in range(5):
    bc.completar_solicitud("A")

for _ in range(10):
    bc.asignar_solicitud()

#
bc.mostrar_estado_cluster()
