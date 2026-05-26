"""
Cree una función recursiva que indique el promedio
entre el máximo y mínimo valor del arreglo
tal que sean múltiplos de 3.
"""

import random

def prom_multiplos(lst, x=0, min=None, max=None):

    if x == len(lst):

        if min is None or max is None:
            return 0

        return (min + max) / 2

    if lst[x] % 3 == 0:

        if min is None or lst[x] < min:
            min = lst[x]

        if max is None or lst[x] > max:
            max = lst[x]

    return prom_multiplos(lst, x + 1, min, max)


n = int(input("Ingrese tamaño del arreglo: "))

arreglo = []

for i in range(n):
    arreglo.append(random.randint(10, 99))

print("Arreglo:", arreglo)

resultado = prom_multiplos(arreglo)

print("Promedio:", resultado)