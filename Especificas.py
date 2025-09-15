#  Cantidad de positivos y negativos: Mostrar cuántos números ingresados son positivos y cuántos son negativos.

def calcular_positivos_negativos(mis_numeros: list):
    positivos = 0
    negativos = 0
    for i in range(len(mis_numeros)):
        if mis_numeros[i] >= 0:
            positivos += 1
        elif mis_numeros[i] < 0:
            negativos += 1

    print(f"Cantidad de positivos = {positivos}")
    print(f"Cantidad de negativos = {negativos}")

# Suma de los números pares: Calcular y mostrar la sumatoria de los números pares.

def sumar_pares(mis_numeros: list):
    suma = 0
    for i in range(len(mis_numeros)):
        if mis_numeros[i] % 2 == 0:
            suma += mis_numeros[i]
    return suma

print("Suma de pares:", sumar_pares(mis_numeros))  


# Mayor número impar: Identificar y mostrar el mayor número impar ingresado.

def mostrar_mayor_impar(mis_numeros: list):
    impar_maximo = -999
    indice = 0

    for i in range(len(mis_numeros)):
       if mis_numeros[i] % 2 != 0:
            if mis_numeros[i] > impar_maximo:
                impar_maximo = mis_numeros[i]
                indice = i
    
    print(f"El numero impar mas alto es: {impar_maximo} y se encuentra en la posicion: {indice}")

# mostrar_mayor_impar(mis_numeros)


# Listar los números ingresados: Mostrar todos los números en el orden en que fueron ingresados.

def listar_numeros (mis_numeros: list):
    for i in range(len(mis_numeros)):
        
        print(f"El numero ingresado en la posicion {i+1}: Es {mis_numeros[i]}.")

# listar_numeros(mis_numeros)
                
#Listar los números pares: Mostrar únicamente los números pares de la lista.

def listar_pares(mis_numeros: list):
    array_pares = [0] * len(mis_numeros)
    indice = 0
    for i in range(len(mis_numeros)):
        if mis_numeros[i] % 2 == 0:
            array_pares[indice] = mis_numeros[i]
            indice += 1
    return array_pares

#print(listar_pares(mis_numeros))

# Listar los números en posiciones impares: Mostrar los números que se encuentran en posiciones impares dentro de la lista.

def listar_posiciones_impares(mis_numeros: list):
    posicion_impar = [0] * len(mis_numeros)
    indice = 0
    for i in range(len(mis_numeros)):
        if i % 2 != 0:
          print(f"Posición {i}: {mis_numeros[i]}")
    

# listar_posiciones_impares(mis_numeros)

# Salir del programa.

def salir_programa(opcion: str):
    print("Programa finalizado.")



