"""Módulo 2 de PE — Probabilidade e Teorema de Bayes (Frente PE I)."""
from __future__ import annotations


TOPICS_PE2 = [
    {
        "id": "pe-2-1",
        "num": "2.1",
        "title": "Experimentos Aleatórios e Espaço Amostral (Ω)",
        "pdfRef": "BM6 Cap. 5 (5.1, p. 103-105; PDF p. 120-122); Compl.: FM6 (Probabilidade)",
        "summary": r"Distinga experimentos determinísticos de aleatórios e formalize o espaço amostral $\Omega$ (discreto finito, infinito enumerável ou contínuo).",
        "conceptHtml": (
            r"<p>Um <strong>experimento aleatório</strong> é todo processo que, mesmo repetido sob condições idênticas, não permite prever com certeza qual resultado individual ocorrerá, embora exiba regularidade estatística em muitas repetições. "
            r"O conjunto de todos os resultados possíveis de um experimento é o <strong>espaço amostral</strong>, denotado por $\Omega$ (ou $S$), e cada resultado elementar $\omega \in \Omega$ é um ponto amostral.</p>"
            r"<p><strong>Classificação de $\Omega$:</strong></p>"
            r"<ul>"
            r"<li><strong>Discreto finito:</strong> possui um número finito de pontos amostrais (ex.: resultado de 3 envios de pacote com sucesso $S$ ou falha $F$, onde $|\Omega| = 2^3 = 8$).</li>"
            r"<li><strong>Discreto infinito enumerável:</strong> pode ser colocado em correspondência com $\mathbb{N}$ (ex.: número de requisições até a primeira falha, $\Omega = \{1, 2, 3, \dots\}$).</li>"
            r"<li><strong>Contínuo:</strong> abrange intervalos reais (ex.: tempo de resposta de uma API em milissegundos, $\Omega = [0, +\infty)$).</li>"
            r"</ul>"
            r"<p><strong>Ponte com ADS:</strong> Antes de modelar alertas de SLA, testes A/B ou balanceadores de carga, definir $\Omega$ evita contar casos impossíveis ou esquecer combinações de estados (como falhas simultâneas em réplicas).</p>"
        ),
        "language": "math",
        "code": """Experimento: Transmissão de 3 pacotes independentes (S = Sucesso, F = Falha)

1. Identificar os resultados possíveis por pacote: {S, F} (2 opções)
2. Listar o espaço amostral Ω (produto cartesiano {S, F}³):
   Ω = {SSS, SSF, SFS, SFF, FSS, FSF, FFS, FFF}
3. Cardinalidade do espaço amostral:
   |Ω| = 2 × 2 × 2 = 8 pontos amostrais

Caso contínuo comparativo:
   Experimento: Latência T (ms) de uma consulta SQL
   Ω = {t ∈ ℝ : t ≥ 0} = [0, +∞)  (infinito não enumerável)""",
        "logicSteps": [
            r"Verifique se o fenômeno possui variabilidade imprevisível em uma única execução; caso positivo, trata-se de experimento aleatório.",
            r"Liste cada resultado elementar indivisível $\omega$ que pode ocorrer em uma realização do experimento para compor $\Omega$.",
            r"Classifique $\Omega$ (finito, infinito enumerável ou contínuo) para saber se usará contagem direta/combinatória ou intervalos reais."
        ],
        "pitfall": (
            r"Confundir a <strong>variável de interesse</strong> (ex.: contar quantas falhas ocorreram, $\{0,1,2,3\}$) com o espaço amostral completo das sequências individuais ($\{SSS, SSF, \dots, FFF\}$), "
            r"que nem sempre têm pesos iguais quando agrupados por contagem."
        ),
        "memoryDiagram": {
            "caption": "Estrutura do espaço amostral Ω para 3 pacotes binários (S/F): 8 estados elementares.",
            "cells": [
                {"idx": 0, "addr": "Tipo de Ω", "val": "Discreto Finito", "tag": "Cardinalidade |Ω| = 8"},
                {"idx": 1, "addr": "0 Falhas", "val": "{SSS}", "tag": "1 ponto amostral"},
                {"idx": 2, "addr": "1 Falha", "val": "{SSF, SFS, FSS}", "tag": "3 pontos amostrais"},
                {"idx": 3, "addr": "≥2 Falhas", "val": "{SFF, FSF, FFS, FFF}", "tag": "4 pontos amostrais"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-1",
                "tabLabel": "Construção de Ω",
                "badge": "1D • Espaço Amostral",
                "title": "Enumeração de Ω para 3 pacotes (S/F)",
                "desc": "Acompanhe a expansão ramificada de Ω a cada pacote transmitido.",
                "kind": "1d",
                "codeLines": [
                    "Pacote 1: Ω₁ = {S, F}",
                    "Pacote 2: Ω₂ = Ω₁ × {S, F}",
                    "Pacote 3: Ω₃ = Ω₂ × {S, F}"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"pacotes": "1", "|Ω|": "2", "estados": "S, F"},
                        "note": "Após 1 pacote, há 2 resultados possíveis: S ou F.",
                        "cells": [
                            {"idx": 0, "addr": "Nivel 1", "label": "S", "val": "1", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Nivel 1", "label": "F", "val": "1", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"pacotes": "2", "|Ω|": "4", "estados": "SS, SF, FS, FF"},
                        "note": "Cada ramo anterior se divide em S e F, dobrando |Ω| para 4.",
                        "cells": [
                            {"idx": 0, "addr": "Nivel 2", "label": "SS,SF", "val": "2", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Nivel 2", "label": "FS,FF", "val": "2", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"pacotes": "3", "|Ω|": "8", "estados": "SSS..FFF"},
                        "note": "Com 3 pacotes, Ω atinge 2³ = 8 resultados elementares completos.",
                        "cells": [
                            {"idx": 0, "addr": "Nivel 3", "label": "0-1 falha", "val": "4", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Nivel 3", "label": "2-3 falhas", "val": "4", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-2-2",
        "num": "2.2",
        "title": "Eventos e Operações de Conjuntos (∪, ∩, Aᶜ)",
        "pdfRef": "BM6 Cap. 5 (5.1-5.2, p. 103-107; PDF p. 120-124); Compl.: FM6 (Probabilidade)",
        "summary": r"Modele eventos como subconjuntos $A \subseteq \Omega$ e traduza proposições lógicas em união ($\cup$), interseção ($\cap$), complementar ($A^c$) e leis de De Morgan.",
        "conceptHtml": (
            r"<p>Um <strong>evento</strong> é qualquer subconjunto $A \subseteq \Omega$ (formalmente mensurável). "
            r"Destacam-se dois extremos: o <strong>evento certo</strong> ($\Omega$, sempre ocorre) e o <strong>evento impossível</strong> ($\varnothing$, nunca ocorre).</p>"
            r"<p>As operações da teoria dos conjuntos correspondem diretamente a conectivos lógicos:</p>"
            r"<ul>"
            r"<li><strong>União ($A \cup B$):</strong> ocorre $A$ <em>ou</em> $B$ (pelo menos um dos dois).</li>"
            r"<li><strong>Interseção ($A \cap B$):</strong> ocorre $A$ <em>e</em> $B$ simultaneamente.</li>"
            r"<li><strong>Complementar ($A^c$ ou $\bar{A}$):</strong> <em>não</em> ocorre $A$, ou seja, $\Omega \setminus A$.</li>"
            r"<li><strong>Diferença ($A - B = A \cap B^c$):</strong> ocorre $A$, mas não ocorre $B$.</li>"
            r"<li><strong>Mutuamente excludentes (disjuntos):</strong> $A \cap B = \varnothing$ (não podem ocorrer juntos).</li>"
            r"</ul>"
            r"<p><strong>Leis de De Morgan:</strong> $(A \cup B)^c = A^c \cap B^c$ (nem $A$ nem $B$) e $(A \cap B)^c = A^c \cup B^c$ (não ocorrem ambos). "
            r"<strong>Ponte com ADS:</strong> Em regras de firewall ou consultas SQL com <code>AND</code>, <code>OR</code> e <code>NOT</code>, as leis de De Morgan simplificam filtros de log e evitam erros de negação booleana.</p>"
        ),
        "language": "math",
        "code": """Espaço amostral (dado de 6 faces): Ω = {1, 2, 3, 4, 5, 6}
Eventos:
  A = "número par"      = {2, 4, 6}
  B = "maior que 3"     = {4, 5, 6}

Operações passo a passo:
  1. União (A ou B):           A ∪ B = {2, 4, 5, 6}
  2. Interseção (A e B):       A ∩ B = {4, 6}
  3. Complementar (não A):     Aᶜ    = {1, 3, 5}
  4. Diferença (A sem B):      A - B = A ∩ Bᶜ = {2}
  5. De Morgan (nem A nem B):  (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ = {1, 3}""",
        "logicSteps": [
            r"Traduza 'pelo menos um' para união ($A \cup B$), 'ambos simultaneamente' para interseção ($A \cap B$) e 'nenhum dos dois' para $(A \cup B)^c = A^c \cap B^c$.",
            r"Verifique se $A \cap B = \varnothing$: somente nesse caso $A$ e $B$ são eventos mutuamente excludentes.",
            r"Use a partição básica $A = (A \cap B) \cup (A \cap B^c)$ para decompor um evento em partes disjuntas."
        ],
        "pitfall": (
            r"Negar 'ocorrem $A$ e $B$' como 'não ocorre $A$ e não ocorre $B$'. Pela Lei de De Morgan, a negação de $(A \cap B)$ é $(A \cap B)^c = A^c \cup B^c$ "
            r"(falha em pelo menos um dos dois), enquanto $A^c \cap B^c$ equivale a $(A \cup B)^c$."
        ),
        "memoryDiagram": {
            "caption": "Particionamento de Ω = {1..6} pelos eventos A={2,4,6} e B={4,5,6} em 4 regiões disjuntas.",
            "cells": [
                {"idx": 0, "addr": "A ∩ B", "val": "{4, 6}", "tag": "Ambos ocorrem"},
                {"idx": 1, "addr": "A ∩ Bᶜ", "val": "{2}", "tag": "Só A ocorre"},
                {"idx": 2, "addr": "Aᶜ ∩ B", "val": "{5}", "tag": "Só B ocorre"},
                {"idx": 3, "addr": "(A ∪ B)ᶜ", "val": "{1, 3}", "tag": "Nenhum ocorre"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-2",
                "tabLabel": "De Morgan e Conjuntos",
                "badge": "1D • Operações",
                "title": "Avaliação das regiões de Venn em Ω = {1..6}",
                "desc": "Veja como cada elemento de Ω é classificado nas 4 regiões disjuntas.",
                "kind": "1d",
                "codeLines": [
                    "A = {2, 4, 6}; B = {4, 5, 6}",
                    "U = A ∪ B; I = A ∩ B",
                    "N = (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"A": "{2,4,6}", "B": "{4,5,6}"},
                        "note": "Definidos os subconjuntos A (pares) e B (> 3) dentro de Ω.",
                        "cells": [
                            {"idx": 0, "addr": "A", "label": "A", "val": "{2,4,6}", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "B", "label": "B", "val": "{4,5,6}", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"A∪B": "{2,4,5,6}", "A∩B": "{4,6}"},
                        "note": "A∪B reúne elementos em A ou B; A∩B mantém apenas os comuns (4 e 6).",
                        "cells": [
                            {"idx": 0, "addr": "A∪B", "label": "União", "val": "{2,4,5,6}", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "A∩B", "label": "Interseção", "val": "{4,6}", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"(A∪B)ᶜ": "{1,3}", "Aᶜ∩Bᶜ": "{1,3}"},
                        "note": "De Morgan confirmado: o complementar da união coincide com Aᶜ ∩ Bᶜ = {1, 3}.",
                        "cells": [
                            {"idx": 0, "addr": "(A∪B)ᶜ", "label": "De Morgan", "val": "{1,3}", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "A-B", "label": "Só A", "val": "{2}", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-2-3",
        "num": "2.3",
        "title": "Definições: Clássica, Frequentista e Axiomática (Kolmogorov)",
        "pdfRef": "BM6 Cap. 5 (5.1-5.2, p. 103-108; PDF p. 120-125); Compl.: FM6 (Probabilidade)",
        "summary": r"Compare as abordagens clássica (Laplace), frequentista e axiomática de Kolmogorov ($P(A) \ge 0$, $P(\Omega)=1$, aditividade enumerável).",
        "conceptHtml": (
            r"<p>Bussab &amp; Morettin (Cap. 5) apresentam três caminhos complementares para atribuir probabilidade $P(A)$ a um evento:</p>"
            r"<ol>"
            r"<li><strong>Definição Clássica (Laplace):</strong> exige espaço amostral finito e <em>equiprovável</em>: "
            r"$$P(A) = \frac{n(A)}{n(\Omega)}$$</li>"
            r"<li><strong>Definição Frequentista (Empírica):</strong> baseada no limite da frequência relativa após $n$ repetições independentes: "
            r"$$P(A) = \lim_{n \to \infty} \frac{n_A}{n}$$</li>"
            r"<li><strong>Definição Axiomática (Kolmogorov, 1933):</strong> define $P$ como qualquer função de conjuntos que satisfaça os três axiomas: "
            r"<strong>(A1)</strong> $P(A) \ge 0$; "
            r"<strong>(A2)</strong> $P(\Omega) = 1$; "
            r"<strong>(A3)</strong> Se $A_1, A_2, \dots$ são dois a dois disjuntos ($A_i \cap A_j = \varnothing$ para $i \ne j$), então $P\left(\bigcup_{i=1}^{\infty} A_i\right) = \sum_{i=1}^{\infty} P(A_i)$.</li>"
            r"</ol>"
            r"<p><strong>Ponte com ADS:</strong> A abordagem clássica resolve sorteios e hashes uniformes; a frequentista fundamenta logs de telemetria e simulações Monte Carlo; a axiomática garante coerência matemática em modelos de Machine Learning e redes bayesianas.</p>"
        ),
        "language": "math",
        "code": """Verificação dos Axiomas de Kolmogorov para roteamento em 3 servidores:
  Ω = {Srv1, Srv2, Srv3} (pesos desiguais — NÃO é equiprovável!)
  Atribuição proposta: P(Srv1) = 0.20, P(Srv2) = 0.50, P(Srv3) = 0.30

Checagem:
  (A1) Não-negatividade: 0.20 ≥ 0, 0.50 ≥ 0, 0.30 ≥ 0  -> OK
  (A2) Normalização:     P(Ω) = 0.20 + 0.50 + 0.30 = 1.00 -> OK
  (A3) Aditividade:      P({Srv1, Srv3}) = P(Srv1) + P(Srv3) = 0.20 + 0.30 = 0.50 -> OK

Contraexemplo inválido:
  Q(Srv1) = 0.40, Q(Srv2) = 0.70, Q(Srv3) = -0.10
  Viola (A1) pois Q(Srv3) < 0 (mesmo somando 1.00!).""",
        "logicSteps": [
            r"Antes de usar $P(A) = n(A)/n(\Omega)$, confirme se os pontos amostrais de $\Omega$ são realmente equiprováveis (simetria ou sorteio honesto).",
            r"Em cenários reais sem simetria (falhas de hardware, cliques de usuários), estime $P(A)$ pela frequência relativa em amostras grandes.",
            r"Para validar qualquer distribuição discreta, verifique os axiomas: todos $p_i \ge 0$ e $\sum p_i = 1$."
        ],
        "pitfall": (
            r"Aplicar a fórmula clássica $n(A)/n(\Omega)$ quando os resultados não são equiprováveis — por exemplo, concluir que a chance de chover amanhã é $1/2$ só porque existem dois resultados ('chove' ou 'não chove')."
        ),
        "memoryDiagram": {
            "caption": "Três interpretações de probabilidade e seus domínios de validade.",
            "cells": [
                {"idx": 0, "addr": "Clássica", "val": "n(A) / n(Ω)", "tag": "Exige Ω finito equiprovável"},
                {"idx": 1, "addr": "Frequentista", "val": "lim n_A / n", "tag": "Estimação por logs / ensaios"},
                {"idx": 2, "addr": "Kolmogorov", "val": "A1, A2, A3", "tag": "Base matemática universal"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-3",
                "tabLabel": "Validador Kolmogorov",
                "badge": "1D • Axiomas",
                "title": "Validação de distribuição sobre {Srv1, Srv2, Srv3}",
                "desc": "Acompanhe a verificação dos três axiomas de Kolmogorov passo a passo.",
                "kind": "1d",
                "codeLines": [
                    "p = [0.20, 0.50, 0.30]",
                    "Checar A1: min(p) >= 0",
                    "Checar A2: sum(p) == 1.0",
                    "Calcular A3: P(Srv1 ∪ Srv3)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p1": "0.20", "p2": "0.50", "p3": "0.30"},
                        "note": "Vetor de probabilidades atribuídas aos 3 servidores disjuntos.",
                        "cells": [
                            {"idx": 0, "addr": "Srv1", "label": "p1", "val": "0.20", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Srv2", "label": "p2", "val": "0.50", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "Srv3", "label": "p3", "val": "0.30", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"min(p)": "0.20", "A1": "True"},
                        "note": "Todos os valores são ≥ 0: Axioma A1 satisfeito.",
                        "cells": [
                            {"idx": 0, "addr": "A1", "label": "min >= 0", "val": "OK (0.20)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"sum(p)": "1.00", "A2": "True"},
                        "note": "Soma total é exatamente 1.00: Axioma A2 satisfeito.",
                        "cells": [
                            {"idx": 0, "addr": "A2", "label": "P(Ω)", "val": "1.00 OK", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"P(Srv1∪Srv3)": "0.50", "A3": "True"},
                        "note": "Como Srv1 e Srv3 são disjuntos, soma-se 0.20 + 0.30 = 0.50 pelo Axioma A3.",
                        "cells": [
                            {"idx": 0, "addr": "A3", "label": "P(1∪3)", "val": "0.50", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-2-4",
        "num": "2.4",
        "title": "Propriedades dos Axiomas e Regra da Adição",
        "pdfRef": "BM6 Cap. 5 (5.2, p. 106-110; PDF p. 123-127); Compl.: FM6 (Probabilidade)",
        "summary": r"Deduza dos axiomas o complementar $P(A^c)=1-P(A)$, monotonicidade, $P(\varnothing)=0$ e a regra geral da adição $P(A \cup B) = P(A)+P(B)-P(A \cap B)$.",
        "conceptHtml": (
            r"<p>A partir dos três axiomas de Kolmogorov, provam-se propriedades fundamentais (BM6 Seção 5.2):</p>"
            r"<ul>"
            r"<li><strong>Complementar:</strong> $P(A^c) = 1 - P(A)$ e, como caso particular, $P(\varnothing) = 0$.</li>"
            r"<li><strong>Cota unitária:</strong> $0 \le P(A) \le 1$ para todo evento $A$.</li>"
            r"<li><strong>Monotonicidade:</strong> se $A \subseteq B$, então $P(A) \le P(B)$ (pois $B = A \cup (B \cap A^c)$).</li>"
            r"<li><strong>Regra da Adição (Inclusão-Exclusão para 2 eventos):</strong> "
            r"$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$</li>"
            r"<li><strong>Para 3 eventos:</strong> "
            r"$$P(A \cup B \cup C) = P(A)+P(B)+P(C)-P(A\cap B)-P(A\cap C)-P(B\cap C)+P(A\cap B\cap C)$$</li>"
            r"</ul>"
            r"<p><strong>Intuição:</strong> Ao somar $P(A) + P(B)$, a região de sobreposição $A \cap B$ é contada duas vezes; subtrair $P(A \cap B)$ corrige exatamente essa dupla contagem.</p>"
        ),
        "language": "math",
        "code": """Monitoramento de microsserviço em produção:
  P(A) = P(Latência > 200ms) = 0.45
  P(B) = P(Erro HTTP 5xx)    = 0.35
  P(A ∩ B) = P(Ambos)        = 0.15

Cálculos derivados:
  1. Pelo menos um problema:
     P(A ∪ B) = P(A) + P(B) - P(A ∩ B)
              = 0.45 + 0.35 - 0.15 = 0.65
  2. Nenhum problema (operação normal):
     P(Aᶜ ∩ Bᶜ) = P((A ∪ B)ᶜ) = 1 - P(A ∪ B) = 1 - 0.65 = 0.35
  3. Apenas latência alta (sem erro 5xx):
     P(A ∩ Bᶜ) = P(A) - P(A ∩ B) = 0.45 - 0.15 = 0.30""",
        "logicSteps": [
            r"Ao calcular $P(A \cup B)$, nunca some $P(A)+P(B)$ diretamente sem verificar se $P(A \cap B) = 0$.",
            r"Para achar a probabilidade de 'ocorrer nenhum' ($A^c \cap B^c$), calcule primeiro $P(A \cup B)$ e faça $1 - P(A \cup B)$.",
            r"Para isolar 'somente $A$', use $P(A \cap B^c) = P(A) - P(A \cap B)$."
        ],
        "pitfall": (
            r"Somar $P(A) + P(B)$ esquecendo de subtrair $P(A \cap B)$ quando os eventos não são disjuntos — isso pode até produzir resultados absurdos maiores que $1$ (ex.: $0{,}7 + 0{,}6 = 1{,}3$)."
        ),
        "memoryDiagram": {
            "caption": "Decomposição de probabilidades da adição: cada parte soma exatamente 1.00.",
            "cells": [
                {"idx": 0, "addr": "A ∩ B", "val": "0.15", "tag": "Subtrai 1× na união"},
                {"idx": 1, "addr": "A ∩ Bᶜ", "val": "0.30", "tag": "0.45 - 0.15"},
                {"idx": 2, "addr": "Aᶜ ∩ B", "val": "0.20", "tag": "0.35 - 0.15"},
                {"idx": 3, "addr": "(A ∪ B)ᶜ", "val": "0.35", "tag": "1 - 0.65"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-4",
                "tabLabel": "Inclusão-Exclusão",
                "badge": "1D • Regra da Adição",
                "title": "Cálculo de P(A∪B) e P(Aᶜ∩Bᶜ) sem dupla contagem",
                "desc": "Acompanhe a correção da interseção na regra da adição.",
                "kind": "1d",
                "codeLines": [
                    "soma_bruta = P(A) + P(B)",
                    "P(A ∪ B) = soma_bruta - P(A ∩ B)",
                    "P(nenhum) = 1 - P(A ∪ B)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"P(A)": "0.45", "P(B)": "0.35", "soma_bruta": "0.80"},
                        "note": "Soma bruta (0.80) conta a interseção P(A∩B) = 0.15 duas vezes.",
                        "cells": [
                            {"idx": 0, "addr": "Bruto", "label": "P(A)+P(B)", "val": "0.80", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Sobrepos.", "label": "P(A∩B)", "val": "0.15", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"P(A∪B)": "0.65"},
                        "note": "Subtraindo 0.15 uma vez, obtém-se P(A∪B) = 0.65.",
                        "cells": [
                            {"idx": 0, "addr": "União", "label": "P(A∪B)", "val": "0.65", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"P(nenhum)": "0.35"},
                        "note": "Pelo complementar e De Morgan, P(Aᶜ∩Bᶜ) = 1 - 0.65 = 0.35.",
                        "cells": [
                            {"idx": 0, "addr": "União", "label": "P(A∪B)", "val": "0.65", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Nenhum", "label": "P((A∪B)ᶜ)", "val": "0.35", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-2-5",
        "num": "2.5",
        "title": "Princípio Fundamental da Contagem (PFC) e Fatorial",
        "pdfRef": "BM6 Cap. 5 (5.2, p. 106-110; PDF p. 123-127); Compl.: FM6 (Análise Combinatória)",
        "summary": r"Aplique o Princípio Multiplicativo ($k_1 \cdot k_2 \cdots k_m$) e a função fatorial ($n!$, com $0! = 1$) para contar configurações com e sem restrições.",
        "conceptHtml": (
            r"<p>O <strong>Princípio Fundamental da Contagem (PFC)</strong> estabelece que, se um processo ocorre em $m$ etapas sucessivas e a etapa $i$ admite $k_i$ escolhas independentemente das escolhas anteriores (em quantidade), o total de configurações distintas é: "
            r"$$N = k_1 \times k_2 \times \dots \times k_m$$</p>"
            r"<p>Quando em cada etapa o número de opções diminui em 1 até esgotar $n$ objetos distintos, surge o <strong>fatorial</strong>:</p>"
            r"$$n! = n \cdot (n-1) \cdot (n-2) \cdots 2 \cdot 1, \quad \text{com } 0! = 1$$"
            r"<p><strong>Ponte com ADS:</strong> O PFC determina o tamanho do espaço de busca em força bruta (entropia de senhas, chaves criptográficas) e explica por que algoritmos de complexidade $O(n!)$ tornam-se inviáveis já para $n \ge 15$.</p>"
        ),
        "language": "math",
        "code": """Problema: Código de acesso com 2 letras maiúsculas (26) + 3 dígitos (0..9)

Caso A — Com repetição permitida:
  Etapa 1 (L1): 26  | Etapa 2 (L2): 26
  Etapa 3 (D1): 10  | Etapa 4 (D2): 10  | Etapa 5 (D3): 10
  Total = 26 × 26 × 10 × 10 × 10 = 676 × 1000 = 676.000 códigos

Caso B — Sem repetição de letras nem dígitos (e D1 ≠ 0):
  Etapa 1 (D1): 9 opções (1..9)   <- comece pela etapa MAIS restrita!
  Etapa 2 (D2): 9 opções (0..9 exceto D1)
  Etapa 3 (D3): 8 opções
  Etapa 4 (L1): 26 opções
  Etapa 5 (L2): 25 opções
  Total = 9 × 9 × 8 × 26 × 25 = 648 × 650 = 421.200 códigos""",
        "logicSteps": [
            r"Decomponha o problema em decisões sequenciais (posições ou escolhas).",
            r"Comece sempre preenchendo as posições com restrição mais forte (ex.: dígito inicial $\ne 0$, último dígito par) para não variar o número de opções nas etapas seguintes.",
            r"Multiplique as quantidades de escolhas em etapas conectadas por 'E'; some apenas casos alternativos disjuntos ('OU')."
        ],
        "pitfall": (
            r"Preencher primeiro as posições sem restrição quando há condição de borda (ex.: escolher $D_2$ antes de exigir $D_1 \ne 0$), ou esquecer que $0! = 1$ (e não $0$)."
        ),
        "memoryDiagram": {
            "caption": "Alocação de escolhas por posição no PFC (Caso B: sem repetição e D1 ≠ 0).",
            "cells": [
                {"idx": 0, "addr": "Pos D1", "val": "9", "tag": "Restrição: ≠ 0"},
                {"idx": 1, "addr": "Pos D2", "val": "9", "tag": "Inclui 0, exclui D1"},
                {"idx": 2, "addr": "Pos D3", "val": "8", "tag": "Exclui D1 e D2"},
                {"idx": 3, "addr": "L1 × L2", "val": "26 × 25 = 650", "tag": "Total = 421.200"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-5",
                "tabLabel": "PFC Restrito",
                "badge": "1D • Contagem",
                "title": "Multiplicação etapa a etapa (Caso B: 421.200)",
                "desc": "Observe a ordem ótima de decisão começando pela restrição D1 ≠ 0.",
                "kind": "1d",
                "codeLines": [
                    "total = 1",
                    "total *= 9 * 9 * 8   // dígitos sem repetição com D1 != 0",
                    "total *= 26 * 25     // letras distintas"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"total": "1", "etapa": "início"},
                        "note": "Elemento neutro da multiplicação inicializado em 1.",
                        "cells": [
                            {"idx": 0, "addr": "Acum.", "label": "total", "val": "1", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"D1": "9", "D2": "9", "D3": "8", "total": "648"},
                        "note": "9×9×8 = 648 combinações ordenadas válidas para os 3 dígitos.",
                        "cells": [
                            {"idx": 0, "addr": "Dígitos", "label": "9×9×8", "val": "648", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"L1": "26", "L2": "25", "total": "421200"},
                        "note": "648 × 650 = 421.200 códigos válidos no total.",
                        "cells": [
                            {"idx": 0, "addr": "Dígitos", "label": "sub", "val": "648", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Total", "label": "648×650", "val": "421.200", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-2-6",
        "num": "2.6",
        "title": "Permutações (Simples, com Repetição e Circular)",
        "pdfRef": "BM6 Cap. 5 (5.2, p. 106-110; PDF p. 123-127); Compl.: FM6 (Permutações)",
        "summary": r"Calcule ordenações completas de $n$ elementos: simples ($n!$), com elementos repetidos ($n! / \prod n_i!$) e circulares ($(n-1)!$).",
        "conceptHtml": (
            r"<p><strong>Permutar</strong> significa reordenar todos os $n$ elementos disponíveis de um conjunto:</p>"
            r"<ul>"
            r"<li><strong>Permutação simples:</strong> todos os $n$ elementos são distintos $\implies P_n = n!$.</li>"
            r"<li><strong>Permutação com repetição:</strong> se há grupos de elementos indistinguíveis com multiplicidades $n_1, n_2, \dots, n_r$ (onde $\sum n_i = n$), dividimos pelas permutações internas de cada grupo idêntico: "
            r"$$P_n^{n_1, n_2, \dots, n_r} = \frac{n!}{n_1! \, n_2! \cdots n_r!}$$</li>"
            r"<li><strong>Permutação circular:</strong> em um anel ou topologia em anel (Token Ring), rotações rígidas representam a mesma vizinhança; fixa-se 1 posição e permutam-se as demais: "
            r"$$PC_n = (n-1)!$$</li>"
            r"</ul>"
            r"<p><strong>Ponte com ADS:</strong> Permutações com repetição surgem em sequências binárias de peso fixo (ex.: $k$ bits <code>1</code> e $n-k$ bits <code>0</code> têm $\frac{n!}{k!(n-k)!}$ sequências); blocos contíguos modelam escalonamento de tarefas que devem rodar juntas.</p>"
        ),
        "language": "math",
        "code": """1. Permutação com repetição — Anagramas de "SISTEMA" (7 letras):
   S aparece 2 vezes; I, T, E, M, A aparecem 1 vez cada.
   P₇² = 7! / 2! = 5040 / 2 = 2.520 anagramas

2. Permutação com bloco contíguo — 5 tarefas (T1..T5), sendo T1 e T2 juntas:
   Trate o bloco [T1, T2] como 1 super-elemento -> 4 blocos ao todo: 4! = 24
   Dentro do bloco, T1 e T2 podem trocar de ordem: 2! = 2
   Total = 4! × 2! = 24 × 2 = 48 escalonamentos

3. Permutação circular — 6 nós em topologia em anel:
   PC₆ = (6 - 1)! = 5! = 120 disposições distintas""",
        "logicSteps": [
            r"Conte o total de posições $n$; se todos os itens forem distintos e usarmos todos eles em fila, o resultado é $n!$.",
            r"Se houver símbolos idênticos, divida $n!$ pelo fatorial de cada multiplicidade $n_i!$ para eliminar trocas imperceptíveis.",
            r"Para restrição 'elementos juntos', aglutine-os em um único bloco, permute os blocos e multiplique pela permutação interna do bloco."
        ],
        "pitfall": (
            r"Esquecer de multiplicar por $k!$ (permutação interna) ao usar a técnica do bloco contíguo, ou aplicar $(n-1)!$ em filas lineares comuns onde a primeira e a última posição são distinguíveis."
        ),
        "memoryDiagram": {
            "caption": "Três fórmulas de permutação e o fator de correção por simetria.",
            "cells": [
                {"idx": 0, "addr": "Simples", "val": "n!", "tag": "Todos distintos em fila"},
                {"idx": 1, "addr": "Com Repetição", "val": "n! / (n₁!·n₂!···)", "tag": "SISTEMA -> 7!/2! = 2520"},
                {"idx": 2, "addr": "Circular", "val": "(n - 1)!", "tag": "Elimina n rotações"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-6",
                "tabLabel": "Anagramas & Blocos",
                "badge": "1D • Permutação",
                "title": "Contagem de anagramas de SISTEMA (7!/2!)",
                "desc": "Veja a eliminação da dupla contagem da letra repetida S.",
                "kind": "1d",
                "codeLines": [
                    "n = 7; rep_S = 2",
                    "bruto = 7! = 5040",
                    "anagramas = bruto / 2! = 2520"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "7", "rep_S": "2"},
                        "note": "SISTEMA tem 7 letras, sendo duas ocorrências idênticas de S.",
                        "cells": [
                            {"idx": 0, "addr": "n", "label": "letras", "val": "7", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "S", "label": "rep", "val": "2", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"bruto": "5040"},
                        "note": "Se distinguíssemos S₁ e S₂, haveria 7! = 5040 arranjos completos.",
                        "cells": [
                            {"idx": 0, "addr": "7!", "label": "bruto", "val": "5040", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"anagramas": "2520"},
                        "note": "Dividindo por 2! = 2 (trocas entre S₁ e S₂), obtemos 2.520 anagramas únicos.",
                        "cells": [
                            {"idx": 0, "addr": "7!/2!", "label": "distintos", "val": "2520", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-2-7",
        "num": "2.7",
        "title": "Arranjos vs. Combinações C(n, k)",
        "pdfRef": "BM6 Cap. 5 (5.2, p. 106-110; PDF p. 123-127); Compl.: FM6 (Arranjos e Combinações)",
        "summary": r"Decida entre Arranjo $A_{n,k} = \frac{n!}{(n-k)!}$ (a ordem importa) e Combinação $\binom{n}{k} = \frac{n!}{k!(n-k)!}$ (a ordem não importa).",
        "conceptHtml": (
            r"<p>Ao selecionar $k$ elementos distintos dentre $n$ disponíveis ($0 \le k \le n$), a pergunta-chave é: <strong>trocar a ordem dos escolhidos gera um resultado diferente?</strong></p>"
            r"<ul>"
            r"<li><strong>Sim (Arranjo Simples):</strong> cargos distintos, senhas sem repetição, pódio. "
            r"$$A_{n,k} = \frac{n!}{(n-k)!} = n(n-1)\cdots(n-k+1)$$</li>"
            r"<li><strong>Não (Combinação Simples):</strong> subconjuntos, comissões, lotes de amostras, pares de vértices em grafo não-direcionado. "
            r"$$C_{n,k} = \binom{n}{k} = \frac{A_{n,k}}{k!} = \frac{n!}{k!(n-k)!}$$</li>"
            r"</ul>"
            r"<p><strong>Propriedades úteis:</strong> Simetria $\binom{n}{k} = \binom{n}{n-k}$ e Relação de Stifel/Pascal $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$. "
            r"<strong>Ponte com ADS:</strong> Em grafos completos $K_n$, o número de arestas é $\binom{n}{2} = \frac{n(n-1)}{2}$, enquanto o número de arcos direcionados distintos é $A_{n,2} = n(n-1)$.</p>"
        ),
        "language": "math",
        "code": """Cenário com 8 servidores disponíveis (S1..S8), escolhendo 3:

1. Ordem NÃO importa (subconjunto de 3 réplicas para canary deploy):
   C(8, 3) = 8! / (3! · 5!) = (8 × 7 × 6) / (3 × 2 × 1) = 336 / 6 = 56 grupos

2. Ordem IMPORTA (papéis: 1º Primário, 2º Secundário, 3º Auditor):
   A(8, 3) = 8! / 5! = 8 × 7 × 6 = 336 configurações

Relação fundamental: A(8, 3) = C(8, 3) × 3! = 56 × 6 = 336""",
        "logicSteps": [
            r"Faça o teste de troca: pegue uma seleção válida $\{X, Y\}$ e inverta para $\{Y, X\}$. Se o resultado mudar de significado, use Arranjo; se for o mesmo grupo, use Combinação.",
            r"Para calcular $\binom{n}{k}$ à mão sem estouro fatorial, simplifique $\frac{n(n-1)\cdots(n-k+1)}{k!}$ e aproveite $\binom{n}{k} = \binom{n}{n-k}$ quando $k > n/2$.",
            r"Em problemas compostos ('escolher $a$ de um grupo E $b$ de outro'), multiplique as combinações: $\binom{n_1}{a} \cdot \binom{n_2}{b}$."
        ],
        "pitfall": (
            r"Multiplicar escolhas em etapas como $\binom{5}{1}\binom{4}{1} = 20$ quando queria apenas um par sem ordem ($\binom{5}{2} = 10$): escolher um por vez sem dividir por $k!$ introduz ordem artificial e dobra a contagem."
        ),
        "memoryDiagram": {
            "caption": "Relação estrutural entre Arranjo A(n,k) e Combinação C(n,k) para n=8, k=3.",
            "cells": [
                {"idx": 0, "addr": "Subconjunto", "val": "C(8,3) = 56", "tag": "Ordem irrelevante"},
                {"idx": 1, "addr": "Ordenação", "val": "3! = 6", "tag": "Permutações do trio"},
                {"idx": 2, "addr": "Sequência", "val": "A(8,3) = 336", "tag": "56 × 6 (ordem importa)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-7",
                "tabLabel": "Arranjo vs Combinação",
                "badge": "1D • C(n,k) vs A(n,k)",
                "title": "Comparação numérica para n = 8, k = 3",
                "desc": "Observe como C(8,3) cancela as 3! = 6 ordenações internas de A(8,3).",
                "kind": "1d",
                "codeLines": [
                    "A = 8 * 7 * 6",
                    "fatorial_k = 3 * 2 * 1",
                    "C = A / fatorial_k"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "8", "k": "3", "A(8,3)": "336"},
                        "note": "Arranjo A(8,3) multiplica 3 fatores decrescentes: 8 × 7 × 6 = 336.",
                        "cells": [
                            {"idx": 0, "addr": "A(8,3)", "label": "8×7×6", "val": "336", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"k!": "6"},
                        "note": "Cada trio escolhido pode ser reordenado de 3! = 6 maneiras.",
                        "cells": [
                            {"idx": 0, "addr": "A(8,3)", "label": "8×7×6", "val": "336", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "k!", "label": "3!", "val": "6", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"C(8,3)": "56"},
                        "note": "Dividindo 336 por 6, restam exatamente 56 subconjuntos distintos.",
                        "cells": [
                            {"idx": 0, "addr": "C(8,3)", "label": "336 / 6", "val": "56", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-2-8",
        "num": "2.8",
        "title": "Espaços Equiprováveis com Análise Combinatória",
        "pdfRef": "BM6 Cap. 5 (5.1-5.2, p. 103-110; PDF p. 120-127); Compl.: FM6 (Probabilidade)",
        "summary": r"Combine o modelo clássico $P(A) = n(A)/n(\Omega)$ com combinações $\binom{n}{k}$ e a regra do complementar $1 - P(A^c)$ em amostragens sem reposição.",
        "conceptHtml": (
            r"<p>Quando todos os subconjuntos de tamanho $k$ retirados sem reposição de uma população de $N$ itens têm a mesma chance de serem sorteados, "
            r"o espaço amostral tem cardinalidade $n(\Omega) = \binom{N}{k}$.</p>"
            r"<p>Se a população possui $M$ itens com uma característica (ex.: defeituosos) e $N-M$ sem ela, o evento 'exatamente $x$ defeituosos na amostra de $k$' ocorre em $\binom{M}{x}\binom{N-M}{k-x}$ maneiras, levando à estrutura combinatória:</p>"
            r"$$P(X = x) = \frac{\binom{M}{x}\binom{N-M}{k-x}}{\binom{N}{k}}$$"
            r"<p><strong>Atalho do 'pelo menos um':</strong> Expressões como 'ao menos 1 defeituoso' envolvem somar $x=1,2,\dots,k$. É muito mais rápido e seguro calcular pelo complementar: "
            r"$$P(\text{pelo menos 1}) = 1 - P(\text{nenhum}) = 1 - \frac{\binom{N-M}{k}}{\binom{N}{k}}$$</p>"
        ),
        "language": "math",
        "code": """Lote de 10 SSDs: 3 defeituosos (D) e 7 saudáveis (S).
Seleciona-se aleatoriamente uma amostra de k = 2 SSDs sem reposição.

1. Total de pares equiprováveis:
   n(Ω) = C(10, 2) = (10 × 9) / 2 = 45

2. Probabilidade de NENHUM defeituoso (2 saudáveis):
   n(0 D) = C(7, 2) × C(3, 0) = 21 × 1 = 21
   P(0 D) = 21 / 45 = 7 / 15 ≈ 0.4667

3. Probabilidade de PELO MENOS 1 defeituoso:
   P(≥ 1 D) = 1 - P(0 D) = 1 - 7/15 = 8 / 15 ≈ 0.5333

4. Conferência direta (1 D ou 2 D):
   [C(3,1)·C(7,1) + C(3,2)·C(7,0)] / 45 = [21 + 3] / 45 = 24 / 45 = 8 / 15 ✓""",
        "logicSteps": [
            r"Garanta consistência de ordem: se $n(\Omega)$ usar Combinação $\binom{N}{k}$ (sem ordem), $n(A)$ também deve usar Combinações sem ordem.",
            r"Para 'pelo menos 1', inverta sempre pelo complementar $1 - P(\text{zero ocorrências})$.",
            r"Verifique sempre se a soma das multiplicidades nos numeradores fecha o tamanho total $N$ e $k$."
        ],
        "pitfall": (
            r"Misturar contagem ordenada no numerador (ou denominador) com contagem não ordenada no outro termo — por exemplo, usar $C(10,2)=45$ em baixo e contar $(D, S)$ e $(S, D)$ separadamente como $3\cdot 7 + 7\cdot 3 = 42$ em cima!"
        ),
        "memoryDiagram": {
            "caption": "Distribuição exata dos 45 pares possíveis no lote de 10 SSDs (3 defeituosos, 7 saudáveis).",
            "cells": [
                {"idx": 0, "addr": "0 Defeitos", "val": "21 / 45 (46.67%)", "tag": "C(7,2) = 21"},
                {"idx": 1, "addr": "1 Defeito", "val": "21 / 45 (46.67%)", "tag": "C(3,1)·C(7,1) = 21"},
                {"idx": 2, "addr": "2 Defeitos", "val": "3 / 45 (6.67%)", "tag": "C(3,2) = 3"},
                {"idx": 3, "addr": "Soma Total", "val": "45 / 45 = 1.00", "tag": "P(≥1 D) = 24/45 = 8/15"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-8",
                "tabLabel": "Amostragem Combinatória",
                "badge": "1D • Equiprovável",
                "title": "Cálculo de P(≥ 1 defeituoso) via complementar",
                "desc": "Acompanhe n(Ω), o caso complementar 0D e a subtração 1 - P(0D).",
                "kind": "1d",
                "codeLines": [
                    "n_Omega = C(10, 2) = 45",
                    "n_0D = C(7, 2) = 21",
                    "P_pelo_menos_1D = 1 - (21 / 45)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"N": "10", "k": "2", "n(Ω)": "45"},
                        "note": "Existem C(10,2) = 45 pares distintos e equiprováveis.",
                        "cells": [
                            {"idx": 0, "addr": "n(Ω)", "label": "C(10,2)", "val": "45", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"n(0D)": "21", "P(0D)": "0.4667"},
                        "note": "Pares só entre os 7 saudáveis: C(7,2) = 21, logo P(0D) = 21/45 = 7/15.",
                        "cells": [
                            {"idx": 0, "addr": "n(0D)", "label": "C(7,2)", "val": "21", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "P(0D)", "label": "7/15", "val": "0.4667", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"P(≥1D)": "8/15 (0.5333)"},
                        "note": "Complementar: 1 - 7/15 = 8/15 ≈ 0.5333.",
                        "cells": [
                            {"idx": 0, "addr": "P(≥1D)", "label": "1 - 7/15", "val": "0.5333", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-2-9",
        "num": "2.9",
        "title": "Probabilidade Condicional P(A | B)",
        "pdfRef": "BM6 Cap. 5 (5.3, p. 111-115; PDF p. 128-132); Compl.: FM6 (Probabilidade)",
        "summary": r"Entenda a atualização de probabilidade quando uma informação parcial $B$ é conhecida: $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ com $P(B) > 0$.",
        "conceptHtml": (
            r"<p>Quando sabemos que o evento $B$ ocorreu (com $P(B) > 0$), nosso universo de referência deixa de ser $\Omega$ e passa a ser apenas $B$. "
            r"A <strong>probabilidade condicional</strong> de $A$ dado $B$ mede a proporção de $B$ que também pertence a $A$ (BM6 Seção 5.3):</p>"
            r"$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}, \quad P(B) > 0$$"
            r"<p>Em espaços finitos equiprováveis, a expressão simplifica para a razão direta de contagens: "
            r"$$P(A \mid B) = \frac{n(A \cap B)}{n(B)}$$</p>"
            r"<p>Além disso, fixado o evento condicionante $B$, a função $A \mapsto P(A \mid B)$ satisfaz todos os axiomas de Kolmogorov (ex.: $P(A^c \mid B) = 1 - P(A \mid B)$).</p>"
            r"<p><strong>Ponte com ADS:</strong> Em tabelas de contingência de logs (Cache Hit/Miss × Status 200/500), $P(\text{Erro 500} \mid \text{Cache Miss})$ isola a taxa de falha apenas nas requisições que foram ao banco de dados.</p>"
        ),
        "language": "math",
        "code": """Tabela de Contingência (200 requisições de uma API):
                 Status 200   Status 500   Total
  Cache Hit          114            6        120
  Cache Miss          66           14         80
  Total              180           20        200

Pergunta: Sabendo que houve Cache Miss (B), qual P(Status 500 | Cache Miss)?
  1. Espaço reduzido n(B) = 80  -> P(B) = 80 / 200 = 0.40
  2. Interseção n(A ∩ B) = 14 -> P(A ∩ B) = 14 / 200 = 0.07
  3. P(500 | Miss) = P(A ∩ B) / P(B) = 0.07 / 0.40 = 14 / 80 = 0.175 (17.5%)

Compare com a inversa P(Miss | 500):
  P(Miss | 500) = 14 / 20 = 0.70 (70.0%) -> P(A|B) ≠ P(B|A)!""",
        "logicSteps": [
            r"Identifique o evento condicionante (o que vem após 'dado que', 'sabendo que' ou 'se') — ele vai para o denominador $P(B)$.",
            r"Restrinja o numerador à interseção $P(A \cap B)$ (nunca use $P(A)$ isolado no numerador).",
            r"Para $P(A^c \mid B)$, use $1 - P(A \mid B)$ — o complementar aplica-se ao evento condicionado, mantendo $B$ fixo."
        ],
        "pitfall": (
            r"Inverter $P(A \mid B)$ com $P(B \mid A)$ ('falácia da condicional transposta'): como mostra o exemplo, $P(\text{500} \mid \text{Miss}) = 17{,}5\%$, enquanto $P(\text{Miss} \mid \text{500}) = 70\%$!"
        ),
        "memoryDiagram": {
            "caption": "Redução do espaço amostral de 200 requisições para apenas as 80 com Cache Miss.",
            "cells": [
                {"idx": 0, "addr": "Ω Original", "val": "200 reqs", "tag": "P(500) = 20/200 = 10%"},
                {"idx": 1, "addr": "Condição B", "val": "80 Miss", "tag": "Novo denominador n(B)"},
                {"idx": 2, "addr": "A ∩ B", "val": "14 (Miss+500)", "tag": "P(500|Miss) = 14/80 = 17.5%"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-9",
                "tabLabel": "Condicional em Tabela",
                "badge": "1D • P(A | B)",
                "title": "Restrição do denominador em tabela 2×2",
                "desc": "Compare P(500) global, P(500 | Miss) e P(Miss | 500).",
                "kind": "1d",
                "codeLines": [
                    "P(500) = 20 / 200",
                    "P(500 | Miss) = 14 / 80",
                    "P(Miss | 500) = 14 / 20"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n(Ω)": "200", "n(500)": "20", "P(500)": "0.10"},
                        "note": "Taxa global de erro 500 em todas as 200 requisições é 10%.",
                        "cells": [
                            {"idx": 0, "addr": "Global", "label": "P(500)", "val": "0.100", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"n(Miss)": "80", "n(500∩Miss)": "14", "P(500|Miss)": "0.175"},
                        "note": "Restringindo às 80 requisições Miss, a chance de 500 sobe para 14/80 = 17.5%.",
                        "cells": [
                            {"idx": 0, "addr": "Miss", "label": "P(500|Miss)", "val": "0.175", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"n(500)": "20", "P(Miss|500)": "0.700"},
                        "note": "Entre os 20 erros 500, 14 vieram de Miss: P(Miss|500) = 70% ≠ 17.5%.",
                        "cells": [
                            {"idx": 0, "addr": "500|Miss", "label": "14/80", "val": "0.175", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Miss|500", "label": "14/20", "val": "0.700", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-2-10",
        "num": "2.10",
        "title": "Regra do Produto e Árvores de Probabilidade",
        "pdfRef": "BM6 Cap. 5 (5.3, p. 111-115; PDF p. 128-132); Compl.: FM6 (Probabilidade)",
        "summary": r"Calcule probabilidades conjuntas sequenciais multiplicando ao longo dos ramos de uma árvore: $P(A \cap B) = P(B)\,P(A \mid B)$.",
        "conceptHtml": (
            r"<p>Rearranjando a definição de probabilidade condicional, obtemos a <strong>Regra do Produto (Multiplicação)</strong>:</p>"
            r"$$P(A \cap B) = P(B)\,P(A \mid B) = P(A)\,P(B \mid A)$$"
            r"<p>Para três ou mais eventos em sequência (<strong>regra da cadeia</strong>):</p>"
            r"$$P(A_1 \cap A_2 \cap A_3) = P(A_1)\,P(A_2 \mid A_1)\,P(A_3 \mid A_1 \cap A_2)$$"
            r"<p><strong>Árvore de Probabilidade:</strong> Cada nível representa uma etapa do experimento; os ramos que saem de um mesmo nó somam $1$ e trazem probabilidades condicionais dado o caminho até aquele nó. "
            r"A probabilidade de qualquer folha é o produto dos pesos do caminho da raiz até ela; a probabilidade de um evento composto é a soma das folhas pertencentes a ele.</p>"
            r"<p><strong>Ponte com ADS:</strong> Pipelines de CI/CD (Build $\to$ Testes Unitários $\to$ Deploy) e amostragens sem reposição são modelados naturalmente como árvores multiplicativas.</p>"
        ),
        "language": "math",
        "code": """Amostragem sem reposição: 6 servidores (4 saudáveis H, 2 degradados D).
Sorteiam-se 2 servidores em sequência sem reposição.

Ramos da árvore:
  1º sorteio: P(H1) = 4/6 = 2/3   |  P(D1) = 2/6 = 1/3
  Dado H1:    P(H2|H1) = 3/5      |  P(D2|H1) = 2/5
  Dado D1:    P(H2|D1) = 4/5      |  P(D2|D1) = 1/5

Probabilidades das folhas (Regra do Produto):
  P(H1 ∩ H2) = (4/6) × (3/5) = 12/30 = 0.4000
  P(H1 ∩ D2) = (4/6) × (2/5) =  8/30 ≈ 0.2667
  P(D1 ∩ H2) = (2/6) × (4/5) =  8/30 ≈ 0.2667
  P(D1 ∩ D2) = (2/6) × (1/5) =  2/30 ≈ 0.0667

Conferência: (12 + 8 + 8 + 2) / 30 = 30 / 30 = 1.00 ✓""",
        "logicSteps": [
            r"Desenhe os níveis da árvore na ordem temporal ou causal do processo.",
            r"Atualize o denominador e o numerador no segundo nível caso o sorteio seja sem reposição.",
            r"Multiplique os valores ao longo de um ramo para obter a interseção; some folhas distintas quando o evento ocorrer por mais de um caminho (ex.: exatamente 1 degradado = $8/30 + 8/30 = 16/30$)."
        ],
        "pitfall": (
            r"Manter a fração original do 1º sorteio no 2º nível quando não há reposição (ex.: escrever $2/6 \times 2/6$ em vez de $2/6 \times 1/5$), ou esquecer de somar as duas ordens $(H,D)$ e $(D,H)$."
        ),
        "memoryDiagram": {
            "caption": "Folhas da árvore sequencial sem reposição (4 saudáveis H, 2 degradados D).",
            "cells": [
                {"idx": 0, "addr": "H1 → H2", "val": "12/30 = 0.4000", "tag": "(4/6)·(3/5)"},
                {"idx": 1, "addr": "H1 → D2", "val": "8/30 ≈ 0.2667", "tag": "(4/6)·(2/5)"},
                {"idx": 2, "addr": "D1 → H2", "val": "8/30 ≈ 0.2667", "tag": "(2/6)·(4/5)"},
                {"idx": 3, "addr": "D1 → D2", "val": "2/30 ≈ 0.0667", "tag": "(2/6)·(1/5)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-10",
                "tabLabel": "Árvore Sem Reposição",
                "badge": "1D • Regra do Produto",
                "title": "Rastreio das folhas na árvore (4 H, 2 D)",
                "desc": "Acompanhe a atualização condicional das frações no 2º sorteio.",
                "kind": "1d",
                "codeLines": [
                    "Nível 1: P(D1) = 2/6; P(H1) = 4/6",
                    "Nível 2 (dado D1): resta 1D e 4H em 5",
                    "Folha D1∩D2 = (2/6)*(1/5); 1 degradado = 8/30 + 8/30"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"total": "6", "H": "4", "D": "2", "P(D1)": "0.3333"},
                        "note": "No 1º sorteio há 6 servidores (4H, 2D): P(D1) = 2/6 e P(H1) = 4/6.",
                        "cells": [
                            {"idx": 0, "addr": "Raiz", "label": "P(H1)", "val": "4/6", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Raiz", "label": "P(D1)", "val": "2/6", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"restam": "5", "P(D2|D1)": "1/5", "P(H2|D1)": "4/5"},
                        "note": "Sem reposição após D1, restam 5 servidores (apenas 1 D).",
                        "cells": [
                            {"idx": 0, "addr": "D1→H2", "label": "P(H2|D1)", "val": "4/5", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "D1→D2", "label": "P(D2|D1)", "val": "1/5", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"P(D1∩D2)": "2/30", "P(1 D)": "16/30"},
                        "note": "Ambos D = 2/30; exatamente 1 D soma os dois ramos mistos: 8/30 + 8/30 = 16/30.",
                        "cells": [
                            {"idx": 0, "addr": "2 D", "label": "2/30", "val": "0.0667", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "1 D", "label": "16/30", "val": "0.5333", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-2-11",
        "num": "2.11",
        "title": "Eventos Independentes vs. Mutuamente Excludentes",
        "pdfRef": "BM6 Cap. 5 (5.3, p. 111-115; PDF p. 128-132); Compl.: FM6 (Probabilidade)",
        "summary": r"Domine o critério de independência $P(A \cap B) = P(A)P(B)$ e nunca o confunda com eventos mutuamente excludentes ($A \cap B = \varnothing$).",
        "conceptHtml": (
            r"<p>Dois eventos $A$ e $B$ são <strong>independentes</strong> quando a ocorrência de um não altera a probabilidade do outro (BM6 Seção 5.3):</p>"
            r"$$P(A \cap B) = P(A) \cdot P(B) \quad \Longleftrightarrow \quad P(A \mid B) = P(A) \quad (\text{para } P(B) > 0)$$"
            r"<p>Se $A$ e $B$ são independentes, então também são independentes os pares $(A, B^c)$, $(A^c, B)$ e $(A^c, B^c)$.</p>"
            r"<p><strong>Diferença crítica — Independência $\ne$ Mutuamente Excludentes:</strong></p>"
            r"<ul>"
            r"<li><strong>Mutuamente excludentes (disjuntos):</strong> $A \cap B = \varnothing \implies P(A \cap B) = 0$. Se ocorrer $B$, é <em>certeza</em> que $A$ não ocorreu ($P(A \mid B) = 0$).</li>"
            r"<li>Portanto, se $P(A) > 0$ e $P(B) > 0$, eventos mutuamente excludentes são <strong>fortemente dependentes</strong> (jamais independentes!), pois $P(A)P(B) > 0 \ne 0$.</li>"
            r"</ul>"
            r"<p><strong>Ponte com ADS:</strong> Em testes automatizados, falhas por bug comum em dois servidores NÃO são independentes (causa comum); já quedas de energia em data centers em continentes distintos podem ser modeladas como aproximadamente independentes.</p>"
        ),
        "language": "math",
        "code": """Teste de Independência vs. Exclusão Mútua:

Caso 1 (Disjuntos com P > 0):
  P(A) = 0.30, P(B) = 0.40 e A ∩ B = ∅
  P(A ∩ B) = 0, mas P(A) · P(B) = 0.30 × 0.40 = 0.12 ≠ 0
  Conclusão: Mutuamente excludentes, LOGO DEPENDENTES! (P(A|B) = 0 ≠ 0.30)

Caso 2 (Independentes):
  P(A) = 0.30, P(B) = 0.40 e P(A ∩ B) = 0.12
  Verificação: P(A) · P(B) = 0.12 == P(A ∩ B) -> INDEPENDENTES!
  Logo: P(A ∪ B) = 0.30 + 0.40 - 0.12 = 0.58
        P(Aᶜ ∩ Bᶜ) = P(Aᶜ)·P(Bᶜ) = 0.70 × 0.60 = 0.42 (= 1 - 0.58 ✓)""",
        "logicSteps": [
            r"Para testar independência entre $A$ e $B$, compare numericamente $P(A \cap B)$ com $P(A) \cdot P(B)$.",
            r"Se $A \cap B = \varnothing$ e ambos têm probabilidade positiva, responda imediatamente que são <strong>dependentes</strong> (não independentes).",
            r"Só aplique $P(A \cap B) = P(A)P(B)$ ou $P(A^c \cap B^c) = (1-P(A))(1-P(B))$ quando a independência for informada ou comprovada."
        ],
        "pitfall": (
            r"Achar que 'eventos sem relação física' equivale a 'conjuntos disjuntos no diagrama de Venn'. Eventos independentes na verdade <strong>precisam se sobrepor</strong> na exata proporção $P(A \cap B) = P(A)P(B)$."
        ),
        "memoryDiagram": {
            "caption": "Contraste estrutural entre eventos disjuntos e eventos independentes (P(A)=0.3, P(B)=0.4).",
            "cells": [
                {"idx": 0, "addr": "Disjuntos", "val": "P(A∩B) = 0", "tag": "P(A|B)=0 ≠ 0.30 → Dependentes"},
                {"idx": 1, "addr": "Independentes", "val": "P(A∩B) = 0.12", "tag": "P(A|B)=0.30 = P(A)"},
                {"idx": 2, "addr": "Corolário", "val": "P(Aᶜ∩Bᶜ) = 0.42", "tag": "0.70 × 0.60 (se indep.)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-11",
                "tabLabel": "Teste de Independência",
                "badge": "1D • Indep. vs Disjunto",
                "title": "Comparação P(A∩B) vs P(A)·P(B)",
                "desc": "Verifique numericamente por que eventos disjuntos não podem ser independentes.",
                "kind": "1d",
                "codeLines": [
                    "prod = P(A) * P(B) = 0.30 * 0.40",
                    "Caso 1 (disjuntos): P(A∩B) = 0 != 0.12",
                    "Caso 2 (indep.): P(A∩B) = 0.12 == prod"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"P(A)": "0.30", "P(B)": "0.40", "P(A)*P(B)": "0.12"},
                        "note": "O produto esperado sob independência é 0.30 × 0.40 = 0.12.",
                        "cells": [
                            {"idx": 0, "addr": "Alvo", "label": "P(A)·P(B)", "val": "0.12", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"P(A∩B)": "0.00", "P(A|B)": "0.00", "indep": "False"},
                        "note": "Em eventos disjuntos, P(A∩B) = 0 ≠ 0.12: saber B reduz P(A) de 0.30 para 0.",
                        "cells": [
                            {"idx": 0, "addr": "Disjunto", "label": "P(A∩B)", "val": "0.00 ≠ 0.12", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"P(A∩B)": "0.12", "P(A|B)": "0.30", "indep": "True"},
                        "note": "Quando P(A∩B) = 0.12, P(A|B) = 0.12/0.40 = 0.30 = P(A): independentes!",
                        "cells": [
                            {"idx": 0, "addr": "Indep.", "label": "P(A∩B)", "val": "0.12 == 0.12", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-2-12",
        "num": "2.12",
        "title": "Independência Mútua e Confiabilidade em Série/Paralelo",
        "pdfRef": "BM6 Cap. 5 (5.3, p. 111-115; PDF p. 128-132); Compl.: FM6 (Probabilidade)",
        "summary": r"Diferencie independência dois a dois de independência mútua e calcule a disponibilidade de arquiteturas em série ($\prod p_i$) e em paralelo ($1 - \prod (1 - p_i)$).",
        "conceptHtml": (
            r"<p>Para três eventos $A, B, C$, exigir apenas que sejam independentes <em>dois a dois</em> não basta! A <strong>independência mútua</strong> exige quatro condições simultâneas (BM6 Seção 5.3):</p>"
            r"$$P(A\cap B)=P(A)P(B), \quad P(A\cap C)=P(A)P(C), \quad P(B\cap C)=P(B)P(C) \quad \text{e} \quad P(A\cap B\cap C)=P(A)P(B)P(C)$$"
            r"<p>Sob independência mútua dos componentes com disponibilidades individuais $p_1, \dots, p_n$:</p>"
            r"<ul>"
            r"<li><strong>Ligação em Série (SPOF):</strong> o sistema funciona somente se <em>todos</em> funcionarem: "
            r"$$R_{\text{série}} = \prod_{i=1}^{n} p_i$$</li>"
            r"<li><strong>Ligação em Paralelo (Redundância):</strong> o sistema funciona se <em>pelo menos um</em> funcionar (só falha se todos falharem): "
            r"$$R_{\text{paralelo}} = 1 - \prod_{i=1}^{n} (1 - p_i)$$</li>"
            r"</ul>"
            r"<p><strong>Ponte com ADS:</strong> Arquiteturas de alta disponibilidade (99,9% ou 'três noves') combinam blocos em série (ex.: Load Balancer + Banco) com réplicas em paralelo para eliminar pontos únicos de falha.</p>"
        ),
        "language": "math",
        "code": """Arquitetura Web Híbrida (componentes mutuamente independentes):
  - Banco de Dados (DB) em série: disponibilidade p_DB = 0.99
  - Cluster de 2 APIs idênticas em paralelo: p_API1 = 0.95, p_API2 = 0.95

Passo 1 — Confiabilidade do bloco paralelo (APIs):
  P(ambas APIs falharem) = (1 - 0.95) × (1 - 0.95) = 0.05 × 0.05 = 0.0025
  R_API = 1 - 0.0025 = 0.9975 (99.75%)

Passo 2 — Confiabilidade total (DB em série com bloco API):
  R_total = p_DB × R_API = 0.99 × 0.9975 = 0.987525 (≈ 98.75%)

Observação: O gargalo do sistema passou a ser o DB (0.99), não a API!""",
        "logicSteps": [
            r"Agrupe primeiro sub-blocos em paralelo usando a regra do complementar: $R_{\text{par}} = 1 - \prod (1 - p_i)$.",
            r"Reduza cada bloco paralelo a um único componente equivalente $R_{\text{par}}$ e multiplique os blocos em série: $R_{\text{total}} = \prod R_j$.",
            r"Para $n$ eventos, lembre-se de que independência par a par não garante $P(A \cap B \cap C) = P(A)P(B)P(C)$."
        ],
        "pitfall": (
            r"Calcular paralelo somando $p_1 + p_2$ (que dá $>1$) ou fazendo $p_1 \cdot p_2$ em vez de $1 - (1-p_1)(1-p_2)$; no paralelo você multiplica as probabilidades de <strong>falha</strong> $(1 - p_i)$ e subtrai de $1$."
        ),
        "memoryDiagram": {
            "caption": "Redução série-paralelo da arquitetura DB (0.99) + [API1 (0.95) || API2 (0.95)].",
            "cells": [
                {"idx": 0, "addr": "Falha APIs", "val": "0.05 × 0.05 = 0.0025", "tag": "Ambas fora do ar"},
                {"idx": 1, "addr": "Bloco API", "val": "R_API = 0.9975", "tag": "1 - 0.0025 (paralelo)"},
                {"idx": 2, "addr": "DB (Série)", "val": "p_DB = 0.9900", "tag": "Ponto único de falha"},
                {"idx": 3, "addr": "R_total", "val": "0.987525", "tag": "0.99 × 0.9975"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-12",
                "tabLabel": "Redução Série-Paralelo",
                "badge": "1D • Confiabilidade",
                "title": "Disponibilidade híbrida DB + [API₁ || API₂]",
                "desc": "Acompanhe a redução do bloco redundante em paralelo e o produto em série.",
                "kind": "1d",
                "codeLines": [
                    "p_falha_par = (1 - 0.95) * (1 - 0.95)",
                    "R_API = 1 - p_falha_par",
                    "R_total = 0.99 * R_API"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p_API": "0.95", "falha_1": "0.05", "p_falha_par": "0.0025"},
                        "note": "Cada API falha com 5%; sob independência, ambas falham juntas com 0.05² = 0.0025.",
                        "cells": [
                            {"idx": 0, "addr": "Falha||", "label": "0.05²", "val": "0.0025", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"R_API": "0.9975"},
                        "note": "Pelo complementar, pelo menos uma API opera com 1 - 0.0025 = 0.9975.",
                        "cells": [
                            {"idx": 0, "addr": "R_API", "label": "1 - 0.0025", "val": "0.9975", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"p_DB": "0.99", "R_total": "0.987525"},
                        "note": "Em série com o banco (0.99), a disponibilidade global é 0.99 × 0.9975 = 0.987525.",
                        "cells": [
                            {"idx": 0, "addr": "R_API", "label": "paralelo", "val": "0.9975", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "R_total", "label": "0.99×0.9975", "val": "0.987525", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-2-13",
        "num": "2.13",
        "title": "Partição do Espaço Amostral e Probabilidade Total",
        "pdfRef": "BM6 Cap. 5 (5.4, p. 116-120; PDF p. 133-137); Compl.: FM6 (Probabilidade)",
        "summary": r"Decomponha $\Omega$ em uma partição $\{B_1, \dots, B_k\}$ e calcule a probabilidade marginal de um efeito $A$ via Teorema da Probabilidade Total.",
        "conceptHtml": (
            r"<p>Uma família de eventos $\{B_1, B_2, \dots, B_k\}$ forma uma <strong>partição</strong> de $\Omega$ se satisfizer três condições:</p>"
            r"<ol>"
            r"<li>São dois a dois disjuntos: $B_i \cap B_j = \varnothing$ para $i \ne j$;</li>"
            r"<li>Cobrem todo o espaço amostral: $\bigcup_{i=1}^{k} B_i = \Omega$;</li>"
            r"<li>Cada parte tem probabilidade positiva: $P(B_i) > 0$ (logo $\sum_{i=1}^k P(B_i) = 1$).</li>"
            r"</ol>"
            r"<p>Qualquer evento $A \subseteq \Omega$ fica fatiado em pedaços disjuntos $A \cap B_i$. Aplicando o Axioma (A3) e a Regra do Produto, obtemos o <strong>Teorema da Probabilidade Total</strong> (BM6 Seção 5.4):</p>"
            r"$$P(A) = \sum_{i=1}^{k} P(A \cap B_i) = \sum_{i=1}^{k} P(A \mid B_i)\,P(B_i)$$"
            r"<p><strong>Intuição:</strong> $P(A)$ é uma <em>média ponderada</em> das taxas condicionais $P(A \mid B_i)$, usando os pesos das origens $P(B_i)$.</p>"
        ),
        "language": "math",
        "code": """Tráfego de uma aplicação distribuído em 3 zonas de nuvem (partição de Ω):
  B1 = US-East: P(B1) = 0.50  |  taxa de timeout P(T | B1) = 0.02
  B2 = EU-West: P(B2) = 0.30  |  taxa de timeout P(T | B2) = 0.03
  B3 = SA-East: P(B3) = 0.20  |  taxa de timeout P(T | B3) = 0.05
  (Checagem da partição: 0.50 + 0.30 + 0.20 = 1.00 ✓)

Teorema da Probabilidade Total — P(T):
  Parcela 1: P(T ∩ B1) = 0.50 × 0.02 = 0.010
  Parcela 2: P(T ∩ B2) = 0.30 × 0.03 = 0.009
  Parcela 3: P(T ∩ B3) = 0.20 × 0.05 = 0.010

  P(T) = 0.010 + 0.009 + 0.010 = 0.029 (2.9% de timeout global)""",
        "logicSteps": [
            r"Verifique primeiro se as causas $B_1, \dots, B_k$ são mutuamente excludentes e somam $100\%$ do espaço amostral.",
            r"Para cada causa $B_i$, multiplique a proporção da origem $P(B_i)$ pela taxa do efeito naquela origem $P(A \mid B_i)$.",
            r"Some todas as contribuições conjuntas $P(A \cap B_i)$ para obter a probabilidade total $P(A)$."
        ],
        "pitfall": (
            r"Fazer a média aritmética simples das taxas condicionais (ex.: $(0{,}02 + 0{,}03 + 0{,}05)/3 = 0{,}0333$) ignorando os pesos diferentes $P(B_i)$ de cada região."
        ),
        "memoryDiagram": {
            "caption": "Fatiamento do evento Timeout (T) pela partição das 3 zonas de nuvem.",
            "cells": [
                {"idx": 0, "addr": "T ∩ US-East", "val": "0.010", "tag": "0.50 × 0.02"},
                {"idx": 1, "addr": "T ∩ EU-West", "val": "0.009", "tag": "0.30 × 0.03"},
                {"idx": 2, "addr": "T ∩ SA-East", "val": "0.010", "tag": "0.20 × 0.05"},
                {"idx": 3, "addr": "Total P(T)", "val": "0.029 (2.9%)", "tag": "Soma das 3 parcelas"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-13",
                "tabLabel": "Probabilidade Total",
                "badge": "1D • Partição de Ω",
                "title": "Soma ponderada de P(Timeout) nas 3 zonas",
                "desc": "Acompanhe a acumulação das parcelas P(T ∩ Bᵢ) = P(Bᵢ)·P(T | Bᵢ).",
                "kind": "1d",
                "codeLines": [
                    "p1 = 0.50 * 0.02   // US-East",
                    "p2 = 0.30 * 0.03   // EU-West",
                    "p3 = 0.20 * 0.05   // SA-East",
                    "P_T = p1 + p2 + p3"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p1": "0.010", "acum": "0.010"},
                        "note": "US-East responde por 50% do tráfego e 2% de timeout -> contribui com 0.010.",
                        "cells": [
                            {"idx": 0, "addr": "B1", "label": "0.50×0.02", "val": "0.010", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p2": "0.009", "acum": "0.019"},
                        "note": "EU-West (30% × 3%) contribui com 0.009; acumulado = 0.019.",
                        "cells": [
                            {"idx": 0, "addr": "B1", "label": "p1", "val": "0.010", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "B2", "label": "0.30×0.03", "val": "0.009", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"p3": "0.010", "acum": "0.029"},
                        "note": "SA-East (20% × 5%) contribui com 0.010.",
                        "cells": [
                            {"idx": 0, "addr": "B3", "label": "0.20×0.05", "val": "0.010", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"P(T)": "0.029"},
                        "note": "Probabilidade Total P(T) = 0.010 + 0.009 + 0.010 = 0.029 (2.9%).",
                        "cells": [
                            {"idx": 0, "addr": "Total", "label": "P(T)", "val": "0.029", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-2-14",
        "num": "2.14",
        "title": "Teorema de Bayes (Inversão de Causas: Priori e Posteriori)",
        "pdfRef": "BM6 Cap. 5 (5.4-5.5, p. 116-121; PDF p. 133-138); Compl.: FM6 (Probabilidade)",
        "summary": r"Inverta o condicionamento de $P(A \mid B_i)$ para $P(B_i \mid A)$ utilizando o Teorema de Bayes para atualizar crenças à luz de uma nova evidência $A$.",
        "conceptHtml": (
            r"<p>Enquanto a Probabilidade Total vai das causas $B_i$ para o efeito $A$, o <strong>Teorema de Bayes</strong> (BM6 Seção 5.4) faz o caminho inverso: observado o efeito $A$ (com $P(A) > 0$), qual é a probabilidade de ele ter vindo da causa $B_i$?</p>"
            r"$$P(B_i \mid A) = \frac{P(A \cap B_i)}{P(A)} = \frac{P(A \mid B_i)\,P(B_i)}{\sum_{j=1}^{k} P(A \mid B_j)\,P(B_j)}$$"
            r"<p><strong>Terminologia Bayesiana:</strong></p>"
            r"<ul>"
            r"<li><strong>Priori $P(B_i)$:</strong> probabilidade inicial da causa antes de observar o dado;</li>"
            r"<li><strong>Verossimilhança $P(A \mid B_i)$:</strong> compatibilidade da evidência $A$ com a hipótese $B_i$;</li>"
            r"<li><strong>Evidência $P(A)$:</strong> fator normalizador calculado pela Probabilidade Total;</li>"
            r"<li><strong>Posteriori $P(B_i \mid A)$:</strong> probabilidade atualizada da causa após observar $A$.</li>"
            r"</ul>"
            r"<p><strong>Ponte com ADS:</strong> O Teorema de Bayes é o coração de sistemas de diagnóstico de falhas, classificação probabilística (Naive Bayes) e inferência estatística moderna (BM6 Seção 5.5 e Cap. 11).</p>"
        ),
        "language": "math",
        "code": """Continuação do cenário das 3 zonas (Timeout T observado):
  Prioris:    P(B1) = 0.50,  P(B2) = 0.30,  P(B3) = 0.20
  Parcelas:   P(T∩B1) = 0.010, P(T∩B2) = 0.009, P(T∩B3) = 0.010
  Evidência:  P(T) = 0.029

Problema inverso: Ocorreu um Timeout T! Qual P(SA-East | T) = P(B3 | T)?
  P(B3 | T) = P(T ∩ B3) / P(T)
            = 0.010 / 0.029
            = 10 / 29 ≈ 0.3448 (34.48%)

Todas as probabilidades a posteriori (somam 1.00):
  P(B1 | T) = 0.010 / 0.029 = 10/29 ≈ 0.3448
  P(B2 | T) = 0.009 / 0.029 =  9/29 ≈ 0.3103
  P(B3 | T) = 0.010 / 0.029 = 10/29 ≈ 0.3448
  (Note que SA-East subiu de 20% a priori para 34.48% a posteriori!)""",
        "logicSteps": [
            r"Monte primeiro a tabela com as colunas: $B_i$, priori $P(B_i)$, verossimilhança $P(A \mid B_i)$ e parcela conjunta $P(A \cap B_i) = P(B_i)P(A \mid B_i)$.",
            r"Some a última coluna para achar o denominador normalizador $P(A)$.",
            r"Divida a parcela desejada $P(A \cap B_i)$ por $P(A)$ e confira se todas as probabilidades a posteriori somam $1$."
        ],
        "pitfall": (
            r"Esquecer o peso da priori $P(B_i)$ e responder com a verossimilhança $P(A \mid B_i)$, ou dividir pela soma das verossimilhanças $\sum P(A \mid B_j)$ em vez de dividir por $P(A)$."
        ),
        "memoryDiagram": {
            "caption": "Tabela de Bayes: atualização da distribuição das zonas após observar Timeout (T).",
            "cells": [
                {"idx": 0, "addr": "US-East (B1)", "val": "0.50 → 0.3448", "tag": "0.010 / 0.029"},
                {"idx": 1, "addr": "EU-West (B2)", "val": "0.30 → 0.3103", "tag": "0.009 / 0.029"},
                {"idx": 2, "addr": "SA-East (B3)", "val": "0.20 → 0.3448", "tag": "0.010 / 0.029"},
                {"idx": 3, "addr": "Normalizador", "val": "P(T) = 0.029", "tag": "Soma das posteris = 1.00"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-14",
                "tabLabel": "Inversão de Bayes",
                "badge": "1D • Teorema de Bayes",
                "title": "Atualização Priori → Posteriori para SA-East",
                "desc": "Veja o salto de P(B3) = 0.20 para P(B3 | T) = 0.3448 após a evidência T.",
                "kind": "1d",
                "codeLines": [
                    "num = P(T | B3) * P(B3) = 0.05 * 0.20",
                    "den = P(T) = 0.010 + 0.009 + 0.010",
                    "P(B3 | T) = num / den"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"priori": "0.20", "verossim.": "0.05", "num": "0.010"},
                        "note": "Numerador: P(T ∩ B3) = 0.20 × 0.05 = 0.010.",
                        "cells": [
                            {"idx": 0, "addr": "Numerador", "label": "P(T∩B3)", "val": "0.010", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"den": "0.029"},
                        "note": "Denominador (evidência total P(T)) soma as três parcelas = 0.029.",
                        "cells": [
                            {"idx": 0, "addr": "Numerador", "label": "P(T∩B3)", "val": "0.010", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Evidência", "label": "P(T)", "val": "0.029", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"P(B3|T)": "0.3448"},
                        "note": "Posteriori P(B3 | T) = 0.010 / 0.029 ≈ 0.3448 (34.48%).",
                        "cells": [
                            {"idx": 0, "addr": "Priori", "label": "P(B3)", "val": "0.2000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Posteriori", "label": "P(B3|T)", "val": "0.3448", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-2-15",
        "num": "2.15",
        "title": "Aplicações em ADS: Filtro Anti-Spam Bayesiano e Falso Positivo",
        "pdfRef": "BM6 Cap. 5 (5.4-5.5, p. 116-121; PDF p. 133-138); Compl.: FM6 (Probabilidade)",
        "summary": r"Aplique Bayes ao classificador anti-spam ($P(S \mid W)$) e analise o paradoxo do falso positivo ($P(A \mid +)$) na falácia da taxa-base em IDS e alertas de segurança.",
        "conceptHtml": (
            r"<p>Em Ciência da Computação e Segurança de Sistemas, o Teorema de Bayes fundamenta duas aplicações centrais:</p>"
            r"<p><strong>1. Filtro Anti-Spam Bayesiano (Naive Bayes):</strong> Dada a palavra $W$ (ou vetor de palavras $W_1, \dots, W_m$ assumidas condicionalmente independentes dada a classe), calculamos a posteriori de o e-mail ser Spam ($S$) ou Legítimo ($H = S^c$):</p>"
            r"$$P(S \mid W) = \frac{P(W \mid S)\,P(S)}{P(W \mid S)\,P(S) + P(W \mid H)\,P(H)}$$"
            r"<p><strong>2. Paradoxo do Falso Positivo (Falácia da Taxa-Base):</strong> Quando uma ameaça real ($A$) é <em>rara</em> (priori $P(A)$ muito baixa, ex.: $0{,}5\%$), mesmo um detector com altíssima sensibilidade $P(+ \mid A)$ e baixa taxa de falso alarme $P(+ \mid A^c)$ pode gerar maioria de falsos positivos, pois o pequeno percentual de alarmes falsos incide sobre uma massa enorme de tráfego normal ($99{,}5\%$).</p>"
        ),
        "language": "math",
        "code": """Cenário 1 — Sistema de Detecção de Intrusão (IDS) com evento raro:
  Taxa-base (priori):       P(Ataque) = 0.005  |  P(Normal) = 0.995
  Sensibilidade (VP):       P(Alerta | Ataque) = 0.98
  Falso Positivo (FP):      P(Alerta | Normal) = 0.02

1. Probabilidade total de disparar Alerta:
   P(Alerta) = 0.005 × 0.98 + 0.995 × 0.02
             = 0.00490 + 0.01990 = 0.02480

2. Posteriori — Dado um Alerta, qual a chance de ser Ataque real?
   P(Ataque | Alerta) = 0.00490 / 0.02480 = 49 / 248 ≈ 0.1976 (19.76%)
   -> Mais de 80% dos alertas são falsos positivos!

Cenário 2 — Filtro Anti-Spam (palavra "GRATIS"):
  P(Spam) = 0.40,  P(GRATIS | Spam) = 0.70,  P(GRATIS | Legítimo) = 0.05
  P(Spam | GRATIS) = (0.40×0.70) / (0.40×0.70 + 0.60×0.05) = 0.28 / 0.31 ≈ 0.9032""",
        "logicSteps": [
            r"Distinga rigorosamente <strong>sensibilidade</strong> $P(\text{Alerta} \mid \text{Ataque})$ de <strong>valor preditivo positivo</strong> $P(\text{Ataque} \mid \text{Alerta})$.",
            r"Multiplique a priori pequena pela sensibilidade (verdadeiros positivos) e a priori complementar grande pela taxa de falso positivo (falsos alarmes).",
            r"Se $P(\text{Ataque} \mid \text{Alerta})$ ficar baixa pela raridade da ameaça, reduza o falso positivo $P(+ \mid A^c)$ ou exija dupla confirmação em estágios."
        ],
        "pitfall": (
            r"Concluir que 'como o IDS tem 98% de acerto e só 2% de erro, um alerta significa 98% de chance de invasão'. Isso ignora a taxa-base $P(\text{Ataque}) = 0{,}5\%$ e confunde $P(+ \mid A)$ com $P(A \mid +)$."
        ),
        "memoryDiagram": {
            "caption": "Decomposição de 10.000 sessões no IDS: 49 ataques detectados vs. 199 falsos positivos.",
            "cells": [
                {"idx": 0, "addr": "VP (Ataque∩+)", "val": "0.00490 (49)", "tag": "0.005 × 0.98"},
                {"idx": 1, "addr": "FP (Normal∩+)", "val": "0.01990 (199)", "tag": "0.995 × 0.02"},
                {"idx": 2, "addr": "Total Alertas", "val": "0.02480 (248)", "tag": "49 + 199"},
                {"idx": 3, "addr": "P(Ataque|+)", "val": "19.76%", "tag": "49 / 248 ≈ 0.1976"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-2-15",
                "tabLabel": "Paradoxo Falso Positivo",
                "badge": "1D • Bayes em ADS",
                "title": "Por que 98% de sensibilidade gera só 19.76% de precisão",
                "desc": "Acompanhe em 10.000 sessões a competição entre VP (49) e FP (199).",
                "kind": "1d",
                "codeLines": [
                    "VP = 0.005 * 0.98 = 0.0049",
                    "FP = 0.995 * 0.02 = 0.0199",
                    "P(Ataque | Alerta) = VP / (VP + FP)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"VP": "0.0049", "em_10k": "49 ataques"},
                        "note": "Dos 50 ataques em 10.000 sessões, o IDS detecta 49 (0.0049).",
                        "cells": [
                            {"idx": 0, "addr": "VP", "label": "0.005×0.98", "val": "0.0049", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"FP": "0.0199", "em_10k": "199 normais"},
                        "note": "Das 9.950 sessões normais, 2% disparam falso alarme: 199 casos (0.0199)!",
                        "cells": [
                            {"idx": 0, "addr": "VP", "label": "49 casos", "val": "0.0049", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "FP", "label": "199 casos", "val": "0.0199", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"P(Alerta)": "0.0248", "P(Ataque|Alerta)": "0.1976"},
                        "note": "49 / (49 + 199) = 49 / 248 ≈ 0.1976: a taxa-base baixa faz FP superar VP.",
                        "cells": [
                            {"idx": 0, "addr": "Precisão", "label": "49 / 248", "val": "0.1976 (19.8%)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQS_PE2 = [
    {
        "id": "pe-q2-01",
        "category": "pe-probabilidade",
        "subtopic": "2.1 Experimentos Aleatórios e Espaço Amostral",
        "level": "Básico",
        "title": "Cardinalidade do espaço amostral em transmissões binárias",
        "stem": "Um protocolo envia 4 pacotes independentes de confirmação, onde cada pacote resulta em Sucesso (S) ou Falha (F). Quantos pontos amostrais compõem o espaço amostral Ω das sequências ordenadas de resultados?",
        "code": "",
        "options": [
            "4 pontos amostrais",
            "8 pontos amostrais",
            "12 pontos amostrais",
            "16 pontos amostrais",
            "32 pontos amostrais"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: cada um dos 4 pacotes possui 2 resultados possíveis, logo |Ω| = 2·2·2·2 = 2⁴ = 16.",
        "steps": [
            "Cada posição da quádrupla (p₁, p₂, p₃, p₄) pertence ao conjunto {S, F} de tamanho 2.",
            "Pelo produto cartesiano, |Ω| = 2⁴ = 16 sequências distintas (de SSSS até FFFF)."
        ],
        "optionExplanations": [
            "Incorreta: 4 é o número de pacotes (etapas), não o tamanho de Ω.",
            "Incorreta: 8 corresponde a 2³ (apenas 3 pacotes).",
            "Incorreta: 12 não decorre de potências de 2.",
            "Correta: |Ω| = 2⁴ = 16 sequências possíveis.",
            "Incorreta: 32 corresponde a 2⁵ (5 pacotes)."
        ],
        "solutionCode": "|Ω| = 2⁴ = 16"
    },
    {
        "id": "pe-q2-02",
        "category": "pe-probabilidade",
        "subtopic": "2.1 Experimentos Aleatórios e Espaço Amostral",
        "level": "Intermediário",
        "title": "Classificação de espaços amostrais discretos vs. contínuos",
        "stem": "Em monitoramento de servidores web, considere dois experimentos: (I) contar o número de requisições até ocorrer o primeiro erro HTTP 500; (II) medir a latência exata T (em milissegundos) de uma consulta SQL. Como são classificados Ω₁ e Ω₂, respectivamente?",
        "code": "",
        "options": [
            "Ω₁ é discreto finito e Ω₂ é discreto infinito enumerável.",
            "Ω₁ é discreto infinito enumerável e Ω₂ é contínuo.",
            "Ambos são espaços amostrais discretos finitos.",
            "Ω₁ é contínuo e Ω₂ é discreto infinito enumerável.",
            "Ambos são espaços amostrais contínuos."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: a contagem de tentativas até o 1º erro forma Ω₁ = {1, 2, 3, ...} (enumerável), enquanto a latência T ≥ 0 forma o intervalo contínuo [0, +∞).",
        "steps": [
            "Em (I), o erro pode ocorrer na 1ª, 2ª, 3ª... requisição sem cota superior rígida, logo Ω₁ = ℕ* (discreto infinito enumerável).",
            "Em (II), a latência varia continuamente nos reais não negativos: Ω₂ = [0, +∞) (contínuo)."
        ],
        "optionExplanations": [
            "Incorreta: Ω₁ não tem limite máximo finito conhecido e Ω₂ abrange valores reais contínuos.",
            "Correta: Ω₁ = {1, 2, 3, ...} é discreto infinito enumerável e Ω₂ = [0, +∞) é contínuo.",
            "Incorreta: nenhum dos dois possui cardinalidade finita.",
            "Incorreta: as classificações estão invertidas.",
            "Incorreta: contagem inteira de tentativas é discreta, não contínua."
        ],
        "solutionCode": "Ω₁ = {1, 2, 3, ...} (enumerável); Ω₂ = [0, +∞) (contínuo)"
    },
    {
        "id": "pe-q2-03",
        "category": "pe-probabilidade",
        "subtopic": "2.2 Eventos e Operações de Conjuntos",
        "level": "Básico",
        "title": "Leis de De Morgan em filtros de log",
        "stem": "Em uma auditoria de segurança, seja A o evento 'o pacote veio de IP externo' e B o evento 'o pacote usa porta não padrão'. Qual expressão de conjuntos representa o evento 'o pacote NÃO veio de IP externo E NÃO usa porta não padrão'?",
        "code": "",
        "options": [
            "(A ∩ B)ᶜ",
            "Aᶜ ∪ Bᶜ",
            "(A ∪ B)ᶜ",
            "A ∩ Bᶜ",
            "(A - B)ᶜ"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: pela Lei de De Morgan, 'não A e não B' é Aᶜ ∩ Bᶜ = (A ∪ B)ᶜ.",
        "steps": [
            "Traduzindo literalmente: 'não A' é Aᶜ e 'não B' é Bᶜ; o conectivo 'E' corresponde à interseção Aᶜ ∩ Bᶜ.",
            "Pela 1ª Lei de De Morgan, Aᶜ ∩ Bᶜ = (A ∪ B)ᶜ."
        ],
        "optionExplanations": [
            "Incorreta: (A ∩ B)ᶜ = Aᶜ ∪ Bᶜ significa 'não ocorrem ambos simultaneamente'.",
            "Incorreta: Aᶜ ∪ Bᶜ equivale a 'não A OU não B'.",
            "Correta: (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ expressa exatamente 'nem A nem B'.",
            "Incorreta: A ∩ Bᶜ representa 'ocorre A, mas não ocorre B'.",
            "Incorreta: (A - B)ᶜ = Aᶜ ∪ B não equivale a Aᶜ ∩ Bᶜ."
        ],
        "solutionCode": "Aᶜ ∩ Bᶜ = (A ∪ B)ᶜ"
    },
    {
        "id": "pe-q2-04",
        "category": "pe-probabilidade",
        "subtopic": "2.2 Eventos e Operações de Conjuntos",
        "level": "Intermediário",
        "title": "Representação de 'exatamente um' entre dois eventos",
        "stem": "Considere dois alertas independentes de sistema: A (CPU > 90%) e B (Memória > 90%). Qual expressão descreve o evento 'exatamente um dos dois alertas disparou'?",
        "code": "",
        "options": [
            "A ∪ B",
            "A ∩ B",
            "(A ∩ Bᶜ) ∪ (Aᶜ ∩ B)",
            "(A ∪ B) ∪ (A ∩ B)",
            "Aᶜ ∩ Bᶜ"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: ocorrer exatamente um significa ocorrer só A (A ∩ Bᶜ) OU ocorrer só B (Aᶜ ∩ B), o equivalente à diferença simétrica A Δ B.",
        "steps": [
            "'Só A' é A ∩ Bᶜ; 'só B' é Aᶜ ∩ B.",
            "Como os dois casos são disjuntos, sua união (A ∩ Bᶜ) ∪ (Aᶜ ∩ B) exclui tanto A ∩ B quanto (A ∪ B)ᶜ."
        ],
        "optionExplanations": [
            "Incorreta: A ∪ B inclui também A ∩ B ('pelo menos um').",
            "Incorreta: A ∩ B exige que ambos disparem.",
            "Correta: corresponde à união disjunta de 'somente A' com 'somente B'.",
            "Incorreta: é equivalente ao próprio A ∪ B.",
            "Incorreta: Aᶜ ∩ Bᶜ significa que nenhum alerta disparou."
        ],
        "solutionCode": "A Δ B = (A ∩ Bᶜ) ∪ (Aᶜ ∩ B)"
    },
    {
        "id": "pe-q2-05",
        "category": "pe-probabilidade",
        "subtopic": "2.3 Definições e Axiomas de Kolmogorov",
        "level": "Básico",
        "title": "Verificação dos axiomas de Kolmogorov em atribuição de pesos",
        "stem": "Seja Ω = {e₁, e₂, e₃, e₄} o espaço amostral de status de uma requisição. Qual das seguintes atribuições de probabilidade viola os axiomas de Kolmogorov?",
        "code": "",
        "options": [
            "P(e₁) = 0,25; P(e₂) = 0,25; P(e₃) = 0,25; P(e₄) = 0,25",
            "P(e₁) = 0,00; P(e₂) = 0,50; P(e₃) = 0,30; P(e₄) = 0,20",
            "P(e₁) = 0,10; P(e₂) = 0,20; P(e₃) = 0,30; P(e₄) = 0,40",
            "P(e₁) = 1,00; P(e₂) = 0,00; P(e₃) = 0,00; P(e₄) = 0,00",
            "P(e₁) = 0,40; P(e₂) = 0,50; P(e₃) = 0,20; P(e₄) = -0,10"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: P(e₄) = -0,10 viola o Axioma (A1) da não-negatividade (P(A) ≥ 0), mesmo que a soma dê 1,00.",
        "steps": [
            "Os axiomas exigem P(eᵢ) ≥ 0 para todo i e ∑ P(eᵢ) = 1.",
            "Na alternativa E, P(e₄) = -0,10 < 0, o que é impossível."
        ],
        "optionExplanations": [
            "Incorreta: todos ≥ 0 e soma = 1,00 (modelo clássico equiprovável válido).",
            "Incorreta: probabilidade zero é permitida (A1 exige ≥ 0) e a soma é 1,00.",
            "Incorreta: todos não negativos com soma 0,1+0,2+0,3+0,4 = 1,00.",
            "Incorreta: evento certo em e₁ com os demais nulos é distribuição válida.",
            "Correta: viola o Axioma A1 porque P(e₄) = -0,10 é negativa."
        ],
        "solutionCode": "Axioma A1: P(A) ≥ 0 para todo A ⊆ Ω"
    },
    {
        "id": "pe-q2-06",
        "category": "pe-probabilidade",
        "subtopic": "2.3 Definições: Clássica, Frequentista e Subjetiva",
        "level": "Intermediário",
        "title": "Escolha da abordagem adequada em dados de produção",
        "stem": "Uma equipe de SRE precisa estimar a probabilidade de um disco SSD falhar antes de 2 anos de uso contínuo, analisando um histórico de 50.000 unidades idênticas em operação. Como os estados 'falha' e 'não falha' não são simétricos, qual abordagem fundamenta essa estimativa?",
        "code": "",
        "options": [
            "Definição clássica de Laplace (1/2 por haver dois resultados).",
            "Definição frequentista, baseada na frequência relativa observada em grande número de repetições.",
            "Princípio da Casa dos Pombos.",
            "Permutação circular dos discos defeituosos.",
            "Regra de Bayes sem qualquer dado empírico."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: sem equiprobabilidade, estima-se P(A) pela frequência relativa n_A / n em um grande conjunto de observações (definição frequentista, BM6 5.1).",
        "steps": [
            "A definição clássica exige resultados igualmente prováveis, o que é falso para falha vs. não falha de SSD.",
            "A definição frequentista usa a estabilidade da frequência relativa f_n = n_A / n para n grande (50.000 unidades)."
        ],
        "optionExplanations": [
            "Incorreta: os dois resultados não são equiprováveis.",
            "Correta: a frequência relativa em larga amostra estima a probabilidade empírica.",
            "Incorreta: o princípio de contagem não estima taxas empíricas de falha.",
            "Incorreta: permutação circular é fórmula de ordenação.",
            "Incorreta: aqui temos dados empíricos diretos de frequência."
        ],
        "solutionCode": "P(Falha) ≈ n_falhas / 50000"
    },
    {
        "id": "pe-q2-07",
        "category": "pe-probabilidade",
        "subtopic": "2.4 Propriedades e Regra da Adição",
        "level": "Básico",
        "title": "Regra da adição e evento complementar",
        "stem": "Em um balanceador de carga, P(A) = 0,40 é a probabilidade de pico de CPU, P(B) = 0,30 é a de pico de disco e P(A ∩ B) = 0,12 é a de ambos ocorrerem juntos. Qual é a probabilidade de NÃO ocorrer nenhum dos dois picos?",
        "code": "",
        "options": [
            "0,30",
            "0,42",
            "0,58",
            "0,70",
            "0,88"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: P(A ∪ B) = 0,40 + 0,30 - 0,12 = 0,58; logo P(Aᶜ ∩ Bᶜ) = 1 - 0,58 = 0,42.",
        "steps": [
            "Pelo Princípio da Inclusão-Exclusão: P(A ∪ B) = 0,40 + 0,30 - 0,12 = 0,58.",
            "Pela Lei de De Morgan e complementar: P(Aᶜ ∩ Bᶜ) = 1 - P(A ∪ B) = 1 - 0,58 = 0,42."
        ],
        "optionExplanations": [
            "Incorreta: 0,30 seria 1 - (0,40 + 0,30) esquecendo de somar P(A ∩ B).",
            "Correta: 1 - (0,40 + 0,30 - 0,12) = 1 - 0,58 = 0,42.",
            "Incorreta: 0,58 é P(A ∪ B) (pelo menos um pico), não 'nenhum pico'.",
            "Incorreta: 0,70 é P(A) + P(B) bruto.",
            "Incorreta: 0,88 é 1 - P(A ∩ B) (nem todos os picos simultâneos)."
        ],
        "solutionCode": "P(Aᶜ∩Bᶜ) = 1 - (0.40 + 0.30 - 0.12) = 0.42"
    },
    {
        "id": "pe-q2-08",
        "category": "pe-probabilidade",
        "subtopic": "2.4 Propriedades dos Axiomas e Regra da Adição",
        "level": "Avançado",
        "title": "Cotas mínimas e máximas de P(A ∩ B)",
        "stem": "Se P(A) = 0,75 e P(B) = 0,60 em um mesmo espaço amostral Ω, qual é o menor valor possível para P(A ∩ B)?",
        "code": "",
        "options": [
            "0,00",
            "0,15",
            "0,35",
            "0,45",
            "0,60"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: como P(A ∪ B) ≤ 1, temos P(A ∩ B) = P(A) + P(B) - P(A ∪ B) ≥ 0,75 + 0,60 - 1 = 0,35 (desigualdade de Bonferroni).",
        "steps": [
            "Pela regra da adição, P(A ∩ B) = P(A) + P(B) - P(A ∪ B) = 1,35 - P(A ∪ B).",
            "Como P(A ∪ B) ≤ 1 (Axioma A2 e monotonicidade), o mínimo ocorre quando P(A ∪ B) = 1: P(A ∩ B) ≥ 1,35 - 1 = 0,35."
        ],
        "optionExplanations": [
            "Incorreta: A e B não podem ser disjuntos pois 0,75 + 0,60 = 1,35 > 1.",
            "Incorreta: 0,15 é P(A) - P(B), não o limite inferior da interseção.",
            "Correta: P(A ∩ B) ≥ P(A) + P(B) - 1 = 0,35.",
            "Incorreta: 0,45 = 0,75 · 0,60 é o valor sob independência, não o mínimo geral.",
            "Incorreta: 0,60 = min(P(A), P(B)) é o valor MÁXIMO possível de P(A ∩ B)."
        ],
        "solutionCode": "max(0, 0.75 + 0.60 - 1) = 0.35"
    },
    {
        "id": "pe-q2-09",
        "category": "pe-probabilidade",
        "subtopic": "2.5 Princípio Fundamental da Contagem e Fatorial",
        "level": "Básico",
        "title": "Contagem de identificadores alfanuméricos com restrição",
        "stem": "Um sistema gera códigos de 4 caracteres no formato LL-DD, sendo 2 letras distintas dentre {A, B, C, D, E} seguidas de 2 dígitos ímpares (1, 3, 5, 7, 9) podendo repetir dígitos. Quantos códigos distintos podem ser formados?",
        "code": "",
        "options": [
            "400",
            "500",
            "625",
            "250",
            "120"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: 5 × 4 = 20 pares de letras distintas e 5 × 5 = 25 pares de dígitos ímpares (com repetição), totalizando 20 × 25 = 500.",
        "steps": [
            "Letras (sem repetição em 5 opções): 5 × 4 = 20.",
            "Dígitos ímpares {1, 3, 5, 7, 9} (com repetição): 5 × 5 = 25.",
            "Pelo PFC: 20 × 25 = 500 códigos."
        ],
        "optionExplanations": [
            "Incorreta: 400 seria 5·4·5·4 (sem repetição nos dígitos também).",
            "Correta: 5 × 4 × 5 × 5 = 500.",
            "Incorreta: 625 seria 5⁴ (permitindo repetir letras).",
            "Incorreta: 250 divide indevidamente por 2.",
            "Incorreta: 120 é 5!."
        ],
        "solutionCode": "5 * 4 * 5 * 5 = 500"
    },
    {
        "id": "pe-q2-10",
        "category": "pe-probabilidade",
        "subtopic": "2.5 Princípio Fundamental da Contagem e Fatorial",
        "level": "Intermediário",
        "title": "Total de subconjuntos de feature flags",
        "stem": "Uma aplicação possui 6 feature flags independentes (cada uma pode estar ativada ou desativada), mas a configuração em que TODAS estão desativadas simultaneamente é proibida. Quantas configurações válidas existem?",
        "code": "",
        "options": [
            "32",
            "36",
            "720",
            "64",
            "63"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: pelo PFC há 2⁶ = 64 combinações totais; removendo a única configuração 'todas desativadas', restam 64 - 1 = 63.",
        "steps": [
            "Cada uma das 6 flags tem 2 estados (ON/OFF): 2⁶ = 64 configurações totais.",
            "Excluindo o subconjunto vazio (todas OFF), temos 64 - 1 = 63."
        ],
        "optionExplanations": [
            "Incorreta: 32 = 2⁵ corresponde a 5 flags.",
            "Incorreta: 36 = 6² não conta estados binários.",
            "Incorreta: 720 = 6! conta permutações de ordem, não escolhas binárias.",
            "Incorreta: 64 inclui a configuração proibida (todas OFF).",
            "Correta: 2⁶ - 1 = 64 - 1 = 63."
        ],
        "solutionCode": "2⁶ - 1 = 63"
    },
    {
        "id": "pe-q2-11",
        "category": "pe-probabilidade",
        "subtopic": "2.6 Permutações",
        "level": "Básico",
        "title": "Permutação com elementos repetidos",
        "stem": "Quantos anagramas distintos podem ser formados utilizando todas as letras da palavra BANANA?",
        "code": "",
        "options": [
            "60",
            "120",
            "180",
            "360",
            "720"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: BANANA tem 6 letras com 3 'A' e 2 'N', logo P₆^(3,2) = 6! / (3! · 2!) = 720 / (6 · 2) = 60.",
        "steps": [
            "Comprimento n = 6; multiplicidades: A = 3, N = 2, B = 1.",
            "Fórmula da permutação com repetição: 6! / (3! · 2! · 1!) = 720 / 12 = 60."
        ],
        "optionExplanations": [
            "Correta: 720 / (6 · 2) = 60 anagramas distintos.",
            "Incorreta: 120 = 6! / 3! esquece de dividir por 2! dos dois 'N'.",
            "Incorreta: 180 = 720 / 4 resulta de dividir por 2·2 em vez de 3!·2!.",
            "Incorreta: 360 = 6! / 2! divide apenas pela repetição do 'N'.",
            "Incorreta: 720 = 6! trata todas as 6 letras como distintas."
        ],
        "solutionCode": "6! / (3! * 2!) = 60"
    },
    {
        "id": "pe-q2-12",
        "category": "pe-probabilidade",
        "subtopic": "2.6 Permutações",
        "level": "Intermediário",
        "title": "Permutação circular e bloco contíguo em topologia em anel",
        "stem": "Cinco roteadores (R₁, R₂, R₃, R₄, R₅) serão interligados em uma topologia física em anel (permutação circular). Se R₁ e R₂ devem obrigatoriamente ficar adjacentes no anel, de quantas maneiras distintas o anel pode ser montado?",
        "code": "",
        "options": [
            "6",
            "12",
            "24",
            "48",
            "120"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: aglutinando [R₁, R₂] em 1 bloco, temos 4 itens em anel -> (4-1)! = 3! = 6; multiplicando por 2! = 2 ordens internas de R₁ e R₂, resulta 6 × 2 = 12.",
        "steps": [
            "Considere [R₁, R₂] como um único nó junto a R₃, R₄, R₅: são 4 nós em círculo.",
            "Permutação circular de 4 nós: (4 - 1)! = 3! = 6.",
            "Troca interna entre R₁ e R₂ dentro do bloco: 2! = 2. Total = 6 × 2 = 12."
        ],
        "optionExplanations": [
            "Incorreta: 6 esquece que R₁ e R₂ podem permutar entre si (R₁R₂ ou R₂R₁).",
            "Correta: (4 - 1)! × 2! = 6 × 2 = 12 disposições circulares.",
            "Incorreta: 24 = (5 - 1)! é o total do anel sem a restrição de adjacência.",
            "Incorreta: 48 = 4! × 2! é a contagem em fila linear, não circular.",
            "Incorreta: 120 = 5! é permutação linear irrestrita."
        ],
        "solutionCode": "(4 - 1)! * 2! = 12"
    },
    {
        "id": "pe-q2-13",
        "category": "pe-probabilidade",
        "subtopic": "2.7 Arranjos vs. Combinações",
        "level": "Básico",
        "title": "Distinção entre Arranjo e Combinação",
        "stem": "Em uma equipe de 10 desenvolvedores, deseja-se: (I) escolher 3 para formar um comitê de revisão de código sem hierarquia; (II) escolher 3 para ocupar os cargos distintos de Tech Lead, Revisor e QA. As contagens corretas para (I) e (II) são, respectivamente:",
        "code": "",
        "options": [
            "120 e 720",
            "720 e 120",
            "120 e 120",
            "720 e 720",
            "30 e 1000"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: em (I) a ordem não importa -> C(10,3) = 120; em (II) os cargos são distintos (ordem importa) -> A(10,3) = 10·9·8 = 720.",
        "steps": [
            "(I) Comitê sem hierarquia é subconjunto: C(10, 3) = (10 × 9 × 8) / (3 × 2 × 1) = 120.",
            "(II) Cargos distintos distinguem a ordem: A(10, 3) = 10 × 9 × 8 = 720."
        ],
        "optionExplanations": [
            "Correta: C(10,3) = 120 para o comitê e A(10,3) = 720 para os cargos.",
            "Incorreta: inverteu Combinação com Arranjo.",
            "Incorreta: ignorou que cargos distintos diferenciam quem ocupa cada papel.",
            "Incorreta: contou ordem mesmo no comitê sem hierarquia.",
            "Incorreta: 30 = 10·3 e 1000 = 10³ são fórmulas inválidas aqui."
        ],
        "solutionCode": "C(10,3) = 120; A(10,3) = 720"
    },
    {
        "id": "pe-q2-14",
        "category": "pe-probabilidade",
        "subtopic": "2.7 Arranjos vs. Combinações",
        "level": "Intermediário",
        "title": "Produto de combinações na formação de squad",
        "stem": "Um projeto precisa formar um squad composto por 2 engenheiros de backend e 2 de frontend, escolhidos dentre 5 candidatos de backend e 4 de frontend. Quantas equipes distintas podem ser formadas?",
        "code": "",
        "options": [
            "16",
            "40",
            "60",
            "120",
            "240"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: C(5,2) = 10 escolhas para backend e C(4,2) = 6 para frontend; pelo PFC, 10 × 6 = 60 squads.",
        "steps": [
            "Backend: C(5, 2) = (5 × 4) / 2 = 10.",
            "Frontend: C(4, 2) = (4 × 3) / 2 = 6.",
            "Pelo PFC: 10 × 6 = 60 equipes."
        ],
        "optionExplanations": [
            "Incorreta: 16 = 10 + 6 somou em vez de multiplicar as etapas independentes.",
            "Incorreta: 40 não corresponde ao produto de C(5,2) e C(4,2).",
            "Correta: C(5,2) · C(4,2) = 10 × 6 = 60.",
            "Incorreta: 120 seria 20 × 6 (usando Arranjo no backend).",
            "Incorreta: 240 = A(5,2) × A(4,2) = 20 × 12 considera ordem nos dois grupos."
        ],
        "solutionCode": "C(5,2) * C(4,2) = 10 * 6 = 60"
    },
    {
        "id": "pe-q2-15",
        "category": "pe-probabilidade",
        "subtopic": "2.8 Espaços Equiprováveis com Combinatória",
        "level": "Intermediário",
        "title": "Probabilidade em seleção sem reposição",
        "stem": "Um diretório contém 8 arquivos de backup, dos quais 3 estão corrompidos e 5 estão íntegros. Selecionando-se 3 arquivos aleatoriamente sem reposição, qual é a probabilidade de que EXATAMENTE 1 esteja corrompido?",
        "code": "",
        "options": [
            "15 / 56",
            "45 / 56",
            "10 / 56",
            "30 / 56",
            "3 / 8"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: n(Ω) = C(8,3) = 56; casos favoráveis = C(3,1)·C(5,2) = 3 × 10 = 30; P = 30/56 = 15/28 ≈ 0,5357.",
        "steps": [
            "Total de trios equiprováveis: C(8, 3) = (8 × 7 × 6) / 6 = 56.",
            "Escolher 1 corrompido dentre 3 e 2 íntegros dentre 5: C(3, 1) × C(5, 2) = 3 × 10 = 30.",
            "Probabilidade: 30 / 56 (≈ 0,5357)."
        ],
        "optionExplanations": [
            "Incorreta: 15/56 = C(3,2)·C(5,1)/56 corresponde a exatamente 2 corrompidos.",
            "Incorreta: 45/56 inclui mais casos do que o pedido.",
            "Incorreta: 10/56 = C(5,3)/56 corresponde a 0 corrompidos.",
            "Correta: C(3,1)·C(5,2) / C(8,3) = 30 / 56 (ou 15/28).",
            "Incorreta: 3/8 seria a probabilidade para apenas 1 arquivo sorteado."
        ],
        "solutionCode": "C(3,1) * C(5,2) / C(8,3) = 30 / 56"
    },
    {
        "id": "pe-q2-16",
        "category": "pe-probabilidade",
        "subtopic": "2.8 Espaços Equiprováveis com Combinatória",
        "level": "Avançado",
        "title": "Regra do complementar em amostragem combinatória",
        "stem": "Em um lote de 12 módulos de memória RAM, 4 apresentam defeito latente e 8 estão perfeitos. Ao testar 3 módulos escolhidos ao acaso sem reposição, qual é a probabilidade de encontrar PELO MENOS 1 defeituoso?",
        "code": "",
        "options": [
            "14 / 55",
            "28 / 55",
            "41 / 55",
            "4 / 12",
            "51 / 55"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: C(12,3) = 220 e C(8,3) = 56; P(0 defeitos) = 56/220 = 14/55; logo P(≥ 1 defeito) = 1 - 14/55 = 41/55 ≈ 0,7455.",
        "steps": [
            "Espaço amostral: C(12, 3) = (12 × 11 × 10) / 6 = 220.",
            "Evento complementar (0 defeituosos = 3 dentre os 8 bons): C(8, 3) = (8 × 7 × 6) / 6 = 56.",
            "P(≥ 1) = 1 - 56/220 = 164/220 = 41/55."
        ],
        "optionExplanations": [
            "Incorreta: 14/55 = 56/220 é a probabilidade de NENHUM módulo defeituoso.",
            "Incorreta: 28/55 = 112/220 corresponde a exatamente 1 defeituoso (C(4,1)·C(8,2)/220).",
            "Correta: 1 - C(8,3)/C(12,3) = 1 - 14/55 = 41/55.",
            "Incorreta: 4/12 é a proporção de defeito para 1 único módulo.",
            "Incorreta: 51/55 não corresponde à contagem de trios."
        ],
        "solutionCode": "1 - C(8,3)/C(12,3) = 41/55"
    },
    {
        "id": "pe-q2-17",
        "category": "pe-probabilidade",
        "subtopic": "2.9 Probabilidade Condicional",
        "level": "Básico",
        "title": "Probabilidade condicional em tabela de contingência",
        "stem": "Foram auditados 100 commits: 60 passaram nos testes na 1ª tentativa (36 com revisão prévia e 24 sem revisão) e 40 falharam na 1ª tentativa (14 com revisão prévia e 26 sem revisão). Dado que um commit teve revisão prévia, qual a probabilidade de ter passado na 1ª tentativa?",
        "code": "                Passou   Falhou   Total\nCom revisão       36       14       50\nSem revisão       24       26       50\nTotal             60       40      100",
        "options": [
            "0,36",
            "0,60",
            "0,72",
            "0,50",
            "0,28"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: o total com revisão é n(B) = 36 + 14 = 50; logo P(Passou | Com revisão) = 36 / 50 = 0,72.",
        "steps": [
            "O condicionante 'Com revisão' reduz o denominador para 36 + 14 = 50 commits.",
            "Desses 50, 36 passaram: P(Passou | Com revisão) = 36 / 50 = 0,72."
        ],
        "optionExplanations": [
            "Incorreta: 0,36 = 36/100 é a probabilidade conjunta P(Passou ∩ Com revisão).",
            "Incorreta: 0,60 = 36/60 é a condicional invertida P(Com revisão | Passou).",
            "Correta: P(Passou | Com revisão) = 36 / 50 = 0,72.",
            "Incorreta: 0,50 = 50/100 é a probabilidade marginal P(Com revisão).",
            "Incorreta: 0,28 = 14/50 é P(Falhou | Com revisão)."
        ],
        "solutionCode": "36 / (36 + 14) = 0.72"
    },
    {
        "id": "pe-q2-18",
        "category": "pe-probabilidade",
        "subtopic": "2.9 Probabilidade Condicional",
        "level": "Intermediário",
        "title": "Condicional obtida a partir de P(A), P(B) e P(A ∪ B)",
        "stem": "Para dois eventos A e B sabe-se que P(A) = 0,50, P(B) = 0,40 e P(A ∪ B) = 0,70. Quanto vale P(A | B)?",
        "code": "",
        "options": [
            "0,20",
            "0,40",
            "0,50",
            "0,75",
            "0,80"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: P(A ∩ B) = 0,50 + 0,40 - 0,70 = 0,20; portanto P(A | B) = 0,20 / 0,40 = 0,50.",
        "steps": [
            "Use a regra da adição para achar a interseção: P(A ∩ B) = 0,50 + 0,40 - 0,70 = 0,20.",
            "Divida por P(B): P(A | B) = 0,20 / 0,40 = 0,50 (note que, como P(A|B) = P(A), A e B são independentes)."
        ],
        "optionExplanations": [
            "Incorreta: 0,20 é P(A ∩ B), ainda falta dividir por P(B).",
            "Incorreta: 0,40 = 0,20 / 0,50 corresponde a P(B | A), não P(A | B).",
            "Correta: P(A | B) = 0,20 / 0,40 = 0,50.",
            "Incorreta: 0,75 não decorre dos dados.",
            "Incorreta: 0,80 não decorre dos dados."
        ],
        "solutionCode": "P(A∩B) = 0.20; P(A|B) = 0.20 / 0.40 = 0.50"
    },
    {
        "id": "pe-q2-19",
        "category": "pe-probabilidade",
        "subtopic": "2.10 Regra do Produto e Árvores",
        "level": "Básico",
        "title": "Regra do produto em sorteio sequencial sem reposição",
        "stem": "Uma caixa contém 7 cabos Cat6 funcionais e 3 cabos defeituosos. Retiram-se 2 cabos em sequência, sem reposição. Qual é a probabilidade de que AMBOS sejam defeituosos?",
        "code": "",
        "options": [
            "1 / 15",
            "9 / 100",
            "7 / 15",
            "3 / 10",
            "1 / 10"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: pela regra do produto, P(D₁ ∩ D₂) = P(D₁) · P(D₂ | D₁) = (3/10) · (2/9) = 6/90 = 1/15.",
        "steps": [
            "1ª retirada: 3 defeituosos em 10 -> P(D₁) = 3/10.",
            "2ª retirada (sem reposição): restam 2 defeituosos em 9 -> P(D₂ | D₁) = 2/9.",
            "Produto: (3/10) × (2/9) = 6/90 = 1/15."
        ],
        "optionExplanations": [
            "Correta: (3/10) × (2/9) = 6/90 = 1/15.",
            "Incorreta: 9/100 = (3/10)² assume reposição do cabo.",
            "Incorreta: 7/15 = (7/10)·(6/9) é a probabilidade de ambos serem funcionais.",
            "Incorreta: 3/10 é apenas a probabilidade do 1º cabo ser defeituoso.",
            "Incorreta: 1/10 = (3/10)·(3/9) esqueceu de diminuir o numerador de defeituosos."
        ],
        "solutionCode": "(3/10) * (2/9) = 1/15"
    },
    {
        "id": "pe-q2-20",
        "category": "pe-probabilidade",
        "subtopic": "2.10 Regra do Produto e Árvores",
        "level": "Intermediário",
        "title": "Árvore de probabilidade em pipeline de build e deploy",
        "stem": "Em um pipeline de CI/CD, a etapa de Build passa com probabilidade 0,90. Quando o Build passa, os Testes de Integração passam com 0,80. Quando os Testes passam, o Deploy conclui sem rollback com 0,95. Qual a probabilidade de um commit concluir todo o pipeline sem rollback?",
        "code": "",
        "options": [
            "0,950",
            "0,720",
            "0,883",
            "0,684",
            "0,855"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: pela regra da cadeia na árvore, P(B ∩ T ∩ D) = 0,90 × 0,80 × 0,95 = 0,72 × 0,95 = 0,684.",
        "steps": [
            "Etapa 1 (Build): 0,90.",
            "Etapa 2 (Testes | Build): 0,80 -> produto parcial = 0,72.",
            "Etapa 3 (Deploy | Build ∩ Testes): 0,95 -> 0,72 × 0,95 = 0,684."
        ],
        "optionExplanations": [
            "Incorreta: 0,950 é apenas a probabilidade condicional da última etapa.",
            "Incorreta: 0,720 = 0,90 × 0,80 parou na etapa dos testes.",
            "Incorreta: 0,883 é a média aritmética das três probabilidades.",
            "Correta: 0,90 × 0,80 × 0,95 = 0,684 (68,4%).",
            "Incorreta: 0,855 = 0,90 × 0,95 ignorou a etapa de testes."
        ],
        "solutionCode": "0.90 * 0.80 * 0.95 = 0.684"
    },
    {
        "id": "pe-q2-21",
        "category": "pe-probabilidade",
        "subtopic": "2.11 Eventos Independentes",
        "level": "Básico",
        "title": "Probabilidade da união de eventos independentes",
        "stem": "Dois caches L1 e L2 falham de forma independente com probabilidades P(F₁) = 0,10 e P(F₂) = 0,20. Qual é a probabilidade de PELO MENOS UM dos caches falhar?",
        "code": "",
        "options": [
            "0,02",
            "0,28",
            "0,30",
            "0,72",
            "0,98"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: sob independência, P(F₁ ∩ F₂) = 0,10 × 0,20 = 0,02; logo P(F₁ ∪ F₂) = 0,10 + 0,20 - 0,02 = 0,28.",
        "steps": [
            "Como F₁ e F₂ são independentes, P(F₁ ∩ F₂) = 0,10 × 0,20 = 0,02.",
            "Pela regra da adição: P(F₁ ∪ F₂) = 0,10 + 0,20 - 0,02 = 0,28 (ou 1 - 0,90 × 0,80 = 0,28)."
        ],
        "optionExplanations": [
            "Incorreta: 0,02 é a probabilidade de AMBOS falharem simultaneamente.",
            "Correta: 0,10 + 0,20 - 0,02 = 0,28.",
            "Incorreta: 0,30 esquece de subtrair a interseção P(F₁ ∩ F₂) = 0,02.",
            "Incorreta: 0,72 = 0,90 × 0,80 é a probabilidade de NENHUM falhar.",
            "Incorreta: 0,98 = 1 - 0,02 é a probabilidade de pelo menos um NÃO falhar."
        ],
        "solutionCode": "1 - (0.90 * 0.80) = 0.28"
    },
    {
        "id": "pe-q2-22",
        "category": "pe-probabilidade",
        "subtopic": "2.11 Independentes vs. Mutuamente Excludentes",
        "level": "Avançado",
        "title": "Relação entre exclusão mútua e dependência",
        "stem": "Sejam A e B dois eventos de um espaço amostral com P(A) = 0,25 e P(B) = 0,35. Se A e B são mutuamente excludentes (A ∩ B = ∅), qual afirmação é NECESSARIAMENTE verdadeira?",
        "code": "",
        "options": [
            "A e B também são independentes.",
            "P(A ∪ B) = 0,25 × 0,35 = 0,0875.",
            "A e B são eventos dependentes, pois P(A ∩ B) = 0 ≠ P(A) · P(B).",
            "P(A | B) = 0,25.",
            "P(Aᶜ ∩ Bᶜ) = 0,75 × 0,65."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: eventos disjuntos com probabilidades positivas têm P(A ∩ B) = 0, mas P(A)·P(B) = 0,0875 > 0, logo são dependentes (se B ocorre, P(A|B) = 0 ≠ 0,25).",
        "steps": [
            "Como A ∩ B = ∅, temos P(A ∩ B) = 0 e P(A | B) = 0.",
            "Porém P(A) · P(B) = 0,25 × 0,35 = 0,0875 ≠ 0 (e P(A | B) = 0 ≠ P(A)).",
            "Logo, exclusão mútua com probabilidades não nulas implica dependência."
        ],
        "optionExplanations": [
            "Incorreta: é a armadilha clássica — disjuntos com P > 0 nunca são independentes.",
            "Incorreta: para disjuntos, P(A ∪ B) = P(A) + P(B) = 0,60.",
            "Correta: P(A ∩ B) = 0 ≠ 0,0875 comprova dependência.",
            "Incorreta: como não podem ocorrer juntos, P(A | B) = 0.",
            "Incorreta: Aᶜ e Bᶜ também são dependentes; P(Aᶜ ∩ Bᶜ) = 1 - 0,60 = 0,40 ≠ 0,4875."
        ],
        "solutionCode": "P(A∩B)=0 != P(A)*P(B)=0.0875 => dependentes"
    },
    {
        "id": "pe-q2-23",
        "category": "pe-probabilidade",
        "subtopic": "2.12 Confiabilidade em Série e Paralelo",
        "level": "Intermediário",
        "title": "Disponibilidade de componentes em série vs. paralelo",
        "stem": "Dois nós de processamento independentes têm disponibilidade individual de 0,90 cada. Qual é a disponibilidade do subsistema se forem ligados (I) em SÉRIE e (II) em PARALELO, respectivamente?",
        "code": "",
        "options": [
            "0,81 e 0,99",
            "0,99 e 0,81",
            "0,90 e 0,95",
            "0,81 e 0,90",
            "0,80 e 1,00"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: em série R = 0,90 × 0,90 = 0,81; em paralelo R = 1 - (1 - 0,90)(1 - 0,90) = 1 - 0,01 = 0,99.",
        "steps": [
            "Série (ambos precisam funcionar): R_série = 0,90 × 0,90 = 0,81.",
            "Paralelo (basta pelo menos um funcionar): R_par = 1 - (0,10 × 0,10) = 1 - 0,01 = 0,99."
        ],
        "optionExplanations": [
            "Correta: 0,81 em série e 0,99 em paralelo.",
            "Incorreta: valores invertidos entre série e paralelo.",
            "Incorreta: a redundância não resulta na média nem mantém 0,90.",
            "Incorreta: paralelo de dois nós de 0,90 sobe para 0,99.",
            "Incorreta: probabilidade não pode ser obtida subtraindo/somando linearmente 0,10."
        ],
        "solutionCode": "Série = 0.9² = 0.81; Paralelo = 1 - 0.1² = 0.99"
    },
    {
        "id": "pe-q2-24",
        "category": "pe-probabilidade",
        "subtopic": "2.12 Independência Mútua e Confiabilidade",
        "level": "Avançado",
        "title": "Número mínimo de réplicas em paralelo para SLA 99,9%",
        "stem": "Um microsserviço roda em instâncias independentes em paralelo, cada uma com disponibilidade p = 0,90 (probabilidade de falha 0,10). Qual o número MÍNIMO de réplicas em paralelo necessário para que a disponibilidade do cluster seja pelo menos 0,999 (três noves)?",
        "code": "",
        "options": [
            "2 réplicas",
            "3 réplicas",
            "4 réplicas",
            "5 réplicas",
            "10 réplicas"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: queremos 1 - 0,10ⁿ ≥ 0,999 ⇔ 0,10ⁿ ≤ 0,001 ⇔ n ≥ 3 (para n=3, R = 1 - 0,001 = 0,999).",
        "steps": [
            "Para n réplicas em paralelo, a falha total ocorre apenas se todas as n falharem: P(falha) = 0,10ⁿ.",
            "Exigimos R = 1 - 0,10ⁿ ≥ 0,999 ⇒ 0,10ⁿ ≤ 0,001 = 10⁻³.",
            "Para n = 2: R = 0,99 (insuficiente). Para n = 3: R = 0,999 (atinge exatamente o SLA)."
        ],
        "optionExplanations": [
            "Incorreta: 2 réplicas dão 1 - 0,01 = 0,99 (< 0,999).",
            "Correta: 3 réplicas atingem exatamente 1 - 0,10³ = 0,999.",
            "Incorreta: 4 réplicas dão 0,9999, mas a questão pede o mínimo.",
            "Incorreta: 5 réplicas superam o mínimo necessário.",
            "Incorreta: 10 réplicas são desnecessárias para 3 noves."
        ],
        "solutionCode": "1 - 0.1^n >= 0.999 => n >= 3"
    },
    {
        "id": "pe-q2-25",
        "category": "pe-probabilidade",
        "subtopic": "2.13 Partição do Espaço Amostral",
        "level": "Básico",
        "title": "Requisitos de uma partição do espaço amostral",
        "stem": "Para aplicar o Teorema da Probabilidade Total usando eventos {B₁, B₂, B₃}, quais condições esses eventos DEVEM satisfazer em relação a Ω?",
        "code": "",
        "options": [
            "Serem independentes entre si e terem a mesma probabilidade P(B₁) = P(B₂) = P(B₃).",
            "Estarem contidos apenas dentro do evento A alvo.",
            "Terem interseção não vazia para permitir sobreposição de causas.",
            "Satisfazerem P(B₁) + P(B₂) + P(B₃) < 1.",
            "Serem mutuamente excludentes dois a dois, terem P(Bᵢ) > 0 e sua união ser igual a Ω."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: uma partição de Ω exige eventos disjuntos dois a dois (Bᵢ ∩ Bⱼ = ∅), exaustivos (∪ Bᵢ = Ω) e não nulos (P(Bᵢ) > 0).",
        "steps": [
            "Disjunção dois a dois evita dupla contagem de parcelas P(A ∩ Bᵢ).",
            "Exaustividade (união = Ω) garante que nenhum caso possível de A fique de fora."
        ],
        "optionExplanations": [
            "Incorreta: partições não precisam ser equiprováveis e, por serem disjuntas com P > 0, não são independentes.",
            "Incorreta: a partição cobre todo Ω, não apenas A.",
            "Incorreta: interseção não vazia causaria dupla contagem na soma.",
            "Incorreta: a soma das probabilidades de uma partição deve ser exatamente 1.",
            "Correta: definição exata de partição (BM6 Seção 5.4)."
        ],
        "solutionCode": "Bᵢ∩Bⱼ = ∅ (i≠j), ∪Bᵢ = Ω, P(Bᵢ) > 0"
    },
    {
        "id": "pe-q2-26",
        "category": "pe-probabilidade",
        "subtopic": "2.13 Teorema da Probabilidade Total",
        "level": "Intermediário",
        "title": "Probabilidade total de defeito em três fornecedores",
        "stem": "Uma montadora compra placas-mãe de três fornecedores: F₁ (50% do volume, 1% de defeito), F₂ (30% do volume, 2% de defeito) e F₃ (20% do volume, 5% de defeito). Selecionando-se uma placa aleatoriamente do estoque geral, qual a probabilidade de estar defeituosa?",
        "code": "",
        "options": [
            "0,021",
            "0,027",
            "0,080",
            "0,019",
            "0,030"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: P(D) = 0,50·0,01 + 0,30·0,02 + 0,20·0,05 = 0,005 + 0,006 + 0,010 = 0,021 (2,1%).",
        "steps": [
            "F₁: 0,50 × 0,01 = 0,005.",
            "F₂: 0,30 × 0,02 = 0,006.",
            "F₃: 0,20 × 0,05 = 0,010.",
            "P(D) = 0,005 + 0,006 + 0,010 = 0,021."
        ],
        "optionExplanations": [
            "Correta: média ponderada das taxas de defeito resulta em 0,021.",
            "Incorreta: 0,0267 = (0,01+0,02+0,05)/3 é média simples sem pesos.",
            "Incorreta: 0,080 é a soma simples das três taxas de defeito.",
            "Incorreta: erro aritmético na parcela de F₃.",
            "Incorreta: 0,030 não corresponde à soma ponderada."
        ],
        "solutionCode": "0.5*0.01 + 0.3*0.02 + 0.2*0.05 = 0.021"
    },
    {
        "id": "pe-q2-27",
        "category": "pe-probabilidade",
        "subtopic": "2.14 Teorema de Bayes",
        "level": "Intermediário",
        "title": "Inversão de causa pelo Teorema de Bayes",
        "stem": "No mesmo cenário dos três fornecedores (F₁: 50% com 1% defeito; F₂: 30% com 2% defeito; F₃: 20% com 5% defeito; P(D) = 0,021), uma placa foi sorteada e apresentou defeito. Qual a probabilidade a posteriori de ter sido fornecida por F₃?",
        "code": "",
        "options": [
            "0,0500",
            "0,2000",
            "0,2381",
            "0,4762",
            "0,6250"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: P(F₃ | D) = P(D ∩ F₃) / P(D) = (0,20 × 0,05) / 0,021 = 0,010 / 0,021 = 10/21 ≈ 0,4762.",
        "steps": [
            "Numerador (contribuição de F₃ nos defeitos): 0,20 × 0,05 = 0,010.",
            "Denominador (Probabilidade Total de defeito): 0,021.",
            "P(F₃ | D) = 0,010 / 0,021 = 10/21 ≈ 0,4762 (47,62%)."
        ],
        "optionExplanations": [
            "Incorreta: 0,05 é a verossimilhança P(D | F₃), não a posteriori P(F₃ | D).",
            "Incorreta: 0,20 é a priori P(F₃) antes de saber do defeito.",
            "Incorreta: 0,2381 = 0,005/0,021 é P(F₁ | D).",
            "Correta: P(F₃ | D) = 0,010 / 0,021 ≈ 0,4762.",
            "Incorreta: 0,625 = 0,05 / 0,08 divide pela soma bruta das taxas sem ponderar."
        ],
        "solutionCode": "(0.20 * 0.05) / 0.021 = 10/21 ≈ 0.4762"
    },
    {
        "id": "pe-q2-28",
        "category": "pe-probabilidade",
        "subtopic": "2.14 Teorema de Bayes",
        "level": "Avançado",
        "title": "Atualização Bayesiana entre duas hipóteses de bug",
        "stem": "Em um sistema, 70% das falhas intermitentes vêm de Rede (R) e 30% vêm de Banco de Dados (B). Um log específico de timeout aparece em 20% das falhas de Rede e em 60% das falhas de Banco. Ao observar esse log de timeout, como a probabilidade do Banco passa de priori para posteriori?",
        "code": "",
        "options": [
            "Permanece em 0,3000.",
            "Sobe de 0,3000 para 0,5625.",
            "Sobe de 0,3000 para 0,6000.",
            "Cai de 0,3000 para 0,1800.",
            "Sobe de 0,3000 para 0,7500."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: P(T) = 0,70·0,20 + 0,30·0,60 = 0,14 + 0,18 = 0,32; P(B | T) = 0,18 / 0,32 = 9/16 = 0,5625.",
        "steps": [
            "Parcela Rede: 0,70 × 0,20 = 0,14.",
            "Parcela Banco: 0,30 × 0,60 = 0,18.",
            "P(T) = 0,14 + 0,18 = 0,32 -> P(B | T) = 0,18 / 0,32 = 0,5625."
        ],
        "optionExplanations": [
            "Incorreta: a evidência é 3× mais forte para Banco (0,60 vs 0,20), alterando a crença.",
            "Correta: sobe de 0,3000 (priori) para 0,18 / 0,32 = 0,5625 (posteriori).",
            "Incorreta: 0,60 é P(T | B) (verossimilhança), não P(B | T).",
            "Incorreta: 0,18 é a probabilidade conjunta P(B ∩ T), sem normalizar por P(T).",
            "Incorreta: 0,7500 = 0,60 / (0,20 + 0,60) ignora as prioris 0,70 e 0,30."
        ],
        "solutionCode": "0.18 / (0.14 + 0.18) = 0.5625"
    },
    {
        "id": "pe-q2-29",
        "category": "pe-probabilidade",
        "subtopic": "2.15 Filtro Anti-Spam Bayesiano",
        "level": "Intermediário",
        "title": "Classificação de e-mail via filtro anti-spam Bayesiano",
        "stem": "Em uma caixa de entrada, 25% das mensagens são Spam (S) e 75% são Legítimas (L). A palavra 'PROMOCAO' ocorre em 60% dos Spams e em 4% das mensagens Legítimas. Se um e-mail contém 'PROMOCAO', qual a probabilidade de ser Spam?",
        "code": "",
        "options": [
            "0,1500",
            "0,6000",
            "0,8333",
            "0,9375",
            "0,7500"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: P(S ∩ W) = 0,25·0,60 = 0,15; P(L ∩ W) = 0,75·0,04 = 0,03; P(S | W) = 0,15 / (0,15 + 0,03) = 0,15 / 0,18 = 5/6 ≈ 0,8333.",
        "steps": [
            "Spam com palavra: 0,25 × 0,60 = 0,15.",
            "Legítimo com palavra: 0,75 × 0,04 = 0,03.",
            "P(Spam | 'PROMOCAO') = 0,15 / (0,15 + 0,03) = 15 / 18 = 5 / 6 ≈ 0,8333."
        ],
        "optionExplanations": [
            "Incorreta: 0,15 é a probabilidade conjunta P(S ∩ W), sem dividir por P(W) = 0,18.",
            "Incorreta: 0,60 é P(W | S).",
            "Correta: 0,15 / 0,18 ≈ 0,8333 (83,33%).",
            "Incorreta: 0,9375 = 0,60 / (0,60 + 0,04) assume prioris iguais (50%/50%).",
            "Incorreta: 0,75 é a priori P(Legítimo)."
        ],
        "solutionCode": "(0.25*0.60) / (0.25*0.60 + 0.75*0.04) = 5/6 ≈ 0.8333"
    },
    {
        "id": "pe-q2-30",
        "category": "pe-probabilidade",
        "subtopic": "2.15 Paradoxo do Falso Positivo em ADS",
        "level": "Avançado",
        "title": "Falácia da taxa-base em detecção de fraudes raras",
        "stem": "Apenas 0,2% (0,002) das transações de cartão são fraudulentas (F). Um modelo antifraude tem sensibilidade P(Alerta | F) = 0,95 e taxa de falso positivo P(Alerta | Fᶜ) = 0,01. Quando o sistema bloqueia uma transação (Alerta), qual a probabilidade aproximada de ser fraude real?",
        "code": "",
        "options": [
            "16,0%",
            "50,0%",
            "84,0%",
            "95,0%",
            "99,0%"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: VP = 0,002·0,95 = 0,00190; FP = 0,998·0,01 = 0,00998; P(F | Alerta) = 0,00190 / 0,01188 ≈ 0,1599 (16,0%).",
        "steps": [
            "Verdadeiros Positivos: 0,002 × 0,95 = 0,00190.",
            "Falsos Positivos: 0,998 × 0,01 = 0,00998.",
            "Total de alertas: 0,00190 + 0,00998 = 0,01188.",
            "P(F | Alerta) = 0,00190 / 0,01188 ≈ 0,1599 ≈ 16,0%."
        ],
        "optionExplanations": [
            "Correta: ~16,0% — devido à taxa-base muito baixa (0,2%), 84% dos alertas são falsos positivos!",
            "Incorreta: superestima o valor preditivo positivo.",
            "Incorreta: 84,0% é a proporção de FALSOS positivos (1 - 0,16), não de fraudes reais.",
            "Incorreta: 95,0% é a sensibilidade P(Alerta | F), erro típico da falácia da taxa-base.",
            "Incorreta: 99,0% é a especificidade 1 - P(Alerta | Fᶜ)."
        ],
        "solutionCode": "0.00190 / (0.00190 + 0.00998) ≈ 0.1599 (16.0%)"
    }
]


CE_PE2 = [
    {
        "id": "pe-ce2-01",
        "category": "pe-probabilidade",
        "subtopic": "2.1 Espaço Amostral",
        "statement": "O espaço amostral correspondente ao número de tentativas até a primeira conexão bem-sucedida em um servidor (Ω = {1, 2, 3, ...}) é classificado como discreto infinito enumerável.",
        "answer": True,
        "steps": [
            "Cada ponto amostral é um número inteiro positivo isolado, não um intervalo contínuo de números reais.",
            "Como o conjunto pode ser listado em correspondência um-a-um com ℕ*, é infinito enumerável."
        ],
        "keyPoint": "Contagens sem limite superior formam espaços amostrais discretos infinitos enumeráveis."
    },
    {
        "id": "pe-ce2-02",
        "category": "pe-probabilidade",
        "subtopic": "2.2 Leis de De Morgan",
        "statement": "Para quaisquer dois eventos A e B de Ω, o evento 'não ocorre A e não ocorre B' (Aᶜ ∩ Bᶜ) é equivalente a (A ∩ B)ᶜ.",
        "answer": False,
        "steps": [
            "Pelas Leis de De Morgan, Aᶜ ∩ Bᶜ = (A ∪ B)ᶜ ('nem A nem B').",
            "Já (A ∩ B)ᶜ = Aᶜ ∪ Bᶜ inclui os casos em que apenas um dos dois eventos ocorre."
        ],
        "keyPoint": "Aᶜ ∩ Bᶜ = (A ∪ B)ᶜ (nenhum dos dois), enquanto (A ∩ B)ᶜ = Aᶜ ∪ Bᶜ (não ambos)."
    },
    {
        "id": "pe-ce2-03",
        "category": "pe-probabilidade",
        "subtopic": "2.3 Axiomas de Kolmogorov",
        "statement": "Se um evento A tem probabilidade P(A) = 0 dentro de um espaço amostral infinito, isso garante matematicamente que A é necessariamente o conjunto vazio ∅.",
        "answer": False,
        "steps": [
            "Pelos axiomas, P(∅) = 0 é sempre verdadeiro, mas a recíproca não vale em geral.",
            "Em espaços contínuos ou infinitos, eventos não vazios (como X = 2,5 exatamente em uma distribuição contínua) possuem probabilidade zero."
        ],
        "keyPoint": "A = ∅ ⇒ P(A) = 0, mas P(A) = 0 não implica A = ∅ em espaços infinitos."
    },
    {
        "id": "pe-ce2-04",
        "category": "pe-probabilidade",
        "subtopic": "2.4 Regra da Adição",
        "statement": "Se P(A) = 0,6 e P(B) = 0,7 em um mesmo espaço amostral Ω, é impossível que A e B sejam eventos mutuamente excludentes.",
        "answer": True,
        "steps": [
            "Se A e B fossem mutuamente excludentes (A ∩ B = ∅), teríamos P(A ∪ B) = P(A) + P(B) = 0,6 + 0,7 = 1,3.",
            "Como toda probabilidade deve satisfazer P(A ∪ B) ≤ 1, obrigatoriamente P(A ∩ B) ≥ 0,3 > 0."
        ],
        "keyPoint": "Eventos disjuntos sempre satisfazem P(A) + P(B) ≤ 1."
    },
    {
        "id": "pe-ce2-05",
        "category": "pe-probabilidade",
        "subtopic": "2.6 Permutações",
        "statement": "O número de anagramas distintos da palavra DADOS é igual a 5! = 120.",
        "answer": False,
        "steps": [
            "A palavra DADOS possui 5 letras, mas a letra 'D' aparece repetida 2 vezes.",
            "Pela permutação com repetição, o total é 5! / 2! = 120 / 2 = 60 anagramas."
        ],
        "keyPoint": "Divida n! pelo fatorial das multiplicidades de cada símbolo repetido."
    },
    {
        "id": "pe-ce2-06",
        "category": "pe-probabilidade",
        "subtopic": "2.7 Arranjos vs. Combinações",
        "statement": "Para quaisquer inteiros 0 ≤ k ≤ n, vale a relação de simetria binomial C(n, k) = C(n, n - k).",
        "answer": True,
        "steps": [
            "Escolher k elementos para incluir em um subconjunto equivale biunivocamente a escolher os n - k elementos que ficarão de fora.",
            "Algebricamente, n! / [k!(n - k)!] é idêntico a n! / [(n - k)!k!]."
        ],
        "keyPoint": "C(n, k) = C(n, n - k) simplifica cálculos à mão quando k > n/2."
    },
    {
        "id": "pe-ce2-07",
        "category": "pe-probabilidade",
        "subtopic": "2.9 Probabilidade Condicional",
        "statement": "Em geral, para dois eventos quaisquer A e B com probabilidades positivas, vale sempre a igualdade P(A | B) = P(B | A).",
        "answer": False,
        "steps": [
            "P(A | B) = P(A ∩ B)/P(B) e P(B | A) = P(A ∩ B)/P(A).",
            "Os dois valores só coincidem quando P(A) = P(B) (ou P(A ∩ B) = 0); confundi-los gera a falácia da condicional transposta."
        ],
        "keyPoint": "P(A | B) e P(B | A) têm denominadores diferentes (P(B) vs. P(A)) e em geral diferem."
    },
    {
        "id": "pe-ce2-08",
        "category": "pe-probabilidade",
        "subtopic": "2.11 Independência vs. Exclusão Mútua",
        "statement": "Se dois eventos A e B possuem probabilidades estritamente positivas (P(A) > 0 e P(B) > 0) e são mutuamente excludentes, então eles são obrigatoriamente dependentes.",
        "answer": True,
        "steps": [
            "Sendo mutuamente excludentes, A ∩ B = ∅, logo P(A ∩ B) = 0.",
            "Como P(A)·P(B) > 0 ≠ 0, falha a condição P(A ∩ B) = P(A)·P(B): saber que B ocorreu zera a chance de A."
        ],
        "keyPoint": "Exclusão mútua com P > 0 implica dependência máxima negativa (P(A|B) = 0)."
    },
    {
        "id": "pe-ce2-09",
        "category": "pe-probabilidade",
        "subtopic": "2.12 Independência Mútua",
        "statement": "Se três eventos A, B e C são independentes dois a dois, então eles são automaticamente mutuamente independentes e satisfazem P(A ∩ B ∩ C) = P(A)·P(B)·P(C).",
        "answer": False,
        "steps": [
            "O contraexemplo clássico de Bernstein (dois lançamentos de moeda: A = cara no 1º, B = cara no 2º, C = resultados iguais) tem independência dois a dois com P = 1/2 e interseções de pares iguais a 1/4.",
            "Contudo, P(A ∩ B ∩ C) = 1/4 ≠ (1/2)³ = 1/8, provando que independência par a par não garante independência mútua."
        ],
        "keyPoint": "Independência mútua exige tanto a fatoração dos pares quanto a da interseção tripla."
    },
    {
        "id": "pe-ce2-10",
        "category": "pe-probabilidade",
        "subtopic": "2.15 Paradoxo do Falso Positivo",
        "statement": "Mesmo que um detector de intrusão tenha 99% de sensibilidade e apenas 1% de falso positivo, se a taxa-base de ataques reais for muito baixa (ex.: 0,1%), a maioria dos alertas disparados ainda pode corresponder a falsos positivos.",
        "answer": True,
        "steps": [
            "Pelo Teorema de Bayes, VP = 0,001 × 0,99 = 0,00099, enquanto FP = 0,999 × 0,01 = 0,00999.",
            "Logo P(Ataque | Alerta) = 0,00099 / (0,00099 + 0,00999) ≈ 9,0%, ou seja, ~91% dos alertas são falsos positivos."
        ],
        "keyPoint": "Em eventos raros, a baixa probabilidade a priori domina o denominador do Teorema de Bayes."
    }
]


CLASSICAL_PE2 = [
    {
        "id": "pe-cl-2-1",
        "module": "pe-probabilidade",
        "source": "BM6 Cap. 5 (5.3-5.4, pp. 116-120) — Teste Diagnóstico e Falácia da Taxa-Base (Bayes)",
        "title": "Diagnóstico de Falha Latente e Atualização Bayesiana em Lote de Hardware",
        "problem": (
            "Uma fábrica de placas de rede sabe que 2% das placas produzidas apresentam um defeito latente de firmware (evento D). "
            "Um teste automatizado de bancada detecta corretamente 95% das placas defeituosas (P(+ | D) = 0,95), mas também gera falso positivo em 4% das placas saudáveis (P(+ | Dᶜ) = 0,04). "
            "Calcule: (a) a probabilidade de uma placa escolhida ao acaso testar positivo (+); (b) dado que uma placa testou positivo, a probabilidade de realmente ter defeito P(D | +); "
            "(c) se um segundo teste independente for aplicado à mesma placa e também der positivo (+₂), qual passa a ser a probabilidade P(D | +₁ ∩ +₂)?"
        ),
        "idea": (
            "Modele {D, Dᶜ} como uma partição de Ω. Use o Teorema da Probabilidade Total para achar P(+) no item (a), "
            "inverta o condicionamento pelo Teorema de Bayes no item (b) e use a posteriori obtida como nova priori para a segunda atualização Bayesiana independente no item (c)."
        ),
        "code": """Dados iniciais (partição {D, Dᶜ}):
  P(D)  = 0.02    |  P(+ | D)  = 0.95
  P(Dᶜ) = 0.98    |  P(+ | Dᶜ) = 0.04

(a) Probabilidade Total de resultado positivo P(+):
  P(+ ∩ D)  = P(D)  · P(+ | D)  = 0.02 × 0.95 = 0.0190
  P(+ ∩ Dᶜ) = P(Dᶜ) · P(+ | Dᶜ) = 0.98 × 0.04 = 0.0392
  P(+) = 0.0190 + 0.0392 = 0.0582  (5.82%)

(b) Teorema de Bayes após 1º teste positivo — P(D | +):
  P(D | +) = P(+ ∩ D) / P(+) = 0.0190 / 0.0582 = 190 / 582 ≈ 0.3265  (32.65%)

(c) Atualização sequencial com 2º teste independente positivo (+₂):
  Nova priori: P'(D) = 190/582 ≈ 0.32646  |  P'(Dᶜ) = 392/582 ≈ 0.67354
  P(+₂ ∩ D | +₁)  = (190/582) × 0.95 = 180.50 / 582
  P(+₂ ∩ Dᶜ | +₁) = (392/582) × 0.04 =  15.68 / 582
  P(D | +₁ ∩ +₂)  = 180.50 / (180.50 + 15.68) = 180.50 / 196.18 ≈ 0.9201  (92.01%)""",
        "trace": (
            "1. Partição inicial: 2% defeituosas, 98% saudáveis.\n"
            "2. No 1º teste: 0.0190 VP + 0.0392 FP = 0.0582 positivos -> P(D|+) = 32.65% (ainda menor que 50%!).\n"
            "3. No 2º teste independente sobre os casos positivos: VP sobe proporcionalmente a 0.95 enquanto FP encolhe para 0.04 -> P(D|+₁∩+₂) salta para 92.01%."
        )
    },
    {
        "id": "pe-cl-2-2",
        "module": "pe-probabilidade",
        "source": "BM6 Cap. 5 (5.2-5.3, pp. 106-115) — Contagem Combinatória e Confiabilidade Híbrida",
        "title": "Seleção Equiprovável de Cluster e Confiabilidade Série-Paralelo",
        "problem": (
            "Um data center possui 10 servidores idênticos em capacidade: 7 estão com patch de segurança atualizado (U) e 3 estão desatualizados (D). "
            "(a) Selecionam-se 3 servidores ao acaso sem reposição para formar um cluster. Qual a probabilidade de pelo menos 2 estarem atualizados? "
            "(b) Suponha agora que um serviço em produção depende de um roteador principal em SÉRIE (disponibilidade 0,98) ligado a um par de servidores em PARALELO com funcionamento independente e disponibilidade individual 0,92 cada. Qual a disponibilidade total do serviço?"
        ),
        "idea": (
            "No item (a), o espaço amostral equiprovável tem C(10, 3) trios; some os casos favoráveis 'exatamente 2 U' e 'exatamente 3 U'. "
            "No item (b), reduza primeiro o bloco paralelo via complementar 1 - (1 - p)² e multiplique pelo componente em série."
        ),
        "code": """(a) Seleção equiprovável de k = 3 dentre N = 10 (7 U, 3 D):
  n(Ω) = C(10, 3) = (10 × 9 × 8) / 6 = 120 trios

  Casos favoráveis (pelo menos 2 U = {2 U e 1 D} ou {3 U e 0 D}):
    Caso 2U: C(7, 2) × C(3, 1) = 21 × 3 = 63
    Caso 3U: C(7, 3) × C(3, 0) = 35 × 1 = 35
    Total favorável = 63 + 35 = 98

  P(≥ 2 U) = 98 / 120 = 49 / 60 ≈ 0.8167  (81.67%)

(b) Confiabilidade Série-Paralelo (roteador 0.98 + [Srv1 0.92 || Srv2 0.92]):
  1. Bloco paralelo:
     P(ambos falharem) = (1 - 0.92)² = 0.08² = 0.0064
     R_par = 1 - 0.0064 = 0.9936
  2. Ligação em série com roteador:
     R_total = 0.98 × 0.9936 = 0.973728  (≈ 97.37%)""",
        "trace": (
            "• Parte (a): C(10,3)=120; 2U=63, 3U=35 (e conferindo o resto: 1U=C(7,1)C(3,2)=21, 0U=C(3,3)=1; 63+35+21+1=120 ✓) -> 98/120 = 0.8167.\n"
            "• Parte (b): R_par = 1 - 0.08² = 0.9936 -> R_total = 0.98 × 0.9936 = 0.973728."
        )
    }
]


SIMULADO_PE2 = {
    "id": "pe-sim-2",
    "title": "Simulado Oficial PE 02 — Probabilidade e Teorema de Bayes",
    "subtitle": "Espaço amostral, axiomas de Kolmogorov, contagem e combinatória, probabilidade condicional, independência, confiabilidade, Probabilidade Total e Teorema de Bayes.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "pe-s2-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Operações de conjuntos e Leis de De Morgan",
            "prompt": r"<p>Em um firewall de borda, seja $A$ o evento <em>&ldquo;pacote bloqueado por regra de IP&rdquo;</em> e $B$ o evento <em>&ldquo;pacote bloqueado por porta inválida&rdquo;</em>. Qual expressão representa o evento <strong>&ldquo;o pacote passou sem ser bloqueado por nenhuma das duas regras&rdquo;</strong>?</p>",
            "code": "",
            "options": [
                "(A ∩ B)ᶜ",
                "Aᶜ ∪ Bᶜ",
                "(A ∪ B)ᶜ",
                "A - B",
                "A ∪ B"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: (A ∩ B)ᶜ = Aᶜ ∪ Bᶜ significa apenas que não foi bloqueado pelas duas ao mesmo tempo.",
                "Incorreta: Aᶜ ∪ Bᶜ equivale a não bloqueado por A OU não bloqueado por B.",
                "Correta! Pela Lei de De Morgan, não A e não B é Aᶜ ∩ Bᶜ = (A ∪ B)ᶜ.",
                "Incorreta: A - B significa bloqueado por A, mas não por B.",
                "Incorreta: A ∪ B representa bloqueado por pelo menos uma das regras."
            ]
        },
        {
            "id": "pe-s2-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Axiomas de Kolmogorov e Regra da Adição",
            "prompt": r"<p>Para dois eventos $A$ e $B$ em um mesmo espaço amostral $\Omega$, sabe-se que $P(A) = 0{,}55$, $P(B) = 0{,}45$ e $P(A \cap B) = 0{,}20$. Qual é o valor de $P(A^c \cap B^c)$?</p>",
            "code": "",
            "options": [
                "0,00",
                "0,20",
                "0,35",
                "0,80",
                "0,25"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: 0,00 ocorreria somente se P(A ∪ B) = 1,00 (ou seja, se A ∩ B fosse vazio).",
                "Correta! P(A ∪ B) = 0,55 + 0,45 - 0,20 = 0,80; logo P(Aᶜ ∩ Bᶜ) = 1 - 0,80 = 0,20.",
                "Incorreta: 0,35 = 0,55 - 0,20 corresponde a P(A ∩ Bᶜ).",
                "Incorreta: 0,80 é P(A ∪ B), não o complementar.",
                "Incorreta: 0,25 = 0,45 - 0,20 corresponde a P(Aᶜ ∩ B)."
            ]
        },
        {
            "id": "pe-s2-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Princípio Fundamental da Contagem e Permutação com Repetição",
            "prompt": r"<p>Considere a palavra <code>CACHE</code>. Quantos anagramas distintos podem ser formados permutando todas as suas 5 letras?</p>",
            "code": "",
            "options": [
                "24",
                "30",
                "10",
                "120",
                "60"
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: 24 = 4! conta apenas 4 letras.",
                "Incorreta: 30 dividiria por 4 em vez de 2!.",
                "Incorreta: 10 = C(5,2) conta apenas as posições dos dois 'C'.",
                "Incorreta: 120 = 5! desconsidera a repetição da letra 'C'.",
                "Correta! A letra 'C' repete 2 vezes em 5 letras: P₅² = 5! / 2! = 120 / 2 = 60."
            ]
        },
        {
            "id": "pe-s2-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Arranjo vs. Combinação na escolha de endpoints",
            "prompt": r"<p>Uma API possui 7 endpoints distintos. Quantas seleções diferentes podem ser feitas para criar um pacote de testes contendo <strong>3 endpoints</strong> (onde a ordem de inclusão no pacote não importa)?</p>",
            "code": "",
            "options": [
                "21",
                "35",
                "210",
                "343",
                "42"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: 21 = C(7,2) corresponde à escolha de apenas 2 endpoints.",
                "Correta! Como a ordem não importa, usa-se Combinação: C(7,3) = (7·6·5)/(3·2·1) = 35.",
                "Incorreta: 210 = A(7,3) = 7·6·5 conta a ordem (Arranjo).",
                "Incorreta: 343 = 7³ permite repetição e ordem.",
                "Incorreta: 42 = A(7,2)."
            ]
        },
        {
            "id": "pe-s2-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Espaço equiprovável com combinatória",
            "prompt": r"<p>De um grupo de 6 desenvolvedores (4 sêniores e 2 júniores), escolhe-se aleatoriamente uma dupla para revisão de arquitetura. Qual a probabilidade de a dupla ser formada por <strong>1 sênior e 1 júnior</strong>?</p>",
            "code": "",
            "options": [
                "6 / 15",
                "8 / 15",
                "1 / 15",
                "12 / 15",
                "2 / 6"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: 6/15 = C(4,2)/C(6,2) é a probabilidade de ambos serem sêniores.",
                "Correta! n(Ω) = C(6,2) = 15; favoráveis = C(4,1)·C(2,1) = 8; logo P = 8/15.",
                "Incorreta: 1/15 = C(2,2)/C(6,2) é a probabilidade de ambos serem júniores.",
                "Incorreta: 12/15 resultaria de contagem dupla errada.",
                "Incorreta: 2/6 é a proporção individual de júniores."
            ]
        },
        {
            "id": "pe-s2-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Probabilidade condicional a partir da regra da adição",
            "prompt": r"<p>Sejam $A$ e $B$ eventos tais que $P(A) = 0{,}60$, $P(B) = 0{,}50$ e $P(A \cup B) = 0{,}80$. Quanto vale a probabilidade condicional $P(B \mid A)$?</p>",
            "code": "",
            "options": [
                "0,50",
                "0,30",
                "0,60",
                "0,75",
                "0,83"
            ],
            "correct": 0,
            "explanations": [
                "Correta! P(A ∩ B) = 0,60 + 0,50 - 0,80 = 0,30; logo P(B | A) = 0,30 / 0,60 = 0,50.",
                "Incorreta: 0,30 é a interseção P(A ∩ B), faltando dividir por P(A).",
                "Incorreta: 0,60 = 0,30 / 0,50 corresponde a P(A | B), com denominador invertido.",
                "Incorreta: 0,75 não decorre dos dados.",
                "Incorreta: 0,833 = 0,50 / 0,60 divide P(B) por P(A) sem achar a interseção."
            ]
        },
        {
            "id": "pe-s2-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Regra do produto sem reposição",
            "prompt": r"<p>Um rack possui 5 fontes de alimentação operacionais e 3 queimadas. Retirando-se 2 fontes ao acaso em sequência, <strong>sem reposição</strong>, qual a probabilidade de a 1ª ser operacional e a 2ª ser queimada?</p>",
            "code": "",
            "options": [
                "15 / 64",
                "15 / 56",
                "30 / 56",
                "20 / 56",
                "6 / 56"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: 15/64 = (5/8)·(3/8) assume reposição da 1ª fonte.",
                "Correta! P(O₁ ∩ Q₂) = P(O₁) · P(Q₂ | O₁) = (5/8) · (3/7) = 15/56.",
                "Incorreta: 30/56 = 15/56 + 15/56 corresponde a 'uma operacional e uma queimada em qualquer ordem'.",
                "Incorreta: 20/56 = (5/8)·(4/7) é a probabilidade de ambas operacionais.",
                "Incorreta: 6/56 = (3/8)·(2/7) é a probabilidade de ambas queimadas."
            ]
        },
        {
            "id": "pe-s2-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Independência vs. Mutuamente Excludentes",
            "prompt": r"<p>Considere dois eventos $A$ e $B$ independentes, com $P(A) = 0{,}40$ e $P(B) = 0{,}50$. Qual afirmação é <strong>CORRETA</strong>?</p>",
            "code": "",
            "options": [
                "A e B são necessariamente mutuamente excludentes.",
                "P(A ∩ B) = 0.",
                "P(A ∪ B) = 0,90.",
                "P(Aᶜ ∩ Bᶜ) = 0,30.",
                "P(A | B) = 0,20."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: eventos independentes com P > 0 têm P(A ∩ B) = 0,20 ≠ 0, portanto NÃO são disjuntos.",
                "Incorreta: P(A ∩ B) = 0,40 · 0,50 = 0,20.",
                "Incorreta: P(A ∪ B) = 0,40 + 0,50 - 0,20 = 0,70.",
                "Correta! Se A e B são independentes, Aᶜ e Bᶜ também são: P(Aᶜ ∩ Bᶜ) = 0,60 · 0,50 = 0,30 (= 1 - 0,70).",
                "Incorreta: por independência, P(A | B) = P(A) = 0,40."
            ]
        },
        {
            "id": "pe-s2-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Confiabilidade em paralelo",
            "prompt": r"<p>Um serviço usa duas réplicas de banco de dados ligadas em <strong>paralelo</strong> (redundância ativa-ativa), operando de forma independente com disponibilidade individual $p = 0{,}95$ cada. Qual é a disponibilidade do bloco paralelo?</p>",
            "code": "",
            "options": [
                "0,9025",
                "0,9500",
                "0,9750",
                "0,9975",
                "0,9995"
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: 0,9025 = 0,95² é a confiabilidade em SÉRIE, não em paralelo.",
                "Incorreta: 0,9500 seria a disponibilidade sem redundância.",
                "Incorreta: 0,9750 não corresponde ao produto de falhas.",
                "Correta! R_par = 1 - (1 - 0,95)² = 1 - 0,05² = 1 - 0,0025 = 0,9975.",
                "Incorreta: 0,9995 superestima a redundância dupla (3 réplicas dariam 0,999875)."
            ]
        },
        {
            "id": "pe-s2-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Filtro anti-spam Naive Bayes",
            "prompt": r"<p>Em um filtro anti-spam Bayesiano, a maioria dos e-mails recebidos é legítima ($P(L) = 0{,}80$; $P(S) = 0{,}20$). Um termo raro aparece em $50\%$ dos spams ($P(T \mid S) = 0{,}50$) e em $5\%$ dos legítimos ($P(T \mid L) = 0{,}05$). Ao observar o termo $T$, por que $P(S \mid T)$ <strong>não</strong> é igual a $0{,}50$?</p>",
            "code": "",
            "options": [
                "Porque P(T | S) mede a verossimilhança do termo no spam; o Teorema de Bayes exige ponderar pelas probabilidades a priori P(S)=0,20 e P(L)=0,80 e dividir por P(T)=0,14.",
                "Porque os eventos S e L não formam uma partição de Ω.",
                "Porque P(S | T) deve ser sempre menor que P(S) quando P(T | S) > P(T | L).",
                "Porque o denominador de Bayes é sempre igual a 1.",
                "Porque Naive Bayes soma as probabilidades condicionais em vez de multiplicar."
            ],
            "correct": 0,
            "explanations": [
                "Correta! P(S ∩ T) = 0,20·0,50 = 0,10 e P(L ∩ T) = 0,80·0,05 = 0,04, logo P(S | T) = 0,10 / 0,14 ≈ 0,7143 ≠ 0,50.",
                "Incorreta: L = Sᶜ forma exatamente uma partição binária de Ω.",
                "Incorreta: como o termo é 10× mais comum em spam, a posteriori S|T sobe de 0,20 para ~0,7143.",
                "Incorreta: o denominador é P(T) = 0,14, não 1.",
                "Incorreta: a fórmula de Bayes multiplica priori por verossimilhança."
            ]
        },
        {
            "id": "pe-s2-q11",
            "part": 2,
            "type": "calc",
            "points": 1.25,
            "title": "Cálculo Bayesiano: Origem de Erro em Datacenters",
            "prompt": (
                r"<p>O tráfego de uma aplicação é roteado para três datacenters disjuntos que cobrem $100\%$ das requisições: "
                r"$D_1$ recebe $50\%$ das requisições e possui taxa de erro $2\%$ ($0{,}02$); "
                r"$D_2$ recebe $30\%$ e possui taxa de erro $4\%$ ($0{,}04$); "
                r"$D_3$ recebe $20\%$ e possui taxa de erro $6\%$ ($0{,}06$).</p>"
                r"<p>Uma requisição escolhida ao acaso retornou <strong>erro</strong> ($E$). Calcule a probabilidade a posteriori $P(D_3 \mid E)$ de ela ter sido atendida pelo datacenter $D_3$. "
                r"Informe o resultado em decimal com 4 casas decimais (ex.: <code>0.xxxx</code>).</p>"
            ),
            "numericAnswer": 0.3529,
            "tolerance": 0.002,
            "solutionNote": (
                "1) Probabilidade Total P(E) = 0.50×0.02 + 0.30×0.04 + 0.20×0.06 = 0.010 + 0.012 + 0.012 = 0.034. "
                "2) Teorema de Bayes: P(D₃ | E) = P(E ∩ D₃) / P(E) = 0.012 / 0.034 = 6/17 ≈ 0.3529."
            )
        },
        {
            "id": "pe-s2-q12",
            "part": 2,
            "type": "calc",
            "points": 1.25,
            "title": "Cálculo Combinatório: Amostragem de SSDs sem Reposição",
            "prompt": (
                r"<p>Um lote contém $12$ SSDs, dos quais $4$ estão com firmware desatualizado e $8$ estão atualizados. "
                r"Seleciona-se aleatoriamente uma amostra de $3$ SSDs <strong>sem reposição</strong>.</p>"
                r"<p>Calcule a probabilidade de que <strong>pelo menos 1</strong> SSD da amostra esteja com firmware desatualizado. "
                r"Informe o resultado em decimal com 4 casas decimais (ex.: <code>0.xxxx</code>).</p>"
            ),
            "numericAnswer": 0.7455,
            "tolerance": 0.002,
            "solutionNote": (
                "1) Total de trios equiprováveis: C(12, 3) = (12×11×10)/6 = 220. "
                "2) Complementar (0 desatualizados = 3 dentre os 8 atualizados): C(8, 3) = (8×7×6)/6 = 56. "
                "3) P(≥ 1 desatualizado) = 1 - 56/220 = 1 - 14/55 = 41/55 ≈ 0.7455."
            )
        },
        {
            "id": "pe-s2-q13",
            "part": 2,
            "type": "trace",
            "points": 1.25,
            "title": "Rastreio de Confiabilidade em Arquitetura Série-Paralelo",
            "prompt": (
                r"<p>Uma API em nuvem opera com um <strong>Load Balancer</strong> $L$ ($p_L = 0{,}96$) ligado em <strong>série</strong> a um cluster <strong>paralelo</strong> composto por duas instâncias independentes $A$ ($p_A = 0{,}90$) e $B$ ($p_B = 0{,}85$), conforme o esquema:</p>"
                r"$$L\,(0{,}96) \longrightarrow \big[\, A\,(0{,}90) \;\parallel\; B\,(0{,}85) \,\big]$$"
                r"<p>Calcule a disponibilidade total $R_{\text{total}}$ do serviço considerando independência mútua entre os três componentes.</p>"
            ),
            "code": "Etapa 1: R_par = 1 - (1 - p_A) * (1 - p_B)\nEtapa 2: R_total = p_L * R_par",
            "partAPrompt": "Parte A (0,75 pt): Informe apenas a disponibilidade total R_total com 4 casas decimais (ex.: 0.xxxx):",
            "partAPoints": 0.75,
            "expectedOutput": "0.9456",
            "partBPrompt": "Parte B (0,50 pt): Descreva passo a passo como a independência é usada no bloco paralelo (via complementar de falha simultânea) e na etapa em série.",
            "partBPoints": 0.5,
            "partBKeywords": ["paralelo", "produto", "0.985", "0.9456", "falha", "indep", "complement"],
            "partBModel": (
                "Primeiro reduzimos o bloco paralelo [A || B]: sob independência, ambas as instâncias falham juntas com probabilidade (1 - 0.90)×(1 - 0.85) = 0.10×0.15 = 0.015; logo, pelo complementar, R_par = 1 - 0.015 = 0.985. "
                "Em seguida, como o Load Balancer L está em série com o cluster paralelo, multiplicamos suas disponibilidades independentes: R_total = 0.96 × 0.985 = 0.9456."
            ),
            "traceSteps": [
                "Falha de A: 1 - 0.90 = 0.10; Falha de B: 1 - 0.85 = 0.15.",
                "Falha simultânea no paralelo: 0.10 × 0.15 = 0.015.",
                "Disponibilidade do bloco paralelo: R_par = 1 - 0.015 = 0.985.",
                "Disponibilidade total em série com L: R_total = 0.96 × 0.985 = 0.9456."
            ]
        },
        {
            "id": "pe-s2-q14",
            "part": 2,
            "type": "interpret",
            "points": 1.25,
            "title": "Interpretação: Paradoxo do Falso Positivo em IDS",
            "prompt": (
                r"<p>Um Sistema de Detecção de Intrusão (IDS) monitora conexões corporativas onde apenas $0{,}5\%$ ($0{,}005$) são ataques reais ($A$). "
                r"O modelo possui sensibilidade $P(\text{Alerta} \mid A) = 0{,}96$ e taxa de falso positivo $P(\text{Alerta} \mid A^c) = 0{,}03$.</p>"
                r"<p>Determine a probabilidade real de ataque dado um alerta, $P(A \mid \text{Alerta})$, e explique a implicação operacional desse resultado.</p>"
            ),
            "partAPrompt": "Parte A (0,75 pt): Informe P(Ataque | Alerta) em decimal com 4 casas decimais (ex.: 0.xxxx):",
            "partAPoints": 0.75,
            "expectedOutput": "0.1385",
            "partBPrompt": "Parte B (0,50 pt): Interprete por que a maioria dos alertas é falso positivo apesar da sensibilidade de 96% (falácia da taxa-base) e sugira uma mitigação em ADS.",
            "partBPoints": 0.5,
            "partBKeywords": ["taxa", "base", "priori", "falso positivo", "bayes", "0.005", "raro"],
            "partBModel": (
                "Pelo Teorema de Bayes, VP = 0.005×0.96 = 0.0048 e FP = 0.995×0.03 = 0.02985, resultando em P(Alerta) = 0.03465 e P(Ataque | Alerta) = 0.0048 / 0.03465 ≈ 0.1385 (13.85%). "
                "Como o ataque é muito raro (taxa-base a priori de 0.5%), os 3% de falso positivo sobre os 99.5% de tráfego normal superam em mais de 6× os verdadeiros positivos (falácia da taxa-base). "
                "Em produção, mitiga-se reduzindo a taxa de falso positivo ou aplicando verificação em dois estágios (Bayes sequencial)."
            ),
            "solutionNote": "P(Ataque | Alerta) = (0.005×0.96) / (0.005×0.96 + 0.995×0.03) = 0.0048 / 0.03465 ≈ 0.1385."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo pe-probabilidade."""
    return {
        "topics": TOPICS_PE2,
        "mcqs": MCQS_PE2,
        "certo_errado": CE_PE2,
        "classical": CLASSICAL_PE2,
        "simulado": SIMULADO_PE2,
    }
