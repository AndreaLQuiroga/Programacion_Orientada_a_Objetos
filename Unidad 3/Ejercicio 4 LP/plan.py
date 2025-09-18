import abc
from abc import ABC

class Plan(ABC):
    __TipoPlan:set
    __NombreCompañia:str
    __DuracionPlan:int
    __CoberturaGeografica:str
    __PrecioBase:int
    
    def __init__(self, plan, nom, dur, cober, precio):
        self.__TipoPlan = plan
        self.__NombreCompañia = nom
        self.__DuracionPlan = dur
        self.__CoberturaGeografica = cober
        self.__PrecioBase = precio
        
    @abc.abstractmethod
    def ImporteFinal(self):
        pass
        
    def MostrarDatos(self):
        print("Tipo de plan: {}, Compañía: {}, Duración: {} meses, Cobertura: {}, Importe final: {}".format(self.getTipoPlan(), self.getNombreCompañia(), self.getDuracionPlan(), self.getCoberturaGeografica(), self.ImporteFinal()))

    def getTipoPlan(self):
        return self.__TipoPlan
    
    def getNombreCompañia(self):
        return self.__NombreCompañia
    
    def getDuracionPlan(self):
        return self.__DuracionPlan  
    
    def getCoberturaGeografica(self):
        return self.__CoberturaGeografica

    def getPrecioBase(self):
        return self.__PrecioBase
    
    
