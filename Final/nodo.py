from vehiculos import Vehiculo

class Nodo:
    __Vehiculo: Vehiculo
    __siguiente: object
    
    def __init__ (self, plan):
        self.__Vehiculo = plan
        self.__siguiente = None
        
    def getVehiculo(self):
        return self.__Vehiculo
    
    def getSiguiente(self):
        return self.__siguiente
    
    def setSiguiente(self, siguiente):
        self.__siguiente = siguiente