"""
DESAFIO 06: AUDITORIA E ANÁLISE DE LOGS SUSPEITOS
Disciplina: Lógica de Programação com Python

RELATÓRIO DA INVESTIGAÇÃO:
Abra um arquivo de log, percorra suas linhas e contabilize quantas vezes
as palavras "ERROR" ou "FAIL" aparecem.
"""

import re

nome_arquivo = input("Informe o nome ou caminho do log para auditoria: ")
total_error = 0
total_fail = 0
linhas_suspeitas = 0

try:
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        for numero, linha in enumerate(arquivo, start=1):
            erros = len(re.findall(r"\bERROR\b", linha))
            falhas = len(re.findall(r"\bFAIL\b", linha))
            total_error += erros
            total_fail += falhas

            if erros + falhas > 0:
                linhas_suspeitas += 1
                print(f"Linha {numero}: {linha.rstrip()}")

    print("\nRelatório da auditoria:")
    print(f"Ocorrências de ERROR: {total_error}")
    print(f"Ocorrências de FAIL: {total_fail}")
    print(f"Total de ocorrências: {total_error + total_fail}")
    print(f"Linhas suspeitas: {linhas_suspeitas}")
except FileNotFoundError:
    print("Aviso: o arquivo de log não foi encontrado.")
