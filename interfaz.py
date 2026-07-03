import tkinter as tk
from tkinter import messagebox

from cliente import Cliente
from servicio import ReservaSala, AlquilerEquipo, AsesoriaEspecializada
from reserva import Reserva


def hacer_reserva():
    try:
        nombre = entrada_nombre.get()
        correo = entrada_correo.get()
        horas = int(entrada_horas.get())
        servicio_elegido = servicio_var.get()

        cliente = Cliente(nombre, correo)

        if servicio_elegido == "Reserva Sala":
            servicio = ReservaSala("Sala VIP", 100)
        elif servicio_elegido == "Alquiler Equipo":
            servicio = AlquilerEquipo("Laptop", 100)
        else:
            servicio = AsesoriaEspecializada("IA", 100)

        reserva = Reserva(cliente, servicio, horas)
        costo = reserva.procesar()

        messagebox.showinfo(
            "Reserva Exitosa",
            f"Reserva confirmada\nCosto total: {costo}"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))


ventana = tk.Tk()
ventana.title("Software FJ")
ventana.geometry("450x450")
ventana.configure(bg="#ADD8E6")  # Fondo azul claro

# Título
tk.Label(
    ventana,
    text="SISTEMA SOFTWARE FJ",
    font=("Arial", 16, "bold"),
    bg="#ADD8E6"
).pack(pady=20)

# Nombre
tk.Label(ventana, text="Nombre:", bg="#ADD8E6").pack()
entrada_nombre = tk.Entry(ventana)
entrada_nombre.pack()

# Correo
tk.Label(ventana, text="Correo:", bg="#ADD8E6").pack()
entrada_correo = tk.Entry(ventana)
entrada_correo.pack()

# Servicio
tk.Label(ventana, text="Servicio:", bg="#ADD8E6").pack()
servicio_var = tk.StringVar()
servicio_var.set("Reserva Sala")

menu_servicios = tk.OptionMenu(
    ventana,
    servicio_var,
    "Reserva Sala",
    "Alquiler Equipo",
    "Asesoria"
)
menu_servicios.pack()

# Horas
tk.Label(ventana, text="Horas:", bg="#ADD8E6").pack()
entrada_horas = tk.Entry(ventana)
entrada_horas.pack()

# Botón
boton = tk.Button(
    ventana,
    text="Reservar",
    command=hacer_reserva,
    bg="#1E90FF",
    fg="white",
    font=("Arial", 12, "bold")
)
boton.pack(pady=20)

tk.Label(
    ventana,
    text="Desarrollado por ALONSO AMADOR",
    font=("Arial", 10, "italic"),
    bg="#ADD8E6"
).pack(side="bottom", pady=10)

ventana.mainloop()