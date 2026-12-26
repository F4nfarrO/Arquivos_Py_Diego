soma_idade = 0
max_idade_homem = 0
nome_homem_velho = ''
mulher_menos_20 = 0

for pessoa in range(1, 5):

    print(f'---{pessoa}ª PESSOA---')
    nome = input('Nome: ')
    idade = int(input('Idade: '))
    sexo = input('Sexo (M/F): ')
    soma_idade += idade
    
    if sexo == 'M' or sexo == 'm':
        if max_idade_homem < idade:
            max_idade_homem = idade
            nome_homem_velho = nome

    if sexo == 'F' or sexo == 'f':
        if idade < 20:
            mulher_menos_20 += 1

media_idade = soma_idade / 4
print(f'A média das idades é: {media_idade}')

if max_idade_homem > 0:
    print(f'A idade do homem mais velho é: {nome_homem_velho} com {max_idade_homem} anos.')
else:
    print('Não há homens cadastrados.')

print(f'O número de mulheres com menos de 20 anos é: {mulher_menos_20}')
