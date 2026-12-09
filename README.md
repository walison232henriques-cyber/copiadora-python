# Copiadora do Walison Henriques

Programa em Python que calcula o valor de um pedido de cópia e impressão.

O usuário escolhe o serviço, a quantidade de páginas e um adicional. O programa aplica o desconto por quantidade e mostra o total.

## Serviços e preços

| Código | Serviço | Preço por página |
| ------ | ------- | ---------------- |
| DIG | Digitalização | R$ 1,10 |
| ICO | Impressão colorida | R$ 1,00 |
| IPB | Impressão preto e branco | R$ 0,40 |
| FOT | Fotocópia | R$ 0,20 |

## Desconto por quantidade

| Páginas | Desconto |
| ------- | -------- |
| Menos de 20 | 0% |
| 20 a 199 | 15% |
| 200 a 1999 | 20% |
| 2000 a 20000 | 25% |

## Adicionais

| Opção | Adicional | Preço |
| ----- | --------- | ----- |
| 1 | Encadernação simples | R$ 15,00 |
| 2 | Encadernação capa dura | R$ 40,00 |
| 3 | Sem adicional | R$ 0,00 |

## Como rodar

Pré-requisito: Python 3 instalado.

```bash
python copiadora.py
```

## Exemplo

```
Bem-vindo à Copiadora do Walison Henriques
Qual serviço deseja?
DIG - Digitalização - R$ 1,10
ICO - Impressão colorida - R$ 1,00
IPB - Impressão preto e branco - R$ 0,40
FOT - Fotocópia - R$ 0,20
>> DIG
Quantas páginas deseja? 100
Deseja algum adicional?
(1) Encadernação simples - R$ 15,00
(2) Encadernação capa dura - R$ 40,00
(3) Sem adicional
>> 3

Serviço: R$ 1,10 por página
Páginas: 100
Desconto aplicado: 15%
Adicional: R$ 0,00
O total foi de: R$ 93,50
```

## O que o projeto mostra

- Funções separadas por responsabilidade (`tipo_servico`, `num_paginas`, `adicional`)
- Validação de entrada com `while True` e `try/except`
- Cálculo de desconto por faixa de quantidade
- Formatação de valores em reais
- ## exercício da faculdade uninter
