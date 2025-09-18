from manejadorHotel import GestorHotel

def menu():
    op= input('''Ingrese una opcion:
              a) Agregar habitaciones al hotel.
              b) Reservar una habitación.
              c) Liberar una habitación.
              d) Dado un tipo de habitación(sencilla, doble, suite), mostrar número y piso de las habitaciones de ese tipo.
              e) Mostrar la cantidad de habitaciones libres por piso.
              f) Para cada tipo de habitación mostrar el detalle asociado.
              g) Salir.
              Su opcion: ''')
    while op != 'g':
        if op == 'a':
            nombre=input("Ingrese el nombre del hotel al que desea agregar la habitacion: ")
            num=int(input("Ingrese el numero de la habitacion: "))
            piso=int(input("Ingrese el piso de la habitacion: "))
            tipo=input("Ingrese el tipo de la habitacion (sencilla, doble, suite): ")
            precio=float(input("Ingrese el precio por noche: "))
            disponible=bool(input("Ingrese si la habitacion esta disponible (True/False): "))
            GH.AgregarUnaHabitacion(nombre, num, piso, tipo, precio, disponible)
        elif op == 'b': 
            nom=input("Ingrese el nombre del hotel en el cual desea reservar una habitacion: ")
            num=int(input("Ingrese el numero de habitacion que desea reservar:"))
            GH.ReservarHabitacion(nom, num)
        elif op == 'c':
            nom=input("Ingrese el nombre del hotel en el cual se liberara la habitacion: ")
            num=int(input("Ingrese el numero de la habitacion que desea liberar: "))
            GH.LiberarHabitacion(nom, num)
        elif op== 'd':
            tipo=input("Ingrese el tipo de habitacion (sencilla, doble, suite) para ver su informacion: ")
            GH.MostrarTipoH(tipo)
        elif op == 'e':
            GH.MostrarHabitacionesLibres()
        elif op == 'f':
            GH.MostrarDetalles()
        else:
            print ("Opcion incorrecta")
        op= input('''Ingrese una opcion:
              a) Agregar habitaciones al hotel.
              b) Reservar una habitación.
              c) Liberar una habitación.
              d) Dado un tipo de habitación(sencilla, doble, suite), mostrar número y piso de las habitaciones de ese tipo.
              e) Mostrar la cantidad de habitaciones libres por piso.
              f) Para cada tipo de habitación mostrar el detalle asociado
              g) Salir
              Su opcion: ''')
        
if __name__ == "__main__":
    GH=GestorHotel()
    GH.CargarHoteles()
    #GH.Mostrar()         
    menu()