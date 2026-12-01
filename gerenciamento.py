#Autor: Luís Felipe de Oliveira Almeida
def tipos_quartos(quartos):
    print('Seja bem vindo ao Hotel AirPy!')
    continuar = input('Aperte 1 se você deseja ver nossos tipos de quartos, quantidades e preços. Se não, aperte qualquer outra tecla para sair: ')
    if continuar == "1":
        for l in range(len(quartos)):
            print(f"Tipo de quarto: {quartos[l][0]} | Quantidade de quartos: {quartos[l][1]} | Valor da diária: R${quartos[l][2]}")
    else:
        print('Obrigado por visitar o Hotel AirPy!')
