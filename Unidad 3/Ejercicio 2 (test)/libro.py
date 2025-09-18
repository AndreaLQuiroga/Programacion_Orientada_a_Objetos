class Libro:
    __Titulo:str
    __Autor:str
    __Isbn:str
    __Genero:str
    
    def __init__ (self, tit, autor, isbn, genero):
        self.__Titulo=tit
        self.__Autor=autor
        self.__Isbn=isbn
        self.__Genero=genero
        
    def Mostrar (self):
        print (self.__Titulo, self.__Autor, self.__Isbn, self.__Genero)
        
    def getTitulo (self):
        return self.__Titulo
    
    def getAutor (self):
        return self.__Autor
    
    def getIsbn (self):
        return self.__Isbn
    
    def getGenero (self):
        return self.__Genero
    
    