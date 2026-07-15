# Saber si una particula logra cruzar por el acelerador de particulas
print ("####################SIMULADOR DE ACELERADOR DE PARTICULAS####################")

print("Digite los datos para la operación")
print ()
enerinicial = float(input("ingrese la energia inicial de la particula que será inyectada en el acelerador: Asegurese que sea mayor que 0"))
compuertas = int(input("digite el numero de compuertas que contiene el acelerador: "))
Eimp = float(input("ingrese el impulso que se le agregara a la particula en la compuerta A: "))
Efreno = float(input("digite el valor que se le restara a la particula por la resistencia magnetica: "))

r = 0 #contador de la lista de las compuertas.
d = 0 #contador del tipo de las compuertas

list = []
while d < compuertas:
    x = input("ingrese el tipo de compuerta que es: A, P, o R: ")
    if x == "A" or x == "P" or x == "R":
        list.append (x)
        d = d + 1
    else:
        print ("Error: Porfavor ingrese el tipo de compuerta disponible. A, P o R")


print ("Lista de las compuertas que contiene el acelerador")
print (list)

if enerinicial > 0:
    Particula = True
    while r < len(list) and Particula == True:
        tipo = list[r]

        #logica de la compuerta tipo A
        if tipo == "A":
            print ("---------------------------------------------------------------------------------------")
            print ("Compuerta ",r)
            print("tipo: ",tipo,". Aceleradora")
            print ("La particula entró con ",enerinicial," de energia")
            if enerinicial >= 15.0:
                enerinicial = enerinicial + Eimp
                print ("Aumento de energia para la particula en ",Eimp," J")
            else:
                perdida = 0.5 * Eimp
                enerinicial = enerinicial + perdida
                print ("Atención: Energia de la particula por debajo de 15 J.") 
                print ("El iman pierde un 50 porciento de eficiencia.")
                print ("Energia añadida solo ",perdida," J")
            print ("Energia de salida de la particula por la compuerta ",tipo," es ",enerinicial," J")
            print ("---------------------------------------------------------------------------------------")

        #Logica de la compuerta tipo P
        elif tipo == "P":
            print ("------------------------------------------------------------------------------------------------------------")
            print ("Compuerta ",r)
            print("tipo: ",tipo,". Pasiva")
            print ("La particula entró con ",enerinicial," de energia")
            enerinicial = enerinicial - Efreno
            print ("Disipación de la energia de la particula en ",Efreno," J debido a la resistencia magnética de la compuerta ")
            print ("Energia de salida de la particula por la compuerta ",tipo," es ",enerinicial," J")
            print ("------------------------------------------------------------------------------------------------------------")

        #Logica de la compuerta tipo R:
        elif tipo == "R":
            print ("--------------------------------------------------------------------------------------")
            print ("Compuerta ",r)
            print("tipo: ",tipo,". Resonante")
            print ("La particula entró con ",enerinicial," de energia")
            if int(enerinicial) % 2 == 0:
                enerinicial = enerinicial * 1.2
                print ("Parte entera de la energia de la particula PAR: ")
                print ("Multiplicando factor de amplificación de 1.2 para la particula")
            else:
                enerinicial = enerinicial - 5.0
                print ("Atención: Interferencia destructiva")
                print ("Parte entera de la energia de la particula IMPAR")
                print ("Penalización: Energia de la particula menos 5.0 J ")
            print ("Energia de salida de la particula por la compuerta ",tipo," es ",enerinicial," J")
            print ("--------------------------------------------------------------------------------------")

        if enerinicial <= 0:
            print ("ATENCIÓN: COLAPSO ENERGETICO!!!")
            print ("Falta de energia: Particula detenida")
            print ("Total de compuertas alcanzadas por la particula: ",r)
            Particula = False
        elif enerinicial >= 1.0 and enerinicial <= 5.0:
            print ("PARTICULA DESTRUIDA: ORBITA INESTABLE!!!")
            print ("Total de compuertas alcanzadas por la particula: ",r)
            Particula = False

        r = r + 1
    if r == compuertas:
        print ("EXITO: La particula logró recorrer todas las compuertas")

print ("La energia total de la particula es: ",enerinicial)