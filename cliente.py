from excepciones import ClienteError

class Cliente:
    def __init__(self, nombre, correo):
        if nombre == "":
            raise ClienteError("El nombre no puede estar vacio")

        if "@" not in correo:
            raise ClienteError("Correo invalido")

        self.nombre = nombre
        self.correo = correo

    def mostrar_info(self):
        return f"Cliente: {self.nombre} - Correo: {self.correo}"
    