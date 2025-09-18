import csv
from biblioteca import Biblioteca
from libros import Libros

class GestorBiblioteca:
    __ListaBiblioteca:list


    def __init__(self):
        self.__ListaBiblioteca=[]


    def AgregarBiblioteca(self,unaBiblio):
        self.__ListaBiblioteca.append(unaBiblio)


    def CargarBiblioteca(self):
        i=-1        #En -1 para que lea el primer hotel que seria el 0
        try:
            archivo=open("Biblioteca.csv")
            reader=csv.reader(archivo, delimiter=';')
            
            for fila in reader:
                if len(fila) == 3:      
                    unaBiblio=Biblioteca(fila[0],fila[1],fila[2])             
                    self.AgregarBiblioteca(unaBiblio)                                     
                    i+=1
                else:
                    titulo=fila[0]
                    autor=fila[1]
                    isbn=fila[2]                                                     
                    genero=fila[3]
                    unLibro=Libros(titulo, autor, isbn, genero)
                    self.__ListaBiblioteca[i].AgregarLibro(unLibro)
            archivo.close() 
        except FileNotFoundError:
            print("El archivo no fue encontrado")
        except Exception as e:
            print("Ocurrió un error al leer el archivo:", e)
           
        
    def Mostrar(self):                   #Para probar
        long=len(self.__ListaBiblioteca)
        for i in range(long):
            self.__ListaBiblioteca[i].MostrarPrueba() 
        
        
    def AgregarLibro(self, nom, titulo, autor, isbn, genero):
        long=len(self.__ListaBiblioteca)
        for i in range(long):
            if self.__ListaBiblioteca[i].getNombre() == nom:
                # Crear un nuevo libro y agregarlo a la biblioteca
                unLibro = Libros(titulo, autor, isbn, genero)
                self.__ListaBiblioteca[i].AgregarLibro(unLibro)
            else:
                print("Biblioteca no encontrada")
                
        self.Mostrar()


    def EliminarLibro(self, nom, isbn):
        i=0
        long=len(self.__ListaBiblioteca)
        while i < long:
            if self.__ListaBiblioteca[i].getNombre() == nom:
                self.__ListaBiblioteca[i].BuscarLibro(isbn)
            else:
                print ("Biblioteca no encontrada")
        self.Mostrar()

                
    def MostrarDatos (self, titulo):
        i=0
        for libros in self.__ListaBiblioteca[i].getListaLibros():
            if libros.getTitulo() == titulo:
                print("Nombre de la biblioteca: {}".format(self.__ListaBiblioteca[i].getNombre()))
                print("Nombre del autor: {}".format(libros.getAutor()))
                print("Genero del libro: {}".format(libros.getGenero()))


    def ListarLibros(self):
        long=len(self.__ListaBiblioteca)
        for i in range(long):
            print("-----------------------------")
            print("{}".format(self.__ListaBiblioteca[i].getNombre()))
            print("-----------------------------")
            for libros in self.__ListaBiblioteca[i].getListaLibros():
                print("Titulo: {}".format(libros.getTitulo()))
                
