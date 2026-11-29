# Revisão CP2 — Python (FIAP)

Lista de revisão para o Checkpoint 2 de Python, do curso de Análise e Desenvolvimento de Sistemas da FIAP. Os exercícios praticam as estruturas de repetição `for` e `while`, contadores, acumuladores e `match/case`.

## Exercícios

| Arquivo | O que faz | Estrutura |
| --- | --- | --- |
| [`exercicio1.py`](programas/exercicio1.py) | Lê 10 números e conta quantos estão dentro e fora do intervalo [10, 20] | `for` |
| [`exercicio2.py`](programas/exercicio2.py) | Soma os *n* primeiros termos da série S = 1/1 + 2/3 + 3/5 + … | `for` |
| [`exercicio3.py`](programas/exercicio3.py) | Eleição com três candidatos: recebe os votos e mostra o total de cada um | `for` + `match/case` |
| [`exercicio4.py`](programas/exercicio4.py) | Imprime os números pares de 1 a 100 | `while` |
| [`exercicio5.py`](programas/exercicio5.py) | Pesquisa de salário e filhos: médias, maior salário e % com salário abaixo de R$ 150 (encerra com salário negativo) | `while` |

## Como rodar

Precisa do Python 3.10 ou mais novo (o `match/case` do exercício 3 não existe em versões anteriores).

```bash
git clone https://github.com/Rochagx/revisaoCP2_Python.git
cd revisaoCP2_Python
python3 programas/exercicio1.py
```

Troque o nome do arquivo para rodar os outros exercícios. Todos leem os dados pelo terminal.

## Autor

Guilherme Rocha — [GitHub](https://github.com/Rochagx) · [LinkedIn](https://www.linkedin.com/in/guilherme-rocha-tech)
