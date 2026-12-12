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

print('===== AIRPY - HOTEL =====')
print('1 - Cadastrar hóspede')
print('2 - Realizar reserva')
print('3 - Visualizar quartos')
print('4 - Consultar reservas')
print('5 - Consultar hóspedes')
print('6 - Cancelar reserva')
print('7 - Sair')

escolha = int(input('Digite a opção desejada: '))

if escolha == 1:
    cadastrar_hospedes()

elif escolha == 2:
    realizar_reserva(quartos, tipos_quartos)

elif escolha == 3:
    visualizar_quartos(tipos_quartos)

elif escolha == 4:
    if len(reservas) == 0:
        print('Não existem reservas cadastradas!')
    else:
        print('Nome | CPF | Quantidade de hóspedes | Quantidade de crianças | Quarto | Data de entrada | Data de saída | Valor total')
        for reserva in reservas:
            print(reserva)
            print(resumo_reservas(quartos, reservas))

elif escolha == 5:
    if len(hospedes) == 0:
        print('Não existem hóspedes cadastrados!')
    else:
        print('Nome | CPF | Telefone')
        for hospede in hospedes:
            print(hospede)

elif escolha == 6:
    cpf = input('Digite seu CPF para localizar a reserva: ')
    cancelar_reserva(reservas, cpf)

elif escolha == 7:
    print('Obrigado por utilizar o AirPy!')

else:
    print('Opção inválida!')
