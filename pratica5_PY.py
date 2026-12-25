maior_peso = 0
menor_peso = float('inf')  # Initialize to positive infinity
for peso in range(1, 6):
    peso = float(input('Digite o seu peso: '))
    print('{:.2f}'.format(peso))
    maior_peso = max(maior_peso, peso)
    menor_peso = min(menor_peso, peso)
print('O maior peso é: {:.2f}'.format(maior_peso))
print('O menor peso é: {:.2f}'.format(menor_peso))