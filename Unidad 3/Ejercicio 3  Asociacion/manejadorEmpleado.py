from empleado import Empleado
import csv

class ManejadorEmpleado:
    __ListaEmpleados:list
    
    def __init__(self):
        self.__ListaEmpleados = []
        
    def AgregarEmpleado(self, unE):
        self.__ListaEmpleados.append(unE)
        
    def CargarEmpleados(self):
        archivo=open("empleados.csv")
        reader = csv.reader(archivo, delimiter=',')
        next(reader)
        for empleado in reader:
           unE = Empleado(empleado[0], empleado[1], int(empleado[2]))
           self.AgregarEmpleado(unE)
        archivo.close()
        
    
    def BuscarEmpleado (self, nom):
        i=0
        bandera=True
        obj=None
        while i < self.__ListaEmpleados and bandera:
            if self.__ListaEmpleados[i].getNombre() == nom:
                bandera=False
            else:
                i+=1
        if bandera == False:
            obj=self.__ListaEmpleados[i]
            
        return obj
