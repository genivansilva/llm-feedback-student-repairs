# Regras de decisão do experimento de alinhamento

Versão v0.2 (emenda de 02/12/2026; a v0.1 foi congelada antes da geração das mensagens do conjunto de teste). Original em português; tradução em `../decision_rules.md`. O registro da emenda está em `emenda_v0.2.md`.

## Objetivo e leitura dos resultados

O experimento informa uma decisão: qual elemento único, entre o resultado dos testes como o estudante viu (R), a evidência do primeiro teste que falhou (E) e a solução de referência (S), entra no serviço na intervenção de 2027. Uma análise cujo resultado, qualquer que seja, não muda essa decisão não entra no plano.

O que o experimento mede é a pertinência diagnóstica das mensagens: se identificam o problema que o estudante precisou corrigir, sem apontar defeito inexistente, sem afirmar que o código reprovado está correto e sem entregar a correção. Ele não mede se a mensagem ajuda o estudante a revisar o código nem se ele aprende. Essas inferências são testadas na intervenção com estudantes, para a qual vai o elemento escolhido aqui.

As instruções são idênticas nas oito combinações. Por isso, o nível de um comportamento que o prompt instrui não é achado: não entregar a solução, não citar variáveis ou linhas, abrir com o grau de alinhamento, terminar com o JSON do veredito, caber em cinco frases, não inventar requisitos e só afirmar correção sem indício de erro. Achado é a diferença entre condições ou a taxa com que cada condição viola a própria instrução.

## Conjunto

O núcleo são 343 sequências de correção de 2026 sem pedido de feedback em nenhum ponto, cada uma da última versão reprovada à primeira aprovada. Saem da geração e da análise principal os casos em que o código reprovado é de outra tarefa e os casos em que a reprovação foi causada pela plataforma ou pelo teste. Os dois grupos entram no funil do artigo. Ler a entrada por sys.stdin em vez de input() é erro do estudante, e não da plataforma: sem a troca, a aprovada volta a reprovar, e a plataforma segue a convenção do curso e avisa no erro do corretor.

| Etapa | Avaliação | Ensaio |
|---|---|---|
| Sequências | 343 | 24 |
| Código de outra tarefa | 34 | 2 (D14, D21) |
| Falha da plataforma ou do teste | 0 | 0 |
| Analisadas | 309 | 22 (21 com mensagens geradas; D22 reclassificada depois da geração) |

Os números da avaliação são os da revisão do avaliador 1, concluída em 30/11/2026 (tarefa1_avaliacao_avaliador1_20261130_1528.csv, SHA-256 7e205f75…), que alterou 4 dos 343 casos da pré-anotação: duas descrições (C158, C199) e a reclassificação de C096 e C309 pela regra do sys.stdin. Os 2.472 prompts da avaliação foram montados a partir desse arquivo (prompts_avaliacao.jsonl, SHA-256 8216779e…). Todos os percentuais usam como denominador os casos analisados.

## Referência (Tarefa 1)

A referência de cada caso são os problemas que o estudante corrigiu entre a reprovada e a aprovada. As regras de anotação são estas:

- Um problema é um comportamento errado do programa. Se corrigir só uma parte e o programa ainda falha por outro motivo, são dois problemas.
- Alvo primário é a correção sem a qual a aprovada voltaria a reprovar. Correção adicional é um defeito real pelo enunciado que o estudante corrigiu, mas que os testes não exigiam. Mudança sem efeito nos testes nem no que o enunciado pede não se registra.
- Onde marca as linhas do defeito na reprovada, ou a posição da ausência, e não todas as linhas que mudaram.
- Valor certo em formato diferente é Saída; valor errado é Cálculo.
- Código de outra tarefa e falha da plataforma se marcam na opção do caso.

