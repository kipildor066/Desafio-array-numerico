def cargar_numeros():

    mis_numeros = [0] * 10
    print("Ingrese un total de 10 números entre -1000 y 1000 para comenzar con el programa.")

    for i in range(10):
        bandera = False
        while bandera == False:
            numero = int(input(f"Ingrese el numero {i+1}: "))
            if numero > -1000 or numero < 1000:
                mis_numeros[i] = numero
                bandera = True
            else:
                print("Numero fuera de rango. Ingrese un numero entre -1000 y 1000.")

            
    return mis_numeros

print(cargar_numeros())