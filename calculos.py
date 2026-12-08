#Autor(a): Ana Thereza Castro Rodrigues

#Função para calcular o número de diárias
from datetime import datetime

def calcular_diarias(data_checkin, data_checkout):
    formato= "%Y%m%d"

    entrada= datetime.strptime(str(data_checkin, formato))
    saida= datetime.strptime(str(data_checkout, formato))

    if saida > entrada:
        diarias= (saida - entrada).days
        return diarias
    else:
        print("Data de check-out inválida!")
        return 0

#testando a função
resultado= calcular_diarias("15/12/2026", "12/12/2026")
print("Quantidade de diárias: ", resultado)


#Função para verificar se há crianças
def verificar_crianca(quantidade_criancas):
    if quantidade_criancas > 0:
        return True
    else:
        return False

#testando a função
resultado= verificar_crianca(3)
print(resultado)


#Função para calcular o desconto com base se há crianças ou não
def calcular_desconto(valor_hospedagem, crianca):
    if crianca == True:
        desconto= valor_hospedagem * 0.10
    else:
        desconto= 0
    return desconto

#testando a função
resultado= calcular_desconto(600, True)
print("Desconto: ", resultado)


#Função para calcular o valor total da hospedagem
def calcular_total(valor_hospedagem, desconto):
    total= valor_hospedagem - desconto
    return total

#testando a função
resultado= calcular_total(600, 60)
print("Valor final da hospedagem: R$ ", resultado)