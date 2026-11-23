# Importando clase Node
from s02t0201_Linked_list import Node
#1 Creo funcion principal 
def main():

 # 2 Coloco el codigo ejecutable
 test_node = Node("Prueba")
 print(f"Valor del Nodo:{test_node.data}")

# Evaluo el valor de __name__
if __name__ == "__main__":
  main()