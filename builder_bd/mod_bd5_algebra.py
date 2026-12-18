# -*- coding: utf-8 -*-
"""Módulo 5 de Banco de Dados II (MPIBD) — Álgebra Relacional e Otimização Heurística."""
from __future__ import annotations

TOPICS_BD5 = [
    {
        'id': 'bd-5-1',
        'num': '5.1',
        'title': 'Fundamentos da Álgebra Relacional (Linguagem Procedural e Fechamento)',
        'pdfRef': 'Elmasri Cap. 6 (Intro, pp. 115-116); Machado Cap. 13 (pp. 243-244)',
        'summary': 'Compreenda a Álgebra Relacional como linguagem formal e procedural de consultas sobre o Modelo Relacional, baseada na propriedade de fechamento: toda operação recebe relações e devolve uma nova relação.',
        'conceptHtml': '<p>A <strong>Álgebra Relacional</strong> (proposta por Edgar F. Codd) é o conjunto básico de operações formais do modelo relacional. Diferentemente do Cálculo Relacional e da SQL (que são linguagens <em>declarativas</em> — dizem <em>o que</em> se deseja obter), a Álgebra Relacional é uma linguagem <strong>procedural</strong>: uma consulta é expressa como uma sequência ordenada de operações que descrevem <em>como</em> construir o resultado passo a passo.</p><p><strong>Propriedade fundamental de fechamento (<em>closure</em>):</strong> Toda operação da álgebra relacional recebe uma (operação unária) ou duas (operação binária) relações como entrada e produz obrigatoriamente uma <strong>nova relação</strong> como saída. Como a saída é também uma relação (conjunto matemático de tuplas distintas), ela pode servir imediatamente de entrada para outra operação, permitindo compor expressões aninhadas e árvores de consulta.</p><ul><li><strong>Operações Unárias (1 relação):</strong> Seleção (<code>σ</code>), Projeção (<code>π</code>) e Renomeação (<code>ρ</code>).</li><li><strong>Operações Binárias de Conjunto (2 relações compatíveis):</strong> União (<code>∪</code>), Interseção (<code>∩</code>) e Diferença (<code>−</code>).</li><li><strong>Operações Binárias Relacionais:</strong> Produto Cartesiano (<code>×</code>), Junções (<code>⋈</code>, <code>*</code>, externas) e Divisão (<code>÷</code>).</li><li><strong>Conjunto Completo Mínimo:</strong> <code>{σ, π, ∪, −, ×}</code> (ou com <code>ρ</code>) é funcionalmente completo: todas as demais operações algébricas (<code>∩</code>, <code>⋈</code>, <code>÷</code>) podem ser derivadas a partir dessas cinco operações primitivas.</li></ul>',
        'language': 'sql',
        'code': '-- Expressao em Algebra Relacional (procedural + fechamento):\n-- R1 <- sigma[Dno = 5](FUNCIONARIO)\n-- R2 <- pi[Pnome, Salario](R1)\n-- Composicao unica: pi[Pnome, Salario](sigma[Dno = 5](FUNCIONARIO))\n\n-- Equivalente declarativo em SQL:\nSELECT DISTINCT Pnome, Salario\nFROM FUNCIONARIO\nWHERE Dno = 5;',
        'logicSteps': [
            'Identifique as relações de entrada necessárias para a consulta e a ordem procedural de transformação.',
            'Aplique a primeira operação (por exemplo, σ_Dno=5 sobre FUNCIONARIO), gerando uma relação intermediária R1.',
            'Graças ao fechamento relacional, passe R1 diretamente para a próxima operação (π_Pnome,Salario), formando a relação final sem alterar a tabela armazenada.'
        ],
        'pitfall': 'Confundir Álgebra Relacional com SQL no tratamento de duplicatas e ordem: na Álgebra Relacional pura, toda relação é um <strong>conjunto</strong> sem tuplas duplicadas e sem ordenação garantida das linhas; já em SQL, tabelas e resultados de <code>SELECT</code> são <em>multiconjuntos</em> (bags) e exigem <code>DISTINCT</code> para eliminar duplicatas.',
        'memoryDiagram': {
            'caption': 'Fechamento relacional: cada operador consome relação(ões) e entrega outra relação para o estágio seguinte.',
            'cells': [
                {
                    'idx': 0,
                    'addr': 'Entrada',
                    'val': 'FUNCIONARIO (8 tuplas)',
                    'tag': 'Relação Base R'
                },
                {
                    'idx': 1,
                    'addr': 'Op 1 (σ)',
                    'val': 'R1 (4 tuplas)',
                    'tag': 'Saída intermediária é Relação'
                },
                {
                    'idx': 2,
                    'addr': 'Op 2 (π)',
                    'val': 'R2 (4 tuplas, 2 cols)',
                    'tag': 'Relação Final'
                },
                {
                    'idx': 3,
                    'addr': 'Base',
                    'val': 'Imutável',
                    'tag': 'Consultas não alteram R'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-1',
                'tabLabel': 'Fechamento Algébrico',
                'badge': 'Pipeline • 3 estágios',
                'title': 'Encadeamento por Fechamento Relacional',
                'desc': 'Acompanhe como R1 e R2 são geradas como relações válidas sem modificar a tabela original FUNCIONARIO.',
                'kind': '1d',
                'codeLines': [
                    'R0 = FUNCIONARIO  -- 4 tuplas, 4 atributos',
                    'R1 = sigma[Dno=5](R0)  -- filtra linhas',
                    'R2 = pi[Pnome, Salario](R1)  -- projeta colunas (DISTINCT)'
                ],
                'steps': [
                    {
                        'line': 0,
                        'vars': {
                            'relacao_atual': 'FUNCIONARIO',
                            'tuplas': '4',
                            'grau': '4'
                        },
                        'note': 'FUNCIONARIO entra com 4 tuplas e 4 atributos: (Cpf, Pnome, Dno, Salario).',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'T1',
                                'label': 'FUNCIONARIO',
                                'val': '(111, João, 5, 30k)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'T2',
                                'label': 'FUNCIONARIO',
                                'val': '(222, Ana, 4, 25k)',
                                'active': True
                            },
                            {
                                'idx': 2,
                                'addr': 'T3',
                                'label': 'FUNCIONARIO',
                                'val': '(333, Bruno, 5, 40k)',
                                'active': True
                            },
                            {
                                'idx': 3,
                                'addr': 'T4',
                                'label': 'FUNCIONARIO',
                                'val': '(444, Carla, 5, 30k)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 1,
                        'vars': {
                            'relacao_atual': 'R1',
                            'tuplas': '3',
                            'grau': '4'
                        },
                        'note': 'A seleção σ_Dno=5 produz uma nova relação R1 com o mesmo esquema (grau 4) e 3 tuplas.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'T1',
                                'label': 'R1',
                                'val': '(111, João, 5, 30k)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'T2',
                                'label': 'DESCARTADA',
                                'val': '(222, Ana, 4, 25k)',
                                'state': 'eof'
                            },
                            {
                                'idx': 2,
                                'addr': 'T3',
                                'label': 'R1',
                                'val': '(333, Bruno, 5, 40k)',
                                'active': True
                            },
                            {
                                'idx': 3,
                                'addr': 'T4',
                                'label': 'R1',
                                'val': '(444, Carla, 5, 30k)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 2,
                        'vars': {
                            'relacao_atual': 'R2',
                            'tuplas': '3',
                            'grau': '2'
                        },
                        'note': 'Pelo fechamento, π_Pnome,Salario recebe R1 e devolve R2 com grau 2.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'T1',
                                'label': 'R2',
                                'val': '(João, 30k)',
                                'state': 'modified'
                            },
                            {
                                'idx': 1,
                                'addr': 'T2',
                                'label': 'R2',
                                'val': '(Bruno, 40k)',
                                'state': 'modified'
                            },
                            {
                                'idx': 2,
                                'addr': 'T3',
                                'label': 'R2',
                                'val': '(Carla, 30k)',
                                'state': 'modified'
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        'id': 'bd-5-2',
        'num': '5.2',
        'title': 'Operação Unária de Seleção (σ)',
        'pdfRef': 'Elmasri Cap. 6 (6.1, pp. 116-118); Machado Cap. 13 (pp. 248-251)',
        'summary': 'Filtre horizontalmente as tuplas de uma relação utilizando predicados booleanos (AND, OR, NOT) sem alterar o esquema de atributos da tabela.',
        'conceptHtml': '<p>A operação de <strong>Seleção</strong>, denotada por <code>σ<sub>&lt;condição&gt;</sub>(R)</code>, atua como um <strong>filtro horizontal</strong> sobre as linhas (tuplas) da relação <code>R</code>. Ela retorna uma nova relação contendo exatamente as tuplas de <code>R</code> que satisfazem o predicado booleano <code>&lt;condição&gt;</code>.</p><p><strong>Propriedades formais de σ (Elmasri 6.1.1):</strong></p><ul><li><strong>Preservação do esquema:</strong> A relação resultante possui exatamente os mesmos atributos (mesmo grau <code>n</code>) de <code>R</code>.</li><li><strong>Redução ou manutenção da cardinalidade:</strong> <code>0 ≤ |σ<sub>c</sub>(R)| ≤ |R|</code>.</li><li><strong>Comutatividade:</strong> Seleção em cascata pode ser reordenada sem alterar o resultado: <code>σ<sub>c1</sub>(σ<sub>c2</sub>(R)) ≡ σ<sub>c2</sub>(σ<sub>c1</sub>(R)) ≡ σ<sub>c1 ∧ c2</sub>(R)</code>.</li><li><strong>Predicados compostos:</strong> Cláusulas atômicas usam operadores de comparação (<code>=, ≠, &lt;, ≤, &gt;, ≥</code>) entre atributos e constantes ou entre dois atributos da mesma tupla, conectadas por <code>∧ (AND)</code>, <code>∨ (OR)</code> e <code>¬ (NOT)</code>.</li></ul>',
        'language': 'sql',
        'code': '-- Algebra Relacional: funcionarios do Dno 4 com salario > 25000\n-- OU do Dno 5 com salario > 30000\n-- sigma[(Dno = 4 AND Salario > 25000) OR (Dno = 5 AND Salario > 30000)](FUNCIONARIO)\n\n-- Equivalente em SQL:\nSELECT *\nFROM FUNCIONARIO\nWHERE (Dno = 4 AND Salario > 25000)\n   OR (Dno = 5 AND Salario > 30000);',
        'logicSteps': [
            'Avalie a condição booleana separadamente para cada tupla t de R.',
            'Se a expressão resultar em TRUE, inclua t integralmente na relação de saída; se FALSE ou UNKNOWN (NULL), descarte t.',
            'Verifique que nenhuma coluna é removida por σ: para escolher colunas, será necessário envolver o resultado com π.'
        ],
        'pitfall': 'Confundir a palavra <strong>Seleção</strong> (<code>σ</code>, que filtra <em>linhas</em> e equivale à cláusula <code>WHERE</code>) com a palavra-chave <code>SELECT</code> da SQL (que na verdade corresponde à <strong>Projeção</strong> <code>π</code>). Além disso, lembre-se de que comparações com <code>NULL</code> resultam em <code>UNKNOWN</code> e não passam no filtro <code>σ</code>.',
        'memoryDiagram': {
            'caption': 'Filtro horizontal σ preserva todas as colunas (grau constante) e reduz apenas o número de tuplas.',
            'cells': [
                {
                    'idx': 0,
                    'addr': 'Tupla 1',
                    'val': 'Dno=5, Sal=30k -> FALSE',
                    'tag': 'Descartada'
                },
                {
                    'idx': 1,
                    'addr': 'Tupla 2',
                    'val': 'Dno=4, Sal=28k -> TRUE',
                    'tag': 'Selecionada'
                },
                {
                    'idx': 2,
                    'addr': 'Tupla 3',
                    'val': 'Dno=5, Sal=40k -> TRUE',
                    'tag': 'Selecionada'
                },
                {
                    'idx': 3,
                    'addr': 'Grau',
                    'val': 'Igual ao de R',
                    'tag': 'Nenhuma coluna cortada'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-2',
                'tabLabel': 'Comutatividade σ',
                'badge': 'Filtro • σ',
                'title': 'Seleção com Predicado Composto (AND)',
                'desc': 'Observe a filtragem linha a linha e a equivalência entre cascata de σ e conjunção única.',
                'kind': '1d',
                'codeLines': [
                    'R = FUNCIONARIO(Cpf, Pnome, Dno, Salario)',
                    'R1 = sigma[Dno = 5](R)',
                    'R2 = sigma[Salario > 35000](R1)'
                ],
                'steps': [
                    {
                        'line': 0,
                        'vars': {
                            'tuplas': '3',
                            'grau': '4',
                            'filtro': 'nenhum'
                        },
                        'note': 'Relação R inicial possui 3 funcionários com todos os 4 atributos.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': '101',
                                'label': 'Tupla 1',
                                'val': '(João, D5, 30k)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': '102',
                                'label': 'Tupla 2',
                                'val': '(Ana, D4, 45k)',
                                'active': True
                            },
                            {
                                'idx': 2,
                                'addr': '103',
                                'label': 'Tupla 3',
                                'val': '(Bruno, D5, 40k)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 1,
                        'vars': {
                            'tuplas': '2',
                            'grau': '4',
                            'filtro': 'Dno=5'
                        },
                        'note': 'σ[Dno=5] descarta Ana (D4) e mantém João e Bruno com todas as colunas.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': '101',
                                'label': 'R1',
                                'val': '(João, D5, 30k)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': '102',
                                'label': 'FORA',
                                'val': '(Ana, D4, 45k)',
                                'state': 'eof'
                            },
                            {
                                'idx': 2,
                                'addr': '103',
                                'label': 'R1',
                                'val': '(Bruno, D5, 40k)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 2,
                        'vars': {
                            'tuplas': '1',
                            'grau': '4',
                            'filtro': 'Salario>35k'
                        },
                        'note': 'σ[Salario>35000] mantém apenas Bruno; equivale a σ[Dno=5 ∧ Salario>35000](R).',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': '101',
                                'label': 'FORA',
                                'val': '(João, D5, 30k)',
                                'state': 'eof'
                            },
                            {
                                'idx': 1,
                                'addr': '103',
                                'label': 'R2 (Final)',
                                'val': '(Bruno, D5, 40k)',
                                'state': 'modified'
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        'id': 'bd-5-3',
        'num': '5.3',
        'title': 'Operação Unária de Projeção (π) e Eliminação de Duplicatas',
        'pdfRef': 'Elmasri Cap. 6 (6.1, pp. 118-119); Machado Cap. 13 (pp. 245-247)',
        'summary': 'Realize cortes verticais mantendo apenas a lista de atributos especificada e eliminando automaticamente tuplas repetidas para preservar a natureza de conjunto.',
        'conceptHtml': '<p>A operação de <strong>Projeção</strong>, denotada por <code>π<sub>&lt;lista_atributos&gt;</sub>(R)</code>, atua como um <strong>filtro vertical</strong> sobre a relação <code>R</code>: ela mantém apenas as colunas citadas em <code>&lt;lista_atributos&gt;</code> (na ordem indicada) e descarta todas as demais.</p><p><strong>Eliminação obrigatória de duplicatas:</strong> Se a lista de atributos projetados não incluir uma superchave de <code>R</code>, várias tuplas distintas de <code>R</code> podem passar a ter exatamente os mesmos valores nas colunas restantes. Pela definição matemática de relação como <em>conjunto</em>, a operação <code>π</code> <strong>remove automaticamente todas as tuplas duplicadas</strong>.</p><ul><li><strong>Cardinalidade:</strong> <code>1 ≤ |π<sub>L</sub>(R)| ≤ |R|</code> (para <code>R</code> não vazia), nunca excedendo <code>|R|</code>.</li><li><strong>Não-comutatividade com lista menor:</strong> <code>π<sub>L1</sub>(π<sub>L2</sub>(R)) = π<sub>L1</sub>(R)</code> somente se <code>L1 ⊆ L2</code>; caso contrário, a expressão externa é inválida porque os atributos foram descartados internamente.</li><li><strong>Equivalência SQL:</strong> Para traduzir fielmente <code>π<sub>L</sub>(R)</code> em SQL, é obrigatório usar <code>SELECT DISTINCT L FROM R</code>, pois <code>SELECT L FROM R</code> sem <code>DISTINCT</code> preserva duplicatas.</li></ul>',
        'language': 'sql',
        'code': '-- Algebra Relacional: pares distintos de (Sexo, Salario)\n-- pi[Sexo, Salario](FUNCIONARIO)\n\n-- SQL fiel a Algebra Relacional (elimina duplicatas!):\nSELECT DISTINCT Sexo, Salario\nFROM FUNCIONARIO;',
        'logicSteps': [
            'Verifique se todos os atributos da lista L pertencem ao esquema de R.',
            'Extraia somente os valores dos atributos de L para cada tupla de R, reduzindo o grau da relação para |L|.',
            'Aplique eliminação de duplicatas (deduplicação de conjunto) caso L não contenha uma chave candidata de R.'
        ],
        'pitfall': 'Traduzir <code>π<sub>Dno</sub>(FUNCIONARIO)</code> apenas como <code>SELECT Dno FROM FUNCIONARIO</code> sem <code>DISTINCT</code>! Se 50 funcionários trabalham no departamento 5, a SQL sem <code>DISTINCT</code> devolve 50 linhas repetidas, enquanto a Álgebra Relacional <code>π</code> devolve o valor <code>5</code> uma única vez.',
        'memoryDiagram': {
            'caption': 'Corte vertical π reduz colunas e compacta linhas idênticas (deduplicação).',
            'cells': [
                {
                    'idx': 0,
                    'addr': 'Entrada',
                    'val': '(F, 25k), (M, 30k), (F, 25k)',
                    'tag': '3 tuplas (4 cols)'
                },
                {
                    'idx': 1,
                    'addr': 'Corte π',
                    'val': '(F, 25k), (M, 30k), (F, 25k)',
                    'tag': '2 cols antes da dedup'
                },
                {
                    'idx': 2,
                    'addr': 'Dedup',
                    'val': '(F, 25k), (M, 30k)',
                    'tag': 'Saída Final (2 tuplas)'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-3',
                'tabLabel': 'Deduplicação em π',
                'badge': 'Corte Vertical • π',
                'title': 'Eliminação de Duplicatas na Projeção',
                'desc': 'Veja como duas tuplas diferentes (Ana e Carla) colidem após remover Cpf e Pnome, sendo reduzidas a 1 única tupla.',
                'kind': '1d',
                'codeLines': [
                    'R = FUNCIONARIO(Cpf, Pnome, Sexo, Salario)',
                    'T1 = corte_colunas[Sexo, Salario](R)',
                    'R_final = eliminar_duplicatas(T1)'
                ],
                'steps': [
                    {
                        'line': 0,
                        'vars': {
                            'tuplas': '3',
                            'atributos': '4',
                            'duplicatas': '0'
                        },
                        'note': 'Todas as 3 tuplas são distintas devido à chave primária Cpf.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': '101',
                                'label': 'Tupla 1',
                                'val': '(101, Ana, F, 25000)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': '102',
                                'label': 'Tupla 2',
                                'val': '(102, João, M, 30000)',
                                'active': True
                            },
                            {
                                'idx': 2,
                                'addr': '103',
                                'label': 'Tupla 3',
                                'val': '(103, Carla, F, 25000)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 1,
                        'vars': {
                            'tuplas': '3 (bag)',
                            'atributos': '2',
                            'duplicatas': '1'
                        },
                        'note': 'Ao descartar Cpf e Pnome, Tupla 1 e Tupla 3 ficam idênticas: (F, 25000).',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': '101',
                                'label': 'Proj 1',
                                'val': '(F, 25000)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': '102',
                                'label': 'Proj 2',
                                'val': '(M, 30000)',
                                'active': False
                            },
                            {
                                'idx': 2,
                                'addr': '103',
                                'label': 'Proj 3 (dup)',
                                'val': '(F, 25000)',
                                'state': 'modified'
                            }
                        ]
                    },
                    {
                        'line': 2,
                        'vars': {
                            'tuplas': '2 (set)',
                            'atributos': '2',
                            'duplicatas': '0'
                        },
                        'note': 'π remove a duplicata e devolve exatamente 2 tuplas no conjunto final.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'Set 1',
                                'label': 'π Final',
                                'val': '(F, 25000)',
                                'state': 'modified'
                            },
                            {
                                'idx': 1,
                                'addr': 'Set 2',
                                'label': 'π Final',
                                'val': '(M, 30000)',
                                'active': True
                            },
                            {
                                'idx': 2,
                                'addr': 'Removida',
                                'label': 'Duplicata',
                                'val': '(F, 25000)',
                                'state': 'eof'
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        'id': 'bd-5-4',
        'num': '5.4',
        'title': 'Composição de Operações e Operação Renomear (ρ)',
        'pdfRef': 'Elmasri Cap. 6 (6.1, pp. 119-120); Machado Cap. 13 (pp. 260-266)',
        'summary': 'Combine operadores em cascata ou em relações intermediárias e utilize ρ (RHO) para renomear relações e atributos, viabilizando autojunções e compatibilidade de união.',
        'conceptHtml': '<p>Para responder consultas reais, combinamos múltiplas operações algébricas de duas formas equivalentes: <strong>expressão aninhada</strong> (uma única fórmula composta, avaliada de dentro para fora) ou <strong>sequência com atribuição (<code>←</code>)</strong> de relações intermediárias.</p><p>A operação unária <strong>Renomear</strong>, denotada por <code>ρ</code> (letra grega Rô), altera o nome da relação e/ou dos seus atributos sem modificar nenhuma tupla:</p><ul><li><code>ρ<sub>S(B1, B2, ..., Bn)</sub>(R)</code>: renomeia a relação <code>R</code> para <code>S</code> e seus atributos para <code>B1, ..., Bn</code>.</li><li><code>ρ<sub>S</sub>(R)</code>: renomeia apenas o nome da relação para <code>S</code>, mantendo os nomes dos atributos.</li><li><code>ρ<sub>(B1, B2, ..., Bn)</sub>(R)</code>: renomeia apenas os atributos da relação <code>R</code>.</li></ul><p><strong>Por que ρ é indispensável?</strong> (1) Para fazer <strong>autojunção</strong> (relacionar uma tabela com ela mesma, ex.: funcionário com seu supervisor), evitando ambiguidade de nomes de colunas; (2) Para tornar duas relações compatíveis em nomes de atributos antes de <code>∪</code>, <code>∩</code> ou <code>−</code>; (3) Para evitar colisões indesejadas na Junção Natural (<code>*</code>).</p>',
        'language': 'sql',
        'code': '-- Algebra Relacional: nome dos funcionarios do Dno 5 com atributos renomeados\n-- TEMP <- sigma[Dno = 5](FUNCIONARIO)\n-- RES  <- rho[FUNC_D5(Nome, Sobrenome, Rendimento)](pi[Pnome, Unome, Salario](TEMP))\n\n-- Autojuncao com rho (Funcionario x Supervisor):\n-- SUP <- rho[SUP(Sup_cpf, Sup_nome, ...)](FUNCIONARIO)\n-- pi[F.Pnome, S.Pnome](rho[F](FUNCIONARIO) bowtie[F.Cpf_supervisor = S.Cpf] rho[S](FUNCIONARIO))\n\n-- Equivalente em SQL com alias (AS):\nSELECT F.Pnome AS Nome, F.Unome AS Sobrenome, F.Salario AS Rendimento\nFROM FUNCIONARIO AS F\nWHERE F.Dno = 5;',
        'logicSteps': [
            'Decomponha consultas complexas em passos intermediários (R1 ← ..., R2 ← ...) ou aninhe de dentro para fora.',
            'Aplique ρ sempre que precisar diferenciar duas cópias da mesma relação (autojunção) ou padronizar nomes de atributos de saída.',
            'Confira se os atributos referenciados após ρ usam os novos nomes atribuídos, pois os nomes antigos não existem mais no esquema da relação renomeada.'
        ],
        'pitfall': 'Aplicar uma projeção externa sobre atributos que já foram eliminados por uma projeção interna, ou esquecer que após <code>ρ<sub>(A, B)</sub>(R)</code> os nomes antigos das colunas não estão mais disponíveis na expressão externa. Na composição <code>π<sub>Pnome</sub>(σ<sub>Dno=5</sub>(FUNCIONARIO))</code>, <code>σ</code> vem antes de <code>π</code> porque <code>π</code> descarta <code>Dno</code>!',
        'memoryDiagram': {
            'caption': 'Operação ρ muda apenas os metadados (esquema/cabeçalho), com custo zero sobre as tuplas.',
            'cells': [
                {
                    'idx': 0,
                    'addr': 'Antes',
                    'val': 'FUNCIONARIO(Pnome, Salario)',
                    'tag': 'Esquema original'
                },
                {
                    'idx': 1,
                    'addr': 'Operador',
                    'val': 'ρ_COLAB(Nome, Remun)',
                    'tag': 'Metadado alterado'
                },
                {
                    'idx': 2,
                    'addr': 'Depois',
                    'val': 'COLAB(Nome, Remun)',
                    'tag': 'Mesmas tuplas, novos nomes'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-4',
                'tabLabel': 'Composição + ρ',
                'badge': 'Metadados • ρ',
                'title': 'Sequência de Operações com Renomeação',
                'desc': 'Acompanhe a avaliação de dentro para fora: σ -> π -> ρ.',
                'kind': '1d',
                'codeLines': [
                    'R1 <- sigma[Dno = 5](FUNCIONARIO)',
                    'R2 <- pi[Pnome, Salario](R1)',
                    'RES <- rho[EQUIPE5(Nome, Sal)](R2)'
                ],
                'steps': [
                    {
                        'line': 0,
                        'vars': {
                            'esquema': 'FUNCIONARIO(Cpf, Pnome, Dno, Salario)',
                            'tuplas': '2'
                        },
                        'note': 'Passo 1: σ[Dno=5] filtra os funcionários do departamento 5.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'R1[0]',
                                'label': 'R1',
                                'val': '(111, João, 5, 30k)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'R1[1]',
                                'label': 'R1',
                                'val': '(333, Bruno, 5, 40k)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 1,
                        'vars': {
                            'esquema': 'R2(Pnome, Salario)',
                            'tuplas': '2'
                        },
                        'note': 'Passo 2: π[Pnome, Salario] reduz o grau de 4 para 2.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'R2[0]',
                                'label': 'R2',
                                'val': '(João, 30k)',
                                'state': 'modified'
                            },
                            {
                                'idx': 1,
                                'addr': 'R2[1]',
                                'label': 'R2',
                                'val': '(Bruno, 40k)',
                                'state': 'modified'
                            }
                        ]
                    },
                    {
                        'line': 2,
                        'vars': {
                            'esquema': 'EQUIPE5(Nome, Sal)',
                            'tuplas': '2'
                        },
                        'note': 'Passo 3: ρ renomeia a relação para EQUIPE5 e os cabeçalhos para (Nome, Sal).',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'EQUIPE5',
                                'label': 'Esquema',
                                'val': 'Nome | Sal',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'Tupla 1',
                                'label': 'EQUIPE5',
                                'val': '(João, 30k)',
                                'active': False
                            },
                            {
                                'idx': 2,
                                'addr': 'Tupla 2',
                                'label': 'EQUIPE5',
                                'val': '(Bruno, 40k)',
                                'active': False
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        'id': 'bd-5-5',
        'num': '5.5',
        'title': 'Compatibilidade de União, União (∪) e Interseção (∩)',
        'pdfRef': 'Elmasri Cap. 6 (6.2, pp. 120-123); Machado Cap. 13 (pp. 267-269, 274-275)',
        'summary': 'Aplique operações binárias de conjuntos R ∪ S e R ∩ S respeitando os dois requisitos estritos da compatibilidade de união (mesmo grau e domínios compatíveis posição a posição).',
        'conceptHtml': '<p>Para aplicar as operações binárias da teoria dos conjuntos — <strong>União (<code>R ∪ S</code>)</strong>, <strong>Interseção (<code>R ∩ S</code>)</strong> e <strong>Diferença (<code>R − S</code>)</strong> — as duas relações operandos <code>R(A1, ..., An)</code> e <code>S(B1, ..., Bm)</code> precisam ser <strong>compatíveis em união (ou compatíveis em tipo)</strong>:</p><ol><li><strong>Mesmo grau (aridade):</strong> <code>n = m</code> (mesma quantidade de atributos).</li><li><strong>Compatibilidade de domínios posição a posição:</strong> <code>dom(Ai) = dom(Bi)</code> (ou domínios compatíveis) para todo <code>i = 1, ..., n</code>.</li></ol><p>Por convenção (Elmasri Cap. 6.2), os nomes dos atributos da relação resultante seguem os nomes dos atributos do <strong>primeiro operando (<code>R</code>)</strong>.</p><ul><li><strong>União (<code>R ∪ S</code>):</strong> Inclui todas as tuplas que estão em <code>R</code>, em <code>S</code> ou em ambos, <strong>eliminando duplicatas</strong>. É comutativa e associativa.</li><li><strong>Interseção (<code>R ∩ S</code>):</strong> Inclui apenas as tuplas presentes <strong>simultaneamente</strong> em <code>R</code> e em <code>S</code>. É comutativa, associativa e derivável via diferença: <code>R ∩ S ≡ R − (R − S)</code>.</li></ul>',
        'language': 'sql',
        'code': '-- CPFs de quem trabalha no Dno 5 OU supervisiona alguem do Dno 5:\n-- R1 <- pi[Cpf](sigma[Dno = 5](FUNCIONARIO))\n-- R2 <- pi[Cpf_supervisor](sigma[Dno = 5](FUNCIONARIO))\n-- RES_UNIAO <- R1 U R2\n\n-- CPFs que trabalham no Dno 5 E tambem sao supervisores no Dno 5:\n-- RES_INTER <- R1 ∩ R2\n\n-- Equivalente em SQL (SQLite):\nSELECT Cpf FROM FUNCIONARIO WHERE Dno = 5\nUNION\nSELECT Cpf_supervisor FROM FUNCIONARIO WHERE Dno = 5;',
        'logicSteps': [
            'Garanta que R e S possuam o mesmo número de colunas e tipos/domínios correspondentes na mesma ordem (use π e ρ antes se necessário).',
            'Para R ∪ S, junte os dois conjuntos e elimine qualquer tupla repetida (em SQL, use UNION, não UNION ALL).',
            'Para R ∩ S, retenha somente as tuplas idênticas presentes nos dois operandos (equivalente a INTERSECT em SQL).'
        ],
        'pitfall': 'Usar <code>UNION ALL</code> em SQL achando que equivale a <code>∪</code>: <code>UNION ALL</code> mantém linhas repetidas, enquanto <code>UNION</code> (sem ALL) e <code>R ∪ S</code> removem duplicatas! Outro erro clássico é tentar unir duas relações inteiras com esquemas incompatíveis sem antes projetar (<code>π</code>) apenas as colunas equivalentes.',
        'memoryDiagram': {
            'caption': 'Compatibilidade de união exige mesmo grau (n=m) e domínios compatíveis na ordem das colunas.',
            'cells': [
                {
                    'idx': 0,
                    'addr': 'R1',
                    'val': '{111, 222, 333}',
                    'tag': 'Esquema: (Cpf)'
                },
                {
                    'idx': 1,
                    'addr': 'R2',
                    'val': '{222, 444}',
                    'tag': 'Esquema: (Cpf_sup) - compatível'
                },
                {
                    'idx': 2,
                    'addr': 'R1 ∪ R2',
                    'val': '{111, 222, 333, 444}',
                    'tag': 'União (sem 222 repetido)'
                },
                {
                    'idx': 3,
                    'addr': 'R1 ∩ R2',
                    'val': '{222}',
                    'tag': 'Interseção = R1 - (R1 - R2)'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-5',
                'tabLabel': 'União & Interseção',
                'badge': 'Conjuntos • ∪ / ∩',
                'title': 'Compatibilidade, União e Identidade da Interseção',
                'desc': 'Veja a verificação de compatibilidade e como R ∩ S coincide exatamente com R − (R − S).',
                'kind': '1d',
                'codeLines': [
                    'R1 = {111, 222, 333}  -- grau 1, dom(CPF)',
                    'R2 = {222, 444}       -- grau 1, dom(CPF)',
                    'U  = R1 U R2          -- uniao sem duplicata',
                    'I  = R1 - (R1 - R2)   -- identidade da intersecao'
                ],
                'steps': [
                    {
                        'line': 0,
                        'vars': {
                            'grau_R1': '1',
                            'dom_R1': 'CPF',
                            'card_R1': '3'
                        },
                        'note': 'R1 e R2 têm grau 1 e domínio CPF compatível; o esquema resultante herdará o nome da coluna de R1.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'R1',
                                'label': 'Conjunto R1',
                                'val': '{111, 222, 333}',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'R2',
                                'label': 'Conjunto R2',
                                'val': '{222, 444}',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 2,
                        'vars': {
                            'operacao': 'R1 U R2',
                            'card_U': '4'
                        },
                        'note': 'União inclui todos os elementos distintos; 222 aparece apenas uma vez.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'U[0]',
                                'label': 'União',
                                'val': '111',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'U[1]',
                                'label': 'União',
                                'val': '222 (dedup)',
                                'state': 'modified'
                            },
                            {
                                'idx': 2,
                                'addr': 'U[2]',
                                'label': 'União',
                                'val': '333',
                                'active': True
                            },
                            {
                                'idx': 3,
                                'addr': 'U[3]',
                                'label': 'União',
                                'val': '444',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 3,
                        'vars': {
                            'R1_menos_R2': '{111, 333}',
                            'R1_inter_R2': '{222}'
                        },
                        'note': 'R1 - R2 = {111, 333}; logo R1 - (R1 - R2) = {222}, provando que ∩ é derivada.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'Passo A',
                                'label': 'R1 - R2',
                                'val': '{111, 333}',
                                'active': False
                            },
                            {
                                'idx': 1,
                                'addr': 'Passo B',
                                'label': 'R1 - (R1 - R2)',
                                'val': '{222}',
                                'state': 'modified'
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        'id': 'bd-5-6',
        'num': '5.6',
        'title': 'Diferença de Conjuntos (R - S) para Negação',
        'pdfRef': 'Elmasri Cap. 6 (6.2, pp. 121-123); Machado Cap. 13 (pp. 270-273)',
        'summary': "Modele consultas negativas ('quem NÃO possui', 'projetos SEM', 'exceto') usando R − S, lembrando que a diferença NÃO é comutativa.",
        'conceptHtml': '<p>A operação de <strong>Diferença de Conjuntos</strong>, denotada por <code>R − S</code> (com <code>R</code> e <code>S</code> compatíveis em união), retorna todas as tuplas que pertencem a <code>R</code> e <strong>não</strong> pertencem a <code>S</code>.</p><p><strong>Propriedade crítica:</strong> Ao contrário de <code>∪</code> e <code>∩</code>, a diferença <strong>NÃO é comutativa</strong> e <strong>NÃO é associativa</strong>: em geral, <code>R − S ≠ S − R</code> e <code>(R − S) − T ≠ R − (S − T)</code>.</p><p><strong>Padrão ouro para negação em Álgebra Relacional:</strong> Em expressões algébricas, uma condição <code>σ<sub>Pno ≠ 10</sub>(TRABALHA_EM)</code> <em>não</em> encontra funcionários que não trabalham no projeto 10 — ela apenas ignora a linha do projeto 10 e retorna o mesmo funcionário se ele também trabalhar no projeto 20! A única forma correta de expressar <em>"funcionários que NÃO trabalham em X"</em> ou <em>"não possuem dependentes"</em> é subtrair do universo completo (<code>R</code>) o subconjunto dos que possuem (<code>S</code>): <code>R − S</code>.</p>',
        'language': 'sql',
        'code': '-- Algebra Relacional: CPFs de funcionarios que NAO possuem dependentes\n-- TODOS <- pi[Cpf](FUNCIONARIO)\n-- COM_DEP <- pi[Essn](DEPENDENTE)\n-- SEM_DEP <- TODOS - COM_DEP\n\n-- Equivalente em SQL (SQLite) com EXCEPT:\nSELECT Cpf FROM FUNCIONARIO\nEXCEPT\nSELECT Essn FROM DEPENDENTE\nORDER BY Cpf;',
        'logicSteps': [
            'Construa o universo R projetando a chave de todos os candidatos (ex.: π_Cpf(FUNCIONARIO)).',
            'Construa o conjunto S projetando a chave dos elementos que satisfazem a condição indesejada (ex.: π_Essn(DEPENDENTE)).',
            'Verifique compatibilidade de união (mesmo grau e domínio) e calcule R − S; nunca inverta para S − R.'
        ],
        'pitfall': 'Usar seleção com desigualdade (<code>σ<sub>Pno ≠ 5</sub>(TRABALHA_EM)</code>) no lugar da diferença de conjuntos (<code>−</code>). Se João trabalha nos projetos 5 e 10, <code>σ<sub>Pno ≠ 5</sub></code> ainda retorna João por causa da tupla do projeto 10! Para exclusão universal de um atributo multivalorado, sempre use <code>R − S</code> (ou <code>EXCEPT</code> / <code>NOT EXISTS</code> em SQL).',
        'memoryDiagram': {
            'caption': 'Diferença R − S exclui inteiramente quem aparece em S; σ(≠) apenas filtra linhas individuais.',
            'cells': [
                {
                    'idx': 0,
                    'addr': 'Universo R',
                    'val': '{111, 222, 333}',
                    'tag': 'Todos os funcionários'
                },
                {
                    'idx': 1,
                    'addr': 'Filtro S',
                    'val': '{111, 333}',
                    'tag': 'Trabalham no Proj 5'
                },
                {
                    'idx': 2,
                    'addr': 'R - S',
                    'val': '{222}',
                    'tag': 'NÃO trabalham no Proj 5'
                },
                {
                    'idx': 3,
                    'addr': 'S - R',
                    'val': '∅',
                    'tag': 'Ordem importa (não comutativa)'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-6',
                'tabLabel': 'Armadilha ≠ vs −',
                'badge': 'Negação • R − S',
                'title': 'Por que R − S acerta onde σ(Pno ≠ 5) erra',
                'desc': 'Compare o resultado para João (trabalha nos projetos 5 e 10) e Ana (trabalha só no projeto 10).',
                'kind': '1d',
                'codeLines': [
                    'TRAB = {(João, 5), (João, 10), (Ana, 10)}',
                    'ERRADO = pi[Essn](sigma[Pno != 5](TRAB))',
                    'CORRETO = pi[Essn](TRAB) - pi[Essn](sigma[Pno = 5](TRAB))'
                ],
                'steps': [
                    {
                        'line': 0,
                        'vars': {
                            'tuplas': '3',
                            'joao_projs': '{5, 10}',
                            'ana_projs': '{10}'
                        },
                        'note': 'João tem duas alocações (5 e 10); apenas Ana não trabalha no projeto 5.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'T1',
                                'label': 'TRAB',
                                'val': '(João, 5)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'T2',
                                'label': 'TRAB',
                                'val': '(João, 10)',
                                'active': True
                            },
                            {
                                'idx': 2,
                                'addr': 'T3',
                                'label': 'TRAB',
                                'val': '(Ana, 10)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 1,
                        'vars': {
                            'ERRADO': '{João, Ana}',
                            'status': 'INCORRETO'
                        },
                        'note': 'Armadilha! σ[Pno != 5] descarta (João, 5) mas mantém (João, 10), incluindo João indevidamente.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'T2',
                                'label': 'Vazou!',
                                'val': 'João (via Proj 10)',
                                'state': 'eof'
                            },
                            {
                                'idx': 1,
                                'addr': 'T3',
                                'label': 'OK',
                                'val': 'Ana',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 2,
                        'vars': {
                            'R': '{João, Ana}',
                            'S': '{João}',
                            'CORRETO': '{Ana}'
                        },
                        'note': 'Diferença subtrai S={João} de R={João, Ana}, devolvendo exatamente {Ana}.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'R',
                                'label': 'Todos',
                                'val': '{João, Ana}',
                                'active': False
                            },
                            {
                                'idx': 1,
                                'addr': 'S',
                                'label': 'Com Proj 5',
                                'val': '{João}',
                                'active': False
                            },
                            {
                                'idx': 2,
                                'addr': 'R - S',
                                'label': 'CORRETO',
                                'val': '{Ana}',
                                'state': 'modified'
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        'id': 'bd-5-7',
        'num': '5.7',
        'title': 'Produto Cartesiano (R × S)',
        'pdfRef': 'Elmasri Cap. 6 (6.2, pp. 123-124); Machado Cap. 13 (pp. 252-259)',
        'summary': 'Combine todas as tuplas de duas relações independentemente de compatibilidade de união, somando graus e multiplicando cardinalidades, como base formal para definir junções.',
        'conceptHtml': '<p>O <strong>Produto Cartesiano</strong> (ou Produto Cruzado), denotado por <code>R × S</code>, é uma operação binária que combina <strong>cada tupla de <code>R</code> com todas as tuplas de <code>S</code></strong>. Diferentemente de <code>∪</code>, <code>∩</code> e <code>−</code>, o produto cartesiano <strong>NÃO exige compatibilidade de união</strong>: <code>R</code> e <code>S</code> podem ter graus e domínios completamente diferentes.</p><ul><li><strong>Grau resultante (soma):</strong> Se <code>R</code> possui <code>n</code> atributos e <code>S</code> possui <code>m</code> atributos, então <code>R × S</code> possui <code>n + m</code> atributos (todos preservados; se houver nomes iguais, qualifica-se como <code>R.A</code> e <code>S.A</code>).</li><li><strong>Cardinalidade resultante (produto):</strong> Se <code>|R| = p</code> e <code>|S| = q</code>, então <code>|R × S| = p × q</code> tuplas.</li><li><strong>Utilidade prática:</strong> Isoladamente, <code>R × S</code> gera muitas combinações espúrias (sem vínculo lógico). Contudo, seguido de uma seleção <code>σ<sub>condição_junção</sub>(R × S)</code>, ele define formalmente todas as junções relacionais!</li></ul>',
        'language': 'sql',
        'code': '-- Algebra Relacional: Produto Cartesiano seguido de Selecao de vinculo\n-- TUDO <- FUNCIONARIO x DEPARTAMENTO   -- grau = nF + nD, linhas = |F| * |D|\n-- VINC <- sigma[Dno = Dnumero](TUDO)\n\n-- Equivalente em SQL (CROSS JOIN vs WHERE):\nSELECT F.Pnome, D.Dnome\nFROM FUNCIONARIO AS F\nCROSS JOIN DEPARTAMENTO AS D;\n\n-- Filtrando pares validos (equivale a Equijuncao):\nSELECT F.Pnome, D.Dnome\nFROM FUNCIONARIO AS F, DEPARTAMENTO AS D\nWHERE F.Dno = D.Dnumero;',
        'logicSteps': [
            'Some os graus das relações de entrada: grau(R × S) = grau(R) + grau(S).',
            'Gere todas as combinações ordenadas (t_R || t_S), totalizando |R| × |S| tuplas.',
            'Em consultas de associação, aplique imediatamente σ sobre chaves (PK = FK) após × (ou substitua diretamente por ⋈) para descartar pares sem relação.'
        ],
        'pitfall': 'Esquecer a condição de junção em consultas multi-tabela (<code>FROM A, B</code> sem <code>WHERE</code>), gerando um produto cartesiano acidental explosivo: se uma tabela tem 10.000 linhas e a outra 5.000, <code>|R × S| = 50.000.000</code> tuplas! Também lembre: grau <strong>soma</strong> (<code>n + m</code>), cardinalidade <strong>multiplica</strong> (<code>|R| × |S|</code>).',
        'memoryDiagram': {
            'caption': 'R (3 tuplas, 2 cols) × S (2 tuplas, 2 cols) resulta em 3×2 = 6 tuplas e 2+2 = 4 colunas.',
            'cells': [
                {
                    'idx': 0,
                    'addr': 'Entrada R',
                    'val': '|R| = 3, grau = 2',
                    'tag': 'FUNCIONARIO'
                },
                {
                    'idx': 1,
                    'addr': 'Entrada S',
                    'val': '|S| = 2, grau = 2',
                    'tag': 'DEPARTAMENTO'
                },
                {
                    'idx': 2,
                    'addr': 'R × S',
                    'val': '|R×S| = 6, grau = 4',
                    'tag': 'Todas combinações'
                },
                {
                    'idx': 3,
                    'addr': 'σ_Dno=Dnum',
                    'val': '3 pares válidos',
                    'tag': 'Pares espúrios removidos'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-7',
                'tabLabel': 'Explosão de R × S',
                'badge': 'Binária • ×',
                'title': 'Construção do Produto Cartesiano e Filtragem',
                'desc': 'Veja as 2 × 2 = 4 combinações geradas antes do filtro σ[Dno = Dnum].',
                'kind': '1d',
                'codeLines': [
                    'F = {(João, 5), (Ana, 4)}        -- |F|=2, grau=2',
                    'D = {(5, Pesquisa), (4, Admin)}  -- |D|=2, grau=2',
                    'C = F x D                        -- |C|=4, grau=4',
                    'J = sigma[F.Dno = D.Dnum](C)     -- |J|=2, grau=4'
                ],
                'steps': [
                    {
                        'line': 0,
                        'vars': {
                            '|F|': '2',
                            '|D|': '2',
                            'grau_esperado': '4'
                        },
                        'note': 'Cada relação possui 2 tuplas e 2 atributos.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'F[0]',
                                'label': 'F',
                                'val': '(João, 5)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'F[1]',
                                'label': 'F',
                                'val': '(Ana, 4)',
                                'active': True
                            },
                            {
                                'idx': 2,
                                'addr': 'D[0]',
                                'label': 'D',
                                'val': '(5, Pesquisa)',
                                'active': True
                            },
                            {
                                'idx': 3,
                                'addr': 'D[1]',
                                'label': 'D',
                                'val': '(4, Admin)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 2,
                        'vars': {
                            '|F x D|': '4',
                            'grau': '4'
                        },
                        'note': 'F × D combina cada linha de F com todas as linhas de D, gerando 2 pares espúrios.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'C[0]',
                                'label': 'Válido',
                                'val': '(João, 5, 5, Pesq)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'C[1]',
                                'label': 'Espúrio',
                                'val': '(João, 5, 4, Admin)',
                                'state': 'eof'
                            },
                            {
                                'idx': 2,
                                'addr': 'C[2]',
                                'label': 'Espúrio',
                                'val': '(Ana, 4, 5, Pesq)',
                                'state': 'eof'
                            },
                            {
                                'idx': 3,
                                'addr': 'C[3]',
                                'label': 'Válido',
                                'val': '(Ana, 4, 4, Admin)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 3,
                        'vars': {
                            '|J|': '2',
                            'grau': '4'
                        },
                        'note': 'σ[F.Dno = D.Dnum] elimina C[1] e C[2], deixando somente os 2 pares semanticamente válidos.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'J[0]',
                                'label': 'Junção',
                                'val': '(João, 5, 5, Pesq)',
                                'state': 'modified'
                            },
                            {
                                'idx': 1,
                                'addr': 'J[1]',
                                'label': 'Junção',
                                'val': '(Ana, 4, 4, Admin)',
                                'state': 'modified'
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        'id': 'bd-5-8',
        'num': '5.8',
        'title': 'Junção Theta (⋈θ) e Equijunção',
        'pdfRef': 'Elmasri Cap. 6 (6.3, pp. 124-126); Machado Cap. 13 (pp. 276-281)',
        'summary': 'Combine tuplas relacionadas de duas relações em uma única operação derivada (R ⋈_θ S ≡ σ_θ(R × S)), compreendendo junção Theta geral e Equijunção por igualdade.',
        'conceptHtml': '<p>A operação de <strong>Junção</strong> (<code>⋈</code>) é usada para combinar tuplas relacionadas de duas relações em uma única tupla. Formalmente, a <strong>Junção Theta (<code>R ⋈<sub>θ</sub> S</code>)</strong> é equivalente a um produto cartesiano seguido imediatamente de uma seleção com a condição de junção <code>θ</code>:</p><p><code>R ⋈<sub>θ</sub> S ≡ σ<sub>θ</sub>(R × S)</code></p><ul><li><strong>Condição Theta (<code>θ</code>):</strong> Expressão booleana na forma <code>c1 ∧ c2 ∧ ... ∧ ck</code>, onde cada cláusula compara um atributo de <code>R</code> e um atributo de <code>S</code> usando qualquer operador relacional <code>{=, ≠, &lt;, ≤, &gt;, ≥}</code>.</li><li><strong>Equijunção:</strong> Caso particular mais comum da junção Theta em que todas as comparações usam exclusivamente o operador de igualdade (<code>=</code>), como em ligações chave primária–estrangeira (<code>FUNCIONARIO ⋈<sub>Dno = Dnumero</sub> DEPARTAMENTO</code>).</li><li><strong>Atributos redundantes na Equijunção:</strong> Na equijunção padrão <code>R ⋈<sub>A = B</sub> S</code>, <strong>ambos os atributos</strong> <code>A</code> e <code>B</code> permanecem na relação resultante (grau = <code>grau(R) + grau(S)</code>), embora tenham valores idênticos em cada tupla casada.</li></ul>',
        'language': 'sql',
        'code': '-- Algebra Relacional (Equijuncao): gerente de cada departamento\n-- pi[Dnome, Pnome, Unome](DEPARTAMENTO bowtie[Cpf_gerente = Cpf] FUNCIONARIO)\n\n-- Algebra Relacional (Theta-juncao com desigualdade):\n-- Funcionarios que ganham mais que o proprio supervisor\n-- pi[F.Pnome](rho[F](FUNCIONARIO) bowtie[F.Cpf_supervisor = S.Cpf AND F.Salario > S.Salario] rho[S](FUNCIONARIO))\n\n-- Equivalente em SQL (INNER JOIN ... ON):\nSELECT DISTINCT D.Dnome, F.Pnome, F.Unome\nFROM DEPARTAMENTO AS D\nINNER JOIN FUNCIONARIO AS F ON D.Cpf_gerente = F.Cpf;',
        'logicSteps': [
            'Identifique os atributos de ligação entre R e S (normalmente FK = PK, ou comparação de intervalo em Theta-junção).',
            'Observe que tuplas sem correspondência (ou com valor NULL no atributo de junção) não aparecem na junção interna ⋈_θ.',
            'Lembre-se de que na equijunção o grau é a soma grau(R) + grau(S), mantendo os dois atributos comparados.'
        ],
        'pitfall': 'Achar que a <strong>Equijunção</strong> elimina a coluna repetida: ela <em>não</em> elimina! Se <code>R</code> tem 4 colunas e <code>S</code> tem 3 colunas, <code>R ⋈<sub>R.id = S.id</sub> S</code> produz <strong>7 colunas</strong> (mantendo <code>R.id</code> e <code>S.id</code>). Quem elimina a coluna duplicada de mesmo nome é a <strong>Junção Natural (<code>*</code>)</strong>.',
        'memoryDiagram': {
            'caption': 'Equijunção R ⋈_{A=B} S mantém grau(R)+grau(S) colunas e exclui tuplas sem par ou com NULL.',
            'cells': [
                {
                    'idx': 0,
                    'addr': 'Equijunção',
                    'val': "Usa apenas '='",
                    'tag': 'Ex.: Dno = Dnumero'
                },
                {
                    'idx': 1,
                    'addr': 'Grau saída',
                    'val': 'grau(R) + grau(S)',
                    'tag': 'Mantém ambas as chaves'
                },
                {
                    'idx': 2,
                    'addr': 'Theta geral',
                    'val': 'Aceita <, >, <=, >=, !=',
                    'tag': 'Ex.: F.Sal > S.Sal'
                },
                {
                    'idx': 3,
                    'addr': 'NULL',
                    'val': 'Nunca casa',
                    'tag': 'NULL = NULL é UNKNOWN'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-8',
                'tabLabel': 'Equijunção',
                'badge': 'Junção • ⋈θ',
                'title': 'Execução da Equijunção DEPARTAMENTO ⋈ FUNCIONARIO',
                'desc': 'Acompanhe o casamento de Cpf_gerente com Cpf e a preservação de ambos os atributos na tupla resultante.',
                'kind': '1d',
                'codeLines': [
                    'D = {(5, Pesquisa, 333), (4, Admin, 999)}',
                    'F = {(111, João, 5), (333, Bruno, 5)}',
                    'RES = D bowtie[D.Cpf_gerente = F.Cpf] F'
                ],
                'steps': [
                    {
                        'line': 0,
                        'vars': {
                            'grau_D': '3',
                            'grau_F': '3',
                            'gerentes_D': '333, 999'
                        },
                        'note': 'Departamento 5 aponta para gerente 333; Departamento 4 aponta para 999.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'D[0]',
                                'label': 'Pesquisa',
                                'val': '(5, Pesq, 333)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'D[1]',
                                'label': 'Admin',
                                'val': '(4, Admin, 999)',
                                'active': False
                            }
                        ]
                    },
                    {
                        'line': 1,
                        'vars': {
                            'match_1': 'D[0] com F[1] (333=333)',
                            'match_2': 'D[1] sem par'
                        },
                        'note': 'Apenas 333 existe em F; nem João (111) nem Admin (999) casam na condição.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'F[0]',
                                'label': 'Não gerente',
                                'val': '(111, João, 5)',
                                'state': 'eof'
                            },
                            {
                                'idx': 1,
                                'addr': 'F[1]',
                                'label': 'Gerente 333',
                                'val': '(333, Bruno, 5)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 2,
                        'vars': {
                            '|RES|': '1',
                            'grau_RES': '6'
                        },
                        'note': 'RES tem 1 tupla com 6 atributos (mantendo D.Cpf_gerente=333 e F.Cpf=333).',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'RES[0]',
                                'label': 'Grau 6',
                                'val': '(5, Pesq, 333, 333, Bruno, 5)',
                                'state': 'modified'
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        'id': 'bd-5-9',
        'num': '5.9',
        'title': 'Junção Natural (*)',
        'pdfRef': 'Elmasri Cap. 6 (6.3, pp. 126-127)',
        'summary': 'Realize junções implícitas por igualdade automática sobre todos os atributos homônimos entre R e S, eliminando a coluna duplicada na relação resultante.',
        'conceptHtml': '<p>A <strong>Junção Natural</strong>, denotada por <code>R * S</code> (ou <code>R ⋈ S</code> sem subscrito), é uma abreviação prática da equijunção quando os atributos de ligação têm o <strong>mesmo nome</strong> em ambas as relações.</p><p><strong>Mecânica formal em 3 etapas (Elmasri 6.3.2):</strong></p><ol><li>Identifique o conjunto <code>C = Atributos(R) ∩ Atributos(S)</code> de todos os atributos com <strong>nomes idênticos</strong> nas duas relações.</li><li>Execute uma equijunção exigindo igualdade simultânea em <em>todos</em> os atributos de <code>C</code>: <code>R.c1 = S.c1 ∧ ... ∧ R.ck = S.ck</code>.</li><li>Projete fora a cópia redundante de cada atributo em <code>C</code>, deixando apenas uma coluna por nome. Logo, <code>grau(R * S) = grau(R) + grau(S) − |C|</code>.</li></ol><p><strong>Caso extremo importante:</strong> Se <code>R</code> e <code>S</code> <strong>não possuem nenhum atributo com o mesmo nome</strong> (<code>C = ∅</code>), a junção natural degenera exatamente no <strong>Produto Cartesiano (<code>R * S ≡ R × S</code>)</strong>!</p>',
        'language': 'sql',
        'code': "-- Suponha PROJETO(Pnome, Pnumero, Plocal, Dnum) e DEP_TEMP(Dnum, Dnome)\n-- Como ambos possuem o atributo homonimo 'Dnum':\n-- PROJETO * DEP_TEMP  -- casa PROJETO.Dnum = DEP_TEMP.Dnum e mantem 1 coluna Dnum\n\n-- Se os nomes diferirem (ex.: Dno vs Dnumero), renomeie antes com rho:\n-- FUNCIONARIO * rho[D(Dnome, Dno, Cpf_ger, Data_ini)](DEPARTAMENTO)\n\n-- Equivalente em SQL (evite NATURAL JOIN cego em producao; prefira USING/ON):\nSELECT P.Pnome, P.Pnumero, D.Dnome\nFROM PROJETO AS P\nJOIN DEPARTAMENTO AS D ON P.Dnum = D.Dnumero;",
        'logicSteps': [
            "Liste os nomes de colunas idênticos entre R e S; cuidado com colunas acidentalmente homônimas como 'Nome' ou 'Data'.",
            'Se a chave estrangeira tiver nome diferente da primária (ex.: Dno vs Dnumero), não use R * S diretamente sem renomear (ρ), caso contrário R * S vira produto cartesiano!',
            'Calcule o grau final subtraindo a quantidade de atributos em comum: grau(R) + grau(S) − |C|.'
        ],
        'pitfall': 'Aplicar <code>FUNCIONARIO * DEPARTAMENTO</code> na base EMPRESA clássica do Elmasri sem renomear! Na base EMPRESA, a FK em <code>FUNCIONARIO</code> chama-se <code>Dno</code> e a PK em <code>DEPARTAMENTO</code> chama-se <code>Dnumero</code>; se não houver outro atributo comum, <code>FUNCIONARIO * DEPARTAMENTO</code> vira <code>FUNCIONARIO × DEPARTAMENTO</code> (produto cartesiano puro)!',
        'memoryDiagram': {
            'caption': 'Junção Natural R * S casa atributos homônimos e reduz o grau para grau(R) + grau(S) − |comuns|.',
            'cells': [
                {
                    'idx': 0,
                    'addr': '|comuns| = 1',
                    'val': 'R(A, K) * S(K, B) -> (A, K, B)',
                    'tag': 'Grau = 2+2-1 = 3'
                },
                {
                    'idx': 1,
                    'addr': '|comuns| = 0',
                    'val': 'R(A, B) * S(C, D) = R × S',
                    'tag': 'Degenera em Cartesiano'
                },
                {
                    'idx': 2,
                    'addr': 'Colisão',
                    'val': 'R(Nome, Dno) * S(Dno, Nome)',
                    'tag': 'Casa Dno E Nome juntos!'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-9',
                'tabLabel': 'Junção Natural (*)',
                'badge': 'Binária • *',
                'title': 'Junção Natural com Renomeação Prévia vs. Sem Renomeação',
                'desc': 'Veja como Dnum casa corretamente quando os nomes coincidem e como a coluna duplicada é removida.',
                'kind': '1d',
                'codeLines': [
                    'PROJ(Pnumero, Pnome, Dnum) = {(1, ProdX, 5), (10, Info, 4)}',
                    'DEP_R = rho[DEP(Dnum, Dnome)](pi[Dnumero, Dnome](DEPARTAMENTO))',
                    'RES = PROJ * DEP_R'
                ],
                'steps': [
                    {
                        'line': 0,
                        'vars': {
                            'comuns_antes': '∅',
                            'comuns_com_DEP_R': '{Dnum}'
                        },
                        'note': 'Sem renomear Dnumero para Dnum, PROJETO * DEPARTAMENTO não teria atributos em comum.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'PROJ',
                                'label': 'Esquema',
                                'val': '(Pnumero, Pnome, Dnum)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 1,
                        'vars': {
                            'DEP_R': '{(5, Pesquisa), (4, Admin)}',
                            'atributo_comum': 'Dnum'
                        },
                        'note': 'ρ renomeia Dnumero para Dnum, habilitando a junção natural sobre {Dnum}.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'DEP_R[0]',
                                'label': 'Dnum=5',
                                'val': '(5, Pesquisa)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'DEP_R[1]',
                                'label': 'Dnum=4',
                                'val': '(4, Admin)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 2,
                        'vars': {
                            'grau_RES': '3 + 2 - 1 = 4',
                            'tuplas': '2'
                        },
                        'note': 'RES tem grau 4 (Pnumero, Pnome, Dnum, Dnome) sem repetir a coluna Dnum.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'RES[0]',
                                'label': 'Dnum=5',
                                'val': '(1, ProdX, 5, Pesquisa)',
                                'state': 'modified'
                            },
                            {
                                'idx': 1,
                                'addr': 'RES[1]',
                                'label': 'Dnum=4',
                                'val': '(10, Info, 4, Admin)',
                                'state': 'modified'
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        'id': 'bd-5-10',
        'num': '5.10',
        'title': 'Operação de Divisão (÷) para Consultas Universais',
        'pdfRef': 'Elmasri Cap. 6 (6.3, pp. 127-129); Machado Cap. 13 (pp. 282-284)',
        'summary': "Resolva consultas com quantificador universal ('TODOS os projetos', 'TODAS as disciplinas') com R ÷ S, incluindo sua decomposição exata em π, × e −.",
        'conceptHtml': '<p>A operação de <strong>Divisão (<code>R ÷ S</code>)</strong> é projetada para consultas com quantificador universal (<strong>"para todo" / "em todos os"</strong>). Considere <code>R(Z)</code> e <code>S(X)</code> tais que os atributos de <code>S</code> são um subconjunto próprio dos de <code>R</code> (<code>X ⊂ Z</code>), e seja <code>Y = Z − X</code> o conjunto dos atributos restantes de <code>R</code>.</p><p>Uma tupla <code>t</code> (sobre os atributos <code>Y</code>) pertence ao resultado <code>T(Y) = R(Z) ÷ S(X)</code> <strong>se e somente se</strong>, para <em>toda</em> tupla <code>s ∈ S</code>, o par concatenado <code>(t, s)</code> existir em <code>R</code>.</p><p><strong>Derivação formal pelas operações básicas (Elmasri 6.3.3):</strong></p><ol><li><code>T1 ← π<sub>Y</sub>(R)</code> (todos os candidatos possíveis em <code>Y</code>).</li><li><code>T2 ← π<sub>Y</sub>((T1 × S) − R)</code> (candidatos desqualificados: aqueles que falham em pelo menos um elemento de <code>S</code>).</li><li><code>T ← T1 − T2</code> (candidatos que não falharam em nenhum elemento de <code>S</code>!).</li></ol><p><strong>Regra de ouro:</strong> Se um funcionário trabalha em todos os elementos de <code>S</code> <em>e também</em> em outros itens extras fora de <code>S</code>, ele <strong>permanece</strong> no resultado da divisão.</p>',
        'language': 'sql',
        'code': '-- Algebra Relacional: CPFs que trabalham em TODOS os projetos do Dnum 5\n-- PROJS_5 <- pi[Pnumero](sigma[Dnum = 5](PROJETO))\n-- ALOC    <- pi[Essn, Pno](TRABALHA_EM)\n-- RES     <- ALOC ÷ rho[(Pno)](PROJS_5)\n\n-- Equivalente em SQL (SQLite) com dupla negacao NOT EXISTS:\nSELECT f.Cpf, f.Pnome\nFROM FUNCIONARIO AS f\nWHERE NOT EXISTS (\n    SELECT 1 FROM PROJETO AS p\n    WHERE p.Dnum = 5\n      AND NOT EXISTS (\n          SELECT 1 FROM TRABALHA_EM AS t\n          WHERE t.Essn = f.Cpf AND t.Pno = p.Pnumero\n      )\n);',
        'logicSteps': [
            'Garanta que o dividendo R possua exatamente os atributos (Y ∪ X), sendo X os atributos do divisor S (sem colunas extras como Horas!).',
            'Gere T1 = π_Y(R) com os candidatos e T1 × S com todas as combinações obrigatórias.',
            'Subtraia R de (T1 × S) para achar os pares faltantes, projete T2 = π_Y((T1 × S) − R) e devolva T1 − T2.'
        ],
        'pitfall': 'Incluir a coluna <code>Horas</code> no dividendo <code>R(Essn, Pno, Horas)</code> antes de dividir por <code>S(Pno)</code>! Se <code>Horas</code> ficar no dividendo, o resultado <code>Y = (Essn, Horas)</code> exigirá que o funcionário tenha trabalhado exatamente a <em>mesma quantidade de horas</em> em todos os projetos, falhando na consulta!',
        'memoryDiagram': {
            'caption': 'Decomposição T = T1 − π_Y((T1 × S) − R): elimina quem teve pelo menos um par ausente.',
            'cells': [
                {
                    'idx': 0,
                    'addr': 'S (Divisor)',
                    'val': '{P1, P2}',
                    'tag': 'Obrigatórios'
                },
                {
                    'idx': 1,
                    'addr': 'R (Dividendo)',
                    'val': '(João,P1),(João,P2),(João,P9),(Ana,P1)',
                    'tag': 'Projetado só em (Essn,Pno)'
                },
                {
                    'idx': 2,
                    'addr': 'T2 (Faltantes)',
                    'val': 'Ana falhou em P2',
                    'tag': 'π_Y((T1 × S) - R)'
                },
                {
                    'idx': 3,
                    'addr': 'R ÷ S',
                    'val': '{João}',
                    'tag': 'Extra P9 não desqualifica'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-10',
                'tabLabel': 'Decomposição R ÷ S',
                'badge': 'Universal • ÷',
                'title': 'Execução Passo a Passo de R ÷ S via π, × e −',
                'desc': 'Acompanhe T1, T1 × S, pares faltantes e T1 − T2 para S = {P1, P2}.',
                'kind': '1d',
                'codeLines': [
                    'T1 = pi[Essn](R)                 -- {João, Ana}',
                    'ESP = T1 x S                     -- pares obrigatorios',
                    'T2 = pi[Essn](ESP - R)           -- quem falhou em algum',
                    'RES = T1 - T2                    -- quem cumpriu todos'
                ],
                'steps': [
                    {
                        'line': 0,
                        'vars': {
                            'T1': '{João, Ana}',
                            'S': '{P1, P2}'
                        },
                        'note': 'Candidatos T1 = {João, Ana}; divisor S exige {P1, P2}.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'R',
                                'label': 'Fatos',
                                'val': '(João,P1),(João,P2),(João,P9),(Ana,P1)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 1,
                        'vars': {
                            '|T1 x S|': '4',
                            'faltante': '(Ana, P2)'
                        },
                        'note': '(T1 × S) gera 4 pares; comparando com R, apenas (Ana, P2) está ausente.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'Par 1',
                                'label': 'Em R',
                                'val': '(João, P1)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'Par 2',
                                'label': 'Em R',
                                'val': '(João, P2)',
                                'active': True
                            },
                            {
                                'idx': 2,
                                'addr': 'Par 3',
                                'label': 'Em R',
                                'val': '(Ana, P1)',
                                'active': True
                            },
                            {
                                'idx': 3,
                                'addr': 'Par 4',
                                'label': 'FALTANTE',
                                'val': '(Ana, P2)',
                                'state': 'eof'
                            }
                        ]
                    },
                    {
                        'line': 3,
                        'vars': {
                            'T2': '{Ana}',
                            'RES': '{João}'
                        },
                        'note': 'T2 = {Ana} é subtraído de T1; João vence mesmo tendo alocação extra em P9.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'T2',
                                'label': 'Desqualificado',
                                'val': '{Ana}',
                                'state': 'eof'
                            },
                            {
                                'idx': 1,
                                'addr': 'RES',
                                'label': 'R ÷ S',
                                'val': '{João}',
                                'state': 'modified'
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        'id': 'bd-5-11',
        'num': '5.11',
        'title': 'Projeção Generalizada e Agregação/Agrupamento (ℑ)',
        'pdfRef': 'Elmasri Cap. 6 (6.4, pp. 129-132); Machado Cap. 13 (pp. 291-298)',
        'summary': 'Estenda a Álgebra Relacional básica com expressões aritméticas na lista de projeção e com a operação de agrupamento e funções agregadas ℑ (COUNT, SUM, AVG, MIN, MAX).',
        'conceptHtml': '<p>A álgebra relacional clássica de Codd não realizava cálculos aritméticos sobre valores nem resumia grupos de tuplas. Para suprir essa necessidade prática, foram introduzidas duas extensões (Elmasri 6.4):</p><ul><li><strong>Projeção Generalizada (<code>π<sub>F1, F2, ..., Fn</sub>(R)</code>):</strong> Permite que cada item da lista de projeção seja uma expressão aritmética ou função sobre atributos e constantes da mesma tupla (ex.: <code>π<sub>Pnome, Salario * 1.10</sub>(FUNCIONARIO)</code>), seguida opcionalmente de renomeação com <code>ρ</code>.</li><li><strong>Função Agregada e Agrupamento (<code><sub>&lt;atrib_agrup&gt;</sub> ℑ<sub>&lt;lista_funções&gt;</sub>(R)</code>):</strong> Agrupa as tuplas de <code>R</code> que têm os mesmos valores em <code>&lt;atrib_agrup&gt;</code> e aplica funções agregadas (<code>COUNT</code>, <code>SUM</code>, <code>AVG</code>, <code>MIN</code>, <code>MAX</code>) em cada grupo.</li></ul><p><strong>Regra importante de agrupamento:</strong> Se a lista de atributos de agrupamento à esquerda de <code>ℑ</code> estiver <strong>vazia</strong> (<code>ℑ<sub>COUNT Cpf, AVG Salario</sub>(FUNCIONARIO)</code>), toda a relação <code>R</code> forma um único grupo global, devolvendo exatamente <strong>1 tupla</strong> (mesmo se usada sem <code>GROUP BY</code> em SQL). As duplicatas <em>não</em> são eliminadas antes de agregar, a menos que se faça projeção prévia.</p>',
        'language': 'sql',
        'code': '-- Projecao Generalizada: salario com aumento de 10%\n-- rho[(Nome, Novo_Sal)](pi[Pnome, Salario * 1.10](FUNCIONARIO))\n\n-- Agregacao com agrupamento por departamento (Dno):\n-- rho[(Dno, Qtd, Media_Sal)](Dno F[COUNT Cpf, AVG Salario](FUNCIONARIO))\n\n-- Agregacao global (sem atributo de agrupamento -> 1 tupla):\n-- F[COUNT Cpf, SUM Salario](FUNCIONARIO)\n\n-- Equivalente em SQL:\nSELECT Dno, COUNT(Cpf) AS Qtd, AVG(Salario) AS Media_Sal\nFROM FUNCIONARIO\nGROUP BY Dno;',
        'logicSteps': [
            'Particione as tuplas da relação R em grupos distintos pelos valores dos atributos à esquerda de ℑ.',
            'Calcule cada função agregada (COUNT, SUM, AVG, MIN, MAX) independentemente dentro de cada grupo (ignorando NULLs em SUM/AVG/MIN/MAX/COUNT(col)).',
            'Gere exatamente uma tupla por grupo no resultado, contendo os atributos de agrupamento seguidos dos valores agregados.'
        ],
        'pitfall': 'Aplicar uma projeção <code>π<sub>Dno, Salario</sub>(FUNCIONARIO)</code> <em>antes</em> de calcular <code>SUM(Salario)</code> ou <code>AVG(Salario)</code>! Como <code>π</code> elimina tuplas duplicadas, dois funcionários do mesmo departamento com salários iguais colapsariam em 1 só tupla, distorcendo soma, contagem e média!',
        'memoryDiagram': {
            'caption': 'Operação ℑ particiona tuplas por Dno e colapsa cada partição em 1 única tupla resumo.',
            'cells': [
                {
                    'idx': 0,
                    'addr': 'Grupo D5',
                    'val': 'Salários: [30k, 40k, 30k]',
                    'tag': '3 tuplas no grupo'
                },
                {
                    'idx': 1,
                    'addr': 'Saída D5',
                    'val': '(D5, Qtd=3, Sum=100k)',
                    'tag': '1 tupla resumo'
                },
                {
                    'idx': 2,
                    'addr': 'Grupo D4',
                    'val': 'Salários: [25k]',
                    'tag': '1 tupla no grupo'
                },
                {
                    'idx': 3,
                    'addr': 'Saída D4',
                    'val': '(D4, Qtd=1, Sum=25k)',
                    'tag': '1 tupla resumo'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-11',
                'tabLabel': 'Agrupamento ℑ',
                'badge': 'Estendida • ℑ',
                'title': 'Execução de Dno ℑ COUNT Cpf, AVG Salario (FUNCIONARIO)',
                'desc': 'Veja o particionamento das tuplas por Dno e a preservação de salários repetidos dentro do grupo.',
                'kind': '1d',
                'codeLines': [
                    'FUNC = {(1,5,30k), (2,4,20k), (3,5,30k), (4,5,60k)}',
                    'PARTICIONAR_POR(Dno) -> Grupo 5 (3 tuplas), Grupo 4 (1 tupla)',
                    'RES = Dno F[COUNT Cpf, AVG Salario](FUNC)'
                ],
                'steps': [
                    {
                        'line': 0,
                        'vars': {
                            'tuplas_entrada': '4',
                            'grupos': 'indefinido'
                        },
                        'note': 'Note que as tuplas 1 e 3 têm mesmo Dno=5 e mesmo Salario=30k, mas Cpf distintos.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': '1',
                                'label': 'D5',
                                'val': '(1, D5, 30k)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': '2',
                                'label': 'D4',
                                'val': '(2, D4, 20k)',
                                'active': False
                            },
                            {
                                'idx': 2,
                                'addr': '3',
                                'label': 'D5',
                                'val': '(3, D5, 30k)',
                                'active': True
                            },
                            {
                                'idx': 3,
                                'addr': '4',
                                'label': 'D5',
                                'val': '(4, D5, 60k)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 1,
                        'vars': {
                            'grupo_5': '[30k, 30k, 60k]',
                            'grupo_4': '[20k]'
                        },
                        'note': 'Não há remoção de duplicatas de Salario antes de agregar: ambos os 30k permanecem no Grupo 5.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'Part 5',
                                'label': 'Grupo D5',
                                'val': 'COUNT=3, SUM=120k',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'Part 4',
                                'label': 'Grupo D4',
                                'val': 'COUNT=1, SUM=20k',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 2,
                        'vars': {
                            'tuplas_saida': '2',
                            'media_D5': '40k',
                            'media_D4': '20k'
                        },
                        'note': 'ℑ gera 1 tupla por grupo: (5, 3, 40k) e (4, 1, 20k).',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'Out[0]',
                                'label': 'Dno=5',
                                'val': '(5, 3, 40000)',
                                'state': 'modified'
                            },
                            {
                                'idx': 1,
                                'addr': 'Out[1]',
                                'label': 'Dno=4',
                                'val': '(4, 1, 20000)',
                                'state': 'modified'
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        'id': 'bd-5-12',
        'num': '5.12',
        'title': 'Junções Externas (LEFT, RIGHT, FULL) e Semijunção',
        'pdfRef': 'Elmasri Cap. 6 (6.4, pp. 132-134); Machado Cap. 13 (pp. 299-302)',
        'summary': 'Preserve tuplas sem correspondência preenchendo atributos ausentes com NULL usando junções externas (⟕, ⟖, ⟗) e filtre tuplas casadas sem duplicar colunas com a semijunção (⋉).',
        'conceptHtml': '<p>Na junção interna comum (<code>⋈</code>), tuplas de <code>R</code> ou de <code>S</code> que não possuem par na outra relação (ou possuem <code>NULL</code> na chave) são descartadas. Para manter essas tuplas no resultado, utilizam-se as <strong>Junções Externas (<em>Outer Joins</em>)</strong>:</p><ul><li><strong>Junção Externa à Esquerda (<code>R ⟕ S</code> / <code>LEFT OUTER JOIN</code>):</strong> Mantém <em>todas</em> as tuplas de <code>R</code>; quando não há par em <code>S</code>, preenche os atributos de <code>S</code> com <code>NULL</code>.</li><li><strong>Junção Externa à Direita (<code>R ⟖ S</code> / <code>RIGHT OUTER JOIN</code>):</strong> Mantém <em>todas</em> as tuplas de <code>S</code>; atributos sem par em <code>R</code> recebem <code>NULL</code>.</li><li><strong>Junção Externa Completa (<code>R ⟗ S</code> / <code>FULL OUTER JOIN</code>):</strong> Mantém todas as tuplas de <code>R</code> e de <code>S</code>, preenchendo com <code>NULL</code> em ambos os lados quando não há correspondência.</li></ul><p><strong>Semijunção (<code>R ⋉<sub>θ</sub> S</code>):</strong> Retorna apenas as tuplas de <code>R</code> que possuem ao menos um par em <code>S</code> segundo <code>θ</code>, mas <strong>mantém apenas os atributos de <code>R</code></strong> (equivale a <code>π<sub>Atribs(R)</sub>(R ⋈<sub>θ</sub> S)</code>). Muito usada em bancos distribuídos para reduzir tráfego de rede.</p>',
        'language': 'sql',
        'code': '-- Junção Externa à Esquerda: todos os funcionarios e seus dependentes (se houver)\n-- FUNCIONARIO LEFT_OUTER_JOIN[Cpf = Essn] DEPENDENTE\n\n-- Semijunção: funcionarios que possuem ao menos 1 dependente (so colunas de F)\n-- FUNCIONARIO SEMIJOIN[Cpf = Essn] DEPENDENTE  ===  pi[Atribs(F)](F bowtie[Cpf=Essn] D)\n\n-- Equivalente em SQL (SQLite):\nSELECT F.Pnome, D.Nome_dependente\nFROM FUNCIONARIO AS F\nLEFT OUTER JOIN DEPENDENTE AS D ON F.Cpf = D.Essn;',
        'logicSteps': [
            'Escolha LEFT (⟕) quando quiser preservar todos os registros da tabela principal à esquerda, mesmo sem filhos na tabela da direita.',
            'Preencha todas as colunas do lado oposto com NULL quando uma tupla preservada não tiver correspondência.',
            'Use Semijunção (⋉) quando precisar apenas filtrar R pela existência de par em S (em SQL, equivale a EXISTS / IN sem multiplicar linhas de R).'
        ],
        'pitfall': "Em SQL, colocar um filtro sobre a tabela da direita na cláusula <code>WHERE</code> após um <code>LEFT JOIN</code> (ex.: <code>WHERE D.Sexo = 'F'</code>)! Como as tuplas sem dependente têm <code>D.Sexo = NULL</code>, o <code>WHERE</code> as elimina e converte silenciosamente o <code>LEFT JOIN</code> em um <code>INNER JOIN</code>! Condições da tabela externa devem ir no <code>ON</code>.",
        'memoryDiagram': {
            'caption': 'Comparação entre INNER (⋈), LEFT (⟕), FULL (⟗) e Semijunção (⋉).',
            'cells': [
                {
                    'idx': 0,
                    'addr': 'INNER ⋈',
                    'val': 'Só pares casados',
                    'tag': 'Descarta órfãos'
                },
                {
                    'idx': 1,
                    'addr': 'LEFT ⟕',
                    'val': 'Todo R + NULL em S',
                    'tag': '|R ⟕ S| >= |R|'
                },
                {
                    'idx': 2,
                    'addr': 'FULL ⟗',
                    'val': 'Todo R e todo S',
                    'tag': 'NULL nos dois lados'
                },
                {
                    'idx': 3,
                    'addr': 'SEMI ⋉',
                    'val': 'R que casa (sem cols S)',
                    'tag': 'Elimina dup de R'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-12',
                'tabLabel': 'LEFT vs SEMIJOIN',
                'badge': 'Estendida • ⟕ / ⋉',
                'title': 'Preservação de Tuplas em ⟕ e Filtragem em ⋉',
                'desc': 'Compare o destino de Ana (sem dependente) e João (com 2 dependentes) em LEFT JOIN e Semijunção.',
                'kind': '1d',
                'codeLines': [
                    'F = {(111, João), (222, Ana)}',
                    'D = {(111, Lucas), (111, Lia)}',
                    'L = F left_outer_join[Cpf=Essn] D',
                    'S = F semijoin[Cpf=Essn] D'
                ],
                'steps': [
                    {
                        'line': 0,
                        'vars': {
                            'F': 'João, Ana',
                            'D': '2 deps de João'
                        },
                        'note': 'João tem 2 dependentes; Ana não possui nenhum dependente.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'F[0]',
                                'label': 'João',
                                'val': '(111, João)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'F[1]',
                                'label': 'Ana',
                                'val': '(222, Ana)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 2,
                        'vars': {
                            '|L|': '3',
                            'grau_L': '4'
                        },
                        'note': 'LEFT OUTER JOIN multiplica João (2 linhas) e preserva Ana preenchida com NULL.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'L[0]',
                                'label': 'Casado',
                                'val': '(111, João, 111, Lucas)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'L[1]',
                                'label': 'Casado',
                                'val': '(111, João, 111, Lia)',
                                'active': True
                            },
                            {
                                'idx': 2,
                                'addr': 'L[2]',
                                'label': 'Preservada',
                                'val': '(222, Ana, NULL, NULL)',
                                'state': 'modified'
                            }
                        ]
                    },
                    {
                        'line': 3,
                        'vars': {
                            '|S|': '1',
                            'grau_S': '2'
                        },
                        'note': 'Semijunção retém apenas colunas de F sem duplicar João e descarta Ana.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'S[0]',
                                'label': 'Semijunção',
                                'val': '(111, João)',
                                'state': 'modified'
                            },
                            {
                                'idx': 1,
                                'addr': 'Fora',
                                'label': 'Sem par',
                                'val': '(222, Ana)',
                                'state': 'eof'
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        'id': 'bd-5-13',
        'num': '5.13',
        'title': 'Resolução de Consultas Completas na Base EMPRESA',
        'pdfRef': 'Elmasri Cap. 6 (6.5, pp. 134-135); Machado Cap. 13 (pp. 285-290)',
        'summary': 'Integre seleção, projeção, junção, união, diferença e agregação na resolução sistemática de consultas reais sobre o esquema clássico EMPRESA de Elmasri.',
        'conceptHtml': '<p>A base de dados <strong>EMPRESA</strong> (Elmasri Cap. 3 e 6) é a referência universal das provas e laboratórios de Banco de Dados. Suas 6 tabelas principais são:</p><ul><li><code>FUNCIONARIO(Pnome, Minicial, Unome, Cpf, Datanasc, Endereco, Sexo, Salario, Cpf_supervisor, Dno)</code></li><li><code>DEPARTAMENTO(Dnome, Dnumero, Cpf_gerente, Data_inicio_gerente)</code></li><li><code>LOCALIZACOES_DEP(Dnumero, Dlocal)</code></li><li><code>PROJETO(Pnome, Pnumero, Plocal, Dnum)</code></li><li><code>TRABALHA_EM(Essn, Pno, Horas)</code></li><li><code>DEPENDENTE(Essn, Nome_dependente, Sexo, Datanasc, Parentesco)</code></li></ul><p><strong>Método em 4 passos para resolver qualquer enunciado complexo:</strong> (1) Mapeie as tabelas necessárias e suas chaves de junção (<code>Dno=Dnumero</code>, <code>Cpf=Essn</code>, <code>Pno=Pnumero</code>, <code>Cpf_supervisor=Cpf</code>); (2) Aplique as seleções (<code>σ</code>) o mais cedo possível; (3) Escolha o operador lógico certo para o quantificador (<code>∪</code> para OU, <code>∩</code> para E simultâneo, <code>−</code> para NÃO/EXCETO, <code>÷</code> para TODOS); (4) Projete (<code>π</code>) apenas os atributos pedidos no enunciado.</p>',
        'language': 'sql',
        'code': '-- Consulta classica (Elmasri 6.5 Q3): nomes dos funcionarios que trabalham\n-- em TODOS os projetos controlados pelo departamento numero 5.\n-- DEPT5_PROJS <- rho[(Pno)](pi[Pnumero](sigma[Dnum = 5](PROJETO)))\n-- EMP_PROJ    <- pi[Essn, Pno](TRABALHA_EM)\n-- RESULT_CPFS <- EMP_PROJ ÷ DEPT5_PROJS\n-- RESULT      <- pi[Pnome, Unome](RESULT_CPFS bowtie[Essn = Cpf] FUNCIONARIO)\n\n-- Consulta classica (Elmasri 6.5 Q7): gerentes que possuem ao menos 1 dependente.\n-- GERENTES   <- pi[Cpf_gerente](DEPARTAMENTO)\n-- COM_DEP    <- pi[Essn](DEPENDENTE)\n-- GER_C_DEP  <- GERENTES ∩ COM_DEP\n-- pi[Pnome, Unome](GER_C_DEP bowtie[Cpf_gerente = Cpf] FUNCIONARIO)\n\nSELECT DISTINCT F.Pnome, F.Unome\nFROM DEPARTAMENTO AS D\nJOIN DEPENDENTE AS DEP ON D.Cpf_gerente = DEP.Essn\nJOIN FUNCIONARIO AS F ON D.Cpf_gerente = F.Cpf;',
        'logicSteps': [
            'Desenhe o caminho de navegação das chaves estrangeiras no esquema EMPRESA antes de escrever a expressão.',
            'Nunca tente juntar tabelas apenas porque compartilham um atributo não-chave (ex.: Sexo entre FUNCIONARIO e DEPENDENTE); junte sempre via PK=FK (Cpf=Essn).',
            'Quebre consultas longas em relações intermediárias (TEMP1 ← ..., TEMP2 ← ...) para garantir clareza e evitar erros de parênteses.'
        ],
        'pitfall': 'Misturar as FKs de departamento na base EMPRESA: em <code>FUNCIONARIO</code> a FK é <code>Dno</code>, em <code>PROJETO</code> é <code>Dnum</code> e em <code>DEPARTAMENTO</code> / <code>LOCALIZACOES_DEP</code> a PK é <code>Dnumero</code>. Além disso, na junção de <code>FUNCIONARIO</code> com <code>DEPENDENTE</code>, lembre-se de ligar <code>Cpf = Essn</code> (e não <code>Sexo = Sexo</code>!).',
        'memoryDiagram': {
            'caption': 'Mapa de chaves da base EMPRESA para ligações seguras sem produtos cartesianos acidentais.',
            'cells': [
                {
                    'idx': 0,
                    'addr': 'FUNC <-> DEP',
                    'val': 'F.Dno = D.Dnumero',
                    'tag': 'Lotação'
                },
                {
                    'idx': 1,
                    'addr': 'DEP <-> FUNC',
                    'val': 'D.Cpf_gerente = F.Cpf',
                    'tag': 'Gerência'
                },
                {
                    'idx': 2,
                    'addr': 'TRAB <-> PROJ',
                    'val': 'T.Essn=F.Cpf ∧ T.Pno=P.Pnumero',
                    'tag': 'Alocação N:M'
                },
                {
                    'idx': 3,
                    'addr': 'AUTOJUNÇÃO',
                    'val': 'F.Cpf_supervisor = S.Cpf',
                    'tag': 'Supervisão (ρ)'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-13',
                'tabLabel': 'EMPRESA Q7',
                'badge': 'Caso Real • EMPRESA',
                'title': 'Rastreamento: Gerentes com pelo menos um Dependente',
                'desc': 'Acompanhe a interseção de conjuntos de CPFs seguida da junção final para recuperar os nomes.',
                'kind': '1d',
                'codeLines': [
                    'GER = pi[Cpf_gerente](DEPARTAMENTO)',
                    'DEP = pi[Essn](DEPENDENTE)',
                    'INTER = GER ∩ DEP',
                    'RES = pi[Pnome, Unome](INTER bowtie[Cpf_gerente = Cpf] FUNCIONARIO)'
                ],
                'steps': [
                    {
                        'line': 0,
                        'vars': {
                            'GER': '{333, 888, 987}'
                        },
                        'note': 'DEPARTAMENTO projeta os CPFs dos 3 gerentes: 333, 888 e 987.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'D1',
                                'label': 'Gerente',
                                'val': '333 (Pesquisa)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'D2',
                                'label': 'Gerente',
                                'val': '888 (Matriz)',
                                'active': True
                            },
                            {
                                'idx': 2,
                                'addr': 'D3',
                                'label': 'Gerente',
                                'val': '987 (Admin)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 2,
                        'vars': {
                            'DEP': '{333, 987, 123}',
                            'INTER': '{333, 987}'
                        },
                        'note': 'Interseção retém apenas 333 e 987 (888 não tem dependentes).',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'OK',
                                'label': 'Em GER e DEP',
                                'val': '333',
                                'state': 'modified'
                            },
                            {
                                'idx': 1,
                                'addr': 'Fora',
                                'label': 'Só em GER',
                                'val': '888',
                                'state': 'eof'
                            },
                            {
                                'idx': 2,
                                'addr': 'OK',
                                'label': 'Em GER e DEP',
                                'val': '987',
                                'state': 'modified'
                            }
                        ]
                    },
                    {
                        'line': 3,
                        'vars': {
                            '|RES|': '2'
                        },
                        'note': 'Junção final com FUNCIONARIO busca os nomes legíveis dos dois CPFs sobreviventes.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'RES[0]',
                                'label': '333',
                                'val': '(Fernando, Wong)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'RES[1]',
                                'label': '987',
                                'val': '(Jennifer, Wallace)',
                                'active': True
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        'id': 'bd-5-14',
        'num': '5.14',
        'title': 'Árvores de Consulta e Heurísticas de Otimização (Empurrar σ e π)',
        'pdfRef': 'Elmasri Cap. 19 (19.1 & 19.7, pp. 478, 491-497)',
        'summary': 'Converta expressões algébricas em árvores de consulta (Query Trees) e aplique equivalências algébricas heurísticas — empurrar σ e π para baixo e trocar σ+× por ⋈ — para reduzir drasticamente o custo intermediário.',
        'conceptHtml': '<p>Uma <strong>Árvore de Consulta (<em>Query Tree</em>)</strong> representa graficamente uma expressão de Álgebra Relacional: os <strong>nós folha</strong> são as relações armazenadas no banco, os <strong>nós internos</strong> são os operadores algébricos e a <strong>raiz</strong> entrega o resultado final (executada de baixo para cima).</p><p>Quando o compilador SQL traduz uma consulta diretamente, ele gera uma <strong>árvore canônica ingênua</strong> (produto cartesiano das tabelas do <code>FROM</code> na base, seleção do <code>WHERE</code> no meio e projeção do <code>SELECT</code> no topo), cujo custo pode ser proibitivo. O Otimizador de Consultas aplica então <strong>heurísticas de equivalência algébrica</strong> (Elmasri 19.7):</p><ol><li><strong>Quebrar conjunções:</strong> Dividir <code>σ<sub>c1 ∧ c2</sub>(R)</code> em cascata <code>σ<sub>c1</sub>(σ<sub>c2</sub>(R))</code> para mover cada filtro separadamente.</li><li><strong>Empurrar Seleções (<em>Push-down σ</em>):</strong> Mover <code>σ</code> o mais próximo possível das folhas (antes de junções e produtos), reduzindo o número de linhas trafegadas.</li><li><strong>Substituir <code>σ<sub>c</sub>(R × S)</code> por Junção <code>R ⋈<sub>c</sub> S</code></strong> e reordenar as junções executando primeiro as mais restritivas (menor resultado intermediário).</li><li><strong>Empurrar Projeções (<em>Push-down π</em>):</strong> Inserir projeções intermediárias logo acima das folhas/junções mantendo apenas os atributos pedidos na saída e os necessários em junções/filtros acima, reduzindo a largura (grau) das tuplas em memória.</li></ol>',
        'language': 'sql',
        'code': "-- Arvore Canônica (LENTA: faz produto cartesiano total antes de filtrar!):\n-- pi[Pnome](sigma[Dnum=5 AND Pnumero=Pno AND Cpf=Essn AND Unome='Silva']((PROJETO x TRABALHA_EM) x FUNCIONARIO))\n\n-- Arvore Otimizada (Empurrar sigma + converter em juncao + empurrar pi):\n-- P1 <- pi[Pnumero](sigma[Dnum = 5](PROJETO))\n-- F1 <- pi[Cpf, Pnome](sigma[Unome = 'Silva'](FUNCIONARIO))\n-- T1 <- pi[Essn, Pno](TRABALHA_EM)\n-- RES <- pi[Pnome]((P1 bowtie[Pnumero=Pno] T1) bowtie[Essn=Cpf] F1)\n\nSELECT DISTINCT F.Pnome\nFROM PROJETO AS P\nJOIN TRABALHA_EM AS T ON P.Pnumero = T.Pno\nJOIN FUNCIONARIO AS F ON T.Essn = F.Cpf\nWHERE P.Dnum = 5 AND F.Unome = 'Silva';",
        'logicSteps': [
            'Desmonte predicados AND em seleções individuais e empurre cada σ para o ramo da tabela dona dos atributos citados.',
            'Combine os predicados de ligação (PK=FK) com os produtos cartesianos (×) para formar nós de junção (⋈).',
            'Execute primeiro a junção envolvendo o ramo já filtrado por σ mais seletivo e insira π intermediárias descartando colunas mortas (como Endereco ou Datanasc).'
        ],
        'pitfall': 'Ao empurrar <code>π</code> para baixo (<em>projection push-down</em>), esquecer de manter na lista intermediária os <strong>atributos de junção ou de seleções superiores</strong>! Se você eliminar <code>Cpf</code> na projeção de <code>FUNCIONARIO</code> antes de juntar com <code>TRABALHA_EM</code>, a junção superior <code>Cpf = Essn</code> quebrará por coluna inexistente.',
        'memoryDiagram': {
            'caption': 'Heurística de otimização reduz volume intermediário antes de cada junção (linhas via σ, colunas via π).',
            'cells': [
                {
                    'idx': 0,
                    'addr': 'Canônica',
                    'val': '|P|×|T|×|F| = 1.000.000 pares',
                    'tag': 'Produto cartesiano bruto'
                },
                {
                    'idx': 1,
                    'addr': 'Push σ',
                    'val': '|P1|=3, |F1|=2 -> poucas junções',
                    'tag': 'Menos linhas'
                },
                {
                    'idx': 2,
                    'addr': '⋈ no lugar ×',
                    'val': 'Usa índice / hash join',
                    'tag': 'Evita pares espúrios'
                },
                {
                    'idx': 3,
                    'addr': 'Push π',
                    'val': 'Só (Cpf, Pnome), (Essn, Pno)',
                    'tag': 'Menos bytes/tupla em RAM'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-14',
                'tabLabel': 'Push-Down σ e π',
                'badge': 'Otimizador • Cap. 19',
                'title': 'Redução de Tuplas Intermediárias na Árvore de Consulta',
                'desc': 'Compare o volume de tuplas trafegadas entre a árvore canônica ingênua e a árvore otimizada.',
                'kind': '1d',
                'codeLines': [
                    '-- Base: |PROJ|=20, |TRAB|=100, |FUNC|=50',
                    'CANONICA: (PROJ x TRAB) x FUNC -> 100.000 tuplas antes do sigma!',
                    "OTIMIZADA: P1=sigma[Dnum=5](PROJ) [4] | F1=sigma[Unome='Silva'](FUNC) [2]",
                    'JUNCAO: (F1 bowtie[Cpf=Essn] T1) bowtie[Pno=Pnumero] P1 -> ~4 tuplas!'
                ],
                'steps': [
                    {
                        'line': 1,
                        'vars': {
                            'tuplas_intermediarias': '100.000',
                            'largura': 'todas colunas'
                        },
                        'note': 'Na árvore canônica, (20 × 100) × 50 gera 100.000 combinações na memória antes do primeiro filtro.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'Ingênua',
                                'label': 'Custo ×',
                                'val': '100.000 tuplas',
                                'state': 'eof'
                            }
                        ]
                    },
                    {
                        'line': 2,
                        'vars': {
                            '|P1|': '4 (2 cols)',
                            '|F1|': '2 (2 cols)',
                            '|T1|': '100 (2 cols)'
                        },
                        'note': 'Empurrando σ e π para as folhas, FUNC encolhe de 50 para 2 tuplas estreitas e PROJ de 20 para 4.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'P1',
                                'label': 'σ + π',
                                'val': '4 tuplas (Pnumero)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'F1',
                                'label': 'σ + π',
                                'val': '2 tuplas (Cpf, Pnome)',
                                'active': True
                            },
                            {
                                'idx': 2,
                                'addr': 'T1',
                                'label': 'π',
                                'val': '100 tuplas (Essn, Pno)',
                                'active': False
                            }
                        ]
                    },
                    {
                        'line': 3,
                        'vars': {
                            'ordem_juncao': '(F1 ⋈ T1) ⋈ P1',
                            'tuplas_finais': '~2 a 4'
                        },
                        'note': 'Executando primeiro a junção com o menor operando (F1, 2 tuplas), o fluxo inteiro cai de 100.000 para ~4 tuplas!',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'F1 ⋈ T1',
                                'label': 'Passo 1',
                                'val': '~4 tuplas',
                                'state': 'modified'
                            },
                            {
                                'idx': 1,
                                'addr': '⋈ P1',
                                'label': 'Saída',
                                'val': '1-2 nomes',
                                'state': 'modified'
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        'id': 'bd-5-15',
        'num': '5.15',
        'title': 'Tradução Sistemática Álgebra Relacional <-> SQL',
        'pdfRef': 'Elmasri Cap. 6 (6.1-6.5, pp. 116-135) & Cap. 19 (19.1, p. 478)',
        'summary': 'Domine o dicionário bidirecional completo entre Álgebra Relacional e SQL (incluindo blocos SELECT-FROM-WHERE, GROUP BY, UNION/INTERSECT/EXCEPT e divisão via NOT EXISTS).',
        'conceptHtml': '<p>Todo bloco SQL padrão é compilado internamente pelo SGBD em uma expressão de <strong>Álgebra Relacional</strong> (Elmasri Cap. 19.1), e vice-versa. Dominar a tradução exata nos dois sentidos é a habilidade central da Frente BD II:</p><ul><li><code>σ<sub>cond</sub>(R)</code> ↔ <code>SELECT * FROM R WHERE cond</code></li><li><code>π<sub>cols</sub>(R)</code> ↔ <code>SELECT DISTINCT cols FROM R</code> (atenção ao <code>DISTINCT</code>!)</li><li><code>R ⋈<sub>cond</sub> S</code> ↔ <code>SELECT * FROM R INNER JOIN S ON cond</code></li><li><code>R ∪ S</code> / <code>R ∩ S</code> / <code>R − S</code> ↔ <code>UNION</code> / <code>INTERSECT</code> / <code>EXCEPT</code> (em SQLite/PostgreSQL; em MySQL antigo usa-se <code>NOT IN</code> / <code>NOT EXISTS</code> para diferença).</li><li><code><sub>G</sub> ℑ<sub>F</sub>(R)</code> ↔ <code>SELECT G, F FROM R GROUP BY G</code> (e uma seleção <code>σ</code> logo acima de <code>ℑ</code> traduz-se para <code>HAVING</code>!).</li><li><code>R ÷ S</code> ↔ Dupla negação correlacionada com <code>NOT EXISTS</code> em SQL.</li></ul>',
        'language': 'sql',
        'code': '-- Bloco SQL completo com filtragem, juncao, agrupamento e filtro de grupo:\nSELECT P.Pnumero, P.Pnome, COUNT(T.Essn) AS Qtd_Funcs\nFROM PROJETO AS P\nJOIN TRABALHA_EM AS T ON P.Pnumero = T.Pno\nWHERE P.Dnum = 5\nGROUP BY P.Pnumero, P.Pnome\nHAVING COUNT(T.Essn) > 2;\n\n-- Traducao fiel para Algebra Relacional (de dentro para fora):\n-- R1 <- sigma[Dnum = 5](PROJETO) bowtie[Pnumero = Pno] TRABALHA_EM\n-- R2 <- (Pnumero, Pnome) F[COUNT Essn -> Qtd_Funcs](R1)\n-- RES <- sigma[Qtd_Funcs > 2](R2)   -- HAVING vira sigma APOS o agrupamento F!',
        'logicSteps': [
            'Na ida SQL -> Álgebra, siga a ordem lógica de execução da SQL: FROM/JOIN (×/⋈) -> WHERE (σ antes do grupo) -> GROUP BY (ℑ) -> HAVING (σ após ℑ) -> SELECT DISTINCT (π).',
            'Na volta Álgebra -> SQL, converta cada operador de conjunto (∪, ∩, −) em UNION/INTERSECT/EXCEPT (ou EXISTS/NOT EXISTS) preservando a semântica de conjunto com DISTINCT.',
            'Para divisão (÷), escreva o padrão duplo NOT EXISTS garantindo que o divisor não contenha linhas sem correspondência no dividendo.'
        ],
        'pitfall': 'Confundir a ordem de tradução de <code>WHERE</code> e <code>HAVING</code>: em Álgebra Relacional, o <code>WHERE</code> é um <code>σ</code> aplicado <strong>antes</strong> da operação de agrupamento <code>ℑ</code> (filtra tuplas individuais), enquanto o <code>HAVING</code> é um <code>σ</code> aplicado <strong>depois</strong> de <code>ℑ</code> (filtra grupos já agregados)!',
        'memoryDiagram': {
            'caption': 'Pipeline de equivalência bidirecional entre cláusulas SQL e operadores da Álgebra Relacional.',
            'cells': [
                {
                    'idx': 0,
                    'addr': 'FROM / JOIN',
                    'val': '× / ⋈ / ⟕',
                    'tag': '1º estágio lógico'
                },
                {
                    'idx': 1,
                    'addr': 'WHERE',
                    'val': 'σ (pré-grupo)',
                    'tag': '2º estágio lógico'
                },
                {
                    'idx': 2,
                    'addr': 'GROUP BY',
                    'val': 'ℑ (agregação)',
                    'tag': '3º estágio lógico'
                },
                {
                    'idx': 3,
                    'addr': 'HAVING / SELECT',
                    'val': 'σ (pós-grupo) -> π',
                    'tag': '4º e 5º estágios'
                }
            ]
        },
        'tracers': [
            {
                'id': 'tr-bd-5-15',
                'tabLabel': 'SQL -> Álgebra',
                'badge': 'Tradução • 5 estágios',
                'title': 'Ordem Lógica SQL -> Álgebra (WHERE vs HAVING)',
                'desc': 'Acompanhe a tradução de uma consulta SQL com JOIN, WHERE, GROUP BY, HAVING e SELECT DISTINCT.',
                'kind': '1d',
                'codeLines': [
                    'R1 = sigma[Dnum=5](PROJETO) bowtie[Pnumero=Pno] TRABALHA_EM',
                    'R2 = (Pnumero, Pnome) F[COUNT Essn -> Qtd](R1)',
                    'R3 = sigma[Qtd > 2](R2)   -- HAVING',
                    'RES = pi[Pnumero, Pnome, Qtd](R3)'
                ],
                'steps': [
                    {
                        'line': 0,
                        'vars': {
                            'estagio': 'FROM + JOIN + WHERE',
                            'tuplas': '5'
                        },
                        'note': 'WHERE Dnum=5 e JOIN acontecem antes de qualquer contagem.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'P1',
                                'label': 'Grupo P1',
                                'val': '3 alocações',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'P2',
                                'label': 'Grupo P2',
                                'val': '2 alocações',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 1,
                        'vars': {
                            'estagio': 'GROUP BY (ℑ)',
                            'grupos': '2'
                        },
                        'note': 'ℑ reduz P1 a Qtd=3 e P2 a Qtd=2.',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'G1',
                                'label': 'P1',
                                'val': '(1, ProdX, Qtd=3)',
                                'active': True
                            },
                            {
                                'idx': 1,
                                'addr': 'G2',
                                'label': 'P2',
                                'val': '(2, ProdY, Qtd=2)',
                                'active': True
                            }
                        ]
                    },
                    {
                        'line': 2,
                        'vars': {
                            'estagio': 'HAVING (σ pós-ℑ)',
                            'sobreviventes': '1'
                        },
                        'note': 'HAVING Qtd > 2 atua após ℑ, descartando P2 (Qtd=2) e mantendo P1 (Qtd=3).',
                        'cells': [
                            {
                                'idx': 0,
                                'addr': 'OK',
                                'label': 'P1',
                                'val': '(1, ProdX, Qtd=3)',
                                'state': 'modified'
                            },
                            {
                                'idx': 1,
                                'addr': 'Fora',
                                'label': 'P2',
                                'val': '(2, ProdY, Qtd=2)',
                                'state': 'eof'
                            }
                        ]
                    }
                ]
            }
        ]
    }
]

MCQS_BD5 = [
    {
        'id': 'bd-alg-q1',
        'category': 'bd-algebra',
        'subtopic': '5.1 Fundamentos e Fechamento',
        'level': 'Básico',
        'title': 'Linguagem procedural e propriedade de fechamento',
        'stem': 'Por que a Álgebra Relacional é classificada como uma linguagem procedural e o que garante a propriedade de fechamento relacional?',
        'code': '',
        'options': [
            'Ela especifica uma sequência de operações que descreve como calcular o resultado; o fechamento garante que toda operação recebe relações e produz uma nova relação, permitindo compor expressões.',
            'Ela descreve apenas o que se deseja obter sem ordem de passos; o fechamento garante que cada tabela tenha chave primária.',
            'Ela altera fisicamente as tabelas armazenadas no disco a cada operação unária.',
            'Ela permite executar loops WHILE e cursores procedurais nativos sobre tuplas em C.',
            'O fechamento garante que toda consulta devolve no máximo uma única tupla escalar.'
        ],
        'correct': 0,
        'gabaritoResumo': 'Letra A: a Álgebra Relacional é procedural (especifica a sequência de operadores) e fechada (entrada e saída são relações).',
        'steps': [
            'Linguagem procedural: indica a ordem das operações para construir a resposta (diferente do Cálculo Relacional declarativo).',
            'Fechamento (closure): saída de qualquer operador é uma nova relação, que pode ser argumento do operador seguinte.'
        ],
        'optionExplanations': [
            'Correta: define exatamente o caráter procedural e o fechamento das operações relacionais.',
            "Incorreta: descrever apenas 'o que' sem ordem é característica de linguagens declarativas (Cálculo Relacional / SQL).",
            'Incorreta: operações de consulta não modificam as relações de base armazenadas.',
            'Incorreta: a Álgebra Relacional opera sobre conjuntos de tuplas, sem laços WHILE.',
            'Incorreta: o resultado é uma relação que pode ter zero, uma ou muitas tuplas.'
        ],
        'solutionCode': '-- Composicao fechada:\n-- pi[Pnome](sigma[Dno = 5](FUNCIONARIO))'
    },
    {
        'id': 'bd-alg-q2',
        'category': 'bd-algebra',
        'subtopic': '5.1 Conjunto Completo de Operações',
        'level': 'Intermediário',
        'title': 'Conjunto mínimo completo da Álgebra Relacional',
        'stem': 'Qual conjunto de operadores da Álgebra Relacional forma um conjunto funcionalmente completo (suficiente para expressar todas as demais operações algébricas básicas)?',
        'code': '',
        'options': [
            '{σ, π, ∩, ⋈, ÷}',
            '{σ, π, ∪, −, ×}',
            '{σ, ∪, ∩, *, ÷}',
            '{π, ρ, ⋈, ⟕, ℑ}',
            '{σ, π, ∪, ∩, *}'
        ],
        'correct': 1,
        'gabaritoResumo': 'Letra B: {σ, π, ∪, −, ×} forma o conjunto mínimo completo; ∩, ⋈ e ÷ são derivados dessas cinco primitivas.',
        'steps': [
            'Interseção deriva da diferença: R ∩ S = R − (R − S).',
            'Junção deriva de produto cartesiano + seleção: R ⋈_θ S = σ_θ(R × S).',
            'Divisão deriva de π, × e −: R ÷ S = π_Y(R) − π_Y((π_Y(R) × S) − R).'
        ],
        'optionExplanations': [
            'Incorreta: sem diferença (−) e união (∪) não é possível expressar negação ou união de conjuntos.',
            'Correta: as 5 operações primitivas independentes da Álgebra Relacional (Elmasri Cap. 6.3).',
            'Incorreta: falta projeção (π) e diferença (−).',
            'Incorreta: falta seleção (σ), união (∪) e diferença (−).',
            'Incorreta: sem diferença (−), não se expressam consultas de negação nem divisão.'
        ],
        'solutionCode': '-- R inter S = R - (R - S)\n-- R bowtie[c] S = sigma[c](R x S)'
    },
    {
        'id': 'bd-alg-q3',
        'category': 'bd-algebra',
        'subtopic': '5.2 Operação de Seleção (σ)',
        'level': 'Básico',
        'title': 'Efeito da Seleção (σ) no grau e cardinalidade',
        'stem': 'Considere uma relação R com 8 atributos e 50 tuplas. Após executar a operação `σ[Salario >= 3000](R)`, o que se pode afirmar com certeza sobre a relação resultante?',
        'code': '',
        'options': [
            'Terá menos de 8 atributos e exatamente 50 tuplas.',
            'Terá 1 atributo (Salario) e no máximo 50 tuplas.',
            'Terá exatamente 8 atributos e entre 0 e 50 tuplas.',
            'Terá 8 atributos e pelo menos 1 tupla.',
            'Terá 8 atributos, podendo ultrapassar 50 tuplas se houver salários repetidos.'
        ],
        'correct': 2,
        'gabaritoResumo': 'Letra C: a seleção σ preserva todas as colunas (grau = 8) e filtra apenas linhas (0 <= |σ(R)| <= 50).',
        'steps': [
            'σ realiza um filtro horizontal: mantém o esquema intacto (grau permanece 8).',
            'Nenhuma tupla nova é criada; se nenhuma atender ao predicado, retorna 0 tuplas; se todas atenderem, retorna 50.'
        ],
        'optionExplanations': [
            'Incorreta: σ nunca remove atributos.',
            'Incorreta: selecionar por Salario não projeta apenas Salario.',
            'Correta: grau idêntico ao de R (8) e cardinalidade limitada entre 0 e |R| (50).',
            'Incorreta: o resultado pode ser vazio (0 tuplas) se ninguém ganhar >= 3000.',
            'Incorreta: seleção é subconjunto de R, jamais aumenta o número de tuplas.'
        ],
        'solutionCode': 'SELECT * FROM R WHERE Salario >= 3000;'
    },
    {
        'id': 'bd-alg-q4',
        'category': 'bd-algebra',
        'subtopic': '5.2 Operação de Seleção (σ)',
        'level': 'Intermediário',
        'title': 'Comutatividade de seleções em cascata',
        'stem': 'Qual equivalência algébrica é SEMPRE verdadeira para quaisquer condições booleanas `c1` e `c2` sobre uma relação `R`?',
        'code': '',
        'options': [
            'σ[c1](σ[c2](R)) ≡ σ[c1 OR c2](R)',
            'σ[c1](R) − σ[c2](R) ≡ σ[c2](R) − σ[c1](R)',
            'σ[c1](π[L](R)) ≡ π[L](σ[c1](R)) sempre, mesmo que c1 use atributo fora de L',
            'σ[c1](σ[c2](R)) ≡ σ[c2](σ[c1](R)) ≡ σ[c1 AND c2](R)',
            'σ[c1 OR c2](R) ≡ σ[c1](σ[c2](R))'
        ],
        'correct': 3,
        'gabaritoResumo': 'Letra D: a seleção é comutativa e uma cascata de seleções equivale à conjunção (AND) das condições.',
        'steps': [
            'Para uma tupla sobreviver a σ[c1](σ[c2](R)), ela precisa satisfazer c2 e também satisfazer c1.',
            'Como ∧ (AND) é comutativo, a ordem entre σ[c1] e σ[c2] não altera o resultado.'
        ],
        'optionExplanations': [
            'Incorreta: cascata exige ambas as condições (AND), enquanto OR exigiria união (∪).',
            'Incorreta: diferença não é comutativa.',
            'Incorreta: se c1 referencia um atributo que não está em L, a expressão da esquerda é inválida.',
            'Correta: propriedade fundamental de comutatividade e combinação de σ (Elmasri 6.1.1).',
            'Incorreta: OR equivale a σ[c1](R) ∪ σ[c2](R), não à composição.'
        ],
        'solutionCode': '-- Cascata = AND:\nSELECT * FROM R WHERE c1 AND c2;'
    },
    {
        'id': 'bd-alg-q5',
        'category': 'bd-algebra',
        'subtopic': '5.3 Projeção (π) e Duplicatas',
        'level': 'Básico',
        'title': 'Eliminação de duplicatas na Projeção (π)',
        'stem': "Dada a relação `FUNCIONARIO` com 6 tuplas onde os valores de `(Dno, Sexo)` são: `(5,'M'), (5,'M'), (5,'F'), (4,'M'), (4,'F'), (4,'F')`, quantas tuplas possui `π[Dno, Sexo](FUNCIONARIO)`?",
        'code': '',
        'options': [
            '6 tuplas',
            '5 tuplas',
            '2 tuplas',
            '3 tuplas',
            '4 tuplas'
        ],
        'correct': 4,
        'gabaritoResumo': "Letra E: após eliminar as tuplas repetidas (5,'M') e (4,'F'), restam exatamente 4 tuplas distintas.",
        'steps': [
            "Pares originais: (5,'M'), (5,'M'), (5,'F'), (4,'M'), (4,'F'), (4,'F').",
            'Como π retorna um conjunto matemático, as duplicatas são removidas.',
            "Conjunto distinto: {(5,'M'), (5,'F'), (4,'M'), (4,'F')} -> 4 tuplas."
        ],
        'optionExplanations': [
            'Incorreta: 6 seria o resultado de SELECT Dno, Sexo sem DISTINCT em SQL.',
            "Incorreta: tanto (5,'M') quanto (4,'F') têm repetição a eliminar.",
            'Incorreta: seriam 2 se projetássemos apenas Dno ou apenas Sexo.',
            'Incorreta: há 4 combinações distintas presentes.',
            'Correta: exatamente 4 pares distintos.'
        ],
        'solutionCode': 'SELECT DISTINCT Dno, Sexo FROM FUNCIONARIO;'
    },
    {
        'id': 'bd-alg-q6',
        'category': 'bd-algebra',
        'subtopic': '5.3 Projeção (π) e Tradução SQL',
        'level': 'Intermediário',
        'title': 'Projeção algébrica vs. SELECT SQL padrão',
        'stem': 'Por que `π[Dno](FUNCIONARIO)` e `SELECT Dno FROM FUNCIONARIO` podem retornar resultados com cardinalidades diferentes?',
        'code': '',
        'options': [
            'Porque π sempre descarta valores numéricos repetidos, enquanto SQL trata tabelas como multiconjuntos (bags) e só remove duplicatas com DISTINCT.',
            'Porque π ordena os resultados automaticamente em ordem decrescente.',
            'Porque SELECT sem WHERE retorna apenas o primeiro departamento.',
            'Porque π aceita apenas atributos que sejam chave primária.',
            'Porque SQL não suporta projeção de uma única coluna.'
        ],
        'correct': 0,
        'gabaritoResumo': 'Letra A: Álgebra Relacional trabalha com conjuntos (sem duplicatas), enquanto SQL usa multiconjuntos por padrão.',
        'steps': [
            'Na Álgebra Relacional pura, toda relação é um conjunto sem tuplas repetidas.',
            'Em SQL, eliminar duplicatas custa ordenação/hashing; por isso o padrão exige DISTINCT explícito.'
        ],
        'optionExplanations': [
            'Correta: conjuntos (π) vs multiconjuntos (SQL sem DISTINCT).',
            'Incorreta: π não impõe ordenação.',
            'Incorreta: SELECT sem WHERE retorna todas as linhas da tabela.',
            'Incorreta: π pode projetar quaisquer atributos da relação.',
            'Incorreta: SQL projeta uma ou várias colunas normalmente.'
        ],
        'solutionCode': 'SELECT DISTINCT Dno FROM FUNCIONARIO;'
    },
    {
        'id': 'bd-alg-q7',
        'category': 'bd-algebra',
        'subtopic': '5.4 Composição e Renomear (ρ)',
        'level': 'Intermediário',
        'title': 'Ordem válida de composição entre σ e π',
        'stem': 'Considere `FUNCIONARIO(Cpf, Pnome, Dno, Salario)`. Qual das expressões abaixo está **SINTATICAMENTE INVÁLIDA** na Álgebra Relacional?',
        'code': '',
        'options': [
            'π[Pnome](σ[Dno = 5](FUNCIONARIO))',
            'σ[Dno = 5](π[Pnome, Salario](FUNCIONARIO))',
            'π[Pnome](σ[Dno = 5](π[Pnome, Dno](FUNCIONARIO)))',
            'ρ[EQUIPE(Nome, Dept)](π[Pnome, Dno](FUNCIONARIO))',
            'σ[Dept = 5](ρ[EQUIPE(Nome, Dept)](π[Pnome, Dno](FUNCIONARIO)))'
        ],
        'correct': 1,
        'gabaritoResumo': 'Letra B: a projeção interna π[Pnome, Salario] descarta Dno; logo a seleção externa σ[Dno = 5] falha.',
        'steps': [
            'Avalie de dentro para fora: π[Pnome, Salario](FUNCIONARIO) retorna relação com atributos {Pnome, Salario}.',
            'O operador externo σ[Dno = 5] tenta referenciar Dno, que não existe mais no esquema intermediário.'
        ],
        'optionExplanations': [
            'Incorreta (a opção é válida): σ filtra Dno=5 enquanto todas as colunas existem, depois π projeta Pnome.',
            'Correta (é a expressão inválida!): Dno foi removido por π antes de ser testado por σ.',
            'Incorreta (a opção é válida): a projeção interna manteve Dno, permitindo σ[Dno=5] fora.',
            'Incorreta (a opção é válida): ρ renomeia os 2 atributos projetados para Nome e Dept.',
            'Incorreta (a opção é válida): ρ criou o atributo Dept, que é validamente testado por σ[Dept = 5].'
        ],
        'solutionCode': '-- Forma correta: filtrar antes de descartar Dno\n-- pi[Pnome, Salario](sigma[Dno = 5](FUNCIONARIO))'
    },
    {
        'id': 'bd-alg-q8',
        'category': 'bd-algebra',
        'subtopic': '5.4 Operação Renomear (ρ)',
        'level': 'Avançado',
        'title': 'Autojunção usando o operador ρ',
        'stem': 'Em `FUNCIONARIO(Cpf, Pnome, Cpf_supervisor)`, deseja-se listar o nome de cada funcionário junto ao nome do seu supervisor direto. Qual papel desempenha `ρ` nessa consulta?',
        'code': '',
        'options': [
            'Converter Cpf_supervisor de texto para inteiro antes da comparação.',
            'Remover automaticamente funcionários que não têm supervisor (NULL).',
            'Criar duas cópias logicamente distintas de FUNCIONARIO (ex.: F e S) para desambiguar os atributos na condição de junção F.Cpf_supervisor = S.Cpf.',
            'Transformar o relacionamento recursivo em uma relação de grau 1.',
            'Garantir compatibilidade de união entre FUNCIONARIO e DEPARTAMENTO.'
        ],
        'correct': 2,
        'gabaritoResumo': 'Letra C: ρ fornece nomes de relação/atributos distintos para cada papel da mesma tabela na autojunção.',
        'steps': [
            'Sem renomear pelo menos uma instância da relação, FUNCIONARIO.Cpf_supervisor = FUNCIONARIO.Cpf ficaria ambíguo.',
            'Com ρ[F](FUNCIONARIO) e ρ[S](FUNCIONARIO), distinguimos claramente o papel subordinado (F) e o papel supervisor (S).'
        ],
        'optionExplanations': [
            'Incorreta: ρ altera apenas nomes de esquema, nunca tipos de dados.',
            'Incorreta: quem descarta NULL na comparação é a própria condição da junção interna, não ρ.',
            'Correta: viabiliza a autojunção sem ambiguidade de nomes.',
            'Incorreta: a junção soma os graus das duas instâncias.',
            'Incorreta: a consulta envolve apenas FUNCIONARIO com ela mesma.'
        ],
        'solutionCode': 'SELECT F.Pnome AS Func, S.Pnome AS Supervisor\nFROM FUNCIONARIO AS F\nJOIN FUNCIONARIO AS S ON F.Cpf_supervisor = S.Cpf;'
    },
    {
        'id': 'bd-alg-q9',
        'category': 'bd-algebra',
        'subtopic': '5.5 Compatibilidade de União',
        'level': 'Básico',
        'title': 'Requisitos formais para União, Interseção e Diferença',
        'stem': 'Considere `R(Id: int, Nome: varchar)` e `S(Codigo: int, Titulo: varchar, Ano: int)`. Por que a operação `R ∪ S` é INVÁLIDA?',
        'code': '',
        'options': [
            'Porque os nomes das colunas (Id vs. Codigo) são diferentes.',
            'Porque a união só funciona entre tabelas sem tuplas repetidas em memória.',
            'Porque R e S não possuem chave estrangeira em comum.',
            'Porque R tem grau 2 e S tem grau 3, violando a compatibilidade de união (mesmo grau).',
            'Porque varchar não pode participar de operações de conjuntos.'
        ],
        'correct': 3,
        'gabaritoResumo': 'Letra D: R e S têm graus diferentes (2 vs 3); compatibilidade exige mesmo grau e domínios compatíveis posição a posição.',
        'steps': [
            'Requisito 1: grau(R) == grau(S). Aqui 2 != 3.',
            'Observação: nomes diferentes de colunas NÃO impedem a união — o resultado herda os nomes de R.'
        ],
        'optionExplanations': [
            'Incorreta: nomes distintos são permitidos na compatibilidade de união; os domínios e o grau é que importam.',
            'Incorreta: não existe essa restrição.',
            'Incorreta: operações de conjunto não exigem FK.',
            'Correta: graus distintos impedem qualquer operação de conjunto (∪, ∩, −).',
            'Incorreta: domínios string participam normalmente.'
        ],
        'solutionCode': '-- Para compatibilizar, projete S para grau 2:\n-- R U pi[Codigo, Titulo](S)'
    },
    {
        'id': 'bd-alg-q10',
        'category': 'bd-algebra',
        'subtopic': '5.5 Interseção e Identidade Algébrica',
        'level': 'Intermediário',
        'title': 'Derivação da Interseção (∩) a partir da Diferença (−)',
        'stem': 'Para quaisquer duas relações compatíveis em união `R` e `S`, qual expressão algébrica é **sempre equivalente** a `R ∩ S`?',
        'code': '',
        'options': [
            'R − S',
            '(R ∪ S) − R',
            'S − (R ∪ S)',
            '(R − S) − S',
            'R − (R − S)'
        ],
        'correct': 4,
        'gabaritoResumo': 'Letra E: R − (R − S) remove de R exatamente os elementos que não estão em S, restando apenas R ∩ S.',
        'steps': [
            '(R − S) contém os elementos que estão APENAS em R (fora de S).',
            'Ao subtrair de R o que está apenas em R, sobra exatamente o que está em R e também em S (R ∩ S).'
        ],
        'optionExplanations': [
            'Incorreta: R − S retorna elementos exclusivos de R.',
            'Incorreta: (R ∪ S) − R equivale a S − R (exclusivos de S).',
            'Incorreta: S − (R ∪ S) é sempre o conjunto vazio ∅.',
            'Incorreta: (R − S) − S é igual a R − S.',
            'Correta: identidade clássica demonstrada em Elmasri Cap. 6.2.'
        ],
        'solutionCode': '-- R = {1,2,3}, S = {2,3,4}\n-- R - S = {1}\n-- R - (R - S) = {1,2,3} - {1} = {2,3} = R inter S'
    },
    {
        'id': 'bd-alg-q11',
        'category': 'bd-algebra',
        'subtopic': '5.6 Diferença de Conjuntos (R - S)',
        'level': 'Intermediário',
        'title': 'Consulta negativa sobre relação N:M',
        'stem': 'Deseja-se obter os CPFs dos funcionários que **NÃO** trabalham no projeto `10`, usando `FUNCIONARIO(Cpf, ...)` e `TRABALHA_EM(Essn, Pno, Horas)`. Qual expressão está **CORRETA**?',
        'code': '',
        'options': [
            'π[Cpf](FUNCIONARIO) − π[Essn](σ[Pno = 10](TRABALHA_EM))',
            'π[Essn](σ[Pno ≠ 10](TRABALHA_EM))',
            'π[Essn](σ[Pno = 10](TRABALHA_EM)) − π[Cpf](FUNCIONARIO)',
            'π[Cpf](FUNCIONARIO) − π[Essn](σ[Pno ≠ 10](TRABALHA_EM))',
            'σ[Pno ≠ 10](FUNCIONARIO ⋈[Cpf = Essn] TRABALHA_EM)'
        ],
        'correct': 0,
        'gabaritoResumo': 'Letra A: subtrai-se do conjunto de TODOS os funcionários o subconjunto daqueles que trabalham no projeto 10.',
        'steps': [
            'Universo = π[Cpf](FUNCIONARIO) (inclui inclusive funcionários sem nenhum projeto!).',
            'Excluídos = π[Essn](σ[Pno = 10](TRABALHA_EM)).',
            'Diferença = Universo − Excluídos.'
        ],
        'optionExplanations': [
            'Correta: modela corretamente a negação universal com R − S.',
            'Incorreta: se o funcionário trabalhar nos projetos 10 e 20, Pno != 10 pega a linha do 20 e o inclui por engano (e ainda omite quem não trabalha em projeto algum).',
            'Incorreta: diferença na ordem S − R resulta em conjunto vazio ∅ (por integridade referencial).',
            'Incorreta: sofre do mesmo erro de testar Pno ≠ 10 e ainda descarta quem não tem alocações.',
            'Incorreta: sofre do mesmo erro da letra A e ainda descarta quem não tem alocações.'
        ],
        'solutionCode': 'SELECT Cpf FROM FUNCIONARIO\nEXCEPT\nSELECT Essn FROM TRABALHA_EM WHERE Pno = 10;'
    },
    {
        'id': 'bd-alg-q12',
        'category': 'bd-algebra',
        'subtopic': '5.6 Propriedades da Diferença',
        'level': 'Básico',
        'title': 'Não-comutatividade de R − S',
        'stem': 'Sejam `R = {A, B, C}` e `S = {B, C, D}` relações unárias compatíveis. Qual é respectivamente o resultado de `R − S` e `S − R`?',
        'code': '',
        'options': [
            '{A} e {A}',
            '{A} e {D}',
            '{B, C} e {A, D}',
            '{D} e {A}',
            '∅ e ∅'
        ],
        'correct': 1,
        'gabaritoResumo': 'Letra B: R − S = {A} e S − R = {D}, ilustrando que a diferença não é comutativa.',
        'steps': [
            'R − S = elementos em R que não estão em S = {A}.',
            'S − R = elementos em S que não estão em R = {D}.'
        ],
        'optionExplanations': [
            'Incorreta: R − S != S − R em geral.',
            'Correta: calcula exatamente cada lado da diferença assimétrica.',
            'Incorreta: {B, C} é a interseção R ∩ S.',
            'Incorreta: os resultados estão invertidos.',
            'Incorreta: ambos os conjuntos possuem elemento exclusivo.'
        ],
        'solutionCode': '-- R - S = {A} | S - R = {D}'
    },
    {
        'id': 'bd-alg-q13',
        'category': 'bd-algebra',
        'subtopic': '5.7 Produto Cartesiano (R × S)',
        'level': 'Básico',
        'title': 'Grau e cardinalidade de R × S',
        'stem': 'Uma relação `R` possui **5 atributos e 12 tuplas**, e uma relação `S` possui **4 atributos e 10 tuplas**. Qual será o grau (atributos) e a cardinalidade (tuplas) de `R × S`?',
        'code': '',
        'options': [
            'Grau 9 e cardinalidade 22',
            'Grau 20 e cardinalidade 120',
            'Grau 9 e cardinalidade 120',
            'Grau 5 e cardinalidade 120',
            'Inválido, pois R e S não são compatíveis em união'
        ],
        'correct': 2,
        'gabaritoResumo': 'Letra C: no produto cartesiano, o grau soma (5 + 4 = 9) e a cardinalidade multiplica (12 × 10 = 120).',
        'steps': [
            'Grau(R × S) = Grau(R) + Grau(S) = 5 + 4 = 9.',
            '|R × S| = |R| × |S| = 12 × 10 = 120.'
        ],
        'optionExplanations': [
            'Incorreta: somou as cardinalidades em vez de multiplicar.',
            'Incorreta: multiplicou os graus em vez de somar.',
            'Correta: grau = soma, cardinalidade = produto.',
            'Incorreta: os atributos de S também compõem as tuplas de R × S.',
            'Incorreta: o produto cartesiano NÃO exige compatibilidade de união.'
        ],
        'solutionCode': 'SELECT * FROM R CROSS JOIN S;'
    },
    {
        'id': 'bd-alg-q14',
        'category': 'bd-algebra',
        'subtopic': '5.7 Produto Cartesiano com relação vazia',
        'level': 'Intermediário',
        'title': 'Produto Cartesiano quando uma relação está vazia',
        'stem': 'Se `R` possui 100 tuplas e `S` está **vazia** (`|S| = 0`), qual é a cardinalidade da relação `R × S`?',
        'code': '',
        'options': [
            '100 tuplas (os atributos de S preenchidos com NULL)',
            'Erro de execução por divisão por zero',
            '1 tupla contendo apenas NULL',
            '0 tuplas (relação vazia, com grau igual à soma dos graus de R e S)',
            'Depende de existir chave estrangeira entre R e S'
        ],
        'correct': 3,
        'gabaritoResumo': 'Letra D: |R × S| = 100 × 0 = 0 tuplas, preservando o esquema combinado (grau(R) + grau(S)).',
        'steps': [
            'Não existem pares (t_R, t_S) se não há nenhum t_S em S.',
            'Logo, o produto cartesiano com conjunto vazio é sempre vazio (cardinalidade 0); quem preenche com NULL é o LEFT OUTER JOIN.'
        ],
        'optionExplanations': [
            'Incorreta: preencher com NULL ocorre em junções externas (LEFT/FULL), não em ×.',
            'Incorreta: multiplicação por zero é perfeitamente definida.',
            'Incorreta: não cria tupla artificial.',
            'Correta: 100 × 0 = 0 tuplas.',
            'Incorreta: produto cartesiano independe de FKs.'
        ],
        'solutionCode': '-- |R x vazio| = |R| * 0 = 0'
    },
    {
        'id': 'bd-alg-q15',
        'category': 'bd-algebra',
        'subtopic': '5.8 Junção Theta e Equijunção',
        'level': 'Básico',
        'title': 'Equijunção vs. colunas resultantes',
        'stem': 'Sejam `ALUNO(Mat, Nome, CodCurso)` (grau 3) e `CURSO(Cod, NomeCurso)` (grau 2). Quantos atributos existem no esquema resultante da equijunção `ALUNO ⋈[CodCurso = Cod] CURSO`?',
        'code': '',
        'options': [
            '3 atributos',
            '4 atributos',
            'Depende de quantos alunos estão matriculados',
            '6 atributos',
            '5 atributos'
        ],
        'correct': 4,
        'gabaritoResumo': 'Letra E: equijunção preserva todas as colunas de ambos os operandos (3 + 2 = 5), mantendo CodCurso e Cod.',
        'steps': [
            'Por definição, R ⋈_θ S ≡ σ_θ(R × S).',
            'Como σ não remove atributos, o grau da equijunção é sempre igual ao grau de R × S: 3 + 2 = 5.'
        ],
        'optionExplanations': [
            'Incorreta: 3 é o grau da semijunção ALUNO ⋉ CURSO.',
            'Incorreta: 4 seria se fosse uma junção natural removendo uma coluna repetida.',
            'Incorreta: o grau depende apenas do esquema, não da instância.',
            'Incorreta: 3 × 2 = 6 não se aplica ao grau.',
            'Correta: equijunção mantém tanto CodCurso quanto Cod, somando 3 + 2 = 5 atributos.'
        ],
        'solutionCode': 'SELECT * FROM ALUNO JOIN CURSO ON ALUNO.CodCurso = CURSO.Cod;'
    },
    {
        'id': 'bd-alg-q16',
        'category': 'bd-algebra',
        'subtopic': '5.8 Junção Theta com NULL',
        'level': 'Intermediário',
        'title': 'Comportamento de valores NULL na Junção Theta',
        'stem': 'Na tabela `FUNCIONARIO`, 2 funcionários têm `Dno = NULL` e 6 têm `Dno` válido (presente em `DEPARTAMENTO`). Quantas tuplas desses 2 funcionários sem departamento aparecerão em `FUNCIONARIO ⋈[Dno = Dnumero] DEPARTAMENTO`?',
        'code': '',
        'options': [
            'Nenhuma das 2 tuplas aparecerá, pois NULL = Dnumero nunca avalia para TRUE.',
            'As 2 tuplas aparecerão ligadas ao primeiro departamento.',
            'As 2 tuplas aparecerão com Dnome = NULL automaticamente.',
            'Apenas 1 tupla aparecerá se houver um departamento com Dnumero = NULL.',
            'Ocorrerá erro de violação de integridade referencial durante a consulta.'
        ],
        'correct': 0,
        'gabaritoResumo': 'Letra A: junções internas (⋈) exigem comparação TRUE; como comparações com NULL resultam em UNKNOWN, tais tuplas são excluídas.',
        'steps': [
            'Na lógica trivalorada (TRUE, FALSE, UNKNOWN), NULL = X sempre retorna UNKNOWN.',
            'σ_θ seleciona apenas tuplas que avaliam para TRUE; portanto, tuplas com Dno NULL ficam de fora da junção interna.'
        ],
        'optionExplanations': [
            'Correta: exatamente a regra semântica de junções internas em BD relacional.',
            'Incorreta: não há associação arbitrária.',
            'Incorreta: isso só ocorreria em LEFT OUTER JOIN (⟕).',
            'Incorreta: Dnumero é PK (NOT NULL), e mesmo que fosse NULL, NULL = NULL também avalia para UNKNOWN.',
            'Incorreta: consultas nunca violam integridade referencial.'
        ],
        'solutionCode': '-- Para incluir os sem departamento, use LEFT JOIN:\nSELECT * FROM FUNCIONARIO LEFT JOIN DEPARTAMENTO ON Dno = Dnumero;'
    },
    {
        'id': 'bd-alg-q17',
        'category': 'bd-algebra',
        'subtopic': '5.9 Junção Natural (*)',
        'level': 'Intermediário',
        'title': 'Junção Natural sem atributos homônimos',
        'stem': 'Considere `FUNCIONARIO(Cpf, Pnome, Dno)` e `DEPARTAMENTO(Dnumero, Dnome, Cpf_gerente)`. Como não há nomes de atributos idênticos entre as duas relações, o que produz a expressão `FUNCIONARIO * DEPARTAMENTO`?',
        'code': '',
        'options': [
            'Uma relação vazia (∅).',
            'O Produto Cartesiano completo (FUNCIONARIO × DEPARTAMENTO).',
            'A junção automática entre Dno e Dnumero por inferência de chave estrangeira.',
            'Erro de sintaxe obrigatório na Álgebra Relacional.',
            'Apenas a união dos atributos sem nenhuma linha.'
        ],
        'correct': 1,
        'gabaritoResumo': 'Letra B: quando o conjunto de atributos em comum é vazio (C = ∅), a Junção Natural degenera no Produto Cartesiano.',
        'steps': [
            'Atributos(FUNCIONARIO) ∩ Atributos(DEPARTAMENTO) = ∅.',
            'Sem igualdades a impor, todas as combinações são aceitas: R * S ≡ R × S.'
        ],
        'optionExplanations': [
            'Incorreta: não produz vazio quando ambas as tabelas têm tuplas.',
            'Correta: propriedade clássica da Junção Natural (Elmasri Cap. 6.3.2).',
            'Incorreta: a junção natural olha exclusivamente para igualdade sintática de nomes de colunas, não para FKs.',
            'Incorreta: é formalmente definida como equivalente a R × S.',
            'Incorreta: todas as |R| × |S| combinações são geradas.'
        ],
        'solutionCode': '-- Correto com rho para habilitar a juncao natural:\n-- FUNCIONARIO * rho[DEP(Dno, Dnome, Cpf_gerente)](DEPARTAMENTO)'
    },
    {
        'id': 'bd-alg-q18',
        'category': 'bd-algebra',
        'subtopic': '5.9 Junção Natural (*)',
        'level': 'Avançado',
        'title': 'Armadilha de atributos homônimos acidentais em R * S',
        'stem': 'Considere `FUNCIONARIO(Cpf, Pnome, Sexo, Dno)` e `DEPENDENTE(Cpf, Nome_dep, Sexo, Parentesco)` (suponha que o atributo de FK em DEPENDENTE também tenha sido nomeado `Cpf`). O que faz `FUNCIONARIO * DEPENDENTE`?',
        'code': '',
        'options': [
            'Junta apenas por Cpf, mantendo duas colunas Sexo.',
            'Ignora a coluna Sexo porque não é chave.',
            'Junta exigindo simultaneamente F.Cpf = D.Cpf AND F.Sexo = D.Sexo, eliminando filhos do sexo oposto ao do funcionário!',
            'Executa uma junção externa à esquerda.',
            'Soma os valores da coluna Sexo.'
        ],
        'correct': 2,
        'gabaritoResumo': 'Letra C: a Junção Natural casa TODOS os atributos homônimos — aqui Cpf E Sexo, causando bug lógico severo!',
        'steps': [
            'Atributos em comum = {Cpf, Sexo}.',
            'R * S impõe igualdade em Cpf AND Sexo: um pai (M) perderá suas filhas (F) no resultado!'
        ],
        'optionExplanations': [
            'Incorreta: todos os atributos homônimos participam da condição e têm sua duplicata removida.',
            'Incorreta: * não distingue atributos chave de não-chave.',
            'Correta: exatamente o motivo pelo qual SQL de produção evita NATURAL JOIN e prefere JOIN ... ON Cpf = Essn.',
            'Incorreta: * é uma junção interna.',
            'Incorreta: não há soma.'
        ],
        'solutionCode': '-- Use Equijuncao explicita (ON) em vez de *:\nSELECT * FROM FUNCIONARIO F JOIN DEPENDENTE D ON F.Cpf = D.Cpf;'
    },
    {
        'id': 'bd-alg-q19',
        'category': 'bd-algebra',
        'subtopic': '5.10 Operação de Divisão (÷)',
        'level': 'Intermediário',
        'title': 'Semântica do quantificador universal em R ÷ S',
        'stem': 'Sejam `ALOC(Essn, Pno) = {(1,10), (1,20), (1,30), (2,10), (3,10), (3,20)}` e `DIV(Pno) = {(10), (20)}`. Qual é o resultado exato de `ALOC ÷ DIV`?',
        'code': '',
        'options': [
            '{(1), (2), (3)}',
            '{(3)}',
            '{(1)}',
            '{(1), (3)}',
            '∅'
        ],
        'correct': 3,
        'gabaritoResumo': 'Letra D: tanto 1 (faz 10, 20 e 30) quanto 3 (faz 10 e 20) participam de TODOS os projetos de DIV.',
        'steps': [
            'Candidato 1: trabalha em {10, 20, 30} ⊇ {10, 20} -> ENTRA (projeto extra 30 não desqualifica!).',
            'Candidato 2: trabalha em {10} ⊉ {10, 20} -> NÃO ENTRA (falta 20).',
            'Candidato 3: trabalha em {10, 20} ⊇ {10, 20} -> ENTRA.'
        ],
        'optionExplanations': [
            'Incorreta: 2 não trabalha no projeto 20.',
            "Incorreta: 1 também trabalha em 10 e 20; divisão exige 'pelo menos todos de DIV', não 'exatamente igual a DIV'.",
            'Incorreta: 3 também cobre {10, 20}.',
            'Correta: {(1), (3)}.',
            'Incorreta: há candidatos qualificados.'
        ],
        'solutionCode': '-- T1 = {1,2,3}, (T1 x DIV) - ALOC = {(2,20)}, T2 = {2}, T1 - T2 = {1,3}'
    },
    {
        'id': 'bd-alg-q20',
        'category': 'bd-algebra',
        'subtopic': '5.10 Operação de Divisão (÷)',
        'level': 'Avançado',
        'title': 'Pré-requisito de esquema no dividendo antes da divisão',
        'stem': 'Um aluno tentou encontrar os funcionários que trabalham em todos os projetos do departamento 5 escrevendo diretamente `TRABALHA_EM ÷ ρ[(Pno)](π[Pnumero](σ[Dnum=5](PROJETO)))`, sabendo que `TRABALHA_EM` possui `(Essn, Pno, Horas)`. O que acontece com essa expressão?',
        'code': '',
        'options': [
            'Funciona perfeitamente e retorna os CPFs corretos.',
            'Retorna todos os funcionários que trabalham em pelo menos 1 projeto.',
            'Gera erro porque o divisor tem apenas 1 atributo.',
            'Multiplica as horas trabalhadas pelo número de projetos.',
            'Exige que o funcionário trabalhe exatamente a mesma quantidade de Horas em todos os projetos do Dnum 5, pois Horas permanece no atributo Y!'
        ],
        'correct': 4,
        'gabaritoResumo': 'Letra E: como Y = (Essn, Horas), a divisão exige que a tupla (Essn, Horas) apareça pareada com TODOS os Pno do divisor.',
        'steps': [
            'Y = Z − X = {Essn, Pno, Horas} − {Pno} = {Essn, Horas}.',
            'Se João trabalhou 10h no P1 e 15h no P2, nem (João, 10) nem (João, 15) estão ligados a ambos os projetos — João some do resultado!'
        ],
        'optionExplanations': [
            'Incorreta: falta projetar apenas (Essn, Pno) antes de dividir.',
            'Incorreta: divisão é quantificador universal, não existencial.',
            'Incorreta: o divisor frequentemente tem 1 atributo.',
            'Incorreta: divisão não faz aritmética sobre Horas.',
            'Correta: erro clássico de divisão sem projeção prévia do dividendo.'
        ],
        'solutionCode': '-- Correto: projetar (Essn, Pno) primeiro!\n-- pi[Essn, Pno](TRABALHA_EM) div rho[(Pno)](pi[Pnumero](sigma[Dnum=5](PROJETO)))'
    },
    {
        'id': 'bd-alg-q21',
        'category': 'bd-algebra',
        'subtopic': '5.11 Projeção Generalizada e ℑ',
        'level': 'Básico',
        'title': 'Agrupamento sem atributos à esquerda de ℑ',
        'stem': 'Considere uma relação `FUNCIONARIO` com 10 tuplas (nenhum salário é NULL). Quantas tuplas terá o resultado da operação `ℑ[COUNT Cpf, MAX Salario, MIN Salario](FUNCIONARIO)`?',
        'code': '',
        'options': [
            '1 tupla contendo os 3 valores calculados sobre toda a relação',
            '3 tuplas (uma para cada função agregada)',
            '10 tuplas',
            '0 tuplas por falta de atributo de agrupamento',
            'Depende de quantos departamentos existem'
        ],
        'correct': 0,
        'gabaritoResumo': 'Letra A: quando não há atributos de agrupamento à esquerda de ℑ, toda a relação forma 1 grupo único, retornando 1 tupla com 3 colunas.',
        'steps': [
            'Ausência de atributos à esquerda de ℑ equivale a SELECT COUNT(Cpf), MAX(Salario), MIN(Salario) FROM FUNCIONARIO sem GROUP BY.',
            'Todas as 10 linhas formam um único grupo, gerando exatamente 1 tupla resumo.'
        ],
        'optionExplanations': [
            'Correta: 1 tupla de grau 3.',
            'Incorreta: as 3 funções viram 3 colunas na mesma tupla, não 3 linhas.',
            'Incorreta: funções agregadas colapsam o grupo em 1 linha.',
            'Incorreta: atributos de agrupamento à esquerda são opcionais (Elmasri 6.4.2).',
            'Incorreta: Dno não foi usado como chave de agrupamento.'
        ],
        'solutionCode': 'SELECT COUNT(Cpf), MAX(Salario), MIN(Salario) FROM FUNCIONARIO;'
    },
    {
        'id': 'bd-alg-q22',
        'category': 'bd-algebra',
        'subtopic': '5.11 Agregação e Duplicatas',
        'level': 'Intermediário',
        'title': 'Por que não projetar antes de agregar',
        'stem': 'Qual é o risco de reescrever `Dno ℑ[SUM Salario](FUNCIONARIO)` como `Dno ℑ[SUM Salario](π[Dno, Salario](FUNCIONARIO))`?',
        'code': '',
        'options': [
            'Nenhum risco; as duas expressões são sempre idênticas.',
            'Se dois funcionários do mesmo departamento tiverem o mesmo salário, π elimina a duplicata e SUM calculará um total menor do que o real!',
            'π[Dno, Salario] ordena os salários de modo que SUM falha.',
            'ℑ não aceita o resultado de uma projeção como entrada.',
            'Dno será somado junto com Salario.'
        ],
        'correct': 1,
        'gabaritoResumo': 'Letra B: π elimina tuplas repetidas (Dno, Salario), fazendo salários empatados no mesmo depto serem somados apenas 1 vez.',
        'steps': [
            'Suponha Dno=5 com 2 funcionários ganhando 30.000 cada: soma real = 60.000.',
            'π[Dno, Salario] produz apenas uma tupla (5, 30.000), e a soma cairia erradamente para 30.000!'
        ],
        'optionExplanations': [
            'Incorreta: só seriam iguais se todos os salários dentro de cada Dno fossem distintos.',
            'Correta: por isso ℑ preserva duplicatas internamente e não deve vir após π que remova a chave.',
            'Incorreta: π não ordena nem impede SUM.',
            'Incorreta: pelo fechamento, ℑ aceita qualquer relação, o erro aqui é semântico.',
            'Incorreta: Dno é atributo de agrupamento, não argumento de SUM.'
        ],
        'solutionCode': '-- Correto: manter Cpf ou aplicar F direto em FUNCIONARIO\nSELECT Dno, SUM(Salario) FROM FUNCIONARIO GROUP BY Dno;'
    },
    {
        'id': 'bd-alg-q23',
        'category': 'bd-algebra',
        'subtopic': '5.12 Junções Externas',
        'level': 'Básico',
        'title': 'Diferença entre LEFT, RIGHT e FULL OUTER JOIN',
        'stem': 'Uma relação `CLIENTE` tem 50 tuplas (40 possuem pedidos, 10 nunca compraram) e `PEDIDO` tem 100 tuplas (todos os 100 pedidos pertencem a algum cliente existente). Qual será a cardinalidade mínima de `CLIENTE ⟕[Id=IdCli] PEDIDO`?',
        'code': '',
        'options': [
            '40 tuplas',
            '50 tuplas',
            '110 tuplas',
            '100 tuplas',
            '150 tuplas'
        ],
        'correct': 2,
        'gabaritoResumo': 'Letra C: os 100 pedidos casam com os 40 clientes ativos (100 linhas) + os 10 clientes sem pedido preservados com NULL (10 linhas) = 110 tuplas.',
        'steps': [
            'Inner join produziria 100 tuplas (uma para cada pedido existente).',
            'LEFT OUTER JOIN acrescenta as 10 tuplas de CLIENTE que ficaram sem par, com colunas de PEDIDO = NULL.',
            'Total = 100 + 10 = 110 tuplas.'
        ],
        'optionExplanations': [
            'Incorreta: 40 é apenas o número de clientes distintos com pedido.',
            'Incorreta: clientes com vários pedidos geram múltiplas linhas.',
            'Correta: 100 casamentos + 10 preservados à esquerda = 110.',
            'Incorreta: 100 seria o INNER JOIN (descartaria os 10 clientes sem pedido).',
            'Incorreta: não é soma 50 + 100.'
        ],
        'solutionCode': 'SELECT * FROM CLIENTE LEFT JOIN PEDIDO ON CLIENTE.Id = PEDIDO.IdCli;'
    },
    {
        'id': 'bd-alg-q24',
        'category': 'bd-algebra',
        'subtopic': '5.12 Semijunção (⋉)',
        'level': 'Avançado',
        'title': 'Propriedades da Semijunção (R ⋉ S)',
        'stem': 'Sobre a operação de Semijunção `R ⋉[θ] S`, assinale a alternativa **CORRETA**:',
        'code': '',
        'options': [
            'É comutativa: R ⋉ S sempre retorna exatamente o mesmo esquema e as mesmas tuplas que S ⋉ R.',
            'Tem grau igual a grau(R) + grau(S).',
            'Equivale a R ⟕ S preenchendo atributos ausentes de S com NULL.',
            'Retorna as tuplas de R que têm ao menos uma correspondência em S segundo θ, mantendo apenas os atributos de R (sem duplicar linhas de R).',
            'É usada apenas para calcular divisões relacionais.'
        ],
        'correct': 3,
        'gabaritoResumo': 'Letra D: R ⋉_θ S ≡ π_Atribs(R)(R ⋈_θ S); mantém apenas colunas de R e elimina duplicações vindas de múltiplos pares em S.',
        'steps': [
            'R ⋉_θ S filtra R mantendo quem possui par em S.',
            'Como projeta apenas os atributos de R (e π elimina duplicatas), se um cliente tem 5 pedidos, o cliente aparece apenas 1 vez.'
        ],
        'optionExplanations': [
            'Incorreta: não é comutativa, pois R ⋉ S tem esquema de R e S ⋉ R tem esquema de S.',
            'Incorreta: o grau é exatamente grau(R).',
            'Incorreta: isso descreve LEFT OUTER JOIN.',
            'Correta: definição exata da semijunção (Elmasri Cap. 6.4 / Cap. 23).',
            'Incorreta: corresponde a filtro existencial (EXISTS / IN), muito usado em otimização distribuída.'
        ],
        'solutionCode': '-- Em SQL: SELECT * FROM R WHERE EXISTS (SELECT 1 FROM S WHERE theta);'
    },
    {
        'id': 'bd-alg-q25',
        'category': 'bd-algebra',
        'subtopic': '5.13 Base EMPRESA',
        'level': 'Intermediário',
        'title': 'Navegação correta na base EMPRESA',
        'stem': "Na base EMPRESA, deseja-se o nome dos projetos (`Pnome`) que têm o funcionário `'João'` (`Pnome='João'`) alocado OU que são controlados pelo departamento cujo gerente tem `Unome='Silva'`. Qual operação liga os dois critérios sem perder projetos que satisfazem apenas um deles?",
        'code': '',
        'options': [
            'Interseção (∩) dos Pnumero obtidos em cada critério.',
            'Divisão (÷) dos projetos pelos departamentos.',
            'Produto cartesiano (×) entre os dois conjuntos de projetos.',
            'Diferença (−) entre os projetos do João e os do gerente Silva.',
            'União (∪) das projeções π[Pnome] (ou π[Pnumero]) dos projetos de cada critério.'
        ],
        'correct': 4,
        'gabaritoResumo': 'Letra E: o conectivo lógico OU entre dois caminhos de junção distintos é modelado por União (∪) de conjuntos compatíveis.',
        'steps': [
            "Caminho 1: projetos com alocação de 'João' -> R1 = π[Pnumero, Pnome](σ[F.Pnome='João'](FUNCIONARIO) ⋈[Cpf=Essn] TRABALHA_EM ⋈[Pno=Pnumero] PROJETO).",
            "Caminho 2: projetos controlados por depto gerenciado por 'Silva' -> R2 = π[Pnumero, Pnome](σ[Unome='Silva'](FUNCIONARIO) ⋈[Cpf=Cpf_gerente] DEPARTAMENTO ⋈[Dnumero=Dnum] PROJETO).",
            'Resultado = π[Pnome](R1 ∪ R2) (preferível unir pela PK Pnumero antes de projetar Pnome caso haja homônimos!).'
        ],
        'optionExplanations': [
            "Incorreta: interseção (∩) exigiria 'E' (ambos simultaneamente).",
            "Incorreta: divisão trata de quantificador universal 'TODOS'.",
            'Incorreta: produto cartesiano combinaria pares de projetos sem sentido.',
            'Incorreta: diferença (−) excluiria projetos do segundo critério.',
            'Correta: união (∪) combina ambos os critérios eliminando duplicatas.'
        ],
        'solutionCode': "SELECT P.Pnome FROM PROJETO P JOIN TRABALHA_EM T ON P.Pnumero=T.Pno JOIN FUNCIONARIO F ON T.Essn=F.Cpf WHERE F.Pnome='João'\nUNION\nSELECT P.Pnome FROM PROJETO P JOIN DEPARTAMENTO D ON P.Dnum=D.Dnumero JOIN FUNCIONARIO F ON D.Cpf_gerente=F.Cpf WHERE F.Unome='Silva';"
    },
    {
        'id': 'bd-alg-q26',
        'category': 'bd-algebra',
        'subtopic': '5.13 Base EMPRESA — Chave de ligação',
        'level': 'Básico',
        'title': 'Junção de FUNCIONARIO com DEPARTAMENTO para lotação vs. gerência',
        'stem': 'Na base EMPRESA (Elmasri), qual é a diferença semântica entre `FUNCIONARIO ⋈[Dno = Dnumero] DEPARTAMENTO` e `FUNCIONARIO ⋈[Cpf = Cpf_gerente] DEPARTAMENTO`?',
        'code': '',
        'options': [
            'A primeira associa cada funcionário ao departamento em que ele trabalha (lotação); a segunda associa apenas os funcionários que são gerentes aos departamentos que gerenciam.',
            'Nenhuma; ambos retornam os mesmos pares porque todo funcionário gerencia seu próprio departamento.',
            'A primeira retorna apenas gerentes e a segunda retorna todos os funcionários.',
            'A segunda é inválida porque Cpf é chave primária e não pode estar à esquerda da igualdade.',
            'A primeira inclui dependentes e a segunda inclui projetos.'
        ],
        'correct': 0,
        'gabaritoResumo': "Letra A: Dno -> Dnumero representa 'TRABALHA_PARA' (N:1); Cpf_gerente -> Cpf representa 'GERENCIA' (1:1).",
        'steps': [
            'Relacionamento N:1 TRABALHA_PARA é implementado pela FK Dno em FUNCIONARIO.',
            'Relacionamento 1:1 GERENCIA é implementado pela FK Cpf_gerente em DEPARTAMENTO.'
        ],
        'optionExplanations': [
            'Correta: distingue exatamente os dois relacionamentos distintos entre FUNCIONARIO e DEPARTAMENTO no esquema EMPRESA.',
            'Incorreta: apenas 1 funcionário gerencia cada departamento, enquanto muitos trabalham nele.',
            'Incorreta: os papéis estão invertidos.',
            'Incorreta: igualdade é simétrica.',
            'Incorreta: nenhuma das duas envolve DEPENDENTE ou PROJETO.'
        ],
        'solutionCode': '-- Lotacao: ON F.Dno = D.Dnumero\n-- Gerencia: ON F.Cpf = D.Cpf_gerente'
    },
    {
        'id': 'bd-alg-q27',
        'category': 'bd-algebra',
        'subtopic': '5.14 Árvores de Consulta e Heurísticas',
        'level': 'Intermediário',
        'title': 'Heurística principal de otimização em Árvore de Consulta',
        'stem': 'Em uma árvore de consulta otimizada heuristicamente (Elmasri Cap. 19.7), por que se deve **empurrar as operações de seleção (σ) e projeção (π) o mais próximo possível das folhas** antes das junções?',
        'code': '',
        'options': [
            'Para aumentar o número de tuplas geradas no produto cartesiano intermediário.',
            'Para reduzir o tamanho das relações intermediárias (menos tuplas via σ e menos colunas/bytes via π) antes de executar as junções custosas.',
            'Porque o SGBD proíbe sintaticamente usar σ acima de um nó ⋈.',
            'Para transformar todas as junções internas em junções externas.',
            'Porque σ e π têm complexidade exponencial quando colocadas na raiz.'
        ],
        'correct': 1,
        'gabaritoResumo': 'Letra B: reduzir cardinalidade (σ) e grau (π) cedo minimiza I/O de disco, memória RAM e comparações nas junções.',
        'steps': [
            'Custo de uma junção cresce proporcionalmente ao tamanho de suas entradas (|R| e |S|, e largura das tuplas).',
            'Filtrar linhas com σ e cortar colunas não usadas com π nas folhas reduz drasticamente os dados intermediários.'
        ],
        'optionExplanations': [
            'Incorreta: o objetivo é justamente diminuir (e converter × em ⋈).',
            'Correta: princípio central da otimização heurística de consultas (Elmasri 19.7).',
            'Incorreta: a árvore canônica começa justamente com σ e π no topo; é válido, só é lento.',
            'Incorreta: otimização preserva a equivalência lógica (não muda INNER para OUTER).',
            'Incorreta: o problema na raiz não é complexidade exponencial de σ/π, e sim o volume gigante produzido abaixo delas.'
        ],
        'solutionCode': '-- Push-down: sigma[Dnum=5](PROJETO) antes de PROJETO bowtie TRABALHA_EM'
    },
    {
        'id': 'bd-alg-q28',
        'category': 'bd-algebra',
        'subtopic': '5.14 Árvores de Consulta — Cuidado com π',
        'level': 'Avançado',
        'title': 'Restrição ao empurrar Projeção (π) em Árvore de Consulta',
        'stem': "Considere a consulta `π[Pnome](FUNCIONARIO ⋈[Dno = Dnumero] σ[Dnome = 'Pesquisa'](DEPARTAMENTO))`. Ao empurrar `π` para logo acima de `FUNCIONARIO` (antes da junção), quais atributos devem obrigatoriamente ser mantidos nessa projeção intermediária?",
        'code': '',
        'options': [
            'Apenas Pnome.',
            'Pnome, Cpf e Salario.',
            'Pnome e Dno.',
            'Apenas Dno.',
            'Todos os 10 atributos de FUNCIONARIO.'
        ],
        'correct': 2,
        'gabaritoResumo': 'Letra C: deve manter Pnome (saída final) E Dno (necessário para a condição de junção Dno = Dnumero acima!).',
        'steps': [
            'Atributos necessários acima da folha FUNCIONARIO: Dno (usado em ⋈) e Pnome (usado na π final).',
            'Todos os demais atributos (Cpf, Unome, Endereco, Salario...) podem ser descartados na projeção intermediária.'
        ],
        'optionExplanations': [
            'Incorreta: sem Dno, a junção Dno = Dnumero logo acima falharia.',
            'Incorreta: Cpf e Salario não são usados e falta Dno.',
            'Correta: regra exata de projection push-down (manter atributos de saída + atributos de operadores superiores).',
            'Incorreta: sem Pnome, a projeção final falharia.',
            'Incorreta: descartar colunas mortas economiza memória e I/O.'
        ],
        'solutionCode': "-- pi[Pnome](pi[Pnome, Dno](FUNCIONARIO) bowtie[Dno=Dnumero] pi[Dnumero](sigma[Dnome='Pesquisa'](DEPARTAMENTO)))"
    },
    {
        'id': 'bd-alg-q29',
        'category': 'bd-algebra',
        'subtopic': '5.15 Tradução SQL <-> Álgebra',
        'level': 'Intermediário',
        'title': 'Tradução de HAVING para Álgebra Relacional',
        'stem': 'Ao traduzir uma consulta SQL com `WHERE`, `GROUP BY` e `HAVING` para Álgebra Relacional, onde entra a condição da cláusula `HAVING`?',
        'code': '',
        'options': [
            'Como uma seleção σ aplicada antes da junção e antes do agrupamento ℑ.',
            'Como uma operação de diferença (−) após a projeção final.',
            'Dentro da lista de atributos de agrupamento à esquerda de ℑ.',
            'Como uma seleção σ aplicada imediatamente APÓS a operação de agrupamento/agregação ℑ.',
            'Não é possível representar HAVING na Álgebra Relacional Estendida.'
        ],
        'correct': 3,
        'gabaritoResumo': 'Letra D: WHERE vira σ antes de ℑ (filtra tuplas), enquanto HAVING vira σ após ℑ (filtra grupos já agregados).',
        'steps': [
            '1º: FROM / JOIN -> ⋈.',
            '2º: WHERE -> σ antes de ℑ.',
            '3º: GROUP BY + agregações -> ℑ.',
            '4º: HAVING -> σ sobre o resultado de ℑ.'
        ],
        'optionExplanations': [
            'Incorreta: σ antes de ℑ corresponde à cláusula WHERE.',
            'Incorreta: não envolve diferença de conjuntos.',
            'Incorreta: à esquerda de ℑ ficam apenas atributos de agrupamento.',
            'Correta: valores agregados como COUNT(*) > 2 só existem após executar ℑ.',
            'Incorreta: Álgebra Relacional Estendida representa HAVING perfeitamente com σ(ℑ(...)).'
        ],
        'solutionCode': '-- sigma[Qtd > 2](Dno F[COUNT Cpf -> Qtd](sigma[Salario > 20000](FUNCIONARIO)))'
    },
    {
        'id': 'bd-alg-q30',
        'category': 'bd-algebra',
        'subtopic': '5.15 Tradução SQL <-> Álgebra',
        'level': 'Avançado',
        'title': 'Identificação da consulta SQL equivalente a expressão com −',
        'stem': 'Considere a expressão algébrica: `π[Dnumero](DEPARTAMENTO) − π[Dnum](PROJETO)`. Qual consulta em SQL (SQLite) traduz **fielmente** essa expressão?',
        'code': '',
        'options': [
            'SELECT Dnumero FROM DEPARTAMENTO JOIN PROJETO ON Dnumero <> Dnum;',
            'SELECT Dnumero FROM DEPARTAMENTO WHERE Dnumero NOT IN (SELECT Dnumero FROM PROJETO);',
            'SELECT Dnumero FROM DEPARTAMENTO INTERSECT SELECT Dnum FROM PROJETO;',
            'SELECT Dnum FROM PROJETO EXCEPT SELECT Dnumero FROM DEPARTAMENTO;',
            'SELECT Dnumero FROM DEPARTAMENTO EXCEPT SELECT Dnum FROM PROJETO;'
        ],
        'correct': 4,
        'gabaritoResumo': 'Letra E: R − S traduz diretamente para EXCEPT em SQLite/SQL padrão, mantendo a ordem exata R menos S.',
        'steps': [
            'A expressão pede os departamentos que NÃO controlam nenhum projeto.',
            'EXCEPT implementa a diferença de conjuntos eliminando duplicatas automaticamente.'
        ],
        'optionExplanations': [
            'Incorreta: JOIN com <> faz produto quase completo e retorna departamentos que têm projetos desde que exista outro projeto de outro depto!',
            'Incorreta: coluna errada na subconsulta (Dnumero não existe em PROJETO; é Dnum) — além de riscos de NOT IN com NULL.',
            'Incorreta: INTERSECT retorna os que controlam algum projeto.',
            'Incorreta: inverteu para S − R.',
            'Correta: tradução exata da diferença R − S em SQLite.'
        ],
        'solutionCode': 'SELECT Dnumero FROM DEPARTAMENTO\nEXCEPT\nSELECT Dnum FROM PROJETO\nORDER BY Dnumero;'
    }
]

CERTO_ERRADO_BD5 = [
    {
        'id': 'bd-alg-ce1',
        'category': 'bd-algebra',
        'subtopic': '5.1 Fechamento',
        'statement': 'Pela propriedade de fechamento da Álgebra Relacional, o resultado de qualquer operação algébrica (unária ou binária) é sempre uma nova relação, que pode ser usada diretamente como operando de uma operação subsequente.',
        'answer': True,
        'steps': [
            'Toda operação recebe 1 ou 2 relações e devolve 1 relação válida.',
            'Isso permite aninhar operadores como π(σ(R ⋈ S)) sem sair do modelo relacional.'
        ],
        'keyPoint': 'Fechamento = relações entram, relação sai; habilita composição arbitrária.'
    },
    {
        'id': 'bd-alg-ce2',
        'category': 'bd-algebra',
        'subtopic': '5.2 Seleção e 5.3 Projeção',
        'statement': 'Assim como a seleção em cascata `σ[c1](σ[c2](R))` é sempre comutativa, a projeção `π[L1](π[L2](R))` também é sempre comutativa para quaisquer listas de atributos `L1` e `L2`.',
        'answer': False,
        'steps': [
            'Se L1 e L2 forem listas diferentes (por exemplo, L1 = {Pnome} e L2 = {Pnome, Dno}), π[L1](π[L2](R)) é válida porque L1 ⊆ L2.',
            'Porém, invertendo para π[L2](π[L1](R)), a projeção interna descarta Dno e a expressão externa se torna inválida!'
        ],
        'keyPoint': 'σ comuta livremente; π NÃO comuta (π[L1](π[L2](R)) = π[L1](R) exige L1 ⊆ L2).'
    },
    {
        'id': 'bd-alg-ce3',
        'category': 'bd-algebra',
        'subtopic': '5.3 Projeção vs SQL',
        'statement': 'A expressão de Álgebra Relacional `π[Dno](FUNCIONARIO)` elimina automaticamente valores repetidos de `Dno`, ao passo que `SELECT Dno FROM FUNCIONARIO` em SQL mantém as repetições a menos que se escreva `DISTINCT`.',
        'answer': True,
        'steps': [
            'Na Álgebra Relacional, relações são conjuntos matemáticos sem tuplas idênticas.',
            'Em SQL, resultados são multiconjuntos (bags) por eficiência; DISTINCT força a deduplicação.'
        ],
        'keyPoint': 'π ≡ SELECT DISTINCT (nunca SELECT puro quando há repetições).'
    },
    {
        'id': 'bd-alg-ce4',
        'category': 'bd-algebra',
        'subtopic': '5.5 Compatibilidade de União',
        'statement': 'Para que duas relações `R` e `S` possam participar de `R ∪ S`, `R ∩ S` ou `R − S`, elas precisam ter exatamente o mesmo grau e domínios compatíveis posição a posição, além de terem obrigatoriamente os mesmos nomes de colunas.',
        'answer': False,
        'steps': [
            'Os dois requisitos reais são: mesmo grau (n = m) e domínios compatíveis em cada posição (dom(Ai) = dom(Bi)).',
            'Os nomes das colunas NÃO precisam ser iguais; por convenção, o resultado herda os nomes dos atributos da primeira relação (R).'
        ],
        'keyPoint': 'Compatibilidade de união exige mesmo grau e domínios compatíveis, NÃO mesmos nomes de coluna.'
    },
    {
        'id': 'bd-alg-ce5',
        'category': 'bd-algebra',
        'subtopic': '5.6 Diferença de Conjuntos',
        'statement': 'Dadas duas relações compatíveis em união `R` e `S`, a operação de diferença de conjuntos é comutativa, isto é, `R − S` produz sempre exatamente as mesmas tuplas que `S − R`.',
        'answer': False,
        'steps': [
            'R − S retorna tuplas presentes em R e ausentes em S; S − R retorna tuplas presentes em S e ausentes em R.',
            'Se S ⊆ R (ex.: dependentes ⊆ funcionários), S − R resulta em ∅ enquanto R − S retorna quem não possui dependentes.'
        ],
        'keyPoint': '∪ e ∩ são comutativos; a diferença (−) NÃO é comutativa.'
    },
    {
        'id': 'bd-alg-ce6',
        'category': 'bd-algebra',
        'subtopic': '5.7 Produto Cartesiano e 5.8 Equijunção',
        'statement': 'Na equijunção `R ⋈[R.K = S.K] S`, a coluna de junção repetida é automaticamente suprimida, de modo que o grau resultante é `grau(R) + grau(S) − 1`.',
        'answer': False,
        'steps': [
            'Equijunção mantém TODAS as colunas de R e TODAS as colunas de S (grau = grau(R) + grau(S)), mantendo R.K e S.K com valores iguais.',
            'Quem remove automaticamente a coluna redundante reduzindo o grau em 1 é a Junção Natural (R * S).'
        ],
        'keyPoint': 'Equijunção mantém ambas as colunas (= grau(R) + grau(S)); Junção Natural (*) remove a duplicada.'
    },
    {
        'id': 'bd-alg-ce7',
        'category': 'bd-algebra',
        'subtopic': '5.9 Junção Natural (*)',
        'statement': 'Se duas relações não-vazias `R` e `S` não possuem nenhum atributo com o mesmo nome, a operação de Junção Natural `R * S` degenera no Produto Cartesiano `R × S`.',
        'answer': True,
        'steps': [
            'Com conjunto vazio de atributos em comum, nenhuma condição de igualdade é imposta.',
            'Logo, cada tupla de R se combina com todas as tuplas de S, resultando em |R| × |S| tuplas.'
        ],
        'keyPoint': 'Sem atributos homônimos, R * S ≡ R × S.'
    },
    {
        'id': 'bd-alg-ce8',
        'category': 'bd-algebra',
        'subtopic': '5.10 Divisão Relacional',
        'statement': 'Na operação `R(Y, X) ÷ S(X)`, se uma entidade em `Y` estiver associada a todas as tuplas de `S` e também a tuplas adicionais que não pertencem a `S`, essa entidade é excluída do resultado da divisão.',
        'answer': False,
        'steps': [
            'A condição da divisão é universal sobre S: para todo s ∈ S, (y, s) ∈ R.',
            'Ter associações extras fora de S não impede (y, s) ∈ R para todo s ∈ S; logo, o candidato permanece no resultado.'
        ],
        'keyPoint': "Divisão significa 'pelo menos todos os elementos de S' (extras não desqualificam)."
    },
    {
        'id': 'bd-alg-ce9',
        'category': 'bd-algebra',
        'subtopic': '5.11 Agregação (ℑ)',
        'statement': 'Quando a operação estendida `ℑ` é aplicada sem atributos de agrupamento à esquerda (por exemplo, `ℑ[COUNT Cpf, AVG Salario](FUNCIONARIO)`), toda a relação é tratada como um único grupo, produzindo exatamente uma tupla de resumo.',
        'answer': True,
        'steps': [
            'A ausência de atributos de agrupamento à esquerda de ℑ agrega todas as tuplas em um bloco único.',
            'Equivale em SQL a SELECT COUNT(Cpf), AVG(Salario) FROM FUNCIONARIO sem GROUP BY.'
        ],
        'keyPoint': 'Sem atributos à esquerda de ℑ = 1 grupo global -> 1 tupla de saída.'
    },
    {
        'id': 'bd-alg-ce10',
        'category': 'bd-algebra',
        'subtopic': '5.14 Otimização Heurística',
        'statement': 'Empurrar as operações de seleção (`σ`) para baixo na árvore de consulta (antes das junções) preserva a equivalência lógica da consulta e reduz o número de tuplas processadas nas junções superiores.',
        'answer': True,
        'steps': [
            'Pela comutatividade entre seleção e junção (quando os atributos de σ pertencem a apenas um lado), σ_c(R ⋈ S) ≡ (σ_c(R)) ⋈ S.',
            'Filtrar antes da junção diminui a cardinalidade de entrada de ⋈, reduzindo memória e I/O.'
        ],
        'keyPoint': 'Push-down de σ é a heurística número 1 dos otimizadores de consulta (Elmasri 19.7).'
    }
]

CLASSICAL_BD5 = [
    {
        'id': 'bd-alg-cl1',
        'module': 'bd-algebra',
        'source': 'Elmasri Cap. 6 (6.3 & 6.5 Q3, pp. 127-129, 134) & Machado Cap. 13 (pp. 282-284)',
        'title': 'Consulta Universal na Base EMPRESA: Divisão (÷) e Equivalência em SQL',
        'problem': 'Sobre o esquema EMPRESA (`FUNCIONARIO`, `PROJETO`, `TRABALHA_EM`), recupere o `Cpf`, `Pnome` e `Unome` dos funcionários que trabalham em **TODOS** os projetos controlados pelo departamento número `5` (`Dnum = 5`). Apresente a solução via operador de Divisão (`÷`), sua decomposição em operadores básicos (`π`, `×`, `−`) e a tradução exata para SQLite.',
        'idea': '1) Isole o conjunto divisor `S = ρ[(Pno)](π[Pnumero](σ[Dnum = 5](PROJETO)))`. 2) Projete apenas `(Essn, Pno)` de `TRABALHA_EM` — removendo `Horas` para não corromper a divisão! 3) Calcule `RES_CPFS = ALOC ÷ S`, ou via operadores primitivos `T1 − π[Essn]((T1 × S) − ALOC)`. 4) Em SQLite, como não existe operador `÷` nativo, traduza `∀ p ∈ S, ∃ t ∈ ALOC` por dupla negação (`NOT EXISTS` de projeto sem alocação).',
        'code': '-- 1) Expressao usando Divisao (÷):\n-- S_PROJS  <- rho[(Pno)](pi[Pnumero](sigma[Dnum = 5](PROJETO)))\n-- ALOC     <- pi[Essn, Pno](TRABALHA_EM)\n-- CPFS_OK  <- ALOC ÷ S_PROJS\n-- FINAL    <- pi[Cpf, Pnome, Unome](CPFS_OK bowtie[Essn = Cpf] FUNCIONARIO)\n\n-- 2) Decomposicao exata sem o operador ÷ (usando apenas pi, x, -):\n-- T1       <- pi[Essn](ALOC)\n-- FALTANTES<- pi[Essn]((T1 x S_PROJS) - ALOC)\n-- CPFS_OK  <- T1 - FALTANTES\n\n-- 3) Traducao fiel para SQLite (dupla negacao NOT EXISTS):\nSELECT F.Cpf, F.Pnome, F.Unome\nFROM FUNCIONARIO AS F\nWHERE EXISTS (SELECT 1 FROM PROJETO AS P WHERE P.Dnum = 5)\n  AND NOT EXISTS (\n      SELECT 1\n      FROM PROJETO AS P\n      WHERE P.Dnum = 5\n        AND NOT EXISTS (\n            SELECT 1\n            FROM TRABALHA_EM AS T\n            WHERE T.Essn = F.Cpf\n              AND T.Pno = P.Pnumero\n        )\n  )\nORDER BY F.Cpf ASC;',
        'trace': 'Instância de teste: PROJETO(Dnum=5) = {1, 2, 3}. TRABALHA_EM possui: João(123) em {1, 2, 3}; Maria(234) em {1, 2, 3, 10}; Carlos(345) em {1, 2}.\n• T1 = {123, 234, 345}\n• T1 × S_PROJS gera 3 × 3 = 9 pares obrigatórios\n• (T1 × S_PROJS) − ALOC = {(345, 3)} -> FALTANTES = {345}\n• CPFS_OK = {123, 234, 345} − {345} = {123, 234} (João e Maria; note que o projeto extra 10 de Maria não a elimina!).'
    },
    {
        'id': 'bd-alg-cl2',
        'module': 'bd-algebra',
        'source': 'Elmasri Cap. 19 (19.1 & 19.7, pp. 478, 491-497)',
        'title': 'Otimização Heurística de Árvore de Consulta na Base EMPRESA',
        'problem': "Dada a consulta SQL: 'Para cada projeto localizado em `'Stafford'`, liste o número do projeto (`Pnumero`), o número do departamento controlador (`Dnum`) e o sobrenome (`Unome`) e endereço (`Endereco`) do gerente do departamento'. Construa a árvore algébrica canônica e transforme-a passo a passo em uma árvore otimizada aplicando as heurísticas de Elmasri Cap. 19.7.",
        'idea': "Na árvore canônica, as 3 tabelas (`PROJETO`, `DEPARTAMENTO`, `FUNCIONARIO`) sofrem dois produtos cartesianos seguidos de uma seleção única com 3 cláusulas `AND`. Aplicando as heurísticas: (1) Quebre o `AND` em seleções separadas; (2) Empurre `σ[Plocal = 'Stafford']` diretamente sobre `PROJETO`; (3) Converta `σ[Dnum = Dnumero]` e `σ[Cpf_gerente = Cpf]` em junções `⋈`; (4) Ordene primeiro `σ[Plocal='Stafford'](PROJETO) ⋈ DEPARTAMENTO` (pois tem menos linhas); (5) Empurre projeções `π` mantendo apenas as colunas usadas acima.",
        'code': "-- SQL Original:\nSELECT P.Pnumero, P.Dnum, F.Unome, F.Endereco\nFROM PROJETO AS P, DEPARTAMENTO AS D, FUNCIONARIO AS F\nWHERE P.Dnum = D.Dnumero\n  AND D.Cpf_gerente = F.Cpf\n  AND P.Plocal = 'Stafford';\n\n-- Arvore Canonica (Ingênua - NAO otimizada):\n-- pi[Pnumero, Dnum, Unome, Endereco](\n--   sigma[Dnum=Dnumero AND Cpf_gerente=Cpf AND Plocal='Stafford'](\n--     (PROJETO x DEPARTAMENTO) x FUNCIONARIO\n--   )\n-- )\n\n-- Arvore Otimizada (Passos 1 a 5 de Elmasri 19.7):\n-- P1 <- pi[Pnumero, Dnum](sigma[Plocal = 'Stafford'](PROJETO))\n-- D1 <- pi[Dnumero, Cpf_gerente](DEPARTAMENTO)\n-- F1 <- pi[Cpf, Unome, Endereco](FUNCIONARIO)\n-- J1 <- pi[Pnumero, Dnum, Cpf_gerente](P1 bowtie[Dnum = Dnumero] D1)\n-- RES <- pi[Pnumero, Dnum, Unome, Endereco](J1 bowtie[Cpf_gerente = Cpf] F1)",
        'trace': 'Comparação de volume intermediário para |PROJETO|=20 (3 em Stafford), |DEPARTAMENTO|=5, |FUNCIONARIO|=50:\n• Árvore Canônica: (20 × 5) × 50 = 5.000 tuplas largas geradas antes da primeira filtragem!\n• Árvore Otimizada: P1 tem apenas 3 tuplas (2 cols); P1 ⋈ D1 produz 3 tuplas (3 cols); J1 ⋈ F1 produz no máximo 3 tuplas finais.\nRedução de 5.000 tuplas largas para apenas 3 tuplas estreitas em todo o fluxo de execução!'
    }
]

SIMULADO_Q13_SCHEMA = 'CREATE TABLE DEPARTAMENTO (\n    Dnumero INTEGER PRIMARY KEY,\n    Dnome TEXT NOT NULL\n);\nCREATE TABLE FUNCIONARIO (\n    Cpf TEXT PRIMARY KEY,\n    Pnome TEXT NOT NULL,\n    Unome TEXT NOT NULL,\n    Dno INTEGER NOT NULL,\n    FOREIGN KEY (Dno) REFERENCES DEPARTAMENTO(Dnumero)\n);\nCREATE TABLE PROJETO (\n    Pnumero INTEGER PRIMARY KEY,\n    Pnome TEXT NOT NULL,\n    Dnum INTEGER NOT NULL,\n    FOREIGN KEY (Dnum) REFERENCES DEPARTAMENTO(Dnumero)\n);\nCREATE TABLE TRABALHA_EM (\n    Essn TEXT NOT NULL,\n    Pno INTEGER NOT NULL,\n    Horas REAL NOT NULL,\n    PRIMARY KEY (Essn, Pno),\n    FOREIGN KEY (Essn) REFERENCES FUNCIONARIO(Cpf),\n    FOREIGN KEY (Pno) REFERENCES PROJETO(Pnumero)\n);'

SIMULADO_Q13_SEED = "INSERT INTO DEPARTAMENTO (Dnumero, Dnome) VALUES\n(5, 'Pesquisa'),\n(4, 'Administracao');\n\nINSERT INTO FUNCIONARIO (Cpf, Pnome, Unome, Dno) VALUES\n('111', 'Alice', 'Nunes', 5),\n('222', 'Bruno', 'Costa', 5),\n('333', 'Carla', 'Melo', 5),\n('444', 'Daniel', 'Silva', 5),\n('555', 'Elena', 'Rocha', 4);\n\nINSERT INTO PROJETO (Pnumero, Pnome, Dnum) VALUES\n(1, 'ProdutoX', 5),\n(2, 'ProdutoY', 5),\n(10, 'Automacao', 4);\n\nINSERT INTO TRABALHA_EM (Essn, Pno, Horas) VALUES\n('111', 1, 15.0),\n('111', 2, 18.0),\n('222', 1, 10.0),\n('222', 2, 30.0),\n('444', 1, 25.0),\n('555', 10, 12.0);"

SIMULADO_Q14_SCHEMA = 'CREATE TABLE FUNCIONARIO (\n    Cpf TEXT PRIMARY KEY,\n    Pnome TEXT NOT NULL,\n    Unome TEXT NOT NULL\n);\nCREATE TABLE PROJETO (\n    Pnumero INTEGER PRIMARY KEY,\n    Pnome TEXT NOT NULL,\n    Dnum INTEGER NOT NULL\n);\nCREATE TABLE TRABALHA_EM (\n    Essn TEXT NOT NULL,\n    Pno INTEGER NOT NULL,\n    Horas REAL NOT NULL,\n    PRIMARY KEY (Essn, Pno),\n    FOREIGN KEY (Essn) REFERENCES FUNCIONARIO(Cpf),\n    FOREIGN KEY (Pno) REFERENCES PROJETO(Pnumero)\n);'

SIMULADO_Q14_SEED = "INSERT INTO FUNCIONARIO (Cpf, Pnome, Unome) VALUES\n('1234', 'Joao', 'Silva'),\n('2345', 'Maria', 'Souza'),\n('3456', 'Carlos', 'Lima'),\n('4567', 'Ana', 'Costa'),\n('5678', 'Pedro', 'Alves');\n\nINSERT INTO PROJETO (Pnumero, Pnome, Dnum) VALUES\n(1, 'ProdutoX', 5),\n(2, 'ProdutoY', 5),\n(3, 'ProdutoZ', 5),\n(10, 'Informatizacao', 4);\n\nINSERT INTO TRABALHA_EM (Essn, Pno, Horas) VALUES\n('1234', 1, 10.0),\n('1234', 2, 15.0),\n('1234', 3, 20.0),\n('2345', 1, 8.0),\n('2345', 2, 12.0),\n('2345', 3, 10.0),\n('2345', 10, 5.0),\n('3456', 1, 20.0),\n('3456', 2, 20.0),\n('4567', 10, 35.0);"

SIMULADO_BD5 = {
    'id': 'bd-sim-5',
    'title': 'Simulado Oficial MPIBD 05 — Álgebra Relacional e Otimização',
    'subtitle': 'Operadores unários (σ, π, ρ), teoria dos conjuntos, junções (⋈, *, ⟕, ⋉), divisão (÷), agregação (ℑ), árvores de consulta e tradução SQLite.',
    'durationSec': 7200,
    'questions': [
        {
            'id': 'bd-s5-q1',
            'part': 1,
            'type': 'mcq',
            'points': 0.5,
            'title': 'Propriedade de fechamento e caráter procedural',
            'prompt': '<p>Na Álgebra Relacional, por que podemos escrever expressões compostas como <code>π[Pnome](σ[Dno=5](FUNCIONARIO))</code> sem criar tabelas físicas intermediárias?</p>',
            'code': '',
            'options': [
                'Devido à propriedade de fechamento: toda operação recebe relações e retorna uma nova relação como resultado.',
                'Porque a Álgebra Relacional é declarativa e ignora a ordem das operações.',
                'Porque o operador σ modifica a tabela original em disco antes de π executar.',
                'Porque π e σ são operadores binários de junção.',
                'Porque toda tabela relacional possui no máximo uma tupla.'
            ],
            'correct': 0,
            'explanations': [
                'Correta! O fechamento garante que a saída de um operador é uma relação válida para o próximo.',
                'Incorreta: a Álgebra Relacional é procedural, não declarativa.',
                'Incorreta: consultas nunca modificam as relações armazenadas.',
                'Incorreta: ambos são operadores unários.',
                'Incorreta: relações podem ter qualquer cardinalidade.'
            ]
        },
        {
            'id': 'bd-s5-q2',
            'part': 1,
            'type': 'mcq',
            'points': 0.5,
            'title': 'Comutatividade de Seleção vs. Projeção',
            'prompt': '<p>Considere uma relação <code>R(A, B, C)</code>. Qual das equivalências abaixo é <strong>INCORRETA</strong> ou nem sempre válida?</p>',
            'code': '',
            'options': [
                'σ[A=1](σ[B=2](R)) ≡ σ[B=2](σ[A=1](R))',
                'π[A](π[A, B](R)) ≡ π[A, B](π[A](R))',
                'σ[A=1 AND B=2](R) ≡ σ[A=1](σ[B=2](R))',
                'π[A](π[A, B](R)) ≡ π[A](R)',
                'R ∪ S ≡ S ∪ R (para R e S compatíveis em união)'
            ],
            'correct': 1,
            'explanations': [
                'Incorreta (a equivalência é verdadeira): σ comuta livremente.',
                'Correta! Essa expressão é INVÁLIDA à direita: π[A](R) descarta B, impossibilitando π[A, B] depois.',
                'Incorreta (a equivalência é verdadeira): cascata de σ equivale à conjunção AND.',
                'Incorreta (a equivalência é verdadeira): como {A} ⊆ {A, B}, prevalece a projeção mais restrita.',
                'Incorreta (a equivalência é verdadeira): união é comutativa.'
            ]
        },
        {
            'id': 'bd-s5-q3',
            'part': 1,
            'type': 'mcq',
            'points': 0.5,
            'title': 'Projeção e eliminação de duplicatas',
            'prompt': '<p>A tabela <code>TRABALHA_EM(Essn, Pno, Horas)</code> tem 5 tuplas: <code>(111,1,10)</code>, <code>(111,2,20)</code>, <code>(222,1,15)</code>, <code>(333,2,10)</code>, <code>(333,3,10)</code>. Quantas tuplas possui <code>π[Essn](TRABALHA_EM)</code>?</p>',
            'code': '',
            'options': [
                '5 tuplas',
                '4 tuplas',
                '3 tuplas',
                '2 tuplas',
                '1 tupla'
            ],
            'correct': 2,
            'explanations': [
                'Incorreta: 5 seria o resultado sem eliminar duplicatas (SELECT Essn sem DISTINCT).',
                'Incorreta: há duas repetições (111 e 333), caindo de 5 para 3.',
                'Correta! Os CPFs distintos são {111, 222, 333}, totalizando 3 tuplas.',
                'Incorreta: 333 também aparece.',
                'Incorreta: são 3 valores distintos.'
            ]
        },
        {
            'id': 'bd-s5-q4',
            'part': 1,
            'type': 'mcq',
            'points': 0.5,
            'title': 'Compatibilidade de união e nomes de atributos',
            'prompt': '<p>Dadas <code>R(Codigo: int, Desc: text)</code> e <code>S(Id: int, Titulo: text)</code>, qual afirmação sobre <code>R ∪ S</code> está correta?</p>',
            'code': '',
            'options': [
                'É inválida porque os nomes das colunas diferem (Codigo vs. Id).',
                'Retorna uma relação de grau 4 concatenando as colunas.',
                'É válida apenas se R e S tiverem o mesmo número de linhas.',
                'É válida porque R e S têm mesmo grau (2) e domínios compatíveis posição a posição; a relação resultante adota os nomes de colunas de R.',
                'Mantém todas as linhas repetidas entre R e S.'
            ],
            'correct': 3,
            'explanations': [
                'Incorreta: nomes iguais não são exigidos para compatibilidade de união.',
                'Incorreta: grau 4 ocorre no produto cartesiano R × S, não na união.',
                'Incorreta: cardinalidades podem ser quaisquer.',
                'Correta! Mesmo grau + domínios compatíveis; convenção herda nomes de R.',
                'Incorreta: ∪ elimina duplicatas.'
            ]
        },
        {
            'id': 'bd-s5-q5',
            'part': 1,
            'type': 'mcq',
            'points': 0.5,
            'title': 'Consulta de negação com Diferença (−)',
            'prompt': '<p>Qual expressão em Álgebra Relacional recupera os CPFs dos funcionários que <strong>NÃO</strong> gerenciam nenhum departamento?</p>',
            'code': '',
            'options': [
                'π[Cpf](FUNCIONARIO) ÷ π[Cpf_gerente](DEPARTAMENTO)',
                'π[Cpf_gerente](DEPARTAMENTO) − π[Cpf](FUNCIONARIO)',
                'π[Cpf](σ[Cpf ≠ Cpf_gerente](FUNCIONARIO × DEPARTAMENTO))',
                'π[Cpf](FUNCIONARIO) ∩ π[Cpf_gerente](DEPARTAMENTO)',
                'π[Cpf](FUNCIONARIO) − π[Cpf_gerente](DEPARTAMENTO)'
            ],
            'correct': 4,
            'explanations': [
                'Incorreta: divisão exige compatibilidade de subconjunto de atributos (Y, X) e trata de quantificador universal.',
                'Incorreta: inverteu para S − R, resultando em ∅.',
                'Incorreta: qualquer funcionário comparará != com gerentes de outros departamentos e será incluído por engano.',
                'Incorreta: interseção retorna quem É gerente.',
                'Correta! Subtrai do universo de funcionários o conjunto dos gerentes.'
            ]
        },
        {
            'id': 'bd-s5-q6',
            'part': 1,
            'type': 'mcq',
            'points': 0.5,
            'title': 'Produto Cartesiano vs. Equijunção vs. Junção Natural',
            'prompt': '<p>Sejam <code>R(A, K)</code> com 4 tuplas e <code>S(K, B, C)</code> com 5 tuplas, onde cada tupla de <code>R</code> casa exatamente com 1 tupla de <code>S</code>. Quais os graus de <code>R × S</code>, <code>R ⋈[R.K=S.K] S</code> e <code>R * S</code>, respectivamente?</p>',
            'code': '',
            'options': [
                '5, 4 e 4',
                '5, 5 e 5',
                '6, 5 e 4',
                '4, 4 e 3',
                '5, 5 e 4'
            ],
            'correct': 4,
            'explanations': [
                'Incorreta: a equijunção não remove a coluna K duplicada.',
                'Incorreta: a junção natural reduz o grau de 5 para 4.',
                'Incorreta: a soma dos graus é 2 + 3 = 5, não 6.',
                'Incorreta: a soma dos graus é 5.',
                'Correta! Grau(R)=2 e Grau(S)=3 -> R × S tem grau 2+3=5; Equijunção mantém ambas as colunas K -> grau 5; Junção Natural (*) remove 1 coluna K -> grau 4.'
            ]
        },
        {
            'id': 'bd-s5-q7',
            'part': 1,
            'type': 'mcq',
            'points': 0.5,
            'title': 'Degeneração da Junção Natural (*)',
            'prompt': '<p>Quando duas relações não-vazias <code>A(x, y)</code> e <code>B(w, z)</code> não possuem nenhum atributo com o mesmo nome, o que acontece ao avaliar <code>A * B</code>?</p>',
            'code': '',
            'options': [
                'O resultado é sempre uma relação vazia.',
                'O resultado é a união A ∪ B.',
                'O SGBD casa automaticamente x com w pela posição das colunas.',
                'O resultado equivale ao Produto Cartesiano A × B, com |A| × |B| tuplas e grau 4.',
                'O resultado contém apenas as tuplas de A preenchidas com NULL nas colunas de B.'
            ],
            'correct': 3,
            'explanations': [
                'Incorreta: não há restrição para descartar pares quando C = ∅.',
                'Incorreta: união exige mesmo grau e soma tuplas, não concatena colunas.',
                'Incorreta: junção natural compara apenas atributos de mesmo nome, nunca por posição.',
                'Correta! Sem atributos homônimos, não há predicado de igualdade e R * S = R × S.',
                'Incorreta: preenchimento com NULL ocorre em junções externas.'
            ]
        },
        {
            'id': 'bd-s5-q8',
            'part': 1,
            'type': 'mcq',
            'points': 0.5,
            'title': 'Divisão Relacional e tuplas extras',
            'prompt': '<p>Em <code>R(Essn, Pno) ÷ S(Pno)</code> com <code>S = {(1), (2)}</code>, considere um funcionário <code>F1</code> que trabalha nos projetos <code>1, 2, 3</code> e um funcionário <code>F2</code> que trabalha apenas no projeto <code>1</code>. Quem aparece no resultado?</p>',
            'code': '',
            'options': [
                'Apenas F2.',
                'F1 e F2.',
                'Apenas F1, pois possui todos os elementos de S (o projeto extra 3 não desqualifica).',
                'Nenhum dos dois (F1 tem o projeto extra 3 e F2 não tem o 2).',
                'Apenas o projeto 3.'
            ],
            'correct': 2,
            'explanations': [
                'Incorreta: F2 falha no projeto 2.',
                'Incorreta: F2 não atende a todos os projetos de S.',
                'Correta! F1 satisfaz ∀ p ∈ {1, 2}, (F1, p) ∈ R.',
                "Incorreta: a divisão exige 'para todo s ∈ S, (y, s) ∈ R', permitindo itens extras fora de S.",
                'Incorreta: o esquema de saída da divisão é Y = (Essn), não Pno.'
            ]
        },
        {
            'id': 'bd-s5-q9',
            'part': 1,
            'type': 'mcq',
            'points': 0.5,
            'title': 'Projeção Generalizada e Agregação (ℑ)',
            'prompt': '<p>Qual expressão na Álgebra Relacional Estendida calcula corretamente o número de funcionários e o maior salário de cada departamento, mantendo apenas departamentos com mais de 3 funcionários?</p>',
            'code': '',
            'options': [
                'Dno ℑ[COUNT Cpf, MAX Salario](σ[COUNT Cpf > 3](FUNCIONARIO))',
                'σ[Qtd > 3](ρ[(Dno, Qtd, Maior)](Dno ℑ[COUNT Cpf, MAX Salario](FUNCIONARIO)))',
                'σ[Qtd > 3](ℑ[COUNT Cpf, MAX Salario](FUNCIONARIO))',
                'π[Dno, COUNT Cpf, MAX Salario](σ[Dno > 3](FUNCIONARIO))',
                'Dno ℑ[SUM Salario](π[Dno, Salario](FUNCIONARIO))'
            ],
            'correct': 1,
            'explanations': [
                'Incorreta: σ antes de ℑ não pode usar função agregada COUNT Cpf.',
                'Correta! Primeiro agrupa por Dno e calcula COUNT/MAX com ℑ, e depois filtra Qtd > 3 (equivalente ao HAVING!).',
                'Incorreta: omitiu Dno como atributo de agrupamento à esquerda de ℑ.',
                'Incorreta: π básica não agrupa tuplas nem calcula agregados, e Dno > 3 não é quantidade de funcionários.',
                'Incorreta: projeção prévia π[Dno, Salario] eliminaria salários empatados e não calcula COUNT/MAX.'
            ]
        },
        {
            'id': 'bd-s5-q10',
            'part': 1,
            'type': 'mcq',
            'points': 0.5,
            'title': 'Otimização Heurística de Árvores de Consulta',
            'prompt': '<p>Qual transformação abaixo <strong>viola</strong> a equivalência lógica ao otimizar uma árvore de consulta?</p>',
            'code': '',
            'options': [
                'Inserir π[Pnome](FUNCIONARIO) antes da junção FUNCIONARIO ⋈[Dno = Dnumero] DEPARTAMENTO, descartando Dno prematuramente.',
                'Empurrar σ[Dno = 5](FUNCIONARIO) para antes da junção FUNCIONARIO ⋈[Cpf = Essn] TRABALHA_EM.',
                'Substituir σ[Dno = Dnumero](FUNCIONARIO × DEPARTAMENTO) por FUNCIONARIO ⋈[Dno = Dnumero] DEPARTAMENTO.',
                'Quebrar σ[c1 AND c2](R) em σ[c1](σ[c2](R)).',
                'Executar primeiro a junção que produz a menor relação intermediária.'
            ],
            'correct': 0,
            'explanations': [
                'Correta (esta transformação VIOLA a consulta!): ao descartar Dno antes da junção, o atributo usado na condição Dno = Dnumero deixa de existir!',
                'Incorreta (transformação válida): Dno pertence apenas a FUNCIONARIO, logo push-down preserva o resultado.',
                'Incorreta (transformação válida): definição exata de equijunção.',
                'Incorreta (transformação válida): quebra de conjunção é regra básica.',
                'Incorreta (transformação válida): junção é associativa e executar a menor primeiro é boa heurística.'
            ]
        },
        {
            'id': 'bd-s5-q11',
            'part': 2,
            'type': 'algebra',
            'points': 1.0,
            'title': 'Escrita e Justificativa de Expressão em Álgebra Relacional',
            'prompt': '<p>Considere a relação <code>FUNCIONARIO(Cpf, Pnome, Unome, Dno, Salario)</code>.</p><p>Escreva uma expressão em Álgebra Relacional que retorne o primeiro nome (<code>Pnome</code>) e o sobrenome (<code>Unome</code>) dos funcionários do departamento <code>5</code> que ganham estritamente mais que <code>30000</code>.</p>',
            'partAPrompt': 'Parte A (0,6 pt): Digite a expressão exata na notação ASCII: pi[Pnome,Unome](sigma[Dno=5 AND Salario>30000](FUNCIONARIO))',
            'partAPoints': 0.6,
            'expectedOutput': 'pi[Pnome,Unome](sigma[Dno=5 AND Salario>30000](FUNCIONARIO))',
            'partBPrompt': 'Parte B (0,4 pt): Explique por que σ deve ser aplicada ANTES de π nessa composição e o que aconteceria se a ordem fosse invertida.',
            'partBPoints': 0.4,
            'partBKeywords': [
                'dno',
                'salario',
                'descart',
                'projecao',
                'selecao',
                'inval',
                'sigma',
                'antes'
            ],
            'partBModel': 'A seleção σ deve vir antes da projeção π porque π[Pnome,Unome] descarta as colunas Dno e Salario do esquema intermediário. Se invertêssemos para σ[Dno=5 AND Salario>30000](π[Pnome,Unome](FUNCIONARIO)), a seleção externa seria inválida por referenciar atributos que já foram removidos, além de que filtrar linhas antes com σ reduz o custo de deduplicação de π.'
        },
        {
            'id': 'bd-s5-q12',
            'part': 2,
            'type': 'bughunt',
            'points': 1.0,
            'title': 'Caça aos Bugs: Tradução Álgebra Relacional -> SQL',
            'prompt': '<p>Deseja-se traduzir fielmente para SQL a expressão algébrica abaixo, que retorna os nomes distintos dos departamentos que possuem ao menos um funcionário com salário acima de 40.000, ou seja:</p><p><code>π[Dnome](DEPARTAMENTO ⋈[Dnumero = Dno] σ[Salario > 40000](FUNCIONARIO))</code></p><p>O código SQL abaixo contém <strong>4 bugs</strong> (semânticos ou de tradução algébrica). Indique as linhas com erro e descreva cada correção.</p>',
            'numberedCode': [
                'SELECT D.Dnome',
                'FROM DEPARTAMENTO AS D',
                'LEFT JOIN FUNCIONARIO AS F',
                '  ON D.Dnumero = F.Salario',
                'WHERE F.Salario >= 40000',
                'GROUP BY F.Cpf;'
            ],
            'bugs': [
                {
                    'line': 1,
                    'explanation': 'Falta DISTINCT: a projeção algébrica π[Dnome] elimina duplicatas, mas SELECT D.Dnome sem DISTINCT repete o nome do departamento para cada funcionário encontrado.',
                    'fix': 'SELECT DISTINCT D.Dnome',
                    'keywords': [
                        'distinct',
                        'duplicata',
                        'pi',
                        'projecao'
                    ]
                },
                {
                    'line': 3,
                    'explanation': 'Uso indevido de LEFT JOIN em vez de INNER JOIN (⋈): LEFT JOIN manteria departamentos sem funcionários correspondentes com valores NULL.',
                    'fix': 'INNER JOIN FUNCIONARIO AS F',
                    'keywords': [
                        'inner',
                        'left',
                        'juncao',
                        'externa'
                    ]
                },
                {
                    'line': 4,
                    'explanation': 'Condição de junção errada: compara D.Dnumero = F.Salario em vez da chave estrangeira D.Dnumero = F.Dno.',
                    'fix': 'ON D.Dnumero = F.Dno',
                    'keywords': [
                        'dno',
                        'salario',
                        'chave',
                        'on'
                    ]
                },
                {
                    'line': 5,
                    'explanation': 'Operador relacional incorreto (>= 40000 em vez de > 40000) e presença indevida de GROUP BY F.Cpf na linha 6 (sem agregação e sem necessidade).',
                    'fix': 'WHERE F.Salario > 40000 (e remover GROUP BY F.Cpf;)',
                    'keywords': [
                        '40000',
                        '>=',
                        '>',
                        'group'
                    ]
                }
            ]
        },
        {
            'id': 'bd-s5-q13',
            'part': 2,
            'type': 'sql',
            'points': 1.0,
            'title': 'Consulta SQLite: Tradução de Junção, Seleção e Diferença (EXCEPT)',
            'prompt': "<p>Traduza para SQLite a seguinte expressão de Álgebra Relacional sobre a base EMPRESA:</p><p><code>π[Pnome, Unome](σ[Dnome = 'Pesquisa'](DEPARTAMENTO) ⋈[Dnumero = Dno] FUNCIONARIO) − π[Pnome, Unome](FUNCIONARIO ⋈[Cpf = Essn] σ[Horas &gt; 20](TRABALHA_EM))</code></p><p>Ou seja, retorne <code>Pnome, Unome</code> dos funcionários do departamento <code>'Pesquisa'</code> que <strong>NÃO</strong> possuem nenhuma alocação com mais de <code>20</code> horas em <code>TRABALHA_EM</code> (incluindo quem não está alocado em projeto algum). Ordene por <code>Pnome ASC, Unome ASC</code>.</p>",
            'schemaSql': 'CREATE TABLE DEPARTAMENTO (\n    Dnumero INTEGER PRIMARY KEY,\n    Dnome TEXT NOT NULL\n);\nCREATE TABLE FUNCIONARIO (\n    Cpf TEXT PRIMARY KEY,\n    Pnome TEXT NOT NULL,\n    Unome TEXT NOT NULL,\n    Dno INTEGER NOT NULL,\n    FOREIGN KEY (Dno) REFERENCES DEPARTAMENTO(Dnumero)\n);\nCREATE TABLE PROJETO (\n    Pnumero INTEGER PRIMARY KEY,\n    Pnome TEXT NOT NULL,\n    Dnum INTEGER NOT NULL,\n    FOREIGN KEY (Dnum) REFERENCES DEPARTAMENTO(Dnumero)\n);\nCREATE TABLE TRABALHA_EM (\n    Essn TEXT NOT NULL,\n    Pno INTEGER NOT NULL,\n    Horas REAL NOT NULL,\n    PRIMARY KEY (Essn, Pno),\n    FOREIGN KEY (Essn) REFERENCES FUNCIONARIO(Cpf),\n    FOREIGN KEY (Pno) REFERENCES PROJETO(Pnumero)\n);',
            'seedSql': "INSERT INTO DEPARTAMENTO (Dnumero, Dnome) VALUES\n(5, 'Pesquisa'),\n(4, 'Administracao');\n\nINSERT INTO FUNCIONARIO (Cpf, Pnome, Unome, Dno) VALUES\n('111', 'Alice', 'Nunes', 5),\n('222', 'Bruno', 'Costa', 5),\n('333', 'Carla', 'Melo', 5),\n('444', 'Daniel', 'Silva', 5),\n('555', 'Elena', 'Rocha', 4);\n\nINSERT INTO PROJETO (Pnumero, Pnome, Dnum) VALUES\n(1, 'ProdutoX', 5),\n(2, 'ProdutoY', 5),\n(10, 'Automacao', 4);\n\nINSERT INTO TRABALHA_EM (Essn, Pno, Horas) VALUES\n('111', 1, 15.0),\n('111', 2, 18.0),\n('222', 1, 10.0),\n('222', 2, 30.0),\n('444', 1, 25.0),\n('555', 10, 12.0);",
            'starter': '-- Tabelas: DEPARTAMENTO(Dnumero, Dnome), FUNCIONARIO(Cpf, Pnome, Unome, Dno),\n--          PROJETO(Pnumero, Pnome, Dnum), TRABALHA_EM(Essn, Pno, Horas)\n-- Traduza a diferenca (-) usando EXCEPT e ordene por Pnome ASC, Unome ASC.\nSELECT DISTINCT F.Pnome, F.Unome\nFROM FUNCIONARIO AS F\n-- complete a consulta\n',
            'modelCode': "SELECT DISTINCT F.Pnome, F.Unome\nFROM DEPARTAMENTO AS D\nJOIN FUNCIONARIO AS F ON D.Dnumero = F.Dno\nWHERE D.Dnome = 'Pesquisa'\nEXCEPT\nSELECT DISTINCT F.Pnome, F.Unome\nFROM FUNCIONARIO AS F\nJOIN TRABALHA_EM AS T ON F.Cpf = T.Essn\nWHERE T.Horas > 20\nORDER BY Pnome ASC, Unome ASC;",
            'expectedRows': [
                {
                    'Pnome': 'Alice',
                    'Unome': 'Nunes'
                },
                {
                    'Pnome': 'Carla',
                    'Unome': 'Melo'
                }
            ],
            'solutionNote': "Alice (15h e 18h) e Carla (sem projetos) pertencem a 'Pesquisa' e não têm alocação > 20h; Bruno (30h) e Daniel (25h) são removidos pelo EXCEPT; Elena é do departamento 'Administracao'."
        },
        {
            'id': 'bd-s5-q14',
            'part': 2,
            'type': 'sql',
            'points': 2.0,
            'title': 'Consulta SQLite: Divisão Relacional via Duplo NOT EXISTS',
            'prompt': '<p>Traduza para SQLite a expressão de Divisão Relacional abaixo sobre a base EMPRESA, recuperando <code>Cpf, Pnome, Unome</code> dos funcionários que trabalham em <strong>TODOS</strong> os projetos controlados pelo departamento <code>5</code> (<code>Dnum = 5</code>):</p><p><code>π[Cpf, Pnome, Unome](FUNCIONARIO ⋈[Cpf = Essn] (π[Essn, Pno](TRABALHA_EM) ÷ ρ[(Pno)](π[Pnumero](σ[Dnum = 5](PROJETO)))))</code></p><p>Utilize dupla negação com <code>NOT EXISTS</code> (lembrando que funcionários com projetos extras em outros departamentos também devem aparecer) e ordene o resultado por <code>Cpf ASC</code>.</p>',
            'schemaSql': 'CREATE TABLE FUNCIONARIO (\n    Cpf TEXT PRIMARY KEY,\n    Pnome TEXT NOT NULL,\n    Unome TEXT NOT NULL\n);\nCREATE TABLE PROJETO (\n    Pnumero INTEGER PRIMARY KEY,\n    Pnome TEXT NOT NULL,\n    Dnum INTEGER NOT NULL\n);\nCREATE TABLE TRABALHA_EM (\n    Essn TEXT NOT NULL,\n    Pno INTEGER NOT NULL,\n    Horas REAL NOT NULL,\n    PRIMARY KEY (Essn, Pno),\n    FOREIGN KEY (Essn) REFERENCES FUNCIONARIO(Cpf),\n    FOREIGN KEY (Pno) REFERENCES PROJETO(Pnumero)\n);',
            'seedSql': "INSERT INTO FUNCIONARIO (Cpf, Pnome, Unome) VALUES\n('1234', 'Joao', 'Silva'),\n('2345', 'Maria', 'Souza'),\n('3456', 'Carlos', 'Lima'),\n('4567', 'Ana', 'Costa'),\n('5678', 'Pedro', 'Alves');\n\nINSERT INTO PROJETO (Pnumero, Pnome, Dnum) VALUES\n(1, 'ProdutoX', 5),\n(2, 'ProdutoY', 5),\n(3, 'ProdutoZ', 5),\n(10, 'Informatizacao', 4);\n\nINSERT INTO TRABALHA_EM (Essn, Pno, Horas) VALUES\n('1234', 1, 10.0),\n('1234', 2, 15.0),\n('1234', 3, 20.0),\n('2345', 1, 8.0),\n('2345', 2, 12.0),\n('2345', 3, 10.0),\n('2345', 10, 5.0),\n('3456', 1, 20.0),\n('3456', 2, 20.0),\n('4567', 10, 35.0);",
            'starter': '-- Tabelas: FUNCIONARIO(Cpf, Pnome, Unome),\n--          PROJETO(Pnumero, Pnome, Dnum),\n--          TRABALHA_EM(Essn, Pno, Horas)\n-- Implemente a divisao relacional com NOT EXISTS e ordene por Cpf ASC.\nSELECT F.Cpf, F.Pnome, F.Unome\nFROM FUNCIONARIO AS F\nWHERE EXISTS (SELECT 1 FROM PROJETO AS P WHERE P.Dnum = 5)\n  AND NOT EXISTS (\n      -- complete a dupla negacao\n  )\nORDER BY F.Cpf ASC;',
            'modelCode': 'SELECT F.Cpf, F.Pnome, F.Unome\nFROM FUNCIONARIO AS F\nWHERE EXISTS (SELECT 1 FROM PROJETO AS P WHERE P.Dnum = 5)\n  AND NOT EXISTS (\n      SELECT 1\n      FROM PROJETO AS P\n      WHERE P.Dnum = 5\n        AND NOT EXISTS (\n            SELECT 1\n            FROM TRABALHA_EM AS T\n            WHERE T.Essn = F.Cpf\n              AND T.Pno = P.Pnumero\n        )\n  )\nORDER BY F.Cpf ASC;',
            'expectedRows': [
                {
                    'Cpf': '1234',
                    'Pnome': 'Joao',
                    'Unome': 'Silva'
                },
                {
                    'Cpf': '2345',
                    'Pnome': 'Maria',
                    'Unome': 'Souza'
                }
            ],
            'solutionNote': "Os projetos do Dnum=5 são {1, 2, 3}. Joao ('1234') trabalha em {1,2,3} e Maria ('2345') em {1,2,3,10}, satisfazendo ambos a divisão. Carlos ('3456') falta o projeto 3; Ana ('4567') e Pedro ('5678') não cobrem o conjunto divisor."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo bd-algebra (Frente BD II)."""
    return {
        "topics": TOPICS_BD5,
        "mcqs": MCQS_BD5,
        "certo_errado": CERTO_ERRADO_BD5,
        "classical": CLASSICAL_BD5,
        "simulado": SIMULADO_BD5,
    }
