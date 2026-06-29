#creando la ventana
from tkinter as tk
from tkinter import messagebox

def saludar():
    messagebox.showinfo("Hola", f"Bienvenido {name_input}")

screen = tk.screen()
screen.title = ("Sistema")
screen.geometry ("500x500")

name = tk.Label (screen, text = "Ingrese su nombre")
name.pack(pady=5)

name_input = tk.Entry(screen)
name_input.pack(pady = 5)

button = tk.Button(screen, text="verificar", command=lambda:(saludar()))
button.pack(pady=10)



