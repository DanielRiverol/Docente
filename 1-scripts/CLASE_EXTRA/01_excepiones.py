# 1 - si ingreso 25 todo bien pero si engreso 'hola' se rompe el programa

edad = int(input("Ingresá tu edad: "))

print("Tu edad es:", edad)

# 2 para evitar esto usamos try except


try:
    edad = int(input("Ingresá tu edad: "))

    print("Tu edad es:", edad)

except:
    print("Ocurrió un error. Ingresá una edad válida.")

"""
3-Una excepción es un problema que ocurre mientras el programa se está ejecutando y que puede interrumpir su funcionamiento normal.

Hay diferentes tipos de excepciones.
- ValueError: cuando intentamos convertir un valor y no es posible.
- ZeroDivisionError: cuando intentamos dividir por cero.
- IndexError: cuando intentamos acceder a una posición inexistente de una lista.
- KeyError: cuando intentamos acceder a una clave inexistente de un diccionario.
- FileNotFoundError: cuando intentamos abrir un archivo que no existe.
"""


try:
    numero = int(input("Ingresá un número: "))

    resultado = 100 / numero

    print("Resultado:", resultado)

except ValueError:
    print("Tenés que ingresar un número válido.")

except ZeroDivisionError:
    print("No podemos dividir por cero.")

# else finally opcionales

try:
    numero = int(input("Ingresá un número: "))

    resultado = 100 / numero

except ValueError:
    print("Ingresaste un valor incorrecto.")

except ZeroDivisionError:
    print("No se puede dividir por cero.")

else:
    print("La operación se realizó correctamente.")
    print("Resultado:", resultado)

finally:
    print("Finalizó el proceso.")
