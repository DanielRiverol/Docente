contactos = []


def agregar_contacto():
    nombre = input("Ingresá el nombre: ")
    telefono = input("Ingresá el teléfono: ")

    contacto = {"nombre": nombre, "telefono": telefono}

    contactos.append(contacto)

    print("Contacto agregado correctamente.")


def mostrar_contactos():
    if not contactos:
        print("No hay contactos registrados.")
        return

    print("\n--- AGENDA DE CONTACTOS ---")

    for contacto in contactos:
        print("Nombre:", contacto["nombre"])
        print("Teléfono:", contacto["telefono"])
        print("----------------------")


def guardar_contactos():
    try:
        with open("contactos.txt", "w", encoding="utf-8") as archivo:

            for contacto in contactos:
                archivo.write(contacto["nombre"] + "\n")
                archivo.write(contacto["telefono"] + "\n")
                archivo.write("----------------------\n")

        print("Contactos guardados correctamente.")

    except OSError:
        print("No se pudieron guardar los contactos.")


def leer_contactos():
    try:
        with open("contactos.txt", "r", encoding="utf-8") as archivo:
            contenido = archivo.read()

        if contenido:
            print("\n--- CONTACTOS GUARDADOS ---")
            print(contenido)
        else:
            print("El archivo está vacío.")

    except FileNotFoundError:
        print("Todavía no existe el archivo de contactos.")


while True:
    print("\n--- AGENDA DE CONTACTOS ---")
    print("1. Agregar contacto")
    print("2. Mostrar contactos")
    print("3. Guardar contactos")
    print("4. Leer archivo de contactos")
    print("5. Salir")

    opcion = input("Seleccioná una opción: ")

    if opcion == "1":
        agregar_contacto()

    elif opcion == "2":
        mostrar_contactos()

    elif opcion == "3":
        guardar_contactos()

    elif opcion == "4":
        leer_contactos()

    elif opcion == "5":
        print("Hasta luego.")
        break

    else:
        print("Opción incorrecta.")
