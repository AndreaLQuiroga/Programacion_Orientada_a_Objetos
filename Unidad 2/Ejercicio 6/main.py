from manejadorPacientes import GestorPacientes
from manejadorAtenciones import GestorAtenciones

def menu():
    op= input('''Ingrese una opcion:
              a) Dada una fecha mostrar las atenciones realizadas y el importe total
              b) Dado un DNI mostrar el nombre y apellido y la cantidad de atenciones
              c) Listar pacientes cin atenciones
              d) Listar pacientes
              e) Salir
              Su opcion: ''')
    while op != 'e':
        if op == 'a':
            fecha= input("Ingrese la fecha: ")
            GA.MostrarImpTotal(fecha)
        elif op == 'b': 
            DNI=int(input("Ingrese el DNI sin puntos:"))
            GP.MostrarNombre(DNI, GA)
        elif op == 'c':
            GP.PacientesSinAtenciones(GA)
        elif op== 'd':
            GP.MostrarNombresOrdenados()
        else:
            print ("Opcion incorrecta")
        op= input('''Ingrese una opcion:
              a) Dada una fecha mostrar las atenciones realizadas y el importe total
              b) Dado un DNI mostrar el nombre y apellido y la cantidad de atenciones
              c) Listar pacientes cin atenciones
              d) Listar pacientes
              e) Salir''')
            

if __name__ == "__main__":
    GP=GestorPacientes()
    GP.CargarPacientes()
    GA=GestorAtenciones()
    GA.CargarAtencion()
    menu()
    
    
    