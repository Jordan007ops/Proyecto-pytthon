from Auto import Auto
from Motocicleta import Motocicleta

class BaseDatos:
    def __init__(self):
        self.vehiculos = []

    def registrar(self):
        tipo = input("¿Desea registrar un (1) Auto o (2) Motocicleta?: ")
        modelo = input("Modelo: ")
        color = input("Color: ")
        numero_puertas = input("Número de puertas: ")
        capacidad_pasajeros = input("Capacidad de pasajeros: ")
        tipo_combustible = input("Tipo de combustible: ")

        if tipo == "1":
            vehiculo = Auto(modelo, color, numero_puertas, capacidad_pasajeros, tipo_combustible)
        else:
            vehiculo = Motocicleta(modelo, color, numero_puertas, capacidad_pasajeros, tipo_combustible)

        self.vehiculos.append(vehiculo)
        print("\n Vehículo registrado correctamente.\n")

    def mostrar(self):
        if not self.vehiculos:
            print("No hay vehículos registrados.")
            return
        for i, v in enumerate(self.vehiculos, 1):
            print(f"{i}. Modelo: {v.modelo}, Color: {v.color}, Combustible: {v.tipo_combustible}")

    def buscar(self):
        nombre = input("Ingrese el modelo a buscar: ")
        for v in self.vehiculos:
            if v.modelo.lower() == nombre.lower():
                print(f"\n Vehículo encontrado: {v.modelo} ({v.color})")
                print(v.arranque())
                print(v.tipos_seguridad())
                return
        print(" No se encontró el vehículo.")

    def eliminar(self):
        nombre = input("Ingrese el modelo del vehículo a eliminar: ")
        for v in self.vehiculos:
            if v.modelo.lower() == nombre.lower():
                self.vehiculos.remove(v)
                print(" Vehículo eliminado con éxito.")
                return
        print(" Vehículo no encontrado.")
