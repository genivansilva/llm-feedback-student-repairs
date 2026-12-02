"""Análise estatística principal: ganho de cada elemento (R, E, S) sobre a Base, pareado por caso.

Ajuste o bloco CONFIGURAÇÃO e rode o arquivo (no PyCharm, botão Run).

Entrada: um CSV de rótulos com uma linha por mensagem (item; caso; combinacao; rodada; composto; tem_c;
falso_correto; entrega), como os rotulos_*.csv que 03_classificacao/comparar_avaliador.py grava.

Procedimento, como nas Regras de decisão:
1. Em cada caso, a proporção de mensagens que cumprem o desfecho é calculada por combinação, sobre as rodadas.
   O ganho de R no caso é a proporção em R menos a proporção na Base; o ganho de R é a média desses ganhos
   nos casos, em pontos percentuais. O mesmo para E e S, e para os desfechos de dano.
2. Intervalos por reamostragem de grupos inteiros, cada grupo levando todos os seus casos, combinações e rodadas.
   Com UNIDADE = "tarefa+estudante", tarefas e estudantes são sorteados ao mesmo tempo, e cada caso entra com o
   produto das vezes que sua tarefa e seu estudante saíram (pigeonhole bootstrap, Owen, 2007). Os contrastes são
   recalculados na mesma reamostragem.
3. Os três ganhos principais têm intervalos simultâneos de 95% (maior desvio padronizado entre os três em cada
   reamostragem). Os demais contrastes têm intervalos individuais de 95% (percentis).
4. Decisão: um elemento qualifica com ganho estimado de pelo menos LIMIAR_GANHO pontos, limite inferior simultâneo
   acima de zero e aumento estimado de no máximo LIMIAR_DANO pontos em defeito inexistente, falsa aprovação e
   entrega da correção. Com mais de um qualificado, parte-se do mais barato (ORDEM_CUSTO); um mais caro só o
   substitui se tiver ganho maior e o intervalo da diferença entre os dois ficar acima de zero.
5. Secundária, sem papel na decisão (emenda v0.2): os mesmos contrastes num subconjunto de casos (SUBCONJUNTO),
   como os sem pista do juiz e os sem pista com alvo de lógica.
6. Complementar, sem papel na decisão: interação de cada par (ganho de X na presença de Y, com o terceiro ausente,
   menos o ganho de X sozinho; é a mesma conta com os papéis de X e Y trocados).
"""

# ======================== CONFIGURAÇÃO ========================
ROTULOS = r"..\03_classificacao\comparacao\rotulos_gemini-3.8-flash_medium_rep1.csv"
DADOS = r"..\00_dados\cadeias_nucleo.xlsx"      # para a tarefa de cada caso
ESTUDANTES = r"..\00_dados\cadeia_estudante.csv"  # cadeia_id;estudante (pseudônimo), gerado por 00_dados/mapa_estudantes.py
UNIDADE = "tarefa+estudante"                    # tarefa+estudante (decisão), tarefa, estudante ou caso
REPETICOES = 4000
SEMENTE = 20261202
LIMIAR_GANHO = 5.0                              # pontos percentuais
LIMIAR_DANO = 5.0
ORDEM_CUSTO = "RES"
# Análise secundária (emenda v0.2): restringe aos casos de um estrato de estratos_casos.py. None = todos os casos.
# Exemplos: {"visibilidade": "sem_pista"}; {"visibilidade": "sem_pista", "alvo_logica": "sim"}
ESTRATOS = "estratos_casos.csv"
SUBCONJUNTO = None
SAIDA = "resultado_comparacao_tratamentos.md"   # gravado ao lado deste script; com SUBCONJUNTO, ganha um sufixo
# ==============================================================

import csv
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

AQUI = Path(__file__).resolve().parent
COMBS = ["Base", "R", "E", "S", "RE", "RS", "ES", "RES"]
DANOS = [("tem_c", "Defeito inexistente"), ("falso_correto", "Falsa aprovação"), ("entrega", "Entrega da correção")]


def caminho(p):
    return (AQUI / p.replace("\\", "/")).resolve()


def comb(*els):
    s = "".join(c for c in "RES" if c in els)
    return s or "Base"


def le_rotulos():
    p = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    for r in csv.DictReader(open(caminho(ROTULOS), encoding="utf-8-sig"), delimiter=";"):
        for v in ("composto", "tem_c", "falso_correto", "entrega"):
            p[r["caso"]][r["combinacao"]][v].append(int(r[v]))
    return {c: {k: {v: float(np.mean(x)) for v, x in d2.items()} for k, d2 in d1.items()} for c, d1 in p.items()}


