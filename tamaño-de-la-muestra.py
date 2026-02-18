# Cálculo del tamaño de muestra para población finita

import math  # Importamos math para poder redondear hacia arriba

# Datos del problema
N = 5000      # Tamaño de la población
Z = 1.96      # Nivel de confianza 95%
p = 0.5       # Proporción esperada (valor conservador)
q = 1 - p     # Complemento de p
E = 0.05      # Margen de error (5%)

# Aplicamos la fórmula para población finita
n = (N * (Z**2) * p * q) / ((E**2) * (N - 1) + (Z**2) * p * q)

# Redondeamos al entero superior
numero_final = math.ceil(n)

# Mostramos el resultado final
print("El tamaño de muestra necesario es de:", numero_final)
#Nos dio como resultado 357 porque lo redondeamos hacia arriba.