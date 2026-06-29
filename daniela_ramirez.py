user = input("Ingrese su usuario: ")
password = input("Ingrese su contraseña: ")

if user == "" or password == "":
    print("Campos incompletos")
elif user == "Dansof9" and password == "SooblixBg":
    print("¡Bienvenido/a al sistema!")
else:
    print("Usuario o contraseña incorrectos")