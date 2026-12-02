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
        continuar = input('Deseja cadastrar outro hóspede? Aperte S para sim ou N para não: ')


cadastrar_hospedes()
print(hospedes)