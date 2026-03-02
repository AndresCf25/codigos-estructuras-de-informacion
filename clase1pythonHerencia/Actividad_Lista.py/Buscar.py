class Nodo:
    def __init__(self,dato):
        self.dato=dato
        self.siguiente=None
        self.anterior=None

class Lista:
    def __init__(self):
        self.cabeza=None
        self.cola=None
    
    def adicionar(self,dato):
        nuevo=Nodo(dato)
        if self.cabeza==None:
            self.cabeza=nuevo
            self.cola=nuevo
        else:
            self.cola.siguiente=nuevo
            nuevo.anterior=self.cola
            self.cola=nuevo

    def mostrarAdelante(self):
        actual=self.cabeza
        while actual:
            print(actual.dato)
            actual=actual.siguiente

    def mostrarAtras(self):
        actual=self.cola
        while actual:
            print(actual.dato)
            actual=actual.anterior

    #  MÉTODO NUEVO
    def buscar(self,dato_buscar):
        actual=self.cabeza
        encontrado=False
        posicion=1
        
        while actual:
            if actual.dato==dato_buscar:
                print("Dato encontrado en la posicion:",posicion)
                encontrado=True
                break
            actual=actual.siguiente
            posicion+=1
        
        if encontrado==False:
            print("Dato no encontrado")

# ------------------------
# Programa principal

listado=Lista()
listado.adicionar(24)
listado.adicionar(11)
listado.adicionar(2)
listado.adicionar(9)

listado.mostrarAdelante()
print("-"*50)
listado.mostrarAtras()
print("-"*50)

dato=int(input("Ingrese el dato que desea buscar: "))
listado.buscar(dato)