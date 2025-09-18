import abc
from abc import ABC

class Vehiculo (ABC):
    __Tipo: str
    __Patente: str
    __CantidadPasajeros: int 
    __KmRecorrer: float
    
    def __init__(self, tipo, pat, cantP, km):
        self.__Tipo = tipo
        self.__Patente = pat
        self.__CantidadPasajeros = cantP
        self.__KmRecorrer = km
        
    def getTipo (self):
        return self.__Tipo
    
    def getPatente (self):
        return self.__Patente
    
    def getCantidadPasajeros (self):
        return self.__CantidadPasajeros
    
    def getKm(self):
        return self.__KmRecorrer
    
    @abc.abstractmethod
    def CalculoConsumo (self):
        pass
        