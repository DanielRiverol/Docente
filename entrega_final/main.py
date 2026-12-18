import sqlite3


# ==========================================
# CONFIGURACIÓN DE LA BASE DE DATOS
# ==========================================
def crear_tabla():
    """Crea la base de datos y la tabla si no existen."""
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    # Se crea la tabla con las columnas solicitadas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT
        )
    """)

    conexion.commit()
    conexion.close()


# ==========================================
# FUNCIONES DEL CRUD Y REPORTES
# ==========================================
def registrar_producto():
    """Pide los datos al usuario y guarda un nuevo producto."""
    print("\n--- REGISTRAR NUEVO PRODUCTO ---")
    nombre = input("Nombre del producto: ")
    descripcion = input("Descripción: ")
    cantidad = int(input("Cantidad disponible: "))
    precio = float(input("Precio: "))
    categoria = input("Categoría: ")

    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    # Usamos signos de interrogación (?) para evitar inyecciones SQL
    cursor.execute(
        """
        INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
    """,
        (nombre, descripcion, cantidad, precio, categoria),
    )

    conexion.commit()
    conexion.close()
    print("¡Producto registrado con éxito!")


def mostrar_productos():
    """Muestra todos los productos registrados en la base de datos."""
    print("\n--- LISTA DE PRODUCTOS ---")
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()  # Obtiene todos los registros

    if len(productos) == 0:
        print("No hay productos registrados en el inventario.")
    else:
        for p in productos:
            print(
                f"ID: {p[0]} | Nombre: {p[1]} | Cantidad: {p[3]} | Precio: ${p[4]} | Categoría: {p[5]}"
            )

    conexion.close()


def actualizar_producto():
    """Actualiza la cantidad y precio de un producto usando su ID."""
    print("\n--- ACTUALIZAR PRODUCTO ---")
    mostrar_productos()  # Mostramos la lista para que el usuario vea los IDs

    id_producto = int(input("\nIngresa el ID del producto a actualizar: "))
    nueva_cantidad = int(input("Nueva cantidad: "))
    nuevo_precio = float(input("Nuevo precio: "))

    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    cursor.execute(
        """
        UPDATE productos 
        SET cantidad = ?, precio = ? 
        WHERE id = ?
    """,
        (nueva_cantidad, nuevo_precio, id_producto),
    )

    conexion.commit()
    conexion.close()
    print("¡Producto actualizado correctamente!")


def eliminar_producto():
    """Elimina un producto de la base de datos usando su ID."""
    print("\n--- ELIMINAR PRODUCTO ---")
    id_producto = int(input("Ingresa el ID del producto que deseas eliminar: "))

    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))

    conexion.commit()
    conexion.close()
    print("¡Producto eliminado del inventario!")


def buscar_producto():
    """Busca un producto por su ID."""
    print("\n--- BUSCAR PRODUCTO ---")
    id_producto = int(input("Ingresa el ID del producto a buscar: "))

    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos WHERE id = ?", (id_producto,))
    producto = cursor.fetchone()  # Obtiene un solo registro

    if producto:
        print("\nProducto encontrado:")
        print(f"ID: {producto[0]}")
        print(f"Nombre: {producto[1]}")
        print(f"Descripción: {producto[2]}")
        print(f"Cantidad: {producto[3]}")
        print(f"Precio: ${producto[4]}")
        print(f"Categoría: {producto[5]}")
    else:
        print("No se encontró ningún producto con ese ID.")

    conexion.close()


def reporte_bajo_stock():
    """Muestra los productos que tienen una cantidad igual o menor al límite especificado."""
    print("\n--- REPORTE DE BAJO STOCK ---")
    limite = int(input("Ingresa el límite de cantidad para el reporte: "))

    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos WHERE cantidad <= ?", (limite,))
    productos = cursor.fetchall()

    if len(productos) == 0:
        print("No hay productos con stock igual o por debajo de ese límite.")
    else:
        print(f"\nProductos con {limite} o menos unidades:")
        for p in productos:
            print(f"ID: {p[0]} | Nombre: {p[1]} | Stock actual: {p[3]}")

    conexion.close()


# ==========================================
# MENÚ PRINCIPAL
# ==========================================
def menu_principal():
    """Muestra el menú y gestiona la interacción con el usuario."""
    crear_tabla()  # Nos aseguramos de que la tabla exista al iniciar

    while True:
        print("\n" + "=" * 30)
        print(" 📦 SISTEMA DE INVENTARIO 📦")
        print("=" * 30)
        print("1. Registrar nuevo producto")
        print("2. Mostrar todos los productos")
        print("3. Actualizar producto (por ID)")
        print("4. Eliminar producto (por ID)")
        print("5. Buscar producto (por ID)")
        print("6. Reporte de bajo stock")
        print("7. Salir")

        opcion = input("\nElige una opción (1-7): ")

        if opcion == "1":
            registrar_producto()
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            actualizar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            buscar_producto()
        elif opcion == "6":
            reporte_bajo_stock()
        elif opcion == "7":
            print("¡Saliendo del sistema! Hasta luego.")
            break
        else:
            print("Opción no válida. Por favor, intenta de nuevo.")


# ==========================================
# PUNTO DE ENTRADA DEL PROGRAMA
# ==========================================
if __name__ == "__main__":
    menu_principal()
