class BibliotecaServicio:
    def __init__(self):
        # Diccionario: Clave=ISBN, Valor=Objeto Libro
        self.libros_disponibles = {}
        # Diccionario: Clave=ID Usuario, Valor=Objeto Usuario
        self.usuarios_registrados = {}
        # Conjunto para gestionar IDs únicos de usuarios
        self.ids_usuarios = set()

    def añadir_libro(self, libro):
        if libro.isbn not in self.libros_disponibles:
            self.libros_disponibles[libro.isbn] = libro
            print(f"Libro '{libro.info_basica[0]}' añadido con éxito.")
        else:
            print("El libro ya existe en la biblioteca.")

    def quitar_libro(self, isbn):
        if isbn in self.libros_disponibles:
            del self.libros_disponibles[isbn]
            print(f"Libro con ISBN {isbn} eliminado.")
        else:
            print("No se encontró el libro.")

    def registrar_usuario(self, usuario):
        if usuario.user_id not in self.ids_usuarios:
            self.ids_usuarios.add(usuario.user_id)
            self.usuarios_registrados[usuario.user_id] = usuario
            print(f"Usuario {usuario.nombre} registrado.")
        else:
            print("El ID de usuario ya está en uso.")

    def dar_de_baja_usuario(self, user_id):
        if user_id in self.usuarios_registrados:
            self.ids_usuarios.remove(user_id)
            del self.usuarios_registrados[user_id]
            print(f"Usuario con ID {user_id} eliminado.")
        else:
            print("Usuario no encontrado.")

    def prestar_libro(self, isbn, user_id):
        if isbn in self.libros_disponibles and user_id in self.usuarios_registrados:
            libro = self.libros_disponibles.pop(isbn)
            self.usuarios_registrados[user_id].libros_prestados.append(libro)
            print(f"Libro '{libro.info_basica[0]}' prestado a {self.usuarios_registrados[user_id].nombre}.")
        else:
            print("Error: Libro o Usuario no disponible.")

    def devolver_libro(self, isbn, user_id):
        if user_id in self.usuarios_registrados:
            usuario = self.usuarios_registrados[user_id]
            for libro in usuario.libros_prestados:
                if libro.isbn == isbn:
                    usuario.libros_prestados.remove(libro)
                    self.libros_disponibles[isbn] = libro
                    print(f"Libro '{libro.info_basica[0]}' devuelto.")
                    return
            print("El usuario no tiene ese libro.")
        else:
            print("Usuario no encontrado.")

    def buscar_libro(self, criterio, valor):
        encontrados = []
        for libro in self.libros_disponibles.values():
            if criterio == "titulo" and valor.lower() in libro.info_basica[0].lower():
                encontrados.append(libro)
            elif criterio == "autor" and valor.lower() in libro.info_basica[1].lower():
                encontrados.append(libro)
            elif criterio == "categoria" and valor.lower() in libro.categoria.lower():
                encontrados.append(libro)
        return encontrados

    def listar_libros_prestados(self, user_id):
        if user_id in self.usuarios_registrados:
            usuario = self.usuarios_registrados[user_id]
            return usuario.libros_prestados
        return []