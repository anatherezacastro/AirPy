#Autor: Alicia do Nascimento Freitas
#Cadastro de hospedes - Função 1 Alicia
import csv
from gerenciamento import verificar_disponibilidade
hospedes = []

arq = open('hospedes.csv', 'r', newline='')
leitor = csv.reader(arq)

for linha in leitor:
    hospedes.append(linha)

arq.close()

def cadastrar_hospedes():
    continuar = 'S'
    while continuar == 'S':
        print('Seja bem vindo ao Hotel AirPy!')

        nome = input('Digite o nome completo do hóspede:')
        cpf = input('Digite o CPF do hóspede: ')

        encontrado = False

        for i in range(len(hospedes)):
            if hospedes[i][1] == cpf:
                encontrado = True

        if encontrado == True:
            print('Este hóspede já está cadastrado!')
            return
        else:
            telefone = input('Digite o telefone para contato: ')

            hospedes.append([nome, cpf, telefone])

            arq = open('hospedes.csv', 'a', newline='')
            escritor = csv.writer(arq)
            escritor.writerow([nome,cpf,telefone])
            arq.close()
        
            continuar = input('Deseja cadastrar outro hóspede? Aperte S para sim ou N para não: ').upper()


#Realizar reserva - Função 2 Alicia
reservas = []

arquivo = open('reservas.csv', 'r', newline='', encoding='utf-8')
leitor = csv.reader(arquivo)

for linha in leitor:
    reservas.append(linha)

arquivo.close()

def realizar_reserva(quartos):
    if len(hospedes) == 0:
        print('Não existem hóspedes cadastrados!')
        return

    continuar = 'S'
    while continuar == 'S':
        quantidade_hospedes = int(input('Digite a quantidade de hóspedes: '))

        print('Hospedes cadastrados: ')

        for i in range(len(hospedes)):
            print(f'Hóspede {i + 1}: Nome: {hospedes[i][0]}')

        escolha = int(input('Digite o número do hóspede que deseja realizar a reserva: '))

        if escolha < 1 or escolha > len(hospedes):
            print('Número de hóspede inválido!')
            return

        nome = hospedes[escolha - 1][0]
        cpf = hospedes[escolha - 1][1]

        nome_quarto = input('Digite o nome do quarto desejado (ex: Quarto 1): ')
        data_entrada = int(input('Digite a data de entrada (AAAAMMDD): '))
        data_saida = int(input('Digite a data de saída (AAAAMMDD): '))

        if data_saida <= data_entrada:
            print('Data de saída inválida!')

        else: 
            if verificar_disponibilidade(quartos, nome_quarto):
                reservas.append([nome, cpf, quantidade_hospedes, nome_quarto, data_entrada, data_saida])
            
                arq = open('reservas.csv', 'a', newline='', encoding='utf-8')
                escritor = csv.writer(arq)
                escritor.writerow([nome, cpf, quantidade_hospedes, nome_quarto, data_entrada, data_saida])
                arq.close()

                print('Reserva realizada!!')
            else:
                print('Não foi possível realizar a reserva.')

        continuar = input('Deseja realizar outra reserva? Aperte S para sim ou N para não: ').upper()