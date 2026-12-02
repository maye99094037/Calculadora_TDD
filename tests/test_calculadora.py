
import math
import pytest

from calculadora import sumar, restar, multiplicar, dividir


def test_sumar():
    assert sumar(5, 3) == 8


def test_restar():
    assert restar(10, 4) == 6


def test_multiplicar():
    assert multiplicar(5, 4) == 20


def test_dividir():
    assert dividir(10, 2) == 5


def test_dividir_entre_cero():
    with pytest.raises(ValueError):
        dividir(10, 0)

def test_potencia():
    from calculadora import potencia
    assert potencia(2, 3) == 8


def test_raiz_cuadrada():
    from calculadora import raiz_cuadrada
    assert raiz_cuadrada(25) == 5


def test_seno():
    from calculadora import seno
    assert seno(0) == 0


def test_coseno():
    from calculadora import coseno
    assert coseno(0) == 1


def test_tangente():
    from calculadora import tangente
    assert tangente(0) == 0

def test_raiz_cuadrada_negativa():
    from calculadora import raiz_cuadrada
    with pytest.raises(ValueError):
        raiz_cuadrada(-9)


def test_tangente_90_grados():
    from calculadora import tangente
    with pytest.raises(ValueError):
        tangente(90)

def test_exponencial_cero():
    from calculadora import exponencial
    assert exponencial(0) == pytest.approx(1, abs=1e-3)


def test_exponencial_uno():
    from calculadora import exponencial
    assert exponencial(1) == pytest.approx(2.71828, abs=1e-3)


def test_exponencial_negativo():
    from calculadora import exponencial
    assert exponencial(-1) == pytest.approx(0.36788, abs=1e-3)
