# lista_peliculas = [
#     "Matrix",
#     "Rescatando al soldado Ryan",
#     "Náufrago",
#     "Titanic",
#     "El Conde de Montecristo",
# ]
# print(lista_peliculas)
# for pelicula in lista_peliculas:
#     print(pelicula)

# print(lista_peliculas[0])

# print(f"Original: {lista_peliculas}")
# lista_peliculas.append("Gladiador")
# print(f"Después de append: {lista_peliculas}\n")
# # reasignacion
# lista_peliculas[4] = "Otra peli"
# print(lista_peliculas)


# print(f"Original: {lista_peliculas}")
# lista_peliculas.insert(1, "Interestelar")  # Insertar en la posición 1
# print(f"Después de insert (en índice 1): {lista_peliculas}\n")
# # slicing
# print(lista_peliculas[:2])


# # concatenar
# lista_peliculas2 = ["El hobbit", "Harry Potter y la cámara de los secretos"]

# if lista_peliculas != lista_peliculas2:
#     lista_peliculas3 = lista_peliculas + lista_peliculas2
#     print(lista_peliculas3)

# # METODOS
# # append
# frutas = ["manzana", "banana"]
# frutas.append("naranja")
# print(frutas)
# # Resultado: ['manzana', 'banana', 'naranja']

# # insert
# colores = ["rojo", "azul"]
# colores.insert(1, "verde")  # Inserta "verde" en la posición 1
# print(colores)
# # Resultado: ['rojo', 'verde', 'azul']

# # remove
# numeros = [1, 2, 3, 2]
# numeros.remove(2)
# print(numeros)
# # Resultado: [1, 3, 2]

# # sort
# letras = ["c", "a", "b"]
# letras.sort()
# print(letras)
# # Resultado: ['a', 'b', 'c']

# # Reemplazar 2 películas por 1
# lista_peliculas[0:2] = ["Star Wars: Episodio IV"]
# # Resultado: ['Star Wars: Episodio IV', 'Náufrago', 'Titanic', 'El Conde de Montecristo']
# Lista de lenguajes de programación
lenguajes = ["Python", "JavaScript", "Node.js", "C#"]

# Recorrido simple: obtenemos el valor directamente
print("--- Lista de Lenguajes ---")
for lenguaje in lenguajes:
    print(f"Tecnología: {lenguaje}")

# Recorrido con índice: útil si necesitamos saber la posición (usando enumerate)
for indice, valor in enumerate(lenguajes):
    print(f"Posición {indice}: {valor}")

frutas = ["manzana", "banana"]

# 1. Agregar al final
frutas.append("pera")

# 2. Insertar en una posición específica (índice, valor)
frutas.insert(1, "naranja")

# 3. Eliminar por valor
frutas.remove("banana")

# 4. Eliminar el último y devolverlo (muy usado en pilas/queues)
ultima = frutas.pop()

print(f"Lista final: {frutas}")  # Salida: ['manzana', 'naranja']
print(f"Fruta eliminada con pop: {ultima}")


numeros = [45, 1, 78, 4, 12, 9]

# Opción A: Modificar la lista original (Método .sort)
numeros.sort()
print(f"Orden ascendente (original): {numeros}")

# Opción B: Orden descendente
numeros.sort(reverse=True)
print(f"Orden descendente (original): {numeros}")

# Opción C: Crear una nueva lista sin tocar la original (Función sorted)
precios = [100, 50, 200]
precios_ordenados = sorted(precios)
print(f"Original intacta: {precios}")
print(f"Nueva lista ordenada: {precios_ordenados}")


print('='*18)
frutas = "naranja,pera,kiwi,manzana,uva"
print(frutas.split(","))
for fruta in frutas.split(","):
    print(f"Buscando: {fruta}")

    # Condición para detener el bucle
    if fruta == "manzana":
        print("¡Encontré la manzana!")
        break
