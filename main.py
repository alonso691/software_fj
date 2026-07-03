import logging
from cliente import Cliente
from servicio import ReservaSala, AlquilerEquipo, AsesoriaEspecializada
from reserva import Reserva

# Configuración del archivo de logs
logging.basicConfig(
    filename="logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

print("=== SISTEMA SOFTWARE FJ ===")

# OPERACION 1 - Cliente válido
try:
    cliente1 = Cliente("Ana", "ana@gmail.com")
    print(cliente1.mostrar_info())
    logging.info("Cliente Ana creado correctamente")
except Exception as e:
    print("Error:", e)
    logging.error(e)

# OPERACION 2 - Segundo cliente válido
try:
    cliente2 = Cliente("Juan", "juan@gmail.com")
    print(cliente2.mostrar_info())
    logging.info("Cliente Juan creado correctamente")
except Exception as e:
    print("Error:", e)
    logging.error(e)

# OPERACION 3 - Servicio sala
try:
    sala = ReservaSala("Sala VIP", 100)
    logging.info("Servicio sala creado")
except Exception as e:
    print("Error:", e)
    logging.error(e)

# OPERACION 4 - Servicio equipo
try:
    equipo = AlquilerEquipo("Laptop", 100)
    logging.info("Servicio equipo creado")
except Exception as e:
    print("Error:", e)
    logging.error(e)

# OPERACION 5 - Servicio asesoría
try:
    asesoria = AsesoriaEspecializada("IA", 100)
    logging.info("Servicio asesoria creado")
except Exception as e:
    print("Error:", e)
    logging.error(e)

# OPERACION 6 - Reserva válida
try:
    reserva1 = Reserva(cliente1, sala, 2)
    print("Costo sala:", reserva1.procesar())
    logging.info("Reserva sala exitosa")
except Exception as e:
    print("Error:", e)
    logging.error(e)

# OPERACION 7 - Reserva válida
try:
    reserva2 = Reserva(cliente2, equipo, 2)
    print("Costo equipo:", reserva2.procesar())
    logging.info("Reserva equipo exitosa")
except Exception as e:
    print("Error:", e)
    logging.error(e)

# OPERACION 8 - Error cliente inválido
try:
    cliente_malo = Cliente("", "correo_malo")
except Exception as e:
    print("Error detectado:", e)
    logging.error(e)

# OPERACION 9 - Error servicio inválido
try:
    servicio_malo = ReservaSala("Sala dañada", -50)
except Exception as e:
    print("Error detectado:", e)
    logging.error(e)

# OPERACION 10 - Error reserva inválida
try:
    reserva_mala = Reserva(cliente1, sala, -2)
except Exception as e:
    print("Error detectado:", e)
    logging.error(e)

print("El sistema sigue funcionando")
logging.info("Programa finalizado")