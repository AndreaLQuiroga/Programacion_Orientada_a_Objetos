class Empleados:
    __NyA:str 
    __IdEmpleado:int
    __Puesto:str
    
    def __init__(self, NyA, id, puesto):
        self.__NyA = NyA
        self.__IdEmpleado = id
        self.__Puesto = puesto
        
    def getNyA(self):
        return self.__NyA
    
    def getIdEmpleado(self):
        return self.__IdEmpleado
    
    def getPuesto(self):
        return self.__Puesto
    
    