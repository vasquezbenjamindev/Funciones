#Conversor de edad de perro

#Creamos la funcion necesaria
def edad_perro(edad):   
    if edad <= 0:
        return 0
    elif edad == 1:
        return 15
    elif edad == 2:
        return 24
    else:
        return 24 + (edad - 2) * 5
#Entrada de la edad
edadp = int(input("Digite cuantos años tiene su perro: "))
#Devolemos las edades
print(f"La edad de su perro ({edadp}) en años perrunos es: {edad_perro(edadp)}")

