
compuertas = 3


r = 0





list = []
while r < compuertas:
    x = input("ingrese el tipo de compuerta que es: A, P, o R: ")
    if x == "A" or x == "P" or x == "R":
        list.append (x)
        r = r + 1
    else:
        print ("Error")
        
    

