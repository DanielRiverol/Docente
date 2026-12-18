# Lista donde guardaremos los productos
compras = []

# Variable para controlar el programa
ejecutando = True

while ejecutando:

    print("\n--- LISTA DE COMPRAS ---")
    print("1 - Agregar producto")
    print("2 - Ver productos")
    print("3 - Eliminar producto")
    print("4 - Salir")

    opcion = input("Elegí una opción: ")

    # AGREGAR PRODUCTO
    if opcion == "1":

        producto = input("Ingresá el nombre del producto: ")

        compras.append(producto)

        print("Producto agregado correctamente")

    # VER PRODUCTOS
    elif opcion == "2":

        if len(compras) == 0:
            print("La lista está vacía")

        else:
            print("\nProductos en la lista:")

            for i in range(len(compras)):
                print(f"{i + 1} - {compras[i]}")

    # ELIMINAR PRODUCTO
    elif opcion == "3":

        if len(compras) == 0:
            print("No hay productos para eliminar")

        else:

            print("\nProductos actuales:")

            for i in range(len(compras)):
                print(f"{i + 1} - {compras[i]}")

            numero = int(input("Ingresá el número del producto a eliminar: "))

            if numero >= 1 and numero <= len(compras):

                producto_eliminado = compras.pop(numero - 1)

                print(f"Se eliminó: {producto_eliminado}")

            else:
                print("Número inválido")

    # SALIR
    elif opcion == "4":

        print("Programa finalizado")
        ejecutando = False

    # OPCIÓN INVÁLIDA
    else:
        print("Opción incorrecta")
