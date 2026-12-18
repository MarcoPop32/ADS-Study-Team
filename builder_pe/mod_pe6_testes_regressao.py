"""Módulo 6 de Probabilidade e Estatística — Testes de Hipóteses, Correlação e Regressão (Frente PE II)."""
from __future__ import annotations


TOPICS_PE6 = [
    {
        "id": "pe-6-1",
        "num": "6.1",
        "title": "Formulação de Hipóteses: H₀ vs. H₁ (Unilateral e Bilateral)",
        "pdfRef": "BM6 Cap. 12 (12.1–12.3, pp. 330-339; PDF pp. 347-356); FM6 (Testes de Hipóteses)",
        "summary": "Aprenda a traduzir uma afirmação sobre um parâmetro populacional ($\\mu$, $p$, $\\sigma^2$) em hipótese nula ($H_0$) e alternativa ($H_1$), escolhendo corretamente entre testes bilaterais e unilaterais.",
        "conceptHtml": (
            "<p>Um <strong>teste de hipóteses</strong> é um procedimento formal de decisão estatística que avalia, a partir de evidências amostrais, se uma afirmação sobre um "
            "<strong>parâmetro populacional</strong> $\\theta$ (como $\\mu$ ou $p$) deve ser mantida ou rejeitada. Toda formulação envolve duas afirmações concorrentes e mutuamente excludentes sobre o parâmetro — nunca sobre a estatística amostral ($\\bar{x}$ ou $\\hat{p}$):</p>"
            "<ul>"
            "<li><strong>Hipótese Nula ($H_0$):</strong> representa o <em>status quo</em>, a igualdade de referência ou a ausência de efeito/diferença. Contém sempre o sinal de igualdade ($=$, $\\le$ ou $\\ge$), sendo assumida como verdadeira até prova estatística contrária.</li>"
            "<li><strong>Hipótese Alternativa ($H_1$ ou $H_a$):</strong> representa a suspeita do pesquisador, a mudança alegada ou a anomalia a detectar. Define a direção do teste: <strong>bilateral</strong> ($\\theta \\neq \\theta_0$), <strong>unilateral à direita</strong> ($\\theta > \\theta_0$) ou <strong>unilateral à esquerda</strong> ($\\theta < \\theta_0$).</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> No tribunal penal, $H_0$ é a presunção de inocência (<em>\"o réu é inocente\"</em>) e $H_1$ é a acusação (<em>\"o réu é culpado\"</em>). Não se <em>prova</em> inocência: apenas verifica-se se as provas (amostra) são suficientemente improváveis sob $H_0$ para condenar (rejeitar $H_0$).</p>"
            "<p><strong>Ponte com ADS:</strong> Um contrato de SLA garante tempo médio de resposta $\\mu = 120\\text{ ms}$. Se o time de engenharia desconfia que o novo cache <em>reduziu</em> a latência, formula-se $H_0: \\mu = 120$ contra $H_1: \\mu &lt; 120$ (unilateral à esquerda). Se quiser apenas auditar qualquer desvio (para mais ou para menos), usa-se $H_1: \\mu \\neq 120$ (bilateral).</p>"
        ),
        "language": "math",
        "code": """# Guia de Formulação de Hipóteses (BM6 Cap. 12.1–12.3)
Regra de ouro: hipóteses SEMPRE referem-se a parâmetros (μ, p, σ²), nunca a x̄ ou p̂.

Caso 1 — Teste Bilateral (qualquer desvio do padrão)
  Pergunta: "O tempo médio de build mudou em relação a 45 s?"
  H₀: μ = 45 s
  H₁: μ ≠ 45 s   (região crítica dividida em duas caudas: α/2 + α/2)

Caso 2 — Teste Unilateral à Direita (aumento / degradação)
  Pergunta: "A taxa de erro HTTP 5xx ultrapassou 2%?"
  H₀: p = 0,02  (ou p ≤ 0,02)
  H₁: p > 0,02   (região crítica concentrada na cauda superior: α)

Caso 3 — Teste Unilateral à Esquerda (redução / melhoria de latência)
  Pergunta: "A indexação reduziu o tempo médio de query abaixo de 120 ms?"
  H₀: μ = 120 ms (ou μ ≥ 120 ms)
  H₁: μ < 120 ms (região crítica concentrada na cauda inferior: α)""",
        "logicSteps": [
            "Identifique o parâmetro populacional de interesse ($\\mu$ para média ou $p$ para proporção) e o valor de referência $\\theta_0$.",
            "Coloque a igualdade ($=$) em $H_0$ e a alegação direcional ($<$, $>$) ou não-direcional ($\\neq$) em $H_1$.",
            "Lembre que nunca se conclui 'aceito $H_0$ como verdade absoluta': dizemos 'rejeito $H_0$' ou 'não há evidência para rejeitar $H_0$'."
        ],
        "pitfall": (
            "Escrever hipóteses usando estatísticas amostrais como $H_0: \\bar{x} = 120$ ou colocar $\\neq$ dentro de $H_0$. "
            "Além disso, escolher teste unilateral <em>depois</em> de olhar o sinal de $\\bar{x} - \\mu_0$ nos dados inflaciona artificialmente a chance de falso alarme."
        ),
        "memoryDiagram": {
            "caption": "Estrutura das três formulações clássicas sobre o parâmetro θ₀.",
            "cells": [
                {"idx": 0, "addr": "Bilateral", "val": "H₀: θ = θ₀ | H₁: θ ≠ θ₀", "tag": "2 caudas (α/2 cada)"},
                {"idx": 1, "addr": "Unilat. Direita", "val": "H₀: θ ≤ θ₀ | H₁: θ > θ₀", "tag": "Cauda superior (α)"},
                {"idx": 2, "addr": "Unilat. Esquerda", "val": "H₀: θ ≥ θ₀ | H₁: θ < θ₀", "tag": "Cauda inferior (α)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-1",
                "tabLabel": "Tradução do Problema",
                "badge": "1D • H₀ vs H₁",
                "title": "Traduzindo uma auditoria de SLA em hipóteses formais",
                "desc": "Acompanhe a identificação do parâmetro, do sinal de H₁ e do tipo de teste.",
                "kind": "1d",
                "codeLines": [
                    "1. Ler demanda: 'O tempo médio de login excede 300 ms?'",
                    "2. Fixar H₀ com igualdade: H₀: μ = 300 ms",
                    "3. Definir H₁ direcional: H₁: μ > 300 ms (unilateral à direita)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"parametro": "μ (média populacional)", "referencia": "300 ms"},
                        "note": "A pergunta envolve tempo médio contínuo da população de requisições.",
                        "cells": [
                            {"idx": 0, "addr": "Alvo", "label": "Parâmetro", "val": "μ", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "SLA", "label": "θ₀", "val": "300 ms", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"H0": "μ = 300", "status": "status quo"},
                        "note": "H₀ sempre carrega o sinal de igualdade sob a suposição padrão.",
                        "cells": [
                            {"idx": 0, "addr": "H₀", "label": "Nula", "val": "μ = 300", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "H₁", "label": "Alternativa", "val": "pendente", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"H1": "μ > 300", "teste": "unilateral à direita"},
                        "note": "A palavra 'excede' direciona H₁ exclusivamente para a cauda direita.",
                        "cells": [
                            {"idx": 0, "addr": "H₀", "label": "Nula", "val": "μ = 300", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "H₁", "label": "Alternativa", "val": "μ > 300 (dir.)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-6-2",
        "num": "6.2",
        "title": "Erros Tipo I (α), Tipo II (β) e Poder do Teste (1 - β)",
        "pdfRef": "BM6 Cap. 12 (12.2 & 12.7, pp. 330-337, 344-348; PDF pp. 347-354, 361-365)",
        "summary": "Compreenda a matriz de decisões de um teste de hipóteses: erro Tipo I ($\\alpha$), erro Tipo II ($\\beta$), poder estatístico ($1-\\beta$) e o compromisso entre eles.",
        "conceptHtml": (
            "<p>Como toda decisão estatística se baseia em uma amostra parcial, ela está sujeita a dois tipos de erro (BM6 Cap. 12.2 e 12.7):</p>"
            "<ul>"
            "<li><strong>Erro Tipo I (Falso Positivo):</strong> rejeitar $H_0$ quando $H_0$ é verdadeira. Sua probabilidade máxima controlada é o <strong>nível de significância</strong> $\\alpha = P(\\text{Rejeitar } H_0 \\mid H_0 \\text{ verdadeira})$.</li>"
            "<li><strong>Erro Tipo II (Falso Negativo):</strong> não rejeitar $H_0$ quando $H_1$ é verdadeira. Sua probabilidade é $\\beta = P(\\text{Não rejeitar } H_0 \\mid H_1 \\text{ verdadeira})$, que depende do valor real alternativo $\\theta_1$ e do tamanho da amostra $n$.</li>"
            "<li><strong>Poder do Teste ($1 - \\beta$):</strong> probabilidade de rejeitar corretamente uma $H_0$ falsa, isto é, detectar um efeito real de magnitude $\\Delta = |\\theta_1 - \\theta_0|$.</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Em um sistema de monitoramento de intrusão (IDS), $H_0$ significa tráfego normal. Um <strong>Erro Tipo I ($\\alpha$)</strong> dispara alerta falso e bloqueia um cliente legítimo; um <strong>Erro Tipo II ($\\beta$)</strong> deixa um ataque real passar despercebido.</p>"
            "<p><strong>Ponte com ADS:</strong> Em testes A/B, reduzir $\\alpha$ de $0{,}05$ para $0{,}01$ mantendo $n$ fixo torna a região de rejeição menor — diminuindo falsos positivos, porém <strong>aumentando $\\beta$</strong> e reduzindo o poder $1-\\beta$. O único jeito de reduzir $\\alpha$ e $\\beta$ simultaneamente é <strong>aumentar o tamanho da amostra $n$</strong> (ou reduzir a variabilidade $\\sigma$).</p>"
        ),
        "language": "math",
        "code": """# Matriz de Decisão e Trade-off α × β (BM6 Cap. 12.2 & 12.7)
                    |   H₀ Verdadeira      |   H₀ Falsa (H₁ real)
--------------------+----------------------+-----------------------
Rejeitar H₀         | Erro Tipo I (α)      | Decisão Correta (1 - β) [Poder]
Não Rejeitar H₀     | Decisão Correta (1-α)| Erro Tipo II (β)

Fatores que AUMENTAM o Poder (1 - β) = P(Rejeitar H₀ | H₁):
  1. Aumentar n          -> reduz erro-padrão σ/√n, separando as curvas.
  2. Efeito maior |μ₁-μ₀| -> quanto maior a diferença real, mais fácil detectar.
  3. Aumentar α (ex. 1%->5%) -> alarga a região crítica, reduzindo β.
  4. Reduzir σ           -> menor ruído experimental melhora a razão sinal/ruído.""",
        "logicSteps": [
            "Fixe $\\alpha$ antes da coleta de dados (tipicamente $\\alpha = 0{,}05$ ou $0{,}01$) para limitar a taxa de Erro Tipo I.",
            "Para um $n$ fixo, há um trade-off inverso: diminuir $\\alpha$ aumenta $\\beta$ e reduz o poder $1-\\beta$.",
            "Para atingir alto poder (ex.: $1-\\beta \\ge 0{,}80$) mantendo $\\alpha$ baixo, dimensione previamente $n$."
        ],
        "pitfall": (
            "Achar que $\\alpha + \\beta = 1$ ou que $1 - \\alpha$ é a probabilidade de $H_0$ ser verdadeira. "
            "$\\alpha$ é condicional a $H_0$ verdadeira, enquanto $\\beta$ é condicional a $H_1$ verdadeira — vivem em cenários diferentes!"
        ),
        "memoryDiagram": {
            "caption": "Relações entre nível de significância α, erro β, poder (1 - β) e tamanho amostral n.",
            "cells": [
                {"idx": 0, "addr": "Sob H₀", "val": "α = P(Rej H₀ | H₀)", "tag": "Falso Positivo"},
                {"idx": 1, "addr": "Sob H₁", "val": "β = P(Não Rej H₀ | H₁)", "tag": "Falso Negativo"},
                {"idx": 2, "addr": "Sensibilidade", "val": "Poder = 1 - β", "tag": "Cresce com n e |μ₁ - μ₀|"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-2",
                "tabLabel": "Trade-off α vs β",
                "badge": "1D • Poder",
                "title": "Impacto de α e n sobre o poder estatístico (1 - β)",
                "desc": "Observe como alterações em α e n afetam β e o poder do teste.",
                "kind": "1d",
                "codeLines": [
                    "1. Cenário base: α = 0,05, n = 36 -> Poder (1-β) = 0,72",
                    "2. Reduzir α para 0,01 (n=36) -> β sobe, Poder cai para 0,48",
                    "3. Elevar amostra para n = 100 (α=0,01) -> EP cai, Poder sobe para 0,91"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"alpha": "0,05", "n": "36", "beta": "0,28", "poder": "0,72"},
                        "note": "Com n=36 e α=0,05, o teste detecta o efeito real em 72% das vezes.",
                        "cells": [
                            {"idx": 0, "addr": "α", "label": "Erro I", "val": "0,05", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "β", "label": "Erro II", "val": "0,28", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "1-β", "label": "Poder", "val": "0,72", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"alpha": "0,01", "n": "36", "beta": "0,52", "poder": "0,48"},
                        "note": "Ficar mais exigente em α (sem mudar n) encolhe a região crítica e eleva β.",
                        "cells": [
                            {"idx": 0, "addr": "α", "label": "Erro I", "val": "0,01", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "β", "label": "Erro II", "val": "0,52", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "1-β", "label": "Poder", "val": "0,48", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"alpha": "0,01", "n": "100", "beta": "0,09", "poder": "0,91"},
                        "note": "Aumentar n reduz o erro-padrão e melhora o poder mesmo com α rigoroso.",
                        "cells": [
                            {"idx": 0, "addr": "α", "label": "Erro I", "val": "0,01", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "β", "label": "Erro II", "val": "0,09", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "1-β", "label": "Poder", "val": "0,91", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-6-3",
        "num": "6.3",
        "title": "Região Crítica e os 5 Passos da Decisão Estatística",
        "pdfRef": "BM6 Cap. 12 (12.3–12.4, pp. 337-339; PDF pp. 354-356)",
        "summary": "Domine o roteiro clássico em 5 passos de Bussab & Morettin para construir a região crítica ($RC$) e decidir com rigor entre rejeitar ou não rejeitar $H_0$.",
        "conceptHtml": (
            "<p>Na abordagem clássica de Neyman-Pearson (BM6 Cap. 12.3–12.4), o espaço de valores possíveis da estatística de teste é particionado antes da análise em duas zonas: a <strong>Região Crítica ($RC$)</strong>, que reúne os valores extremos que levam à rejeição de $H_0$ com probabilidade total $\\alpha$ sob $H_0$, e a <strong>Região de Não-Rejeição</strong>.</p>"
            "<p>O roteiro padronizado em <strong>5 passos</strong> garante clareza metodológica em provas e auditorias:</p>"
            "<ol>"
            "<li><strong>Formular $H_0$ e $H_1$</strong> sobre o parâmetro populacional;</li>"
            "<li><strong>Escolher a estatística de teste</strong> adequada ($Z$, $t$, $\\chi^2$) e sua distribuição sob $H_0$;</li>"
            "<li><strong>Fixar $\\alpha$ e determinar a Região Crítica ($RC$)</strong> (pontos críticos $z_c$ ou $t_c$ na tabela);</li>"
            "<li><strong>Calcular o valor observado</strong> da estatística com os dados da amostra;</li>"
            "<li><strong>Tomar a decisão</strong>: se a estatística observada cair na $RC$, rejeita-se $H_0$; caso contrário, não se rejeita $H_0$.</li>"
            "</ol>"
            "<p><strong>Analogia:</strong> A Região Crítica é como o limite de velocidade em um radar: antes de o carro passar, define-se que qualquer velocidade acima de $v_c$ gera multa (rejeita a hipótese de condução regular).</p>"
            "<p><strong>Ponte com ADS:</strong> Em testes automatizados de regressão de performance em CI/CD, o limiar crítico $z_c$ atua como um <em>quality gate</em> fixo: se a latência padronizada do PR ultrapassar $z_c$, o pipeline bloqueia o deploy.</p>"
        ),
        "language": "math",
        "code": """# Roteiro dos 5 Passos (BM6 Cap. 12.4) — Exemplo Bilateral α = 0,05
Passo 1: H₀: μ = 50 ms  vs.  H₁: μ ≠ 50 ms
Passo 2: Estatística sob H₀ (σ = 8 ms, n = 16):
         Z = (X̄ - 50) / (8 / √16) = (X̄ - 50) / 2 ~ N(0, 1)
Passo 3: α = 0,05 bilateral -> α/2 = 0,025 em cada cauda
         Pontos críticos: z_c = ±1,96
         Região Crítica: RC = { z ∈ ℝ : z ≤ -1,96 ou z ≥ +1,96 }
Passo 4: Amostra observa x̄ = 54,4 ms
         z_obs = (54,4 - 50) / 2 = +2,20
Passo 5: Decisão: como +2,20 ≥ +1,96 (pertence à RC), REJEITAMOS H₀ ao nível de 5%.""",
        "logicSteps": [
            "Em teste bilateral com nível $\\alpha$, divida a área de rejeição em $\\alpha/2$ à esquerda e $\\alpha/2$ à direita ($\\pm z_{\\alpha/2}$).",
            "Em teste unilateral, concentre toda a área $\\alpha$ em uma única cauda ($+z_\\alpha$ à direita ou $-z_\\alpha$ à esquerda).",
            "Compare a estatística observada com o(s) ponto(s) crítico(s) para decidir de forma binária e objetiva."
        ],
        "pitfall": (
            "Esquecer de dividir $\\alpha$ por 2 ao buscar o valor crítico na tabela para um teste bilateral: usar $z_{0{,}05} = 1{,}645$ em vez de $z_{0{,}025} = 1{,}96$ dobra o Erro Tipo I de 5% para 10%."
        ),
        "memoryDiagram": {
            "caption": "Valores críticos clássicos na Normal Padrão Z para os níveis α mais cobrados.",
            "cells": [
                {"idx": 0, "addr": "α = 0,10", "val": "Uni: ±1,28 | Bi: ±1,645", "tag": "Z crítico"},
                {"idx": 1, "addr": "α = 0,05", "val": "Uni: ±1,645 | Bi: ±1,96", "tag": "Padrão ouro"},
                {"idx": 2, "addr": "α = 0,01", "val": "Uni: ±2,326 | Bi: ±2,576", "tag": "Alta rigidez"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-3",
                "tabLabel": "5 Passos na Prática",
                "badge": "1D • Região Crítica",
                "title": "Execução sequencial dos 5 passos com x̄ = 54,4 ms",
                "desc": "Acompanhe a construção da RC e o confronto final com z_obs = +2,20.",
                "kind": "1d",
                "codeLines": [
                    "Passo 1-2: H₀: μ=50, H₁: μ≠50, EP = 8/√16 = 2",
                    "Passo 3: α=0,05 bilateral -> RC = (-∞, -1,96] ∪ [1,96, +∞)",
                    "Passo 4-5: z_obs = (54,4-50)/2 = +2,20 ∈ RC -> Rejeita H₀"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"mu0": "50", "EP": "2,0", "H1": "μ ≠ 50"},
                        "note": "Definimos as hipóteses bilaterais e o erro-padrão EP = σ/√n = 2,0.",
                        "cells": [
                            {"idx": 0, "addr": "μ₀", "label": "Nula", "val": "50", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "EP", "label": "σ/√n", "val": "2,0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"alpha": "0,05", "z_c": "±1,96"},
                        "note": "Dividimos α=0,05 em 0,025 por cauda, fixando a barreira crítica em ±1,96.",
                        "cells": [
                            {"idx": 0, "addr": "RC-", "label": "Caud. Esq", "val": "≤ -1,96", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "RC+", "label": "Caud. Dir", "val": "≥ +1,96", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"z_obs": "+2,20", "decisao": "Rejeitar H₀"},
                        "note": "Como +2,20 ≥ +1,96, z_obs cai na Região Crítica e rejeitamos H₀.",
                        "cells": [
                            {"idx": 0, "addr": "z_obs", "label": "Observado", "val": "+2,20", "active": True, "ptrs": ["RC+"]},
                            {"idx": 1, "addr": "Decisão", "label": "Resultado", "val": "Rejeita H₀", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-6-4",
        "num": "6.4",
        "title": "Significância Estatística via p-valor (p ≤ α)",
        "pdfRef": "BM6 Cap. 12 (12.8, pp. 348-351; PDF pp. 365-368)",
        "summary": "Entenda a definição exata de $p$-valor (nível descritivo), como calculá-lo em testes uni e bilaterais e por que $p \\le \\alpha$ equivale à queda na região crítica.",
        "conceptHtml": (
            "<p>O <strong>$p$-valor</strong> (ou <em>nível descritivo</em>, BM6 Cap. 12.8) é a probabilidade, calculada <strong>supondo $H_0$ verdadeira</strong>, de obter uma estatística de teste tão ou mais extrema (na direção de $H_1$) quanto aquela efetivamente observada na amostra.</p>"
            "<p>Matematicamente, para uma estatística $Z_{\\text{obs}}$:</p>"
            "<ul>"
            "<li><strong>Unilateral à direita ($H_1: \\theta > \\theta_0$):</strong> $p\\text{-valor} = P(Z \\ge z_{\\text{obs}} \\mid H_0) = 1 - \\Phi(z_{\\text{obs}})$;</li>"
            "<li><strong>Unilateral à esquerda ($H_1: \\theta < \\theta_0$):</strong> $p\\text{-valor} = P(Z \\le z_{\\text{obs}} \\mid H_0) = \\Phi(z_{\\text{obs}})$;</li>"
            "<li><strong>Bilateral ($H_1: \\theta \\neq \\theta_0$):</strong> $p\\text{-valor} = 2 \\cdot P(Z \\ge |z_{\\text{obs}}| \\mid H_0) = 2[1 - \\Phi(|z_{\\text{obs}}|)]$.</li>"
            "</ul>"
            "<p><strong>Regra de ouro:</strong> Rejeitamos $H_0$ ao nível $\\alpha$ se e somente se <strong>$p\\text{-valor} \\le \\alpha$</strong>. Quanto menor o $p$-valor, mais forte é a evidência amostral contra $H_0$.</p>"
            "<p><strong>Analogia:</strong> O $p$-valor mede o quão \"surpreendente\" seria o resultado observado caso nada tivesse mudado ($H_0$). Um $p = 0{,}004$ significa que, se $H_0$ fosse real, esse desvio aconteceria por puro acaso em apenas $0{,}4\\%$ das amostras.</p>"
            "<p><strong>Ponte com ADS:</strong> Bibliotecas como <code>scipy.stats</code>, R e ferramentas de Testes A/B reportam diretamente o $p$-valor em vez de pedir um $\\alpha$ prévio, permitindo que qualquer engenheiro cheque instantaneamente se $p \\le 0{,}05$ ou $p \\le 0{,}01$.</p>"
        ),
        "language": "math",
        "code": """# Cálculo e Leitura do p-valor (BM6 Cap. 12.8)
Dado z_obs = -2,40 em um teste Z (usando Φ(2,40) = 0,9918):

1. Se H₁: μ < μ₀ (unilateral à esquerda):
   p-valor = P(Z ≤ -2,40) = Φ(-2,40) = 1 - 0,9918 = 0,0082
   Como 0,0082 ≤ 0,05 (e ≤ 0,01) -> Rejeita H₀ a 5% e até a 1%!

2. Se H₁: μ ≠ μ₀ (bilateral):
   p-valor = 2 · P(Z ≥ |-2,40|) = 2 · 0,0082 = 0,0164
   Como 0,0164 ≤ 0,05 -> Rejeita H₀ a 5%.
   Como 0,0164 > 0,01 -> NÃO rejeita H₀ a 1%!""",
        "logicSteps": [
            "Calcule a probabilidade da cauda além de $z_{\\text{obs}}$ segundo a direção de $H_1$; multiplique por 2 se o teste for bilateral.",
            "Compare diretamente o $p$-valor com o nível $\\alpha$: se $p\\text{-valor} \\le \\alpha$, rejeite $H_0$.",
            "Se $p\\text{-valor} > \\alpha$, não rejeite $H_0$ (a evidência amostral não basta para descartar o acaso)."
        ],
        "pitfall": (
            "Interpretar $p = 0{,}03$ como \"há 3% de probabilidade de $H_0$ ser verdadeira\" ou \"97% de chance de $H_1$ estar certa\". "
            "O $p$-valor é $P(\\text{dados tão ou mais extremos} \\mid H_0)$, NÃO $P(H_0 \\mid \\text{dados})$! Além disso, significância estatística ($p$ pequeno) com amostra gigantesca não garante relevância prática."
        ),
        "memoryDiagram": {
            "caption": "Fórmulas do p-valor em função da direção de H₁ e regra de decisão.",
            "cells": [
                {"idx": 0, "addr": "Unilateral >", "val": "p = 1 - Φ(z_obs)", "tag": "Cauda direita"},
                {"idx": 1, "addr": "Bilateral ≠", "val": "p = 2·[1 - Φ(|z_obs|)]", "tag": "Duas caudas"},
                {"idx": 2, "addr": "Decisão", "val": "p ≤ α → Rejeita H₀", "tag": "p > α → Não rejeita"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-4",
                "tabLabel": "Decisão via p-valor",
                "badge": "1D • p-valor",
                "title": "Comparando p-valor bilateral e unilateral contra α = 0,05 e 0,01",
                "desc": "Veja como z_obs = -2,40 gera p-valores diferentes conforme H₁.",
                "kind": "1d",
                "codeLines": [
                    "1. z_obs = -2,40 -> área de uma cauda = 1 - Φ(2,40) = 0,0082",
                    "2. Teste bilateral: p = 2 × 0,0082 = 0,0164",
                    "3. Comparação: 0,0164 ≤ 0,05 (Rejeita a 5%), mas 0,0164 > 0,01 (Mantém a 1%)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"z_obs": "-2,40", "cauda": "0,0082"},
                        "note": "Pela simetria da Normal, P(Z ≤ -2,40) = 1 - Φ(2,40) = 0,0082.",
                        "cells": [
                            {"idx": 0, "addr": "z_obs", "label": "Estatística", "val": "-2,40", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Cauda", "label": "1 cauda", "val": "0,0082", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"teste": "bilateral", "p_valor": "0,0164"},
                        "note": "Como H₁ é bilateral (≠), dobramos a cauda extrema: p = 0,0164.",
                        "cells": [
                            {"idx": 0, "addr": "Tipo", "label": "H₁", "val": "Bilateral ≠", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "p-valor", "label": "2 × cauda", "val": "0,0164", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"alpha_5": "Rejeita H₀", "alpha_1": "Não rejeita H₀"},
                        "note": "p = 0,0164 é menor que 0,05, porém maior que 0,01.",
                        "cells": [
                            {"idx": 0, "addr": "α=0,05", "label": "0,0164 ≤ 0,05", "val": "Rejeita H₀", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "α=0,01", "label": "0,0164 > 0,01", "val": "Não rejeita", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-6-5",
        "num": "6.5",
        "title": "Teste Z para a Média Populacional (σ Conhecido)",
        "pdfRef": "BM6 Cap. 12 (12.5, pp. 339-341; PDF pp. 356-358)",
        "summary": "Aplique o teste $Z$ para a média $\\mu$ quando o desvio-padrão populacional $\\sigma$ é conhecido, utilizando o Teorema Central do Limite para $n$ grande.",
        "conceptHtml": (
            "<p>Quando desejamos testar hipóteses sobre a média populacional $\\mu$ e o desvio-padrão populacional $\\sigma$ é <strong>conhecido</strong> (BM6 Cap. 12.5), e a população é Normal ou $n \\ge 30$ (pelo Teorema Central do Limite), a média amostral $\\bar{X}$ sob $H_0: \\mu = \\mu_0$ segue distribuição Normal com média $\\mu_0$ e erro-padrão $\\frac{\\sigma}{\\sqrt{n}}$.</p>"
            "<p>Padronizando $\\bar{X}$, obtemos a estatística de teste:</p>"
            "$$Z = \\frac{\\bar{X} - \\mu_0}{\\sigma / \\sqrt{n}} \\sim N(0, 1) \\quad (\\text{sob } H_0)$$"
            "<p><strong>Analogia:</strong> Imagine uma balança de fábrica cujo erro histórico $\\sigma$ já é conhecido por calibração. Para checar se um lote está desregulado ($\\mu \\neq \\mu_0$), você divide o desvio da média do lote pelo erro-padrão da média de $n$ medições.</p>"
            "<p><strong>Ponte com ADS:</strong> Em serviços com telemetria histórica consolidada (meses de logs garantindo $\\sigma = 15\\text{ ms}$ na latência de um endpoint), após um deploy testamos $n = 36$ requisições e aplicamos o Teste $Z$ para verificar se a média caiu abaixo do SLA $\\mu_0 = 120\\text{ ms}$.</p>"
        ),
        "language": "math",
        "code": """# Teste Z para a Média (σ conhecido) — BM6 Cap. 12.5
Dados: Endpoint com SLA μ₀ = 120 ms, σ = 15 ms (histórico conhecido).
Amostra após otimização: n = 36 requisições, média x̄ = 114 ms. Nível α = 0,05.

1. Hipóteses: H₀: μ = 120 ms  vs.  H₁: μ < 120 ms (unilateral à esquerda)
2. Erro-padrão da média:
   EP = σ / √n = 15 / √36 = 15 / 6 = 2,5 ms
3. Estatística Z observada:
   Z_obs = (114 - 120) / 2,5 = -6 / 2,5 = -2,40
4. Critério via Região Crítica (α = 0,05 esquerda):
   z_c = -1,645  ->  Como -2,40 < -1,645, z_obs ∈ RC -> REJEITAR H₀.
5. Critério via p-valor:
   p-valor = Φ(-2,40) = 0,0082 ≤ 0,05 -> REJEITAR H₀.
Conclusão: Há evidência estatística (p = 0,0082) de que a otimização reduziu a latência média.""",
        "logicSteps": [
            "Confirme que $\\sigma$ populacional foi fornecido (e a população é Normal ou $n \\ge 30$).",
            "Calcule o erro-padrão $EP = \\sigma / \\sqrt{n}$ — nunca use $\\sigma$ sem dividir por $\\sqrt{n}$!",
            "Calcule $Z_{\\text{obs}} = (\\bar{x} - \\mu_0) / EP$ e compare com o ponto crítico $z_c$ ou com o $p$-valor."
        ],
        "pitfall": (
            "Calcular o escore individual $Z = (\\bar{x} - \\mu_0) / \\sigma$ esquecendo o fator $\\sqrt{n}$ no denominador! "
            "A dispersão da média amostral $\\bar{X}$ é $\\sqrt{n}$ vezes menor que a dispersão de uma observação isolada."
        ),
        "memoryDiagram": {
            "caption": "Componentes do Teste Z para média com σ conhecido (n=36, σ=15, x̄=114, μ₀=120).",
            "cells": [
                {"idx": 0, "addr": "EP", "val": "15 / √36 = 2,5 ms", "tag": "Erro-padrão σ/√n"},
                {"idx": 1, "addr": "Z_obs", "val": "(114 - 120) / 2,5 = -2,40", "tag": "Estatística de teste"},
                {"idx": 2, "addr": "Decisão", "val": "p = 0,0082 ≤ 0,05", "tag": "Rejeita H₀"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-5",
                "tabLabel": "Cálculo do Teste Z",
                "badge": "1D • Teste Z",
                "title": "Passo a passo do Teste Z para latência de API",
                "desc": "Acompanhe EP, padronização Z_obs e comparação com z_c = -1,645.",
                "kind": "1d",
                "codeLines": [
                    "EP = σ / √n = 15 / √36 = 2,5",
                    "Z_obs = (x̄ - μ₀) / EP = (114 - 120) / 2,5 = -2,40",
                    "Comparar Z_obs = -2,40 com z_c = -1,645 (RC: Z ≤ -1,645)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"sigma": "15", "n": "36", "EP": "2,5"},
                        "note": "Dividimos σ = 15 por √36 = 6 para achar o erro-padrão da média.",
                        "cells": [
                            {"idx": 0, "addr": "σ", "label": "Desvio Pop.", "val": "15", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "√n", "label": "Raiz de 36", "val": "6", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "EP", "label": "σ/√n", "val": "2,5", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"xbar": "114", "mu0": "120", "Z_obs": "-2,40"},
                        "note": "A diferença -6 ms corresponde a -2,40 erros-padrão abaixo de μ₀.",
                        "cells": [
                            {"idx": 0, "addr": "Δ", "label": "x̄ - μ₀", "val": "-6,0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "EP", "label": "Denominador", "val": "2,5", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Z_obs", "label": "Estatística", "val": "-2,40", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"z_c": "-1,645", "p_valor": "0,0082", "decisao": "Rejeitar H₀"},
                        "note": "-2,40 está à esquerda de -1,645 (e p = 0,0082 ≤ 0,05): rejeitamos H₀.",
                        "cells": [
                            {"idx": 0, "addr": "Z_obs", "label": "Observado", "val": "-2,40", "active": True, "ptrs": ["RC"]},
                            {"idx": 1, "addr": "z_c", "label": "Limiar α=5%", "val": "-1,645", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Decisão", "label": "Conclusão", "val": "Rejeita H₀", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-6-6",
        "num": "6.6",
        "title": "Teste t de Student para a Média (σ Desconhecido)",
        "pdfRef": "BM6 Cap. 12 (12.10, pp. 355-357; PDF pp. 372-374)",
        "summary": "Substitua $\\sigma$ pelo desvio-padrão amostral $s$ quando a variância populacional é desconhecida, utilizando a distribuição $t$ de Student com $\\nu = n - 1$ graus de liberdade.",
        "conceptHtml": (
            "<p>Na prática de engenharia e ciência de dados, quase nunca conhecemos o desvio-padrão populacional verdadeiro $\\sigma$ (BM6 Cap. 12.10). Ao estimar $\\sigma$ pelo desvio-padrão amostral $s = \\sqrt{\\frac{\\sum (x_i - \\bar{x})^2}{n-1}}$, introduzimos incerteza adicional — especialmente em amostras pequenas ($n &lt; 30$) de população aproximadamente Normal.</p>"
            "<p>Por isso, a estatística de teste passa a seguir a <strong>distribuição $t$ de Student</strong> com $\\nu = n - 1$ graus de liberdade:</p>"
            "$$t = \\frac{\\bar{X} - \\mu_0}{S / \\sqrt{n}} \\sim t_{n-1} \\quad (\\text{sob } H_0)$$"
            "<p>A curva $t_{n-1}$ é simétrica em torno de zero (como a Normal Padrão), mas possui <strong>caudas mais pesadas</strong>, gerando valores críticos $|t_c|$ maiores que $|z_c|$. Conforme $n \\to \\infty$, $t_{n-1}$ converge para $N(0, 1)$.</p>"
            "<p><strong>Analogia:</strong> Medir uma distância com uma régua que você mesmo calibrou com poucos pontos (desvio $s$ estimado) exige uma margem de segurança maior (caudas mais largas da curva $t$) do que usar uma régua de referência de fábrica ($\\sigma$ conhecido).</p>"
            "<p><strong>Ponte com ADS:</strong> Ao rodar um benchmark local de um algoritmo em $n = 16$ execuções, você só dispõe da média $\\bar{x}$ e do desvio amostral $s$ medidos nessas 16 rodadas — logo, o teste correto é o <strong>Teste $t$ com $gl = 15$</strong>.</p>"
        ),
        "language": "math",
        "code": """# Teste t de Student (σ desconhecido) — BM6 Cap. 12.10
Dados: Tempo de compilação esperado μ₀ = 20 s. Amostra de n = 16 builds:
       x̄ = 23 s, desvio-padrão amostral s = 6 s. Nível α = 0,05 (bilateral).

1. Hipóteses: H₀: μ = 20 s  vs.  H₁: μ ≠ 20 s
2. Graus de liberdade: ν = n - 1 = 16 - 1 = 15
3. Erro-padrão estimado:
   EP = s / √n = 6 / √16 = 6 / 4 = 1,5 s
4. Estatística t observada:
   t_obs = (23 - 20) / 1,5 = 3 / 1,5 = +2,00
5. Ponto crítico na Tabela t (α/2 = 0,025, gl = 15):
   t_c = ±2,131
6. Decisão: Como |t_obs| = 2,00 < 2,131 (não caiu na RC), NÃO REJEITAMOS H₀ a 5%.
   (Nota: se fosse Teste Z indevido com z_c = 1,96, teria rejeitado H₀ por engano!)""",
        "logicSteps": [
            "Sempre que $\\sigma$ for desconhecido e você usar o desvio amostral $s$, adote a distribuição $t$ com $gl = n - 1$.",
            "Calcule $t_{\\text{obs}} = (\\bar{x} - \\mu_0) / (s / \\sqrt{n})$.",
            "Compare $|t_{\\text{obs}}|$ com o valor crítico $t_{\\alpha/2, n-1}$ (bilateral) ou $t_{\\alpha, n-1}$ (unilateral)."
        ],
        "pitfall": (
            "Usar o valor crítico da Normal Padrão ($z_c = 1{,}96$) quando $\\sigma$ é desconhecido em amostra pequena (como $n = 16$, onde $t_c = 2{,}131$), ou usar $n$ em vez de $n - 1$ nos graus de liberdade."
        ),
        "memoryDiagram": {
            "caption": "Comparação direta entre Teste Z (σ conhecido) e Teste t (σ desconhecido) para n = 16, α = 0,05 bilateral.",
            "cells": [
                {"idx": 0, "addr": "Estatística", "val": "t = (x̄ - μ₀) / (s / √n)", "tag": "Usa s amostral"},
                {"idx": 1, "addr": "Parâmetro gl", "val": "ν = n - 1 = 15", "tag": "Caudas mais pesadas"},
                {"idx": 2, "addr": "Limiar α=5%", "val": "t_c = ±2,131 (vs z_c=±1,96)", "tag": "t_obs=2,00 não rejeita"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-6",
                "tabLabel": "Teste t vs Z",
                "badge": "1D • Student t",
                "title": "Execução do Teste t para n = 16 builds (gl = 15)",
                "desc": "Veja como as caudas mais pesadas da distribuição t protegem contra falso positivo.",
                "kind": "1d",
                "codeLines": [
                    "1. gl = n - 1 = 15; EP = s / √n = 6 / 4 = 1,5",
                    "2. t_obs = (23 - 20) / 1,5 = +2,00",
                    "3. t_c(0,025; 15) = ±2,131 -> |2,00| < 2,131 -> Não rejeita H₀"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "16", "gl": "15", "s": "6", "EP": "1,5"},
                        "note": "Com σ desconhecido, calculamos gl = 15 e EP = s/√n = 1,5.",
                        "cells": [
                            {"idx": 0, "addr": "gl", "label": "n - 1", "val": "15", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "EP", "label": "s/√n", "val": "1,5", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"xbar": "23", "mu0": "20", "t_obs": "+2,00"},
                        "note": "O desvio de +3 s dividido por EP = 1,5 gera t_obs = +2,00.",
                        "cells": [
                            {"idx": 0, "addr": "t_obs", "label": "Estatística t", "val": "+2,00", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "gl", "label": "Distribuição", "val": "t₁₅", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"t_c": "±2,131", "decisao": "Não rejeitar H₀"},
                        "note": "Como 2,00 < 2,131, t_obs fica fora da RC (mesmo sendo > 1,96 da Normal!).",
                        "cells": [
                            {"idx": 0, "addr": "t_obs", "label": "Observado", "val": "+2,00", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "t_c", "label": "Crítico gl=15", "val": "±2,131", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "Decisão", "label": "Resultado", "val": "Não rejeita H₀", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-6-7",
        "num": "6.7",
        "title": "Teste de Hipóteses para a Proporção Populacional (p)",
        "pdfRef": "BM6 Cap. 12 (12.6, pp. 341-344; PDF pp. 358-361)",
        "summary": "Teste afirmações sobre proporções, taxas de conversão ou taxas de defeito ($p$) usando a aproximação Normal com o erro-padrão calculado sob $H_0$ ($p_0$).",
        "conceptHtml": (
            "<p>Para variáveis categóricas binárias (sucesso/fracasso, clique/não-clique, bug/ok), o parâmetro de interesse é a proporção populacional $p$. Dada uma amostra de tamanho $n$ com $k$ sucessos e proporção amostral $\\hat{p} = k/n$, quando $n p_0 \\ge 5$ e $n(1 - p_0) \\ge 5$ (BM6 Cap. 12.6), a distribuição amostral de $\\hat{p}$ sob $H_0: p = p_0$ é aproximadamente Normal:</p>"
            "$$Z = \\frac{\\hat{p} - p_0}{\\sqrt{\\dfrac{p_0(1 - p_0)}{n}}} \\sim N(0, 1) \\quad (\\text{sob } H_0)$$"
            "<p><strong>Diferença crucial frente ao Intervalo de Confiança:</strong> No IC para $p$, não há $p_0$, então o erro-padrão usa $\\hat{p}(1-\\hat{p})$. No <strong>Teste de Hipóteses</strong>, assumimos $H_0$ verdadeira para construir a distribuição nula, portanto o denominador <strong>obrigatoriamente usa $p_0(1 - p_0)$</strong>!</p>"
            "<p><strong>Analogia:</strong> Para auditar se uma moeda é honesta ($p_0 = 0{,}5$), medimos o quão distante o resultado está do comportamento de uma moeda justa ($\\sqrt{0{,}5 \\cdot 0{,}5 / n}$), não da própria proporção observada.</p>"
            "<p><strong>Ponte com ADS:</strong> Um SLA histórico garante taxa de erro de checkout $p_0 = 8\\%$ ($0{,}08$). Em $n = 400$ transações após uma atualização, ocorreram $k = 46$ erros ($\\hat{p} = 0{,}115$). Testando $H_0: p = 0{,}08$ vs. $H_1: p \\neq 0{,}08$, avaliamos se o salto é estatisticamente significativo.</p>"
        ),
        "language": "math",
        "code": """# Teste de Hipótese para Proporção p — BM6 Cap. 12.6
Dados: Taxa histórica de erro p₀ = 0,08. Amostra: n = 400 requisições, k = 46 erros.

1. Hipóteses: H₀: p = 0,08  vs.  H₁: p ≠ 0,08 (bilateral, α = 0,05)
2. Checar validade: n·p₀ = 400·0,08 = 32 ≥ 5  e  n·(1 - p₀) = 368 ≥ 5 (OK!)
3. Proporção amostral: p̂ = 46 / 400 = 0,115
4. Erro-padrão SOB H₀ (usando p₀, NÃO p̂!):
   EP₀ = √[ 0,08 · (1 - 0,08) / 400 ] = √(0,0736 / 400) = √0,000184 ≈ 0,01356
5. Estatística Z:
   Z_obs = (0,115 - 0,080) / 0,01356 = 0,035 / 0,01356 ≈ +2,58
6. Decisão (α = 0,05 bilateral -> z_c = ±1,96; p-valor ≈ 0,0099):
   Como +2,58 > +1,96 (e p = 0,0099 ≤ 0,05), REJEITAMOS H₀.""",
        "logicSteps": [
            "Verifique as condições da aproximação Normal: $n p_0 \\ge 5$ e $n(1 - p_0) \\ge 5$.",
            "Calcule o erro-padrão nulo $EP_0 = \\sqrt{p_0(1 - p_0)/n}$ usando $p_0$ da hipótese nula.",
            "Calcule $Z_{\\text{obs}} = (\\hat{p} - p_0) / EP_0$ e decida por região crítica ou $p$-valor."
        ],
        "pitfall": (
            "Substituir $p_0$ por $\\hat{p}$ dentro da raiz do erro-padrão $\\sqrt{\\hat{p}(1-\\hat{p})/n}$ ao executar um teste de hipóteses de 1 amostra. "
            "Essa troca pertence ao Intervalo de Confiança, não ao teste sob $H_0$."
        ),
        "memoryDiagram": {
            "caption": "Diferença entre erro-padrão no Teste de Hipótese (usa p₀) e no IC (usa p̂).",
            "cells": [
                {"idx": 0, "addr": "Amostra", "val": "p̂ = 46/400 = 0,115", "tag": "Estimativa pontual"},
                {"idx": 1, "addr": "EP sob H₀", "val": "√[p₀(1-p₀)/n] ≈ 0,01356", "tag": "Usa p₀ = 0,08"},
                {"idx": 2, "addr": "Z_obs", "val": "+2,58 (p = 0,0099)", "tag": "Rejeita H₀ a 5% e 1%"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-7",
                "tabLabel": "Teste Z de Proporção",
                "badge": "1D • Proporção",
                "title": "Passo a passo do teste para p₀ = 0,08 com n = 400",
                "desc": "Acompanhe o cálculo de p̂, EP₀ com p₀ e o valor Z_obs.",
                "kind": "1d",
                "codeLines": [
                    "1. p̂ = 46 / 400 = 0,115 (checar n·p₀ = 32 ≥ 5)",
                    "2. EP₀ = √(0,08 · 0,92 / 400) ≈ 0,01356",
                    "3. Z_obs = (0,115 - 0,08) / 0,01356 ≈ +2,58 -> p = 0,0099 ≤ 0,05"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"k": "46", "n": "400", "phat": "0,115"},
                        "note": "Calculamos p̂ = 0,115 e validamos que n·p₀ = 32 ≥ 5.",
                        "cells": [
                            {"idx": 0, "addr": "p̂", "label": "46/400", "val": "0,115", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "p₀", "label": "H₀", "val": "0,080", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p0": "0,08", "EP0": "0,01356"},
                        "note": "O erro-padrão sob H₀ usa obrigatoriamente p₀ = 0,08.",
                        "cells": [
                            {"idx": 0, "addr": "p₀(1-p₀)", "label": "Numerador", "val": "0,0736", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "EP₀", "label": "√(0,0736/400)", "val": "0,01356", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Z_obs": "+2,58", "p_valor": "0,0099", "decisao": "Rejeitar H₀"},
                        "note": "Z_obs = +2,58 supera +1,96 (e p = 0,0099 < 0,05): taxa de erro aumentou.",
                        "cells": [
                            {"idx": 0, "addr": "Z_obs", "label": "Estatística", "val": "+2,58", "active": True, "ptrs": ["RC"]},
                            {"idx": 1, "addr": "Decisão", "label": "Bilateral 5%", "val": "Rejeita H₀", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-6-8",
        "num": "6.8",
        "title": "Comparação de Duas Populações: Amostras Independentes vs. Pareadas",
        "pdfRef": "BM6 Cap. 13 (13.3–13.5, pp. 367-389; PDF pp. 384-406)",
        "summary": "Compare médias ($\\mu_1 - \\mu_2$) e proporções ($p_1 - p_2$) de dois grupos distinguindo corretamente delineamentos independentes (dois grupos separados) de delineamentos pareados (antes/depois com $d_i$ nas mesmas unidades).",
        "conceptHtml": (
            "<p>Em experimentos comparativos (BM6 Cap. 13), a primeira decisão estrutural é saber se as duas amostras são <strong>independentes</strong> ou <strong>dependentes (pareadas)</strong>:</p>"
            "<ul>"
            "<li><strong>Amostras Independentes (Cap. 13.3):</strong> elementos sorteados separadamente nos grupos 1 e 2 (ex.: usuários do grupo Controle vs. grupo Tratamento). Para médias normais com variâncias populacionais iguais desconhecidas, usa-se a variância combinada (<em>pooled</em>) $s_p^2 = \\frac{(n_1-1)s_1^2 + (n_2-1)s_2^2}{n_1+n_2-2}$ e estatística $t = \\frac{\\bar{x}_1 - \\bar{x}_2}{s_p\\sqrt{1/n_1 + 1/n_2}}$ com $gl = n_1 + n_2 - 2$ (ou aproximação de Welch se variâncias diferirem).</li>"
            "<li><strong>Amostras Pareadas / Dependentes (Cap. 13.4):</strong> cada par $(x_{1i}, x_{2i})$ vem da <em>mesma unidade experimental</em> (ex.: mesma consulta SQL medida antes e depois do índice). Reduzimos o problema a uma única amostra das <strong>diferenças</strong> $d_i = x_{1i} - x_{2i}$ e aplicamos um Teste $t$ de 1 amostra para $\\mu_d$: $t = \\frac{\\bar{d} - 0}{s_d / \\sqrt{n}}$ com $gl = n - 1$.</li>"
            "<li><strong>Duas Proporções Independentes (Cap. 13.5):</strong> para testar $H_0: p_1 = p_2$, usa-se a proporção combinada $\\hat{p} = \\frac{k_1 + k_2}{n_1 + n_2}$ no erro-padrão $EP = \\sqrt{\\hat{p}(1-\\hat{p})(\\frac{1}{n_1} + \\frac{1}{n_2})}$.</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Comparar 20 alunos aleatórios com método A contra 20 outros alunos com método B é <em>independente</em>. Medir a nota dos <em>mesmos</em> 20 alunos antes e depois de uma revisão é <em>pareado</em> — o pareamento elimina a variação individual entre pessoas!</p>"
            "<p><strong>Ponte com ADS:</strong> Um benchmark executando 5 queries específicas antes e depois de criar um índice em PostgreSQL é <strong>pareado</strong> ($gl = 4$), aumentando muito o poder de detecção por remover a diferença de complexidade entre queries.</p>"
        ),
        "language": "math",
        "code": """# Comparação de 2 Populações — Independente vs. Pareado (BM6 Cap. 13.3–13.4)

A) Independentes (variâncias iguais, n₁ = 10, n₂ = 10):
   Servidor A: x̄₁ = 48 ms, s₁ = 6 ms  |  Servidor B: x̄₂ = 42 ms, s₂ = 6 ms
   s_p² = [9·36 + 9·36] / (10 + 10 - 2) = 36  =>  s_p = 6 ms
   EP = 6 · √(1/10 + 1/10) = 6 · √0,2 ≈ 2,6833 ms
   t_obs = (48 - 42) / 2,6833 ≈ +2,236,  gl = 18  (t_{0,025;18} = 2,101 -> Rejeita H₀!)

B) Pareado (mesmas n = 5 queries SQL antes vs. depois do índice):
   Diferenças d_i = Antes - Depois = [12, 18, 10, 14, 16] ms
   d̄ = 14,0 ms;  s_d² = [(12-14)²+(18-14)²+(10-14)²+(14-14)²+(16-14)²] / 4 = 40/4 = 10
   EP_d = √(10 / 5) = √2 ≈ 1,4142 ms
   t_obs = (14,0 - 0) / 1,4142 ≈ +9,900,  gl = 5 - 1 = 4  (t_{0,025;4} = 2,776 -> Rejeita H₀!)""",
        "logicSteps": [
            "Identifique se há pareamento natural (mesmo usuário, mesma query, antes/depois) ou dois grupos independentes.",
            "Se pareado, compute $d_i = x_{1i} - x_{2i}$ e aplique Teste $t$ de 1 amostra com $gl = n - 1$ sobre $\\bar{d}$ e $s_d$.",
            "Se independente para médias, use $gl = n_1 + n_2 - 2$ (variâncias iguais) ou Welch; para proporções, use $\\hat{p}$ combinada sob $H_0: p_1 = p_2$."
        ],
        "pitfall": (
            "Aplicar o Teste $t$ para amostras independentes em dados pareados (ou vice-versa). "
            "Tratar dados pareados como independentes desperdiça o controle da variabilidade intra-sujeito e reduz drasticamente o poder estatístico."
        ),
        "memoryDiagram": {
            "caption": "Resumo dos testes para 2 populações (BM6 Cap. 13.3–13.5).",
            "cells": [
                {"idx": 0, "addr": "2 Médias Indep.", "val": "gl = n₁ + n₂ - 2", "tag": "Variância combinada s_p²"},
                {"idx": 1, "addr": "2 Médias Pareado", "val": "gl = n - 1 (sobre d_i)", "tag": "Remove efeito de bloco"},
                {"idx": 2, "addr": "2 Proporções", "val": "Z com p̂ = (k₁+k₂)/(n₁+n₂)", "tag": "Sob H₀: p₁ = p₂"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-8",
                "tabLabel": "Teste t Pareado",
                "badge": "1D • Pareamento",
                "title": "Redução de dados pareados a diferenças dᵢ em 5 queries SQL",
                "desc": "Acompanhe como as diferenças individuais produzem t_obs = 9,90 com gl = 4.",
                "kind": "1d",
                "codeLines": [
                    "1. d = [12, 18, 10, 14, 16] -> d̄ = 14,0 ms",
                    "2. s_d² = (4+16+16+0+4)/4 = 10 -> EP_d = √(10/5) ≈ 1,4142",
                    "3. t_obs = 14,0 / 1,4142 ≈ 9,90 (gl = 4; t_c = 2,776 -> Rejeita H₀)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n_pares": "5", "d_bar": "14,0 ms"},
                        "note": "Transformamos os 5 pares (antes, depois) em 5 diferenças dᵢ e obtemos d̄ = 14,0.",
                        "cells": [
                            {"idx": 0, "addr": "d₁..d₅", "label": "Diferenças", "val": "[12,18,10,14,16]", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "d̄", "label": "Média dif.", "val": "14,0 ms", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"sd2": "10,0", "EP_d": "1,4142"},
                        "note": "Calculamos a variância das diferenças s_d² = 10 e EP_d = √(10/5) ≈ 1,4142.",
                        "cells": [
                            {"idx": 0, "addr": "s_d²", "label": "Var. dif.", "val": "10,0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "EP_d", "label": "s_d / √5", "val": "1,4142", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"t_obs": "9,90", "gl": "4", "decisao": "Rejeitar H₀"},
                        "note": "t_obs = 9,90 supera largamente t_c = 2,776 (gl=4): ganho real comprovado.",
                        "cells": [
                            {"idx": 0, "addr": "t_obs", "label": "Estatística", "val": "9,90", "active": True, "ptrs": ["RC"]},
                            {"idx": 1, "addr": "gl", "label": "n - 1", "val": "4", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Decisão", "label": "α=5%", "val": "Rejeita H₀", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-6-9",
        "num": "6.9",
        "title": "Teste Qui-Quadrado (χ²) de Aderência e Independência",
        "pdfRef": "BM6 Cap. 14 (14.1–14.4, pp. 399-411; PDF pp. 416-428)",
        "summary": "Avalie variáveis categóricas e tabelas de contingência usando a estatística $\\chi^2 = \\sum \\frac{(O_i - E_i)^2}{E_i}$ para testar aderência a um modelo ou independência entre atributos.",
        "conceptHtml": (
            "<p>Quando os dados estão agrupados em <strong>contagens por categoria</strong> (BM6 Cap. 14), comparamos as frequências observadas ($O_i$) com as frequências esperadas ($E_i$) sob $H_0$ por meio da estatística <strong>Qui-Quadrado de Pearson</strong>:</p>"
            "$$\\chi^2_{\\text{obs}} = \\sum_{i} \\frac{(O_i - E_i)^2}{E_i}$$"
            "<ul>"
            "<li><strong>Teste de Aderência (Cap. 14.2):</strong> verifica se uma amostra adere a uma distribuição teórica especificada ($H_0$: as probabilidades das $k$ categorias são $p_1, \\dots, p_k$, com $E_i = N \\cdot p_i$). Possui $gl = k - 1 - m$ ($m$ = número de parâmetros estimados a partir da amostra).</li>"
            "<li><strong>Teste de Independência (Cap. 14.4):</strong> analisa uma tabela de contingência com $r$ linhas e $c$ colunas ($H_0$: as duas variáveis qualitativas são independentes). Cada frequência esperada é $E_{ij} = \\frac{\\text{Total Linha } i \\times \\text{Total Coluna } j}{N}$, com graus de liberdade $gl = (r - 1)(c - 1)$.</li>"
            "</ul>"
            "<p>A região crítica do teste $\\chi^2$ é sempre <strong>unilateral à direita</strong> ($\\chi^2_{\\text{obs}} \\ge \\chi^2_{\\alpha, gl}$), pois desvios grandes em qualquer direção elevam $(O_i - E_i)^2$. Para boa aproximação, recomenda-se que todas as frequências esperadas satisfaçam $E_i \\ge 5$.</p>"
            "<p><strong>Analogia:</strong> Em um dado viciado, se você joga $600$ vezes, espera $E_i = 100$ em cada face. O $\\chi^2$ soma os quadrados relativos das discrepâncias entre o que caiu e o que deveria cair se o dado fosse honesto.</p>"
            "<p><strong>Ponte com ADS:</strong> Testar se um <em>load balancer</em> distribui $N = 200$ requisições uniformemente entre 4 réplicas ($E_i = 50$, aderência $gl=3$) ou verificar se a taxa de <em>cache hit/miss</em> independe do algoritmo LRU vs. LFU (tabela $2 \\times 2$, independência $gl=1$).</p>"
        ),
        "language": "math",
        "code": """# Testes Qui-Quadrado (χ²) — BM6 Cap. 14.2 & 14.4

1. Aderência (Load Balancer em 4 réplicas, N = 200 reqs, H₀: uniforme 25% cada):
   Esperado E_i = 200 × 0,25 = 50 em cada réplica.
   Observado O = [62, 44, 52, 42]
   χ² = (62-50)²/50 + (44-50)²/50 + (52-50)²/50 + (42-50)²/50
      = 144/50 + 36/50 + 4/50 + 64/50 = 248/50 = 4,96
   gl = 4 - 1 = 3. Como χ²_{0,05; 3} = 7,815 e 4,96 < 7,815 -> NÃO rejeita H₀.

2. Independência (Algoritmo de Cache × Resultado, tabela 2×2, N = 200):
   LRU: 75 Hit, 25 Miss (100) | LFU: 55 Hit, 45 Miss (100) -> Totais col: 130 Hit, 70 Miss
   Esperados: E_Hit = 100·130/200 = 65 ; E_Miss = 100·70/200 = 35 (todos ≥ 5!)
   χ² = (75-65)²/65 + (25-35)²/35 + (55-65)²/65 + (45-35)²/35
      = 200/65 + 200/35 ≈ 3,0769 + 5,7143 = 8,7912
   gl = (2-1)(2-1) = 1. Como χ²_{0,05; 1} = 3,841 e 8,7912 > 3,841 -> REJEITA H₀!""",
        "logicSteps": [
            "Calcule as frequências esperadas $E_i = N p_i$ (aderência) ou $E_{ij} = (L_i \\cdot C_j)/N$ (independência) e confira se $E_{ij} \\ge 5$.",
            "Some $(O - E)^2 / E$ sobre todas as células (sempre usando contagens absolutas, nunca porcentagens).",
            "Compare $\\chi^2_{\\text{obs}}$ com $\\chi^2_{\\alpha, gl}$ na cauda direita ($gl = k - 1$ na aderência sem estimação, ou $(r-1)(c-1)$ na independência)."
        ],
        "pitfall": (
            "Aplicar a fórmula $(O - E)^2 / E$ sobre <strong>porcentagens</strong> em vez de <strong>contagens absolutas</strong>! "
            "Como $\\chi^2$ escala proporcionalmente com $N$, usar porcentagens reduz artificialmente a estatística quando $N > 100$ e invalida o teste."
        ),
        "memoryDiagram": {
            "caption": "Fórmula e graus de liberdade do Qui-Quadrado de Aderência e Independência.",
            "cells": [
                {"idx": 0, "addr": "Estatística", "val": "χ² = Σ (O - E)² / E", "tag": "Sempre contagens absolutas"},
                {"idx": 1, "addr": "Aderência", "val": "gl = k - 1 - m", "tag": "E_i = N · p_i ≥ 5"},
                {"idx": 2, "addr": "Independência", "val": "gl = (r - 1)(c - 1)", "tag": "E_ij = (L_i · C_j) / N"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-9",
                "tabLabel": "Tabela 2×2 χ²",
                "badge": "1D • Qui-Quadrado",
                "title": "Teste χ² de independência entre Cache (LRU/LFU) e Hit/Miss",
                "desc": "Acompanhe o cálculo de E_ij, a soma das discrepâncias e a decisão com gl = 1.",
                "kind": "1d",
                "codeLines": [
                    "1. Esperados sob H₀: E_Hit = (100×130)/200 = 65; E_Miss = (100×70)/200 = 35",
                    "2. Soma χ² = 100/65 + 100/35 + 100/65 + 100/35 = 8,7912",
                    "3. gl = (2-1)(2-1) = 1 -> χ²_c(0,05;1) = 3,841 -> 8,7912 > 3,841 -> Rejeita H₀"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"N": "200", "E_Hit": "65", "E_Miss": "35"},
                        "note": "Todas as frequências esperadas (65 e 35) atendem à condição E ≥ 5.",
                        "cells": [
                            {"idx": 0, "addr": "E_Hit", "label": "Esperado Hit", "val": "65", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "E_Miss", "label": "Esperado Miss", "val": "35", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"dif": "±10", "chi2_obs": "8,7912"},
                        "note": "Cada célula contribui com (O-E)²/E; a soma resulta em χ²_obs = 8,7912.",
                        "cells": [
                            {"idx": 0, "addr": "Hits", "label": "2×(100/65)", "val": "3,0769", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Misses", "label": "2×(100/35)", "val": "5,7143", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "χ²_obs", "label": "Soma", "val": "8,7912", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"gl": "1", "chi2_crit": "3,841", "decisao": "Rejeitar H₀"},
                        "note": "8,7912 supera 3,841 na cauda direita: há associação entre algoritmo e taxa de hit.",
                        "cells": [
                            {"idx": 0, "addr": "χ²_obs", "label": "Observado", "val": "8,7912", "active": True, "ptrs": ["RC"]},
                            {"idx": 1, "addr": "χ²_c", "label": "gl=1, α=5%", "val": "3,841", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Decisão", "label": "Conclusão", "val": "Rejeita H₀", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-6-10",
        "num": "6.10",
        "title": "Diagrama de Dispersão e Covariância Amostral",
        "pdfRef": "BM6 Cap. 4 (4.5, pp. 80-85; PDF pp. 97-102); Cap. 8 (8.4, pp. 214-219; PDF pp. 231-236)",
        "summary": "Explore a associação entre duas variáveis quantitativas $(X, Y)$ por meio do diagrama de dispersão e da covariância amostral $s_{xy}$, compreendendo o papel dos quadrantes em torno de $(\\bar{x}, \\bar{y})$.",
        "conceptHtml": (
            "<p>Para investigar a relação conjunta entre duas variáveis quantitativas $X$ e $Y$ (BM6 Cap. 4.5), o primeiro passo exploratório obrigatório é plotar o <strong>diagrama de dispersão</strong> (<em>scatter plot</em>) dos $n$ pares $(x_i, y_i)$. Ele revela tendência linear, curvas não lineares, agrupamentos e <em>outliers</em>.</p>"
            "<p>Numericamente, traçando os eixos auxiliares em $(\\bar{x}, \\bar{y})$, dividimos o plano em 4 quadrantes. Pontos nos quadrantes I ($x_i > \\bar{x}, y_i > \\bar{y}$) e III ($x_i < \\bar{x}, y_i < \\bar{y}$) têm produto $(x_i - \\bar{x})(y_i - \\bar{y}) > 0$; pontos nos quadrantes II e IV têm produto negativo. A <strong>covariância amostral</strong> mede a média desses produtos:</p>"
            "$$s_{xy} = \\frac{1}{n - 1}\\sum_{i=1}^{n}(x_i - \\bar{x})(y_i - \\bar{y}) = \\frac{S_{xy}}{n - 1}$$"
            "<p><strong>Limitação da covariância:</strong> embora o <em>sinal</em> de $s_{xy}$ indique a direção da associação linear (positiva se $s_{xy} > 0$, negativa se $s_{xy} < 0$), sua <strong>magnitude depende das unidades de medida</strong> de $X$ e $Y$ (ex.: passar $Y$ de segundos para milissegundos multiplica $s_{xy}$ por $1000$!).</p>"
            "<p><strong>Analogia:</strong> A covariância mede se dois corredores aceleram juntos ou em direções opostas, mas o número bruto muda se você medir a velocidade de um em km/h e a do outro em m/s.</p>"
            "<p><strong>Ponte com ADS:</strong> Ao cruzar o número de <code>JOIN</code>s de uma consulta SQL ($X$) com o tempo de execução em ms ($Y$), obtemos $s_{xy} > 0$, indicando co-variação crescente que motiva normalizar a medida pela correlação de Pearson.</p>"
        ),
        "language": "math",
        "code": """# Covariância Amostral s_xy — Dataset Padrão de Queries SQL (BM6 Cap. 4.5)
Pares (x = nº de JOINs, y = latência em ms):
  (1, 14), (2, 16), (3, 18), (4, 22), (5, 30)

1. Médias:
   x̄ = (1+2+3+4+5) / 5 = 3,0
   ȳ = (14+16+18+22+30) / 5 = 100 / 5 = 20,0

2. Tabela de desvios e produtos cruzados:
   x_i | y_i | (x_i - 3) | (y_i - 20) | (x_i - 3)(y_i - 20)
   ----+-----+-----------+------------+--------------------
    1  | 14  |    -2     |     -6     |   +12  (Quadrante III)
    2  | 16  |    -1     |     -4     |    +4  (Quadrante III)
    3  | 18  |     0     |     -2     |     0
    4  | 22  |    +1     |     +2     |    +2  (Quadrante I)
    5  | 30  |    +2     |    +10     |   +20  (Quadrante I)
   Soma S_xy = 12 + 4 + 0 + 2 + 20 = +38,0

3. Covariância amostral (dividir por n - 1 = 4):
   s_xy = S_xy / (n - 1) = 38,0 / 4 = +9,5""",
        "logicSteps": [
            "Visualize primeiro o diagrama de dispersão para verificar se a relação parece linear (e não em U ou exponencial).",
            "Calcule os desvios $(x_i - \\bar{x})$ e $(y_i - \\bar{y})$, some seus produtos para obter $S_{xy}$ e divida por $n - 1$ para achar $s_{xy}$.",
            "Use $s_{xy}$ apenas para identificar o sinal da tendência linear, pois sua escala muda ao trocar unidades."
        ],
        "pitfall": (
            "Achar que covariância $s_{xy} = 0$ implica independência estatística entre $X$ e $Y$! "
            "Uma relação perfeitamente determinística e não linear (ex.: $Y = X^2$ simétrica em torno de $0$) possui covariância exatamente zero, pois os produtos positivos e negativos se cancelam."
        ),
        "memoryDiagram": {
            "caption": "Componentes de cálculo da covariância amostral s_xy para os 5 pares de queries.",
            "cells": [
                {"idx": 0, "addr": "Centro", "val": "(x̄, ȳ) = (3,0; 20,0)", "tag": "Origem dos quadrantes"},
                {"idx": 1, "addr": "S_xy", "val": "Σ (x_i - x̄)(y_i - ȳ) = +38", "tag": "Soma de produtos"},
                {"idx": 2, "addr": "s_xy", "val": "38 / (5 - 1) = +9,5", "tag": "Dependente de escala"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-10",
                "tabLabel": "Produtos Cruzados",
                "badge": "1D • Covariância",
                "title": "Acumulando S_xy e obtendo s_xy = 9,5 nos 5 pares",
                "desc": "Acompanhe como os quadrantes I e III somam positivamente em S_xy.",
                "kind": "1d",
                "codeLines": [
                    "1. Médias x̄ = 3, ȳ = 20",
                    "2. Soma Q-III (i=1,2): (-2)(-6) + (-1)(-4) = 12 + 4 = 16",
                    "3. Soma Q-I (i=4,5): (+1)(+2) + (+2)(+10) = 2 + 20 = 22 -> S_xy = 38",
                    "4. Covariância amostral: s_xy = 38 / (5 - 1) = 9,5"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"x_bar": "3,0", "y_bar": "20,0", "S_xy": "0"},
                        "note": "Determinamos o centro (x̄, ȳ) = (3, 20) para medir os desvios.",
                        "cells": [
                            {"idx": 0, "addr": "x̄", "label": "Média X", "val": "3,0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "ȳ", "label": "Média Y", "val": "20,0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"Q_III": "+16", "S_xy": "16"},
                        "note": "Os dois primeiros pares estão abaixo das médias (Q-III): produto (-)(-) = +16.",
                        "cells": [
                            {"idx": 0, "addr": "i=1", "label": "(-2)(-6)", "val": "+12", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "i=2", "label": "(-1)(-4)", "val": "+4", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Q_I": "+22", "S_xy": "38"},
                        "note": "Os pares i=4 e i=5 estão no Q-I (+)(+) = +22; acumulado S_xy = 38.",
                        "cells": [
                            {"idx": 0, "addr": "i=4", "label": "(+1)(+2)", "val": "+2", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "i=5", "label": "(+2)(+10)", "val": "+20", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "S_xy", "label": "Total", "val": "+38", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"n-1": "4", "s_xy": "9,5"},
                        "note": "Dividindo S_xy = 38 por n-1 = 4, obtemos s_xy = +9,5.",
                        "cells": [
                            {"idx": 0, "addr": "s_xy", "label": "Covariância", "val": "+9,5", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-6-11",
        "num": "6.11",
        "title": "Coeficiente de Correlação Linear de Pearson (r): Força e Direção",
        "pdfRef": "BM6 Cap. 4 (4.5, pp. 80-85; PDF pp. 97-102); Cap. 14 (14.5, pp. 411-414; PDF pp. 428-431)",
        "summary": "Padronize a covariância para obter o coeficiente de correlação linear de Pearson $r \\in [-1, +1]$, adimensional e invariante a mudanças de escala linear positiva.",
        "conceptHtml": (
            "<p>Para eliminar a dependência das unidades de medida da covariância, dividimos $s_{xy}$ pelo produto dos desvios-padrão amostrais $s_x \\cdot s_y$ (BM6 Cap. 4.5). O resultado é o <strong>coeficiente de correlação linear de Pearson ($r$)</strong>:</p>"
            "$$r = \\frac{s_{xy}}{s_x \\cdot s_y} = \\frac{S_{xy}}{\\sqrt{S_{xx} \\cdot S_{yy}}} = \\frac{\\sum (x_i - \\bar{x})(y_i - \\bar{y})}{\\sqrt{\\sum (x_i - \\bar{x})^2 \\cdot \\sum (y_i - \\bar{y})^2}}$$"
            "<p><strong>Propriedades fundamentais de $r$:</strong></p>"
            "<ul>"
            "<li><strong>Intervalo limitado:</strong> $-1 \\le r \\le +1$ sempre (pela desigualdade de Cauchy-Schwarz).</li>"
            "<li><strong>Adimensional e invariante:</strong> multiplicar $X$ por $a > 0$ ou somar constantes ($X' = aX + b$, $Y' = cY + d$) mantém $|r|$ idêntico (inverte apenas o sinal se $a$ e $c$ tiverem sinais opostos).</li>"
            "<li><strong>Extremos:</strong> $r = +1$ ou $r = -1$ ocorrem exclusivamente quando todos os pontos pertencem exatamente a uma reta crescente ou decrescente. $r \\approx 0$ indica ausência de associação <em>linear</em>.</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Enquanto a covariância dá a inclinação em unidades mistas, o coeficiente $r$ é uma \"nota padronizada\" entre $-100\\%$ e $+100\\%$ do quão alinhados em reta os pontos estão.</p>"
            "<p><strong>Ponte com ADS:</strong> Em <em>feature selection</em> de Machine Learning e análise de capacidade de servidores, $r$ permite comparar no mesmo padrão se a latência se correlaciona mais fortemente com nº de <code>JOIN</code>s ($r = 0{,}95$) ou com uso de CPU ($r = 0{,}72$).</p>"
        ),
        "language": "math",
        "code": """# Correlação Linear de Pearson (r) — Dataset (1,14), (2,16), (3,18), (4,22), (5,30)
Já temos: x̄ = 3, ȳ = 20, S_xy = 38.

1. Soma dos quadrados em X (S_xx):
   S_xx = (-2)² + (-1)² + 0² + 1² + 2² = 4 + 1 + 0 + 1 + 4 = 10

2. Soma dos quadrados em Y (S_yy):
   S_yy = (-6)² + (-4)² + (-2)² + 2² + 10² = 36 + 16 + 4 + 4 + 100 = 160

3. Coeficiente r de Pearson:
   r = S_xy / √(S_xx · S_yy)
     = 38 / √(10 · 160)
     = 38 / √1600
     = 38 / 40
     = +0,95  (correlação linear positiva muito forte!)

Nota: Se converter y de ms para segundos (y' = y / 1000), S_yy cai 10⁶ vezes e
S_xy cai 10³ vezes, mas r continua exatamente +0,95.""",
        "logicSteps": [
            "Calcule $S_{xx} = \\sum (x_i - \\bar{x})^2$, $S_{yy} = \\sum (y_i - \\bar{y})^2$ e $S_{xy} = \\sum (x_i - \\bar{x})(y_i - \\bar{y})$.",
            "Aplique $r = S_{xy} / \\sqrt{S_{xx} \\cdot S_{yy}}$ (equivalente a $s_{xy} / (s_x s_y)$) e confira que $-1 \\le r \\le 1$.",
            "Interprete o sinal (direção positiva/negativa) e o módulo (proximidade de uma relação estritamente linear)."
        ],
        "pitfall": (
            "Confundir a força da correlação $r$ com a inclinação da reta! Uma reta quase horizontal com pontos perfeitamente alinhados tem $r = +1{,}00$ mesmo com inclinação pequena, enquanto pontos espalhados ao redor de uma reta muito íngreme podem ter $r = 0{,}40$."
        ),
        "memoryDiagram": {
            "caption": "Cálculo exato de r = 0,95 a partir de S_xx, S_yy e S_xy.",
            "cells": [
                {"idx": 0, "addr": "S_xx | S_yy", "val": "10 | 160", "tag": "Somas de quadrados"},
                {"idx": 1, "addr": "√(S_xx·S_yy)", "val": "√1600 = 40", "tag": "Denominador"},
                {"idx": 2, "addr": "Pearson r", "val": "38 / 40 = +0,95", "tag": "Adimensional ∈ [-1, 1]"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-11",
                "tabLabel": "Fórmula de Pearson",
                "badge": "1D • Correlação r",
                "title": "Calculando r = 0,95 passo a passo",
                "desc": "Acompanhe S_xx, S_yy e a normalização de S_xy = 38.",
                "kind": "1d",
                "codeLines": [
                    "1. S_xx = 4 + 1 + 0 + 1 + 4 = 10",
                    "2. S_yy = 36 + 16 + 4 + 4 + 100 = 160",
                    "3. r = 38 / √(10 × 160) = 38 / 40 = +0,95"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"S_xx": "10", "s_x": "√2,5"},
                        "note": "Somamos os quadrados dos desvios de X para obter S_xx = 10.",
                        "cells": [
                            {"idx": 0, "addr": "S_xx", "label": "Σ(x-x̄)²", "val": "10", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "S_xy", "label": "Prévia", "val": "38", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"S_yy": "160", "prod": "1600"},
                        "note": "Somamos os quadrados dos desvios de Y: S_yy = 160; S_xx · S_yy = 1600.",
                        "cells": [
                            {"idx": 0, "addr": "S_yy", "label": "Σ(y-ȳ)²", "val": "160", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "√prod", "label": "√1600", "val": "40", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"r": "+0,95", "forca": "Forte positiva"},
                        "note": "r = 38 / 40 = +0,95 indica forte associação linear positiva.",
                        "cells": [
                            {"idx": 0, "addr": "r", "label": "Pearson", "val": "+0,95", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Intervalo", "label": "Validade", "val": "-1 ≤ r ≤ 1", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-6-12",
        "num": "6.12",
        "title": "Correlação Não Implica Causalidade (Variáveis Confundidoras)",
        "pdfRef": "BM6 Cap. 4 (4.1 & 4.5, pp. 68-70, 80-85; PDF pp. 85-87, 97-102)",
        "summary": "Aprenda a distinguir associação estatística ($r$) de relação causal ($X \\to Y$), identificando variáveis confundidoras ($Z$), causalidade reversa, correlação espúria e o Paradoxo de Simpson.",
        "conceptHtml": (
            "<p>Um dos erros mais graves na análise de dados é concluir que $X$ <em>causa</em> $Y$ apenas porque $r(X, Y)$ é alto (BM6 Cap. 4.1 e 4.5). Quando observamos forte correlação entre $X$ e $Y$ em dados observacionais, existem quatro explicações possíveis:</p>"
            "<ol>"
            "<li><strong>Causalidade direta:</strong> $X \\to Y$;</li>"
            "<li><strong>Causalidade reversa:</strong> $Y \\to X$;</li>"
            "<li><strong>Variável Confundidora (<em>Confounder</em>):</strong> uma terceira variável oculta $Z$ causa simultaneamente $X$ e $Y$ ($X \\leftarrow Z \\to Y$), criando associação artificial entre $X$ e $Y$;</li>"
            "<li><strong>Coincidência / Correlação espúria:</strong> séries temporais com tendência crescente simultânea (ex.: vendas de smartphones e consumo de energia elétrica ao longo da década).</li>"
            "</ol>"
            "<p><strong>Analogia:</strong> Vendas de sorvete ($X$) e casos de afogamento em praias ($Y$) têm correlação positiva forte ($r \\approx 0{,}85$). Proibir sorvetes não salva banhistas — a <strong>variável confundidora $Z$</strong> é a <em>temperatura / verão</em>, que aumenta ambos!</p>"
            "<p><strong>Ponte com ADS:</strong> Logs mostram $r = 0{,}88$ entre número de alertas enviados pelo Slack ($X$) e queda de receita horária ($Y$). A causa comum ($Z$) é uma falha na nuvem que gera simultaneamente alertas e perda de vendas. Apenas <strong>experimentos controlados randomizados (Testes A/B)</strong> neutralizam confundidores ao sortear quem recebe o tratamento.</p>"
        ),
        "language": "math",
        "code": """# Diagnóstico de Causalidade vs. Confundimento (BM6 Cap. 4.1 & 4.5)
Observação em Produção:
  r(consumo_de_cache_MB, taxa_de_erros_5xx) = +0,86  (p < 0,001)

Hipótese ingênua: "O cache está causando erros 5xx — vamos desligar o cache!"
Investigação causal (grafo causal DAG):
  Z = Pico de Tráfego Simultâneo (Black Friday)
    ├──> Z aumenta o uso de cache (X sobe)
    └──> Z satura o banco de dados, gerando erros 5xx (Y sobe)

Teste de controle (estratificando por Z = tráfego constante):
  Dentro de janelas com tráfego fixo (Z constante), r(X, Y | Z) ≈ -0,15!
  (Na verdade, com tráfego igual, mais cache REDUZ a pressão e reduz erros!)
  -> Exemplo clássico de variável confundidora / Paradoxo de Simpson.""",
        "logicSteps": [
            "Sempre que observar $r$ alto em dados históricos, liste possíveis variáveis confundidoras $Z$ ligadas tanto a $X$ quanto a $Y$.",
            "Verifique se há causalidade reversa ou viés de seleção (ex.: só usuários mais engajados usam uma feature).",
            "Para estabelecer causalidade com segurança, recorra a randomização (Teste A/B) ou estratificação/ajuste por $Z$."
        ],
        "pitfall": (
            "Tomar decisões de produto ou infraestrutura desligando/ativando uma variável correlacionada sem controlar confundidores $Z$ — como ocorreu no Paradoxo de Simpson, onde a tendência agregada inverte o sinal observado dentro de cada subgrupo."
        ),
        "memoryDiagram": {
            "caption": "Três mecanismos alternativos para explicar correlação alta sem que X cause Y.",
            "cells": [
                {"idx": 0, "addr": "Confundidor", "val": "X ← Z → Y", "tag": "Z causa ambos"},
                {"idx": 1, "addr": "Reversa", "val": "Y → X", "tag": "Efeito precede suposta causa"},
                {"idx": 2, "addr": "Solução ouro", "val": "Randomização (Teste A/B)", "tag": "Quebra ligações de Z"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-12",
                "tabLabel": "Efeito Confundidor",
                "badge": "1D • Causalidade",
                "title": "Desmascarando uma variável confundidora Z em logs de servidor",
                "desc": "Veja como estratificar por Z (tráfego) reverte uma correlação enganosa.",
                "kind": "1d",
                "codeLines": [
                    "1. Dados agregados: r(uso_cache, erros_5xx) = +0,86",
                    "2. Identificar Z = volume_requisicoes_por_segundo",
                    "3. Estratificar por Z fixo: r(uso_cache, erros_5xx | Z) = -0,15"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"r_bruto": "+0,86", "risco": "Falsa causalidade"},
                        "note": "Na visão agregada sem controle, parece que mais cache gera mais erros.",
                        "cells": [
                            {"idx": 0, "addr": "Agregado", "label": "r(X, Y)", "val": "+0,86", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Z", "label": "Tráfego", "val": "Ignorado", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"Z": "Tráfego/s", "mecanismo": "X ← Z → Y"},
                        "note": "Horários de pico elevam simultaneamente a memória de cache e a carga do BD.",
                        "cells": [
                            {"idx": 0, "addr": "Z → X", "label": "Efeito 1", "val": "Sobe cache", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Z → Y", "label": "Efeito 2", "val": "Sobe 5xx", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"r_condicional": "-0,15", "decisao": "Manter cache"},
                        "note": "Controlando Z constante, o cache na verdade reduz erros (Paradoxo de Simpson).",
                        "cells": [
                            {"idx": 0, "addr": "Estratificado", "label": "r(X,Y|Z)", "val": "-0,15", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Ação", "label": "Engenharia", "val": "Preservar cache", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-6-13",
        "num": "6.13",
        "title": "Regressão Linear Simples: Método dos Mínimos Quadrados (α̂, β̂)",
        "pdfRef": "BM6 Cap. 16 (16.1–16.2, pp. 449-454; PDF pp. 466-471)",
        "summary": "Ajuste o modelo linear $\\hat{y} = \\hat{\\alpha} + \\hat{\\beta} x$ pelo Método dos Mínimos Quadrados Ordinários (OLS), minimizando $\\sum (y_i - \\hat{y}_i)^2$ e interpretando intercepto e inclinação.",
        "conceptHtml": (
            "<p>Enquanto a correlação $r$ mede apenas a força da associação linear de modo simétrico, a <strong>Regressão Linear Simples</strong> (BM6 Cap. 16.1–16.2) modela uma variável resposta $Y$ em função de uma variável explicativa $x$:</p>"
            "$$Y_i = \\alpha + \\beta x_i + \\varepsilon_i, \\quad E(\\varepsilon_i) = 0, \\; \\text{Var}(\\varepsilon_i) = \\sigma^2$$"
            "<p>O <strong>Método dos Mínimos Quadrados Ordinários (OLS)</strong> escolhe os estimadores $(\\hat{\\alpha}, \\hat{\\beta})$ que minimizam a soma dos quadrados dos resíduos $\\sum_{i=1}^n (y_i - \\hat{\\alpha} - \\hat{\\beta} x_i)^2$. Derivando e igualando a zero, obtêm-se as equações normais cuja solução é:</p>"
            "$$\\hat{\\beta} = \\frac{S_{xy}}{S_{xx}} = r \\cdot \\frac{s_y}{s_x}, \\qquad \\hat{\\alpha} = \\bar{y} - \\hat{\\beta}\\bar{x}$$"
            "<p><strong>Interpretação:</strong> $\\hat{\\beta}$ indica a variação média esperada em $Y$ para cada aumento de $1$ unidade em $x$; $\\hat{\\alpha}$ é o valor esperado de $Y$ quando $x = 0$ (só tem sentido físico se $x = 0$ pertencer ao domínio observado!). Toda reta OLS passa obrigatoriamente pelo centroide $(\\bar{x}, \\bar{y})$.</p>"
            "<p><strong>Analogia:</strong> Imagine esticar uma haste rígida sobre pregos em uma parede conectando cada prego à haste por uma mola vertical: a posição de equilíbrio que minimiza a energia potencial elástica ($\\sum e_i^2$) é exatamente a reta de mínimos quadrados.</p>"
            "<p><strong>Ponte com ADS:</strong> Modelando tempo de resposta ($Y$ em ms) por número de <code>JOIN</code>s ($x$), $\\hat{\\beta} = +3{,}8\\text{ ms/join}$ quantifica o custo marginal de cada junção adicionada à query.</p>"
        ),
        "language": "math",
        "code": """# Regressão Linear Simples (OLS) — Dataset (1,14), (2,16), (3,18), (4,22), (5,30)
Já calculamos: x̄ = 3,0 ; ȳ = 20,0 ; S_xx = 10,0 ; S_xy = 38,0.

1. Coeficiente angular (inclinação β̂):
   β̂ = S_xy / S_xx = 38,0 / 10,0 = 3,8  (ms adicionais por JOIN)

2. Coeficiente linear (intercepto α̂):
   α̂ = ȳ - β̂ · x̄ = 20,0 - 3,8 · 3,0 = 20,0 - 11,4 = 8,6  (ms base sem JOINs)

3. Equação ajustada:
   ŷ = 8,6 + 3,8x

4. Verificação no centroide (x = 3): ŷ(3) = 8,6 + 3,8(3) = 20,0 = ȳ (Exato!)
5. Previsão dentro do domínio (x = 4): ŷ(4) = 8,6 + 3,8(4) = 23,8 ms""",
        "logicSteps": [
            "Calcule primeiro $\\hat{\\beta} = S_{xy} / S_{xx}$ (note que o denominador é $S_{xx}$, nunca $S_{yy}$!).",
            "Em seguida obtenha o intercepto $\\hat{\\alpha} = \\bar{y} - \\hat{\\beta}\\bar{x}$, garantindo que a reta passe por $(\\bar{x}, \\bar{y})$.",
            "Faça previsões apenas dentro do intervalo observado de $x$ (interpolação); evite extrapolar para valores distantes."
        ],
        "pitfall": (
            "Trocar $S_{xx}$ por $S_{yy}$ no denominador de $\\hat{\\beta}$, ou extrapolar a reta ajustada muito além do intervalo amostral (ex.: prever latência para $x = 50$ JOINs com dados de $1$ a $5$, onde o comportamento real pode ser exponencial)."
        ),
        "memoryDiagram": {
            "caption": "Estimadores OLS ajustados para o modelo de latência por JOINs.",
            "cells": [
                {"idx": 0, "addr": "β̂ (Slope)", "val": "S_xy / S_xx = 38/10 = 3,8", "tag": "+3,8 ms por JOIN"},
                {"idx": 1, "addr": "α̂ (Intercept)", "val": "ȳ - β̂x̄ = 20 - 11,4 = 8,6", "tag": "Latência base (ms)"},
                {"idx": 2, "addr": "Reta OLS", "val": "ŷ = 8,6 + 3,8x", "tag": "Passa em (3, 20)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-13",
                "tabLabel": "Ajuste OLS (α̂, β̂)",
                "badge": "1D • Mín. Quadrados",
                "title": "Estimando β̂ = 3,8 e α̂ = 8,6 passo a passo",
                "desc": "Acompanhe a obtenção dos coeficientes OLS e da previsão em x = 4.",
                "kind": "1d",
                "codeLines": [
                    "1. β̂ = S_xy / S_xx = 38 / 10 = 3,8",
                    "2. α̂ = ȳ - β̂·x̄ = 20 - 3,8·3 = 8,6",
                    "3. Modelo ŷ = 8,6 + 3,8x -> para x=4, ŷ = 23,8 ms"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"S_xy": "38", "S_xx": "10", "beta_hat": "3,8"},
                        "note": "Calculamos primeiro a inclinação β̂ = 38 / 10 = 3,8.",
                        "cells": [
                            {"idx": 0, "addr": "S_xy/S_xx", "label": "38 / 10", "val": "3,8", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "α̂", "label": "Intercepto", "val": "pendente", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"x_bar": "3,0", "y_bar": "20,0", "alpha_hat": "8,6"},
                        "note": "Usamos o centroide (3, 20) para achar α̂ = 20 - 3,8(3) = 8,6.",
                        "cells": [
                            {"idx": 0, "addr": "β̂", "label": "Inclinação", "val": "3,8", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "α̂", "label": "20 - 11,4", "val": "8,6", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"equacao": "ŷ = 8,6 + 3,8x", "y_hat_4": "23,8 ms"},
                        "note": "Substituindo x = 4 na equação ajustada, prevemos 23,8 ms.",
                        "cells": [
                            {"idx": 0, "addr": "Modelo", "label": "Reta OLS", "val": "ŷ = 8,6 + 3,8x", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "ŷ(4)", "label": "Previsão", "val": "23,8 ms", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-6-14",
        "num": "6.14",
        "title": "Coeficiente de Determinação R² e Análise de Resíduos",
        "pdfRef": "BM6 Cap. 16 (16.3 & 16.5, pp. 454-460, 467-472; PDF pp. 471-477, 484-489)",
        "summary": "Avalie a qualidade do ajuste linear decompondo a variabilidade total em $SQT = SQR + SQE$, interpretando $R^2$ e inspecionando os resíduos $e_i = y_i - \\hat{y}_i$.",
        "conceptHtml": (
            "<p>Para saber quanto da variação total de $Y$ é explicada pela reta ajustada (BM6 Cap. 16.3.2), decompomos a <strong>Soma de Quadrados Total ($SQT$)</strong>:</p>"
            "$$\\underbrace{\\sum (y_i - \\bar{y})^2}_{SQT = S_{yy}} = \\underbrace{\\sum (\\hat{y}_i - \\bar{y})^2}_{SQR\\text{ (Regressão)}} + \\underbrace{\\sum (y_i - \\hat{y}_i)^2}_{SQE\\text{ (Erro / Resíduos)}}$$"
            "<p>O <strong>Coeficiente de Determinação ($R^2$)</strong> mede a proporção da variabilidade total de $Y$ explicada linearmente por $x$:</p>"
            "$$R^2 = \\frac{SQR}{SQT} = 1 - \\frac{SQE}{SQT} = r^2 \\quad (\\text{na regressão simples})$$"
            "<p>Mesmo com $R^2$ alto, é indispensável realizar a <strong>Análise de Resíduos</strong> (BM6 Cap. 16.5), examinando $e_i = y_i - \\hat{y}_i$. Em um ajuste OLS válido, sempre vale $\\sum e_i = 0$ e o gráfico de $e_i$ contra $\\hat{y}_i$ (ou $x_i$) deve formar uma <strong>nuvem aleatória sem padrão</strong> em torno de zero e com amplitude constante (homocedasticidade). Padrões curvos (em U) denunciam não-linearidade; formato de funil indica heterocedasticidade.</p>"
            "<p><strong>Analogia:</strong> O $R^2$ diz qual fração do ruído total o seu modelo conseguiu capturar. Já o gráfico de resíduos é o \"raio-X\" do erro sobrando: se os resíduos formarem um desenho previsível, ainda há sinal não capturado pela reta!</p>"
            "<p><strong>Ponte com ADS:</strong> Em nosso dataset de queries SQL ($r = 0{,}95$), $R^2 = 0{,}9025$ ($90{,}25\\%$ da variação da latência é explicada pelo nº de JOINs), mas os resíduos $[+1{,}6; -0{,}2; -2{,}0; -1{,}8; +2{,}4]$ exibem leve curvatura côncava — sinalizando que para mais JOINs um termo quadrático pode ser necessário.</p>"
        ),
        "language": "math",
        "code": """# Decomposição SQT = SQR + SQE, R² e Resíduos — BM6 Cap. 16.3 & 16.5
Modelo: ŷ = 8,6 + 3,8x  |  Dados: (1,14), (2,16), (3,18), (4,22), (5,30)  |  SQT = 160,0

x_i | y_i | ŷ_i  | Resíduo e_i = y_i - ŷ_i | e_i²
----+-----+------+-------------------------+------
 1  | 14  | 12,4 |  +1,6                   | 2,56
 2  | 16  | 16,2 |  -0,2                   | 0,04
 3  | 18  | 20,0 |  -2,0                   | 4,00
 4  | 22  | 23,8 |  -1,8                   | 3,24
 5  | 30  | 27,6 |  +2,4                   | 5,76

Soma dos resíduos: Σ e_i = 1,6 - 0,2 - 2,0 - 1,8 + 2,4 = 0,0 (propriedade OLS!)
SQE = Σ e_i² = 15,6
SQR = SQT - SQE = 160,0 - 15,6 = 144,4
R²  = SQR / SQT = 144,4 / 160,0 = 0,9025 = (0,95)² = r²""",
        "logicSteps": [
            "Calcule os valores preditos $\\hat{y}_i = \\hat{\\alpha} + \\hat{\\beta} x_i$ e os resíduos $e_i = y_i - \\hat{y}_i$; verifique que $\\sum e_i = 0$.",
            "Obtenha $SQE = \\sum e_i^2$ e calcule $R^2 = 1 - SQE/SQT$ (na regressão simples, confira se bate com $r^2$).",
            "Inspecione o gráfico de resíduos $e_i$ vs. $x_i$: padrões em U revelam não-linearidade; abertura em cone revela heterocedasticidade."
        ],
        "pitfall": (
            "Confiar cegamente em um $R^2 > 0{,}90$ sem plotar os resíduos! Como demonstra o famoso Quarteto de Anscombe (BM6 Cap. 16.5), uma curva parabólica ou um único ponto influente podem gerar exatamente o mesmo $R^2$ de uma reta bem ajustada."
        ),
        "memoryDiagram": {
            "caption": "Partição da variabilidade total (SQT) e diagnóstico residual para ŷ = 8,6 + 3,8x.",
            "cells": [
                {"idx": 0, "addr": "SQT = SQR + SQE", "val": "160,0 = 144,4 + 15,6", "tag": "Partição ANOVA"},
                {"idx": 1, "addr": "R²", "val": "144,4 / 160 = 0,9025", "tag": "90,25% explicado (r²)"},
                {"idx": 2, "addr": "Σ e_i", "val": "0,0 (+, -, -, -, +)", "tag": "Sinal de leve curvatura"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-14",
                "tabLabel": "SQT, SQE e R²",
                "badge": "1D • Diagnóstico",
                "title": "Calculando resíduos, SQE e R² = 0,9025",
                "desc": "Acompanhe a avaliação de cada resíduo até a obtenção de R².",
                "kind": "1d",
                "codeLines": [
                    "1. Predições ŷ = [12,4; 16,2; 20,0; 23,8; 27,6]",
                    "2. Resíduos e = y - ŷ = [+1,6; -0,2; -2,0; -1,8; +2,4] (soma = 0)",
                    "3. SQE = Σ e_i² = 15,6; SQR = 160 - 15,6 = 144,4",
                    "4. R² = 144,4 / 160 = 0,9025 (= 0,95²)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"modelo": "8,6 + 3,8x", "y_hat_5": "27,6"},
                        "note": "Calculamos o valor previsto pela reta para cada x_i de 1 a 5.",
                        "cells": [
                            {"idx": 0, "addr": "ŷ₁..ŷ₃", "label": "x=1,2,3", "val": "12,4 / 16,2 / 20,0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "ŷ₄..ŷ₅", "label": "x=4,5", "val": "23,8 / 27,6", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"soma_e": "0,0", "e5": "+2,4"},
                        "note": "Subtraindo y_i - ŷ_i obtemos os resíduos, cuja soma é exatamente 0.",
                        "cells": [
                            {"idx": 0, "addr": "e₁..e₅", "label": "Resíduos", "val": "[+1,6;-0,2;-2,0;-1,8;+2,4]", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Σe_i", "label": "Invariante", "val": "0,0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"SQE": "15,6", "SQR": "144,4", "SQT": "160,0"},
                        "note": "Elevamos os resíduos ao quadrado: SQE = 15,6 e SQR = 144,4.",
                        "cells": [
                            {"idx": 0, "addr": "SQE", "label": "Erro", "val": "15,6", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "SQR", "label": "Regressão", "val": "144,4", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"R2": "0,9025", "r": "0,95"},
                        "note": "R² = 144,4 / 160 = 0,9025 (90,25% da variação explicada).",
                        "cells": [
                            {"idx": 0, "addr": "R²", "label": "SQR/SQT", "val": "0,9025", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "r²", "label": "0,95²", "val": "0,9025", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-6-15",
        "num": "6.15",
        "title": "Aplicações em ADS: Testes A/B, Logs SQL e Modelagem de Desempenho",
        "pdfRef": "BM6 Cap. 13 (13.5, pp. 387-389; PDF pp. 404-406); Cap. 16 (16.1–16.3 & 16.8, pp. 449-459, 481-483)",
        "summary": "Integre testes de hipóteses, testes A/B para duas proporções ($H_0: p_A = p_B$), análise de logs SQL e regressão linear ($\\hat{y} = \\hat{\\alpha} + \\hat{\\beta}x$) em problemas reais de engenharia de software e sistemas.",
        "conceptHtml": (
            "<p>Na rotina de Desenvolvimento de Sistemas, testes de hipóteses e regressão formam a espinha dorsal da <strong>engenharia orientada a dados</strong>:</p>"
            "<ul>"
            "<li><strong>Testes A/B em Produto (BM6 Cap. 13.5):</strong> usuários são sorteados aleatoriamente entre a variante A (Controle, $n_A$, $k_A$ conversões) e B (Novo fluxo, $n_B$, $k_B$ conversões). Sob $H_0: p_A = p_B$, calcula-se a proporção combinada $\\hat{p} = \\frac{k_A+k_B}{n_A+n_B}$ e $Z = \\frac{\\hat{p}_B - \\hat{p}_A}{\\sqrt{\\hat{p}(1-\\hat{p})(\\frac{1}{n_A}+\\frac{1}{n_B})}}$.</li>"
            "<li><strong>Diagnóstico de Gargalos em Logs (BM6 Cap. 16.1–16.3):</strong> regressão simples relaciona carga ($x$ = usuários simultâneos ou linhas escaneadas) com latência ($Y$ em ms). Um salto no resíduo $e_i$ ou mudança abrupta em $\\hat{\\beta}$ alerta para degradação de plano de execução SQL ou vazamento de memória.</li>"
            "<li><strong>Boas práticas contra <em>p-hacking</em>:</strong> nunca interrompa um Teste A/B antecipadamente na primeira vez que $p &lt; 0{,}05$ (<em>peeking</em>) e aplique correção de múltiplos testes (como Bonferroni $\\alpha/m$) quando testar várias métricas simultâneas.</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Rodar um Teste A/B olhando o $p$-valor a cada hora e parar assim que bater $0{,}049$ é como jogar uma moeda e encerrar a auditoria no primeiro instante em que der uma sequência favorável.</p>"
            "<p><strong>Ponte com ADS:</strong> Em um checkout com $n_A = n_B = 1000$ sessões, $k_A = 120$ ($12\\%$) vs. $k_B = 155$ ($15{,}5\\%$) gera $Z \\approx 2{,}27$ e $p\\text{-valor} \\approx 0{,}023 \\le 0{,}05$, validando estatisticamente o rollout da versão B.</p>"
        ),
        "language": "math",
        "code": """# Pipeline Completo de Teste A/B em Produção (BM6 Cap. 13.5)
Variante A (Controle): n_A = 1000 sessões, k_A = 120 conversões -> p̂_A = 0,120
Variante B (Nova UI):  n_B = 1000 sessões, k_B = 155 conversões -> p̂_B = 0,155

1. Hipóteses (bilateral, α = 0,05): H₀: p_A = p_B  vs.  H₁: p_A ≠ p_B
2. Proporção combinada sob H₀:
   p̂ = (120 + 155) / (1000 + 1000) = 275 / 2000 = 0,1375
3. Erro-padrão combinado:
   EP = √[ 0,1375 · (1 - 0,1375) · (1/1000 + 1/1000) ]
      = √[ 0,11859375 · 0,002 ] = √0,0002371875 ≈ 0,01540
4. Estatística Z:
   Z_obs = (0,155 - 0,120) / 0,01540 = 0,035 / 0,01540 ≈ +2,2726
5. p-valor bilateral = 2 · [1 - Φ(2,2726)] ≈ 0,0231 ≤ 0,05
Decisão: Rejeita H₀ — ganho de +3,5 p.p. é estatisticamente significativo a 5%.""",
        "logicSteps": [
            "Garanta randomização verdadeira entre A e B e fixe o tamanho amostral $n$ antes de iniciar o experimento (sem <em>peeking</em>).",
            "Sob $H_0: p_A = p_B$, estime a proporção combinada $\\hat{p} = (k_A + k_B)/(n_A + n_B)$ para calcular o erro-padrão.",
            "Avalie tanto a significância estatística ($p \\le \\alpha$) quanto o impacto prático (ganho em pontos percentuais vs. custo de deploy)."
        ],
        "pitfall": (
            "Fazer <em>peeking</em> (olhar o $p$-valor diariamente e encerrar o Teste A/B na primeira vez que cai abaixo de $0{,}05$) ou rodar 20 variações a $\\alpha = 0{,}05$ sem correção: a probabilidade de pelo menos 1 falso positivo salta de $5\\%$ para $1 - 0{,}95^{20} \\approx 64\\%$!"
        ),
        "memoryDiagram": {
            "caption": "Resumo do Teste A/B de duas proporções (n_A = n_B = 1000).",
            "cells": [
                {"idx": 0, "addr": "Diferença", "val": "p̂_B - p̂_A = +3,5 p.p.", "tag": "0,155 - 0,120"},
                {"idx": 1, "addr": "p̂ combinada", "val": "275 / 2000 = 0,1375", "tag": "EP ≈ 0,01540"},
                {"idx": 2, "addr": "Z | p-valor", "val": "Z ≈ 2,27 | p ≈ 0,0231", "tag": "Significativo a 5%"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-6-15",
                "tabLabel": "Teste A/B 2 Proporções",
                "badge": "1D • Teste A/B",
                "title": "Validando rollout da Variante B com Teste Z para 2 proporções",
                "desc": "Acompanhe o cálculo de p̂ combinada, EP, Z_obs e p-valor.",
                "kind": "1d",
                "codeLines": [
                    "1. p̂_A = 0,120; p̂_B = 0,155 -> p̂_pool = 275 / 2000 = 0,1375",
                    "2. EP = √(0,1375 × 0,8625 × 0,002) ≈ 0,01540",
                    "3. Z_obs = 0,035 / 0,01540 ≈ 2,2726 -> p = 0,0231 ≤ 0,05 (Rollout aprovado)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"pA": "0,120", "pB": "0,155", "p_pool": "0,1375"},
                        "note": "Como H₀ assume p_A = p_B, combinamos os dois grupos para achar p̂_pool = 0,1375.",
                        "cells": [
                            {"idx": 0, "addr": "p̂_A", "label": "Controle", "val": "0,120", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "p̂_B", "label": "Nova UI", "val": "0,155", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "p̂_pool", "label": "Combinada", "val": "0,1375", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"EP": "0,01540", "delta": "+0,035"},
                        "note": "Calculamos o erro-padrão combinado EP ≈ 0,01540.",
                        "cells": [
                            {"idx": 0, "addr": "Δp̂", "label": "p̂_B - p̂_A", "val": "+0,035", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "EP", "label": "Erro-padrão", "val": "0,01540", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Z_obs": "2,2726", "p_valor": "0,0231", "decisao": "Rejeitar H₀"},
                        "note": "Z = 2,2726 gera p = 0,0231 ≤ 0,05: melhoria estatisticamente significativa.",
                        "cells": [
                            {"idx": 0, "addr": "Z_obs", "label": "Estatística", "val": "+2,27", "active": True, "ptrs": ["RC"]},
                            {"idx": 1, "addr": "p-valor", "label": "Bilateral", "val": "0,0231", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "Decisão", "label": "Rollout", "val": "Rejeita H₀", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQS_PE6 = [
    {
        "id": "pe-q6-01",
        "category": "pe-testes-regressao",
        "subtopic": "6.1 Formulação de Hipóteses",
        "level": "Básico",
        "title": "Parâmetros populacionais vs. estatísticas em H₀ e H₁",
        "stem": "Uma equipe de engenharia afirma que a atualização do compilador reduziu o tempo médio de build abaixo do histórico de 40 segundos. Qual par de hipóteses representa corretamente esse problema?",
        "code": "",
        "options": [
            "H₀: x̄ = 40  vs.  H₁: x̄ < 40",
            "H₀: μ < 40  vs.  H₁: μ = 40",
            "H₀: μ = 40  vs.  H₁: μ < 40",
            "H₀: μ ≠ 40  vs.  H₁: μ = 40",
            "H₀: s = 40  vs.  H₁: s < 40"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: hipóteses referem-se sempre ao parâmetro populacional (μ), com igualdade em H₀ e direção '<' em H₁.",
        "steps": [
            "Hipóteses nunca são escritas sobre x̄ ou s, mas sobre o parâmetro μ.",
            "H₀ contém a igualdade de referência (μ = 40) e H₁ traduz a suspeita de redução (μ < 40)."
        ],
        "optionExplanations": [
            "Incorreta: x̄ é estatística amostral, conhecida após a coleta; hipóteses referem-se a parâmetros.",
            "Incorreta: o sinal de igualdade '=' deve estar na hipótese nula H₀, não em H₁.",
            "Correta: H₀: μ = 40 (status quo) contra H₁: μ < 40 (teste unilateral à esquerda).",
            "Incorreta: '≠' define a hipótese alternativa bilateral, nunca H₀.",
            "Incorreta: s é o desvio-padrão amostral; o problema trata da média μ."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-02",
        "category": "pe-testes-regressao",
        "subtopic": "6.1 Formulação de Hipóteses",
        "level": "Intermediário",
        "title": "Escolha entre teste unilateral e bilateral",
        "stem": "Em qual situação é metodologicamente adequado formular um teste BILATERAL (H₁: θ ≠ θ₀) antes da coleta de dados?",
        "code": "",
        "options": [
            "Quando o analista deseja detectar qualquer desvio na calibração de um sensor, seja para valores maiores ou menores que θ₀.",
            "Quando, após calcular x̄ < θ₀ na amostra, o pesquisador decide usar H₁: μ < θ₀ para facilitar a rejeição de H₀.",
            "Quando a variável analisada é categórica e usa o teste Qui-Quadrado de aderência.",
            "Quando a variância populacional σ² é desconhecida e precisa ser estimada por s².",
            "Quando a amostra possui tamanho n < 30."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: testes bilaterais verificam desvios em ambas as direções sem pressupor sinal prévio.",
        "steps": [
            "A escolha entre unilateral e bilateral deve ser feita antes de inspecionar os dados amostrais.",
            "Auditoria de calibração ou controle de qualidade bilateral testa θ ≠ θ₀."
        ],
        "optionExplanations": [
            "Correta: detectar diferença em qualquer sentido (acima ou abaixo de θ₀) define o teste bilateral.",
            "Incorreta: escolher a cauda depois de ver x̄ viola o controle do erro Tipo I (p-hacking).",
            "Incorreta: o teste Qui-Quadrado tem região crítica unilateral à direita por envolver desvios ao quadrado.",
            "Incorreta: desconhecer σ² define o uso da distribuição t, não a bilateralidade.",
            "Incorreta: o tamanho n < 30 não determina se H₁ é uni ou bilateral."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-03",
        "category": "pe-testes-regressao",
        "subtopic": "6.2 Erros Tipo I, Tipo II e Poder",
        "level": "Básico",
        "title": "Definição de Erro Tipo I (α) e Erro Tipo II (β)",
        "stem": "Em um sistema antifraude que testa H₀: 'transação legítima' contra H₁: 'transação fraudulenta', o que ocorre quando há um Erro Tipo I e o que ocorre quando há um Erro Tipo II?",
        "code": "",
        "options": [
            "Tipo I: aprovar uma fraude; Tipo II: bloquear um cliente legítimo.",
            "Tipo I: bloquear um cliente legítimo (rejeitar H₀ verdadeira); Tipo II: aprovar uma fraude (não rejeitar H₀ falsa).",
            "Tipo I: calcular p-valor maior que 1; Tipo II: usar n pequeno.",
            "Tipo I e Tipo II são eventos complementares cuja soma α + β vale sempre 1.",
            "Tipo I ocorre apenas no teste t; Tipo II ocorre apenas no teste Z."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Erro Tipo I (α) é rejeitar H₀ quando ela é verdadeira; Erro Tipo II (β) é deixar de rejeitar H₀ quando ela é falsa.",
        "steps": [
            "H₀ verdadeira + Rejeitar H₀ = Falso Positivo = Erro Tipo I (probabilidade α).",
            "H₀ falsa + Não rejeitar H₀ = Falso Negativo = Erro Tipo II (probabilidade β)."
        ],
        "optionExplanations": [
            "Incorreta: as definições estão invertidas.",
            "Correta: rejeitar H₀ verdadeira bloqueia o cliente legítimo (α); não rejeitar H₀ falsa deixa passar a fraude (β).",
            "Incorreta: p-valor nunca excede 1 e os erros aplicam-se a qualquer tamanho amostral.",
            "Incorreta: α e β são probabilidades condicionadas a hipóteses distintas; α + β ≠ 1 em geral.",
            "Incorreta: ambos os erros existem em todo teste de hipóteses."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-04",
        "category": "pe-testes-regressao",
        "subtopic": "6.2 Erros Tipo I, Tipo II e Poder",
        "level": "Intermediário",
        "title": "Fatores que aumentam o Poder do Teste (1 - β)",
        "stem": "Mantendo fixos os demais fatores, qual alteração AUMENTA o poder estatístico (1 - β) de um teste de hipóteses?",
        "code": "",
        "options": [
            "Reduzir o nível de significância α de 0,05 para 0,001 mantendo n constante.",
            "Reduzir o tamanho da amostra n pela metade para economizar recursos.",
            "Aumentar o tamanho da amostra n, o que reduz o erro-padrão σ/√n.",
            "Diminuir a diferença real |μ₁ - μ₀| entre a alternativa e a hipótese nula.",
            "Substituir um desvio-padrão σ menor por um σ maior."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: aumentar n estreita a distribuição amostral, separando as distribuições sob H₀ e H₁ e elevando 1 - β.",
        "steps": [
            "Poder = 1 - β = P(Rejeitar H₀ | H₁ verdadeira).",
            "Aumentar n reduz σ/√n, reduzindo β e elevando o poder sem precisar aumentar α."
        ],
        "optionExplanations": [
            "Incorreta: diminuir α com n fixo encolhe a região crítica e reduz o poder.",
            "Incorreta: menor n aumenta o erro-padrão e reduz o poder.",
            "Correta: amostras maiores aumentam a sensibilidade do teste para detectar efeitos reais.",
            "Incorreta: efeitos menores são mais difíceis de distinguir do ruído, reduzindo o poder.",
            "Incorreta: maior variabilidade σ mascara o sinal e reduz o poder."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-05",
        "category": "pe-testes-regressao",
        "subtopic": "6.3 Região Crítica e 5 Passos",
        "level": "Básico",
        "title": "Construção da Região Crítica em teste bilateral a 5%",
        "stem": "Em um teste Z bilateral (H₁: μ ≠ μ₀) ao nível de significância α = 0,05, sabendo que P(Z ≥ 1,96) = 0,025 e P(Z ≥ 1,645) = 0,05, qual é a Região Crítica (RC)?",
        "code": "",
        "options": [
            "RC = { z : z ≥ 1,645 }",
            "RC = { z : -1,96 < z < +1,96 }",
            "RC = { z : z ≤ -1,645 ou z ≥ +1,645 }",
            "RC = { z : z ≤ -1,96 ou z ≥ +1,96 }",
            "RC = { z : z ≤ -2,576 ou z ≥ +2,576 }"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: em teste bilateral a α = 0,05, cada cauda recebe α/2 = 0,025, fixando os limiares em ±1,96.",
        "steps": [
            "Divida α = 0,05 por 2 para obter 0,025 em cada cauda extrema.",
            "Rejeite H₀ se z_obs ≤ -1,96 ou z_obs ≥ +1,96."
        ],
        "optionExplanations": [
            "Incorreta: essa RC corresponde a um teste unilateral à direita a 5%.",
            "Incorreta: (-1,96; +1,96) é a região de NÃO-rejeição de H₀.",
            "Incorreta: usar ±1,645 em teste bilateral somaria 0,05 + 0,05 = 0,10 de erro Tipo I.",
            "Correta: cada cauda soma 0,025, totalizando α = 0,05 nas extremidades além de ±1,96.",
            "Incorreta: ±2,576 corresponde a α = 0,01 bilateral."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-06",
        "category": "pe-testes-regressao",
        "subtopic": "6.3 Região Crítica e 5 Passos",
        "level": "Intermediário",
        "title": "Conclusão lógica quando z_obs não cai na Região Crítica",
        "stem": "Ao executar os 5 passos de um teste de hipóteses com α = 0,05, a estatística observada caiu fora da Região Crítica. Qual é a redação estatisticamente rigorosa para o Passo 5?",
        "code": "",
        "options": [
            "Provou-se com 95% de certeza que H₀ é absolutamente verdadeira.",
            "Não há evidência estatística suficiente, ao nível de 5%, para rejeitar H₀.",
            "A hipótese alternativa H₁ tem probabilidade 0,05 de ser verdadeira.",
            "Deve-se dobrar α para 0,10 até que a estatística entre na Região Crítica.",
            "Aceita-se H₁ porque 1 - α = 95%."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: não rejeitar H₀ significa ausência de evidência suficiente contra H₀ naquela amostra, não prova definitiva de H₀.",
        "steps": [
            "Testes de hipóteses nunca 'provam' H₀ verdadeira (poder insuficiente ou efeito pequeno podem explicar o resultado).",
            "A conclusão correta é 'não rejeitar H₀ ao nível α = 5%'."
        ],
        "optionExplanations": [
            "Incorreta: ausência de evidência contra H₀ não equivale a prova de H₀.",
            "Correta: fórmula padrão de conclusão na inferência frequentista.",
            "Incorreta: na abordagem frequentista, hipóteses não recebem probabilidade.",
            "Incorreta: alterar α post-hoc invalida o teste.",
            "Incorreta: 1 - α é o nível de confiança / probabilidade de não cometer Erro Tipo I sob H₀."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-07",
        "category": "pe-testes-regressao",
        "subtopic": "6.4 Significância via p-valor",
        "level": "Básico",
        "title": "Interpretação correta do p-valor",
        "stem": "Em um teste A/B para taxa de cliques, um analista obteve p-valor = 0,018. Qual afirmação interpreta CORRETAMENTE esse número?",
        "code": "",
        "options": [
            "A probabilidade de a hipótese nula H₀ ser verdadeira é de 1,8%.",
            "A nova interface garante um aumento de 1,8% na taxa de cliques.",
            "Supondo H₀ verdadeira, a probabilidade de observar uma diferença tão ou mais extrema que a da amostra é 1,8%.",
            "Há 98,2% de probabilidade de o experimento não conter nenhum erro Tipo I ou II.",
            "Deve-se rejeitar H₀ ao nível α = 0,01, pois 0,018 > 0,01."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: o p-valor é P(estatística tão ou mais extrema que a observada | H₀ verdadeira).",
        "steps": [
            "O p-valor condiciona sempre em H₀ verdadeira: P(dados extremos | H₀).",
            "Como 0,018 ≤ 0,05, rejeita-se H₀ a 5%; como 0,018 > 0,01, não se rejeita a 1%."
        ],
        "optionExplanations": [
            "Incorreta: essa é a falácia da transposição da condicional (P(H₀ | dados) ≠ P(dados | H₀)).",
            "Incorreta: p-valor é probabilidade sob H₀, não tamanho de efeito.",
            "Correta: definição exata de nível descritivo em BM6 Cap. 12.8.",
            "Incorreta: 1 - p não é probabilidade de ausência de erro.",
            "Incorreta: rejeita-se H₀ apenas quando p ≤ α; aqui 0,018 > 0,01."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-08",
        "category": "pe-testes-regressao",
        "subtopic": "6.4 Significância via p-valor",
        "level": "Intermediário",
        "title": "Cálculo de p-valor unilateral vs. bilateral",
        "stem": "Em um teste Z, obteve-se z_obs = +1,96. Sabendo que Φ(1,96) = 0,9750, quais são os p-valores para H₁: μ > μ₀ (unilateral à direita) e H₁: μ ≠ μ₀ (bilateral), respectivamente?",
        "code": "",
        "options": [
            "0,9750 e 0,0500",
            "0,0250 e 0,0500",
            "0,0500 e 0,0250",
            "0,0250 e 0,0125",
            "0,0500 e 0,1000"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: P(Z ≥ 1,96) = 1 - 0,9750 = 0,0250 (unilateral); dobrando para duas caudas obtém-se 0,0500 (bilateral).",
        "steps": [
            "Cauda à direita: p_uni = 1 - Φ(1,96) = 1 - 0,9750 = 0,0250.",
            "Teste bilateral: p_bi = 2 × 0,0250 = 0,0500."
        ],
        "optionExplanations": [
            "Incorreta: 0,9750 é a área acumulada à esquerda, não a cauda extrema direita.",
            "Correta: 0,0250 (uma cauda) e 0,0500 (duas caudas).",
            "Incorreta: os valores estão invertidos.",
            "Incorreta: o teste bilateral multiplica a cauda por 2, não divide.",
            "Incorreta: 1 - 0,9750 vale 0,0250, não 0,0500."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-09",
        "category": "pe-testes-regressao",
        "subtopic": "6.5 Teste Z para a Média",
        "level": "Básico",
        "title": "Estatística Z para média com σ conhecido",
        "stem": "Uma bateria de servidor promete vida média μ₀ = 500 horas com desvio-padrão populacional conhecido σ = 40 horas. Testando n = 64 baterias, obteve-se média amostral x̄ = 488 horas. Qual é o valor de Z_obs e a decisão para H₁: μ < 500 ao nível α = 0,05 (z_c = -1,645)?",
        "code": "",
        "options": [
            "Z_obs = -0,30; não rejeita H₀",
            "Z_obs = -2,40; rejeita H₀",
            "Z_obs = +2,40; não rejeita H₀",
            "Z_obs = -1,50; não rejeita H₀",
            "Z_obs = -2,40; não rejeita H₀"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: EP = 40/√64 = 5; Z_obs = (488 - 500)/5 = -2,40 < -1,645, logo rejeita H₀.",
        "steps": [
            "Calcule EP = σ / √n = 40 / 8 = 5 horas.",
            "Calcule Z_obs = (488 - 500) / 5 = -12 / 5 = -2,40.",
            "Como -2,40 ≤ -1,645 (Região Crítica à esquerda), rejeita-se H₀."
        ],
        "optionExplanations": [
            "Incorreta: -0,30 resulta de esquecer √64 no denominador (-12/40).",
            "Correta: EP = 5, Z_obs = -2,40 cai dentro da Região Crítica Z ≤ -1,645.",
            "Incorreta: o sinal é negativo porque x̄ < μ₀.",
            "Incorreta: o quociente correto de -12 por 5 é -2,40.",
            "Incorreta: -2,40 é mais extremo à esquerda que -1,645, portanto rejeita H₀."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-10",
        "category": "pe-testes-regressao",
        "subtopic": "6.5 Teste Z para a Média",
        "level": "Intermediário",
        "title": "Papel do erro-padrão quando n quadruplica",
        "stem": "Em um Teste Z para a média μ, mantendo constantes μ₀, σ e a diferença observada (x̄ - μ₀) ≠ 0, o que acontece com o módulo da estatística |Z_obs| se quadruplicarmos o tamanho da amostra (de n para 4n)?",
        "code": "",
        "options": [
            "|Z_obs| cai pela metade.",
            "|Z_obs| permanece idêntico porque (x̄ - μ₀) não mudou.",
            "|Z_obs| dobra (multiplica-se por 2).",
            "|Z_obs| quadruplica (multiplica-se por 4).",
            "|Z_obs| multiplica-se por 16."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: como EP = σ/√n, multiplicar n por 4 divide EP por √4 = 2 e multiplica |Z_obs| por 2.",
        "steps": [
            "Z_obs = (x̄ - μ₀) / (σ / √n) = √n · (x̄ - μ₀) / σ.",
            "Substituindo n por 4n, √(4n) = 2√n, logo |Z_obs| dobra."
        ],
        "optionExplanations": [
            "Incorreta: o erro-padrão é que cai pela metade, fazendo |Z| aumentar.",
            "Incorreta: Z depende de √n no numerador equivalente.",
            "Correta: √(4n) = 2√n dobra a estatística Z para a mesma diferença observada.",
            "Incorreta: o crescimento é proporcional a √n, não a n.",
            "Incorreta: o fator é √4 = 2."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-11",
        "category": "pe-testes-regressao",
        "subtopic": "6.6 Teste t de Student",
        "level": "Básico",
        "title": "Cálculo de t_obs e graus de liberdade com σ desconhecido",
        "stem": "Deseja-se testar H₀: μ = 20 vs. H₁: μ ≠ 20 ao nível α = 0,05 para o tempo de indexação de uma fila. Uma amostra de n = 16 execuções de população normal forneceu x̄ = 23 e desvio-padrão amostral s = 6. Sabendo que t_{0,025; 15} = 2,131, assinale a alternativa CORRETA:",
        "code": "",
        "options": [
            "t_obs = 2,00 com gl = 15; não rejeitamos H₀ ao nível de 5%.",
            "t_obs = 2,00 com gl = 16; rejeitamos H₀ porque 2,00 > 1,96.",
            "t_obs = 0,50 com gl = 15; não rejeitamos H₀.",
            "t_obs = 2,00 com gl = 15; rejeitamos H₀ ao nível de 5%.",
            "Devemos usar a curva Normal Z porque n = 16 é par."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: EP = 6/√16 = 1,5; t_obs = (23-20)/1,5 = 2,00 < t_c(15) = 2,131, não rejeitando H₀.",
        "steps": [
            "Graus de liberdade: gl = n - 1 = 16 - 1 = 15.",
            "EP = s / √n = 6 / 4 = 1,5 -> t_obs = (23 - 20) / 1,5 = 2,00.",
            "Como |2,00| < 2,131, não rejeitamos H₀ a 5%."
        ],
        "optionExplanations": [
            "Correta: t_obs = 2,00, gl = 15 e |2,00| < 2,131 (fora da RC).",
            "Incorreta: gl = n - 1 = 15 (não 16) e o limiar é t_c = 2,131 (não z = 1,96).",
            "Incorreta: 0,50 resulta de esquecer √16.",
            "Incorreta: 2,00 é menor que o valor crítico 2,131.",
            "Incorreta: σ desconhecido exige distribuição t de Student."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-12",
        "category": "pe-testes-regressao",
        "subtopic": "6.6 Teste t de Student",
        "level": "Intermediário",
        "title": "Propriedade das caudas da distribuição t de Student",
        "stem": "Por que os valores críticos |t_c| da distribuição t_{n-1} são maiores que os correspondentes |z_c| da Normal Padrão para o mesmo α, aproximando-se de |z_c| conforme n cresce?",
        "code": "",
        "options": [
            "Porque a distribuição t é assimétrica à direita.",
            "Porque estimar σ pelo desvio amostral s adiciona variabilidade extra, tornando as caudas da curva t mais pesadas para n pequeno.",
            "Porque a média da distribuição t vale n - 1, deslocando a curva para a direita.",
            "Porque o Teorema Central do Limite só funciona quando σ é desconhecido.",
            "Porque a variância de t_ν é sempre menor que 1."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: a incerteza em S alarga as caudas da distribuição t; conforme n → ∞, S → σ e t_{n-1} → N(0,1).",
        "steps": [
            "A distribuição t de Student é simétrica com média 0 (para ν > 1) e variância ν/(ν-2) > 1 (para ν > 2).",
            "Quanto menor n, mais pesadas são as caudas; para n grande, converge à N(0,1)."
        ],
        "optionExplanations": [
            "Incorreta: a curva t é perfeitamente simétrica em torno de zero.",
            "Correta: estimar σ por s aumenta a dispersão da razão e exige pontos críticos maiores.",
            "Incorreta: a média de t_ν é 0 (para ν > 1), nunca n - 1.",
            "Incorreta: o TCL vale independentemente de σ ser conhecido.",
            "Incorreta: a variância de t_ν é ν/(ν - 2) > 1 (para ν > 2)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-13",
        "category": "pe-testes-regressao",
        "subtopic": "6.7 Teste para Proporção",
        "level": "Básico",
        "title": "Erro-padrão sob H₀ no teste de proporção",
        "stem": "Uma empresa afirma que a taxa histórica de cancelamento de assinatura é p₀ = 0,20. Em uma amostra aleatória de n = 100 clientes após mudança de preço, observaram-se k = 28 cancelamentos (p̂ = 0,28). Qual é a estatística Z_obs do teste para H₀: p = 0,20?",
        "code": "",
        "options": [
            "Z_obs = +2,00",
            "Z_obs = +1,78",
            "Z_obs = +0,80",
            "Z_obs = +4,00",
            "Z_obs = +2,50"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: sob H₀, EP₀ = √(0,20 × 0,80 / 100) = 0,04; Z_obs = (0,28 - 0,20) / 0,04 = +2,00.",
        "steps": [
            "Calcule EP₀ = √[p₀(1 - p₀)/n] = √(0,16 / 100) = √0,0016 = 0,04.",
            "Calcule Z_obs = (0,28 - 0,20) / 0,04 = 0,08 / 0,04 = +2,00."
        ],
        "optionExplanations": [
            "Correta: usa p₀ = 0,20 no denominador, resultando em EP₀ = 0,04 e Z_obs = +2,00.",
            "Incorreta: 1,78 usa erroneamente p̂ = 0,28 no erro-padrão em vez de p₀ = 0,20.",
            "Incorreta: 0,80 erra o cálculo da raiz ou da divisão.",
            "Incorreta: 4,00 usa EP = 0,02 indevidamente.",
            "Incorreta: 2,50 divide 0,10 por 0,04."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-14",
        "category": "pe-testes-regressao",
        "subtopic": "6.7 Teste para Proporção",
        "level": "Intermediário",
        "title": "Condição de validade da aproximação Normal para proporção",
        "stem": "Um analista pretende testar H₀: p = 0,02 com uma amostra de apenas n = 50 usuários usando o Teste Z assintótico para proporção. Por que esse procedimento é inadequado?",
        "code": "",
        "options": [
            "Porque p₀ é menor que 0,50.",
            "Porque n · p₀ = 50 × 0,02 = 1 < 5, violando a condição de aproximação Normal da Binomial.",
            "Porque testes de proporção exigem sempre a distribuição t de Student com 49 graus de liberdade.",
            "Porque n = 50 é maior que 30, o que impede o uso da Normal.",
            "Porque não foi informado o desvio-padrão amostral s."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: exige-se n·p₀ ≥ 5 e n·(1 - p₀) ≥ 5 para que a distribuição amostral de p̂ seja bem aproximada pela Normal.",
        "steps": [
            "Verifique n·p₀ = 50 × 0,02 = 1.",
            "Como 1 < 5, a distribuição Binomial(50; 0,02) é fortemente assimétrica; deve-se usar o teste binomial exato."
        ],
        "optionExplanations": [
            "Incorreta: p₀ pode ser pequeno se n for grande o bastante para manter n·p₀ ≥ 5.",
            "Correta: n·p₀ = 1 < 5 invalida a aproximação Normal.",
            "Incorreta: proporções não usam distribuição t de Student.",
            "Incorreta: n > 30 ajuda na média, mas em proporções raras é o produto n·p₀ que manda.",
            "Incorreta: a variância sob H₀ é determinada diretamente por p₀(1 - p₀)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-15",
        "category": "pe-testes-regressao",
        "subtopic": "6.8 Comparação de Duas Populações",
        "level": "Intermediário",
        "title": "Delineamento pareado vs. amostras independentes",
        "stem": "Um DBA executou as MESMAS 5 consultas SQL antes e depois da criação de um índice, medindo as reduções de tempo d_i = [4, 6, 5, 3, 7] ms (d̄ = 5,0; s_d² = 2,5). Qual é o teste adequado, seus graus de liberdade e o valor aproximado de t_obs?",
        "code": "",
        "options": [
            "Teste t para amostras independentes, gl = 8, t_obs ≈ 3,16.",
            "Teste t pareado, gl = 4, t_obs = 5,0 / √(2,5 / 5) ≈ 7,07.",
            "Teste t pareado, gl = 8, t_obs = 5,0 / 2,5 = 2,00.",
            "Teste Qui-Quadrado de independência, gl = 1, χ² = 25,0.",
            "Teste Z de duas proporções com p̂ combinada."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: as mesmas 5 queries formam pares dependentes; gl = n - 1 = 4 e t_obs = 5,0 / √(0,5) ≈ 7,07.",
        "steps": [
            "Mesmas unidades medidas antes/depois definem amostras pareadas (n = 5 pares -> gl = 4).",
            "EP_d = √(s_d² / n) = √(2,5 / 5) = √0,5 ≈ 0,7071.",
            "t_obs = 5,0 / 0,7071 ≈ 7,07."
        ],
        "optionExplanations": [
            "Incorreta: as amostras não são independentes, pois medem as mesmas 5 queries.",
            "Correta: teste t pareado com gl = 5 - 1 = 4 e t_obs = 5/√0,5 ≈ 7,07.",
            "Incorreta: emparelhamento usa gl = n - 1 = 4 (não 2n - 2) e divide s_d por √n.",
            "Incorreta: os dados são tempos contínuos em ms, não contagens categóricas.",
            "Incorreta: trata-se de médias pareadas, não proporções."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-16",
        "category": "pe-testes-regressao",
        "subtopic": "6.8 Comparação de Duas Populações",
        "level": "Avançado",
        "title": "Variância combinada (pooled) em duas amostras independentes",
        "stem": "Em um Teste t para duas populações normais independentes com variâncias populacionais iguais desconhecidas, tem-se n₁ = 12, s₁² = 20 e n₂ = 8, s₂² = 38. Quais são os graus de liberdade e a variância combinada s_p²?",
        "code": "",
        "options": [
            "gl = 20 e s_p² = 29,0",
            "gl = 18 e s_p² = 27,0",
            "gl = 18 e s_p² = 29,0",
            "gl = 19 e s_p² = 27,0",
            "gl = 18 e s_p² = 58,0"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: gl = 12 + 8 - 2 = 18; s_p² = (11·20 + 7·38) / 18 = (220 + 266) / 18 = 486 / 18 = 27,0.",
        "steps": [
            "Graus de liberdade combinados: gl = n₁ + n₂ - 2 = 12 + 8 - 2 = 18.",
            "s_p² = [(n₁-1)s₁² + (n₂-1)s₂²] / (n₁ + n₂ - 2) = (220 + 266) / 18 = 27,0."
        ],
        "optionExplanations": [
            "Incorreta: 29,0 é média simples de 20 e 38, ignorando pesos distintos n₁-1 e n₂-1; e gl = 18.",
            "Correta: gl = 18 e média ponderada pelos graus de liberdade resulta em s_p² = 27,0.",
            "Incorreta: média aritmética simples (29,0) só vale quando n₁ = n₂.",
            "Incorreta: subtrai-se 2 (um por cada média estimada), logo gl = 18.",
            "Incorreta: 58,0 é a soma das variâncias."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-17",
        "category": "pe-testes-regressao",
        "subtopic": "6.9 Teste Qui-Quadrado",
        "level": "Básico",
        "title": "Teste Qui-Quadrado de aderência",
        "stem": "Um modelo teórico prevê distribuição de tráfego em 3 planos (Básico, Pro, Enterprise) nas proporções 50%, 30% e 20%. Em N = 200 assinaturas observadas, registraram-se O = [110, 54, 36]. Qual é o valor de χ²_obs e seus graus de liberdade?",
        "code": "",
        "options": [
            "χ²_obs = 2,00 e gl = 2",
            "χ²_obs = 2,00 e gl = 3",
            "χ²_obs = 1,00 e gl = 2",
            "χ²_obs = 20,0 e gl = 2",
            "χ²_obs = 4,00 e gl = 1"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: E = [100, 60, 40]; χ² = 10²/100 + (-6)²/60 + (-4)²/40 = 1,0 + 0,6 + 0,4 = 2,00 com gl = 3 - 1 = 2.",
        "steps": [
            "Calcule E = [200×0,5; 200×0,3; 200×0,2] = [100, 60, 40].",
            "χ² = (110-100)²/100 + (54-60)²/60 + (36-40)²/40 = 1,0 + 0,6 + 0,4 = 2,00.",
            "Como há k = 3 categorias e nenhum parâmetro estimado da amostra, gl = 3 - 1 = 2."
        ],
        "optionExplanations": [
            "Correta: χ²_obs = 2,00 e gl = 2.",
            "Incorreta: na aderência com proporções dadas, gl = k - 1 = 2.",
            "Incorreta: somou apenas o primeiro termo ou errou os quadrados.",
            "Incorreta: erro de casa decimal no cálculo de Σ(O-E)²/E.",
            "Incorreta: k = 3 categorias resultam em gl = 2, não 1."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-18",
        "category": "pe-testes-regressao",
        "subtopic": "6.9 Teste Qui-Quadrado",
        "level": "Intermediário",
        "title": "Graus de liberdade e condição de validade na tabela de contingência",
        "stem": "Em um Teste Qui-Quadrado de independência cruzando Sistema Operacional (3 categorias: Linux, Windows, macOS) e Navegador (4 categorias: Chrome, Firefox, Edge, Safari), quais são os graus de liberdade (gl) e qual é o critério prático mínimo para as frequências esperadas E_ij?",
        "code": "",
        "options": [
            "gl = 12 e O_ij ≥ 5",
            "gl = 6 e E_ij ≥ 5",
            "gl = 7 e E_ij ≥ 30",
            "gl = 11 e E_ij ≥ 1",
            "gl = 6 e p̂ ≥ 0,05"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: gl = (r - 1)(c - 1) = (3 - 1)(4 - 1) = 6, com condição prática de frequências esperadas E_ij ≥ 5.",
        "steps": [
            "Para tabela r × c = 3 × 4, gl = (3 - 1)(4 - 1) = 2 × 3 = 6.",
            "A aproximação Qui-Quadrado requer que as frequências esperadas E_ij sejam pelo menos 5."
        ],
        "optionExplanations": [
            "Incorreta: 12 é r×c, não (r-1)(c-1); além disso, a regra vale para esperadas E_ij, não observadas O_ij.",
            "Correta: gl = (3-1)(4-1) = 6 e critério E_ij ≥ 5.",
            "Incorreta: gl é 6, e não se exige E_ij ≥ 30.",
            "Incorreta: 11 seria r×c - 1 (aderência de 12 células), não independência.",
            "Incorreta: o critério clássico refere-se às contagens esperadas E_ij ≥ 5."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-19",
        "category": "pe-testes-regressao",
        "subtopic": "6.10 Dispersão e Covariância",
        "level": "Básico",
        "title": "Cálculo da covariância amostral s_xy",
        "stem": "Dados os três pares (x, y): (1, 2), (2, 5) e (3, 5), qual é o valor da covariância amostral s_xy?",
        "code": "",
        "options": [
            "s_xy = 1,0",
            "s_xy = 1,5",
            "s_xy = 3,0",
            "s_xy = 0,75",
            "s_xy = -1,5"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: x̄ = 2, ȳ = 4; S_xy = (-1)(-2) + (0)(1) + (1)(1) = 3; s_xy = 3 / (3 - 1) = 1,5.",
        "steps": [
            "Médias: x̄ = (1+2+3)/3 = 2; ȳ = (2+5+5)/3 = 4.",
            "Soma de produtos: S_xy = (1-2)(2-4) + (2-2)(5-4) + (3-2)(5-4) = 2 + 0 + 1 = 3.",
            "Divida por n - 1 = 2: s_xy = 3 / 2 = 1,5."
        ],
        "optionExplanations": [
            "Incorreta: 1,0 divide por n = 3 em vez de n - 1 = 2 na covariância amostral.",
            "Correta: S_xy = 3 e n - 1 = 2 resultam em s_xy = 1,5.",
            "Incorreta: 3,0 é S_xy sem dividir por n - 1.",
            "Incorreta: 0,75 divide por 4.",
            "Incorreta: os desvios positivos dominam, logo s_xy > 0."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-20",
        "category": "pe-testes-regressao",
        "subtopic": "6.10 Dispersão e Covariância",
        "level": "Intermediário",
        "title": "Sensibilidade da covariância à escala vs. relação não linear",
        "stem": "Considere duas afirmações sobre a covariância amostral s_xy:\nI. Se multiplicarmos todos os valores de Y por 100 (ex.: de reais para centavos), s_xy também fica multiplicada por 100.\nII. Se s_xy = 0 entre X e Y, então X e Y são necessariamente independentes.\nAssinale a alternativa CORRETA:",
        "code": "",
        "options": [
            "Ambas as afirmações são verdadeiras.",
            "Apenas I é verdadeira.",
            "Apenas II é verdadeira.",
            "Ambas as afirmações são falsas.",
            "I é verdadeira apenas se X e Y forem variáveis qualitativas."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: s_xy é linear em escala (I verdadeira), mas s_xy = 0 indica apenas ausência de associação linear, não independência geral (II falsa).",
        "steps": [
            "Para Y' = 100Y, (y'_i - ȳ') = 100(y_i - ȳ), logo s_{xy'} = 100·s_{xy}.",
            "Relações não lineares simétricas como Y = X² em [-2, -1, 0, 1, 2] têm s_xy = 0 apesar da dependência exata."
        ],
        "optionExplanations": [
            "Incorreta: II é falsa porque covariância zero não exclui dependência não linear.",
            "Correta: I é verdadeira e II é falsa.",
            "Incorreta: I é verdadeira e II é falsa.",
            "Incorreta: I é verdadeira pela linearidade da soma.",
            "Incorreta: covariância aplica-se a variáveis quantitativas."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-21",
        "category": "pe-testes-regressao",
        "subtopic": "6.11 Correlação de Pearson",
        "level": "Básico",
        "title": "Cálculo de r a partir de s_xy, s_x e s_y",
        "stem": "Em uma análise de métricas de sistema, obtiveram-se covariância amostral s_xy = 12, desvio-padrão s_x = 3 e desvio-padrão s_y = 5. Qual é o coeficiente de correlação linear de Pearson (r)?",
        "code": "",
        "options": [
            "r = 0,60",
            "r = 0,80",
            "r = 1,50",
            "r = 0,64",
            "r = 0,90"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: r = s_xy / (s_x · s_y) = 12 / (3 × 5) = 12 / 15 = 0,80.",
        "steps": [
            "Multiplique s_x · s_y = 3 × 5 = 15.",
            "Divida s_xy por s_x · s_y: r = 12 / 15 = 0,80."
        ],
        "optionExplanations": [
            "Incorreta: 0,60 seria 9/15.",
            "Correta: 12 / (3 × 5) = 0,80.",
            "Incorreta: Pearson r nunca pode exceder +1.",
            "Incorreta: 0,64 é r² = 0,80², não r.",
            "Incorreta: 0,90 seria 13,5/15."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-22",
        "category": "pe-testes-regressao",
        "subtopic": "6.11 Correlação de Pearson",
        "level": "Intermediário",
        "title": "Invariância do coeficiente de Pearson sob transformações lineares",
        "stem": "Um cientista de dados calcula r(X, Y) = -0,76 entre temperatura do processador em Celsius (X) e margem de clock em MHz (Y). Se converter X para Fahrenheit (X' = 1,8X + 32) e converter Y para GHz (Y' = Y / 1000), qual será o novo valor de r(X', Y')?",
        "code": "",
        "options": [
            "r = -0,76",
            "r = +0,76",
            "r = -0,76 × 1,8 / 1000",
            "r = -0,76 + 32",
            "r = 0,5776"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: transformações lineares com inclinações positivas (a = 1,8 > 0 e c = 0,001 > 0) preservam exatamente r = -0,76.",
        "steps": [
            "Constantes aditivas (+32) não alteram desvios (x_i - x̄).",
            "Fatores positivos (1,8 e 0,001) aparecem no numerador e se cancelam com os mesmos fatores nos desvios-padrão."
        ],
        "optionExplanations": [
            "Correta: r é adimensional e invariante a transformações lineares positivas.",
            "Incorreta: o sinal só inverteria se exatamente uma das inclinações fosse negativa.",
            "Incorreta: essa transformação afeta a covariância s_xy, não r.",
            "Incorreta: somar constante não desloca r.",
            "Incorreta: 0,5776 é r², não r."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-23",
        "category": "pe-testes-regressao",
        "subtopic": "6.12 Correlação ≠ Causalidade",
        "level": "Básico",
        "title": "Identificando variável confundidora em métricas de software",
        "stem": "Em logs históricos de um e-commerce, observa-se forte correlação positiva (r = +0,89) entre o número de mensagens enviadas pelo serviço de notificação e a taxa de falhas no banco de dados. Qual explicação representa uma variável confundidora (confounder)?",
        "code": "",
        "options": [
            "As mensagens de notificação são enviadas por UDP e corrompem os índices do banco.",
            "Campanhas promocionais geram picos simultâneos de acessos, que disparam mais notificações e sobrecarregam o banco de dados.",
            "O coeficiente r = 0,89 é maior que 0,05, provando causalidade ao nível de 5%.",
            "O banco de dados envia notificações manualmente sempre que um registro é lido.",
            "Qualquer correlação acima de 0,80 garante que uma variável causa a outra."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: o pico de acessos atua como causa comum Z (X ← Z → Y), explicando a correlação sem relação causal direta entre X e Y.",
        "steps": [
            "Variável confundidora Z influencia tanto X (notificações) quanto Y (falhas no banco).",
            "Controlar por Z ou realizar experimento randomizado separa associação espúria de efeito causal."
        ],
        "optionExplanations": [
            "Incorreta: descreve uma hipótese causal direta pouco plausível em vez de um confundidor.",
            "Correta: o volume de acessos da campanha é a causa comum Z que move X e Y juntos.",
            "Incorreta: comparar r com α = 0,05 é erro conceitual (e nem significância estatística prova causalidade).",
            "Incorreta: não caracteriza variável confundidora externa.",
            "Incorreta: força da correlação não implica causalidade."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-24",
        "category": "pe-testes-regressao",
        "subtopic": "6.12 Correlação ≠ Causalidade",
        "level": "Avançado",
        "title": "Paradoxo de Simpson e papel da randomização",
        "stem": "Ao comparar dois servidores (S1 e S2), S1 teve menor taxa média global de sucesso que S2. Contudo, ao separar os dados por tipo de requisição ('Leve' e 'Pesada'), S1 venceu S2 em AMBOS os estratos. Como esse fenômeno se chama e por que um Teste A/B randomizado o evita?",
        "code": "",
        "options": [
            "Viés de heteroscedasticidade; o Teste A/B usa amostras pareadas.",
            "Paradoxo de Simpson; a randomização distribui requisições leves e pesadas em proporções equilibradas entre S1 e S2.",
            "Erro Tipo I; a randomização zera α automaticamente.",
            "Multicolinearidade; a randomização remove o intercepto α̂ da regressão.",
            "Superajustamento (overfitting); a randomização reduz os graus de liberdade."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: no Paradoxo de Simpson, o desbalanceamento da variável confundidora inverte a associação agregada; a randomização equilibra confundidores entre os grupos.",
        "steps": [
            "Se S1 recebeu maioria de requisições pesadas (mais difíceis), sua média global cai mesmo sendo superior em cada estrato.",
            "Sortear aleatoriamente as requisições entre S1 e S2 garante proporções similares de casos leves e pesados."
        ],
        "optionExplanations": [
            "Incorreta: heteroscedasticidade trata de variância não constante dos resíduos, não inversão de subgrupos.",
            "Correta: definição exata do Paradoxo de Simpson e do mecanismo de equilíbrio via randomização.",
            "Incorreta: randomização não zera o nível de significância α.",
            "Incorreta: multicolinearidade ocorre entre preditoras em regressão múltipla.",
            "Incorreta: trata-se de confundimento por agregação, não overfitting."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-25",
        "category": "pe-testes-regressao",
        "subtopic": "6.13 Regressão Linear Simples",
        "level": "Básico",
        "title": "Determinando intercepto α̂ pelo centroide (x̄, ȳ)",
        "stem": "Em uma regressão linear simples ŷ = α̂ + β̂x ajustada por mínimos quadrados, sabe-se que x̄ = 10, ȳ = 50 e a inclinação estimada é β̂ = 3,5. Qual é a equação da reta e o valor previsto ŷ para x = 12?",
        "code": "",
        "options": [
            "ŷ = 15,0 + 3,5x  e  ŷ(12) = 57,0",
            "ŷ = 50,0 + 3,5x  e  ŷ(12) = 92,0",
            "ŷ = 3,5 + 15,0x  e  ŷ(12) = 183,5",
            "ŷ = -15,0 + 3,5x  e  ŷ(12) = 27,0",
            "ŷ = 10,0 + 3,5x  e  ŷ(12) = 52,0"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: α̂ = ȳ - β̂x̄ = 50 - 3,5(10) = 15,0; para x = 12, ŷ = 15,0 + 3,5(12) = 57,0.",
        "steps": [
            "Toda reta OLS passa por (x̄, ȳ), logo α̂ = 50 - 3,5 × 10 = 15,0.",
            "Substitua x = 12 na reta ŷ = 15,0 + 3,5x: 15,0 + 42,0 = 57,0."
        ],
        "optionExplanations": [
            "Correta: α̂ = 15,0 e ŷ(12) = 57,0.",
            "Incorreta: usou ȳ diretamente no lugar de α̂.",
            "Incorreta: trocou intercepto e inclinação.",
            "Incorreta: errou o sinal de α̂ = 50 - 35 = +15.",
            "Incorreta: usou x̄ = 10 como intercepto."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-26",
        "category": "pe-testes-regressao",
        "subtopic": "6.13 Regressão Linear Simples",
        "level": "Intermediário",
        "title": "Fórmula OLS da inclinação β̂",
        "stem": "Em um estudo relacionando tamanho de lote (x) e tempo de processamento em ms (y), calcularam-se S_xx = 15, S_yy = 180 e S_xy = 45. Qual é o estimador de mínimos quadrados da inclinação β̂?",
        "code": "",
        "options": [
            "β̂ = 0,25",
            "β̂ = 3,00",
            "β̂ = 12,00",
            "β̂ = 0,87",
            "β̂ = 4,00"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: β̂ = S_xy / S_xx = 45 / 15 = 3,00.",
        "steps": [
            "Pela fórmula OLS de regressão de Y em x: β̂ = S_xy / S_xx.",
            "Substituindo: β̂ = 45 / 15 = 3,00 ms por unidade de lote."
        ],
        "optionExplanations": [
            "Incorreta: 0,25 resulta de dividir S_xy por S_yy (45/180), que seria a inclinação da regressão inversa X em y.",
            "Correta: β̂ = S_xy / S_xx = 45 / 15 = 3,00.",
            "Incorreta: 12,00 é S_yy / S_xx.",
            "Incorreta: 0,866 é o coeficiente de correlação r = 45 / √(15×180), não β̂.",
            "Incorreta: 4,00 é S_yy / S_xy."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-27",
        "category": "pe-testes-regressao",
        "subtopic": "6.14 R² e Análise de Resíduos",
        "level": "Básico",
        "title": "Relação entre SQT, SQE, r e R²",
        "stem": "Em uma regressão linear simples, a soma de quadrados total vale SQT = 200 e a soma de quadrados dos resíduos vale SQE = 38. Qual é o coeficiente de determinação R² e uma possível correlação de Pearson r associada?",
        "code": "",
        "options": [
            "R² = 0,19 e r = ±0,436",
            "R² = 0,81 e r = +0,90 (ou -0,90)",
            "R² = 0,81 e r = +0,81",
            "R² = 0,90 e r = +0,81",
            "R² = 1,62 e r = +0,90"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: SQR = 200 - 38 = 162 -> R² = 162 / 200 = 0,81; na regressão simples, r = ±√R² = ±0,90.",
        "steps": [
            "SQR = SQT - SQE = 200 - 38 = 162.",
            "R² = SQR / SQT = 162 / 200 = 0,81.",
            "Como R² = r², temos |r| = √0,81 = 0,90 (sinal depende de β̂)."
        ],
        "optionExplanations": [
            "Incorreta: 0,19 é a fração NÃO explicada (SQE/SQT = 38/200).",
            "Correta: R² = 0,81 e |r| = 0,90 (sinal positivo se β̂ > 0, negativo se β̂ < 0).",
            "Incorreta: confundiu r com R².",
            "Incorreta: trocou R² por |r|.",
            "Incorreta: R² pertence sempre a [0, 1]."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-28",
        "category": "pe-testes-regressao",
        "subtopic": "6.14 R² e Análise de Resíduos",
        "level": "Intermediário",
        "title": "Cálculo de resíduo individual e diagnóstico gráfico",
        "stem": "Uma reta ajustada é ŷ = 10 + 2x. Para a observação (x = 5, y = 23), qual é o resíduo e_i, e o que indica um gráfico de resíduos (e_i vs. ŷ_i) com formato claro de parábola (U)?",
        "code": "",
        "options": [
            "e_i = -3; indica que o modelo linear é perfeito.",
            "e_i = +3; indica violação da linearidade (um termo não linear pode ser necessário).",
            "e_i = +13; indica que Σe_i ≠ 0 no OLS.",
            "e_i = +3; indica apenas que R² = 1,0.",
            "e_i = -20; indica multicolinearidade severa."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: ŷ = 10 + 2(5) = 20 -> e_i = y_i - ŷ_i = 23 - 20 = +3; padrão em U nos resíduos denuncia não-linearidade.",
        "steps": [
            "Calcule ŷ = 10 + 2(5) = 20 e e_i = 23 - 20 = +3.",
            "Em um modelo linear adequado, os resíduos devem se distribuir aleatoriamente em torno de 0; formato de U revela relação curva."
        ],
        "optionExplanations": [
            "Incorreta: a definição padrão é e_i = y_i - ŷ_i = +3 (não ŷ_i - y_i), e padrão em U indica defeito.",
            "Correta: e_i = +3 e curvatura nos resíduos sugere componente quadrática/não linear.",
            "Incorreta: errou a conta de ŷ(5) = 20; além disso, Σe_i = 0 sempre vale no OLS com intercepto.",
            "Incorreta: se R² = 1, todos os resíduos seriam 0.",
            "Incorreta: errou o cálculo e o conceito."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-29",
        "category": "pe-testes-regressao",
        "subtopic": "6.15 Testes A/B e Aplicações ADS",
        "level": "Intermediário",
        "title": "Armadilha do peeking em Testes A/B contínuos",
        "stem": "Em um Teste A/B de checkout, a equipe consulta o p-valor a cada hora e decide encerrar o teste imediatamente na primeira vez que p ≤ 0,05. Qual é a consequência estatística dessa prática ('peeking')?",
        "code": "",
        "options": [
            "Reduz o Erro Tipo I abaixo de 1% automaticamente.",
            "Inflaciona fortemente a taxa real de Erro Tipo I (falsos positivos) muito acima dos 5% nominais.",
            "Garante que o poder do teste seja exatamente 1,00.",
            "Transforma o teste unilateral em teste Qui-Quadrado.",
            "Elimina a necessidade de randomização entre controle e variante."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: olhar repetidamente os dados e parar no primeiro p ≤ 0,05 aumenta muito a chance acumulada de falso positivo (Erro Tipo I).",
        "steps": [
            "Testes clássicos com α = 0,05 supõem uma única checagem ao atingir o tamanho n planejado.",
            "Múltiplas paradas opcionais exigem testes sequenciais específicos (ou alpha spending), caso contrário α real dispara."
        ],
        "optionExplanations": [
            "Incorreta: ocorre o oposto — a taxa de falso positivo sobe acima de 5%.",
            "Correta: múltiplas oportunidades para rejeitar H₀ acumulam erro Tipo I.",
            "Incorreta: parar cedo com amostra pequena pode tanto gerar falso positivo quanto prejudicar estimativas.",
            "Incorreta: não muda a natureza do teste.",
            "Incorreta: randomização continua indispensável."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q6-30",
        "category": "pe-testes-regressao",
        "subtopic": "6.15 Testes A/B e Aplicações ADS",
        "level": "Avançado",
        "title": "Significância estatística vs. relevância prática com grande volume de logs",
        "stem": "Um teste A/B com n = 2.000.000 de acessos por variante detecta aumento na conversão de 10,00% para 10,08%, com p-valor = 0,0002. Qual recomendação de engenharia é mais sensata?",
        "code": "",
        "options": [
            "Como p = 0,0002 é minúsculo, o ganho absoluto também é obrigatoriamente enorme e o deploy deve ser feito a qualquer custo.",
            "O ganho de +0,08 p.p. é estatisticamente significativo devido ao n gigantesco, mas deve ser confrontado com o custo de manutenção e infraestrutura (relevância prática).",
            "O p-valor pequeno prova que houve erro de cálculo, pois diferenças de 0,08 p.p. nunca podem ter p < 0,05.",
            "Deve-se descartar 99% dos dados até que p-valor suba acima de 0,05.",
            "Deve-se substituir o Teste Z por um Teste t com gl = 1."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: amostras enormes dão poder altíssimo para detectar diferenças minúsculas (p pequeno), exigindo avaliar relevância prática/econômica separadamente.",
        "steps": [
            "Com n = 2 milhões, o erro-padrão fica minúsculo, tornando até +0,08 p.p. estatisticamente significativo.",
            "Significância estatística responde 'o efeito é distinguível do acaso?'; relevância prática responde 'vale o custo de negócio/engenharia?'."
        ],
        "optionExplanations": [
            "Incorreta: p-valor pequeno NÃO mede grandeza do efeito, especialmente com n enorme.",
            "Correta: distingue rigorosamente significância estatística de relevância prática.",
            "Incorreta: com n = 2 milhões, Z ≈ 3,77 e p ≈ 0,0002 é perfeitamente possível e exato.",
            "Incorreta: jogar fora dados válidos desperdiça informação.",
            "Incorreta: proporções com n grande usam Z ou Qui-Quadrado."
        ],
        "solutionCode": ""
    }
]


CE_PE6 = [
    {
        "id": "pe-ce6-01",
        "category": "pe-testes-regressao",
        "subtopic": "6.1 Formulação de Hipóteses",
        "statement": "Em um teste de hipóteses, a hipótese nula H₀ e a hipótese alternativa H₁ devem ser formuladas sempre em termos de parâmetros populacionais (como μ ou p), jamais em termos de estatísticas amostrais (como x̄ ou p̂).",
        "answer": True,
        "steps": [
            "Estatísticas amostrais (x̄, p̂) são conhecidas após coletarmos a amostra; não faz sentido testar hipóteses sobre um número já observado.",
            "O objetivo da inferência é decidir sobre o parâmetro desconhecido da população (μ, p, σ²)."
        ],
        "keyPoint": "Hipóteses estatísticas testam parâmetros populacionais, usando estatísticas apenas como evidência."
    },
    {
        "id": "pe-ce6-02",
        "category": "pe-testes-regressao",
        "subtopic": "6.2 Erros Tipo I e II",
        "statement": "Para um tamanho de amostra n fixo, ao reduzirmos o nível de significância α (por exemplo, de 5% para 1%), a probabilidade β de Erro Tipo II também diminui automaticamente.",
        "answer": False,
        "steps": [
            "Reduzir α exige evidência mais extrema para rejeitar H₀, encolhendo a Região Crítica.",
            "Com Região Crítica menor e n fixo, fica mais fácil falhar em rejeitar uma H₀ falsa — logo β AUMENTA e o poder (1 - β) cai."
        ],
        "keyPoint": "Com n fixo, existe trade-off inverso entre α e β: baixar α eleva β."
    },
    {
        "id": "pe-ce6-03",
        "category": "pe-testes-regressao",
        "subtopic": "6.4 Significância via p-valor",
        "statement": "Um p-valor igual a 0,03 indica que a probabilidade de a hipótese nula H₀ ser verdadeira, dados os resultados observados na amostra, é exatamente 3%.",
        "answer": False,
        "steps": [
            "O p-valor é P(estatística tão ou mais extrema que a observada | H₀ verdadeira).",
            "Ele NÃO representa P(H₀ verdadeira | dados); na estatística frequentista, H₀ não possui distribuição de probabilidade."
        ],
        "keyPoint": "p-valor = P(dados extremos | H₀), nunca P(H₀ | dados)."
    },
    {
        "id": "pe-ce6-04",
        "category": "pe-testes-regressao",
        "subtopic": "6.6 Teste t de Student",
        "statement": "Quando o desvio-padrão populacional σ é desconhecido em uma população Normal e utilizamos o desvio-padrão amostral s, a estatística (X̄ - μ₀)/(S/√n) sob H₀ segue distribuição t de Student com n - 1 graus de liberdade.",
        "answer": True,
        "steps": [
            "Estimar σ por s introduz variabilidade extra controlada pela família t de Student.",
            "A perda de 1 grau de liberdade decorre da estimação de x̄ no cálculo de s (gl = n - 1)."
        ],
        "keyPoint": "σ desconhecido -> use s e distribuição t com gl = n - 1."
    },
    {
        "id": "pe-ce6-05",
        "category": "pe-testes-regressao",
        "subtopic": "6.7 Teste para Proporção",
        "statement": "No teste de hipóteses para uma proporção populacional H₀: p = p₀, o erro-padrão no denominador da estatística Z deve ser calculado com p₀(1 - p₀)/n em vez de p̂(1 - p̂)/n.",
        "answer": True,
        "steps": [
            "A estatística de teste é construída supondo H₀ verdadeira.",
            "Sob H₀, a variância de Bernoulli é p₀(1 - p₀), logo EP₀ = √[p₀(1 - p₀)/n]."
        ],
        "keyPoint": "Teste de proporção (1 amostra) usa p₀ no erro-padrão; IC para proporção usa p̂."
    },
    {
        "id": "pe-ce6-06",
        "category": "pe-testes-regressao",
        "subtopic": "6.8 Comparação de 2 Populações",
        "statement": "Ao medir o tempo de resposta de 12 consultas SQL antes e depois da criação de um índice (as mesmas 12 consultas nos dois momentos), o procedimento correto é o Teste t para amostras independentes com 22 graus de liberdade.",
        "answer": False,
        "steps": [
            "As duas medições são feitas nas mesmas 12 unidades (consultas), formando pares dependentes.",
            "O procedimento correto é o Teste t pareado sobre as diferenças d_i = Antes - Depois, com gl = 12 - 1 = 11."
        ],
        "keyPoint": "Antes/depois nas mesmas unidades exige Teste t pareado (gl = n - 1)."
    },
    {
        "id": "pe-ce6-07",
        "category": "pe-testes-regressao",
        "subtopic": "6.9 Teste Qui-Quadrado",
        "statement": "Em um Teste Qui-Quadrado de independência aplicado a uma tabela de contingência com 4 linhas e 3 colunas, a estatística χ² possui 6 graus de liberdade e região crítica unilateral à direita.",
        "answer": True,
        "steps": [
            "Para r = 4 e c = 3, gl = (r - 1)(c - 1) = 3 × 2 = 6.",
            "Como os desvios são elevados ao quadrado em Σ(O - E)²/E, apenas valores grandes à direita evidenciam afastamento de H₀."
        ],
        "keyPoint": "Tabela r × c tem gl = (r - 1)(c - 1) e região crítica à direita."
    },
    {
        "id": "pe-ce6-08",
        "category": "pe-testes-regressao",
        "subtopic": "6.11 Correlação de Pearson",
        "statement": "Se o coeficiente de correlação linear de Pearson entre X e Y for r = 0, então não existe nenhuma relação funcional determinística (nem mesmo quadrática ou exponencial) entre X e Y.",
        "answer": False,
        "steps": [
            "O coeficiente r mede exclusivamente a força da associação LINEAR entre X e Y.",
            "Por exemplo, para X ∈ {-2, -1, 0, 1, 2} e Y = X², Y é função exata de X, porém r = 0 por simetria."
        ],
        "keyPoint": "r = 0 indica ausência de relação linear, não ausência de relação não linear."
    },
    {
        "id": "pe-ce6-09",
        "category": "pe-testes-regressao",
        "subtopic": "6.13–6.14 Regressão e R²",
        "statement": "Na regressão linear simples ajustada pelo método dos mínimos quadrados ordinários (com intercepto α̂), a reta passa exatamente pelo ponto (x̄, ȳ) e a soma dos resíduos Σ(y_i - ŷ_i) é sempre igual a zero.",
        "answer": True,
        "steps": [
            "Como α̂ = ȳ - β̂x̄, temos ŷ(x̄) = α̂ + β̂x̄ = ȳ.",
            "A primeira equação normal do método OLS impõe ∂(SQE)/∂α̂ = -2 Σ(y_i - α̂ - β̂x_i) = 0, logo Σe_i = 0."
        ],
        "keyPoint": "Invariantes OLS com intercepto: passa em (x̄, ȳ) e Σe_i = 0."
    },
    {
        "id": "pe-ce6-10",
        "category": "pe-testes-regressao",
        "subtopic": "6.12 & 6.15 Causalidade e A/B",
        "statement": "Observar correlação de Pearson r = +0,94 e p-valor < 0,001 entre duas séries observacionais de uso de servidor é suficiente para provar que uma variável causa diretamente a outra.",
        "answer": False,
        "steps": [
            "Dados observacionais podem sofrer influência de variáveis confundidoras (X ← Z → Y), causalidade reversa ou tendências espúrias.",
            "Significância estatística não equivale a prova causal; causalidade requer desenho experimental (ex.: Teste A/B randomizado) ou controle causal rigoroso."
        ],
        "keyPoint": "Correlação alta + p-valor pequeno não provam causalidade em dados observacionais."
    }
]


CLASSICAL_PE6 = [
    {
        "id": "pe-cl-6-1",
        "module": "pe-testes-regressao",
        "source": "BM6 Cap. 12 (12.4, 12.5 e 12.8, pp. 339-351) — Teste Z de Hipótese e p-valor para SLA de API",
        "title": "Auditoria Estatística de Latência de Microsserviço (5 Passos + p-valor)",
        "problem": (
            "Um contrato de SLA estipula que o tempo médio de resposta de um endpoint de autenticação é μ₀ = 120 ms, com desvio-padrão populacional histórico conhecido σ = 15 ms. "
            "Após implantar cache em memória, a equipe coletou uma amostra aleatória de n = 36 requisições e obteve média amostral x̄ = 114 ms. "
            "Execute os 5 passos formais do Teste de Hipóteses para verificar se o cache REDUZIU a latência média ao nível α = 0,05 (dado z_0,05 = -1,645 e Φ(-2,40) = 0,0082)."
        ),
        "idea": (
            "Como σ = 15 ms é conhecido e n = 36 ≥ 30, aplicamos o Teste Z unilateral à esquerda (H₁: μ < 120). "
            "Calculamos o erro-padrão EP = σ/√n, obtemos Z_obs e validamos a decisão tanto pela Região Crítica quanto pelo p-valor."
        ),
        "code": """# Resolução Estruturada em 5 Passos — Teste Z Unilateral à Esquerda
Parâmetros dados: μ₀ = 120 ms | σ = 15 ms | n = 36 | x̄ = 114 ms | α = 0,05

Passo 1 — Formulação das Hipóteses:
  H₀: μ = 120 ms   (o cache não alterou a latência média)
  H₁: μ < 120 ms   (o cache reduziu a latência média — unilateral à esquerda)

Passo 2 — Estatística de Teste (σ conhecido, sob H₀):
  Z = (X̄ - μ₀) / (σ / √n) ~ N(0, 1)

Passo 3 — Região Crítica (α = 0,05 à esquerda):
  z_c = -1,645
  RC = { z ∈ ℝ : z ≤ -1,645 }

Passo 4 — Cálculo Amostral:
  EP = σ / √n = 15 / √36 = 15 / 6 = 2,5 ms
  Z_obs = (114 - 120) / 2,5 = -6 / 2,5 = -2,40
  p-valor = P(Z ≤ -2,40 | H₀) = Φ(-2,40) = 0,0082

Passo 5 — Decisão e Conclusão:
  Via RC: Z_obs = -2,40 ≤ -1,645 -> cai na Região Crítica -> REJEITAR H₀.
  Via p-valor: 0,0082 ≤ 0,05 (e inclusive ≤ 0,01) -> REJEITAR H₀.
  Conclusão: Há forte evidência estatística ao nível de 5% (p = 0,0082) de que o cache reduziu o tempo médio de resposta abaixo de 120 ms.""",
        "trace": (
            "Resumo do fluxo de decisão:\n"
            "• EP = 15 / √36 = 2,5 ms.\n"
            "• Z_obs = (114 - 120) / 2,5 = -2,40.\n"
            "• RC (α=0,05 esq.): Z ≤ -1,645; como -2,40 ∈ RC e p = 0,0082 ≤ 0,05, rejeitamos H₀."
        )
    },
    {
        "id": "pe-cl-6-2",
        "module": "pe-testes-regressao",
        "source": "BM6 Cap. 4 (4.5, pp. 80-85) & Cap. 16 (16.2–16.5, pp. 452-472) — Correlação, OLS, R² e Resíduos",
        "title": "Modelagem Linear Completa de Consultas SQL (Pearson r, α̂, β̂, R² e Resíduos)",
        "problem": (
            "Em um benchmark de banco de dados, registrou-se o número de JOINs da consulta (x) e o tempo de execução em milissegundos (y) para 5 queries:\n"
            "x = [1, 2, 3, 4, 5] e y = [14, 16, 18, 22, 30].\n"
            "Determine: (a) a covariância amostral s_xy e a correlação de Pearson r; (b) a reta de regressão OLS ŷ = α̂ + β̂x; "
            "(c) a decomposição SQT = SQR + SQE e o coeficiente R²; (d) o vetor de resíduos e_i e o diagnóstico visual do ajuste."
        ),
        "idea": (
            "Calcule primeiro as médias x̄ e ȳ e as somas de quadrados centradas S_xx, S_yy e S_xy. "
            "Com esses três blocos básicos, todas as quantidades (s_xy, r, β̂, α̂, R²) decorrem algebricamente em sequência, fechando com os resíduos e_i = y_i - ŷ_i."
        ),
        "code": """# Resolução Completa: Correlação + Regressão Linear Simples (OLS)
Dados: x = [1, 2, 3, 4, 5],  y = [14, 16, 18, 22, 30],  n = 5

(a) Médias, Somas Centradas, Covariância e Pearson r:
    x̄ = 15 / 5 = 3,0   |   ȳ = 100 / 5 = 20,0
    Desvios dx = [-2, -1, 0, +1, +2]      => S_xx = 4 + 1 + 0 + 1 + 4 = 10,0
    Desvios dy = [-6, -4, -2, +2, +10]    => S_yy = 36 + 16 + 4 + 4 + 100 = 160,0
    Produtos dx·dy = [+12, +4, 0, +2, +20]=> S_xy = 38,0
    Covariância amostral: s_xy = S_xy / (n - 1) = 38,0 / 4 = +9,5
    Correlação de Pearson: r = S_xy / √(S_xx · S_yy) = 38 / √(10 · 160) = 38 / 40 = +0,95

(b) Reta de Mínimos Quadrados (OLS):
    β̂ = S_xy / S_xx = 38,0 / 10,0 = 3,8 ms por JOIN
    α̂ = ȳ - β̂ · x̄ = 20,0 - 3,8 · 3,0 = 8,6 ms
    Equação ajustada: ŷ = 8,6 + 3,8x

(c) Decomposição SQT = SQR + SQE e R²:
    SQT = S_yy = 160,0
    Valores preditos ŷ = [12,4; 16,2; 20,0; 23,8; 27,6]
    Resíduos e = y - ŷ = [+1,6; -0,2; -2,0; -1,8; +2,4]
    SQE = 1,6² + (-0,2)² + (-2,0)² + (-1,8)² + 2,4² = 2,56 + 0,04 + 4,00 + 3,24 + 5,76 = 15,6
    SQR = SQT - SQE = 160,0 - 15,6 = 144,4
    R²  = SQR / SQT = 144,4 / 160,0 = 0,9025  (exatamente r² = 0,95²)

(d) Diagnóstico de Resíduos:
    Soma Σ e_i = 1,6 - 0,2 - 2,0 - 1,8 + 2,4 = 0,0 (confere invariante OLS).
    Sinais (+, -, -, -, +) revelam leve concavidade para cima — para x > 5 (extrapolação),
    o crescimento real da latência tende a acelerar de forma não linear.""",
        "trace": (
            "Verificação passo a passo:\n"
            "• S_xx = 10, S_yy = 160, S_xy = 38 -> s_xy = 9,5 e r = 38/40 = 0,95.\n"
            "• β̂ = 38/10 = 3,8; α̂ = 20 - 3,8(3) = 8,6 -> ŷ = 8,6 + 3,8x.\n"
            "• Resíduos [+1,6; -0,2; -2,0; -1,8; +2,4] somam 0; SQE = 15,6; SQR = 144,4; R² = 0,9025."
        )
    }
]


SIMULADO_PE6 = {
    "id": "pe-sim-6",
    "title": "Simulado Oficial PE 06 — Testes de Hipóteses, Correlação e Regressão",
    "subtitle": "H₀ vs. H₁, erros α/β e poder, região crítica e p-valor, testes Z/t/proporção/2 populações/Qui-Quadrado, Pearson r, causalidade, OLS e resíduos.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "pe-s6-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Formulação de hipóteses uni e bilaterais",
            "prompt": "<p>Um engenheiro de confiabilidade quer testar se a taxa real de falhas $p$ de um novo disco SSD é <strong>inferior</strong> ao padrão antigo $p_0 = 0{,}04$. Assinale a formulação correta das hipóteses $H_0$ e $H_1$:</p>",
            "code": "",
            "options": [
                "H₀: p̂ = 0,04  vs.  H₁: p̂ < 0,04",
                "H₀: p = 0,04  vs.  H₁: p < 0,04",
                "H₀: p < 0,04  vs.  H₁: p = 0,04",
                "H₀: p = 0,04  vs.  H₁: p ≠ 0,04",
                "H₀: μ = 0,04  vs.  H₁: μ > 0,04"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: hipóteses testam o parâmetro populacional p, nunca a proporção amostral p̂.",
                "Correta! H₀ traz a igualdade (p = 0,04) e H₁ traduz a suspeita unilateral à esquerda (p < 0,04).",
                "Incorreta: H₀ e H₁ estão trocadas; a igualdade pertence a H₀.",
                "Incorreta: 'inferior' especifica direção (<), não teste bilateral (≠).",
                "Incorreta: taxa de falhas é uma proporção p, não média μ, e o sinal estaria invertido."
            ]
        },
        {
            "id": "pe-s6-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Erros Tipo I (α), Tipo II (β) e Poder (1 - β)",
            "prompt": "<p>Sobre os erros Tipo I ($\\alpha$), Tipo II ($\\beta$) e poder ($1 - \\beta$) em um teste de hipóteses, qual afirmação é <strong>VERDADEIRA</strong>?</p>",
            "code": "",
            "options": [
                "Se α = 0,05, então o poder do teste vale obrigatoriamente 1 - 0,05 = 0,95.",
                "O Erro Tipo I ocorre quando não rejeitamos H₀ sendo H₁ verdadeira.",
                "Aumentar o tamanho da amostra n permite elevar o poder (1 - β) sem aumentar o nível de significância α.",
                "Diminuir α de 0,05 para 0,01 com n fixo reduz simultaneamente β.",
                "A soma α + β é sempre igual a 1 em testes bilaterais."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: 1 - α não é o poder; o poder é 1 - β (calculado sob H₁).",
                "Incorreta: não rejeitar H₀ quando H₁ é verdadeira é o Erro Tipo II (β).",
                "Correta! Aumentar n reduz o erro-padrão, diminuindo β e elevando o poder 1 - β.",
                "Incorreta: com n fixo, reduzir α aumenta β.",
                "Incorreta: α e β condicionam em hipóteses diferentes e não somam 1."
            ]
        },
        {
            "id": "pe-s6-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Região Crítica e lógica dos 5 passos",
            "prompt": "<p>Em um teste $Z$ unilateral à direita ($H_1: \\mu > \\mu_0$) com nível $\\alpha = 0{,}01$, sabendo que $\\Phi(2{,}326) = 0{,}99$ e $\\Phi(2{,}576) = 0{,}995$, qual é a Região Crítica?</p>",
            "code": "",
            "options": [
                "RC = { z : z ≥ 2,326 }",
                "RC = { z : z ≤ -2,326 ou z ≥ +2,326 }",
                "RC = { z : z ≥ 2,576 }",
                "RC = { z : z ≤ -2,576 ou z ≥ +2,576 }",
                "RC = { z : z ≤ 2,326 }"
            ],
            "correct": 0,
            "explanations": [
                "Correta! Toda a área α = 0,01 fica na cauda direita: P(Z ≥ 2,326) = 1 - 0,99 = 0,01.",
                "Incorreta: incluir ambas as caudas em ±2,326 resultaria em α = 0,02.",
                "Incorreta: 2,576 corresponde a α/2 = 0,005 (teste bilateral a 1%).",
                "Incorreta: essa é a RC do teste bilateral a 1%, não unilateral à direita.",
                "Incorreta: z ≤ 2,326 é a região de não-rejeição (99% da área)."
            ]
        },
        {
            "id": "pe-s6-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Decisão estatística via p-valor",
            "prompt": "<p>Um teste bilateral para a média retornou $z_{\\text{obs}} = -2{,}10$ e $p\\text{-valor} = 0{,}0357$. Considerando $\\alpha_1 = 0{,}05$ e $\\alpha_2 = 0{,}01$, qual conclusão está correta?</p>",
            "code": "",
            "options": [
                "Rejeita H₀ tanto a 5% quanto a 1%.",
                "Não rejeita H₀ a 5%, mas rejeita a 1%.",
                "Rejeita H₀ a 5%, porém não rejeita H₀ a 1%.",
                "Não rejeita H₀ em nenhum dos dois níveis.",
                "Prova que H₀ tem exatamente 3,57% de chance de ser verdadeira."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: 0,0357 > 0,01, logo não rejeita a 1%.",
                "Incorreta: se não rejeita a 5%, jamais rejeitaria a 1% (que é mais rigoroso).",
                "Correta! 0,0357 ≤ 0,05 (rejeita a 5%), mas 0,0357 > 0,01 (não rejeita a 1%).",
                "Incorreta: como p ≤ 0,05, rejeita H₀ a 5%.",
                "Incorreta: p-valor não mede a probabilidade de H₀ ser verdadeira."
            ]
        },
        {
            "id": "pe-s6-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Escolha entre Teste Z e Teste t de Student",
            "prompt": "<p>Um analista testa o tempo médio de resposta $\\mu$ de um módulo em $n = 12$ execuções independentes de distribuição normal, desconhecendo $\\sigma$ e obtendo $s = 4{,}0\\text{ ms}$. Qual distribuição e graus de liberdade devem ser usados sob $H_0$?</p>",
            "code": "",
            "options": [
                "Normal Padrão N(0, 1), pois s foi informado.",
                "Distribuição t de Student com gl = 12.",
                "Distribuição t de Student com gl = 11.",
                "Distribuição Qui-Quadrado com gl = 11.",
                "Distribuição Normal Padrão, pois n = 12 é suficiente."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: s é o desvio amostral, não o parâmetro populacional σ.",
                "Incorreta: perde-se 1 grau de liberdade ao estimar μ por x̄ no cálculo de s.",
                "Correta! Com σ desconhecido e n = 12, usa-se a distribuição t com gl = n - 1 = 11.",
                "Incorreta: Qui-Quadrado testa variância ou contagens/aderência, não a média.",
                "Incorreta: n = 12 é amostra pequena e σ é desconhecido."
            ]
        },
        {
            "id": "pe-s6-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Teste de hipóteses para proporção p",
            "prompt": "<p>Ao testar $H_0: p = 0{,}50$ contra $H_1: p > 0{,}50$ com $n = 100$ e $\\hat{p} = 0{,}60$, qual é o valor correto da estatística $Z_{\\text{obs}}$?</p>",
            "code": "",
            "options": [
                "Z_obs = +2,00",
                "Z_obs = +2,04",
                "Z_obs = +1,00",
                "Z_obs = +0,20",
                "Z_obs = +4,00"
            ],
            "correct": 0,
            "explanations": [
                "Correta! EP₀ = √(0,50×0,50/100) = 0,05; Z_obs = (0,60 - 0,50) / 0,05 = +2,00.",
                "Incorreta: 2,04 resulta de usar p̂ = 0,60 no erro-padrão em vez de p₀ = 0,50.",
                "Incorreta: errou a divisão ou usou EP = 0,10.",
                "Incorreta: errou a escala de √100.",
                "Incorreta: usou EP = 0,025."
            ]
        },
        {
            "id": "pe-s6-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Comparação de duas populações (independentes vs. pareadas)",
            "prompt": "<p>Qual experimento de comparação de duas populações corresponde a <strong>amostras dependentes (pareadas)</strong>, analisado via diferenças $d_i = x_{1i} - x_{2i}$?</p>",
            "code": "",
            "options": [
                "Comparar a nota média de 30 alunos da turma da manhã com 35 alunos distintos da turma da noite.",
                "Sortear 500 usuários para o layout A e outros 500 usuários distintos para o layout B.",
                "Medir o tempo de compilação de 15 projetos diferentes antes e depois de ativar cache paralelo nos mesmos 15 projetos.",
                "Comparar a proporção de bugs em 100 commits de Python com 100 commits distintos de Java.",
                "Verificar se a preferência por IDE independe do período do curso em uma tabela 3×4."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: alunos diferentes formam amostras independentes.",
                "Incorreta: grupos randomizados separados são amostras independentes.",
                "Correta! Cada um dos 15 projetos é medido sob as duas condições, formando pares dependentes.",
                "Incorreta: conjuntos disjuntos de commits são independentes.",
                "Incorreta: esse é um Teste Qui-Quadrado de independência entre variáveis categóricas."
            ]
        },
        {
            "id": "pe-s6-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Teste Qui-Quadrado de aderência e independência",
            "prompt": "<p>Um teste Qui-Quadrado de independência cruza <em>Plano de Assinatura</em> (4 categorias) e <em>Sistema Operacional</em> (3 categorias) com $N = 300$ usuários. Qual é a frequência esperada $E_{ij}$ para uma célula cuja linha soma $90$ e cuja coluna soma $100$, e quantos graus de liberdade tem o teste?</p>",
            "code": "",
            "options": [
                "E_ij = 30 e gl = 6",
                "E_ij = 30 e gl = 12",
                "E_ij = 95 e gl = 6",
                "E_ij = 30 e gl = 11",
                "E_ij = 10 e gl = 5"
            ],
            "correct": 0,
            "explanations": [
                "Correta! E_ij = (90 × 100) / 300 = 30 e gl = (4 - 1)(3 - 1) = 3 × 2 = 6.",
                "Incorreta: gl = (r - 1)(c - 1) = 6, não r×c = 12.",
                "Incorreta: 95 é a média de 90 e 100, não (L·C)/N.",
                "Incorreta: 11 seria r×c - 1.",
                "Incorreta: errou ambos os valores."
            ]
        },
        {
            "id": "pe-s6-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Correlação de Pearson, covariância e causalidade",
            "prompt": "<p>Considere uma nuvem de pontos com correlação linear de Pearson $r = -0{,}92$. Assinale a interpretação <strong>CORRETA</strong>:</p>",
            "code": "",
            "options": [
                "Existe uma relação linear negativa muito forte, e cerca de 84,64% da variância de Y é explicada linearmente por X (R² = 0,8464).",
                "A correlação é quase nula porque r é negativo.",
                "X certamente causa a redução de Y sem necessidade de investigar variáveis confundidoras.",
                "A inclinação β̂ da reta de regressão vale exatamente -0,92.",
                "Multiplicar X por 2 transformará r em -1,84."
            ],
            "correct": 0,
            "explanations": [
                "Correta! |r| = 0,92 é correlação forte negativa, e na regressão simples R² = (-0,92)² = 0,8464.",
                "Incorreta: o sinal negativo indica apenas direção inversa; a força depende de |r|.",
                "Incorreta: correlação alta não prova causalidade.",
                "Incorreta: β̂ = r · (s_y / s_x), logo depende das escalas de X e Y.",
                "Incorreta: r é invariante a mudanças de escala positivas e sempre pertence a [-1, 1]."
            ]
        },
        {
            "id": "pe-s6-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Regressão Linear Simples (OLS), R² e resíduos",
            "prompt": "<p>Em uma regressão linear simples $\\hat{y} = \\hat{\\alpha} + \\hat{\\beta} x$, sabe-se que $S_{xx} = 25$, $S_{xy} = 100$, $\\bar{x} = 6$ e $\\bar{y} = 30$. Qual é a equação da reta OLS?</p>",
            "code": "",
            "options": [
                "ŷ = 4,0 + 6,0x",
                "ŷ = 6,0 + 4,0x",
                "ŷ = 30,0 + 4,0x",
                "ŷ = 24,0 + 0,25x",
                "ŷ = 10,0 + 4,0x"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: inverteu α̂ e β̂.",
                "Correta! β̂ = S_xy / S_xx = 100 / 25 = 4,0; α̂ = 30 - 4,0(6) = 6,0.",
                "Incorreta: usou ȳ no lugar de α̂.",
                "Incorreta: inverteu S_xx / S_xy = 0,25.",
                "Incorreta: α̂ = 30 - 24 = 6,0, não 10,0."
            ]
        },
        {
            "id": "pe-s6-q11",
            "part": 2,
            "type": "calc",
            "points": 1.25,
            "title": "Cálculo: Estatística Z para latência de endpoint",
            "prompt": (
                "<p>Um serviço de catálogo tem SLA de latência média $\\mu_0 = 250\\text{ ms}$, com desvio-padrão populacional conhecido $\\sigma = 30\\text{ ms}$. "
                "Em uma amostra aleatória de $n = 36$ requisições após uma alteração de código, observou-se média amostral $\\bar{x} = 262{,}5\\text{ ms}$.</p>"
                "<p>Para testar $H_0: \\mu = 250$ contra $H_1: \\mu &gt; 250$, calcule o valor exato da estatística de teste $Z_{\\text{obs}}$.</p>"
            ),
            "numericAnswer": 2.5,
            "tolerance": 0.01,
            "solutionNote": "EP = σ / √n = 30 / √36 = 30 / 6 = 5,0 ms. Logo Z_obs = (262,5 - 250) / 5,0 = 12,5 / 5,0 = 2,50 (p-valor unilateral = 1 - Φ(2,50) ≈ 0,0062)."
        },
        {
            "id": "pe-s6-q12",
            "part": 2,
            "type": "calc",
            "points": 1.25,
            "title": "Cálculo: Coeficiente de Correlação Linear de Pearson (r)",
            "prompt": (
                "<p>Em um benchmark de serialização JSON, registraram-se o tamanho do payload em MB ($x$) e o tempo de processamento em ms ($y$) para $n = 5$ requisições:</p>"
                "<p>$x = [2, 4, 6, 8, 10]$ &nbsp;e&nbsp; $y = [12, 14, 18, 20, 36]$.</p>"
                "<p>Calcule o coeficiente de correlação linear de Pearson $r$ entre $x$ e $y$.</p>"
            ),
            "numericAnswer": 0.9,
            "tolerance": 0.01,
            "solutionNote": "x̄ = 6, ȳ = 20. Desvios dx = [-4, -2, 0, 2, 4] => S_xx = 40; dy = [-8, -6, -2, 0, 16] => S_yy = 64+36+4+0+256 = 360; S_xy = 32+12+0+0+64 = 108. Logo r = 108 / √(40 × 360) = 108 / 120 = 0,90 (e na reta OLS, β̂ = 108/40 = 2,7, α̂ = 3,8, R² = 0,81)."
        },
        {
            "id": "pe-s6-q13",
            "part": 2,
            "type": "trace",
            "points": 1.25,
            "title": "Trace Passo a Passo: Teste de Hipóteses para Proporção de Conversão",
            "prompt": (
                "<p>Execute passo a passo o teste de hipóteses para a taxa de conversão de um formulário ($H_0: p = 0{,}20$ vs. $H_1: p &gt; 0{,}20$, $\\alpha = 0{,}05$) "
                "a partir de uma amostra de $n = 100$ sessões com $k = 28$ conversões, sabendo que $\\Phi(2{,}00) = 0{,}9772$.</p>"
            ),
            "code": (
                "Dados: p0 = 0.20 | n = 100 | k = 28 | alpha = 0.05 | Phi(2.00) = 0.9772\n"
                "Passo 1: phat = k / n\n"
                "Passo 2: EP0 = sqrt(p0 * (1 - p0) / n)\n"
                "Passo 3: Z_obs = (phat - p0) / EP0\n"
                "Passo 4: p_valor = 1 - Phi(Z_obs)  [unilateral a direita]"
            ),
            "partAPrompt": "Parte A (0,75 pt): Informe Z_obs (2 casas) e o p-valor (4 casas) no formato exato: Z = X.XX | p = 0.XXXX",
            "partAPoints": 0.75,
            "expectedOutput": "Z = 2.00 | p = 0.0228",
            "partBPrompt": "Parte B (0,50 pt): Justifique por que o erro-padrão EP₀ usa p₀ = 0,20 (não p̂ = 0,28) e explique a decisão comparando o p-valor com α = 0,05.",
            "partBPoints": 0.50,
            "partBKeywords": ["h0", "nula", "rejeita", "0,05", "unilateral", "signific", "20"],
            "partBModel": "Como o teste é construído sob a suposição de que H₀: p = 0,20 é verdadeira, a variância da proporção amostral sob H₀ vale p₀(1-p₀)/n, gerando EP₀ = √(0,20×0,80/100) = 0,04 e Z_obs = (0,28 - 0,20)/0,04 = 2,00. O p-valor unilateral à direita é 1 - Φ(2,00) = 0,0228. Como 0,0228 ≤ 0,05, rejeitamos H₀ ao nível de 5%.",
            "traceSteps": [
                "Passo 1: p̂ = 28 / 100 = 0,28 (e conferimos n·p₀ = 20 ≥ 5, n·(1-p₀) = 80 ≥ 5).",
                "Passo 2: EP₀ = √(0,20 × 0,80 / 100) = √0,0016 = 0,04.",
                "Passo 3: Z_obs = (0,28 - 0,20) / 0,04 = 0,08 / 0,04 = 2,00.",
                "Passo 4: p-valor unilateral à direita = 1 - Φ(2,00) = 1 - 0,9772 = 0,0228.",
                "Passo 5: Como 0,0228 ≤ 0,05, rejeitamos H₀ ao nível de significância de 5%."
            ]
        },
        {
            "id": "pe-s6-q14",
            "part": 2,
            "type": "interpret",
            "points": 1.25,
            "title": "Interpretação Crítica: Regressão de Índices SQL, Extrapolação e Causalidade",
            "prompt": (
                "<p>Um engenheiro de dados ajustou uma regressão linear simples relacionando o número de índices secundários em uma tabela ($x \\in \\{0, 1, 2, 3, 4\\}$) "
                "e o tempo médio de <code>INSERT</code> em ms, obtendo $\\hat{y} = 12{,}0 + 4{,}5x$, com $r = 0{,}94$, $R^2 = 0{,}8836$ e $p\\text{-valor} = 0{,}002$ para $H_0: \\beta = 0$ (a $\\alpha = 0{,}05$).</p>"
                "<p>Na sequência, ele usou a reta para prever $102\\text{ ms}$ em $x = 20$ índices e, em outro relatório de logs, afirmou que uma correlação de $r = 0{,}89$ entre número de commits diários e incidentes em produção prova que fazer commits causa incidentes.</p>"
            ),
            "partAPrompt": "Parte A (0,75 pt): Com base no p-valor = 0,002 e α = 0,05, qual é a decisão sobre H₀: β = 0? (Digite exatamente: Rejeitar H0)",
            "partAPoints": 0.75,
            "expectedOutput": "Rejeitar H0",
            "partBPrompt": "Parte B (0,50 pt): Interprete β̂ = 4,5 e R² = 0,8836 no contexto do banco, explique o risco de extrapolar para x = 20 e por que r = 0,89 entre commits e incidentes não prova causalidade (cite variável confundidora).",
            "partBPoints": 0.50,
            "partBKeywords": ["88", "extrapol", "causal", "confund", "linear", "vari", "rejeit"],
            "partBModel": "Como p = 0,002 ≤ 0,05, rejeitamos H₀: β = 0, indicando relação linear estatisticamente significativa. Cada índice secundário adicional acrescenta em média 4,5 ms ao INSERT (β̂ = 4,5), e 88,36% da variação do tempo de INSERT é explicada linearmente pelo número de índices (R² = 0,8836). Prever para x = 20 é extrapolação arriscada fora do domínio [0, 4], onde a relação pode deixar de ser linear. Por fim, r = 0,89 entre commits e incidentes não prova causalidade: uma variável confundidora (como pressão por entrega de release ou tamanho da equipe ativa) pode elevar ambos simultaneamente.",
            "traceSteps": [
                "Decisão sobre β: p = 0,002 ≤ α = 0,05 -> Rejeitar H₀: β = 0.",
                "Interpretação de β̂ = 4,5: aumento médio de 4,5 ms no INSERT por índice secundário adicionado.",
                "Interpretação de R² = 0,8836: 88,36% da variabilidade de Y é explicada pelo modelo linear em x.",
                "Crítica de extrapolação: x = 20 está muito além do domínio observado [0, 4], podendo violar a linearidade.",
                "Crítica causal: correlação observacional r = 0,89 pode decorrer de variável confundidora (ex.: janela de deploy/release), não de causalidade direta."
            ]
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo pe-testes-regressao."""
    return {
        "topics": TOPICS_PE6,
        "mcqs": MCQS_PE6,
        "certo_errado": CE_PE6,
        "classical": CLASSICAL_PE6,
        "simulado": SIMULADO_PE6,
    }
