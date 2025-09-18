from vehiculoElectrico import Electrico
from vehiculoTradicional import Colectivo
from vehiculos import Vehiculo
from nodo import Nodo
from bateria import Bateria
import csv 

class GestorVehiculos ():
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
            vehiculo = self.__Actual.getVehiculo()
            self.__Actual = self.__Actual.getSiguiente()
            return vehiculo 
        
    def AgregarVehiculo (self, unV):
        nodo = Nodo(unV)
        nodo.setSiguiente(self.__Comienzo)
        self.__Comienzo = nodo
        self.__Actual = nodo
        self.__Tope += 1
        
    def CargarVehiculos (self):
        archivo1 = open ("Vehiculos.csv")
        reader1 = csv.reader (archivo1, delimiter = ';')
        next (reader1)
        
        for fila in reader1:
            if fila[0] == 'C':
                unV = Vehiculo(fila[0], fila[1], int(fila[2]), float(fila[3]), fila[4], fila[5], int(fila[6]))
                self.AgregarVehiculo(unV)
                
            elif fila[0] == 'E':
                    unV = Vehiculo(fila[0], fila[1], int(fila[2]), float(fila[3]))
                    self.AgregarVehiculo(unV)
                    
                    archivo2 = open ("Baterias.csv")
                    reader2 = csv.reader (archivo2, delimiter = ';')
                    next (reader2) 
                    
                    for bateria in reader2:
                        patente = bateria[0]
                        capC = int(bateria[1])
                        capA = int(bateria[2])
                        bandera = False
                        aux = self.__Comienzo
                        while bandera and aux is not None:
                            if aux.getVehiculo().getPatente() == patente:
                                bandera = True
                                unV.AgregarBateria(patente, capC, capA)
                            else:
                                aux = aux.getSiguiente()
                    
                    archivo2.close()
        archivo1.close()                
                        
    def MostrarParaProbarCarga (self):
        for vehiculos in self:
            if isinstance(vehiculos, Electrico):
                print(f"Tipo: {vehiculos.getTipo()}, Patente: {vehiculos.getPatente()}, Cantidad de pasajeros: {vehiculos.getCantidadPasajeros()}, Km a recorrer:{vehiculos.getKm}, Autonomia: {vehiculos.getAutonomia()}, Eficiencia: {vehiculos.getEficiencia}")
                vehiculos.MostrarBaterias()
            elif isinstance(vehiculos, Colectivo):
                print(f"Tipo: {vehiculos.getTipo()}, Patente: {vehiculos.getPatente()}, Cantidad de pasajeros: {vehiculos.getCantidadPasajeros()}, Km a recorrer:{vehiculos.getKm}, Nombre de la empresa: {vehiculos.getNombreEmpresa()}, Capacidad de combustible: {vehiculos.getCapacidadCombustible()}, Tipo de combustible: {vehiculos.getTipoCombustible()}")


                                   