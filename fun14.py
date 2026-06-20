def ahorro_futuro(ahorro,meses,interes):
    dinero=0
    for i in range(meses):
        dinero+=ahorro
        dinero *= 1 + interes
    return round(dinero,2)
ahorro=float(input("Ahorro mensual: "))
meses=int(input("Cantidad de meses: "))
interes=float(input("Interes mensual (ejemplo 0.01): "))
print("Total acumulado: $",ahorro_futuro(ahorro,meses,interes))