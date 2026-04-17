# Clase que representa un nodo de la lista doblemente enlazada
class Nodo:
    def __init__(self, dato):
        self.dato = dato          # Valor almacenado en el nodo
        self.siguiente = None     # Puntero al nodo siguiente (derecha)
        self.anterior = None      # Puntero al nodo anterior (izquierda)


# Clase que gestiona la lista doblemente enlazada
class ListaDobleEnlazada():
    def __init__(self):
        self.primero = None   # Referencia al primer nodo (cabeza)
        self.ultimo = None    # Referencia al último nodo (cola)
        self.size = 0         # Contador de nodos en la lista

    # Retorna True si la lista no tiene ningún nodo
    def vacia(self):
        return self.primero is None

    # Inserta un nuevo nodo al final de la lista
    def agregar_final(self, dato):
        nuevo = Nodo(dato)          # Crea el nodo con el dato recibido

        if self.vacia():
            # Si la lista está vacía, el nuevo nodo es cabeza y cola a la vez
            self.primero = nuevo
            self.ultimo = nuevo
        else:
            # Enlaza el último nodo actual con el nuevo nodo
            self.ultimo.siguiente = nuevo   # El último apunta →  al nuevo
            nuevo.anterior = self.ultimo    # El nuevo apunta ← al último
            self.ultimo = nuevo             # El nuevo pasa a ser el último

        self.size += 1   # Incrementa el tamaño de la lista

    # Recorre e imprime todos los nodos de izquierda a derecha
    def recorrer_adelante(self):
        actual = self.primero   # Comienza desde la cabeza de la lista

        while actual:                    # Continúa hasta llegar al final (None)
            print(actual.dato)           # Imprime el dato del nodo actual
            actual = actual.siguiente    # Avanza al siguiente nodo

        print()   # Línea en blanco al terminar el recorrido

    def recorrer_atras(self):
        actual = self.ultimo  # Comienza desde la cabeza de la lista

        while actual:                    # Continúa hasta llegar al final (None)
            print(actual.dato)           # Imprime el dato del nodo actual
            actual = actual.anterior   # Avanza al siguiente nodo

        print()   # Línea en blanco al terminar el recorrido

    def buscar(self, dato):
     actual = self.primero  # Empezamos desde el inicio
     posicion = 0

     while actual:
        if actual.dato == dato:
            return posicion   # Se encontró el dato
        actual = actual.siguiente
        posicion += 1
     return -1 # No se encontró

    def eliminar(self, dato):
     if self.vacia():
        print("La lista está vacía")
        return False

     actual = self.primero

     while actual:
        if actual.dato == dato:

            # 🔹 Caso 1: es el único nodo
            if self.primero == self.ultimo:
                self.primero = None
                self.ultimo = None

            # 🔹 Caso 2: eliminar el primero
            elif actual == self.primero:
                self.primero = actual.siguiente
                self.primero.anterior = None

            # 🔹 Caso 3: eliminar el último
            elif actual == self.ultimo:
                self.ultimo = actual.anterior
                self.ultimo.siguiente = None

            # 🔹 Caso 4: nodo en el medio
            else:
                actual.anterior.siguiente = actual.siguiente
                actual.siguiente.anterior = actual.anterior

            self.size -= 1
            print(f"Dato {dato} eliminado correctamente")
            return True

        actual = actual.siguiente
     print("El dato no se encontró en la lista")
     return False


# ── Prueba ──────────────────────────────────────────────
lista = ListaDobleEnlazada()

lista.agregar_final(10)   # Lista: 10
lista.agregar_final(20)   # Lista: 10 ↔ 20
lista.agregar_final(30)   # Lista: 10 ↔ 20 ↔ 30

print("Recorrido Adelante")
lista.recorrer_adelante()  # Salida esperada: 10, 20, 30
#____________________recorrido hacia atras________________
print("Recorrido Atras")
lista.recorrer_atras()  # Salida esperada: 10, 20, 30

#_______________dato encontrado y no encontrado___________
dato = int(input("Ingrese un número a buscar: "))

pos = lista.buscar(dato)

if pos != -1:
    print(f"El número está en la posición {pos}")
else:
    print("El número no se encuentra en la lista")


#_______________ eliminar dato____________________________
dato = int(input("Ingrese el número a eliminar: "))

if lista.eliminar(dato):
    print(f"✅ Se eliminó {dato} correctamente")
else:
    print("❌ No se encontró el dato o la lista está vacía")