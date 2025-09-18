from tarjetasube import TarjetaSube
from controlador import Controlador

def Test():
    lista=Controlador()
    
    for i in range(3):
        numero=int(input("Ingrese el numero de la tarjeta SUBE: \n"))
        saldo=float(input("Ingrese el saldo de la tarjeta: \n"))
        
        tarjeta=TarjetaSube(numero,saldo)
        print (tarjeta)
        
        #Inciso 1 punto 2
        lista.AgregarTarjeta(tarjeta)
        lista.Mostrar
        
        #Inciso 2 punto 2
        lista.MostrarNegativas
        
        #Inciso 3 ejercicio 2
        nro=int(input("Ingrese el numero de la tarjeta a buscar: \n"))
        lista.BuscarTarjeta(nro)
        
        #Metodo cargar saldo
        importe=float(input("Ingrese el saldo a cargar en la tarjeta: \n"))
        tarjeta.CargarSaldo(importe)
        print ("El saldo actual de la tarjeta {} es: ${}".format(numero, tarjeta.ConsultarSaldo()))
        
        #Metodo pagar pasaje 
        pasaje=float(input("Ingrese el monto del pasaje: \n"))
        aux=tarjeta.PagarPasaje(pasaje)
        if aux < 0:
            print("Saldo insuficiente =(")
        else:
            print ("El saldo actual de la tarjeta {} es: ${}".format(numero, tarjeta.ConsultarSaldo()))
        
    