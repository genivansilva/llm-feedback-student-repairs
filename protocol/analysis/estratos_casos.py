"""Classifica cada caso do conjunto de teste por visibilidade do defeito e por natureza do alvo.

Ajuste o bloco CONFIGURAÇÃO e rode o arquivo (no PyCharm, botão Run).
Visibilidade, calculada sobre a saída produzida no primeiro teste que falhou (a mesma do bloco E):
  nomeia_o_alvo   exceção de nome não definido (NameError)
  outra_excecao   qualquer outra exceção ou erro do corretor
  sem_pista       nenhuma exceção: só a saída difere
Natureza: alvo_logica = sim quando algum alvo primário é de Condição, Cálculo, Repetição, Listas e textos ou Funções;
não quando todos são de Saída, Entrada ou Nomes e variáveis (tipos da revisão do avaliador 1).
Grava ESTRATOS, lido por comparar_tratamentos.py para a análise secundária.
"""

# ======================== CONFIGURAÇÃO ========================
PROMPTS = r"..\02_geracao\prompts_avaliacao.jsonl"
REVISAO_AV1 = r"..\01_referencia\avaliacao\tarefa1_avaliacao_avaliador1_20261130_1528.csv"
DADOS = r"..\00_dados\cadeias_nucleo.xlsx"
ESTRATOS = "estratos_casos.csv"
# ==============================================================

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import pandas as pd

AQUI = Path(__file__).resolve().parent
LOGICA = {"Condição", "Cálculo", "Repetição", "Listas e textos", "Funções"}


def caminho(p):
    return (AQUI / p.replace("\\", "/")).resolve()


def visibilidade(obtida):
    if "Erro:" not in obtida:
        return "sem_pista"
    erro = obtida.split("Erro:", 1)[1]
    return "nomeia_o_alvo" if re.search(r"NameError|is not defined", erro) else "outra_excecao"


def main():
    obtida = {}
    for l in open(caminho(PROMPTS), encoding="utf-8"):
        p = json.loads(l)
        if p["combinacao"] == "E":
            m = re.search(r"Saída produzida pelo código:\n(.*?)\n\nNas duas saídas", p["messages"][1]["content"], re.S)
            obtida[p["n"]] = m.group(1)
    tipos = defaultdict(set)
    for r in csv.DictReader(open(caminho(REVISAO_AV1), encoding="utf-8-sig"), delimiter=";"):
        if r["problema"] and r["papel"].startswith("Alvo"):
            tipos[r["caso"]].add(r["tipo_defeito"])
    tarefa = pd.read_excel(caminho(DADOS), sheet_name="avaliacao").set_index("n")["codigo_tarefa"]
    linhas = []
    for n in sorted(obtida):
        linhas.append([n, tarefa[n], visibilidade(obtida[n]), "sim" if tipos[n] & LOGICA else "não",
                       ", ".join(sorted(tipos[n]))])
    with open(AQUI / ESTRATOS, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["caso", "tarefa", "visibilidade", "alvo_logica", "tipos_alvo"])
        w.writerows(linhas)
    c = Counter((x[2], x[3]) for x in linhas)
    print(f"{len(linhas)} casos -> {ESTRATOS}")
    for v in ("nomeia_o_alvo", "outra_excecao", "sem_pista"):
        print(f"  {v}: alvo de lógica {c[(v, 'sim')]}, só superfície {c[(v, 'não')]}")


if __name__ == "__main__":
    main()
