class Matricula:
    __Fecha:str 
    __Empleado:object
    __Programa:object
    
    def __init__ (self, fecha, empleados, programa):
        self.__Fecha = fecha
        self.__Empleado = empleados
        self.__Programa = programa
        
    def getFecha(self):
        return self.__Fecha
    
    def getEmpleados(self):
        return self.__Empleado
    
    def getProgramas(self):
        return self.__Programa
    
    