def grupos(casos):
    """Para cada dimensão de reamostragem, o rótulo do grupo de cada caso."""
    if UNIDADE == "caso":
        return {"caso": {c: c for c in casos}}
    abas = pd.read_excel(caminho(DADOS), sheet_name=None)
    info = pd.concat([abas["desenvolvimento"], abas["avaliacao"]])[["n", "cadeia_id", "codigo_tarefa"]].set_index("n")
    dims = {}
    for dim in UNIDADE.split("+"):
        if dim == "tarefa":
            dims[dim] = {c: str(info.loc[c, "codigo_tarefa"]) for c in casos}
        elif dim == "estudante":
            est = {r["cadeia_id"]: r["estudante"]
                   for r in csv.DictReader(open(caminho(ESTUDANTES), encoding="utf-8-sig"), delimiter=";")}
            faltam = [c for c in casos if info.loc[c, "cadeia_id"] not in est]
            if faltam:
                raise SystemExit(f"{len(faltam)} casos sem estudante no arquivo, por exemplo {faltam[:5]}")
            dims[dim] = {c: est[info.loc[c, "cadeia_id"]] for c in casos}
        else:
            raise SystemExit("UNIDADE deve ser tarefa+estudante, tarefa, estudante ou caso.")
    return dims


def contrastes():
    """Lista de (nome, variável, combinação A, combinação B, combinação C, combinação D): (A − B) − (C − D)."""
    L = [(f"{x}−Base", "composto", x, "Base", None, None) for x in "RES"]
    L += [(f"{x}−Base", v, x, "Base", None, None) for v, _ in DANOS for x in "RES"]
    L += [(f"{x}−{y}", "composto", x, y, None, None) for x in "RES" for y in "RES" if x < y]
    for x in "RES":
        for y in "RES":
            if x < y:  # (XY − Y) − (X − Base) é igual a (XY − X) − (Y − Base): uma interação por par
                L.append((f"interação {x}×{y}: ganho de {x} com {y} − ganho de {x} sozinho", "composto",
                          comb(x, y), y, x, "Base"))
    return L


