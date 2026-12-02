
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

import math


def potencia(a, b):
    return a ** b


def raiz_cuadrada(a):
    if a < 0:
        raise ValueError("No existe raíz cuadrada real de un número negativo")
    return math.sqrt(a)


def seno(angulo):
    return math.sin(math.radians(angulo))


def coseno(angulo):
    return math.cos(math.radians(angulo))


def tangente(angulo):
    if math.isclose(math.cos(math.radians(angulo)), 0, abs_tol=1e-10):
        raise ValueError("La tangente no está definida para este ángulo")
    return math.tan(math.radians(angulo))

import math

def exponencial(numero):
    return math.exp(numero)
