from manejadorEmpleado import GestorEmpleado
from manejadorMatricula import GestorMatricula
from manejadorProgramas import GestorProgramas

def menu():
    op= input ('''Ingrese la opcion que desea:
               a) Dado un Id de empelado mostrar los programas en los que esta
               b) Dado un nombre de programa de capacitacion mostrar los empleados matriculados
               c) Mostrar empleados que no estan matriculados en ningun problema
               d) Salir
               ''')
    while op != 'd':
        if op == 'a':
            pass
        elif op == 'b':
            pass
        elif op == 'c':
            pass
        else:
            print("Opcion incorrecta")
        op= input ('''Ingrese la opcion que desea:
               a) Dado un Id de empelado mostrar los programas en los que esta
               b) Dado un nombre de programa de capacitacion mostrar los empleados matriculados
               c) Mostrar empleados que no estan matriculados en ningun problema
               d) Salir
               ''')

if __name__ == "__main__":
    GM=GestorMatricula()
    GE=GestorEmpleado()         
    GP=GestorProgramas()
    
    GE.CargarEmpleados()
    GP.CargarProgramas()
    GM.CargarMatriculas(GE, GP)
    
    menu()
    
    
    

    