class Carrera:
    __Codigo:int
    __Nombre:str
    __Titulo:str
    __Duracion:str
    __Nivel:str
    __CodigoDeFacultad:int
    
    def __init__(self, codC, nom, titulo, dura, nivel, codF):
        self.__Codigo=codC
        self.__Nombre=nom
        self.__Titulo=titulo
        self.__Duracion=dura
        self.__Nivel=nivel
        self.__CodigoDeFacultad=codF
        
    def getCodCarrera(self):
        return self.__Codigo
    
    def getNombre(self):
        return self.__Nombre
    
    def getTitulo(self):
        return self.__Titulo
    
    def getDuracion(self):
        return self.__Duracion
    
    def getNivel(self):
        return self.__Nivel
    
    def getCodFacultad(self):
        return self.__CodigoDeFacultad
   
    
    
    