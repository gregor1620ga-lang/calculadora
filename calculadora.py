def suma(valor_a: int, valor_b: int) -> int:
    return valor_a + valor_b

def restar(valor_a: int, valor_b: int) -> int:
    return valor_a - valor_b

def multiplicar(valor_a: int, valor_b: int) -> int:
    return valor_a * valor_b

def dividir(valor_a: int, valor_b: int) -> float:
    if valor_b == 0:
        print("Error: no se puede dividir entre 0")
        return None
    return valor_a / valor_b

def obtener_numero(mensaje: str) -> int:
    return int(input(mensaje))


def correr_programa() -> None:
    continuar = "s"  # ← Aquí definimos la variable antes del while

    while continuar.lower() == "s":  # ← Bucle que repite la calculadora
        print("\nCalculadora yonaikell.py🐍")
        # Mostrar opciones al usuario
        print("Elige una operación:")
        print("1. Sumar")
        print("2. Restar")
        print("3. Dividir")
        print("4. Multiplicar")

        # Guardar la elección en la variable 'operacion'
        operacion = input("Escribe 1, 2, 3 o 4: ")
        numero_a = obtener_numero("Escribe el primer número: ")
        numero_b = obtener_numero("Escribe el segundo número: ")

        # Convertir la elección en un nombre más descriptivo y calcular
        if operacion == "1":
            resultado = suma(numero_a, numero_b)
            operacion_nombre = "sumar"
        elif operacion == "2":
            resultado = restar(numero_a, numero_b)
            operacion_nombre = "restar"
        elif operacion == "3":
            operacion_nombre = "dividir"
            resultado = dividir(numero_a, numero_b)
        elif operacion == "4":
            operacion_nombre = "multiplicar"
            resultado = multiplicar(numero_a, numero_b)
        else:
            resultado = None
            operacion_nombre = "opción inválida"

        if resultado is not None:
            print(f"Resultado de {operacion_nombre}({numero_a}, {numero_b}) = {resultado}")
        else:
            print("No se pudo realizar la operación.")

        # Preguntar si quiere continuar
        continuar = input("¿Quieres hacer otra operación? (s/n): ")


# Ejecutar programa
correr_programa()



