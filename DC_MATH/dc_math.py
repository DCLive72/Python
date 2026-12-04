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

def SieveOfErastostenes(n):
    """ Implementa la Criba de Erastostenes para listar 
        los números primos comprendidos entre 0 y n """
    valoresPrimos = []
    # Inicializar una lista de n valores a valor True
    # ya que suponemos todos primos
    primos = [False, False] # Los dos primeros elementos
                            # son False, ya que 0 y 1 no
                            # son primos
    # El resto de elementos de la lista son True,
    # Se presuponen primos
    for n in range(2, n):
        primos.append(True)
    #Comenzamos el tratamiento
    intInicioMarcar = 2
    intMultiplicador = 2
    while intInicioMarcar <= (n ** 0.5):
        primos[intInicioMarcar-1] = True
        # Localizamos todos los multiplos y los marcamos
        # como False (no son primos)
        for intMultiplicador in range(intInicioMarcar, n):
            primos[intInicioMarcar * intMultiplicador] = False
        # Avanzamos hasta el siguiente valor
        # marcado como primo
        intInicioMarcar = primos.index(True,intInicioMarcar-1) + 1
    # Preparamos la lista de resultados
    for val in range(0,len(primos)):
        if primos[val] == True:
            valoresPrimos.append(val+1)
    return valoresPrimos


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


