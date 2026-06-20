
def precio_final(precio,cant):
    total=precio*cant
    if cant>=10:
        total=total-(total*0.10)
    elif cant>=5:
        total=total-(total*0.05)
    return round(total,2)

precio=float(input("Precio por unidad: "))
cant=int(input("Cantidad a comprar: "))
print("Total a pagar: $",precio_final(precio,cant))