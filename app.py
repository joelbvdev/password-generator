import random

def menu():
    print('Generador de Contraseñas.')
    print('1. Generar Contraseña.')
    print('2. Salir.')

def programa():

    while True:
        menu()
        seleccion = int(input(": "))

        lista = ['a', 'b', 'c', '1', '2', '3']

        if seleccion == 1:
            longitud = int(input('Ingrese la longitud de la contrasena que desea: '))
            password = ''

            for i in range(longitud):
                password = password + random.choice(lista)
            
            print('Contraseña Generada:', password)
            input("Presione ENTER para continuar...")
            
        elif seleccion == 2:
            print('Saliendo...')
            break
    else:
        print('Opcion Invalida.')

programa()