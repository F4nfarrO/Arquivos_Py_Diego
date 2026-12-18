for frase in range(0, 5):
    frase = str(input('Digite uma frase: '))
    print(frase.strip())
    if frase == frase[::-1]:
        print('A frase é um palíndromo.')
    else:
        print('A frase não é um palíndromo')