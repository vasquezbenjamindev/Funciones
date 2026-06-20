def saludar(nombre, hora):
    if hora < 12:
        return f"¡Buenos días, {nombre}!"
    elif hora < 18:
        return f"¡Buenas tardes, {nombre}!"
    else:
        return f"¡Buenas noches, {nombre}!"
n = input("Digite el nombre: ")
h = float(input("¿Que horas son? sistema horario 24 horas: "))
print(saludar(n, h))