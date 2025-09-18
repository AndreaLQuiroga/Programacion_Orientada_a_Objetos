import csv
from departamento import Departamento

class GestorDpto:
    __ListaDpto:list
    
    def __init__(self):
        self.__ListaDpto=[]    #Intanciar el objeto
        
    def AgregarDpto(self, dptos):
        self.__ListaDpto.append(dptos)      #Agregar un elemento a la lista 
        
    def CargarDpto(self):
        archivo=open("Departamentos.csv")   #Abrir archivo
        reader=csv.reader(archivo, delimiter=";")   #abir el archivo en reader delimitado por ;     LEER EL ARCHIVO
        bandera=True
        for fila in reader:
            if bandera:
                bandera=not bandera     #Para saltear la primera fila
            else:
                unDpto= Departamento(int(fila[0], fila[1]))
                self.AgregarDptos(unDpto)
                
        archivo.close()
        
    def muestraAccidente (self, mes, Accidente):
        for dpto in self.__ListaDpto:
            print ('''Nombre del departamento: {}
                   Cantidad de accidentes: {}'''.format(Departamento.getNombre(), Accidente.getAccidentes(Departamento.getId(mes))))
            
    def MuestraMayorCant (self, mes, Accidente):
        i=Accidente.BuscarIndiceMayor(mes)
        print ("El departamento {} registro la mayor cantidad de accidentes: {}".format(Departamento[i].getNombre(), Accidente.getAccidentes(i+1, mes)))
        
    def BuscarIndice (self, nom):
        encontrado = True
        i = 0
        while encontrado and i < len(self.__ListaDpto):
            if nom == self.__ListaDpto[i].getNombre():
                encontrado = False 
                indice = i
            else:
                i+=1
            return indice
        
    