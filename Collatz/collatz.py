# Genera la secuencia de Collatz de un numero entero positivo dado
#
# Dentro del rango de los enteros positivo comprendidos entre 1 y
# 1000000 genera su secuencia de Collatz e indica cual de los números base
# produce la secuencia mas larga

def CollatzSequence(n):
    """ Genera la secuencia de Collatz de un número dado """
    r = n
    seq = [n]
    while r > 1:    
        if not n % 2:
            r = int(n / 2)
        else:
            r =  int(3 * n + 1)
        if r >= 1:
            seq.append(r)
            n = r       
    return seq

def CollSeqMax(vali, vale):
    """ Obtiene cual es el valor númerico comprendido entre
    vali y vale que tiene la secuencia de Collatz mas larga """
    seqmax = 0
    valormax = 0
    for n in range(vali, vale + 1):
        coll_seq = CollatzSequence(n)
        if(len(coll_seq)) > seqmax:
            seqmax = int(len(coll_seq))
            valormax = n
    return valormax

def PrintSequence(n):
    coll_seq = CollatzSequence(n)
    print("Elementos generados: " + str(int(len(coll_seq))))
    print(coll_seq)

#main
while 1:
    print("1. Generar la Secuencia de Collatz de un número dado")
    print("2. Indicar que número entre 1 y 1000000 produce la secuencia mas larga")
    o = int(input("Indique opción: "))
    if o >= 1 and o <=2:
        break
if o == 1:
    PrintSequence(int(input("Numero para generar la secuencia: ")))
elif o == 2:
    n = CollSeqMax(1, 1000000)
    print("El número que genera la secuencia mas larga es: " + str(n))
    PrintSequence(n)
    
    