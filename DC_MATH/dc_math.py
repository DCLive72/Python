# FILE: dc_math.py
# Proposito: Libreria de funciones para algoritmos matematicos

# Definiciones de funciones
def EsPrimo(n):
    """Devuelve si un valor numerico entero es un numero primo"""
    primo = False
    r = True
    for i in range(2, n-1):
        if not n % i:
            r = False
            break
        else:
            r = True
    if r and not n % n:
        primo = True
    else:
        primo = False
    return primo

def Fibo(n):
    """Imprime los primeros n valores de la secuencia Fibonacci"""
    ant1 = 0
    ant2 = 1
    for v in range(1, n):
        sum = ant1 + ant2
        print(sum)
        ant1 = ant2
        ant2 = sum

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

def IsHappyNumber(v):
    """ Identifica si un número dado es feliz """
    strV = str(v)
    intTotal = 0
    valores = [v]
    lEncontrado = False
    lFeliz = False
    while 1:
        for c in strV:
            intTotal = intTotal + (int(c) * int(c))
           
        # Comprueba que el resultado obtenido
        # No lo hayamos en algun resultado previo
        for intValAnt in valores:
            if intTotal == intValAnt:
                lEncontrado = True
                break
        if lEncontrado: break
        # Comprobamos que el resultado sea 1
        if intTotal == 1:
            break
        else: # Si no es 1, seguimos calculando el siguiente valor
            valores.append(intTotal)
            strV = str(intTotal)
            intTotal = 0
    # Si está activado el flag lEncontrado, no es feliz
    if lEncontrado:
        lFeliz = False
    else:
        lFeliz = True    
    return lFeliz


