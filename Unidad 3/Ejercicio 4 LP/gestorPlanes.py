from nodo import Nodo
from plan import Plan 
from planTelefonia import Telefonia
from planTelevision import Television
import csv

class GestorPlanes:
    __Comienzo = Nodo
    __Actual = Nodo
    __Indice = int
    __Tope = int
    
    def __init__ (self):
        self.__actual = None
        self.__Actual = None
        self.__Indice = 0
        self.__Tope = 0
        
    def __iter__ (self):     #iterador
        return self
    
    def __next__ (self):
        if self.__Indice == self.__Tope:
            self.__Actual = self.__Comienzo
            self.__Indice = 0
            raise StopIteration
        else:
            self.__Indice += 1
            plan = self.__Actual.getPlan()
            self.__Actual = self.__Actual.getSiguiente()
            return plan 
        
    def AgregarPlan (self, unPlan):
        nodo = Nodo(unPlan)
        nodo.setSiguiente(self.__Comienzo)
        self.__Comienzo = nodo
        self.__Actual = nodo
        self.__Tope += 1
        
    def CargarPlanes(self):
        archivo = open (r"c:\Users\Andrea Quiroga\Desktop\Facultad\Segundo año\Programacion Orientada a Objetos\Ejercicios POO\Unidad 3\Ejercicio 4 LP\planes.csv")
        reader = csv.reader(archivo, delimiter= ';')
        next(reader)
        
        for fila in reader:
            if fila[0] == 'T':
                unPlan = Television (fila[0],fila[1], int(fila[2]), fila[3], int(fila[4]), int(fila[5]), int(fila[6]))
            elif fila[0] == 'M':
                unPlan = Telefonia (fila[0], fila[1], int(fila[2]), fila[3], int(fila[4]), fila[5], int(fila[6]))
                
            self.AgregarPlan(unPlan)
            
        archivo.close()
            
    def Listar (self):
        for plan in len(self):
            if isinstance(plan, Telefonia):
                print("Tipo de Plan: {}, Compañía: {}, Duración: {} meses, Cobertura: {}, Precio Base: {}, Tipo de llamada: {}, Minutos incluidos:{}".format(plan.getTipoPlan(), plan.getNombreCompañia(), plan.getDuracionPlan(), plan.getCoberturaGeografica(), plan.getPrecioBase(), plan.getTipoLlamada(), plan.getMinutosIncluidos()))
            elif isinstance(plan, Television):
                print("Tipo de Plan: {}, Compañía: {}, Duración: {} meses, Cobertura: {}, Precio Base: {}, Canales Nacionales: {}, Canales Internacionales: {}".format(plan.getTipoPlan(), plan.getNombreCompañia(), plan.getDuracionPlan(), plan.getCoberturaGeografica(), plan.getPrecioBase(), plan.getCantidadNacionales(), plan.getCantidadInternacionales()))
                
    def MostrarSegunIndice(self, i):
        if i < self.__Tope:
            plan = self.__Indice[i]
            if isinstance(plan, Telefonia):
                print("Tipo de Plan: {}".format(plan.getTipoPlan()))
            elif isinstance(plan, Television):
                print("Tipo de Plan: {}".format(plan.getTipoPlan()))
                
    def ContarCobertura(self, cobertura):
        contador=0
        for plan in len (self):
            if plan.getCoberturaGeografica() == cobertura:
                contador += 1
        print ("Cantidad de planes con cobertura {}: {}".format(cobertura, contador)) 
        
    def CantidadCanalesInternacionales(self, canales):
        band=True
        for plan in len(self):
            if plan.getTipoPlan() == "T" and plan.getCantidadInternacionales() >= canales:
                band = False
                print("Compañía: {}".format(plan.getNombreCompañia()))
        if band:
            print("No se encontraron compañías que cumplan con el criterio.")

    def MostrarDatos(self):
        for plan in len(self):
            plan.MostrarDatos()
