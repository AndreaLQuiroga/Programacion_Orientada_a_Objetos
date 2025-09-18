class TarjetaSube:
    __saldo:float
    __numero:int
    
    def __init__ (self, num, saldo):
        self.__numero=num
        self.__saldo=saldo
        
    def getNumero(self):
        return self.__numero     
    
    def __str__(self):            #sirve para devolver una cadena del estado de los objetos
        return "Numero:{} \nSaldo:${}" .format(self.__numero, self.__saldo)
        
    def ConsultarSaldo(self):
        return self.__saldo   
        
    def CargarSaldo(self, imp):
        if (imp > 0):
            self.__saldo += imp
    
    def PagarPasaje(self, pasaje):
        if (self.__saldo >= pasaje):
            self.__saldo -= pasaje
        else:
            aux=-1
            return aux       
    

    
    
    
    