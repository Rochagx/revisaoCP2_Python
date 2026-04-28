'''
Faça um programa em Python que solicite ao usuário o valor de n e que mostre os n termos da Série a seguir:

S = 1/1 + 2/3 + 3/5 + 4/7 + 5/9 + ... + n/m.

Nesse caso, utilize a estrutura de repetição “for”.
'''

m = 1
soma = 0

n = int(input("Digite o valor de n (quantidade de termos da serie): "))

for cont in range(1,n+1):
    soma = soma + (cont/m)
    m = m + 2

print(f"O {n}-esimo termo da serie eh {soma:.2f}")



