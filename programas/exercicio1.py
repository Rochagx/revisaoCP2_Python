'''
Escreva um programa em Python para ler 10 valores e escrever quantos desses valores lidos estão no intervalo [10,20] (incluindo os valores 10 e 20 no intervalo) e quantos deles estão fora deste intervalo. Nesse caso, utilize a estrutura de repetição “for”.
'''
qtde_dentro_intervalo = 0
qtde_fora_intervalo = 0

for cont in range(10): # cont vai variar de 0 a 9
    num = int(input("Digite um numero inteiro: "))
    if (num >= 10 and num <= 20):
        qtde_dentro_intervalo = qtde_dentro_intervalo + 1
    else:
        qtde_fora_intervalo = qtde_fora_intervalo + 1

print(f"Quantidade de numeros dentro do intervalo: {qtde_dentro_intervalo}")
print(f"Quantidade de numeros fora do intervalo: {qtde_fora_intervalo}")

