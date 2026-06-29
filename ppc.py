import tkinter as tk

#Creando la ventana :0
screen = tk.Tk()
screen.title("actividad evaluada de ICT")
screen.geometry("300x200")
screen.resizable(True,True)
screen.config(bg="#ffb0b0")

#un mensajito ;)
MENSAJE_label = tk.Label(screen, text="hola este codigo es de scalet", bg="black", fg="White", font=5)
MENSAJE_label.pack(pady=5)



screen.mainloop()