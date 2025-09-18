class Controlador:
    __tarjetas:list
    
    def __init__ (self):
        self.__tarjetas=[]
        
    #Incio 1
    def AgregarTarjeta(self, tarjetaSube):
        self.__tarjetas.append(tarjetaSube)
        
    def Mostrar(self):
        for tarjeta in self.__tarjetas:
            print (tarjeta)
            
    def MostrarNegativas (self):
        for tarjeta in self.__tarjetas:
            if tarjeta.ConsultarSaldo() < 0:
                print (tarjeta.getNumero())
                
    #Inciso 3 ejercicio 2
    def BuscarTarjeta (self, nro):
        i=0
        bandera=False
        while (i < len(self.__tarjetas) and bandera==False):
            if self.__tarjetas[i].getNumero() == nro:
                print ("El saldo de la tarjeta {} es: ${}".format(nro, self.__tarjetas[i].ConsultarSaldo()))
                bandera=True
            else: ...
            
            if not bandera:
                print("La tarjeta {} no a sido encontrada".format(nro))
                
                