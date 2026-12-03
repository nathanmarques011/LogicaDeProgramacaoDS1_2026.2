"""
EXERCÍCIO 03: Adição ao Final de Arquivo (Append)
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Abra o arquivo `despesas_viagem.txt` no modo 'a' e anexe uma nova linha
de despesa sem apagar o histórico anterior.
"""

despesa = input("Informe a descrição e o valor da nova despesa: ")

with open("despesas_viagem.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write(despesa + "\n")

print("Despesa adicionada! Histórico atualizado:")
with open("despesas_viagem.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
