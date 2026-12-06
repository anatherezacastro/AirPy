from cadastro import cadastrar_hospedes, realizar_reserva
from gerenciamento import visualizar_quartos, verificar_disponibilidade, resumo_quartos

tipos_quartos= [['Standart', 'Quantidade de quartos: 5', 'Preço: 100 R$'], 
                ['Premium', 'Quantidade de quartos: 3', 'Preço: 250 R$'],
                ['Luxo', 'Quantidade de quartos: 2', 'Preço: 500 R$']]

quartos = [
    ['Quarto 1', 'Standard', 'Disponível'],
    ['Quarto 2', 'Standard', 'Disponível'],
    ['Quarto 3', 'Standard', 'indisponível'],
    ['Quarto 4', 'Standard', 'Disponível'],
    ['Quarto 5', 'Standard', 'Indisponível'],
    ['Quarto 6', 'Premium', 'Disponível'],
    ['Quarto 7', 'Premium', 'Disponível'],
    ['Quarto 8', 'Luxo', 'Disponível'],
    ['Quarto 9', 'Luxo', 'Disponível'],
    ['Quarto 10', 'Luxo', 'Indisponível']
]

visualizar_quartos(tipos_quartos)
verificar_disponibilidade(quartos)
resumo_quartos(quartos)
cadastrar_hospedes()
realizar_reserva(quartos)

