for ano_nascimento in range(0, 7):
    nome = input("Digite seu nome: ")
    ano_nascimento = int(input("Digite seu ano de nascimento: "))
    if ano_nascimento <= 2008:
        print('Você é maior de idade.')
    else:
        print('Você ainda não é maior de idade')
