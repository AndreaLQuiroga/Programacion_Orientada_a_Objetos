from libro import Libro

class Biblioteca:
    __Nombre:str 
    __Direccion:str
    __Telefono:str
    __ListaLibros:list
    
    def __init__ (self, nom, direc, tel):
        self.__Nombre=nom
        self.__Direccion=direc
        self.__Telefono=tel
        self.__ListaLibros=[]
        
    def AgregarLibro (self, unL):
        if isinstance(unL, Libro):
            self.__ListaLibros.append(unL)
        else:
            raise TypeError
        
    def Mostrar (self):
        for libros in self.__ListaLibros:
            libros.Mostrar()
            
    def BuscarLibro (self, nom):
        i=0
        bandera=True
        while i < len(self.__ListaLibros) and bandera:
            if self.__ListaLibros[i].getTitulo() == nom:
                bandera=False
            else:
                i+=1
        if bandera == True:
            print ("Libro no encontrado")
            i=-1
        return i
                   
                   
    def EliminarLibro (self, nom):
        i=int(self.BuscarLibro(nom))
        if i != -1:
            del self.__ListaLibros[i]
            
    def MostrarDatos (self, nom):
        i=int(self.BuscarLibro(nom))
        if i != -1:
            print ("Nombre de la biblioteca: {}\nNombre del autor: {}\nGenero:{}".format(self.__Nombre, self.__ListaLibros[i].getAutor(), self.__ListaLibros[i].getGenero()))             
            
    def LibrosDisponibles (self):
        for libro in self.__ListaLibros:
            print (libro.getTitulo())    
        
    def getNombre (self):
        return self.__Nombre
    
    def getTelefono (self):
        return self.__Direccion
    
    def getTelefono (self):
        return self.__Telefono
    