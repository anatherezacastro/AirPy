#Autor(a): Ana Thereza Castro Rodrigues
from colorama import Fore, Style, init
init(autoreset=True)

#Função para calcular o número de diárias do usuário
from datetime import datetime

def calcular_diarias(data_checkin, data_checkout):
    formato= "%Y%m%d"

    entrada= datetime.strptime(str(data_checkin), formato)
    saida= datetime.strptime(str(data_checkout), formato)

    if saida > entrada:
        diarias= (saida - entrada).days
        return diarias
    else:
        print(Fore.RED + Style.BRIGHT + "Data de check-out inválida!")
        return 0



#Função para verificar se há crianças
def verificar_crianca(quantidade_criancas):
    if quantidade_criancas > 0:
        return True
    else:
        return False



#Função para calcular o desconto com base se há crianças ou não
def calcular_desconto(valor_hospedagem, crianca):
    if crianca == True:
        desconto= valor_hospedagem * 0.10
    else:
        desconto= 0
    return desconto



#Função para calcular o valor total da hospedagem
def calcular_total(valor_hospedagem, desconto):
    total= valor_hospedagem - desconto
    return total
