from vehiculos import Vehiculo
from bateria import Bateria

class Electrico (Vehiculo):
    __Autonomia: int 
    __Baterias : list
    __Eficiencia: float
    
    def __init__ (self, pat, capP, km, auto, efi):
        super().__init__(pat, capP, km)
        self.__Autonomia = auto
        self.__Baterias = []
        self.__Eficiencia = efi
        
    def getAutonomia (self):
        return self.__Autonomia
    
    def getEficiencia (self):
        return self.__Eficiencia
    
    def CalculoConsumo(self):
        consumo = self.getKm() * self.__Eficiencia
        return consumo 
    
    def AgregarBateria (self, pat, capC, carga):
        unaB = Bateria (pat, capC, carga)
        self.__Baterias.append(unaB)
        
    def MostrarBaterias (self):
        for bateria in self.__Baterias:
            print (f"Patente: {bateria.getPatente()}, Capacidad de carga: {bateria.getCapacidadCarga()}, Capacidad actual: {bateria.getCapacidadActual()}") 
            
        