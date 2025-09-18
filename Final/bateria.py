class Bateria ():
    __Patente: str 
    __Marca = "CATL"
    __CapacidadCarga: int
    __CapacidadActual: int
    
    def __init__ (self, pat, capC, capA):
        self.__Patente = pat
        self.__CapacidadCarga = capC
        self.__CapacidadActual = capA
        
    def getPatente (self):
        return self.__Patente
    
    def getCapacidadCarga (self):
        return self.__CapacidadCarga 
    
    def getCapacidadActual (self):
        return self.__CapacidadActual
    
    def EnergiaDisponible (self):
        p = (self.__CapacidadCarga - self.__CapacidadActual) / 10
        return p
    

    