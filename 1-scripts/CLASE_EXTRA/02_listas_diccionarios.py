# 1
productos = ["Teclado", "Mouse", "Monitor"]

print(productos)

# 2
productos = ["Teclado", "Mouse", "Monitor"]

for producto in productos:
    print(producto)


# 3
productos = ["Teclado", "Mouse", "Monitor"]

productos.append("Auriculares")

print(productos)

# 4

print("Cantidad de productos:", len(productos))
######################
# diicionarios

producto = {"nombre": "Teclado", "precio": 25000, "stock": 10}

print(producto)


print(producto["nombre"])
print(producto["precio"])
print(producto["stock"])

# agregar

producto["categoria"] = "Periféricos"

print(producto)
# 5

productos = [
    {"nombre": "Teclado", "precio": 25000, "stock": 10},
    {"nombre": "Mouse", "precio": 12000, "stock": 25},
    {"nombre": "Monitor", "precio": 150000, "stock": 5},
]

for producto in productos:
    print("Nombre:", producto["nombre"])
    print("Precio:", producto["precio"])
    print("Stock:", producto["stock"])
    print("----------------------")

# 6

productos = ["Teclado", "Mouse", "Monitor"]


def mostrar_productos():
    for producto in productos:
        print(producto)


mostrar_productos()

# 7

productos = []


def agregar_producto():
    nombre = input("Ingresá el nombre del producto: ")

    productos.append(nombre)

    print("Producto agregado correctamente.")


agregar_producto()

print(productos)

# # 8

productos = []


def agregar_producto():
    nombre = input("Nombre del producto: ")

    try:
        precio = float(input("Precio: "))
        stock = int(input("Stock: "))

    except ValueError:
        print("El precio y el stock deben ser números.")
        return

    producto = {"nombre": nombre, "precio": precio, "stock": stock}

    productos.append(producto)

    print("Producto agregado correctamente.")


def mostrar_productos():
    for producto in productos:
        print(producto["nombre"], "-", producto["precio"])


agregar_producto()
mostrar_productos()
