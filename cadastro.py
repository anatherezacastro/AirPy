#Autor: Alicia do Nascimento Freitas
#Cadastro de hospedes - Função 1 Alicia
hospedes = []
def cadastrar_hospedes():
    continuar = 'S'
    while continuar == 'S':
        print('Seja bem vindo ao Hotel AirPy!')

        nome = input('Digite o nome completo do hóspede:')
        cpf = input('Digite o CPF do hóspede: ')
        telefone = input('Digite o telefone para contato: ')

        hospedes.append([nome, cpf, telefone])
        
        continuar = input('Deseja cadastrar outro hóspede? Aperte S para sim ou N para não: ').upper()


cadastrar_hospedes()
print(hospedes)


#Realizar reserva - Função 2 Alicia
from gerenciamento import verificar_disponibilidade,quartos
reservas = []
def realizar_reserva():
    continuar = 'S'
    while continuar == 'S':
        quantidade_hospedes = int(input('Digite a quantidade de hóspedes: '))

        print('Hospedes cadastrados: ')

        for i in range(len(hospedes)):
            print(f'Hóspede {i}: Nome: {hospedes[i][0]}')

        escolha = int(input('Digite o número do hóspede que deseja realizar a reserva: '))

        nome = hospedes[escolha][0]
        cpf = hospedes[escolha][1]

        nome_quarto = input('Digite o nome do quarto desejado (ex: Quarto 1): ')
        data_entrada = input('Digite a data de entrada (DD/MM/AAAA): ')
        data_saida = input('Digite a data de saída (DD/MM/AAAA): ')

        if verificar_disponibilidade(quartos, nome_quarto):
            reservas.append([nome, cpf, quantidade_hospedes, nome_quarto, data_entrada, data_saida])
            print('Reserva realizada!!')
        else:
            print('Não foi possível realizar a reserva.')

        continuar = input('Deseja realizar outra reserva? Aperte S para sim ou N para não: ').upper()

realizar_reserva()
print(reservas)