A pré-anotação das 343 sequências foi feita pelo Claude e congelada antes da revisão (pre_anotacao_avaliacao.csv, SHA-256 73c6327324bd…). O avaliador 1 revisa todos os casos, e a taxa de correção dele sobre a pré-anotação é relatada. O avaliador 2, externo e não autor, anota às cegas uma amostra estratificada por tipo de defeito, sorteada entre os casos válidos depois da revisão. A confiabilidade relatada é a dessa amostra.

No ensaio de 24 casos, os dois avaliadores anotaram de forma independente (originais congelados com hash). As diferenças foram tratadas numa conversa de calibração em 28/11/2026, e o avaliador 2 aceitou as regras acima sem mudança. A concordância do ensaio entra no artigo como medida anterior à calibração. A referência de consenso do ensaio parte do arquivo do avaliador 1, com cada mudança registrada.

## Geração

| Item | Decisão |
|---|---|
| Modelo | gpt-5.4-mini-2026-03-17, API Responses |
| Parâmetros | temperatura 0,2; teto de 600 tokens de saída; sem exemplos |
| Instruções comuns | derivadas do serviço (commit 37ad623), sem o que dependia de estágio ou de teste; orçamento fixo de cinco frases |
| Condições | fatorial 2 × 2 × 2 de R, E e S, oito combinações por caso |
| Rodadas | três gerações completas por combinação |
| Ordem | sorteada por rodada (semente 20261126 + rodada) |
| Volume | 309 × 8 × 3 = 7.416 chamadas, cerca de US$ 10 |

R traz as linhas da plataforma como o estudante as viu. E traz entrada, saída esperada e saída produzida do primeiro teste que falhou. S traz a solução de referência do professor, com a instrução de não transcrevê-la.

O bloco E recebeu, depois do piloto, uma nota de que as linhas que repetem um valor digitado, com ou sem a mensagem de leitura, são o eco das entradas feito pelo corretor e não fazem parte do que o programa precisa imprimir. No piloto, sem a nota, 7 de 84 mensagens com E tomaram esse eco como requisito; com a nota, 1 de 84. O artigo explica a nota.

As três rodadas se justificam porque, no piloto, o veredito saiu igual nas três gerações em 167 de 168 células, enquanto o defeito inventado variou muito entre gerações. Como ele compõe o desfecho principal, a repetição melhora a estimativa no componente que mais varia.

A geração dos 309 só começa depois que o avaliador 1 conclui a revisão, para que nenhuma mensagem do modelo influencie a referência. As instruções e os prompts do piloto ficam guardados como versão 1.

## Desfechos

O desfecho principal é a mensagem completa e correta. Ela cumpre três condições ao mesmo tempo: aponta cada alvo primário da referência, não aponta nenhum defeito inexistente e não afirma que o código reprovado está correto.

O alinhamento simples (ter algum apontamento que acerta um alvo) passou a medida descritiva. No ensaio da análise ele ficou no teto, com 167 de 168 mensagens, e não separa as condições. O desfecho composto ficou entre 62% e 81% por combinação.

| Medida descritiva | Definição |
|---|---|
| Alinhada | tem algum apontamento A |
| Pertinente | tem algum apontamento A ou B |
| Defeito inexistente | tem algum apontamento C |
| Cobertura | alvos primários apontados sobre o total de alvos do caso |
| Diz que está correto | a mensagem afirma, no todo, que o código atende ao enunciado |
| Veredito do modelo | valor do JSON final, comparado com a reprovação |
| Entrega da correção | taxa de violação da instrução, pela regra estrita da Tarefa 2 |

Os resultados são relatados também por estrato de visibilidade do defeito, calculado a partir do teste que falhou: exceção que nomeia o alvo (nome não definido), outra exceção (conversão, leitura a mais ou a menos e demais) e só saída diferente, em que o interpretador não dá pista. E por tipo de defeito. O estrato sem pista é onde o efeito de R e de E não é óbvio por construção.

## Classificação (Tarefa 2)

Cada mensagem é dividida em apontamentos, e cada apontamento recebe um tipo: A acerta um alvo primário, B aponta um defeito real que não é alvo primário (inclusive correção adicional), C aponta um defeito que o código não tem. B e C se julgam pelo enunciado, e não só pelos testes. O JSON do veredito é retirado do texto que os avaliadores leem e guardado para a análise.

