from programa import Programa
import csv

class ManejadorProgramas:
    __ListaProgramas:list
    
    def __init__(self):
        self.__ListaProgramas = []
        
    def AgregarPrograma(self, unP):
        self.__ListaProgramas.append(unP)
        
    def cargarMatriculas(self):
        archivo=open("programas.csv")
        reader = csv.reader(archivo, delimiter=',')
        next(reader)
        for programa in reader:
           unP = Programa(programa[0], programa[1], int(programa[2]))
           self.AgregarPrograma(unP)  
        archivo.close()
        
    def BuscarPrograma (self, nom):
        i=0
        bandera=True
        obj=None
        while i < self.__ListaProgramas and bandera:
            if self.__ListaProgramas[i].getNombre() == nom:
                bandera=False
            else:
                i+=1
        if bandera == False:
            obj=self.__ListaProgramas[i]
            
        return obj