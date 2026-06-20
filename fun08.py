# Calculadora de boletos de autobús

#hacemos la funcion
def costo_viaje(km):
    return km * 0.15
#ingresams la distancia
km1 = float(input("Ingrese los kilometros de viaje: "))
#Devolvemos valores
print(f"El costo del pasaje es de {costo_viaje(km1)}")
