from beneficiarios import Beneficiario
from becas import Beca
import csv

class ManejadorBeneficiario: #item 2 inicio
    __Lbeneficiario: list

    def __init__(self):
        self.__Lbeneficiario = []
    
    def agregarbeneficiario(self, ben):
        self.__Lbeneficiario.append(ben)

    def CargarBeneficiarios(self):
        archivo = open("beneficiarios.csv")
        reader = csv.reader(archivo, delimiter=";")
        band=False
        for ben in reader:
            if not band:
                band = True
            else:
                self.agregarbeneficiario(Beneficiario(int(ben[0]), ben[1], ben[2], ben[3], ben[4], int(ben[5]), ben[6], int(ben[7])))
        archivo.close() #item 2 fin
    
    def calcularBeneficiarios(self, cod): #item a inicio
        i = 0
        sumador = 0
        importe = 0
        for i in range(len(self.__Lbeneficiario)):
            if self.__Lbeneficiario[i].getIdBeca() == cod:
                sumador += 1
        return sumador 
              
    def calcularimporte(self, cod, importe): #item a fin
        i = 0
        impor= 0
        for i in range(len(self.__Lbeneficiario)):
            if self.__Lbeneficiario[i].getIdBeca() == cod:     
                impor += importe
        return impor #item a fin
    
    def buscarbeneficiario(self, dni):
        i = 0
        aux = 0
        for i in range(len(self.__Lbeneficiario)):
            if self.__Lbeneficiario[i].getDNI() == dni:
                aux += 1
                nombre= self.__Lbeneficiario[i].getNombre()
                apellido= self.__Lbeneficiario[i].getApellido()
        if aux > 1: 
            print("el beneficiario de nombre {} y apellido {} tiene mas de una beca:".format(nombre, apellido))
        else:
            print("el beneficiario de nombre {} y apellido {} tiene una sola beca:".format(nombre, apellido))

    def ordenar(self): #item c
        self.__Lbeneficiario.sort(reverse=True)
    
    def listarordenado(self): #item c
        for i in range(len(self.__Lbeneficiario)):
            print("DNI: {} Nombre: {} Apellido: {} Carrera: {} Sigla: {} Anio: {} Promedio: {} IDBeca: {}".format(self.__Lbeneficiario[i].getDNI(), self.__Lbeneficiario[i].getNombre(), self.__Lbeneficiario[i].getApellido(), self.__Lbeneficiario[i].getCarrera(), self.__Lbeneficiario[i].getSigla(), self.__Lbeneficiario[i].getAnio(), self.__Lbeneficiario[i].getPromedio(), self.__Lbeneficiario[i].getIdBeca()))
    
    def listarestudiantepromediomayor8(self): #item d
        for i in range(len(self.__Lbeneficiario)):
            if float(self.__Lbeneficiario[i].getPromedio()) > float(8.00):
                if self.__Lbeneficiario[i].getIdBeca() != 4:
                    print("el beneficiario de nombre {} y apellido {} tiene promedio {} y no tiene beca de ayuda economica:".format(self.__Lbeneficiario[i].getNombre(), self.__Lbeneficiario[i].getApellido(), self.__Lbeneficiario[i].getPromedio()))
