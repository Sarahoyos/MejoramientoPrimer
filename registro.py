database = {}

def registro():
    print("\n--- REGISTRO ---")
    correo = input("Escriba un correo para registrarse: ")
    contra = input("Escriba una contraseña para registrarse: ")
    database[correo] = contra
    print("¡Registro completado!")

def login():
    print("\n--- LOGIN ---")
    intentos = 4
    
    while intentos > 0:
        correo_input = input("Correo: ")
        contra_input = input("Contraseña: ")
        
        # La validación debe estar DENTRO del bucle
        if correo_input in database and database[correo_input] == contra_input:
            print("¡Login exitoso!")
            return True
        else:
            intentos -= 1 # Restamos un intento cada vez que falla
            if intentos > 0:
                print(f"Credenciales incorrectas. Intentos restantes: {intentos}")
            else:
                print("Cuenta bloqueada temporalmente. Demasiados intentos fallidos.")
    
    return False

# Ejecución
registro()
login()