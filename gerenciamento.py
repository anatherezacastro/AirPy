#Autor: Luís Felipe de Oliveira Almeida
#mostra os tipos de quartos do hotel 
def tipos_quartos(tipos_quartos):
    print('Seja bem vindo ao Hotel AirPy!')
    continuar = input('Aperte 1 se você deseja ver nossos tipos de quartos, quantidades e preços. Se não, aperte qualquer outra tecla para sair: ')
    if continuar == "1":
        for y in range(len(tipos_quartos)):
            print(f"Tipo de quarto: {tipos_quartos[y][0]} | Quantidade de quartos: {tipos_quartos[y][1]} | Valor da diária: R${tipos_quartos[y][2]}")
    else:
        print('Obrigado por visitar o Hotel AirPy!')


#verificação de quartos individuais para reserva
def verificar_disponibilidade(quartos):
    nome_quarto = input('Digite o nome do quarto que deseja verificar a disponibilidade (ex: Quarto 1): ')
    for l in range(len(quartos)):
        if quartos[l][0] == nome_quarto:
            if quartos[l][2] == 'Disponível':
                print(f'O {quartos[l][0]} está disponível para reserva.')
            else:
                print(f'O {quartos[l][0]} não está disponível para reserva.')
    else:
        print('Quarto não encontrado. Por favor, verifique o nome digitado e tente novamente.')


#Faz uma análise geral de quantos quartos estão disponíveis ou indisponíveis
def resumo_quartos(quartos):
    disponiveis = 0
    indisponiveis = 0
    for i in range(len(quartos)):
        if quartos[i][2] == 'Disponível' :
            disponiveis= disponiveis + 1
        else:
            indisponiveis= indisponiveis + 1
    print('A quantidade geral de quartos disponíveis é: ', disponiveis)
    print('A quantidade geral de quartos indisponíveis é: ', indisponiveis)


    

