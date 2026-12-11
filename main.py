from cadastro import cadastrar_hospedes, realizar_reserva, reservas
from gerenciamento import visualizar_quartos, verificar_disponibilidade, resumo_reservas

tipos_quartos= [['Standard', 'Quantidade de quartos: 5', 100], 
                ['Premium', 'Quantidade de quartos: 3', 250],
                ['Luxo', 'Quantidade de quartos: 2', 500]]

quartos = [
    ['Quarto 1', 'Standard'],
    ['Quarto 2', 'Standard'],
    ['Quarto 3', 'Standard'],
    ['Quarto 4', 'Standard'],
    ['Quarto 5', 'Standard'],
    ['Quarto 6', 'Premium'],
    ['Quarto 7', 'Premium'],
    ['Quarto 8', 'Luxo'],
    ['Quarto 9', 'Luxo'],
    ['Quarto 10', 'Luxo']
]

visualizar_quartos(tipos_quartos)
cadastrar_hospedes()
realizar_reserva(quartos, tipos_quartos)
resumo_reservas(quartos, reservas)

