from habitaciones import Habitaciones
class Hotel:
    __Nombre:str
    __Direccion:str
    __Telefono:str
    __ListaHabitaciones:list
    
    
    def __init__(self, nom, direc, tel):
        self.__Nombre = nom
        self.__Direccion = direc
        self.__Telefono = tel
        self.__ListaHabitaciones = []
        
        
    def MostrarPrueba (self):
        print (self.__Nombre, self.__Direccion, self.__Telefono)     
        for Habitaciones in self.__ListaHabitaciones:
            print ("Numero: {} - Piso: {} - Tipo: {} - Precio por noche: {} - Disponibilidad: {}".format(Habitaciones.getNumero(), Habitaciones.getPiso(), Habitaciones.getTipo(), Habitaciones.getPrecioNoche(), Habitaciones.getDisponibilidad()))
        
        
    def AgregarHabitacion(self, nro, piso, tipo, precio, disponible):          #Agregar o crear una habitacion a la lista de habitaciones del hotel
        unaHabitacion = Habitaciones(nro, piso, tipo, precio, disponible)  
        self.__ListaHabitaciones.append(unaHabitacion)   
        
        
    def ReservarH(self, num):
        i=0
        bandera=False
        long=len(self.__ListaHabitaciones)
        while i < long and bandera:
            if self.__ListaHabitaciones[i].getNumero() == num and self.__ListaHabitaciones[i].getDisponibilidad() == True:
                self.__ListaHabitaciones[i].setDisponibilidad(False)
                bandera = True
            else:
                i+=1
        return bandera
    
    
    def LiberarH(self, num):
        i=0
        bandera= True
        long=len(self.__ListaHabitaciones)
        while i < long and bandera:
            if self.__ListaHabitaciones[i].getNumero() == num:
                self.__ListaHabitaciones[i].setDisponibilidad(True)
                bandera = False
            else:
                i+=1
        return bandera
    
    
    def BuscarPorTipo (self, tipo):
        i=0
        long=len(self.__ListaHabitaciones)
        for i in range(long):
            if self.__ListaHabitaciones[i].getTipo() == tipo:
                print ("Numero:{} ------ Piso:{}".format(self.__ListaHabitaciones[i].getNumero(), self.__ListaHabitaciones[i].getPiso()))
        
     
    '''def OrdenaraPorTipo(self):
        self.__ListaHabitaciones.sort()'''
        
    def MostrarTodo(self):
        i=0
        long=len(self.__ListaHabitaciones)
        for i in range(long):
            print("--------------------------------------------------------------------------------------------------------------------------------------")
            if self.__ListaHabitaciones[i].getTipo() == "sencilla":
                print("Tipo de Habitacion: Sencilla \n")
                print("Numero:                    Piso:                    Precio por noche:                    Disponibilidad:")
                print (" {}                        {}                             {}                                   {}".format(self.__ListaHabitaciones[i].getNumero(), self.__ListaHabitaciones[i].getPiso(), self.__ListaHabitaciones[i].getPrecioNoche(), self.__ListaHabitaciones[i].getDisponibilidad()))
            elif self.__ListaHabitaciones[i].getTipo() == "doble":
                print("Tipo de Habitacion: Doble \n")
                print("Numero:                    Piso:                    Precio por noche:                    Disponibilidad:")
                print (" {}                        {}                             {}                                   {}".format(self.__ListaHabitaciones[i].getNumero(), self.__ListaHabitaciones[i].getPiso(), self.__ListaHabitaciones[i].getPrecioNoche(), self.__ListaHabitaciones[i].getDisponibilidad()))            
            else:
                self.__ListaHabitaciones[i].getTipo() == "suite"
                print("Tipo de Habitacion: Suite \n")
                print("Numero:                    Piso:                    Precio por noche:                    Disponibilidad:")
                print (" {}                        {}                             {}                                   {}".format(self.__ListaHabitaciones[i].getNumero(), self.__ListaHabitaciones[i].getPiso(), self.__ListaHabitaciones[i].getPrecioNoche(), self.__ListaHabitaciones[i].getDisponibilidad()))          

    def getNombre(self):
        return self.__Nombre
    
    def getDireccion(self):
        return self.__Direccion

    def getTelefono(self):
        return self.__Telefono