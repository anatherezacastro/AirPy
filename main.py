from cadastro import cadastrar_hospedes, realizar_reserva, reservas
from gerenciamento import visualizar_quartos, verificar_disponibilidade, resumo_reservas

tipos_quartos= [['Standard', '4', 100], 
                ['Premium', '3', 250],
                ['Luxo', ' 3', 500]]

quartos = [
    ['Quarto 1', 'Standard'],
    ['Quarto 2', 'Standard'],
    ['Quarto 3', 'Standard'],
    ['Quarto 4', 'Standard'],
    ['Quarto 5', 'Premium'],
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

