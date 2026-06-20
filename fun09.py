#Mensaje según el clima

#creamos la funcion 
def recomendacion_clima(temperatura):
    if temperatura < 15:
        return "Abrígate bien"
    elif temperatura <= 25:
        return "Clima agradable"
    else:
        return "Hace calor, usa protector solar"
#ingresamos el valor de la temperatura
temp = int(input("Ingresa el valor de la temperatura(Grados C°): "))
#Devolvemos el valor   
print(recomendacion_clima(temp)) 