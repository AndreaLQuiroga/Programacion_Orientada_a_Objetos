from manejadorBliblioteca import GestorBiblioteca

def menu():
    op= input('''Ingrese una opcion:
              a) Agregar un libro.
              b) Eliminar libro.
              c) Ingrese el nombre de un libro para ver su información.
              d) Listar libros.
              e) Salir.
              Su opcion: ''')
    while op != 'e':
        if op == 'a':
            nomBiblio=input("Ingrese el nombre de la biblioteca: ")
            titulo = input("Ingrese el título del libro: ")
            autor = input("Ingrese el autor del libro: ")
            isbn = input("Ingrese el ISBN del libro: ")
            genero = input("Ingrese el género del libro: ")
            GB.AgregarLibro(nomBiblio, titulo, autor, isbn, genero)
        elif op == 'b': 
            nomBiblio=input("Ingrese el nombre de la biblioteca: ")
            isbn = input("Ingrese el ISBN del libro a eliminar: ")
            GB.EliminarLibro(nomBiblio, isbn)
        elif op == 'c':
            titulo = input("Ingrese el título del libro: ")
            GB.MostrarDatos(titulo)
        elif op== 'd':
            GB.ListarLibros()
        else:
            print ("Opcion incorrecta")
        op= input('''Ingrese una opcion:
              a) Agregar un libro.
              b) Eliminar libro.
              c) Ingrese el nombre de un libro para ver su información.
              d) Listar libros.
              e) Salir.
              Su opcion: ''')
        
if __name__ == "__main__":
    GB=GestorBiblioteca()
    GB.CargarBiblioteca()
    #GB.Mostrar()         
    menu()