"""
EXERCÍCIO 04: Contagem de Falhas em Logs
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Leia um arquivo de texto e conte a frequência de palavras-chave de erro
exibindo o relatório consolidado.
"""

import re

nome_arquivo = input("Informe o nome ou caminho do arquivo de log: ")
total_error = 0
total_fail = 0

try:
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            # Conta palavras completas, mesmo quando acompanhadas de pontuação.
            total_error += len(re.findall(r"\bERROR\b", linha))
            total_fail += len(re.findall(r"\bFAIL\b", linha))

    print(f"Ocorrências de ERROR: {total_error}")
    print(f"Ocorrências de FAIL: {total_fail}")
    print(f"Total de falhas: {total_error + total_fail}")
except FileNotFoundError:
    print("Aviso: o arquivo de log não foi encontrado.")
