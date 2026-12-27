escolha = 0
a = int(input('Digite o valor a: '))
b = int(input('Digite o valor b: '))

while escolha != 5:
    print('Escolha uma opção: ')
    print('1 - Somar')
    print('2 - Subtrair')
    print('3 - Maior')
    print('4 - Informar novos valores')
    print('5 - Sair do programa')

    escolha = int(input('Digite a opção desejada: '))

    if escolha == 1:
        resultado = a + b
        print(f'O resultado da soma é: {resultado}')
    elif escolha == 2:
        resultado = a - b
        print(f'O resultado da subtração é: {resultado}')
    elif escolha == 3:
        resultado = max(a, b)
        print(f'O maior valor é: {resultado}')
    elif escolha == 4:
        print('Informe novos valores.')
        a = int(input('Digite o valor a: '))
        b = int(input('Digite o valor b: '))
    elif escolha == 5:
        print('Saindo do programa...')
print('Programa encerrado. Obrigado por utilizar a calculadora!')