from planes import Plan

class Telefonia(Plan):
    __TipoLlamada:str
    __MinutosIncluidos:int
    
    def __init__ (self, plan, nom, dur, cober, precio, tipoLlamada, MinutosIncluidos):
        super().__init__(plan, nom, dur, cober, precio)
        self.__TipoLlamada = tipoLlamada
        self.__MinutosIncluidos = MinutosIncluidos

    def getTipoLlamada(self):
        return self.__TipoLlamada

    def getMinutosIncluidos(self):
        return self.__MinutosIncluidos

    def ImporteFinal(self):
        if self.__TipoLlamada == "Regional":
            precioFinal = self.getPrecioBase() * 0.925

        elif self.__TipoLlamada == "Nacional":
            precioFinal = self.getPrecioBase()
              
        elif "Internacional" in self.__TipoLlamada:
            recargo = self.getPrecioBase() * 0.20
            precioFinal = self.getPrecioBase() + recargo
            
        else:
            precioFinal = self.getPrecioBase()
            
        return precioFinal

            