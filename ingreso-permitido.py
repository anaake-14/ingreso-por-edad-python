# paso1: solicitar al usuario que ingrese la edad del cliente

edad = int(input("Ingrese edad del cliente: "))

# paso2: verificar si la edad ingresar cumple el requisito para el ingreso 

permitido = True if edad >= 18 else False


# paso3: mostrar al usuario si el cliente puede o no ingresar

if permitido:
    print("Puede ingresar")
else:
    print("Lo sentimos, no puede ingresar por ser menor de edad")
