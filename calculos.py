#Autor(a): Ana Thereza Castro Rodrigues

#Função de calcular o número de diárias
from datetime import datetime

def calcular_diarias(data_checkin, data_checkout):
    formato= "%d/%m/%Y"

    entrada= datetime.strptime(data_checkin, formato)
    saida= datetime.strptime(data_checkout, formato)

    if saida > entrada:
        diarias= (saida - entrada).days
        return diarias
    else:
        print("Data de check-out inválida!")
        return 0

#testando a função
resultado= calcular_diarias("15/12/2026", "12/12/2026")
print("Quantidade de diárias: ", resultado)


#Função de verificar se há crianças
def verificar_crianca(quantidade_criancas):
    if quantidade_criancas > 0:
        return True
    else:
        return False

#testando a função
resultado= verificar_crianca(0)
print(resultado)