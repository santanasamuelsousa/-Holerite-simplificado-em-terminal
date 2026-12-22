# Holerite-simplificado-em-terminal

# Calculadora de Proventos (Holerite Simplificado)

Programa de terminal em Python que recebe os dados de um funcionário e imprime um holerite simplificado, com proventos, descontos e salário líquido.

Projeto da **Semana 1** do meu roadmap de estudos de Python e dados.

> Todas as regras de desconto são **fictícias**, criadas para praticar. Não representam a legislação real.

## O que o programa faz

1. Pede nome, salário bruto, horas extras do mês e número de dependentes.
2. Recusa valores inválidos (texto no lugar de número, salário menor ou igual a zero, valores negativos).
3. Calcula o valor da hora extra, o desconto por faixa de salário e o desconto por dependentes.
4. Imprime o holerite com os valores em reais, com 2 casas decimais.

## Regras de negócio

| Regra | Valor |
|---|---|
| Horas de trabalho no mês | 160 |
| Valor da hora normal | salário bruto ÷ 160 |
| Valor da hora extra | hora normal × 1,5 (adicional de 50%) |
| Total de horas extras | valor da hora extra × horas extras feitas |
| Desconto até R$ 2.000,00 | 8% do salário bruto |
| Desconto até R$ 4.000,00 | 10% do salário bruto |
| Desconto acima de R$ 4.000,00 | 12% do salário bruto |
| Desconto por dependente | R$ 50,00 por dependente |

**Cálculo final:**
- proventos = salário bruto + total de horas extras
- descontos = desconto da faixa + desconto de dependentes
- líquido = proventos − descontos

## Como executar

Requisito: Python 3.8 ou superior.

```bash
python holerite.py
```

## Exemplo de uso

Entrada:
```
Digite seu nome: Ana
Salário bruto (R$): 3200
Horas extras feitas no mês: 10
Número de dependentes (0 se não tiver): 2
```

Saída:
```
==================================================
                  HOLERITE - Ana
==================================================
Salário bruto                         3200.00
Horas extras (10.0 h)                  300.00
Total de proventos                    3500.00
--------------------------------------------------
Desconto da faixa (10%)                320.00
Desconto de dependentes                100.00
Total de descontos                     420.00
==================================================
SALÁRIO LÍQUIDO                       3080.00
==================================================
```

## Conceitos praticados

- Entrada e saída com `input()`
