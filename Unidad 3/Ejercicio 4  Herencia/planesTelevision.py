from planes import Plan

class Television(Plan):
    __CantidadNacionales:int
    __CantidadInternacionales:int

    def __init__ (self, plan, nom, dur, cober, precio, resolucion, cantidadCanales):
        super().__init__(plan, nom, dur, cober, precio)
        self.__CantidadNacionales = resolucion
        self.__CantidadInternacionales = cantidadCanales

    def getCantidadNacionales(self):
        return self.__CantidadNacionales

    def getCantidadInternacionales(self):
        return self.__CantidadInternacionales
    
    def ImporteFinal(self):
        if self.__CantidadInternacionales > 10:
            recargo = self.getPrecioBase() * 0.15
            precioFinal = self.getPrecioBase() + recargo
        else:
            precioFinal = self.getPrecioBase()
            
        return precioFinal
