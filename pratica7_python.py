sexo = 'Mm', 'Ff'

while sexo not in ('M', 'F'):
    sexo = str(input('Qual o seu sexo? [M/F]: ')).strip().upper()[0]
print('Sexo registrado com sucesso!')
print('Fim do programa!')