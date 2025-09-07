# -----------------------------
# Sistema de Gestión de Biblioteca Digital
# -----------------------------

# Clase Libro
class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        # Usamos tupla (titulo, autor) ya que no deben cambiar
        self.datos = (titulo, autor)
        self.categoria = categoria
        self.isbn = isbn

    def __str__(self):
        return f"{self.datos[0]} de {self.datos[1]} | Categoría: {self.categoria} | ISBN: {self.isbn}"


# Clase Usuario
class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.libros_prestados = []  # Lista de libros prestados

    def __str__(self):
        return f"Usuario: {self.nombre} | ID: {self.id_usuario}"


# Clase Biblioteca
class Biblioteca:
    def __init__(self):
        self.libros = {}  # Diccionario con ISBN como clave y objeto Libro como valor
        self.usuarios = {}  # Diccionario con ID como clave y objeto Usuario como valor
        self.ids_unicos = set()  # Conjunto para asegurar IDs únicos

    # Añadir libro
    def agregar_libro(self, libro):
        if libro.isbn in self.libros:
            print("⚠️ El libro ya está registrado.")
        else:
            self.libros[libro.isbn] = libro
            print(f"✅ Libro agregado: {libro}")

    # Quitar libro
    def quitar_libro(self, isbn):
        if isbn in self.libros:
            eliminado = self.libros.pop(isbn)
            print(f"❌ Libro eliminado: {eliminado}")
        else:
            print("⚠️ No se encontró el libro con ese ISBN.")

    # Registrar usuario
    def registrar_usuario(self, usuario):
        if usuario.id_usuario in self.ids_unicos:
            print("⚠️ Ese ID de usuario ya está registrado.")
        else:
            self.usuarios[usuario.id_usuario] = usuario
            self.ids_unicos.add(usuario.id_usuario)
            print(f"✅ Usuario registrado: {usuario}")

    # Dar de baja usuario
    def baja_usuario(self, id_usuario):
        if id_usuario in self.usuarios:
            eliminado = self.usuarios.pop(id_usuario)
            self.ids_unicos.remove(id_usuario)
            print(f"❌ Usuario dado de baja: {eliminado}")
        else:
            print("⚠️ Usuario no encontrado.")

    # Prestar libro
    def prestar_libro(self, id_usuario, isbn):
        if id_usuario not in self.usuarios:
            print("⚠️ Usuario no encontrado.")
            return
        if isbn not in self.libros:
            print("⚠️ Libro no disponible en la biblioteca.")
            return

        usuario = self.usuarios[id_usuario]
        libro = self.libros.pop(isbn)  # Se saca de la biblioteca
        usuario.libros_prestados.append(libro)
        print(f"📚 Libro prestado: {libro.datos[0]} a {usuario.nombre}")

    # Devolver libro
    def devolver_libro(self, id_usuario, isbn):
        if id_usuario not in self.usuarios:
            print("⚠️ Usuario no encontrado.")
            return

        usuario = self.usuarios[id_usuario]
        for libro in usuario.libros_prestados:
            if libro.isbn == isbn:
                usuario.libros_prestados.remove(libro)
                self.libros[isbn] = libro  # Se regresa a la biblioteca
                print(f"🔙 Libro devuelto: {libro.datos[0]} por {usuario.nombre}")
                return
        print("⚠️ Ese libro no estaba prestado por el usuario.")

    # Buscar libros
    def buscar_libro(self, **criterio):
        print("🔎 Resultados de búsqueda:")
        for libro in self.libros.values():
            if ("titulo" in criterio and criterio["titulo"].lower() in libro.datos[0].lower()) or \
               ("autor" in criterio and criterio["autor"].lower() in libro.datos[1].lower()) or \
               ("categoria" in criterio and criterio["categoria"].lower() in libro.categoria.lower()):
                print(libro)

    # Listar libros prestados
    def listar_prestados(self, id_usuario):
        if id_usuario in self.usuarios:
            usuario = self.usuarios[id_usuario]
            print(f"📖 Libros prestados a {usuario.nombre}:")
            for libro in usuario.libros_prestados:
                print(libro)
        else:
            print("⚠️ Usuario no encontrado.")


# -----------------------------
# PRUEBAS DEL SISTEMA
# -----------------------------
if __name__ == "__main__":
    # Crear biblioteca
    biblio = Biblioteca()

    # Crear libros
    libro1 = Libro("Cien Años de Soledad", "Gabriel García Márquez", "Novela", "12345")
    libro2 = Libro("Don Quijote de la Mancha", "Miguel de Cervantes", "Clásico", "67890")
    libro3 = Libro("Python para Todos", "Raúl González", "Tecnología", "11223")

    # Agregar libros
    biblio.agregar_libro(libro1)
    biblio.agregar_libro(libro2)
    biblio.agregar_libro(libro3)

    # Crear usuarios
    usuario1 = Usuario("Ana Pérez", "U001")
    usuario2 = Usuario("Luis Gómez", "U002")

    # Registrar usuarios
    biblio.registrar_usuario(usuario1)
    biblio.registrar_usuario(usuario2)

    # Prestar libros
    biblio.prestar_libro("U001", "12345")
    biblio.prestar_libro("U002", "67890")

    # Listar libros prestados
    biblio.listar_prestados("U001")
    biblio.listar_prestados("U002")

    # Devolver un libro
    biblio.devolver_libro("U001", "12345")

    # Buscar libros por categoría
    biblio.buscar_libro(categoria="Tecnología")
