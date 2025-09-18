from matricula import Matricula
import csv

class GestorMatricula:
    __ListaMatriculas: list
    
    def __init__(self):
        self.__ListaMatriculas = []
        
    def AgregarMatricula(self, unaM):
        self.__ListaMatriculas.append(unaM)
        
    def CargarMatriculas(self, GE, GP):
        archivo=open("matricula.csv")
        reader = csv.reader(archivo, delimiter=',')
        next(reader)
        
        for matricula in reader:
            fecha=matricula[0]
            empleado=GE.BuscarEmpleado(matricula[1])
            programa=GP.BuscarPrograma(matricula[2])
            if (empleado != None and programa != None):
                unaM=Matricula(fecha, empleado, programa)
                self.AgregarMatricula(unaM)
        archivo.close()
        