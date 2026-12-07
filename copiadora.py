"""Copiadora do Walison Henriques.

Programa em Python que calcula o valor de um pedido de cópia/impressão:
o usuário escolhe o serviço, a quantidade de páginas e um adicional,
e o programa aplica o desconto por quantidade e mostra o total.

Como rodar:
    python copiadora.py
"""

print('Bem-vindo à Copiadora do Walison Henriques')


def tipo_servico():
    """Pergunta o tipo de serviço e devolve o preço por página."""
    while True:
        print('Qual serviço deseja?')
        print('DIG - Digitalização - R$ 1,10')
        print('ICO - Impressão colorida - R$ 1,00')
        print('IPB - Impressão preto e branco - R$ 0,40')
        print('FOT - Fotocópia - R$ 0,20')
        servico = input('>> ').upper()

        # Condição para impedir o usuário de digitar um serviço diferente.
        if servico not in ('DIG', 'ICO', 'IPB', 'FOT'):
            print('Tipo de serviço inválido, tente novamente.')
            continue

        if servico == 'DIG':
            return 1.10
        elif servico == 'ICO':
            return 1.00
        elif servico == 'IPB':
            return 0.40
        else:
            return 0.20


def num_paginas():
    """Pergunta a quantidade de páginas e devolve o número digitado.

    Aceita de 1 a 20000 páginas. O desconto é calculado depois,
    na função main(), para o valor original não se perder.
    """
    while True:
        try:
            paginas = int(input('Quantas páginas deseja? '))
            if paginas <= 0 or paginas > 20000:
                raise ValueError
        except ValueError:
            print('Não aceitamos páginas nessa quantidade, tente novamente.')
            continue

        return paginas


def adicional():
    """Pergunta o adicional e devolve o valor dele."""
    while True:
        print('Deseja algum adicional?')
        print('(1) Encadernação simples - R$ 15,00')
        print('(2) Encadernação capa dura - R$ 40,00')
        print('(3) Sem adicional')
        opcao = input('>> ')

        # Condição para impedir o usuário de selecionar uma opção diferente.
        if opcao not in ('1', '2', '3'):
            print('Opção inválida, tente novamente.')
            continue

        if opcao == '1':
            return 15.00
        elif opcao == '2':
            return 40.00
        else:
            return 0.00


def calcular_desconto(paginas):
    """Devolve a taxa de desconto conforme a quantidade de páginas."""
    if paginas < 20:
        return 0.0
    elif paginas < 200:
        return 0.15
    elif paginas < 2000:
        return 0.20
    else:
        return 0.25


def main():
    tipo = tipo_servico()
    paginas = num_paginas()
    adicionais = adicional()

    desconto = calcular_desconto(paginas)
    paginas_com_desconto = paginas * (1 - desconto)
    total = (tipo * paginas_com_desconto) + adicionais

    print(f'\nServiço: R$ {tipo:.2f} por página')
    print(f'Páginas: {paginas}')
    print(f'Desconto aplicado: {desconto * 100:.0f}%')
    print(f'Adicional: R$ {adicionais:.2f}')
    print(f'O total foi de: R$ {total:.2f}')


if __name__ == '__main__':
    main()
