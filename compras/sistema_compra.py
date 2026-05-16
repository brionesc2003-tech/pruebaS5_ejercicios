def Menu():    
    while True:
        print('bienvenido al sistema de compras')
        print('1. entrar')
        print('2. salir')
    
        opcion = input('ingrese una opcion: ')
        if opcion == '1':
            print('ingresando al sistema de compras...')
        elif opcion == '2':
            print('saliendo del sistema de compras...')
            break
        else:
            print('opcion no valida, por favor intente de nuevo')
            
Menu()