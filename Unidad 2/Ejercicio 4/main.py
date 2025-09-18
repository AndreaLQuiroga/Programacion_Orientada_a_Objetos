from manejadorCarrera import GestorCarrera
from manejadorFacultad import GestorFacultad

def menu():
    op= input('''ingrese una opcion:
              a) Dado el nombre de una carrera mostrar el nombre de la facultad en la que se dicta
              b) Mostrar para cada facultad la cantidad de carreras que se dictan 
              c) Listar
              d) salir''')
    while op != 'd':
        if op == 'a':
            nombre= input("Ingrese el nombe de la carrera: ")
            id=GestorCarrera.BuscarCarrera(nombre)
            GestorFacultad.MostrarFacultad(id, nombre)
            op= input("ingrese otra opcion:")
        elif op == 'b': 
            GestorCarrera.(dni)
            op= input("ingrese otra opcion:")
        elif op == 'c':
            gbeneficiario.listarordenado()
            op= input("ingrese otra opcion:")
        else:
            print("opcion incorrecta")