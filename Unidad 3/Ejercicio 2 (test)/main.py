from libro import Libro
from biblioteca import Biblioteca

def test():
    b=Biblioteca('Biblioteca Central', 'Av. Libertad 456', '0351-4567890')
    
    l1=Libro('Cien Anios de Soledad', 'Gabriel Garcia Marquez', '9780307474728', 'Ficcion')
    l2=Libro('El Principito', 'Antoine de Saint-Exupery', '9780156012195', 'Fabula')
    l3=Libro('Rayuela', 'Julio Cortazar', '9788437600949', 'Ficcion')
    
    try:
        b.AgregarLibro(l1)
        b.AgregarLibro(l2)
        b.AgregarLibro(l3)
    except TypeError:
        print ("Error de tipo, solo se permiten libros")
    finally:
        ("Bloque try completado")
        
    b.Mostrar()
    
    #Agregar nuevo libro 
    titulo=input("Ingrese el nombre del libro:")
    autor=input("Ingrese el autor del libro:")
    isbn=("Ingrese el isbn del Libro:")
    genero=("Ingrese el genero del libro:")
    unL=Libro(titulo, autor, isbn, genero)
    
    try:
        b.AgregarLibro(unL)
    except TypeError:
        print ("Error de tipo, solo se permiten libros")
    finally:
        ("Bloque try completado")      
        
    #Eliminar libro
    print ("Eliminar libro: Rayuela")
    b.EliminarLibro('Rayuela')
    b.Mostrar()
    
    #Mostrar los datos de un libro en especifico
    print ("Mostrar datos del libro: El Principito")
    b.MostrarDatos('El Principito')
    
    #Nombre de los libros que estan disponibles
    print ("Nombre de los libros disponibles:")
    b.LibrosDisponibles()

        
if __name__ == "__main__":
    test ()
    