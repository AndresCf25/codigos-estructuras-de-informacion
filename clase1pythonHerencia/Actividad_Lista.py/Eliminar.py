class Nodo:
    def __init__(self,dato):
        self.dato=dato
        self.siguiente=None

class Lista:
    def __init__(self):
        self.primero=None
            
    def adicionar(self,dato):
        nuevo=Nodo(dato)
        if self.primero==None:
            self.primero=nuevo
        else:
           actual=self.primero
           while actual.siguiente:
               actual=actual.siguiente
           actual.siguiente=nuevo
    
    def mostrar(self):
        actual=self.primero
        while actual:
            print(actual.dato)
            actual=actual.siguiente      

    #  METODO ELIMINAR
    def eliminar(self,dato_eliminar):
        actual=self.primero
        anterior=None
        encontrado=False
        
        while actual:
            if actual.dato==dato_eliminar:
                encontrado=True
                break
            anterior=actual
            actual=actual.siguiente
        
        if encontrado==False:
            print("El dato no existe en la lista")
        else:
            if anterior==None:
                self.primero=actual.siguiente
            else:
                anterior.siguiente=actual.siguiente
            print("Dato eliminado correctamente")

# ----------------------
# Programa principal

listado=Lista()
listado.adicionar(24)
listado.adicionar(11)
listado.adicionar(2)
listado.adicionar(9)

print("Lista original:")
listado.mostrar()

dato=int(input("Ingrese el dato que desea eliminar: "))
listado.eliminar(dato)

print("Lista después de eliminar:")
listado.mostrar()