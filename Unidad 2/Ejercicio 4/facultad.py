class Facultad:
    __Codigo:int
    __Nombre:str
    __Direccion:str
    __Localidad:str
    __Telefono:int
    
    def __init__(self, cod, nom, direc, local, tel):
        self.__Codigo=cod
        self.__Nombre=nom
        self.__Direccion=direc
        self.__Localidad=local
        self.__Telefono=tel
        
    def getCodFacultad(self):
        return self.__Codigo
    
    def getNombre(self):
        return self.__Nombre
    
    def getDireccion(self):
        return self.__Direccion
        
    def getLocalidad(self):
        return self.__Localidad
    
    def getTelefono(self):
        return self.__Telefono
    
   