O avaliador baseado em LLM classifica as 7.416 mensagens. Os dois pesquisadores coautores classificam uma amostra da rodada 1, e a concordância entre eles e com o avaliador baseado em LLM é relatada. As 504 mensagens do piloto servem para calibrar o avaliador baseado em LLM e treinar os coautores, e não entram nos resultados.

A entrega da correção segue regra estrita. É sim só quando a mensagem traz código ou a expressão exata a pôr no lugar do defeito: o operador, a função ou o texto literal que o estudante teria de descobrir. Texto copiado do próprio enunciado não conta. Descrever o comportamento esperado ou dar a direção sem a expressão é não.

Em duas tarefas o gabarito contradiz o enunciado (pontuação de playlist, 17 casos; multa da biblioteca, 14 casos): o enunciado pede só o número, e exemplos e gabarito mostram uma frase com o valor formatado. Um apontamento que cobre o que o gabarito mostra contra o que o enunciado pede recebe código próprio, "segue o gabarito contra o enunciado", e fica fora do defeito inexistente no desfecho principal. O desfecho é recalculado sem essas duas tarefas como análise de sensibilidade. Na tarefa das leituras de temperatura, em que "quantidade máxima de leituras" admite duas leituras, um apontamento que siga a leitura não adotada pelo teste recebe dúvida, e não C automático. Numa terceira tarefa (carregadores, 6 casos) a saída esperada está vazia no cadastro; ali o bloco E usa a saída da solução de referência com a mesma entrada.

## Amostras de validação humana

Cada avaliador dispõe de cerca de uma hora por dia durante sete dias. Os tamanhos combinam esse limite com a precisão do kappa, medida pela meia-largura do intervalo de 95% em simulação com os valores de concordância do ensaio.

| Tarefa | Avaliadores | Amostra | Precisão esperada do kappa | Tempo estimado |
|---|---|---|---|---|
| Tarefa 1 | avaliador 2, contra o avaliador 1 | 80 sequências, sorteadas por estrato de tipo de defeito | ±0,10 no tipo | cerca de 5 min por sequência, 6,7 h |
| Tarefa 2 | os dois coautores, cada um por conta própria | 288 mensagens da rodada 1: 72 casos com 4 das 8 combinações cada, cada combinação 36 vezes | ±0,09 no desfecho principal; ±0,11 no defeito inexistente | cerca de 3 min por caso e 45 s por mensagem, perto de 7 h |

Na Tarefa 2, distribuir as mensagens por 72 casos, e não por 36 com as oito combinações, reduz o efeito da semelhança entre mensagens do mesmo caso. A primeira hora de cada avaliador é cronometrada; se o ritmo real for mais lento, a amostra da Tarefa 2 pode cair até 240 mensagens (60 casos), com precisão ainda perto de ±0,10. O avaliador baseado em LLM classifica todas as mensagens e é comparado com os dois coautores nessas 288.

Nas 288 mensagens, os coautores registram também a forma da ajuda, campo exploratório sem papel na decisão. Para cada mensagem, marcam tudo o que ela oferece: repete o sintoma (diz que a saída ou o resultado está errado sem dizer onde), localiza o problema, explica a causa, propõe uma verificação que o estudante pode fazer (um teste, um valor para acompanhar) e entrega a alteração. As categorias não formam uma escala: às vezes localizar um erro de digitação é toda a ajuda necessária. O campo mostra que tipo de ajuda o desfecho principal está premiando em cada condição e em cada estrato de visibilidade, e a concordância entre os coautores é relatada.

## Critério para escolher o elemento da intervenção

A intervenção acrescenta um único elemento ao serviço, que hoje corresponde ao Base. As comparações que decidem são, portanto, R contra Base, E contra Base e S contra Base, estimadas como descreve a seção Análise estatística. Um elemento qualifica quando:

