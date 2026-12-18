import sqlite3


def inicializar_db():
    conexion = sqlite3.connect("instituto.db")
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alumnos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            edad INTEGER,
            curso TEXT NOT NULL,
            email TEXT UNIQUE
        )
    """)

    conexion.commit()
    conexion.close()

    print("Base de datos inicializada correctamente.")


def agregar_alumno():
    print("\n=== Registrar Alumno ===")

    nombre = input("Nombre: ").strip().capitalize()
    apellido = input("Apellido: ").strip().capitalize()
    edad = input("Edad: ").strip()
    curso = input("Curso: ").strip().upper()
    email = input("Email: ").strip().lower()

    try:
        conexion = sqlite3.connect("instituto.db")
        cursor = conexion.cursor()

        cursor.execute(
            """
            INSERT INTO alumnos (nombre, apellido, edad, curso, email)
            VALUES (?, ?, ?, ?, ?)
        """,
            (nombre, apellido, int(edad), curso, email),
        )

        conexion.commit()
        conexion.close()

        print("Alumno registrado correctamente.")

    except ValueError:
        print("Error: la edad debe ser un número.")

    except sqlite3.IntegrityError:
        print("Error: ese email ya está registrado.")

    except sqlite3.Error:
        print("Error al guardar el alumno en la base de datos.")


def consultar_alumnos():
    print("\n=== Lista de Alumnos ===")

    try:
        conexion = sqlite3.connect("instituto.db")
        cursor = conexion.cursor()

        cursor.execute("SELECT * FROM alumnos")
        alumnos = cursor.fetchall()

        if len(alumnos) == 0:
            print("No hay alumnos registrados.")
        else:
            for alumno in alumnos:
                print(alumno)

        conexion.close()

    except sqlite3.Error:
        print("Error al consultar la base de datos.")


def eliminar_alumno():
    print("\n=== Eliminar Alumno ===")

    try:
        id_alumno = int(input("Ingresá el ID del alumno: "))

        conexion = sqlite3.connect("instituto.db")
        cursor = conexion.cursor()

        cursor.execute("DELETE FROM alumnos WHERE id = ?", (id_alumno,))

        conexion.commit()

        if cursor.rowcount > 0:
            print("Alumno eliminado correctamente.")
        else:
            print("No existe un alumno con ese ID.")

        conexion.close()

    except ValueError:
        print("Error: ingresá un ID numérico.")

    except sqlite3.Error:
        print("Error al eliminar el alumno.")


def menu():
    inicializar_db()

    while True:
        print("\n=== GESTIÓN DE ALUMNOS ===")
        print("1. Registrar alumno")
        print("2. Consultar alumnos")
        print("3. Eliminar alumno")
        print("4. Salir")

        opcion = input("Seleccioná una opción: ")

        if opcion == "1":
            agregar_alumno()

        elif opcion == "2":
            consultar_alumnos()

        elif opcion == "3":
            eliminar_alumno()

        elif opcion == "4":
            print("¡Hasta luego!")
            break

        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    menu()
