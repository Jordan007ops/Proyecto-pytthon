from Base_Datos import BaseDatos

def menu():
    bd = BaseDatos()

    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Registrar vehículo")
        print("2. Mostrar vehículos")
        print("3. Buscar vehículo")
        print("4. Eliminar vehículo")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            bd.registrar()
        elif opcion == "2":
            bd.mostrar()
        elif opcion == "3":
            bd.buscar()
        elif opcion == "4":
            bd.eliminar()
        elif opcion == "5":
            print(" Saliendo del sistema...")
            break
        else:
            print(" Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    menu()
