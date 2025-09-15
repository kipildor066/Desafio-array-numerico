
# Listar los números ingresados: Mostrar todos los números en el orden en que fueron ingresados.

def listar_numeros (mis_numeros: list):
    for i in range(len(mis_numeros)):
        
        print(f"El numero ingresado en la posicion {i+1}: Es {mis_numeros[i]}.")

# listar_numeros(mis_numeros)

# Suma de los números pares: Calcular y mostrar la sumatoria de los números pares.

def sumar_pares(mis_numeros: list):
    mis_numeros = [0] * 10
    suma = 0
    for i in range(len(mis_numeros)):
        if mis_numeros[i] % 2 == 0:
            suma += mis_numeros[i]
    print(f"El resultado de la suma es: {suma}")
    return suma


                
#Listar los números pares: Mostrar únicamente los números pares de la lista.

def listar_pares(mis_numeros: list):
    array_pares = [0] * len(mis_numeros)
    indice = 0
    for i in range(len(mis_numeros)):
        if mis_numeros[i] % 2 == 0:
            array_pares[indice] = mis_numeros[i]
            indice += 1
    return array_pares


# Listar los números en posiciones impares: Mostrar los números que se encuentran en posiciones impares dentro de la lista.

def listar_posiciones_impares(mis_numeros: list):
    posicion_impar = [0] * len(mis_numeros)
    indice = 0
    for i in range(len(mis_numeros)):
        if i % 2 != 0:
          print(f"Posición {i}: {mis_numeros[i]}")
    