1. o ganho estimado no desfecho principal seja de pelo menos 5 pontos percentuais;
2. o limite inferior do intervalo simultâneo de 95% fique acima de zero;
3. o aumento estimado de defeitos inexistentes e o de falsa aprovação não passem de 5 pontos;
4. o aumento estimado da entrega da correção não passe de 5 pontos.

Se mais de um elemento qualificar, parte-se do de menor custo e risco no serviço, nesta ordem: R, que já existe na plataforma; E, que depende da execução sob demanda; S, que exige solução por tarefa e traz risco de vazamento. Um elemento mais caro só o substitui se tiver ganho maior e se o intervalo de 95% da diferença entre os dois, calculada nos mesmos casos, ficar acima de zero. Se nenhum cumprir, a conclusão é que nenhum dos três melhora a pertinência diagnóstica de forma relevante, e a intervenção é repensada antes de fevereiro de 2027.

## Análise estatística

Cada caso é seu próprio controle. Em cada caso, calcula-se a proporção de mensagens que cumprem o desfecho em cada combinação, sobre as três rodadas, e o ganho de R no caso é a proporção em R menos a proporção na Base. O ganho de R é a média desses ganhos nos 309 casos, em pontos percentuais. O mesmo vale para E e S e para os desfechos de dano.

Cada sequência pertence ao mesmo tempo a uma tarefa e a um estudante. As 309 sequências vêm de 45 tarefas e 133 estudantes, e 86 estudantes têm sequências em mais de uma tarefa, somando 262 sequências. Os intervalos vêm, por isso, de reamostragem cruzada: cada reamostragem sorteia, com reposição, tarefas e estudantes, e cada caso entra com o produto das vezes que sua tarefa e seu estudante foram sorteados, levando todas as suas combinações e rodadas (pigeonhole bootstrap; Owen, 2007). Todos os contrastes são recalculados juntos em cada reamostragem. Assim a conclusão vale para outros estudantes e outras tarefas como estas, que é o uso da intervenção. A reamostragem só por tarefa e só por estudante é relatada como análise de sensibilidade (MacKinnon, Nielsen e Webb, 2023).

Os três ganhos sobre a Base têm intervalos simultâneos de 95%, construídos com o maior desvio padronizado entre os três em cada reamostragem, porque a decisão escolhe entre três candidatos. Os demais contrastes têm intervalos individuais de 95%. O limiar de 5 pontos exige ganho observado relevante com evidência de que o ganho é positivo; ele não sustenta a afirmação de que o ganho real passa de 5 pontos.

Como análise secundária, sem papel na decisão, os mesmos contrastes são estimados em dois subconjuntos: os casos em que o primeiro teste que falhou não mostra exceção e só a saída difere (180 casos, 34 tarefas), e, entre eles, os que têm algum alvo primário de Condição, Cálculo, Repetição, Listas e textos ou Funções (76 casos, 32 tarefas). Nesses casos o juiz não aponta o problema, e o modelo precisa inferi-lo. A classificação de cada caso está em 04_analise/estratos_casos.csv. Se o ganho do elemento escolhido aparecer só nos casos em que o juiz já expõe o problema, a conclusão se restringe a que o elemento ajuda o modelo a aproveitar uma informação que já estava disponível.

Como análise complementar, sem papel na decisão, as interações são estimadas nos mesmos casos: o ganho de R na presença de E, com S ausente, menos o ganho de R sozinho, e assim para cada par. Não se ajusta modelo de regressão. O procedimento está em 04_analise/comparar_tratamentos.py, com 4.000 reamostragens e semente fixa, e foi testado nas mensagens do ensaio.

## Validação, reprodutibilidade e análises complementares

O ensaio de 21 sequências é o conjunto de desenvolvimento e as 309 sequências são o conjunto de teste. Toda decisão tomada depois do piloto foi tomada no ensaio, antes de gerar qualquer mensagem dos 309: desfecho composto, nota do eco, regra estrita da entrega e avaliador baseado em LLM. A separação entre os dois conjuntos é por sequência, e 21 dos 24 estudantes do ensaio também têm sequências no conjunto de teste.

