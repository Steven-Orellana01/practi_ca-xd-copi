nota = int(input("ingrese nota: "))

if (nota < 1 or nota>100):
    print("la nota tiene q estar en un rango del 1 al 100")
elif(nota >= 100):
    print("SOBRESALIENTE")
elif(nota>=70):
    print("APROBADO")
else:
    print("SUSPENDO")