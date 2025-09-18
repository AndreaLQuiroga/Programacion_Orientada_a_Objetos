import csv
from paciente import Paciente
from manejadorAtenciones import GestorAtenciones

class GestorPacientes:
    __Pacientes:list
    
    def __init__ (self):
        self.__Pacientes=[]
        
    def AgregarPaciente (self, UnP):
        self.__Pacientes.append(UnP)
        
    def CargarPacientes(self):
        archivo=open("pacientes.csv")
        reader=csv.reader(archivo, delimiter=";")
        next(reader)
        for paciente in reader:
            UnP=Paciente(int(paciente[0]), paciente[1], paciente[2])
            self.AgregarPaciente(UnP)

        archivo.close()
    
    """def Mostrar(self):
        long=len(self.__Pacientes)
        for i in range(long):
            self.__Pacientes[i].MostrarPrueba()"""
            
    def MostrarNombre(self, dni, GA):
        i=0
        bandera=True
        long=len(self.__Pacientes)
        while i < long and bandera:
            if self.__Pacientes[i].getDNI() == dni:
                cantA=GA.ObtenerTotalAtenciones(dni)
                nom=self.__Pacientes[i].getNombre()
                bandera=False
            else:
                i+=1
        if bandera:
            print ("No existe un paciente con el DNI ingresado")
        else:
            print ("El nombre y apellido de la persona registrada con el DNI {} es {} y tiene {} atenciones".format(dni, nom, cantA))
            
    def PacientesSinAtenciones (self, GA):
        for paciente in self.__Pacientes:
            Atenciones=GA.BuscarAtenciones(paciente.getDNI())
            if Atenciones != 0:
                print ("{}".format(paciente.getNombre()))
            
    def MostrarNombresOrdenados(self):
        self.__Pacientes.sort()
        UnidadActual=""
        for paciente in self.__Pacientes:
            if paciente.getUnidadServicio() != UnidadActual:
                UnidadActual=paciente.getUnidadServicio()
                print ("-------{}-------".format(UnidadActual))
            print("{}".format(paciente.getNombre()))