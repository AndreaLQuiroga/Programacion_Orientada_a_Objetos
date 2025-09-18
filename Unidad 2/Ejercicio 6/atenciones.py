class Atenciones:
    __DNI:int
    __FechaA:str
    __Importe:float
    
    def __init__(self, dni, fecha, imp):
        self.__DNI=dni
        self.__FechaA=fecha
        self.__Importe= imp
        
    """def MostrarPrueba (self):
        print (self.__DNI, self.__FechaA, self.__Importe)"""
        
    def getDNI(self):
        return self.__DNI
    
    def getFecha(self):
        return self.__FechaA
    
    def getImporte(self):
        return self.__Importe
    
    