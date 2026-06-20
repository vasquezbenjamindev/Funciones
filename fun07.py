#Verificador de contraseña básica
# #creamos la funcion
def es_contrasena_segura(con):
    return len(con) >= 8
#Ingreso de la contra
psw = input("Digite su contraseña :p (8 caracteres >:v ): ")

#Devolvemos la verificacion

while es_contrasena_segura(psw) == False:
    print(f"Su contrasea: {psw} cumpple con tener 8 caracteres: {es_contrasena_segura(psw)}")
    psw = input("Digite su contraseña :p (8 caracteres >:v ): ")
print(f"Su contrasea: {psw} cumpple con tener 8 caracteres: Excelente")



