def dato ():
    BA = input("Ingrese que dato quiere agregar, base mayor (B) o el Area del trapecio (A): ")
    return BA
dato()
b = float(input("digite el valor de la base menor: "))
a = float(input("digite el valor de la altura del trapecio: "))

def solucion (BA):
    if BA == "B":
        B = float(input("Digite el valor de la base mayor: "))
        A = ((B + b) * a) // 2
        print ()
        print ("El area del trapecio es: ", A)
    
    elif BA == "A":
        A = float(input("Digite el valor del area del trapecio: "))
        B = ((2 * A) // a) - b
        print()
        print("El valor de la base mayor es: ", B)
    else:
        print ("Porfavor digite uno de los dos valores para hacer el caculo (A) o (B)")
        dato()

solucion()

