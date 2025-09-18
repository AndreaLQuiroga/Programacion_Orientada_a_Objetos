import csv
import numpy as np
from carrera import Carrera
from manejadorFacultad import GestorFacultad

class GestorCarrera:
    __ArreCarreras:np.array        #Declarado como arreglo de NumPy
    __Dimension:int
    __Incremento=1
    __Cantidad:int
    
    def __init__ (self, dimension = 10, incremento=1):
        self.__ArreCarreras= np.empty(dimension, dtype=Carrera)
        self.__Cantidad = 0
        self.__Dimension = dimension
        
    def agregarCarrera(self, unaCarrera):
        if  self.__cantidad==self.__dimension:
            self.__dimension+=self.__Incremento
            self.__ArreCarreras.resize(self.__dimension)
            
        self.__ArreCarreras[self.__cantidad]=unaCarrera
        self.__cantidad += 1
        
    def cargarCarreras(self):
        saltear = False
        with open("Carreras.csv") as archivoCarreras:
                reader = csv.read(archivoCarreras, delimiter = ";")
        for carr in archivoCarreras:
            if not saltear:
                saltear = True
            else:
                unaCarrera = Carrera(int(carr[0]), carr[1], carr[2], carr[3], carr[4], int(carr[5]))
                self.agregarCarreras(unaCarrera)
                
        archivoCarreras.close()
        
    def BuscarCarrera (self, nom):
        i=0
        aux=-1
        bandera=True
        while i < self.__Cantidad and bandera:
            if self.__ArreCarreras[i].getNombre() == nom:
                aux=self.__ArreCarreras[i].getCodFacultad()
                bandera=False
            else:
                i+=1
        return aux