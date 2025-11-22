class ModeloVehiculo:
    def __init__(self, modelo, color, numero_puertas, capacidad_pasajeros, tipo_combustible):
        self.modelo = modelo
        self.color = color
        self.numero_puertas = numero_puertas
        self.capacidad_pasajeros = capacidad_pasajeros
        self.tipo_combustible = tipo_combustible

    def arranque(self):
        return f"El vehículo {self.modelo} está arrancando."

    def apagado(self):
        return f"El vehículo {self.modelo} se ha apagado."

    def aceleracion_frenado(self):
        return f"El vehículo {self.modelo} acelera y frena correctamente."

    def sistema_direccion(self):
        return f"El sistema de dirección del {self.modelo} es preciso y estable."

    def climatizacion(self):
        return f"El {self.modelo} tiene sistema básico de ventilación."

    def tipos_seguridad(self):
        return f"El {self.modelo} cuenta con cinturones de seguridad."

    def luces(self):
        return f"Las luces del {self.modelo} funcionan adecuadamente."

    def sistema_ventanas(self):
        return f"El {self.modelo} tiene ventanas manuales o eléctricas."

    def sistema_espejo(self):
        return f"El {self.modelo} tiene espejos ajustables."
