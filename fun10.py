#Calculadora de IMC (Índice de Masa Corporal)

#creamos la funcion
def calcular_imc(kg,m):
    resultado=round(kg/(m**2),2)
    if resultado<18.5:
        estado="Bajo peso"
    elif resultado<25:
        estado="Peso normal"
    elif resultado<30:
        estado="Sobrepeso"
    else:
        estado="Obesidad"
    return resultado,estado
peso=65
altura=1.70
imc,tipo=calcular_imc(peso,altura)
print("IMC:",imc)
print("Estado:",tipo)