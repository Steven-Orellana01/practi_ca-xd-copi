nota_1 = int(input("ingrese el primer numero: "))
nota_2 = int(input("ingrese el segundo numero: "))
nota_3= int(input("ingrese el tercer numero: "))

promedio = (nota_1 + nota_2 + nota_3) /3

print(f"su promedio es: {promedio}" )

if promedio >= 7:
    print("usted aprobo la materia...")
else:
    print ("no aprobo la materia")

