# Depreciación anual de un automovil

coste0 = 20000
vida_util = 6
valor_recuperación = 2000
DA = 0
año = 2026

cont = 0
print ("-------------------------------------------------------------------------------------------")
print ("     año     #     Depreciacion      #      Depreciacion anual      #      Valor anual")
while cont < vida_util:

    # Calculo de la depreciacion
    D = (coste0 - valor_recuperación) / vida_util
    
    #Calculo de la depresiacion acumulada
    DA = DA + D
    
    # Calculo de valor anual
    VA = coste0 - DA
    
    print ("   ",año,"   #        ",D,"          #            ",DA,"            #        ",VA,"")
    print ("-------------------------------------------------------------------------------------------")

    cont = cont + 1
    año = año + 1

