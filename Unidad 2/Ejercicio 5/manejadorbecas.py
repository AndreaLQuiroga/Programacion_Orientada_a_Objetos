from becas import Beca
import csv

class ManejadorBeca: #item 3 inicio
    __Lbeca: list

    def __init__(self):
        self.__Lbeca = []

    def agregarbeca(self, beca):
        self.__Lbeca.append(beca)

    def cargarbeca(self):
        archivo = open("becas.csv")
        reader = csv.reader(archivo, delimiter=";")
        band = False
        for beca in reader:
            if not band:
                band = True
            else:
                self.agregarbeca(Beca(int(beca[0]), beca [1], float(beca[2])))
        archivo.close() #item 3 fin

    def buscarbeca(self, tipo): #item a
        i= 0
        aux= -1
        band= False
        while i < len(self.__Lbeca) and not band:
            if self.__Lbeca[i].getTipo() == tipo:
                aux= self.__Lbeca[i].getIdBeca()
                band= True
            else: i += 1
        return aux
    
    def buscarimporte(self, id):
        i = 0
        band = False
        while i < len(self.__Lbeca) and not band:
            if self.__Lbeca[i].getIdBeca() == id:
                importe = self.__Lbeca[i].getImporte()
                band = True
            else: i += 1
        return importe