# Código melhorado da prática 11
a1 = int(input('Primeiro termo: '))
an = int(input('Último termo: '))
r = int(input('Razão: '))

while a1 <= an and a1 != 0:
    print(a1)
    a1 += r

    if a1 >= an:
        escolha = str(input('Quer acrescentar mais alguns termos na razão? [S/N]')).upper()[0]
        if escolha in 'N':
            break
        else:
            num = int(input('Quantos termos você deseja adicionar? '))
            an += r * num

