import csv
from hotel import Hotel

class GestorHotel:
    __ListaHoteles:list

    def __init__(self):
        self.__ListaHoteles=[]


    def AgregarHotel(self,unHotel):
        self.__ListaHoteles.append(unHotel)
        

    def CargarHoteles(self):
        i=-1       #En -1 para que lea el primer hotel que seria el 0
        archivo=open("Hoteles.csv")
        reader=csv.reader(archivo, delimiter=";")
        
        for fila in reader:
            if len(fila) == 3:      # Verificar cuantos elementos tiene la fila, si tiene 3 es porque es un hotel y si tiene 5 es porque es una habitacion
                unHotel=Hotel(fila[0],fila[1],fila[2])             
                self.AgregarHotel(unHotel)                                     #Intanciando el hotel
                i+=1
            else:
                nro=int(fila[0])
                piso=int(fila[1])
                tipo=fila[2]                                                   #Instanciando la habitacion  
                precio=float(fila[3])
                disponible=bool(fila[4])
                self.__ListaHoteles[i].AgregarHabitacion(nro, piso, tipo, precio, disponible)
        archivo.close() 
        
        
    def Mostrar(self):
        long=len(self.__ListaHoteles)
        for i in range(long):
            self.__ListaHoteles[i].MostrarPrueba() 
            
    
    def AgregarUnaHabitacion(self, nombre, numL, piso, tipo, precioN, disponible):
        i=0
        long=len(self.__ListaHoteles)
        for i in range(long):
            if self.__ListaHoteles[i].getNombre() == nombre:
                self.__ListaHoteles[i].AgregarHabitacion(numL, piso, tipo, precioN, disponible)
            else:
                i+=1
        #self.Mostrar()        Probar si se agrega la habitacion
    
    
    def ReservarHabitacion(self, nom, num):
        i=0
        long=len(self.__ListaHoteles)
        while i < len(self.__ListaHoteles):
            if self.__ListaHoteles[i].getNombre() == nom:
                disp=self.__ListaHoteles[i].ReservarH(num)
                
                if disp == True:
                    print("Habitacion reservada")
                else:
                    print("Habitacion no disponible")
                    
        self.Mostrar()
        
        
    def LiberarHabitacion(self, nom, num):
        i=0
        long=len(self.__ListaHoteles)
        for i in range(long):
            if self.__ListaHoteles[i].getNombre() == nom:
                dispo=self.__ListaHoteles[i].LiberarH(num)
                if dispo == False:
                    print("Habitacion liberada")
                else:
                    print("Habitacion no encontrada o ya esta liberada")
        self.Mostrar() 
        

    def MostrarTipoH(self, tipo):
        i=0
        long=len(self.__ListaHoteles)
        for i in range(long):
            self.__ListaHoteles[i].BuscarPorTipo(tipo)
            
            
    '''def MostrarHabitacionesLibres(self):
        i=0
        long=len(self.__ListaHoteles)
        for i in range(long):'''
        
            
    def MostrarDetalles(self):
        long=len(self.__ListaHoteles)
        for i in range(long):
            self.__ListaHoteles[i].MostrarTodo()
    
    