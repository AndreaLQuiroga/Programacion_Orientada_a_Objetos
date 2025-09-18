import csv
import numpy as np
from atenciones import Atenciones

class GestorAtenciones:
    __ArreAtenciones:np.array
    __dimension:int
    __cantidad:int
    
    def __init__(self, dimension=48):
        self.__ArreAtenciones= np.empty(dimension, dtype=Atenciones)
        self.__cantidad = 0
        self.__dimension = dimension
        
    def AgregarAtencion (self, UnaA):
        if  self.__cantidad==self.__dimension:
            self.__dimension+=self.__Incremento
            self.__ArreAtenciones.resize(self.__dimension)
        self.__ArreAtenciones[self.__cantidad]=UnaA
        self.__cantidad += 1
            
    def CargarAtencion (self):
        archivo=open("atenciones.csv")
        reader=csv.reader(archivo, delimiter=";")
        next(reader)
        for atenciones in reader:
            UnaA=Atenciones(int(atenciones[0]), atenciones[1], float(atenciones[2]))
            self.AgregarAtencion(UnaA)
        archivo.close()
    
    """def Mostrar(self):
        long=len(self.__ArreAtenciones)
        for i in range(long):
            self.__ArreAtenciones[i].MostrarPrueba()"""
            
    def MostrarImpTotal (self, fecha):
        i=0
        acum=0
        bandera=True
        long=len(self.__ArreAtenciones)
        for i in range(long):
            if self.__ArreAtenciones[i].getFecha() == fecha:
                acum+=self.__ArreAtenciones[i].getImporte()
                print ("DNI: {} \n Importe: ${}".format(self.__ArreAtenciones[i].getDNI(), self.__ArreAtenciones[i].getImporte()))
                bandera=False
            else:
                i+=1
        if bandera:
            print ("No se encontro la fecha ingresada")
        else:
            print ("El importe total es: ${}".format(acum))
            
    def ObtenerTotalAtenciones (self, dni):
        i=0
        atenciones=0
        bandera=True
        long=len(self.__ArreAtenciones)
        for i in range(long):
            if self.__ArreAtenciones[i].getDNI() == dni:
                atenciones+=1
                bandera=False
        if bandera:
            ("El DNI ingresado no tiene atenciones")
        else:
            return atenciones
        
    def BuscarAtenciones(self, dni):
        i=0
        long=len(self.__ArreAtenciones)
        for i in range(long):
            aux=0
            if self.__ArreAtenciones[i].getDNI() != dni:
                aux=1
            else:
                return aux
            
            
    
    