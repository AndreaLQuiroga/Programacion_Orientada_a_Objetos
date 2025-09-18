from accidentes import Accidente
from gestorDeptos import GestorDpto

def CargarAccidente ():
    dpto= int(input("Ingrese el numero del departamento o 0 para terminar: "))
    while dpto > 0:
        mes= int(input("Ingrese el numero del mes: "))
        cant= int(input("Ingrese la cantidad de accidentes ocurridos en ese mes: "))
        Accidente.CargarTabla(dpto, mes, cant)
        dpto= int(input("Ingrese el numero del departamneto o 0 para terminar: "))
        
def menu ():
    op= input('''Seleccione una opcion: 
              a) Dado un mes, mostrar cantidad de accidentes
              b) Dado un mes, mostrar departamento con la mayor cantidad de accidentes
              c) Dado el nombre de un mes mostrar la cantidad de accidentes
              d) Mostrar todos los datos
              e) Salir.
              - su opcion: ''')
    while op != 'e':
        if op == 'a':
            mes=int(input("Ingrese el numero de mes:"))
            GestorDpto.muestraAccidente(mes, Accidente)
        elif op == 'b':
            mes=int(input("Ingrese el numero de mes:"))
            GestorDpto.MuestraMayorCant( mes, Accidente)
        elif op == 'c':
            nom=input("Ingrese el nombre del departamento:")
            GestorDpto.TotalAccidentesDpto(nom, GestorDpto)
        elif op == 'd':
            pass
        else:
            print ("Error")
        op= input("Nueva opcion:")
        
if __name__=="__main__":