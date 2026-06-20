#Calcular promedio de notas de un estudiante
def calcularPromedio(notas):
    promedio = sum(notas) / len(notas)
    return round(promedio, 1)
#Leemos ls datos del estudiante
nombre = input("Digite el nombre de estudiantes: ")
n = int(input("Digite la cantidad de notas a procesar: "))
notasEstudiante = []
for i in range(n):
    print(f"Nota {i+1}: ")
    notasEstudiante.append(float(input("Digite las notas: ")))
print(f"Estudiante: {nombre}")
print(f"Notas: {notasEstudiante}")
print(f"Promedio {calcularPromedio(notasEstudiante)}")
