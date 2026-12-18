"""Módulo 1 de Probabilidade e Estatística — Análise Exploratória e Medidas Descritivas (Frente PE I)."""
from __future__ import annotations


TOPICS_PE1 = [
    {
        "id": "pe-1-1",
        "num": "1.1",
        "title": "População, Amostra, Censo e Inferência",
        "pdfRef": "BM6 Cap. 1 (1.1-1.2, pp. 1-2; PDF pp. 18-19); Cap. 10 (10.2, p. 261; PDF p. 278)",
        "summary": "Distinga o conjunto total de interesse (população $N$) de um subconjunto observado (amostra $n$) e entenda quando realizar censo ou inferência.",
        "conceptHtml": (
            "<p>Em Estatística, chamamos de <strong>população</strong> o conjunto completo de todos os elementos, indivíduos ou medições que compartilham uma característica sob investigação (tamanho $N$). "
            "Quando coletamos dados de <em>todos</em> os $N$ elementos, realizamos um <strong>censo</strong>. Quando analisamos apenas um subconjunto representativo de tamanho $n < N$, trabalhamos com uma <strong>amostra</strong>.</p>"
            "<p>Medidas numéricas calculadas sobre a população são <strong>parâmetros</strong> (geralmente letras gregas como $\\mu$, $\\sigma$, $p$), enquanto medidas calculadas sobre a amostra são <strong>estatísticas</strong> (como $\\bar{x}$, $s$, $\\hat{p}$). "
            "A <strong>Estatística Descritiva</strong> resume e visualiza os dados observados; a <strong>Inferência Estatística</strong> usa a amostra e a teoria das probabilidades para tirar conclusões sobre a população com margem de erro controlada.</p>"
            "<p><strong>Analogia:</strong> Para saber se uma panela grande de feijão está salgada, você não come a panela inteira (censo) — você mexe bem e prova uma colherada representativa (amostra) para inferir o sabor do todo.</p>"
            "<p><strong>Ponte com ADS:</strong> Em sistemas de observabilidade e APM, gravar 100% dos traces de milhões de requisições/minuto gera custo proibitivo de disco e rede; por isso aplicamos <em>tracing</em> por amostragem (ex.: $1\\%$ das requisições) para estimar a latência média $\\mu$ e a taxa de erro $p$ em produção.</p>"
        ),
        "language": "math",
        "code": """Dados:
  Sistema recebe N = 1.200.000 requisições HTTP/dia (População).
  Coletor de telemetria registra n = 12.000 requisições aleatórias (Amostra).
  Na amostra: média x̄ = 48,2 ms e taxa de erro p̂ = 0,015 (1,5%).

Fórmula:
  Fração amostral: f = n / N
  Parâmetros populacionais (desconhecidos): μ, σ, p
  Estatísticas amostrais (calculadas): x̄, s, p̂

Substituição:
  f = 12.000 / 1.200.000 = 0,01 = 1%

Resultado:
  Estatística Descritiva resume os n = 12.000 logs (x̄ = 48,2 ms).
  Inferência Estatística estima μ e p da população de 1,2M requisições.

Interpretação:
  Se a amostra foi sorteada sem viés, x̄ = 48,2 ms e p̂ = 1,5% servem como
  estimativas confiáveis da população com economia de 99% de armazenamento.""",
        "logicSteps": [
            "População (N) representa a totalidade dos elementos-alvo do estudo, podendo ser finita ou conceitualmente infinita (fluxo contínuo de requisições).",
            "Censo observa todos os N elementos (custo alto/impraticável em sistemas destrutivos ou massivos); amostragem seleciona n < N elementos representativos.",
            "Parâmetros (μ, σ, p) descrevem a população e são constantes fixas desconhecidas; estatísticas (x̄, s, p̂) variam de amostra para amostra."
        ],
        "pitfall": (
            "Confundir <strong>amostra grande</strong> com <strong>amostra representativa</strong>: coletar 50 mil logs apenas do horário da madrugada gera uma amostra enorme, "
            "porém enviesada para inferir a latência do horário comercial."
        ),
        "memoryDiagram": {
            "caption": "Relação entre População (Parâmetros) e Amostra (Estatísticas) no ciclo Descritiva → Inferência.",
            "cells": [
                {"idx": 0, "addr": "População (N)", "val": "μ, σ, p", "tag": "Parâmetros (alvo desconhecido)"},
                {"idx": 1, "addr": "Amostragem", "val": "n ≪ N", "tag": "Seleção aleatória sem viés"},
                {"idx": 2, "addr": "Amostra (n)", "val": "x̄, s, p̂", "tag": "Estatísticas (Descritiva → Inferência)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-1",
                "tabLabel": "Ciclo Estatístico",
                "badge": "1D • População vs. Amostra",
                "title": "Da coleta amostral à inferência do parâmetro",
                "desc": "Acompanhe a distinção entre censo, amostra, estatística e parâmetro.",
                "kind": "1d",
                "codeLines": [
                    "Definir População N e parâmetro alvo (μ)",
                    "Sortear amostra aleatória de tamanho n",
                    "Calcular estatística descritiva (x̄) e inferir μ"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"N": "1.200.000 reqs", "alvo": "μ (latência real)"},
                        "note": "A população inteira é grande demais para inspeção exaustiva em tempo real.",
                        "cells": [
                            {"idx": 0, "addr": "População", "label": "N", "val": "1.2M", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Parâmetro", "label": "μ", "val": "?", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"n": "12.000 reqs", "fração": "1%"},
                        "note": "Amostragem aleatória extrai subconjunto representativo ao longo do dia.",
                        "cells": [
                            {"idx": 0, "addr": "População", "label": "N", "val": "1.2M", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Amostra", "label": "n", "val": "12.000", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"x̄": "48,2 ms", "inferência": "μ ≈ 48,2 ms"},
                        "note": "Descritiva resume a amostra (x̄) e Inferência generaliza para μ.",
                        "cells": [
                            {"idx": 0, "addr": "Estatística", "label": "x̄", "val": "48,2 ms", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Parâmetro", "label": "μ̂", "val": "≈ 48,2 ms", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-1-2",
        "num": "1.2",
        "title": "Classificação de Variáveis (Qualitativas × Quantitativas)",
        "pdfRef": "BM6 Cap. 2 (2.1, pp. 9-11; PDF pp. 26-28)",
        "summary": "Classifique variáveis segundo a natureza dos dados (qualitativa nominal/ordinal vs. quantitativa discreta/contínua) para escolher gráficos e métricas válidos.",
        "conceptHtml": (
            "<p>Uma <strong>variável</strong> é qualquer característica observada nos elementos da amostra ou população. Bussab &amp; Morettin dividem-na em dois grandes ramos:</p>"
            "<ul>"
            "<li><strong>Qualitativas (Categóricas):</strong> expressam atributos ou categorias. Podem ser <strong>nominais</strong> (sem ordenação natural, ex.: sistema operacional, bairro) ou <strong>ordinais</strong> (possuem hierarquia natural, ex.: severidade de log <code>INFO &lt; WARN &lt; ERROR &lt; FATAL</code>, escolaridade).</li>"
            "<li><strong>Quantitativas (Numéricas):</strong> expressam contagens ou mensurações em escala numérica. Podem ser <strong>discretas</strong> (valores isolados resultantes de contagem, geralmente inteiros $\\{0, 1, 2, \\dots\\}$, ex.: número de falhas) ou <strong>contínuas</strong> (podem assumir qualquer valor em um intervalo real $\\mathbb{R}$, provenientes de medição, ex.: tempo de resposta em ms, uso de RAM em MB).</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Na ficha de um atleta, <em>modalidade</em> (Natação, Judô) é nominal; <em>faixa</em> (Branca, Azul, Preta) é ordinal; <em>número de medalhas</em> é discreta; <em>altura em metros</em> é contínua.</p>"
            "<p><strong>Ponte com ADS:</strong> Em esquemas de Banco de Dados e modelos Java, nem toda coluna <code>INTEGER</code> é quantitativa! Um campo <code>cep</code>, <code>cpf</code> ou <code>codigo_status_http</code> (200, 404, 500) usa dígitos como rótulos — são <strong>qualitativas nominais</strong>, e calcular média de CEPs não tem significado algum.</p>"
        ),
        "language": "math",
        "code": """Dados (Registro de Telemetria de Servidor):
  id_regiao = 3 (1=Norte, 2=Sul, 3=Sudeste)
  severidade = "WARN" (INFO < WARN < ERROR < FATAL)
  tentativas_retry = 2
  latencia_ms = 47.85

Fórmula (Critério de Classificação):
  Há sentido aritmético (soma/média)?
    Não -> Qualitativa: Há ordem natural? (Sim = Ordinal | Não = Nominal)
    Sim -> Quantitativa: Contagem finita/enumerável? (Sim = Discreta | Medição em intervalo = Contínua)

Substituição:
  id_regiao = 3      -> código arbitrário, sem ordem -> Qualitativa Nominal
  severidade = WARN  -> categoria com hierarquia     -> Qualitativa Ordinal
  tentativas_retry   -> contagem {0, 1, 2, ...}      -> Quantitativa Discreta
  latencia_ms = 47.85 -> medição contínua em [0, +∞) -> Quantitativa Contínua

Resultado:
  2 Qualitativas (1 Nominal, 1 Ordinal) e 2 Quantitativas (1 Discreta, 1 Contínua).

Interpretação:
  Só faz sentido calcular média/desvio-padrão para tentativas_retry e latencia_ms;
  para id_regiao e severidade usamos tabelas de frequência e moda.""",
        "logicSteps": [
            "Primeiro avalie se o valor representa uma categoria/rótulo (qualitativa) ou uma quantidade mensurável/contável (quantitativa).",
            "Nas qualitativas, verifique se existe ordenação intrínseca entre as categorias (ordinal) ou apenas diferenciação (nominal).",
            "Nas quantitativas, distinga contagem em saltos discretos (discreta) de medição em escala contínua limitada apenas pela precisão do sensor (contínua)."
        ],
        "pitfall": (
            "Classificar códigos numéricos como <code>código_erro</code>, <code>CPF</code> ou <code>CEP</code> como variáveis quantitativas só porque são armazenados como <code>int</code>. "
            "Se somar ou tirar média não faz sentido físico, trata-se de variável <strong>qualitativa nominal</strong>."
        ),
        "memoryDiagram": {
            "caption": "Árvore taxonômica de variáveis de Bussab & Morettin (Cap. 2.1).",
            "cells": [
                {"idx": 0, "addr": "Qualitativa", "val": "Nominal | Ordinal", "tag": "Ex.: SO (Win/Linux) | Nível (Jr/Pl/Sr)"},
                {"idx": 1, "addr": "Quantitativa", "val": "Discreta | Contínua", "tag": "Ex.: Nº bugs {0,1,2} | Latência (ms)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-2",
                "tabLabel": "Árvore de Tipos",
                "badge": "1D • Classificação",
                "title": "Decision Tree para classificar colunas de um dataset",
                "desc": "Classifique passo a passo cada atributo de um log de API.",
                "kind": "1d",
                "codeLines": [
                    "Testar se operações aritméticas (média) fazem sentido",
                    "Se Qualitativa: checar existência de ordem natural",
                    "Se Quantitativa: checar contagem vs. medição contínua"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"variável": "status_http = 404", "aritmética": "Inválida"},
                        "note": "Não faz sentido calcular média de códigos HTTP 200 e 404 -> Qualitativa.",
                        "cells": [
                            {"idx": 0, "addr": "Campo", "label": "status", "val": "404", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Tipo", "label": "classe", "val": "Qualitativa", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"variável": "prioridade = ALTA", "ordem": "BAIXA < MÉDIA < ALTA"},
                        "note": "Categorias possuem ordem natural bem definida -> Qualitativa Ordinal.",
                        "cells": [
                            {"idx": 0, "addr": "Campo", "label": "prioridade", "val": "ALTA", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Tipo", "label": "classe", "val": "Ordinal", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"variável": "cpu_pct = 63.4%", "escala": "Real contínua"},
                        "note": "Medição em intervalo contínuo [0, 100] -> Quantitativa Contínua.",
                        "cells": [
                            {"idx": 0, "addr": "Campo", "label": "cpu_pct", "val": "63.4%", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Tipo", "label": "classe", "val": "Contínua", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-1-3",
        "num": "1.3",
        "title": "Dados Brutos, Rol e Tabela de Frequências Simples",
        "pdfRef": "BM6 Cap. 2 (2.2, pp. 11-12; PDF pp. 28-29)",
        "summary": "Organize dados brutos em rol ordenado e construa tabelas com frequência absoluta ($n_i$), relativa ($f_i$), percentual e acumulada ($F_i$).",
        "conceptHtml": (
            "<p><strong>Dados brutos</strong> são os registros coletados na ordem original de observação, ainda sem organização. O primeiro passo exploratório é ordená-los em ordem crescente (ou decrescente), formando o <strong>rol</strong>.</p>"
            "<p>Para variáveis qualitativas ou quantitativas discretas com poucos valores distintos, resumimos o rol em uma <strong>tabela de frequências simples</strong> contendo: "
            "<strong>frequência absoluta</strong> ($n_i$, contagem de ocorrências), <strong>frequência relativa</strong> ($f_i = \\frac{n_i}{n}$), <strong>frequência percentual</strong> ($100 \\cdot f_i\\%$) e, quando há ordem, <strong>frequência acumulada</strong> ($N_i$ ou $F_i = \\sum_{j \\le i} f_j$).</p>"
            "<p><strong>Analogia:</strong> Uma urna de votação despejada na mesa são dados brutos; empilhar os votos por candidato e anotar as porcentagens é a tabela de frequências.</p>"
            "<p><strong>Ponte com ADS:</strong> Construir uma tabela de frequências simples é exatamente o padrão <code>SELECT status, COUNT(*) FROM logs GROUP BY status ORDER BY status;</code> em SQL ou um mapa de contagem <code>HashMap&lt;Integer, Integer&gt;</code> em Java com complexidade $O(n)$.</p>"
        ),
        "language": "math",
        "code": """Dados (10 códigos HTTP coletados em sequência — Dados Brutos):
  [200, 404, 200, 500, 200, 200, 404, 200, 200, 500]  (n = 10)

Fórmula:
  Rol: ordenação crescente dos n = 10 registros.
  Frequência relativa: f_i = n_i / n
  Frequência acumulada relativa: F_i = F_{i-1} + f_i

Substituição:
  Rol = [200, 200, 200, 200, 200, 200, 404, 404, 500, 500]
  • 200: n_1 = 6  -> f_1 = 6/10 = 0,60 (60%)  | Acumulada: 6  (60%)
  • 404: n_2 = 2  -> f_2 = 2/10 = 0,20 (20%)  | Acumulada: 8  (80%)
  • 500: n_3 = 2  -> f_3 = 2/10 = 0,20 (20%)  | Acumulada: 10 (100%)

Resultado:
  Σ n_i = 10  e  Σ f_i = 0,60 + 0,20 + 0,20 = 1,00 (100%).

Interpretação:
  60% das requisições retornaram sucesso (200) e 40% apresentaram falha
  (20% cliente 404 e 20% servidor 500).""",
        "logicSteps": [
            "Ordene os dados brutos para formar o rol, facilitando identificar mínimo, máximo e repetições.",
            "Conte as ocorrências (n_i) de cada valor distinto garantindo que Σ n_i = n.",
            "Calcule f_i = n_i / n (soma sempre igual a 1 ou 100%) e acumule quando a variável admitir ordenação."
        ],
        "pitfall": (
            "Calcular frequência acumulada ($F_i$) para variáveis <strong>qualitativas nominais</strong> sem ordem (ex.: 'Chrome + Firefox acumulados'). "
            "Embora numericamente somável, a acumulação só tem interpretação estatística quando há ordem natural."
        ),
        "memoryDiagram": {
            "caption": "Estrutura da Tabela de Frequências Simples para n = 10 logs HTTP.",
            "cells": [
                {"idx": 0, "addr": "x_1 = 200", "val": "n_1=6 | f_1=0,60", "tag": "F_1 = 60%"},
                {"idx": 1, "addr": "x_2 = 404", "val": "n_2=2 | f_2=0,20", "tag": "F_2 = 80%"},
                {"idx": 2, "addr": "x_3 = 500", "val": "n_3=2 | f_3=0,20", "tag": "F_3 = 100%"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-3",
                "tabLabel": "Tabela de Frequências",
                "badge": "1D • Contagem e Acumulação",
                "title": "Construindo n_i, f_i e F_i a partir do rol",
                "desc": "Veja cada linha da tabela atualizar os totais acumulados.",
                "kind": "1d",
                "codeLines": [
                    "Ordenar dados brutos no rol (n = 10)",
                    "Contar n_i por categoria e dividir por n",
                    "Validar fechamento: Σn_i = 10 e Σf_i = 1,00"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "10", "rol[0..5]": "200"},
                        "note": "Rol agrupa valores iguais lado a lado.",
                        "cells": [
                            {"idx": 0, "addr": "200", "label": "n_1", "val": "6", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "404", "label": "n_2", "val": "2", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "500", "label": "n_3", "val": "2", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"f_1": "0,60", "f_2": "0,20", "f_3": "0,20"},
                        "note": "Cada frequência relativa f_i normaliza a contagem pelo total n = 10.",
                        "cells": [
                            {"idx": 0, "addr": "200", "label": "f_1", "val": "0,60", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "404", "label": "f_2", "val": "0,20", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "500", "label": "f_3", "val": "0,20", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Σn_i": "10", "Σf_i": "1,00"},
                        "note": "Fechamento validado: 100% da amostra contabilizada.",
                        "cells": [
                            {"idx": 0, "addr": "Acum 1", "label": "F_1", "val": "60%", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Acum 2", "label": "F_2", "val": "80%", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Acum 3", "label": "F_3", "val": "100%", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-1-4",
        "num": "1.4",
        "title": "Agrupamento em Classes e Histograma (Densidade de Frequência)",
        "pdfRef": "BM6 Cap. 2 (2.2-2.3.2, pp. 12-18; PDF pp. 29-35)",
        "summary": "Agrupe variáveis contínuas em intervalos de classe $[a_i, b_i)$ e construa histogramas corretos usando densidade de frequência quando as amplitudes variarem.",
        "conceptHtml": (
            "<p>Para variáveis quantitativas contínuas (ou discretas com muitos valores distintos), agrupar em <strong>intervalos de classe</strong> $[L_i, L_{i+1})$ evita tabelas gigantes. "
            "Na notação padrão $[a, b)$ (ou <code>a ⊢ b</code> em Bussab &amp; Morettin), o limite inferior $a$ pertence à classe e o superior $b$ não, evitando ambiguidade nas fronteiras.</p>"
            "<p>O <strong>histograma</strong> representa cada classe por um retângulo contíguo cuja <strong>área</strong> (e não apenas a altura!) é proporcional à frequência da classe. Por isso, a altura correta é a <strong>densidade de frequência</strong>:</p>"
            "$$d_i = \\frac{f_i}{\\Delta_i} = \\frac{n_i}{n \\cdot \\Delta_i}, \\quad \\text{onde } \\Delta_i = L_{i+1} - L_i$$"
            "<p>Quando todas as classes têm a mesma amplitude $\\Delta$, a altura pode usar $n_i$ ou $f_i$ diretamente. Porém, quando as larguras $\\Delta_i$ são desiguais, usar $n_i$ na vertical distorce visualmente a área!</p>"
            "<p><strong>Analogia:</strong> Imagine estacionamentos de larguras diferentes: se um terreno tem o dobro da largura, sua altura deve ser cortada pela metade para que a <em>área construída</em> continue representando exatamente o percentual de veículos.</p>"
            "<p><strong>Ponte com ADS:</strong> Em ferramentas de métricas como Prometheus (<code>histogram_quantile</code>), buckets de latência têm larguras desiguais (ex.: 10 ms, 50 ms, 200 ms, 1000 ms); plotar contagens brutas sem dividir pela largura do bucket engana o engenheiro de SRE.</p>"
        ),
        "language": "math",
        "code": """Dados (n = 20 latências em ms com classes de larguras desiguais):
  Classe 1: [0, 50)    -> n_1 = 10  (Δ_1 = 50)
  Classe 2: [50, 100)  -> n_2 = 6   (Δ_2 = 50)
  Classe 3: [100, 200) -> n_3 = 4   (Δ_3 = 100)

Fórmula:
  f_i = n_i / n
  d_i = f_i / Δ_i   (densidade de frequência; área_i = d_i · Δ_i = f_i)

Substituição:
  Classe 1: f_1 = 10/20 = 0,50 -> d_1 = 0,50 / 50  = 0,010 / ms
  Classe 2: f_2 = 6/20  = 0,30 -> d_2 = 0,30 / 50  = 0,006 / ms
  Classe 3: f_3 = 4/20  = 0,20 -> d_3 = 0,20 / 100 = 0,002 / ms

Resultado:
  Alturas do histograma: d_1 = 0,010, d_2 = 0,006, d_3 = 0,002.
  Soma das áreas: (50·0,010) + (50·0,006) + (100·0,002) = 0,50 + 0,30 + 0,20 = 1,00.

Interpretação:
  A área total do histograma soma exatamente 1 (100%), permitindo comparar
  corretamente a concentração mesmo quando o 3º intervalo é o dobro mais largo.""",
        "logicSteps": [
            "Adote intervalos semiabertos [a, b) para garantir que cada observação pertença a exatamente uma classe.",
            "Calcule a amplitude Δ_i = b - a e a frequência relativa f_i = n_i / n de cada classe.",
            "Divida f_i por Δ_i para obter a densidade d_i, garantindo que Área_i = base × altura = Δ_i × d_i = f_i."
        ],
        "pitfall": (
            "Plotar a frequência absoluta $n_i$ no eixo vertical de um histograma com <strong>amplitudes de classe desiguais</strong>. "
            "Isso infla artificialmente a área da classe mais larga e falseia a distribuição."
        ),
        "memoryDiagram": {
            "caption": "Em classes desiguais, a área (Δ_i × d_i = f_i) é invariante, não a altura isolada.",
            "cells": [
                {"idx": 0, "addr": "[0, 50)", "val": "Δ=50 | d=0,010", "tag": "Área = 0,50 (50%)"},
                {"idx": 1, "addr": "[50, 100)", "val": "Δ=50 | d=0,006", "tag": "Área = 0,30 (30%)"},
                {"idx": 2, "addr": "[100, 200)", "val": "Δ=100 | d=0,002", "tag": "Área = 0,20 (20%)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-4",
                "tabLabel": "Densidade Histograma",
                "badge": "1D • Área = Frequência",
                "title": "Calculando alturas d_i e conferindo área total = 1",
                "desc": "Observe como a largura dupla em [100, 200) reduz a densidade pela metade.",
                "kind": "1d",
                "codeLines": [
                    "Calcular f_i = n_i / 20 para as 3 classes",
                    "Calcular densidade d_i = f_i / Δ_i",
                    "Somar áreas (Δ_i · d_i) e validar = 1,00"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"f_1": "0,50", "f_2": "0,30", "f_3": "0,20"},
                        "note": "Frequências relativas somam 1,00.",
                        "cells": [
                            {"idx": 0, "addr": "C1", "label": "f_1", "val": "0,50", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "C2", "label": "f_2", "val": "0,30", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "C3", "label": "f_3", "val": "0,20", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"d_1": "0,010", "d_2": "0,006", "d_3": "0,002"},
                        "note": "Dividir por Δ_3 = 100 ajusta a barra larga de [100, 200).",
                        "cells": [
                            {"idx": 0, "addr": "Δ=50", "label": "d_1", "val": "0,010", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Δ=50", "label": "d_2", "val": "0,006", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "Δ=100", "label": "d_3", "val": "0,002", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"área_total": "0,50 + 0,30 + 0,20 = 1,00"},
                        "note": "A área total do histograma é exatamente 1 (100% dos dados).",
                        "cells": [
                            {"idx": 0, "addr": "Área 1", "label": "A_1", "val": "0,50", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Área 2", "label": "A_2", "val": "0,30", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Total", "label": "ΣA_i", "val": "1,00", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-1-5",
        "num": "1.5",
        "title": "Gráficos: Barras, Setores, Linhas e Ramo-e-Folhas",
        "pdfRef": "BM6 Cap. 2 (2.3-2.4, pp. 15-22; PDF pp. 32-39)",
        "summary": "Escolha o gráfico adequado para cada tipo de variável e construa diagramas de ramo-e-folhas sem perder os valores individuais.",
        "conceptHtml": (
            "<p>Cada família de variável exige uma visualização específica (BM6 Cap. 2.3–2.4):</p>"
            "<ul>"
            "<li><strong>Gráfico de Barras (ou Colunas):</strong> ideal para variáveis <em>qualitativas</em> ou <em>quantitativas discretas</em>; as barras possuem espaçamento entre si para indicar categorias separadas.</li>"
            "<li><strong>Gráfico de Setores (Pizza):</strong> divide um círculo de $360^\\circ$ proporcionalmente a $f_i$ ($\\theta_i = 360^\\circ \\cdot f_i$). Útil apenas com poucas categorias (idealmente $\\le 5$).</li>"
            "<li><strong>Gráfico de Linhas / Séries Temporais:</strong> conecta medições ao longo do tempo (eixo horizontal temporal), evidenciando tendências e sazonalidade.</li>"
            "<li><strong>Ramo-e-Folhas (<em>Stem-and-Leaf</em>):</strong> criado por Tukey, separa cada número em <strong>ramo</strong> (dígitos mais significativos) e <strong>folha</strong> (último dígito), mostrando o formato da distribuição como um histograma horizontal <em>sem destruir os dados originais</em>.</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> O histograma empacota os dados em caixas fechadas (você sabe quantos caíram entre 50 e 59, mas esquece os números exatos); o ramo-e-folhas usa caixas transparentes onde cada valor individual continua visível.</p>"
            "<p><strong>Ponte com ADS:</strong> Em dashboards Grafana/Kibana, usar gráfico de linhas para categorias não ordenadas (ex.: erro por região) cria inclinações falsas; use barras para categorias e linhas apenas para séries temporais ou contínuas ordenadas.</p>"
        ),
        "language": "math",
        "code": """Dados (10 pontuações de latência em ms):
  Rol = [42, 48, 51, 55, 58, 60, 64, 67, 72, 75]

Fórmula:
  Ramo = dígito das dezenas | Folha = dígito das unidades (escala: 4|2 = 42 ms)
  Ângulo em gráfico de setores (para categorias): θ_i = 360° · f_i

Substituição (Ramo-e-Folhas):
  Ramo | Folhas
   4   | 2  8
   5   | 1  5  8
   6   | 0  4  7
   7   | 2  5

Resultado:
  Cada folha preserva o valor exato (ex.: 5|5 = 55) e revela concentração
  equilibrada entre 50 e 69 ms (60% dos valores).

Interpretação:
  Diferente do histograma, o ramo-e-folhas permite recuperar o rol completo
  e calcular diretamente mediana = (58 + 60) / 2 = 59 ms.""",
        "logicSteps": [
            "Barras têm espaços entre si (variáveis qualitativas/discretas); histograma tem barras coladas (contínuas em classes).",
            "Setores convertem f_i em ângulos 360°·f_i e perdem precisão visual quando há muitas fatias.",
            "Ramo-e-folhas separa prefixo (ramo) e dígito final (folha), preservando todos os valores brutos do rol."
        ],
        "pitfall": (
            "Esquecer de incluir a <strong>legenda/escala</strong> no diagrama de ramo-e-folhas (ex.: <code>4|2 = 42</code> vs. <code>4|2 = 4,2</code>) "
            "ou pular ramos vazios intermediários, o que distorce o espaçamento real dos dados."
        ),
        "memoryDiagram": {
            "caption": "Mapa visual: cada tipo de dado pede um gráfico compatível.",
            "cells": [
                {"idx": 0, "addr": "Qualitativa", "val": "Barras / Setores (360°·f_i)", "tag": "Barras separadas"},
                {"idx": 1, "addr": "Quant. Contínua", "val": "Histograma / Ramo-e-Folhas", "tag": "Classes coladas / folhas"},
                {"idx": 2, "addr": "Temporal", "val": "Gráfico de Linhas", "tag": "Evolução no tempo"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-5",
                "tabLabel": "Ramo-e-Folhas",
                "badge": "1D • Stem-and-Leaf",
                "title": "Decomposição de valores em ramos e folhas ordenadas",
                "desc": "Acompanhe a inserção do rol [42, 48, 51, 55, 58, 60, 64, 67, 72, 75].",
                "kind": "1d",
                "codeLines": [
                    "Definir unidade da folha (unidades: 4|2 = 42)",
                    "Agrupar folhas nos ramos 4, 5, 6 e 7 em ordem crescente",
                    "Ler mediana diretamente das folhas centrais (5ª e 6ª)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"escala": "4|2 = 42", "ramos": "4, 5, 6, 7"},
                        "note": "Cada número é partido em dezena (ramo) e unidade (folha).",
                        "cells": [
                            {"idx": 0, "addr": "Ramo 4", "label": "4|", "val": "?", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Ramo 5", "label": "5|", "val": "?", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Ramo 6", "label": "6|", "val": "?", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"4|": "2, 8", "5|": "1, 5, 8", "6|": "0, 4, 7", "7|": "2, 5"},
                        "note": "As folhas ficam ordenadas da esquerda para a direita em cada ramo.",
                        "cells": [
                            {"idx": 0, "addr": "4|", "label": "folhas", "val": "2 8", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "5|", "label": "folhas", "val": "1 5 8", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "6|", "label": "folhas", "val": "0 4 7", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"5ª folha": "58", "6ª folha": "60", "Md": "59"},
                        "note": "Sem perder os dados, recuperamos 58 e 60 e achamos Md = 59.",
                        "cells": [
                            {"idx": 0, "addr": "5|", "label": "pos 5", "val": "58", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "6|", "label": "pos 6", "val": "60", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "Centro", "label": "Md", "val": "59", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-1-6",
        "num": "1.6",
        "title": "Somatório e Média Aritmética (Simples e Ponderada)",
        "pdfRef": "BM6 Cap. 3 (3.1, pp. 35-36; PDF pp. 52-53)",
        "summary": "Aplique o operador somatório $\\Sigma$ e calcule a média aritmética simples e ponderada entendendo seu papel como centro de gravidade dos dados.",
        "conceptHtml": (
            "<p>A <strong>média aritmética simples</strong> de $n$ observações $x_1, x_2, \\dots, x_n$ é o quociente entre a soma total e o número de elementos:</p>"
            "$$\\bar{x} = \\frac{1}{n} \\sum_{i=1}^{n} x_i$$"
            "<p>Uma propriedade física fundamental é que a soma algébrica dos desvios em relação à média é sempre nula: $\\sum_{i=1}^n (x_i - \\bar{x}) = 0$. "
            "Quando valores repetem-se com pesos ou frequências $w_i$ (ou $n_i$), usamos a <strong>média aritmética ponderada</strong>:</p>"
            "$$\\bar{x}_p = \\frac{\\sum_{i=1}^{k} w_i x_i}{\\sum_{i=1}^{k} w_i}$$"
            "<p><strong>Analogia:</strong> A média é o ponto de apoio (fulcro) de uma gangorra: pesos maiores ou valores muito distantes puxam o ponto de equilíbrio na direção deles.</p>"
            "<p><strong>Ponte com ADS:</strong> Em um balanceador de carga com 3 instâncias respondendo a taxas diferentes (ex.: 20%, 30% e 50% do tráfego), a latência média global NÃO é a média simples das 3 instâncias, mas sim a <strong>média ponderada pelo volume de requisições</strong> de cada nó.</p>"
        ),
        "language": "math",
        "code": """Dados (Avaliação de disciplina ADS com pesos distintos):
  Prova 1: x_1 = 7,0 (peso w_1 = 2)
  Prova 2: x_2 = 8,0 (peso w_2 = 3)
  Projeto: x_3 = 9,0 (peso w_3 = 5)

Fórmula:
  x̄_p = (w_1·x_1 + w_2·x_2 + w_3·x_3) / (w_1 + w_2 + w_3)

Substituição:
  Numerador   = (2 · 7,0) + (3 · 8,0) + (5 · 9,0) = 14,0 + 24,0 + 45,0 = 83,0
  Denominador = 2 + 3 + 5 = 10
  x̄_p = 83,0 / 10 = 8,30

Resultado:
  Média ponderada = 8,30  (enquanto a média simples seria (7+8+9)/3 = 8,00).

Interpretação:
  Como o Projeto tem peso 5 (metade da nota) e obteve 9,0, ele puxa a média
  ponderada para cima em relação à média simples.""",
        "logicSteps": [
            "Identifique se todas as observações têm igual importância (média simples) ou pesos/frequências distintos (ponderada).",
            "Na média ponderada, multiplique cada valor x_i pelo seu peso w_i e divida pela soma dos pesos Σ w_i.",
            "Valide o resultado verificando que min(x_i) ≤ x̄ ≤ max(x_i) e que Σ (x_i - x̄) = 0."
        ],
        "pitfall": (
            "Calcular a <strong>média simples das médias</strong> de grupos com tamanhos diferentes (ex.: média da Turma A com 40 alunos e Turma B com 10 alunos). "
            "Para obter a média global correta, é obrigatório ponderar pelo tamanho de cada turma."
        ),
        "memoryDiagram": {
            "caption": "Acumulador da média ponderada: Σ(w_i·x_i) dividido por Σw_i.",
            "cells": [
                {"idx": 0, "addr": "Item 1", "val": "2 × 7,0 = 14,0", "tag": "w_1·x_1"},
                {"idx": 1, "addr": "Item 2", "val": "3 × 8,0 = 24,0", "tag": "w_2·x_2"},
                {"idx": 2, "addr": "Item 3", "val": "5 × 9,0 = 45,0", "tag": "w_3·x_3 → Σ=83,0 / 10 = 8,30"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-6",
                "tabLabel": "Média Ponderada",
                "badge": "1D • Centro de Gravidade",
                "title": "Acumulação passo a passo de Σ(w_i·x_i) / Σw_i",
                "desc": "Veja os acumuladores numéricos atualizarem a média ponderada.",
                "kind": "1d",
                "codeLines": [
                    "soma_wx = 0; soma_w = 0",
                    "Acumular (2·7,0), (3·8,0) e (5·9,0)",
                    "Calcular x̄_p = soma_wx / soma_w"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"soma_wx": "0.0", "soma_w": "0"},
                        "note": "Inicializa acumuladores de numerador e denominador.",
                        "cells": [
                            {"idx": 0, "addr": "Acc", "label": "Σwx", "val": "0.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Acc", "label": "Σw", "val": "0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"soma_wx": "83.0", "soma_w": "10"},
                        "note": "14,0 + 24,0 + 45,0 = 83,0 e soma dos pesos 2 + 3 + 5 = 10.",
                        "cells": [
                            {"idx": 0, "addr": "Acc", "label": "Σwx", "val": "83.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Acc", "label": "Σw", "val": "10", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"x̄_p": "8.30"},
                        "note": "Divisão final: 83,0 / 10 = 8,30.",
                        "cells": [
                            {"idx": 0, "addr": "Acc", "label": "Σwx", "val": "83.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Saída", "label": "x̄_p", "val": "8.30", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-1-7",
        "num": "1.7",
        "title": "Mediana e Moda (Robustez a Valores Extremos)",
        "pdfRef": "BM6 Cap. 3 (3.1, pp. 35-37; PDF pp. 52-54)",
        "summary": "Calcule a mediana (elemento central do rol) e a moda (valor mais frequente), compreendendo por que a mediana resiste a outliers.",
        "conceptHtml": (
            "<p>A <strong>mediana</strong> ($\\text{Md}$ ou $q(0{,}5)$) é o valor que divide o <strong>rol ordenado</strong> em duas metades com $50\\%$ dos dados abaixo e $50\\%$ acima. "
            "Se $n$ é ímpar, é o elemento exato na posição $\\frac{n+1}{2}$; se $n$ é par, é a média aritmética dos dois termos centrais nas posições $\\frac{n}{2}$ e $\\frac{n}{2}+1$.</p>"
            "<p>A <strong>moda</strong> ($\\text{Mo}$) é o valor (ou categoria) que ocorre com maior frequência. Um conjunto pode ser <em>amodal</em> (sem repetições), <em>unimodal</em> ou <em>bimodal/multimodal</em>. "
            "Importante: a moda é a única das três medidas de tendência central aplicável a variáveis <strong>qualitativas nominais</strong>.</p>"
            "<p><strong>Analogia:</strong> Em uma sala com 6 estagiários ganhando 2 mil reais e 1 bilionário convidado, a média dispara para centenas de milhões, mas a mediana continua sendo 2 mil reais — ela ignora a magnitude do extremo.</p>"
            "<p><strong>Ponte com ADS:</strong> Em contratos de SLA de APIs, usa-se a mediana (<code>p50</code>) e percentis altos (<code>p95</code>, <code>p99</code>) em vez da média pura porque um único pico de <em>Garbage Collector</em> ou timeout de rede distorce a média sem afetar o <code>p50</code>.</p>"
        ),
        "language": "math",
        "code": """Dados (7 tempos de resposta em ms — já ordenados em Rol):
  [20, 22, 22, 25, 30, 35, 196]  (n = 7, último valor é um pico anômalo)

Fórmula:
  n ímpar -> Md = x_{(n+1)/2}
  Mo = valor de maior frequência absoluta n_i
  x̄ = (Σ x_i) / n

Substituição:
  Posição da mediana: (7 + 1) / 2 = 4º elemento -> Md = 25 ms
  Valor mais frequente: 22 aparece 2 vezes -> Mo = 22 ms
  Média: x̄ = (20 + 22 + 22 + 25 + 30 + 35 + 196) / 7 = 350 / 7 = 50 ms

Resultado:
  Mo = 22 ms | Md = 25 ms | x̄ = 50 ms.

Interpretação:
  6 das 7 requisições rodaram em até 35 ms! A média (50 ms) superestima o
  comportamento típico por causa de 196 ms, enquanto a mediana (25 ms) é robusta.""",
        "logicSteps": [
            "Sempre ordene os dados no rol ANTES de buscar a posição da mediana; nunca tire a mediana dos dados brutos desordenados.",
            "Para n ímpar pegue a posição (n+1)/2; para n par faça a média das posições n/2 e (n/2)+1.",
            "A moda identifica o pico de frequência e funciona até para variáveis qualitativas nominais; a mediana é resistente a outliers."
        ],
        "pitfall": (
            "Calcular a mediana diretamente sobre os dados na ordem em que chegaram (sem ordenar o rol antes) ou achar que a média dos valores de um array par é o elemento da posição $n/2$ isolado."
        ),
        "memoryDiagram": {
            "caption": "Rol de n = 7 elementos: mediana fixa no centro (idx 3) mesmo se x[6] subir para 9000.",
            "cells": [
                {"idx": 0, "addr": "x[0..2]", "val": "20, 22, 22", "tag": "Metade inferior (Mo=22)"},
                {"idx": 1, "addr": "x[3]", "val": "25", "tag": "Mediana (pos 4 de 7)"},
                {"idx": 2, "addr": "x[4..6]", "val": "30, 35, 196", "tag": "Extremo 196 puxa x̄ para 50"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-7",
                "tabLabel": "Robustez da Mediana",
                "badge": "1D • Rol e Centro",
                "title": "Comparando Mediana, Moda e Média sob outlier",
                "desc": "Veja como 196 desloca a média mas não move a mediana.",
                "kind": "1d",
                "codeLines": [
                    "Garantir rol ordenado [20, 22, 22, 25, 30, 35, 196]",
                    "Selecionar termo central pos = (7+1)/2 = 4 (valor 25)",
                    "Comparar Md = 25 e Mo = 22 contra x̄ = 50"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "7", "rol": "ordenado"},
                        "note": "Ordenação prévia é obrigatória para posicionar a mediana.",
                        "cells": [
                            {"idx": 0, "addr": "idx 0..2", "label": "inferiores", "val": "20,22,22", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "idx 3", "label": "meio", "val": "25", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "idx 4..6", "label": "superiores", "val": "30,35,196", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"Md": "25", "Mo": "22"},
                        "note": "Md = 25 não depende do valor 196; Mo = 22 é o valor repetido.",
                        "cells": [
                            {"idx": 0, "addr": "Moda", "label": "Mo", "val": "22", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Mediana", "label": "Md", "val": "25", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"x̄": "50", "Md": "25", "diferença": "+100%"},
                        "note": "A média dobra (50 ms) puxada pelo único extremo 196.",
                        "cells": [
                            {"idx": 0, "addr": "Robusta", "label": "Md", "val": "25 ms", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Sensível", "label": "x̄", "val": "50 ms", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-1-8",
        "num": "1.8",
        "title": "Assimetria e Relação entre Média, Mediana e Moda",
        "pdfRef": "BM6 Cap. 3 (3.1 e 3.5, pp. 36-37, 51-52; PDF pp. 53-54, 68-69)",
        "summary": "Diagnostique a forma da distribuição (simétrica, assimétrica à direita ou à esquerda) comparando as posições relativas de média, mediana e moda.",
        "conceptHtml": (
            "<p>A comparação entre as três medidas de posição em distribuições unimodais revela a direção da <strong>assimetria</strong> (<em>skewness</em>):</p>"
            "<ul>"
            "<li><strong>Simétrica:</strong> $\\bar{x} \\approx \\text{Md} \\approx \\text{Mo}$. As duas caudas são espelhadas.</li>"
            "<li><strong>Assimétrica Positiva (à direita):</strong> cauda longa para valores altos. Os extremos positivos puxam a média, produzindo $\\text{Mo} &lt; \\text{Md} &lt; \\bar{x}$.</li>"
            "<li><strong>Assimétrica Negativa (à esquerda):</strong> cauda longa para valores baixos. Os extremos inferiores puxam a média, produzindo $\\bar{x} &lt; \\text{Md} &lt; \\text{Mo}$.</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Pense na cauda do gráfico como um elástico puxando a <em>média</em>: a moda fica presa no morro mais alto, a mediana se move pouco no meio e a média é arrastada na direção da cauda mais longa.</p>"
            "<p><strong>Ponte com ADS:</strong> Latências de banco de dados, tamanhos de arquivos e tempos até a falha têm limite mínimo físico ($0$) e cauda longa à direita — são tipicamente <strong>assimétricas positivas</strong> ($\\text{Mo} &lt; \\text{Md} &lt; \\bar{x}$). Já notas de uma prova muito fácil têm acúmulo próximo de 10 e cauda à esquerda (<strong>assimétrica negativa</strong>).</p>"
        ),
        "language": "math",
        "code": """Dados (Dois cenários observados em relatórios de ADS):
  Cenário A (Latência de checkout): Mo = 120 ms, Md = 160 ms, x̄ = 290 ms.
  Cenário B (Nota de satisfação 0..10): x̄ = 6,4, Md = 8,2, Mo = 9,0.

Fórmula (Regra de Ordem Unimodal):
  Simétrica:            Mo ≈ Md ≈ x̄
  Assimétrica à direita (positiva):  Mo < Md < x̄
  Assimétrica à esquerda (negativa): x̄ < Md < Mo

Substituição:
  Cenário A: 120 < 160 < 290  -> média à direita da mediana
  Cenário B: 6,4 < 8,2 < 9,0  -> média à esquerda da mediana

Resultado:
  Cenário A: Assimetria positiva (à direita).
  Cenário B: Assimetria negativa (à esquerda).

Interpretação:
  Em A, poucas requisições muito lentas elevam x̄ para 290 ms.
  Em B, a maioria avalia com 8 ou 9, mas notas muito baixas (0 ou 1) puxam x̄ para 6,4.""",
        "logicSteps": [
            "Identifique o lado da 'cauda longa': é para o mesmo lado para onde a média é puxada em relação à mediana.",
            "Se x̄ > Md (> Mo), a cauda estende-se aos valores grandes -> assimetria positiva (à direita).",
            "Se x̄ < Md (< Mo), a cauda estende-se aos valores pequenos -> assimetria negativa (à esquerda)."
        ],
        "pitfall": (
            "Inverter os lados pensando que 'assimetria à direita' significa que o pico (moda) está à direita. "
            "Na Estatística, o nome da assimetria acompanha a <strong>cauda mais longa</strong> (onde estão os extremos e para onde a média vai)."
        ),
        "memoryDiagram": {
            "caption": "Regra mnemônica: a cauda aponta a direção da assimetria e arrasta a média.",
            "cells": [
                {"idx": 0, "addr": "Assimetria Negativa", "val": "x̄ < Md < Mo", "tag": "Cauda longa à esquerda"},
                {"idx": 1, "addr": "Simétrica", "val": "x̄ ≈ Md ≈ Mo", "tag": "Caudas equilibradas"},
                {"idx": 2, "addr": "Assimetria Positiva", "val": "Mo < Md < x̄", "tag": "Cauda longa à direita"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-8",
                "tabLabel": "Direção da Cauda",
                "badge": "1D • Assimetria",
                "title": "Comparando Mo, Md e x̄ para classificar a distribuição",
                "desc": "Diagnostique os cenários A e B pela ordem das medidas de posição.",
                "kind": "1d",
                "codeLines": [
                    "Comparar x̄ e Md (e Mo se unimodal)",
                    "Cenário A: Mo=120, Md=160, x̄=290",
                    "Cenário B: x̄=6.4, Md=8.2, Mo=9.0"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"regra": "Média acompanha a cauda"},
                        "note": "Extremos afetam a média muito mais que mediana ou moda.",
                        "cells": [
                            {"idx": 0, "addr": "Regra", "label": "Cauda", "val": "Puxa x̄", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ordem_A": "120 < 160 < 290", "tipo_A": "Positiva (Direita)"},
                        "note": "Média 290 > Mediana 160 indica cauda longa à direita.",
                        "cells": [
                            {"idx": 0, "addr": "Mo", "label": "120", "val": "pico", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Md", "label": "160", "val": "centro", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "x̄", "label": "290", "val": "Direita", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ordem_B": "6.4 < 8.2 < 9.0", "tipo_B": "Negativa (Esquerda)"},
                        "note": "Média 6.4 < Mediana 8.2 indica cauda longa à esquerda.",
                        "cells": [
                            {"idx": 0, "addr": "x̄", "label": "6.4", "val": "Esquerda", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Md", "label": "8.2", "val": "centro", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Mo", "label": "9.0", "val": "pico", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-1-9",
        "num": "1.9",
        "title": "Amplitude Total e Desvio Médio",
        "pdfRef": "BM6 Cap. 3 (3.2, pp. 37-39; PDF pp. 54-56)",
        "summary": "Meça a dispersão dos dados com a amplitude total ($R$) e com o desvio médio absoluto ($\text{DM}$), entendendo por que medidas de posição isoladas são insuficientes.",
        "conceptHtml": (
            "<p>Duas amostras podem ter exatamente a mesma média e mediana, mas comportamentos completamente diferentes: uma bem concentrada e outra espalhada. "
            "Para medir essa variabilidade usamos <strong>medidas de dispersão</strong>:</p>"
            "<ul>"
            "<li><strong>Amplitude Total ($R$ ou $\\Delta$):</strong> diferença entre o maior e o menor valor do conjunto: $R = x_{\\max} - x_{\\min}$. É simples, mas depende exclusivamente dos dois extremos e é altamente sensível a outliers.</li>"
            "<li><strong>Desvio Médio Absoluto ($\\text{DM}$):</strong> média aritmética dos valores absolutos dos desvios em relação à média (ou mediana):</li>"
            "</ul>"
            "$$\\text{DM} = \\frac{1}{n} \\sum_{i=1}^{n} |x_i - \\bar{x}|$$"
            "<p>Usamos módulo $|x_i - \\bar{x}|$ porque a soma sem módulo $\\sum(x_i - \\bar{x})$ é sempre zero (desvios positivos e negativos se anulam).</p>"
            "<p><strong>Analogia:</strong> Dois arqueiros acertam em média o centro do alvo, mas o arqueiro A espalha flechas por todo o muro ($R$ alto) enquanto o arqueiro B acerta todas dentro de um anel de 2 cm ($R$ e $\\text{DM}$ baixos).</p>"
            "<p><strong>Ponte com ADS:</strong> Em benchmarks de dois bancos de dados com latência média idêntica de $14\\text{ ms}$, o banco com menor amplitude e menor desvio médio oferece experiência previsível (baixo <em>jitter</em>), evitando travamentos esporádicos na interface.</p>"
        ),
        "language": "math",
        "code": """Dados (Latência em ms de 5 requisições consecutivas):
  x = [10, 12, 14, 16, 18]  (n = 5)

Fórmula:
  R  = x_max - x_min
  x̄  = (Σ x_i) / n
  DM = (Σ |x_i - x̄|) / n

Substituição:
  R  = 18 - 10 = 8 ms
  x̄  = (10 + 12 + 14 + 16 + 18) / 5 = 70 / 5 = 14 ms
  Desvios |x_i - 14| = |10-14|, |12-14|, |14-14|, |16-14|, |18-14|
                     = [4, 2, 0, 2, 4]
  DM = (4 + 2 + 0 + 2 + 4) / 5 = 12 / 5 = 2,4 ms

Resultado:
  Amplitude R = 8 ms  |  Desvio Médio DM = 2,4 ms.

Interpretação:
  Em média, cada requisição se afasta 2,4 ms da média de 14 ms, com variação
  máxima ponta-a-ponta de 8 ms.""",
        "logicSteps": [
            "Calcule a amplitude R = max - min como leitura rápida do intervalo total, lembrando que ela ignora os valores internos.",
            "Para o desvio médio, obtenha primeiro x̄ e depois tome o módulo |x_i - x̄| para evitar cancelamento de sinais.",
            "Divida a soma dos módulos por n; a unidade do DM é a mesma dos dados originais (ex.: ms)."
        ],
        "pitfall": (
            "Somar os desvios $(x_i - \\bar{x})$ sem módulo ou sem elevar ao quadrado e obter sempre $0$, concluindo erroneamente que não há dispersão."
        ),
        "memoryDiagram": {
            "caption": "Vetor de desvios absolutos |x_i - x̄| para [10, 12, 14, 16, 18] com x̄ = 14.",
            "cells": [
                {"idx": 0, "addr": "x[0]=10", "val": "|10-14| = 4", "tag": "Desvio negativo → +4"},
                {"idx": 1, "addr": "x[2]=14", "val": "|14-14| = 0", "tag": "Na média → 0"},
                {"idx": 2, "addr": "x[4]=18", "val": "|18-14| = 4", "tag": "Soma=12 → DM=2,4"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-9",
                "tabLabel": "Desvio Médio",
                "badge": "1D • Dispersão Linear",
                "title": "Calculando R e DM sobre desvios absolutos",
                "desc": "Acompanhe o cálculo de |x_i - x̄| em x = [10, 12, 14, 16, 18].",
                "kind": "1d",
                "codeLines": [
                    "Calcular R = 18 - 10 e média x̄ = 14",
                    "Computar vetor |x_i - 14| = [4, 2, 0, 2, 4]",
                    "Dividir soma 12 por n = 5 para obter DM"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"R": "8", "x̄": "14"},
                        "note": "Amplitude ponta-a-ponta é 8 e centro é 14.",
                        "cells": [
                            {"idx": 0, "addr": "min", "label": "x_min", "val": "10", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "centro", "label": "x̄", "val": "14", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "max", "label": "x_max", "val": "18", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"desvios_brutos": "[-4,-2,0,2,4]", "módulos": "[4,2,0,2,4]"},
                        "note": "Soma bruta seria 0; o módulo preserva as distâncias absolutas.",
                        "cells": [
                            {"idx": 0, "addr": "x[0]", "label": "|d_0|", "val": "4", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "x[1]", "label": "|d_1|", "val": "2", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "x[2]", "label": "|d_2|", "val": "0", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "x[3]", "label": "|d_3|", "val": "2", "active": True, "ptrs": []},
                            {"idx": 4, "addr": "x[4]", "label": "|d_4|", "val": "4", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Σ|d_i|": "12", "DM": "2.4"},
                        "note": "DM = 12 / 5 = 2,4 ms.",
                        "cells": [
                            {"idx": 0, "addr": "Soma", "label": "Σ|d|", "val": "12", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Saída", "label": "DM", "val": "2.4 ms", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-1-10",
        "num": "1.10",
        "title": "Variância e Desvio-Padrão (Populacional $N$ vs. Amostral $n-1$)",
        "pdfRef": "BM6 Cap. 3 (3.2, pp. 38-41; PDF pp. 55-58)",
        "summary": "Domine a variância e o desvio-padrão, entendendo a correção de Bessel ($n-1$) na amostra e o atalho computacional.",
        "conceptHtml": (
            "<p>Para eliminar sinais negativos de forma diferenciável e penalizar desvios grandes, elevamos os desvios ao quadrado. A <strong>variância</strong> é a média desses desvios quadráticos (unidade elevada ao quadrado, ex.: $\\text{ms}^2$), e o <strong>desvio-padrão</strong> é sua raiz quadrada (retorna à unidade original):</p>"
            "$$\\sigma^2 = \\frac{1}{N}\\sum_{i=1}^{N}(x_i - \\mu)^2 \\quad (\\text{População}), \\qquad s^2 = \\frac{1}{n-1}\\sum_{i=1}^{n}(x_i - \\bar{x})^2 \\quad (\\text{Amostra})$$"
            "<p><strong>Por que $n-1$ na amostra?</strong> Como $\\bar{x}$ é calculada a partir dos próprios $n$ dados, apenas $n-1$ desvios são livres (<em>graus de liberdade</em>). Dividir por $n$ subestimaria sistematicamente $\\sigma^2$; dividir por $n-1$ (correção de Bessel) torna $s^2$ um estimador não-viesado.</p>"
            "<p><strong>Analogia:</strong> Você tem 5 caixas cujo peso médio você já sabe ser 10 kg. Basta pesar 4 caixas que o peso da 5ª fica automaticamente travado — existem apenas $n-1 = 4$ graus de liberdade.</p>"
            "<p><strong>Ponte com ADS:</strong> Em cálculo numérico em tempo real (streaming), a identidade $\\sum(x_i - \\bar{x})^2 = \\sum x_i^2 - n\\bar{x}^2$ evita percorrer o vetor duas vezes, mas em ponto flutuante (<code>double</code>) com números grandes prefira o <strong>algoritmo de Welford</strong> para evitar cancelamento catastrófico.</p>"
        ),
        "language": "math",
        "code": """Dados (5 medições de tempo de execução em ms):
  x = [4, 6, 8, 10, 12]

Fórmula:
  x̄ = (Σ x_i) / n
  Populacional: σ² = Σ(x_i - μ)² / N,    σ = √(σ²)
  Amostral:     s² = Σ(x_i - x̄)² / (n-1), s = √(s²)

Substituição:
  x̄ = (4 + 6 + 8 + 10 + 12) / 5 = 40 / 5 = 8 ms
  Desvios (x_i - 8)    = [-4, -2, 0, +2, +4]
  Quadrados (x_i - 8)² = [16,  4, 0,  4, 16] -> Soma = 40 ms²

  Se for População completa (N = 5):
    σ² = 40 / 5 = 8,00 ms²   -> σ = √8 ≈ 2,83 ms
  Se for Amostra (n = 5, gl = n - 1 = 4):
    s² = 40 / 4 = 10,00 ms²  -> s = √10 ≈ 3,16 ms

Resultado:
  Amostral: s² = 10 ms², s ≈ 3,16 ms | Populacional: σ² = 8 ms², σ ≈ 2,83 ms.

Interpretação:
  A variância amostral s² é sempre maior que σ² para o mesmo conjunto,
  compensando o uso da média estimada x̄ no lugar do parâmetro μ.""",
        "logicSteps": [
            "Calcule a média, subtraia-a de cada dado, eleve cada desvio ao quadrado e some tudo (SQ = Σ(x_i - x̄)²).",
            "Decida o denominador: N se possuir toda a população (ou cálculo descritivo populacional), n - 1 se for amostra para inferir σ².",
            "Extraia a raiz quadrada da variância para obter o desvio-padrão na mesma unidade original dos dados."
        ],
        "pitfall": (
            "Esquecer de extrair a raiz quadrada ao responder desvio-padrão, ou usar <code>n</code> no denominador quando o enunciado pede explicitamente o <strong>desvio-padrão amostral $s$</strong>."
        ),
        "memoryDiagram": {
            "caption": "Mesmo numerador SQ = 40 dividido por N=5 (σ²) vs. n-1=4 (s²).",
            "cells": [
                {"idx": 0, "addr": "SQ", "val": "16+4+0+4+16 = 40", "tag": "Soma dos quadrados"},
                {"idx": 1, "addr": "Pop (÷N)", "val": "σ²=8 | σ≈2,83", "tag": "Denom. N = 5"},
                {"idx": 2, "addr": "Amostra (÷n-1)", "val": "s²=10 | s≈3,16", "tag": "Denom. n-1 = 4 (Bessel)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-10",
                "tabLabel": "Variância N vs n-1",
                "badge": "1D • Correção de Bessel",
                "title": "Passo a passo de SQ até σ e s",
                "desc": "Acompanhe a bifurcação entre denominador populacional e amostral.",
                "kind": "1d",
                "codeLines": [
                    "Calcular média = 8 e desvios quadráticos [16,4,0,4,16]",
                    "Somar SQ = 40",
                    "Dividir por N=5 (σ) e por n-1=4 (s)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"média": "8", "(x-8)²": "[16, 4, 0, 4, 16]"},
                        "note": "Cada desvio é elevado ao quadrado, tornando todos não-negativos.",
                        "cells": [
                            {"idx": 0, "addr": "4", "label": "d²", "val": "16", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "6", "label": "d²", "val": "4", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "8", "label": "d²", "val": "0", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "10", "label": "d²", "val": "4", "active": True, "ptrs": []},
                            {"idx": 4, "addr": "12", "label": "d²", "val": "16", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"SQ": "40 ms²"},
                        "note": "Soma dos quadrados acumulada = 40.",
                        "cells": [
                            {"idx": 0, "addr": "SQ", "label": "Σ(x-x̄)²", "val": "40", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"σ²": "8.00", "σ": "2.83", "s²": "10.00", "s": "3.16"},
                        "note": "Divisão por n-1=4 produz s²=10 e s≈3,16 ms.",
                        "cells": [
                            {"idx": 0, "addr": "Pop", "label": "σ", "val": "2.83", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Amostra", "label": "s", "val": "3.16", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-1-11",
        "num": "1.11",
        "title": "Coeficiente de Variação (CV) e Padronização (Escore $z$)",
        "pdfRef": "BM6 Cap. 3 (3.2 e 3.6, pp. 40, 52-53; PDF pp. 57, 69-70)",
        "summary": "Compare dispersão entre variáveis de escalas distintas usando o Coeficiente de Variação ($\\text{CV}$) e localize valores em desvios-padrão com o escore $z$.",
        "conceptHtml": (
            "<p>Como saber se o tempo de execução de uma query (média $120\\text{ ms}$, $s = 15\\text{ ms}$) varia mais ou menos que o consumo de RAM de um container (média $40\\text{ MB}$, $s = 8\\text{ MB}$)? "
            "Como as unidades e escalas são diferentes, comparamos a <strong>dispersão relativa</strong> via <strong>Coeficiente de Variação (CV)</strong>, que é adimensional:</p>"
            "$$\\text{CV} = \\frac{s}{\\bar{x}} \\quad \\text{ou} \\quad \\text{CV}(\\%) = \\frac{s}{\\bar{x}} \\cdot 100\\% \\quad (\\text{para } \\bar{x} > 0)$$"
            "<p>Já para padronizar qualquer observação individual $x_i$ e saber quantos desvios-padrão ela está acima ou abaixo da média, calculamos o <strong>escore padronizado ($z$)</strong>:</p>"
            "$$z_i = \\frac{x_i - \\bar{x}}{s}$$"
            "<p>Uma variável padronizada $Z$ sempre tem média $0$ e desvio-padrão $1$.</p>"
            "<p><strong>Analogia:</strong> Tirar 8,0 em uma prova onde a média foi 5,0 e $s = 1{,}0$ ($z = +3{,}0$) é muito mais impressionante do que tirar 8,0 quando a média foi 8,0 ($z = 0$).</p>"
            "<p><strong>Ponte com ADS:</strong> Em pipelines de <em>Machine Learning</em> (como k-NN, SVM e Redes Neurais), o <code>StandardScaler</code> aplica exatamente $z = (x - \\mu)/\\sigma$ em cada coluna para impedir que variáveis de escala alta (ex.: salário em reais) dominem variáveis de escala pequena (ex.: idade).</p>"
        ),
        "language": "math",
        "code": """Dados:
  Servidor A (latência): μ_A = 120 ms, σ_A = 15 ms, observação x_A = 150 ms
  Servidor B (latência): μ_B = 40 ms,  σ_B = 8 ms,  observação x_B = 52 ms

Fórmula:
  CV = (σ / μ) · 100%
  z  = (x - μ) / σ

Substituição:
  CV_A = (15 / 120) · 100% = 0,125 · 100% = 12,5%
  CV_B = (8 / 40)   · 100% = 0,200 · 100% = 20,0%
  z_A  = (150 - 120) / 15 = +30 / 15 = +2,00
  z_B  = (52 - 40) / 8    = +12 / 8  = +1,50

Resultado:
  CV_A = 12,5% < CV_B = 20,0%  |  z_A = +2,00 > z_B = +1,50.

Interpretação:
  Embora σ_A (15 ms) seja maior em valor absoluto, o Servidor A é relativamente
  mais homogêneo (CV menor). Porém, x_A = 150 ms é mais extremo relativamente (2 desvios acima da média).""",
        "logicSteps": [
            "Para comparar variabilidade de conjuntos com médias ou unidades distintas, use o CV = (s / x̄)·100% (quanto menor, mais homogêneo).",
            "Para comparar posições individuais entre distribuições distintas, padronize via escore z = (x - x̄) / s.",
            "Sinal de z indica o lado: z > 0 acima da média, z = 0 na média, z < 0 abaixo da média."
        ],
        "pitfall": (
            "Aplicar o <strong>Coeficiente de Variação</strong> quando a média $\\bar{x}$ é próxima de zero ou em escalas arbitrárias com valores negativos (ex.: temperatura em °C), onde dividir por $\\bar{x} \\approx 0$ explode o CV sem significado físico."
        ),
        "memoryDiagram": {
            "caption": "Padronização z remove unidade e centraliza em 0; CV compara dispersão relativa à média.",
            "cells": [
                {"idx": 0, "addr": "Servidor A", "val": "CV=12,5% | z=+2,0", "tag": "Mais homogêneo; x_A mais atípico"},
                {"idx": 1, "addr": "Servidor B", "val": "CV=20,0% | z=+1,5", "tag": "Maior dispersão relativa"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-11",
                "tabLabel": "CV e Escore Z",
                "badge": "1D • Padronização",
                "title": "Comparando dispersão relativa (CV) e posição relativa (z)",
                "desc": "Veja por que σ maior não implica CV maior.",
                "kind": "1d",
                "codeLines": [
                    "Calcular CV_A = 15/120 e CV_B = 8/40",
                    "Calcular z_A = (150-120)/15 e z_B = (52-40)/8",
                    "Comparar homogeneidade (CV) e extremidade (z)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"CV_A": "12.5%", "CV_B": "20.0%"},
                        "note": "A tem desvio absoluto maior (15 vs 8), mas menor CV relativo à média.",
                        "cells": [
                            {"idx": 0, "addr": "Serv A", "label": "CV_A", "val": "12.5%", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Serv B", "label": "CV_B", "val": "20.0%", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"z_A": "+2.00", "z_B": "+1.50"},
                        "note": "150 ms está a 2,0 desvios-padrão da média de A; 52 ms está a 1,5 em B.",
                        "cells": [
                            {"idx": 0, "addr": "x_A=150", "label": "z_A", "val": "+2.00", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "x_B=52", "label": "z_B", "val": "+1.50", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"homogêneo": "Servidor A", "mais_extremo": "x_A (z=+2.0)"},
                        "note": "CV e escore z respondem perguntas complementares sobre escala.",
                        "cells": [
                            {"idx": 0, "addr": "Menor CV", "label": "homogêneo", "val": "Serv A", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Maior |z|", "label": "anomalia", "val": "x_A", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-1-12",
        "num": "1.12",
        "title": "Quartis, Decis e Percentis (Dados Isolados e Classes)",
        "pdfRef": "BM6 Cap. 3 (3.3, pp. 41-46; PDF pp. 58-63)",
        "summary": "Particione o conjunto ordenado em quartis ($Q_1, Q_2, Q_3$), decis e percentis ($P_k$) tanto em listas ordenadas quanto por interpolação em histogramas.",
        "conceptHtml": (
            "<p>A mediana generaliza-se para <strong>quantis empíricos</strong> $q(p)$ ($0 &lt; p &lt; 1$): valores que deixam aproximadamente uma fração $p$ das observações abaixo e $1-p$ acima. Os mais usados são:</p>"
            "<ul>"
            "<li><strong>Quartis:</strong> $Q_1 = q(0{,}25)$ ($25\\%$), $Q_2 = q(0{,}50) = \\text{Md}$ ($50\\%$) e $Q_3 = q(0{,}75)$ ($75\\%$). A diferença $\\text{IQR} = Q_3 - Q_1$ é a <strong>amplitude interquartílica</strong> (que contém os $50\\%$ centrais).</li>"
            "<li><strong>Decis ($D_1 \\dots D_9$):</strong> dividem o rol em 10 partes iguais ($D_9 = q(0{,}90)$).</li>"
            "<li><strong>Percentis ($P_1 \\dots P_{99}$):</strong> dividem o rol em 100 partes ($P_{95} = q(0{,}95)$).</li>"
            "</ul>"
            "<p>Para dados agrupados em classes (histograma, BM6 Cap. 3.3), localizamos a classe que acumula a posição $p \\cdot n$ e interpolamos linearmente dentro dela:</p>"
            "$$q(p) = L_i + \\frac{p \\cdot n - N_{\\text{ant}}}{n_i} \\cdot \\Delta_i$$"
            "<p><strong>Analogia:</strong> Quartis cortam uma barra de chocolate ordenada em 4 pedaços iguais; o <code>IQR</code> é a largura exata dos dois pedaços centrais, ignorando pontas amassadas.</p>"
            "<p><strong>Ponte com ADS:</strong> Em contratos de nuvem e monitoramento SRE, <code>p95 = 180 ms</code> e <code>p99 = 450 ms</code> são exatamente os percentis 95 e 99 das latências; além disso, nossa Calculadora Estatística usa interpolação linear $pos = (n-1) \\cdot p$ sobre o vetor ordenado.</p>"
        ),
        "language": "math",
        "code": """Dados:
  Parte A (Rol bruto, n = 9): [12, 15, 18, 20, 22, 25, 28, 30, 35]
  Parte B (Agrupado em classes, n = 20):
    [0, 10): n_1 = 4 | [10, 20): n_2 = 8 | [20, 30): n_3 = 8

Fórmula:
  Rol (interpolação 0-index): pos = (n - 1) · p
  Classes (BM6 Cap. 3.3):     q(p) = L_i + ((p·n - N_ant) / n_i) · Δ_i

Substituição:
  Parte A (n = 9, índices 0..8):
    Q1 (p=0,25): pos = 8 · 0,25 = 2 -> x[2] = 18
    Q2 (p=0,50): pos = 8 · 0,50 = 4 -> x[4] = 22
    Q3 (p=0,75): pos = 8 · 0,75 = 6 -> x[6] = 28 -> IQR = 28 - 18 = 10

  Parte B (Mediana p=0,50 -> alvo = 0,50 · 20 = 10ª posição):
    N_ant até [0,10) é 4 (< 10); até [10,20) é 4+8 = 12 (>= 10).
    Classe mediana: [10, 20) com L_i = 10, N_ant = 4, n_i = 8, Δ_i = 10.
    Md = 10 + ((10 - 4) / 8) · 10 = 10 + 0,75 · 10 = 17,5

Resultado:
  Parte A: Q1 = 18, Q2 = 22, Q3 = 28, IQR = 10.
  Parte B: Mediana interpolada em classes = 17,5.

Interpretação:
  Na tabela agrupada, assumimos distribuição uniforme dentro da classe [10, 20)
  para avançar 6/8 (75%) de sua largura de 10 unidades.""",
        "logicSteps": [
            "Para dados não agrupados, sempre ordene o rol antes de aplicar qualquer posição de quantil.",
            "Para o IQR (amplitude interquartílica), subtraia Q3 - Q1; ela mede a dispersão dos 50% centrais sem sofrer com outliers.",
            "Em tabelas de classes, identifique a classe onde N_acum ultrapassa p·n e interpole linearmente a partir de L_i."
        ],
        "pitfall": (
            "Usar $p \\cdot n$ em vez de $(p \\cdot n - N_{\\text{ant}})$ no numerador da interpolação em classes, "
            "ou confundir o $95^\\circ$ percentil ($P_{95}$) como 'a média dos 95% menores' — ele é o <em>limiar</em> que separa os 95% menores dos 5% maiores."
        ),
        "memoryDiagram": {
            "caption": "Particionamento do rol ordenado de n = 9 elementos em quartis.",
            "cells": [
                {"idx": 0, "addr": "x[0..2]", "val": "12, 15, [18]", "tag": "Q1 = 18 (25%)"},
                {"idx": 1, "addr": "x[3..4]", "val": "20, [22]", "tag": "Q2 = 22 (50% / Mediana)"},
                {"idx": 2, "addr": "x[5..8]", "val": "25, [28], 30, 35", "tag": "Q3 = 28 (75%) | IQR = 10"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-12",
                "tabLabel": "Interpolação em Classes",
                "badge": "1D • Quantis em Histograma",
                "title": "Interpolação linear da mediana em classes",
                "desc": "Acompanhe o cálculo de Md = L_i + ((n/2 - N_ant)/n_i)·Δ_i.",
                "kind": "1d",
                "codeLines": [
                    "Calcular alvo p·n = 0,50 × 20 = 10",
                    "Localizar classe [10, 20) pois N_ant=4 < 10 <= 12",
                    "Interpolar: 10 + ((10 - 4) / 8) × 10 = 17,5"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "20", "p": "0.50", "alvo": "10"},
                        "note": "Buscamos a posição acumulada 10 dentro das classes.",
                        "cells": [
                            {"idx": 0, "addr": "[0,10)", "label": "N_1", "val": "4", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "[10,20)", "label": "N_2", "val": "12", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "[20,30)", "label": "N_3", "val": "20", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"L_i": "10", "N_ant": "4", "n_i": "8", "Δ_i": "10"},
                        "note": "Faltam 10 - 4 = 6 elementos dentre os 8 da classe [10, 20).",
                        "cells": [
                            {"idx": 0, "addr": "L_i", "label": "início", "val": "10", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "fração", "label": "6/8", "val": "0.75", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Md": "17.5"},
                        "note": "Avança 75% de Δ_i = 10 a partir de 10 -> 17,5.",
                        "cells": [
                            {"idx": 0, "addr": "Saída", "label": "Md", "val": "17.5", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-1-13",
        "num": "1.13",
        "title": "Boxplot e Regra de Tukey para Outliers ($1{,}5 \\cdot \\text{IQR}$)",
        "pdfRef": "BM6 Cap. 3 (3.4, pp. 47-51; PDF pp. 64-68)",
        "summary": "Construa o gráfico de caixa (boxplot) a partir do resumo de cinco números e detecte valores atípicos com as cercas de Tukey.",
        "conceptHtml": (
            "<p>O <strong>Boxplot</strong> (ou diagrama de caixa), proposto por John Tukey, sintetiza a distribuição usando o <strong>resumo de cinco números</strong>: mínimo adjacente, $Q_1$, $Q_2$ (mediana), $Q_3$ e máximo adjacente. "
            "A caixa central vai de $Q_1$ a $Q_3$ (comprimento $= \\text{IQR} = Q_3 - Q_1$) e contém uma linha interna na mediana $Q_2$.</p>"
            "<p>Para identificar valores atípicos (<strong>outliers</strong>) sem depender da média ou do desvio-padrão, calculamos as <strong>cercas de Tukey</strong>:</p>"
            "$$\\text{LI} = Q_1 - 1{,}5 \\cdot \\text{IQR} \\qquad \\text{LS} = Q_3 + 1{,}5 \\cdot \\text{IQR}$$"
            "<p>Qualquer ponto $x &lt; \\text{LI}$ ou $x &gt; \\text{LS}$ é plotado isoladamente como <strong>outlier</strong>. Os bigodes (<em>whiskers</em>) estendem-se apenas até o menor e o maior valor observado <em>dentro</em> do intervalo $[\\text{LI}, \\text{LS}]$, nunca até as cercas teóricas!</p>"
            "<p><strong>Analogia:</strong> A caixa é a casa principal dos 50% centrais; os bigodes são o quintal cercado até os vizinhos mais distantes que ainda estão dentro do limite legal ($\\text{LI}$ e $\\text{LS}$). Quem ficar fora da cerca é marcado como ponto isolado na rua.</p>"
            "<p><strong>Ponte com ADS:</strong> Em testes A/B ou comparação de builds, colocar boxplots lado a lado permite comparar instantaneamente mediana, dispersão (altura da caixa), assimetria (posição de $Q_2$ na caixa) e picos anômalos entre duas versões de software.</p>"
        ),
        "language": "math",
        "code": """Dados (n = 9 latências ordenadas em ms):
  [18, 22, 22, 24, 26, 30, 30, 32, 65]

Fórmula:
  IQR = Q3 - Q1
  LI  = Q1 - 1,5 · IQR
  LS  = Q3 + 1,5 · IQR

Substituição:
  pos(Q1) = 8·0,25 = 2 -> Q1 = 22
  pos(Q2) = 8·0,50 = 4 -> Q2 = 26
  pos(Q3) = 8·0,75 = 6 -> Q3 = 30
  IQR = 30 - 22 = 8 ms
  LI  = 22 - 1,5·8 = 22 - 12 = 10 ms
  LS  = 30 + 1,5·8 = 30 + 12 = 42 ms

Resultado:
  Outliers: 65 > 42 (1 outlier superior) | Nenhum < 10.
  Bigodes do Boxplot: inferior em 18 (mínimo) e superior em 32 (maior valor ≤ 42)!

Interpretação:
  Atenção: o bigode superior para em 32 (dado real dentro da cerca), e NÃO em 42;
  o valor 65 aparece desenhado como ponto/asterisco acima da caixa.""",
        "logicSteps": [
            "Determine Q1, Q2 (mediana) e Q3 e calcule IQR = Q3 - Q1.",
            "Calcule as cercas LI = Q1 - 1,5·IQR e LS = Q3 + 1,5·IQR para classificar outliers.",
            "Desenhe os bigodes até o menor e o maior dado REAL dentro de [LI, LS], marcando pontos externos como outliers."
        ],
        "pitfall": (
            "Estender os bigodes do boxplot até as cercas $\\text{LI}$ e $\\text{LS}$ (ex.: desenhar o bigode em $42$). "
            "Na convenção de Tukey (BM6 Cap. 3.4), o bigode vai até o <strong>maior valor observado</strong> menor ou igual a $\\text{LS}$ (aqui, $32$)."
        ),
        "memoryDiagram": {
            "caption": "Anatomia do Boxplot de Tukey para [18, 22, 22, 24, 26, 30, 30, 32, 65].",
            "cells": [
                {"idx": 0, "addr": "Bigode Inf", "val": "18 (>= LI=10)", "tag": "Menor dado dentro da cerca"},
                {"idx": 1, "addr": "Caixa", "val": "Q1=22 | Q2=26 | Q3=30", "tag": "IQR = 8"},
                {"idx": 2, "addr": "Bigode Sup & Outlier", "val": "32 (<= LS=42) | *65", "tag": "65 > 42 é outlier"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-13",
                "tabLabel": "Cercas de Tukey",
                "badge": "1D • Boxplot e Outliers",
                "title": "Calculando LI, LS, bigodes e identificando outliers",
                "desc": "Veja como 32 limita o bigode e 65 vira ponto isolado.",
                "kind": "1d",
                "codeLines": [
                    "Extrair Q1=22, Q2=26, Q3=30 e IQR=8",
                    "Calcular cercas LI = 10 e LS = 42",
                    "Filtrar outliers (65 > 42) e fixar bigodes em [18, 32]"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"Q1": "22", "Q2": "26", "Q3": "30", "IQR": "8"},
                        "note": "A caixa central cobre de 22 a 30 com largura IQR = 8.",
                        "cells": [
                            {"idx": 0, "addr": "Q1", "label": "25%", "val": "22", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Q2", "label": "50%", "val": "26", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Q3", "label": "75%", "val": "30", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"LI": "10", "LS": "42"},
                        "note": "1,5 × 8 = 12 -> LI = 22-12 = 10 e LS = 30+12 = 42.",
                        "cells": [
                            {"idx": 0, "addr": "Cerca Inf", "label": "LI", "val": "10", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Cerca Sup", "label": "LS", "val": "42", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"bigode_inf": "18", "bigode_sup": "32", "outlier": "65"},
                        "note": "32 é o maior valor <= 42 (bigode); 65 > 42 é outlier.",
                        "cells": [
                            {"idx": 0, "addr": "Bigodes", "label": "reais", "val": "[18, 32]", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Atípico", "label": "outlier", "val": "65", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-1-14",
        "num": "1.14",
        "title": "Transformações Lineares $Y = aX + b$ e Propriedades",
        "pdfRef": "BM6 Cap. 3 (3.6, pp. 52-53; PDF pp. 69-70)",
        "summary": "Preveja instantaneamente média, mediana, variância e desvio-padrão após mudança de escala e translação ($Y = aX + b$) sem recalcular cada observação.",
        "conceptHtml": (
            "<p>Se cada observação $x_i$ sofrer uma transformação linear $y_i = a \\cdot x_i + b$ (onde $a$ altera a escala e $b$ desloca a origem), as medidas descritivas obedecem a propriedades exatas:</p>"
            "<ul>"
            "<li><strong>Medidas de posição (média, mediana, quartis):</strong> sofrem tanto a escala $a$ quanto o deslocamento $b$:</li>"
            "</ul>"
            "$$\\bar{y} = a\\bar{x} + b \\qquad \\text{Md}_Y = a\\,\\text{Md}_X + b$$"
            "<ul>"
            "<li><strong>Medidas de dispersão (desvio-padrão, amplitude, IQR, DM):</strong> dependem apenas do módulo do fator de escala $|a|$; somar $b$ move todos os dados juntos e <em>não altera as distâncias</em>!</li>"
            "</ul>"
            "$$s_Y = |a| \\cdot s_X \\qquad s_Y^2 = a^2 \\cdot s_X^2$$"
            "<p><strong>Analogia:</strong> Se uma turma inteira ganha um bônus de $+1{,}0$ ponto na prova ($b = +1$), a média sobe $+1{,}0$, mas a diferença entre a maior e a menor nota — e o desvio-padrão — continuam exatamente iguais.</p>"
            "<p><strong>Ponte com ADS:</strong> Ao converter tempos $X$ medidos em segundos para milissegundos somando $50\\text{ ms}$ de overhead de TLS ($Y = 1000X + 50$), a média ganha $1000\\bar{x} + 50$, mas o desvio-padrão escala apenas por $1000$ ($s_Y = 1000 s_X$) e a variância por $1000^2 = 10^6$.</p>"
        ),
        "language": "math",
        "code": """Dados:
  Tempo de processamento X (em segundos): x̄ = 2,5 s, Md_X = 2,1 s, s_X = 0,4 s.
  Conversão para milissegundos + taxa fixa de 50 ms: Y = 1000·X + 50  (a=1000, b=50).

Fórmula:
  ȳ   = a·x̄ + b
  s_Y = |a|·s_X
  s_Y² = a²·s_X²

Substituição:
  ȳ    = 1000 · (2,5) + 50 = 2500 + 50 = 2550 ms
  Md_Y = 1000 · (2,1) + 50 = 2100 + 50 = 2150 ms
  s_Y  = |1000| · 0,4 = 400 ms   (o +50 desaparece!)
  s_Y² = 1000² · (0,4)² = 1.000.000 · 0,16 = 160.000 ms²

Resultado:
  ȳ = 2550 ms | Md_Y = 2150 ms | s_Y = 400 ms | s_Y² = 160.000 ms².

Interpretação:
  Se a operação fosse apenas somar um offset b (a = 1), s_Y permaneceria
  idêntico a s_X; se a fosse negativo (ex.: Y = -2X + 10), s_Y = |-2|·s_X = 2s_X >= 0.""",
        "logicSteps": [
            "Posição (média, mediana, quantis) acompanha escala 'a' e translação 'b': Y_pos = a·X_pos + b.",
            "Dispersão linear (desvio-padrão, IQR, amplitude) ignora 'b' e usa o valor absoluto |a|: s_Y = |a|·s_X.",
            "Variância escala ao quadrado de 'a' e também ignora 'b': Var(Y) = a²·Var(X), sempre não-negativa."
        ],
        "pitfall": (
            "Somar a constante $b$ ao desvio-padrão ($s_Y = a s_X + b$) ou esquecer de elevar $a$ ao quadrado na variância ($s_Y^2 = a \\cdot s_X^2$ em vez de $a^2 \\cdot s_X^2$)."
        ),
        "memoryDiagram": {
            "caption": "Efeito de a (escala) e b (translação) sobre posição e dispersão.",
            "cells": [
                {"idx": 0, "addr": "Posição", "val": "ȳ = a·x̄ + b", "tag": "Afetada por a e por b"},
                {"idx": 1, "addr": "Desvio-padrão", "val": "s_Y = |a|·s_X", "tag": "Ignora b; usa |a|"},
                {"idx": 2, "addr": "Variância", "val": "s_Y² = a²·s_X²", "tag": "Ignora b; escala com a²"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-14",
                "tabLabel": "Y = aX + b",
                "badge": "1D • Transformação Linear",
                "title": "Propagando a = 1000 e b = 50 em média, s e s²",
                "desc": "Observe a constante b = 50 afetando ȳ e sendo eliminada em s_Y e s_Y².",
                "kind": "1d",
                "codeLines": [
                    "Definir X: x̄=2.5, s_X=0.4, s_X²=0.16; Y = 1000X + 50",
                    "Transformar posição: ȳ = 1000(2.5) + 50 = 2550",
                    "Transformar dispersão: s_Y = 1000(0.4) = 400; s_Y² = 160000"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"a": "1000", "b": "50", "x̄": "2.5", "s_X": "0.4"},
                        "note": "Parâmetros iniciais da transformação linear.",
                        "cells": [
                            {"idx": 0, "addr": "Orig", "label": "x̄", "val": "2.5 s", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Orig", "label": "s_X", "val": "0.4 s", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ȳ": "2550 ms"},
                        "note": "Posição multiplica por 1000 e soma +50.",
                        "cells": [
                            {"idx": 0, "addr": "Pos", "label": "ȳ", "val": "2550 ms", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"s_Y": "400 ms", "s_Y²": "160000 ms²"},
                        "note": "O deslocamento +50 não altera a dispersão entre observações.",
                        "cells": [
                            {"idx": 0, "addr": "Disp", "label": "s_Y", "val": "400 ms", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Var", "label": "s_Y²", "val": "160000", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "pe-1-15",
        "num": "1.15",
        "title": "Análise Exploratória Aplicada a Logs e Métricas de ADS",
        "pdfRef": "BM6 Cap. 1 (1.3-1.4, pp. 2-4; PDF pp. 19-21); Cap. 2 (2.5, pp. 23-25; PDF pp. 40-42); Cap. 3 (3.7, pp. 54-55; PDF pp. 71-72)",
        "summary": "Integre média, mediana, IQR, desvio-padrão, CV e regra de Tukey em um diagnóstico completo de telemetria de API e comportamento de software.",
        "conceptHtml": (
            "<p>A verdadeira força da <strong>Análise Exploratória de Dados (EDA)</strong> surge quando combinamos métricas numéricas e gráficos para diagnosticar sistemas reais antes de aplicar inferência ou Machine Learning.</p>"
            "<p>Em logs de APIs, pipelines CI/CD e bancos de dados, olhar apenas para a média esconde três problemas críticos: (1) <strong>outliers de <em>cold start</em></strong> ou <em>timeout</em>; (2) <strong>cauda longa à direita</strong> afetando o SLA de usuários reais; e (3) <strong>variabilidade alta (CV)</strong> indicando instabilidade de recursos. "
            "Um checklist profissional de EDA em ADS calcula conjuntamente: $n$, $\\bar{x}$, $\\text{Md}$, $Q_1, Q_3$, $\\text{IQR}$, $s$, $\\text{CV}$ e cercas de Tukey ($\\text{LI}, \\text{LS}$).</p>"
            "<p><strong>Analogia:</strong> Avaliar um servidor olhando só para a latência média é como julgar a saúde de um paciente olhando só a temperatura corporal média da semana — se ele teve 40 °C ontem e 34 °C hoje, a média dá 37 °C e mascara a emergência.</p>"
            "<p><strong>Ponte com ADS:</strong> O conjunto usado abaixo é exatamente o preset <em>Latência API REST (ms)</em> da nossa <strong>Calculadora Estatística</strong>; cole-o lá para ver o histograma, o boxplot e a tabela de resumo gerados pelo <code>statsEngine</code>.</p>"
        ),
        "language": "math",
        "code": """Dados (n = 20 latências HTTP em ms — Rol ordenado):
  [42, 43, 44, 44, 45, 45, 46, 46, 46, 47, 47, 48, 48, 49, 50, 50, 51, 52, 53, 138]

Fórmula:
  Resumo robusto: Q1, Md, Q3, IQR, LS = Q3 + 1,5·IQR
  Resumo clássico: x̄, s (n-1), CV = (s / x̄)·100%

Substituição (para os 20 pontos):
  Soma = 1034 ms -> x̄ = 1034 / 20 = 51,70 ms
  Md (média entre 10º=47 e 11º=47) = 47,00 ms
  Q1 = 45,00 ms | Q3 = 50,00 ms | IQR = 5,00 ms
  LS = 50,00 + 1,5·5,00 = 57,50 ms  -> 138 > 57,50 (Outlier!)
  Com 138: s = 20,53 ms (CV = 39,7%)
  Sem 138 (19 reqs normais): x̄ = 47,16 ms, s = 3,08 ms (CV = 6,5%)

Resultado:
  19 de 20 requisições estão entre 42 e 53 ms (CV = 6,5%);
  apenas 1 cold start (138 ms) inflou o desvio-padrão em mais de 6 vezes!

Interpretação:
  Em produção, devemos investigar a causa do outlier de 138 ms (ex.: cold start
  ou lock de BD) sem descartá-lo cegamente, e reportar p50=47 ms e p95 junto à média.""",
        "logicSteps": [
            "Compare sempre média (x̄) e mediana (Md): divergência relevante denuncia assimetria ou outliers.",
            "Compare s e IQR: quando s cresce muito mais que IQR, poucos valores extremos estão dominando a soma dos quadrados.",
            "Investigue outliers pela regra 1,5·IQR antes de removê-los — em sistemas de ADS, outliers frequentemente apontam bugs ou gargalos reais."
        ],
        "pitfall": (
            "Deletar automaticamente todo outlier sem investigar sua origem: em logs de produção, um outlier de latência pode ser um erro real de deadlock, e em fraude financeira o outlier <em>é exatamente o evento que queremos detectar</em>."
        ),
        "memoryDiagram": {
            "caption": "Diagnóstico duplo de telemetria: efeito de 1 outlier (138 ms) em métricas clássicas vs. robustas.",
            "cells": [
                {"idx": 0, "addr": "Com outlier (n=20)", "val": "x̄=51,7 | s=20,53 | CV=39,7%", "tag": "Dispersão quadrática inflada"},
                {"idx": 1, "addr": "Métricas robustas", "val": "Md=47,0 | IQR=5,0 | LS=57,5", "tag": "Imunes ao pico 138 ms"},
                {"idx": 2, "addr": "Sem outlier (n=19)", "val": "x̄=47,2 | s=3,08 | CV=6,5%", "tag": "Operação normal estável"}
            ]
        },
        "tracers": [
            {
                "id": "tr-pe-1-15",
                "tabLabel": "Auditando Logs",
                "badge": "1D • EDA Completa ADS",
                "title": "Isolando o impacto de um cold start na API REST",
                "desc": "Compare os indicadores com e sem o outlier de 138 ms.",
                "kind": "1d",
                "codeLines": [
                    "Calcular x̄=51.70, Md=47.00, IQR=5.00, s=20.53",
                    "Aplicar cerca LS = 50 + 1.5(5) = 57.50 -> flag 138 ms",
                    "Recalcular sem 138: x̄=47.16, s=3.08, CV=6.5%"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"x̄": "51.70", "Md": "47.00", "s": "20.53", "CV": "39.7%"},
                        "note": "x̄ > Md e CV de 39,7% sinalizam anomalia forte.",
                        "cells": [
                            {"idx": 0, "addr": "Centro", "label": "x̄ vs Md", "val": "51.7 vs 47", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Disp", "label": "s", "val": "20.53", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"LS": "57.50", "atípico": "138 ms"},
                        "note": "Regra de Tukey isola 138 > 57,50 como outlier superior.",
                        "cells": [
                            {"idx": 0, "addr": "Cerca", "label": "LS", "val": "57.50", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Outlier", "label": "req[19]", "val": "138 ms", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"x̄_norm": "47.16", "s_norm": "3.08", "CV_norm": "6.5%"},
                        "note": "Serviço normal é extremamente estável (CV = 6,5%); investigar cold start.",
                        "cells": [
                            {"idx": 0, "addr": "Normal", "label": "s", "val": "3.08 ms", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Normal", "label": "CV", "val": "6.5%", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQS_PE1 = [
    {
        "id": "pe-q1-01",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.1 População, Amostra, Censo e Inferência",
        "level": "Básico",
        "title": "Distinção entre parâmetro e estatística",
        "stem": "Uma equipe de engenharia coleta logs de n = 2.000 requisições escolhidas aleatoriamente dentre N = 500.000 acessos diários e calcula a latência média x̄ = 64 ms. Nessa análise, N, n, x̄ e a latência média real μ de todos os acessos são, respectivamente:",
        "code": "",
        "options": [
            "Estatística, parâmetro, amostra e população.",
            "Tamanho da população, tamanho da amostra, estatística amostral e parâmetro populacional.",
            "Tamanho da amostra, censo, parâmetro e variável ordinal.",
            "Censo, população, parâmetro e erro amostral.",
            "Parâmetro, estatística, censo e mediana."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: N representa o tamanho da população, n o tamanho da amostra, x̄ é a estatística calculada na amostra e μ é o parâmetro populacional.",
        "steps": [
            "População (N = 500.000) é o conjunto total; amostra (n = 2.000) é o subconjunto observado.",
            "Medidas obtidas na amostra (x̄, s, p̂) são estatísticas; medidas da população (μ, σ, p) são parâmetros."
        ],
        "optionExplanations": [
            "Incorreta: inverte conceitos numéricos de tamanho com medidas-resumo.",
            "Correta: associa exatamente N (população), n (amostra), x̄ (estatística) e μ (parâmetro).",
            "Incorreta: N não é amostra e μ é parâmetro, não variável ordinal.",
            "Incorreta: um censo exigiria observar todos os 500.000 acessos.",
            "Incorreta: N e n são tamanhos, não parâmetro/estatística."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-02",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.1 População, Amostra, Censo e Inferência",
        "level": "Intermediário",
        "title": "Amostra grande vs. amostra enviesada",
        "stem": "Para estimar o tempo médio de resposta de um sistema acadêmico ao longo da semana, um analista coleta n = 50.000 requisições, porém todas capturadas entre 02h00 e 04h00 da madrugada. Sobre a validade da inferência para o horário total do sistema, assinale a afirmação CORRETA:",
        "code": "",
        "options": [
            "Como n = 50.000 é grande, a amostra elimina automaticamente qualquer viés de seleção.",
            "Trata-se de um censo porque ultrapassa 30 observações.",
            "A amostra é grande, mas possui viés de seleção temporal e não representa o tráfego de pico diurno.",
            "O desvio-padrão da madrugada é necessariamente igual ao do horário comercial.",
            "Basta multiplicar x̄ por 2 para corrigir o viés sem coletar novos dados."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: tamanho amostral elevado não corrige viés de seleção; representatividade exige cobertura adequada da população.",
        "steps": [
            "A madrugada tem carga de usuários muito menor que o horário comercial.",
            "Aumentar n mantendo o mesmo critério enviesado apenas estima com precisão o comportamento da madrugada, não do dia todo."
        ],
        "optionExplanations": [
            "Incorreta: volume grande não elimina viés sistemático de coleta.",
            "Incorreta: censo exige observar 100% da população-alvo, não n > 30.",
            "Correta: falta representatividade nos horários de pico, caracterizando viés de seleção.",
            "Incorreta: em horário comercial há concorrência e filas, alterando média e variância.",
            "Incorreta: não existe fator mágico constante para corrigir uma amostra não representativa."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-03",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.2 Classificação de Variáveis",
        "level": "Básico",
        "title": "Classificando colunas de uma tabela SQL",
        "stem": "Considere uma tabela de chamados de TI com os atributos: (I) codigo_campus (101, 102, 103), (II) urgencia ('Baixa', 'Média', 'Alta'), (III) qtd_reaberturas (0, 1, 2, ...) e (IV) tempo_resolucao_horas (3,75 h). A classificação correta de I, II, III e IV é:",
        "code": "",
        "options": [
            "Quantitativa discreta, qualitativa nominal, quantitativa discreta, quantitativa contínua.",
            "Qualitativa nominal, qualitativa ordinal, quantitativa discreta, quantitativa contínua.",
            "Qualitativa ordinal, qualitativa nominal, quantitativa contínua, quantitativa contínua.",
            "Quantitativa discreta, qualitativa ordinal, quantitativa contínua, quantitativa discreta.",
            "Qualitativa nominal, qualitativa ordinal, qualitativa discreta, quantitativa contínua."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: código numérico sem sentido aritmético é qualitativa nominal; urgência tem ordem (ordinal); contagem é discreta; tempo medido é contínuo.",
        "steps": [
            "codigo_campus identifica campus por rótulo numérico (nominal).",
            "urgencia ordena níveis Baixa < Média < Alta (ordinal); qtd_reaberturas é contagem (discreta); tempo é medição contínua."
        ],
        "optionExplanations": [
            "Incorreta: codigo_campus não tem significado aritmético e urgencia é ordinal.",
            "Correta: classifica cada uma das quatro variáveis conforme Bussab & Morettin (Cap. 2.1).",
            "Incorreta: codigo_campus não é ordinal e contagem de reaberturas não é contínua.",
            "Incorreta: codigo_campus não é quantitativa e inverte discreta/contínua em III e IV.",
            "Incorreta: não existe classificação 'qualitativa discreta'."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-04",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.2 Classificação de Variáveis",
        "level": "Intermediário",
        "title": "Operações válidas por tipo de variável",
        "stem": "Em qual das variáveis abaixo o cálculo simultâneo de média aritmética, mediana e desvio-padrão NÃO tem interpretação estatística válida?",
        "code": "",
        "options": [
            "Tempo de compilação de um projeto Java em segundos.",
            "Número de commits realizados por estudante no semestre.",
            "CEP residencial dos usuários cadastrados em um e-commerce.",
            "Consumo de memória RAM de containers em megabytes.",
            "Quantidade de erros de sintaxe por arquivo fonte."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: CEP é variável qualitativa nominal codificada com dígitos; somar ou tirar média de CEPs não produz grandeza real.",
        "steps": [
            "Média e desvio-padrão exigem variável quantitativa (discreta ou contínua).",
            "CEP é apenas um identificador geográfico postal (qualitativa nominal)."
        ],
        "optionExplanations": [
            "Incorreta: tempo em segundos é quantitativa contínua.",
            "Incorreta: contagem de commits é quantitativa discreta.",
            "Correta: CEP é um código identificador nominal; operações aritméticas são sem sentido.",
            "Incorreta: consumo em MB é quantitativa contínua.",
            "Incorreta: contagem de erros é quantitativa discreta."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-05",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.3 Dados Brutos, Rol e Frequências",
        "level": "Básico",
        "title": "Tabela de frequências simples e acumulada",
        "stem": "Em 25 execuções de um script de testes, contou-se o número de avisos (warnings): 0 ocorreu 12 vezes, 1 ocorreu 8 vezes e 2 ocorreu 5 vezes. A frequência relativa do valor 1 e a frequência acumulada percentual até 1 são, respectivamente:",
        "code": "",
        "options": [
            "0,32 e 80%",
            "0,48 e 32%",
            "0,32 e 32%",
            "0,20 e 80%",
            "8,00 e 20%"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: f(1) = 8/25 = 0,32 e F_acum(1) = (12 + 8)/25 = 20/25 = 80%.",
        "steps": [
            "Total n = 12 + 8 + 5 = 25.",
            "f(1) = 8/25 = 0,32 (32%) e acumulada até 1 = (12 + 8)/25 = 0,80 (80%)."
        ],
        "optionExplanations": [
            "Correta: 8/25 = 0,32 e (12+8)/25 = 80%.",
            "Incorreta: 0,48 é a frequência relativa do valor 0 (12/25).",
            "Incorreta: 32% é apenas a frequência simples de 1, não a acumulada.",
            "Incorreta: 0,20 é a frequência do valor 2 (5/25).",
            "Incorreta: confunde contagem absoluta (8 e 20) com relativa e percentual."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-06",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.3 Dados Brutos, Rol e Frequências",
        "level": "Intermediário",
        "title": "Propriedade das frequências acumuladas",
        "stem": "Sobre uma tabela de frequências simples organizada a partir do rol de n observações de uma variável quantitativa discreta, assinale a alternativa CORRETA:",
        "code": "",
        "options": [
            "A soma das frequências relativas f_i pode ultrapassar 1 caso existam valores repetidos.",
            "A última linha da frequência acumulada relativa F_k é sempre igual a 1 (ou 100%).",
            "O rol dispensa ordenação quando os valores já vêm em arquivo CSV.",
            "A frequência absoluta n_i pode ser negativa se houver diminuição de ocorrências.",
            "Frequência acumulada absoluta N_i decresce ao avançar das classes menores para as maiores."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: a frequência acumulada relativa soma todas as f_i até o último valor, fechando sempre em 1 (100%).",
        "steps": [
            "Por definição, f_i >= 0 e Σ f_i = (Σ n_i)/n = n/n = 1.",
            "Logo a sequência acumulada é não-decrescente e termina em F_k = 1."
        ],
        "optionExplanations": [
            "Incorreta: valores repetidos aumentam n_i daquele valor, mas Σ f_i continua sendo exatamente 1.",
            "Correta: F_k = Σ f_i = 1 (100%), salvo mínimos desvios de arredondamento.",
            "Incorreta: rol é, por definição, o conjunto de dados ordenados.",
            "Incorreta: contagens absolutas são sempre inteiros >= 0.",
            "Incorreta: como n_i >= 0, a frequência acumulada é sempre não-decrescente."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-07",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.4 Classes e Histograma",
        "level": "Intermediário",
        "title": "Densidade de frequência com amplitudes desiguais",
        "stem": "Em um histograma de tempos de resposta (n = 50), a classe [0, 20) ms contém 15 requisições e a classe [20, 60) ms contém 20 requisições. Qual deve ser a altura (densidade de frequência d_i = f_i / Δ_i) de cada retângulo?",
        "code": "",
        "options": [
            "0,015 e 0,010",
            "0,300 e 0,400",
            "15 e 20",
            "0,015 e 0,020",
            "0,750 e 0,500"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: d_1 = (15/50)/20 = 0,30/20 = 0,015; d_2 = (20/50)/40 = 0,40/40 = 0,010.",
        "steps": [
            "Classe 1: f_1 = 15/50 = 0,30; amplitude Δ_1 = 20 - 0 = 20; d_1 = 0,30/20 = 0,015.",
            "Classe 2: f_2 = 20/50 = 0,40; amplitude Δ_2 = 60 - 20 = 40; d_2 = 0,40/40 = 0,010."
        ],
        "optionExplanations": [
            "Correta: ajusta f_i pela amplitude Δ_i (20 e 40) para manter a área proporcional à frequência.",
            "Incorreta: 0,30 e 0,40 são f_1 e f_2 sem dividir pela largura da classe.",
            "Incorreta: usar n_i diretamente em classes desiguais distorce as áreas.",
            "Incorreta: dividiu f_2 por 20 em vez de 40.",
            "Incorreta: calculou n_i / Δ_i sem dividir por n = 50 (densidade absoluta, não densidade de frequência relativa)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-08",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.4 Classes e Histograma",
        "level": "Básico",
        "title": "Intervalo semiaberto [a, b) e área do histograma",
        "stem": "Ao agrupar notas contínuas em classes [0, 2), [2, 4), [4, 6), [6, 8) e [8, 10], em qual classe deve ser contabilizada a nota exata 4,0 e qual propriedade garante o histograma de densidade?",
        "code": "",
        "options": [
            "Na classe [2, 4); a altura de cada barra sempre soma 1.",
            "Em ambas as classes; a média das alturas vale 1.",
            "Na classe [4, 6); a soma das áreas de todos os retângulos é igual a 1.",
            "Na classe [2, 4); a soma das larguras vale 1.",
            "Na classe [4, 6); a soma das alturas d_i é igual a 100."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: [2, 4) exclui o 4 e [4, 6) inclui o 4; no histograma de densidade, a área total dos retângulos soma 1.",
        "steps": [
            "Na notação [a, b), o colchete '[' inclui o extremo esquerdo e o parêntese ')' exclui o direito.",
            "Como Área_i = Δ_i × (f_i / Δ_i) = f_i, a soma das áreas vale Σ f_i = 1."
        ],
        "optionExplanations": [
            "Incorreta: [2, 4) não inclui 4,0, e é a soma das áreas (não das alturas) que vale 1.",
            "Incorreta: um dado nunca pode ser contado em duas classes.",
            "Correta: colchete fechado em 4 garante inclusão em [4, 6) e área total igual a 1.",
            "Incorreta: 4,0 não pertence a [2, 4) e a soma das larguras é a amplitude total.",
            "Incorreta: a soma das alturas d_i varia com as larguras das classes."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-09",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.5 Gráficos e Ramo-e-Folhas",
        "level": "Básico",
        "title": "Ângulo no gráfico de setores e escolha gráfica",
        "stem": "Em um relatório com 200 tickets de suporte distribuídos entre 4 sistemas (Linux: 90, Windows: 60, macOS: 30, Outros: 20), qual o ângulo central do setor de Linux em um gráfico de setores?",
        "code": "",
        "options": [
            "90°",
            "108°",
            "162°",
            "180°",
            "45°"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: f(Linux) = 90/200 = 0,45 -> ângulo = 0,45 × 360° = 162°.",
        "steps": [
            "Frequência relativa de Linux: 90 / 200 = 0,45 (45%).",
            "Ângulo central: 0,45 × 360° = 162°."
        ],
        "optionExplanations": [
            "Incorreta: 90 é a contagem absoluta, não o ângulo em graus.",
            "Incorreta: 108° corresponde a 30% (Windows: 60/200 × 360°).",
            "Correta: 45% de 360° resulta em 162°.",
            "Incorreta: 180° corresponderia a 50% (100 tickets).",
            "Incorreta: 45 é a porcentagem (%), não o ângulo em graus."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-10",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.5 Gráficos e Ramo-e-Folhas",
        "level": "Intermediário",
        "title": "Leitura de diagrama Ramo-e-Folhas",
        "stem": "Observe o diagrama de ramo-e-folhas abaixo (chave: 2|3 = 23):\n2 | 1 4 4\n3 | 0 2 5 8\n4 | 1 7\nQual é o total de observações n e o maior valor do conjunto?",
        "code": "",
        "options": [
            "n = 3 e máximo = 4",
            "n = 9 e máximo = 47",
            "n = 9 e máximo = 417",
            "n = 12 e máximo = 47",
            "n = 9 e máximo = 38"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: contando todas as folhas (3 + 4 + 2) temos n = 9; a última folha do ramo 4 é 4|7 = 47.",
        "steps": [
            "Cada folha representa uma observação: 21, 24, 24, 30, 32, 35, 38, 41, 47 (total n = 9).",
            "O maior valor corresponde ao maior ramo (4) com maior folha (7) -> 47."
        ],
        "optionExplanations": [
            "Incorreta: 3 é o número de ramos, não o número de observações.",
            "Correta: 9 folhas individuais e maior elemento 4|7 = 47.",
            "Incorreta: cada dígito após '|' é uma folha distinta (41 e 47), não um número 417.",
            "Incorreta: somou os 3 ramos às 9 folhas (3+9=12).",
            "Incorreta: 38 é o máximo do ramo 3, ignorando o ramo 4."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-11",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.6 Somatório e Média Aritmética",
        "level": "Básico",
        "title": "Média ponderada de cluster de servidores",
        "stem": "Um balanceador envia 60% do tráfego para o servidor S1 (latência média 20 ms) e 40% para o servidor S2 (latência média 50 ms). Qual é a latência média global das requisições?",
        "code": "",
        "options": [
            "35 ms",
            "32 ms",
            "28 ms",
            "30 ms",
            "38 ms"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: x̄_p = 0,60 × 20 + 0,40 × 50 = 12 + 20 = 32 ms.",
        "steps": [
            "Como os volumes são distintos (60% e 40%), aplicamos média ponderada.",
            "x̄_p = (0,60 · 20 + 0,40 · 50) / (0,60 + 0,40) = 12 + 20 = 32 ms."
        ],
        "optionExplanations": [
            "Incorreta: 35 ms é a média simples (20+50)/2 ignorando os pesos 60% e 40%.",
            "Correta: 0,6·20 + 0,4·50 = 32 ms.",
            "Incorreta: inverte ou subestima o peso de S2.",
            "Incorreta: 30 ms corresponde à diferença ou erro aritmético.",
            "Incorreta: 38 ms corresponderia a pesos invertidos (40% em 20 ms e 60% em 50 ms)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-12",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.6 Somatório e Média Aritmética",
        "level": "Intermediário",
        "title": "Propriedade do somatório dos desvios",
        "stem": "Em uma amostra de 6 leituras de temperatura de GPU, os cinco primeiros desvios em relação à média (x_i - x̄) foram: -3, -1, +2, +4 e -5. Qual é obrigatoriamente o sexto desvio (x_6 - x̄)?",
        "code": "",
        "options": [
            "0",
            "-3",
            "+3",
            "+5",
            "Impossível determinar sem conhecer x̄."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: como Σ(x_i - x̄) = 0 sempre, temos (-3 - 1 + 2 + 4 - 5) + d_6 = 0 => -3 + d_6 = 0 => d_6 = +3.",
        "steps": [
            "Pela propriedade fundamental da média aritmética, Σ(x_i - x̄) = 0.",
            "Soma dos 5 primeiros desvios: -3 - 1 + 2 + 4 - 5 = -3; logo o 6º desvio deve ser +3."
        ],
        "optionExplanations": [
            "Incorreta: 0 só ocorreria se os cinco primeiros desvios já somassem zero.",
            "Incorreta: -3 faria a soma total dos desvios ser -6.",
            "Correta: -3 + (+3) = 0 satisfaz a propriedade da média.",
            "Incorreta: +5 faria a soma ser +2.",
            "Incorreta: a soma nula dos desvios vale independentemente do valor de x̄."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-13",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.7 Mediana e Moda",
        "level": "Básico",
        "title": "Mediana e moda em conjunto não ordenado",
        "stem": "Os tempos (em segundos) de 6 execuções de um algoritmo de ordenação foram: [18, 12, 25, 14, 12, 21]. Qual é a mediana (Md) e a moda (Mo) dessa amostra?",
        "code": "",
        "options": [
            "Md = 19,5 s e Mo = 12 s",
            "Md = 16,0 s e Mo = 12 s",
            "Md = 17,0 s e Mo = 14 s",
            "Md = 16,0 s e amodal",
            "Md = 14,0 s e Mo = 12 s"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: ordenando temos [12, 12, 14, 18, 21, 25]; Md = (14 + 18)/2 = 16,0 s e Mo = 12 s.",
        "steps": [
            "Passo obrigatório: ordenar o rol -> [12, 12, 14, 18, 21, 25].",
            "Para n = 6 (par), Md = (3º + 4º)/2 = (14 + 18)/2 = 16,0 s; 12 repete 2 vezes -> Mo = 12 s."
        ],
        "optionExplanations": [
            "Incorreta: 19,5 é a média de (25+14)/2 sem ordenar os dados brutos!",
            "Correta: rol ordenado dá termos centrais 14 e 18 (média 16,0) e moda 12.",
            "Incorreta: 17,0 é a média aritmética (102/6), não a mediana.",
            "Incorreta: o valor 12 aparece duas vezes, portanto há moda.",
            "Incorreta: tomou apenas o 3º elemento (14) sem fazer a média com o 4º (18)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-14",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.7 Mediana e Moda",
        "level": "Avançado",
        "title": "Sensibilidade da média vs. invariância da mediana",
        "stem": "Em uma amostra ordenada de 9 observações, o maior elemento x_9 = 40 sofreu um erro de digitação e foi registrado como x_9 = 4000. Quais medidas de tendência central e dispersão permanecem INALTERADAS após esse erro?",
        "code": "",
        "options": [
            "Média aritmética e amplitude total.",
            "Mediana e desvio-padrão.",
            "Mediana e amplitude interquartílica (IQR).",
            "Apenas a média aritmética.",
            "Variância e coeficiente de variação."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: alterar apenas o último elemento x_9 não modifica a posição do 5º elemento (Mediana) nem de Q1 e Q3 (logo o IQR permanece igual).",
        "steps": [
            "Para n = 9, Mediana está na posição 5, Q1 entre posições 2-3 e Q3 entre posições 7-8 — nenhuma depende de x_9.",
            "Média, amplitude total (R = x_9 - x_1), variância e desvio-padrão crescem drasticamente com x_9 = 4000."
        ],
        "optionExplanations": [
            "Incorreta: tanto a média quanto a amplitude total são diretamente afetadas por x_9.",
            "Incorreta: o desvio-padrão dispara porque (4000 - x̄)² explode.",
            "Correta: mediana e IQR são estatísticas resistentes (robustas) a outliers extremos.",
            "Incorreta: a média muda em +(4000 - 40)/9 = +440.",
            "Incorreta: variância e CV dependem fortemente do valor extremo."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-15",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.8 Assimetria",
        "level": "Básico",
        "title": "Identificando assimetria pelas medidas-resumo",
        "stem": "O histograma de tempos de permanência de usuários em um aplicativo é unimodal e possui média x̄ = 18 min, mediana Md = 11 min e moda Mo = 7 min. Esse comportamento caracteriza uma distribuição:",
        "code": "",
        "options": [
            "Simétrica.",
            "Assimétrica negativa (à esquerda).",
            "Assimétrica positiva (à direita).",
            "Uniforme sem caudas.",
            "Bimodal centrada na média."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: Mo (7) < Md (11) < x̄ (18) mostra que valores altos na cauda direita puxaram a média acima da mediana (assimetria positiva).",
        "steps": [
            "Verifique a relação de ordem: Mo = 7 < Md = 11 < x̄ = 18.",
            "Média > Mediana indica cauda longa estendida para os valores positivos maiores (à direita)."
        ],
        "optionExplanations": [
            "Incorreta: em distribuições simétricas, média, mediana e moda são aproximadamente iguais.",
            "Incorreta: na assimetria à esquerda ocorre x̄ < Md < Mo.",
            "Correta: Mo < Md < x̄ é a assinatura clássica da assimetria positiva (à direita).",
            "Incorreta: o enunciado afirma explicitamente que é unimodal com x̄ > Md.",
            "Incorreta: distribuição bimodal possui dois picos, contradizendo o enunciado."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-16",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.8 Assimetria",
        "level": "Intermediário",
        "title": "Assimetria negativa em notas escolares",
        "stem": "Em uma turma de ADS com prova considerada fácil, a grande maioria dos estudantes tirou entre 8,5 e 9,5, porém 3 alunos tiraram notas entre 1,0 e 2,0. Qual relação de ordem é esperada para essa distribuição unimodal?",
        "code": "",
        "options": [
            "x̄ < Md < Mo (assimetria negativa / à esquerda).",
            "Mo < Md < x̄ (assimetria positiva / à direita).",
            "x̄ = Md = Mo (simétrica perfeita).",
            "Md < x̄ < Mo (simétrica positiva).",
            "A média fica sempre maior que a nota máxima da turma."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: as poucas notas baixas (1,0 a 2,0) formam uma cauda à esquerda que puxa a média para baixo: x̄ < Md < Mo.",
        "steps": [
            "O pico (moda) e a mediana ficam próximos da concentração alta (8,5–9,5).",
            "As notas muito baixas puxam a média para a esquerda, gerando assimetria negativa (x̄ < Md < Mo)."
        ],
        "optionExplanations": [
            "Correta: cauda longa para valores baixos caracteriza assimetria negativa (à esquerda).",
            "Incorreta: descreve assimetria positiva (cauda à direita).",
            "Incorreta: os 3 extremos inferiores quebram a simetria.",
            "Incorreta: em distribuições unimodais assimétricas, a mediana fica entre a moda e a média.",
            "Incorreta: a média nunca pode superar o valor máximo do conjunto."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-17",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.9 Amplitude Total e Desvio Médio",
        "level": "Básico",
        "title": "Cálculo da amplitude total e do desvio médio",
        "stem": "Para os dados [2, 4, 6, 8, 10], quais são respectivamente a amplitude total (R) e o desvio médio absoluto (DM)?",
        "code": "",
        "options": [
            "R = 8 e DM = 0",
            "R = 10 e DM = 2,4",
            "R = 8 e DM = 2,4",
            "R = 8 e DM = 3,16",
            "R = 6 e DM = 2,0"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: R = 10 - 2 = 8; x̄ = 6; desvios absolutos = [4, 2, 0, 2, 4] -> soma = 12 -> DM = 12/5 = 2,4.",
        "steps": [
            "Amplitude R = 10 - 2 = 8; média x̄ = 30 / 5 = 6.",
            "DM = (|2-6| + |4-6| + |6-6| + |8-6| + |10-6|) / 5 = (4+2+0+2+4)/5 = 12/5 = 2,4."
        ],
        "optionExplanations": [
            "Incorreta: DM = 0 só ocorreria se não se tomasse módulo dos desvios.",
            "Incorreta: R = 10 usou apenas o máximo sem subtrair x_min = 2.",
            "Correta: R = 8 e DM = 2,4.",
            "Incorreta: 3,16 (√10) é o desvio-padrão amostral, não o desvio médio absoluto.",
            "Incorreta: 6 é a média, não a amplitude."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-18",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.9 Amplitude Total e Desvio Médio",
        "level": "Intermediário",
        "title": "Limitação da amplitude total",
        "stem": "Por que a amplitude total R = x_max - x_min é considerada uma medida frágil para comparar a variabilidade de dois sistemas em produção?",
        "code": "",
        "options": [
            "Porque R sempre vale zero quando a amostra é grande.",
            "Porque R depende apenas dos dois valores extremos e ignora toda a concentração interna dos demais dados.",
            "Porque R só pode ser calculada para variáveis qualitativas ordinais.",
            "Porque R tem unidade elevada ao quadrado.",
            "Porque R é sempre menor que o desvio-padrão."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: R usa exclusivamente x_max e x_min, podendo ser idêntica para uma série estável com 1 pico e uma série totalmente dispersa.",
        "steps": [
            "Todos os n - 2 pontos intermediários são ignorados por R.",
            "Qualquer único outlier eleva R abruptamente sem refletir a dispersão típica."
        ],
        "optionExplanations": [
            "Incorreta: R nunca diminui ao adicionar mais observações; só pode manter-se ou crescer.",
            "Correta: dependência exclusiva dos dois extremos torna R cega à estrutura interna e vulnerável a outliers.",
            "Incorreta: R aplica-se a variáveis quantitativas.",
            "Incorreta: R conserva a unidade linear original dos dados.",
            "Incorreta: R é sempre maior ou igual ao desvio-padrão para n >= 2."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-19",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.10 Variância e Desvio-Padrão",
        "level": "Intermediário",
        "title": "Variância amostral s² vs. populacional σ²",
        "stem": "Considere a amostra [10, 12, 16, 18, 24] de tempos de consulta (em ms). Qual é a variância amostral s² e o desvio-padrão amostral s aproximado?",
        "code": "",
        "options": [
            "s² = 24,0 ms² e s ≈ 4,90 ms",
            "s² = 30,0 ms² e s ≈ 5,48 ms",
            "s² = 120,0 ms² e s ≈ 10,95 ms",
            "s² = 5,48 ms² e s = 30,0 ms",
            "s² = 20,0 ms² e s ≈ 4,47 ms"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: x̄ = 16; SQ = 36+16+0+4+64 = 120; dividindo por n-1 = 4 temos s² = 30,0 ms² e s = √30 ≈ 5,48 ms.",
        "steps": [
            "Média: (10 + 12 + 16 + 18 + 24)/5 = 80/5 = 16.",
            "SQ = (-6)² + (-4)² + 0² + 2² + 8² = 36 + 16 + 0 + 4 + 64 = 120.",
            "Amostral (n - 1 = 4): s² = 120 / 4 = 30,0 ms² e s = √30 ≈ 5,48 ms."
        ],
        "optionExplanations": [
            "Incorreta: 24,0 = 120/5 é a variância populacional σ², não a amostral s².",
            "Correta: usa correção de Bessel n-1 = 4 dando s² = 30 e s = √30 ≈ 5,48.",
            "Incorreta: 120 é a soma dos quadrados SQ antes de dividir por n-1.",
            "Incorreta: inverteu desvio-padrão com variância.",
            "Incorreta: erro aritmético na soma dos quadrados."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-20",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.10 Variância e Desvio-Padrão",
        "level": "Avançado",
        "title": "Por que dividir por n - 1 na variância amostral?",
        "stem": "Qual justificativa teórica explica o uso do denominador n - 1 (correção de Bessel) na fórmula da variância amostral s² em vez de n?",
        "code": "",
        "options": [
            "Para garantir que s² tenha a mesma unidade de medida dos dados originais.",
            "Porque o último elemento x_n da amostra é sempre descartado por ser outlier.",
            "Porque substituir μ pela média amostral x̄ consome 1 grau de liberdade, e dividir por n subestimaria sistematicamente σ².",
            "Para fazer s² ser sempre menor que σ² em amostras pequenas.",
            "Porque a soma dos desvios quadráticos só é positiva quando dividida por n - 1."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: como Σ(x_i - x̄) = 0, apenas n - 1 desvios são independentes; dividir por n - 1 torna E(s²) = σ² (estimador não-viesado).",
        "steps": [
            "A relação Σ(x_i - x̄) = 0 impõe 1 restrição linear sobre os n desvios, restando n - 1 graus de liberdade.",
            "Matematicamente, Σ(x_i - x̄)² <= Σ(x_i - μ)², logo dividir por n subestimaria σ² em média; n - 1 corrige esse viés."
        ],
        "optionExplanations": [
            "Incorreta: s² sempre tem unidade ao quadrado, independente do denominador.",
            "Incorreta: todos os n dados entram no somatório do numerador.",
            "Correta: explica exatamente graus de liberdade e não-viesamento de s².",
            "Incorreta: dividir por n - 1 torna s² MAIOR do que dividir por n.",
            "Incorreta: desvios ao quadrado já são não-negativos antes da divisão."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-21",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.11 CV e Escore Z",
        "level": "Intermediário",
        "title": "Comparando homogeneidade via Coeficiente de Variação",
        "stem": "O tempo de build da equipe Alfa tem x̄ = 100 s e s = 15 s. O da equipe Beta tem x̄ = 20 s e s = 5 s. Qual equipe apresenta maior dispersão RELATIVA e quais são os respectivos CVs?",
        "code": "",
        "options": [
            "Equipe Alfa (CV = 15% vs. Beta CV = 25%).",
            "Equipe Beta (CV = 25% vs. Alfa CV = 15%).",
            "Ambas têm exatamente a mesma dispersão relativa.",
            "Equipe Alfa (CV = 6,67% vs. Beta CV = 4,00%).",
            "Não é possível comparar porque os desvios-padrão são diferentes."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: CV_Alfa = 15/100 = 15% e CV_Beta = 5/20 = 25%; logo Beta tem maior variabilidade relativa.",
        "steps": [
            "CV_Alfa = (15 / 100) × 100% = 15%.",
            "CV_Beta = (5 / 20) × 100% = 25% -> 25% > 15%."
        ],
        "optionExplanations": [
            "Incorreta: calculou os CVs certos (15% e 25%), mas escolheu o menor em vez do maior.",
            "Correta: Beta tem CV = 25%, superando os 15% de Alfa.",
            "Incorreta: 15% != 25%.",
            "Incorreta: inverteu a razão calculando x̄ / s.",
            "Incorreta: o CV foi criado justamente para comparar distribuições com médias/desvios distintos."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-22",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.11 CV e Escore Z",
        "level": "Básico",
        "title": "Interpretação do escore padronizado Z",
        "stem": "Em um benchmark de compressão, o tempo médio foi μ = 80 ms com σ = 12 ms. Um algoritmo executou em x = 62 ms. Qual é o seu escore z e seu significado?",
        "code": "",
        "options": [
            "z = +1,50 (1,5 desvio-padrão acima da média).",
            "z = -1,50 (1,5 desvio-padrão abaixo da média).",
            "z = -18,0 (18 desvios abaixo da média).",
            "z = -0,75 (0,75 desvio abaixo da média).",
            "z = +0,67 (0,67 desvio acima da média)."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: z = (62 - 80) / 12 = -18 / 12 = -1,50; está 1,5σ abaixo da média.",
        "steps": [
            "z = (x - μ) / σ = (62 - 80) / 12 = -18 / 12 = -1,50.",
            "O sinal negativo indica que 62 ms está abaixo da média de 80 ms (mais rápido)."
        ],
        "optionExplanations": [
            "Incorreta: inverteu (80 - 62)/12 obtendo sinal positivo errado.",
            "Correta: -18/12 = -1,50 desvios-padrão abaixo da média.",
            "Incorreta: -18 é o desvio bruto em ms, sem dividir por σ = 12.",
            "Incorreta: erro na divisão de 18 por 12.",
            "Incorreta: dividiu 12 por 18 em vez de (62-80)/12."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-23",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.12 Quartis, Decis e Percentis",
        "level": "Intermediário",
        "title": "Interpolação de quartil/mediana em classes",
        "stem": "Uma tabela de frequências para n = 40 conexões agrupou a duração (em s) nas classes: [0, 10) com n_1 = 8; [10, 20) com n_2 = 12; [20, 30) com n_3 = 14; [30, 40) com n_4 = 6. Qual é o terceiro quartil Q3 aproximado por interpolação linear?",
        "code": "",
        "options": [
            "20,0 s",
            "25,0 s",
            "27,14 s",
            "30,0 s",
            "22,5 s"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: alvo Q3 = 0,75×40 = 30; N_ant até [10,20) é 20 e até [20,30) é 34 -> Q3 = 20 + ((30-20)/14)×10 = 20 + 7,14 = 27,14 s.",
        "steps": [
            "Posição de Q3: 0,75 × 40 = 30. Frequência acumulada: 8, 20, 34, 40.",
            "Classe de Q3 é [20, 30): L_i = 20, N_ant = 20, n_i = 14, Δ_i = 10 -> 20 + (10/14)×10 ≈ 27,14 s."
        ],
        "optionExplanations": [
            "Incorreta: 20 s marca o fim da segunda classe (que corresponde à mediana Q2 = 50%).",
            "Incorreta: 25 s é apenas o ponto médio da classe [20, 30), sem interpolar a posição 30.",
            "Correta: 20 + (10/14)×10 = 27,14 s.",
            "Incorreta: 30 s já acumula 34/40 = 85% dos dados.",
            "Incorreta: usou n_i = 40 ou erro de fração."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-24",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.12 Quartis, Decis e Percentis",
        "level": "Básico",
        "title": "Significado de percentis e amplitude interquartílica",
        "stem": "Em um painel de observabilidade, lê-se Q1 = 35 ms, Q2 = 52 ms, Q3 = 85 ms e P95 = 210 ms. Qual afirmação está CORRETA?",
        "code": "",
        "options": [
            "A amplitude interquartílica IQR é 50 ms e cerca de 50% das requisições ficam entre 35 ms e 85 ms.",
            "A média aritmética das latências é obrigatoriamente igual a 52 ms.",
            "95% das requisições tiveram exatamente 210 ms.",
            "25% das requisições demoraram mais de 85 ms e 25% menos de 52 ms.",
            "A amplitude total dos dados é igual a 85 - 35 = 50 ms."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: IQR = Q3 - Q1 = 85 - 35 = 50 ms, e o intervalo [Q1, Q3] concentra os 50% centrais das observações.",
        "steps": [
            "IQR = Q3 - Q1 = 85 - 35 = 50 ms.",
            "Abaixo de Q1 há ~25% e abaixo de Q3 há ~75%, restando 50% entre Q1 e Q3."
        ],
        "optionExplanations": [
            "Correta: define perfeitamente o IQR e a fração central de 50%.",
            "Incorreta: 52 ms é a mediana (Q2); com P95=210 a distribuição é assimétrica à direita, logo média > 52.",
            "Incorreta: P95 = 210 ms significa que até 95% foram <= 210 ms, não exatamente 210 ms.",
            "Incorreta: menos de 52 ms corresponde a 50% (Q2), não 25%.",
            "Incorreta: 85 - 35 é o IQR, não a amplitude total (max - min)."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-25",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.13 Boxplot e Regra 1.5*IQR",
        "level": "Intermediário",
        "title": "Detecção de outliers pela regra de Tukey",
        "stem": "Em uma análise de consumo de CPU (%), obteve-se Q1 = 24%, Q2 = 30% e Q3 = 36%. Pela regra de Tukey (1,5 × IQR), quais valores dentre os candidatos [5%, 10%, 50%, 56%] são classificados como outliers?",
        "code": "",
        "options": [
            "Apenas 56%.",
            "5% e 56%.",
            "10% e 50%.",
            "Todos os quatro valores.",
            "Nenhum deles é outlier."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: IQR = 36 - 24 = 12; LI = 24 - 18 = 6%; LS = 36 + 18 = 54%. Logo 5% (< 6%) e 56% (> 54%) são outliers.",
        "steps": [
            "IQR = 36 - 24 = 12% -> 1,5 × IQR = 18%.",
            "LI = 24 - 18 = 6% e LS = 36 + 18 = 54%. Valores fora de [6%, 54%] são 5% e 56%."
        ],
        "optionExplanations": [
            "Incorreta: esqueceu de checar a cerca inferior LI = 6% (5% < 6%).",
            "Correta: 5% < 6% (outlier inferior) e 56% > 54% (outlier superior); 10% e 50% estão dentro de [6%, 54%].",
            "Incorreta: 10% >= 6% e 50% <= 54%, portanto são valores normais.",
            "Incorreta: 10% e 50% pertencem ao intervalo aceito.",
            "Incorreta: 5% e 56% violam as cercas."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-26",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.13 Boxplot e Regra 1.5*IQR",
        "level": "Avançado",
        "title": "Extensão dos bigodes (whiskers) no boxplot",
        "stem": "Considere o rol de 9 medições: [12, 20, 20, 22, 24, 26, 28, 28, 52], cujos quartis são Q1 = 20, Q2 = 24 e Q3 = 28. Onde devem terminar exatamente os bigodes inferior e superior do boxplot de Tukey?",
        "code": "",
        "options": [
            "Em 8 e 40 (nas cercas LI e LS).",
            "Em 12 e 52 (nos extremos absolutos do rol).",
            "Em 12 e 28 (maior e menor valores reais dentro de [8, 40]).",
            "Em 20 e 28 (nas bordas da própria caixa).",
            "Em 8 e 52."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: IQR = 8 -> LI = 20 - 12 = 8 e LS = 28 + 12 = 40. Os extremos observados dentro de [8, 40] são 12 e 28 (52 é outlier).",
        "steps": [
            "Calcule LI = 20 - 1,5(8) = 8 e LS = 28 + 1,5(8) = 40.",
            "O menor dado >= 8 é 12 (bigode inferior); o maior dado <= 40 é 28 (bigode superior); 52 aparece como ponto isolado."
        ],
        "optionExplanations": [
            "Incorreta: bigodes nunca são desenhados nas cercas teóricas se não houver dado exatamente nelas.",
            "Incorreta: 52 > 40 é outlier e fica separado do bigode.",
            "Correta: bigodes vão exatamente até o menor (12) e o maior (28) valores reais dentro de [LI, LS].",
            "Incorreta: 20 e 28 são os limites da caixa; ainda há o dado 12 dentro de [8, 40].",
            "Incorreta: mistura cerca inferior teórica com outlier superior."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-27",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.14 Transformações Lineares Y = aX + b",
        "level": "Intermediário",
        "title": "Efeito de translação e escala sobre média e variância",
        "stem": "Uma variável X possui média x̄ = 10, variância s_X² = 9 e desvio-padrão s_X = 3. Definindo a variável transformada Y = -2X + 15, quais são respectivamente a média ȳ, a variância s_Y² e o desvio-padrão s_Y?",
        "code": "",
        "options": [
            "ȳ = -5, s_Y² = 36 e s_Y = 6",
            "ȳ = -5, s_Y² = -18 e s_Y = -6",
            "ȳ = -20, s_Y² = 51 e s_Y = 21",
            "ȳ = -5, s_Y² = 18 e s_Y = 6",
            "ȳ = 35, s_Y² = 36 e s_Y = 6"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: ȳ = -2(10) + 15 = -5; s_Y² = (-2)² · 9 = 36; s_Y = |-2| · 3 = 6.",
        "steps": [
            "Posição: ȳ = -2(10) + 15 = -20 + 15 = -5.",
            "Dispersão: constante +15 não altera dispersão; s_Y² = (-2)²·9 = 4·9 = 36 e s_Y = |-2|·3 = 6 (>= 0)."
        ],
        "optionExplanations": [
            "Correta: aplica a=-2 e b=15 corretamente em posição e usa a² e |a| na dispersão.",
            "Incorreta: variância e desvio-padrão jamais podem ser negativos.",
            "Incorreta: esqueceu +15 na média e somou +15 indevidamente na dispersão.",
            "Incorreta: usou |a|=2 na variância em vez de a² = 4.",
            "Incorreta: calculou +2(10)+15 na média ignorando o sinal negativo de a."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-28",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.14 Transformações Lineares Y = aX + b",
        "level": "Básico",
        "title": "Apenas translação aditiva Y = X + b",
        "stem": "Se todos os salários de uma startup (média 4.200 reais, desvio-padrão 900 reais) receberem um abono fixo idêntico de 500 reais, o que acontece com a nova média e o novo desvio-padrão?",
        "code": "",
        "options": [
            "Ambos aumentam em 500 reais (média 4.700 reais e s = 1.400 reais).",
            "A média sobe para 4.700 reais e o desvio-padrão permanece 900 reais.",
            "A média permanece 4.200 reais e o desvio-padrão sobe para 1.400 reais.",
            "A média sobe para 4.700 reais e o desvio-padrão cai para 400 reais.",
            "Ambos permanecem inalterados."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: somar uma constante b = 500 (com a = 1) desloca a média em +500, mas mantém as distâncias relativas intactas (s permanece 900 reais).",
        "steps": [
            "Y = 1·X + 500 -> ȳ = x̄ + 500 = 4.700.",
            "s_Y = |1| · s_X = 900 (variabilidade absoluta não muda com translação)."
        ],
        "optionExplanations": [
            "Incorreta: constante aditiva nunca se soma ao desvio-padrão.",
            "Correta: posição desloca +500 e dispersão fica invariante.",
            "Incorreta: inverteu qual medida sofre translação.",
            "Incorreta: subtrair 500 do desvio-padrão não faz sentido.",
            "Incorreta: a média aumenta exatamente na quantia do abono."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-29",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.15 Análise Exploratória em ADS",
        "level": "Intermediário",
        "title": "Diagnóstico de SLA em logs de API",
        "stem": "Em 1.000 requisições de um serviço web, obteve-se p50 (mediana) = 38 ms, média x̄ = 112 ms, IQR = 14 ms e s = 260 ms. Qual diagnóstico técnico explica melhor esses números?",
        "code": "",
        "options": [
            "A distribuição é perfeitamente simétrica com baixíssima variabilidade.",
            "Metade das requisições responde em até 38 ms, mas existe forte assimetria à direita causada por outliers extremos que inflam a média e o desvio-padrão.",
            "Todas as requisições ficaram entre 24 ms e 52 ms.",
            "Há erro na coleta porque o desvio-padrão nunca pode ser maior que a média.",
            "A média (112 ms) é a medida mais fiel da experiência típica do usuário comum."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: x̄ (112) >> Md (38) e s (260) >> IQR (14) revelam distribuição muito concentrada no núcleo (50% até 38 ms) com poucos picos extremos à direita.",
        "steps": [
            "Md = 38 ms e IQR = 14 ms mostram núcleo central rápido e estreito.",
            "Média muito acima da mediana e s = 260 >> IQR denunciam cauda longa / outliers positivos."
        ],
        "optionExplanations": [
            "Incorreta: x̄ = 112 >> Md = 38 prova assimetria positiva acentuada.",
            "Correta: lê corretamente o contraste entre medidas robustas (Md, IQR) e sensíveis (x̄, s).",
            "Incorreta: s = 260 ms e média 112 ms garantem valores bem acima de 52 ms.",
            "Incorreta: s > x̄ é perfeitamente possível em dados assimétricos positivos.",
            "Incorreta: sob forte assimetria positiva, a mediana (38 ms) representa melhor o caso típico."
        ],
        "solutionCode": ""
    },
    {
        "id": "pe-q1-30",
        "module": "pe-descritiva",
        "category": "pe-descritiva",
        "subtopic": "1.15 Análise Exploratória em ADS",
        "level": "Avançado",
        "title": "Postura correta diante de outliers em telemetria",
        "stem": "Ao rodar uma análise exploratória nos tempos de resposta de uma API de pagamentos, um cientista de dados detecta 4 registros acima da cerca superior de Tukey (3.200 ms vs. mediana de 45 ms). Qual procedimento é metodologicamente correto?",
        "code": "",
        "options": [
            "Excluir os 4 registros silenciosamente do banco antes de qualquer análise.",
            "Substituir os 4 valores pela média aritmética sem documentar.",
            "Investigar se os 4 registros são falhas de medição ou incidentes reais (ex.: timeout/deadlock) e reportar análises com e sem eles se necessário.",
            "Alterar a fórmula da cerca para Q3 + 10·IQR até que não sobre nenhum outlier.",
            "Trocar a variável de quantitativa contínua para qualitativa nominal."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: outliers devem ser investigados quanto à causa (erro de coleta vs. fenômeno real importante) e nunca apagados às cegas.",
        "steps": [
            "Em engenharia de software, um pico de 3.200 ms pode indicar deadlock, cold start ou gargalo real de banco.",
            "A boa prática de EDA exige investigar, documentar e comparar estatísticas robustas (mediana/IQR) antes de qualquer filtragem."
        ],
        "optionExplanations": [
            "Incorreta: apagar anomalias reais maquia problemas graves de produção.",
            "Incorreta: imputação silenciosa falsifica a variância real dos logs.",
            "Correta: investiga a origem técnica e preserva transparência metodológica.",
            "Incorreta: manipular o critério apenas para esconder outliers viola a análise.",
            "Incorreta: tempo de resposta continua sendo quantitativo contínuo."
        ],
        "solutionCode": ""
    }
]


CE_PE1 = [
    {
        "id": "pe-ce1-01",
        "category": "pe-descritiva",
        "subtopic": "1.1 População e Amostra",
        "statement": "O tamanho amostral elevado (ex.: n = 100.000 observações) garante por si só que a amostra é livre de viés de seleção e representa fielmente toda a população.",
        "answer": False,
        "steps": [
            "Viés de seleção decorre do método de coleta não representativo (ex.: amostrar apenas usuários de um turno ou plataforma).",
            "Uma amostra gigante e enviesada apenas estima com grande precisão o subgrupo errado."
        ],
        "keyPoint": "Tamanho (n) reduz variância amostral, mas não corrige viés de seleção."
    },
    {
        "id": "pe-ce1-02",
        "category": "pe-descritiva",
        "subtopic": "1.2 Classificação de Variáveis",
        "statement": "A variável 'nível de severidade de um log' com valores {INFO, WARN, ERROR, FATAL} classifica-se como qualitativa ordinal, pois possui categorias não numéricas com ordenação natural crescente.",
        "answer": True,
        "steps": [
            "Os rótulos expressam categorias qualitativas, não contagens ou medições.",
            "Existe hierarquia clara de gravidade (INFO < WARN < ERROR < FATAL), caracterizando escala ordinal."
        ],
        "keyPoint": "Qualitativa ordinal combina natureza categórica com ordenação natural."
    },
    {
        "id": "pe-ce1-03",
        "category": "pe-descritiva",
        "subtopic": "1.4 Histograma",
        "statement": "Quando um histograma é construído com classes de amplitudes diferentes, a altura de cada retângulo deve ser exatamente a frequência absoluta n_i para preservar a proporcionalidade das áreas.",
        "answer": False,
        "steps": [
            "Em um histograma, a área do retângulo (base × altura) representa a frequência da classe.",
            "Com larguras Δ_i desiguais, é obrigatório usar a densidade d_i = f_i / Δ_i na vertical para que Área_i = Δ_i · d_i = f_i."
        ],
        "keyPoint": "Em histogramas de larguras desiguais, eixo vertical = densidade de frequência (f_i / Δ_i)."
    },
    {
        "id": "pe-ce1-04",
        "category": "pe-descritiva",
        "subtopic": "1.5 Ramo-e-Folhas",
        "statement": "Ao contrário do histograma agrupado em classes, o diagrama de ramo-e-folhas permite visualizar a forma da distribuição preservando os valores numéricos individuais originais do rol.",
        "answer": True,
        "steps": [
            "No histograma, sabemos apenas quantos pontos caíram no intervalo [a, b).",
            "No ramo-e-folhas, cada observação contribui com uma folha explícita, permitindo reconstruir todo o conjunto de dados."
        ],
        "keyPoint": "Ramo-e-folhas exibe formato visual sem perda dos dados individuais."
    },
    {
        "id": "pe-ce1-05",
        "category": "pe-descritiva",
        "subtopic": "1.6 Média Aritmética",
        "statement": "Para qualquer conjunto finito de valores numéricos x_1, ..., x_n, a soma algébrica dos desvios em relação à média aritmética, Σ(x_i - x̄), é sempre igual a zero.",
        "answer": True,
        "steps": [
            "Expandindo o somatório: Σ(x_i - x̄) = Σ x_i - n·x̄.",
            "Como Σ x_i = n·x̄ por definição da média, a diferença resulta exatamente em 0."
        ],
        "keyPoint": "Desvios positivos e negativos em torno da média sempre se equilibram em zero."
    },
    {
        "id": "pe-ce1-06",
        "category": "pe-descritiva",
        "subtopic": "1.7 e 1.8 Mediana e Assimetria",
        "statement": "Em uma distribuição unimodal fortemente assimétrica à direita (positiva), espera-se que a média aritmética seja menor que a mediana (x̄ < Md).",
        "answer": False,
        "steps": [
            "Na assimetria à direita (positiva), a cauda longa estende-se para valores grandes.",
            "Valores extremos altos puxam a média para cima, resultando tipicamente em Mo < Md < x̄."
        ],
        "keyPoint": "Assimetria à direita (positiva) implica x̄ > Md; à esquerda (negativa) implica x̄ < Md."
    },
    {
        "id": "pe-ce1-07",
        "category": "pe-descritiva",
        "subtopic": "1.10 Variância e Desvio-Padrão",
        "statement": "Para um mesmo conjunto de dados com n >= 2 observações e variabilidade não nula, o desvio-padrão amostral (calculado com denominador n - 1) é estritamente maior que o desvio-padrão populacional (denominador n).",
        "answer": True,
        "steps": [
            "O numerador SQ = Σ(x_i - x̄)² > 0 é o mesmo em ambos.",
            "Como 0 < n - 1 < n, dividir SQ por um denominador menor produz s² > σ² e, portanto, s > σ."
        ],
        "keyPoint": "Mesmo numerador dividido por n - 1 gera sempre s > σ (quando SQ > 0)."
    },
    {
        "id": "pe-ce1-08",
        "category": "pe-descritiva",
        "subtopic": "1.11 Coeficiente de Variação",
        "statement": "O Coeficiente de Variação (CV = s / x̄) é uma medida adimensional, sendo adequado para comparar a dispersão relativa de variáveis com unidades ou ordens de grandeza distintas.",
        "answer": True,
        "steps": [
            "Tanto s quanto x̄ possuem a mesma unidade dos dados (ex.: ms ou MB), que se cancela na razão s / x̄.",
            "Por ser adimensional (ou percentual), permite comparar homogeneidade entre escalas diferentes (quando x̄ > 0)."
        ],
        "keyPoint": "CV é adimensional e compara dispersão relativa à média."
    },
    {
        "id": "pe-ce1-09",
        "category": "pe-descritiva",
        "subtopic": "1.13 Boxplot",
        "statement": "Na construção padrão de um boxplot de Tukey, o bigode superior sempre se estende até o valor numérico exato da cerca superior LS = Q3 + 1,5 · IQR, independentemente de existir ou não uma observação nesse valor.",
        "answer": False,
        "steps": [
            "As cercas LI e LS servem apenas como fronteiras de detecção de outliers.",
            "Os bigodes estendem-se exclusivamente até o menor e o maior valores REAIS observados dentro do intervalo [LI, LS]."
        ],
        "keyPoint": "Bigodes vão até observações reais adjacentes dentro das cercas, nunca às cercas teóricas."
    },
    {
        "id": "pe-ce1-10",
        "category": "pe-descritiva",
        "subtopic": "1.14 Transformações Lineares",
        "statement": "Se todas as observações de um conjunto X forem transformadas por Y = 3X - 10, então a nova variância satisfará Var(Y) = 9 · Var(X) e o novo desvio-padrão será s_Y = 3 · s_X.",
        "answer": True,
        "steps": [
            "A constante aditiva b = -10 desloca todos os valores juntos, sem alterar a dispersão.",
            "O fator multiplicativo a = 3 escala o desvio-padrão por |3| = 3 e a variância por 3² = 9."
        ],
        "keyPoint": "Em Y = aX + b: s_Y = |a|·s_X e Var(Y) = a²·Var(X); a translação b não afeta a dispersão."
    }
]


CLASSICAL_PE1 = [
    {
        "id": "pe-cl-1-1",
        "module": "pe-descritiva",
        "source": "Bussab & Morettin (6ª ed.) Cap. 2.2–2.3 & Cap. 3.3 — Histograma de Densidade e Quantis em Dados Agrupados",
        "title": "Tabela de Classes Desiguais, Densidade de Frequência e Mediana/Q3 Interpolados",
        "problem": (
            "Um monitor de rede registrou o tamanho (em KB) de n = 50 pacotes de resposta em um serviço web, agrupados em 4 classes de amplitudes desiguais: "
            "[0, 20) com 10 pacotes; [20, 40) com 20 pacotes; [40, 80) com 12 pacotes; e [80, 160) com 8 pacotes. "
            "Calcule: (a) a frequência relativa f_i e a densidade de frequência d_i de cada classe; (b) a mediana Md e o terceiro quartil Q3 por interpolação linear."
        ),
        "idea": (
            "Como as amplitudes Δ_i variam (20, 20, 40 e 80 KB), o histograma exige densidade d_i = f_i / Δ_i para que a área Δ_i · d_i iguale f_i. "
            "Para os quantis em dados agrupados, acumulamos as frequências até cruzar os alvos n·0,50 = 25 (para Md) e n·0,75 = 37,5 (para Q3) e aplicamos a fórmula de interpolação de Bussab & Morettin (Cap. 3.3)."
        ),
        "code": """Dados:
  n = 50 pacotes
  C1: [0, 20)   -> n_1 = 10, Δ_1 = 20 | N_1 = 10
  C2: [20, 40)  -> n_2 = 20, Δ_2 = 20 | N_2 = 30
  C3: [40, 80)  -> n_3 = 12, Δ_3 = 40 | N_3 = 42
  C4: [80, 160) -> n_4 = 8,  Δ_4 = 80 | N_4 = 50

(a) Frequência relativa (f_i = n_i / 50) e Densidade (d_i = f_i / Δ_i):
  C1: f_1 = 10/50 = 0,20 -> d_1 = 0,20 / 20 = 0,0100  (Área = 20 × 0,0100 = 0,20)
  C2: f_2 = 20/50 = 0,40 -> d_2 = 0,40 / 20 = 0,0200  (Área = 20 × 0,0200 = 0,40)
  C3: f_3 = 12/50 = 0,24 -> d_3 = 0,24 / 40 = 0,0060  (Área = 40 × 0,0060 = 0,24)
  C4: f_4 = 8/50  = 0,16 -> d_4 = 0,16 / 80 = 0,0020  (Área = 80 × 0,0020 = 0,16)
  Total das áreas = 0,20 + 0,40 + 0,24 + 0,16 = 1,00.

(b) Mediana (alvo = 0,50 × 50 = 25):
  N_1 = 10 < 25 <= N_2 = 30 -> Classe mediana = [20, 40)
  Md = 20 + ((25 - 10) / 20) × 20 = 20 + 15 = 35,0 KB

(c) Terceiro Quartil Q3 (alvo = 0,75 × 50 = 37,5):
  N_2 = 30 < 37,5 <= N_3 = 42 -> Classe de Q3 = [40, 80)
  Q3 = 40 + ((37,5 - 30) / 12) × 40 = 40 + (7,5 / 12) × 40 = 40 + 25 = 65,0 KB""",
        "trace": (
            "Verificação passo a passo:\n"
            "• Soma de n_i = 10 + 20 + 12 + 8 = 50 (100% dos pacotes).\n"
            "• Altura máxima do histograma ocorre em [20, 40) com d_2 = 0,0200; embora C3 tenha mais pacotes que C4 (12 vs 8), d_3 = 0,0060 é 3× maior que d_4 = 0,0020.\n"
            "• Mediana = 35,0 KB (50% dos pacotes têm até 35 KB); Q3 = 65,0 KB (75% têm até 65 KB)."
        )
    },
    {
        "id": "pe-cl-1-2",
        "module": "pe-descritiva",
        "source": "Bussab & Morettin (6ª ed.) Cap. 3.1–3.4 & 3.6 — Auditoria Descritiva Completa e Transformação de Escala",
        "title": "Comparação Clássica vs. Robusta, Boxplot de Tukey e Conversão de Unidade em API",
        "problem": (
            "Considere os tempos de execução (em segundos) de uma consulta SQL em n = 9 testes: "
            "X = [0,18; 0,24; 0,24; 0,26; 0,28; 0,30; 0,32; 0,32; 0,60]. "
            "(a) Calcule média x̄, mediana Md, Q1, Q3, IQR, cercas de Tukey (LI, LS) e identifique outliers; "
            "(b) Converta os indicadores para milissegundos somando 20 ms de latência fixa de rede via Y = 1000·X + 20, obtendo ȳ, Md_Y, IQR_Y e LS_Y."
        ),
        "idea": (
            "Com n = 9 já em rol e repetição nos índices 1–2 (0,24) e 6–7 (0,32), todas as definições usuais de quartis coincidem em Q1 = 0,24, Q2 = 0,28 e Q3 = 0,32. "
            "Em seguida, aplicamos diretamente as propriedades lineares de Y = aX + b: posição multiplica por 1000 e soma 20; dispersão (IQR) apenas multiplica por |1000|."
        ),
        "code": """(a) Análise na variável original X (em segundos, n = 9):
  Soma Σ x_i = 0,18 + 0,24 + 0,24 + 0,26 + 0,28 + 0,30 + 0,32 + 0,32 + 0,60 = 2,74 s
  Média:   x̄ = 2,74 / 9 ≈ 0,3044 s
  Quartis: Q1 = 0,24 s | Md = Q2 = 0,28 s | Q3 = 0,32 s
  IQR = 0,32 - 0,24 = 0,08 s
  Cercas de Tukey:
    LI = 0,24 - 1,5 × 0,08 = 0,24 - 0,12 = 0,12 s
    LS = 0,32 + 1,5 × 0,08 = 0,32 + 0,12 = 0,44 s
  Outliers: 0,60 > 0,44 -> 1 outlier superior (0,60 s); bigodes reais em [0,18; 0,32].

(b) Transformação linear Y = 1000·X + 20 (em milissegundos):
  Posição (usa a=1000 e b=+20):
    ȳ    = 1000 · (2,74 / 9) + 20 ≈ 304,44 + 20 = 324,44 ms
    Md_Y = 1000 · 0,28 + 20 = 300 ms
    Q1_Y = 1000 · 0,24 + 20 = 260 ms | Q3_Y = 1000 · 0,32 + 20 = 340 ms
  Dispersão (usa apenas |a|=1000, ignora b=+20):
    IQR_Y = 1000 · 0,08 = 80 ms  (conferência: 340 - 260 = 80 ms!)
  Cerca superior transformada:
    LS_Y = 340 + 1,5 · 80 = 460 ms  (= 1000 · 0,44 + 20 = 460 ms!)
    O outlier 0,60 s vira 1000(0,60) + 20 = 620 ms (> 460 ms).""",
        "trace": (
            "Verificação passo a passo:\n"
            "• Na escala original, x̄ (0,3044 s) > Md (0,28 s) por influência do outlier 0,60 s.\n"
            "• A transformação linear preserva exatamente o status de outlier: (0,60 > 0,44) <=> (620 > 460).\n"
            "• Confira que IQR_Y = 80 ms não recebeu +20 ms, pois a translação desloca Q1_Y e Q3_Y juntos."
        )
    }
]


SIMULADO_PE1 = {
    "id": "pe-sim-1",
    "title": "Simulado Oficial PE 01 — Análise Exploratória e Medidas Descritivas",
    "subtitle": "População/amostra, variáveis, tabelas de frequência, histogramas com densidade, média/mediana/moda, assimetria, variância (N vs n-1), CV, escore z, quartis, boxplot (1,5·IQR) e transformações lineares.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "pe-s1-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "População, amostra, parâmetro e estatística",
            "prompt": "<p>Um portal de ensino possui <strong>40.000 estudantes</strong> ativos (<em>N</em>). Para avaliar o tempo médio gasto na resolução de exercícios, extrai-se uma amostra aleatória de <strong>500 estudantes</strong> (<em>n</em>), obtendo média amostral <code>x̄ = 18,4 min</code>. Assinale a alternativa CORRETA:</p>",
            "code": "",
            "options": [
                "O valor 18,4 min é um parâmetro populacional fixo e exato dos 40.000 alunos.",
                "A coleta realizada caracteriza um censo escolar.",
                "O valor 18,4 min é uma estatística amostral usada para inferir o parâmetro desconhecido μ da população.",
                "Os 500 estudantes formam a população e os 40.000 formam a amostra.",
                "Não é possível fazer inferência quando n < 10% de N."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: 18,4 min veio dos 500 alunos da amostra, sendo uma estatística (não parâmetro).",
                "Incorreta: censo exigiria medir todos os 40.000 estudantes.",
                "Correta! x̄ é estatística calculada na amostra (n = 500) para estimar o parâmetro populacional μ.",
                "Incorreta: inverte os conceitos de população e amostra.",
                "Incorreta: inferência funciona mesmo para frações amostrais pequenas desde que a amostra seja aleatória e representativa."
            ]
        },
        {
            "id": "pe-s1-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Classificação de variáveis em sistemas",
            "prompt": "<p>Em um registro de monitoramento de servidores constam os campos: <code>datacenter</code> ('Manaus', 'São Paulo'), <code>risco</code> ('Baixo', 'Médio', 'Alto'), <code>erros_500</code> (quantidade inteira) e <code>uso_disco_gb</code> (GB reais). Eles são classificados, respectivamente, como:</p>",
            "code": "",
            "options": [
                "Qualitativa nominal, qualitativa ordinal, quantitativa discreta, quantitativa contínua.",
                "Qualitativa ordinal, qualitativa nominal, quantitativa discreta, quantitativa contínua.",
                "Qualitativa nominal, qualitativa ordinal, quantitativa contínua, quantitativa contínua.",
                "Quantitativa discreta, qualitativa ordinal, quantitativa discreta, quantitativa discreta.",
                "Qualitativa nominal, quantitativa discreta, quantitativa discreta, quantitativa contínua."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Cidade é nominal, nível de risco é ordinal, contagem de erros é discreta e uso de disco é contínuo.",
                "Incorreta: inverte nominal e ordinal nos dois primeiros campos.",
                "Incorreta: contagem de erros 500 assume valores inteiros isolados (discreta).",
                "Incorreta: datacenter não é quantitativa e uso_disco_gb não é discreta.",
                "Incorreta: 'risco' é categoria ordenada (qualitativa ordinal), não contagem."
            ]
        },
        {
            "id": "pe-s1-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Frequência relativa e acumulada",
            "prompt": "<p>Em <code>n = 40</code> builds de CI/CD, o número de testes falhos por execução foi: <code>0</code> (22 vezes), <code>1</code> (10 vezes), <code>2</code> (6 vezes) e <code>3</code> (2 vezes). Qual é a frequência relativa de <code>2</code> e a frequência acumulada percentual até <code>1</code>, respectivamente?</p>",
            "code": "",
            "options": [
                "0,15 e 55%",
                "0,15 e 80%",
                "0,25 e 80%",
                "0,15 e 25%",
                "0,20 e 80%"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: 55% é a acumulada até 0 (22/40), faltando somar os 10 casos de 1.",
                "Correta! f(2) = 6/40 = 0,15 e F_acum(1) = (22+10)/40 = 32/40 = 80%.",
                "Incorreta: 0,25 é a frequência de 1 (10/40), não de 2.",
                "Incorreta: 25% é apenas a frequência simples do valor 1.",
                "Incorreta: 6/40 vale 0,15 (15%), não 0,20."
            ]
        },
        {
            "id": "pe-s1-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Histograma com amplitudes desiguais",
            "prompt": "<p>Em um histograma de <code>n = 100</code> medições, a classe <code>[10, 30)</code> tem <code>30</code> elementos e a classe <code>[30, 80)</code> tem <code>25</code> elementos. Qual razão correta deve orientar a altura da primeira barra em relação à segunda (usando densidade de frequência)?</p>",
            "code": "",
            "options": [
                "d_1 = 0,30 e d_2 = 0,25",
                "d_1 = 30 e d_2 = 25",
                "d_1 = 0,015 e d_2 = 0,005 (primeira barra tem o triplo da altura da segunda)",
                "d_1 = 0,015 e d_2 = 0,0125",
                "d_1 = 0,030 e d_2 = 0,005"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: 0,30 e 0,25 são as frequências relativas sem dividir pelas amplitudes (20 e 50).",
                "Incorreta: usar contagens brutas distorce as áreas em amplitudes desiguais.",
                "Correta! d_1 = (30/100)/20 = 0,30/20 = 0,015 e d_2 = (25/100)/50 = 0,25/50 = 0,005 (triplo).",
                "Incorreta: dividiu 0,25 por 20 em vez de 50.",
                "Incorreta: dividiu 0,30 por 10 em vez de 20."
            ]
        },
        {
            "id": "pe-s1-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Ramo-e-folhas e escolha gráfica",
            "prompt": "<p>Observe o diagrama de ramo-e-folhas (chave <code>1|4 = 14</code>):<br><code>1 | 2 5 8</code><br><code>2 | 0 3 3 7</code><br><code>3 | 1 4</code><br>Qual alternativa traz a <strong>mediana</strong> e a <strong>moda</strong> corretas desse conjunto?</p>",
            "code": "",
            "options": [
                "Mediana = 23 e Moda = 23",
                "Mediana = 20 e Moda = 23",
                "Mediana = 23 e Amodal",
                "Mediana = 21,5 e Moda = 3",
                "Mediana = 24 e Moda = 23"
            ],
            "correct": 0,
            "explanations": [
                "Correta! Rol = [12, 15, 18, 20, 23, 23, 27, 31, 34] (n=9); 5º termo = 23 (Mediana) e 23 aparece 2 vezes (Moda).",
                "Incorreta: 20 é o 4º termo; para n = 9 a mediana está na posição (9+1)/2 = 5.",
                "Incorreta: o valor 23 repete-se duas vezes no ramo 2.",
                "Incorreta: 3 é apenas a folha isolada sem o ramo 2.",
                "Incorreta: o 5º termo ordenado é 23, não 24."
            ]
        },
        {
            "id": "pe-s1-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Média ponderada e propriedade dos desvios",
            "prompt": "<p>Uma turma de <code>30</code> alunos da manhã obteve média <code>7,0</code> e uma turma de <code>20</code> alunos da noite obteve média <code>8,5</code> na mesma prova. Qual é a média aritmética global considerando todos os <code>50</code> alunos?</p>",
            "code": "",
            "options": [
                "7,75",
                "7,60",
                "7,80",
                "7,50",
                "7,90"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: 7,75 é a média simples (7,0+8,5)/2 ignorando os tamanhos 30 e 20.",
                "Correta! (30·7,0 + 20·8,5) / 50 = (210 + 170) / 50 = 380 / 50 = 7,60.",
                "Incorreta: erro na soma ponderada.",
                "Incorreta: subestimou a contribuição da turma da noite.",
                "Incorreta: 7,90 ocorreria se a turma da noite tivesse 30 alunos e a da manhã 20."
            ]
        },
        {
            "id": "pe-s1-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Assimetria e relação média × mediana × moda",
            "prompt": "<p>Ao analisar o tempo de sessão de clientes em uma plataforma de streaming, encontrou-se uma distribuição unimodal com <strong>cauda longa para valores elevados</strong> (poucos usuários assistem por várias horas seguidas). Qual ordenação deve ocorrer?</p>",
            "code": "",
            "options": [
                "x̄ < Md < Mo (assimetria negativa)",
                "x̄ ≈ Md ≈ Mo (simétrica)",
                "Mo < Md < x̄ (assimetria positiva / à direita)",
                "Md < Mo < x̄",
                "Mo < x̄ < Md"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: cauda longa para valores elevados é à direita (positiva), não negativa.",
                "Incorreta: a cauda longa quebra a simetria elevando a média.",
                "Correta! Valores altos puxam a média à direita da mediana, mantendo Mo < Md < x̄.",
                "Incorreta: em distribuições unimodais assimétricas, a mediana situa-se entre a moda e a média.",
                "Incorreta: a média sofre maior deslocamento rumo à cauda que a mediana."
            ]
        },
        {
            "id": "pe-s1-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Amplitude total, desvio médio e variância",
            "prompt": "<p>Sobre as medidas de dispersão aplicadas a um conjunto numérico com variabilidade não nula, assinale a alternativa CORRETA:</p>",
            "code": "",
            "options": [
                "O desvio-padrão populacional σ pode ser negativo se todos os dados forem negativos.",
                "A variância amostral s² divide a soma dos quadrados por n - 1 para evitar subestimar σ².",
                "O desvio médio absoluto DM ignora todos os valores intermediários e depende só de max e min.",
                "A soma Σ(x_i - x̄)² é sempre igual a zero.",
                "A amplitude total R é imune à presença de outliers."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: σ >= 0 sempre, pois vem da raiz quadrada de soma de quadrados.",
                "Correta! A correção de Bessel (n - 1) compensa a perda de 1 grau de liberdade ao estimar μ por x̄.",
                "Incorreta: essa descrição refere-se à amplitude total R, não ao DM (que usa todos os n pontos).",
                "Incorreta: quem soma zero é Σ(x_i - x̄) sem elevar ao quadrado.",
                "Incorreta: R = x_max - x_min é a medida mais vulnerável possível a outliers."
            ]
        },
        {
            "id": "pe-s1-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Coeficiente de Variação e Escore Z",
            "prompt": "<p>Em um módulo de teste, a nota teve média <code>μ = 6,0</code> e desvio-padrão <code>σ = 1,2</code>. Qual foi a nota <code>x</code> de um estudante que obteve escore padronizado <code>z = +2,5</code> e qual é o <code>CV</code> dessa turma?</p>",
            "code": "",
            "options": [
                "x = 9,0 e CV = 20%",
                "x = 8,5 e CV = 20%",
                "x = 9,0 e CV = 50%",
                "x = 3,0 e CV = 20%",
                "x = 9,0 e CV = 12%"
            ],
            "correct": 0,
            "explanations": [
                "Correta! x = μ + z·σ = 6,0 + 2,5·1,2 = 9,0 e CV = (1,2 / 6,0)·100% = 20%.",
                "Incorreta: somou 2,5 direto a 6,0 sem multiplicar por σ = 1,2.",
                "Incorreta: CV = 1,2 / 6,0 = 0,20 (20%), não 50%.",
                "Incorreta: 3,0 corresponderia a z = -2,5.",
                "Incorreta: 12% usou apenas 1,2 × 10 sem dividir por 6,0."
            ]
        },
        {
            "id": "pe-s1-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Transformação linear Y = aX + b",
            "prompt": "<p>Uma métrica <code>X</code> tem média <code>x̄ = 50</code>, mediana <code>Md_X = 46</code> e desvio-padrão <code>s_X = 8</code>. Aplicando a transformação <code>Y = 0,5·X + 10</code>, quais são os novos valores de <code>ȳ</code>, <code>Md_Y</code> e <code>s_Y</code>?</p>",
            "code": "",
            "options": [
                "ȳ = 35, Md_Y = 33, s_Y = 14",
                "ȳ = 35, Md_Y = 33, s_Y = 4",
                "ȳ = 25, Md_Y = 23, s_Y = 4",
                "ȳ = 35, Md_Y = 23, s_Y = 8",
                "ȳ = 35, Md_Y = 33, s_Y = 2"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: somou +10 ao desvio-padrão (0,5·8 + 10 = 14), mas +10 não afeta dispersão.",
                "Correta! ȳ = 0,5(50)+10 = 35; Md_Y = 0,5(46)+10 = 33; s_Y = |0,5|·8 = 4.",
                "Incorreta: esqueceu de somar +10 na média e na mediana.",
                "Incorreta: manteve s_Y = 8 sem multiplicar por |0,5|.",
                "Incorreta: usou 0,5² = 0,25 no desvio-padrão (8·0,25=2), mas a² aplica-se à variância, não ao desvio-padrão."
            ]
        },
        {
            "id": "pe-s1-q11",
            "part": 2,
            "type": "calc",
            "points": 1.25,
            "title": "Cálculo Numérico: Coeficiente de Variação Amostral (CV)",
            "prompt": "<p>Cinco execuções consecutivas de uma query analítica registraram os seguintes tempos (em segundos): <code>[13, 17, 21, 24, 25]</code>. Calcule a média <code>x̄</code>, o desvio-padrão <strong>amostral</strong> <code>s</code> (com denominador <code>n - 1</code>) e informe o <strong>Coeficiente de Variação (CV) em porcentagem</strong> (digite apenas o valor numérico, ex.: <code>18.5</code> para 18,5%).</p>",
            "numericAnswer": 25.0,
            "tolerance": 0.05,
            "solutionNote": "x̄ = (13+17+21+24+25)/5 = 100/5 = 20 s. Desvios: [-7, -3, 1, 4, 5]. SQ = 49+9+1+16+25 = 100. Variância amostral s² = 100/(5-1) = 25 s² -> s = 5,0 s. CV = (5,0 / 20) × 100 = 25,0%."
        },
        {
            "id": "pe-s1-q12",
            "part": 2,
            "type": "calc",
            "points": 1.25,
            "title": "Cálculo Numérico: Mediana em Tabela de Classes",
            "prompt": "<p>Uma coleta de <code>n = 40</code> requisições HTTP apresentou a distribuição de latências (em ms) agrupada nas seguintes classes: <code>[0, 20)</code> com <code>n_1 = 6</code>; <code>[20, 40)</code> com <code>n_2 = 10</code>; <code>[40, 60)</code> com <code>n_3 = 16</code>; <code>[60, 80)</code> com <code>n_4 = 8</code>. Calcule a <strong>mediana (Md)</strong> em milissegundos usando interpolação linear em classes.</p>",
            "numericAnswer": 45.0,
            "tolerance": 0.05,
            "solutionNote": "Alvo = 0,50 × 40 = 20. Frequência acumulada: 6, 16, 32, 40. A classe mediana é [40, 60) (L_i = 40, N_ant = 16, n_i = 16, Δ_i = 20). Logo Md = 40 + ((20 - 16) / 16) × 20 = 40 + 0,25 × 20 = 45,0 ms."
        },
        {
            "id": "pe-s1-q13",
            "part": 2,
            "type": "trace",
            "points": 1.25,
            "title": "Rastreamento Analítico: Boxplot, Cercas de Tukey e Outliers",
            "prompt": "<p>Considere o rol ordenado de <code>n = 9</code> latências (em ms) de um endpoint de autenticação:<br><code>X = [18, 24, 24, 26, 28, 30, 32, 32, 60]</code><br>Acompanhe a resolução estruturada abaixo e responda às duas partes.</p>",
            "code": (
                "Rol (n = 9): [18, 24, 24, 26, 28, 30, 32, 32, 60]\n"
                "Passo 1: Q1 = 24 ms | Q2 (Mediana) = 28 ms | Q3 = 32 ms\n"
                "Passo 2: IQR = Q3 - Q1 = 32 - 24 = 8 ms\n"
                "Passo 3: LI = Q1 - 1,5 * IQR | LS = Q3 + 1,5 * IQR\n"
                "Passo 4: Verificar pontos fora de [LI, LS] e definir bigodes"
            ),
            "partAPrompt": "Parte A (0,75 pt): Informe exatamente o limite superior de Tukey (LS) e a quantidade de outliers no formato `LS=<valor> | outliers=<qtd>`.",
            "partAPoints": 0.75,
            "expectedOutput": "LS=44 | outliers=1",
            "partBPrompt": "Parte B (0,50 pt): Explique por que o valor 60 é classificado como outlier, onde termina o bigode superior real do boxplot e por que a mediana (28 ms) representa melhor o sistema que a média.",
            "partBPoints": 0.5,
            "partBKeywords": ["iqr", "44", "32", "mediana", "outlier", "bigode"],
            "partBModel": "Como IQR = 32 - 24 = 8, a cerca superior de Tukey vale LS = 32 + 1,5·8 = 44 ms. O valor 60 > 44 ultrapassa LS, sendo o único outlier (LI = 24 - 12 = 12, e 18 >= 12). O bigode superior do boxplot termina em 32 ms (maior dado real dentro de [12, 44]), e a mediana (28 ms) é imune ao pico de 60 ms que eleva a média para 30,44 ms.",
            "traceSteps": [
                "Identificação dos quartis para n=9: Q1 = 24, Q2 = 28 e Q3 = 32.",
                "Amplitude interquartílica: IQR = 32 - 24 = 8 ms -> margem de Tukey = 1,5 × 8 = 12 ms.",
                "Cercas: LI = 24 - 12 = 12 ms e LS = 32 + 12 = 44 ms.",
                "Classificação: 18 >= 12 (sem outlier inferior); 60 > 44 (1 outlier superior) e bigode superior em 32."
            ]
        },
        {
            "id": "pe-s1-q14",
            "part": 2,
            "type": "interpret",
            "points": 1.25,
            "title": "Interpretação: Transformação Linear Y = 1000X + 100 e Assimetria",
            "prompt": "<p>Uma equipe mediu o tempo de processamento <code>X</code> (em segundos) de um microsserviço e obteve média <code>x̄ = 1,2 s</code>, mediana <code>Md_X = 0,8 s</code> e desvio-padrão <code>s_X = 0,5 s</code>. Para converter os tempos para milissegundos e somar um custo fixo de rede de <code>100 ms</code>, define-se <code>Y = 1000·X + 100</code>.</p>",
            "partAPrompt": "Parte A (0,50 pt): Calcule os novos valores de média (ȳ), mediana (Md_Y) e desvio-padrão (s_Y) em ms e classifique a assimetria da distribuição.",
            "partAKeywords": ["1300", "900", "500", "direita", "positiva"],
            "partAModel": "ȳ = 1000(1,2) + 100 = 1300 ms; Md_Y = 1000(0,8) + 100 = 900 ms; s_Y = |1000|·0,5 = 500 ms. Como ȳ (1300) > Md_Y (900), a distribuição apresenta assimetria positiva (à direita).",
            "partBPrompt": "Parte B (0,75 pt): Explique conceitualmente por que o termo +100 ms altera a média e a mediana mas NÃO altera s_Y, e justifique por que reportar apenas a média (1300 ms) pode mascarar o comportamento típico do serviço.",
            "partBKeywords": ["constante", "desloca", "dispersao", "escala", "mediana", "extremos"],
            "partBModel": "Somar a constante aditiva b = +100 desloca igualmente todas as observações em +100 ms, aumentando média e mediana na mesma quantia, porém mantendo inalteradas as distâncias entre os pontos — por isso s_Y depende apenas do fator de escala |a| = 1000 (500 ms). Além disso, devido à assimetria positiva (cauda longa à direita), valores altos raros puxam a média para 1300 ms bem acima da mediana de 900 ms; assim, reportar apenas a média superestima a experiência típica da maioria dos usuários.",
            "solutionNote": "ȳ = 1300 ms, Md_Y = 900 ms, s_Y = 500 ms; assimetria positiva (à direita); constante aditiva não afeta medidas de dispersão."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo pe-descritiva."""
    return {
        "topics": TOPICS_PE1,
        "mcqs": MCQS_PE1,
        "certo_errado": CE_PE1,
        "classical": CLASSICAL_PE1,
        "simulado": SIMULADO_PE1,
    }
