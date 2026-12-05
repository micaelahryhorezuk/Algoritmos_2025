#Desarrollar una función que permita convertir un número romano en un número decimal.Con recursividad.
#Lee el número romano de derecha a izquierda: 
# Esto es importante porque en los números romanos, a veces una letra resta en lugar de sumar
# Los valores se consultan por clave en un diccionario.

# Convertir un número romano válido a decimal usando recursividad.

def romano_decimal(romano):
    valores = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }

    # Comprobamos si la cadena está vacía, en cuyo caso devolvemos 0. CASO BASE
    if not romano:
        return 0

    # Queda un solo símbolo, devolvemos su valor. #CASO BASE
    if len(romano) == 1: # len devuelve la cantidad de elementos de una cadena, lista, tupla, etc.
        return valores[romano]

    ultimo = valores[romano[-1]] # valor del último símbolo
    penultimo = valores[romano[-2]] # valor del penúltimo símbolo

    if ultimo > penultimo:
        # Calculamos la resta del par y quitamos ambos símbolos.
        return (ultimo - penultimo) + romano_decimal(romano[:-2])
    else:
        # Sumamos el último símbolo y lo quitamos.
        return ultimo + romano_decimal(romano[:-1])


entrada = input("Ingrese un número romano: ").strip().upper()
print("El número decimal es:", romano_decimal(entrada))

