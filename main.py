def MENU():
    while True:
        # The menu is printed inside the loop so it appears after every action/error
        print('\nMenú de opciones:')
        print('1. Registrar venta')
        print('2. Guardar cambios CSV')
        print('3. Consultar ventas')
        print('4. Salir')

        # Read the option input
        opcion = input('Seleccione una opción (1-4): ')
        
        # Check the selected option
        if opcion == '1':
            print("Opción 1 seleccionada: Registrar venta")
            # Lógica para registrar venta
            
        elif opcion == '2':
            print("Opción 2 seleccionada: Guardar cambios CSV")
            # Lógica para guardar cambios en CSV
            
        elif opcion == '3':
            print("Opción 3 seleccionada: Consultar ventas")
            # Lógica para consultar ventas
            
        elif opcion == '4':
            print("Saliendo del programa...")
            break  # Exit the while True loop

        else:
            # Handle invalid options (anything not '1', '2', '3', or '4')
            print("Opción inválida. Por favor, seleccione una opción entre 1 y 4.")
def registrar_venta(ventas: list   ):
    while True:
        try:
            id_venta = int(input("Ingrese el ID de la venta (número entero): "))
            break
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero para el ID de la venta.")    