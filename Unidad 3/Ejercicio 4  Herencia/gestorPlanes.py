from planesTelefonia import Telefonia
from planesTelevision import Television
import csv

class GestorPlan():
    __ListaPlanes:list
    
    def __init__(self):
        self.__ListaPlanes = []
        
    def AgregarPlan(self, plan):
        self.__ListaPlanes.append(plan)
        
    def CargarPlanes (self):
        archivo=open("planes.csv")
        reader=csv.reader(archivo, delimiter=";")
        next(reader)
        
        for fila in reader:
            if fila[0] == "M":
                plan = Telefonia(fila[0], fila[1], int(fila[2]), fila[3], int(fila[4]), fila[5], int(fila[6]))
            elif fila[0] == "T":
                plan = Television(fila[0], fila[1], int(fila[2]), fila[3], int(fila[4]), int(fila[5]), int(fila[6]))
            self.AgregarPlan(plan)
        archivo.close()
        
    def MostrarPlanes(self):
        for plan in self.__ListaPlanes:
            if isinstance(plan, Telefonia):
                print("Tipo de Plan: {}, Compañía: {}, Duración: {} meses, Cobertura: {}\n Precio Base: {}\n Tipo de llamada: {}\n Minutos incluidos:{}\n".format(plan.getTipoPlan(), plan.getNombreCompañia(), plan.getDuracionPlan(), plan.getCoberturaGeografica(), plan.getPrecioBase(), plan.getTipoLlamada(), plan.getMinutosIncluidos()))
            elif isinstance(plan, Television):
                print("Tipo de Plan: {}, Compañía: {}, Duración: {} meses, Cobertura: {}\n Precio Base: {}\n Canales Nacionales: {}\n Canales Internacionales: {}\n".format(plan.getTipoPlan(), plan.getNombreCompañia(), plan.getDuracionPlan(), plan.getCoberturaGeografica(), plan.getPrecioBase(), plan.getCantidadNacionales(), plan.getCantidadInternacionales()))
                
    def MostrarSegunIndice(self, i):
        if i < len(self.__ListaPlanes):
            plan = self.__ListaPlanes[i]
            if isinstance(plan, Telefonia):
                print("Tipo de Plan: {}".format(plan.getTipoPlan()))
            elif isinstance(plan, Television):
                print("Tipo de Plan: {}".format(plan.getTipoPlan()))
                
    def ContarCobertura(self, cobertura):
        contador=0
        for plan in self.__ListaPlanes:
            if plan.getCoberturaGeografica() == cobertura:
                contador += 1
        print ("Cantidad de planes con cobertura {}: {}".format(cobertura, contador)) 
        
    def CantidadCanalesInternacionales(self, canales):
        band=True
        for plan in self.__ListaPlanes:
            if plan.getTipoPlan() == "T" and plan.getCantidadInternacionales() >= canales:
                band = False
                print("Compañía: {}".format(plan.getNombreCompañia()))
        if band:
            print("No se encontraron compañías que cumplan con el criterio.")

    def MostrarDatos(self):
        for plan in self.__ListaPlanes:
            plan.mostrarDatos()