import csv
import numpy as np
from facultad import Facultad
from manejadorCarrera import GestorCarrera

class GestorFacultad:
    __ArreFacultad:np.array        #Declarado como arreglo de NumPy
    __Dimension:int
    __Incremento=1
    __Cantidad:int
    
        
    def __init__ (self, dimension = 10, incremento=1):
        self.__ArreFacultad= np.empty(dimension, dtype=Facultad)
        self.__Cantidad = 0
        self.__Dimension = dimension
        
    def AgregarFacultad(self, unaFacultad):
        if  self.__cantidad==self.__dimension:
            self.__dimension+=self.__Incremento
            self.__ArreFacultad.resize(self.__dimension)
            
        self.__ArreFacultad[self.__cantidad]=unaFacultad
        self.__cantidad += 1
        
    def CargarFacultad (self):
        saltear=False
        with open ("Facultades.csv") as archivoFacultad:
            reader = csv.reader(archivoFacultad, delimiter = ";")
        for Fac in archivoFacultad:
            if not saltear:
                saltear=True
            else:
                UnaFacultad=Facultad(int(Fac[0]), Fac[1], Fac[2], Fac[3], int(Fac[4]))
                self.AgregarFacultad(UnaFacultad)
                
        archivoFacultad.close()
    
    def MostrarFacultad (self, id, nombre):
        i=0
        bandera=False
        while i < self.__ArreFacultad and bandera:
            if self.__ArreFacultad[i].getCodFacultad() == id:
                nomF=self.__ArreFacultad[i].getNombre()
                bandera=True
            else:
                i+=1
        print ("La carrera {} se dicta en la {}".format(nombre, nomF))