def segundos_a_tiempo(seg):
    horas= seg // 3600
    seg = seg % 3600
    minutos = seg // 60
    segundos = seg % 60
    return (horas) +" horas, "+ (minutos) +" minutos y "+ (segundos) +" segundos"
dato=int(input("Ingrese los segundos: "))
print(segundos_a_tiempo(dato))