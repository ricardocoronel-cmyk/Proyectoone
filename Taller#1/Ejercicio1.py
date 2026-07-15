# Resolucion de operaciones



def op1 ():
    A = float(input("ingrese valor de A: "))
    opera = (A - 5)
    if opera == 0:
        print ("Error, dividiendo entre 0")
        print("ingrese otro valor")
        print()
        op1()
    else:
        r = (100 - 200) // opera

        print ("100 - 200")
        print ("---------")
        print ("",A,"- 5")
        print()

        print ("El resultado del punto A es: ",r)

def op2 ():
    A = float(input("digite el valor de A: "))
    r = 15 - ((A**2) // 3)
    print ("El resultado de la operación del punto B es: ",r)

def op3 ():
    A = float(input("ingrese el valor de A: "))
    B = float(input("ingrese el valor de B: "))
    C = float(input("ingrese el valor de C: "))
    r = (A**2) + (B**2) - (35*C)
    print ("El resultado final del punto C es: ",r)

def op4 ():
    x = float (input("digite el valor de x: "))
    r = (5 *(x**2)) - (3 * x) + (5)
    print ("El resultado final del punto D es: ",r)

def op5 ():
    a = float(input("ingrese el valor de a: "))
    b = float(input("ingrese el valor de b: "))
    r = (a**0.5) + ((b**3)**0.5)
    print ("El resultado del punto E es: ",r)

def op6 ():
    a = float(input("Ingrese el valor de a: "))
    r = (a**10) - 5
    print ("El resultado del punto F es: ",r)

def menu ():
    while True:
        print ("----------------------------------------------------------")
        print ("Hola, porfavor digite que punto quiere que se resulva: ")
        print()
        print ("1. Punto A")
        print ("2. Punto B")
        print ("3. Punto C")
        print ("4. Punto D")
        print ("5. Punto E")
        print ("6. Punto F")
        print ("7. Salir")
        print()
        opc = int(input("que opcion desea elegir: "))
        print ("----------------------------------------------------------")

        if opc == 1:
            op1 ()
        
        elif opc == 2:
            op2 ()
        
        elif opc == 3:
            op3()

        elif opc == 4:
            op4 ()
        
        elif opc == 5:
            op5 ()

        elif opc == 6:
            op6 ()
        
        elif opc == 7:
            print("Muchas gracias por su participación")
            print("Esperamos haber resuelto sus dudas")

menu()

