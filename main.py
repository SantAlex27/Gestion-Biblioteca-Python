from biblioteca_app.modelos.libro import Libro
from biblioteca_app.modelos.usuario import Usuario
from biblioteca_app.servicios.biblioteca_servicio import BibliotecaServicio


def menu():
    servicio = BibliotecaServicio()

    while True:
        print("\n--- SISTEMA DE BIBLIOTECA DIGITAL ---")
        print("1. Añadir Libro")
        print("2. Registrar Usuario")
        print("3. Prestar Libro")
        print("4. Devolver Libro")
        print("5. Buscar Libro")
        print("6. Listar Libros Prestados")
        print("7. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            t = input("Título: ")
            a = input("Autor: ")
            c = input("Categoría: ")
            i = input("ISBN: ")
            nuevo_libro = Libro(t, a, c, i)
            servicio.añadir_libro(nuevo_libro)

        elif opcion == "2":
            n = input("Nombre de usuario: ")
            uid = input("ID de usuario: ")
            nuevo_user = Usuario(n, uid)
            servicio.registrar_usuario(nuevo_user)

        elif opcion == "3":
            isbn = input("ISBN del libro: ")
            uid = input("ID del usuario: ")
            servicio.prestar_libro(isbn, uid)

        elif opcion == "4":
            isbn = input("ISBN del libro: ")
            uid = input("ID del usuario: ")
            servicio.devolver_libro(isbn, uid)

        elif opcion == "5":
            print("Buscar por: 1. Titulo, 2. Autor, 3. Categoria")
            c_op = input("Opción: ")
            crit = {"1": "titulo", "2": "autor", "3": "categoria"}.get(c_op)
            val = input("Texto a buscar: ")
            resultados = servicio.buscar_libro(crit, val)
            for r in resultados: print(r)

        elif opcion == "6":
            uid = input("ID de usuario: ")
            prestados = servicio.listar_libros_prestados(uid)
            for p in prestados: print(p)

        elif opcion == "7":
            break


if __name__ == "__main__":
    menu()