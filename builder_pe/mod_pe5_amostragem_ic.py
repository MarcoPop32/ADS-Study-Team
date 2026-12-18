"""Módulo 5 de PE — Amostragem, Teorema Central do Limite e Intervalos de Confiança (Frente PE II)."""
from __future__ import annotations

import math


TOPICS_PE5 = [
    {
        "id": "pe-5-1",
        "num": "5.1",
        "title": "Por que Amostrar: Parâmetros vs. Estatísticas",
        "pdfRef": "BM6 Cap. 10 (10.1–10.3, 10.6, pp. 261-266, 271-272; PDF pp. 278-283, 288-289)",
        "summary": "Distinga parâmetros populacionais fixos e desconhecidos ($\\mu, \\sigma^2, p$) de estatísticas amostrais aleatórias ($\\bar{X}, S^2, \\hat{p}$) e entenda por que a inferência substitui o censo.",
        "conceptHtml": (
            "<p>Em <strong>Estatística Inferencial</strong>, raramente conseguimos observar todos os elementos da <strong>população</strong> ($N$). "
            "Um <strong>censo</strong> (coleta exaustiva de todos os $N$ indivíduos) costuma ser inviável por custo financeiro, tempo de processamento, "
            "destruição do item testado (ex.: testes de estresse de SSDs até a queima) ou porque a população é conceitualmente infinita (ex.: todas as requisições futuras de uma API).</p>"
            "<p>Por isso extraímos uma <strong>amostra</strong> de tamanho $n$ e distinguimos rigorosamente duas categorias de quantidades:</p>"
            "<ul>"
            "<li><strong>Parâmetro:</strong> é uma medida numérica fixa (porém geralmente desconhecida) que descreve toda a população — denotada por letras gregas ou maiúsculas como média populacional $\\mu$, variância $\\sigma^2$, desvio-padrão $\\sigma$ e proporção $p$.</li>"
            "<li><strong>Estatística (ou estimador):</strong> é uma função calculada exclusivamente a partir dos dados da amostra — denotada por $\\bar{X}$, $S^2$, $S$ e $\\hat{p}$. Antes de sortear a amostra, uma estatística é uma <em>variável aleatória</em>; após a coleta, o valor numérico obtido ($\\bar{x}, s^2, \\hat{p}$) é uma <em>estimativa</em>.</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Ao cozinhar uma panela grande de sopa, você não precisa tomar a panela inteira (censo) para saber se está salgada: basta mexer bem e provar uma colherada (amostra). "
            "O teor real de sal na panela é o <strong>parâmetro</strong> $p$ (fixo naquele instante); o teor medido na colherada é a <strong>estatística</strong> $\\hat{p}$ (varia levemente de colherada para colherada).</p>"
            "<p><strong>Ponte com ADS:</strong> Em telemetria de sistemas de alta escala (bilhões de eventos/dia), gravar 100% dos traces distribuídos satura rede e disco. "
            "Plataformas de observabilidade usam <em>sampling</em> (ex.: coletar $n = 1\\,000$ requisições por minuto) para estimar a latência média real $\\mu$ e a taxa de erro HTTP 5xx $p$ com baixo overhead.</p>"
        ),
        "language": "math",
        "code": """PROBLEMA:
Um cluster de microsserviços processou N = 2.000.000 requisições no dia.
Um engenheiro coleta uma amostra aleatória de n = 5 requisições com latências (ms):
x = [40, 44, 38, 46, 42]

PASSO 1 — Identificar População vs. Amostra:
  População: N = 2.000.000 requisições (parâmetros μ, σ², p desconhecidos)
  Amostra:   n = 5 requisições observadas

PASSO 2 — Calcular as Estatísticas Amostrais (estimativas pontuais):
  Média amostral:
    x̄ = (40 + 44 + 38 + 46 + 42) / 5 = 210 / 5 = 42,0 ms

  Variância amostral (divisor n - 1 = 4 para não-viesamento):
    s² = [(40-42)² + (44-42)² + (38-42)² + (46-42)² + (42-42)²] / (5 - 1)
       = [4 + 4 + 16 + 16 + 0] / 4 = 40 / 4 = 10,0 ms²
    s  = √10,0 ≈ 3,162 ms

PASSO 3 — Conclusão Inferencial:
  42,0 ms é uma estatística (estimativa de μ), NÃO o parâmetro μ exato.""",
        "logicSteps": [
            "Parâmetros ($\\mu, \\sigma, p$) pertencem à população inteira: são constantes desconhecidas que não mudam quando trocamos de amostra.",
            "Estatísticas ($\\bar{X}, S, \\hat{p}$) dependem da amostra sorteada: são variáveis aleatórias antes da coleta e números concretos ($\\bar{x}, s$) depois da coleta.",
            "A variância amostral $s^2$ divide por $n-1$ (graus de liberdade) para compensar o fato de $\\bar{x}$ estar mais perto da amostra do que $\\mu$."
        ],
        "pitfall": (
            "Confundir a média amostral $\\bar{x}$ com o parâmetro populacional $\\mu$, ou afirmar que um parâmetro varia de amostra para amostra. "
            "Quem varia entre amostras diferentes é a <strong>estatística</strong> ($\\bar{X}$); o parâmetro $\\mu$ permanece fixo."
        ),
        "memoryDiagram": {
            "caption": "Separação de papéis na Inferência Estatística (BM6 Cap. 10).",
            "cells": [
                {"idx": 0, "addr": "População (N)", "val": "μ, σ², σ, p", "tag": "Parâmetros (fixos, desconhecidos)"},
                {"idx": 1, "addr": "Amostra (n)", "val": "x̄, s², s, p̂", "tag": "Estatísticas (aleatórias em X̄, P̂)"},
                {"idx": 2, "addr": "Ponte", "val": "Inferência + Erro", "tag": "Generaliza da amostra para N"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-1",
                "tabLabel": "Parâmetro vs Estatística",
                "badge": "1D • Inferência",
                "title": "Da população ao cálculo de estimativas pontuais",
                "desc": "Acompanhe como duas amostras da mesma população produzem estatísticas diferentes para o mesmo parâmetro fixo μ.",
                "kind": "1d",
                "codeLines": [
                    "População N=2M -> μ = 41.5 ms (desconhecido)",
                    "Amostra A (n=5): [40, 44, 38, 46, 42] -> x̄_A",
                    "Amostra B (n=5): [39, 41, 43, 40, 42] -> x̄_B"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"μ (parâmetro)": "41.5 ms (fixo)", "status": "Desconhecido pelo analista"},
                        "note": "O parâmetro populacional μ existe como valor fixo único na população.",
                        "cells": [
                            {"idx": 0, "addr": "Pop", "label": "μ", "val": "41.5", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "A", "label": "x̄_A", "val": "—", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "B", "label": "x̄_B", "val": "—", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"x̄_A": "42.0 ms", "s_A": "3.162 ms"},
                        "note": "Primeira amostra gera estimativa pontual x̄_A = 42.0 ms (erro amostral +0.5 ms).",
                        "cells": [
                            {"idx": 0, "addr": "Pop", "label": "μ", "val": "41.5", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "A", "label": "x̄_A", "val": "42.0", "active": True, "ptrs": ["μ"]},
                            {"idx": 2, "addr": "B", "label": "x̄_B", "val": "—", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"x̄_B": "41.0 ms", "variação": "Flutuação amostral"},
                        "note": "Segunda amostra da mesma população gera x̄_B = 41.0 ms: estatísticas variam; μ continua 41.5!",
                        "cells": [
                            {"idx": 0, "addr": "Pop", "label": "μ", "val": "41.5", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "A", "label": "x̄_A", "val": "42.0", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "B", "label": "x̄_B", "val": "41.0", "active": True, "ptrs": ["μ"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-5-2",
        "num": "5.2",
        "title": "Amostragem Aleatória Simples (AAS) e Viés de Seleção",
        "pdfRef": "BM6 Cap. 10 (10.4–10.5, pp. 267-271; PDF pp. 284-288)",
        "summary": "Compreenda a Amostragem Aleatória Simples com e sem reposição (AASc/AASs) e por que a equiprobabilidade elimina o viés de seleção.",
        "conceptHtml": (
            "<p>Uma <strong>Amostra Aleatória Simples (AAS)</strong> de tamanho $n$ extraída de uma população finita de tamanho $N$ é o plano probabilístico básico em que "
            "<strong>todo subconjunto possível de $n$ elementos tem exatamente a mesma probabilidade de ser escolhido</strong> (e, por consequência, cada indivíduo tem a mesma probabilidade $n/N$ de entrar na amostra).</p>"
            "<ul>"
            "<li><strong>AAS com reposição (AASc):</strong> após sortear o elemento, ele retorna à lista e pode ser sorteado novamente. Há $N^n$ amostras ordenadas possíveis; as observações $X_1, \\dots, X_n$ são independentes e identicamente distribuídas (<em>i.i.d.</em>).</li>"
            "<li><strong>AAS sem reposição (AASs):</strong> o elemento sorteado não volta à população. Há $\\binom{N}{n}$ subconjuntos distintos possíveis; quando $n \\ll N$ (regra prática $n/N \\le 0{,}05$), a dependência entre retiradas é desprezível e trata-se como <em>i.i.d.</em></li>"
            "</ul>"
            "<p><strong>Viés de Seleção:</strong> ocorre quando o mecanismo de coleta favorece sistematicamente certos perfis da população (ex.: entrevistar apenas usuários que abriram ticket de suporte, ou coletar logs apenas no horário da madrugada). Aumentar $n$ em uma amostra enviesada <em>não corrige</em> o viés!</p>"
            "<p><strong>Analogia:</strong> Uma urna com $N$ bolas numeradas bem misturadas garante AAS: nenhuma bola tem vantagem de tamanho ou peso. Se as bolas mais pesadas afundam e só pegamos no topo, há viés de seleção.</p>"
            "<p><strong>Ponte com ADS:</strong> Em SQL/Python, ao sortear usuários para um teste A/B ou auditar registros, usar um gerador pseudoaleatório uniforme (<code>random.sample(ids, k=n)</code> para AASs ou <code>random.choices</code> para AASc) sobre um <em>cadastro completo</em> garante ausência de viés de seleção.</p>"
        ),
        "language": "math",
        "code": """CENÁRIO:
Cadastro completo com N = 1.000 contas ativas (IDs 1..1000). Queremos sortear n = 4 contas por AAS.

CASO 1 — AAS sem reposição (AASs):
  Número de combinações possíveis de 4 contas distintas:
    C(1000, 4) = 1000! / (4! · 996!) = 41.417.124.750 subconjuntos equiprováveis
  Probabilidade de cada indivíduo ser incluído na amostra:
    π_i = n / N = 4 / 1000 = 0,004 (0,4%)
  Fração amostral:
    f = n / N = 0,004 <= 0,05  -> correção de população finita é desprezível.

CASO 2 — AAS com reposição (AASc):
  Número de sequências ordenadas possíveis:
    N^n = 1000^4 = 10^12 sequências equiprováveis
  Variáveis X₁, X₂, X₃, X₄ são rigorosamente i.i.d.

CONTRAEXEMPLO (Viés de Seleção):
  "Pegar os primeiros 400 usuários que responderam um pop-up no app"
  -> NÃO é AAS (viés de autosseleção: usuários mais engajados têm probabilidade maior).""",
        "logicSteps": [
            "Na AAS, exige-se um cadastro (marco amostral) cobrindo a população e sorteio aleatório equiprovável.",
            "Na AAS sem reposição (AASs), elementos não se repetem e a fração amostral $f = n/N$ mede se a população finita exige correção ($f > 5\\%$).",
            "Viés de seleção é um erro sistemático do plano de coleta; dobrar ou triplicar $n$ com o mesmo método viciado apenas torna a estimativa errada mais precisa em torno do valor errado."
        ],
        "pitfall": (
            "Acreditar que aumentar muito o tamanho da amostra ($n = 100\\,000$) elimina o viés de seleção. "
            "Famoso exemplo histórico (Literary Digest, 1936): 2,4 milhões de respostas com viés de seleção erraram feio a eleição americana, enquanto uma amostra probabilística de poucas dezenas de milhares acertou."
        ),
        "memoryDiagram": {
            "caption": "AAS com reposição vs. sem reposição e o risco do viés de seleção.",
            "cells": [
                {"idx": 0, "addr": "AASs", "val": "C(N, n) subconjuntos", "tag": "Sem repetição | π_i = n/N"},
                {"idx": 1, "addr": "AASc", "val": "N^n sequências", "tag": "Com repetição | i.i.d. exato"},
                {"idx": 2, "addr": "Viés Seleção", "val": "π_i desigual / oculto", "tag": "n grande NÃO corrige"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-2",
                "tabLabel": "Sorteio AASs",
                "badge": "1D • Amostragem",
                "title": "Execução passo a passo de AAS sem reposição",
                "desc": "Observe como o espaço de candidatos encolhe a cada sorteio sem reposição, mantendo equiprobabilidade.",
                "kind": "1d",
                "codeLines": [
                    "Urna inicial N = 5: [ID1, ID2, ID3, ID4, ID5]",
                    "1º sorteio (prob 1/5) -> seleciona ID3, restam 4",
                    "2º sorteio (prob 1/4) -> seleciona ID1, amostra = {ID3, ID1}"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"N_restante": "5", "amostra": "[]"},
                        "note": "Todos os 5 IDs têm chance inicial 1/5.",
                        "cells": [
                            {"idx": 0, "addr": "Urna", "label": "N", "val": "5", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Amostra", "label": "n", "val": "0", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"sorteado": "ID3", "N_restante": "4", "amostra": "[ID3]"},
                        "note": "ID3 é removido sem reposição; C(5,2)=10 pares continuam equiprováveis.",
                        "cells": [
                            {"idx": 0, "addr": "Urna", "label": "N", "val": "4", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Amostra", "label": "n", "val": "1 (ID3)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"sorteado": "ID1", "prob_inclusao": "2/5 = 0.40", "amostra": "[ID3, ID1]"},
                        "note": "Amostra final de n=2 formada com probabilidade 1/10 para qualquer par.",
                        "cells": [
                            {"idx": 0, "addr": "Urna", "label": "N", "val": "3", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Amostra", "label": "n", "val": "2 ({ID3,ID1})", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-5-3",
        "num": "5.3",
        "title": "Amostragem Sistemática e Estratificada",
        "pdfRef": "BM6 Cap. 10 (10.4–10.5, pp. 267-271; PDF pp. 284-288); Compl.: Fonseca & Martins, Curso de Estatística (Amostragem)",
        "summary": "Compare a amostragem sistemática (passo $k = N/n$) com a amostragem estratificada proporcional e ótima para populações heterogêneas.",
        "conceptHtml": (
            "<p>Quando a população tem estrutura conhecida ou grande extensão física/sequencial, duas técnicas probabilísticas superam ou simplificam a AAS:</p>"
            "<ul>"
            "<li><strong>Amostragem Sistemática:</strong> com os $N$ elementos ordenados numa fila ou tabela, calcula-se o salto $k = \\lfloor N/n \\rfloor$, sorteia-se um ponto de partida aleatório $r \\in \\{1, 2, \\dots, k\\}$ e selecionam-se os índices $r, r+k, r+2k, \\dots$. "
            "É extremamente barata e fácil de auditar (ex.: inspecionar 1 a cada 50 pacotes em uma linha de produção), mas exige que a lista <strong>não possua periodicidade</strong> coincidente com $k$.</li>"
            "<li><strong>Amostragem Estratificada:</strong> divide-se a população em $L$ subgrupos homogêneos internamente e distintos entre si chamados <strong>estratos</strong> (ex.: planos Free, Pro e Enterprise; ou turnos Manhã, Tarde e Noite). "
            "Em seguida, sorteia-se uma AAS <em>dentro de cada estrato</em>. Na <strong>alocação proporcional</strong>, cada estrato $h$ recebe $n_h = n \\cdot \\frac{N_h}{N}$ unidades.</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Para medir a altura média de estudantes de uma escola com turmas do 1º ao 9º ano, a estratificação garante que nenhuma série fique sub-representada; cada série é homogênea por dentro, reduzindo drasticamente a variância da estimativa.</p>"
            "<p><strong>Ponte com ADS:</strong> Para avaliar satisfação de usuários de um SaaS onde 70% estão no plano Free, 25% no Pro e 5% no Enterprise, uma AAS simples poderia sortear poucos clientes Enterprise por acaso. "
            "Estratificando por plano com $n = 200$, garantimos $140$ Free, $50$ Pro e $10$ Enterprise (ou até sobreamostragem com ponderação no Enterprise).</p>"
        ),
        "language": "math",
        "code": """EXEMPLO 1 — Amostragem Sistemática:
  Log ordenado com N = 1.200 requisições; desejamos n = 60.
  Passo k = N / n = 1200 / 60 = 20.
  Sorteio inicial aleatório r ∈ {1, ..., 20}: suponha r = 7.
  Índices selecionados: 7, 27, 47, 67, ..., 1187 (total = 60 itens).

EXEMPLO 2 — Amostragem Estratificada Proporcional:
  Base de N = 4.000 clientes dividida em 3 estratos:
    Estrato A (Free):       N_A = 2.400 (60%)
    Estrato B (Pro):        N_B = 1.200 (30%)
    Estrato C (Enterprise): N_C =   400 (10%)
  Queremos amostra total n = 200:
    n_A = 200 × 0,60 = 120 clientes (sorteados por AAS em A)
    n_B = 200 × 0,30 =  60 clientes (sorteados por AAS em B)
    n_C = 200 × 0,10 =  20 clientes (sorteados por AAS em C)
    Soma: 120 + 60 + 20 = 200.""",
        "logicSteps": [
            "Na sistemática, sorteia-se apenas o início $r$ entre $1$ e $k = N/n$, somando $k$ sucessivamente; é probabilística porque todo elemento tem chance $1/k$.",
            "Se a lista tiver ciclo periódico múltiplo de $k$ (ex.: logs agrupados a cada 24h e $k=24$), a sistemática captura sempre o mesmo horário e gera viés grave.",
            "Na estratificada, todos os estratos participam da amostra ($n_h > 0$), combinando homogeneidade intra-estrato para reduzir o erro-padrão."
        ],
        "pitfall": (
            "Confundir <strong>amostragem estratificada</strong> com <strong>amostragem por conglomerados</strong>: na estratificada sorteiam-se elementos de <em>todos</em> os estratos (homogêneos por dentro); "
            "nos conglomerados sorteiam-se apenas <em>alguns</em> grupos (heterogêneos por dentro) e examinam-se todos os seus membros."
        ),
        "memoryDiagram": {
            "caption": "Alocação Proporcional em Estratos vs. Salto Sistemático.",
            "cells": [
                {"idx": 0, "addr": "Sistemática", "val": "r, r+k, r+2k...", "tag": "k = N/n | Atenção a ciclos"},
                {"idx": 1, "addr": "Estratificada", "val": "n_h = n · (N_h/N)", "tag": "Amostra TODOS os estratos"},
                {"idx": 2, "addr": "Ganho", "val": "Menor variância", "tag": "Estratos homogêneos"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-3",
                "tabLabel": "Estratos & Passo k",
                "badge": "1D • Planos Amostrais",
                "title": "Alocação proporcional por estrato (N=4000, n=200)",
                "desc": "Acompanhe a partição da amostra proporcionalmente ao tamanho de cada estrato.",
                "kind": "1d",
                "codeLines": [
                    "fração global f = n / N = 200 / 4000 = 0.05",
                    "n_Free = 2400 * 0.05 = 120; n_Pro = 1200 * 0.05 = 60",
                    "n_Ent  = 400  * 0.05 = 20  -> Total = 200"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"N": "4000", "n": "200", "fração f": "0.05 (5%)"},
                        "note": "Calcula a fração amostral global f = 5% a aplicar em cada estrato.",
                        "cells": [
                            {"idx": 0, "addr": "Free", "label": "N_A", "val": "2400", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Pro", "label": "N_B", "val": "1200", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Ent", "label": "N_C", "val": "400", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"n_Free": "120", "n_Pro": "60", "acumulado": "180"},
                        "note": "Multiplica N_A e N_B por 0.05 e executa AAS dentro de cada grupo.",
                        "cells": [
                            {"idx": 0, "addr": "Free", "label": "n_A", "val": "120", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Pro", "label": "n_B", "val": "60", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "Ent", "label": "n_C", "val": "pendente", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"n_Ent": "20", "total": "200"},
                        "note": "Todos os estratos estão exatamente representados segundo seu peso na população.",
                        "cells": [
                            {"idx": 0, "addr": "Free", "label": "n_A", "val": "120", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Pro", "label": "n_B", "val": "60", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Ent", "label": "n_C", "val": "20", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-5-4",
        "num": "5.4",
        "title": "Amostragem por Conglomerados e Métodos Não-Probabilísticos",
        "pdfRef": "BM6 Cap. 10 (10.4, pp. 267-268; PDF pp. 284-285); Compl.: Fonseca & Martins, Curso de Estatística (Amostragem)",
        "summary": "Entenda quando usar conglomerados (clusters) para reduzir custos e reconheça limitações de amostras por conveniência, cotas e bola de neve.",
        "conceptHtml": (
            "<p>Na <strong>Amostragem por Conglomerados (Clusters)</strong>, a população é dividida em grupos naturais (ex.: turmas escolares, bairros, racks de datacenters) onde cada grupo busca ser uma miniatura heterogênea da população. "
            "Em vez de sortear indivíduos espalhados por toda parte, sorteia-se uma AAS de <strong>alguns conglomerados</strong> e entrevistam-se <em>todos</em> os membros dos conglomerados sorteados (conglomerados em 1 estágio) ou uma subamostra deles (multiestágio).</p>"
            "<p>Em contraste, existem os métodos <strong>não-probabilísticos</strong>, nos quais as probabilidades de seleção $\\pi_i$ são desconhecidas e dependem do julgamento ou facilidade do pesquisador:</p>"
            "<ul>"
            "<li><strong>Conveniência:</strong> entrevistar quem está disponível no momento (ex.: colegas da mesma turma).</li>"
            "<li><strong>Cotas:</strong> preencher metas pré-fixadas por perfil (ex.: 50 jovens e 50 adultos), mas escolhendo os indivíduos por conveniência sem sorteio aleatório.</li>"
            "<li><strong>Bola de neve (Snowball):</strong> participantes iniciais indicam novos participantes (útil para populações ocultas ou raras, como especialistas em mainframe legado).</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Na <em>estratificada</em>, você corta uma pizza em fatias (estratos) e prova uma mordida de <em>todas</em> as fatias. Nos <em>conglomerados</em>, você tem 20 caixas de bombons sortidos, sorteia 3 caixas e come todos os bombons dessas 3 caixas.</p>"
            "<p><strong>Ponte com ADS:</strong> Para auditar latência de disco em 500 servidores distribuídos em 50 racks físicos, sortear 5 racks (conglomerados) e testar todos os servidores daqueles 5 racks reduz o deslocamento físico/rede, embora com variância um pouco maior que a AAS.</p>"
        ),
        "language": "math",
        "code": """COMPARAÇÃO ESTRUTURAL DOS PLANOS AMOSTRAIS:

1. ESTRATIFICADA (Probabilística):
   - Grupos: HOMOGÊNEOS internamente, HETEROGÊNEOS entre si.
   - Seleção: sorteia dentro de TODOS os estratos.
   - Efeito no erro-padrão: REDUZ variância frente à AAS.

2. CONGLOMERADOS (Probabilística):
   - Grupos: HETEROGÊNEOS internamente (miniaturas), parecidos entre si.
   - Seleção: sorteia ALGUNS conglomerados e coleta todos (ou subamostra) dentro deles.
   - Efeito prático: REDUZ custo logístico/operacional; variância tende a ser maior que AAS.

3. NÃO-PROBABILÍSTICAS (Conveniência, Cotas, Julgamento, Bola de Neve):
   - Sem sorteio aleatório -> π_i desconhecido.
   - Consequência teórica: NÃO permite calcular margem de erro probabilística nem IC válido.""",
        "logicSteps": [
            "Conglomerados são úteis quando não há lista completa de indivíduos, mas há lista de grupos (ex.: escolas, quarteirões, racks).",
            "Enquanto a estratificação exige variância baixa dentro dos grupos, conglomerados ideais têm alta variância interna (cada cluster reflete a população).",
            "Métodos não-probabilísticos servem para estudos exploratórios e protótipos, mas não permitem inferência probabilística rigorosa (IC ou teste de hipóteses)."
        ],
        "pitfall": (
            "Calcular margem de erro (ex.: $\\pm 3\\%$ com 95% de confiança) sobre uma pesquisa por <strong>cotas</strong> ou <strong>conveniência</strong>. "
            "Fórmulas de Intervalo de Confiança assumem obrigatoriamente amostragem <strong>probabilística</strong>."
        ),
        "memoryDiagram": {
            "caption": "Matriz de decisão: Probabilística (AAS, Estratificada, Conglomerados) vs. Não-Probabilística.",
            "cells": [
                {"idx": 0, "addr": "Conglomerados", "val": "Sorteia grupos", "tag": "Barato | Variância maior"},
                {"idx": 1, "addr": "Conveniência/Cotas", "val": "Sem sorteio", "tag": "Sem margem de erro válida"},
                {"idx": 2, "addr": "Bola de Neve", "val": "Indicação em rede", "tag": "Populações raras/ocultas"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-4",
                "tabLabel": "Clusters vs Cotas",
                "badge": "1D • Classificação",
                "title": "Fluxo de seleção por Conglomerados (1 estágio)",
                "desc": "Veja como 10 turmas são reduzidas a 2 conglomerados sorteados e analisados integralmente.",
                "kind": "1d",
                "codeLines": [
                    "População: 10 turmas (clusters C1..C10) com 30 alunos cada",
                    "Sorteia AAS de 2 clusters -> {C4, C9}",
                    "Coleta 100% dos alunos de C4 e C9 -> n = 60 alunos"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"clusters": "10", "N_total": "300 alunos"},
                        "note": "Cadastro possui apenas os 10 grupos (turmas), cada um heterogêneo.",
                        "cells": [
                            {"idx": 0, "addr": "Clusters", "label": "Total", "val": "10", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Amostra", "label": "n", "val": "0", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"sorteados": "C4, C9", "prob_cluster": "2/10 = 0.20"},
                        "note": "C4 e C9 são sorteados aleatoriamente; C1,C2,C3,C5,C6,C7,C8,C10 ficam fora.",
                        "cells": [
                            {"idx": 0, "addr": "Clusters", "label": "Sorteio", "val": "{C4, C9}", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Amostra", "label": "n", "val": "0", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"coletados": "C4(30) + C9(30)", "n": "60"},
                        "note": "Todos os 60 alunos de C4 e C9 são observados em 1 estágio.",
                        "cells": [
                            {"idx": 0, "addr": "Clusters", "label": "Sorteio", "val": "{C4, C9}", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Amostra", "label": "n", "val": "60 (censo local)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-5-5",
        "num": "5.5",
        "title": "Distribuições Amostrais e Erro-Padrão (σ/√n)",
        "pdfRef": "BM6 Cap. 10 (10.7–10.8, pp. 272-280; PDF pp. 289-297) & Cap. 11 (11.7, p. 316; PDF p. 333)",
        "summary": "Entenda a distribuição de probabilidade de uma estatística ($\\bar{X}$) ao longo de infinitas amostras e a lei da raiz quadrada no erro-padrão $\\sigma/\\sqrt{n}$.",
        "conceptHtml": (
            "<p>Como cada amostra aleatória de tamanho $n$ produz um valor diferente para a média amostral $\\bar{X} = \\frac{1}{n}\\sum_{i=1}^n X_i$, "
            "a própria média $\\bar{X}$ possui uma distribuição de probabilidade chamada <strong>distribuição amostral da média</strong>.</p>"
            "<p>Para qualquer população com média $\\mu$ e variância finita $\\sigma^2$ (sob AAS com reposição ou população infinita):</p>"
            "<p>$$E(\\bar{X}) = \\mu \\qquad \\text{e} \\qquad \\text{Var}(\\bar{X}) = \\frac{\\sigma^2}{n} \\implies \\text{EP}(\\bar{X}) = \\sigma_{\\bar{X}} = \\frac{\\sigma}{\\sqrt{n}}$$</p>"
            "<p>O desvio-padrão da distribuição amostral de um estimador chama-se <strong>erro-padrão (EP)</strong>. Ele mede a dispersão típica das médias amostrais em torno de $\\mu$. "
            "Se a população for Normal $X \\sim N(\\mu, \\sigma^2)$, então $\\bar{X} \\sim N\\left(\\mu, \\frac{\\sigma^2}{n}\\right)$ é <strong>exata</strong> para qualquer $n \\ge 1$.</p>"
            "<p><strong>Analogia:</strong> Medir um pino com uma régua tem erro $\\sigma$. Se você mede $4$ vezes e tira a média, a imprecisão cai pela metade ($\\sqrt{4}=2$); para cortar o erro pela metade outra vez, precisa de $16$ medições ($\\sqrt{16}=4$).</p>"
            "<p><strong>Ponte com ADS:</strong> Em benchmarks de desempenho de algoritmos, rodar apenas 1 execução sofre muito ruído do escalonador do SO ($\\sigma$). "
            "Fazer a média de $n = 25$ execuções independentes reduz o erro-padrão para $\\sigma / 5$, tornando o comparativo entre versões muito mais estável.</p>"
        ),
        "language": "math",
        "code": """DADOS DA POPULAÇÃO (Tempo de resposta de consultas SQL):
  μ = 120 ms,  σ = 24 ms

COMPARAÇÃO DO ERRO-PADRÃO CONFORME n:
  n = 1:   EP(X̄) = 24 / √1   = 24,0 ms
  n = 4:   EP(X̄) = 24 / √4   = 12,0 ms  (4x mais dados -> metade do erro)
  n = 16:  EP(X̄) = 24 / √16  =  6,0 ms  (16x mais dados -> 1/4 do erro)
  n = 64:  EP(X̄) = 24 / √64  =  3,0 ms

COM POPULAÇÃO FINITA (AASs quando f = n/N > 0,05):
  Fator de Correção para População Finita (FCPF):
    EP_finito(X̄) = (σ / √n) · √((N - n) / (N - 1))
  Ex.: se N = 256 e n = 64:
    FCPF = √((256 - 64) / (256 - 1)) = √(192 / 255) ≈ 0,8677
    EP_finito = 3,0 · 0,8677 ≈ 2,60 ms""",
        "logicSteps": [
            "A média esperada da média amostral é igual à média populacional: $E(\\bar{X}) = \\mu$ (para qualquer $n$).",
            "A variância de $\\bar{X}$ cai linearmente com $n$ ($\\sigma^2/n$), logo o erro-padrão $\\sigma/\\sqrt{n}$ cai com a raiz quadrada de $n$.",
            "Para reduzir o erro-padrão à metade, é necessário quadruplicar ($4\\times$) o tamanho da amostra $n$."
        ],
        "pitfall": (
            "Confundir o <strong>desvio-padrão da população</strong> ($\\sigma$, que mede variação entre indivíduos) com o <strong>erro-padrão da média</strong> ($\\sigma/\\sqrt{n}$, que mede variação entre médias de amostras de tamanho $n$). "
            "Quando $n$ cresce, $\\sigma$ não muda; quem encolhe é $\\sigma/\\sqrt{n}$!"
        ),
        "memoryDiagram": {
            "caption": "Diferença entre dispersão individual (σ) e dispersão da média amostral (EP).",
            "cells": [
                {"idx": 0, "addr": "Indivíduo X", "val": "DP = σ", "tag": "Não depende de n"},
                {"idx": 1, "addr": "Média X̄", "val": "EP = σ / √n", "tag": "Cai com √n"},
                {"idx": 2, "addr": "Regra 4x", "val": "n -> 4n ⇒ EP -> EP/2", "tag": "Retorno decrescente"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-5",
                "tabLabel": "Lei de √n",
                "badge": "1D • Erro-Padrão",
                "title": "Queda do Erro-Padrão ao quadruplicar n (σ = 24)",
                "desc": "Acompanhe como EP(X̄) cai exatamente à metade cada vez que n é multiplicado por 4.",
                "kind": "1d",
                "codeLines": [
                    "n = 4  -> EP = 24 / √4  = 12.0 ms",
                    "n = 16 -> EP = 24 / √16 =  6.0 ms",
                    "n = 64 -> EP = 24 / √64 =  3.0 ms"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"σ": "24 ms", "n": "4", "EP": "12.0 ms"},
                        "note": "Com n=4, √n=2 e o erro-padrão vale 12.0 ms.",
                        "cells": [
                            {"idx": 0, "addr": "n", "label": "n", "val": "4", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "EP", "label": "σ/√n", "val": "12.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"σ": "24 ms", "n": "16 (4×4)", "EP": "6.0 ms"},
                        "note": "Quadruplicar n para 16 reduz o erro-padrão pela metade (12.0 -> 6.0).",
                        "cells": [
                            {"idx": 0, "addr": "n", "label": "n", "val": "16", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "EP", "label": "σ/√n", "val": "6.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"σ": "24 ms", "n": "64 (4×16)", "EP": "3.0 ms"},
                        "note": "Novo fator 4× em n reduz novamente EP pela metade (6.0 -> 3.0).",
                        "cells": [
                            {"idx": 0, "addr": "n", "label": "n", "val": "64", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "EP", "label": "σ/√n", "val": "3.0", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-5-6",
        "num": "5.6",
        "title": "Lei dos Grandes Números e Teorema Central do Limite (TCL)",
        "pdfRef": "BM6 Cap. 10 (10.8, pp. 277-281; PDF pp. 294-298)",
        "summary": "Entenda como a LGN garante convergência de $\\bar{X}_n$ para $\\mu$ e como o TCL faz $\\bar{X}_n$ tender à Normal mesmo quando a população não é Normal.",
        "conceptHtml": (
            "<p>Dois teoremas fundamentais sustentam toda a Inferência Estatística clássica:</p>"
            "<ol>"
            "<li><strong>Lei dos Grandes Números (LGN):</strong> para observações <em>i.i.d.</em> com média $\\mu$, à medida que $n \\to \\infty$, a média amostral $\\bar{X}_n$ converge para a média populacional $\\mu$ ($P(|\\bar{X}_n - \\mu| > \\varepsilon) \\to 0$). A LGN diz <em>para onde</em> $\\bar{X}_n$ converge.</li>"
            "<li><strong>Teorema Central do Limite (TCL):</strong> independentemente do formato da distribuição original da população (assimétrica, uniforme, exponencial ou discreta), desde que tenha média $\\mu$ e variância finita $\\sigma^2 > 0$, para $n$ suficientemente grande (regra prática $n \\ge 30$, ou maior se muito assimétrica):</li>"
            "</ol>"
            "<p>$$\\bar{X}_n \\approx N\\left(\\mu,\\ \\frac{\\sigma^2}{n}\\right) \\qquad \\Longleftrightarrow \\qquad Z = \\frac{\\bar{X}_n - \\mu}{\\sigma / \\sqrt{n}} \\xrightarrow{d} N(0, 1)$$</p>"
            "<p><strong>Analogia:</strong> A distribuição de valores de um único dado é totalmente plana (Uniforme em $\\{1..6\\}$). Porém, se você jogar $30$ dados e calcular a média, valores extremos se cancelam e o histograma das médias vira um sino perfeito centrado em $3{,}5$!</p>"
            "<p><strong>Ponte com ADS:</strong> Tempos individuais de resposta de um servidor seguem tipicamente distribuição assimétrica à direita (Exponencial ou Log-Normal). "
            "Mesmo assim, pelo TCL, a <em>média</em> da latência em lotes de $n = 64$ requisições segue distribuição aproximadamente Normal, permitindo usar escores $Z$ para alertas de SLA!</p>"
        ),
        "language": "math",
        "code": """PROBLEMA CLÁSSICO DE TCL:
O tempo de processamento individual X de um job tem distribuição assimétrica (Exponencial) com:
  μ = 50 s,  σ = 12 s
Coleta-se uma amostra aleatória de n = 64 jobs. Qual P(X̄ > 53)?

PASSO 1 — Verificar condições do TCL:
  n = 64 >= 30 e σ² = 144 < ∞  =>  X̄ ~approx N(50, EP²).

PASSO 2 — Calcular o Erro-Padrão:
  EP = σ / √n = 12 / √64 = 12 / 8 = 1,5 s

PASSO 3 — Padronizar para Z:
  Z = (53 - 50) / 1,5 = 3 / 1,5 = +2,00

PASSO 4 — Consultar a Tabela Normal Padrão Φ(z):
  P(X̄ > 53) ≈ P(Z > 2,00) = 1 - Φ(2,00) = 1 - 0,97725 = 0,02275 (≈ 2,28%)""",
        "logicSteps": [
            "A LGN assegura que a média amostral $\\bar{X}_n$ se aproxima de $\\mu$ quando $n$ cresce, mas não diz qual a forma da curva das flutuações.",
            "O TCL completa a história: a soma e a média $\\bar{X}_n$ de variáveis <em>i.i.d.</em> têm distribuição aproximada pela Normal $N(\\mu, \\sigma^2/n)$ para $n$ grande.",
            "Na padronização de $\\bar{X}_n$, o denominador é SEMPRE $\\sigma/\\sqrt{n}$ (erro-padrão), nunca $\\sigma$ sozinho."
        ],
        "pitfall": (
            "Aplicar o TCL para afirmar que os <strong>dados individuais $X_i$</strong> ficam normais quando $n$ é grande! "
            "Se a população é exponencial, uma amostra de $n=1000$ indivíduos continua tendo histograma exponencial; o que fica Normal é a distribuição da <strong>média amostral $\\bar{X}$</strong>."
        ),
        "memoryDiagram": {
            "caption": "LGN (convergência pontual) vs. TCL (forma Normal da média amostral).",
            "cells": [
                {"idx": 0, "addr": "LGN", "val": "X̄_n -> μ", "tag": "Com n -> ∞"},
                {"idx": 1, "addr": "TCL", "val": "X̄_n ~ N(μ, σ²/n)", "tag": "Qualquer pop. c/ σ² < ∞"},
                {"idx": 2, "addr": "Escore Z", "val": "(X̄ - μ) / (σ/√n)", "tag": "Divide por EP, não por σ"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-6",
                "tabLabel": "Cálculo TCL",
                "badge": "1D • TCL",
                "title": "Pipeline do TCL: μ=50, σ=12, n=64 -> P(X̄ > 53)",
                "desc": "Siga as três transformações até obter a probabilidade na cauda da Normal Padrão.",
                "kind": "1d",
                "codeLines": [
                    "EP = σ / √n = 12 / √64 = 1.5",
                    "z = (53 - 50) / 1.5 = 2.00",
                    "P(X̄ > 53) = 1 - Φ(2.00) = 0.0228"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"μ": "50", "σ": "12", "n": "64", "EP": "1.5"},
                        "note": "Como n=64 >= 30, X̄ segue aproximadamente N(50, 1.5²).",
                        "cells": [
                            {"idx": 0, "addr": "Parâm", "label": "μ", "val": "50", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "EP", "label": "σ/√n", "val": "1.5", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"x̄_corte": "53", "z": "+2.00"},
                        "note": "53 está exatamente 2 erros-padrão acima da média μ = 50.",
                        "cells": [
                            {"idx": 0, "addr": "Parâm", "label": "μ", "val": "50", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "EP", "label": "σ/√n", "val": "1.5", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Padron", "label": "Z", "val": "2.00", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Φ(2.00)": "0.9772", "P(Z > 2.00)": "0.0228"},
                        "note": "Área da cauda superior direita vale ≈ 2,28%.",
                        "cells": [
                            {"idx": 0, "addr": "Padron", "label": "Z", "val": "2.00", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Prob", "label": "P(X̄>53)", "val": "0.0228", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-5-7",
        "num": "5.7",
        "title": "Distribuição Amostral da Proporção p̂ e Condições de Validade",
        "pdfRef": "BM6 Cap. 10 (10.9, pp. 281-283; PDF pp. 298-300)",
        "summary": "Modele a proporção amostral $\\hat{p} = X/n$ como caso especial do TCL para variáveis Bernoulli($p$) e verifique a condição $np \\ge 5$ e $n(1-p) \\ge 5$.",
        "conceptHtml": (
            "<p>Quando estudamos uma característica binária (sucesso/falha, bug/sem bug, conversão/abandono), cada indivíduo $i$ segue $X_i \\sim \\text{Bernoulli}(p)$ com $E(X_i) = p$ e $\\text{Var}(X_i) = p(1-p)$. "
            "A <strong>proporção amostral</strong> $\\hat{p} = \\frac{X}{n} = \\frac{1}{n}\\sum_{i=1}^n X_i$ é literalmente a média amostral dessas variáveis 0/1.</p>"
            "<p>Logo, suas propriedades exatas e sua aproximação Normal pelo TCL são:</p>"
            "<p>$$E(\\hat{p}) = p, \\qquad \\text{EP}(\\hat{p}) = \\sqrt{\\frac{p(1-p)}{n}}, \\qquad \\hat{p} \\approx N\\left(p,\\ \\frac{p(1-p)}{n}\\right)$$</p>"
            "<p><strong>Condições de validade da aproximação Normal:</strong> os dois extremos não podem ficar comprimidos junto a $0$ ou $1$. Exige-se tipicamente que os números esperados de sucessos e fracassos sejam suficientes: "
            "$n p \\ge 5$ e $n(1-p) \\ge 5$ (alguns autores mais conservadores adotam $\\ge 10$).</p>"
            "<p><strong>Analogia:</strong> Se uma moeda viciada tem apenas $p = 1\\%$ de dar cara e você joga $n = 20$ vezes ($np = 0{,}2 < 5$), quase todas as amostras dão $0$ ou $1$ cara — uma curva fortemente assimétrica que não parece sino. Com $n = 1\\,000$ ($np = 10$), o sino emerge claramente.</p>"
            "<p><strong>Ponte com ADS:</strong> Em um funil de e-commerce cuja taxa real de conversão é $p = 0{,}20$, monitorar lotes de $n = 100$ sessões dá $np = 20 \\ge 5$ e $n(1-p) = 80 \\ge 5$, legitimando o uso da Normal para detectar quedas anômalas de conversão.</p>"
        ),
        "language": "math",
        "code": """CENÁRIO:
Taxa real de cliques (CTR) de um anúncio é p = 0,20.
Amostramos n = 100 impressões independentes. Qual P(p̂ > 0,26)?

PASSO 1 — Checar condições da aproximação Normal:
  n · p     = 100 · 0,20 = 20 >= 5  (OK)
  n · (1-p) = 100 · 0,80 = 80 >= 5  (OK)

PASSO 2 — Calcular média e erro-padrão de p̂:
  E(p̂)  = p = 0,20
  EP(p̂) = √(p(1-p)/n) = √(0,20 · 0,80 / 100) = √(0,16 / 100) = √0,0016 = 0,04

PASSO 3 — Padronizar e consultar Tabela Normal:
  Z = (0,26 - 0,20) / 0,04 = 0,06 / 0,04 = +1,50
  P(p̂ > 0,26) ≈ P(Z > 1,50) = 1 - Φ(1,50) = 1 - 0,93319 = 0,0668 (≈ 6,68%)""",
        "logicSteps": [
            "Como $X \\sim \\text{Binomial}(n,p)$ e $\\hat{p} = X/n$, a esperança é $p$ e a variância divide $np(1-p)$ por $n^2$, resultando em $p(1-p)/n$.",
            "Verifique sempre se $np \\ge 5$ e $n(1-p) \\ge 5$ (ou $\\ge 10$) antes de aproximar $\\hat{p}$ pela Normal.",
            "Para probabilidades em problemas de teste/distribuição amostral onde $p$ é hipotético/conhecido, usa-se $p$ no erro-padrão $\\sqrt{p(1-p)/n}$, e não $\\hat{p}$."
        ],
        "pitfall": (
            "Esquecer a raiz quadrada ou dividir $p(1-p)$ por $n^2$ dentro da raiz! "
            "Lembre: a <strong>variância</strong> de $\\hat{p}$ é $\\frac{p(1-p)}{n}$, então o <strong>erro-padrão</strong> é $\\sqrt{\\frac{p(1-p)}{n}} = \\frac{\\sqrt{p(1-p)}}{\\sqrt{n}}$."
        ),
        "memoryDiagram": {
            "caption": "Distribuição amostral da proporção p̂ = X/n.",
            "cells": [
                {"idx": 0, "addr": "Centro", "val": "E(p̂) = p", "tag": "Não-viesado"},
                {"idx": 1, "addr": "Erro-Padrão", "val": "√[p(1-p)/n]", "tag": "Máximo em p = 0,5"},
                {"idx": 2, "addr": "Validade", "val": "np ≥ 5 e n(1-p) ≥ 5", "tag": "Garante forma Normal"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-7",
                "tabLabel": "Amostral de p̂",
                "badge": "1D • Proporção",
                "title": "Distribuição de p̂ para p=0.20, n=100",
                "desc": "Acompanhe validação, erro-padrão e escore Z para P(p̂ > 0.26).",
                "kind": "1d",
                "codeLines": [
                    "np = 20 >= 5 e n(1-p) = 80 >= 5 -> TCL válido",
                    "EP(p̂) = √(0.20 * 0.80 / 100) = 0.04",
                    "Z = (0.26 - 0.20)/0.04 = 1.50 -> P = 0.0668"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"np": "20", "n(1-p)": "80", "status": "Aprovado"},
                        "note": "Ambas as contagens esperadas superam 5 (e 10), validando a Normal.",
                        "cells": [
                            {"idx": 0, "addr": "Check", "label": "np", "val": "20 ≥ 5", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Check", "label": "n(1-p)", "val": "80 ≥ 5", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p(1-p)": "0.16", "EP(p̂)": "0.04"},
                        "note": "Calcula √(0.16 / 100) = 0.04 (4 pontos percentuais).",
                        "cells": [
                            {"idx": 0, "addr": "Centro", "label": "p", "val": "0.20", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "EP", "label": "EP(p̂)", "val": "0.04", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Z": "+1.50", "Φ(1.50)": "0.9332", "P(p̂>0.26)": "0.0668"},
                        "note": "Desvio de +0.06 equivale a +1.50 desvios-padrão amostrais (6,68%).",
                        "cells": [
                            {"idx": 0, "addr": "Padron", "label": "Z", "val": "1.50", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Cauda", "label": "P(Z>1.5)", "val": "0.0668", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-5-8",
        "num": "5.8",
        "title": "Estimadores Pontuais: Não-Viesamento, Eficiência e Consistência",
        "pdfRef": "BM6 Cap. 11 (11.1–11.2, pp. 296-304; PDF pp. 313-321)",
        "summary": "Avalie a qualidade de estimadores pontuais $\\hat{\\theta}$ por três propriedades centrais: viés (não-tendenciosidade), eficiência (menor variância/EQM) e consistência quando $n \\to \\infty$.",
        "conceptHtml": (
            "<p>Para estimar um parâmetro desconhecido $\\theta$ (como $\\mu, \\sigma^2$ ou $p$), podem existir vários estimadores candidatos $\\hat{\\theta}_1, \\hat{\\theta}_2$. "
            "Como escolher o melhor? A teoria da estimação pontual compara três propriedades:</p>"
            "<ul>"
            "<li><strong>Não-viesamento (não-tendenciosidade):</strong> $E(\\hat{\\theta}) = \\theta$. O viés é $B(\\hat{\\theta}) = E(\\hat{\\theta}) - \\theta$. Exemplo clássico: $S^2 = \\frac{\\sum (X_i - \\bar{X})^2}{n-1}$ é não-viesado para $\\sigma^2$, ao passo que dividir por $n$ ($\\hat{\\sigma}^2_{\\text{MV}}$) subestima $\\sigma^2$ em média ($E = \\frac{n-1}{n}\\sigma^2$).</li>"
            "<li><strong>Eficiência relativa:</strong> entre dois estimadores não-viesados, o mais eficiente é o que tem <strong>menor variância</strong>. Por exemplo, numa distribuição Normal, tanto a média $\\bar{X}$ quanto a mediana amostral $\\text{Md}$ são não-viesadas para $\\mu$, mas $\\text{Var}(\\bar{X}) = \\sigma^2/n < \\text{Var}(\\text{Md}) \\approx 1{,}57\\,\\sigma^2/n$.</li>"
            "<li><strong>Consistência:</strong> quando $n \\to \\infty$, o erro quadrático médio $\\text{EQM}(\\hat{\\theta}) = \\text{Var}(\\hat{\\theta}) + [B(\\hat{\\theta})]^2 \\to 0$ (tanto o viés quanto a variância desaparecem).</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Atirar num alvo: um estimador <em>não-viesado</em> tem os tiros centrados no miolo do alvo; um estimador <em>eficiente</em> tem os tiros bem agrupados (baixa dispersão). Um atirador consistente vai fechando o raio em torno do centro quanto mais treina ($n$ cresce).</p>"
            "<p><strong>Ponte com ADS:</strong> Em modelos de Machine Learning e estimação de parâmetros de tráfego, o <strong>Trade-off Viés-Variância</strong> é medido exatamente pelo Erro Quadrático Médio: $\\text{EQM} = \\text{Variância} + \\text{Viés}^2$.</p>"
        ),
        "language": "math",
        "code": """COMPARANDO DOIS ESTIMADORES PARA μ DE UMA NORMAL N(μ, σ²):
  Candidato 1: Média amostral X̄ = (X₁ + ... + Xₙ)/n
    - Viés: E(X̄) = μ  => Viés = 0 (não-viesado)
    - Variância: Var(X̄) = σ² / n
    - Consistência: quando n -> ∞, Var(X̄) -> 0 (consistente!)

  Candidato 2: Apenas a primeira observação T = X₁
    - Viés: E(X₁) = μ => Viés = 0 (também é não-viesado!)
    - Variância: Var(X₁) = σ² (não diminui com n!)
    - Consistência: NÃO é consistente (para n=1000 continua com variância σ²).
    - Eficiência relativa: Var(X̄) / Var(X₁) = (σ²/n) / σ² = 1/n -> X̄ é n vezes mais eficiente!

  Candidato 3: Variância com divisor n vs. (n - 1):
    - σ̂² = Σ(Xᵢ - X̄)² / n     => E(σ̂²) = ((n-1)/n)σ² (viesado, porém assintoticamente não-viesado/consistente)
    - S²  = Σ(Xᵢ - X̄)² / (n-1) => E(S²)  = σ² (exatamente não-viesado)""",
        "logicSteps": [
            "Não-viesamento ($E(\\hat{\\theta})=\\theta$) exige acerto na média das amostras, mas não garante precisão (como $T = X_1$, que desperdiça $n-1$ dados).",
            "Eficiência compara variâncias (ou EQM) para um $n$ fixo: menor variância significa estimativas mais concentradas perto de $\\theta$.",
            "Consistência é uma propriedade assintótica ($n \\to \\infty$): exige que variância e viés tendam ambos a zero."
        ],
        "pitfall": (
            "Achar que todo estimador não-viesado é automaticamente consistente! "
            "O estimador $T = X_1$ (pegar só o 1º dado da amostra) é perfeitamente <strong>não-viesado</strong> ($E(X_1) = \\mu$), mas <strong>não é consistente</strong> porque sua variância $\\sigma^2$ nunca vai a zero quando $n \\to \\infty$."
        ),
        "memoryDiagram": {
            "caption": "Três pilares dos estimadores pontuais + fórmula do EQM (BM6 Cap. 11.2).",
            "cells": [
                {"idx": 0, "addr": "Viés", "val": "B = E(θ̂) - θ = 0", "tag": "Centrado no alvo"},
                {"idx": 1, "addr": "Eficiência", "val": "Menor Var(θ̂)", "tag": "Tiros bem agrupados"},
                {"idx": 2, "addr": "EQM", "val": "Var(θ̂) + Viés²", "tag": "Consistência: EQM -> 0"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-8",
                "tabLabel": "X̄ vs X₁ vs Md",
                "badge": "1D • Estimadores",
                "title": "Comparação de Viés, Variância e Consistência (n=100, σ²=100)",
                "desc": "Veja por que X̄ domina tanto X₁ quanto a mediana amostral na Normal.",
                "kind": "1d",
                "codeLines": [
                    "T1 = X₁  -> E=μ, Var=100.0 (não consistente)",
                    "T2 = Md  -> E=μ, Var≈1.57 (consistente, menos eficiente)",
                    "T3 = X̄   -> E=μ, Var=1.00 (não-viesado, eficiente, consistente)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"Estimador": "T1 = X₁", "Viés": "0", "Var": "100.0"},
                        "note": "Ignora 99 observações: não-viesado, porém inconsistente.",
                        "cells": [
                            {"idx": 0, "addr": "T1=X₁", "label": "Var", "val": "100.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "T2=Md", "label": "Var", "val": "—", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "T3=X̄", "label": "Var", "val": "—", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"Estimador": "T2 = Mediana", "Viés": "0", "Var": "1.57"},
                        "note": "Usa toda a amostra e é consistente, mas tem 57% mais variância que X̄ na Normal.",
                        "cells": [
                            {"idx": 0, "addr": "T1=X₁", "label": "Var", "val": "100.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "T2=Md", "label": "Var", "val": "1.57", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "T3=X̄", "label": "Var", "val": "—", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Estimador": "T3 = X̄", "Viés": "0", "Var": "1.00"},
                        "note": "X̄ atinge a menor variância possível (BLUE/MVUE na Normal) e EQM = 1.00 -> 0.",
                        "cells": [
                            {"idx": 0, "addr": "T1=X₁", "label": "Var", "val": "100.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "T2=Md", "label": "Var", "val": "1.57", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "T3=X̄", "label": "Var", "val": "1.00 (ótimo)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-5-9",
        "num": "5.9",
        "title": "Conceito e Interpretação Frequentista de Intervalo de Confiança",
        "pdfRef": "BM6 Cap. 11 (11.6, pp. 310-313; PDF pp. 327-330)",
        "summary": "Compreenda a lógica frequentista correta de um IC de $(1-\\alpha)$: o intervalo é a variável aleatória que varia entre amostras, enquanto o parâmetro $\\mu$ é fixo.",
        "conceptHtml": (
            "<p>Uma estimativa pontual como $\\bar{x} = 42{,}0$ quase nunca acerta exatamente $\\mu$, pois é um único ponto na reta real (probabilidade $0$ em distribuições contínuas). "
            "Um <strong>Intervalo de Confiança (IC)</strong> de nível $1 - \\alpha$ (ex.: $95\\%$) constrói uma faixa $[L, U]$ ao redor da estimativa pontual incorporando a incerteza amostral:</p>"
            "<p>$$\\text{IC}_{1-\\alpha}(\\theta) = \\text{Estimativa Pontual} \\pm \\text{Margem de Erro} = [L(X_1,\\dots,X_n),\\ U(X_1,\\dots,X_n)]$$</p>"
            "<p><strong>Interpretação frequentista rigorosa:</strong></p>"
            "<ul>"
            "<li>Antes de coletar a amostra, os limites $L$ e $U$ são <em>aleatórios</em> e satisfazem $P(L \\le \\mu \\le U) = 1 - \\alpha = 0{,}95$.</li>"
            "<li>Depois que a amostra foi coletada e calculamos um intervalo numérico específico como $[40{,}4;\\ 43{,}6]$, não existe mais aleatoriedade ali: o parâmetro fixo $\\mu$ ou está dentro dele, ou está fora (probabilidade $0$ ou $1$, só não sabemos qual!).</li>"
            "<li>Portanto, \"95% de confiança\" significa que, se repetíssemos o procedimento de amostragem e construção do IC infinitas vezes, <strong>cerca de 95% dos intervalos gerados conteriam o verdadeiro parâmetro fixo $\\mu$</strong>.</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Jogar uma argola ($[L, U]$) em direção a um pino fixo no chão ($\\mu$). O pino nunca se mexe; quem muda de lugar a cada jogada é a argola! Dizer que o método tem 95% de confiança significa que 95% das argolas lançadas cercam o pino.</p>"
            "<p><strong>Ponte com ADS:</strong> Um dashboard exibe <em>\"Latência média estimada: 42,0 ms (IC 95%: [40,4; 43,6])\"</em>. A afirmação correta para o relatório de SLA é que o método gera faixas que capturam $\\mu$ em 95% das repetições — jamais dizer que 95% das requisições individuais caem entre 40,4 e 43,6 ms!</p>"
        ),
        "language": "math",
        "code": """EXEMPLO DE INTERPRETAÇÃO — MÚLTIPLAS AMOSTRAS PARA O MESMO μ = 50 (FIXO):
  Amostra 1 -> x̄₁ = 49,2 -> IC₁ = [47,2 ; 51,2]  => CONTÉM μ = 50 (Acerto)
  Amostra 2 -> x̄₂ = 51,5 -> IC₂ = [49,5 ; 53,5]  => CONTÉM μ = 50 (Acerto)
  Amostra 3 -> x̄₃ = 52,4 -> IC₃ = [50,4 ; 54,4]  => NÃO CONTÉM μ = 50 (Erro de 5%)
  ...
  Em 100 amostras independentes: ~95 intervalos capturam 50; ~5 falham.

TRADUÇÃO CORRETA vs. INCORRETA PARA UM IC OBSERVADO [40,4 ; 43,6]:
  [ERRADO]  "Há 95% de probabilidade de μ variar entre 40,4 e 43,6." (μ é fixo!)
  [ERRADO]  "95% dos usuários da população têm latência entre 40,4 e 43,6." (isso seria quantil/tolerância, não IC de μ!)
  [CORRETO] "Temos 95% de confiança de que o método produziu um intervalo que contém a verdadeira média populacional μ." """,
        "logicSteps": [
            "Na estatística clássica (frequentista), $\\mu$ é constante e determinístico; a aleatoriedade está nas bordas $[L, U]$ calculadas da amostra.",
            "Após calcular os números concretos $[l, u]$, não se deve escrever $P(40{,}4 \\le \\mu \\le 43{,}6) = 0{,}95$, pois $\\mu$ não é variável aleatória.",
            "O nível $95\\%$ refere-se à taxa de sucesso de longo prazo do <em>procedimento</em> de construção de intervalos."
        ],
        "pitfall": (
            "Afirmar que \"95% dos dados individuais da amostra/população estão dentro do IC de 95%\". "
            "O IC estima a localização do <strong>parâmetro $\\mu$</strong> (cujo erro cai com $\\sqrt{n}$), e não a dispersão dos dados individuais."
        ),
        "memoryDiagram": {
            "caption": "Quem é fixo e quem é aleatório na interpretação frequentista do IC.",
            "cells": [
                {"idx": 0, "addr": "Parâmetro μ", "val": "Fixo (constante)", "tag": "Não tem distribuição"},
                {"idx": 1, "addr": "Intervalo [L, U]", "val": "Aleatório (por amostra)", "tag": "95% cobrem μ"},
                {"idx": 2, "addr": "Erro comum", "val": "\"95% dos dados no IC\"", "tag": "FALSO — refere-se a μ"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-9",
                "tabLabel": "Cobertura Frequentista",
                "badge": "1D • Conceito IC",
                "title": "Simulação de 3 amostras contra parâmetro fixo μ = 50",
                "desc": "Veja as argolas [L, U] se deslocando enquanto μ = 50 permanece parado.",
                "kind": "1d",
                "codeLines": [
                    "Amostra 1: x̄=49.2 -> IC=[47.2, 51.2] (50 ∈ IC)",
                    "Amostra 2: x̄=51.5 -> IC=[49.5, 53.5] (50 ∈ IC)",
                    "Amostra 3: x̄=52.4 -> IC=[50.4, 54.4] (50 ∉ IC)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"μ": "50 (fixo)", "IC_1": "[47.2, 51.2]", "cobre_μ": "Sim"},
                        "note": "Amostra 1 gera intervalo centrado em 49.2 que captura μ = 50.",
                        "cells": [
                            {"idx": 0, "addr": "Pop", "label": "μ", "val": "50.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "IC_1", "label": "[L,U]", "val": "[47.2, 51.2]", "active": True, "ptrs": ["μ"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"μ": "50 (fixo)", "IC_2": "[49.5, 53.5]", "cobre_μ": "Sim"},
                        "note": "Amostra 2 deslocou o intervalo para a direita, mas 50 ainda está dentro.",
                        "cells": [
                            {"idx": 0, "addr": "Pop", "label": "μ", "val": "50.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "IC_2", "label": "[L,U]", "val": "[49.5, 53.5]", "active": True, "ptrs": ["μ"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"μ": "50 (fixo)", "IC_3": "[50.4, 54.4]", "cobre_μ": "Não (cauda α=5%)"},
                        "note": "Em ~5% das amostras (com confiança 95%), o intervalo sorteado não captura μ.",
                        "cells": [
                            {"idx": 0, "addr": "Pop", "label": "μ", "val": "50.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "IC_3", "label": "[L,U]", "val": "[50.4, 54.4]", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-5-10",
        "num": "5.10",
        "title": "IC para a Média μ com Variância σ² Conhecida (Normal Z)",
        "pdfRef": "BM6 Cap. 11 (11.6, pp. 310-314; PDF pp. 327-331)",
        "summary": "Construa e aplique o Intervalo de Confiança bilateral para $\\mu$ quando $\\sigma$ é conhecido usando os quantis críticos $z_{\\alpha/2}$ da Normal Padrão.",
        "conceptHtml": (
            "<p>Quando a população tem distribuição Normal (ou $n \\ge 30$ pelo TCL) e o desvio-padrão populacional $\\sigma$ é <strong>conhecido</strong>, "
            "a quantidade pivotal $Z = \\frac{\\bar{X} - \\mu}{\\sigma/\\sqrt{n}} \\sim N(0, 1)$ não depende de parâmetros desconhecidos. "
            "Partindo de $P(-z_{\\alpha/2} \\le Z \\le z_{\\alpha/2}) = 1 - \\alpha$ e isolando $\\mu$, obtemos:</p>"
            "<p>$$\\text{IC}_{1-\\alpha}(\\mu) = \\bar{x} \\pm z_{\\alpha/2} \\cdot \\frac{\\sigma}{\\sqrt{n}}$$</p>"
            "<p><strong>Valores críticos $z_{\\alpha/2}$ mais cobrados em provas:</strong></p>"
            "<ul>"
            "<li><strong>90% de confiança</strong> ($\\alpha = 0{,}10,\\ \\alpha/2 = 0{,}05$): $z_{0{,}05} = 1{,}645$</li>"
            "<li><strong>95% de confiança</strong> ($\\alpha = 0{,}05,\\ \\alpha/2 = 0{,}025$): $z_{0{,}025} = 1{,}96$</li>"
            "<li><strong>99% de confiança</strong> ($\\alpha = 0{,}01,\\ \\alpha/2 = 0{,}005$): $z_{0{,}005} = 2{,}576$</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Você já conhece por histórico de fábrica a oscilação padrão $\\sigma$ de uma balança industrial. Ao pesar $n$ pacotes na hora, o centro vem da média atual $\\bar{x}$ e a folga é ditada por $z_{\\alpha/2}\\cdot\\sigma/\\sqrt{n}$.</p>"
            "<p><strong>Ponte com ADS:</strong> Um sensor IoT tem ruído de calibração conhecido $\\sigma = 15\\text{ ms}$ pelo fabricante. Ao coletar $n = 36$ leituras com $\\bar{x} = 120\\text{ ms}$, o IC de 95% estima a latência real da rede sem precisar estimar o ruído do hardware.</p>"
        ),
        "language": "math",
        "code": """EXEMPLO NUMÉRICO COMPLETO (IC-Z):
Dados:
  Média amostral: x̄ = 120,0 ms
  Desvio-padrão populacional CONHECIDO: σ = 15,0 ms
  Tamanho da amostra: n = 36
  Nível de confiança: 1 - α = 95%  => α = 0,05  => α/2 = 0,025

PASSO 1 — Quantil crítico bilateral na Normal Padrão:
  z_{0,025} = 1,96  (pois Φ(1,96) = 0,975 = 1 - 0,025)

PASSO 2 — Calcular o Erro-Padrão (EP):
  EP = σ / √n = 15,0 / √36 = 15,0 / 6 = 2,5 ms

PASSO 3 — Calcular a Margem de Erro (E):
  E = z_{0,025} · EP = 1,96 · 2,5 = 4,9 ms

PASSO 4 — Montar o Intervalo de Confiança 95%:
  Limite Inferior (L) = 120,0 - 4,9 = 115,1 ms
  Limite Superior (U) = 120,0 + 4,9 = 124,9 ms
  IC_95%(μ) = [115,1 ; 124,9] ms""",
        "logicSteps": [
            "Como o intervalo é bilateral, dividimos $\\alpha$ em duas caudas iguais de $\\alpha/2$ e buscamos $z_{\\alpha/2}$ tal que $\\Phi(z_{\\alpha/2}) = 1 - \\alpha/2$.",
            "Calculamos primeiro o erro-padrão $\\text{EP} = \\sigma/\\sqrt{n}$, depois a margem de erro $E = z_{\\alpha/2}\\cdot \\text{EP}$.",
            "Por fim, somamos e subtraímos $E$ ao redor da estimativa pontual $\\bar{x}$."
        ],
        "pitfall": (
            "Usar $z_{\\alpha}$ em vez de $z_{\\alpha/2}$! Por exemplo, para 90% de confiança ($\\alpha = 0{,}10$), o quantil bilateral deixa $5\\%$ em cada cauda ($z_{0{,}05} = 1{,}645$), e não $10\\%$ ($1{,}282$). "
            "Da mesma forma, para 95%, usa-se $1{,}96$ ($\\Phi = 0{,}975$), e não $1{,}645$."
        ),
        "memoryDiagram": {
            "caption": "Quantis críticos z_{α/2} e anatomia do IC-Z.",
            "cells": [
                {"idx": 0, "addr": "90% (α/2=0.05)", "val": "z = 1,645", "tag": "x̄ ± 1,645·σ/√n"},
                {"idx": 1, "addr": "95% (α/2=0.025)", "val": "z = 1,960", "tag": "x̄ ± 1,96·σ/√n"},
                {"idx": 2, "addr": "99% (α/2=0.005)", "val": "z = 2,576", "tag": "x̄ ± 2,576·σ/√n"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-10",
                "tabLabel": "Cálculo IC-Z",
                "badge": "1D • IC Normal Z",
                "title": "Construção de IC 95% (x̄=120, σ=15, n=36)",
                "desc": "Acompanhe cada etapa aritmética do IC-Z até os limites finais.",
                "kind": "1d",
                "codeLines": [
                    "EP = 15.0 / √36 = 2.5",
                    "E  = 1.96 * 2.5 = 4.9",
                    "IC = [120.0 - 4.9, 120.0 + 4.9] = [115.1, 124.9]"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"x̄": "120.0", "σ": "15.0", "n": "36", "EP": "2.5"},
                        "note": "Erro-padrão calculado com σ conhecido dividido por √36 = 6.",
                        "cells": [
                            {"idx": 0, "addr": "Centro", "label": "x̄", "val": "120.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "EP", "label": "σ/√n", "val": "2.5", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"z_{0.025}": "1.96", "E": "4.9"},
                        "note": "Multiplica-se o erro-padrão pelo quantil de 95% (1.96) obtendo E = 4.9.",
                        "cells": [
                            {"idx": 0, "addr": "EP", "label": "σ/√n", "val": "2.5", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Margem", "label": "E", "val": "4.9", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"L": "115.1", "U": "124.9", "amplitude": "9.8"},
                        "note": "IC de 95% fechado em [115.1 ; 124.9] ms (amplitude 2E = 9.8 ms).",
                        "cells": [
                            {"idx": 0, "addr": "L", "label": "x̄ - E", "val": "115.1", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "U", "label": "x̄ + E", "val": "124.9", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-5-11",
        "num": "5.11",
        "title": "IC para a Média μ com σ Desconhecido (Student t)",
        "pdfRef": "BM6 Cap. 10 (10.10, pp. 283-286; PDF pp. 300-303) & Cap. 11 (11.6, pp. 314-316; PDF pp. 331-333)",
        "summary": "Substitua $\\sigma$ pelo desvio-padrão amostral $s$ e utilize a distribuição $t$ de Student com $\\nu = n - 1$ graus de liberdade para compensar a incerteza adicional.",
        "conceptHtml": (
            "<p>Na prática real, raramente conhecemos o desvio-padrão populacional $\\sigma$. Quando o substituímos pelo desvio-padrão amostral $S = \\sqrt{\\frac{\\sum (X_i - \\bar{X})^2}{n-1}}$, "
            "introduzimos uma fonte extra de variabilidade (pois $S$ também varia de amostra para amostra). Se a população for aproximadamente Normal, a estatística pivotal segue a distribuição <strong>$t$ de Student</strong> com $\\nu = n - 1$ graus de liberdade:</p>"
            "<p>$$T = \\frac{\\bar{X} - \\mu}{S / \\sqrt{n}} \\sim t_{n-1} \\qquad \\implies \\qquad \\text{IC}_{1-\\alpha}(\\mu) = \\bar{x} \\pm t_{n-1;\\ \\alpha/2} \\cdot \\frac{s}{\\sqrt{n}}$$</p>"
            "<p><strong>Propriedades cruciais da curva $t_{\\nu}$:</strong></p>"
            "<ul>"
            "<li>É simétrica e centrada em $0$, mas possui <strong>caudas mais pesadas</strong> (mais achatada) que a Normal Padrão, resultando em valores críticos maiores ($t_{n-1;\\alpha/2} > z_{\\alpha/2}$) e intervalos mais largos.</li>"
            "<li>Quanto menor $n$, maior a penalidade das caudas pesadas; quando $\\nu = n-1$ cresce ($n \\to \\infty$), $t_{\\nu}$ converge para $N(0, 1)$.</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Estudar o tempo de compilação sem conhecer $\\sigma$ é como medir uma mesa com uma régua elástica estimada na hora: como a própria régua oscila, você precisa de uma folga maior ($t > z$) para manter os mesmos 95% de garantia.</p>"
            "<p><strong>Ponte com ADS:</strong> Em um benchmark com apenas $n = 16$ execuções de uma nova query SQL (cenário típico de testes de integração caros), usar $Z = 1{,}96$ subestimaria a margem de erro; o correto é $t_{15;\\ 0{,}025} = 2{,}131$.</p>"
        ),
        "language": "math",
        "code": """EXEMPLO NUMÉRICO COMPLETO (IC-t):
Um benchmark de n = 16 execuções de um algoritmo (população suposta Normal) gerou:
  x̄ = 48,0 ms,   s = 8,0 ms   (σ DESCONHECIDO!)
Objetivo: IC de 95% para a média verdadeira μ.

PASSO 1 — Graus de liberdade (gl = ν):
  ν = n - 1 = 16 - 1 = 15

PASSO 2 — Valor crítico na Tabela t de Student (95% bilateral -> α/2 = 0,025):
  t_{15; 0,025} = 2,131   (note que 2,131 > 1,960 da Normal!)

PASSO 3 — Erro-Padrão Estimado (EP):
  EP = s / √n = 8,0 / √16 = 8,0 / 4 = 2,0 ms

PASSO 4 — Margem de Erro e Intervalo:
  E = t_{15; 0,025} · EP = 2,131 · 2,0 = 4,262 ms
  IC_95%(μ) = [48,0 - 4,262 ; 48,0 + 4,262] = [43,738 ; 52,262] ms""",
        "logicSteps": [
            "Sempre verifique se o desvio-padrão dado no enunciado é populacional ($\\sigma$ conhecido $\\to Z$) ou amostral ($s$ calculado da amostra com $\\sigma$ desconhecido $\\to t_{n-1}$).",
            "Calcule os graus de liberdade $\\nu = n - 1$ (e não $n$) para consultar a linha correta da tabela $t$.",
            "Como $t_{n-1;\\alpha/2} > z_{\\alpha/2}$, o IC com $t$ de Student é sempre mais largo que o IC com $Z$ para o mesmo valor numérico de desvio."
        ],
        "pitfall": (
            "Usar $n$ em vez de $n-1$ nos graus de liberdade da tabela $t$, ou usar automaticamente $z = 1{,}96$ em amostras pequenas ($n = 10, 16, 20$) quando apenas $s$ foi informado. "
            "Com $n = 10$ e 95%, $t_{9;0{,}025} = 2{,}262$, cerca de $15\\%$ maior que $1{,}96$!"
        ),
        "memoryDiagram": {
            "caption": "Regra de escolha entre Z e Student t para IC da média μ.",
            "cells": [
                {"idx": 0, "addr": "σ conhecido", "val": "Usa Z (Normal)", "tag": "x̄ ± z_{α/2} · σ/√n"},
                {"idx": 1, "addr": "σ desconhecido", "val": "Usa t_{n-1} (Student)", "tag": "x̄ ± t_{n-1;α/2} · s/√n"},
                {"idx": 2, "addr": "Comparação", "val": "t_{n-1} > z", "tag": "Caudas mais pesadas"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-11",
                "tabLabel": "Cálculo IC-t",
                "badge": "1D • Student t",
                "title": "IC 95% com σ desconhecido (n=16, x̄=48, s=8)",
                "desc": "Acompanhe os graus de liberdade ν=15, leitura de t e cálculo do intervalo.",
                "kind": "1d",
                "codeLines": [
                    "ν = n - 1 = 15  ->  t_{15; 0.025} = 2.131",
                    "EP = s / √n = 8.0 / 4 = 2.0",
                    "E = 2.131 * 2.0 = 4.262 -> IC = [43.738, 52.262]"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "16", "ν": "15", "t_crit": "2.131"},
                        "note": "Com σ desconhecido, os graus de liberdade valem n-1 = 15.",
                        "cells": [
                            {"idx": 0, "addr": "gl", "label": "ν", "val": "15", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Tabela t", "label": "t_{15;0.025}", "val": "2.131", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"s": "8.0", "√n": "4", "EP": "2.0"},
                        "note": "Erro-padrão estimado usa s (amostral) dividido por √16 = 4.",
                        "cells": [
                            {"idx": 0, "addr": "Tabela t", "label": "t", "val": "2.131", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "EP", "label": "s/√n", "val": "2.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"E": "4.262", "L": "43.738", "U": "52.262"},
                        "note": "Margem 4.262 somada/subtraída de 48.0 resulta em [43.738, 52.262] ms.",
                        "cells": [
                            {"idx": 0, "addr": "L", "label": "x̄ - E", "val": "43.738", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "U", "label": "x̄ + E", "val": "52.262", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-5-12",
        "num": "5.12",
        "title": "Margem de Erro, Trade-off Confiança × Amplitude e Efeito de n",
        "pdfRef": "BM6 Cap. 11 (11.6, pp. 311-315; PDF pp. 328-332)",
        "summary": "Domine os três fatores que controlam a amplitude $2E$ de um IC: nível de confiança $1-\\alpha$, variabilidade $\\sigma$ e tamanho amostral $n$.",
        "conceptHtml": (
            "<p>A <strong>amplitude total</strong> de um intervalo de confiança bilateral é $A = U - L = 2E$, em que $E = z_{\\alpha/2} \\cdot \\frac{\\sigma}{\\sqrt{n}}$ é a <strong>margem de erro</strong> (semi-amplitude). "
            "Analisando essa equação, enxergamos imediatamente as alavancas de precisão de qualquer pesquisa ou experimento:</p>"
            "<ul>"
            "<li><strong>Nível de confiança ($1-\\alpha$):</strong> aumentar a confiança (ex.: de $90\\%$ para $99\\%$) exige um quantil $z_{\\alpha/2}$ maior ($1{,}645 \\to 2{,}576$), o que <strong>aumenta</strong> a amplitude (intervalo menos preciso/informativo).</li>"
            "<li><strong>Tamanho da amostra ($n$):</strong> aumentar $n$ <strong>reduz</strong> a amplitude na razão $1/\\sqrt{n}$ (mantendo a mesma confiança).</li>"
            "<li><strong>Dispersão ($\\sigma$):</strong> populações mais heterogêneas produzem intervalos inevitavelmente mais largos.</li>"
            "</ul>"
            "<p><strong>Trade-off Confiança × Precisão:</strong> com $n$ fixo, há um dilema inevitável: você quer ter muita confiança (certeza) ou quer um intervalo estreito (precisão)? "
            "No limite absurdo, um intervalo $[-\\infty, +\\infty]$ tem $100\\%$ de confiança, mas precisão nula! A única forma de aumentar a confiança <em>e</em> encolher a amplitude simultaneamente é <strong>aumentar $n$</strong>.</p>"
            "<p><strong>Analogia:</strong> Pescar com uma rede: para garantir $99\\%$ de chance de pegar o peixe ($\\mu$) com o mesmo número de tentativas ($n$), você precisa abrir uma rede bem larga (baixa precisão). Para usar uma rede estreita e ainda manter $99\\%$ de acerto, precisa de mais dados ($n$ maior).</p>"
            "<p><strong>Ponte com ADS:</strong> Em um teste A/B com $n$ fixo, se o PM pedir para subir a confiança de 95% para 99% sem esperar mais tráfego, o IC ficará $\\frac{2{,}576}{1{,}96} \\approx 31{,}4\\%$ mais largo, podendo passar a incluir zero.</p>"
        ),
        "language": "math",
        "code": """ANÁLISE DE SENSIBILIDADE DA AMPLITUDE (A = 2E = 2 · z · σ / √n):
Base: x̄ = 100, σ = 20, n = 100 => EP = 20 / 10 = 2,0

1) Efeito da Confiança (n = 100 fixo):
   - 90% (z = 1,645): E = 3,29  => IC = [96,71 ; 103,29]  (Amplitude =  6,58)
   - 95% (z = 1,960): E = 3,92  => IC = [96,08 ; 103,92]  (Amplitude =  7,84)
   - 99% (z = 2,576): E = 5,15  => IC = [94,85 ; 105,15]  (Amplitude = 10,30)
   => Maior confiança = MAIOR amplitude (menor precisão!).

2) Efeito de n (95% fixo, z = 1,96):
   - n = 100: E = 3,92  (Amplitude = 7,84)
   - n = 400: E = 1,96  (Amplitude = 3,92 -> caiu pela METADE!)
   - n = 900: E = 1,31  (Amplitude = 2,61 -> caiu para 1/3!)""",
        "logicSteps": [
            "A amplitude do IC é $2E = 2\\cdot z_{\\alpha/2}\\cdot \\sigma/\\sqrt{n}$: diretamente proporcional a $z_{\\alpha/2}$ e $\\sigma$, inversamente proporcional a $\\sqrt{n}$.",
            "Aumentar o nível de confiança com $n$ constante torna o intervalo mais largo (menos preciso), jamais mais estreito.",
            "Para reduzir a margem de erro por um fator $k$ (ex.: $k=2$, metade do erro), é preciso multiplicar $n$ por $k^2$ ($4\\times$)."
        ],
        "pitfall": (
            "Confundir \"maior confiança\" com \"maior precisão\"! Na linguagem cotidiana parecem sinônimos, mas em Estatística com $n$ fixo eles são opostos: "
            "<strong>maior confiança = intervalo mais largo = menor precisão</strong> (maior margem de erro $E$)."
        ),
        "memoryDiagram": {
            "caption": "Alavancas que controlam a Margem de Erro E = z_{α/2} · σ / √n.",
            "cells": [
                {"idx": 0, "addr": "↑ Confiança", "val": "↑ z ⇒ ↑ Amplitude", "tag": "Trade-off de precisão"},
                {"idx": 1, "addr": "↑ n (4x)", "val": "↓ E (metade)", "tag": "Melhora precisão sem perder confiança"},
                {"idx": 2, "addr": "↑ σ", "val": "↑ E linearmente", "tag": "Variabilidade natural da pop."}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-12",
                "tabLabel": "Trade-off & n",
                "badge": "1D • Sensibilidade",
                "title": "Comparando E ao mudar Confiança (95%->99%) e n (100->400)",
                "desc": "Observe a dinâmica oposta entre aumentar confiança e aumentar n.",
                "kind": "1d",
                "codeLines": [
                    "Base (95%, n=100): E = 1.960 * (20/√100) = 3.92",
                    "Sobe Confiança (99%, n=100): E = 2.576 * 2.0 = 5.15 (+31%)",
                    "Sobe n (99%, n=400): E = 2.576 * (20/√400) = 2.58 (cai pela metade)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"confiança": "95%", "n": "100", "E": "3.92"},
                        "note": "Ponto de partida: margem de erro E = 3.92 e amplitude 7.84.",
                        "cells": [
                            {"idx": 0, "addr": "Parâm", "label": "Conf/n", "val": "95% / 100", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "E", "label": "Margem", "val": "3.92", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"confiança": "99%", "n": "100", "E": "5.15"},
                        "note": "Subir só a confiança alarga o intervalo de 7.84 para 10.30.",
                        "cells": [
                            {"idx": 0, "addr": "Parâm", "label": "Conf/n", "val": "99% / 100", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "E", "label": "Margem", "val": "5.15 (↑)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"confiança": "99%", "n": "400", "E": "2.58"},
                        "note": "Quadruplicando n, conseguimos simultaneously 99% de confiança E margem menor (2.58 < 3.92)!",
                        "cells": [
                            {"idx": 0, "addr": "Parâm", "label": "Conf/n", "val": "99% / 400", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "E", "label": "Margem", "val": "2.58 (↓)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-5-13",
        "num": "5.13",
        "title": "Intervalo de Confiança para a Proporção Populacional p",
        "pdfRef": "BM6 Cap. 10 (10.9, pp. 281-283; PDF pp. 298-300) & Cap. 11 (11.6, pp. 315-316; PDF pp. 332-333)",
        "summary": "Construa o IC de Wald para uma proporção $p$ substituindo $p$ por $\\hat{p}$ no erro-padrão e conheça o limite conservador em $\\hat{p} = 0{,}5$.",
        "conceptHtml": (
            "<p>Para estimar uma proporção populacional desconhecida $p$ (como taxa de aprovação, defeito ou conversão) a partir de $x$ sucessos em $n$ ensaios independentes ($\\hat{p} = x/n$), "
            "não conhecemos $p$ para colocar dentro do erro-padrão $\\sqrt{p(1-p)/n}$. Na construção assintótica padrão (<strong>método de Wald</strong>), substituímos $p$ por $\\hat{p}$:</p>"
            "<p>$$\\text{IC}_{1-\\alpha}(p) = \\hat{p} \\pm z_{\\alpha/2} \\sqrt{\\frac{\\hat{p}(1 - \\hat{p})}{n}}$$</p>"
            "<p><strong>Condições de validade e limite conservador:</strong></p>"
            "<ul>"
            "<li>Verifique se $n\\hat{p} \\ge 5$ e $n(1-\\hat{p}) \\ge 5$ (ou $\\ge 10$) para que a aproximação Normal seja confiável.</li>"
            "<li>Alternativamente, o <strong>IC conservador</strong> usa o pior caso de variância $p(1-p) \\le 0{,}25$ (atingido em $p = 0{,}5$), obtendo $\\hat{p} \\pm z_{\\alpha/2}\\frac{0{,}5}{\\sqrt{n}}$.</li>"
            "<li>Nota de engenharia: quando $\\hat{p}$ é muito próximo de $0$ ou $1$ (ex.: taxa de erro 0,1%), o IC de Wald pode gerar limite negativo ou perder cobertura — nesses casos usa-se o <strong>intervalo de Wilson</strong>.</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Em uma pesquisa eleitoral com $n = 1\\,000$ eleitores, $\\hat{p} = 0{,}48$ tem erro-padrão $\\sqrt{0{,}48\\cdot 0{,}52 / 1000} \\approx 0{,}0158$ e margem de 95% igual a $\\pm 3{,}1$ pontos percentuais.</p>"
            "<p><strong>Ponte com ADS:</strong> Um pipeline de CI/CD executou $n = 400$ builds de teste e obteve $x = 300$ sucessos ($\\hat{p} = 0{,}75$). O IC de 95% fornece a faixa plausível da confiabilidade real da suíte antes do deploy.</p>"
        ),
        "language": "math",
        "code": """EXEMPLO COMPLETO (IC PARA PROPORÇÃO — WALD):
Em n = 400 sessões de checkout monitoradas, x = 300 foram concluídas com sucesso.
Objetivo: construir o IC de 95% para a verdadeira taxa de conclusão p.

PASSO 1 — Proporção amostral:
  p̂ = x / n = 300 / 400 = 0,75  (75%)

PASSO 2 — Checar condições (n·p̂ >= 5 e n·(1-p̂) >= 5):
  n·p̂ = 300 >= 5  e  n·(1-p̂) = 100 >= 5  (OK, aproximação Normal válida)

PASSO 3 — Erro-Padrão Estimado e Margem de Erro (95% -> z = 1,96):
  EP(p̂) = √(0,75 · 0,25 / 400) = √(0,1875 / 400) = √0,00046875 ≈ 0,02165
  E     = 1,96 · 0,02165 ≈ 0,04244  (4,24 pontos percentuais)

PASSO 4 — Intervalo de Confiança 95%:
  IC_95%(p) = [0,75 - 0,0424 ; 0,75 + 0,0424] = [0,7076 ; 0,7924]  (70,76% a 79,24%)""",
        "logicSteps": [
            "Calcule $\\hat{p} = x/n$ e valide se há pelo menos $5$ sucessos ($x$) e $5$ fracassos ($n-x$).",
            "Note que para proporção usa-se SEMPRE o quantil $Z$ (não $t$ de Student), pois a variância $p(1-p)$ não é um parâmetro livre independente de $p$.",
            "O produto $\\hat{p}(1-\\hat{p})$ atinge seu valor máximo $0{,}25$ em $\\hat{p} = 0{,}5$, funcionando como limitante superior conservador."
        ],
        "pitfall": (
            "Usar $t_{n-1}$ no lugar de $z_{\\alpha/2}$ para Intervalo de Confiança de proporção, ou esquecer que $p(1-p)$ tem máximo igual a $0{,}25$ (e não $0{,}5$!). "
            "Lembre: $0{,}5 \\times 0{,}5 = 0{,}25$, cuja raiz quadrada é $0{,}5$."
        ),
        "memoryDiagram": {
            "caption": "Fórmula de Wald e caso conservador para o IC da proporção p.",
            "cells": [
                {"idx": 0, "addr": "Wald", "val": "p̂ ± z · √[p̂(1-p̂)/n]", "tag": "Usa Normal Z (não t)"},
                {"idx": 1, "addr": "Validade", "val": "x ≥ 5 e (n-x) ≥ 5", "tag": "Cuidado perto de 0 ou 1"},
                {"idx": 2, "addr": "Conservador", "val": "p̂(1-p̂) ≤ 0,25", "tag": "Máximo em p̂ = 0,5"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-13",
                "tabLabel": "IC Proporção",
                "badge": "1D • IC Wald",
                "title": "Construção de IC 95% para p (x=300, n=400)",
                "desc": "Acompanhe cálculo de p̂, erro-padrão e intervalo em pontos percentuais.",
                "kind": "1d",
                "codeLines": [
                    "p̂ = 300 / 400 = 0.75 (300 ≥ 5 e 100 ≥ 5)",
                    "EP = √(0.75 * 0.25 / 400) = 0.02165",
                    "E = 1.96 * 0.02165 = 0.0424 -> IC = [0.7076, 0.7924]"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"x": "300", "n": "400", "p̂": "0.75"},
                        "note": "Proporção pontual p̂ = 0.75 com 300 sucessos e 100 falhas (>= 5).",
                        "cells": [
                            {"idx": 0, "addr": "Centro", "label": "p̂", "val": "0.75", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Check", "label": "np̂ / nq̂", "val": "300 / 100", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p̂(1-p̂)": "0.1875", "EP": "0.02165"},
                        "note": "Divide 0.1875 por 400 e extrai a raiz quadrada.",
                        "cells": [
                            {"idx": 0, "addr": "Centro", "label": "p̂", "val": "0.75", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "EP", "label": "EP(p̂)", "val": "0.02165", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"E": "0.0424", "L": "0.7076", "U": "0.7924"},
                        "note": "Intervalo de 95%: [70,76% ; 79,24%].",
                        "cells": [
                            {"idx": 0, "addr": "L", "label": "p̂ - E", "val": "0.7076", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "U", "label": "p̂ + E", "val": "0.7924", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-5-14",
        "num": "5.14",
        "title": "Dimensionamento do Tamanho de Amostra n (Média e Proporção)",
        "pdfRef": "BM6 Cap. 10 (10.11, pp. 287-289; PDF pp. 304-306)",
        "summary": "Calcule o tamanho mínimo de amostra $n$ necessário para atingir uma margem de erro máxima $E$ e confiança $1-\\alpha$, sempre arredondando para cima ($\\lceil n_0 \\rceil$).",
        "conceptHtml": (
            "<p>Antes de iniciar uma coleta ou experimento, o pesquisador define duas metas: o nível de confiança ($1-\\alpha$, logo $z_{\\alpha/2}$) e a <strong>margem de erro máxima tolerável</strong> $E$. "
            "Isolando $n$ na equação da margem de erro:</p>"
            "<p>$$n_{\\text{média}} = \\left\\lceil \\left(\\frac{z_{\\alpha/2}\\cdot \\sigma}{E}\\right)^2 \\right\\rceil \\qquad \\text{e} \\qquad n_{\\text{proporção}} = \\left\\lceil \\frac{z_{\\alpha/2}^2 \\cdot p(1-p)}{E^2} \\right\\rceil$$</p>"
            "<ul>"
            "<li><strong>Quando não há estudo piloto para $p$:</strong> adota-se o <strong>caso conservador</strong> $p = 0{,}5$, que maximiza $p(1-p) = 0{,}25$, garantindo que a margem de erro seja no máximo $E$ para qualquer $p$ real!</li>"
            "<li><strong>Se houver estimativa prévia $p^*$:</strong> usa-se $p^*(1-p^*)$, gerando um $n$ menor e mais econômico.</li>"
            "<li><strong>População finita ($N$ pequeno):</strong> após achar $n_0$, aplica-se a correção $n = \\left\\lceil \\frac{N \\cdot n_0}{N + n_0 - 1} \\right\\rceil$ (ou $\\frac{n_0}{1 + (n_0-1)/N}$).</li>"
            "</ul>"
            "<p><strong>Regra de Ouro do Arredondamento:</strong> o valor calculado $n_0$ quase sempre é fracionário (ex.: $96{,}04$ ou $600{,}25$). Deve-se arredondar <strong>sempre para o próximo inteiro acima</strong> ($\\lceil n_0 \\rceil$, ou seja, $97$ e $601$), pois um inteiro menor violaria o limite máximo $E$!</p>"
            "<p><strong>Ponte com ADS:</strong> Para calibrar a taxa de detecção de falsos positivos de um modelo antifraude com erro máximo de $\\pm 3\\%$ ($E = 0{,}03$) e 95% de confiança sem piloto prévio, o sistema precisa rotular exatamente $n = 1\\,068$ transações.</p>"
        ),
        "language": "math",
        "code": """CASO 1 — DIMENSIONAMENTO PARA A MÉDIA μ:
  Meta: confiança 95% (z = 1,96), erro máximo E = 2,0 ms, piloto σ = 10,0 ms.
  n₀ = (1,96 · 10,0 / 2,0)² = (9,8)² = 96,04
  Arredondamento para cima (teto): n = ⌈96,04⌉ = 97 amostras!
  (Com n=96 o erro seria 1,96·10/√96 = 2,0004 > 2,0!)

CASO 2 — DIMENSIONAMENTO PARA PROPORÇÃO p (SEM PILOTO = CONSERVADOR):
  Meta: confiança 95% (z = 1,96), erro máximo E = 0,03 (3 p.p.), p = 0,5.
  n₀ = (1,96² · 0,25) / (0,03)² = (3,8416 · 0,25) / 0,0009 = 0,9604 / 0,0009 = 1067,11
  Arredondamento para cima: n = ⌈1067,11⌉ = 1.068 indivíduos!

CASO 3 — CORREÇÃO PARA POPULAÇÃO FINITA (ex.: N = 2.000 clientes, n₀ = 1.068):
  n = (N · n₀) / (N + n₀ - 1) = (2000 · 1068) / (2000 + 1068 - 1) ≈ 696,4 -> 697 clientes.""",
        "logicSteps": [
            "Identifique se o alvo é média (usa $\\sigma$ e $E$ na mesma unidade da variável) ou proporção (usa $p(1-p)$ e $E$ em forma decimal, ex.: $4\\% \\to 0{,}04$).",
            "Se nenhum estudo prévio ou faixa para $p$ for fornecido, substitua $p(1-p)$ pelo máximo conservador $0{,}25$ ($p = 0{,}5$).",
            "Arredonde $n_0$ SEMPRE para cima ($\\lceil n_0 \\rceil$), mesmo que a parte decimal seja $0{,}04$ ou $0{,}11$."
        ],
        "pitfall": (
            "Colocar a margem de erro em porcentagem inteira ($E = 3$ em vez de $E = 0{,}03$), ou arredondar $96{,}04$ para $96$ pela regra escolar comum. "
            "No dimensionamento de amostra, $96{,}04$ vira obrigatoriamente $97$!"
        ),
        "memoryDiagram": {
            "caption": "Fórmulas de dimensionamento e regra do teto ⌈n₀⌉.",
            "cells": [
                {"idx": 0, "addr": "Média μ", "val": "⌈(z·σ / E)²⌉", "tag": "E na unidade de X"},
                {"idx": 1, "addr": "Proporção p", "val": "⌈z²·0,25 / E²⌉", "tag": "Conservador (p=0,5) | E decimal"},
                {"idx": 2, "addr": "Arredondamento", "val": "SEMPRE para cima", "tag": "96,04 -> 97 | 600,25 -> 601"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-14",
                "tabLabel": "Cálculo de n",
                "badge": "1D • Dimensionamento",
                "title": "Dimensionamento conservador para p (95%, E=0.04)",
                "desc": "Veja como 600.25 obriga o arredondamento teto para 601.",
                "kind": "1d",
                "codeLines": [
                    "z² * 0.25 = 1.96² * 0.25 = 3.8416 * 0.25 = 0.9604",
                    "n₀ = 0.9604 / 0.04² = 0.9604 / 0.0016 = 600.25",
                    "n = ceil(600.25) = 601"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"z": "1.96", "p(1-p)": "0.25", "numerador": "0.9604"},
                        "note": "Sem piloto prévio, usa-se p = 0.5 -> p(1-p) = 0.25.",
                        "cells": [
                            {"idx": 0, "addr": "Num", "label": "z²·0.25", "val": "0.9604", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Den", "label": "E²", "val": "0.0016", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"E": "0.04", "E²": "0.0016", "n₀": "600.25"},
                        "note": "Divisão exata resulta em 600.25.",
                        "cells": [
                            {"idx": 0, "addr": "Num", "label": "z²·0.25", "val": "0.9604", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Bruto", "label": "n₀", "val": "600.25", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"n": "601", "erro_com_600": "0.040008 > 0.04"},
                        "note": "Com 600 o erro passaria de 0.04; logo n mínimo é 601.",
                        "cells": [
                            {"idx": 0, "addr": "Bruto", "label": "n₀", "val": "600.25", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Final", "label": "⌈n₀⌉", "val": "601", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-5-15",
        "num": "5.15",
        "title": "Simulação Monte Carlo e Bootstrap Computacional em ADS",
        "pdfRef": "BM6 Cap. 9 (9.1–9.3, pp. 235-246; PDF pp. 252-263) & Cap. 11 (11.9, pp. 320-324; PDF pp. 337-341)",
        "summary": "Entenda como o Método de Monte Carlo gera amostras artificiais a partir de modelos probabilísticos e como o Bootstrap não-paramétrico constrói ICs por reamostragem com reposição.",
        "conceptHtml": (
            "<p>Quando não há fórmula fechada analítica (ex.: IC para a <strong>mediana</strong>, para o percentil P99 ou para uma métrica de sistema altamente assimétrica com $n$ pequeno), "
            "a Computação substitui fórmulas assintóticas por <strong>simulação computacional</strong>:</p>"
            "<ul>"
            "<li><strong>Método de Monte Carlo (BM6 Cap. 9):</strong> parte de um modelo probabilístico conhecido $F(x)$. Gera números pseudoaleatórios $U \\sim U(0,1)$ e aplica o <strong>método da transformação inversa</strong> $X = F^{-1}(U)$ (ex.: $X = -\\frac{1}{\\lambda}\\ln(1-U)$ para Exponencial) repetidas vezes ($B = 10\\,000$ réplicas) para estimar probabilidades, médias ou distribuições complexas.</li>"
            "<li><strong>Bootstrap (Reamostragem):</strong> parte exclusivamente de uma única amostra observada $\\{x_1, \\dots, x_n\\}$ sem assumir Normalidade! "
            "Reamostra $B$ vezes (ex.: $B = 2\\,000$) um conjunto de tamanho $n$ <strong>com reposição</strong> da própria amostra original, calcula a estatística $\\hat{\\theta}^*_b$ (média, mediana, P95) em cada réplica, e toma os quantis $2{,}5\\%$ e $97{,}5\\%$ das $B$ réplicas como <strong>IC Bootstrap Percentil de 95%</strong>.</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> No <em>Monte Carlo</em>, você conhece as regras exatas do cassino e simula 10.000 noites no computador. No <em>Bootstrap</em>, você não sabe as regras, então trata sua amostra de 50 jogadas como uma mini-população e sorteia dela com reposição milhares de vezes.</p>"
            "<p><strong>Ponte com ADS:</strong> Para calcular o IC de 95% da latência <strong>P99</strong> de um endpoint (onde não existe fórmula simples de erro-padrão como na média), engenheiros de SRE rodam Bootstrap com $B = 5\\,000$ reamostragens sobre o trace coletado.</p>"
        ),
        "language": "math",
        "code": """ALGORITMO 1 — MONTE CARLO (Transformação Inversa para Exponencial λ = 0,5):
  1. Gerar U ~ Uniforme(0, 1). Ex.: u = 0,6321
  2. Inverter F(x) = 1 - e^(-λx) = u  =>  x = -(1/λ) · ln(1 - u)
     x = -(1 / 0,5) · ln(1 - 0,6321) = -2 · ln(0,3679) ≈ -2 · (-1,0) = 2,00
  3. Repetir B = 10.000 vezes para simular fila/latência de rede.

ALGORITMO 2 — IC BOOTSTRAP PERCENTIL 95% PARA MEDIANA (n = 5):
  Amostra original: x = [12, 15, 18, 22, 95]  (Mediana observada = 18)
  Para b = 1 .. B (ex.: B = 1.000):
    1. Sortear n = 5 valores COM REPOSIÇÃO de x:
       Ex. b=1: [15, 15, 22, 95, 95] -> Md*_1 = 22
       Ex. b=2: [12, 12, 15, 18, 22] -> Md*_2 = 15
    2. Guardar Md*_b no vetor boot_stats.
  Ordenar boot_stats[0..999]:
    Limite Inferior = percentil 2,5%  (índice 25)
    Limite Superior = percentil 97,5% (índice 975)""",
        "logicSteps": [
            "Monte Carlo gera dados a partir de uma <em>distribuição teórica suposta</em> ($U(0,1) \\to F^{-1}(U)$); sua precisão cresce com $1/\\sqrt{B}$ réplicas.",
            "Bootstrap reamostra da <em>amostra real observada</em> sempre com tamanho igual a $n$ e obrigatoriamente <strong>com reposição</strong>.",
            "Se o Bootstrap sorteasse sem reposição com tamanho $n$, todas as $B$ réplicas seriam permutações idênticas da mesma amostra e a variância estimada seria zero!"
        ],
        "pitfall": (
            "Executar Bootstrap <strong>sem reposição</strong> ou com tamanho de réplica menor que $n$, ou achar que o Bootstrap cria informação nova que corrige uma amostra original enviesada ou minúscula ($n = 3$). "
            "O Bootstrap reproduz os defeitos e o viés da amostra original."
        ),
        "memoryDiagram": {
            "caption": "Monte Carlo (modelo conhecido) vs. Bootstrap (reamostragem empírica).",
            "cells": [
                {"idx": 0, "addr": "Monte Carlo", "val": "U(0,1) -> F⁻¹(U)", "tag": "Simula modelo teórico | B réplicas"},
                {"idx": 1, "addr": "Bootstrap", "val": "Reamostra n COM reposição", "tag": "Sem supor Normalidade"},
                {"idx": 2, "addr": "IC Percentil", "val": "[Q_0.025, Q_0.975]", "tag": "Quantis das B estatísticas θ*"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-5-15",
                "tabLabel": "Bootstrap 95%",
                "badge": "1D • Reamostragem",
                "title": "Execução de Bootstrap para Mediana com n=5",
                "desc": "Observe por que a reamostragem com reposição gera estimativas variadas θ* para construir o IC.",
                "kind": "1d",
                "codeLines": [
                    "Amostra original x = [12, 15, 18, 22, 95] -> Md = 18",
                    "Réplica b=1 (com reposição): [15,15,22,95,95] -> Md*_1 = 22",
                    "Ordena B=1000 réplicas -> IC 95% = [Q_2.5%, Q_97.5%]"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "5", "Md_orig": "18", "B": "1000"},
                        "note": "Amostra assimétrica com outlier 95: fórmula Normal seria inadequada.",
                        "cells": [
                            {"idx": 0, "addr": "Orig", "label": "x", "val": "[12,15,18,22,95]", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Md", "label": "Md", "val": "18", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"réplica_1": "[15,15,22,95,95]", "Md*_1": "22"},
                        "note": "Sorteio com reposição de n=5 itens permite repetições e simula variabilidade amostral.",
                        "cells": [
                            {"idx": 0, "addr": "Boot 1", "label": "x*_1", "val": "[15,15,22,95,95]", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Stat", "label": "Md*_1", "val": "22", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"quantis": "2.5% e 97.5%", "saída": "IC Bootstrap 95%"},
                        "note": "Após B=1000 réplicas ordenadas, os percentis extremos formam o IC não-paramétrico.",
                        "cells": [
                            {"idx": 0, "addr": "P2.5", "label": "L", "val": "Q_0.025(Md*)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "P97.5", "label": "U", "val": "Q_0.975(Md*)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQS_PE5 = [
    {
        "id": "pe-q5-01",
        "category": "pe-amostragem-ic",
        "subtopic": "5.1 Parâmetros vs. Estatísticas",
        "level": "Básico",
        "title": "Distinção entre parâmetro populacional e estatística amostral",
        "stem": "Em um estudo sobre a latência de uma API em produção (N = 5.000.000 de requisições), um analista sorteia 200 requisições e obtém média 48,3 ms e desvio-padrão 6,1 ms. Qual afirmação está CORRETA?",
        "code": "",
        "options": [
            "48,3 ms é o parâmetro μ da população porque foi calculado com todos os 200 dados sorteados.",
            "6,1 ms é o parâmetro σ e nunca muda caso se colete outra amostra.",
            "μ e σ são estatísticas desconhecidas que variam conforme o sorteio da amostra.",
            "48,3 ms (x̄) e 6,1 ms (s) são estatísticas amostrais (estimativas), enquanto μ e σ são parâmetros populacionais fixos.",
            "A única forma de obter uma estatística sem erro é realizar um censo completo."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: x̄ e s são estatísticas calculadas na amostra; μ e σ são parâmetros fixos da população.",
        "steps": [
            "Parâmetros (μ, σ, p) descrevem toda a população e são constantes desconhecidas.",
            "Estatísticas (x̄, s, p̂) são calculadas na amostra observada e funcionam como estimativas."
        ],
        "optionExplanations": [
            "Incorreta: 200 dados formam uma amostra, logo 48,3 ms é estimativa (x̄), não parâmetro μ.",
            "Incorreta: 6,1 ms é s (desvio-padrão amostral), que varia se outra amostra for sorteada.",
            "Incorreta: μ e σ são parâmetros fixos, não estatísticas.",
            "Correta: separa perfeitamente estatísticas amostrais (x̄, s) de parâmetros populacionais (μ, σ).",
            "Incorreta: um censo mede diretamente os parâmetros populacionais, não estatísticas amostrais."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-02",
        "category": "pe-amostragem-ic",
        "subtopic": "5.1 Parâmetros vs. Estatísticas",
        "level": "Intermediário",
        "title": "Quando a inferência amostral é preferível ao censo",
        "stem": "Em qual situação abaixo o uso de amostragem é tecnicamente INDISPENSÁVEL em vez de um censo?",
        "code": "",
        "options": [
            "Calcular a soma exata das notas de uma turma com 25 alunos em uma planilha local.",
            "Testar o tempo de vida até a queima completa (teste destrutivo) de um lote de 10.000 fontes ATX.",
            "Contar quantas tabelas existem em um banco PostgreSQL com 40 tabelas.",
            "Verificar o saldo total de 12 contas correntes em um arquivo JSON.",
            "Listar os 5 primeiros registros de uma tabela ordenada."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: testes destrutivos destruiriam todo o estoque se feitos por censo, exigindo inferência amostral.",
        "steps": [
            "Censo em teste destrutivo inutilizaria 100% do lote produzido.",
            "Nesses casos, testa-se uma amostra n ≪ N para inferir a confiabilidade do lote."
        ],
        "optionExplanations": [
            "Incorreta: 25 registros podem ser processados integralmente em milissegundos.",
            "Correta: ensaios destrutivos são razão clássica (BM6 Cap. 10) contra o censo.",
            "Incorreta: catálogo do banco já tem a contagem exata.",
            "Incorreta: 12 contas permitem censo imediato sem custo.",
            "Incorreta: operação determinística de consulta."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-03",
        "category": "pe-amostragem-ic",
        "subtopic": "5.2 Amostragem Aleatória Simples (AAS)",
        "level": "Básico",
        "title": "Definição de AAS e efeito de n grande em amostra enviesada",
        "stem": "Uma empresa envia um questionário por e-mail para toda a base de 500.000 usuários e recebe 80.000 respostas voluntárias (16%). Sobre essa coleta, é CORRETO afirmar que:",
        "code": "",
        "options": [
            "Como n = 80.000 é muito grande, o viés de seleção foi automaticamente eliminado.",
            "Trata-se de uma AAS perfeita porque todos receberam o convite.",
            "A amostra sofre de viés de autosseleção; aumentar n mantendo esse mecanismo não elimina o viés.",
            "Amostras voluntárias garantem erro-padrão menor que amostras probabilísticas.",
            "O parâmetro μ passa a ser idêntico à média dos 80.000 respondentes."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: resposta voluntária gera viés de autosseleção; n grande reduz variância, mas não remove viés sistemático.",
        "steps": [
            "AAS exige que o pesquisador sorteie equiprovavelmente quem responde, não que o usuário escolha responder.",
            "Tamanho amostral grande não corrige viés de seleção (caso histórico Literary Digest)."
        ],
        "optionExplanations": [
            "Incorreta: viés sistemático independe de n.",
            "Incorreta: quem responde voluntariamente tende a ser mais engajado ou mais insatisfeito.",
            "Correta: identifica o viés de autosseleção e o limite de aumentar n.",
            "Incorreta: erro-padrão clássico sequer é válido sem probabilidade conhecida de seleção.",
            "Incorreta: μ continua diferente da média do subgrupo enviesado."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-04",
        "category": "pe-amostragem-ic",
        "subtopic": "5.2 Amostragem Aleatória Simples (AAS)",
        "level": "Intermediário",
        "title": "AAS com reposição vs. sem reposição",
        "stem": "De uma população de N = 20 servidores, sorteia-se uma AAS de n = 4 servidores. Qual é a diferença correta entre AAS com reposição (AASc) e sem reposição (AASs)?",
        "code": "",
        "options": [
            "Na AASs, há 20⁴ = 160.000 amostras possíveis e um servidor pode aparecer repetido.",
            "Na AASc, há C(20, 4) = 4.845 amostras possíveis.",
            "Na AASs, a probabilidade de um servidor específico entrar na amostra é zero após o 1º sorteio.",
            "Na AASc, as variáveis X₁..X₄ são independentes (i.i.d.) com 20⁴ sequências; na AASs há C(20,4) = 4.845 subconjuntos equiprováveis sem repetição.",
            "Apenas a AASc permite estimar a média populacional sem viés."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: AASc gera Nⁿ sequências i.i.d.; AASs gera C(N,n) subconjuntos equiprováveis distintos.",
        "steps": [
            "Com reposição: 20 opções em cada uma das 4 extrações -> 20⁴ sequências.",
            "Sem reposição: subconjuntos de tamanho 4 distintos -> C(20,4) = 4.845."
        ],
        "optionExplanations": [
            "Incorreta: na AASs não há repetição e a contagem de conjuntos é C(20,4).",
            "Incorreta: C(20,4) pertence à AASs, não à AASc.",
            "Incorreta: a probabilidade marginal de inclusão na AASs é n/N = 4/20 = 0,20 para todo item.",
            "Correta: descreve exatamente ambas as variantes de AAS.",
            "Incorreta: x̄ é não-viesado para μ tanto na AASc quanto na AASs."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-05",
        "category": "pe-amostragem-ic",
        "subtopic": "5.3 Sistemática & Estratificada",
        "level": "Básico",
        "title": "Execução da amostragem sistemática",
        "stem": "Uma tabela ordenada possui N = 2.400 transações e deseja-se extrair uma amostra sistemática de n = 80 transações. Se o número inicial sorteado entre 1 e k foi r = 12, quais serão os 3 primeiros índices selecionados?",
        "code": "",
        "options": [
            "12, 24, 36",
            "12, 42, 72",
            "30, 60, 90",
            "12, 92, 172",
            "1, 31, 61"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: k = N/n = 2400/80 = 30; partindo de r = 12, os índices são 12, 12+30=42, 42+30=72.",
        "steps": [
            "Passo sistemático: k = 2400 / 80 = 30.",
            "Sequência: r, r+k, r+2k = 12, 42, 72."
        ],
        "optionExplanations": [
            "Incorreta: usou passo 12 em vez de k = 30.",
            "Correta: k = 30 somado a partir de r = 12 dá 12, 42, 72.",
            "Incorreta: ignorou o ponto de partida aleatório r = 12.",
            "Incorreta: usou n = 80 como passo em vez de k = N/n.",
            "Incorreta: partiu de r = 1 em vez de r = 12."
        ],
        "solutionCode": "k = 2400 // 80  # 30 -> [12, 42, 72, ...]"
    },
    {
        "id": "pe-q5-06",
        "category": "pe-amostragem-ic",
        "subtopic": "5.3 Sistemática & Estratificada",
        "level": "Intermediário",
        "title": "Alocação proporcional na amostragem estratificada",
        "stem": "Uma empresa tem 3 filiais com N₁ = 500, N₂ = 300 e N₃ = 200 funcionários (N = 1.000). Para montar uma amostra estratificada proporcional de n = 100 funcionários, quantos devem ser sorteados em cada filial?",
        "code": "",
        "options": [
            "34, 33 e 33",
            "50, 30 e 20",
            "60, 30 e 10",
            "50, 25 e 25",
            "100, 100 e 100"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: a fração amostral é f = 100/1000 = 10%, gerando n₁=50, n₂=30 e n₃=20.",
        "steps": [
            "Fração f = n/N = 100/1000 = 0,10.",
            "n₁ = 500×0,10 = 50; n₂ = 300×0,10 = 30; n₃ = 200×0,10 = 20."
        ],
        "optionExplanations": [
            "Incorreta: alocação uniforme ignoraria os pesos das filiais.",
            "Correta: mantém exatamente as proporções 50%, 30% e 20%.",
            "Incorreta: proporções não correspondem a 500/300/200.",
            "Incorreta: 300×0,10 = 30, não 25.",
            "Incorreta: totalizaria 300, não 100."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-07",
        "category": "pe-amostragem-ic",
        "subtopic": "5.4 Conglomerados & Não-Probabilísticas",
        "level": "Intermediário",
        "title": "Diferença entre estratificada e conglomerados",
        "stem": "Uma secretaria de educação sorteia aleatoriamente 12 escolas dentre 200 escolas municipais e aplica uma prova a TODOS os alunos dessas 12 escolas sorteadas. Esse plano amostral é classificado como:",
        "code": "",
        "options": [
            "Amostragem Aleatória Simples (AAS) de alunos.",
            "Amostragem Estratificada Proporcional.",
            "Amostragem por Conglomerados em 1 estágio.",
            "Amostragem por Cotas.",
            "Amostragem por Bola de Neve."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: sortear alguns grupos (escolas) e censitar todos os membros dentro deles define Conglomerados em 1 estágio.",
        "steps": [
            "As escolas funcionam como conglomerados naturais.",
            "Apenas algumas (12 de 200) são sorteadas e examinadas integralmente."
        ],
        "optionExplanations": [
            "Incorreta: na AAS de alunos, alunos isolados seriam sorteados em quase todas as 200 escolas.",
            "Incorreta: na estratificada, TODAS as 200 escolas teriam alunos sorteados.",
            "Correta: definição exata de amostragem por conglomerados em 1 estágio.",
            "Incorreta: houve sorteio probabilístico das escolas, não escolha por conveniência.",
            "Incorreta: bola de neve usa indicação entre participantes."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-08",
        "category": "pe-amostragem-ic",
        "subtopic": "5.4 Conglomerados & Não-Probabilísticas",
        "level": "Básico",
        "title": "Amostragem não-probabilística e cálculo de margem de erro",
        "stem": "Um influenciador abre uma enquete no Instagram sobre linguagem de programação preferida, obtém 4.500 votos por conveniência e publica: 'Margem de erro de ±1,5% com 95% de confiança'. Essa margem de erro está:",
        "code": "",
        "options": [
            "Correta, pois 4.500 é maior que 30.",
            "Correta, pois z = 1,96 sempre se aplica quando n > 1.000.",
            "Incorreta, pois fórmulas de margem de erro e IC exigem amostragem probabilística com probabilidades conhecidas de seleção.",
            "Incorreta apenas porque faltou usar distribuição t de Student.",
            "Correta caso a enquete fique aberta por mais de 24 horas."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: amostras por conveniência são não-probabilísticas e não legitimam margens de erro probabilísticas.",
        "steps": [
            "Enquete aberta tem π_i desconhecido e forte viés de autosseleção.",
            "Margens de erro baseadas em Z ou t pressupõem seleção aleatória probabilística."
        ],
        "optionExplanations": [
            "Incorreta: n ≥ 30 não cura plano de coleta não-probabilístico.",
            "Incorreta: TCL pressupõe variáveis aleatórias i.i.d. obtidas probabilisticamente.",
            "Correta: sem plano probabilístico não existe inferência de margem de erro válida.",
            "Incorreta: trocar Z por t não resolve ausência de sorteio probabilístico.",
            "Incorreta: tempo de exposição não transforma conveniência em AAS."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-09",
        "category": "pe-amostragem-ic",
        "subtopic": "5.5 Distribuições Amostrais & Erro-Padrão",
        "level": "Básico",
        "title": "Efeito de quadruplicar n sobre o erro-padrão",
        "stem": "Para uma população com desvio-padrão σ = 40, uma amostra de n = 25 gera erro-padrão EP₁ = 8. Se quisermos reduzir o erro-padrão exatamente à metade (EP₂ = 4), o novo tamanho amostral n deve ser:",
        "code": "",
        "options": [
            "50",
            "75",
            "100",
            "200",
            "400"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: como EP = σ/√n, cortar EP pela metade exige multiplicar n por 2² = 4, logo 25 × 4 = 100.",
        "steps": [
            "EP₂ = 40 / √n = 4 => √n = 10 => n = 100.",
            "Regra geral: dividir EP por k requer multiplicar n por k²."
        ],
        "optionExplanations": [
            "Incorreta: dobrar n (para 50) divide EP apenas por √2 ≈ 1,414.",
            "Incorreta: triplicar n divide EP por √3 ≈ 1,732.",
            "Correta: 40 / √100 = 40 / 10 = 4.",
            "Incorreta: n = 200 daria EP = 40 / √200 ≈ 2,83.",
            "Incorreta: n = 400 reduziria EP para 2 (um quarto de 8)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-10",
        "category": "pe-amostragem-ic",
        "subtopic": "5.5 Distribuições Amostrais & Erro-Padrão",
        "level": "Avançado",
        "title": "Diferença entre σ populacional e EP(X̄)",
        "stem": "Considere uma população grande com μ = 70 e σ = 18. À medida que aumentamos o tamanho amostral n de 9 para 81, o que ocorre com σ (desvio-padrão populacional) e com EP(X̄) = σ/√n?",
        "code": "",
        "options": [
            "Ambos caem pela terça parte (de 18 para 6 e de 6 para 2).",
            "σ permanece 18, enquanto EP(X̄) cai de 6 para 2.",
            "σ aumenta com √n e EP(X̄) permanece constante em 6.",
            "σ cai para 2 e EP(X̄) permanece 18.",
            "Ambos permanecem constantes porque dependem apenas da população."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: σ é parâmetro fixo da população (18); EP(X̄) cai de 18/√9 = 6 para 18/√81 = 2.",
        "steps": [
            "σ = 18 é constante populacional e independe de n.",
            "Para n=9: EP = 18/3 = 6; para n=81: EP = 18/9 = 2."
        ],
        "optionExplanations": [
            "Incorreta: σ não depende do tamanho da amostra.",
            "Correta: σ segue fixo em 18 e EP cai de 6 para 2.",
            "Incorreta: valores invertidos e comportamento errado.",
            "Incorreta: confunde σ com EP.",
            "Incorreta: EP depende diretamente de √n no denominador."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-11",
        "category": "pe-amostragem-ic",
        "subtopic": "5.6 LGN & Teorema Central do Limite (TCL)",
        "level": "Intermediário",
        "title": "O que o Teorema Central do Limite afirma",
        "stem": "Um engenheiro observa que o tempo individual X de atendimento em um call center é fortemente assimétrico à direita (distribuição Exponencial com μ = 4 min e σ = 4 min). Ao coletar amostras aleatórias de n = 64 chamadas e calcular a média X̄ de cada amostra, o TCL garante que:",
        "code": "",
        "options": [
            "Os tempos individuais X das 64 chamadas passam a seguir uma distribuição Normal.",
            "A média amostral X̄ segue aproximadamente N(4 ; 4²), com desvio-padrão 4.",
            "A média amostral X̄ segue aproximadamente N(4 ; 0,5²), pois EP = 4/√64 = 0,5.",
            "O TCL não se aplica porque a população original é Exponencial e não Normal.",
            "A mediana amostral será sempre exatamente igual a 4 min."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: pelo TCL (n = 64 ≥ 30), X̄ ≈ N(μ, σ²/n) = N(4, 16/64) = N(4, 0,5²).",
        "steps": [
            "A distribuição original ser assimétrica não impede o TCL, desde que σ² < ∞ e n seja grande (64 ≥ 30).",
            "EP(X̄) = σ/√n = 4 / √64 = 4/8 = 0,5 min."
        ],
        "optionExplanations": [
            "Incorreta: dados individuais mantêm forma Exponencial; quem vira Normal é X̄.",
            "Incorreta: esqueceu de dividir σ² por n = 64.",
            "Correta: média 4 e erro-padrão 4/8 = 0,5.",
            "Incorreta: a força do TCL é justamente funcionar para populações não-Normais!",
            "Incorreta: na Exponencial, a mediana populacional é μ·ln(2) ≈ 2,77, diferente de 4."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-12",
        "category": "pe-amostragem-ic",
        "subtopic": "5.6 LGN & Teorema Central do Limite (TCL)",
        "level": "Intermediário",
        "title": "Probabilidade via TCL para a média amostral",
        "stem": "Uma máquina enche pacotes com média μ = 500 g e desvio-padrão σ = 20 g. Em uma amostra aleatória de n = 100 pacotes, qual é a probabilidade aproximada de a média amostral X̄ ser maior que 504 g? (Dado: Φ(2,00) = 0,9772)",
        "code": "",
        "options": [
            "0,4207",
            "0,0228",
            "0,9772",
            "0,0456",
            "0,5793"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: EP = 20/√100 = 2; Z = (504-500)/2 = 2,00; P(Z > 2,00) = 1 - 0,9772 = 0,0228.",
        "steps": [
            "EP = 20 / 10 = 2 g.",
            "Z = (504 - 500) / 2 = 2,00.",
            "P(X̄ > 504) = 1 - Φ(2,00) = 1 - 0,9772 = 0,0228."
        ],
        "optionExplanations": [
            "Incorreta: 0,4207 viria de Z = (504-500)/20 = 0,20 (esquecendo √100).",
            "Correta: padronização correta pelo erro-padrão EP = 2.",
            "Incorreta: 0,9772 é P(X̄ ≤ 504), não > 504.",
            "Incorreta: 0,0456 é área bilateral, não apenas cauda superior.",
            "Incorreta: 1 - 0,4207 (erro por esquecer √n)."
        ],
        "solutionCode": "ep = 20 / 10; z = (504 - 500) / ep  # 2.0 -> 1 - 0.9772 = 0.0228"
    },
    {
        "id": "pe-q5-13",
        "category": "pe-amostragem-ic",
        "subtopic": "5.7 Distribuição Amostral de p̂",
        "level": "Intermediário",
        "title": "Erro-padrão e escore Z da proporção amostral",
        "stem": "Sabe-se que p = 0,64 dos usuários de um sistema usam autenticação 2FA. Em uma amostra aleatória de n = 64 usuários, qual é o erro-padrão EP(p̂) e a validade da aproximação Normal?",
        "code": "",
        "options": [
            "EP = 0,0036; aproximação inválida porque n < 100.",
            "EP = 0,48; aproximação válida porque p > 0,5.",
            "EP = 0,06; aproximação válida pois np = 40,96 ≥ 5 e n(1-p) = 23,04 ≥ 5.",
            "EP = 0,08; aproximação inválida porque np não é inteiro.",
            "EP = 0,006; aproximação válida pois √64 = 8."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: EP(p̂) = √(0,64×0,36/64) = 0,8×0,6/8 = 0,06, com np = 40,96 ≥ 5 e n(1-p) = 23,04 ≥ 5.",
        "steps": [
            "EP(p̂) = √[0,64 × 0,36 / 64] = (0,8 × 0,6) / 8 = 0,48 / 8 = 0,06.",
            "np = 40,96 ≥ 5 e n(1-p) = 23,04 ≥ 5 validam a Normal."
        ],
        "optionExplanations": [
            "Incorreta: 0,0036 é a variância p(1-p)/n, não o erro-padrão.",
            "Incorreta: 0,48 é √(0,64×0,36) sem dividir por √64.",
            "Correta: cálculo exato do EP e verificação correta de np e n(1-p).",
            "Incorreta: np = 40,96 não precisa ser inteiro.",
            "Incorreta: erro de casa decimal (0,48/8 = 0,06)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-14",
        "category": "pe-amostragem-ic",
        "subtopic": "5.7 Distribuição Amostral de p̂",
        "level": "Avançado",
        "title": "Quando falha a aproximação Normal para p̂",
        "stem": "Um módulo crítico falha em apenas p = 0,005 (0,5%) das requisições. Se coletarmos n = 200 requisições, podemos aproximar a distribuição de p̂ pela Normal?",
        "code": "",
        "options": [
            "Sim, porque n = 200 é muito maior que 30.",
            "Sim, porque n(1-p) = 199 ≥ 5.",
            "Não, porque np = 200 × 0,005 = 1 < 5; a distribuição continua fortemente assimétrica (Poisson/Binomial).",
            "Sim, desde que substituamos p por 0,5 no erro-padrão.",
            "Não, porque a distribuição de Bernoulli nunca converge para a Normal para nenhum n."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: ambas as condições np ≥ 5 e n(1-p) ≥ 5 devem valer; aqui np = 1 < 5, invalidando a Normal.",
        "steps": [
            "Calculamos np = 200 × 0,005 = 1,0.",
            "Como np < 5, eventos raros exigem n ≥ 1.000 (ou uso direto de Binomial/Poisson)."
        ],
        "optionExplanations": [
            "Incorreta: a regra n ≥ 30 não basta quando p está muito perto de 0 ou 1.",
            "Incorreta: exige-se TANTO np ≥ 5 QUANTO n(1-p) ≥ 5.",
            "Correta: np = 1 viola o critério e mantém assimetria acentuada.",
            "Incorreta: trocar p por 0,5 mudaria o parâmetro real e não corrige a assimetria.",
            "Incorreta: para n suficientemente grande (ex.: n=2.000, np=10), o TCL se aplica normalmente."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-15",
        "category": "pe-amostragem-ic",
        "subtopic": "5.8 Estimadores: Viés, Eficiência e Consistência",
        "level": "Intermediário",
        "title": "Estimador não-viesado porém não consistente",
        "stem": "Seja X₁, X₂, ..., Xₙ uma amostra i.i.d. com média μ e variância σ² > 0. Analise o estimador T = (X₁ + X₂) / 2 (média apenas das duas primeiras observações). Ele é:",
        "code": "",
        "options": [
            "Viesado e consistente.",
            "Não-viesado, porém NÃO consistente.",
            "Viesado e NÃO consistente.",
            "Não-viesado, consistente e mais eficiente que X̄.",
            "Apenas assintoticamente não-viesado."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: E(T) = (μ+μ)/2 = μ (não-viesado), mas Var(T) = σ²/2 não tende a 0 quando n → ∞ (não consistente).",
        "steps": [
            "E(T) = (E(X₁) + E(X₂))/2 = μ -> viés zero.",
            "Var(T) = (σ² + σ²)/4 = σ²/2 -> constante para qualquer n ≥ 2, logo não converge a 0."
        ],
        "optionExplanations": [
            "Incorreta: E(T) = μ (não é viesado) e Var(T) não cai com n.",
            "Correta: combina E(T)=μ (não-viesado) com Var(T)=σ²/2 fixa (não consistente).",
            "Incorreta: T não tem viés.",
            "Incorreta: X̄ tem variância σ²/n < σ²/2 para todo n > 2.",
            "Incorreta: é exatamente não-viesado para todo n ≥ 2."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-16",
        "category": "pe-amostragem-ic",
        "subtopic": "5.8 Estimadores: Viés, Eficiência e Consistência",
        "level": "Avançado",
        "title": "Erro Quadrático Médio (EQM) e Trade-off Viés-Variância",
        "stem": "Para estimar θ = 10, o estimador A tem E(A) = 10 e Var(A) = 9, enquanto o estimador B tem E(B) = 11 e Var(B) = 4. Comparando pelo Erro Quadrático Médio (EQM = Var + Viés²), qual tem menor EQM?",
        "code": "",
        "options": [
            "A é melhor porque EQM(A) = 0 e EQM(B) = 4.",
            "B é melhor porque EQM(B) = 5 < EQM(A) = 9.",
            "Empatam porque ambos têm EQM = 9.",
            "A é melhor porque EQM(A) = 9 < EQM(B) = 15.",
            "Não é possível calcular EQM sem saber n."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: EQM(A) = 9 + 0² = 9; EQM(B) = 4 + (11-10)² = 5, logo B tem menor EQM.",
        "steps": [
            "Viés(A) = 10 - 10 = 0 -> EQM(A) = 9 + 0 = 9.",
            "Viés(B) = 11 - 10 = 1 -> EQM(B) = 4 + 1² = 5."
        ],
        "optionExplanations": [
            "Incorreta: EQM(A) inclui a variância (9), não é 0.",
            "Correta: EQM(B) = 4 + 1 = 5 é menor que EQM(A) = 9.",
            "Incorreta: Viés² de B é 1², não 5.",
            "Incorreta: somou |Viés| ou errou quadrado do viés.",
            "Incorreta: a identidade EQM = Var + Viés² já traz os dois termos dados."
        ],
        "solutionCode": "eqm_a = 9 + (10 - 10)**2; eqm_b = 4 + (11 - 10)**2  # 9 vs 5"
    },
    {
        "id": "pe-q5-17",
        "category": "pe-amostragem-ic",
        "subtopic": "5.9 Conceito e Interpretação de IC",
        "level": "Básico",
        "title": "Interpretação frequentista correta de um IC de 95%",
        "stem": "Uma equipe calcula o IC de 95% para a latência média populacional μ e obtém [38,2 ms ; 45,8 ms]. Qual interpretação está CORRETA segundo a Estatística Frequentista?",
        "code": "",
        "options": [
            "95% das requisições do servidor têm latência entre 38,2 ms e 45,8 ms.",
            "A média populacional μ muda aleatoriamente com probabilidade 0,95 dentro desse intervalo.",
            "Se repetirmos o mesmo procedimento de amostragem muitas vezes, cerca de 95% dos intervalos construídos conterão o parâmetro fixo μ.",
            "Há 95% de chance de a próxima amostra ter média exata de 42,0 ms.",
            "Temos certeza absoluta de que μ está entre 38,2 ms e 45,8 ms."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: 95% refere-se à taxa de cobertura do procedimento ao repetir o processo amostral; μ é fixo.",
        "steps": [
            "μ é constante fixa; os limites do IC são aleatórios antes da coleta.",
            "95% dos intervalos gerados pelo mesmo método capturam μ."
        ],
        "optionExplanations": [
            "Incorreta: o IC é para a média μ, não para observações individuais.",
            "Incorreta: μ não varia aleatoriamente.",
            "Correta: definição frequentista exata de nível de confiança.",
            "Incorreta: probabilidade de uma variável contínua atingir um ponto exato é 0.",
            "Incorreta: há 5% de erro amostral possível."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-18",
        "category": "pe-amostragem-ic",
        "subtopic": "5.9 Conceito e Interpretação de IC",
        "level": "Intermediário",
        "title": "Uso de IC para avaliar afirmação sobre μ",
        "stem": "Um fornecedor promete que a latência média de seu serviço é μ = 30 ms. Você coleta uma amostra e obtém um IC de 95% igual a [33,4 ms ; 39,6 ms]. O que esse resultado sugere?",
        "code": "",
        "options": [
            "Como 30 ms está fora do IC 95%, há evidência estatística (ao nível α = 5%) contra a afirmação de que μ = 30 ms.",
            "Prova-se com 100% de certeza que μ = 36,5 ms.",
            "O intervalo é inválido porque não contém o valor prometido pelo fornecedor.",
            "Deve-se ampliar a confiança para 99,99% até que 30 ms caia dentro do intervalo.",
            "Significa que 95% das requisições ficaram acima de 33,4 ms."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: valores fora do IC bilaterais de (1-α) são rejeitados no teste bilateral correspondente ao nível α.",
        "steps": [
            "30 ms não pertence à faixa de valores plausíveis [33,4 ; 39,6].",
            "Existe dualidade direta entre IC de 95% e teste bilateral com α = 5%."
        ],
        "optionExplanations": [
            "Correta: dualidade exata entre IC 95% e rejeição de H₀: μ = 30 ao nível 5%.",
            "Incorreta: inferência não dá 100% de certeza nem fixa μ na estimativa pontual.",
            "Incorreta: justamente por estar fora é que refuta a promessa!",
            "Incorreta: manipular confiança pós-coleta para forçar resultado é p-hacking.",
            "Incorreta: confunde parâmetro μ com observações individuais."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-19",
        "category": "pe-amostragem-ic",
        "subtopic": "5.10 IC para Média (σ conhecido, Z)",
        "level": "Básico",
        "title": "Cálculo direto do IC-Z de 95%",
        "stem": "Uma amostra de n = 49 medições teve média x̄ = 80,0. Sabendo que o desvio-padrão populacional é σ = 14,0 e z_{0,025} = 1,96, qual é o IC de 95% para μ?",
        "code": "",
        "options": [
            "[78,04 ; 81,96]",
            "[76,08 ; 83,92]",
            "[52,56 ; 107,44]",
            "[76,71 ; 83,29]",
            "[74,85 ; 85,15]"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: EP = 14/√49 = 2,0; E = 1,96 × 2,0 = 3,92; IC = 80 ± 3,92 = [76,08 ; 83,92].",
        "steps": [
            "EP = 14,0 / 7 = 2,0.",
            "E = 1,96 × 2,0 = 3,92.",
            "IC = [80 - 3,92 ; 80 + 3,92] = [76,08 ; 83,92]."
        ],
        "optionExplanations": [
            "Incorreta: usou margem 1,96 esquecendo EP = 2,0.",
            "Correta: cálculo exato de EP, E e limites.",
            "Incorreta: multiplicou 1,96 por σ = 14 sem dividir por √49.",
            "Incorreta: usou z = 1,645 (90%) em vez de 1,96 (95%).",
            "Incorreta: usou z = 2,576 (99%)."
        ],
        "solutionCode": "ep = 14 / 7; e = 1.96 * ep; (80 - e, 80 + e)"
    },
    {
        "id": "pe-q5-20",
        "category": "pe-amostragem-ic",
        "subtopic": "5.10 IC para Média (σ conhecido, Z)",
        "level": "Intermediário",
        "title": "Recuperação de x̄ e margem de erro a partir de um IC simétrico",
        "stem": "Um relatório apresentou o seguinte IC de 90% (σ conhecido, z = 1,645) para o consumo médio de RAM (MB): [213,42 ; 226,58]. Se n = 25, quais são x̄ e o desvio-padrão populacional σ?",
        "code": "",
        "options": [
            "x̄ = 220,0 e σ = 20,0",
            "x̄ = 220,0 e σ = 4,0",
            "x̄ = 219,5 e σ = 16,0",
            "x̄ = 220,0 e σ = 10,0",
            "x̄ = 226,58 e σ = 20,0"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: ponto médio x̄ = (213,42+226,58)/2 = 220,0; E = 6,58 = 1,645·(σ/5) => σ/5 = 4 => σ = 20.",
        "steps": [
            "x̄ = (L + U) / 2 = (213,42 + 226,58) / 2 = 220,0.",
            "E = (U - L) / 2 = 13,16 / 2 = 6,58.",
            "6,58 = 1,645 × (σ / √25) => σ / 5 = 4 => σ = 20,0."
        ],
        "optionExplanations": [
            "Correta: reconstrói exatamente x̄ = 220 e σ = 20.",
            "Incorreta: 4,0 é o erro-padrão σ/√25, faltou multiplicar por √25 = 5.",
            "Incorreta: ponto médio errado.",
            "Incorreta: daria E = 1,645 × 2 = 3,29.",
            "Incorreta: usou o limite superior como x̄."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-21",
        "category": "pe-amostragem-ic",
        "subtopic": "5.11 IC para Média (σ desconhecido, Student t)",
        "level": "Básico",
        "title": "Quando usar t de Student em vez de Z",
        "stem": "Em qual das situações abaixo é OBRIGATÓRIO utilizar a distribuição t de Student (e NÃO a Normal Z) na construção exata do IC para a média μ de uma população Normal?",
        "code": "",
        "options": [
            "Quando o desvio-padrão populacional σ é conhecido e n = 12.",
            "Quando estimamos uma proporção populacional p com n = 100.",
            "Quando σ é desconhecido e é substituído pelo desvio-padrão amostral s (com n = 15, gl = 14).",
            "Quando n = 1.000 e σ é conhecido.",
            "Quando a variável é discreta de Bernoulli."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: quando σ é desconhecido e estimado por s em população Normal, a quantidade pivotal segue t_{n-1}.",
        "steps": [
            "σ conhecido + Normal -> distribuição Z exata (mesmo se n = 12).",
            "σ desconhecido + s da amostra -> distribuição t_{n-1}."
        ],
        "optionExplanations": [
            "Incorreta: com σ conhecido na Normal, Z é exato para qualquer n.",
            "Incorreta: IC para proporção usa Z.",
            "Correta: σ desconhecido substituído por s introduz incerteza extra modelada por t_{14}.",
            "Incorreta: usa Z.",
            "Incorreta: proporção de Bernoulli usa Z."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-22",
        "category": "pe-amostragem-ic",
        "subtopic": "5.11 IC para Média (σ desconhecido, Student t)",
        "level": "Intermediário",
        "title": "Cálculo de IC-t com amostra pequena",
        "stem": "Em uma amostra de n = 9 testes de carga (população Normal, σ desconhecido), obtiveram-se x̄ = 60,0 ms e s = 6,0 ms. Sabendo que t_{8; 0,025} = 2,306, qual é o IC de 95% para μ?",
        "code": "",
        "options": [
            "[56,080 ; 63,920]",
            "[55,388 ; 64,612]",
            "[54,672 ; 65,328]",
            "[46,164 ; 73,836]",
            "[57,694 ; 62,306]"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: gl = 8 -> t = 2,306; EP = 6/√9 = 2,0; E = 2,306×2 = 4,612; IC = [55,388 ; 64,612].",
        "steps": [
            "gl = n - 1 = 8 => t_{8;0,025} = 2,306.",
            "EP = s / √n = 6,0 / 3 = 2,0.",
            "E = 2,306 × 2,0 = 4,612 => [60 - 4,612 ; 60 + 4,612] = [55,388 ; 64,612]."
        ],
        "optionExplanations": [
            "Incorreta: usou z = 1,96 em vez de t = 2,306.",
            "Correta: gl=8, EP=2,0 e E=4,612 exatos.",
            "Incorreta: usou gl errado ou valor de t maior (~2,664).",
            "Incorreta: esqueceu de dividir s = 6,0 por √9 = 3.",
            "Incorreta: usou E = 2,306 esquecendo de multiplicar por EP = 2,0."
        ],
        "solutionCode": "ep = 6.0 / 3; e = 2.306 * ep; (60 - e, 60 + e)"
    },
    {
        "id": "pe-q5-23",
        "category": "pe-amostragem-ic",
        "subtopic": "5.12 Margem de Erro e Trade-off",
        "level": "Básico",
        "title": "Trade-off confiança vs. amplitude com n fixo",
        "stem": "Mantendo a mesma amostra (mesmos dados e mesmo n), um analista decide recalcular um Intervalo de Confiança alterando o nível de confiança de 95% para 99%. O que acontecerá com o novo intervalo?",
        "code": "",
        "options": [
            "Ficará mais estreito (menor amplitude) e mais preciso.",
            "Ficará mais largo (maior amplitude), pois exige maior quantil crítico.",
            "Manterá exatamente a mesma amplitude porque os dados não mudaram.",
            "Mudará seu ponto central x̄.",
            "Reduzirá o erro-padrão σ/√n."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: aumentar confiança de 95% para 99% aumenta o valor crítico (1,96 -> 2,576), alargando o intervalo.",
        "steps": [
            "Com n e σ fixos, EP = σ/√n não muda, nem x̄ muda.",
            "O multiplicador crítico sobe (z_{0,005} > z_{0,025}), aumentando E e a amplitude 2E."
        ],
        "optionExplanations": [
            "Incorreta: ocorre o oposto — maior confiança reduz a precisão (alarga o IC).",
            "Correta: explica o trade-off clássico confiança × amplitude.",
            "Incorreta: a amplitude depende diretamente de z_{α/2} (ou t).",
            "Incorreta: o centro x̄ depende apenas dos dados, não da confiança.",
            "Incorreta: EP depende apenas de σ e n."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-24",
        "category": "pe-amostragem-ic",
        "subtopic": "5.12 Margem de Erro e Trade-off",
        "level": "Intermediário",
        "title": "Comparação entre dois ICs de mesma amostra",
        "stem": "Para uma mesma amostra, o Analista A obteve IC₁ = [10,2 ; 15,8] e o Analista B obteve IC₂ = [11,0 ; 15,0]. Sabendo que ambos usaram corretamente o mesmo x̄ e σ, pode-se concluir que:",
        "code": "",
        "options": [
            "IC₁ tem nível de confiança MAIOR que IC₂.",
            "IC₂ tem nível de confiança MAIOR que IC₁.",
            "IC₁ foi calculado com um n maior que IC₂.",
            "Os dois intervalos têm centros diferentes.",
            "IC₂ é inválido porque é muito estreito."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: ambos têm centro 13,0; como IC₁ tem amplitude maior (5,6 vs. 4,0) para a mesma amostra, IC₁ tem maior confiança.",
        "steps": [
            "Centro de IC₁ = (10,2+15,8)/2 = 13,0; E₁ = 2,8.",
            "Centro de IC₂ = (11,0+15,0)/2 = 13,0; E₂ = 2,0.",
            "Mesma amostra => mesmo EP => E₁ > E₂ implica z₁ > z₂ => maior confiança em IC₁."
        ],
        "optionExplanations": [
            "Correta: na mesma amostra, intervalo mais largo corresponde a nível de confiança mais alto.",
            "Incorreta: intervalo mais estreito equivale a menor quantil crítico (menor confiança).",
            "Incorreta: o enunciado diz que ambos usaram a mesma amostra.",
            "Incorreta: ambos estão centrados em 13,0.",
            "Incorreta: intervalos mais estreitos são válidos com confiança menor (ex.: 90% vs 99%)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-25",
        "category": "pe-amostragem-ic",
        "subtopic": "5.13 IC para Proporção p",
        "level": "Intermediário",
        "title": "IC de Wald para taxa de erro em produção",
        "stem": "Em uma auditoria de n = 100 requisições de um gateway, 19 retornaram erro (p̂ = 0,19). Usando z_{0,025} = 1,96, qual é o IC de 95% aproximado para a proporção real p de erros? (Dica: √(0,19×0,81/100) ≈ 0,03923)",
        "code": "",
        "options": [
            "[0,1508 ; 0,2292]",
            "[0,1131 ; 0,2669]",
            "[0,0920 ; 0,2880]",
            "[0,1400 ; 0,2400]",
            "[0,1746 ; 0,2054]"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: E = 1,96 × 0,03923 ≈ 0,0769; IC = 0,19 ± 0,0769 = [0,1131 ; 0,2669].",
        "steps": [
            "EP = √(0,19 × 0,81 / 100) = √0,001539 ≈ 0,03923.",
            "E = 1,96 × 0,03923 ≈ 0,0769.",
            "IC = [0,19 - 0,0769 ; 0,19 + 0,0769] = [0,1131 ; 0,2669]."
        ],
        "optionExplanations": [
            "Incorreta: esqueceu de multiplicar o EP = 0,03923 por z = 1,96.",
            "Correta: margem de erro 0,0769 em torno de 0,19.",
            "Incorreta: usou caso conservador p = 0,5 (EP = 0,05 -> E = 0,098) em vez de p̂ = 0,19.",
            "Incorreta: aproximação arbitrária sem usar 1,96.",
            "Incorreta: dividiu por √100 mais uma vez."
        ],
        "solutionCode": "ep = (0.19 * 0.81 / 100) ** 0.5; e = 1.96 * ep; (0.19 - e, 0.19 + e)"
    },
    {
        "id": "pe-q5-26",
        "category": "pe-amostragem-ic",
        "subtopic": "5.13 IC para Proporção p",
        "level": "Básico",
        "title": "Limitante máximo do produto p(1-p)",
        "stem": "Na fórmula do erro-padrão da proporção √[p(1-p)/n], qual valor de p maximiza a variância p(1-p) e qual é esse valor máximo?",
        "code": "",
        "options": [
            "p = 1,0 e máximo = 1,0",
            "p = 0,5 e máximo = 0,50",
            "p = 0,5 e máximo = 0,25",
            "p = 0,25 e máximo = 0,1875",
            "p = 0,0 e máximo = 0,25"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: f(p) = p - p² tem vértice em p = 0,5 onde f(0,5) = 0,5 × 0,5 = 0,25.",
        "steps": [
            "Derivando p(1-p) = p - p²: 1 - 2p = 0 => p = 0,5.",
            "Valor máximo: 0,5 × (1 - 0,5) = 0,25."
        ],
        "optionExplanations": [
            "Incorreta: em p = 1,0, p(1-p) vale 0.",
            "Incorreta: 0,5 é a raiz quadrada √0,25, não o produto p(1-p).",
            "Correta: vértice da parábola em p = 0,5 com valor máximo 0,25.",
            "Incorreta: 0,1875 < 0,25.",
            "Incorreta: em p = 0, p(1-p) = 0."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-27",
        "category": "pe-amostragem-ic",
        "subtopic": "5.14 Tamanho de Amostra n",
        "level": "Intermediário",
        "title": "Dimensionamento de n para a média com regra do teto",
        "stem": "Deseja-se estimar o tempo médio de resposta de um banco com 95% de confiança (z = 1,96) e margem de erro máxima E = 2,5 ms. Sabendo por histórico que σ = 12,5 ms, qual é o tamanho mínimo de amostra n?",
        "code": "",
        "options": [
            "10",
            "96",
            "97",
            "100",
            "385"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: n₀ = (1,96 × 12,5 / 2,5)² = (9,8)² = 96,04; arredondando sempre para cima, n = 97.",
        "steps": [
            "z·σ / E = 1,96 × 12,5 / 2,5 = 1,96 × 5 = 9,8.",
            "n₀ = 9,8² = 96,04.",
            "Regra do teto: n = ⌈96,04⌉ = 97."
        ],
        "optionExplanations": [
            "Incorreta: esqueceu de elevar ao quadrado (9,8 -> 10).",
            "Incorreta: arredondamento para baixo (96) faria o erro passar de 2,5 ms.",
            "Correta: 96,04 arredondado para cima é exatamente 97.",
            "Incorreta: arredondou arbitrariamente para centena.",
            "Incorreta: aplicou fórmula sem considerar σ/E = 5."
        ],
        "solutionCode": "import math; math.ceil((1.96 * 12.5 / 2.5) ** 2)  # 97"
    },
    {
        "id": "pe-q5-28",
        "category": "pe-amostragem-ic",
        "subtopic": "5.14 Tamanho de Amostra n",
        "level": "Intermediário",
        "title": "Dimensionamento de n para proporção sem estudo piloto",
        "stem": "Uma pesquisa de satisfação de um aplicativo quer estimar a proporção de usuários satisfeitos com margem de erro máxima de 5 pontos percentuais (E = 0,05) e 95% de confiança (z = 1,96). Sem estimativa prévia de p, qual o menor tamanho amostral conservador n?",
        "code": "",
        "options": [
            "384",
            "385",
            "271",
            "1537",
            "100"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: n₀ = 1,96² × 0,25 / 0,05² = 0,9604 / 0,0025 = 384,16 -> n = 385.",
        "steps": [
            "Sem piloto, adota-se p = 0,5 => p(1-p) = 0,25.",
            "n₀ = (3,8416 × 0,25) / 0,0025 = 384,16 => n = ⌈384,16⌉ = 385."
        ],
        "optionExplanations": [
            "Incorreta: 384 deixaria a margem de erro em 0,05001 > 0,05.",
            "Correta: famoso marco 385 para ±5% com 95% de confiança!",
            "Incorreta: 271 corresponde a 90% de confiança (z = 1,645).",
            "Incorreta: 1537 corresponde a E = 0,025 (2,5%).",
            "Incorreta: insuficiente para erro de ±5% com 95%."
        ],
        "solutionCode": "import math; math.ceil((1.96**2 * 0.25) / (0.05**2))  # 385"
    },
    {
        "id": "pe-q5-29",
        "category": "pe-amostragem-ic",
        "subtopic": "5.15 Monte Carlo & Bootstrap em ADS",
        "level": "Intermediário",
        "title": "Regra fundamental do Bootstrap não-paramétrico",
        "stem": "Ao aplicar o método Bootstrap com B = 2.000 réplicas sobre uma amostra original de tamanho n = 45 latências fortemente assimétricas para construir um IC de 95% da mediana, cada réplica Bootstrap deve conter:",
        "code": "",
        "options": [
            "45 elementos sorteados SEM reposição da amostra original.",
            "2.000 elementos sorteados de uma Normal N(x̄, s²).",
            "45 elementos sorteados COM reposição da amostra original.",
            "22 elementos (metade de n) sorteados com reposição.",
            "Os mesmos 45 elementos ordenados do menor para o maior."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: cada réplica Bootstrap sorteia n = 45 elementos COM reposição da própria amostra original.",
        "steps": [
            "O tamanho de cada réplica deve ser igual ao n original (45) para reproduzir o erro-padrão correto.",
            "O sorteio deve ser COM reposição para gerar variabilidade entre as B réplicas."
        ],
        "optionExplanations": [
            "Incorreta: n elementos sem reposição apenas permuta a amostra original, gerando sempre a mesma mediana!",
            "Incorreta: sortear de uma Normal seria Monte Carlo paramétrico, não Bootstrap não-paramétrico.",
            "Correta: definição exata de reamostragem Bootstrap.",
            "Incorreta: tamanho menor que n inflacionaria a variância.",
            "Incorreta: não envolve reamostragem aleatória."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q5-30",
        "category": "pe-amostragem-ic",
        "subtopic": "5.15 Monte Carlo & Bootstrap em ADS",
        "level": "Avançado",
        "title": "Transformação inversa em simulação Monte Carlo",
        "stem": "Na simulação de Monte Carlo (BM6 Cap. 9), para gerar realizações de uma variável aleatória Exponencial(λ) cuja FDA é F(x) = 1 - e^(-λx) (x ≥ 0) a partir de U ~ Uniforme(0, 1), qual fórmula de transformação inversa deve ser usada?",
        "code": "",
        "options": [
            "X = -λ · ln(1 - U)",
            "X = -(1 / λ) · ln(1 - U)",
            "X = (1 / λ) · e^(-U)",
            "X = 1 - e^(-λU)",
            "X = λ · U²"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: isolando x em u = 1 - e^(-λx) obtém-se e^(-λx) = 1 - u => x = -(1/λ)·ln(1 - u).",
        "steps": [
            "Iguala-se F(x) = u: 1 - e^(-λx) = u => e^(-λx) = 1 - u.",
            "Aplicando ln nos dois lados: -λx = ln(1 - u) => x = -(1/λ)·ln(1 - u)."
        ],
        "optionExplanations": [
            "Incorreta: multiplicou por λ em vez de dividir por λ.",
            "Correta: inversa exata da FDA Exponencial (como 1-U ~ U(0,1), também se usa -(1/λ)ln(U)).",
            "Incorreta: não corresponde à função inversa de 1 - e^(-λx).",
            "Incorreta: aplicou F(U) em vez de F⁻¹(U).",
            "Incorreta: fórmula polinomial sem relação com a Exponencial."
        ],
        "solutionCode": ""
    }
]


CE_PE5 = [
    {
        "id": "pe-ce5-01",
        "category": "pe-amostragem-ic",
        "subtopic": "5.1 Parâmetros vs. Estatísticas",
        "statement": "Enquanto o parâmetro populacional μ é um valor fixo (geralmente desconhecido), a média amostral X̄ é uma variável aleatória cujo valor varia de uma amostra para outra.",
        "answer": True,
        "steps": [
            "Parâmetros descrevem toda a população e não dependem de qual amostra foi sorteada.",
            "Estatísticas são funções das observações sorteadas, portanto variam aleatoriamente entre amostras."
        ],
        "keyPoint": "Parâmetro = constante fixa da população; Estatística = variável aleatória da amostra."
    },
    {
        "id": "pe-ce5-02",
        "category": "pe-amostragem-ic",
        "subtopic": "5.2 Viés de Seleção",
        "statement": "Se um plano de coleta possui viés de seleção (por exemplo, coletar apenas respostas voluntárias de um banner), aumentar o tamanho da amostra n para 500.000 elimina automaticamente o viés da estimativa.",
        "answer": False,
        "steps": [
            "Aumentar n reduz apenas o erro amostral aleatório (variância σ²/n).",
            "O viés sistemático do mecanismo de seleção permanece intacto independentemente do tamanho de n."
        ],
        "keyPoint": "n grande reduz variância, mas NUNCA corrige viés de seleção."
    },
    {
        "id": "pe-ce5-03",
        "category": "pe-amostragem-ic",
        "subtopic": "5.3–5.4 Planos Amostrais",
        "statement": "Na amostragem estratificada, sorteiam-se elementos dentro de TODOS os estratos (grupos homogêneos), ao passo que na amostragem por conglomerados sorteiam-se apenas ALGUNS conglomerados e analisam-se os indivíduos dos grupos sorteados.",
        "answer": True,
        "steps": [
            "Estratificação garante presença de todos os estratos e busca homogeneidade intra-estrato para reduzir variância.",
            "Conglomerados sorteia um subconjunto de clusters naturais heterogêneos para baratear a coleta."
        ],
        "keyPoint": "Estratificada: amostra todos os grupos homogêneos. Conglomerados: sorteia alguns grupos heterogêneos."
    },
    {
        "id": "pe-ce5-04",
        "category": "pe-amostragem-ic",
        "subtopic": "5.5 Erro-Padrão",
        "statement": "Para reduzir à metade o erro-padrão da média amostral (σ/√n), basta dobrar o tamanho da amostra n.",
        "answer": False,
        "steps": [
            "Dobrar n reduz o erro-padrão pelo fator √2 ≈ 1,414 (queda de ~29,3%).",
            "Como n está dentro da raiz quadrada, reduzir EP pela metade exige quadruplicar n (4n)."
        ],
        "keyPoint": "EP cai com 1/√n: cortar o erro pela metade exige 4× mais dados."
    },
    {
        "id": "pe-ce5-05",
        "category": "pe-amostragem-ic",
        "subtopic": "5.6 Teorema Central do Limite",
        "statement": "Pelo Teorema Central do Limite, mesmo que a população original seja fortemente assimétrica (com média μ e variância finita σ²), a distribuição da média amostral X̄ aproxima-se de N(μ, σ²/n) quando n é suficientemente grande.",
        "answer": True,
        "steps": [
            "O TCL exige observações i.i.d. com variância finita e n grande (tipicamente n ≥ 30).",
            "A normalidade assintótica vale para a estatística X̄, não para os dados individuais Xᵢ."
        ],
        "keyPoint": "O TCL torna a média amostral X̄ aproximadamente Normal para n grande."
    },
    {
        "id": "pe-ce5-06",
        "category": "pe-amostragem-ic",
        "subtopic": "5.8 Propriedades de Estimadores",
        "statement": "O desvio-padrão populacional não-viesado da variância amostral S² usa divisor (n - 1) em vez de n porque E(S²) = σ², enquanto dividir por n subestima σ² em média.",
        "answer": True,
        "steps": [
            "Como X̄ está mais próxima dos dados da amostra do que a verdadeira média μ, Σ(Xᵢ - X̄)² < Σ(Xᵢ - μ)² em média.",
            "Dividir por n gera esperança ((n-1)/n)σ² < σ²; dividir por (n-1) corrige esse viés."
        ],
        "keyPoint": "S² divide por (n - 1) graus de liberdade para ser não-viesado para σ²."
    },
    {
        "id": "pe-ce5-07",
        "category": "pe-amostragem-ic",
        "subtopic": "5.9 Interpretação de IC",
        "statement": "Obter um Intervalo de Confiança de 95% igual a [18,0 ; 24,0] para a média populacional μ significa que 95% dos indivíduos da população possuem valores entre 18,0 e 24,0.",
        "answer": False,
        "steps": [
            "O IC de 95% estima a posição do parâmetro fixo μ (a média), não a dispersão dos indivíduos Xᵢ.",
            "A confiança de 95% significa que o método de construção gera intervalos que capturam μ em 95% das repetições."
        ],
        "keyPoint": "IC de 95% é sobre o método capturar μ, jamais sobre a fração de dados individuais no intervalo."
    },
    {
        "id": "pe-ce5-08",
        "category": "pe-amostragem-ic",
        "subtopic": "5.11–5.12 IC-t e Amplitude",
        "statement": "Mantendo a mesma amostra fixa, aumentar o nível de confiança de 90% para 99% torna o Intervalo de Confiança mais largo (maior margem de erro).",
        "answer": True,
        "steps": [
            "Passar de 90% para 99% aumenta o valor crítico (de z = 1,645 para z = 2,576, ou t correspondente).",
            "Como x̄, s e n não mudaram, E = crítico · (s/√n) cresce, aumentando a amplitude."
        ],
        "keyPoint": "Com n fixo: ↑ Confiança ⇒ ↑ Margem de Erro ⇒ ↓ Precisão."
    },
    {
        "id": "pe-ce5-09",
        "category": "pe-amostragem-ic",
        "subtopic": "5.13–5.14 Proporção e Tamanho n",
        "statement": "Ao calcular o tamanho mínimo de amostra n para estimar uma média ou proporção, se a fórmula resultar em n₀ = 240,08, deve-se arredondar para n = 240 por ser o inteiro mais próximo.",
        "answer": False,
        "steps": [
            "n₀ = 240,08 é o limite contínuo exato para garantir margem ≤ E.",
            "Com n = 240, a margem de erro ficaria ligeiramente acima de E; deve-se sempre aplicar teto ⌈240,08⌉ = 241."
        ],
        "keyPoint": "Dimensionamento de amostra arredonda SEMPRE para cima (função teto ⌈n₀⌉)."
    },
    {
        "id": "pe-ce5-10",
        "category": "pe-amostragem-ic",
        "subtopic": "5.15 Bootstrap",
        "statement": "Na construção de um Intervalo de Confiança Bootstrap não-paramétrico a partir de uma amostra de tamanho n, cada réplica Bootstrap deve sortear n elementos COM reposição da amostra original.",
        "answer": True,
        "steps": [
            "Sortear sem reposição com tamanho n apenas reordenaria os mesmos dados, anulando a variabilidade de estimadores simétricos.",
            "O sorteio com reposição de tamanho n imita o processo de amostragem a partir da distribuição empírica."
        ],
        "keyPoint": "Bootstrap = reamostragem de tamanho n COM reposição da amostra observada."
    }
]


CLASSICAL_PE5 = [
    {
        "id": "pe-cl-5-1",
        "module": "pe-amostragem-ic",
        "source": "BM6 Cap. 10 (10.11, p. 287) & Cap. 11 (11.6, pp. 310-316) — Dimensionamento e IC para Média (Z vs. t)",
        "title": "Planejamento Amostral e Construção de IC em Auditoria de Latência de API",
        "problem": (
            "Uma equipe de SRE deseja estimar o tempo médio real de resposta (μ, em ms) de um gateway de pagamentos.\n"
            "(a) Antes da coleta, sabendo por um histórico legado que σ ≈ 18 ms, qual tamanho mínimo de amostra n deve ser planejado para obter 95% de confiança (z = 1,96) com margem de erro máxima E = 3,0 ms?\n"
            "(b) Na execução prática, por restrição de janela, a equipe coletou apenas n = 16 requisições independentes (população suposta Normal, σ desconhecido na nova versão) e observou x̄ = 112,0 ms e s = 16,0 ms. Construa o IC de 95% adequado (dado t_{15; 0,025} = 2,131) e decida se um SLA prometido de μ = 100 ms é compatível com os dados."
        ),
        "idea": (
            "Na parte (a), isole n na margem de erro E = z · σ / √n e arredonde obrigatoriamente para cima (⌈n₀⌉). "
            "Na parte (b), como σ da nova versão é desconhecido e n = 16 é pequeno, substitua Z por Student t_{n-1} com gl = 15, calcule EP = s/√n, monte o IC e verifique se 100 ms pertence ao intervalo."
        ),
        "code": """PARTE (a) — DIMENSIONAMENTO DE n (σ histórico = 18 ms, E = 3,0 ms, 95%):
  Fórmula: n₀ = (z_{0,025} · σ / E)²
  n₀ = (1,96 · 18 / 3,0)² = (1,96 · 6)² = (11,76)² = 138,2976
  Regra do teto: n = ⌈138,2976⌉ = 139 requisições.

PARTE (b) — IC DE 95% COM σ DESCONHECIDO (n = 16, x̄ = 112,0, s = 16,0):
  1. Graus de liberdade: ν = n - 1 = 16 - 1 = 15
  2. Valor crítico:      t_{15; 0,025} = 2,131
  3. Erro-padrão (EP):   EP = s / √n = 16,0 / √16 = 16,0 / 4 = 4,0 ms
  4. Margem de erro (E): E  = 2,131 · 4,0 = 8,524 ms
  5. Limites do IC 95%:
       L = 112,0 - 8,524 = 103,476 ms
       U = 112,0 + 8,524 = 120,524 ms
       IC_95%(μ) = [103,476 ; 120,524] ms

  6. Análise do SLA prometido (μ = 100 ms):
     Como 100,0 < 103,476 (100 ms está FORA do IC 95%), há evidência estatística
     ao nível de 5% de que a latência média real da nova versão excede os 100 ms.""",
        "trace": (
            "Resumo de verificação:\n"
            "• (a) z·σ/E = 11,76 -> 11,76² = 138,2976 -> teto = 139.\n"
            "• (b) gl = 15 -> t = 2,131; EP = 16/4 = 4,0; E = 8,524 -> IC = [103,476 ; 120,524].\n"
            "• Como 100 ∉ [103,476 ; 120,524], o SLA de 100 ms não é suportado pelos dados."
        )
    },
    {
        "id": "pe-cl-5-2",
        "module": "pe-amostragem-ic",
        "source": "BM6 Cap. 10 (10.9, 10.11) & Cap. 11 (11.6, 11.9) — IC para Proporção, Dimensionamento Conservador e Bootstrap",
        "title": "Auditoria de Taxa de Conversão em Teste A/B e Reamostragem Bootstrap",
        "problem": (
            "Um time de produto avalia um novo checkout.\n"
            "(a) Quantas sessões n devem ser observadas para estimar a taxa de conversão p com 95% de confiança (z = 1,96) e margem de erro máxima de 2,5 pontos percentuais (E = 0,025), sem estudo piloto prévio?\n"
            "(b) Ao final do experimento, coletaram-se n = 1.600 sessões independentes com x = 320 conversões. Construa o IC de 95% (Wald) para p e verifique as condições de validade.\n"
            "(c) Caso o time desejasse construir o IC de 95% para a MEDIANA do valor gasto no carrinho (variável fortemente assimétrica), por que o Bootstrap com B = 2.000 réplicas é preferível à fórmula x̄ ± z·σ/√n?"
        ),
        "idea": (
            "Em (a), adote o pior caso conservador p = 0,5 (p(1-p) = 0,25) e aplique o teto. "
            "Em (b), verifique np̂ ≥ 5 e n(1-p̂) ≥ 5, calcule p̂ = 320/1600 = 0,20, obtenha EP = √[p̂(1-p̂)/n] = 0,01 e construa o IC de Wald. "
            "Em (c), justifique pelo fato de o Bootstrap ser não-paramétrico e estimar a distribuição amostral de qualquer estatística (como mediana ou P95) sem exigir fórmula fechada de erro-padrão."
        ),
        "code": """PARTE (a) — TAMANHO DE AMOSTRA CONSERVADOR (95%, E = 0,025):
  Sem piloto: p = 0,5 => p(1 - p) = 0,25
  n₀ = (1,96² · 0,25) / (0,025)² = (3,8416 · 0,25) / 0,000625
     = 0,9604 / 0,000625 = 1.536,64
  Regra do teto: n = ⌈1.536,64⌉ = 1.537 sessões.

PARTE (b) — IC DE 95% PARA PROPORÇÃO (n = 1.600, x = 320):
  1. Estimativa pontual: p̂ = 320 / 1.600 = 0,20 (20%)
  2. Checagem de validade: n·p̂ = 320 >= 5  e  n·(1 - p̂) = 1.280 >= 5 (OK!)
  3. Erro-padrão:
       EP(p̂) = √(0,20 · 0,80 / 1.600) = √(0,16 / 1.600) = √0,0001 = 0,01 (1 p.p.)
  4. Margem de erro (95%, z = 1,96):
       E = 1,96 · 0,01 = 0,0196 (1,96 p.p.)
  5. IC_95%(p) = [0,20 - 0,0196 ; 0,20 + 0,0196] = [0,1804 ; 0,2196] (18,04% a 21,96%)

PARTE (c) — POR QUE USAR BOOTSTRAP PARA A MEDIANA:
  1. A fórmula x̄ ± z·σ/√n estima a MÉDIA e pressupõe o TCL sobre a média.
  2. Para a mediana em dados assimétricos, não há fórmula elementar simples de EP.
  3. O Bootstrap sorteia B = 2.000 amostras de tamanho n COM REPOSIÇÃO da amostra real,
     calcula a mediana Md*_b em cada réplica e extrai os percentis 2,5% e 97,5%.""",
        "trace": (
            "Resumo de verificação:\n"
            "• (a) 0,9604 / 0,000625 = 1.536,64 -> teto = 1.537.\n"
            "• (b) p̂ = 0,20; EP = √(0,16/1600) = 0,01; E = 0,0196 -> IC = [0,1804 ; 0,2196].\n"
            "• (c) Bootstrap não exige Normalidade nem fórmula fechada de erro-padrão."
        )
    }
]


SIMULADO_PE5 = {
    "id": "pe-sim-5",
    "title": "Simulado Oficial PE 05 — Amostragem, TCL e Intervalos de Confiança",
    "subtitle": "Planos amostrais, distribuição amostral e erro-padrão, TCL, estimadores, IC-Z, IC-t, IC de proporção, dimensionamento de n e simulação Monte Carlo/Bootstrap.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "pe-s5-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Parâmetro vs. Estatística e Viés de Seleção",
            "prompt": "<p>Um portal coleta a opinião de $n = 20\\,000$ leitores que clicaram voluntariamente em uma enquete na página inicial e conclui que $72\\%$ aprovam uma mudança de layout. Qual crítica metodológica está <strong>CORRETA</strong>?</p>",
            "code": "",
            "options": [
                "O resultado é exato porque 72% é um parâmetro populacional fixo.",
                "Com n = 20.000, qualquer viés de autosseleção é eliminado pela Lei dos Grandes Números.",
                "A amostra é não-probabilística por conveniência/autosseleção, logo n grande não corrige o viés de seleção nem valida margem de erro.",
                "Deveria ter sido usada a distribuição t de Student em vez da Normal.",
                "O erro-padrão é zero porque n > 10.000."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: 72% é uma estimativa amostral (estatística), e ainda assim obtida de amostra enviesada.",
                "Incorreta: a LGN garante convergência sob amostragem probabilística i.i.d., não sob autosseleção.",
                "Correta! Identifica corretamente o viés de autosseleção e a impossibilidade de corrigi-lo apenas aumentando n.",
                "Incorreta: t de Student não corrige coleta não-probabilística.",
                "Incorreta: erro-padrão nunca é zero em amostra finita."
            ]
        },
        {
            "id": "pe-s5-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Amostragem Estratificada vs. Conglomerados",
            "prompt": "<p>Uma universidade possui 5 campi. Para estimar a satisfação média dos estudantes, a equipe sorteia aleatoriamente 2 campi e entrevista <strong>todos</strong> os alunos desses 2 campi sorteados. Esse método é:</p>",
            "code": "",
            "options": [
                "Amostragem Estratificada Proporcional.",
                "Amostragem Aleatória Simples de alunos.",
                "Amostragem Sistemática.",
                "Amostragem por Conglomerados em 1 estágio.",
                "Amostragem por Cotas."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: na estratificada, sorteiam-se alunos dentro de TODOS os 5 campi.",
                "Incorreta: alunos dos 3 campi não sorteados tiveram chance zero após o sorteio dos clusters.",
                "Incorreta: não houve seleção periódica por salto k em lista ordenada.",
                "Correta! Sortear alguns grupos (campi) e censitar seus integrantes define conglomerados em 1 estágio.",
                "Incorreta: o processo envolveu sorteio aleatório dos campi, não cotas por conveniência."
            ]
        },
        {
            "id": "pe-s5-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Efeito de n sobre o Erro-Padrão",
            "prompt": "<p>Para uma população com $\\sigma = 30$, uma amostra de tamanho $n = 36$ gera erro-padrão $\\text{EP}_1 = 5$. Para reduzir o erro-padrão para $\\text{EP}_2 = 2{,}5$, o tamanho da amostra deve passar para:</p>",
            "code": "",
            "options": [
                "72",
                "144",
                "108",
                "54",
                "324"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: dobrar n para 72 gera EP = 30/√72 ≈ 3,54.",
                "Correta! Cortar o erro-padrão pela metade exige quadruplicar n: 36 × 4 = 144 (30/√144 = 2,5).",
                "Incorreta: triplicar n gera EP = 30/√108 ≈ 2,89.",
                "Incorreta: insuficente para EP = 2,5.",
                "Incorreta: 324 reduziria o EP para 30/18 ≈ 1,67."
            ]
        },
        {
            "id": "pe-s5-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Teorema Central do Limite (TCL) e Padronização",
            "prompt": "<p>O tempo individual de uma requisição tem distribuição assimétrica com $\\mu = 200\\text{ ms}$ e $\\sigma = 40\\text{ ms}$. Em uma amostra aleatória de $n = 64$ requisições, qual é a probabilidade aproximada de a média amostral $\\bar{X}$ ser menor que $190\\text{ ms}$? (Dado: $\\Phi(2{,}00) = 0{,}9772$)</p>",
            "code": "",
            "options": [
                "0,4013",
                "0,9772",
                "0,0228",
                "0,5987",
                "0,0456"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: 0,4013 ocorreria se você dividisse (190-200) por σ=40 (Z = -0,25) em vez de σ/√n.",
                "Incorreta: 0,9772 é P(X̄ > 190), não P(X̄ < 190).",
                "Correta! EP = 40/√64 = 5; Z = (190-200)/5 = -2,00; P(Z < -2,00) = 1 - 0,9772 = 0,0228.",
                "Incorreta: erro por esquecer √64.",
                "Incorreta: 0,0456 soma as duas caudas."
            ]
        },
        {
            "id": "pe-s5-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Distribuição Amostral de p̂",
            "prompt": "<p>Em um sistema onde a taxa real de conversão é $p = 0{,}50$, coleta-se uma amostra de $n = 100$ sessões. Qual é o erro-padrão $\\text{EP}(\\hat{p})$ e a probabilidade aproximada de $\\hat{p} > 0{,}575$? (Dado: $\\Phi(1{,}50) = 0{,}9332$)</p>",
            "code": "",
            "options": [
                "EP = 0,05 e P ≈ 0,0668",
                "EP = 0,05 e P ≈ 0,9332",
                "EP = 0,0025 e P ≈ 0,0668",
                "EP = 0,50 e P ≈ 0,0668",
                "EP = 0,025 e P ≈ 0,0013"
            ],
            "correct": 0,
            "explanations": [
                "Correta! EP = √(0,5·0,5/100) = 0,05; Z = (0,575 - 0,50)/0,05 = 1,50; P(Z > 1,50) = 1 - 0,9332 = 0,0668.",
                "Incorreta: 0,9332 é P(p̂ ≤ 0,575).",
                "Incorreta: 0,0025 é a variância p(1-p)/n, não o erro-padrão.",
                "Incorreta: esqueceu de dividir por √100 = 10.",
                "Incorreta: EP = 0,05, não 0,025."
            ]
        },
        {
            "id": "pe-s5-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Propriedades de Estimadores Pontuais",
            "prompt": "<p>Sobre os três critérios de qualidade de um estimador $\\hat{\\theta}$ para um parâmetro $\\theta$, qual afirmação está <strong>CORRETA</strong>?</p>",
            "code": "",
            "options": [
                "Todo estimador não-viesado é automaticamente consistente quando n → ∞.",
                "Entre dois estimadores não-viesados, o mais eficiente é o que possui maior variância.",
                "A variância amostral com divisor n tem viés nulo para σ².",
                "O Erro Quadrático Médio satisfaz EQM(θ̂) = Var(θ̂) + [Viés(θ̂)]².",
                "A consistência exige apenas que E(θ̂) = θ para n = 5."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: T = X₁ é não-viesado, mas não é consistente porque sua variância σ² não vai a zero.",
                "Incorreta: mais eficiente significa MENOR variância.",
                "Incorreta: o divisor não-viesado é (n - 1); dividir por n subestima σ².",
                "Correta! Decomposição fundamental do EQM (BM6 Cap. 11.2).",
                "Incorreta: consistência é propriedade assintótica quando n → ∞."
            ]
        },
        {
            "id": "pe-s5-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "IC para Média com σ Desconhecido (Student t)",
            "prompt": "<p>Uma amostra de $n = 25$ medições de memória (população Normal, $\\sigma$ desconhecido) apresentou $\\bar{x} = 512{,}0\\text{ MB}$ e $s = 20{,}0\\text{ MB}$. Usando $t_{24;\\ 0{,}025} = 2{,}064$, qual é o IC de $95\\%$ para $\\mu$?</p>",
            "code": "",
            "options": [
                "[504,160 ; 519,840]",
                "[503,744 ; 520,256]",
                "[470,720 ; 553,280]",
                "[509,936 ; 514,064]",
                "[503,840 ; 520,160]"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: usou z = 1,96 em vez de t_{24; 0,025} = 2,064.",
                "Correta! EP = 20/√25 = 4,0; E = 2,064 × 4,0 = 8,256; IC = 512 ± 8,256 = [503,744 ; 520,256].",
                "Incorreta: esqueceu de dividir s = 20 por √25 = 5.",
                "Incorreta: usou E = 2,064 sem multiplicar por EP = 4,0.",
                "Incorreta: cálculo aproximado incorreto."
            ]
        },
        {
            "id": "pe-s5-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Trade-off Confiança × Amplitude",
            "prompt": "<p>Dois intervalos de confiança foram construídos a partir da <strong>mesma amostra</strong> de tamanho $n = 64$: $\\text{IC}_A = [44{,}0;\\ 56{,}0]$ e $\\text{IC}_B = [46{,}0;\\ 54{,}0]$. É correto concluir que:</p>",
            "code": "",
            "options": [
                "IC_A foi construído com um nível de confiança maior que IC_B.",
                "IC_B foi construído com um nível de confiança maior que IC_A.",
                "IC_B é mais confiável porque é mais estreito.",
                "IC_A tem erro-padrão maior que IC_B.",
                "IC_A e IC_B usaram médias amostrais diferentes."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Ambos têm centro 50,0 e mesmo erro-padrão; como IC_A tem amplitude maior (12 vs. 8), usou quantil crítico maior (maior confiança).",
                "Incorreta: menor amplitude na mesma amostra significa menor confiança.",
                "Incorreta: mais estreito é mais preciso, não mais confiável.",
                "Incorreta: mesma amostra implica mesmo EP.",
                "Incorreta: o ponto médio de ambos é 50,0."
            ]
        },
        {
            "id": "pe-s5-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "IC para Proporção (Método de Wald)",
            "prompt": "<p>Em $n = 200$ requisições testadas, $40$ falharam ($\\hat{p} = 0{,}20$). Usando $z_{0{,}025} = 1{,}96$ (e $\\sqrt{0{,}20\\cdot 0{,}80 / 200} \\approx 0{,}02828$), qual é a margem de erro aproximada $E$ do IC de $95\\%$ para $p$?</p>",
            "code": "",
            "options": [
                "0,0283",
                "0,0465",
                "0,0554",
                "0,0693",
                "0,0008"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: 0,02828 é apenas o erro-padrão, faltou multiplicar por 1,96.",
                "Incorreta: usou z = 1,645 (90%) em vez de 1,96 (95%).",
                "Correta! E = 1,96 × 0,02828 ≈ 0,0554.",
                "Incorreta: usou o caso conservador p = 0,5 (EP = 0,03536 -> E = 0,0693) em vez de p̂ = 0,20.",
                "Incorreta: 0,0008 é a variância estimada p̂(1-p̂)/n."
            ]
        },
        {
            "id": "pe-s5-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Monte Carlo e Bootstrap",
            "prompt": "<p>Um engenheiro precisa estimar o IC de $95\\%$ para o percentil P95 da latência de uma API (amostra de $n = 120$ requisições fortemente assimétrica). Como funciona corretamente a técnica <strong>Bootstrap Percentil</strong>?</p>",
            "code": "",
            "options": [
                "Assume distribuição Normal e calcula P95 ± 1,96·s/√120.",
                "Sorteia B réplicas de tamanho 120 SEM reposição da amostra original.",
                "Sorteia B réplicas (ex.: B = 2.000) de tamanho 120 COM reposição da amostra original, calcula o P95 em cada réplica e usa os quantis 2,5% e 97,5%.",
                "Gera valores apenas entre a média e a mediana via Uniforme(0,1).",
                "Substitui todas as observações por 0,5 para maximizar a variância."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: s/√n é erro-padrão da média, não do P95, e assume TCL para média.",
                "Incorreta: sem reposição com tamanho n reproduz exatamente a mesma amostra em todas as réplicas.",
                "Correta! Descreve exatamente o IC Bootstrap Percentil de 95%.",
                "Incorreta: procedimento sem fundamento estatístico.",
                "Incorreta: 0,5 é regra conservadora para proporção, não Bootstrap."
            ]
        },
        {
            "id": "pe-s5-q11",
            "part": 2,
            "type": "calc",
            "points": 1.25,
            "title": "Cálculo Numérico: Limite Superior do IC-Z de 95%",
            "prompt": "<p>Em uma monitoração de $n = 64$ requisições de uma API, a média amostral observada foi $\\bar{x} = 42{,}5\\text{ ms}$. Sabe-se que o desvio-padrão populacional é conhecido e vale $\\sigma = 6{,}4\\text{ ms}$. Usando o quantil crítico $z_{0{,}025} = 1{,}96$ para $95\\%$ de confiança, calcule o <strong>Limite Superior ($U$)</strong> do Intervalo de Confiança de $95\\%$ para a média populacional $\\mu$ (em ms, com até 3 casas decimais).</p>",
            "numericAnswer": round(42.5 + 1.96 * (6.4 / math.sqrt(64)), 3),
            "tolerance": 0.01,
            "solutionNote": "EP = 6,4 / √64 = 6,4 / 8 = 0,8 ms. Margem de erro E = 1,96 × 0,8 = 1,568 ms. Limite Superior U = 42,5 + 1,568 = 44,068 ms."
        },
        {
            "id": "pe-s5-q12",
            "part": 2,
            "type": "calc",
            "points": 1.25,
            "title": "Cálculo Numérico: Dimensionamento Conservador do Tamanho de Amostra n",
            "prompt": "<p>Uma equipe deseja estimar a proporção $p$ de usuários que finalizam o cadastro em menos de 1 minuto, com $95\\%$ de confiança ($z_{0{,}025} = 1{,}96$) e margem de erro máxima de $4$ pontos percentuais ($E = 0{,}04$). Como não existe nenhum estudo piloto prévio sobre $p$, adote a abordagem conservadora e informe o <strong>tamanho mínimo inteiro de amostra $n$</strong> necessário.</p>",
            "numericAnswer": math.ceil((1.96 ** 2 * 0.25) / (0.04 ** 2)),
            "tolerance": 0,
            "solutionNote": "Abordagem conservadora usa p = 0,5 -> p(1-p) = 0,25. n₀ = (1,96² × 0,25) / 0,04² = 0,9604 / 0,0016 = 600,25. Aplicando a regra do teto, n = ⌈600,25⌉ = 601."
        },
        {
            "id": "pe-s5-q13",
            "part": 2,
            "type": "trace",
            "points": 1.25,
            "title": "Rastreio Passo a Passo: Distribuição Amostral e TCL",
            "prompt": "<p>Um processo em lote tem tempo individual de execução $X$ com média $\\mu = 50\\text{ s}$ e desvio-padrão $\\sigma = 12\\text{ s}$ (distribuição assimétrica). Coleta-se uma amostra aleatória de $n = 64$ execuções e deseja-se calcular a probabilidade aproximada $P(\\bar{X} > 53)$ usando $\\Phi(2{,}00) = 0{,}9772$.</p>",
            "code": (
                "Dados: μ = 50, σ = 12, n = 64, corte x̄ = 53\n"
                "Passo 1: EP = σ / √n\n"
                "Passo 2: Z  = (x̄ - μ) / EP\n"
                "Passo 3: P(X̄ > 53) ≈ 1 - Φ(Z)"
            ),
            "partAPrompt": "Parte A (0,75 pt): Informe os três valores calculados exatamente no formato \"EP=<val>; Z=<val>; P=<val>\" (com ponto decimal, Z com 2 casas e P com 4 casas, ex.: EP=1.5; Z=2.00; P=0.0228):",
            "partAPoints": 0.75,
            "expectedOutput": "EP=1.5; Z=2.00; P=0.0228",
            "partBPrompt": "Parte B (0,50 pt): Por que podemos usar a tabela Normal Padrão mesmo sabendo que a população individual X é assimétrica, e por que dividimos por √64 no denominador?",
            "partBPoints": 0.50,
            "partBKeywords": ["tcl", "central", "limite", "normal", "erro-padrao", "64", "media"],
            "partBModel": "Pelo Teorema Central do Limite (TCL), como n = 64 >= 30 e a variância populacional é finita, a distribuição amostral da média X̄ aproxima-se da Normal independentemente da assimetria dos dados individuais. Dividimos σ por √64 porque a variância da média amostral é σ²/n, logo o desvio-padrão de X̄ (erro-padrão) é σ/√n = 12/8 = 1,5.",
            "traceSteps": [
                "Verifica condições do TCL: n = 64 >= 30 e σ² = 144 < ∞.",
                "Passo 1: EP = σ / √n = 12 / √64 = 12 / 8 = 1.5.",
                "Passo 2: Z = (53 - 50) / 1.5 = 3 / 1.5 = 2.00.",
                "Passo 3: P(X̄ > 53) ≈ P(Z > 2.00) = 1 - Φ(2.00) = 1 - 0.9772 = 0.0228."
            ]
        },
        {
            "id": "pe-s5-q14",
            "part": 2,
            "type": "interpret",
            "points": 1.25,
            "title": "Interpretação Crítica: Significado Frequentista de um IC de 95%",
            "prompt": "<p>Após rodar um benchmark, um gestor lê o relatório <em>\"Latência média da página: IC 95% = [180 ms ; 220 ms]\"</em> e escreve no e-mail para a diretoria: <em>\"Isso garante que 95% dos nossos usuários carregam a página entre 180 ms e 220 ms, e que existe 95% de probabilidade de a média populacional μ oscilar aleatoriamente dentro dessa faixa.\"</em></p>",
            "partAPrompt": "Parte A (0,75 pt): A interpretação do gestor está CORRETA ou INCORRETA? Responda exatamente com uma única palavra (CORRETA ou INCORRETA):",
            "partAPoints": 0.75,
            "expectedOutput": "INCORRETA",
            "partBPrompt": "Parte B (0,50 pt): Aponte os dois erros conceituais na fala do gestor e escreva a interpretação frequentista correta de um IC de 95% para μ.",
            "partBPoints": 0.50,
            "partBKeywords": ["fixo", "aleatorio", "metodo", "individuais", "parametro", "95%", "amostra", "intervalo"],
            "partBModel": "Há dois erros: (1) o IC de 95% estima a média populacional μ, não a proporção de usuários individuais entre 180 e 220 ms; (2) na inferência frequentista, o parâmetro μ é fixo (não oscila aleatoriamente); quem é aleatório antes da coleta são os limites do intervalo. A interpretação correta é: o método de construção gera intervalos que, em cerca de 95% das repetições amostrais, contêm o verdadeiro parâmetro fixo μ.",
            "solutionNote": "O IC refere-se ao parâmetro fixo μ e à cobertura de longo prazo do procedimento amostral, nunca à distribuição dos usuários individuais nem a uma suposta aleatoriedade de μ."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo pe-amostragem-ic."""
    return {
        "topics": TOPICS_PE5,
        "mcqs": MCQS_PE5,
        "certo_errado": CE_PE5,
        "classical": CLASSICAL_PE5,
        "simulado": SIMULADO_PE5,
    }
