from manejadorbecas import ManejadorBeca
from manejadorbeneficiarios import ManejadorBeneficiario
from becas import Beca
import csv

def menu():
    op= input('''ingrese una opcion:
              a) informar cantidad de beneficiarios por beca y el importe total
              b) informar si un beneficiario tiene mas de una beca
              c) listar beneficiarios ordenados de mayor a menor por facultad
              d) listar estudiantes con promedio mayor a 8 que no tengan beca de ayuda economica
              e) salir''')
    while op != 'e':
        if op == 'a':
            tipo= input("ingrese el tipo de beca:")
            id = gbeca.buscarbeca(tipo)
            if id != -1:
                importe = gbeca.buscarimporte(id)
                cantidad = gbeneficiario.calcularBeneficiarios(id)
                importetot = gbeneficiario.calcularimporte(id, importe)
                print("La cantidad de beneficiarios de la beca ingresada es {} y el importe total es {}:".format(cantidad, importetot))
            else: 
                print("No existe el tipo de beca")
            op= input("ingrese otra opcion:")
        elif op == 'b': 
            dni = int(input("ingrese el dni del beneficiario"))
            gbeneficiario.buscarbeneficiario(dni)
            op= input("ingrese otra opcion:")
        elif op == 'c':
            gbeneficiario.listarordenado()
            op= input("ingrese otra opcion:")
        elif op == 'd':
            gbeneficiario.listarestudiantepromediomayor8()
            op= input("ingrese otra opcion:")
        else:
            print("opcion incorrecta")


if __name__ == '__main__':
    gbeca = ManejadorBeca()
    gbeneficiario = ManejadorBeneficiario()
    gbeca.cargarbeca()
    gbeneficiario.CargarBeneficiarios()
    gbeneficiario.ordenar()
    menu()
