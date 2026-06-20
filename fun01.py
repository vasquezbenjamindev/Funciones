# Calcular precio con IVA
#Definimos la funcion que nos devolvera el precio de un articulo con IVA incluido
def calcularPrecioConIVA(precio):
    total = precio * 1.13
    return round(total, 2)
#Comprobamos la funcion con calcularPrecioConIVA 
precioProducto = float(input("Digite el precio del producto: "))
print(f"Precio del producto: {precioProducto}")
print(f"Precio con IVA: {calcularPrecioConIVA(precioProducto)}")