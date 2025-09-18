class Programa:
    __Nombre:str
    __Codigo:str
    __Duracion:int
    
    def __init__(self, nom, cod, duracion):
        self.__Nombre = nom
        self.__Codigo = cod
        self.__Duracion = duracion
        
    def getNombre(self):
        return self.__Nombre
    
    def getCodigo(self):    
        return self.__Codigo
    
    def getDuracion(self):
        return self.__Duracion
    
    