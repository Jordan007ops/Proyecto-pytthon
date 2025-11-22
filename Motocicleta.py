from Modelo_Vehiculo import ModeloVehiculo

class Motocicleta(ModeloVehiculo):
    def __init__(self, modelo, color, numero_puertas, capacidad_pasajeros, tipo_combustible):
        super().__init__(modelo, color, numero_puertas, capacidad_pasajeros, tipo_combustible)

    def sistema_direccion(self):
        return f"La motocicleta {self.modelo} tiene un manillar de alta precisión."

    def sistema_espejo(self):
        return f"La motocicleta {self.modelo} cuenta con espejos laterales ajustables."

    def tipos_seguridad(self):
        return f"La motocicleta {self.modelo} posee frenos de disco y control de tracción."
