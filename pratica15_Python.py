quantidade_num = 0
soma_num = 0
media_num = 0
maior_num = float('-inf')
menor_num = float('inf')

while True:

    num = int(input('Digite um número: '))

    if num == 0: 
        break
    else:
        quantidade_num += 1

    maior_num = max(maior_num, num)
    menor_num = min(menor_num, num)

    soma_num += num
    media_num = soma_num / quantidade_num


print(f'Quantidade de números digitados {quantidade_num}.')
print(f'A soma dos números é {soma_num}.')
print(f'Maior valor: {maior_num}. \nMenor valor: {menor_num}.')