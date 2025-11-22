# ================================================
#   CLASE MIN HEAP  (OBLIGATORIO PARA ESTE EJERCICIO)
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
    def has_parent(self, i): return self.parent(i) >= 0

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
        while self.has_parent(i) and self.heap[self.parent(i)] > self.heap[i]:
            p = self.parent(i)
            self.heap[i], self.heap[p] = self.heap[p], self.heap[i]
            i = p

    def insert(self, value):
        self.heap.append(value)
        self.size += 1
        self.percolate_up(self.size - 1)

    def delete_min(self):
        if self.size == 0:
            raise IndexError("Heap vacío")

        min_value = self.heap[0]
        self.heap[0] = self.heap[self.size - 1]
        self.heap.pop()
        self.size -= 1

        if self.size > 0:
            self.percolate_down(0)

        return min_value

    def is_empty(self):
        return self.size == 0

    def buildHeap(self):
        for i in range(self.size // 2, -1, -1):
            self.percolate_down(i)

# ==================================================
#   EJERCICIO 3 – GESTOR DE TAREAS POR DEADLINE
# ==================================================

class Tarea:
    def __init__(self, id, nombre, proyecto, dias_deadline, prioridad, horas):
        self.id = id
        self.nombre = nombre
        self.proyecto = proyecto
        self.dias = dias_deadline
        self.prioridad = prioridad  
        self.horas = horas

    def __lt__(self, other):
   
        if self.dias == other.dias:
            return self.prioridad < other.prioridad
        return self.dias < other.dias

    def __repr__(self):
        return f"{self.nombre} ({self.dias} días, prio {self.prioridad}, {self.horas}h)"


class GestorTareas:
    def __init__(self):
        self.heap = MinHeap()

  
    def agregar_tarea(self, id, nombre, proyecto, dias_deadline, prioridad, horas):
        tarea = Tarea(id, nombre, proyecto, dias_deadline, prioridad, horas)
        self.heap.insert(tarea)


    def agregar_lote_tareas(self, lista):
        self.heap.heap = lista
        self.heap.size = len(lista)
        self.heap.buildHeap() 

   
    def procesar_todas_tareas(self):
        orden = []
        total_horas = 0
        while not self.heap.is_empty():
            tarea = self.heap.delete_min()
            orden.append(tarea)
            total_horas += tarea.horas
        return orden, total_horas

    def mostrar_plan_ejecucion(self):
        print("\n--- HEAP ACTUAL (PLAN DE EJECUCIÓN) ---")
        for t in self.heap.heap:
            print(t)
        print("-----------------------------------------")


# ==================================================
#   PRUEBA EXACTA PEDIDA EN EL ENUNCIADO
# ==================================================

print("\n========= EJERCICIO 3 – GESTOR DE TAREAS =========")

lista_tareas = [
    Tarea(1, "Diseño UI", "Alpha", 5, 2, 8),
    Tarea(2, "Testing QA", "Beta", 2, 1, 4),
    Tarea(3, "Documentación", "Alpha", 7, 3, 6),
    Tarea(4, "Bug crítico", "Gamma", 1, 1, 3),
    Tarea(5, "Refactoring", "Beta", 5, 2, 10),
    Tarea(6, "Deploy producción", "Alpha", 2, 1, 2)
]

gestor = GestorTareas()
gestor.agregar_lote_tareas(lista_tareas)


gestor.mostrar_plan_ejecucion()


orden, total = gestor.procesar_todas_tareas()

print("\n--- ORDEN RECOMENDADO DE EJECUCIÓN (HEAPSORT) ---")
for t in orden:
    print(t)

print("\nTiempo total de ejecución:", total, "horas")
