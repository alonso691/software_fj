from abc import ABC, abstractmethod
from excepciones import ServicioError

class Servicio(ABC):
    def __init__(self, nombre, precio):
        if precio <= 0:
            raise ServicioError("El precio debe ser mayor que 0")

        self.nombre = nombre
        self.precio = precio

    @abstractmethod
    def calcular_costo(self, horas):
        pass


class ReservaSala(Servicio):
    def calcular_costo(self, horas):
        return self.precio * horas


class AlquilerEquipo(Servicio):
    def calcular_costo(self, horas):
        seguro = 20
        return (self.precio * horas) + seguro


class AsesoriaEspecializada(Servicio):
    def calcular_costo(self, horas):
        recargo = 50
        return (self.precio * horas) + recargo
    