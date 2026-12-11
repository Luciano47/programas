# Programas 🧰

Menu de utilidades em Python (só biblioteca padrão), com três programinhas em um:

1. **Conversor de temperatura** — Celsius ⇄ Fahrenheit
2. **IMC** — índice de massa corporal a partir de peso e altura, com a faixa (abaixo do peso, normal, sobrepeso, obesidade)
3. **Juros simples** — juros e montante a partir de capital, taxa mensal e meses

## Como rodar

```bash
python3 programas.py           # demonstração com exemplos de cada utilidade
python3 programas.py --teste   # roda os testes internos
```

## O que o programa faz

- Cada utilidade é uma função separada, fácil de reutilizar
- Valida entrada inválida (altura zero gera erro claro)
- Tem modo de teste com verificações (`assert`) que imprime `OK` se tudo passar
