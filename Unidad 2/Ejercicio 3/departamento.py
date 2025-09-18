class Departamento:
    __Identificador:int
    __Nombre:str
    
    def __init__ (self, id, nom):
        self.__Identificador=id
        self.__Nombre=nom
        
    def getNombre(self):
        return self.__Nombre
        
    def getId (self):
        return self.__Identificador
        
    