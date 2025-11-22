from Modelo_Vehiculo import ModeloVehiculo

class Auto(ModeloVehiculo):
    def __init__(self, modelo, color, numero_puertas, capacidad_pasajeros, tipo_combustible):
        super().__init__(modelo, color, numero_puertas, capacidad_pasajeros, tipo_combustible)

    def climatizacion(self):
        return f"El automóvil {self.modelo} tiene aire acondicionado y calefacción."

    def tipos_seguridad(self):
        return f"El automóvil {self.modelo} tiene bolsas de aire, frenos ABS y cinturones de seguridad."

    def sistema_ventanas(self):
        return f"El automóvil {self.modelo} tiene ventanas eléctricas con bloqueo infantil."
