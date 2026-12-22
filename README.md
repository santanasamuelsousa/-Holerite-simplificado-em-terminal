# Calculadora de Proventos

Programa de terminal em Python que recebe os dados de um funcionário e calcula o salário líquido, somando horas extras e adicional por dependentes e subtraindo o desconto por faixa de salário.

Projeto da **Semana 1** do meu roadmap de estudos de Python e dados.

> Todas as regras são **fictícias**, criadas para praticar. Não representam a legislação real.

## O que o programa faz

1. Pede nome, salário bruto, horas extras do mês e dependentes.
2. Recusa valores inválidos (texto no lugar de número, salário menor ou igual a zero, valores negativos).
3. Calcula o valor da hora, o adicional de 50% da hora extra, o desconto por faixa e o adicional por dependentes.
4. Mostra o salário líquido, os descontos e os acréscimos, com 2 casas decimais.

## Regras de negócio

**Hora extra**

| Etapa | Cálculo |
|---|---|
| Valor da hora normal | salário bruto ÷ 160 |
| Adicional de 50% | valor da hora normal × 0,5 |
| Valor de uma hora extra | hora normal + adicional (equivale a hora normal × 1,5) |
| Total de horas extras | valor de uma hora extra × horas extras feitas |

**Desconto por faixa de salário bruto**

| Faixa | Desconto |
|---|---|
| Até R$ 2.000,00 | 8% |
| De R$ 2.000,01 até R$ 4.000,00 | 10% |
| Acima de R$ 4.000,00 | 12% |

**Dependentes:** acréscimo de R$ ___ por dependente.

**Salário líquido** = salário bruto − desconto da faixa + total de horas extras + adicional de
