# Suma de los números pares: Calcular y mostrar la sumatoria de los números pares.

def sumar_pares(mis_numeros: list):
    suma = 0
    for i in range(len(mis_numeros)):
        if mis_numeros[i] % 2 == 0:
            suma += mis_numeros[i]
    return suma

print("Suma de pares:", sumar_pares(mis_numeros))  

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


def mostrar_menu(opcion: int):
    terminar = False
    mis_numeros = [0] * 10

    while terminar == False:
        opcion = int(input(print("Bienvenido al programa 'Array de Números'.\nSeleccione el numero de la opcion que quiera:\n")))
        print("1. Cargar números")
        print("2. Contar positivos y negativos")
        print("3. Sumar números pares")
        print("4. Mostrar mayor número impar")
        print("5. Listar todos los números")
        print("6. Listar números pares")
        print("7. Listar posiciones impares")
        print("8. Salir")

        match opcion:
            case 1:
                mis_numeros = cargar_numeros()
            case 2:
                calcular_positivos_negativos(mis_numeros)
            case 3:
                print("Suma de pares:", sumar_pares(mis_numeros))
            case 4:
                mostrar_mayor_impar(mis_numeros)
            case 5:
                listar_numeros(mis_numeros)
            case 6:
                print("Números pares:", litar_pares(mis_numeros))
            case 7:
                listar_posiciones_impares(mis_numeros)
            case 8:
                print("Programa finalizado.")
                terminar = True
            case _:
                print("Opcion incorrecta. Por favor seleccione una opcion valida.")