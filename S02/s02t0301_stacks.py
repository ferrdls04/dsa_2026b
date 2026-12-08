#Importar el elemento nodo
from s02t0201_Linked_list import Node

#Empezar la definicion de stack
class Stack:
    #Constructor
    def __init__(self):
        self.tope = None
        self.size = 0

    #Verifica si esta vacia
    # #Si el stack esta vacio debe retornar verdadero 
    def is_empty(self):
        return self.size == 0

    #Metodo Push
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.tope
        self.tope = new_node
        self.size += 1

    #Metodo Pop
    def pop(self):
        #Si esta vacio el stack
        if self.is_empty():
            return None
        #Tomo la referencia del tope
        popped_value = self.tope.data
        self.tope = self.tope.next
        self.size -= 1
        return popped_value

    #Peak()
    #La operacion peak nos permite
    #Inpeccionsar el elemento del top 
    #Sin retirarlo
    def peak(self):
        if self.is_empty():
            return None
        return self.tope.data

    #Borrando de la pila
    def clear(self):
        self.tope = None
        self.size = 0

    #Retorna e tamano de la pila
    def get_size(self):
        return self.size

    #Imprima el stsck
    def print_stack(self):
        current = self.tope
        stack_values = []
        while current:
            stack_values.append(current.data)
            current = current.next
        print(stack_values)


#Crear una funcion principal
def main():
    #Creo el stack
    book_stack = Stack()
    #Agregar
    book_stack.push("Investor Coach")
    book_stack.push("Vivir de las Fibras")
    book_stack.push("Pequeño Cerdo Capitalista")
    book_stack.push("Money Coach")
    book_stack.push("Padre Rico Padre Pobre")


    #Orden para leer los libros 
    print("Para volverte un maestro")
    print("de las finanzas persnales")
    print("debes leer los siguientes libros en el siguiente orden:")
    while not book_stack.is_empty():
        print(book_stack.pop())


#
if __name__ == "__main__":
    main()