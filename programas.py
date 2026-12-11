#!/usr/bin/env python3
"""Menu de utilidades: conversor de temperatura, IMC e juros simples.

Uso:
    python3 programas.py           # demo com exemplos de cada utilidade
    python3 programas.py --teste   # roda os testes internos
"""

import sys


def celsius_para_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def fahrenheit_para_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def calcular_imc(peso_kg, altura_m):
    if altura_m <= 0:
        raise ValueError("altura deve ser maior que zero")
    return peso_kg / altura_m ** 2


def faixa_imc(imc):
    if imc < 18.5:
        return "abaixo do peso"
    if imc < 25:
        return "peso normal"
    if imc < 30:
        return "sobrepeso"
    return "obesidade"


def juros_simples(capital, taxa_mensal_pct, meses):
    """Retorna (juros, montante) de juros simples."""
    juros = capital * (taxa_mensal_pct / 100) * meses
    return juros, capital + juros


def demo():
    print("🧰 Menu de utilidades (demonstração)\n")
    print("1) Conversor de temperatura")
    for c in (0, 25, 100):
        print(f"   {c} °C = {celsius_para_fahrenheit(c):.1f} °F")
    print(f"   77 °F = {fahrenheit_para_celsius(77):.1f} °C\n")

    print("2) IMC (índice de massa corporal)")
    for peso, altura in ((70, 1.75), (90, 1.70)):
        imc = calcular_imc(peso, altura)
        print(f"   {peso} kg, {altura:.2f} m → IMC {imc:.1f} ({faixa_imc(imc)})")
    print()

    print("3) Juros simples")
    juros, montante = juros_simples(1000, 2, 6)
    print(f"   R$ 1.000,00 a 2% ao mês por 6 meses → juros R$ {juros:,.2f}, "
          f"montante R$ {montante:,.2f}")


def testar():
    assert celsius_para_fahrenheit(100) == 212
    assert fahrenheit_para_celsius(32) == 0
    assert abs(calcular_imc(70, 1.75) - 22.857) < 0.01
    assert faixa_imc(17) == "abaixo do peso"
    assert faixa_imc(22) == "peso normal"
    assert faixa_imc(27) == "sobrepeso"
    assert faixa_imc(32) == "obesidade"
    try:
        calcular_imc(70, 0)
        raise AssertionError("altura zero deveria dar erro")
    except ValueError:
        pass
    juros, montante = juros_simples(1000, 2, 6)
    assert juros == 120 and montante == 1120
    print("OK - programas.py: todos os testes passaram")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        testar()
    else:
        demo()
