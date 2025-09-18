from gestorPlanes import GestorPlan

def menu():
    op = input('''Seleccione una opción:
            a) Dada una posición de la lista mostrar tipo de plan
            b) Leer por teclado una cobertura geográfica y contar y mostrar la cantidad de planes que corresponden a la misma.
            c) Ingresar por teclado una cantidad de canales internacionales y mostrar el /los nombres de las compañías que ofrecen una cantidad mayor o igual a la ingresada. 
            d) Para todos los planes en la lista, mostrar: Tipo de plan, nombre de la compañía, duración del plan, cobertura geográfica e importe final.  
            e) Salir
            Ingrese su opcion: ''')
    while op != 'e':
        if op == 'a':
            i = int(input("Ingrese una posicion en la lista para ver el plan: "))
            try:
                GP.MostrarSegunIndice(i)
            except IndexError:
                print("Posición fuera de rango")

        elif op == 'b':
            cobertura = input("Ingrese una cobertura geográfica: ")
            GP.ContarCobertura(cobertura)
            
        elif op == 'c':
            canales = int(input("Ingrese una cantidad de canales internacionales: "))
            GP.CantidadCanalesInternacionales(canales)
            
        elif op == 'd':
            GP.MostrarDatos()

        else:
            print("Opción incorrecta")
        op = input('''Seleccione una opción:
            a) Dada una posición de la lista mostrar tipo de plan
            b) Leer por teclado una cobertura geográfica y contar y mostrar la cantidad de planes que corresponden a la misma.
            c) Ingresar por teclado una cantidad de canales internacionales y mostrar el /los nombres de las compañías que ofrecen una cantidad mayor o igual a la ingresada. 
            d) Para todos los planes en la lista, mostrar: Tipo de plan, nombre de la compañía, duración del plan, cobertura geográfica e importe final.  
            e) Salir
            Ingrese su opcion: ''')

if __name__ == "__main__":
    GP = GestorPlan()
    GP.CargarPlanes()
    #GP.MostrarPlanes()
    menu()