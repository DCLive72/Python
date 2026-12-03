# Generación de lista de números primos de 2 hasta el número indicado
# Solicita un número por consola e indica si es o no un número primo
# Muestra la secuencia de Fibonacci desde 0 hasta el número indicado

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

def ListPrimos(n):
    """Lista los n primeros números primos"""
    for v in range(1,n):
        if EsPrimo(v):
            print(v)

def Fibo(n):
    """Imprime los primeros n valores de la secuencia Fibonacci"""
    ant1 = 0
    ant2 = 1
    for v in range(1, n):
        sum = ant1 + ant2
        print(sum)
        ant1 = ant2
        ant2 = sum

#main
while 1:
    print("1. Generar lista de números primos")
    print("2. Indicar si un número es primo")
    print("3. Mostrar la secuencia de Fibonacci desde 0 hasta el número indicado")
    o = int(input("Indique opción: "))
    if o >= 1 and o <=3:
        break
if o == 1:
    ListPrimos(int(input("Valor maximo de la lista: ")))
elif o == 2:
    if EsPrimo(int(input("dime un numero: "))):
        print("El numero es primo")
    else:
        print("No es primo")
elif o == 3:
    Fibo(int(input("Valor maximo de la secuencia: ")))


