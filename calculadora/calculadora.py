def pedir_numero(mensaje, max_intentos=3):
    intentos = 0

    while intentos < max_intentos:
        try:
            valor = input(mensaje)
            numero = float(valor)
            return numero
        except ValueError:
            intentos += 1
            print(f"Error: debes introducir un número válido. Intento {intentos}/{max_intentos}\n")
        except Exception as e:
            intentos += 1
            print(f"Error inesperado: {e}. Intento {intentos}/{max_intentos}\n")

    print("Has superado el número máximo de intentos.")
    return None


def pedir_operador(max_intentos=3):
    operadores_validos = {"+", "-", "*", "/"}
    intentos = 0

    while intentos < max_intentos:
        operador = input("Operador (+, -, *, /): ").strip()

        if operador in operadores_validos:
            return operador

        intentos += 1
        print(f"Operador no válido. Intento {intentos}/{max_intentos}\n")

    print("Has superado el número máximo de intentos.")
    return None


def pedir_continuar():
    while True:
        respuesta = input("¿Quieres realizar otra operación? (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta
        print("Respuesta no válida. Escribe 's' o 'n'.\n")


def calculadora():
    while True:
        a = pedir_numero("Introduce el primer número: ")
        if a is None:
            return

        operador = pedir_operador()
        if operador is None:
            return

        b = pedir_numero("Introduce el segundo número: ")
        if b is None:
            return

        try:
            if operador == "+":
                resultado = a + b
            elif operador == "-":
                resultado = a - b
            elif operador == "*":
                resultado = a * b
            elif operador == "/":
                if b == 0:
                    print("Error: no se puede dividir entre cero")
                    continue
                resultado = a / b

            print(f"Resultado: {resultado}\n")

        except Exception as e:
            print(f"Error inesperado en la operación: {e}")

        # Preguntar si quiere continuar
        if pedir_continuar() == "n":
            print("Gracias por usar la calculadora.")
            break


if __name__ == "__main__":
    calculadora()