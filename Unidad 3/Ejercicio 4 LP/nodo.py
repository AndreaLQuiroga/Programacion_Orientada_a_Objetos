from plan import Plan

class Nodo:
    __Plan: Plan
    __siguiente: object
    
    def __init__ (self, plan):
        self.__Plan = plan
        self.__siguiente = None
        
    def getPlan(self):
        return self.__Plan
    
    def getSiguiente(self):
        return self.__siguiente
    
    def setSiguiente(self, siguiente):
        self.__siguiente = siguiente