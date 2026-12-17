a1 = int(input('Digite o primeiro termo: '))
a10 = int(input('Digite o segundo termo: '))
r = int(input('Digite a razao: '))
print(f'Primeiro termo: {a1}')
for termos in range(a1, a10, r):
    print(f'Dez primeiros termos da razão: {termos}')