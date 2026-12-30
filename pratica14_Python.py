num = 0
num_digitados = 0
soma = 0

while num != 999:

    num = int(input('Digite um número: '))
    if num != 999:
        num_digitados += 1

    if num != 999:
        soma += num

print(f'A quantidade de números digitados foi: {num_digitados}.')
print(f'E soma entre eles é: {soma}.')