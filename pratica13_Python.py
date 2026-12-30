# Exemplo utilizando while
fib = int(input(''))
n, i = 0, 1

while n < fib:
    print(n, end=' ') #o end=' ' serve para imprimir na mesma linha o elemento posterior
    n, i = i, n + i

# Exemplo utilizando for
fib = int(input(''))

n, i = 0, 1

for fibonacci in range(fib):
    print(n, end=' ')
    n, i = i, n + i