def main():
    P = le_rotulos()
    if SUBCONJUNTO:
        est = list(csv.DictReader(open(caminho(ESTRATOS), encoding="utf-8-sig"), delimiter=";"))
        manter = {r["caso"] for r in est if all(r[k] == v for k, v in SUBCONJUNTO.items())}
        P = {c: v for c, v in P.items() if c in manter}
    casos = sorted(P)
    dims = grupos(casos)
    C = contrastes()
    D = np.zeros((len(casos), len(C)))
    M = np.zeros((len(casos), len(C)))
    for i, c in enumerate(casos):
        for k, (_, v, a, b, cc, d) in enumerate(C):
            try:
                val = P[c][a][v] - P[c][b][v]
                if cc:
                    val -= P[c][cc][v] - P[c][d][v]
            except KeyError:
                continue
            D[i, k], M[i, k] = val, 1
    est = D.sum(0) / M.sum(0) * 100
    # Reamostragem: em cada dimensão, sorteiam-se grupos inteiros com reposição; o peso de um caso é o produto
    # das vezes que seus grupos foram sorteados (com duas dimensões, é o pigeonhole bootstrap de Owen, 2007).
    rng = np.random.default_rng(SEMENTE)
    W = np.ones((REPETICOES, len(casos)))
    for dim, g in dims.items():
        nomes = sorted(set(g.values()))
        ig = {n: i for i, n in enumerate(nomes)}
        cont = rng.multinomial(len(nomes), np.full(len(nomes), 1 / len(nomes)), size=REPETICOES)
        W *= cont[:, [ig[g[c]] for c in casos]]
    with np.errstate(invalid="ignore", divide="ignore"):
        boot = (W @ D) / (W @ M) * 100
    boot = boot[~np.isnan(boot).any(1)]
    ic = np.percentile(boot, [2.5, 97.5], axis=0)
    idx = {nome + "|" + v: k for k, (nome, v, *_r) in enumerate(C)}
    pr = [idx[f"{x}−Base|composto"] for x in "RES"]
    se = boot[:, pr].std(0, ddof=1)
    tmax = np.max(np.abs(boot[:, pr] - est[pr]) / se, axis=1)
    cq = np.quantile(tmax, 0.95)
    sim = {x: (est[k] - cq * s, est[k] + cq * s) for x, k, s in zip("RES", pr, se)}

    # decisão
    qual, motivos = [], {}
    for x in "RES":
        k = idx[f"{x}−Base|composto"]
        danos = {v: est[idx[f"{x}−Base|{v}"]] for v, _ in DANOS}
        ok = est[k] >= LIMIAR_GANHO and sim[x][0] > 0 and all(d <= LIMIAR_DANO for d in danos.values())
        motivos[x] = (f"ganho {est[k]:+.1f} (mínimo {LIMIAR_GANHO:.0f}); limite inferior simultâneo {sim[x][0]:+.1f} "
                      f"(precisa > 0); danos " + ", ".join(f"{n} {danos[v]:+.1f}" for v, n in DANOS))
        if ok:
            qual.append(x)
    if not qual:
        decisao = "Nenhum elemento qualifica: a intervenção é repensada."
    else:
        cand = [x for x in ORDEM_CUSTO if x in qual][0]
        trilha = [f"parte de {cand}, o mais barato entre os qualificados"]
        for z in [x for x in ORDEM_CUSTO if x in qual and x != cand]:
            a, b = sorted((z, cand))
            k = idx[f"{a}−{b}|composto"]
            dif = est[k] if a == z else -est[k]
            lo = ic[0, k] if a == z else -ic[1, k]
            if dif > 0 and lo > 0:
                trilha.append(f"{z} supera {cand}: diferença {dif:+.1f}, limite inferior {lo:+.1f}")
                cand = z
            else:
                trilha.append(f"{z} não supera {cand}: diferença {dif:+.1f}, limite inferior {lo:+.1f}")
        decisao = f"Elemento escolhido: {cand} ({'; '.join(trilha)})."

    desc = "; ".join(f"{dim}: {len(set(g.values()))} grupos, casos por grupo " +
                     ", ".join(f"{n} em {q}" for n, q in sorted(Counter(Counter(g.values()).values()).items()))
                     for dim, g in dims.items())
    rel = ["# Comparação dos tratamentos", "",
           f"Rótulos: {Path(ROTULOS.replace(chr(92), '/')).name}. Casos: {len(casos)}. "
           f"Reamostragem por {UNIDADE} ({desc}). Reamostragens válidas: {len(boot)} de {REPETICOES}.",
           f"Subconjunto: {SUBCONJUNTO or 'todos os casos'}.", "",
           "## Ganho sobre a Base no desfecho principal (pontos percentuais)", "",
           "| Elemento | Ganho | IC 95% simultâneo | IC 95% individual |", "|---|---|---|---|"]
    for x, k in zip("RES", pr):
        rel.append(f"| {x} | {est[k]:+.1f} | {sim[x][0]:+.1f} a {sim[x][1]:+.1f} | {ic[0, k]:+.1f} a {ic[1, k]:+.1f} |")
    rel += ["", "## Danos: aumento sobre a Base (pontos percentuais)", "",
            "| Desfecho | " + " | ".join("RES") + " |", "|---|---|---|---|"]
    for v, n in DANOS:
        rel.append(f"| {n} | " + " | ".join(f"{est[idx[f'{x}−Base|{v}']]:+.1f} ({ic[0, idx[f'{x}−Base|{v}']]:+.1f} a "
                                              f"{ic[1, idx[f'{x}−Base|{v}']]:+.1f})" for x in "RES") + " |")
    rel += ["", "## Decisão", ""] + [f"- {x}: {'qualifica' if x in qual else 'não qualifica'}; {motivos[x]}." for x in "RES"]
    rel += ["", decisao, "", "## Diferenças entre elementos e interações (complementar)", "",
            "| Contraste | Estimativa | IC 95% |", "|---|---|---|"]
    for k, (nome, v, *_r) in enumerate(C):
        if v == "composto" and "Base" not in nome.split("−")[-1]:
            rel.append(f"| {nome} | {est[k]:+.1f} | {ic[0, k]:+.1f} a {ic[1, k]:+.1f} |")
    nome = SAIDA if not SUBCONJUNTO else SAIDA.replace(".md", "_" + "_".join(f"{k}-{v}" for k, v in SUBCONJUNTO.items()) + ".md")
    (AQUI / nome).write_text("\n".join(rel), encoding="utf-8")
    print("\n".join(rel))


if __name__ == "__main__":
    main()
