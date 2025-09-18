class Beneficiario: #item 1.2 inicio
    __dni: int
    __nombre: str
    __apellido: str
    __carrera: str
    __sigla: str
    __anio: int
    __promedio: float
    __idbeca: int

    def __init__(self, DNI, NOMBRE, APELLIDO, CARRERA, SIGLA, ANIO, PROMEDIO, IDBECA):
        self.__dni = DNI
        self.__nombre = NOMBRE
        self.__apellido = APELLIDO
        self.__carrera = CARRERA
        self.__sigla = SIGLA
        self.__anio = ANIO
        self.__promedio = PROMEDIO
        self.__idbeca = IDBECA
    
    def __gt__(self, otro): #item c
        return self.__sigla > otro.getSigla()

    def getDNI(self):
        return self.__dni
    def getNombre(self):
        return self.__nombre
    def getApellido(self):
        return self.__apellido
    def getCarrera(self):
        return self.__carrera
    def getSigla(self): 
        return self.__sigla
    def getAnio(self):
        return self.__anio
    def getPromedio(self):
        return self.__promedio
    def getIdBeca(self):
        return self.__idbeca
    
    def setDNI(self, xdni):
        self.__dni = xdni
    def setNombre(self, xnombre):
        self.__nombre = xnombre
    def setApellido(self, xapellido):
        self.__apellido = xapellido
    def setCarrera(self, xcarrera):
        self.__carrera = xcarrera
    def setSigla(self, xsigla):
        self.__sigla = xsigla
    def setAnio(self, xanio):
        self.__anio = xanio
    def setPromedio(self, xpromedio):
        self.__promedio = xpromedio
    def setIdBeca(self, xidbeca):
        self.__idbeca = xidbeca #item 1.2 fin