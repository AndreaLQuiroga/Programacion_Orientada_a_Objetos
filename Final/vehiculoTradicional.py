from vehiculos import Vehiculo

class Colectivo (Vehiculo):
    __NombreEmpresa: str
    __CapacidadCombustible: int
    __TipoCombustible: str
    
    def __init__ (self, pat, capP, km, nomE, capC, tipoC):  
        super().__init__(self, pat, capP, km)
        self.__NombreEmpresa = nomE
        self.__CapacidadCombustible = capC
        self.__TipoCombustible = tipoC
        
    def getNombreEmpresa (self):
        return self.__NombreEmpresa
    
    def getCapacidadCombustible (self):
        return self.__CapacidadCombustible
    
    def getTipoCombustible (self):
        return self.__TipoCombustible
    
    def CalculoConsumo(self):
        consumo = 0
        if self.__TipoCombustible == "gasoil":
            consumo = self.getKm() * 0.2
        elif self.__TipoCombustible == "gnc":
            consumo = self.getKm() * 0.15
        return consumo 
            
            
        