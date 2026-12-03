"""
EXERCÍCIO 01: Gerenciador de Contexto e Log de Rede
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Use `with open("acessos_laboratorio.txt", "w")` para criar e salvar
os horários de entrada e saída de 3 turmas no laboratório.
"""

with open("acessos_laboratorio.txt", "w", encoding="utf-8") as arquivo:
    for numero in range(1, 4):
        turma = input(f"Nome da turma {numero}: ")
        entrada = input("Horário de entrada (HH:MM): ")
        saida = input("Horário de saída (HH:MM): ")

        arquivo.write(f"Turma: {turma} | Entrada: {entrada} | Saída: {saida}\n")

print("Horários salvos em acessos_laboratorio.txt.")
