# Devuelve el resultado segun la nota
def obtener_calificacion(n):
    if n>=9:
        return "Sobresaliente"
    if n>=8:
        return "Muy Bueno"
    if n>=7:
        return "Bueno"
    if n>=6:
        return "Aprobado"

    return "Reprobado"
nota=float(input("Ingrese la nota: "))
print("Calificacion:",obtener_calificacion(nota))