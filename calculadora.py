import math


def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return a / b


def potencia(a, b):
    return a ** b


# Raiz cuadrada mediante el metodo de Newton
def raiz_cuadrada(a):
    if a < 0:
        raise ValueError("No existe raiz cuadrada real de un numero negativo")

    if a == 0:
        return 0

    aproximacion = a if a >= 1 else 1.0

    while abs(aproximacion * aproximacion - a) > 1e-12:
        aproximacion = (aproximacion + a / aproximacion) / 2

    return aproximacion


# Funcion exponencial mediante la serie de Taylor
def exponencial(numero):
    if numero < 0:
        return 1 / exponencial(-numero)

    # Reducir el valor para mejorar la convergencia
    reducido = numero
    divisiones = 0

    while reducido > 0.5:
        reducido = reducido / 2
        divisiones += 1

    # Calcular la serie de Taylor
    suma = 1.0
    termino = 1.0
    n = 1

    while abs(termino) > 1e-12:
        termino = termino * reducido / n
        suma = suma + termino
        n += 1

    # Recuperar el valor original mediante cuadrados
    for _ in range(divisiones):
        suma = suma * suma

    return suma


def seno(angulo):
    return math.sin(math.radians(angulo))


def coseno(angulo):
    return math.cos(math.radians(angulo))


def tangente(angulo):
    if math.isclose(math.cos(math.radians(angulo)), 0, abs_tol=1e-10):
        raise ValueError("La tangente no esta definida para este angulo")
    return math.tan(math.radians(angulo))
