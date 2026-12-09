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

        for j in range(len(reservas)):
            if reservas[j][3] == nome_quarto:
                entrada_reservada = int(reservas[j][5])
                saida_reservada = int(reservas[j][6])

                if data_entrada < saida_reservada and data_saida > entrada_reservada:
                    print('O quarto está indisponível para o período selecionado.')
                    return False
                
        print('O quarto está disponível para o período selecionado.')
        return True

    if encontrado == False:
        print('Quarto não encontrado. Por favor, verifique o nome digitado e tente novamente.')
        return False 
    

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


    

