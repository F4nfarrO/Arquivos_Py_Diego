quantidade_num = 0
soma_num = media_num = 0
maior_num = float('-inf')
menor_num = float('inf')

while True:

    num = int(input('Digite um número: '))

    if num == 0:
        escolha = str(input('Quer continuar? [S/N] ')).strip().upper()
        if escolha == 'N':
            break
    else:
        quantidade_num += 1
        soma_num += num
        media_num = soma_num / quantidade_num
        maior_num = max(maior_num, num)
        menor_num = min(menor_num, num)

print(f'Média entre os valores: {media_num}.')
print(f'Quantidade de números digitados: {quantidade_num}.')
print(f'O maior valor é: {maior_num}.', end='')
print(f' O menor valor é: {menor_num}.')
