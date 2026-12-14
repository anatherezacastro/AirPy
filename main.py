from colorama import Fore, Style, init
from tabulate import tabulate
init(autoreset=True)

from cadastro import cadastrar_hospedes, realizar_reserva, reservas, hospedes
from gerenciamento import cancelar_reserva, visualizar_quartos, verificar_disponibilidade, resumo_reservas

tipos_quartos= [['Standard', '4', 100], 
                ['Premium', '3', 250],
                ['Luxo', ' 3', 500]]

quartos = [
    ['Quarto 1', 'Standard'],
    ['Quarto 2', 'Standard'],
    ['Quarto 3', 'Standard'],
    ['Quarto 4', 'Standard'],
    ['Quarto 5', 'Premium'],
    ['Quarto 6', 'Premium'],
    ['Quarto 7', 'Premium'],
    ['Quarto 8', 'Luxo'],
    ['Quarto 9', 'Luxo'],
    ['Quarto 10', 'Luxo']
]

print(Fore.BLUE + Style.BRIGHT + '\n===== AIRPY - HOTEL =====\n')

opcoes=[
    ['1', 'Cadastrar hóspede'],
    ['2', 'Realizar reserva'],
    ['3', 'Visualizar quartos'],
    ['4', 'Consultar reservas'],
    ['5', 'Consultar hóspedes'],
    ['6', 'Cancelar reserva'],
    ['7', 'Sair'],
]

continuar= 'S'

while continuar == 'S':

    print(Fore.BLUE + Style.BRIGHT + tabulate(opcoes, headers=['OPÇÃO', 'FUNCIONALIDADE'], tablefmt='rounded_grid'))
    print()

    escolha = int(input(Fore.LIGHTBLACK_EX + Style.BRIGHT + 'Digite a opção desejada: '))

    if escolha == 1:
        cadastrar_hospedes()

    elif escolha == 2:
        realizar_reserva(quartos, tipos_quartos)

    elif escolha == 3:
        visualizar_quartos(tipos_quartos)

    elif escolha == 4:
        if len(reservas) == 0:
            print(Fore.RED + Style.BRIGHT + 'Não existem reservas cadastradas!')
        else:
            print('Nome | CPF | Quantidade de hóspedes | Quantidade de crianças | Quarto | Data de entrada | Data de saída | Valor total')
            for reserva in reservas:
                print(reserva)
                print(resumo_reservas(quartos, reservas))

    elif escolha == 5:
        if len(hospedes) == 0:
            print(Fore.RED + Style.BRIGHT + 'Não existem hóspedes cadastrados!')
        else:
            print('Nome | CPF | Telefone')
            for hospede in hospedes:
                print(hospede)

    elif escolha == 6:
        cpf = input('Digite seu CPF para localizar a reserva: ')
        cancelar_reserva(reservas, cpf)

    elif escolha == 7:
        print(Fore. GREEN + Style.BRIGHT + 'Obrigado por utilizar o AirPy!')
        continuar = 'N'
    else:
        print(Fore.RED + Style.BRIGHT + 'Opção inválida!')

    if continuar == 'S':
        continuar = input('Deseja voltar ao menu? (S/N): ').upper()
        while continuar != 'S' and continuar != 'N':
            print(Fore.RED + Style.BRIGHT + 'Opção inválida! Digite S ou N.')
            continuar = input('Deseja voltar ao menu? (S/N): ').upper()
        if continuar == 'N':
            print(Fore.BLUE + Style.BRIGHT + 'Obrigado por utilizar o AirPy!')