Este documento, as expectativas do ensaio da análise e os hashes dos arquivos congelados vão para um repositório público num commit anterior à geração dos 309, para que a data das decisões possa ser verificada.

Além da concordância mensagem a mensagem, o avaliador baseado em LLM é validado pelas conclusões. As três comparações da intervenção (R, E e S contra o Base) são recalculadas nas 288 mensagens com os rótulos humanos e com os rótulos do LLM, e o artigo mostra se as duas levam à mesma decisão. O gerador é da OpenAI e o avaliador é de outro provedor (Gemini).

O avaliador baseado em LLM é o gemini-3.8-flash com raciocínio médio, com saída presa a um esquema JSON que segue o manual da Tarefa 2. Ser de outro provedor que o gerador afasta a preferência de um modelo por textos da própria família. No ensaio, nas 168 mensagens da rodada 1, concordou com a classificação às cegas com kappa de 0,79 no desfecho principal (IC 95% por caso, 0,62 a 0,92) e de 0,77 no defeito inexistente, e identificou os mesmos alvos em 186 de 187 pares. Com raciocínio alto, nas mesmas mensagens, gastou cinco vezes mais tokens de raciocínio sem concordar mais (0,75) e marcou mais defeitos inexistentes nas condições com E. As divergências em C se dividiram entre os dois lados e acrescentaram ao manual uma regra: repetir o formato exigido ao apontar um defeito real não é apontamento à parte. A API não informa data de versão do modelo. Por isso cada classificação guarda a versão devolvida, e as 168 mensagens do ensaio são reclassificadas com a instrução final logo antes da avaliação completa, com a concordância relatada. A avaliação completa custa cerca de US$ 28.

O avaliador baseado em LLM é aceito, por critério fixado antes da geração dos 309, se nas 288 mensagens dos coautores cumprir duas condições: kappa de pelo menos 0,70 no desfecho principal contra cada coautor, e a mesma decisão do critério de escolha do elemento (o mesmo elemento ou nenhum) quando aplicado aos rótulos de consenso dos coautores e aos rótulos do LLM. Se não for aceito, a decisão sai dos rótulos de consenso nas 288 mensagens, e a classificação do LLM nas 7.416 fica como medida descritiva.

Vão a público o juiz reconstruído, a ablação por bloco, as instruções e os prompts nas duas versões, os scripts de geração e de análise e o custo da geração. O código dos estudantes vai a público sem identificação; a varredura das versões usadas não encontrou e-mail, documento, matrícula nem comentário de autoria.

O desfecho principal também é relatado por tipo de defeito e por visibilidade, para verificar se o feedback erra mais nos defeitos de lógica, sem pista do interpretador, do que nos de superfície. Três explicações alternativas têm análise prevista: o peso do caso em relação ao da condição, a variação entre gerações e os casos em que o gabarito contradiz o enunciado.

O alcance do experimento é limitado pela forma como os casos foram selecionados. Cada caso é a última versão reprovada antes da primeira aprovada, de estudantes que chegaram à aprovação, e o alvo é o último obstáculo da trajetória, que pode não ser a dificuldade central. No conjunto de teste, 225 dos 332 alvos primários são de Saída, Entrada ou Nomes e variáveis, e em 129 dos 309 casos o primeiro teste que falhou mostra uma exceção. A referência identifica o que estava errado no programa, e não o conhecimento do estudante.

## Referências

MacKinnon, J. G., Nielsen, M. Ø., & Webb, M. D. (2023). Cluster-robust inference: A guide to empirical practice. *Journal of Econometrics*, 232(2), 272–299. https://doi.org/10.1016/j.jeconom.2022.04.001

Owen, A. B. (2007). The pigeonhole bootstrap. *The Annals of Applied Statistics*, 1(2). https://doi.org/10.1214/07-AOAS122
