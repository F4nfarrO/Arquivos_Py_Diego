maior_peso = 0 # Variável que vai guardar o maior peso
menor_peso = float('inf')  # Variável que vai guardar o menor peso
for pessoa in range(1, 6):
    peso = float(input('Digite o seu peso: '))
    print('{:.2f}'.format(peso))  # Solicita o peso da pessoa
    maior_peso = max(maior_peso, peso) # Compara e guarda o maior peso
    menor_peso = min(menor_peso, peso) # Compara e guarda o menor peso
print('O maior peso é: {:.2f}'.format(maior_peso)) # Printa o maior peso encontrado
print('O menor peso é: {:.2f}'.format(menor_peso)) # Printa o menor peso encontrado
