'''
A prefeitura de uma cidade deseja fazer uma pesquisa entre seus habitantes. Escreva um programa em Python para coletar dados sobre o salário e número de filhos de cada habitante e após as leituras, escrever:

a) Média de salário da população

b) Média do número de filhos

c) Maior salário dos habitantes

d) Percentual de pessoas com salário menor que R$ 150,00

Obs.: O final das leituras dos dados se dará com a entrada de um “salário negativo”. Utilize a estrutura de repetição “while”.
'''
soma_salarios = 0
qtde_habitantes = 0
soma_nro_filhos = 0
qtde_pessoas_salario_menor_150 = 0

salario = float(input("Digite o salario do habitante (negativo para sair): "))

while (salario >= 0):
    soma_salarios = soma_salarios + salario
    qtde_habitantes = qtde_habitantes + 1
    nro_filhos = int(input("Digite o numero de filhos do habitante: "))
    soma_nro_filhos = soma_nro_filhos + nro_filhos
    if (salario < 150):
        qtde_pessoas_salario_menor_150 = qtde_pessoas_salario_menor_150 + 1
    # encontrar o maior salario
    if (qtde_habitantes == 1): # primeiro salario
        maior_salario = salario
    else: # demais salarios
        if (salario > maior_salario):
            maior_salario = salario

    salario = float(input("Digite o salario do habitante (negativo para sair): "))

media_salarial = soma_salarios / qtde_habitantes
print(f"A media salarial dos habitantes eh R${media_salarial:.2f}")
media_nro_filhos = soma_nro_filhos / qtde_habitantes
print(f"A media do numero de filhos dos habitantes eh {media_nro_filhos:.2f}")
print(f"O maior salario dos habitantes eh R${maior_salario:.2f}")
perc_salario_menor_150 = (qtde_pessoas_salario_menor_150 / qtde_habitantes) * 100
print(f"Percentual de pessoas que ganham menos do que 150,00: {perc_salario_menor_150}%")