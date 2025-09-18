from libros import Libros

class Biblioteca:
    __Nombre: str
    __Direccion: str
    __Telefono: str
    __ListaLibros: list
    
    def __init__ (self, nom, direc, tel):
        self.__Nombre = nom
        self.__Direccion = direc
        self.__Telefono = tel
        self.__ListaLibros = []
        
    def AgregarLibro(self, unLibro):
        self.__ListaLibros.append(unLibro)
        
    '''def __del__ (self, isbn):
        for Libros in self.__ListaLibros:
            if self.__ListaLibros.getIsbn() == isbn:
                del Libros'''
                
    def BuscarLibro(self, isbn):
        long=len(self.__ListaLibros)
        i=0
        bandera=False
        while i < long and not bandera:
            if self.__ListaLibros[i].getIsbn() == isbn:
                del self.__ListaLibros[i]
                bandera=True
            else:
                i+=1
            
    def MostrarPrueba(self):                    #Para probar
        print (self.__Nombre, self.__Direccion, self.__Telefono)
        for Libros in self.__ListaLibros:
            print ("{}    {}    {}    {}".format(Libros.getTitulo(), Libros.getAutor(), Libros.getIsbn(), Libros.getGenero()))
        
    def getNombre(self):
        return self.__Nombre
    
    def getDireccion(self):
        return self.__Direccion
    
    def getTelefono(self):
        return self.__Telefono

    def getListaLibros(self):
        return self.__ListaLibros
