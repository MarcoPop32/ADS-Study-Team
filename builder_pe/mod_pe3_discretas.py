"""Módulo 3 de PE — Variáveis Aleatórias Discretas e Distribuições Teóricas (Frente PE I)."""
from __future__ import annotations


TOPICS_PE3 = [
    {
        "id": "pe-3-1",
        "num": "3.1",
        "title": "Conceito de Variável Aleatória Discreta (VAD)",
        "pdfRef": "BM6 Cap. 6 (6.1–6.2, pp. 128–131); FM6 (Variáveis Aleatórias Discretas)",
        "summary": "Entenda como uma variável aleatória discreta $X: \\Omega \\to \\mathbb{R}$ traduz resultados de experimentos aleatórios em valores numéricos enumeráveis.",
        "conceptHtml": (
            "<p>Um experimento aleatório produz resultados que nem sempre são números (por exemplo, <code>{\"Falha\", \"Sucesso\"}</code> em um ping de rede). "
            "Uma <strong>variável aleatória (VA)</strong> é uma função $X: \\Omega \\to \\mathbb{R}$ que associa a cada evento elementar $\\omega \\in \\Omega$ um número real $X(\\omega)$.</p>"
            "<p>Dizemos que $X$ é uma <strong>variável aleatória discreta (VAD)</strong> quando seu conjunto de valores possíveis — chamado de <strong>suporte</strong> $\\mathcal{S}_X$ — é "
            "<em>finito</em> (ex.: $\\{0, 1, 2, 3\\}$) ou <em>infinito enumerável</em> (ex.: $\\{0, 1, 2, \\dots\\}$, contável um a um como os naturais $\\mathbb{N}$).</p>"
            "<p><strong>Analogia:</strong> Pense em $X$ como um <em>parser</em> determinístico aplicado a uma saída incerta. "
            "O sorteio do resultado $\\omega$ é aleatório, mas, depois que $\\omega$ ocorre, a regra de mapeamento $X(\\omega)$ é fixa.</p>"
            "<p><strong>Ponte com ADS:</strong> Em telemetria de servidores, o espaço amostral $\\Omega$ contém sequências de respostas HTTP; "
            "definir $X =$ número de erros <code>5xx</code> em 3 requisições transforma logs textuais em uma VAD com suporte $\\{0, 1, 2, 3\\}$.</p>"
        ),
        "language": "math",
        "code": """Experimento: Monitorar 2 nós independentes de um cluster (A = Ativo, F = Falha)
Espaço amostral Ω = { FF, FA, AF, AA }  (P(A) = 0,8 e P(F) = 0,2 em cada nó)

Definição da VAD:
  X(ω) = número de nós ativos em ω

Mapeamento Ω → ℝ e probabilidades induzidas:
  ω = FF  ↦  X = 0   |  P(X = 0) = 0,2 × 0,2 = 0,04
  ω = FA  ↦  X = 1   |  P(FA) = 0,2 × 0,8 = 0,16
  ω = AF  ↦  X = 1   |  P(AF) = 0,8 × 0,2 = 0,16  ⇒  P(X = 1) = 0,32
  ω = AA  ↦  X = 2   |  P(X = 2) = 0,8 × 0,8 = 0,64

Suporte: S_X = {0, 1, 2}
Verificação: 0,04 + 0,32 + 0,64 = 1,00""",
        "logicSteps": [
            "Identifique o espaço amostral $\\Omega$ do experimento aleatório e a probabilidade de cada resultado elementar $\\omega \\in \\Omega$.",
            "Aplique a função $X(\\omega)$ a cada ponto de $\\Omega$ para listar o suporte $\\mathcal{S}_X = \\{x_1, x_2, \\dots\\}$.",
            "Para cada valor $x_i \\in \\mathcal{S}_X$, some as probabilidades de todos os $\\omega$ tais que $X(\\omega) = x_i$."
        ],
        "pitfall": (
            "Confundir o resultado bruto $\\omega \\in \\Omega$ com o valor da variável aleatória $X(\\omega)$, ou achar que apenas suportes finitos são discretos: "
            "o suporte $\\mathbb{N} = \\{0, 1, 2, \\dots\\}$ é <strong>infinito</strong>, porém <strong>enumerável</strong>, logo caracteriza uma VAD (como na Geométrica e na Poisson)."
        ),
        "memoryDiagram": {
            "caption": "Mapeamento de Ω para o suporte numérico S_X = {0, 1, 2} na VAD número de nós ativos.",
            "cells": [
                {"idx": 0, "addr": "Evento {FF}", "val": "X = 0 (p = 0,04)", "tag": "0 ativos"},
                {"idx": 1, "addr": "Evento {FA, AF}", "val": "X = 1 (p = 0,32)", "tag": "1 ativo"},
                {"idx": 2, "addr": "Evento {AA}", "val": "X = 2 (p = 0,64)", "tag": "2 ativos"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-1",
                "tabLabel": "Mapeamento Ω → X",
                "badge": "VAD • Espaço Amostral",
                "title": "Construção da VAD X = número de nós ativos",
                "desc": "Acompanhe como eventos de Ω são agregados nos valores numéricos de X.",
                "kind": "1d",
                "codeLines": [
                    "Omega = {FF, FA, AF, AA}",
                    "X(FF) = 0 -> acumula P(X=0)",
                    "X(FA)=1, X(AF)=1 -> acumula P(X=1)",
                    "X(AA) = 2 -> acumula P(X=2)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"Omega": "4 pontos", "P(A)": "0.8", "P(F)": "0.2"},
                        "note": "Define o espaço amostral completo com probabilidades de cada nó independente.",
                        "cells": [
                            {"idx": 0, "addr": "x=0", "label": "P(X=0)", "val": "0.00", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "x=1", "label": "P(X=1)", "val": "0.00", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "x=2", "label": "P(X=2)", "val": "0.00", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"omega": "FF", "X(omega)": "0", "P(X=0)": "0.04"},
                        "note": "O único ponto com zero nós ativos é FF, recebendo massa 0,2 × 0,2 = 0,04.",
                        "cells": [
                            {"idx": 0, "addr": "x=0", "label": "P(X=0)", "val": "0.04", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "x=1", "label": "P(X=1)", "val": "0.00", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "x=2", "label": "P(X=2)", "val": "0.00", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"omega": "{FA, AF}", "X(omega)": "1", "P(X=1)": "0.32"},
                        "note": "Dois eventos distintos ({FA} e {AF}) mapeiam para X = 1: soma 0,16 + 0,16 = 0,32.",
                        "cells": [
                            {"idx": 0, "addr": "x=0", "label": "P(X=0)", "val": "0.04", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "x=1", "label": "P(X=1)", "val": "0.32", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "x=2", "label": "P(X=2)", "val": "0.00", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"omega": "AA", "X(omega)": "2", "Soma": "1.00"},
                        "note": "AA mapeia para X = 2 (0,64). A soma das massas fecha em 1,00.",
                        "cells": [
                            {"idx": 0, "addr": "x=0", "label": "P(X=0)", "val": "0.04", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "x=1", "label": "P(X=1)", "val": "0.32", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "x=2", "label": "P(X=2)", "val": "0.64", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-3-2",
        "num": "3.2",
        "title": "Função de Probabilidade p(x_i) e Suporte",
        "pdfRef": "BM6 Cap. 6 (6.2, pp. 129–134); FM6 (Distribuições Discretas)",
        "summary": "Aprenda a definir, validar e utilizar a função de probabilidade $p(x_i) = P(X = x_i)$ e suas duas condições axiomáticas obrigatórias.",
        "conceptHtml": (
            "<p>A <strong>função de probabilidade</strong> (ou função massa de probabilidade, FMP) de uma VAD $X$ atribui a cada valor $x_i$ do suporte $\\mathcal{S}_X$ a probabilidade pontual:</p>"
            "$$p(x_i) = P(X = x_i)$$"
            "<p>Para que uma função $p(x)$ seja uma função de probabilidade legítima, ela precisa satisfazer <strong>duas condições necessárias e suficientes</strong>:</p>"
            "<ul>"
            "<li><strong>Não negatividade:</strong> \\(0 \\le p(x_i) \\le 1\\) para todo $x_i \\in \\mathcal{S}_X$ (e $p(x) = 0$ fora de $\\mathcal{S}_X$).</li>"
            "<li><strong>Normalização:</strong> $\\displaystyle\\sum_{x_i \\in \\mathcal{S}_X} p(x_i) = 1$.</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Imagine 1 litro de água distribuído em copos numerados $x_1, x_2, \\dots$. Nenhum copo pode ter volume negativo e a soma do conteúdo de todos os copos tem de dar exatamente 1 litro.</p>"
            "<p><strong>Ponte com ADS:</strong> Em roteamento probabilístico (<em>canary deploy</em> ou <em>A/B testing</em>), os pesos de cada versão formam uma função massa discreta cuja soma precisa fechar em $1{,}0$ antes de sortear a rota.</p>"
        ),
        "language": "math",
        "code": """Problema: Seja X a VAD com suporte S_X = {1, 2, 3, 4} e função:
          p(x) = k · x, para x ∈ {1, 2, 3, 4} (e 0 fora de S_X).
          Determine k e calcule P(X ≥ 3).

Passo 1 — Condição de normalização: ∑ p(x_i) = 1
  p(1) + p(2) + p(3) + p(4) = 1
  k·1 + k·2 + k·3 + k·4 = 1
  10k = 1  ⇒  k = 1/10 = 0,1

Passo 2 — Distribuição completa:
  p(1) = 0,1 | p(2) = 0,2 | p(3) = 0,3 | p(4) = 0,4
  Verificação: todos em [0, 1] e 0,1 + 0,2 + 0,3 + 0,4 = 1,0 (OK)

Passo 3 — Probabilidade de evento composto P(X ≥ 3):
  P(X ≥ 3) = p(3) + p(4) = 0,3 + 0,4 = 0,7""",
        "logicSteps": [
            "Verifique o suporte $\\mathcal{S}_X$ e garanta que nenhuma probabilidade gerada pela fórmula seja negativa.",
            "Iguale $\\sum_{x_i \\in \\mathcal{S}_X} p(x_i) = 1$ para determinar constantes desconhecidas como $k$.",
            "Calcule probabilidades de eventos $P(X \\in A)$ somando $p(x_i)$ apenas para os $x_i \\in A \\cap \\mathcal{S}_X$."
        ],
        "pitfall": (
            "Esquecer de testar se $p(x_i) \\ge 0$ para todos os $x_i$ do suporte ao resolver uma equação de soma igual a $1$. "
            "Se uma constante $k$ tornar algum $p(x_i) < 0$, a distribuição é inválida mesmo que a soma dê $1$."
        ),
        "memoryDiagram": {
            "caption": "Massas de probabilidade normalizadas para p(x) = 0,1·x em S_X = {1, 2, 3, 4}.",
            "cells": [
                {"idx": 0, "addr": "x = 1", "val": "0,10", "tag": "p(1) = 1·k"},
                {"idx": 1, "addr": "x = 2", "val": "0,20", "tag": "p(2) = 2·k"},
                {"idx": 2, "addr": "x = 3", "val": "0,30", "tag": "p(3) = 3·k"},
                {"idx": 3, "addr": "x = 4", "val": "0,40", "tag": "p(4) = 4·k"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-2",
                "tabLabel": "Normalização de k",
                "badge": "FMP • Constante k",
                "title": "Determinando k e avaliando P(X ≥ 3)",
                "desc": "Passo a passo da soma das massas até encontrar k = 0,1 e P(X ≥ 3) = 0,7.",
                "kind": "1d",
                "codeLines": [
                    "soma_coef = 1 + 2 + 3 + 4 = 10",
                    "k = 1 / soma_coef = 0.1",
                    "p = [0.1, 0.2, 0.3, 0.4]",
                    "P(X >= 3) = p(3) + p(4) = 0.7"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"coeficientes": "1, 2, 3, 4", "soma_coef": "10"},
                        "note": "Soma os coeficientes proporcionais de p(x) = k·x sobre todo o suporte.",
                        "cells": [
                            {"idx": 0, "addr": "x=1", "label": "coef", "val": "1k", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "x=2", "label": "coef", "val": "2k", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "x=3", "label": "coef", "val": "3k", "active": True, "ptrs": []},
                            {"idx": 3, "addr": "x=4", "label": "coef", "val": "4k", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"10k": "1", "k": "0.1"},
                        "note": "Impõe ∑ p(x_i) = 1 ⇒ 10k = 1 ⇒ k = 0,1.",
                        "cells": [
                            {"idx": 0, "addr": "x=1", "label": "p(1)", "val": "0.1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "x=2", "label": "p(2)", "val": "0.2", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "x=3", "label": "p(3)", "val": "0.3", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "x=4", "label": "p(4)", "val": "0.4", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"filtro": "x >= 3", "P(X>=3)": "0.7"},
                        "note": "Seleciona x=3 e x=4 no suporte e soma 0,3 + 0,4 = 0,7.",
                        "cells": [
                            {"idx": 0, "addr": "x=1", "label": "p(1)", "val": "0.1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "x=2", "label": "p(2)", "val": "0.2", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "x=3", "label": "p(3)", "val": "0.3", "active": True, "ptrs": []},
                            {"idx": 3, "addr": "x=4", "label": "p(4)", "val": "0.4", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-3-3",
        "num": "3.3",
        "title": "Função de Distribuição Acumulada F(x) em Degraus",
        "pdfRef": "BM6 Cap. 6 (6.5, pp. 138–139; 6.8 Quantis, pp. 154–155)",
        "summary": "Compreenda a função de distribuição acumulada $F(x) = P(X \\le x)$, seu gráfico em escada e a relação exata com intervalos e saltos.",
        "conceptHtml": (
            "<p>Para qualquer variável aleatória $X$, definimos a <strong>função de distribuição acumulada (FDA)</strong> para todo número real $x \\in \\mathbb{R}$ por:</p>"
            "$$F(x) = P(X \\le x) = \\sum_{x_i \\le x} p(x_i)$$"
            "<p>No caso discreto, $F(x)$ tem formato de <strong>função em degraus (escada)</strong>: ela permanece constante entre pontos consecutivos do suporte e dá um <strong>salto vertical de altura $p(x_i)$</strong> exatamente em cada $x_i \\in \\mathcal{S}_X$.</p>"
            "<ul>"
            "<li><strong>Propriedades universais:</strong> \\(0 \\le F(x) \\le 1\\); não decrescente; contínua à direita ($\\lim_{h \\to 0^+} F(x+h) = F(x)$); $\\lim_{x \\to -\\infty} F(x) = 0$ e $\\lim_{x \\to +\\infty} F(x) = 1$.</li>"
            "<li><strong>Recuperando probabilidades:</strong> $p(x_i) = F(x_i) - F(x_i^-)$ (tamanho do degrau) e $P(a < X \\le b) = F(b) - F(a)$.</li>"
            "</ul>"
            "<p><strong>Ponte com ADS:</strong> Latências discretizadas em <em>buckets</em> (ou códigos de erro acumulados) permitem consultar SLA diretamente na FDA: $P(\\text{tentativas} \\le 2) = F(2)$.</p>"
        ),
        "language": "math",
        "code": """Distribuição de X (tentativas até cache hit):
  x_i :   1      2      3
  p   :  0,50   0,35   0,15

Construção da FDA F(x) = P(X ≤ x) para todo x ∈ ℝ:
  x < 1      ⇒ F(x) = 0,00
  1 ≤ x < 2  ⇒ F(x) = 0,50
  2 ≤ x < 3  ⇒ F(x) = 0,50 + 0,35 = 0,85
  x ≥ 3      ⇒ F(x) = 0,85 + 0,15 = 1,00

Consultas a partir de F(x):
  1) P(X ≤ 2,7) = F(2,7) = 0,85  (constante no degrau [2, 3))
  2) P(X < 2)   = F(1)   = 0,50  (cuidado: < 2 exclui x = 2!)
  3) p(2)       = F(2) - F(2⁻) = 0,85 - 0,50 = 0,35
  4) P(1 < X ≤ 3) = F(3) - F(1) = 1,00 - 0,50 = 0,50""",
        "logicSteps": [
            "Ordene os valores do suporte $x_1 < x_2 < \\dots < x_k$ e acumule $F(x_j) = \\sum_{i=1}^j p(x_i)$.",
            "Lembre-se de que $F(x)$ é definida em toda a reta real $\\mathbb{R}$, mantendo o valor acumulado no intervalo $[x_j, x_{j+1})$.",
            "Para $P(X < x_j)$, use o degrau anterior $F(x_{j-1})$ (ou $F(x_j^-)$), pois em VADs $P(X = x_j) > 0$."
        ],
        "pitfall": (
            "Tratar $P(X < b)$ como igual a $F(b) = P(X \\le b)$! Em variáveis contínuas a igualdade vale porque $P(X=b)=0$, "
            "mas em variáveis <strong>discretas</strong> $P(X < b) = F(b) - p(b)$, ou seja, o ponto $b$ precisa ser excluído quando a desigualdade é estrita."
        ),
        "memoryDiagram": {
            "caption": "Degraus da FDA F(x) para X ∈ {1, 2, 3} com saltos p = (0,50; 0,35; 0,15).",
            "cells": [
                {"idx": 0, "addr": "x < 1", "val": "F(x) = 0,00", "tag": "Antes do 1º salto"},
                {"idx": 1, "addr": "1 ≤ x < 2", "val": "F(x) = 0,50", "tag": "Salto +0,50 em x=1"},
                {"idx": 2, "addr": "2 ≤ x < 3", "val": "F(x) = 0,85", "tag": "Salto +0,35 em x=2"},
                {"idx": 3, "addr": "x ≥ 3", "val": "F(x) = 1,00", "tag": "Salto +0,15 em x=3"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-3",
                "tabLabel": "Degraus da FDA",
                "badge": "FDA • Acumulada",
                "title": "Construção e leitura dos degraus de F(x)",
                "desc": "Veja F(x) subindo em saltos e como extrair p(2) e P(X < 2).",
                "kind": "1d",
                "codeLines": [
                    "F = 0.00 para x < 1",
                    "x=1: F(1) = 0.00 + p(1) = 0.50",
                    "x=2: F(2) = 0.50 + p(2) = 0.85",
                    "x=3: F(3) = 0.85 + p(3) = 1.00"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"F(0.9)": "0.00"},
                        "note": "Para qualquer x < 1, nenhum valor do suporte foi atingido: F(x) = 0.",
                        "cells": [
                            {"idx": 0, "addr": "x<1", "label": "F", "val": "0.00", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "[1,2)", "label": "F", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "[2,3)", "label": "F", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "[3,∞)", "label": "F", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"salto": "+0.50", "F(1)": "0.50"},
                        "note": "Em x = 1 há um salto de +0,50; F vale 0,50 em todo [1, 2).",
                        "cells": [
                            {"idx": 0, "addr": "x<1", "label": "F", "val": "0.00", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "[1,2)", "label": "F", "val": "0.50", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "[2,3)", "label": "F", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "[3,∞)", "label": "F", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"salto": "+0.35", "F(2)": "0.85", "P(X<2)": "0.50"},
                        "note": "Em x = 2 salta para 0,85; note que F(2) - F(2⁻) = 0,85 - 0,50 = 0,35.",
                        "cells": [
                            {"idx": 0, "addr": "x<1", "label": "F", "val": "0.00", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "[1,2)", "label": "F", "val": "0.50", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "[2,3)", "label": "F", "val": "0.85", "active": True, "ptrs": []},
                            {"idx": 3, "addr": "[3,∞)", "label": "F", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"salto": "+0.15", "F(3)": "1.00"},
                        "note": "Em x = 3 atinge o patamar final 1,00 para todo x ≥ 3.",
                        "cells": [
                            {"idx": 0, "addr": "x<1", "label": "F", "val": "0.00", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "[1,2)", "label": "F", "val": "0.50", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "[2,3)", "label": "F", "val": "0.85", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "[3,∞)", "label": "F", "val": "1.00", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-3-4",
        "num": "3.4",
        "title": "Esperança Matemática E(X) e Propriedades Lineares",
        "pdfRef": "BM6 Cap. 6 (6.3–6.4, pp. 135–138); FM6 (Esperança Matemática)",
        "summary": "Calcule o valor esperado $E(X) = \\sum x_i p(x_i)$, o teorema do estatístico inconsciente $E[g(X)]$ e a linearidade da esperança.",
        "conceptHtml": (
            "<p>A <strong>esperança matemática</strong> (ou valor esperado / média populacional $\\mu_X$) de uma VAD $X$ é a média ponderada de seus valores possíveis pelas respectivas probabilidades:</p>"
            "$$\\mu = E(X) = \\sum_{x_i \\in \\mathcal{S}_X} x_i \\, p(x_i)$$"
            "<p><strong>Esperança de uma função $g(X)$:</strong> Sem precisar encontrar a distribuição de $Y = g(X)$, calculamos diretamente (Lei do Estatístico Inconsciente / LOTUS):</p>"
            "$$E[g(X)] = \\sum_{x_i \\in \\mathcal{S}_X} g(x_i)\\, p(x_i)$$"
            "<p><strong>Propriedades fundamentais:</strong> (1) $E(c) = c$ para constante $c$; (2) $E(aX + b) = a\\,E(X) + b$; (3) $E(X + Y) = E(X) + E(Y)$ <em>sempre</em>, mesmo sem independência.</p>"
            "<p><strong>Analogia:</strong> $E(X)$ é o centro de gravidade de uma barra com massas $p(x_i)$ penduradas nas posições $x_i$.</p>"
            "<p><strong>Ponte com ADS:</strong> Em análise de algoritmos (ex.: QuickSort ou tabelas hash), o custo esperado de uma operação é $E[T(X)] = \\sum t(x_i) p(x_i)$.</p>"
        ),
        "language": "math",
        "code": """Exemplo: Custo de execução de uma query (ms) conforme plano escolhido:
  x_i (ms) :  10     30     80
  p(x_i)   : 0,60   0,30   0,10

1) Cálculo de E(X):
  E(X) = 10·(0,60) + 30·(0,30) + 80·(0,10)
       = 6,0 + 9,0 + 8,0 = 23,0 ms
  (Note: 23 ms não pertence ao suporte {10, 30, 80}, o que é totalmente normal!)

2) Cálculo de E(X²) via E[g(X)] com g(x) = x²:
  E(X²) = 10²·(0,60) + 30²·(0,30) + 80²·(0,10)
        = 100·(0,60) + 900·(0,30) + 6400·(0,10)
        = 60 + 270 + 640 = 970 ms²""",
        "logicSteps": [
            "Multiplique cada valor do suporte $x_i$ pela sua probabilidade $p(x_i)$ e some todos os produtos.",
            "Para $E(X^2)$ ou qualquer $E[g(X)]$, aplique $g(x_i)$ antes de ponderar por $p(x_i)$.",
            "Use a linearidade $E(aX + b) = a E(X) + b$ para evitar recalcular somatórios após escalas ou deslocamentos."
        ],
        "pitfall": (
            "Achar que $E(X)$ precisa ser um valor inteiro ou pertencente ao suporte de $X$, ou escrever $E(X^2) = [E(X)]^2$: "
            "em geral $E(X^2) \\neq [E(X)]^2$ (a diferença entre eles é exatamente a variância $\\text{Var}(X) \\ge 0$!)."
        ),
        "memoryDiagram": {
            "caption": "Contribuições x_i·p(x_i) para o centro de massa E(X) = 23,0 ms.",
            "cells": [
                {"idx": 0, "addr": "x=10", "val": "6,0", "tag": "10 × 0,60"},
                {"idx": 1, "addr": "x=30", "val": "9,0", "tag": "30 × 0,30"},
                {"idx": 2, "addr": "x=80", "val": "8,0", "tag": "80 × 0,10"},
                {"idx": 3, "addr": "Soma", "val": "23,0 ms", "tag": "E(X)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-4",
                "tabLabel": "Cálculo de E(X) e E(X²)",
                "badge": "Esperança • LOTUS",
                "title": "Acumulação ponderada de E(X) e E(X²)",
                "desc": "Acompanhe termo a termo a soma ponderada da média e do segundo momento.",
                "kind": "1d",
                "codeLines": [
                    "ex = 0; ex2 = 0",
                    "i=0 (x=10, p=0.6): ex += 6, ex2 += 60",
                    "i=1 (x=30, p=0.3): ex += 9, ex2 += 270",
                    "i=2 (x=80, p=0.1): ex += 8, ex2 += 640"
                ],
                "steps": [
                    {
                        "line": 1,
                        "vars": {"x": "10", "p": "0.60", "E(X)": "6.0", "E(X2)": "60.0"},
                        "note": "Termo x=10 contribui com 10×0,6 = 6 para E(X) e 100×0,6 = 60 para E(X²).",
                        "cells": [
                            {"idx": 0, "addr": "E(X)", "label": "parcial", "val": "6.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "E(X²)", "label": "parcial", "val": "60.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"x": "30", "p": "0.30", "E(X)": "15.0", "E(X2)": "330.0"},
                        "note": "Soma 30×0,3 = 9 a E(X) e 900×0,3 = 270 a E(X²).",
                        "cells": [
                            {"idx": 0, "addr": "E(X)", "label": "parcial", "val": "15.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "E(X²)", "label": "parcial", "val": "330.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"x": "80", "p": "0.10", "E(X)": "23.0", "E(X2)": "970.0"},
                        "note": "Soma 80×0,1 = 8 e 6400×0,1 = 640. Totais: E(X) = 23,0 e E(X²) = 970,0.",
                        "cells": [
                            {"idx": 0, "addr": "E(X)", "label": "final", "val": "23.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "E(X²)", "label": "final", "val": "970.0", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-3-5",
        "num": "3.5",
        "title": "Variância Var(X) = E(X²) − [E(X)]² e Desvio-Padrão",
        "pdfRef": "BM6 Cap. 6 (6.3–6.4, pp. 135–138)",
        "summary": "Meça a dispersão teórica de uma VAD com $\\text{Var}(X) = E[(X-\\mu)^2] = E(X^2) - [E(X)]^2$ e o desvio-padrão $\\sigma_X = \\sqrt{\\text{Var}(X)}$.",
        "conceptHtml": (
            "<p>Duas distribuições podem ter a mesma esperança $E(X)$ e comportamentos muito diferentes de risco ou estabilidade. "
            "A <strong>variância</strong> de $X$ mede o desvio quadrático esperado em torno da média $\\mu = E(X)$:</p>"
            "$$\\sigma^2 = \\text{Var}(X) = E[(X - \\mu)^2] = \\sum_{x_i \\in \\mathcal{S}_X} (x_i - \\mu)^2 \\, p(x_i)$$"
            "<p>Na prática, a <strong>fórmula computacional (atalho)</strong> é mais rápida e evita erros de arredondamento quando $\\mu$ é decimal:</p>"
            "$$\\text{Var}(X) = E(X^2) - [E(X)]^2$$"
            "<p>O <strong>desvio-padrão</strong> $\\sigma_X = \\sqrt{\\text{Var}(X)}$ retorna à mesma unidade original de $X$ (ex.: ms, pacotes, erros).</p>"
            "<p><strong>Ponte com ADS:</strong> Um balanceador com média de 20 ms e $\\sigma = 2\\text{ ms}$ é previsível; outro com média 20 ms e $\\sigma = 40\\text{ ms}$ viola SLAs de cauda constantemente.</p>"
        ),
        "language": "math",
        "code": """Exemplo: X = número de retries em chamadas RPC
  x_i :   0      1      2
  p   :  0,20   0,50   0,30

Passo 1 — Esperança E(X):
  E(X) = 0·(0,2) + 1·(0,5) + 2·(0,3) = 0 + 0,5 + 0,6 = 1,1

Passo 2 — Segundo momento E(X²):
  E(X²) = 0²·(0,2) + 1²·(0,5) + 2²·(0,3) = 0 + 0,5 + 1,2 = 1,7

Passo 3 — Variância pela fórmula atalho:
  Var(X) = E(X²) - [E(X)]²
         = 1,7 - (1,1)²
         = 1,7 - 1,21 = 0,49

Passo 4 — Desvio-padrão:
  σ_X = √0,49 = 0,70 retries""",
        "logicSteps": [
            "Calcule $E(X) = \\sum x_i p(x_i)$ e $E(X^2) = \\sum x_i^2 p(x_i)$.",
            "Subtraia o quadrado da média: $\\text{Var}(X) = E(X^2) - [E(X)]^2$ (o resultado nunca pode ser negativo!).",
            "Extraia a raiz quadrada positiva $\\sigma_X = \\sqrt{\\text{Var}(X)}$ para interpretar a dispersão na escala original."
        ],
        "pitfall": (
            "Calcular $E(X^2) - E(X)$ esquecendo de elevar $E(X)$ ao quadrado, ou obter variância negativa por erro algébrico. "
            "Como $\\text{Var}(X) = E[(X-\\mu)^2] \\ge 0$, sempre vale $E(X^2) \\ge [E(X)]^2$."
        ),
        "memoryDiagram": {
            "caption": "Decomposição de Var(X) = E(X²) − [E(X)]² para X ∈ {0, 1, 2}.",
            "cells": [
                {"idx": 0, "addr": "E(X)", "val": "1,10", "tag": "Média teórica"},
                {"idx": 1, "addr": "E(X²)", "val": "1,70", "tag": "Segundo momento"},
                {"idx": 2, "addr": "Var(X)", "val": "0,49", "tag": "1,70 − 1,21"},
                {"idx": 3, "addr": "σ_X", "val": "0,70", "tag": "√0,49"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-5",
                "tabLabel": "Atalho da Variância",
                "badge": "Variância • σ²",
                "title": "Execução de Var(X) = E(X²) − [E(X)]²",
                "desc": "Acompanhe os quatro passos numéricos até o desvio-padrão σ = 0,70.",
                "kind": "1d",
                "codeLines": [
                    "E(X) = 0*0.2 + 1*0.5 + 2*0.3 = 1.1",
                    "E(X^2) = 0*0.2 + 1*0.5 + 4*0.3 = 1.7",
                    "Var(X) = 1.7 - (1.1)^2 = 0.49",
                    "DP(X) = sqrt(0.49) = 0.70"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"E(X)": "1.1"},
                        "note": "Calcula a média ponderada E(X) = 1,1.",
                        "cells": [
                            {"idx": 0, "addr": "E(X)", "label": "μ", "val": "1.1", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "E(X²)", "label": "2º mom", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Var(X)", "label": "σ²", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"E(X)": "1.1", "E(X2)": "1.7"},
                        "note": "Eleva cada x_i ao quadrado antes de ponderar: E(X²) = 1,7.",
                        "cells": [
                            {"idx": 0, "addr": "E(X)", "label": "μ", "val": "1.1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "E(X²)", "label": "2º mom", "val": "1.7", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "Var(X)", "label": "σ²", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"[E(X)]^2": "1.21", "Var(X)": "0.49"},
                        "note": "Subtrai 1,1² = 1,21 de 1,70 obtendo Var(X) = 0,49 (positivo!).",
                        "cells": [
                            {"idx": 0, "addr": "E(X)", "label": "μ", "val": "1.1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "E(X²)", "label": "2º mom", "val": "1.7", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Var(X)", "label": "σ²", "val": "0.49", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"Var(X)": "0.49", "sigma": "0.70"},
                        "note": "Extrai a raiz quadrada: desvio-padrão σ_X = 0,70.",
                        "cells": [
                            {"idx": 0, "addr": "E(X)", "label": "μ", "val": "1.1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Var(X)", "label": "σ²", "val": "0.49", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "σ_X", "label": "DP", "val": "0.70", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-3-6",
        "num": "3.6",
        "title": "Transformações Y = aX + b e Soma de Variáveis",
        "pdfRef": "BM6 Cap. 6 (6.4, pp. 137–138); Cap. 8 (8.3–8.4, pp. 209–219)",
        "summary": "Domine as regras de esperança e variância sob transformações afins $Y = aX + b$ e combinações $X \\pm Y$ com e sem independência.",
        "conceptHtml": (
            "<p>Em modelagem, frequentemente transformamos unidades ou somamos custos de múltiplos componentes. Seja $Y = aX + b$ com constantes $a, b \\in \\mathbb{R}$:</p>"
            "$$E(aX + b) = a\\,E(X) + b \\qquad \\text{Var}(aX + b) = a^2\\,\\text{Var}(X) \\qquad \\sigma_{aX+b} = |a|\\,\\sigma_X$$"
            "<p>Observe por que $+b$ desaparece na variância: somar uma constante desloca todos os valores igualmente, sem alterar as distâncias entre eles e a média.</p>"
            "<p><strong>Combinação de duas variáveis $X$ e $Y$:</strong></p>"
            "<ul>"
            "<li><strong>Esperança (sempre válida):</strong> $E(X \\pm Y) = E(X) \\pm E(Y)$.</li>"
            "<li><strong>Variância geral:</strong> $\\text{Var}(X \\pm Y) = \\text{Var}(X) + \\text{Var}(Y) \\pm 2\\,\\text{Cov}(X,Y)$.</li>"
            "<li><strong>Se $X$ e $Y$ são independentes</strong> ($\\text{Cov}(X,Y) = 0$): $\\text{Var}(X + Y) = \\text{Var}(X - Y) = \\text{Var}(X) + \\text{Var}(Y)$!</li>"
            "</ul>"
            "<p><strong>Ponte com ADS:</strong> Se o custo de nuvem é $C = 50X + 200$ (taxa fixa + variável), $E(C) = 50 E(X) + 200$, mas $\\sigma_C = 50\\sigma_X$.</p>"
        ),
        "language": "math",
        "code": """Dados: E(X) = 10, Var(X) = 4 (σ_X = 2)
       E(Y) = 6,  Var(Y) = 9 (σ_Y = 3), com X e Y independentes.

1) Transformação linear W = -2X + 15:
   E(W)   = -2·E(X) + 15 = -2(10) + 15 = -5
   Var(W) = (-2)²·Var(X) = 4 · 4 = 16  (note: +15 não entra!)
   σ_W    = |-2|·σ_X = 2 · 2 = 4

2) Diferença D = X - Y (X e Y independentes):
   E(X - Y)   = E(X) - E(Y) = 10 - 6 = 4
   Var(X - Y) = Var(X) + Var(Y) = 4 + 9 = 13  (variâncias SOMAM na diferença!)
   σ_{X-Y}    = √13 ≈ 3,6056""",
        "logicSteps": [
            "Na esperança de $aX + b$, aplique ambos os termos $a$ e $b$: $E(aX+b) = aE(X)+b$.",
            "Na variância de $aX + b$, descarte $+b$ e eleve $a$ ao quadrado: $\\text{Var}(aX+b) = a^2\\text{Var}(X)$.",
            "Para variáveis independentes, tanto na soma $X+Y$ quanto na diferença $X-Y$, as variâncias se <strong>somam</strong>: $\\text{Var}(X) + \\text{Var}(Y)$."
        ],
        "pitfall": (
            "Subtrair variâncias em $\\text{Var}(X - Y)$ achando que vale $\\text{Var}(X) - \\text{Var}(Y)$! "
            "Na verdade, $\\text{Var}(X - Y) = \\text{Var}(X + (-1)Y) = \\text{Var}(X) + (-1)^2\\text{Var}(Y) = \\text{Var}(X) + \\text{Var}(Y)$ para $X, Y$ independentes."
        ),
        "memoryDiagram": {
            "caption": "Efeito dos parâmetros a, b e independência sobre Média e Variância.",
            "cells": [
                {"idx": 0, "addr": "E(aX + b)", "val": "a·E(X) + b", "tag": "Escala e translação"},
                {"idx": 1, "addr": "Var(aX + b)", "val": "a²·Var(X)", "tag": "b é ignorado"},
                {"idx": 2, "addr": "Var(X - Y) ind.", "val": "Var(X) + Var(Y)", "tag": "(-1)² = +1"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-6",
                "tabLabel": "Transformação & Soma",
                "badge": "Propriedades • Linear",
                "title": "Calculando W = -2X + 15 e D = X − Y",
                "desc": "Observe como -2 vira +4 na variância e como Var(X-Y) soma as variâncias.",
                "kind": "1d",
                "codeLines": [
                    "X: E=10, Var=4 | Y: E=6, Var=9 (indep.)",
                    "W = -2X + 15 -> E(W) = -5",
                    "Var(W) = (-2)^2 * 4 = 16",
                    "D = X - Y -> E(D)=4, Var(D)=4+9=13"
                ],
                "steps": [
                    {
                        "line": 1,
                        "vars": {"a": "-2", "b": "15", "E(W)": "-5"},
                        "note": "E(-2X + 15) = -2(10) + 15 = -5.",
                        "cells": [
                            {"idx": 0, "addr": "E(W)", "label": "média W", "val": "-5", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Var(W)", "label": "var W", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Var(D)", "label": "var X-Y", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"a^2": "4", "Var(W)": "16", "DP(W)": "4"},
                        "note": "Translação +15 não altera dispersão; (-2)² × 4 = 16.",
                        "cells": [
                            {"idx": 0, "addr": "E(W)", "label": "média W", "val": "-5", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Var(W)", "label": "var W", "val": "16", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "Var(D)", "label": "var X-Y", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"E(X-Y)": "4", "Var(X-Y)": "13"},
                        "note": "Na diferença independente, E(X-Y) = 4 e Var(X-Y) = 4 + 9 = 13.",
                        "cells": [
                            {"idx": 0, "addr": "E(W)", "label": "média W", "val": "-5", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Var(W)", "label": "var W", "val": "16", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Var(D)", "label": "var X-Y", "val": "13", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-3-7",
        "num": "3.7",
        "title": "Modelo Uniforme Discreto",
        "pdfRef": "BM6 Cap. 6 (6.6.1, pp. 140–141)",
        "summary": "Modele situações equiprováveis finitas $X \\sim U_d(\\{1, \\dots, n\\})$ com $p(x_i) = 1/k$, esperança $(n+1)/2$ e variância $(n^2-1)/12$.",
        "conceptHtml": (
            "<p>Uma VAD $X$ segue o modelo <strong>Uniforme Discreto</strong> em um conjunto finito de $k$ valores $\\{x_1, x_2, \\dots, x_k\\}$ quando todos os valores têm exatamente a mesma probabilidade:</p>"
            "$$p(x_i) = \\frac{1}{k}, \\quad i = 1, 2, \\dots, k$$"
            "<p>No caso padrão dos inteiros consecutivos $\\{1, 2, \\dots, n\\}$ (como um dado justo de $n$ faces ou sorteio de índice $\\{1, \\dots, n\\}$), as fórmulas fechadas são:</p>"
            "$$E(X) = \\frac{n + 1}{2} \\qquad \\text{Var}(X) = \\frac{n^2 - 1}{12}$$"
            "<p>Se os inteiros começam em $a$ e vão até $b$ (total de $n = b - a + 1$ valores), basta transladar a média: $E(X) = \\frac{a+b}{2}$ e $\\text{Var}(X) = \\frac{(b-a+1)^2 - 1}{12}$.</p>"
            "<p><strong>Ponte com ADS:</strong> Geradores pseudoaleatórios <code>randInt(0, M-1)</code>, distribuição de chaves em $M$ partições (<em>hash buckets</em>) sem colisão tendenciosa e seleção aleatória de <em>replicas</em> usam o modelo Uniforme Discreto.</p>"
        ),
        "language": "math",
        "code": """Exemplo: Balanceador sorteia uniformemente um servidor entre IDs {1, 2, ..., 6}
Modelo: X ~ Uniforme Discreta({1, 2, 3, 4, 5, 6}), n = 6

1) Função de probabilidade:
   p(k) = 1/6 para k ∈ {1, 2, 3, 4, 5, 6}

2) Esperança E(X):
   E(X) = (n + 1) / 2 = (6 + 1) / 2 = 3,5

3) Variância Var(X) e desvio-padrão:
   Var(X) = (n² - 1) / 12 = (36 - 1) / 12 = 35 / 12 ≈ 2,9167
   σ_X    = √(35/12) ≈ 1,7078

4) Se fosse {0, 1, ..., 5} (deslocado por b = -1):
   E(Y) = E(X - 1) = 3,5 - 1 = 2,5  |  Var(Y) = Var(X) = 35/12 (inalterada!)""",
        "logicSteps": [
            "Conte quantos valores distintos $k$ existem no suporte (para $a$ até $b$ inclusive, $k = b - a + 1$).",
            "Atribua massa uniforme $p(x_i) = 1/k$ a cada ponto.",
            "Para inteiros consecutivos, aplique $E(X) = \\frac{\\text{mín} + \\text{máx}}{2}$ e $\\text{Var}(X) = \\frac{k^2 - 1}{12}$."
        ],
        "pitfall": (
            "Usar $n = b - a$ em vez de $k = b - a + 1$ ao contar inteiros de $a$ até $b$ (por exemplo, de $0$ a $9$ existem $10$ dígitos, não $9$), "
            "ou confundir com a Uniforme Contínua cuja variância é $(b-a)^2/12$."
        ),
        "memoryDiagram": {
            "caption": "Uniforme Discreta em {1, 2, ..., 6}: todas as massas valem 1/6.",
            "cells": [
                {"idx": 0, "addr": "p(x_i)", "val": "1/6 ≈ 0,1667", "tag": "Igual para 1..6"},
                {"idx": 1, "addr": "E(X)", "val": "3,50", "tag": "(6 + 1) / 2"},
                {"idx": 2, "addr": "Var(X)", "val": "35/12 ≈ 2,9167", "tag": "(6² − 1) / 12"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-7",
                "tabLabel": "Uniforme {1..6}",
                "badge": "Uniforme Discreta",
                "title": "Fórmulas fechadas para U_d({1, ..., n})",
                "desc": "Acompanhe o cálculo de p(x), E(X) e Var(X) para n = 6 servidores.",
                "kind": "1d",
                "codeLines": [
                    "n = 6 -> p(k) = 1/6 para k = 1..6",
                    "E(X) = (6 + 1) / 2 = 3.5",
                    "Var(X) = (6^2 - 1) / 12 = 35/12"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "6", "p(k)": "1/6"},
                        "note": "Cada um dos 6 IDs tem a mesma massa 1/6.",
                        "cells": [
                            {"idx": 0, "addr": "p(k)", "label": "massa", "val": "0.1667", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "E(X)", "label": "média", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Var(X)", "label": "var", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"E(X)": "3.5"},
                        "note": "Ponto médio entre 1 e 6: (1 + 6) / 2 = 3,5.",
                        "cells": [
                            {"idx": 0, "addr": "p(k)", "label": "massa", "val": "0.1667", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "E(X)", "label": "média", "val": "3.50", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "Var(X)", "label": "var", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Var(X)": "2.9167", "DP": "1.7078"},
                        "note": "Variância fechada (36 - 1)/12 = 35/12 ≈ 2,9167.",
                        "cells": [
                            {"idx": 0, "addr": "p(k)", "label": "massa", "val": "0.1667", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "E(X)", "label": "média", "val": "3.50", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Var(X)", "label": "var", "val": "2.9167", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-3-8",
        "num": "3.8",
        "title": "Ensaio e Distribuição de Bernoulli(p)",
        "pdfRef": "BM6 Cap. 6 (6.6.2, pp. 142–143)",
        "summary": "Entenda a variável indicadora $X \\sim \\text{Bernoulli}(p)$ com suporte $\\{0, 1\\}$, esperança $p$ e variância máxima em $p = 0{,}5$.",
        "conceptHtml": (
            "<p>Um <strong>ensaio de Bernoulli</strong> é um experimento único com apenas dois resultados possíveis: <em>sucesso</em> ($X = 1$, com probabilidade $p$) e <em>fracasso</em> ($X = 0$, com probabilidade $q = 1 - p$):</p>"
            "$$p(x) = p^x (1 - p)^{1 - x}, \\quad x \\in \\{0, 1\\}$$"
            "<p>Sua esperança e variância são imediatas (pois $0^2 = 0$ e $1^2 = 1$, logo $E(X^2) = E(X) = p$):</p>"
            "$$E(X) = p \\qquad \\text{Var}(X) = E(X^2) - [E(X)]^2 = p - p^2 = p(1 - p)$$"
            "<p><strong>Analogia:</strong> É a moeda viciada (ou o bit aleatório <code>0/1</code>) que serve de tijolo básico para construir a Binomial e a Geométrica.</p>"
            "<p><strong>Ponte com ADS:</strong> Uma única requisição resulta em cache hit ($1$) ou miss ($0$); um pacote chega íntegro ($1$) ou corrompido ($0$); uma variável booleana indicadora $\\mathbb{I}_A$ sempre segue Bernoulli$(P(A))$.</p>"
        ),
        "language": "math",
        "code": """Exemplo: Bit indicador X de entrega bem-sucedida de pacote UDP (p = 0,80)
Modelo: X ~ Bernoulli(p = 0,80)

1) Função de probabilidade:
   P(X = 1) = 0,80  (sucesso)
   P(X = 0) = 0,20  (fracasso: 1 - p)

2) Esperança e Variância:
   E(X)   = p = 0,80
   E(X²)  = 0²·(0,20) + 1²·(0,80) = 0,80 = p
   Var(X) = p(1 - p) = 0,80 · 0,20 = 0,16
   σ_X    = √0,16 = 0,40

Observação: Var(X) = p(1-p) atinge seu máximo (= 0,25) quando p = 0,50 (incerteza máxima).""",
        "logicSteps": [
            "Codifique o evento de interesse como $1$ (sucesso, prob. $p$) e o complementar como $0$ (fracasso, prob. $1-p$).",
            "Como $X \\in \\{0, 1\\}$, temos $X^2 = X$, o que simplifica $E(X) = p$ e $\\text{Var}(X) = p(1-p)$.",
            "Para somar $n$ ensaios independentes de mesmo $p$, lembre que $S_n = X_1 + \\dots + X_n$ gera a Binomial($n, p$)."
        ],
        "pitfall": (
            "Achar que \"sucesso\" na Bernoulli/Binomial precisa ser algo positivo na vida real! "
            "Se o problema pergunta sobre o número de <em>falhas</em> ou <em>pacotes perdidos</em>, defina $X = 1$ para falha e use $p = P(\\text{falha})$."
        ),
        "memoryDiagram": {
            "caption": "Distribuição Bernoulli(p = 0,80): dois estados {0, 1} e variância p(1−p).",
            "cells": [
                {"idx": 0, "addr": "X = 0", "val": "1 − p = 0,20", "tag": "Fracasso"},
                {"idx": 1, "addr": "X = 1", "val": "p = 0,80", "tag": "Sucesso"},
                {"idx": 2, "addr": "E(X) / Var(X)", "val": "0,80 / 0,16", "tag": "p e p(1−p)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-8",
                "tabLabel": "Bernoulli(0.8)",
                "badge": "Bernoulli(p)",
                "title": "Momentos da variável indicadora X ~ Bernoulli(0,80)",
                "desc": "Veja por que E(X²) coincide com E(X) = p na Bernoulli.",
                "kind": "1d",
                "codeLines": [
                    "p = 0.80, q = 1 - p = 0.20",
                    "E(X) = 0*0.20 + 1*0.80 = 0.80",
                    "Var(X) = p*(1-p) = 0.80 * 0.20 = 0.16"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p": "0.80", "1-p": "0.20"},
                        "note": "Define sucesso (X=1) com p=0,80 e fracasso (X=0) com q=0,20.",
                        "cells": [
                            {"idx": 0, "addr": "X=0", "label": "q", "val": "0.20", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "X=1", "label": "p", "val": "0.80", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"E(X)": "0.80", "E(X2)": "0.80"},
                        "note": "Como 0²=0 e 1²=1, tanto E(X) quanto E(X²) valem exatamente p = 0,80.",
                        "cells": [
                            {"idx": 0, "addr": "E(X)", "label": "μ", "val": "0.80", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "E(X²)", "label": "2º mom", "val": "0.80", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Var(X)": "0.16", "sigma": "0.40"},
                        "note": "Var(X) = 0,80 - 0,80² = 0,80·0,20 = 0,16; σ = 0,40.",
                        "cells": [
                            {"idx": 0, "addr": "Var(X)", "label": "p(1-p)", "val": "0.16", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "σ_X", "label": "√Var", "val": "0.40", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-3-9",
        "num": "3.9",
        "title": "Distribuição Binomial(n, p): Fórmula, Média e Variância",
        "pdfRef": "BM6 Cap. 6 (6.6.3, pp. 143–146)",
        "summary": "Modele a contagem de sucessos em $n$ ensaios de Bernoulli independentes via $X \\sim \\text{Bin}(n, p)$, $E(X) = np$ e $\\text{Var}(X) = np(1-p)$.",
        "conceptHtml": (
            "<p>Se $X_1, X_2, \\dots, X_n$ são $n$ ensaios de Bernoulli($p$) <strong>independentes</strong>, a soma $X = X_1 + \\dots + X_n$ conta o número total de sucessos e segue a <strong>Distribuição Binomial</strong>, $X \\sim \\text{Bin}(n, p)$.</p>"
            "$$P(X = k) = \\binom{n}{k} p^k (1 - p)^{n - k}, \\quad k \\in \\{0, 1, \\dots, n\\}$$"
            "<p>Pela linearidade da esperança e independência na variância da soma:</p>"
            "$$E(X) = n p \\qquad \\text{Var}(X) = n p (1 - p) \\qquad \\sigma_X = \\sqrt{n p (1 - p)}$$"
            "<p><strong>Critérios BINS para identificar a Binomial:</strong> (1) <strong>B</strong>inário (sucesso/fracasso); (2) <strong>I</strong>ndependente (com reposição ou população grande); (3) <strong>N</strong>úmero $n$ fixo de ensaios; (4) probabilidade <strong>S</strong>empre constante igual a $p$.</p>"
            "<p><strong>Ponte com ADS:</strong> Em um lote de $n$ pacotes independentes transmitidos com taxa de perda $p$, o total de pacotes corrompidos segue $\\text{Bin}(n, p)$.</p>"
        ),
        "language": "math",
        "code": """Exemplo: 5 requisições independentes a uma API, cada uma com prob. p = 0,20 de timeout.
Modelo: X ~ Bin(n = 5, p = 0,20)

1) Probabilidade de exatamente k = 2 timeouts:
   P(X = 2) = C(5, 2) · (0,20)² · (0,80)³
   C(5, 2)  = 5! / (2! · 3!) = 10
   (0,20)²  = 0,04
   (0,80)³  = 0,512
   P(X = 2) = 10 · 0,04 · 0,512 = 0,2048  (20,48%)

2) Média, Variância e Desvio-Padrão:
   E(X)   = n·p = 5 · 0,20 = 1,00 timeout esperado
   Var(X) = n·p·(1-p) = 5 · 0,20 · 0,80 = 0,80
   σ_X    = √0,80 ≈ 0,8944""",
        "logicSteps": [
            "Confirme as 4 condições BINS: ensaios binários, independentes, número fixo $n$ e $p$ constante.",
            "Conte quantas sequências têm $k$ sucessos via coeficiente binomial $\\binom{n}{k} = \\frac{n!}{k!(n-k)!}$.",
            "Multiplique $\\binom{n}{k}$ por $p^k (1-p)^{n-k}$ e use $E(X)=np$, $\\text{Var}(X)=np(1-p)$."
        ],
        "pitfall": (
            "Esquecer o fator combinatório $\\binom{n}{k}$ na frente de $p^k (1-p)^{n-k}$: sem $\\binom{n}{k}$, você calcula a probabilidade de <em>uma única ordem específica</em> (ex.: SSFFF), "
            "não de qualquer ordem com $k$ sucessos!"
        ),
        "memoryDiagram": {
            "caption": "Componentes da fórmula Binomial(n=5, p=0,20) para k=2.",
            "cells": [
                {"idx": 0, "addr": "C(5, 2)", "val": "10 sequências", "tag": "Combinações possíveis"},
                {"idx": 1, "addr": "p² · (1−p)³", "val": "0,02048", "tag": "Prob. de cada sequência"},
                {"idx": 2, "addr": "P(X = 2)", "val": "0,2048", "tag": "10 × 0,02048"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-9",
                "tabLabel": "Binomial(5, 0.2)",
                "badge": "Binomial • FMP",
                "title": "Avaliação passo a passo de P(X = 2) na Bin(5; 0,2)",
                "desc": "Separe o coeficiente binomial da potência de sucessos e fracassos.",
                "kind": "1d",
                "codeLines": [
                    "comb = C(5, 2) = 10",
                    "p_sucessos = 0.20^2 = 0.04",
                    "q_fracassos = 0.80^3 = 0.512",
                    "P(X=2) = 10 * 0.04 * 0.512 = 0.2048"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "5", "k": "2", "C(5,2)": "10"},
                        "note": "Há 10 maneiras de posicionar 2 timeouts entre 5 requisições.",
                        "cells": [
                            {"idx": 0, "addr": "C(5,2)", "label": "ordens", "val": "10", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "p^k", "label": "0.2²", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "q^(n-k)", "label": "0.8³", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p^2": "0.04"},
                        "note": "Probabilidade dos 2 timeouts: 0,20² = 0,04.",
                        "cells": [
                            {"idx": 0, "addr": "C(5,2)", "label": "ordens", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "p^k", "label": "0.2²", "val": "0.04", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "q^(n-k)", "label": "0.8³", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"q^3": "0.512"},
                        "note": "Probabilidade das 3 requisições normais: 0,80³ = 0,512.",
                        "cells": [
                            {"idx": 0, "addr": "C(5,2)", "label": "ordens", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "p^k", "label": "0.2²", "val": "0.04", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "q^(n-k)", "label": "0.8³", "val": "0.512", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"P(X=2)": "0.2048", "E(X)": "1.0", "Var(X)": "0.80"},
                        "note": "Multiplica tudo: 10 × 0,04 × 0,512 = 0,2048 (20,48%).",
                        "cells": [
                            {"idx": 0, "addr": "P(X=2)", "label": "FMP", "val": "0.2048", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "E(X)", "label": "np", "val": "1.00", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Var(X)", "label": "npq", "val": "0.80", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-3-10",
        "num": "3.10",
        "title": "Casos Práticos da Binomial e Probabilidades Acumuladas",
        "pdfRef": "BM6 Cap. 6 (6.6.3, pp. 143–147); FM6 (Distribuição Binomial)",
        "summary": "Resolva intervalos como \"pelo menos 1\", \"no máximo $k$\" e \"mais da metade\" usando complementar, soma acumulada e simetria na Binomial.",
        "conceptHtml": (
            "<p>Em provas e engenharia de confiabilidade, raramente queremos apenas $P(X = k)$; quase sempre calculamos faixas acumuladas:</p>"
            "<ul>"
            "<li><strong>\"Pelo menos 1\" ($X \\ge 1$):</strong> Sempre use o complementar! $P(X \\ge 1) = 1 - P(X = 0) = 1 - (1 - p)^n$.</li>"
            "<li><strong>\"No máximo $k$\" ($X \\le k$):</strong> Soma direta $P(X \\le k) = \\sum_{i=0}^{k} \\binom{n}{i} p^i (1-p)^{n-i}$ (ou complementar \\(1 - P(X > k)\\) se $k > n/2$).</li>"
            "<li><strong>\"Pelo menos $k$\" ($X \\ge k$) vs \"Mais que $k$\" ($X > k$):</strong> Como $X$ é discreta, $P(X > k) = P(X \\ge k+1) = 1 - P(X \\le k)$.</li>"
            "</ul>"
            "<p><strong>Ponte com ADS:</strong> Um cluster com $n = 4$ réplicas independentes (cada uma falha com $p = 0{,}10$) permanece disponível se <em>pelo menos 1</em> réplica estiver ativa: $P(\\text{disponível}) = 1 - P(\\text{todas falham}) = 1 - 0{,}10^4 = 0{,}9999$ (quatro noves!).</p>"
        ),
        "language": "math",
        "code": """Caso 1 — Redundância (pelo menos 1 sucesso em n=4 réplicas, p_falha = 0,10):
  Seja F ~ Bin(4; 0,10) o número de réplicas que falham.
  P(pelo menos 1 falha) = 1 - P(F = 0) = 1 - (0,90)⁴ = 1 - 0,6561 = 0,3439
  P(sistema 100% fora) = P(F = 4) = (0,10)⁴ = 0,0001
  P(sistema no ar)     = 1 - 0,0001 = 0,9999 (99,99%)

Caso 2 — "No máximo 1" em X ~ Bin(n = 6, p = 0,30):
  P(X ≤ 1) = P(X = 0) + P(X = 1)
  P(X = 0) = C(6,0)·(0,30)⁰·(0,70)⁶ = 1 · 0,117649 = 0,117649
  P(X = 1) = C(6,1)·(0,30)¹·(0,70)⁵ = 6 · 0,30 · 0,16807 = 0,302526
  P(X ≤ 1) = 0,117649 + 0,302526 = 0,420175 ≈ 42,02%""",
        "logicSteps": [
            "Traduza palavras-chave com rigor: \"no máximo $k$\" é $\\le k$; \"pelo menos $k$\" é $\\ge k$; \"menos que $k$\" é $\\le k-1$; \"mais que $k$\" é $\\ge k+1$.",
            "Escolha o lado com menos termos para somar: para $P(X \\ge 1)$, sempre faça $P(X \\ge 1) = 1 - P(X = 0)$.",
            "Em problemas de redundância em paralelo, verifique se \"sistema funcionando\" significa $X \\ge 1$ ativo (ou $\\text{falhas} < n$)."
        ],
        "pitfall": (
            "Confundir \"pelo menos 1 falha\" com \"todas falham\", ou errar o complementar de $P(X \\ge 2)$ usando \\(1 - P(X = 0)\\) em vez de \\(1 - [P(X = 0) + P(X = 1)]\\)."
        ),
        "memoryDiagram": {
            "caption": "Partição do suporte de Bin(4; 0,10) e uso do evento complementar.",
            "cells": [
                {"idx": 0, "addr": "F = 0", "val": "0,6561", "tag": "Nenhuma falha"},
                {"idx": 1, "addr": "F ∈ {1,2,3}", "val": "0,3438", "tag": "Falha parcial (no ar)"},
                {"idx": 2, "addr": "F = 4", "val": "0,0001", "tag": "Colapso total"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-10",
                "tabLabel": "Acumulada Bin(6, 0.3)",
                "badge": "Binomial • Acumulada",
                "title": "Calculando P(X ≤ 1) em Bin(6; 0,30)",
                "desc": "Soma dos dois primeiros termos do suporte e obtenção da cauda complementar.",
                "kind": "1d",
                "codeLines": [
                    "p0 = C(6,0) * 0.3^0 * 0.7^6 = 0.117649",
                    "p1 = C(6,1) * 0.3^1 * 0.7^5 = 0.302526",
                    "F(1) = p0 + p1 = 0.420175",
                    "P(X >= 2) = 1 - F(1) = 0.579825"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p(0)": "0.117649"},
                        "note": "0,70⁶ = 0,117649 representa zero sucessos.",
                        "cells": [
                            {"idx": 0, "addr": "k=0", "label": "p(0)", "val": "0.117649", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "k=1", "label": "p(1)", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "k≤1", "label": "F(1)", "val": "0.117649", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p(1)": "0.302526"},
                        "note": "6 × 0,30 × 0,70⁵ = 6 × 0,30 × 0,16807 = 0,302526.",
                        "cells": [
                            {"idx": 0, "addr": "k=0", "label": "p(0)", "val": "0.117649", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "k=1", "label": "p(1)", "val": "0.302526", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "k≤1", "label": "F(1)", "val": "0.117649", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"P(X<=1)": "0.420175"},
                        "note": "Soma p(0) + p(1) = 0,420175.",
                        "cells": [
                            {"idx": 0, "addr": "k=0", "label": "p(0)", "val": "0.117649", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "k=1", "label": "p(1)", "val": "0.302526", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "k≤1", "label": "F(1)", "val": "0.420175", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"P(X>=2)": "0.579825"},
                        "note": "Pelo complementar, P(X ≥ 2) = 1 − F(1) = 0,579825.",
                        "cells": [
                            {"idx": 0, "addr": "k≤1", "label": "F(1)", "val": "0.420175", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "k≥2", "label": "1-F(1)", "val": "0.579825", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-3-11",
        "num": "3.11",
        "title": "Distribuição Geométrica (Tempo até o 1º Sucesso)",
        "pdfRef": "BM6 Cap. 6 (6.6 & 6.10, pp. 140–162); FM6 (Distribuições Discretas)",
        "summary": "Modele o número de tentativas até o primeiro sucesso com $X \\sim \\text{Geom}(p)$, média $1/p$, variância $(1-p)/p^2$ e perda de memória.",
        "conceptHtml": (
            "<p>Na Binomial, o número de ensaios $n$ é fixo e conta-se o total de sucessos. Na <strong>Distribuição Geométrica</strong>, repetimos ensaios de Bernoulli($p$) independentes <em>até obter o primeiro sucesso</em>. "
            "Seja $X$ o número da tentativa em que ocorre o 1º sucesso ($\\mathcal{S}_X = \\{1, 2, 3, \\dots\\}$):</p>"
            "$$P(X = k) = (1 - p)^{k - 1} p, \\quad k = 1, 2, 3, \\dots$$"
            "<p>Suas propriedades são muito elegantes:</p>"
            "<ul>"
            "<li><strong>Esperança e Variância:</strong> $E(X) = \\dfrac{1}{p}$ e $\\text{Var}(X) = \\dfrac{1 - p}{p^2}$.</li>"
            "<li><strong>Acumulada e Cauda:</strong> $P(X \\le k) = 1 - (1 - p)^k$ e $P(X > k) = (1 - p)^k$ (só ocorre se as $k$ primeiras falharem!).</li>"
            "<li><strong>Falta de memória (amnesic property):</strong> $P(X > m + k \\mid X > m) = P(X > k)$ — falhas passadas não aumentam a chance na próxima tentativa.</li>"
            "</ul>"
            "<p><strong>Ponte com ADS:</strong> Número de retransmissões de um quadro Wi-Fi ou <em>retries</em> de conexão TCP até conseguir o <code>ACK</code> com probabilidade de entrega $p$.</p>"
        ),
        "language": "math",
        "code": """Exemplo: Um cliente faz retries independentes até conseguir resposta 200 OK (p = 0,25).
Modelo: X ~ Geom(p = 0,25), suporte {1, 2, 3, ...}

1) Probabilidade de o 1º sucesso ocorrer exatamente na 3ª tentativa:
   P(X = 3) = (1 - 0,25)² · 0,25 = (0,75)² · 0,25 = 0,5625 · 0,25 = 0,140625

2) Probabilidade de conseguir em até 3 tentativas:
   P(X ≤ 3) = 1 - P(X > 3) = 1 - (0,75)³ = 1 - 0,421875 = 0,578125

3) Número esperado de tentativas e variância:
   E(X)   = 1 / 0,25 = 4 tentativas
   Var(X) = (1 - 0,25) / (0,25)² = 0,75 / 0,0625 = 12  (σ = √12 ≈ 3,4641)

4) Falta de memória: dado que falhou 2 vezes (X > 2), qual P(X > 5)?
   P(X > 5 | X > 2) = P(X > 3) = (0,75)³ = 0,421875""",
        "logicSteps": [
            "Identifique se $X$ conta o <strong>total de tentativas</strong> ($k \\ge 1$, fórmula $(1-p)^{k-1}p$, média $1/p$) ou apenas as <strong>falhas antes do sucesso</strong> ($Y = X-1 \\ge 0$).",
            "Para caudas $P(X > k)$, não some infinitos termos: use diretamente $P(X > k) = (1-p)^k$.",
            "Em probabilidades condicionais $P(X > m + k \\mid X > m)$, aplique a perda de memória descartando os $m$ fracassos já ocorridos."
        ],
        "pitfall": (
            "Misturar as duas convenções da literatura! Na convenção padrão (BM6/ensaios até 1º sucesso), $X \\in \\{1, 2, \\dots\\}$ tem $E(X) = 1/p$; "
            "se uma questão definir $Y =$ número de <em>falhas</em> antes do 1º sucesso, então $Y \\in \\{0, 1, \\dots\\}$ tem $E(Y) = (1-p)/p$."
        ),
        "memoryDiagram": {
            "caption": "Distribuição Geométrica(p=0,25): sequência F-F-S até o primeiro sucesso.",
            "cells": [
                {"idx": 0, "addr": "k = 1 (S)", "val": "0,250000", "tag": "p"},
                {"idx": 1, "addr": "k = 2 (FS)", "val": "0,187500", "tag": "(1−p)·p"},
                {"idx": 2, "addr": "k = 3 (FFS)", "val": "0,140625", "tag": "(1−p)²·p"},
                {"idx": 3, "addr": "E(X) = 1/p", "val": "4,0", "tag": "Var = 12,0"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-11",
                "tabLabel": "Geom(0.25) Retries",
                "badge": "Geométrica • Sem Memória",
                "title": "Traçando tentativas até o 1º ACK (p = 0,25)",
                "desc": "Acompanhe o decaimento exponencial (1-p)^(k-1)·p e a soma acumulada P(X ≤ 3).",
                "kind": "1d",
                "codeLines": [
                    "k=1: p(1) = 0.25 -> F(1) = 0.25",
                    "k=2: p(2) = 0.75*0.25 = 0.1875 -> F(2) = 0.4375",
                    "k=3: p(3) = 0.75^2*0.25 = 0.140625 -> F(3) = 0.578125",
                    "P(X > 3) = 1 - 0.578125 = 0.75^3 = 0.421875"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"k": "1", "p(1)": "0.25", "F(1)": "0.25"},
                        "note": "Sucesso logo na 1ª tentativa: prob. p = 0,25.",
                        "cells": [
                            {"idx": 0, "addr": "k=1", "label": "p(1)", "val": "0.2500", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "k=2", "label": "p(2)", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "k=3", "label": "p(3)", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"k": "2", "p(2)": "0.1875", "F(2)": "0.4375"},
                        "note": "1 falha seguida de 1 sucesso: 0,75 × 0,25 = 0,1875.",
                        "cells": [
                            {"idx": 0, "addr": "k=1", "label": "p(1)", "val": "0.2500", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "k=2", "label": "p(2)", "val": "0.1875", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "k=3", "label": "p(3)", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"k": "3", "p(3)": "0.140625", "F(3)": "0.578125"},
                        "note": "2 falhas e sucesso na 3ª: 0,75² × 0,25 = 0,140625. Acumulada F(3) = 0,578125.",
                        "cells": [
                            {"idx": 0, "addr": "k=1", "label": "p(1)", "val": "0.2500", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "k=2", "label": "p(2)", "val": "0.1875", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "k=3", "label": "p(3)", "val": "0.1406", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"P(X>3)": "0.421875", "E(X)": "4"},
                        "note": "Probabilidade de passar de 3 tentativas é exatamente (1-p)³ = 0,421875.",
                        "cells": [
                            {"idx": 0, "addr": "F(3)", "label": "≤3", "val": "0.5781", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "P(X>3)", "label": "0.75³", "val": "0.4219", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-3-12",
        "num": "3.12",
        "title": "Distribuição Hipergeométrica (Sem Reposição)",
        "pdfRef": "BM6 Cap. 6 (6.6.4, pp. 147–148)",
        "summary": "Calcule probabilidades em amostragens finitas <strong>sem reposição</strong> usando $P(X=k) = \\frac{\\binom{M}{k}\\binom{N-M}{n-k}}{\\binom{N}{n}}$ e o fator de correção finito.",
        "conceptHtml": (
            "<p>Quando extraímos uma amostra de tamanho $n$ <strong>sem reposição</strong> de uma população finita de tamanho $N$, os ensaios deixam de ser independentes (a proporção muda a cada retirada). "
            "Se a população possui $M$ itens com a característica de interesse e $N - M$ sem ela, o número $X$ de sucessos na amostra segue a <strong>Distribuição Hipergeométrica</strong>:</p>"
            "$$P(X = k) = \\frac{\\binom{M}{k}\\binom{N - M}{n - k}}{\\binom{N}{n}}$$"
            "<p>Suporte válido: $\\max(0, n - (N - M)) \\le k \\le \\min(n, M)$. Definindo $p = M/N$:</p>"
            "$$E(X) = n \\cdot \\frac{M}{N} = np \\qquad \\text{Var}(X) = n \\cdot \\frac{M}{N}\\left(1 - \\frac{M}{N}\\right) \\cdot \\frac{N - n}{N - 1}$$"
            "<p>O termo $\\frac{N - n}{N - 1} < 1$ é o <strong>fator de correção para população finita</strong>. Quando a fração amostral $n/N \\le 0{,}05$, a Hipergeométrica aproxima-se bem da Binomial($n, M/N$).</p>"
            "<p><strong>Ponte com ADS:</strong> Auditoria de $n$ logs distintos em um lote de $N$ registros contendo $M$ anomalias, ou sorteio de $n$ módulos distintos para revisão de código.</p>"
        ),
        "language": "math",
        "code": """Exemplo: Um lote tem N = 12 módulos, dos quais M = 4 contêm vulnerabilidade.
         Um auditor seleciona n = 3 módulos distintos (sem reposição).
         Qual P(X = 2) vulneráveis na amostra?

1) Parâmetros: N = 12, M = 4, N - M = 8, n = 3, k = 2
   Verificação do suporte: max(0, 3 - 8) = 0 ≤ k ≤ min(3, 4) = 3 (OK)

2) Combinações:
   C(4, 2)  = 6       (escolher 2 vulneráveis entre os 4)
   C(8, 1)  = 8       (escolher 1 íntegro entre os 8)
   C(12, 3) = 220     (total de amostras de tamanho 3)

3) Probabilidade:
   P(X = 2) = (6 · 8) / 220 = 48 / 220 = 12 / 55 ≈ 0,218182

4) Média e Variância (com p = 4/12 = 1/3):
   E(X)   = 3 · (1/3) = 1,0
   Var(X) = 3 · (1/3) · (2/3) · (12 - 3) / (12 - 1) = (2/3) · (9/11) = 6/11 ≈ 0,5455""",
        "logicSteps": [
            "Verifique no enunciado se a amostragem é <strong>sem reposição</strong> (ou \"seleciona $n$ distintos simultaneamente\"): se sim e $N$ for pequeno, use Hipergeométrica.",
            "Identifique $(N, M, n, k)$ e confira que $k \\le M$ e $n - k \\le N - M$.",
            "Note que $E(X) = n(M/N)$ coincide com a Binomial, mas $\\text{Var}(X)$ é <em>menor</em> por causa do fator $\\frac{N-n}{N-1}$."
        ],
        "pitfall": (
            "Aplicar a Binomial($n, M/N$) em uma população pequena sem reposição (ex.: $n=3$ de $N=12$, onde $n/N = 25\\% > 5\\%$). "
            "Na Hipergeométrica, a variância cai conforme $n$ se aproxima de $N$ (quando $n=N$, $\\text{Var}(X)=0$ porque a amostra é determinística)."
        ),
        "memoryDiagram": {
            "caption": "Decomposição combinatória da Hipergeométrica(N=12, M=4, n=3, k=2).",
            "cells": [
                {"idx": 0, "addr": "Sucessos C(4,2)", "val": "6", "tag": "2 dos 4 vulneráveis"},
                {"idx": 1, "addr": "Restante C(8,1)", "val": "8", "tag": "1 dos 8 íntegros"},
                {"idx": 2, "addr": "Espaço C(12,3)", "val": "220", "tag": "Total de trios"},
                {"idx": 3, "addr": "P(X = 2)", "val": "48/220 ≈ 0,2182", "tag": "12/55"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-12",
                "tabLabel": "Hipergeom(12,4,3)",
                "badge": "Hipergeométrica",
                "title": "Auditoria sem reposição: P(X = 2) em N=12, M=4, n=3",
                "desc": "Acompanhe o numerador C(M,k)·C(N-M,n-k) e o denominador C(N,n).",
                "kind": "1d",
                "codeLines": [
                    "N=12, M=4, n=3, k=2",
                    "num_sucesso = C(4, 2) = 6",
                    "num_fracasso = C(8, 1) = 8",
                    "P(X=2) = (6 * 8) / C(12, 3) = 48 / 220"
                ],
                "steps": [
                    {
                        "line": 1,
                        "vars": {"C(4,2)": "6"},
                        "note": "Escolhe 2 módulos vulneráveis dentre os M=4 disponíveis: C(4,2) = 6.",
                        "cells": [
                            {"idx": 0, "addr": "C(4,2)", "label": "M→k", "val": "6", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "C(8,1)", "label": "(N-M)→(n-k)", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "C(12,3)", "label": "N→n", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"C(4,2)": "6", "C(8,1)": "8", "numerador": "48"},
                        "note": "Completa a amostra com 1 módulo dentre os 8 íntegros: C(8,1) = 8. Numerador = 48.",
                        "cells": [
                            {"idx": 0, "addr": "C(4,2)", "label": "M→k", "val": "6", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "C(8,1)", "label": "(N-M)→(n-k)", "val": "8", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "C(12,3)", "label": "N→n", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"C(12,3)": "220", "P(X=2)": "0.218182"},
                        "note": "Divide pelo total de amostras C(12,3) = 220 ⇒ 48/220 = 12/55 ≈ 0,2182.",
                        "cells": [
                            {"idx": 0, "addr": "num", "label": "6×8", "val": "48", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "den", "label": "C(12,3)", "val": "220", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "P(X=2)", "label": "prob", "val": "0.2182", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-3-13",
        "num": "3.13",
        "title": "Distribuição de Poisson(λ) e Taxa de Ocorrência",
        "pdfRef": "BM6 Cap. 6 (6.6.5, pp. 148–152)",
        "summary": "Modele contagens de ocorrências em intervalos contínuos de tempo, área ou código com $X \\sim \\text{Poisson}(\\lambda)$ e $E(X) = \\text{Var}(X) = \\lambda$.",
        "conceptHtml": (
            "<p>A <strong>Distribuição de Poisson</strong> com parâmetro $\\lambda > 0$ (taxa média de ocorrências no intervalo considerado) modela o número $X \\in \\{0, 1, 2, \\dots\\}$ de eventos que ocorrem em um domínio contínuo fixo (tempo, comprimento, área, volume):</p>"
            "$$P(X = k) = \\frac{e^{-\\lambda} \\lambda^k}{k!}, \\quad k = 0, 1, 2, \\dots$$"
            "<p>Sua propriedade mais famosa é a igualdade entre esperança e variância:</p>"
            "$$E(X) = \\lambda \\qquad \\text{Var}(X) = \\lambda \\qquad \\sigma_X = \\sqrt{\\lambda}$$"
            "<p><strong>Propriedade aditiva:</strong> Se $X_1 \\sim \\text{Poisson}(\\lambda_1)$ e $X_2 \\sim \\text{Poisson}(\\lambda_2)$ são <em>independentes</em>, então a soma $X_1 + X_2 \\sim \\text{Poisson}(\\lambda_1 + \\lambda_2)$.</p>"
            "<p><strong>Ponte com ADS:</strong> Contagem de bugs por 1.000 linhas de código (KLOC), pacotes corrompidos por GB transmitido ou requisições recebidas em 1 segundo.</p>"
        ),
        "language": "math",
        "code": """Exemplo: Um sistema recebe em média λ = 3 alertas críticos por hora.
Modelo: X ~ Poisson(λ = 3)  (e⁻³ ≈ 0,049787)

1) Probabilidade de exatamente 2 alertas na próxima hora:
   P(X = 2) = (e⁻³ · 3²) / 2! = (0,049787 · 9) / 2 ≈ 0,224042  (22,40%)

2) Probabilidade de no máximo 1 alerta (X ≤ 1):
   P(X = 0) = e⁻³ · 3⁰ / 0! = e⁻³ ≈ 0,049787
   P(X = 1) = e⁻³ · 3¹ / 1! = 3 · e⁻³ ≈ 0,149361
   P(X ≤ 1) = 4 · e⁻³ ≈ 0,199148  (19,91%)

3) Esperança e Desvio-Padrão:
   E(X) = 3 alertas/h  |  Var(X) = 3  |  σ_X = √3 ≈ 1,7321""",
        "logicSteps": [
            "Certifique-se de que $\\lambda$ está na <strong>mesma unidade de intervalo</strong> da pergunta (se a taxa for por minuto e a pergunta for em 5 minutos, ajuste $\\lambda$).",
            "Aplique $P(X=k) = e^{-\\lambda} \\lambda^k / k!$, lembrando que \\(0! = 1\\) e $\\lambda^0 = 1$, logo $P(X=0) = e^{-\\lambda}$.",
            "Lembre que $\\text{Var}(X) = \\lambda$, portanto o desvio-padrão é $\\sqrt{\\lambda}$ (não $\\lambda$!)."
        ],
        "pitfall": (
            "Confundir $\\text{Var}(X) = \\lambda$ com $\\sigma_X = \\lambda$! Na Poisson, a <strong>variância</strong> vale $\\lambda$, mas o <strong>desvio-padrão</strong> é $\\sqrt{\\lambda}$. "
            "Outro erro comum é esquecer \\(0! = 1\\) ao calcular $P(X = 0) = e^{-\\lambda}$."
        ),
        "memoryDiagram": {
            "caption": "Poisson(λ = 3): média e variância coincidem em λ = 3.",
            "cells": [
                {"idx": 0, "addr": "P(X = 0)", "val": "e⁻³ ≈ 0,0498", "tag": "Zero ocorrências"},
                {"idx": 1, "addr": "P(X = 1)", "val": "3e⁻³ ≈ 0,1494", "tag": "Um evento"},
                {"idx": 2, "addr": "P(X = 2)", "val": "4,5e⁻³ ≈ 0,2240", "tag": "Dois eventos"},
                {"idx": 3, "addr": "E(X) = Var(X)", "val": "3 (σ = √3)", "tag": "Parâmetro único λ"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-13",
                "tabLabel": "Poisson(λ = 3)",
                "badge": "Poisson • FMP",
                "title": "Cálculo iterativo de P(X = 0), P(X = 1) e P(X = 2)",
                "desc": "Use a recorrência P(X=k) = (λ/k) · P(X=k-1) para calcular rápido sem refazer fatorial.",
                "kind": "1d",
                "codeLines": [
                    "lambda = 3; p0 = exp(-3) = 0.049787",
                    "p1 = p0 * (3 / 1) = 0.149361",
                    "p2 = p1 * (3 / 2) = 0.224042",
                    "F(1) = p0 + p1 = 0.199148"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"lambda": "3", "p(0)": "0.049787"},
                        "note": "Base da recorrência: P(X=0) = e⁻³ ≈ 0,049787.",
                        "cells": [
                            {"idx": 0, "addr": "k=0", "label": "p(0)", "val": "0.0498", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "k=1", "label": "p(1)", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "k=2", "label": "p(2)", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"fator": "3/1", "p(1)": "0.149361"},
                        "note": "Multiplica p(0) por λ/1 = 3 ⇒ p(1) ≈ 0,149361.",
                        "cells": [
                            {"idx": 0, "addr": "k=0", "label": "p(0)", "val": "0.0498", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "k=1", "label": "p(1)", "val": "0.1494", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "k=2", "label": "p(2)", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"fator": "3/2", "p(2)": "0.224042"},
                        "note": "Multiplica p(1) por λ/2 = 1,5 ⇒ p(2) ≈ 0,224042.",
                        "cells": [
                            {"idx": 0, "addr": "k=0", "label": "p(0)", "val": "0.0498", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "k=1", "label": "p(1)", "val": "0.1494", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "k=2", "label": "p(2)", "val": "0.2240", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"P(X<=1)": "0.199148", "E(X)": "3", "Var(X)": "3"},
                        "note": "Acumulada F(1) = 0,049787 + 0,149361 = 0,199148.",
                        "cells": [
                            {"idx": 0, "addr": "F(1)", "label": "p0+p1", "val": "0.1991", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "p(2)", "label": "k=2", "val": "0.2240", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-3-14",
        "num": "3.14",
        "title": "Aproximação de Poisson à Binomial (n grande, p pequeno)",
        "pdfRef": "BM6 Cap. 6 (6.6.5, pp. 148–152)",
        "summary": "Aproxime $\\text{Bin}(n, p)$ por $\\text{Poisson}(\\lambda = np)$ quando $n$ é grande e $p$ é pequeno, evitando combinações gigantescas.",
        "conceptHtml": (
            "<p>Calcular $\\binom{n}{k} p^k (1-p)^{n-k}$ para $n = 1000$ e $p = 0{,}002$ à mão causa <em>underflow/overflow</em> fatorial. "
            "Matematicamente, quando $n \\to \\infty$ e $p \\to 0$ mantendo o produto $\\lambda = np$ constante, a distribuição Binomial converge para a Poisson:</p>"
            "$$\\lim_{\\substack{n \\to \\infty,\\; p \\to 0 \\\\ np = \\lambda}} \\binom{n}{k} p^k (1-p)^{n-k} = \\frac{e^{-\\lambda} \\lambda^k}{k!}$$"
            "<p><strong>Regra prática clássica:</strong> A aproximação $\\text{Bin}(n, p) \\approx \\text{Poisson}(\\lambda = np)$ é muito boa quando <strong>$n \\ge 20$ e $p \\le 0{,}05$</strong> (ou $n \\ge 30$ e $np \\le 5$).</p>"
            "<p><strong>Comparação das variâncias:</strong> Na Binomial, $\\text{Var}(X) = np(1-p)$; como $p$ é pequeno, $q = 1 - p \\approx 1$, logo $np(1-p) \\approx np = \\lambda$, que é a variância da Poisson.</p>"
            "<p><strong>Ponte com ADS:</strong> Em um lote de $n = 10.000$ pacotes com taxa de bit-flip $p = 2 \\times 10^{-4}$, usamos diretamente $\\text{Poisson}(\\lambda = 2)$.</p>"
        ),
        "language": "math",
        "code": """Exemplo: n = 100 consultas SQL executadas independentemente,
         cada uma com probabilidade p = 0,02 de gerar deadlock.
         Compare P(X = 3) exato (Binomial) vs. aproximação de Poisson.

1) Verificação da regra prática:
   n = 100 ≥ 20  e  p = 0,02 ≤ 0,05  ⇒  Aproximação válida!
   Parâmetro: λ = n·p = 100 · 0,02 = 2,0

2) Valor exato pela Binomial(100; 0,02):
   P(X = 3) = C(100, 3) · (0,02)³ · (0,98)⁹⁷
            = 161.700 · 0,000008 · 0,140911 ≈ 0,182276

3) Aproximação pela Poisson(λ = 2):
   P(X = 3) ≈ (e⁻² · 2³) / 3! = (0,135335 · 8) / 6 ≈ 0,180447

Erro absoluto: |0,182276 - 0,180447| ≈ 0,0018 (menos de 0,2 ponto percentual!)""",
        "logicSteps": [
            "Verifique se $n$ é grande ($n \\ge 20$) e $p$ é pequeno ($p \\le 0{,}05$); caso $p$ seja próximo de $0{,}5$, use a aproximação Normal (Módulo 04), não a Poisson!",
            "Calcule $\\lambda = n \\cdot p$ (a média da Binomial vira o parâmetro da Poisson).",
            "Se $p > 0{,}95$ (evento quase certo), redefina a variável como o número de <em>fracassos</em> $Y = n - X$, que terá $q = 1 - p \\le 0{,}05$."
        ],
        "pitfall": (
            "Aplicar a aproximação de Poisson quando $p = 0{,}4$ ou $p = 0{,}5$! A Poisson só aproxima bem eventos <strong>raros</strong> ($p$ pequeno); "
            "para $p = 0{,}5$, a variância da Binomial é $0{,}25n$, metade de $np = 0{,}5n$ da Poisson."
        ),
        "memoryDiagram": {
            "caption": "Convergência Bin(100; 0,02) → Poisson(λ = 2) para k = 3.",
            "cells": [
                {"idx": 0, "addr": "λ = n·p", "val": "2,0", "tag": "100 × 0,02"},
                {"idx": 1, "addr": "Binomial exata", "val": "0,182276", "tag": "Var = 1,96"},
                {"idx": 2, "addr": "Poisson(2)", "val": "0,180447", "tag": "Var = 2,00"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-14",
                "tabLabel": "Bin → Poisson",
                "badge": "Aproximação • Limite",
                "title": "Comparando Bin(100; 0,02) e Poisson(λ = 2)",
                "desc": "Veja como as condições de validade levam ao mesmo valor com erro < 0,002.",
                "kind": "1d",
                "codeLines": [
                    "Check: n=100 >= 20 e p=0.02 <= 0.05 (OK)",
                    "lambda = 100 * 0.02 = 2.0",
                    "Binom(100, 0.02, k=3) = 0.182276",
                    "Poisson(2.0, k=3)     = 0.180447"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "100", "p": "0.02", "regra": "OK"},
                        "note": "n ≥ 20 e p ≤ 0,05 garantem que (1-p) ≈ 1 e a Poisson aproxima bem.",
                        "cells": [
                            {"idx": 0, "addr": "n", "label": "ensaios", "val": "100", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "p", "label": "prob", "val": "0.02", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "λ", "label": "n·p", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"lambda": "2.0"},
                        "note": "Define λ = n·p = 2,0 para o modelo Poisson.",
                        "cells": [
                            {"idx": 0, "addr": "n", "label": "ensaios", "val": "100", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "p", "label": "prob", "val": "0.02", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "λ", "label": "n·p", "val": "2.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"Binom": "0.182276", "Poisson": "0.180447", "erro": "0.001829"},
                        "note": "Poisson(2) em k=3 dá e⁻²·8/6 = 0,180447, diferença de apenas 0,0018.",
                        "cells": [
                            {"idx": 0, "addr": "Binom", "label": "exato", "val": "0.1823", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Poisson", "label": "aprox", "val": "0.1804", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-3-15",
        "num": "3.15",
        "title": "Processo de Poisson em Redes, Requisições HTTP e Falhas em ADS",
        "pdfRef": "BM6 Cap. 6 (6.7, pp. 153–154)",
        "summary": "Aplique o Processo de Poisson $\\{N(t), t \\ge 0\\}$ com taxa $r$, escalonamento $\\lambda = r \\cdot t$ e aditividade em tráfego de redes e servidores.",
        "conceptHtml": (
            "<p>Um <strong>Processo de Poisson</strong> com taxa média constante $r > 0$ (eventos por unidade de tempo) é uma família de contadores $\\{N(t), t \\ge 0\\}$ que satisfaz três postulados:</p>"
            "<ol>"
            "<li><strong>Incrementos independentes:</strong> contagens em intervalos de tempo disjuntos são independentes.</li>"
            "<li><strong>Estacionariedade:</strong> a distribuição de eventos em qualquer intervalo de duração $t$ depende apenas de $t$, não de quando ele começa.</li>"
            "<li><strong>Raridade instantânea:</strong> em um intervalo infinitesimal $\\Delta t$, a chance de 2 ou mais chegadas simultâneas é desprezível ($o(\\Delta t)$).</li>"
            "</ol>"
            "<p>Sob essas hipóteses, o número de chegadas em qualquer janela de comprimento $t$ segue:</p>"
            "$$N(t) \\sim \\text{Poisson}(\\lambda = r \\cdot t)$$"
            "<p><strong>Ponte com ADS:</strong> Um gateway API recebe em média $120\\text{ req/min}$ ($r = 2\\text{ req/s}$). Em uma janela de $t = 2\\text{ s}$, $N(2) \\sim \\text{Poisson}(\\lambda = 2 \\cdot 2 = 4)$. "
            "Se os endpoints <code>/login</code> ($r_1 = 1{,}5\\text{/s}$) e <code>/orders</code> ($r_2 = 0{,}5\\text{/s}$) são independentes, o fluxo agregado tem taxa $r_1 + r_2 = 2{,}0\\text{/s}$.</p>"
        ),
        "language": "math",
        "code": """Cenário ADS: Gateway recebe em média 120 requisições/minuto em Processo de Poisson.
             Capacidade do buffer em 2 segundos: até 1 requisição sem fila; ≥ 2 enfileira.

Passo 1 — Converter a taxa r para a unidade da janela (segundos):
  r = 120 req / 60 s = 2 req/s

Passo 2 — Escalar λ para a janela t = 2 segundos:
  λ = r · t = 2 · 2 = 4 requisições esperadas em 2 s
  Logo, N(2) ~ Poisson(λ = 4)  (e⁻⁴ ≈ 0,018316)

Passo 3 — Probabilidade de enfileirar P(N(2) ≥ 2):
  P(N(2) ≥ 2) = 1 - [P(N = 0) + P(N = 1)]
  P(N = 0)    = e⁻⁴ · 4⁰ / 0! = 0,018316
  P(N = 1)    = e⁻⁴ · 4¹ / 1! = 4 · 0,018316 = 0,073263
  P(N(2) ≥ 2) = 1 - (0,018316 + 0,073263) = 1 - 0,091578 = 0,908422 (90,84%)""",
        "logicSteps": [
            "Converta a taxa $r$ para a mesma unidade de tempo da janela $t$ solicitada (ex.: req/min $\\to$ req/s).",
            "Calcule $\\lambda = r \\cdot t$ para a janela de duração $t$ (ou some $\\lambda = (r_1 + r_2)\\cdot t$ se dois fluxos independentes forem combinados).",
            "Use $N(t) \\sim \\text{Poisson}(\\lambda)$ e aplique o complementar para probabilidades do tipo \"pelo menos $k$ requisições\"."
        ],
        "pitfall": (
            "Usar diretamente $r = 120$ como $\\lambda$ sem converter minutos para segundos, ou esquecer a hipótese de <strong>incrementos independentes</strong> "
            "(se o evento pergunta sobre $[0, 2\\text{ s}]$ e $[2\\text{ s}, 5\\text{ s}]$, eles são independentes; $[0, 3\\text{ s}]$ e $[1\\text{ s}, 4\\text{ s}]$ se sobrepõem e <em>não</em> são independentes!)."
        ),
        "memoryDiagram": {
            "caption": "Pipeline do Processo de Poisson: taxa r → λ = r·t → Poisson(λ).",
            "cells": [
                {"idx": 0, "addr": "Taxa r", "val": "2 req/s", "tag": "120 req / 60 s"},
                {"idx": 1, "addr": "Janela t = 2s", "val": "λ = 4", "tag": "r × t"},
                {"idx": 2, "addr": "P(N ≤ 1)", "val": "0,091578", "tag": "5 · e⁻⁴"},
                {"idx": 3, "addr": "P(N ≥ 2)", "val": "0,908422", "tag": "1 − P(N ≤ 1)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-3-15",
                "tabLabel": "Processo de Poisson",
                "badge": "Redes • HTTP",
                "title": "Escalonamento de taxa e fila em gateway (λ = r·t)",
                "desc": "Da taxa por minuto ao cálculo de P(N ≥ 2) em janela de 2 segundos.",
                "kind": "1d",
                "codeLines": [
                    "r = 120 / 60 = 2.0 req/s",
                    "t = 2 s -> lambda = r * t = 4.0",
                    "P(N<=1) = e^-4 * (1 + 4) = 0.091578",
                    "P(N>=2) = 1 - 0.091578 = 0.908422"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"taxa_min": "120", "r": "2.0 req/s"},
                        "note": "Padroniza a taxa para segundos: 120 / 60 = 2 req/s.",
                        "cells": [
                            {"idx": 0, "addr": "r", "label": "req/s", "val": "2.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "λ", "label": "r·t", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "P(N≥2)", "label": "fila", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"t": "2 s", "lambda": "4.0"},
                        "note": "Na janela de 2 s, o número de chegadas segue Poisson(λ = 2 × 2 = 4).",
                        "cells": [
                            {"idx": 0, "addr": "r", "label": "req/s", "val": "2.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "λ", "label": "r·t", "val": "4.0", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "P(N≥2)", "label": "fila", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"P(N=0)": "0.018316", "P(N=1)": "0.073263", "P(N<=1)": "0.091578"},
                        "note": "Soma os casos sem enfileiramento (0 ou 1 requisição): 5·e⁻⁴ = 0,091578.",
                        "cells": [
                            {"idx": 0, "addr": "P(N=0)", "label": "e⁻⁴", "val": "0.0183", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "P(N=1)", "label": "4e⁻⁴", "val": "0.0733", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "P(N≤1)", "label": "soma", "val": "0.0916", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"P(N>=2)": "0.908422"},
                        "note": "Complementar: 1 − 0,091578 = 0,908422 (90,84% de chance de enfileirar).",
                        "cells": [
                            {"idx": 0, "addr": "P(N≤1)", "label": "sem fila", "val": "0.0916", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "P(N≥2)", "label": "enfileira", "val": "0.9084", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQS_PE3 = [
    {
        "id": "pe-q3-01",
        "category": "pe-discretas",
        "subtopic": "3.1 Conceito de VAD",
        "level": "Básico",
        "title": "Definição de Variável Aleatória Discreta",
        "stem": "Qual das alternativas descreve corretamente uma variável aleatória discreta (VAD)?",
        "code": "",
        "options": [
            "Uma função que mapeia cada resultado do espaço amostral Ω em um número real pertencente a um conjunto finito ou infinito enumerável.",
            "Qualquer atributo qualitativo nominal de um banco de dados que não admite ordenação numérica.",
            "Uma variável que assume obrigatoriamente apenas um número finito de valores inteiros positivos.",
            "Uma função cujo conjunto de valores possíveis forma um intervalo contínuo [a, b] da reta real.",
            "Um parâmetro populacional determinístico que nunca varia entre repetições do experimento."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: uma VAD mapeia Ω → ℝ com suporte finito ou infinito enumerável (como ℕ = {0, 1, 2, ...}).",
        "steps": [
            "Uma variável aleatória é uma função X: Ω → ℝ definida sobre o espaço amostral.",
            "Ela é discreta quando seu suporte é enumerável (finito ou infinito contável)."
        ],
        "optionExplanations": [
            "Correta: definição exata de VAD (suporte finito ou infinito enumerável).",
            "Incorreta: variáveis aleatórias assumem valores numéricos reais, não rótulos nominais sem codificação.",
            "Incorreta: o suporte pode ser infinito enumerável (como na Poisson e Geométrica) e pode incluir negativos ou decimais isolados.",
            "Incorreta: intervalos contínuos [a, b] caracterizam variáveis aleatórias contínuas.",
            "Incorreta: parâmetros populacionais (como μ ou p) são constantes fixas, não variáveis aleatórias."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-02",
        "category": "pe-discretas",
        "subtopic": "3.1 Conceito de VAD",
        "level": "Básico",
        "title": "Suporte infinito enumerável em VAD",
        "stem": "Um script monitora tentativas de conexão TCP até obter o primeiro handshake bem-sucedido, registrando X = número total de tentativas realizadas. Sobre a natureza de X, é CORRETO afirmar que:",
        "code": "",
        "options": [
            "X é contínua, pois não existe um limite máximo finito para o número de tentativas.",
            "X é discreta com suporte infinito enumerável S_X = {1, 2, 3, ...}.",
            "X é qualitativa ordinal, pois mede a ordem das tentativas.",
            "X não é uma variável aleatória porque seu espaço amostral é infinito.",
            "X é discreta apenas se truncarmos em no máximo 10 tentativas."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: contar tentativas produz valores em {1, 2, 3, ...}, que é infinito porém enumerável (contável), logo X é VAD.",
        "steps": [
            "Os valores possíveis de X são os inteiros positivos 1, 2, 3, ... (correspondência um-a-um com ℕ*).",
            "Conjuntos infinitos contáveis definem variáveis aleatórias discretas."
        ],
        "optionExplanations": [
            "Incorreta: infinito não implica contínuo; só há valores inteiros isolados, sem frações entre eles.",
            "Correta: suporte infinito enumerável {1, 2, 3, ...} caracteriza uma VAD (modelo Geométrico).",
            "Incorreta: X é quantitativa discreta numérica.",
            "Incorreta: variáveis aleatórias podem perfeitamente ser definidas sobre espaços amostrais infinitos.",
            "Incorreta: não é preciso truncar o suporte para X ser discreta."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-03",
        "category": "pe-discretas",
        "subtopic": "3.2 Função de Probabilidade p(x_i)",
        "level": "Básico",
        "title": "Determinando constante de normalização k",
        "stem": "Seja X uma VAD com suporte S_X = {0, 1, 2, 3} e função de probabilidade p(x) = k·(x + 1) para x ∈ S_X. O valor de k e a probabilidade P(X ≥ 2) são, respectivamente:",
        "code": "",
        "options": [
            "k = 0,25 e P(X ≥ 2) = 0,50",
            "k = 0,10 e P(X ≥ 2) = 0,40",
            "k = 0,10 e P(X ≥ 2) = 0,70",
            "k = 1/6 e P(X ≥ 2) = 0,50",
            "k = 0,20 e P(X ≥ 2) = 0,80"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: ∑ p(x) = k(1+2+3+4) = 10k = 1 ⇒ k = 0,10; logo P(X ≥ 2) = p(2) + p(3) = 0,30 + 0,40 = 0,70.",
        "steps": [
            "Calcule p(0)=k, p(1)=2k, p(2)=3k, p(3)=4k e imponha soma igual a 1: 10k = 1 ⇒ k = 0,10.",
            "Some os pontos onde X ≥ 2: p(2) + p(3) = 0,30 + 0,40 = 0,70."
        ],
        "optionExplanations": [
            "Incorreta: k = 0,25 faria a soma das probabilidades ser 2,5 > 1.",
            "Incorreta: 0,40 corresponde apenas a p(3), esquecendo p(2) = 0,30.",
            "Correta: k = 0,10 e P(X ≥ 2) = p(2) + p(3) = 0,30 + 0,40 = 0,70.",
            "Incorreta: 1+2+3+4 = 10, não 6 (esqueceria o termo x=3).",
            "Incorreta: k = 0,20 resultaria em soma total igual a 2,0."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-04",
        "category": "pe-discretas",
        "subtopic": "3.2 Função de Probabilidade p(x_i)",
        "level": "Intermediário",
        "title": "Validação de Função Massa de Probabilidade",
        "stem": "Um candidato propôs p(x) = (x − 1) / 6 para x ∈ {0, 1, 2, 3, 4} como função de probabilidade de X. Essa proposta é:",
        "code": "",
        "options": [
            "Válida, pois ∑ p(x) = (−1 + 0 + 1 + 2 + 3)/6 = 5/6 ≤ 1.",
            "Válida, bastando multiplicar por 6/5 para normalizar.",
            "Inválida apenas porque X inclui o valor 0 no suporte.",
            "Inválida, porque p(0) = −1/6 < 0 viola a não negatividade e ∑ p(x) = 5/6 ≠ 1.",
            "Válida somente se X for uma variável aleatória contínua."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: falha nos dois axiomas — p(0) = −1/6 é negativo e a soma total dá 5/6 ≠ 1.",
        "steps": [
            "Avalie p(0) = (0 − 1)/6 = −1/6 < 0 (probabilidade negativa é impossível).",
            "Além disso, (−1 + 0 + 1 + 2 + 3)/6 = 5/6 ≠ 1."
        ],
        "optionExplanations": [
            "Incorreta: a soma precisa ser exatamente 1, e nenhuma massa pode ser negativa.",
            "Incorreta: multiplicar por 6/5 manteria p(0) negativo (−1/5).",
            "Incorreta: 0 pode pertencer perfeitamente ao suporte de uma VAD.",
            "Correta: viola tanto 0 ≤ p(x_i) ≤ 1 quanto ∑ p(x_i) = 1.",
            "Incorreta: funções contínuas usam densidade f(x) ≥ 0 com integral 1, o que também exigiria não negatividade."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-05",
        "category": "pe-discretas",
        "subtopic": "3.3 FDA F(x) em Degraus",
        "level": "Intermediário",
        "title": "Extraindo p(x) e P(X < b) da FDA discreta",
        "stem": "A FDA de uma VAD X é dada por: F(x) = 0 para x < 1; F(x) = 0,25 para 1 ≤ x < 3; F(x) = 0,70 para 3 ≤ x < 5; F(x) = 1,00 para x ≥ 5. Quanto valem p(3) e P(X < 5), respectivamente?",
        "code": "",
        "options": [
            "0,70 e 1,00",
            "0,45 e 0,70",
            "0,45 e 1,00",
            "0,25 e 0,70",
            "0,30 e 0,45"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: p(3) é o salto em x=3 (0,70 − 0,25 = 0,45) e P(X < 5) exclui x=5, valendo F(5⁻) = 0,70.",
        "steps": [
            "Salto em x = 3: p(3) = F(3) − F(3⁻) = 0,70 − 0,25 = 0,45.",
            "Desigualdade estrita: P(X < 5) = P(X ≤ 3) = F(3) = 0,70 (pois p(5) = 1,00 − 0,70 = 0,30 não entra)."
        ],
        "optionExplanations": [
            "Incorreta: 0,70 é F(3) acumulado (p(1)+p(3)), e 1,00 é P(X ≤ 5).",
            "Correta: p(3) = 0,70 − 0,25 = 0,45 e P(X < 5) = 0,70.",
            "Incorreta: confunde P(X < 5) com P(X ≤ 5) = 1,00.",
            "Incorreta: 0,25 é p(1), não p(3).",
            "Incorreta: 0,30 é p(5), não p(3)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-06",
        "category": "pe-discretas",
        "subtopic": "3.3 FDA F(x) em Degraus",
        "level": "Básico",
        "title": "Propriedade de continuidade à direita da FDA",
        "stem": "Sobre o gráfico da Função de Distribuição Acumulada F(x) = P(X ≤ x) de qualquer variável aleatória discreta, qual afirmação é VERDADEIRA?",
        "code": "",
        "options": [
            "F(x) é estritamente crescente em todos os intervalos entre os pontos do suporte.",
            "F(x) é uma função em degraus, constante entre pontos consecutivos do suporte e contínua à direita nos pontos de salto.",
            "F(x) pode decrescer caso X assuma valores negativos.",
            "F(x) é igual a zero para todo x não pertencente ao suporte de X.",
            "A soma de todos os valores F(x_i) sobre o suporte deve ser igual a 1."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: a FDA discreta forma uma escada não decrescente, constante nos patamares e contínua à direita nos saltos.",
        "steps": [
            "F(x) = P(X ≤ x) acumula probabilidades à medida que x cresce, formando degraus horizontais.",
            "Por usar ≤ (e não <), o valor no ponto de salto já inclui p(x_i), tornando F contínua à direita."
        ],
        "optionExplanations": [
            "Incorreta: nos intervalos [x_i, x_{i+1}) sem massa, F(x) permanece constante (horizontal).",
            "Correta: descreve exatamente o comportamento em degraus e continuidade à direita.",
            "Incorreta: probabilidades não são negativas, logo F(x) é sempre não decrescente, mesmo para x < 0.",
            "Incorreta: p(x) vale zero fora do suporte, não F(x) (F acumula toda a massa à esquerda de x).",
            "Incorreta: quem soma 1 é p(x_i), enquanto F(x) converge para 1 quando x → +∞."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-07",
        "category": "pe-discretas",
        "subtopic": "3.4 Esperança E(X) e Propriedades",
        "level": "Básico",
        "title": "Esperança e segundo momento E(X²)",
        "stem": "Uma VAD X tem distribuição: P(X = −1) = 0,2; P(X = 0) = 0,5; P(X = 2) = 0,3. Os valores de E(X) e E(X²) são, respectivamente:",
        "code": "",
        "options": [
            "0,40 e 0,16",
            "0,33 e 1,40",
            "0,40 e 1,00",
            "0,40 e 1,40",
            "0,80 e 1,40"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: E(X) = (−1)(0,2) + 0(0,5) + 2(0,3) = 0,40 e E(X²) = 1(0,2) + 0(0,5) + 4(0,3) = 1,40.",
        "steps": [
            "E(X) = (−1)·0,2 + 0·0,5 + 2·0,3 = −0,2 + 0,6 = 0,40.",
            "E(X²) = (−1)²·0,2 + 0²·0,5 + 2²·0,3 = 0,2 + 1,2 = 1,40."
        ],
        "optionExplanations": [
            "Incorreta: 0,16 é [E(X)]², que não é igual a E(X²).",
            "Incorreta: 0,33 seria a média aritmética simples (−1+0+2)/3 ignorando os pesos p(x_i).",
            "Incorreta: errou o sinal ou quadrado em (−1)² = +1 ou 2² = 4.",
            "Correta: E(X) = 0,40 e E(X²) = 1,40.",
            "Incorreta: somou +0,2 em vez de −0,2 ao calcular E(X)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-08",
        "category": "pe-discretas",
        "subtopic": "3.4 Esperança E(X) e Propriedades",
        "level": "Intermediário",
        "title": "Esperança da soma sem hipótese de independência",
        "stem": "Sejam X e Y duas VADs definidas no mesmo espaço amostral, possivelmente dependentes, com E(X) = 12 e E(Y) = 7. O que se pode afirmar com certeza sobre E(3X − 2Y + 5)?",
        "code": "",
        "options": [
            "Não pode ser calculado sem conhecer Cov(X, Y).",
            "Vale exatamente 27, pois a linearidade da esperança independe de X e Y serem independentes.",
            "Vale 22, pois a constante +5 não afeta a esperança.",
            "Só vale 27 se X e Y forem independentes.",
            "Vale 31, pois devemos multiplicar 5 por 3−2."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: E(3X − 2Y + 5) = 3·E(X) − 2·E(Y) + 5 = 36 − 14 + 5 = 27, válido mesmo com dependência.",
        "steps": [
            "A esperança é um operador linear para quaisquer VAs (independentes ou não): E(aX + bY + c) = aE(X) + bE(Y) + c.",
            "Substituindo: 3(12) − 2(7) + 5 = 36 − 14 + 5 = 27."
        ],
        "optionExplanations": [
            "Incorreta: Cov(X, Y) só é necessária para a variância de somas/diferenças, nunca para a esperança.",
            "Correta: linearidade da esperança vale universalmente e resulta em 27.",
            "Incorreta: E(c) = c, então a constante +5 soma diretamente à esperança.",
            "Incorreta: independência não é exigida para E(X + Y) = E(X) + E(Y).",
            "Incorreta: a constante +5 é somada uma única vez."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-09",
        "category": "pe-discretas",
        "subtopic": "3.5 Variância Var(X) = E(X²) - [E(X)]²",
        "level": "Básico",
        "title": "Cálculo da Variância pelo método atalho",
        "stem": "Dada a distribuição de X: p(1) = 0,3; p(2) = 0,4; p(3) = 0,3. Qual é a variância Var(X)?",
        "code": "",
        "options": [
            "0,60",
            "0,77",
            "2,00",
            "4,60",
            "2,60"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: E(X) = 2,0; E(X²) = 0,3 + 1,6 + 2,7 = 4,6; logo Var(X) = 4,6 − 2,0² = 0,60.",
        "steps": [
            "E(X) = 1(0,3) + 2(0,4) + 3(0,3) = 2,0 (simétrica em torno de 2).",
            "E(X²) = 1²(0,3) + 2²(0,4) + 3²(0,3) = 0,3 + 1,6 + 2,7 = 4,6.",
            "Var(X) = 4,6 − 2,0² = 0,60."
        ],
        "optionExplanations": [
            "Correta: Var(X) = 4,6 − 4,0 = 0,60.",
            "Incorreta: 0,7746 é o desvio-padrão √0,60, não a variância.",
            "Incorreta: 2,00 é a esperança E(X).",
            "Incorreta: 4,60 é E(X²) antes de subtrair [E(X)]².",
            "Incorreta: 2,60 resulta de 4,6 − 2,0 (esqueceu de elevar E(X) ao quadrado)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-10",
        "category": "pe-discretas",
        "subtopic": "3.5 Variância Var(X) = E(X²) - [E(X)]²",
        "level": "Intermediário",
        "title": "Quando Var(X) é igual a zero",
        "stem": "Se uma variável aleatória discreta X satisfaz Var(X) = 0, o que podemos concluir obrigatoriamente sobre X?",
        "code": "",
        "options": [
            "X deve assumir apenas o valor 0 com probabilidade 1.",
            "X tem distribuição Uniforme Discreta em {−1, +1}.",
            "X é degenerada (constante): existe uma constante c tal que P(X = c) = 1.",
            "E(X) também é igual a zero.",
            "O suporte de X possui infinitos valores simétricos."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: Var(X) = ∑(x_i − μ)² p(x_i) = 0 implica que todo ponto com p(x_i) > 0 satisfaz x_i = μ = c.",
        "steps": [
            "Cada termo (x_i − μ)² p(x_i) é não negativo.",
            "Para a soma ser zero, todo valor possível (p(x_i) > 0) deve coincidir com μ = c."
        ],
        "optionExplanations": [
            "Incorreta: X pode ser constante igual a 42; aí E(X)=42 e Var(X)=0.",
            "Incorreta: na Uniforme em {−1, 1}, E(X)=0 mas Var(X)=1.",
            "Correta: variância nula equivale a ausência total de aleatoriedade (X = c com prob. 1).",
            "Incorreta: uma constante c ≠ 0 tem E(X) = c ≠ 0 e Var(X) = 0.",
            "Incorreta: qualquer distribuição simétrica não degenerada tem dispersão positiva."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-11",
        "category": "pe-discretas",
        "subtopic": "3.6 Transformações Y=aX+b e soma",
        "level": "Básico",
        "title": "Efeito de Y = aX + b na média e no desvio-padrão",
        "stem": "Seja X uma VAD com E(X) = 5 e Var(X) = 4. Definindo Y = 3X − 2, quais são os valores de E(Y), Var(Y) e σ_Y, respectivamente?",
        "code": "",
        "options": [
            "13; 12; 3,46",
            "13; 36; 6",
            "15; 36; 6",
            "13; 34; 5,83",
            "13; 10; 3,16"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: E(Y) = 3(5) − 2 = 13; Var(Y) = 3²·4 = 36; σ_Y = √36 = 6.",
        "steps": [
            "E(3X − 2) = 3·E(X) − 2 = 15 − 2 = 13.",
            "Var(3X − 2) = 3²·Var(X) = 9 · 4 = 36, logo σ_Y = 3·σ_X = 3·2 = 6."
        ],
        "optionExplanations": [
            "Incorreta: multiplicou Var(X) por 3 em vez de 3² = 9.",
            "Correta: E(Y) = 13, Var(Y) = 36 e σ_Y = 6.",
            "Incorreta: esqueceu de subtrair 2 em E(Y).",
            "Incorreta: subtraiu 2 da variância (36 − 2 = 34), mas translações não alteram a variância.",
            "Incorreta: fez 3·4 − 2 = 10."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-12",
        "category": "pe-discretas",
        "subtopic": "3.6 Transformações Y=aX+b e soma",
        "level": "Avançado",
        "title": "Variância da diferença com coeficientes e independência",
        "stem": "Sejam X e Y variáveis aleatórias independentes com Var(X) = 4 e Var(Y) = 5. Qual é o valor de Var(2X − Y + 7)?",
        "code": "",
        "options": [
            "11",
            "3",
            "28",
            "21",
            "13"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: Var(2X − Y + 7) = 2²·Var(X) + (−1)²·Var(Y) = 4·4 + 1·5 = 21.",
        "steps": [
            "A constante +7 não altera a variância.",
            "Pela independência: Var(2X − Y) = 2² Var(X) + (−1)² Var(Y) = 4(4) + 1(5) = 21."
        ],
        "optionExplanations": [
            "Incorreta: subtraiu Var(Y) (16 − 5 = 11) em vez de somar (−1)² Var(Y).",
            "Incorreta: fez 2·4 − 5 = 3.",
            "Incorreta: somou a constante +7 à variância (21 + 7).",
            "Correta: 4·4 + 1·5 = 21.",
            "Incorreta: não elevou o coeficiente 2 ao quadrado (2·4 + 5 = 13)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-13",
        "category": "pe-discretas",
        "subtopic": "3.7 Uniforme Discreta",
        "level": "Básico",
        "title": "Média e variância da Uniforme Discreta {1..9}",
        "stem": "Um algoritmo sorteia uniformemente um identificador inteiro X ∈ {1, 2, ..., 9}. Os valores de E(X) e Var(X) são, respectivamente:",
        "code": "",
        "options": [
            "4,5 e 6,75",
            "5,0 e 20/3 (≈ 6,67)",
            "5,0 e 80/9 (≈ 8,89)",
            "4,5 e 20/3 (≈ 6,67)",
            "5,0 e 8,00"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: para U_d({1..9}), n=9 ⇒ E(X) = (9+1)/2 = 5,0 e Var(X) = (9²−1)/12 = 80/12 = 20/3.",
        "steps": [
            "E(X) = (n + 1)/2 = (9 + 1)/2 = 5,0.",
            "Var(X) = (n² − 1)/12 = (81 − 1)/12 = 80/12 = 20/3 ≈ 6,6667."
        ],
        "optionExplanations": [
            "Incorreta: usou n/2 e fórmula contínua (9−0)²/12.",
            "Correta: E(X) = 5,0 e Var(X) = 80/12 = 20/3.",
            "Incorreta: dividiu (n²−1) por 9 em vez de 12.",
            "Incorreta: E(X) para {1..9} é 5,0, não 4,5.",
            "Incorreta: usou (81−1)/10 = 8."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-14",
        "category": "pe-discretas",
        "subtopic": "3.7 Uniforme Discreta",
        "level": "Intermediário",
        "title": "Uniforme Discreta deslocada {0..7}",
        "stem": "Uma função hash perfeita distribui chaves uniformemente entre os 8 buckets numerados {0, 1, 2, 3, 4, 5, 6, 7}. Se X é o índice sorteado, quanto valem E(X) e Var(X)?",
        "code": "",
        "options": [
            "E(X) = 4,0 e Var(X) = 5,25",
            "E(X) = 3,5 e Var(X) = 4,00",
            "E(X) = 3,5 e Var(X) = 5,25",
            "E(X) = 3,5 e Var(X) = 49/12",
            "E(X) = 4,0 e Var(X) = 63/12"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: há n = 8 valores (0 a 7), logo E(X) = (0+7)/2 = 3,5 e Var(X) = (8² − 1)/12 = 63/12 = 5,25.",
        "steps": [
            "De 0 a 7 existem k = 7 − 0 + 1 = 8 valores equiprováveis.",
            "E(X) = (0 + 7)/2 = 3,5 e Var(X) = (8² − 1)/12 = 63/12 = 5,25."
        ],
        "optionExplanations": [
            "Incorreta: 4,0 seria a média de {1..7} ou {1..8}? De {1..7} é 4,0; de {0..7} é 3,5.",
            "Incorreta: usou (7² − 1)/12 = 48/12 = 4,00 (erro de contagem: faltou o 0!).",
            "Correta: k = 8 ⇒ E(X) = 3,5 e Var(X) = 63/12 = 5,25.",
            "Incorreta: usou 7²/12 em vez de (8² − 1)/12.",
            "Incorreta: E(X) = 3,5, não 4,0."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-15",
        "category": "pe-discretas",
        "subtopic": "3.8 Bernoulli(p)",
        "level": "Básico",
        "title": "Momentos da distribuição Bernoulli(p)",
        "stem": "Uma flag indicadora X segue Bernoulli(p = 0,30). Os valores de E(X) e Var(X) são, respectivamente:",
        "code": "",
        "options": [
            "0,30 e 0,21",
            "0,30 e 0,70",
            "0,30 e 0,09",
            "0,70 e 0,21",
            "0,50 e 0,25"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: em Bernoulli(p), E(X) = p = 0,30 e Var(X) = p(1 − p) = 0,30 × 0,70 = 0,21.",
        "steps": [
            "E(X) = p = 0,30.",
            "Var(X) = p(1 − p) = 0,30 · 0,70 = 0,21."
        ],
        "optionExplanations": [
            "Correta: E(X) = 0,30 e Var(X) = 0,21.",
            "Incorreta: 0,70 é 1 − p (probabilidade de fracasso), não a variância.",
            "Incorreta: 0,09 é p², não p(1−p).",
            "Incorreta: trocou p por 1 − p na esperança.",
            "Incorreta: 0,50 e 0,25 correspondem a p = 0,50."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-16",
        "category": "pe-discretas",
        "subtopic": "3.8 Bernoulli(p)",
        "level": "Intermediário",
        "title": "Variância máxima na Bernoulli",
        "stem": "Para qual valor do parâmetro p ∈ [0, 1] uma variável aleatória X ~ Bernoulli(p) atinge sua variância máxima, e quanto vale essa variância?",
        "code": "",
        "options": [
            "p = 1,0, com Var(X) = 1,00",
            "p = 0,0, com Var(X) = 0,50",
            "p = 0,5, com Var(X) = 0,50",
            "p = 0,25, com Var(X) = 0,1875",
            "p = 0,5, com Var(X) = 0,25"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: f(p) = p(1 − p) = p − p² é uma parábola com vértice em p = 0,5, onde f(0,5) = 0,25.",
        "steps": [
            "Var(X) = p − p² tem derivada 1 − 2p = 0 ⇒ p = 0,5.",
            "Substituindo p = 0,5: Var(X) = 0,5 · 0,5 = 0,25."
        ],
        "optionExplanations": [
            "Incorreta: em p = 1,0 a variável é constante (X=1 sempre), logo Var(X) = 0.",
            "Incorreta: em p = 0,0 a variável também é constante (X=0 sempre), logo Var(X) = 0.",
            "Incorreta: 0,50 é o desvio-padrão √0,25, não a variância.",
            "Incorreta: 0,1875 < 0,25.",
            "Correta: p = 0,5 maximiza a incerteza e produz Var(X) = 0,25."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-17",
        "category": "pe-discretas",
        "subtopic": "3.9 Binomial(n,p) fórmula/média/variância",
        "level": "Básico",
        "title": "Cálculo pontual na Binomial(4; 0,5)",
        "stem": "Em 4 lançamentos independentes de um bit equilibrado (p = 0,5 de sair 1), qual é a probabilidade de obter exatamente k = 2 bits iguais a 1?",
        "code": "",
        "options": [
            "0,2500",
            "0,3750",
            "0,5000",
            "0,0625",
            "0,3125"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: P(X = 2) = C(4, 2)·(0,5)²·(0,5)² = 6 / 16 = 0,3750.",
        "steps": [
            "X ~ Bin(n = 4, p = 0,5).",
            "C(4, 2) = 6 e (0,5)⁴ = 1/16, logo P(X = 2) = 6/16 = 3/8 = 0,3750."
        ],
        "optionExplanations": [
            "Incorreta: 0,25 é P(X = 1) = 4/16 ou P(X = 3).",
            "Correta: 6 × (1/16) = 0,3750.",
            "Incorreta: apesar de E(X) = 2, a probabilidade P(X = 2) é 37,5%, não 50%.",
            "Incorreta: 0,0625 = 1/16 esqueceu o coeficiente C(4, 2) = 6.",
            "Incorreta: 5/16 não corresponde a C(4, 2)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-18",
        "category": "pe-discretas",
        "subtopic": "3.9 Binomial(n,p) fórmula/média/variância",
        "level": "Intermediário",
        "title": "Identificando parâmetros n e p a partir de E(X) e Var(X)",
        "stem": "Sabe-se que X ~ Bin(n, p) possui E(X) = 4,0 e Var(X) = 2,4. Os parâmetros n e p valem, respectivamente:",
        "code": "",
        "options": [
            "n = 10 e p = 0,40",
            "n = 8 e p = 0,50",
            "n = 16 e p = 0,25",
            "n = 10 e p = 0,60",
            "n = 20 e p = 0,20"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: Var(X)/E(X) = 1 − p = 2,4/4,0 = 0,60 ⇒ p = 0,40 e n = 4,0/0,40 = 10.",
        "steps": [
            "Divida Var(X) por E(X): np(1 − p)/(np) = 1 − p = 2,4/4,0 = 0,60.",
            "Logo p = 0,40 e, como np = 4,0, vem n = 4,0 / 0,40 = 10."
        ],
        "optionExplanations": [
            "Correta: n = 10 e p = 0,40 dão E(X)=4,0 e Var(X)=2,4.",
            "Incorreta: n=8, p=0,50 daria Var(X) = 8·0,5·0,5 = 2,0.",
            "Incorreta: n=16, p=0,25 daria Var(X) = 16·0,25·0,75 = 3,0.",
            "Incorreta: n=10, p=0,60 daria E(X) = 6,0.",
            "Incorreta: n=20, p=0,20 daria Var(X) = 20·0,20·0,80 = 3,2."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-19",
        "category": "pe-discretas",
        "subtopic": "3.10 Casos práticos da Binomial",
        "level": "Básico",
        "title": "Regra do 'pelo menos 1' na Binomial",
        "stem": "Um serviço dispara 3 requisições independentes em paralelo, e cada requisição tem probabilidade p = 0,20 de falhar. Qual é a probabilidade de ocorrer pelo menos 1 falha entre as 3 requisições?",
        "code": "",
        "options": [
            "0,600",
            "0,008",
            "0,512",
            "0,488",
            "0,384"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: P(X ≥ 1) = 1 − P(X = 0) = 1 − (0,80)³ = 1 − 0,512 = 0,488.",
        "steps": [
            "Seja X ~ Bin(3; 0,20) o número de falhas.",
            "P(X ≥ 1) = 1 − P(X = 0) = 1 − (0,80)³ = 1 − 0,512 = 0,488."
        ],
        "optionExplanations": [
            "Incorreta: 3 × 0,20 = 0,600 é a esperança E(X), não uma probabilidade de união (eventos não são disjuntos).",
            "Incorreta: 0,008 = 0,20³ é a probabilidade de todas as 3 falharem.",
            "Incorreta: 0,512 = 0,80³ é P(X = 0), ou seja, nenhuma falha.",
            "Correta: complementar 1 − 0,512 = 0,488.",
            "Incorreta: 0,384 é P(X = 1) = 3·0,2·0,8²."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-20",
        "category": "pe-discretas",
        "subtopic": "3.10 Casos práticos da Binomial",
        "level": "Intermediário",
        "title": "Probabilidade acumulada P(X ≤ 1) na Binomial",
        "stem": "Em um lote de n = 5 testes automatizados independentes, cada teste tem probabilidade p = 0,10 de apresentar falso alerta. Qual é a probabilidade de ocorrer no máximo 1 falso alerta?",
        "code": "",
        "options": [
            "0,59049",
            "0,32805",
            "0,91854",
            "0,08146",
            "0,90000"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: P(X ≤ 1) = P(X=0) + P(X=1) = 0,9⁵ + 5·0,1·0,9⁴ = 0,59049 + 0,32805 = 0,91854.",
        "steps": [
            "P(X = 0) = (0,90)⁵ = 0,59049.",
            "P(X = 1) = 5 · (0,10) · (0,90)⁴ = 0,5 · 0,6561 = 0,32805.",
            "Soma: 0,59049 + 0,32805 = 0,91854."
        ],
        "optionExplanations": [
            "Incorreta: 0,59049 corresponde apenas a P(X = 0).",
            "Incorreta: 0,32805 corresponde apenas a P(X = 1).",
            "Correta: soma exata de P(X = 0) + P(X = 1) = 0,91854.",
            "Incorreta: 0,08146 = 1 − 0,91854 é P(X ≥ 2).",
            "Incorreta: confundiu com 1 − p."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-21",
        "category": "pe-discretas",
        "subtopic": "3.11 Geométrica",
        "level": "Básico",
        "title": "Fórmula, média e variância da Geométrica",
        "stem": "Um serviço de autenticação tenta conectar ao provedor com probabilidade p = 0,40 de sucesso a cada tentativa independente. Seja X o número de tentativas até o 1º sucesso. Quanto valem P(X = 3), E(X) e Var(X)?",
        "code": "",
        "options": [
            "0,144; 2,50 e 3,75",
            "0,064; 2,50 e 3,75",
            "0,144; 0,40 e 0,24",
            "0,432; 2,50 e 1,50",
            "0,144; 1,50 e 3,75"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: P(X=3) = 0,6²·0,4 = 0,144; E(X) = 1/0,4 = 2,50; Var(X) = 0,6/0,4² = 3,75.",
        "steps": [
            "P(X = 3) = (1 − 0,40)² · 0,40 = 0,36 · 0,40 = 0,144.",
            "E(X) = 1/p = 1/0,40 = 2,50 e Var(X) = (1−p)/p² = 0,60/0,16 = 3,75."
        ],
        "optionExplanations": [
            "Correta: todos os três valores conferem exatamente.",
            "Incorreta: 0,064 = 0,4³ inverteu sucesso e fracasso na fórmula.",
            "Incorreta: 0,40 e 0,24 são média e variância da Bernoulli, não da Geométrica.",
            "Incorreta: multiplicou por C(3, 1) = 3 sem motivo (na Geométrica a posição do 1º sucesso é fixa no último ensaio!).",
            "Incorreta: 1,50 = (1−p)/p seria a esperança apenas do número de falhas antes do sucesso."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-22",
        "category": "pe-discretas",
        "subtopic": "3.11 Geométrica",
        "level": "Intermediário",
        "title": "Propriedade da falta de memória na Geométrica",
        "stem": "Em tentativas independentes até o 1º sucesso com p = 0,20, sabe-se que as 2 primeiras tentativas já falharam (X > 2). Qual é a probabilidade condicional de serem necessárias mais de 4 tentativas ao todo, P(X > 4 | X > 2)?",
        "code": "",
        "options": [
            "0,4096",
            "0,8000",
            "0,6400",
            "0,3600",
            "0,5120"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: pela falta de memória, P(X > 4 | X > 2) = P(X > 2) = (1 − 0,20)² = 0,80² = 0,6400.",
        "steps": [
            "A Distribuição Geométrica possui falta de memória: P(X > m + k | X > m) = P(X > k).",
            "Com m = 2 e k = 2: P(X > 4 | X > 2) = P(X > 2) = (1 − p)² = 0,8² = 0,64."
        ],
        "optionExplanations": [
            "Incorreta: 0,4096 = 0,8⁴ é P(X > 4) incondicional.",
            "Incorreta: 0,80 = P(X > 1), exigiria falhar só mais 1 vez.",
            "Correta: exige falhar nas tentativas 3 e 4, logo 0,8² = 0,6400.",
            "Incorreta: 0,36 = 1 − 0,64 é P(X ≤ 4 | X > 2).",
            "Incorreta: 0,512 = 0,8³ corresponde a k = 3."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-23",
        "category": "pe-discretas",
        "subtopic": "3.12 Hipergeométrica (sem reposição)",
        "level": "Intermediário",
        "title": "Amostragem sem reposição na Hipergeométrica",
        "stem": "Uma caixa contém N = 10 SSDs, dos quais M = 4 têm firmware desatualizado. Um técnico retira n = 3 SSDs ao acaso, sem reposição. Qual é a probabilidade de que exatamente k = 1 tenha firmware desatualizado?",
        "code": "",
        "options": [
            "0,4320",
            "0,5000",
            "0,3000",
            "0,2000",
            "0,1500"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: P(X = 1) = C(4, 1)·C(6, 2) / C(10, 3) = (4 · 15) / 120 = 60 / 120 = 0,5000.",
        "steps": [
            "C(4, 1) = 4; C(6, 2) = 15; C(10, 3) = 120.",
            "P(X = 1) = (4 × 15) / 120 = 60 / 120 = 0,5000."
        ],
        "optionExplanations": [
            "Incorreta: 0,432 = C(3,1)·0,4¹·0,6² é a resposta errada usando Binomial (que supõe reposição).",
            "Correta: modelo Hipergeométrico exato resulta em 60/120 = 0,5000.",
            "Incorreta: 36/120 = 0,30 corresponde a C(4,2)·C(6,1)/C(10,3) = P(X = 2).",
            "Incorreta: 24/120 = 0,20 seria apenas C(4,1)·C(6,1)/120.",
            "Incorreta: 18/120 = 0,15 não corresponde às combinações."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-24",
        "category": "pe-discretas",
        "subtopic": "3.12 Hipergeométrica (sem reposição)",
        "level": "Avançado",
        "title": "Fator de correção finito na variância Hipergeométrica",
        "stem": "De um conjunto com N = 9 servidores contendo M = 3 com falha de disco, sorteia-se uma amostra de n = 3 sem reposição. Se X é o número de servidores defeituosos sorteados, quanto vale Var(X)?",
        "code": "",
        "options": [
            "0,6667",
            "1,0000",
            "0,5000",
            "0,4444",
            "0,7500"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: Var(X) = n·(M/N)·(1 − M/N)·(N − n)/(N − 1) = 3·(1/3)·(2/3)·(6/8) = (2/3)·(3/4) = 0,5000.",
        "steps": [
            "p = M/N = 3/9 = 1/3 e 1 − p = 2/3.",
            "Fator de correção finito: (N − n)/(N − 1) = (9 − 3)/(9 − 1) = 6/8 = 3/4.",
            "Var(X) = 3 · (1/3) · (2/3) · (3/4) = 2/4 = 0,5000."
        ],
        "optionExplanations": [
            "Incorreta: 2/3 ≈ 0,6667 é a variância Binomial np(1−p) sem o fator de correção (N−n)/(N−1).",
            "Incorreta: 1,0000 é a esperança E(X) = n·(M/N) = 3·(1/3) = 1.",
            "Correta: (2/3) × (6/8) = 0,5000.",
            "Incorreta: usou N em vez de N − 1 no denominador do fator de correção.",
            "Incorreta: 0,75 é apenas o fator de correção (N−n)/(N−1)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-25",
        "category": "pe-discretas",
        "subtopic": "3.13 Poisson(λ)",
        "level": "Básico",
        "title": "Cálculo pontual na Poisson(λ = 2)",
        "stem": "O número de falhas diárias em um job batch segue X ~ Poisson(λ = 2). Sabendo que e⁻² ≈ 0,1353, quanto valem P(X = 0) e P(X = 2), respectivamente?",
        "code": "",
        "options": [
            "0,1353 e 0,2707",
            "0,0000 e 0,2707",
            "0,1353 e 0,5413",
            "0,2707 e 0,2707",
            "0,1353 e 0,1353"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: P(X=0) = e⁻²·2⁰/0! ≈ 0,1353; P(X=2) = e⁻²·2²/2! = 2e⁻² ≈ 0,2707.",
        "steps": [
            "P(X = 0) = e⁻² · 1 / 1 = e⁻² ≈ 0,1353.",
            "P(X = 2) = e⁻² · 4 / 2 = 2 · e⁻² ≈ 0,2707."
        ],
        "optionExplanations": [
            "Correta: P(X = 0) ≈ 0,1353 e P(X = 2) ≈ 0,2707.",
            "Incorreta: confundiu 0! com 0 ou λ⁰ com 0.",
            "Incorreta: esqueceu de dividir por 2! = 2 em P(X = 2).",
            "Incorreta: 0,2707 é P(X = 1) = P(X = 2), não P(X = 0).",
            "Incorreta: 2²/2! = 2, não 1."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-26",
        "category": "pe-discretas",
        "subtopic": "3.13 Poisson(λ)",
        "level": "Intermediário",
        "title": "Aditividade e Desvio-Padrão na Poisson",
        "stem": "Dois microsserviços independentes geram alertas segundo Poisson(λ₁ = 3) e Poisson(λ₂ = 5) por hora. Para o total agregado T = X₁ + X₂ em uma hora, quais são E(T), Var(T) e σ_T?",
        "code": "",
        "options": [
            "E(T) = 8; Var(T) = 8; σ_T = 8",
            "E(T) = 8; Var(T) = 64; σ_T = 8",
            "E(T) = 8; Var(T) = 8; σ_T = √8 (≈ 2,83)",
            "E(T) = 4; Var(T) = 8; σ_T = √8",
            "E(T) = 8; Var(T) = 15; σ_T = √15"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: pela aditividade de Poissons independentes, T ~ Poisson(3 + 5 = 8), logo E(T) = Var(T) = 8 e σ_T = √8.",
        "steps": [
            "X₁ + X₂ ~ Poisson(λ₁ + λ₂) = Poisson(8).",
            "Na Poisson(λ), E(T) = λ = 8, Var(T) = λ = 8 e σ_T = √λ = √8 ≈ 2,8284."
        ],
        "optionExplanations": [
            "Incorreta: σ_T é a raiz quadrada da variância (√8), não λ.",
            "Incorreta: elevou λ ao quadrado na variância.",
            "Correta: T ~ Poisson(8) tem média 8, variância 8 e desvio-padrão √8.",
            "Incorreta: fez a média entre 3 e 5 em vez da soma.",
            "Incorreta: multiplicou 3 × 5 = 15."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-27",
        "category": "pe-discretas",
        "subtopic": "3.14 Aproximação Poisson da Binomial",
        "level": "Básico",
        "title": "Aproximando Bin(200; 0,015) por Poisson",
        "stem": "Um lote de n = 200 pacotes independentes tem probabilidade p = 0,015 de erro de CRC por pacote. Usando a aproximação de Poisson (e⁻³ ≈ 0,0498), qual é a probabilidade aproximada de ocorrer exatamente 1 pacote com erro?",
        "code": "",
        "options": [
            "0,0498",
            "0,1494",
            "0,2241",
            "0,0150",
            "0,3000"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: λ = n·p = 200·0,015 = 3; logo P(X = 1) ≈ e⁻³·3¹/1! = 3·0,0498 = 0,1494.",
        "steps": [
            "Como n = 200 ≥ 20 e p = 0,015 ≤ 0,05, aproximamos por Poisson(λ = np = 3).",
            "P(X = 1) ≈ 3 · e⁻³ = 3 × 0,0498 = 0,1494."
        ],
        "optionExplanations": [
            "Incorreta: 0,0498 é P(X = 0) = e⁻³.",
            "Correta: 3 × 0,0498 = 0,1494.",
            "Incorreta: 0,2241 corresponde a P(X = 2) = 4,5·e⁻³.",
            "Incorreta: confundiu p individual com a probabilidade do lote.",
            "Incorreta: λ = 3, não 0,3."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-28",
        "category": "pe-discretas",
        "subtopic": "3.14 Aproximação Poisson da Binomial",
        "level": "Intermediário",
        "title": "Condições de validade da aproximação Binomial → Poisson",
        "stem": "Em qual dos cenários abaixo a aproximação da Binomial(n, p) pela distribuição de Poisson(λ = np) NÃO é recomendada?",
        "code": "",
        "options": [
            "n = 1000 e p = 0,002",
            "n = 50 e p = 0,04",
            "n = 200 e p = 0,01",
            "n = 100 e p = 0,50",
            "n = 500 e p = 0,006"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: em n=100 e p=0,50, p não é pequeno (Var_Bin = 25 enquanto Var_Poisson = 50); aqui deve-se usar a Normal.",
        "steps": [
            "A aproximação de Poisson exige n grande e p pequeno (tipicamente p ≤ 0,05), de modo que (1 − p) ≈ 1.",
            "Com p = 0,50, a variância da Binomial (np(1−p) = 25) é metade da variância da Poisson (np = 50)."
        ],
        "optionExplanations": [
            "Incorreta: n=1000, p=0,002 (λ=2) é caso clássico ideal para Poisson.",
            "Incorreta: n=50 ≥ 20 e p=0,04 ≤ 0,05 (λ=2) satisfaz a regra prática.",
            "Incorreta: n=200, p=0,01 (λ=2) é muito bem aproximado por Poisson.",
            "Correta: p = 0,50 viola a condição de evento raro; o limite adequado é a Normal.",
            "Incorreta: n=500, p=0,006 (λ=3) é excelente para Poisson."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-29",
        "category": "pe-discretas",
        "subtopic": "3.15 Processo de Poisson em redes/HTTP/falhas em ADS",
        "level": "Básico",
        "title": "Conversão de unidade e probabilidade de silêncio na rede",
        "stem": "Requisições chegam a um servidor segundo um Processo de Poisson à taxa média de 30 requisições por minuto. Qual é a probabilidade de não chegar nenhuma requisição durante um intervalo de 6 segundos? (Use e⁻³ ≈ 0,0498)",
        "code": "",
        "options": [
            "0,0498",
            "0,1353",
            "0,0025",
            "0,3679",
            "0,1494"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: taxa r = 30/60 = 0,5 req/s; em t = 6 s, λ = 0,5 × 6 = 3; P(N(6)=0) = e⁻³ ≈ 0,0498.",
        "steps": [
            "Converta a taxa para segundos: r = 30 req / 60 s = 0,5 req/s.",
            "Escalone para t = 6 s: λ = 0,5 · 6 = 3,0, logo P(N(6) = 0) = e⁻³ ≈ 0,0498."
        ],
        "optionExplanations": [
            "Correta: λ = 3 ⇒ P(N = 0) = e⁻³ ≈ 0,0498.",
            "Incorreta: 0,1353 é e⁻² (seria para janela de 4 s).",
            "Incorreta: 0,0025 ≈ e⁻⁶ (seria para janela de 12 s).",
            "Incorreta: 0,3679 = e⁻¹ (seria para janela de 2 s).",
            "Incorreta: 0,1494 = 3e⁻³ é P(N(6) = 1)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q3-30",
        "category": "pe-discretas",
        "subtopic": "3.15 Processo de Poisson em redes/HTTP/falhas em ADS",
        "level": "Intermediário",
        "title": "Falhas em servidor e evento 'pelo menos 2' no Processo de Poisson",
        "stem": "Um cluster sofre quedas transitórias segundo um Processo de Poisson com taxa média de 0,4 falha por minuto. Em uma janela de 5 minutos, qual é a probabilidade de ocorrerem pelo menos 2 falhas? (Use e⁻² ≈ 0,1353)",
        "code": "",
        "options": [
            "0,4060",
            "0,5940",
            "0,2707",
            "0,8647",
            "0,7293"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: λ = 0,4 × 5 = 2; P(N ≥ 2) = 1 − [P(0)+P(1)] = 1 − 3e⁻² ≈ 1 − 0,4060 = 0,5940.",
        "steps": [
            "Para t = 5 min: λ = 0,4 · 5 = 2,0 falhas esperadas.",
            "P(N ≤ 1) = e⁻²(1 + 2) = 3·0,1353 = 0,4059 (ou 0,4060 com mais precisão).",
            "P(N ≥ 2) = 1 − 0,4060 = 0,5940."
        ],
        "optionExplanations": [
            "Incorreta: 0,4060 é P(N ≤ 1), o complementar do que foi pedido.",
            "Correta: 1 − 3e⁻² ≈ 0,5940.",
            "Incorreta: 0,2707 é apenas P(N = 2).",
            "Incorreta: 0,8647 = 1 − e⁻² é P(N ≥ 1).",
            "Incorreta: 0,7293 = 1 − 2e⁻² esqueceu P(N = 0) ou P(N = 1)."
        ],
        "solutionCode": ""
    }
]


CE_PE3 = [
    {
        "id": "pe-ce3-01",
        "category": "pe-discretas",
        "subtopic": "3.1 Conceito de VAD",
        "statement": "Uma variável aleatória discreta possui obrigatoriamente suporte finito; caso seu conjunto de valores possíveis seja infinito (como {0, 1, 2, ...}), ela passa a ser classificada como variável aleatória contínua.",
        "answer": False,
        "steps": [
            "O critério para uma VA ser discreta é que seu suporte seja enumerável (finito ou infinito contável).",
            "As distribuições Geométrica e de Poisson têm suporte infinito enumerável (ℕ* e ℕ) e são modelos discretos clássicos."
        ],
        "keyPoint": "Infinito enumerável (contável 1 a 1) continua sendo discreto; contínuo exige intervalo não enumerável da reta real."
    },
    {
        "id": "pe-ce3-02",
        "category": "pe-discretas",
        "subtopic": "3.3 FDA F(x) em Degraus",
        "statement": "Para qualquer variável aleatória discreta X com função de distribuição acumulada F(x) = P(X ≤ x), o salto da função em um ponto x_i do suporte é igual à probabilidade pontual p(x_i) = F(x_i) − F(x_i⁻).",
        "answer": True,
        "steps": [
            "F(x) acumula toda a massa até x inclusive, permanecendo constante entre valores consecutivos do suporte.",
            "Ao cruzar x_i, F(x) salta exatamente pela massa pontual p(x_i) = P(X = x_i)."
        ],
        "keyPoint": "Na FDA discreta em degraus, a altura de cada degrau em x_i é exatamente p(x_i)."
    },
    {
        "id": "pe-ce3-03",
        "category": "pe-discretas",
        "subtopic": "3.4 Esperança E(X) e Propriedades",
        "statement": "A esperança matemática E(X) de uma variável aleatória discreta deve sempre pertencer ao suporte S_X dessa variável.",
        "answer": False,
        "steps": [
            "E(X) = ∑ x_i p(x_i) é uma média ponderada (centro de massa), não um resultado físico obrigatório de um único ensaio.",
            "Por exemplo, em Bernoulli(0,3), o suporte é {0, 1}, mas E(X) = 0,3 ∉ {0, 1}."
        ],
        "keyPoint": "E(X) é o centro de gravidade da distribuição e frequentemente não pertence ao suporte de X."
    },
    {
        "id": "pe-ce3-04",
        "category": "pe-discretas",
        "subtopic": "3.6 Transformações Y=aX+b e soma",
        "statement": "Se X e Y são duas variáveis aleatórias independentes com variâncias finitas, então Var(X − Y) = Var(X) + Var(Y).",
        "answer": True,
        "steps": [
            "Pela fórmula geral, Var(X − Y) = Var(X) + (−1)² Var(Y) − 2·Cov(X, Y).",
            "Como X e Y são independentes, Cov(X, Y) = 0, restando Var(X) + Var(Y)."
        ],
        "keyPoint": "Para VAs independentes, variâncias SEMPRE se somam, tanto em X + Y quanto em X − Y."
    },
    {
        "id": "pe-ce3-05",
        "category": "pe-discretas",
        "subtopic": "3.6 Transformações Y=aX+b e soma",
        "statement": "Ao aplicar a transformação linear Y = 3X + 10 sobre uma VAD X, a variância de Y passa a ser Var(Y) = 3·Var(X) + 10.",
        "answer": False,
        "steps": [
            "Somar a constante +10 desloca todos os pontos igualmente sem alterar a dispersão em torno da média.",
            "O fator multiplicativo sai ao quadrado: Var(3X + 10) = 3² · Var(X) = 9·Var(X)."
        ],
        "keyPoint": "Var(aX + b) = a²·Var(X): constantes somadas somem e coeficientes multiplicativos saem ao quadrado."
    },
    {
        "id": "pe-ce3-06",
        "category": "pe-discretas",
        "subtopic": "3.8 Bernoulli(p)",
        "statement": "Uma variável indicadora X ~ Bernoulli(p) atinge sua variância máxima quando p = 0,5, caso em que Var(X) = 0,25.",
        "answer": True,
        "steps": [
            "Na Bernoulli(p), Var(X) = p(1 − p) = p − p².",
            "O máximo dessa função quadrática ocorre em p = 0,5, valendo 0,5 × 0,5 = 0,25."
        ],
        "keyPoint": "p = 0,5 gera máxima imprevisibilidade na Bernoulli, com Var(X) = 0,25 e DP(X) = 0,5."
    },
    {
        "id": "pe-ce3-07",
        "category": "pe-discretas",
        "subtopic": "3.11 Geométrica",
        "statement": "Se o número de tentativas até o primeiro sucesso segue X ~ Geom(p), então, dado que as 5 primeiras tentativas falharam, a probabilidade de ainda precisar de mais tentativas é menor do que no início do experimento.",
        "answer": False,
        "steps": [
            "A Distribuição Geométrica satisfaz a propriedade da falta de memória: P(X > m + k | X > m) = P(X > k).",
            "Como os ensaios são independentes com p constante, fracassos anteriores não alteram a distribuição do tempo restante."
        ],
        "keyPoint": "A Geométrica não tem memória: o histórico de falhas não muda a chance das próximas tentativas."
    },
    {
        "id": "pe-ce3-08",
        "category": "pe-discretas",
        "subtopic": "3.12 Hipergeométrica (sem reposição)",
        "statement": "Na amostragem de tamanho n sem reposição em uma população finita de tamanho N com M sucessos, a esperança E(X) = n·(M/N) coincide com a da Binomial(n, M/N), porém a variância da Hipergeométrica é menor pelo fator (N − n)/(N − 1).",
        "answer": True,
        "steps": [
            "Mesmo sem independência, a linearidade da esperança garante E(X) = n·(M/N).",
            "Para n > 1 e N > 1, o fator de correção (N − n)/(N − 1) < 1 reduz a variância em relação à Binomial."
        ],
        "keyPoint": "Mesma média n·(M/N), menor variância na Hipergeométrica devido ao fator (N−n)/(N−1)."
    },
    {
        "id": "pe-ce3-09",
        "category": "pe-discretas",
        "subtopic": "3.13 Poisson(λ)",
        "statement": "Se X ~ Poisson(λ = 9), então tanto a esperança E(X) quanto o desvio-padrão σ_X são iguais a 9.",
        "answer": False,
        "steps": [
            "Na Poisson(λ), a esperança e a VARIÂNCIA são iguais a λ (E(X) = 9 e Var(X) = 9).",
            "O desvio-padrão é a raiz quadrada da variância: σ_X = √9 = 3."
        ],
        "keyPoint": "Poisson(λ): E(X) = Var(X) = λ, mas σ_X = √λ."
    },
    {
        "id": "pe-ce3-10",
        "category": "pe-discretas",
        "subtopic": "3.15 Processo de Poisson em redes/HTTP/falhas em ADS",
        "statement": "Em um Processo de Poisson com taxa média constante r eventos por minuto, o número de eventos ocorridos em uma janela de duração t minutos segue distribuição Poisson(λ = r·t), com incrementos independentes em intervalos disjuntos.",
        "answer": True,
        "steps": [
            "Os postulados do Processo de Poisson garantem estacionariedade e independência em intervalos disjuntos.",
            "A média de ocorrências escala linearmente com o comprimento da janela: λ = r·t."
        ],
        "keyPoint": "Processo de Poisson escala linearmente com o tempo: N(t) ~ Poisson(r·t)."
    }
]


CLASSICAL_PE3 = [
    {
        "id": "pe-cl-3-1",
        "module": "pe-discretas",
        "source": "BM6 Cap. 6 (6.4 & 6.6.3) — Confiabilidade de Cluster (Binomial) e Custo de Retries (Geométrica + Transformação Linear)",
        "title": "Disponibilidade em Quórum Binomial e Custo Esperado de Reconexão",
        "problem": (
            "Um cluster de banco de dados possui n = 4 réplicas independentes, cada uma com disponibilidade p = 0,90 em dado instante; "
            "o quórum exige pelo menos 3 réplicas ativas para aceitar escritas. Paralelamente, um cliente realiza tentativas independentes de reconexão (Geométrica) "
            "com probabilidade q = 0,40 de sucesso em cada tentativa, sendo R o número de tentativas até conectar. Se cada tentativa consome 20 ms e há um overhead fixo de 5 ms, "
            "o tempo total é T = 20·R + 5. Calcule: (a) a probabilidade de o cluster manter quórum; (b) E(R) e Var(R); (c) E(T) e Var(T)."
        ),
        "idea": (
            "Modele o número de réplicas ativas X ~ Bin(4; 0,90) e some P(X = 3) + P(X = 4) para o quórum. "
            "Para R ~ Geom(0,40), aplique E(R) = 1/q e Var(R) = (1 − q)/q². Em seguida, use as regras de transformação linear E(aR + b) e Var(aR + b) = a²·Var(R)."
        ),
        "code": """Parte (a) — Quórum do Cluster: X ~ Bin(n = 4, p = 0,90)
  Quórum exige X ≥ 3, isto é, X = 3 ou X = 4:
  P(X = 3) = C(4, 3) · (0,90)³ · (0,10)¹ = 4 · 0,729 · 0,10 = 0,2916
  P(X = 4) = C(4, 4) · (0,90)⁴ · (0,10)⁰ = 1 · 0,6561 · 1    = 0,6561
  P(quórum) = P(X ≥ 3) = 0,2916 + 0,6561 = 0,9477 (94,77%)

Parte (b) — Tentativas até reconectar: R ~ Geom(q = 0,40)
  E(R)   = 1 / q = 1 / 0,40 = 2,50 tentativas
  Var(R) = (1 − q) / q² = 0,60 / (0,40)² = 0,60 / 0,16 = 3,75

Parte (c) — Tempo total T = 20·R + 5 (em ms):
  E(T)   = 20 · E(R) + 5 = 20 · 2,50 + 5 = 55,0 ms
  Var(T) = 20² · Var(R)  = 400 · 3,75 = 1500,0 ms²  (note: +5 desaparece!)
  σ_T    = √1500 ≈ 38,73 ms""",
        "trace": (
            "1) X ~ Bin(4; 0,90) → P(X ≥ 3) = 0,2916 + 0,6561 = 0,9477.\n"
            "2) R ~ Geom(0,40) → E(R) = 2,50 e Var(R) = 3,75.\n"
            "3) T = 20R + 5 → E(T) = 55,0 ms e Var(T) = 400 × 3,75 = 1500,0 ms²."
        )
    },
    {
        "id": "pe-cl-3-2",
        "module": "pe-discretas",
        "source": "BM6 Cap. 6 (6.6.4, 6.6.5 & 6.7) — Auditoria Sem Reposição (Hipergeométrica) e Fluxo Agregado (Processo de Poisson)",
        "title": "Auditoria de Lote sem Reposição e Dimensionamento em Processo de Poisson",
        "problem": (
            "Em um release com N = 20 microsserviços, sabe-se que M = 5 contêm regressão de memória. "
            "(a) Um pipeline seleciona n = 4 microsserviços distintos (sem reposição) para análise pesada; qual a probabilidade de detectar pelo menos 1 microsserviço com regressão? "
            "(b) Em produção, dois endpoints independentes recebem requisições de erro segundo Processos de Poisson com taxas r₁ = 1,2 erros/min e r₂ = 0,8 erros/min. "
            "Qual é a probabilidade de o total combinado de erros em uma janela de t = 3 minutos ser no máximo 2? (Use e⁻⁶ ≈ 0,002479)"
        ),
        "idea": (
            "Em (a), como a seleção é sem reposição em população pequena (n/N = 20%), use Hipergeométrica(20, 5, 4) e aplique o complementar P(X ≥ 1) = 1 − P(X = 0). "
            "Em (b), some as taxas independentes r = r₁ + r₂ e escale λ = r·t para obter N(3) ~ Poisson(6), somando P(N ≤ 2) = e⁻⁶(1 + 6 + 18)."
        ),
        "code": """Parte (a) — Auditoria sem reposição: X ~ Hipergeom(N = 20, M = 5, n = 4)
  Queremos P(X ≥ 1) = 1 − P(X = 0).
  P(X = 0) = C(5, 0) · C(15, 4) / C(20, 4)
  C(15, 4) = (15 · 14 · 13 · 12) / 24 = 1.365
  C(20, 4) = (20 · 19 · 18 · 17) / 24 = 4.845
  P(X = 0) = 1.365 / 4.845 = 91 / 323 ≈ 0,281734
  P(X ≥ 1) = 1 − 0,281734 = 232 / 323 ≈ 0,718266 (71,83%)

Parte (b) — Processo de Poisson agregado:
  Taxa agregada: r = r₁ + r₂ = 1,2 + 0,8 = 2,0 erros/min
  Janela t = 3 min ⇒ λ = r · t = 2,0 · 3 = 6,0
  Logo N(3) ~ Poisson(λ = 6)

  P(N ≤ 2) = P(0) + P(1) + P(2)
           = e⁻⁶ · (6⁰/0! + 6¹/1! + 6²/2!)
           = e⁻⁶ · (1 + 6 + 18) = 25 · e⁻⁶
           ≈ 25 · 0,00247875 = 0,061969 ≈ 0,0620 (6,20%)""",
        "trace": (
            "• Parte (a): C(15,4)=1365, C(20,4)=4845 ⇒ P(X=0)≈0,2817 ⇒ P(X≥1)≈0,7183.\n"
            "• Parte (b): r = 1,2 + 0,8 = 2,0/min; em 3 min, λ = 6 ⇒ P(N ≤ 2) = 25·e⁻⁶ ≈ 0,0620."
        )
    }
]


SIMULADO_PE3 = {
    "id": "pe-sim-3",
    "title": "Simulado Oficial PE 03 — Variáveis Aleatórias Discretas e Distribuições Teóricas",
    "subtitle": "VAD, FMP, FDA em degraus, E(X), Var(X), transformações lineares, Uniforme Discreta, Bernoulli, Binomial, Geométrica, Hipergeométrica, Poisson e Processo de Poisson.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "pe-s3-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Função de probabilidade e normalização",
            "prompt": "<p>Seja $X$ uma variável aleatória discreta com suporte $\\mathcal{S}_X = \\{0, 1, 2\\}$ e função de probabilidade $p(x) = k(x^2 + 1)$ para $x \\in \\mathcal{S}_X$. Os valores de $k$ e $P(X \\ge 1)$ são, respectivamente:</p>",
            "code": "",
            "options": [
                "0,125 e 0,875",
                "0,250 e 0,750",
                "0,125 e 0,625",
                "0,200 e 0,800",
                "0,100 e 0,700"
            ],
            "correct": 0,
            "explanations": [
                "Correta! p(0)=k, p(1)=2k e p(2)=5k somam 8k=1 ⇒ k=1/8=0,125; P(X≥1)=2k+5k=7/8=0,875.",
                "Incorreta: 0,250 faria a soma dar 2,0.",
                "Incorreta: 0,625 corresponde apenas a p(2) = 5/8.",
                "Incorreta: x²+1 para {0,1,2} dá coeficientes 1, 2 e 5 (soma 8, não 5).",
                "Incorreta: k = 0,100 não fecha a soma em 1."
            ]
        },
        {
            "id": "pe-s3-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Leitura de degraus da FDA F(x)",
            "prompt": "<p>A função de distribuição acumulada de uma VAD $X$ vale $F(x) = 0$ para $x &lt; 1$, $F(x) = 0{,}20$ para \\(1 \\le x &lt; 2\\), $F(x) = 0{,}55$ para \\(2 \\le x &lt; 3\\) e $F(x) = 1{,}00$ para $x \\ge 3$. Quanto valem $p(2)$ e $P(X &lt; 2)$, respectivamente?</p>",
            "code": "",
            "options": [
                "0,55 e 0,55",
                "0,35 e 0,55",
                "0,35 e 0,20",
                "0,45 e 0,20",
                "0,20 e 0,35"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: 0,55 é F(2), não p(2) nem P(X < 2).",
                "Incorreta: P(X < 2) exclui x = 2, portanto vale F(2⁻) = 0,20.",
                "Correta! p(2) = F(2) − F(2⁻) = 0,55 − 0,20 = 0,35 e P(X < 2) = F(1) = 0,20.",
                "Incorreta: 0,45 é p(3) = 1,00 − 0,55.",
                "Incorreta: valores trocados."
            ]
        },
        {
            "id": "pe-s3-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Esperança e Variância de VAD",
            "prompt": "<p>Considere uma VAD $X$ com distribuição $p(0) = 0{,}5$, $p(2) = 0{,}3$ e $p(4) = 0{,}2$. Os valores exatos de $E(X)$ e $\\text{Var}(X)$ são:</p>",
            "code": "",
            "options": [
                "E(X) = 1,4 e Var(X) = 4,40",
                "E(X) = 1,4 e Var(X) = 2,44",
                "E(X) = 2,0 e Var(X) = 2,44",
                "E(X) = 1,4 e Var(X) = 3,00",
                "E(X) = 1,4 e Var(X) = 1,56"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: 4,40 é E(X²), faltou subtrair [E(X)]² = 1,96.",
                "Correta! E(X) = 0,6 + 0,8 = 1,4; E(X²) = 4·0,3 + 16·0,2 = 4,4; Var(X) = 4,4 − 1,4² = 2,44.",
                "Incorreta: 2,0 seria a média simples (0+2+4)/3.",
                "Incorreta: 4,4 − 1,4 = 3,00 esqueceu de elevar 1,4 ao quadrado.",
                "Incorreta: erro aritmético na subtração."
            ]
        },
        {
            "id": "pe-s3-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Transformação linear e diferença de variáveis independentes",
            "prompt": "<p>Sejam $X$ e $Z$ variáveis aleatórias independentes com $E(X) = 4$, $\\text{Var}(X) = 5$ e $\\text{Var}(Z) = 2$. Definindo $Y = -3X + 10$, quanto valem $E(Y)$, $\\text{Var}(Y)$ e $\\text{Var}(X - Z)$?</p>",
            "code": "",
            "options": [
                "−2; 45 e 7",
                "−2; 15 e 3",
                "−2; 45 e 3",
                "−2; 55 e 7",
                "22; 45 e 7"
            ],
            "correct": 0,
            "explanations": [
                "Correta! E(Y) = −3(4)+10 = −2; Var(Y) = (−3)²·5 = 45; Var(X−Z) = Var(X)+Var(Z) = 5+2 = 7.",
                "Incorreta: usou −3 sem elevar ao quadrado e subtraiu Var(Z).",
                "Incorreta: na diferença independente as variâncias somam (5 + 2 = 7), não subtraem.",
                "Incorreta: somou +10 à variância de Y.",
                "Incorreta: trocou o sinal em −3(4) + 10."
            ]
        },
        {
            "id": "pe-s3-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Uniforme Discreta e Bernoulli",
            "prompt": "<p>Se $U \\sim U_d(\\{1, 2, 3, 4, 5\\})$ e $B \\sim \\text{Bernoulli}(0{,}5)$, então $\\text{Var}(U)$ e $\\text{Var}(B)$ valem, respectivamente:</p>",
            "code": "",
            "options": [
                "2,00 e 0,50",
                "2,50 e 0,25",
                "2,00 e 0,25",
                "12/5 e 0,25",
                "3,00 e 0,25"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: 0,50 é E(B) e DP(B), enquanto Var(B) = 0,5·0,5 = 0,25.",
                "Incorreta: Var(U) = (5²−1)/12 = 24/12 = 2,00.",
                "Correta! Var(U) = (25−1)/12 = 2,00 e Var(B) = 0,5(1−0,5) = 0,25.",
                "Incorreta: dividiu 24 por 10 em vez de 12.",
                "Incorreta: 3,00 é E(U) = (5+1)/2."
            ]
        },
        {
            "id": "pe-s3-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Probabilidade complementar na Binomial",
            "prompt": "<p>Um roteador envia $n = 4$ pacotes independentes de controle, cada um com probabilidade $p = 0{,}20$ de sofrer atraso acima do limite. Qual é a probabilidade de que <strong>pelo menos 1</strong> pacote sofra atraso?</p>",
            "code": "",
            "options": [
                "0,8000",
                "0,4096",
                "0,0016",
                "0,5904",
                "0,4880"
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: 4 × 0,20 = 0,80 é E(X), não P(X ≥ 1).",
                "Incorreta: 0,4096 = 0,8⁴ é P(X = 0) (nenhum pacote atrasado).",
                "Incorreta: 0,0016 = 0,2⁴ é P(X = 4) (todos atrasados).",
                "Correta! P(X ≥ 1) = 1 − P(X = 0) = 1 − 0,8⁴ = 1 − 0,4096 = 0,5904.",
                "Incorreta: 0,4880 = 1 − 0,8³ corresponde a n = 3."
            ]
        },
        {
            "id": "pe-s3-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Distribuição Geométrica em retries",
            "prompt": "<p>Cada tentativa independente de conexão tem probabilidade $p = 0{,}25$ de êxito. Se $X \\sim \\text{Geom}(0{,}25)$ conta o número de tentativas até o 1º sucesso, quanto valem $P(X = 2)$ e $E(X)$?</p>",
            "code": "",
            "options": [
                "0,1875 e 4,0",
                "0,0625 e 4,0",
                "0,3750 e 4,0",
                "0,1875 e 3,0",
                "0,2500 e 2,5"
            ],
            "correct": 0,
            "explanations": [
                "Correta! P(X=2) = (1−0,25)¹·0,25 = 0,75·0,25 = 0,1875 e E(X) = 1/0,25 = 4,0.",
                "Incorreta: 0,0625 = 0,25² seria duas vitórias seguidas.",
                "Incorreta: multiplicou por 2 sem motivo (só existe uma ordem FS para o 1º sucesso na 2ª tentativa).",
                "Incorreta: E(X) = 1/p = 4, não (1−p)/p = 3.",
                "Incorreta: valores incompatíveis com p = 0,25."
            ]
        },
        {
            "id": "pe-s3-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Distribuição Hipergeométrica sem reposição",
            "prompt": "<p>De um grupo de $N = 8$ desenvolvedores, dos quais $M = 3$ são especialistas em segurança, escolhe-se uma dupla ($n = 2$) ao acaso sem reposição. Qual é a probabilidade de ambos os escolhidos serem especialistas em segurança?</p>",
            "code": "",
            "options": [
                "0,1406",
                "0,1071",
                "0,3750",
                "0,2143",
                "0,5357"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: 0,1406 = (3/8)² usa Binomial (com reposição).",
                "Correta! P(X=2) = C(3,2)·C(5,0)/C(8,2) = 3/28 ≈ 0,1071.",
                "Incorreta: 3/8 = 0,3750 é a probabilidade para apenas 1 desenvolvedor.",
                "Incorreta: 6/28 ≈ 0,2143 não corresponde a C(3,2) = 3.",
                "Incorreta: 15/28 ≈ 0,5357 é P(X = 1) = C(3,1)·C(5,1)/28."
            ]
        },
        {
            "id": "pe-s3-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Distribuição de Poisson: FMP e desvio-padrão",
            "prompt": "<p>Seja $X \\sim \\text{Poisson}(\\lambda = 4)$. Sabendo que $e^{-4} \\approx 0{,}018316$, quanto valem $P(X = 1)$ e o desvio-padrão $\\sigma_X$, respectivamente?</p>",
            "code": "",
            "options": [
                "0,0183 e 4,0",
                "0,0733 e 4,0",
                "0,1465 e 2,0",
                "0,0733 e 2,0",
                "0,0916 e 2,0"
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: 0,0183 é P(X=0) e 4,0 é a variância, não o desvio-padrão.",
                "Incorreta: 4,0 é Var(X) = λ; o desvio-padrão é √λ = 2,0.",
                "Incorreta: 0,1465 = 8·e⁻⁴ é P(X = 2).",
                "Correta! P(X=1) = 4·e⁻⁴ ≈ 0,0733 e σ_X = √4 = 2,0.",
                "Incorreta: 0,0916 = 5·e⁻⁴ é P(X ≤ 1)."
            ]
        },
        {
            "id": "pe-s3-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Aproximação de Poisson à Binomial",
            "prompt": "<p>Em uma transmissão de $n = 500$ blocos independentes, cada bloco tem probabilidade $p = 0{,}004$ de corrupção. Usando a aproximação de Poisson ($e^{-2} \\approx 0{,}1353$), qual é a probabilidade aproximada de nenhum bloco ser corrompido?</p>",
            "code": "",
            "options": [
                "0,2707",
                "0,1353",
                "0,8647",
                "0,0183",
                "0,3679"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: 0,2707 = 2·e⁻² é P(X = 1) ou P(X = 2).",
                "Correta! λ = n·p = 500·0,004 = 2,0, logo P(X = 0) ≈ e⁻² ≈ 0,1353.",
                "Incorreta: 0,8647 = 1 − e⁻² é P(X ≥ 1).",
                "Incorreta: 0,0183 é e⁻⁴.",
                "Incorreta: 0,3679 é e⁻¹."
            ]
        },
        {
            "id": "pe-s3-q11",
            "part": 2,
            "type": "calc",
            "points": 1.25,
            "title": "Cálculo Binomial: Falhas em Lote de Testes",
            "prompt": "<p>Em um pipeline de CI, executam-se $n = 5$ testes independentes de integração, cada um com probabilidade $p = 0{,}30$ de falhar por instabilidade de rede. Seja $X \\sim \\text{Bin}(5; 0{,}30)$ o número de testes que falham. Calcule $P(X \\ge 2)$. <em>Informe a resposta numérica com 4 casas decimais (ex.: 0.4718).</em></p>",
            "numericAnswer": 0.4718,
            "tolerance": 0.002,
            "solutionNote": "P(X = 0) = 0,7⁵ = 0,16807; P(X = 1) = 5·0,3·0,7⁴ = 0,36015; P(X ≥ 2) = 1 − (0,16807 + 0,36015) = 0,47178 ≈ 0,4718."
        },
        {
            "id": "pe-s3-q12",
            "part": 2,
            "type": "calc",
            "points": 1.25,
            "title": "Cálculo em Processo de Poisson: Taxa Escalonada",
            "prompt": "<p>Alertas de latência chegam a um painel de monitoramento segundo um Processo de Poisson à taxa média de $1{,}5$ alertas por minuto. Calcule a probabilidade de ocorrerem <strong>pelo menos 2 alertas</strong> em uma janela de $t = 2$ minutos. (Use $e^{-3} \\approx 0{,}049787$.) <em>Informe o resultado com 4 casas decimais.</em></p>",
            "numericAnswer": 0.8009,
            "tolerance": 0.002,
            "solutionNote": "λ = 1,5 × 2 = 3,0. P(N ≤ 1) = e⁻³(1 + 3) = 4·0,049787 = 0,199148. Logo P(N ≥ 2) = 1 − 0,199148 = 0,800852 ≈ 0,8009."
        },
        {
            "id": "pe-s3-q13",
            "part": 2,
            "type": "trace",
            "points": 1.25,
            "title": "Rastreio Combinatório: Distribuição Hipergeométrica",
            "prompt": "<p>Um repositório possui $N = 10$ <em>pull requests</em> abertos, sendo $M = 3$ críticos e $7$ comuns. Um revisor seleciona $n = 4$ <em>pull requests</em> distintos ao acaso (sem reposição). Seja $X$ o número de PRs críticos selecionados.</p>",
            "partAPrompt": "Parte A (0,75 pt): Informe o valor decimal exato de P(X = 2) (ex.: 0.30).",
            "partAPoints": 0.75,
            "expectedOutput": "0.3",
            "partBPrompt": "Parte B (0,50 pt): Explique passo a passo os valores de C(3,2), C(7,2) e C(10,4), e indique E(X) dessa amostra.",
            "partBPoints": 0.5,
            "partBKeywords": ["hipergeometrica", "reposicao", "63", "210", "1.2", "combinacao"],
            "partBModel": "Trata-se de uma Hipergeométrica(N=10, M=3, n=4) por ser amostragem sem reposição. Temos C(3,2)=3 modos de escolher 2 PRs críticos, C(7,2)=21 modos de escolher 2 PRs comuns (numerador 3×21=63) e C(10,4)=210 amostras totais, resultando em P(X=2)=63/210=0,30. A esperança é E(X) = n·(M/N) = 4·(3/10) = 1,2.",
            "traceSteps": [
                "Identificar modelo sem reposição: X ~ Hipergeom(N=10, M=3, n=4).",
                "Calcular C(3, 2) = 3 e C(7, 2) = 21 ⇒ numerador = 3 × 21 = 63.",
                "Calcular denominador C(10, 4) = (10×9×8×7)/24 = 210.",
                "Dividir: P(X = 2) = 63 / 210 = 3 / 10 = 0,30.",
                "Esperança: E(X) = 4 × (3/10) = 1,2 PRs críticos."
            ]
        },
        {
            "id": "pe-s3-q14",
            "part": 2,
            "type": "interpret",
            "points": 1.25,
            "title": "Diagnóstico de Modelo Discreto em Engenharia de Sistemas",
            "prompt": "<p>Um engenheiro de confiabilidade precisa modelar <strong>o número de pacotes corrompidos</strong> em uma transmissão contínua de $n = 10.000$ pacotes independentes, onde cada pacote tem probabilidade $p = 0{,}0003$ de falha. Ele quer um modelo simples para calcular $P(X \\le 2)$ rapidamente à mão.</p>",
            "partAPrompt": "Parte A (0,75 pt): Qual distribuição aproximadora deve ser usada (nome do modelo e valor de seu parâmetro)? Ex.: Poisson(3)",
            "partAPoints": 0.75,
            "expectedOutput": "Poisson(3)",
            "partBPrompt": "Parte B (0,50 pt): Justifique por que essa aproximação é válida (critérios de n e p) e compare a variância exata da Binomial com a variância do modelo aproximador.",
            "partBPoints": 0.5,
            "partBKeywords": ["poisson", "binomial", "pequeno", "lambda", "variancia", "grande"],
            "partBModel": "O fenômeno exato segue Bin(n=10000, p=0,0003), mas como n é muito grande (n ≥ 20) e p é muito pequeno (p ≤ 0,05), aplica-se a aproximação por Poisson(λ = np = 10000 × 0,0003 = 3). A variância exata da Binomial é np(1−p) = 3 × 0,9997 = 2,9991, praticamente idêntica à variância λ = 3 da Poisson.",
            "traceSteps": [
                "Modelo exato: Bin(n = 10.000, p = 0,0003).",
                "Critério de aproximação: n grande (10.000 ≥ 20) e p pequeno (0,0003 ≤ 0,05).",
                "Parâmetro λ = n·p = 10.000 × 0,0003 = 3 ⇒ Poisson(3).",
                "Comparação das variâncias: Var_Bin = 2,9991 vs. Var_Poisson = 3,0000 (erro < 0,03%)."
            ]
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo pe-discretas."""
    return {
        "topics": TOPICS_PE3,
        "mcqs": MCQS_PE3,
        "certo_errado": CE_PE3,
        "classical": CLASSICAL_PE3,
        "simulado": SIMULADO_PE3,
    }
