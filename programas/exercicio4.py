'''
Escreva um programa em Python para imprimir somente os números pares de 1 a 100. Utilize a estrutura de repetição “while”.
'''

cont = 1

while (cont <= 100):
    if (cont % 2 == 0):
        print(cont)
    cont = cont + 1
