#Autor: Luís Felipe de Oliveira Almeida

#mostra os tipos de quartos do hotel 
def visualizar_quartos(tipos_quartos):
    print('Seja bem vindo ao Hotel AirPy!')
    for y in range(len(tipos_quartos)):
            print(f"Tipo de quarto: {tipos_quartos[y][0]} | Quantidade de quartos: {tipos_quartos[y][1]} | Valor da diária: R${tipos_quartos[y][2]}")


#verificação de quartos para o cadastro de reservas, verifica se o quarto está disponível ou não com a data de entrada e saída do hóspede
def verificar_disponibilidade(quartos, nome_quarto, reservas, data_entrada, data_saida):

    encontrado = False

    for l in range(len(quartos)):
        if quartos[l][0] == nome_quarto:
            encontrado = True
    if encontrado == False:
            print('Quarto não encontrado. Por favor, verifique o nome digitado e tente novamente.')
            return False

    for j in range(len(reservas)):
        if reservas[j][4] == nome_quarto:
            entrada_reservada = int(reservas[j][5])
            saida_reservada = int(reservas[j][6])

            if data_entrada < saida_reservada and data_saida > entrada_reservada:
                print('O quarto está indisponível para o período selecionado.')
                return False
                
    print('O quarto está disponível para o período selecionado.')
    return True
    

#Faz uma análise geral de quantos quartos estão com reserva e sem reserva
def resumo_reservas(quartos, reservas):
    com_reserva = 0
    sem_reserva = 0
    for i in range(len(quartos)):
         encontrado = False

         for j in range(len(reservas)):
            if reservas[j][4] == quartos[i][0]:
                encontrado = True
        
         if encontrado == True:
            com_reserva = com_reserva + 1
         else:
            sem_reserva = sem_reserva + 1

    print('A quantidade geral de quartos com reserva é: ', com_reserva)
    print('A quantidade geral de quartos sem reserva é: ', sem_reserva)

import csv

def cancelar_reserva(reservas, cpf):
    encontrado = False
    for i in range(len(reservas)):
        if reservas[i][1] == cpf:
            encontrado = True
            del reservas[i]
            print('Reserva cancelada com sucesso!')
            break

    if encontrado == True:
        with open('reservas.csv', 'w', newline='') as arq:
            escritor = csv.writer(arq)
            escritor.writerow(['Nome', 'CPF', 'Quantidade de hóspedes', 'Quantidade de crianças', 'Quarto', 'Data de entrada', 'Data de saída', 'Valor total'])
            for reserva in reservas:
                escritor.writerow(reserva)
    else:
        print('Reserva não encontrada para o CPF informado.')
        