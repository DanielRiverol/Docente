# 1

archivo = open("mensaje.txt", "w")

archivo.write("Hola, estamos aprendiendo Python.")

archivo.close()

# 2
archivo = open("alumnos.txt", "w")

archivo.write("Ana\n")
archivo.write("Pedro\n")
archivo.write("Lucía\n")

archivo.close()


# 3

nombre = input("Ingresá tu nombre: ")

archivo = open("usuario.txt", "w")

archivo.write("Nombre: " + nombre)

archivo.close()

print("Información guardada.")


# 4 READ

archivo = open("alumnos.txt", "r")

contenido = archivo.read()

print(contenido)

archivo.close()

# 5

archivo = open("alumnos.txt", "r")

for linea in archivo:
    print(linea)

archivo.close()

# 6 append

archivo = open("alumnos.txt", "a")

archivo.write("Marcos\n")

archivo.close()

"""
Entonces, tenemos tres modos principales que debemos recordar:
Modo	Descripción
"w"	Escribe y reemplaza el contenido anterior.
"r"	Abre un archivo para leerlo.
"a"	Agrega información al final.
"""
# 7 moderna
with open("mensaje.txt", "w") as archivo:
    archivo.write("Hola desde Python.\n")
    archivo.write("Estamos trabajando con archivos.")

print("Archivo guardado correctamente.")


# 8 si no existe
with open("clientes.txt", "r") as archivo:
    contenido = archivo.read()

print(contenido)

# capturando excepciones
try:
    with open("clientes.txt", "r") as archivo:
        contenido = archivo.read()

    print(contenido)

except FileNotFoundError:
    print("El archivo todavía no existe.")

except PermissionError:
    print("No tenemos permisos para leer el archivo.")
