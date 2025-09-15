from Input import cargar_numeros
from Especificas import calcular_positivos_negativos, mostrar_mayor_impar, salir_programa
from Array_Generales import listar_numeros, sumar_pares, listar_pares, listar_posiciones_impares

def mostrar_menu(opcion: int):
    terminar = False
    mis_numeros = [0] * 10

    while terminar == False:
        print("Bienvenido al programa 'Array de Números'.\nIngrese los 10 numeros que quiera que compongan el array:\n")
        cargar_numeros()
        opcion = int(input("Ingrese la opcion que desee:\n"))
        print("2. Contar positivos y negativos")
        print("3. Sumar números pares")
        print("4. Mostrar mayor número impar")
        print("5. Listar todos los números")
        print("6. Listar números pares")
        print("7. Listar posiciones impares")
        print("8. Salir")

        match opcion:
            
            case 2:
                calcular_positivos_negativos(mis_numeros)
            case 3:
                sumar_pares(mis_numeros)
            case 4:
                mostrar_mayor_impar(mis_numeros)
            case 5:
                listar_numeros(mis_numeros)
            case 6:
                print("Números pares:", listar_pares(mis_numeros))
            case 7:
                listar_posiciones_impares(mis_numeros)
            case 8:
                salir_programa()
                terminar = True
            case _:
                print("Opcion incorrecta. Por favor seleccione una opcion valida.")

mostrar_menu()