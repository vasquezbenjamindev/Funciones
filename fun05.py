#Calcula propina, propina * porcentaje

#Funicion de la propina
def calcular_propina(cuen, por):
    propina = cuen * (por / 100)
    return round(propina, 2)
# Entrada de los vlores necesarios
c = float(input("Ingrese el monto de a cuenta: "))
p = float(input("Ingrese el procentaje de la propina "))
#Devolvemos los vallores
print(f"La propina es:{calcular_propina(c, p)} para el monto de {c}")