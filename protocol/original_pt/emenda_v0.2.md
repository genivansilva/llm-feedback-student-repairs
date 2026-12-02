# Emenda v0.2 ao protocolo (02/12/2026)

## Situação no momento da emenda

- Protocolo v0.1 congelado no commit e9d1718 (02/12/2026, 10:36, UTC-3), release v0.1-protocol, DOI 10.5281/zenodo.24751205.
- Geração das 7.416 mensagens do conjunto de teste concluída depois do congelamento (primeira chamada às 10:43). Os três arquivos de resposta estão congelados com hash em `hashes_sha256.txt`.
- Nenhuma mensagem do conjunto de teste foi classificada, nem pelo avaliador baseado em LLM nem por pessoas. Nenhuma foi lida, exceto o fim de uma mensagem do caso C096, visto ao testar o script que monta os itens do avaliador.

## Motivação

Durante a revisão da Tarefa 1, o avaliador 1 observou que muitos alvos são ajustes de superfície no último passo antes da aprovação, e não as dificuldades centrais da trajetória. Uma análise externa dessa preocupação apontou três riscos: tomar a identificação do reparo como medida do valor do feedback para a aprendizagem; atribuir ao elemento testado um ganho que vem de o juiz já expor o problema; e premiar mensagens que acertam o alvo sem distinguir a forma da ajuda que oferecem. A tabela abaixo, calculada só com a referência humana e com a saída do primeiro teste que falhou, sem nenhuma mensagem do modelo, dimensiona a questão.

| O que o primeiro teste que falhou mostra | Só alvos de Saída, Entrada ou Nomes | Algum alvo de Condição, Cálculo, Repetição, Listas ou Funções |
|---|---|---|
| Exceção que nomeia o alvo (nome não definido) | 46 casos, 31 tarefas | 5 casos, 5 tarefas |
| Outra exceção | 58 casos, 16 tarefas | 20 casos, 14 tarefas |
| Só saída diferente, sem pista | 104 casos, 34 tarefas | 76 casos, 32 tarefas |

## Mudanças

1. Objetivo e conclusão do critério reformulados em termos de pertinência diagnóstica. A regra de decisão, os limiares e a análise principal não mudam.
2. Análise secundária, sem papel na decisão: os contrastes R, E e S contra a Base nos 180 casos sem pista do juiz e nos 76 desses casos com alvo de lógica (`04_analise/estratos_casos.csv`, gerado por `estratos_casos.py`).
3. Campo exploratório de forma da ajuda nas 288 mensagens classificadas pelos coautores: repete o sintoma, localiza, explica a causa, propõe uma verificação, entrega a alteração. Sem papel na decisão.
4. Limite de alcance registrado: os casos são o último obstáculo antes da aprovação, e a referência identifica o defeito do programa, não o conhecimento do estudante.

O texto completo está em `regras_de_decisao.md` (v0.2).

## Hashes

Foram acrescentados os hashes dos três arquivos de resposta da geração, dos scripts e do arquivo de estratos. O hash de `02_geracao/executar_geracao.py` mudou porque o bloco de configuração passou a apontar para os prompts do conjunto de teste: trocar `PROMPTS = "prompts_avaliacao.jsonl"` por `PROMPTS = "prompts_ensaio_eco.jsonl"` devolve o hash registrado na v0.1 (40d90d8d…).
