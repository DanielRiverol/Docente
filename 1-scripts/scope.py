variable = "Hola"

presupuesto = 100  # Pizarra en el pasillo (Global)
print(
    f"Valor de la variable global 'presupuesto' al inicio del programa: {presupuesto}"
)


def empleado_comun():
    presupuesto = 200  # Escribe en su cuaderno (Local). La pizarra sigue en 100.
    print(
        f"Valor de la variable local 'presupuesto' al llamar a la función: {presupuesto}"
    )


empleado_comun()


def jefe():
    global presupuesto  # Avisa que va a salir al pasillo a usar la pizarra
    presupuesto = 500  # Cambia el valor en la pizarra. Ahora es 500 para todos.
    print(
        f"Valor de la variable local 'presupuesto' al llamar a la función: {presupuesto}"
    )


jefe()
print(
    f"Valor de la variable global 'presupuesto' al finalizar el programa: {presupuesto}"
)
