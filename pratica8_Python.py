from random import randint

escolha_computador = randint(0, 10)
escolha_usuario = int(input('Escolha um número entre 0 e 10: '))
tentativas = 0

while escolha_usuario != escolha_computador:
    escolha_usuario = int(input('Tente novamente! \nEscolha um número entre 0 e 10: '))
    tentativas += 1
print(f'Parabéns! Você acertou o número escolhido pelo computador em {tentativas} tentativas!')