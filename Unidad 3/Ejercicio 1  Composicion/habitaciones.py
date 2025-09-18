class Habitaciones:
    __Numero:int
    __Piso:int
    __Tipo:str
    __PrecioNoche:float
    __Disponibilidad:bool
    
    def __init__(self, numL, piso, tipo, precioN, disponible):
        self.__Numero = numL
        self.__Piso = piso
        self.__Tipo = tipo
        self.__PrecioNoche = precioN
        self.__Disponibilidad = disponible
        
    '''def __lt__ (self, otro):
        return (self.__Tipo < otro.getTipo())'''
        
    def getNumero(self):
        return self.__Numero
    
    def getPiso(self):
        return self.__Piso
        
    def getTipo(self):
       return self.__Tipo
        
    def getPrecioNoche(self):
        return self.__PrecioNoche
    
    def getDisponibilidad(self):
        return self.__Disponibilidad
    
    def setDisponibilidad(self, disponible):
        self.__Disponibilidad = bool(disponible)