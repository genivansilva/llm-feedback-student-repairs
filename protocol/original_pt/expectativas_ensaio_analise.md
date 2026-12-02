# Ensaio da análise: expectativas registradas antes da classificação

Data: 29/11/2026, antes de classificar qualquer mensagem do piloto.
Material: 168 mensagens da rodada 1 do ensaio (21 casos válidos × 8 combinações de R, E e S), classificadas pelo manual da Tarefa 2 contra a referência de consenso do ensaio.
Objetivo do ensaio: verificar se as análises planejadas discriminam alguma coisa e se respondem à decisão do experimento, antes de gastar a revisão dos 343 e a geração dos 307. Com 21 casos, nenhum número daqui é estimativa de efeito.

Decisão que o experimento informa: qual elemento único (R, E ou S) entra no serviço na intervenção de 2027.

Regra de leitura: nível de comportamento que o prompt instrui (não entregar a solução, não citar variáveis ou linhas, abrir com o grau de alinhamento, terminar com o JSON, caber em cinco frases, não inventar requisitos, só dizer "correto" sem indício de erro) não é achado. Achado é diferença entre condições, ou a taxa com que cada condição viola a própria instrução.

| Análise | O que mudaria a decisão | Expectativa antes de ver |
|---|---|---|
| A1. Mensagem alinhada (tem A), por R, E e S | Um fator elevar o alinhamento em 10 pontos ou mais | Teto: 85% ou mais em todas as condições, porque os defeitos do ensaio são majoritariamente de superfície. Se acontecer, A1 sozinha não escolhe o elemento |
| A2. Defeito inexistente (tem C), por fator | Um fator aumentar C em 10 pontos ou mais conta contra ele; reduzir conta a favor | Sem expectativa firme; o piloto já mostrou C no D11 e no D19 |
| A3. Diz que está correto num código reprovado, por fator | Qualquer fator que zere esse erro tem valor, porque é o erro mais danoso | Concentrado nas condições sem R e sem E (D10 no Base) |
| A4. Entrega da correção, por fator | S aumentar a entrega em 10 pontos ou mais pesa contra S | Nível baixo em tudo, por instrução; S um pouco acima |
| A5. A1 dentro de cada estrato de visibilidade (exceção que o interpretador mostra contra só saída diferente) | E ou R ajudarem no estrato em que o interpretador é mudo | Efeito de R e E concentrado no estrato de exceção, o que é óbvio por construção; o estrato mudo é o que interessa |
| A6. Cobertura nos casos com mais de um alvo (D01, D05, D23) | Um fator aumentar a cobertura de forma consistente | Cobertura incompleta nas condições sem execução (D01 com S já perdeu o nome da variável) |

Sinal de alerta para o desenho: se A1, A2, A3 e A4 saírem iguais entre condições, ou só com efeitos óbvios por construção, os desfechos do experimento precisam ser redefinidos antes da geração dos 307.
