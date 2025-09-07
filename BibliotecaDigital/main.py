# -----------------------------
# PRUEBAS EXTRA DEL SISTEMA
# -----------------------------
print("\n--- 🔹 PRUEBAS EXTRA ---")

# Intentar registrar un usuario con el mismo ID
usuario_duplicado = Usuario("María López", "U001")
biblio.registrar_usuario(usuario_duplicado)

# Intentar agregar un libro con el mismo ISBN
libro_duplicado = Libro("Otro título", "Otro autor", "Otro", "12345")
biblio.agregar_libro(libro_duplicado)

# Intentar prestar un libro que no existe
biblio.prestar_libro("U001", "99999")

# Intentar devolver un libro que no estaba prestado
biblio.devolver_libro("U002", "11223")

# Dar de baja a un usuario existente
biblio.baja_usuario("U002")

# Intentar dar de baja a un usuario inexistente
biblio.baja_usuario("U999")

# Buscar por título
biblio.buscar_libro(titulo="Don Quijote")

# Buscar por autor
biblio.buscar_libro(autor="Gabriel García Márquez")
