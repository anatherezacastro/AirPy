from colorama import Fore, Style, init
from tabulate import tabulate
init(autoreset=True)

#Autor: Alicia do Nascimento Freitas
#Cadastro de hospedes - Função 1 Alicia
import csv

from gerenciamento import verificar_disponibilidade

from calculos import calcular_diarias, verificar_crianca, calcular_desconto, calcular_total

hospedes = []

arq = open('hospedes.csv', 'r', newline='')
leitor = csv.reader(arq)

for linha in leitor: 
    if linha and linha[0] != 'Nome':              
        hospedes.append(linha)

arq.close()

def cadastrar_hospedes():
    continuar = 'S'
    while continuar == 'S':
        nome = input('Digite o nome completo do hóspede:')
        cpf = input('Digite o CPF do hóspede: ')

        encontrado = False

        for i in range(len(hospedes)):
            if hospedes[i][1] == cpf:
                encontrado = True

        while encontrado == True:
            print('CPF já cadastrado! Por favor, digite outro CPF.')
            cpf = input('Digite o CPF do hóspede: ')
            encontrado = False

            for i in range(len(hospedes)):
                if hospedes[i][1] == cpf:
                    encontrado = True

        telefone = input('Digite o telefone para contato: ')

        hospedes.append([nome, cpf, telefone])

        arq = open('hospedes.csv', 'a', newline='')
        escritor = csv.writer(arq)
        escritor.writerow([nome,cpf,telefone])
        arq.close()
        
        continuar = input('Deseja cadastrar outro hóspede? Aperte S para sim ou N para não: ').upper()
    
# Realizar reserva - Função 2 Alicia
reservas = []

arquivo = open('reservas.csv', 'r', newline='')
leitor = csv.reader(arquivo)

for linha in leitor:
    if linha and linha[0] != 'Nome':
        reservas.append(linha)

arquivo.close()


def realizar_reserva(quartos, tipos_quartos):
    if len(hospedes) == 0:
        print(Fore.RED + Style.BRIGHT + 'Não existem hóspedes cadastrados!')
        return

    continuar = 'S'

    while continuar == 'S':
        quantidade_hospedes = int(input('Digite a quantidade de hóspedes: '))
        quantidade_criancas = int(input('Quantas crianças estarão hospedadas? '))

        print('Hóspedes cadastrados:')

        for i in range(len(hospedes)):
            print(f'Hóspede {i + 1}: Nome: {hospedes[i][0]}')

        escolha = int(input('Digite o número do hóspede que deseja realizar a reserva: '))

        if escolha < 1 or escolha > len(hospedes):
            print(Fore.RED + Style.BRIGHT + 'Número de hóspede inválido!')
            return

        nome = hospedes[escolha - 1][0]
        cpf = hospedes[escolha - 1][1]

        nome_quarto = input('Digite o nome do quarto desejado (ex: Quarto 1): ')

        tipo_quarto = ''

        for i in range(len(quartos)):
            if quartos[i][0] == nome_quarto:
                tipo_quarto = quartos[i][1]
                print('Tipo de quarto:', tipo_quarto)

        if tipo_quarto == '':
            print(Fore.RED + Style.BRIGHT + 'Quarto não encontrado!')
            return

        preco_diaria = 0

        for i in range(len(tipos_quartos)):
            if tipos_quartos[i][0] == tipo_quarto:
                preco_diaria = tipos_quartos[i][2]

        data_entrada = int(input('Digite a data de entrada (AAAAMMDD): '))
        data_saida = int(input('Digite a data de saída (AAAAMMDD): '))

        if data_saida <= data_entrada:
            print(Fore.RED + Style.BRIGHT + 'Data de saída inválida!')

        else:
            if verificar_disponibilidade(quartos, nome_quarto, reservas, data_entrada, data_saida):

                diarias = calcular_diarias(data_entrada, data_saida)

                if diarias > 0:
                    crianca = verificar_crianca(quantidade_criancas)

                    valor_hospedagem = preco_diaria * diarias
                    desconto = calcular_desconto(valor_hospedagem, crianca)
                    total = calcular_total(valor_hospedagem, desconto)

                    print('Quantidade de diárias:', diarias)
                    print('Desconto: R$', desconto)
                    print('Valor total: R$', total)

                    reservas.append([nome, cpf, quantidade_hospedes, quantidade_criancas, nome_quarto, data_entrada, data_saida, total])

                    arq = open('reservas.csv', 'a', newline='')
                    escritor = csv.writer(arq)
                    escritor.writerow([nome, cpf, quantidade_hospedes, quantidade_criancas, nome_quarto, data_entrada, data_saida, total])
                    arq.close()

                    print(Fore.GREEN + Style.BRIGHT + 'Reserva realizada!')

                else:
                    print(Fore.RED + Style.BRIGHT + 'Não foi possível calcular as diárias.')

            else:
                print(Fore.RED + Style.BRIGHT + 'Não foi possível realizar a reserva.')

        continuar = input('Deseja realizar outra reserva? Aperte S para sim ou N para não: ').upper()

        if continuar == 'N':
            print(Fore.BLUE + Style.BRIGHT + 'Obrigado por utilizar o AirPy, volte sempre!')