def suma(valor_a: int, valor_b: int) -> int:
    return valor_a + valor_b

def restar(valor_a: int, valor_b: int) -> int:
    return valor_a - valor_b

def multiplicar(valor_a: int, valor_b: int) -> int:
    return valor_a * valor_b

def dividir(valor_a: int, valor_b: int) -> int:
    return valor_a / valor_b

def obterner_numero_a() -> int:
    return int(input("dame el valor a:"))

def obterner_numero_b() -> int:
    return int(input("dame el valor b:"))

def correr_programa() -> int:
    print("marico no sabs sumar")
    # Mostrar opciones al usuario
    print("Elige una operación:")
    print("1. Sumar")
    print("2. Restar")
    print("3. Dividir")
    print("4. multiplicar")

    # Guardar la elección en la variable 'operacion'
    operacion = input("Escribe 1, 2 , 3 o 4 : ")

    # Convertir la elección en un nombre más descriptivo (opcional)
    if operacion == "1":
        operacion = "sumar"
    elif operacion == "2":
        operacion = "restar"
    elif operacion == "3":
        operacion = "dividir"
    elif operacion == "4":
        operacion = "multiplicar"

    else:
        operacion = "opción inválida"

    print("Has elegido:", operacion)

    numero_a = input("escribe el primer numero que vas a utilizar: ")
    numero_b = input("escribe el segundo numero que vas a utilizar: ")

    if operacion == "sumar":
        resultado = suma(int(numero_a),int(numero_b))
    elif operacion == "restar":
        resultado = restar(int(numero_a),int(numero_b))
    elif operacion == "multiplicar":
        resultado = multiplicar(int(numero_a),int(numero_b))   
    elif operacion == "dividir":
        resultado = dividir(int(numero_a),int(numero_b))
    print(f'el resultado es: {resultado}')  

correr_programa()     



