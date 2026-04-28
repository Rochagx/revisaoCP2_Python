'''
Numa eleição existem três candidatos. Faça um programa em Python que solicite ao usuário o número total de eleitores. Em seguida, peça para cada eleitor votar e ao final mostre o número de votos de cada candidato. Nesse caso, utilize a estrutura de repetição “for”.
'''
qtde_votos_c1 = 0
qtde_votos_c2 = 0
qtde_votos_c3 = 0

num_total_eleitores = int(input("Digite o numero total de eleitores: "))

for cont in range(1,num_total_eleitores+1):
    opcao_voto = int(input(f"Em qual candidato o eleitor {cont} quer votar (1-Candidato 1 / 2-Candidato 2 / 3-Candidato 3)? "))
    match opcao_voto:
        case 1:
            qtde_votos_c1 = qtde_votos_c1 + 1
        case 2:
            qtde_votos_c2 = qtde_votos_c2 + 1
        case 3:
            qtde_votos_c3 = qtde_votos_c3 + 1
        case _:
            print("Esse candidato nao existe! ")

print(f"Quantidade de votos - Candidato 1: {qtde_votos_c1}")
print(f"Quantidade de votos - Candidato 2: {qtde_votos_c2}")
print(f"Quantidade de votos - Candidato 3: {qtde_votos_c3}")