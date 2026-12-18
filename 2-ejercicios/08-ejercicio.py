"""
Ahorro
"""

# objetivo = float(input("¿Cuánto dinero querés ahorrar?:"))
# ahorrado = 0

# while ahorrado < objetivo:
#     cantidad_ahorro = float(input("Ingresa el monto que vas a ahorrar"))
#     ahorrado += cantidad_ahorro
#     if ahorrado < objetivo:
#         print("No llegaste a tu objetivo")

# print(f"Felicitaciones!!! LLegaste al objetivo. Ahorraste ${ahorrado}")

# con else
# numeros = [1, 5, 8, 12, 3]
# # buscando = 99
# buscando = 8
# indice = 0

# while indice < len(numeros):
#     if numeros[indice] == buscando:
#         print(f"El número {buscando} se encontró en la posición {indice}.")
#         break
#     indice += 1
# else:
#     print(f"El número {buscando} no se encontró en la lista.")

# # Si cambias buscando = 10, se ejecutará el 'else'


mes_actual = 1
total_ingresos = 0.0

print("--- Registro de Ingresos Mensuales ---")

while mes_actual <= 6:
    # Solicitamos el ingreso y lo convertimos a un número decimal (float)
    ingreso = float(input(f"Ingresá el monto para el mes {mes_actual}: $"))
    
    # Validamos si el número es negativo
    if ingreso < 0:
        print("⚠️ Valor no válido. Los ingresos no pueden ser negativos. Volvé a ingresar el dato.\n")
        # Al usar 'continue', saltamos a la siguiente vuelta del bucle 
        # SIN sumar al total y SIN avanzar al siguiente mes.
        continue 
    
    # Si llegamos acá, significa que el número es válido (positivo o cero)
    total_ingresos += ingreso  # Acumulamos el ingreso al total
    mes_actual += 1            # Avanzamos al siguiente mes

# Una vez que termina el bucle de 6 meses, hacemos los cálculos finales
promedio_mensual = total_ingresos / 6

print("\n--- Resumen de los 6 meses ---")
print(f"Total acumulado: ${total_ingresos:.2f}")
print(f"Promedio mensual: ${promedio_mensual:.2f}")