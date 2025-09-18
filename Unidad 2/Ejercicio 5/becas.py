class Beca: #item 1.1 incio
    __idbeca: int
    __tipo: str
    __importe: float

    def __init__(self, IDBECA, TIPO, IMPORTE):
        self.__idbeca = IDBECA
        self.__tipo = TIPO
        self.__importe = IMPORTE
    
    def getIdBeca(self):
        return self.__idbeca
    def getTipo(self):
        return self.__tipo
    def getImporte(self):
        return self.__importe

    def setIdBeca(self, xidbeca):
        self.__idbeca = xidbeca
    def setTipo(self, xtipo):
        self.__tipo = xtipo
    def setImporte(self, ximporte):
        self.__importe = ximporte #item 1.1 fin