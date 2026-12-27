n = int(input('Digite um número para calcular o fatorial: '))
fatorial = 1

while n != 0 and n != 1:
    fatorial *= n
    n -= 1
print(f'O fatorial de {n} é: {fatorial}')
