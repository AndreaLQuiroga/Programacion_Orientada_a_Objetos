from gestorVehiculos import GestorVehiculos

def menu():
    op = input('''Seleccione una opcion:
               a) Cargar el archivo (opcion necesaria, hacer siempre)
               b) Segun una distancia mostrar la patente de todos los vehiculos electricos que pueden recorrerla
               c) Mostrar datos de los vehiculos
               d) Agregar un nuevo vehiculo
               e) Salir 
               Opcion seleccionada: ''')
    while op != 'e':
        if op == 'a':
            GV.CargarVehiculos()
            GV.MostrarParaProbarCarga()
        
        elif op == 'b':
            pass
        
        elif op == 'c':
            pass
        
        elif op == 'd':
            pass
        
        else:
            print ("Opcion incorrecta")
            
        op = input('''Seleccione una opcion:
               a) Cargar el archivo (opcion necesaria, hacer siempre)
               b) Segun una distancia mostrar la patente de todos los vehiculos electricos que pueden recorrerla
               c) Mostrar datos de los vehiculos
               d) Agregar un nuevo vehiculo
               e) Salir 
               Opcion seleccionada: ''')

if __name__ == "__main__":
    GV = GestorVehiculos()
    menu()