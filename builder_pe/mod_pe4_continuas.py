"""Módulo 4 de PE — Variáveis Aleatórias Contínuas e Normal (Frente PE II)."""
from __future__ import annotations


TOPICS_PE4 = [
    {
        "id": "pe-4-1",
        "num": "4.1",
        "title": "Da VAD à VAC: Função Densidade de Probabilidade f(x)",
        "pdfRef": "BM6 Cap. 7 (7.1, pp. 163-166; PDF pp. 180-183); FM6 (Distribuições Contínuas)",
        "summary": "Compreenda a passagem das variáveis discretas para as contínuas e o papel da função densidade $f(x)$ na atribuição de probabilidades por área sob a curva.",
        "conceptHtml": (
            "<p>Enquanto uma <strong>Variável Aleatória Discreta (VAD)</strong> assume valores enumeráveis com massas pontuais $p(x_i) = P(X = x_i)$, "
            "uma <strong>Variável Aleatória Contínua (VAC)</strong> assume valores em intervalos reais não enumeráveis — como tempo de resposta em milissegundos, temperatura de CPU ou distância.</p>"
            "<p>Para modelar uma VAC $X$, substituímos a função de probabilidade pontual pela <strong>Função Densidade de Probabilidade (FDP)</strong> $f(x)$, que satisfaz $f(x) \\ge 0$ para todo $x \\in \\mathbb{R}$. "
            "A probabilidade de $X$ cair em um intervalo $[a, b]$ é dada pela <strong>área</strong> sob a curva de $f(x)$:</p>"
            "<p>$$P(a \\le X \\le b) = \\int_a^b f(x)\\,dx$$</p>"
            "<p><strong>Analogia:</strong> Pense em uma barra metálica de massa total $1\\text{ kg}$. A função densidade $f(x)$ indica a concentração de massa (em kg/metro) em cada ponto $x$: "
            "um ponto isolado tem massa zero, mas qualquer segmento $[a, b]$ possui massa igual à integral da densidade nesse trecho.</p>"
            "<p><strong>Ponte com ADS:</strong> Ao construir um histograma de latências de uma API com classes cada vez mais estreitas e área total normalizada para $1$, "
            "o contorno suave dos retângulos converge para a curva da FDP $f(x)$ usada em monitoramento de APM.</p>"
        ),
        "language": "math",
        "code": """# Exemplo: Determinar constante k e P(1 <= X <= 2)
Dada f(x) = k*x para 0 <= x <= 2, e f(x) = 0 fora desse intervalo:

Passo 1 — Impor área total = 1 (normalização):
  ∫[0..2] (k * x) dx = 1
  k * [x² / 2] de 0 até 2 = 1
  k * (4/2 - 0) = 2k = 1  =>  k = 0,5

Passo 2 — Calcular probabilidade no intervalo [1, 2]:
  P(1 <= X <= 2) = ∫[1..2] 0,5*x dx
                 = 0,5 * [x² / 2] de 1 até 2
                 = 0,25 * (2² - 1²) = 0,25 * 3 = 0,75 (75%)""",
        "logicSteps": [
            "Identifique o suporte onde $f(x) > 0$ e verifique que $f(x) \\ge 0$ em todo $\\mathbb{R}$.",
            "Use a condição de normalização $\\int_{-\\infty}^{+\\infty} f(x)\\,dx = 1$ para encontrar eventuais constantes desconhecidas ($k$).",
            "Calcule probabilidades de intervalos integrando a densidade: $P(a \\le X \\le b) = \\int_a^b f(x)\\,dx$."
        ],
        "pitfall": (
            "Confundir o valor da densidade $f(x)$ com probabilidade: $f(x)$ é uma <em>taxa de probabilidade por unidade de $x$</em>, podendo inclusive ser maior que $1$ "
            "(desde que a área total sob a curva seja exatamente $1$)."
        ),
        "memoryDiagram": {
            "caption": "Transição de VAD (soma discreta) para VAC (integral contínua de densidade).",
            "cells": [
                {"idx": 0, "addr": "VAD (Cap. 6)", "val": "P(X ∈ A) = Σ p(xᵢ)", "tag": "Massa pontual"},
                {"idx": 1, "addr": "VAC (Cap. 7)", "val": "P(a ≤ X ≤ b) = ∫ₐᵇ f(x) dx", "tag": "Área sob f(x)"},
                {"idx": 2, "addr": "Restrição FDP", "val": "f(x) ≥ 0 e ∫ f(x) dx = 1", "tag": "Axiomas contínuos"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-1",
                "tabLabel": "Normalização FDP",
                "badge": "VAC • Integral",
                "title": "Encontrando k e integrando P(1 <= X <= 2) em f(x) = k·x",
                "desc": "Acompanhe passo a passo a normalização da FDP e o cálculo de probabilidade por área.",
                "kind": "1d",
                "codeLines": [
                    "Definir f(x) = k*x em [0, 2]",
                    "Resolver ∫[0..2] k*x dx = 1",
                    "Calcular P(1 <= X <= 2) = ∫[1..2] 0.5*x dx"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"suporte": "[0, 2]", "f(x)": "k * x", "k": "?"},
                        "note": "f(x) >= 0 exige k > 0 no intervalo [0, 2].",
                        "cells": [
                            {"idx": 0, "addr": "Suporte", "label": "domínio", "val": "[0, 2]", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "FDP", "label": "f(x)", "val": "k*x", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"integral": "k * (2²/2 - 0)", "equacao": "2k = 1", "k": "0.5"},
                        "note": "A área do triângulo de base 2 e altura 2k deve valer 1, logo k = 0,5.",
                        "cells": [
                            {"idx": 0, "addr": "Área [0,2]", "label": "∫ f(x)dx", "val": "2k = 1", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Parâmetro", "label": "k", "val": "0.5", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"k": "0.5", "F(2)-F(1)": "0.25*(4 - 1)", "P(1<=X<=2)": "0.75"},
                        "note": "A probabilidade entre 1 e 2 corresponde a 75% da área total sob f(x).",
                        "cells": [
                            {"idx": 0, "addr": "F(1)", "label": "área [0,1]", "val": "0.25", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "P(1≤X≤2)", "label": "área [1,2]", "val": "0.75", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-4-2",
        "num": "4.2",
        "title": "Propriedades da FDP: Área Total = 1 e P(X = c) = 0",
        "pdfRef": "BM6 Cap. 7 (7.1, pp. 164-166; PDF pp. 181-183)",
        "summary": "Entenda por que a probabilidade pontual $P(X = c)$ é nula em variáveis contínuas e por que extremos abertos e fechados têm a mesma probabilidade.",
        "conceptHtml": (
            "<p>Para qualquer função densidade $f(x)$ válida, duas propriedades axiomáticas definem seu comportamento:</p>"
            "<ul>"
            "<li><strong>Não negatividade e área unitária:</strong> $f(x) \\ge 0$ para todo $x \\in \\mathbb{R}$ e $\\int_{-\\infty}^{+\\infty} f(x)\\,dx = 1$.</li>"
            "<li><strong>Probabilidade pontual nula:</strong> Para qualquer constante real $c$,</li>"
            "</ul>"
            "<p>$$P(X = c) = \\int_c^c f(x)\\,dx = 0$$</p>"
            "<p>Como consequência direta de $P(X = a) = P(X = b) = 0$, a inclusão ou exclusão das fronteiras de um intervalo não altera sua probabilidade:</p>"
            "<p>$$P(a \\le X \\le b) = P(a < X \\le b) = P(a \\le X < b) = P(a < X < b)$$</p>"
            "<p><strong>Analogia:</strong> Qual é a área de um segmento de reta vertical de largura zero sob uma curva? Zero! Apesar de $P(X = c) = 0$, "
            "o evento $\\{X = c\\}$ <em>não é impossível</em> — apenas tem probabilidade zero em um contínuo de infinitos valores não enumeráveis.</p>"
            "<p><strong>Ponte com ADS:</strong> Em medições contínuas de latência (tempo real), perguntar a probabilidade de uma requisição durar <em>exatamente</em> $120{,}000000\\dots\\text{ ms}$ resulta em $0$; "
            "em SLAs reais, medimos sempre faixas de intervalo, como $P(X \\le 200\\text{ ms})$.</p>"
        ),
        "language": "math",
        "code": """# Verificação de FDP válida e consequências de P(X = c) = 0
Exemplo 1: f(x) = (3/8)*x² para 0 <= x <= 2 (0 fora)
  1) f(x) >= 0 em todo R? Sim, (3/8)*x² >= 0.
  2) ∫[0..2] (3/8)*x² dx = (3/8) * [x³/3] de 0 a 2 = (1/8) * (8 - 0) = 1. (Válida!)
  3) P(X = 1) = ∫[1..1] f(x) dx = 0.
  4) P(1 < X < 2) = P(1 <= X <= 2) = (1/8)*(8 - 1) = 7/8 = 0,875.

Exemplo 2 (Densidade > 1):
  X ~ U(0; 0,25)  =>  f(x) = 4 para 0 <= x <= 0,25.
  Note que f(0,1) = 4 > 1, mas Área = 4 * 0,25 = 1 (FDP perfeitamente válida!).""",
        "logicSteps": [
            "Teste sempre as duas condições de validade: $f(x) \\ge 0$ em todo $\\mathbb{R}$ e $\\int_{-\\infty}^{+\\infty} f(x)\\,dx = 1$.",
            "Lembre-se de que $P(X = c) = 0$ implica igualdade entre intervalos abertos ($<$), fechados ($\\le$) e semiabertos.",
            "Nunca confunda $f(x) > 1$ com erro: densidades altas em intervalos estreitos (largura $< 1$) são comuns e válidas."
        ],
        "pitfall": (
            "Achar que $P(X = c) = 0$ significa que o valor $c$ é impossível de ocorrer, ou rejeitar uma FDP apenas porque $f(x) > 1$ em um subintervalo estreito."
        ),
        "memoryDiagram": {
            "caption": "Invariância dos extremos na VAC e diferença entre f(x) (altura) e P (área).",
            "cells": [
                {"idx": 0, "addr": "Ponto isolado", "val": "P(X = c) = 0", "tag": "Largura dx = 0"},
                {"idx": 1, "addr": "Intervalos", "val": "P(a < X < b) = P(a ≤ X ≤ b)", "tag": "Fronteiras têm prob. 0"},
                {"idx": 2, "addr": "Altura f(x)", "val": "Pode ser > 1 (ex.: U(0; 0,25))", "tag": "Apenas área total = 1"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-2",
                "tabLabel": "Validade e Fronteiras",
                "badge": "FDP • Propriedades",
                "title": "Testando f(x) = (3/8)x² e fronteiras em [1, 2]",
                "desc": "Verifique a normalização, o ponto isolado X = 1 e a equivalência entre aberto e fechado.",
                "kind": "1d",
                "codeLines": [
                    "Checar f(x) >= 0 em [0, 2]",
                    "Calcular ∫[0..2] (3/8)x² dx",
                    "Avaliar P(X = 1) e P(1 < X < 2)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"min_f": "0 (em x=0)", "max_f": "1.5 (em x=2)", "nao_negativa": "true"},
                        "note": "Embora f(2) = 1,5 > 1, a função é não negativa em todo R.",
                        "cells": [
                            {"idx": 0, "addr": "x=0", "label": "f(0)", "val": "0.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "x=2", "label": "f(2)", "val": "1.5 (>1 OK)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"primitiva": "x³/8", "area_total": "8/8 - 0 = 1.0"},
                        "note": "A integral em todo o suporte resulta exatamente em 1.",
                        "cells": [
                            {"idx": 0, "addr": "[0, 2]", "label": "∫ f(x)dx", "val": "1.000", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"P(X=1)": "0", "P(1<X<2)": "0.875", "P(1<=X<=2)": "0.875"},
                        "note": "Remover x=1 e x=2 não muda a integral; ambos os intervalos valem 0,875.",
                        "cells": [
                            {"idx": 0, "addr": "Ponto x=1", "label": "P(X=1)", "val": "0.000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Intervalo", "label": "P(1<X<2)", "val": "0.875", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-4-3",
        "num": "4.3",
        "title": "Função Acumulada F(x) e Quantis / Mediana",
        "pdfRef": "BM6 Cap. 7 (7.3 & 7.8, pp. 170-173, 193-195; PDF pp. 187-190, 210-212)",
        "summary": "Relacione a função de distribuição acumulada $F(x)$ com a densidade $f(x)$ por integração e derivação, e encontre quantis como a mediana e os quartis.",
        "conceptHtml": (
            "<p>A <strong>Função de Distribuição Acumulada (FDA)</strong> de uma VAC $X$ é definida para todo $x \\in \\mathbb{R}$ como a probabilidade acumulada até $x$:</p>"
            "<p>$$F(x) = P(X \\le x) = \\int_{-\\infty}^{x} f(t)\\,dt$$</p>"
            "<p>Pelo Teorema Fundamental do Cálculo, nos pontos onde $F$ é derivável recuperamos a densidade: $f(x) = F'(x)$. Além disso, "
            "$F(x)$ é contínua, não decrescente, com $\\lim_{x\\to -\\infty} F(x) = 0$ e $\\lim_{x\\to +\\infty} F(x) = 1$, e permite calcular intervalos sem reintegrar:</p>"
            "<p>$$P(a < X \\le b) = F(b) - F(a)$$</p>"
            "<p>Um <strong>quantil de ordem $p$</strong> ($p \\in (0, 1)$), denotado por $q_p$, é o valor que satisfaz $F(q_p) = p$. Em particular, a <strong>mediana</strong> $Md = q_{0{,}5}$ satisfaz $F(Md) = 0{,}5$, "
            "o 1º quartil $Q_1 = q_{0{,}25}$ satisfaz $F(Q_1) = 0{,}25$ e o 3º quartil $Q_3 = q_{0{,}75}$ satisfaz $F(Q_3) = 0{,}75$.</p>"
            "<p><strong>Ponte com ADS:</strong> Métricas de SLA como <em>p50</em> (mediana), <em>p95</em> e <em>p99</em> de latência são exatamente os quantis $q_{0{,}50}$, $q_{0{,}95}$ e $q_{0{,}99}$ obtidos invertendo $F(x) = p$.</p>"
        ),
        "language": "math",
        "code": """# Construção de F(x) e cálculo da Mediana e Quartil Q3
Dada f(x) = 2x para 0 <= x <= 1 (e 0 fora):

1) Função Acumulada F(x) por partes:
   • x < 0:      F(x) = 0
   • 0 <= x <= 1: F(x) = ∫[0..x] 2t dt = [t²]₀ˣ = x²
   • x > 1:      F(x) = 1

2) Probabilidade via F(x):
   P(0,3 <= X <= 0,8) = F(0,8) - F(0,3) = 0,8² - 0,3² = 0,64 - 0,09 = 0,55

3) Mediana (p = 0,50) e Q3 (p = 0,75):
   F(Md) = 0,50  =>  Md² = 0,50  =>  Md = √0,50 ≈ 0,7071
   F(Q3) = 0,75  =>  Q3² = 0,75  =>  Q3 = √0,75 ≈ 0,8660""",
        "logicSteps": [
            "Integre $f(t)$ desde o limite inferior do suporte até $x$ para montar $F(x)$ por partes (sem esquecer $F(x)=0$ antes do suporte e $F(x)=1$ após o suporte).",
            "Para achar $P(a \\le X \\le b)$, subtraia diretamente $F(b) - F(a)$.",
            "Para achar o quantil $q_p$ (como mediana $p=0{,}5$), resolva a equação $F(q_p) = p$ dentro do suporte válido."
        ],
        "pitfall": (
            "Esquecer os ramos externos de $F(x)$ ($0$ para $x < a$ e $1$ para $x > b$), ou tentar derivar $F(x)$ sem verificar se $F(x)$ é válida (contínua, não decrescente e indo de $0$ a $1$)."
        ),
        "memoryDiagram": {
            "caption": "Ciclo Cálculo-Probabilidade: f(x) integra para F(x); F(x) deriva para f(x) e inverte para quantis.",
            "cells": [
                {"idx": 0, "addr": "FDP → FDA", "val": "F(x) = ∫₋∞ˣ f(t) dt", "tag": "Integração acumulada"},
                {"idx": 1, "addr": "FDA → FDP", "val": "f(x) = dF(x)/dx", "tag": "Derivação no suporte"},
                {"idx": 2, "addr": "FDA → Quantil", "val": "F(qₚ) = p  ⇒  qₚ = F⁻¹(p)", "tag": "Mediana quando p = 0,5"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-3",
                "tabLabel": "F(x) e Quantis",
                "badge": "FDA • Inversão",
                "title": "De f(x) = 2x em [0,1] até Mediana e P(0,3 ≤ X ≤ 0,8)",
                "desc": "Acompanhe a obtenção da FDA e sua aplicação em intervalos e quantis.",
                "kind": "1d",
                "codeLines": [
                    "Integrar F(x) = ∫[0..x] 2t dt",
                    "Avaliar F(0.8) - F(0.3)",
                    "Inverter F(Md) = 0.50"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"F(x<0)": "0", "F(0<=x<=1)": "x²", "F(x>1)": "1"},
                        "note": "F(x) cresce continuamente de F(0)=0 até F(1)=1.",
                        "cells": [
                            {"idx": 0, "addr": "x < 0", "label": "F(x)", "val": "0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "[0, 1]", "label": "F(x)", "val": "x²", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "x > 1", "label": "F(x)", "val": "1", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"F(0.8)": "0.64", "F(0.3)": "0.09", "diferenca": "0.55"},
                        "note": "Evita reintegrar: F(0,8) - F(0,3) = 0,64 - 0,09 = 0,55.",
                        "cells": [
                            {"idx": 0, "addr": "F(0.3)", "label": "0.3²", "val": "0.09", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "F(0.8)", "label": "0.8²", "val": "0.64", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Prob", "label": "F(0.8)-F(0.3)", "val": "0.55", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"equacao": "Md² = 0.50", "Md": "0.7071"},
                        "note": "Como Md > 0,5, a distribuição f(x)=2x tem assimetria negativa (concentrada perto de 1).",
                        "cells": [
                            {"idx": 0, "addr": "Alvo p", "label": "p", "val": "0.50", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Quantil", "label": "Md = √0.5", "val": "0.7071", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-4-4",
        "num": "4.4",
        "title": "Esperança Matemática e Variância de VAs Contínuas",
        "pdfRef": "BM6 Cap. 7 (7.2, pp. 167-170; PDF pp. 184-187)",
        "summary": "Calcule média $E(X)$, variância $\\text{Var}(X)$ e desvio-padrão $\\sigma$ substituindo os somatórios discretos por integrais ponderadas pela densidade $f(x)$.",
        "conceptHtml": (
            "<p>Para uma VAC $X$ com densidade $f(x)$, o <strong>valor esperado (esperança)</strong> e a <strong>variância</strong> generalizam diretamente as definições discretas de BM6 Cap. 6 trocando $\\sum$ por $\\int$:</p>"
            "<p>$$\\mu = E(X) = \\int_{-\\infty}^{+\\infty} x\\,f(x)\\,dx \\qquad E(X^2) = \\int_{-\\infty}^{+\\infty} x^2\\,f(x)\\,dx$$</p>"
            "<p>$$\\sigma^2 = \\text{Var}(X) = E\\big[(X - \\mu)^2\\big] = E(X^2) - [E(X)]^2 \\qquad \\sigma = \\sqrt{\\text{Var}(X)}$$</p>"
            "<p>As propriedades lineares da Cap. 6 permanecem idênticas para $Y = aX + b$: $E(aX + b) = aE(X) + b$ e $\\text{Var}(aX + b) = a^2\\text{Var}(X)$.</p>"
            "<p><strong>Analogia:</strong> A esperança $E(X)$ é o <em>centro de gravidade</em> da lâmina definida pela curva $f(x)$, e a variância $\\text{Var}(X)$ é o <em>momento de inércia</em> em torno desse centro.</p>"
            "<p><strong>Ponte com ADS:</strong> Se um algoritmo tem custo de tempo contínuo $X$ (em segundos) e o hardware novo acelera e adiciona um overhead fixo ($Y = 0{,}5X + 0{,}2$), "
            "a nova média é $0{,}5E(X) + 0{,}2$ e o novo desvio-padrão cai exatamente pela metade ($0{,}5\\sigma$).</p>"
        ),
        "language": "math",
        "code": """# Esperança e Variância de f(x) = 2x em [0, 1]
Passo 1 — Esperança E(X):
  E(X) = ∫[0..1] x * (2x) dx = ∫[0..1] 2x² dx = [2x³ / 3]₀¹ = 2/3 ≈ 0,6667

Passo 2 — Segundo momento E(X²):
  E(X²) = ∫[0..1] x² * (2x) dx = ∫[0..1] 2x³ dx = [2x⁴ / 4]₀¹ = 1/2 = 0,5000

Passo 3 — Variância e Desvio-Padrão:
  Var(X) = E(X²) - [E(X)]² = 1/2 - (2/3)² = 1/2 - 4/9 = 1/18 ≈ 0,0556
  σ = √(1/18) ≈ 0,2357

Passo 4 — Transformação linear Y = 3X + 10:
  E(Y) = 3*(2/3) + 10 = 12
  Var(Y) = 3² * (1/18) = 9/18 = 0,5""",
        "logicSteps": [
            "Calcule $E(X) = \\int x f(x)\\,dx$ integrando apenas sobre o suporte onde $f(x) > 0$.",
            "Calcule $E(X^2) = \\int x^2 f(x)\\,dx$ e use o atalho algébrico $\\text{Var}(X) = E(X^2) - [E(X)]^2$.",
            "Em transformações $Y = aX + b$, lembre que a constante $b$ desloca a média, mas é eliminada na variância ($a^2\\text{Var}(X)$)."
        ],
        "pitfall": (
            "Integrar apenas $f(x)$ em vez de $x\\,f(x)$ ao calcular $E(X)$, ou esquecer de elevar $a$ ao quadrado em $\\text{Var}(aX+b) = a^2\\text{Var}(X)$ (ou subtrair $E(X)$ sem elevá-lo ao quadrado na fórmula de $\\text{Var}(X)$)."
        ),
        "memoryDiagram": {
            "caption": "Fórmulas de momentos contínuos e invariância de translação da variância.",
            "cells": [
                {"idx": 0, "addr": "1º Momento", "val": "E(X) = ∫ x·f(x) dx", "tag": "Centro de massa"},
                {"idx": 1, "addr": "Atalho Var", "val": "Var(X) = E(X²) - [E(X)]²", "tag": "Sempre ≥ 0"},
                {"idx": 2, "addr": "Y = aX + b", "val": "E(Y)=aE(X)+b | Var(Y)=a²Var(X)", "tag": "b não altera dispersão"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-4",
                "tabLabel": "Momentos Contínuos",
                "badge": "E(X) • Var(X)",
                "title": "Calculando média e variância de f(x) = 2x em [0, 1]",
                "desc": "Acompanhe E(X), E(X²), Var(X) e a transformação Y = 3X + 10.",
                "kind": "1d",
                "codeLines": [
                    "E(X) = ∫[0..1] 2x² dx",
                    "E(X²) = ∫[0..1] 2x³ dx",
                    "Var(X) = E(X²) - [E(X)]²",
                    "Aplicar Y = 3X + 10"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"integrando": "2x²", "E(X)": "2/3 (0.6667)"},
                        "note": "Multiplica f(x)=2x por x e integra em [0, 1], obtendo 2/3.",
                        "cells": [
                            {"idx": 0, "addr": "Momento 1", "label": "E(X)", "val": "0.6667", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"integrando": "2x³", "E(X²)": "1/2 (0.5000)"},
                        "note": "Multiplica f(x)=2x por x² e integra em [0, 1], obtendo 0,5.",
                        "cells": [
                            {"idx": 0, "addr": "Momento 1", "label": "E(X)", "val": "0.6667", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Momento 2", "label": "E(X²)", "val": "0.5000", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"[E(X)]²": "4/9 (0.4444)", "Var(X)": "1/18 (0.0556)", "sigma": "0.2357"},
                        "note": "Var(X) = 1/2 - 4/9 = 1/18 ≈ 0,0556 (sempre não negativa).",
                        "cells": [
                            {"idx": 0, "addr": "E(X²)", "label": "0.5", "val": "0.5000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Var(X)", "label": "1/18", "val": "0.0556", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "σ", "label": "√Var", "val": "0.2357", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"E(Y)": "3*(2/3)+10 = 12", "Var(Y)": "9*(1/18) = 0.5"},
                        "note": "A soma +10 desloca a média para 12, mas apenas o fator 3²=9 escala a variância.",
                        "cells": [
                            {"idx": 0, "addr": "E(Y)", "label": "3E(X)+10", "val": "12.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Var(Y)", "label": "9·Var(X)", "val": "0.50", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-4-5",
        "num": "4.5",
        "title": "Modelo Uniforme Contínuo U(a, b)",
        "pdfRef": "BM6 Cap. 7 (7.4.1, pp. 174-176; PDF pp. 191-193)",
        "summary": "Domine a distribuição retangular $U(a, b)$ — densidade constante, cálculo geométrico de probabilidades e fórmulas de média e variância.",
        "conceptHtml": (
            "<p>Uma variável $X$ segue o modelo <strong>Uniforme Contínuo</strong> no intervalo $[a, b]$ ($a < b$), denotado por $X \\sim U(a, b)$, "
            "quando todos os subintervalos de mesmo comprimento dentro de $[a, b]$ possuem a mesma probabilidade. Sua FDP forma um retângulo de altura constante:</p>"
            "<p>$$f(x) = \\begin{cases} \\dfrac{1}{b-a}, & a \\le x \\le b \\\\ 0, & \\text{caso contrário} \\end{cases} \\qquad F(x) = \\begin{cases} 0, & x < a \\\\ \\dfrac{x-a}{b-a}, & a \\le x \\le b \\\\ 1, & x > b \\end{cases}$$</p>"
            "<p>Suas medidas-resumo possuem fórmulas fechadas muito cobradas em prova:</p>"
            "<p>$$E(X) = \\frac{a + b}{2} \\qquad \\text{Var}(X) = \\frac{(b - a)^2}{12} \\qquad \\sigma = \\frac{b - a}{\\sqrt{12}}$$</p>"
            "<p><strong>Ponte com ADS:</strong> O gerador pseudoaleatório padrão <code>Math.random()</code> (Java/JS) ou <code>random.random()</code> (Python) produz amostras de $U(0, 1)$, que servem de base para simular qualquer outra distribuição (BM6 Cap. 9) e para modelar o atraso de espera quando um worker faz <em>polling</em> periódico a cada $T$ segundos.</p>"
        ),
        "language": "math",
        "code": """# Modelo Uniforme Contínuo U(a, b) — Polling de Fila
Um cron job verifica a fila exatamente a cada 10 segundos.
Uma requisição chega em um instante aleatório -> espera X ~ U(0, 10) s.

1) Densidade:
   f(x) = 1 / (10 - 0) = 0,10  para 0 <= x <= 10.

2) Média e Variância:
   E(X)   = (0 + 10) / 2 = 5,0 s
   Var(X) = (10 - 0)² / 12 = 100 / 12 ≈ 8,3333 s²
   σ      = 10 / √12 ≈ 2,8868 s

3) Probabilidade de esperar entre 2 s e 6 s:
   P(2 <= X <= 6) = (6 - 2) / (10 - 0) = 4 / 10 = 0,40 (40%)

4) Percentil 90 (p90):
   (x - 0) / 10 = 0,90  =>  p90 = 9,0 s""",
        "logicSteps": [
            "Identifique os extremos $a$ e $b$; a densidade constante vale $1/(b-a)$ e qualquer probabilidade dentro de $[a, b]$ é apenas a razão de comprimentos $(d - c)/(b - a)$.",
            "Lembre o denominador $12$ da variância $\\text{Var}(X) = (b - a)^2 / 12$ (diferente de $1/12$ ou $n^2-1$ da uniforme discreta).",
            "A mediana coincide com a média $(a+b)/2$ devido à simetria perfeita do retângulo."
        ],
        "pitfall": (
            "Trocar o denominador $12$ de $\\text{Var}(X) = \\frac{(b-a)^2}{12}$ por $2$, $4$ ou $6$, ou esquecer de limitar a probabilidade à interseção com $[a, b]$ (ex.: para $U(0, 10)$, $P(X > 8)$ é $(10-8)/10 = 0{,}2$, e $P(X > 12) = 0$)."
        ),
        "memoryDiagram": {
            "caption": "Geometria retangular da Uniforme Contínua U(a, b): base (b - a), altura 1/(b - a).",
            "cells": [
                {"idx": 0, "addr": "FDP U(a,b)", "val": "f(x) = 1 / (b - a)", "tag": "Altura do retângulo"},
                {"idx": 1, "addr": "Média", "val": "E(X) = (a + b) / 2", "tag": "Ponto médio = Mediana"},
                {"idx": 2, "addr": "Variância", "val": "Var(X) = (b - a)² / 12", "tag": "Divisor clássico 12"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-5",
                "tabLabel": "Polling U(0,10)",
                "badge": "Uniforme • Retângulo",
                "title": "Espera de polling X ~ U(0, 10): área e dispersão",
                "desc": "Calcule densidade, P(2 <= X <= 6) e Var(X) sem precisar montar integral.",
                "kind": "1d",
                "codeLines": [
                    "Definir a = 0, b = 10",
                    "Calcular f(x) = 1/(b - a)",
                    "Calcular P(2 <= X <= 6) = (6 - 2)/(10 - 0)",
                    "Calcular E(X) e Var(X)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"a": "0", "b": "10", "amplitude": "10"},
                        "note": "Intervalo de espera vai de 0 s até 10 s.",
                        "cells": [
                            {"idx": 0, "addr": "a", "label": "mín", "val": "0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "b", "label": "máx", "val": "10", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"f(x)": "1/10 = 0.10", "area_total": "10 * 0.10 = 1"},
                        "note": "Altura constante 0,10 em todo [0, 10].",
                        "cells": [
                            {"idx": 0, "addr": "Altura", "label": "f(x)", "val": "0.10", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"base_sub": "6 - 2 = 4", "P(2<=X<=6)": "4 * 0.10 = 0.40"},
                        "note": "Área do sub-retângulo [2, 6] é 4 × 0,10 = 0,40.",
                        "cells": [
                            {"idx": 0, "addr": "[2, 6]", "label": "base", "val": "4", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Prob", "label": "P(2≤X≤6)", "val": "0.40", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"E(X)": "5.0", "Var(X)": "100/12 = 8.3333", "sigma": "2.8868"},
                        "note": "Média 5,0 s e variância (10)²/12 ≈ 8,3333 s².",
                        "cells": [
                            {"idx": 0, "addr": "Média", "label": "E(X)", "val": "5.0 s", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Variância", "label": "Var(X)", "val": "8.3333", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-4-6",
        "num": "4.6",
        "title": "Modelo Exponencial(λ) e Conexão com Poisson",
        "pdfRef": "BM6 Cap. 7 (7.4.3, pp. 181-182; PDF pp. 198-199)",
        "summary": "Modele tempos entre eventos e vida útil de componentes com a distribuição Exponencial($\\lambda$), conectando sua taxa $\\lambda$ ao Processo de Poisson.",
        "conceptHtml": (
            "<p>Dizemos que $X \\ge 0$ segue uma distribuição <strong>Exponencial</strong> com parâmetro de taxa $\\lambda > 0$, denotada por $X \\sim \\text{Exp}(\\lambda)$, quando:</p>"
            "<p>$$f(x) = \\begin{cases} \\lambda e^{-\\lambda x}, & x \\ge 0 \\\\ 0, & x < 0 \\end{cases} \\qquad F(x) = P(X \\le x) = 1 - e^{-\\lambda x} \\quad (x \\ge 0)$$</p>"
            "<p>Consequentemente, a função de sobrevivência (cauda direita) assume forma fechada simples: $P(X > x) = e^{-\\lambda x}$. "
            "Sua esperança e desvio-padrão são idênticos e inversos à taxa $\\lambda$:</p>"
            "<p>$$E(X) = \\frac{1}{\\lambda} \\qquad \\text{Var}(X) = \\frac{1}{\\lambda^2} \\qquad \\sigma = \\frac{1}{\\lambda} \\qquad Md = \\frac{\\ln 2}{\\lambda}$$</p>"
            "<p><strong>Conexão com Processo de Poisson (BM6 Cap. 6 → Cap. 7):</strong> Se o número de requisições ou falhas em um intervalo de comprimento $t$ segue $\\text{Poisson}(\\lambda t)$, "
            "então o <em>tempo contínuo entre chegadas consecutivas</em> segue exatamente $\\text{Exp}(\\lambda)$!</p>"
            "<p><strong>Ponte com ADS:</strong> Se um balanceador recebe requisições segundo Poisson com taxa $\\lambda = 0{,}2\\text{ req/ms}$ (ou $200\\text{ req/s}$), "
            "o tempo médio entre requisições é $1/\\lambda = 5\\text{ ms}$ e a mediana é $\\ln(2)/0{,}2 \\approx 3{,}47\\text{ ms}$ (menor que a média por causa da assimetria à direita).</p>"
        ),
        "language": "math",
        "code": """# Exponencial(λ) — Tempo entre chegadas e confiabilidade
Cenário: Requisições chegam segundo Poisson à taxa λ = 0,2 req/s.
Logo, o tempo T entre chegadas segue T ~ Exp(λ = 0,2).

1) Média e Desvio-Padrão:
   E(T)   = 1 / 0,2 = 5,0 s
   Var(T) = 1 / 0,2² = 25,0 s²
   σ      = 1 / 0,2 = 5,0 s

2) Probabilidade de passar mais de 10 s sem chegada:
   P(T > 10) = e^(-0,2 * 10) = e^(-2) ≈ 0,1353 (13,53%)

3) Probabilidade de chegar em até 3 s:
   P(T <= 3) = 1 - e^(-0,2 * 3) = 1 - e^(-0,6) ≈ 1 - 0,5488 = 0,4512 (45,12%)

4) Mediana (tempo até o qual ocorrem 50% das chegadas):
   1 - e^(-0,2 * Md) = 0,5  =>  Md = ln(2) / 0,2 ≈ 0,6931 / 0,2 ≈ 3,4657 s""",
        "logicSteps": [
            "Cuidado com a parametrização! Em BM6, $\\lambda$ é a <strong>taxa</strong> ($E(X) = 1/\\lambda$). Se o enunciado der a média $\\theta = 5$, então $\\lambda = 1/5 = 0{,}2$.",
            "Use $P(X > x) = e^{-\\lambda x}$ diretamente para caudas à direita e $P(X \\le x) = 1 - e^{-\\lambda x}$ para acumuladas.",
            "Note que na Exponencial, $E(X) = \\sigma = 1/\\lambda$ (coeficiente de variação sempre igual a $1$ ou $100\\%$)."
        ],
        "pitfall": (
            "Confundir a <strong>taxa $\\lambda$</strong> com a <strong>média $\\mu = 1/\\lambda$</strong>: se um servidor falha em média a cada $20$ horas, "
            "$\\lambda = 1/20 = 0{,}05\\text{ h}^{-1}$, e NÃO $\\lambda = 20$!"
        ),
        "memoryDiagram": {
            "caption": "Parametrização por taxa λ (BM6): média e desvio-padrão valem ambos 1/λ.",
            "cells": [
                {"idx": 0, "addr": "FDP (x ≥ 0)", "val": "f(x) = λ·e^(-λx)", "tag": "Decaimento exponencial"},
                {"idx": 1, "addr": "Cauda & FDA", "val": "P(X>x)=e^(-λx) | F(x)=1-e^(-λx)", "tag": "Sem tabela necessária"},
                {"idx": 2, "addr": "Momentos", "val": "E(X) = σ = 1/λ | Var = 1/λ²", "tag": "Atenção: taxa vs média"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-6",
                "tabLabel": "Taxa vs Média Exp",
                "badge": "Exp(λ) • Poisson",
                "title": "De Poisson(λ=0,2/s) para Exp(0,2): média, P(T>10) e mediana",
                "desc": "Acompanhe a conversão entre taxa de chegada, média e cálculo de cauda.",
                "kind": "1d",
                "codeLines": [
                    "Converter taxa λ = 0.2/s em E(T) e σ",
                    "Calcular P(T > 10) = exp(-λ * 10)",
                    "Calcular P(T <= 3) = 1 - exp(-λ * 3)",
                    "Calcular Mediana = ln(2) / λ"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"lambda": "0.2 s⁻¹", "E(T)": "1/0.2 = 5.0 s", "sigma": "5.0 s"},
                        "note": "Tempo médio e desvio-padrão entre chegadas são ambos 5,0 s.",
                        "cells": [
                            {"idx": 0, "addr": "Taxa", "label": "λ", "val": "0.2 /s", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Média", "label": "E(T)=σ", "val": "5.0 s", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"expoente": "-0.2 * 10 = -2", "P(T>10)": "0.1353"},
                        "note": "e^(-2) ≈ 0,1353: cerca de 13,53% dos intervalos superam 10 s.",
                        "cells": [
                            {"idx": 0, "addr": "Cauda", "label": "P(T>10)", "val": "0.1353", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"expoente": "-0.2 * 3 = -0.6", "P(T<=3)": "0.4512"},
                        "note": "F(3) = 1 - e^(-0,6) ≈ 0,4512.",
                        "cells": [
                            {"idx": 0, "addr": "FDA", "label": "P(T≤3)", "val": "0.4512", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"ln(2)": "0.6931", "Md": "3.4657 s"},
                        "note": "Mediana (3,47 s) < Média (5,0 s), confirmando forte assimetria positiva.",
                        "cells": [
                            {"idx": 0, "addr": "Mediana", "label": "Md", "val": "3.47 s", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Média", "label": "E(T)", "val": "5.00 s", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-4-7",
        "num": "4.7",
        "title": "Propriedade da Falta de Memória da Exponencial",
        "pdfRef": "BM6 Cap. 7 (7.4.3, pp. 181-182; PDF pp. 198-199)",
        "summary": "Compreenda a propriedade única de ausência de memória $P(X > s+t \\mid X > s) = P(X > t)$ e por que a Exponencial modela falhas sem desgaste.",
        "conceptHtml": (
            "<p>A distribuição Exponencial é a <strong>única variável aleatória contínua</strong> que possui a <strong>propriedade da falta de memória</strong> "
            "(equivalente contínua da distribuição Geométrica no mundo discreto):</p>"
            "<p>$$P(X > s + t \\mid X > s) = P(X > t) = e^{-\\lambda t} \\qquad \\forall\\, s, t > 0$$</p>"
            "<p>Na forma complementar, a probabilidade de falha nos próximos $t$ instantes, dado que o sistema já sobreviveu até $s$, também ignora o passado $s$:</p>"
            "<p>$$P(X \\le s + t \\mid X > s) = P(X \\le t) = 1 - e^{-\\lambda t}$$</p>"
            "<p><strong>Demonstração direta:</strong></p>"
            "<p>$$P(X > s+t \\mid X > s) = \\frac{P(X > s+t)}{P(X > s)} = \\frac{e^{-\\lambda(s+t)}}{e^{-\\lambda s}} = e^{-\\lambda t} = P(X > t)$$</p>"
            "<p><strong>Analogia e Ponte com ADS:</strong> Um componente eletrônico sem desgaste mecânico (ou um pool de conexões sujeito apenas a timeouts aleatórios por ruído de rede) "
            "tem a mesma chance de cair na próxima hora, quer esteja ativo há $1\\text{ min}$ ou há $100\\text{ h}$. Em contrapartida, peças com desgaste físico ou servidores com <em>memory leak</em> crescente <strong>não</strong> seguem Exponencial (exigem Weibull ou taxas crescentes).</p>"
        ),
        "language": "math",
        "code": """# Falta de Memória — Worker em Produção
A vida útil contínua X (em horas) de um container sujeito a falhas aleatórias
segue X ~ Exp(λ = 0,05 h⁻¹), logo média E(X) = 1/0,05 = 20 horas.

Pergunta A: Sabendo que o container já rodou 15 horas sem falhar,
qual a probabilidade de sobreviver além de 25 horas (mais 10 horas)?
  s = 15 h,  s + t = 25 h  =>  t = 25 - 15 = 10 h
  P(X > 25 | X > 15) = P(X > 10) = e^(-0,05 * 10) = e^(-0,5) ≈ 0,6065

Pergunta B: Dado que já durou 15 horas, qual a probabilidade de falhar
nas próximas 10 horas (isto é, até completar 25 horas)?
  P(X <= 25 | X > 15) = 1 - P(X > 10) = 1 - 0,6065 = 0,3935

Pergunta C: Quanto vale E(X - 15 | X > 15)?
  Ainda vale 1/λ = 20 horas adicionais! O relógio zera a cada instante.""",
        "logicSteps": [
            "Identifique o tempo já decorrido $s$ na condição $X > s$ e o tempo adicional $t = (s+t) - s$ pedido no evento.",
            "Descarte completamente $s$ na Exponencial: $P(X > s+t \\mid X > s) = P(X > t) = e^{-\\lambda t}$.",
            "Para o complemento $P(X \\le s+t \\mid X > s)$, calcule $1-e^{-\\lambda t}$."
        ],
        "pitfall": (
            "Calcular $P(X > 25 \\mid X > 15)$ como $P(X > 25) = e^{-0{,}05\\cdot 25}$ (esquecendo de condicionar) ou usar $t=25$ em vez de $t = 25 - 15 = 10$."
        ),
        "memoryDiagram": {
            "caption": "Na falta de memória, a taxa de falha h(t) = λ é constante: o passado s não envelhece o sistema.",
            "cells": [
                {"idx": 0, "addr": "Passado s", "val": "Condição X > s", "tag": "Descartado após condicionar"},
                {"idx": 1, "addr": "Horizonte t", "val": "t = (s + t) - s", "tag": "Apenas Δt importa"},
                {"idx": 2, "addr": "Resultado", "val": "P(X>s+t|X>s) = e^(-λt)", "tag": "Igual a componente novo"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-7",
                "tabLabel": "Relógio Zerado",
                "badge": "Exp • Sem Memória",
                "title": "Calculando P(X > 25 | X > 15) em Exp(λ = 0,05)",
                "desc": "Veja como a condicional cancela o termo exp(-λs) e reduz o problema a P(X > 10).",
                "kind": "1d",
                "codeLines": [
                    "Identificar s = 15 e alvo s+t = 25",
                    "Calcular t = 25 - 15 = 10",
                    "Aplicar P(X > 25 | X > 15) = exp(-0.05 * 10)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"lambda": "0.05 h⁻¹", "s": "15 h", "s+t": "25 h"},
                        "note": "Condição X > 15 informa que 15h já transcorreram sem falha.",
                        "cells": [
                            {"idx": 0, "addr": "Passado", "label": "s", "val": "15 h", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Alvo", "label": "s + t", "val": "25 h", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"t": "25 - 15 = 10 h", "cancelamento": "e^(-0.05*15) cancela"},
                        "note": "Na razão e^(-λ(s+t)) / e^(-λs), resta apenas a diferença t = 10 h.",
                        "cells": [
                            {"idx": 0, "addr": "Passado", "label": "s", "val": "descartado", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Delta", "label": "t", "val": "10 h", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"P(X>25|X>15)": "e^(-0.5) = 0.6065", "P(X<=25|X>15)": "0.3935"},
                        "note": "Chance de durar mais 10h é 60,65%, idêntica à de um container recém-iniciado.",
                        "cells": [
                            {"idx": 0, "addr": "Sobreviver +10h", "label": "P(X>10)", "val": "0.6065", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Falhar em +10h", "label": "1-P(X>10)", "val": "0.3935", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-4-8",
        "num": "4.8",
        "title": "Distribuição Normal N(μ, σ²): Forma de Sino e Simetria",
        "pdfRef": "BM6 Cap. 7 (7.4.2, pp. 176-181; PDF pp. 193-198)",
        "summary": "Explore o modelo probabilístico mais importante da Estatística: a curva Normal $N(\\mu, \\sigma^2)$, seus parâmetros, simetria e propriedades sob transformações lineares.",
        "conceptHtml": (
            "<p>Uma VAC $X$ tem <strong>distribuição Normal</strong> com média $\\mu \\in \\mathbb{R}$ e variância $\\sigma^2 > 0$, denotada por $X \\sim N(\\mu, \\sigma^2)$, "
            "quando sua função densidade (curva de Gauss ou em forma de sino) é:</p>"
            "<p>$$f(x) = \\frac{1}{\\sigma\\sqrt{2\\pi}} \\exp\\!\\left(-\\frac{(x-\\mu)^2}{2\\sigma^2}\\right), \\qquad -\\infty < x < +\\infty$$</p>"
            "<p><strong>Propriedades geométricas fundamentais (BM6 Seção 7.4.2):</strong></p>"
            "<ul>"
            "<li><strong>Simetria perfeita em $\\mu$:</strong> $f(\\mu + d) = f(\\mu - d)$, logo $\\text{Média} = \\text{Mediana} = \\text{Moda} = \\mu$, e $P(X \\le \\mu) = P(X \\ge \\mu) = 0{,}5$.</li>"
            "<li><strong>Pontos de inflexão:</strong> A concavidade da curva muda exatamente em $x = \\mu - \\sigma$ e $x = \\mu + \\sigma$.</li>"
            "<li><strong>Papel dos parâmetros:</strong> $\\mu$ desloca o sino horizontalmente; $\\sigma$ controla o achatamento (quanto menor $\\sigma$, mais alta e estreita a curva).</li>"
            "<li><strong>Fechamento linear:</strong> Se $X \\sim N(\\mu, \\sigma^2)$, então $Y = aX + b \\sim N(a\\mu + b,\\, a^2\\sigma^2)$ ($a \\ne 0$).</li>"
            "</ul>"
            "<p><strong>Ponte com ADS:</strong> Erros de medição de sensores IoT, ruído térmico e médias amostrais de grandes volumes de requisições convergem para a Normal (Teorema Central do Limite, Módulo 05).</p>"
        ),
        "language": "math",
        "code": """# Convenção de notação N(μ, σ²) e Transformação Linear
Atenção à convenção de Bussab & Morettin (BM6):
  X ~ N(100, 25)  =>  μ = 100  e  σ² = 25  =>  σ = √25 = 5  (NÃO σ = 25!)

Propriedades de simetria para X ~ N(100, 25):
  • Média = Mediana = Moda = 100
  • P(X < 100) = P(X > 100) = 0,50
  • P(X < 90) = P(X > 110)  (ambos estão a 2σ = 10 unidades de distância de μ)
  • Pontos de inflexão: 100 - 5 = 95  e  100 + 5 = 105

Transformação linear Y = 2X - 50:
  E(Y)   = 2*(100) - 50 = 150
  Var(Y) = 2² * 25 = 4 * 25 = 100  (logo σ_Y = 10)
  Portanto: Y ~ N(150, 100)""",
        "logicSteps": [
            "Ao ler $X \\sim N(\\mu, \\sigma^2)$, extraia $\\sigma = \\sqrt{\\sigma^2}$ imediatamente antes de fazer qualquer conta.",
            "Explore a simetria: se $P(X > \\mu + d) = p$, então $P(X < \\mu - d) = p$ e $P(\\mu - d < X < \\mu + d) = 1 - 2p$.",
            "Como $f(x)$ não tem primitiva elementar fechada, nunca tente integrar a exponencial quadrática manualmente; use padronização $Z$."
        ],
        "pitfall": (
            "Confundir o segundo parâmetro de $N(\\mu, \\sigma^2)$: em $N(50, 16)$, a variância é $16$ e o desvio-padrão é $\\sigma = 4$ (usar $16$ como $\\sigma$ no denominador de $Z$ erra todas as probabilidades)."
        ),
        "memoryDiagram": {
            "caption": "Anatomia de N(μ, σ²): parâmetro μ (centro), σ² (variância), inflexões em μ ± σ.",
            "cells": [
                {"idx": 0, "addr": "Notação BM6", "val": "N(μ, σ²) → σ = √(2º arg)", "tag": "Atenção variância vs DP"},
                {"idx": 1, "addr": "Simetria", "val": "P(X ≤ μ) = P(X ≥ μ) = 0,5", "tag": "Média = Mediana = Moda"},
                {"idx": 2, "addr": "Linearidade", "val": "aX+b ~ N(aμ+b, a²σ²)", "tag": "Normal gera Normal"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-8",
                "tabLabel": "Parâmetros N(μ,σ²)",
                "badge": "Normal • Simetria",
                "title": "Extraindo μ, σ, inflexões e Y = 2X - 50 de X ~ N(100, 25)",
                "desc": "Passo a passo para evitar o erro clássico de confundir σ² com σ.",
                "kind": "1d",
                "codeLines": [
                    "Ler X ~ N(100, 25)",
                    "Extrair σ = √25 e pontos de inflexão",
                    "Aplicar transformação Y = 2X - 50"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"mu": "100", "sigma2": "25"},
                        "note": "Na notação de BM6, o segundo número (25) é a variância σ².",
                        "cells": [
                            {"idx": 0, "addr": "Centro", "label": "μ", "val": "100", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "2º param", "label": "σ²", "val": "25", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"sigma": "5", "inflexao_esq": "95", "inflexao_dir": "105"},
                        "note": "σ = √25 = 5; pontos de inflexão ficam em 100 ± 5.",
                        "cells": [
                            {"idx": 0, "addr": "DP", "label": "σ", "val": "5", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Inflexões", "label": "μ ± σ", "val": "[95, 105]", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"E(Y)": "150", "Var(Y)": "4 * 25 = 100", "sigma_Y": "10"},
                        "note": "Y permanece Normal: N(150, 100), com σ_Y = 2·σ = 10.",
                        "cells": [
                            {"idx": 0, "addr": "Nova Média", "label": "E(Y)", "val": "150", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Nova Var", "label": "Var(Y)", "val": "100 (σ=10)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-4-9",
        "num": "4.9",
        "title": "Regra Empírica (68 / 95 / 99,7) e Padronização Z",
        "pdfRef": "BM6 Cap. 7 (7.4.2, pp. 177-180; PDF pp. 194-197)",
        "summary": "Aplique a regra empírica $68\\%-95\\%-99{,}7\\%$ para estimativas mentais rápidas e padronize qualquer Normal $N(\\mu, \\sigma^2)$ para a Normal Padrão $Z \\sim N(0, 1)$.",
        "conceptHtml": (
            "<p>Como existem infinitas combinações de $\\mu$ e $\\sigma$, não é viável imprimir uma tabela para cada distribuição Normal. A solução universal é a <strong>padronização (escore $z$)</strong>:</p>"
            "<p>$$Z = \\frac{X - \\mu}{\\sigma} \\sim N(0, 1)$$</p>"
            "<p>O escore $z$ mede exatamente a quantos desvios-padrão $\\sigma$ o valor $X$ está acima ($z > 0$) ou abaixo ($z < 0$) da média $\\mu$. "
            "Para qualquer Normal $N(\\mu, \\sigma^2)$, valem os percentuais clássicos da <strong>Regra Empírica</strong>:</p>"
            "<ul>"
            "<li>$P(\\mu - 1\\sigma \\le X \\le \\mu + 1\\sigma) = P(-1 \\le Z \\le 1) \\approx 68{,}27\\%$ (cerca de $68\\%$)</li>"
            "<li>$P(\\mu - 2\\sigma \\le X \\le \\mu + 2\\sigma) = P(-2 \\le Z \\le 2) \\approx 95{,}45\\%$ (cerca de $95\\%$)</li>"
            "<li>$P(\\mu - 3\\sigma \\le X \\le \\mu + 3\\sigma) = P(-3 \\le Z \\le 3) \\approx 99{,}73\\%$ (cerca de $99{,}7\\%$)</li>"
            "</ul>"
            "<p><strong>Ponte com ADS:</strong> Em detecção de anomalias (<em>monitoring/alerting</em>), calcular o <em>z-score</em> em tempo real de métricas de CPU ou latência permite disparar alertas automáticos quando $|z| > 3$ (evento fora da faixa de $99{,}73\\%$).</p>"
        ),
        "language": "math",
        "code": """# Padronização Z e Regra Empírica
Considere o consumo de RAM de um microserviço: X ~ N(μ = 512 MB, σ = 32 MB).

1) Faixas da Regra Empírica:
   • 68,27% dos ciclos estão em [512 - 32, 512 + 32] = [480, 544] MB
   • 95,45% dos ciclos estão em [512 - 64, 512 + 64] = [448, 576] MB
   • 99,73% dos ciclos estão em [512 - 96, 512 + 96] = [416, 608] MB

2) Cálculo de P(X > 576 MB) sem tabela (usando regra dos 95,45%):
   z = (576 - 512) / 32 = +2,00
   P(-2 <= Z <= 2) ≈ 0,9545  =>  duas caudas somam 1 - 0,9545 = 0,0455
   Pela simetria, cauda direita P(Z > 2) = 0,0455 / 2 ≈ 0,0228 (2,28%)

3) Comparação de escores Z entre métricas diferentes:
   RAM = 560 MB  =>  z_RAM = (560 - 512)/32 = +1,50
   CPU = 88% (μ=70%, σ=10%)  =>  z_CPU = (88 - 70)/10 = +1,80 (mais atípico!)""",
        "logicSteps": [
            "Subtraia $\\mu$ e divida por $\\sigma$ para converter qualquer intervalo $[a, b]$ de $X$ em $[z_a, z_b]$ na escala padrão $Z \\sim N(0,1)$.",
            "Para múltiplos exatos de $\\sigma$ ($\\pm 1, \\pm 2, \\pm 3$), use a regra empírica e a simetria para achar caudas rapidamente: ex. $P(Z > 2) \\approx (1 - 0{,}9545)/2 = 0{,}02275$.",
            "Use o escore $z$ adimensional para comparar observações de grandezas em escalas distintas."
        ],
        "pitfall": (
            "Confundir o intervalo simétrico $P(|Z| \\le 2) \\approx 95{,}45\\%$ com uma cauda só: a cauda superior $P(Z > 2)$ vale apenas $(1 - 0{,}9545)/2 \\approx 2{,}28\\%$, e também lembrar que $95\\%$ exatos correspondem a $z = \\pm 1{,}96$ (não $\\pm 2{,}00$)."
        ),
        "memoryDiagram": {
            "caption": "Transformação afim Z = (X - μ)/σ mapeia toda Normal N(μ, σ²) para N(0, 1).",
            "cells": [
                {"idx": 0, "addr": "Fórmula Z", "val": "z = (x - μ) / σ", "tag": "Escore adimensional"},
                {"idx": 1, "addr": "±1σ / ±2σ / ±3σ", "val": "68,3% / 95,4% / 99,7%", "tag": "Regra empírica"},
                {"idx": 2, "addr": "Alerta anomalia", "val": "|z| > 3 ⇒ cauda 0,27%", "tag": "Detecção de outliers"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-9",
                "tabLabel": "Padronização Z",
                "badge": "Z-Score • Regra Empírica",
                "title": "Padronizando X ~ N(512, 32²) e obtendo cauda P(X > 576)",
                "desc": "Veja a transformação para escala Z e o uso da simetria na regra empírica.",
                "kind": "1d",
                "codeLines": [
                    "Extrair μ = 512 e σ = 32",
                    "Calcular z = (576 - 512) / 32",
                    "Usar regra 95,45% e dividir caudas por 2"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"mu": "512 MB", "sigma": "32 MB", "x": "576 MB"},
                        "note": "Identifica centro μ=512 e escala σ=32.",
                        "cells": [
                            {"idx": 0, "addr": "μ", "label": "média", "val": "512", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "x", "label": "alvo", "val": "576", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"x - mu": "64", "z": "+2.00"},
                        "note": "576 MB está exatamente 2 desvios-padrão acima da média (z = +2,00).",
                        "cells": [
                            {"idx": 0, "addr": "Escala Z", "label": "z", "val": "+2.00", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"P(|Z|<=2)": "0.9545", "duas_caudas": "0.0455", "P(Z>2)": "0.02275"},
                        "note": "Pela simetria da Normal, metade dos 4,55% externos está acima de +2.",
                        "cells": [
                            {"idx": 0, "addr": "Miolo ±2σ", "label": "P(|Z|≤2)", "val": "0.9545", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Cauda dir.", "label": "P(Z>2)", "val": "0.0228", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-4-10",
        "num": "4.10",
        "title": "Leitura da Tabela Normal Padrão Φ(z) (4 Cenários)",
        "pdfRef": "BM6 Cap. 7 (7.4.2, pp. 177-180; PDF pp. 194-197) & Tabelas (p. 507+; PDF p. 524+)",
        "summary": "Domine os 4 cenários clássicos de leitura da tabela Normal Padrão $\\Phi(z)$ — cauda esquerda, cauda direita, $z$ negativo e intervalo — e evite erros de convenção de tabela.",
        "conceptHtml": (
            "<p>A função de distribuição acumulada da Normal Padrão $Z \\sim N(0, 1)$ é denotada universalmente por $\\Phi(z)$:</p>"
            "<p>$$\\Phi(z) = P(Z \\le z) = \\int_{-\\infty}^{z} \\frac{1}{\\sqrt{2\\pi}} e^{-t^2/2}\\,dt$$</p>"
            "<p><strong>Os 4 cenários clássicos para $a, b \\ge 0$:</strong></p>"
            "<ol>"
            "<li><strong>Menor que positivo:</strong> $P(Z \\le a) = \\Phi(a)$.</li>"
            "<li><strong>Maior que positivo (cauda direita):</strong> $P(Z > a) = 1 - \\Phi(a)$.</li>"
            "<li><strong>Menor que negativo (simetria):</strong> $P(Z \\le -a) = \\Phi(-a) = 1 - \\Phi(a)$, e $P(Z > -a) = \\Phi(a)$.</li>"
            "<li><strong>Intervalo qualquer $[z_1, z_2]$:</strong> $P(z_1 \\le Z \\le z_2) = \\Phi(z_2) - \\Phi(z_1)$.</li>"
            "</ol>"
            "<p><strong>Cuidado com a convenção de cada tabela!</strong> Alguns livros (como a Tabela I de <em>Bussab &amp; Morettin</em>, p. 507) tabelam a área <strong>a partir do centro $0$ até $z$</strong>, isto é, $A(z) = P(0 \\le Z \\le z)$, "
            "cujos valores vão de $0$ até $0{,}5$. Para converter para a acumulada total $\\Phi(z)$, basta somar $0{,}5$ para $z \\ge 0$: $\\Phi(z) = 0{,}5 + P(0 \\le Z \\le z)$. "
            "Já planilhas (<code>NORM.S.DIST</code>), Python/R e softwares fornecem diretamente $\\Phi(z) = P(Z \\le z)$.</p>"
        ),
        "language": "math",
        "code": """# 4 Cenários Clássicos de Leitura da Tabela Normal Padrão
Valores de referência: Φ(1,20) = 0,8849  |  Φ(1,60) = 0,9452  |  Φ(1,00) = 0,8413
(Na tabela centralizada de BM6: P(0<=Z<=1,20) = 0,3849 -> Φ(1,20) = 0,5 + 0,3849)

Cenário 1 — P(Z <= 1,20):
  = Φ(1,20) = 0,8849

Cenário 2 — P(Z > 1,20):
  = 1 - Φ(1,20) = 1 - 0,8849 = 0,1151

Cenário 3 — P(Z <= -1,00):
  = Φ(-1,00) = 1 - Φ(1,00) = 1 - 0,8413 = 0,1587

Cenário 4 — Intervalo misto P(-1,00 <= Z <= 1,60):
  = Φ(1,60) - Φ(-1,00) = 0,9452 - 0,1587 = 0,7865
  (Ou pela tabela 0..z de BM6: P(0<=Z<=1,00) + P(0<=Z<=1,60) = 0,3413 + 0,4452 = 0,7865)""",
        "logicSteps": [
            "Desenhe mentalmente o sino centrado em $0$ e sombreie a região desejada antes de consultar a tabela.",
            "Verifique imediatamente se a tabela da prova dá $P(Z \\le z)$ (valores $\\ge 0{,}5$) ou $P(0 \\le Z \\le z)$ (valores de $0$ a $0{,}5$, padrão BM6): nunca misture os dois sem ajustar o $0{,}5$.",
            "Use $\\Phi(-z) = 1 - \\Phi(z)$ sempre que $z < 0$."
        ],
        "pitfall": (
            "Ler $P(0 \\le Z \\le 1{,}20) = 0{,}3849$ na tabela centralizada de BM6 e usá-lo como se fosse $P(Z \\le 1{,}20)$ — faltando somar $0{,}5000$ da metade esquerda da curva!"
        ),
        "memoryDiagram": {
            "caption": "Conversão segura entre tabela acumulada Φ(z) e tabela centralizada A(z) de BM6.",
            "cells": [
                {"idx": 0, "addr": "Relação", "val": "Φ(z) = 0,5 + P(0 ≤ Z ≤ z)", "tag": "Para z ≥ 0"},
                {"idx": 1, "addr": "Simetria", "val": "Φ(-z) = 1 - Φ(z)", "tag": "Inverte cauda"},
                {"idx": 2, "addr": "Intervalo", "val": "P(z₁ ≤ Z ≤ z₂) = Φ(z₂) - Φ(z₁)", "tag": "Sempre maior - menor"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-10",
                "tabLabel": "Tabela Φ(z)",
                "badge": "Normal Padrão • 4 Casos",
                "title": "Calculando P(-1,00 ≤ Z ≤ 1,60) nos dois formatos de tabela",
                "desc": "Compare a resolução via tabela acumulada Φ(z) e via tabela centralizada P(0 ≤ Z ≤ z) de BM6.",
                "kind": "1d",
                "codeLines": [
                    "Consultar z1 = -1.00 (usar simetria)",
                    "Consultar z2 = +1.60",
                    "Calcular Φ(1.60) - Φ(-1.00)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"Phi(1.00)": "0.8413", "P(0<=Z<=1.00)": "0.3413", "Phi(-1.00)": "0.1587"},
                        "note": "Por simetria, Φ(-1,00) = 1 - 0,8413 = 0,1587.",
                        "cells": [
                            {"idx": 0, "addr": "BM6 (0..1)", "label": "A(1.00)", "val": "0.3413", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Acumulada", "label": "Φ(-1.00)", "val": "0.1587", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"P(0<=Z<=1.60)": "0.4452", "Phi(1.60)": "0.9452"},
                        "note": "Φ(1,60) = 0,5 + 0,4452 = 0,9452.",
                        "cells": [
                            {"idx": 0, "addr": "BM6 (0..1.6)", "label": "A(1.60)", "val": "0.4452", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Acumulada", "label": "Φ(1.60)", "val": "0.9452", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"via_Phi": "0.9452 - 0.1587 = 0.7865", "via_BM6": "0.3413 + 0.4452 = 0.7865"},
                        "note": "Ambos os métodos convergem exatamente para 0,7865 (78,65%).",
                        "cells": [
                            {"idx": 0, "addr": "Via Φ(z)", "label": "Φ(1.6)-Φ(-1)", "val": "0.7865", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Via BM6", "label": "A(1)+A(1.6)", "val": "0.7865", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-4-11",
        "num": "4.11",
        "title": "Problema Inverso na Normal: Percentis e Valores Críticos z_α",
        "pdfRef": "BM6 Cap. 7 (7.4.2 & 7.8, pp. 178-181, 193-195) & Tabelas (p. 507+)",
        "summary": "Inverta a leitura da tabela Normal Padrão para encontrar percentis, notas de corte e limiares de SLA ($x_p = \\mu + z_p\\sigma$).",
        "conceptHtml": (
            "<p>No problema direto, conhecemos $x$ e procuramos a probabilidade $p$. No <strong>problema inverso</strong>, conhecemos a probabilidade $p$ (ou a cauda $\\alpha$) "
            "e precisamos descobrir o valor de corte $x_p$ na escala original de $X \\sim N(\\mu, \\sigma^2)$.</p>"
            "<p>O procedimento segue o caminho inverso da padronização:</p>"
            "<p>$$P(X \\le x_p) = p \\implies \\Phi(z_p) = p \\implies x_p = \\mu + z_p \\cdot \\sigma$$</p>"
            "<p><strong>Quantis críticos indispensáveis (BM6 Tabelas):</strong></p>"
            "<ul>"
            "<li>$p = 0{,}90$ ($10\\%$ acima) $\\Rightarrow z_{0{,}90} \\approx 1{,}282$</li>"
            "<li>$p = 0{,}95$ ($5\\%$ acima, SLA p95) $\\Rightarrow z_{0{,}95} \\approx 1{,}645$</li>"
            "<li>$p = 0{,}975$ ($2{,}5\\%$ em cada cauda = $95\\%$ central) $\\Rightarrow z_{0{,}975} \\approx 1{,}960$</li>"
            "<li>$p = 0{,}99$ ($1\\%$ acima, SLA p99) $\\Rightarrow z_{0{,}99} \\approx 2{,}326$</li>"
            "</ul>"
            "<p>Se o percentil desejado for inferior à mediana ($p < 0{,}5$), usamos simetria: $z_p = -z_{1-p}$ (por exemplo, $Q_1 = p_{25}$ tem $z_{0{,}25} = -z_{0{,}75} \\approx -0{,}6745$).</p>"
        ),
        "language": "math",
        "code": """# Problema Inverso na Normal — Meta de SLA e Nota de Corte
Cenário A (SLA p95): Tempo de processamento X ~ N(μ = 200 ms, σ = 25 ms).
Qual limite L garante que 95% das requisições terminem em até L ms?
  1) P(X <= L) = 0,95  =>  Φ(z) = 0,95  =>  z = +1,645
  2) L = μ + z*σ = 200 + 1,645 * 25 = 200 + 41,125 = 241,13 ms

Cenário B (Faixa central de 95%):
Quais limites [L_inf, L_sup] concentram os 95% centrais em torno de μ?
  1) Sobra 5% total => 2,5% na esquerda e 2,5% na direita!
  2) Φ(z_sup) = 0,975  =>  z = ±1,96
  3) L_inf = 200 - 1,96*25 = 151,0 ms  |  L_sup = 200 + 1,96*25 = 249,0 ms

Cenário C (Cauda inferior 10%):
Qual o percentil p10?
  Φ(z) = 0,10  =>  z = -z_{0,90} = -1,282
  p10 = 200 + (-1,282)*25 = 167,95 ms""",
        "logicSteps": [
            "Traduza o enunciado para uma probabilidade acumulada à esquerda $P(X \\le x_p) = p$ (se o dado for 'top $10\\%$', então $p = 0{,}90$).",
            "Localize $p$ no <em>miolo</em> da tabela Normal (ou $p - 0{,}5$ na tabela BM6) para ler o escore $z_p$ nas bordas; se $p < 0{,}5$, busque $1-p$ e troque o sinal de $z$.",
            "Despadronize para a unidade original: $x_p = \\mu + z_p \\sigma$."
        ],
        "pitfall": (
            "Usar $z = 1{,}96$ para o percentil $95\\%$ unilateral (que é $z = 1{,}645$) ou usar $z = 1{,}645$ para um intervalo central bilateral de $95\\%$ (que exige $2{,}5\\%$ em cada ponta, logo $z = \\pm 1{,}96$)."
        ),
        "memoryDiagram": {
            "caption": "Distinção crítica entre quantil unilateral (cauda α) e intervalo central bilateral (caudas α/2).",
            "cells": [
                {"idx": 0, "addr": "Despadronizar", "val": "xₚ = μ + zₚ · σ", "tag": "Da escala Z para X"},
                {"idx": 1, "addr": "Unilateral 95%", "val": "z₀.₉₅ ≈ 1,645 (cauda 5%)", "tag": "Percentil p95 / SLA"},
                {"idx": 2, "addr": "Central 95%", "val": "z₀.₉₇₅ = 1,96 (2,5% + 2,5%)", "tag": "Base para IC 95%"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-11",
                "tabLabel": "Inverso p95 vs IC95",
                "badge": "Quantis Z • Despadronizar",
                "title": "Diferenciando p95 (unilateral) e faixa central 95% em N(200, 25²)",
                "desc": "Acompanhe a busca reversa na tabela e a conversão para milissegundos.",
                "kind": "1d",
                "codeLines": [
                    "Converter p95 em Φ(z) = 0.95",
                    "Converter central 95% em Φ(z) = 0.975",
                    "Calcular x = μ + z*σ para ambos"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p_unilateral": "0.95", "cauda_dir": "0.05", "z_p95": "1.645"},
                        "note": "Toda a rejeição (5%) está de um único lado -> z = 1,645.",
                        "cells": [
                            {"idx": 0, "addr": "Unilateral", "label": "Φ(z)", "val": "0.9500", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Escore", "label": "z", "val": "1.645", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p_central": "0.95", "cada_cauda": "0.025", "z_central": "±1.960"},
                        "note": "Dividir 5% em duas caudas coloca Φ(z) = 1 - 0,025 = 0,975 -> z = ±1,96.",
                        "cells": [
                            {"idx": 0, "addr": "Bilateral", "label": "Φ(z)", "val": "0.9750", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Escore", "label": "z", "val": "±1.960", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"p95_ms": "241.13 ms", "faixa_central": "[151.0, 249.0] ms"},
                        "note": "Despadronização x = 200 + z*25 produz os limiares finais em ms.",
                        "cells": [
                            {"idx": 0, "addr": "SLA p95", "label": "x₀.₉₅", "val": "241.13 ms", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Central 95%", "label": "[L₁, L₂]", "val": "[151, 249] ms", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-4-12",
        "num": "4.12",
        "title": "Aproximação Normal à Binomial com Correção de Continuidade (0,5)",
        "pdfRef": "BM6 Cap. 7 (7.5, pp. 182-185; PDF pp. 199-202)",
        "summary": "Aproxime probabilidades da Binomial $\\text{Bin}(n, p)$ pela Normal $N(np, np(1-p))$ usando a regra de validade e a correção de continuidade $\\pm 0{,}5$.",
        "conceptHtml": (
            "<p>Quando $n$ é grande, calcular somas de termos binomiais $\\sum \\binom{n}{k} p^k (1-p)^{n-k}$ manualmente torna-se inviável. "
            "Pelo Teorema de De Moivre–Laplace (caso particular do TCL em BM6 Seção 7.5), se $X \\sim \\text{Bin}(n, p)$ e valem as condições:</p>"
            "<p>$$np \\ge 5 \\qquad \\text{e} \\qquad n(1 - p) \\ge 5$$</p>"
            "<p>então $X$ pode ser aproximada por uma Normal $Y \\sim N\\big(\\mu = np,\\; \\sigma^2 = np(1 - p)\\big)$.</p>"
            "<p>Como $X$ é discreta (barras de largura $1$ centradas nos inteiros $k$) e $Y$ é contínua, aplicamos a <strong>correção de continuidade de $0{,}5$</strong> para cobrir exatamente as barras desejadas:</p>"
            "<ul>"
            "<li>$P(X = k) \\approx P(k - 0{,}5 \\le Y \\le k + 0{,}5)$</li>"
            "<li>$P(X \\le k) \\approx P(Y \\le k + 0{,}5)$ &nbsp;|&nbsp; $P(X < k) = P(X \\le k - 1) \\approx P(Y \\le k - 0{,}5)$</li>"
            "<li>$P(X \\ge k) \\approx P(Y \\ge k - 0{,}5)$ &nbsp;|&nbsp; $P(X > k) = P(X \\ge k + 1) \\approx P(Y \\ge k + 0{,}5)$</li>"
            "</ul>"
            "<p><strong>Ponte com ADS:</strong> Útil para estimar a chance de um lote de $n = 200$ pacotes de rede sofrer pelo menos $k$ perdas ou de um teste A/B de grande amostra exceder um número discreto de conversões.</p>"
        ),
        "language": "math",
        "code": """# Aproximação Normal à Binomial com Correção 0,5
Cenário: Em um sistema de filas, cada requisição falha com p = 0,20.
Em n = 100 requisições independentes, qual a prob. de haver no máximo 24 falhas? P(X <= 24).

Passo 1 — Validar condições (BM6 7.5):
  np = 100 * 0,20 = 20 >= 5  (OK)
  n(1-p) = 100 * 0,80 = 80 >= 5  (OK)

Passo 2 — Parâmetros da Normal aproximadora Y ~ N(μ, σ²):
  μ = np = 20
  σ² = np(1-p) = 100 * 0,20 * 0,80 = 16  =>  σ = √16 = 4

Passo 3 — Correção de continuidade para P(X <= 24):
  A barra de k = 24 vai de 23,5 até 24,5 -> incluímos até 24,5!
  P(X <= 24) ≈ P(Y <= 24,5)

Passo 4 — Padronizar e ler Φ(z):
  z = (24,5 - 20) / 4 = 4,5 / 4 = +1,125 ≈ 1,13
  P(X <= 24) ≈ Φ(1,125) ≈ 0,8697  (Valor Binomial exato: 0,8686)""",
        "logicSteps": [
            "Verifique primeiro $np \\ge 5$ e $n(1-p) \\ge 5$ (se falhar e $p$ for muito pequeno, a aproximação correta é Poisson, não Normal!).",
            "Calcule $\\mu = np$ e $\\sigma = \\sqrt{np(1-p)}$.",
            "Converta a desigualdade discreta ($\\le, <, \\ge, >, =$) para o intervalo contínuo correspondente somando ou subtraindo $0{,}5$ antes de padronizar."
        ],
        "pitfall": (
            "Aplicar $0{,}5$ no sentido errado para desigualdades estritas ($<$ ou $>$): em $P(X < 24)$, o inteiro $24$ NÃO entra, logo $P(X \\le 23) \\approx P(Y \\le 23{,}5)$ (ou seja, $24-0{,}5$, e não $24+0{,}5$)."
        ),
        "memoryDiagram": {
            "caption": "Regra visual das barras unitárias [k - 0,5; k + 0,5] na correção de continuidade.",
            "cells": [
                {"idx": 0, "addr": "X ≤ k / X > k", "val": "Fronteira em k + 0,5", "tag": "Inclui k na esquerda / exclui na direita"},
                {"idx": 1, "addr": "X ≥ k / X < k", "val": "Fronteira em k - 0,5", "tag": "Inclui k na direita / exclui na esquerda"},
                {"idx": 2, "addr": "X = k", "val": "[k - 0,5 ; k + 0,5]", "tag": "Largura 1 ao redor de k"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-12",
                "tabLabel": "Correção 0,5",
                "badge": "Binomial → Normal",
                "title": "Aproximando P(X ≤ 24) para X ~ Bin(100; 0,20)",
                "desc": "Veja a validação np ≥ 5, o ajuste de fronteira 24 → 24,5 e a padronização.",
                "kind": "1d",
                "codeLines": [
                    "Validar np >= 5 e n(1-p) >= 5",
                    "Calcular μ = np e σ = √(np(1-p))",
                    "Aplicar correção: X <= 24 -> Y <= 24.5",
                    "Padronizar z = (24.5 - 20) / 4 e avaliar Φ(z)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"np": "20 >= 5", "n(1-p)": "80 >= 5", "valido": "true"},
                        "note": "Ambas as condições de BM6 Seção 7.5 são satisfeitas com folga.",
                        "cells": [
                            {"idx": 0, "addr": "np", "label": "100*0.2", "val": "20 (OK)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "n(1-p)", "label": "100*0.8", "val": "80 (OK)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"mu": "20", "sigma2": "16", "sigma": "4"},
                        "note": "Parâmetros da Normal: μ = 20 e σ = √16 = 4.",
                        "cells": [
                            {"idx": 0, "addr": "Média", "label": "μ", "val": "20", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "DP", "label": "σ", "val": "4", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"discreto": "X <= 24", "continuo": "Y <= 24.5"},
                        "note": "Inclui toda a barra centrada em 24, que se estende até 24,5.",
                        "cells": [
                            {"idx": 0, "addr": "Sem corr.", "label": "24", "val": "subestima!", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Com corr.", "label": "24.5", "val": "+0.5 aplicado", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"z": "1.125", "aprox_Normal": "0.8697", "binom_exato": "0.8686"},
                        "note": "Erro da aproximação com correção de continuidade é de apenas ~0,0011!",
                        "cells": [
                            {"idx": 0, "addr": "z", "label": "(24.5-20)/4", "val": "1.125", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Resultado", "label": "Φ(1.125)", "val": "0.8697", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-4-13",
        "num": "4.13",
        "title": "Distribuição Qui-Quadrado (χ²): Somas de Normais ao Quadrado",
        "pdfRef": "BM6 Cap. 7 (7.7.2, pp. 189-191; PDF pp. 206-208) & Tabelas (p. 507+)",
        "summary": "Compreenda a distribuição $\\chi^2_\\nu$ com $\\nu$ graus de liberdade, sua origem como soma de quadrados de Normais padrão e seu papel em variâncias e testes de aderência.",
        "conceptHtml": (
            "<p>Se $Z_1, Z_2, \\dots, Z_\\nu$ são variáveis aleatórias <strong>independentes</strong> com distribuição Normal Padrão $N(0, 1)$, então a soma de seus quadrados segue uma distribuição <strong>Qui-Quadrado com $\\nu$ graus de liberdade</strong> ($\\chi^2_\\nu$):</p>"
            "<p>$$Q = \\sum_{i=1}^{\\nu} Z_i^2 \\sim \\chi^2_\\nu \\qquad (x \\ge 0,\\; \\nu \\in \\mathbb{N}^*)$$</p>"
            "<p><strong>Propriedades essenciais (BM6 Seção 7.7.2):</strong></p>"
            "<ul>"
            "<li><strong>Suporte e forma:</strong> Definida apenas para $x \\ge 0$ (soma de quadrados nunca é negativa) e <strong>assimétrica à direita</strong>, tornando-se mais simétrica conforme $\\nu$ cresce.</li>"
            "<li><strong>Média e Variância:</strong> $E(Q) = \\nu$ e $\\text{Var}(Q) = 2\\nu$.</li>"
            "<li><strong>Aditividade:</strong> Se $Q_1 \\sim \\chi^2_{\\nu_1}$ e $Q_2 \\sim \\chi^2_{\\nu_2}$ são independentes, então $Q_1 + Q_2 \\sim \\chi^2_{\\nu_1 + \\nu_2}$.</li>"
            "</ul>"
            "<p><strong>Por que importa tanto na Inferência (Módulos 05 e 06)?</strong> Para uma amostra aleatória de $n$ observações de $N(\\mu, \\sigma^2)$, a estatística $\\frac{(n-1)S^2}{\\sigma^2}$ segue exatamente $\\chi^2_{n-1}$, permitindo construir ICs para variância e realizar testes de aderência e independência (BM6 Cap. 12 e Cap. 14).</p>"
        ),
        "language": "math",
        "code": """# Distribuição Qui-Quadrado (χ²) — Propriedades e Uso
Sejam Z1, Z2, ..., Z5 independentes com Z_i ~ N(0, 1).
Definimos Q = Z1² + Z2² + Z3² + Z4² + Z5²  =>  Q ~ χ²(ν = 5).

1) Momentos exatos:
   E(Q)   = ν = 5
   Var(Q) = 2ν = 10   =>  σ_Q = √10 ≈ 3,1623

2) Soma de duas Qui-Quadrado independentes:
   Se U ~ χ²(3) e V ~ χ²(7) independentes  =>  U + V ~ χ²(3 + 7) = χ²(10)

3) Conexão com variância amostral S²:
   Em amostra de tamanho n = 16 de uma Normal com variância σ²:
   (n - 1) * S² / σ² = 15 * S² / σ² ~ χ²(15)
   (Perdemos 1 grau de liberdade ao estimar μ por x̄!)""",
        "logicSteps": [
            "Reconheça o padrão $\\sum_{i=1}^\\nu Z_i^2$: cada Normal padrão independente elevada ao quadrado contribui com $1$ grau de liberdade para $\\chi^2_\\nu$.",
            "Memorize os dois momentos imediatos: média $= \\nu$ e variância $= 2\\nu$.",
            "Na estatística da variância amostral $\\frac{(n-1)S^2}{\\sigma^2}$, o número de graus de liberdade é $n - 1$, não $n$."
        ],
        "pitfall": (
            "Achar que a distribuição Qui-Quadrado é simétrica como a Normal ou que pode assumir valores negativos, ou esquecer o fator $2$ na variância ($\\text{Var}(\\chi^2_\\nu) = 2\\nu$, não $\\nu$)."
        ),
        "memoryDiagram": {
            "caption": "Gênese de χ²(ν) como soma de ν quadrados de N(0,1) e seus momentos.",
            "cells": [
                {"idx": 0, "addr": "Definição", "val": "Q = Σᵢ₌₁ᵛ Zᵢ² ~ χ²(ν)", "tag": "Suporte x ≥ 0"},
                {"idx": 1, "addr": "Momentos", "val": "E(Q) = ν  |  Var(Q) = 2ν", "tag": "Assimétrica positiva"},
                {"idx": 2, "addr": "Amostra S²", "val": "(n - 1)S² / σ² ~ χ²(n - 1)", "tag": "gl = n - 1"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-13",
                "tabLabel": "Anatomia χ²",
                "badge": "Qui-Quadrado • gl",
                "title": "Construindo Q ~ χ²(5) e aplicando à variância amostral (n=16)",
                "desc": "Acompanhe os graus de liberdade, momentos e aditividade.",
                "kind": "1d",
                "codeLines": [
                    "Somar 5 variáveis Z_i² (iid N(0,1))",
                    "Calcular E(Q) = ν e Var(Q) = 2ν",
                    "Mapear (n-1)S²/σ² para n = 16"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"parcelas": "5", "suporte": "[0, +∞)", "gl": "5"},
                        "note": "Cada Z_i² >= 0 soma 1 grau de liberdade independente.",
                        "cells": [
                            {"idx": 0, "addr": "Parcelas", "label": "Z₁²..Z₅²", "val": "ν = 5", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"E(Q)": "5", "Var(Q)": "10", "assimetria": "positiva"},
                        "note": "Média = 5 e Variância = 2*5 = 10; moda fica em ν-2 = 3 (para ν >= 2).",
                        "cells": [
                            {"idx": 0, "addr": "Média", "label": "E(Q)", "val": "5", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Variância", "label": "Var(Q)", "val": "10", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"n": "16", "gl": "n - 1 = 15", "E(estat)": "15"},
                        "note": "Com n=16 observações normais, (15·S²)/σ² segue χ²(15).",
                        "cells": [
                            {"idx": 0, "addr": "Amostra", "label": "n", "val": "16", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Estatística", "label": "gl = n-1", "val": "χ²(15)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-4-14",
        "num": "4.14",
        "title": "Distribuição t de Student: Caudas Pesadas e Graus de Liberdade",
        "pdfRef": "BM6 Cap. 7 (7.7.3, pp. 191-192; PDF pp. 208-209) & Tabelas (p. 507+)",
        "summary": "Entenda a origem da distribuição $t_\\nu$, por que suas caudas são mais pesadas que as da Normal $N(0,1)$ quando $\\sigma$ é desconhecido e sua convergência para $Z$.",
        "conceptHtml": (
            "<p>Na prática de engenharia e estatística, raramente conhecemos o desvio-padrão populacional $\\sigma$; estimamo-lo pelo desvio-padrão amostral $S$. "
            "Essa incerteza adicional transforma a estatística padronizada de uma Normal em uma <strong>distribuição $t$ de Student</strong> com $\\nu$ graus de liberdade:</p>"
            "<p>$$T = \\frac{Z}{\\sqrt{Q / \\nu}} \\sim t_\\nu \\qquad \\text{onde } Z \\sim N(0,1),\\; Q \\sim \\chi^2_\\nu \\text{ independentes}$$</p>"
            "<p>Em amostragem de $N(\\mu, \\sigma^2)$ com tamanho $n$, temos $T = \\frac{\\bar{X} - \\mu}{S / \\sqrt{n}} \\sim t_{n-1}$ ($\\nu = n - 1$).</p>"
            "<p><strong>Propriedades comparadas à Normal Padrão (BM6 Seção 7.7.3):</strong></p>"
            "<ul>"
            "<li><strong>Simetria:</strong> Também tem forma de sino simétrico em torno de $0$, com $E(T) = 0$ (para $\\nu > 1$).</li>"
            "<li><strong>Caudas mais pesadas (mais dispersão):</strong> $\\text{Var}(T) = \\frac{\\nu}{\\nu - 2} > 1$ (para $\\nu > 2$). Para capturar $95\\%$ centrais com $\\nu = 5$, precisamos de $t_{5;\\,0{,}025} \\approx 2{,}571$ (bem maior que $z = 1{,}96$!).</li>"
            "<li><strong>Convergência:</strong> Quando $\\nu \\to \\infty$, $t_\\nu \\to N(0, 1)$ (na prática, para $\\nu \\ge 30$ os quantis já ficam muito próximos de $Z$, embora usar $t$ continue sendo o exato sob normalidade).</li>"
            "</ul>"
        ),
        "language": "math",
        "code": """# Distribuição t de Student — Efeito dos Graus de Liberdade (ν)
Estatística da média amostral com σ desconhecido:
  T = (X̄ - μ) / (S / √n) ~ t(ν = n - 1)

Comparação da Variância Var(T) = ν / (ν - 2) e do valor crítico 95% bilateral:
  • ν = 3   =>  Var(T) = 3 / 1 = 3,00      |  t_crit(95%) = 3,182
  • ν = 10  =>  Var(T) = 10 / 8 = 1,25     |  t_crit(95%) = 2,228
  • ν = 30  =>  Var(T) = 30 / 28 ≈ 1,071   |  t_crit(95%) = 2,042
  • ν -> ∞  =>  Var(T) -> 1,00  (Normal Z) |  z_crit(95%) = 1,960

Exemplo prático (ADS):
  Amostra de n = 12 execuções de uma query SQL (σ desconhecido):
  Graus de liberdade ν = n - 1 = 11.
  Como S varia de amostra para amostra, usamos t(11) em vez de Z!""",
        "logicSteps": [
            "Identifique quando usar $t$ no lugar de $Z$: quando $\\sigma$ populacional é <strong>desconhecido</strong> e substituído por $S$ amostral em população Normal.",
            "Lembre que $t_\\nu$ tem centro $0$, simetria bilateral, mas <strong>caudas mais pesadas</strong> e pico ligeiramente mais baixo que $N(0, 1)$.",
            "Quanto menor o número de graus de liberdade $\\nu = n - 1$, maior o valor crítico $t_{\\nu;\\alpha/2}$ para o mesmo nível de confiança."
        ],
        "pitfall": (
            "Usar $z = 1{,}96$ em amostras pequenas ($n = 10$) quando $\\sigma$ foi estimado por $S$, ou esquecer que a variância de $t_\\nu$ só é finita para $\\nu > 2$ (e maior que $1$, aproximando-se de $1$ apenas quando $\\nu$ cresce)."
        ),
        "memoryDiagram": {
            "caption": "Relação estrutural entre Z, χ² e t de Student e convergência conforme ν cresce.",
            "cells": [
                {"idx": 0, "addr": "Construção", "val": "T = Z / √(χ²ᵥ / ν) ~ tᵥ", "tag": "Z e χ² independentes"},
                {"idx": 1, "addr": "Dispersão", "val": "Var(T) = ν/(ν-2) > 1 (ν>2)", "tag": "Caudas mais pesadas"},
                {"idx": 2, "addr": "Limite ν→∞", "val": "tᵥ → N(0, 1)", "tag": "S converge para σ"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-14",
                "tabLabel": "Caudas t vs Z",
                "badge": "t de Student • ν",
                "title": "Observando Var(t_ν) e quantil 95% conforme ν cresce",
                "desc": "Veja como o aumento de graus de liberdade reduz o peso das caudas até coincidir com Z.",
                "kind": "1d",
                "codeLines": [
                    "Avaliar t(ν = 4): Var e t_0.975",
                    "Avaliar t(ν = 12): Var e t_0.975",
                    "Comparar com N(0, 1) (ν → ∞)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"nu": "4 (n=5)", "Var(T)": "4/2 = 2.00", "t_95": "2.776"},
                        "note": "Amostra muito pequena (n=5): variância é o dobro de Z e corte sobe para 2,776.",
                        "cells": [
                            {"idx": 0, "addr": "ν = 4", "label": "Var(T)", "val": "2.00", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Crítico", "label": "t₀.₉₇₅", "val": "2.776", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"nu": "12 (n=13)", "Var(T)": "12/10 = 1.20", "t_95": "2.179"},
                        "note": "Com ν = 12, caudas já encolheram bastante em direção à Normal.",
                        "cells": [
                            {"idx": 0, "addr": "ν = 12", "label": "Var(T)", "val": "1.20", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Crítico", "label": "t₀.₉₇₅", "val": "2.179", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"nu": "∞", "Var(Z)": "1.00", "z_95": "1.960"},
                        "note": "No limite ν → ∞, a incerteza sobre σ desaparece e t_ν coincide com N(0, 1).",
                        "cells": [
                            {"idx": 0, "addr": "ν → ∞", "label": "Var(Z)", "val": "1.00", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Crítico", "label": "z₀.₉₇₅", "val": "1.960", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-4-15",
        "num": "4.15",
        "title": "Distribuição F de Snedecor e Aplicações em SLA / Latência em ADS",
        "pdfRef": "BM6 Cap. 7 (7.7.4, pp. 192-193; PDF pp. 209-210) & Tabelas (p. 507+)",
        "summary": "Conheça a distribuição $F$ de Snedecor para razão de variâncias (ANOVA) e entenda como modelos contínuos assimétricos modelam SLAs (p95/p99) e latência em ADS.",
        "conceptHtml": (
            "<p>Se $U \\sim \\chi^2_{\\nu_1}$ e $V \\sim \\chi^2_{\\nu_2}$ são variáveis Qui-Quadrado independentes, a razão normalizada pelos respectivos graus de liberdade segue a <strong>distribuição $F$ de Snedecor</strong> com $(\\nu_1, \\nu_2)$ graus de liberdade:</p>"
            "<p>$$F = \\frac{U / \\nu_1}{V / \\nu_2} \\sim F_{\\nu_1,\\,\\nu_2} \\qquad (x > 0)$$</p>"
            "<p><strong>Propriedades-chave (BM6 Seção 7.7.4):</strong></p>"
            "<ul>"
            "<li><strong>Dois parâmetros de ordem:</strong> A ordem $(\\nu_1, \\nu_2)$ importa ($\\nu_1$ no numerador, $\\nu_2$ no denominador); a curva é definida apenas para $x > 0$ e é assimétrica positiva.</li>"
            "<li><strong>Inversão recíproca:</strong> Se $F \\sim F_{\\nu_1, \\nu_2}$, então $1/F \\sim F_{\\nu_2, \\nu_1}$, gerando a relação de quantis $F_{\\nu_1, \\nu_2;\\, 1-\\alpha} = 1 / F_{\\nu_2, \\nu_1;\\, \\alpha}$.</li>"
            "<li><strong>Papel na Inferência:</strong> Compara a variabilidade de duas populações normais ($S_1^2 / S_2^2$, Cap. 13) e fundamenta a tabela ANOVA (Cap. 15).</li>"
            "</ul>"
            "<p><strong>Aplicações em SLA e Latência em ADS:</strong> Embora a Normal modele médias e erros simétricos, a latência individual de requisições HTTP/SQL é <strong>estritamente positiva ($X > 0$) e fortemente assimétrica à direita</strong> (<em>long tail</em> causada por <em>GC pauses</em>, <em>cold starts</em> e contenção de locks). "
            "Modelar latências individuais com Normal gera absurdos como probabilidades para tempos negativos e subestima fortemente o <strong>p99</strong>; por isso, em engenharia de confiabilidade (SRE), usam-se modelos assimétricos ($\\text{Exp}(\\lambda)$, Gama, Log-Normal) para dimensionar SLAs e comparar dispersão entre clusters com $F$.</p>"
        ),
        "language": "math",
        "code": """# Distribuição F de Snedecor e Análise Crítica de SLA em ADS
Parte 1 — Comparando variância de latência entre dois clusters (F de Snedecor):
  Cluster A (nA = 16): sA² = 144 ms²  =>  gl1 = nA - 1 = 15
  Cluster B (nB = 21): sB² = 64 ms²   =>  gl2 = nB - 1 = 20
  Sob H0 (σA² = σB²):
    F_obs = sA² / sB² = 144 / 64 = 2,25  ~  F(ν1 = 15, ν2 = 20)
  Propriedade de inversão (se invertêssemos B/A):
    F(20, 15; 0,05) = 1 / F(15, 20; 0,95)

Parte 2 — Por que a Normal falha para SLA p99 de latência individual?
  Suponha tempos reais com média μ = 50 ms e σ = 40 ms:
  • Modelo Normal N(50, 40²): P(X < 0) = Φ(-1,25) ≈ 10,6% -> prevê tempo NEGATIVO!
    E p99_Normal = 50 + 2,326*40 = 143 ms (subestima caudas pesadas reais).
  • Modelo Exponencial(λ = 1/50 = 0,02 ms⁻¹): X >= 0 sempre!
    p99_Exp = -ln(0,01) / 0,02 = 4,6052 / 0,02 ≈ 230,3 ms (captura cauda longa!).""",
        "logicSteps": [
            "Na distribuição $F_{\\nu_1, \\nu_2}$, mantenha sempre a ordem estrita $(\\text{gl do numerador},\\; \\text{gl do denominador})$.",
            "Para achar o quantil inferior $F_{\\nu_1, \\nu_2;\\, \\alpha}$ a partir de uma tabela que só lista a cauda superior, inverta os graus de liberdade: $1/F_{\\nu_2, \\nu_1;\\, 1-\\alpha}$.",
            "Em engenharia de sistemas (ADS), desconfie da Normal para tempos individuais com $\\sigma$ próximo de $\\mu$ ou caudas longas (p95/p99): verifique suporte $x > 0$ e assimetria."
        ],
        "pitfall": (
            "Inverter a ordem dos graus de liberdade $(\\nu_1, \\nu_2)$ na tabela $F$, ou usar a Normal $N(\\mu, \\sigma^2)$ cegamente para estimar p99 de latências assimétricas (subestimando violações de SLA e gerando valores negativos)."
        ),
        "memoryDiagram": {
            "caption": "Mapa das 3 distribuições derivadas da Normal (χ², t, F) e modelagem de SLA em ADS.",
            "cells": [
                {"idx": 0, "addr": "F de Snedecor", "val": "F = (χ²ᵥ₁/ν₁) / (χ²ᵥ₂/ν₂)", "tag": "Razão de variâncias (ν₁, ν₂)"},
                {"idx": 1, "addr": "Inversão F", "val": "F(ν₁,ν₂; 1-α) = 1 / F(ν₂,ν₁; α)", "tag": "Troca ν₁ e ν₂ ao inverter"},
                {"idx": 2, "addr": "SLA p99 ADS", "val": "Exp/Gama/LogNormal > Normal", "tag": "X > 0 e cauda longa à direita"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-4-15",
                "tabLabel": "F e SLA p99",
                "badge": "F(ν₁,ν₂) • SRE/ADS",
                "title": "Razão F entre clusters e contraste Normal vs Exponencial no p99",
                "desc": "Compare os graus de liberdade da razão F e o erro de usar Normal no SLA p99.",
                "kind": "1d",
                "codeLines": [
                    "Calcular F_obs = sA² / sB² com gl1=15, gl2=20",
                    "Testar Normal N(50, 40²) em P(X<0) e p99",
                    "Calcular p99 na Exp(λ = 0.02/ms)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"sA2": "144", "sB2": "64", "F_obs": "2.25", "dist": "F(15, 20)"},
                        "note": "gl1 = 16 - 1 = 15 (numerador) e gl2 = 21 - 1 = 20 (denominador).",
                        "cells": [
                            {"idx": 0, "addr": "Razão F", "label": "sA²/sB²", "val": "2.25", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Modelo", "label": "(ν₁, ν₂)", "val": "F(15, 20)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"P_Normal(X<0)": "10.56% (absurdo!)", "p99_Normal": "143.0 ms"},
                        "note": "Normal atribui 10,6% de chance a latência negativa quando σ é grande frente a μ.",
                        "cells": [
                            {"idx": 0, "addr": "Normal X<0", "label": "Φ(-1.25)", "val": "0.1056 (!)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Normal p99", "label": "μ+2.326σ", "val": "143.0 ms", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"suporte": "[0, +∞)", "p99_Exp": "-ln(0.01)/0.02 = 230.3 ms"},
                        "note": "A Exponencial mantém X >= 0 e revela um p99 de 230,3 ms (61% maior que a Normal!).",
                        "cells": [
                            {"idx": 0, "addr": "Exp X<0", "label": "suporte", "val": "0.0000 (OK)", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Exp p99", "label": "q₀.₉₉", "val": "230.3 ms", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
]



MCQS_PE4 = [
    {
        "id": "pe-q4-01",
        "category": "pe-continuas",
        "subtopic": "4.1 Da VAD à VAC (FDP f(x))",
        "level": "Básico",
        "title": "Constante de normalização em FDP constante",
        "stem": "Uma variável aleatória contínua X possui função densidade f(x) = k para 2 ≤ x ≤ 7, e f(x) = 0 fora desse intervalo. Qual valor de k torna f(x) uma FDP válida (BM6 Cap. 7, 7.1)?",
        "code": "",
        "options": [
            "k = 0,10",
            "k = 0,20",
            "k = 0,50",
            "k = 1,00",
            "k = 5,00"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: a integral de f(x) em [2, 7] equivale à área do retângulo de base 7 - 2 = 5 e altura k, exigindo 5k = 1, logo k = 0,20.",
        "steps": [
            "Condição de normalização: ∫[2..7] k dx = 1.",
            "k · (7 - 2) = 5k = 1 ⇒ k = 1/5 = 0,20."
        ],
        "optionExplanations": [
            "Incorreta: resultaria em área total 5 × 0,10 = 0,50 (< 1).",
            "Correta: base 5 vezes altura 0,20 resulta exatamente em área 1.",
            "Incorreta: daria área 2,50.",
            "Incorreta: daria área 5,00.",
            "Incorreta: 5 é o comprimento do intervalo (1/k), não a densidade."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-02",
        "category": "pe-continuas",
        "subtopic": "4.1 Da VAD à VAC (FDP f(x))",
        "level": "Intermediário",
        "title": "Normalização quadrática e cálculo de intervalo",
        "stem": "Seja X uma VAC com FDP f(x) = c·x² para 0 ≤ x ≤ 3, e f(x) = 0 caso contrário. Quais são, respectivamente, o valor de c e a probabilidade P(0 ≤ X ≤ 1,5)?",
        "code": "",
        "options": [
            "c = 1/3 e P = 0,250",
            "c = 1/9 e P = 0,500",
            "c = 1/9 e P = 0,125",
            "c = 1/27 e P = 0,125",
            "c = 3 e P = 0,375"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: ∫[0..3] c·x² dx = c·(27/3) = 9c = 1 ⇒ c = 1/9; assim, P(0 ≤ X ≤ 1,5) = (1/27)·(1,5)³ = 3,375/27 = 0,125.",
        "steps": [
            "∫[0..3] c·x² dx = c · [x³/3]₀³ = c · 9 = 1 ⇒ c = 1/9.",
            "P(0 ≤ X ≤ 1,5) = ∫[0..1,5] (x²/9) dx = [x³/27]₀¹·⁵ = (1,5)³/27 = (1/2)³ = 1/8 = 0,125."
        ],
        "optionExplanations": [
            "Incorreta: ∫[0..3] (1/3)x² dx = 3 ≠ 1.",
            "Incorreta: c = 1/9 está correto, mas F(1,5) = (1,5/3)³ = 0,125, não 0,500.",
            "Correta: c = 1/9 e (1,5/3)³ = 0,5³ = 0,125.",
            "Incorreta: 1/27 é o coeficiente de x³/27 na primitiva F(x), não na FDP f(x).",
            "Incorreta: c = 3 viola a normalização (área = 27)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-03",
        "category": "pe-continuas",
        "subtopic": "4.2 Área=1 e P(X=c)=0",
        "level": "Básico",
        "title": "Probabilidade pontual em variável contínua",
        "stem": "O tempo de execução X (em ms) de uma consulta SQL segue uma distribuição contínua com f(5) = 0,18. Quanto vale P(X = 5)?",
        "code": "",
        "options": [
            "0",
            "0,18",
            "0,09",
            "0,82",
            "Depende do tamanho da amostra"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: em qualquer variável aleatória contínua, P(X = c) = ∫[c..c] f(x) dx = 0; f(5) = 0,18 é a densidade, não a probabilidade pontual.",
        "steps": [
            "Probabilidade em VAC é área sob f(x) em um intervalo.",
            "Um ponto isolado x = 5 tem largura nula, logo P(X = 5) = 0."
        ],
        "optionExplanations": [
            "Correta: toda probabilidade pontual P(X = c) é nula em distribuições contínuas.",
            "Incorreta: 0,18 é o valor da função densidade f(5), não uma probabilidade.",
            "Incorreta: não há divisão por 2 da densidade.",
            "Incorreta: 1 - f(5) não tem significado probabilístico.",
            "Incorreta: P(X = c) = 0 é uma propriedade axiomática da distribuição teórica."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-04",
        "category": "pe-continuas",
        "subtopic": "4.2 Área=1 e P(X=c)=0",
        "level": "Intermediário",
        "title": "Densidade maior que 1 e igualdade de extremos",
        "stem": "Considere a função f(x) = 5 para 0 ≤ x ≤ 0,2 e f(x) = 0 fora desse intervalo. Sobre f(x) e a variável X associada, assinale a alternativa CORRETA:",
        "code": "",
        "options": [
            "f(x) não pode ser uma FDP porque assume valor 5 > 1.",
            "P(0,05 < X < 0,15) é estritamente menor que P(0,05 ≤ X ≤ 0,15).",
            "f(x) é uma FDP válida e P(0,05 < X < 0,15) = P(0,05 ≤ X ≤ 0,15) = 0,50.",
            "P(X = 0,10) = 0,50 pois 0,10 é o ponto médio do intervalo.",
            "A área total sob f(x) vale 0,20."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: f(x) ≥ 0 e ∫[0..0,2] 5 dx = 5 × 0,2 = 1; como P(X=c)=0, extremos abertos e fechados dão a mesma área 5 × (0,15 - 0,05) = 0,50.",
        "steps": [
            "Verificar normalização: f(x) ≥ 0 e área = 5 · 0,2 = 1 (FDP válida mesmo com f(x) = 5 > 1).",
            "Como P(X = 0,05) = P(X = 0,15) = 0, P(0,05 < X < 0,15) = P(0,05 ≤ X ≤ 0,15) = 5 · 0,10 = 0,50."
        ],
        "optionExplanations": [
            "Incorreta: densidade f(x) pode exceder 1; apenas probabilidades (áreas) devem estar em [0, 1].",
            "Incorreta: extremos individuais têm probabilidade 0, então ambos os intervalos têm a mesma probabilidade.",
            "Correta: valida f(x) > 1 com área 1 e a igualdade entre intervalo aberto e fechado.",
            "Incorreta: P(X = 0,10) = 0; 0,50 é P(X ≤ 0,10).",
            "Incorreta: 0,20 é o comprimento do suporte; a área é 5 × 0,20 = 1."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-05",
        "category": "pe-continuas",
        "subtopic": "4.3 Acumulada F(x) e quantis/mediana",
        "level": "Básico",
        "title": "Cálculo de probabilidade de intervalo via F(x)",
        "stem": "Uma VAC X tem função acumulada F(x) = 0 para x < 0, F(x) = x² para 0 ≤ x ≤ 1 e F(x) = 1 para x > 1. Quanto vale P(0,4 < X ≤ 0,7)?",
        "code": "",
        "options": [
            "0,30",
            "0,33",
            "0,49",
            "0,65",
            "0,09"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: P(0,4 < X ≤ 0,7) = F(0,7) - F(0,4) = 0,7² - 0,4² = 0,49 - 0,16 = 0,33.",
        "steps": [
            "Use a propriedade P(a < X ≤ b) = F(b) - F(a).",
            "F(0,7) = 0,49 e F(0,4) = 0,16 ⇒ 0,49 - 0,16 = 0,33."
        ],
        "optionExplanations": [
            "Incorreta: 0,7 - 0,4 = 0,30 seria válido apenas para Uniforme(0, 1), onde F(x) = x.",
            "Correta: F(0,7) - F(0,4) = 0,49 - 0,16 = 0,33.",
            "Incorreta: 0,49 é apenas F(0,7) = P(X ≤ 0,7).",
            "Incorreta: soma 0,49 + 0,16 em vez de subtrair.",
            "Incorreta: calculou (0,7 - 0,4)² = 0,09 em vez de F(0,7) - F(0,4)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-06",
        "category": "pe-continuas",
        "subtopic": "4.3 Acumulada F(x) e quantis/mediana",
        "level": "Avançado",
        "title": "Encontrando F(x) e a mediana a partir da FDP",
        "stem": "Seja X com FDP f(x) = 0,5·x para 0 ≤ x ≤ 2, e 0 fora desse intervalo. Qual é a mediana teórica de X?",
        "code": "",
        "options": [
            "1,000",
            "1,333",
            "1,414",
            "1,500",
            "1,732"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: F(x) = ∫[0..x] 0,5t dt = x²/4 em [0, 2]; igualando F(Md) = 0,5, temos Md²/4 = 0,5 ⇒ Md² = 2 ⇒ Md = √2 ≈ 1,414.",
        "steps": [
            "Para 0 ≤ x ≤ 2, F(x) = ∫[0..x] 0,5t dt = x² / 4.",
            "Mediana Md satisfaz F(Md) = 0,5 ⇒ Md² / 4 = 0,5 ⇒ Md = √2 ≈ 1,414."
        ],
        "optionExplanations": [
            "Incorreta: 1,000 é o ponto médio do suporte, mas F(1) = 1/4 = 0,25 ≠ 0,5.",
            "Incorreta: 4/3 ≈ 1,333 é a média E(X) = ∫[0..2] 0,5x² dx, que é menor que a mediana por assimetria negativa.",
            "Correta: F(√2) = 2/4 = 0,50.",
            "Incorreta: F(1,5) = 2,25/4 = 0,5625 > 0,50.",
            "Incorreta: √3 ≈ 1,732 corresponde a F(√3) = 0,75 (3º quartil Q₃)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-07",
        "category": "pe-continuas",
        "subtopic": "4.4 Esperança e variância contínuas",
        "level": "Básico",
        "title": "Cálculo da esperança contínua E(X)",
        "stem": "Uma variável contínua X possui densidade f(x) = 2x para 0 ≤ x ≤ 1 (0 fora). Quanto vale a esperança matemática E(X) (BM6 Cap. 7, 7.2)?",
        "code": "",
        "options": [
            "1/4",
            "1/2",
            "2/3",
            "3/4",
            "1"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: E(X) = ∫[0..1] x · f(x) dx = ∫[0..1] 2x² dx = [2x³/3]₀¹ = 2/3.",
        "steps": [
            "Aplicar definição E(X) = ∫ x·f(x) dx no suporte [0, 1].",
            "∫[0..1] x·(2x) dx = ∫[0..1] 2x² dx = 2/3."
        ],
        "optionExplanations": [
            "Incorreta: seria a integral de x³/4 ou erro no expoente.",
            "Incorreta: 1/2 é E(X²) = ∫[0..1] 2x³ dx, não E(X).",
            "Correta: ∫[0..1] 2x² dx = 2/3.",
            "Incorreta: não corresponde à integral de 2x² em [0, 1].",
            "Incorreta: 1 é ∫[0..1] f(x) dx (a área total sem multiplicar por x)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-08",
        "category": "pe-continuas",
        "subtopic": "4.4 Esperança e variância contínuas",
        "level": "Intermediário",
        "title": "Transformação linear de média e variância contínuas",
        "stem": "O tempo de processamento X (em s) de uma tarefa possui E(X) = 10 s e Var(X) = 4 s². Se o custo em créditos é Y = 3X - 5, quais são E(Y) e Var(Y)?",
        "code": "",
        "options": [
            "E(Y) = 25 e Var(Y) = 7",
            "E(Y) = 30 e Var(Y) = 36",
            "E(Y) = 25 e Var(Y) = 12",
            "E(Y) = 25 e Var(Y) = 31",
            "E(Y) = 25 e Var(Y) = 36"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: E(3X - 5) = 3·10 - 5 = 25 e Var(3X - 5) = 3² · Var(X) = 9 · 4 = 36 (constantes aditivas não alteram a variância).",
        "steps": [
            "Linearidade da esperança: E(3X - 5) = 3·E(X) - 5 = 30 - 5 = 25.",
            "Propriedade da variância: Var(aX + b) = a²·Var(X) ⇒ 3² · 4 = 36."
        ],
        "optionExplanations": [
            "Incorreta: aplicou 3·4 - 5 = 7 na variância.",
            "Incorreta: esqueceu de subtrair 5 em E(Y).",
            "Incorreta: multiplicou Var(X) por 3 em vez de 3² = 9.",
            "Incorreta: subtraiu 5 de 36 (constante aditiva não altera dispersão).",
            "Correta: E(Y) = 25 e Var(Y) = 9 × 4 = 36."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-09",
        "category": "pe-continuas",
        "subtopic": "4.5 Uniforme Contínua U(a,b)",
        "level": "Básico",
        "title": "Média e variância da Uniforme Contínua U(a, b)",
        "stem": "Uma variável segue distribuição Uniforme Contínua X ~ U(4, 16). Quais são a esperança E(X) e a variância Var(X) (BM6 Cap. 7, 7.4.1)?",
        "code": "",
        "options": [
            "E(X) = 10 e Var(X) = 12",
            "E(X) = 10 e Var(X) = 24",
            "E(X) = 6 e Var(X) = 12",
            "E(X) = 10 e Var(X) = 72",
            "E(X) = 8 e Var(X) = 16"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: E(X) = (4 + 16)/2 = 10 e Var(X) = (16 - 4)² / 12 = 144 / 12 = 12.",
        "steps": [
            "E(X) = (a + b) / 2 = (4 + 16) / 2 = 10.",
            "Var(X) = (b - a)² / 12 = (16 - 4)² / 12 = 144 / 12 = 12."
        ],
        "optionExplanations": [
            "Correta: média 10 e variância 144/12 = 12.",
            "Incorreta: dividiu (b - a)² por 6 em vez de 12.",
            "Incorreta: 6 é (b - a)/2 (semiamplitude), não (a + b)/2.",
            "Incorreta: dividiu 144 por 2 em vez de 12.",
            "Incorreta: valores incompatíveis com [4, 16]."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-10",
        "category": "pe-continuas",
        "subtopic": "4.5 Uniforme Contínua U(a,b)",
        "level": "Intermediário",
        "title": "Probabilidade em intervalo da Uniforme U(0, 20)",
        "stem": "Um serviço de backup executa varredura a cada 20 minutos. Um arquivo salvo em instante aleatório aguarda um tempo X ~ U(0, 20) min até ser copiado. Qual é P(5 ≤ X ≤ 11)?",
        "code": "",
        "options": [
            "0,20",
            "0,25",
            "0,30",
            "0,55",
            "0,60"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: f(x) = 1/20 = 0,05 em [0, 20], logo P(5 ≤ X ≤ 11) = (11 - 5) / (20 - 0) = 6 / 20 = 0,30.",
        "steps": [
            "FDP constante: f(x) = 1 / 20.",
            "P(5 ≤ X ≤ 11) = (11 - 5) / 20 = 6 / 20 = 0,30."
        ],
        "optionExplanations": [
            "Incorreta: corresponde a comprimento 4, não 6.",
            "Incorreta: corresponde a comprimento 5 (5/20).",
            "Correta: (11 - 5) / 20 = 0,30.",
            "Incorreta: 11/20 = 0,55 é P(X ≤ 11).",
            "Incorreta: 0,60 é o dobro da probabilidade correta."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-11",
        "category": "pe-continuas",
        "subtopic": "4.6 Exponencial(λ)",
        "level": "Básico",
        "title": "Ligação entre Processo de Poisson e Exponencial",
        "stem": "Pacotes chegam a um roteador seguindo um Processo de Poisson com taxa média de λ = 4 pacotes por minuto. Qual é a distribuição do tempo contínuo T (em minutos) entre duas chegadas consecutivas e sua média E(T)?",
        "code": "",
        "options": [
            "T ~ Exp(λ = 4) com E(T) = 4 min",
            "T ~ Exp(λ = 4) com E(T) = 0,25 min",
            "T ~ Exp(λ = 0,25) com E(T) = 0,25 min",
            "T ~ U(0, 4) com E(T) = 2 min",
            "T ~ N(4, 4) com E(T) = 4 min"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: se chegadas seguem Poisson(λ = 4/min), o tempo entre chegadas segue Exp(λ = 4 min⁻¹) com média E(T) = 1/λ = 1/4 = 0,25 min (15 s).",
        "steps": [
            "No Processo de Poisson com taxa λ, o tempo entre eventos segue Exp(λ).",
            "Como λ = 4 pacotes/min, a média entre chegadas é E(T) = 1/4 = 0,25 min."
        ],
        "optionExplanations": [
            "Incorreta: E(T) = 1/λ = 0,25 min, não λ.",
            "Correta: taxa λ = 4 min⁻¹ gera média 1/4 = 0,25 min.",
            "Incorreta: se λ fosse 0,25, a média seria 1/0,25 = 4 min.",
            "Incorreta: o tempo entre chegadas de Poisson não é Uniforme.",
            "Incorreta: a Normal tem suporte negativo e não modela tempos entre chegadas de Poisson."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-12",
        "category": "pe-continuas",
        "subtopic": "4.6 Exponencial(λ)",
        "level": "Intermediário",
        "title": "Cauda direita e mediana da Exponencial",
        "stem": "O tempo X (em segundos) até a resposta de um cache externo segue X ~ Exp(λ = 0,1 s⁻¹). Qual expressão fornece P(X > 10) e quanto vale aproximadamente?",
        "code": "",
        "options": [
            "1 - e⁻¹ ≈ 0,6321",
            "e⁻⁰·¹ ≈ 0,9048",
            "e⁻¹ ≈ 0,3679",
            "e⁻¹⁰ ≈ 0,000045",
            "0,1 · e⁻¹ ≈ 0,0368"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: na Exponencial, P(X > x) = e^(-λx); logo P(X > 10) = e^(-0,1 × 10) = e⁻¹ ≈ 0,3679.",
        "steps": [
            "Sobrevivência exponencial: P(X > x) = e^(-λx).",
            "Para λ = 0,1 e x = 10: λx = 1 ⇒ P(X > 10) = e⁻¹ ≈ 0,3679."
        ],
        "optionExplanations": [
            "Incorreta: 1 - e⁻¹ é P(X ≤ 10), a acumulada F(10).",
            "Incorreta: esqueceu de multiplicar λ = 0,1 por x = 10.",
            "Correta: P(X > 10) = e^(-0,1·10) = e⁻¹ ≈ 0,3679.",
            "Incorreta: usou λ = 1 em vez de λ = 0,1.",
            "Incorreta: 0,1·e⁻¹ é a densidade f(10), não a probabilidade P(X > 10)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-13",
        "category": "pe-continuas",
        "subtopic": "4.7 Falta de memória da Exponencial",
        "level": "Intermediário",
        "title": "Probabilidade condicional pela falta de memória",
        "stem": "A duração X (em horas) de uma sessão de conexão sem desgaste segue distribuição Exponencial com média de 8 horas (λ = 0,125 h⁻¹). Sabendo que a sessão já está ativa há 4 horas, qual a probabilidade de ela durar mais de 12 horas no total, isto é, P(X > 12 | X > 4)?",
        "code": "",
        "options": [
            "e⁻¹·⁵ ≈ 0,2231",
            "e⁻¹ ≈ 0,3679",
            "1 - e⁻¹ ≈ 0,6321",
            "e⁻⁰·⁵ ≈ 0,6065",
            "e⁻² ≈ 0,1353"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: pela falta de memória, P(X > 12 | X > 4) = P(X > 12 - 4) = P(X > 8) = e^(-0,125 × 8) = e⁻¹ ≈ 0,3679.",
        "steps": [
            "Identifique s = 4 e s + t = 12 ⇒ tempo adicional t = 12 - 4 = 8 h.",
            "Pela falta de memória: P(X > 12 | X > 4) = P(X > 8) = e^(-0,125 · 8) = e⁻¹ ≈ 0,3679."
        ],
        "optionExplanations": [
            "Incorreta: e⁻¹·⁵ é P(X > 12) incondicional.",
            "Correta: t = 8 h e λt = 0,125 × 8 = 1 ⇒ e⁻¹ ≈ 0,3679.",
            "Incorreta: 1 - e⁻¹ é P(X ≤ 12 | X > 4), a chance de encerrar nas próximas 8 horas.",
            "Incorreta: e⁻⁰·⁵ corresponde a t = 4 h, não t = 8 h.",
            "Incorreta: e⁻² corresponde a t = 16 h."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-14",
        "category": "pe-continuas",
        "subtopic": "4.7 Falta de memória da Exponencial",
        "level": "Avançado",
        "title": "Interpretação da ausência de memória e taxa de falha",
        "stem": "Sobre a propriedade da falta de memória em distribuições contínuas (BM6 Cap. 7, 7.4.3), assinale a afirmação CORRETA:",
        "code": "",
        "options": [
            "Tanto a Uniforme U(a,b) quanto a Exponencial(λ) possuem a propriedade da falta de memória.",
            "Na Exponencial, se um sistema já operou por s horas sem falhar, sua esperança residual de vida passa a ser (1/λ) - s.",
            "A Exponencial é adequada para modelar desgaste mecânico progressivo porque sua taxa de falha cresce com o tempo.",
            "A Exponencial é a única distribuição contínua sem memória, o que equivale a uma taxa instantânea de falha constante h(t) = λ.",
            "Na Normal N(μ, σ²), vale P(X > μ + t | X > μ) = P(X > t)."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: apenas a distribuição Exponencial (entre as contínuas) tem ausência de memória, refletida por uma taxa de risco constante h(t) = λ.",
        "steps": [
            "Em U(a, b), quanto mais tempo passa dentro de [a, b], mais perto está o limite máximo b (não há falta de memória).",
            "Na Exponencial, P(X > s+t | X > s) = P(X > t), mantendo a vida residual esperada igual a 1/λ."
        ],
        "optionExplanations": [
            "Incorreta: a Uniforme tem limite superior b finito; quanto mais se aproxima de b, maior a chance de encerrar.",
            "Incorreta: a esperança residual permanece exatamente 1/λ, não (1/λ) - s.",
            "Incorreta: justamente por ter taxa de falha constante, a Exponencial não modela desgaste progressivo.",
            "Correta: unicidade contínua da falta de memória e taxa de falha constante λ.",
            "Incorreta: na Normal, P(X > μ + t | X > μ) = 2·(1 - Φ(t/σ)) ≠ P(X > t)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-15",
        "category": "pe-continuas",
        "subtopic": "4.8 Normal N(μ,σ²)",
        "level": "Básico",
        "title": "Extração de parâmetros na notação N(μ, σ²)",
        "stem": "Na notação adotada por Bussab & Morettin (BM6 Cap. 7, 7.4.2), se X ~ N(80, 16), quais são respectivamente a média, o desvio-padrão e os dois pontos de inflexão da curva?",
        "code": "",
        "options": [
            "μ = 80, σ = 16 e inflexões em 64 e 96",
            "μ = 80, σ = 4 e inflexões em 76 e 84",
            "μ = 16, σ = 80 e inflexões em -64 e 96",
            "μ = 80, σ = 4 e inflexões em 72 e 88",
            "μ = 80, σ = 2 e inflexões em 78 e 82"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: N(80, 16) indica μ = 80 e variância σ² = 16, logo σ = √16 = 4 e os pontos de inflexão ocorrem em μ ± σ = 80 ± 4 (76 e 84).",
        "steps": [
            "Identificar μ = 80 e σ² = 16 ⇒ σ = √16 = 4.",
            "Pontos de inflexão da Normal ficam em μ - σ = 76 e μ + σ = 84."
        ],
        "optionExplanations": [
            "Incorreta: tratou a variância 16 como se fosse o desvio-padrão σ.",
            "Correta: μ = 80, σ = √16 = 4, inflexões em 80 ± 4.",
            "Incorreta: inverteu média e variância.",
            "Incorreta: 72 e 88 correspondem a μ ± 2σ, não aos pontos de inflexão.",
            "Incorreta: σ = √16 = 4, não 2."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-16",
        "category": "pe-continuas",
        "subtopic": "4.8 Normal N(μ,σ²)",
        "level": "Intermediário",
        "title": "Fechamento linear da distribuição Normal",
        "stem": "Se a temperatura interna em °C segue X ~ N(50, 9), qual é a distribuição da variável convertida Y = 2X + 10?",
        "code": "",
        "options": [
            "Y ~ N(110, 18)",
            "Y ~ N(110, 28)",
            "Y ~ N(110, 36)",
            "Y ~ N(100, 36)",
            "Y ~ N(110, 6)"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: Y permanece Normal com E(Y) = 2(50) + 10 = 110 e Var(Y) = 2² · 9 = 36, logo Y ~ N(110, 36).",
        "steps": [
            "E(Y) = 2·50 + 10 = 110.",
            "Var(Y) = 2² · σ² = 4 · 9 = 36 ⇒ Y ~ N(110, 36)."
        ],
        "optionExplanations": [
            "Incorreta: multiplicou a variância por 2 em vez de 2² = 4.",
            "Incorreta: somou +10 na variância após multiplicar por 2.",
            "Correta: N(110, 36) na parametrização N(μ, σ²).",
            "Incorreta: esqueceu de somar 10 na média.",
            "Incorreta: 6 é o desvio-padrão σ_Y = √36, mas a notação N(μ, σ²) recebe a variância 36."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-17",
        "category": "pe-continuas",
        "subtopic": "4.9 Regra empírica 68/95/99.7 e padronização Z",
        "level": "Básico",
        "title": "Regra empírica 68 / 95 / 99,7 em SLA de memória",
        "stem": "O uso de memória RAM de um pod segue X ~ N(μ = 200 MB, σ² = 25 MB²). Pela regra empírica (68,27% / 95,45% / 99,73%), qual porcentagem aproximada dos ciclos ultrapassa 210 MB?",
        "code": "",
        "options": [
            "4,55%",
            "2,28%",
            "15,87%",
            "0,13%",
            "31,73%"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: σ = √25 = 5 MB; 210 MB corresponde a μ + 2σ (z = +2). Como ±2σ concentra 95,45%, sobram 4,55% nas duas caudas, ou 2,28% apenas acima de 210 MB.",
        "steps": [
            "σ = √25 = 5 MB ⇒ z = (210 - 200) / 5 = +2,00.",
            "P(-2 ≤ Z ≤ 2) ≈ 95,45% ⇒ duas caudas somam 4,55% ⇒ cauda direita P(Z > 2) = 4,55% / 2 ≈ 2,28%."
        ],
        "optionExplanations": [
            "Incorreta: 4,55% é a soma das duas caudas (X < 190 ou X > 210).",
            "Correta: metade da área externa a ±2σ vale 4,55%/2 ≈ 2,28%.",
            "Incorreta: 15,87% é a cauda acima de μ + 1σ (205 MB).",
            "Incorreta: 0,13% é a cauda acima de μ + 3σ (215 MB).",
            "Incorreta: 31,73% é a soma das duas caudas fora de ±1σ."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-18",
        "category": "pe-continuas",
        "subtopic": "4.9 Regra empírica 68/95/99.7 e padronização Z",
        "level": "Intermediário",
        "title": "Comparação de desvios relativos via escore Z",
        "stem": "Em produção, o Serviço A tem latência média μ_A = 80 ms com σ_A = 10 ms e mediu 98 ms; o Serviço B tem μ_B = 200 ms com σ_B = 12 ms e mediu 224 ms. Qual medição é mais extrema em relação ao próprio comportamento normal?",
        "code": "",
        "options": [
            "Serviço A, pois 98 ms é proporcionalmente 22,5% acima de 80 ms.",
            "Serviço B, pois seu escore padronizado z_B = +2,00 supera z_A = +1,80.",
            "Ambos são igualmente extremos, pois 98 - 80 = 18 e 224 - 200 = 24 são próximos.",
            "Serviço A, pois seu desvio-padrão σ_A = 10 é menor que σ_B = 12.",
            "Não é possível comparar sem saber o tamanho da amostra n."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: z_A = (98 - 80)/10 = +1,80 e z_B = (224 - 200)/12 = +2,00; portanto o Serviço B está a 2 desvios-padrão acima da sua média, sendo mais atípico.",
        "steps": [
            "Padronize A: z_A = (98 - 80) / 10 = +1,80.",
            "Padronize B: z_B = (224 - 200) / 12 = +2,00 (> 1,80)."
        ],
        "optionExplanations": [
            "Incorreta: razão percentual simples (x/μ) ignora a variabilidade σ de cada serviço.",
            "Correta: o escore z coloca métricas de escalas distintas na mesma unidade de desvios-padrão.",
            "Incorreta: diferenças absolutas em ms não consideram σ.",
            "Incorreta: σ menor não torna a observação de A mais extrema quando z_A < z_B.",
            "Incorreta: a comparação usa diretamente os parâmetros populacionais μ e σ dados."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-19",
        "category": "pe-continuas",
        "subtopic": "4.10 Leitura da Tabela Normal Padrão Φ(z)",
        "level": "Básico",
        "title": "Simetria para z negativo na Tabela Normal Padrão",
        "stem": "Sabendo que Φ(1,50) = P(Z ≤ 1,50) = 0,9332 na Normal Padrão Z ~ N(0, 1), quanto vale P(Z ≤ -1,50)?",
        "code": "",
        "options": [
            "0,9332",
            "0,4332",
            "0,0668",
            "0,1336",
            "-0,9332"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: pela simetria da Normal Padrão em torno de 0, Φ(-1,50) = 1 - Φ(1,50) = 1 - 0,9332 = 0,0668.",
        "steps": [
            "Use a identidade de simetria Φ(-a) = 1 - Φ(a).",
            "1 - 0,9332 = 0,0668."
        ],
        "optionExplanations": [
            "Incorreta: 0,9332 é P(Z ≥ -1,50) = P(Z ≤ +1,50).",
            "Incorreta: 0,4332 é P(0 ≤ Z ≤ 1,50).",
            "Correta: Φ(-1,50) = 1 - 0,9332 = 0,0668.",
            "Incorreta: 0,1336 é a soma das duas caudas P(|Z| > 1,50).",
            "Incorreta: probabilidades jamais são negativas."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-20",
        "category": "pe-continuas",
        "subtopic": "4.10 Leitura da Tabela Normal Padrão Φ(z)",
        "level": "Intermediário",
        "title": "Conversão da tabela centralizada de BM6 P(0 ≤ Z ≤ z)",
        "stem": "Na tabela da Normal Padrão de Bussab & Morettin (BM6 Tabelas, p. 507+), lê-se para z = 1,64 o valor tabelado P(0 ≤ Z ≤ 1,64) = 0,4495. Quais são respectivamente Φ(1,64) = P(Z ≤ 1,64) e P(Z > 1,64)?",
        "code": "",
        "options": [
            "0,4495 e 0,5505",
            "0,9495 e 0,0505",
            "0,8990 e 0,1010",
            "0,9495 e 0,4495",
            "0,5505 e 0,4495"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: na tabela centralizada de BM6, soma-se 0,5000 da metade esquerda: Φ(1,64) = 0,5 + 0,4495 = 0,9495, e P(Z > 1,64) = 0,5 - 0,4495 = 0,0505.",
        "steps": [
            "Φ(1,64) = P(Z ≤ 0) + P(0 ≤ Z ≤ 1,64) = 0,5000 + 0,4495 = 0,9495.",
            "P(Z > 1,64) = 1 - 0,9495 = 0,0505."
        ],
        "optionExplanations": [
            "Incorreta: esqueceu de somar 0,5000 da metade negativa da curva.",
            "Correta: 0,5 + 0,4495 = 0,9495 e complemento 0,0505.",
            "Incorreta: 0,8990 é o intervalo simétrico P(-1,64 ≤ Z ≤ 1,64).",
            "Incorreta: a cauda direita não vale 0,4495.",
            "Incorreta: inverteu e esqueceu a metade esquerda."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-21",
        "category": "pe-continuas",
        "subtopic": "4.11 Problema inverso na Normal (percentis)",
        "level": "Intermediário",
        "title": "Determinando nota de corte (percentil p95)",
        "stem": "As notas de um exame seguem distribuição Normal N(μ = 500, σ² = 10000), com σ = 100. Sabendo que Φ(1,645) = 0,95, qual deve ser a nota mínima para figurar entre os 5% melhores candidatos?",
        "code": "",
        "options": [
            "516,45",
            "628,20",
            "664,50",
            "696,00",
            "732,60"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: estar entre os 5% melhores significa P(X ≤ x) = 0,95, logo z = 1,645 e x = 500 + 1,645 × 100 = 664,50.",
        "steps": [
            "Top 5% equivale ao percentil 95: P(X ≤ x) = 0,95 ⇒ z = 1,645.",
            "x = μ + z·σ = 500 + 1,645 · 100 = 664,50."
        ],
        "optionExplanations": [
            "Incorreta: multiplicou 1,645 por 10 em vez de σ = 100.",
            "Incorreta: usou z = 1,282 (percentil 90 / top 10%).",
            "Correta: 500 + 1,645 × 100 = 664,50.",
            "Incorreta: usou z = 1,960 (que corresponde ao p97,5 / 2,5% superiores).",
            "Incorreta: usou z = 2,326 (que corresponde ao p99 / 1% superiores)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-22",
        "category": "pe-continuas",
        "subtopic": "4.11 Problema inverso na Normal (percentis)",
        "level": "Avançado",
        "title": "Encontrando o primeiro quartil Q₁ na Normal",
        "stem": "O tempo de build em CI/CD segue X ~ N(μ = 100 s, σ² = 400 s²). Sabendo que Φ(0,6745) ≈ 0,75, qual é o primeiro quartil Q₁ (percentil 25) de X?",
        "code": "",
        "options": [
            "73,02 s",
            "86,51 s",
            "93,26 s",
            "113,49 s",
            "67,10 s"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: σ = √400 = 20 s; por simetria, Φ(-0,6745) = 1 - 0,75 = 0,25, logo Q₁ = 100 - 0,6745 × 20 = 86,51 s.",
        "steps": [
            "Extrair σ = √400 = 20 s.",
            "Para p = 0,25 < 0,5, z₀,₂₅ = -z₀,₇₅ = -0,6745 ⇒ Q₁ = 100 + (-0,6745)·20 = 86,51 s."
        ],
        "optionExplanations": [
            "Incorreta: usou z = -1,349 em vez de -0,6745.",
            "Correta: 100 - 0,6745 × 20 = 86,51 s.",
            "Incorreta: dividiu 0,6745·20 por 2.",
            "Incorreta: calculou Q₃ = 100 + 0,6745 × 20 = 113,49 s (3º quartil).",
            "Incorreta: usou z = -1,645 (p5) em vez de p25."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-23",
        "category": "pe-continuas",
        "subtopic": "4.12 Aproximação Normal à Binomial c/ correção 0.5",
        "level": "Básico",
        "title": "Critério de validade para aproximação Normal à Binomial",
        "stem": "Segundo Bussab & Morettin (BM6 Cap. 7, 7.5), quando podemos aproximar X ~ Bin(n, p) por uma distribuição Normal N(np, np(1-p))?",
        "code": "",
        "options": [
            "Apenas quando p = 0,50 exatamente.",
            "Sempre que n ≥ 10, independentemente do valor de p.",
            "Quando np ≥ 5 e n(1 - p) ≥ 5.",
            "Quando np < 1 e n > 100 (caso raro).",
            "Apenas quando a variância np(1-p) for menor que 1."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: a regra prática padrão exige que tanto os sucessos esperados (np) quanto os fracassos esperados (n(1-p)) sejam pelo menos 5.",
        "steps": [
            "Se np ou n(1-p) forem muito pequenos, a Binomial é fortemente assimétrica.",
            "Exigir np ≥ 5 e n(1-p) ≥ 5 garante simetria suficiente para a curva Normal."
        ],
        "optionExplanations": [
            "Incorreta: p não precisa ser 0,5; basta n grande suficiente para np ≥ 5 e n(1-p) ≥ 5.",
            "Incorreta: se n=20 e p=0,01, np=0,2 < 5 e a Normal falha.",
            "Correta: critério clássico de validade da aproximação Normal à Binomial.",
            "Incorreta: np pequeno com n grande é domínio da aproximação de Poisson, não Normal.",
            "Incorreta: variância pequena torna a curva discreta esparsa; queremos np(1-p) moderado/grande."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-24",
        "category": "pe-continuas",
        "subtopic": "4.12 Aproximação Normal à Binomial c/ correção 0.5",
        "level": "Avançado",
        "title": "Correção de continuidade em desigualdade estrita P(X > 36)",
        "stem": "Seja X ~ Bin(n = 64, p = 0,5), onde μ = 32 e σ = √(64·0,5·0,5) = 4. Ao aproximar P(X > 36) pela Normal Y ~ N(32, 16) usando correção de continuidade de 0,5, qual valor padronizado z deve ser calculado?",
        "code": "",
        "options": [
            "z = (36 - 32) / 4 = 1,000",
            "z = (35,5 - 32) / 4 = 0,875",
            "z = (36,5 - 32) / 4 = 1,125",
            "z = (37 - 32) / 4 = 1,250",
            "z = (36,5 - 32) / 16 = 0,281"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: no domínio discreto, X > 36 equivale a X ≥ 37, cuja barra inicia em 36,5; logo P(X > 36) ≈ P(Y ≥ 36,5) e z = (36,5 - 32)/4 = +1,125.",
        "steps": [
            "X > 36 exclui o inteiro 36 e começa em X = 37.",
            "A barra contínua de 37 começa em 36,5 ⇒ z = (36,5 - 32) / 4 = 1,125."
        ],
        "optionExplanations": [
            "Incorreta: omitiu a correção de continuidade de 0,5.",
            "Incorreta: 35,5 corresponde a P(X ≥ 36), que inclui o 36.",
            "Correta: X > 36 ⇔ X ≥ 37 → Y ≥ 36,5 → z = 1,125.",
            "Incorreta: usou 37 sem correção de continuidade.",
            "Incorreta: dividiu pela variância σ² = 16 em vez do desvio-padrão σ = 4."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-25",
        "category": "pe-continuas",
        "subtopic": "4.13 Qui-Quadrado χ²",
        "level": "Básico",
        "title": "Momentos e origem da distribuição Qui-Quadrado",
        "stem": "Sejam Z₁, Z₂, ..., Z₈ variáveis aleatórias independentes com distribuição N(0, 1) e Q = Z₁² + Z₂² + ... + Z₈². Qual é a distribuição de Q, sua média e sua variância (BM6 Cap. 7, 7.7.2)?",
        "code": "",
        "options": [
            "Q ~ χ²(8), E(Q) = 8 e Var(Q) = 8",
            "Q ~ χ²(8), E(Q) = 8 e Var(Q) = 16",
            "Q ~ χ²(7), E(Q) = 7 e Var(Q) = 14",
            "Q ~ t(8), E(Q) = 0 e Var(Q) = 8/6",
            "Q ~ N(8, 16), simétrica em torno de 8"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: a soma dos quadrados de ν = 8 Normais padrão independentes segue χ²(8), com E(Q) = ν = 8 e Var(Q) = 2ν = 16.",
        "steps": [
            "Q = Σᵢ₌₁⁸ Zᵢ² ~ χ²(ν = 8).",
            "Pelas fórmulas de χ²(ν): E(Q) = 8 e Var(Q) = 2 · 8 = 16."
        ],
        "optionExplanations": [
            "Incorreta: Var(χ²_ν) = 2ν = 16, não ν.",
            "Correta: χ²(8) com E(Q) = 8 e Var(Q) = 16.",
            "Incorreta: não há perda de grau de liberdade quando as médias conhecidas das Zᵢ são 0.",
            "Incorreta: t(8) é razão envolvendo Z/√(Q/ν), não soma de quadrados.",
            "Incorreta: χ²(8) tem suporte [0, +∞) e é assimétrica positiva."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-26",
        "category": "pe-continuas",
        "subtopic": "4.13 Qui-Quadrado χ²",
        "level": "Intermediário",
        "title": "Distribuição da variância amostral sob normalidade",
        "stem": "Uma amostra aleatória simples de tamanho n = 25 é extraída de uma população Normal N(μ, σ²), produzindo variância amostral S². Qual estatística segue exatamente a distribuição χ²(24)?",
        "code": "",
        "options": [
            "25·S² / σ²",
            "24·S² / σ²",
            "24·S / σ",
            "(X̄ - μ) / (S / √25)",
            "S² / 24"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: sob amostragem de N(μ, σ²), (n - 1)S² / σ² segue χ²(n - 1); para n = 25, 24·S² / σ² ~ χ²(24).",
        "steps": [
            "A variância amostral S² divide por (n - 1) = 24 após estimar μ por X̄.",
            "Logo, (n - 1)S² / σ² = 24·S² / σ² ~ χ²(24)."
        ],
        "optionExplanations": [
            "Incorreta: usa n = 25 em vez de n - 1 = 24 (1 grau de liberdade foi consumido por X̄).",
            "Correta: (n - 1)S² / σ² ~ χ²(n - 1) = χ²(24).",
            "Incorreta: falta elevar ao quadrado S e σ.",
            "Incorreta: essa razão segue t(24), não χ²(24).",
            "Incorreta: falta normalizar por σ² e multiplicar por (n - 1)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-27",
        "category": "pe-continuas",
        "subtopic": "4.14 t de Student",
        "level": "Básico",
        "title": "Comparação entre t de Student e Normal Padrão",
        "stem": "Em comparação com a Normal Padrão Z ~ N(0, 1), qual afirmação descreve CORRETAMENTE a distribuição t de Student com ν graus de liberdade (BM6 Cap. 7, 7.7.3)?",
        "code": "",
        "options": [
            "É assimétrica à direita e definida apenas para valores positivos.",
            "É simétrica em torno de 0, mas possui caudas mais pesadas (maior variância) que N(0, 1), convergindo para N(0, 1) quando ν → ∞.",
            "Tem pico mais alto e caudas mais finas que N(0, 1) porque usa S no lugar de σ.",
            "Sua variância é sempre menor que 1 para qualquer ν ≥ 3.",
            "Deve ser usada exclusivamente quando o desvio-padrão populacional σ é conhecido."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: t_ν é simétrica em 0, tem caudas mais pesadas devido à incerteza adicional ao estimar σ por S, e converge para N(0, 1) quando ν → ∞.",
        "steps": [
            "t_ν = Z / √(Q/ν) preserva a simetria de Z em torno de 0.",
            "O denominador aleatório √(Q/ν) aumenta a dispersão: Var(t_ν) = ν/(ν-2) > 1."
        ],
        "optionExplanations": [
            "Incorreta: essa é a descrição de χ² e F, não da t de Student.",
            "Correta: resume simetria, caudas pesadas e convergência assintótica para N(0, 1).",
            "Incorreta: o pico de t_ν é mais baixo e as caudas são mais pesadas que N(0, 1).",
            "Incorreta: ν/(ν-2) é estritamente maior que 1 para todo ν > 2.",
            "Incorreta: com σ conhecido usa-se Z; t surge justamente quando σ é desconhecido e substituído por S."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-28",
        "category": "pe-continuas",
        "subtopic": "4.14 t de Student",
        "level": "Intermediário",
        "title": "Variância da distribuição t de Student",
        "stem": "Qual é a variância de uma variável T com distribuição t de Student com ν = 6 graus de liberdade?",
        "code": "",
        "options": [
            "1,00",
            "1,20",
            "1,50",
            "3,00",
            "12,00"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: para ν > 2, Var(t_ν) = ν / (ν - 2) = 6 / (6 - 2) = 6 / 4 = 1,50.",
        "steps": [
            "Aplicar fórmula Var(t_ν) = ν / (ν - 2) válida para ν > 2.",
            "Substituir ν = 6: 6 / 4 = 1,50."
        ],
        "optionExplanations": [
            "Incorreta: 1,00 é a variância da Normal Padrão Z (limite ν → ∞).",
            "Incorreta: 1,20 corresponde a ν = 12 (12/10).",
            "Correta: 6 / (6 - 2) = 1,50.",
            "Incorreta: 3,00 corresponde a ν = 3 (3/1).",
            "Incorreta: 2ν = 12 é a variância de χ²(6), não de t(6)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-29",
        "category": "pe-continuas",
        "subtopic": "4.15 F de Snedecor e SLA/latência em ADS",
        "level": "Intermediário",
        "title": "Propriedade recíproca da distribuição F de Snedecor",
        "stem": "Na tabela da distribuição F de Snedecor (BM6 Cap. 7, 7.7.4), sabe-se que o quantil superior de 95% para (ν₁ = 20, ν₂ = 10) é F(20, 10; 0,95) ≈ 2,77. Usando a propriedade de inversão, quanto vale aproximadamente o quantil inferior F(10, 20; 0,05)?",
        "code": "",
        "options": [
            "-2,770",
            "0,050",
            "0,361",
            "1,385",
            "2,770"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: pela propriedade recíproca F(ν₁, ν₂; α) = 1 / F(ν₂, ν₁; 1 - α), temos F(10, 20; 0,05) = 1 / 2,77 ≈ 0,361.",
        "steps": [
            "Se F ~ F(10, 20), então 1/F ~ F(20, 10) (inverte a ordem dos graus de liberdade).",
            "F(10, 20; 0,05) = 1 / F(20, 10; 0,95) = 1 / 2,77 ≈ 0,361."
        ],
        "optionExplanations": [
            "Incorreta: F tem suporte estritamente positivo (x > 0), jamais negativo.",
            "Incorreta: confundiu a probabilidade α = 0,05 com o quantil.",
            "Correta: 1 / 2,77 ≈ 0,361 (trocando corretamente ν₁ e ν₂).",
            "Incorreta: dividiu por 2 sem fundamento.",
            "Incorreta: 2,77 é a cauda direita com graus invertidos, não a cauda esquerda."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q4-30",
        "category": "pe-continuas",
        "subtopic": "4.15 F de Snedecor e SLA/latência em ADS",
        "level": "Avançado",
        "title": "Limitações da Normal em SLA p99 de latência em ADS",
        "stem": "Um engenheiro de confiabilidade (SRE) tenta modelar diretamente a latência individual de chamadas HTTP (com μ = 45 ms e σ = 35 ms) usando uma Normal N(45, 35²) para estimar o SLA p99. Qual falha estatística torna essa escolha inadequada?",
        "code": "",
        "options": [
            "A Normal não possui média finita quando σ > 30 ms.",
            "A Normal é simétrica com suporte em (-∞, +∞), atribuindo probabilidade positiva a latências negativas e subestimando a cauda longa à direita (p99).",
            "A Normal exige que todos os tempos sejam números inteiros discretos.",
            "A Normal tem variância zero, impossibilitando calcular quantis acima de p50.",
            "Em uma Normal, o p99 coincide exatamente com a média μ = 45 ms."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: tempos de resposta individuais têm suporte x > 0 e assimetria positiva (long tail); a Normal simétrica prevê massa para x < 0 e subestima o p99.",
        "steps": [
            "Avaliar suporte: P_Normal(X < 0) = Φ(-45/35) ≈ Φ(-1,29) ≈ 10% (absurdo físico para latência).",
            "Avaliar cauda: picos de GC/rede criam assimetria positiva, exigindo Exponencial/Gama/Log-Normal para estimar p99."
        ],
        "optionExplanations": [
            "Incorreta: toda Normal N(μ, σ²) tem média μ e variância σ² finitas.",
            "Correta: diagnostica exatamente o problema de suporte negativo e subestimação de cauda longa.",
            "Incorreta: a Normal é contínua, não discreta.",
            "Incorreta: σ = 35 ms implica variância 1225 ms².",
            "Incorreta: na Normal, μ = p50 (mediana), enquanto p99 = μ + 2,326σ."
        ],
        "solutionCode": ""
    }
]


CE_PE4 = [
    {
        "id": "pe-ce4-01",
        "category": "pe-continuas",
        "subtopic": "4.2 Área=1 e P(X=c)=0",
        "statement": "Em qualquer variável aleatória contínua X, se P(X = 10) = 0, então o valor 10 não pertence ao suporte de X e é impossível de ser observado.",
        "answer": False,
        "steps": [
            "Em variáveis contínuas, P(X = c) = ∫[c..c] f(x) dx = 0 para todo c ∈ R, inclusive valores dentro do suporte.",
            "Probabilidade zero em um ponto contínuo reflete apenas que um único ponto tem largura nula entre infinitos valores não enumeráveis, não impossibilidade lógica."
        ],
        "keyPoint": "Em VACs, P(X = c) = 0 vale para qualquer ponto, sem significar evento impossível."
    },
    {
        "id": "pe-ce4-02",
        "category": "pe-continuas",
        "subtopic": "4.1 Da VAD à VAC (FDP f(x))",
        "statement": "A função densidade de probabilidade f(x) pode assumir valores maiores que 1 em determinados pontos do suporte, desde que f(x) ≥ 0 em todo R e a área total ∫ f(x) dx seja igual a 1.",
        "answer": True,
        "steps": [
            "f(x) é densidade (probabilidade por unidade de comprimento), e não uma probabilidade direta.",
            "Por exemplo, em X ~ U(0; 0,2), f(x) = 5 > 1 em [0; 0,2] e a integral total vale 5 × 0,2 = 1."
        ],
        "keyPoint": "f(x) pode superar 1; o que nunca excede 1 é a integral (área) em qualquer intervalo."
    },
    {
        "id": "pe-ce4-03",
        "category": "pe-continuas",
        "subtopic": "4.3 Acumulada F(x) e quantis/mediana",
        "statement": "Dada a função acumulada contínua F(x) de uma VAC X, a probabilidade P(a < X ≤ b) é obtida diretamente por F(b) - F(a), sendo idêntica a P(a ≤ X ≤ b).",
        "answer": True,
        "steps": [
            "Por definição, F(x) = P(X ≤ x), logo P(a < X ≤ b) = F(b) - F(a).",
            "Como X é contínua, P(X = a) = 0, de modo que incluir a no extremo esquerdo não altera o valor."
        ],
        "keyPoint": "P(a < X ≤ b) = P(a ≤ X ≤ b) = F(b) - F(a) para toda variável contínua."
    },
    {
        "id": "pe-ce4-04",
        "category": "pe-continuas",
        "subtopic": "4.5 Uniforme Contínua U(a,b)",
        "statement": "Para uma variável aleatória X ~ U(2, 8), a esperança matemática é E(X) = 5 e a variância é Var(X) = 6.",
        "answer": False,
        "steps": [
            "A média está correta: E(X) = (2 + 8) / 2 = 5.",
            "Porém, a variância da Uniforme Contínua divide por 12: Var(X) = (8 - 2)² / 12 = 36 / 12 = 3 (e não 6)."
        ],
        "keyPoint": "Na Uniforme U(a, b), E(X) = (a + b)/2 e Var(X) = (b - a)² / 12."
    },
    {
        "id": "pe-ce4-05",
        "category": "pe-continuas",
        "subtopic": "4.6 Exponencial(λ) & 4.7 Falta de memória",
        "statement": "Se o tempo entre falhas de um serviço segue X ~ Exp(λ = 0,25 h⁻¹), então a esperança E(X) é igual ao desvio-padrão σ = 4 horas, e P(X > 10 | X > 6) = P(X > 4).",
        "answer": True,
        "steps": [
            "Na Exponencial(λ), E(X) = 1/λ = 1/0,25 = 4 h e σ = √(1/λ²) = 1/λ = 4 h.",
            "Pela propriedade da falta de memória, P(X > 6 + 4 | X > 6) = P(X > 4) = e⁻¹."
        ],
        "keyPoint": "Na Exponencial, E(X) = σ = 1/λ e vale a ausência de memória."
    },
    {
        "id": "pe-ce4-06",
        "category": "pe-continuas",
        "subtopic": "4.8 Normal N(μ,σ²)",
        "statement": "Se X ~ N(60, 25) na notação de Bussab & Morettin (BM6), o desvio-padrão de X é 25 e os pontos de inflexão da curva situam-se em 35 e 85.",
        "answer": False,
        "steps": [
            "Em N(μ, σ²), o segundo argumento 25 representa a variância σ², logo σ = √25 = 5.",
            "Os pontos de inflexão ocorrem em μ ± σ = 60 ± 5, ou seja, 55 e 65."
        ],
        "keyPoint": "N(μ, σ²) parametriza a variância σ², então σ = √σ² e inflexões ficam em μ ± σ."
    },
    {
        "id": "pe-ce4-07",
        "category": "pe-continuas",
        "subtopic": "4.10 Leitura da Tabela Normal Padrão Φ(z)",
        "statement": "Pela simetria da Normal Padrão Z ~ N(0, 1) em torno de zero, a probabilidade acumulada Φ(-z) é sempre igual a 1 - Φ(z) para qualquer z real.",
        "answer": True,
        "steps": [
            "A área à esquerda de -z é idêntica à área na cauda direita acima de +z devido à simetria f(-t) = f(t).",
            "Como a cauda acima de +z vale 1 - Φ(z), segue que Φ(-z) = 1 - Φ(z)."
        ],
        "keyPoint": "Identidade fundamental de simetria da Normal Padrão: Φ(-z) = 1 - Φ(z)."
    },
    {
        "id": "pe-ce4-08",
        "category": "pe-continuas",
        "subtopic": "4.12 Aproximação Normal à Binomial c/ correção 0.5",
        "statement": "Ao aproximar uma variável discreta X ~ Bin(n, p) por uma Normal Y ~ N(np, np(1-p)) com correção de continuidade, a probabilidade P(X < 30) deve ser aproximada por P(Y ≤ 30,5).",
        "answer": False,
        "steps": [
            "No domínio discreto inteiro, X < 30 exclui o valor 30 e equivale a X ≤ 29.",
            "A barra unitária de X = 29 termina em 29,5; portanto P(X < 30) ≈ P(Y ≤ 29,5), não 30,5."
        ],
        "keyPoint": "Em desigualdades estritas P(X < k) = P(X ≤ k - 1), a correção de continuidade usa k - 0,5."
    },
    {
        "id": "pe-ce4-09",
        "category": "pe-continuas",
        "subtopic": "4.13 Qui-Quadrado χ²",
        "statement": "Se Q segue uma distribuição Qui-Quadrado com ν graus de liberdade (χ²_ν), então Q assume apenas valores não negativos, tem média ν e variância 2ν.",
        "answer": True,
        "steps": [
            "Q = Σᵢ₌₁ᵛ Zᵢ² é soma de quadrados, logo Q ≥ 0.",
            "Cada Zᵢ² tem E(Zᵢ²) = Var(Zᵢ) = 1 e Var(Zᵢ²) = 2, somando E(Q) = ν e Var(Q) = 2ν por independência."
        ],
        "keyPoint": "χ²_ν tem suporte [0, +∞), média ν e variância 2ν."
    },
    {
        "id": "pe-ce4-10",
        "category": "pe-continuas",
        "subtopic": "4.14 t de Student & 4.15 F / SLA",
        "statement": "A distribuição t de Student com ν graus de liberdade possui caudas mais leves (variância menor que 1) do que a Normal Padrão N(0, 1) quando ν é pequeno.",
        "answer": False,
        "steps": [
            "Como σ desconhecido é substituído pela estimativa amostral S, há incerteza extra na estatística T.",
            "Isso gera caudas MAIS pesadas e maior dispersão: Var(t_ν) = ν/(ν - 2) > 1 para todo ν > 2."
        ],
        "keyPoint": "A t de Student tem caudas mais pesadas que N(0, 1), aproximando-se dela apenas quando ν → ∞."
    }
]


CLASSICAL_PE4 = [
    {
        "id": "pe-cl-4-1",
        "module": "pe-continuas",
        "source": "BM6 Cap. 7 (7.4.2 & 7.5) — Padronização Normal, Problema Inverso e Correção de Continuidade",
        "title": "Dimensionamento de SLA de API (Normal Direta, Inversa e Binomial)",
        "problem": (
            "Em um serviço de autenticação, o tempo de processamento individual T (em ms) de chamadas em regime normal segue T ~ N(μ = 80 ms, σ² = 100 ms²). "
            "(a) Calcule a probabilidade de uma requisição levar entre 65 ms e 98 ms, P(65 ≤ T ≤ 98), usando Φ(1,50) = 0,9332 e Φ(1,80) = 0,9641. "
            "(b) Determine o limiar L (em ms) que garante atendimento de 95% das requisições (p95), sabendo que z₀,₉₅ = 1,645. "
            "(c) Em um lote independente de n = 100 requisições com probabilidade individual p = 0,20 de exigir fallback em banco, aproxime P(X ≥ 25) com correção de continuidade 0,5 (use Φ(1,125) ≈ 0,8697)."
        ),
        "idea": (
            "Extraia primeiro σ = √100 = 10 ms. No item (a), padronize ambos os extremos via Z = (T - μ)/σ e use simetria Φ(-z) = 1 - Φ(z). "
            "No item (b), inverta L = μ + z₀,₉₅·σ. No item (c), valide np = 20 ≥ 5 e n(1-p) = 80 ≥ 5, obtenha μ_B = 20 e σ_B = 4, e aplique a barra contínua a partir de 24,5 para X ≥ 25."
        ),
        "code": """# Resolução Completa — Dimensionamento de SLA (BM6 Cap. 7)
Dados: T ~ N(μ = 80, σ² = 100)  =>  σ = √100 = 10 ms

(a) Probabilidade P(65 <= T <= 98):
    z1 = (65 - 80) / 10 = -1,50  =>  Φ(-1,50) = 1 - Φ(1,50) = 1 - 0,9332 = 0,0668
    z2 = (98 - 80) / 10 = +1,80  =>  Φ(1,80)  = 0,9641
    P(65 <= T <= 98) = Φ(1,80) - Φ(-1,50) = 0,9641 - 0,0668 = 0,8973 (89,73%)

(b) Problema Inverso — Limiar SLA p95:
    P(T <= L) = 0,95  =>  z = 1,645
    L = μ + z * σ = 80 + 1,645 * 10 = 96,45 ms

(c) Aproximação Normal à Binomial: X ~ Bin(n = 100, p = 0,20), calcular P(X >= 25):
    Validação: np = 20 >= 5  e  n(1-p) = 80 >= 5  (aprovado!)
    μ_B = np = 20
    σ_B = √(100 * 0,20 * 0,80) = √16 = 4
    Correção de continuidade para P(X >= 25): inclui 25, logo começa em 24,5 -> P(Y >= 24,5)
    z = (24,5 - 20) / 4 = 4,5 / 4 = +1,125
    P(X >= 25) ≈ 1 - Φ(1,125) ≈ 1 - 0,8697 = 0,1303 (13,03%)""",
        "trace": (
            "Item (a): z1 = -1,50 e z2 = +1,80 → 0,9641 - 0,0668 = 0,8973.\n"
            "Item (b): L = 80 + 1,645 × 10 = 96,45 ms (percentil 95 unilateral).\n"
            "Item (c): Bin(100; 0,20) → N(20, 4²); X ≥ 25 ajusta para Y ≥ 24,5 → z = 1,125 → 1 - 0,8697 = 0,1303."
        )
    },
    {
        "id": "pe-cl-4-2",
        "module": "pe-continuas",
        "source": "BM6 Cap. 7 (7.1–7.4.3) — Cálculo de FDP/FDA, Momentos Contínuos e Falta de Memória Exponencial",
        "title": "FDP Polinomial e Confiabilidade Exponencial Sem Memória",
        "problem": (
            "Parte 1: Uma variável contínua X representa a fração de utilização de um buffer em [0, 1] com FDP f(x) = k·(1 - x) para 0 ≤ x ≤ 1 (0 fora). "
            "Determine k, a função acumulada F(x) e a esperança E(X). "
            "Parte 2: O tempo até falha T (em horas) de um serviço stateless segue T ~ Exp(λ = 0,04 h⁻¹). "
            "Calcule a vida média E(T), a probabilidade de rodar além de 25 h sem falhar P(T > 25), e a probabilidade condicional P(T > 45 | T > 20)."
        ),
        "idea": (
            "Na Parte 1, imponha ∫[0..1] k(1 - x) dx = 1 para achar k = 2, depois integre de 0 até x para F(x) e integre x·f(x) para E(X). "
            "Na Parte 2, lembre que E(T) = 1/λ e aplique a propriedade da falta de memória P(T > s+t | T > s) = P(T > t) = e^(-λt)."
        ),
        "code": """# Resolução Completa — FDP Contínua e Exponencial (BM6 Cap. 7)
Parte 1 — f(x) = k(1 - x) em [0, 1]:
  1) Normalização:
     ∫[0..1] k(1 - x) dx = k * [x - x²/2]₀¹ = k * (1 - 0,5) = 0,5k = 1  =>  k = 2
  2) Função Acumulada F(x):
     • x < 0:       F(x) = 0
     • 0 <= x <= 1: F(x) = ∫[0..x] 2(1 - t) dt = [2t - t²]₀ˣ = 2x - x²
     • x > 1:       F(x) = 1
  3) Esperança E(X):
     E(X) = ∫[0..1] x * 2(1 - x) dx = 2 ∫[0..1] (x - x²) dx
          = 2 * [x²/2 - x³/3]₀¹ = 2 * (1/2 - 1/3) = 2 * (1/6) = 1/3 ≈ 0,3333

Parte 2 — T ~ Exp(λ = 0,04 h⁻¹):
  1) Vida média e desvio-padrão:
     E(T) = σ = 1 / 0,04 = 25 horas
  2) P(T > 25):
     P(T > 25) = e^(-0,04 * 25) = e⁻¹ ≈ 0,3679 (36,79%)
  3) Falta de memória P(T > 45 | T > 20):
     t = 45 - 20 = 25 h
     P(T > 45 | T > 20) = P(T > 25) = e⁻¹ ≈ 0,3679 (o passado de 20 h não afeta!)""",
        "trace": (
            "Parte 1: 0,5k = 1 → k = 2; F(x) = 2x - x² em [0,1]; E(X) = 1/3.\n"
            "Parte 2: E(T) = 25 h; P(T > 25) = e⁻¹ ≈ 0,3679; P(T > 45 | T > 20) = P(T > 25) ≈ 0,3679."
        )
    }
]


SIMULADO_PE4 = {
    "id": "pe-sim-4",
    "title": "Simulado Oficial PE 04 — Variáveis Aleatórias Contínuas e Normal",
    "subtitle": "FDP e FDA, esperança e variância contínuas, Uniforme U(a,b), Exponencial e falta de memória, Normal N(μ,σ²), tabela Φ(z), problema inverso, aproximação à Binomial, χ², t de Student, F de Snedecor e SLA/latência em ADS.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "pe-s4-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Propriedades da FDP e probabilidade pontual",
            "prompt": "<p>Seja $X$ uma variável aleatória contínua com função densidade $f(x) = 4x^3$ para $x \\in [0, 1]$ e $f(x) = 0$ fora desse intervalo. Quanto valem, respectivamente, $P(X = 0{,}5)$ e $P(0{,}5 < X < 1)$?</p>",
            "code": "",
            "options": [
                "0,5000 e 0,9375",
                "0 e 0,9375",
                "0,0625 e 0,9375",
                "0 e 0,5000",
                "0 e 0,0625"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: f(0,5) = 4·(0,125) = 0,5 é a densidade, não P(X = 0,5).",
                "Correta! P(X = 0,5) = 0 em toda VAC, e P(0,5 < X < 1) = F(1) - F(0,5) = 1⁴ - 0,5⁴ = 1 - 0,0625 = 0,9375.",
                "Incorreta: 0,0625 é P(X ≤ 0,5), não P(X = 0,5).",
                "Incorreta: F(x) = x⁴, não x.",
                "Incorreta: 0,0625 é o complemento P(0 ≤ X ≤ 0,5)."
            ]
        },
        {
            "id": "pe-s4-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Função acumulada F(x) e quantis",
            "prompt": "<p>Uma VAC $X$ possui função de distribuição acumulada $F(x) = \\frac{x - 2}{6}$ para $x \\in [2, 8]$ ($0$ para $x < 2$ e $1$ para $x > 8$). Qual é a mediana de $X$ e o valor de $P(X > 5)$?</p>",
            "code": "",
            "options": [
                "Mediana = 4 e P(X > 5) = 0,50",
                "Mediana = 5 e P(X > 5) = 0,50",
                "Mediana = 3 e P(X > 5) = 0,33",
                "Mediana = 5 e P(X > 5) = 0,25",
                "Mediana = 6 e P(X > 5) = 0,50"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: F(4) = 2/6 = 1/3 ≠ 0,50.",
                "Correta! F(Md) = (Md - 2)/6 = 0,5 ⇒ Md = 5; logo P(X > 5) = 1 - F(5) = 0,50.",
                "Incorreta: F(3) = 1/6.",
                "Incorreta: P(X > 5) = 1 - 0,50 = 0,50.",
                "Incorreta: F(6) = 4/6 = 2/3."
            ]
        },
        {
            "id": "pe-s4-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Esperança e variância sob transformação linear",
            "prompt": "<p>Uma variável contínua $X$ segue $U(0, 6)$. Definindo $Y = 2X + 3$, quanto valem $E(Y)$ e $\\text{Var}(Y)$?</p>",
            "code": "",
            "options": [
                "E(Y) = 9 e Var(Y) = 3",
                "E(Y) = 9 e Var(Y) = 6",
                "E(Y) = 9 e Var(Y) = 12",
                "E(Y) = 6 e Var(Y) = 12",
                "E(Y) = 9 e Var(Y) = 15"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: Var(X) = 6²/12 = 3, mas falta multiplicar por 2² = 4.",
                "Incorreta: multiplicou Var(X) por 2 em vez de 2² = 4.",
                "Correta! E(X) = 3 e Var(X) = 36/12 = 3; logo E(Y) = 2(3) + 3 = 9 e Var(Y) = 4 × 3 = 12.",
                "Incorreta: esqueceu de somar 3 em E(Y).",
                "Incorreta: somou +3 na variância após multiplicar por 4."
            ]
        },
        {
            "id": "pe-s4-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Modelo Exponencial(λ) e mediana",
            "prompt": "<p>Se $T \\sim \\text{Exp}(\\lambda = 0{,}5\\text{ min}^{-1})$, qual é a relação entre a esperança $E(T)$ e a mediana $Md$ de $T$?</p>",
            "code": "",
            "options": [
                "E(T) = 2,00 min e Md = 2,00 min (distribuição simétrica)",
                "E(T) = 0,50 min e Md = 0,35 min",
                "E(T) = 2,00 min e Md = 2·ln(2) ≈ 1,39 min (Md < E(T))",
                "E(T) = 2,00 min e Md = 2,77 min (Md > E(T))",
                "E(T) = 4,00 min e Md = 2,00 min"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: a Exponencial é fortemente assimétrica à direita, logo Md < E(T).",
                "Incorreta: confundiu λ = 0,5 com E(T) = 1/λ = 2,00 min.",
                "Correta! E(T) = 1/0,5 = 2 min e 1 - e^(-0,5·Md) = 0,5 ⇒ Md = ln(2)/0,5 = 2·ln(2) ≈ 1,39 min.",
                "Incorreta: em assimetria positiva, a cauda direita puxa a média para cima da mediana.",
                "Incorreta: 4,00 é Var(T) = 1/λ², não E(T)."
            ]
        },
        {
            "id": "pe-s4-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Regra empírica na Normal N(μ, σ²)",
            "prompt": "<p>O tempo de resposta $X$ de uma consulta indexada segue $N(\\mu = 40\\text{ ms},\\; \\sigma^2 = 16\\text{ ms}^2)$. Pela regra empírica ($68\\% / 95\\% / 99{,}7\\%$), em qual intervalo concentram-se aproximadamente $99{,}73\\%$ das consultas?</p>",
            "code": "",
            "options": [
                "[36 ms, 44 ms]",
                "[32 ms, 48 ms]",
                "[28 ms, 52 ms]",
                "[-8 ms, 88 ms]",
                "[24 ms, 56 ms]"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: [36, 44] é μ ± 1σ (~68,27%).",
                "Incorreta: [32, 48] é μ ± 2σ (~95,45%).",
                "Correta! σ = √16 = 4 ms; logo μ ± 3σ = 40 ± 12 = [28 ms, 52 ms] concentra ~99,73%.",
                "Incorreta: usou σ = 16 em vez de σ = √16 = 4.",
                "Incorreta: [24, 56] corresponde a μ ± 4σ."
            ]
        },
        {
            "id": "pe-s4-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Leitura da Tabela Normal Padrão (convenção BM6)",
            "prompt": "<p>Em uma prova com a tabela centralizada de Bussab &amp; Morettin, encontra-se $P(0 \\le Z \\le 1{,}25) = 0{,}3944$. Qual é o valor de $P(-1{,}25 \\le Z \\le 0)$ e de $P(Z \\le 1{,}25)$?</p>",
            "code": "",
            "options": [
                "0,3944 e 0,3944",
                "0,1056 e 0,8944",
                "0,3944 e 0,8944",
                "0,7888 e 0,8944",
                "0,3944 e 0,6056"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: P(Z ≤ 1,25) soma a metade esquerda 0,5000.",
                "Incorreta: 0,1056 é P(Z < -1,25), não P(-1,25 ≤ Z ≤ 0).",
                "Correta! Por simetria, P(-1,25 ≤ Z ≤ 0) = P(0 ≤ Z ≤ 1,25) = 0,3944, e Φ(1,25) = 0,5 + 0,3944 = 0,8944.",
                "Incorreta: 0,7888 é o intervalo completo P(-1,25 ≤ Z ≤ 1,25).",
                "Incorreta: 0,6056 = 1 - 0,3944 não corresponde a Φ(1,25)."
            ]
        },
        {
            "id": "pe-s4-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Problema inverso na Normal: bilateral vs. unilateral",
            "prompt": "<p>Para uma distribuição Normal $X \\sim N(\\mu = 500,\\; \\sigma = 40)$, deseja-se construir uma faixa simétrica central $[500 - d,\\; 500 + d]$ que contenha exatamente $95\\%$ dos valores. Sabendo que $\\Phi(1{,}645) = 0{,}95$ e $\\Phi(1{,}96) = 0{,}975$, qual é a faixa correta?</p>",
            "code": "",
            "options": [
                "[434,2 ; 565,8]",
                "[421,6 ; 578,4]",
                "[420,0 ; 580,0]",
                "[460,0 ; 540,0]",
                "[407,0 ; 593,0]"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: usou z = 1,645 (que deixa 5% em cada cauda = 90% central, não 95%).",
                "Correta! 95% centrais deixam 2,5% em cada cauda ⇒ Φ(z) = 0,975 ⇒ z = 1,96; d = 1,96 × 40 = 78,4 ⇒ [421,6 ; 578,4].",
                "Incorreta: usou z = 2,00 aproximado (~95,45%) em vez do valor exato 1,96.",
                "Incorreta: usou z = 1,00 (~68,27%).",
                "Incorreta: usou z = 2,326 (98% centrais / p99 unilateral)."
            ]
        },
        {
            "id": "pe-s4-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Correção de continuidade na aproximação Normal à Binomial",
            "prompt": "<p>Seja $X \\sim \\text{Bin}(n = 80,\\; p = 0{,}5)$ aproximada por $Y \\sim N(40,\\; 20)$. Qual probabilidade contínua aproxima corretamente $P(X = 42)$ e $P(X < 38)$ com correção de $0{,}5$?</p>",
            "code": "",
            "options": [
                "P(Y = 42) e P(Y ≤ 38,5)",
                "P(41,5 ≤ Y ≤ 42,5) e P(Y ≤ 37,5)",
                "P(41,5 ≤ Y ≤ 42,5) e P(Y ≤ 38,5)",
                "P(42 ≤ Y ≤ 43) e P(Y ≤ 37,5)",
                "P(41,5 ≤ Y ≤ 42,5) e P(Y ≤ 38)"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: P(Y = 42) é zero em variável contínua.",
                "Correta! X = 42 corresponde à barra [41,5; 42,5], e X < 38 equivale a X ≤ 37, cuja barra termina em 37,5.",
                "Incorreta: Y ≤ 38,5 aproxima P(X ≤ 38), incluindo 38.",
                "Incorreta: a barra centrada em 42 vai de 41,5 a 42,5.",
                "Incorreta: omitiu a correção de 0,5 em X < 38."
            ]
        },
        {
            "id": "pe-s4-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Distribuições Qui-Quadrado e t de Student",
            "prompt": "<p>Se $Z \\sim N(0, 1)$ e $Q \\sim \\chi^2_{10}$ são independentes, qual é a distribuição da variável $T = \\dfrac{Z}{\\sqrt{Q/10}}$ e quanto vale $\\text{Var}(T)$?</p>",
            "code": "",
            "options": [
                "T ~ χ²(10) e Var(T) = 20",
                "T ~ t(10) e Var(T) = 1,00",
                "T ~ t(10) e Var(T) = 10/8 = 1,25",
                "T ~ t(9) e Var(T) = 9/7 ≈ 1,29",
                "T ~ N(0, 1) e Var(T) = 1,00"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: T pode assumir valores negativos e segue t(10), não χ²(10).",
                "Incorreta: Var(t_ν) = ν/(ν - 2) > 1 para ν finito.",
                "Correta! Por definição (BM6 7.7.3), Z/√(Q/ν) ~ t_ν com ν = 10 e Var(T) = 10/(10 - 2) = 1,25.",
                "Incorreta: os graus de liberdade vêm do denominador Q ~ χ²(10), logo ν = 10.",
                "Incorreta: só converge para N(0, 1) no limite ν → ∞."
            ]
        },
        {
            "id": "pe-s4-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Distribuição F de Snedecor",
            "prompt": "<p>Se $U \\sim \\chi^2_8$ e $V \\sim \\chi^2_{12}$ são independentes, então a razão $F = \\dfrac{U/8}{V/12}$ segue qual distribuição teórica (BM6 Cap. 7, 7.7.4)?</p>",
            "code": "",
            "options": [
                "F(12, 8), simétrica em torno de 1",
                "F(8, 12), assimétrica à direita com suporte (0, +∞)",
                "χ²(20), com média 20",
                "t(20), com caudas mais pesadas que a Normal",
                "N(1, 20), por aditividade"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: a ordem é (gl numerador, gl denominador) = (8, 12), e F é assimétrica positiva.",
                "Correta! F_{ν₁, ν₂} tem ν₁ = 8 (numerador), ν₂ = 12 (denominador), suporte positivo e assimetria à direita.",
                "Incorreta: χ²(20) seria a soma U + V, não a razão normalizada.",
                "Incorreta: t(20) admite valores negativos e resulta de Z/√(Q/ν).",
                "Incorreta: razão de Qui-Quadrados positivas não segue distribuição Normal."
            ]
        },
        {
            "id": "pe-s4-q11",
            "part": 2,
            "type": "calc",
            "points": 1.25,
            "title": "Cálculo Numérico: Padronização Z na Normal N(μ, σ²)",
            "prompt": (
                "<p>O tempo de resposta $X$ de um endpoint REST segue distribuição Normal $N(\\mu = 120\\text{ ms},\\; \\sigma^2 = 225\\text{ ms}^2)$.</p>"
                "<p>Sabendo que $\\Phi(1{,}00) = 0{,}8413$ e $\\Phi(1{,}60) = 0{,}9452$, calcule a probabilidade $P(105 \\le X \\le 144)$ em escala decimal (4 casas decimais, ex.: <code>0.xxxx</code>).</p>"
            ),
            "code": "μ = 120 ms\nσ² = 225 ms²  ⇒  σ = √225 = 15 ms\nCalcular: P(105 ≤ X ≤ 144)",
            "partAPrompt": "Informe P(105 ≤ X ≤ 144) em decimal (4 casas):",
            "numericAnswer": 0.7865,
            "tolerance": 0.002,
            "solutionNote": "σ = √225 = 15. Padronizando: z₁ = (105 - 120)/15 = -1,00 ⇒ Φ(-1,00) = 1 - 0,8413 = 0,1587; z₂ = (144 - 120)/15 = +1,60 ⇒ Φ(1,60) = 0,9452. Logo, P(105 ≤ X ≤ 144) = 0,9452 - 0,1587 = 0,7865."
        },
        {
            "id": "pe-s4-q12",
            "part": 2,
            "type": "calc",
            "points": 1.25,
            "title": "Cálculo Numérico: Exponencial e Falta de Memória",
            "prompt": (
                "<p>O tempo até falha $X$ (em horas) de um <em>worker</em> em fila assíncrona segue distribuição Exponencial $X \\sim \\text{Exp}(\\lambda = 0{,}05\\text{ h}^{-1})$ (média de $20$ horas).</p>"
                "<p>Sabendo que o <em>worker</em> já funcionou por $10$ horas sem falhar, calcule a probabilidade de que ele falhe <strong>nas próximas $12$ horas</strong>, isto é, $P(X \\le 22 \\mid X > 10)$, usando $e^{-0{,}6} \\approx 0{,}5488$ (informe em decimal com 4 casas).</p>"
            ),
            "code": "X ~ Exp(λ = 0,05 h⁻¹)\nCalcular: P(X ≤ 22 | X > 10)",
            "partAPrompt": "Informe P(X ≤ 22 | X > 10) em decimal (4 casas):",
            "numericAnswer": 0.4512,
            "tolerance": 0.002,
            "solutionNote": "Pela propriedade da falta de memória da Exponencial, P(X ≤ 10 + 12 | X > 10) = P(X ≤ 12) = 1 - e^(-0,05 × 12) = 1 - e^(-0,6) ≈ 1 - 0,5488 = 0,4512."
        },
        {
            "id": "pe-s4-q13",
            "part": 2,
            "type": "trace",
            "points": 1.25,
            "title": "Rastreio Passo a Passo: Aproximação Normal à Binomial c/ Correção 0,5",
            "prompt": (
                "<p>Um algoritmo balanceador direciona $n = 100$ requisições independentes com probabilidade $p = 0{,}50$ para a Zona A, de modo que $X \\sim \\text{Bin}(100;\\; 0{,}50)$ conta quantas foram à Zona A.</p>"
                "<p>Aproxime $P(45 \\le X \\le 57)$ pela Normal com correção de continuidade ($0{,}5$), usando $\\Phi(1{,}10) = 0{,}8643$ e $\\Phi(1{,}50) = 0{,}9332$.</p>"
            ),
            "code": (
                "X ~ Bin(n = 100, p = 0.50)\n"
                "Dados da tabela: Φ(1.10) = 0.8643 | Φ(1.50) = 0.9332\n"
                "Objetivo: P(45 <= X <= 57) via Normal com correção 0.5"
            ),
            "partAPrompt": "Parte A (0,75 pt): Qual é o valor final aproximado de P(45 ≤ X ≤ 57) com 4 casas decimais (ex.: 0.xxxx)?",
            "partAPoints": 0.75,
            "expectedOutput": "0.7975",
            "partBPrompt": "Parte B (0,50 pt): Valide a condição np ≥ 5 e n(1-p) ≥ 5, informe μ e σ, e explique por que os extremos discretos [45, 57] viram [44,5; 57,5].",
            "partBPoints": 0.5,
            "partBKeywords": ["50", "5", "44.5", "57.5", "correcao", "continuidade", "barra"],
            "partBModel": "Validação: np = 50 ≥ 5 e n(1-p) = 50 ≥ 5. Parâmetros: μ = 50 e σ = √(100·0,5·0,5) = 5. Pela correção de continuidade, cada inteiro k ocupa uma barra de largura 1 em [k-0,5; k+0,5]; logo incluir 45 até 57 exige cobrir de 44,5 até 57,5: z₁ = (44,5 - 50)/5 = -1,10 (Φ(-1,10) = 1 - 0,8643 = 0,1357) e z₂ = (57,5 - 50)/5 = +1,50 (Φ(1,50) = 0,9332), resultando em 0,9332 - 0,1357 = 0,7975.",
            "traceSteps": [
                "Validar: np = 50 ≥ 5 e n(1-p) = 50 ≥ 5.",
                "Parâmetros da Normal: μ = 50 e σ = √(100 × 0,5 × 0,5) = 5.",
                "Correção de continuidade: P(45 ≤ X ≤ 57) ≈ P(44,5 ≤ Y ≤ 57,5).",
                "Padronizar: z₁ = (44,5 - 50)/5 = -1,10 e z₂ = (57,5 - 50)/5 = +1,50.",
                "Calcular área: Φ(1,50) - Φ(-1,10) = 0,9332 - (1 - 0,8643) = 0,9332 - 0,1357 = 0,7975."
            ]
        },
        {
            "id": "pe-s4-q14",
            "part": 2,
            "type": "interpret",
            "points": 1.25,
            "title": "Interpretação ADS: Distribuição F de Snedecor e SLA p99 de Latência",
            "prompt": (
                "<p>Um time de SRE compara a variabilidade de latência entre o Cluster A ($n_A = 16$, $s_A^2 = 144\\text{ ms}^2$) e o Cluster B ($n_B = 21$, $s_B^2 = 64\\text{ ms}^2$) "
                "sob suposição de normalidade via razão $s_A^2 / s_B^2$, e em seguida avalia se deve usar a Normal $N(\\mu, \\sigma^2)$ para projetar o SLA <strong>p99</strong> de latências individuais em produção (onde $\\mu = 50\\text{ ms}$ e há picos de GC de até $400\\text{ ms}$).</p>"
            ),
            "code": "",
            "partAPrompt": "Parte A (0,50 pt): Qual distribuição contínua modela a razão de duas variâncias amostrais independentes sob normalidade (escreva exatamente: F de Snedecor)?",
            "partAPoints": 0.5,
            "expectedOutput": "F de Snedecor",
            "partBPrompt": "Parte B (0,75 pt): Indique os graus de liberdade (ν₁, ν₂) para sA²/sB² e explique por que a Normal é inadequada para estimar o SLA p99 de latência individual.",
            "partBPoints": 0.75,
            "partBKeywords": ["15", "20", "graus", "assimetria", "cauda", "p99", "negativo"],
            "partBModel": "A razão sA²/sB² segue distribuição F de Snedecor com ν₁ = nA - 1 = 15 e ν₂ = nB - 1 = 20 graus de liberdade (ordem importa!). Já para o SLA p99 de latência individual, a Normal é inadequada porque tem suporte em (-∞, +∞) (prevendo tempos negativos impossíveis quando σ é grande frente a μ) e é simétrica, subestimando severamente a cauda longa à direita (assimetria positiva causada por picos de GC/rede), onde modelos assimétricos como Exponencial, Gama ou Log-Normal são mais realistas."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo pe-continuas."""
    return {
        "topics": TOPICS_PE4,
        "mcqs": MCQS_PE4,
        "certo_errado": CE_PE4,
        "classical": CLASSICAL_PE4,
        "simulado": SIMULADO_PE4,
    }
