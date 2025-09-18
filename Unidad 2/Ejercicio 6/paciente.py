class Paciente:
    __DNI:int
    __Nombre:str
    __UnidadServicio:str
    
    def __init__(self, dni, nom, unidadS):
        self.__DNI=dni
        self.__Nombre=nom
        self.__UnidadServicio=unidadS
        
    """def MostrarPrueba (self):
        print (self.__DNI, self.__Nombre, self.__UnidadServicio)"""
        
    def getDNI(self):
        return self.__DNI
    
    def getNombre(self):
        return self.__Nombre
    
    def getUnidadServicio(self):
        return self.__UnidadServicio
    
    def __lt__ (self, otro):
        return (self.__UnidadServicio, self.__Nombre) < (otro.getUnidadServicio(), otro.getNombre())
    
    