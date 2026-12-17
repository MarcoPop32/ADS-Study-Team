# -*- coding: utf-8 -*-
"""Módulo 4 (ED II) — Tabelas Hash e Tratamento de Colisões (15 tópicos, 30 MCQs, 10 C/E, 2 Clássicos, 1 Simulado)."""
from __future__ import annotations

TOPICS_HASHING = [
    {
        "id": "ed-4-1",
        "num": "4.1",
        "title": "Tabelas de Endereçamento Direto e o Problema do Universo Grande",
        "pdfRef": "Cormen 3ª ed. Cap. 11 (11.1, pp. 216-218)",
        "summary": "Entenda a tabela de endereçamento direto (Direct-Address Table), sua busca em O(1) no pior caso e por que ela se torna inviável quando o universo U é muito maior que o conjunto de chaves K.",
        "conceptHtml": (
            "<p>Uma <strong>tabela de endereçamento direto</strong> (<em>Direct-Address Table</em>) é a forma mais simples de implementar um dicionário dinâmico quando o universo de chaves possíveis "
            "<code>U = {0, 1, ..., |U| - 1}</code> é razoavelmente pequeno. Cada posição <code>T[k]</code> do vetor armazena diretamente o registro (ou ponteiro para o registro) associado à chave <code>k</code>, "
            "ou <code>NULL</code> / sentinela caso a chave não esteja presente.</p>"
            "<p>As três operações básicas — <code>BUSCAR(T, k)</code>, <code>INSERIR(T, x)</code> e <code>REMOVER(T, x)</code> — executam em tempo <strong>O(1) no pior caso</strong>, pois a própria chave funciona como índice do vetor.</p>"
            "<p>Contudo, surge o <strong>problema do universo grande</strong>: se quisermos indexar CPFs (<code>10^11</code> possibilidades), matrículas de 10 dígitos ou strings de até 20 caracteres, o vetor <code>T</code> exigiria "
            "memória <code>Θ(|U|)</code>, desperdiçando gigabytes ou terabytes quando o conjunto real de chaves armazenadas <code>K</code> (com <code>|K| = n</code>) satisfaz <code>n &lt;&lt; |U|</code>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

#define U_MAX 100  /* Universo pequeno: chaves validas de 0 a 99 */

typedef struct {
    int ocupada;
    int valor;
} CelulaDireta;

void inicializar(CelulaDireta T[], int tam) {
    for (int i = 0; i < tam; i++) {
        T[i].ocupada = 0;
        T[i].valor = 0;
    }
}

void inserir_direto(CelulaDireta T[], int chave, int valor) {
    T[chave].ocupada = 1;
    T[chave].valor = valor;
}

int buscar_direto(const CelulaDireta T[], int chave, int *saida) {
    if (T[chave].ocupada) {
        *saida = T[chave].valor;
        return 1;
    }
    return 0;
}

int main(void) {
    CelulaDireta T[U_MAX];
    inicializar(T, U_MAX);
    inserir_direto(T, 42, 950);
    int v = 0;
    if (buscar_direto(T, 42, &v)) {
        printf("Chave 42 encontrada -> valor %d\\n", v);
    }
    return 0;
}""",
        "logicSteps": [
            "A chave k pertence a um universo finito e pequeno U = {0, ..., U_MAX - 1}, dispensando qualquer função de espalhamento.",
            "Inserção, busca e remoção acessam diretamente T[k] em tempo constante O(1) no pior caso.",
            "O custo de espaço é Θ(|U|), tornando a técnica impraticável se |U| for enorme (ex.: chaves de 64 bits) e n = |K| for pequeno.",
            "Para resolver esse desperdício sem perder o acesso em O(1) esperado, reduzimos U para uma tabela de tamanho m = Θ(n) usando uma função hash."
        ],
        "pitfall": (
            "Confundir complexidade de <strong>tempo</strong> com complexidade de <strong>espaço</strong>: o endereçamento direto oferece busca <code>O(1)</code> no pior caso, "
            "mas exige espaço <code>Θ(|U|)</code>, não <code>Θ(n)</code>. Se o universo tiver chaves esparsas até <code>10^9</code> para guardar apenas 500 elementos, alocá-lo estoura a memória."
        ),
        "memoryDiagram": {
            "caption": "Tabela de Endereçamento Direto T[0..9] para U = {0..9} com K = {2, 5, 8}: slots não usados permanecem vazios.",
            "cells": [
                {"idx": 0, "addr": "T[0]", "val": "VAZIO", "tag": "livre"},
                {"idx": 1, "addr": "T[2]", "val": "Dado(2)", "tag": "chave 2", "active": True},
                {"idx": 2, "addr": "T[5]", "val": "Dado(5)", "tag": "chave 5", "active": True},
                {"idx": 3, "addr": "T[8]", "val": "Dado(8)", "tag": "chave 8", "active": True},
                {"idx": 4, "addr": "T[9]", "val": "VAZIO", "tag": "desperdício se |U|>>n"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-1",
                "tabLabel": "Acesso T[k]",
                "badge": "1D • O(1)",
                "title": "Inserção e busca direta em T[k]",
                "desc": "Acompanhe como a chave k indexa diretamente o vetor T sem laços ou colisões.",
                "kind": "1d",
                "codeLines": [
                    "int T[6] = {-1, -1, -1, -1, -1, -1};",
                    "T[4] = 80;",
                    "T[1] = 35;",
                    "int res = T[4];"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"res": "?"},
                        "note": "Tabela direta T[0..5] inicializada com -1 (vazio).",
                        "cells": [
                            {"idx": 0, "addr": "T[0]", "label": "0", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "T[1]", "label": "1", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "T[2]", "label": "2", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "T[3]", "label": "3", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "T[4]", "label": "4", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 5, "addr": "T[5]", "label": "5", "val": "-1", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"chave": "4", "valor": "80"},
                        "note": "T[4] recebe 80 em 1 acesso O(1).",
                        "cells": [
                            {"idx": 0, "addr": "T[0]", "label": "0", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "T[1]", "label": "1", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "T[2]", "label": "2", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "T[3]", "label": "3", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "T[4]", "label": "4", "val": "80", "active": True, "ptrs": ["k=4"]},
                            {"idx": 5, "addr": "T[5]", "label": "5", "val": "-1", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"chave": "1", "valor": "35"},
                        "note": "T[1] recebe 35 diretamente.",
                        "cells": [
                            {"idx": 0, "addr": "T[0]", "label": "0", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "T[1]", "label": "1", "val": "35", "active": True, "ptrs": ["k=1"]},
                            {"idx": 2, "addr": "T[2]", "label": "2", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "T[3]", "label": "3", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "T[4]", "label": "4", "val": "80", "active": False, "ptrs": []},
                            {"idx": 5, "addr": "T[5]", "label": "5", "val": "-1", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"res": "80"},
                        "note": "Busca por k=4 lê T[4] e obtém 80 instantaneamente.",
                        "cells": [
                            {"idx": 0, "addr": "T[0]", "label": "0", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "T[1]", "label": "1", "val": "35", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "T[2]", "label": "2", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "T[3]", "label": "3", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "T[4]", "label": "4", "val": "80", "active": True, "ptrs": ["res"]},
                            {"idx": 5, "addr": "T[5]", "label": "5", "val": "-1", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-4-2",
        "num": "4.2",
        "title": "Conceito de Tabela Hash e Fator de Carga (α = n/m)",
        "pdfRef": "Cormen 3ª ed. Cap. 11 (11.2, pp. 218-222); Ziviani Cap. 5 (5.5, pp. 394-397)",
        "summary": "Compreenda o mapeamento h: U -> {0, ..., m-1}, o inevitável fenômeno das colisões (Princípio da Casa dos Pombos) e o significado do fator de carga α = n/m.",
        "conceptHtml": (
            "<p>Uma <strong>Tabela Hash</strong> (tabela de dispersão ou espalhamento) reduz o espaço exigido de <code>Θ(|U|)</code> para <code>Θ(m)</code> — tipicamente proporcional ao número de chaves armazenadas <code>n</code> — "
            "por meio de uma <strong>função hash</strong> determinística <code>h: U → {0, 1, ..., m - 1}</code>, que calcula o índice <code>h(k)</code> onde a chave <code>k</code> deve ser armazenada.</p>"
            "<p>Como <code>|U| &gt; m</code>, pelo <strong>Princípio da Casa dos Pombos</strong> sempre existirão chaves distintas <code>k1 ≠ k2</code> tais que <code>h(k1) = h(k2)</code>. Esse evento chama-se <strong>colisão</strong>. "
            "Uma boa função hash reduz colisões distribuindo chaves uniformemente, mas nunca elimina totalmente a possibilidade de colisão em um universo grande.</p>"
            "<p>A métrica central de ocupação é o <strong>fator de carga</strong> <code>α = n / m</code>, onde <code>n</code> é a quantidade de elementos armazenados e <code>m</code> é o número de posições (slots) da tabela:</p>"
            "<ul>"
            "<li>Em <strong>encadeamento separado</strong>, cada slot guarda uma lista, logo <code>α</code> representa o tamanho médio das listas e pode ser <code>&gt; 1</code>.</li>"
            "<li>Em <strong>endereçamento aberto</strong>, todos os elementos ficam dentro do próprio vetor, portanto sempre vale <code>0 ≤ α ≤ 1</code> (com <code>n ≤ m</code>).</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

#define M 7

int hash_simples(int chave) {
    return chave % M;
}

int main(void) {
    int chaves[4] = {15, 22, 8, 19};
    int n = 4;
    double alpha = (double)n / M;

    for (int i = 0; i < n; i++) {
        printf("k = %d -> h(k) = %d\\n", chaves[i], hash_simples(chaves[i]));
    }
    printf("Fator de carga alpha = %d / %d = %.2f\\n", n, M, alpha);
    return 0;
}""",
        "logicSteps": [
            "A função hash h(k) transforma uma chave k de um universo U enorme em um índice válido no intervalo [0, m - 1].",
            "No exemplo, 15 % 7 = 1 e 22 % 7 = 1 e 8 % 7 = 1: três chaves distintas mapeiam para o mesmo slot 1, gerando colisões.",
            "O fator de carga α = n / m mede o quão cheia está a tabela (4 / 7 ≈ 0,57) e determina diretamente o custo esperado de busca e inserção."
        ],
        "pitfall": (
            "Achar que duas chaves diferentes só colidem se a função hash for 'ruim', ou calcular <code>alpha = n / m</code> em C usando divisão inteira (<code>int / int</code>), "
            "o que trunca <code>4 / 7</code> para <code>0</code>! Sempre faça cast para <code>double</code> ao calcular <code>α</code>."
        ),
        "memoryDiagram": {
            "caption": "Mapeamento h(k) = k mod 7 para n = 4 chaves: colisão inevitável no índice 1 e α = 4/7 ≈ 0,57.",
            "cells": [
                {"idx": 0, "addr": "slot 0", "val": "-", "tag": "vazio"},
                {"idx": 1, "addr": "slot 1", "val": "15, 22, 8", "tag": "COLISÃO (h=1)", "active": True},
                {"idx": 2, "addr": "slot 2", "val": "-", "tag": "vazio"},
                {"idx": 3, "addr": "slot 5", "val": "19", "tag": "h(19)=5", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-2",
                "tabLabel": "Colisão & α",
                "badge": "1D • Hashing",
                "title": "Calculando índices e detectando colisão em m = 7",
                "desc": "Observe como chaves distintas disputam o slot 1 enquanto α cresce até 4/7.",
                "kind": "1d",
                "codeLines": [
                    "int h0 = 15 % 7; // 1",
                    "int h1 = 19 % 7; // 5",
                    "int h2 = 22 % 7; // 1 (colisao!)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"k": "15", "h(k)": "1", "n": "1", "alpha": "0.14"},
                        "note": "15 % 7 = 1. Slot 1 recebe 15.",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "15", "active": True, "ptrs": ["h=1"]},
                            {"idx": 2, "addr": "2", "label": "2", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "3", "label": "3", "val": "-", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "4", "label": "4", "val": "-", "active": False, "ptrs": []},
                            {"idx": 5, "addr": "5", "label": "5", "val": "-", "active": False, "ptrs": []},
                            {"idx": 6, "addr": "6", "label": "6", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"k": "19", "h(k)": "5", "n": "2", "alpha": "0.29"},
                        "note": "19 % 7 = 5. Slot 5 está livre e recebe 19.",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "15", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "2", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "3", "label": "3", "val": "-", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "4", "label": "4", "val": "-", "active": False, "ptrs": []},
                            {"idx": 5, "addr": "5", "label": "5", "val": "19", "active": True, "ptrs": ["h=5"]},
                            {"idx": 6, "addr": "6", "label": "6", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"k": "22", "h(k)": "1", "n": "3", "alpha": "0.43"},
                        "note": "22 % 7 = 1! Colisão com 15 no slot 1 (exige estratégia de tratamento).",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "15|22", "active": True, "ptrs": ["COLISÃO"]},
                            {"idx": 2, "addr": "2", "label": "2", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "3", "label": "3", "val": "-", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "4", "label": "4", "val": "-", "active": False, "ptrs": []},
                            {"idx": 5, "addr": "5", "label": "5", "val": "19", "active": False, "ptrs": []},
                            {"idx": 6, "addr": "6", "label": "6", "val": "-", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-4-3",
        "num": "4.3",
        "title": "Funções Hash: Método da Divisão e Escolha de m Primo",
        "pdfRef": "Cormen 3ª ed. Cap. 11 (11.3.1, pp. 222-224); Ziviani Cap. 5 (5.5.1, pp. 398-401)",
        "summary": "Aprenda o método da divisão h(k) = k mod m, por que m = 2^p ou 10^p são péssimas escolhas, por que usar primos longe de potências de 2 e como tratar chaves negativas em C.",
        "conceptHtml": (
            "<p>No <strong>método da divisão</strong>, definimos <code>h(k) = k mod m</code>. Ele é extremamente rápido (uma única instrução de resto), mas exige cuidado rigoroso na escolha de <code>m</code>:</p>"
            "<ul>"
            "<li><strong>Nunca use <code>m = 2^p</code>:</strong> o resto <code>k mod 2^p</code> depende exclusivamente dos <code>p</code> bits menos significativos de <code>k</code>, ignorando todo o restante da chave!</li>"
            "<li><strong>Evite <code>m = 10^p</code> ou múltiplos de fatores comuns às chaves:</strong> se todas as chaves forem pares e <code>m</code> for par, os índices ímpares nunca serão usados.</li>"
            "<li><strong>Regra de ouro (Cormen):</strong> escolha <code>m</code> como um <strong>número primo que não seja muito próximo de uma potência exata de 2</strong> (por exemplo, para ~2000 elementos com listas pequenas, <code>m = 701</code> está distante de <code>512</code> e <code>1024</code>).</li>"
            "</ul>"
            "<p><strong>Cuidado em C com chaves negativas:</strong> o operador <code>%</code> em C preserva o sinal do dividendo (<code>-10 % 7 == -3</code>), causando acesso fora dos limites do vetor! Use <code>((k % m) + m) % m</code> para normalizar no intervalo <code>[0, m - 1]</code>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

int hash_divisao(int k, int m) {
    int r = k % m;
    if (r < 0) {
        r += m; /* Garante indice no intervalo [0, m - 1] */
    }
    return r;
}

int main(void) {
    int m_bom = 13; /* Primo distante de 8 e 16 */
    int m_ruim = 8; /* Potencia de 2: olha so os 3 ultimos bits */
    int chaves[4] = {16, 24, 32, -5};

    for (int i = 0; i < 4; i++) {
        printf("k=%3d | mod %d -> %2d | mod %d -> %2d\\n",
               chaves[i], m_bom, hash_divisao(chaves[i], m_bom),
               m_ruim, hash_divisao(chaves[i], m_ruim));
    }
    return 0;
}""",
        "logicSteps": [
            "Chaves múltiplas de 8 (16, 24, 32) possuem os mesmos 3 bits finais (000) e colidem todas no índice 0 quando m = 8 = 2^3.",
            "Com m = 13 (primo longe de potências de 2), 16 mod 13 = 3, 24 mod 13 = 11 e 32 mod 13 = 6 — zero colisões.",
            "Para k = -5, -5 % 13 em C vale -5; somando m = 13 obtemos 8, evitando segmentação por índice negativo."
        ],
        "pitfall": (
            "Usar diretamente <code>tabela[k % m]</code> quando <code>k</code> pode ser negativo (ou resultado de soma de caracteres <code>char</code> com sinal!). "
            "Em C, <code>(-5) % 13</code> é <code>-5</code>, gerando <em>buffer underflow</em> e comportamento indefinido."
        ),
        "memoryDiagram": {
            "caption": "Comparação para {16, 24, 32}: m = 8 concentra todas no slot 0; m = 13 espalha em 3, 11 e 6.",
            "cells": [
                {"idx": 0, "addr": "m=8 [0]", "val": "16, 24, 32", "tag": "3 colisões!"},
                {"idx": 1, "addr": "m=13 [3]", "val": "16", "tag": "16 % 13 = 3", "active": True},
                {"idx": 2, "addr": "m=13 [6]", "val": "32", "tag": "32 % 13 = 6", "active": True},
                {"idx": 3, "addr": "m=13 [11]", "val": "24", "tag": "24 % 13 = 11", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-3",
                "tabLabel": "Normalização %",
                "badge": "1D • Divisão",
                "title": "Normalizando chaves negativas no método da divisão",
                "desc": "Veja como k = -5 é convertido em índice válido em [0, 12].",
                "kind": "1d",
                "codeLines": [
                    "int r = -5 % 13;",
                    "if (r < 0) r += 13;",
                    "int idx = r;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"k": "-5", "m": "13", "r": "-5"},
                        "note": "Em C99/C11, -5 % 13 produz -5 (inválido como índice!).",
                        "cells": [
                            {"idx": 0, "addr": "r", "label": "r", "val": "-5", "active": True, "ptrs": ["NEGATIVO!"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"k": "-5", "m": "13", "r": "8"},
                        "note": "r < 0 é verdadeiro: r += 13 ajusta r para 8.",
                        "cells": [
                            {"idx": 0, "addr": "r", "label": "r", "val": "8", "active": True, "ptrs": ["VÁLIDO"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"idx": "8"},
                        "note": "Índice final idx = 8 pertence a [0, 12].",
                        "cells": [
                            {"idx": 0, "addr": "idx", "label": "idx", "val": "8", "active": True, "ptrs": ["T[8]"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-4-4",
        "num": "4.4",
        "title": "Método da Multiplicação e Hashing Universal (Noção)",
        "pdfRef": "Cormen 3ª ed. Cap. 11 (11.3.2-11.3.3, pp. 224-228)",
        "summary": "Explore o método da multiplicação h(k) = floor(m * ((k * A) mod 1)) com a constante de Knuth A ≈ 0,618 e o conceito de Hashing Universal contra entradas adversárias.",
        "conceptHtml": (
            "<p>No <strong>método da multiplicação</strong>, o valor de <code>m</code> não é crítico — em geral escolhe-se <code>m = 2^p</code> para otimização binária. A função opera em duas etapas com uma constante real <code>0 &lt; A &lt; 1</code>:</p>"
            "<ol>"
            "<li>Multiplica-se a chave <code>k</code> por <code>A</code> e extrai-se a parte fracionária: <code>(k · A) mod 1 = k · A - ⌊k · A⌋</code>.</li>"
            "<li>Multiplica-se essa fração por <code>m</code> e toma-se o piso: <code>h(k) = ⌊m · ((k · A) mod 1)⌋</code>.</li>"
            "</ol>"
            "<p>Donald Knuth sugeriu usar a razão áurea conjugada: <code>A ≈ (√5 - 1) / 2 ≈ 0,6180339887</code>, pois ela espalha múltiplos inteiros consecutivos de forma altamente uniforme no intervalo <code>[0, 1)</code>.</p>"
            "<p><strong>Hashing Universal:</strong> qualquer função hash <em>fixa</em> possui um conjunto de chaves adversárias que colidem todas no mesmo slot (degradando a tabela para <code>Θ(n)</code>, ataque DoS de hash). "
            "No <strong>hashing universal</strong>, escolhemos <code>h</code> <em>aleatoriamente</em> em tempo de execução de uma família <code>H</code> tal que, para quaisquer <code>k1 ≠ k2</code>, "
            "<code>Pr[h(k1) = h(k2)] ≤ 1/m</code>. Exemplo clássico (Carter-Wegman): <code>h_{a,b}(k) = ((a·k + b) mod p) mod m</code>, com primo <code>p &gt; |U|</code>, <code>a ∈ {1..p-1}</code> e <code>b ∈ {0..p-1}</code> sorteados.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <math.h>

int hash_multiplicacao(int k, int m) {
    const double A = 0.6180339887498949; /* (sqrt(5) - 1) / 2 */
    double prod = (double)k * A;
    double frac = prod - floor(prod);
    return (int)floor((double)m * frac);
}

int hash_universal_ex(int k, int a, int b, int p, int m) {
    long long val = ((long long)a * k + b) % p;
    if (val < 0) val += p;
    return (int)(val % m);
}

int main(void) {
    int m = 16; /* Potencia de 2 funciona muito bem aqui! */
    for (int k = 100; k <= 103; k++) {
        printf("Mult h(%d) = %d | Univ(a=3,b=5,p=1019) = %d\\n",
               k, hash_multiplicacao(k, m), hash_universal_ex(k, 3, 5, 1019, m));
    }
    return 0;
}""",
        "logicSteps": [
            "No método da multiplicação, k * A gera um número real cuja parte fracionária varia de maneira quase uniforme mesmo quando m = 2^p.",
            "Multiplicar a parte fracionária por m e truncar com floor mapeia exatamente para {0, 1, ..., m - 1}.",
            "No hashing universal, os parâmetros aleatórios (a, b) escolhidos na criação da tabela garantem que nenhum adversário consiga fabricar colisões sistemáticas antes da execução."
        ],
        "pitfall": (
            "Confundir a constante <code>A = (√5 - 1)/2 ≈ 0,618</code> com <code>1,618</code> (razão áurea) ou esquecer de usar <code>long long</code> no cálculo de <code>a * k + b</code> "
            "no hashing universal, causando <em>integer overflow</em> antes do <code>mod p</code>."
        ),
        "memoryDiagram": {
            "caption": "Fluxo do método da multiplicação para k = 100, A ≈ 0,618034 e m = 16: k·A = 61,8034 -> frac = 0,8034 -> ⌊16·0,8034⌋ = 12.",
            "cells": [
                {"idx": 0, "addr": "k", "val": "100", "tag": "chave"},
                {"idx": 1, "addr": "k*A", "val": "61.8034", "tag": "produto"},
                {"idx": 2, "addr": "frac", "val": "0.8034", "tag": "(k*A) mod 1"},
                {"idx": 3, "addr": "h(k)", "val": "12", "tag": "floor(16 * 0.8034)", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-4",
                "tabLabel": "Multiplicação",
                "badge": "1D • Knuth",
                "title": "Execução passo a passo do método da multiplicação",
                "desc": "Acompanhe k=100 e k=101 com A = 0,618034 e m = 16.",
                "kind": "1d",
                "codeLines": [
                    "double prod = k * 0.618034;",
                    "double frac = prod - floor(prod);",
                    "int h = (int)(16 * frac);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"k": "100", "prod": "61.8034"},
                        "note": "Para k=100, k * A = 61.8034.",
                        "cells": [
                            {"idx": 0, "addr": "prod", "label": "prod", "val": "61.8034", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"k": "100", "frac": "0.8034"},
                        "note": "Descarta a parte inteira (61), restando frac = 0.8034.",
                        "cells": [
                            {"idx": 0, "addr": "frac", "label": "frac", "val": "0.8034", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"k": "100", "h": "12"},
                        "note": "16 * 0.8034 = 12.8544 -> piso resulta em h(100) = 12.",
                        "cells": [
                            {"idx": 0, "addr": "h", "label": "h(100)", "val": "12", "active": True, "ptrs": ["slot 12"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-4-5",
        "num": "4.5",
        "title": "Funções Hash para Strings (Soma vs. Polinomial de Horner)",
        "pdfRef": "Ziviani Cap. 5 (5.5.1, pp. 398-401); Drozdek 4ª ed. Cap. 10 (10.1, pp. 567-569)",
        "summary": "Compare a soma simples de caracteres (que colide em anagramas) com o hash polinomial avaliado pelo método de Horner com módulo incremental.",
        "conceptHtml": (
            "<p>Para armazenar palavras ou identificadores textuais, precisamos converter uma string <code>s[0..L-1]</code> em um inteiro no intervalo <code>[0, m - 1]</code>.</p>"
            "<p><strong>Abordagem ingênua (Soma de ASCII):</strong> fazer <code>sum(s[i]) mod m</code> é comutativo. Consequentemente, todos os <strong>anagramas</strong> (<code>\"AMOR\"</code>, <code>\"ROMA\"</code>, <code>\"MORA\"</code>, <code>\"RAMO\"</code>) produzem exatamente o mesmo hash e colidem! "
            "Além disso, strings curtas concentram valores em uma faixa estreita.</p>"
            "<p><strong>Hash Polinomial com Método de Horner:</strong> interpretamos a string como um polinômio numa base inteira <code>B</code> (ex.: <code>B = 31</code> ou <code>B = 131</code>):<br>"
            "<code>H(s) = (s[0]·B^(L-1) + s[1]·B^(L-2) + ... + s[L-1]) mod m</code>.<br>"
            "Pelo algoritmo de <strong>Horner</strong>, calculamos em <code>O(L)</code> sem potenciação nem <em>overflow</em> aplicando <code>% m</code> a cada passo:</p>"
            "<p><code>h = (h * B + (unsigned char)s[i]) % m</code></p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

int hash_soma(const char *s, int m) {
    int soma = 0;
    for (int i = 0; s[i] != '\\0'; i++) {
        soma += (unsigned char)s[i];
    }
    return soma % m;
}

int hash_horner(const char *s, int m) {
    unsigned long long h = 0;
    const unsigned long long B = 31;
    for (int i = 0; s[i] != '\\0'; i++) {
        h = (h * B + (unsigned char)s[i]) % (unsigned long long)m;
    }
    return (int)h;
}

int main(void) {
    int m = 97;
    printf("Soma  AMOR=%d ROMA=%d\\n", hash_soma("AMOR", m), hash_soma("ROMA", m));
    printf("Horner AMOR=%d ROMA=%d\\n", hash_horner("AMOR", m), hash_horner("ROMA", m));
    return 0;
}""",
        "logicSteps": [
            "Na soma simples, 'AMOR' e 'ROMA' somam os mesmos códigos ASCII (65+77+79+82 = 303), resultando em 303 % 97 = 12 para ambos.",
            "No método de Horner com B = 31, cada posição i recebe um peso diferente (B^(L-1-i)), diferenciando a ordem dos caracteres.",
            "Aplicar % m dentro do laço mantém h sempre menor que m, evitando overflow mesmo para strings longas, e o cast (unsigned char) previne valores negativos em caracteres acentuados."
        ],
        "pitfall": (
            "Calcular <code>pow(B, i)</code> em ponto flutuante (impreciso e lento) ou somar <code>s[i]</code> diretamente sem <code>(unsigned char)</code> em strings UTF-8/acentos, "
            "onde bytes acima de 127 são interpretados como <code>char</code> negativo e produzem índice negativo!"
        ),
        "memoryDiagram": {
            "caption": "Horner passo a passo para \"AB\" (ASCII 65, 66) com B = 31, m = 97: passo 0 -> 65; passo 1 -> (65*31 + 66) % 97 = 2081 % 97 = 44.",
            "cells": [
                {"idx": 0, "addr": "init", "val": "h = 0", "tag": "início"},
                {"idx": 1, "addr": "s[0]='A'", "val": "h = 65", "tag": "(0*31 + 65) % 97", "active": True},
                {"idx": 2, "addr": "s[1]='B'", "val": "h = 44", "tag": "(65*31 + 66) % 97", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-5",
                "tabLabel": "Horner String",
                "badge": "1D • String",
                "title": "Diferença de \"AB\" vs \"BA\" no hash de Horner (B=31, m=97)",
                "desc": "Veja por que a ordem dos caracteres altera o resultado no algoritmo de Horner.",
                "kind": "1d",
                "codeLines": [
                    "h = 0;",
                    "h = (h * 31 + 'A') % 97; // 65",
                    "h = (h * 31 + 'B') % 97; // 44"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"h": "0", "B": "31", "m": "97"},
                        "note": "Acumulador h inicia zerado.",
                        "cells": [
                            {"idx": 0, "addr": "s[0]", "label": "'A'", "val": "65", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "s[1]", "label": "'B'", "val": "66", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"char": "'A' (65)", "h": "65"},
                        "note": "(0 * 31 + 65) % 97 = 65.",
                        "cells": [
                            {"idx": 0, "addr": "s[0]", "label": "'A'", "val": "65", "active": True, "ptrs": ["h=65"]},
                            {"idx": 1, "addr": "s[1]", "label": "'B'", "val": "66", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"char": "'B' (66)", "h": "44"},
                        "note": "(65 * 31 + 66) % 97 = 2081 % 97 = 44 (para \"BA\" daria (66*31+65)%97 = 74!).",
                        "cells": [
                            {"idx": 0, "addr": "s[0]", "label": "'A'", "val": "65", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "s[1]", "label": "'B'", "val": "66", "active": True, "ptrs": ["h=44"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-4-6",
        "num": "4.6",
        "title": "Tratamento de Colisões: Encadeamento Separado (Separate Chaining)",
        "pdfRef": "Cormen 3ª ed. Cap. 11 (11.2, pp. 218-222); Ziviani Cap. 5 (5.5.2, pp. 402-406)",
        "summary": "Implemente colisões com listas encadeadas por bucket: entenda inserção no início O(1), busca na lista do slot h(k) e remoção segura sem perder ponteiros.",
        "conceptHtml": (
            "<p>No <strong>encadeamento separado</strong> (<em>Separate Chaining</em>), cada slot <code>T[i]</code> da tabela hash armazena um ponteiro para a cabeça de uma <strong>lista encadeada</strong> (um <em>bucket</em>) contendo todas as chaves cuja função hash resulta em <code>i</code>.</p>"
            "<ul>"
            "<li><strong>Inserção:</strong> calcula <code>i = h(k)</code>. Se a chave não existir (caso proíba duplicatas) ou simplesmente inserindo sem verificação, cria um novo nó e o encadeia no início de <code>T[i]</code> em <code>O(1)</code>.</li>"
            "<li><strong>Busca:</strong> calcula <code>i = h(k)</code> e percorre linearmente apenas a lista <code>T[i]</code> até encontrar <code>k</code> ou chegar a <code>NULL</code>.</li>"
            "<li><strong>Remoção:</strong> localiza o nó na lista <code>T[i]</code> mantendo ponteiro para o nó anterior (<code>ant</code>), ajusta o encadeamento e libera com <code>free()</code>.</li>"
            "</ul>"
            "<p>Vantagem marcante: a tabela nunca fica 'cheia' no limite <code>n = m</code> — o fator de carga <code>α = n / m</code> pode crescer acima de 1, embora listas muito longas degradem o desempenho.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

#define M 5

typedef struct No {
    int chave;
    struct No *prox;
} No;

int h(int k) {
    int r = k % M;
    return r < 0 ? r + M : r;
}

void inserir_chain(No *T[], int k) {
    int idx = h(k);
    No *cur = T[idx];
    while (cur != NULL) {
        if (cur->chave == k) return; /* Evita duplicata */
        cur = cur->prox;
    }
    No *novo = (No *)malloc(sizeof(No));
    if (novo == NULL) return;
    novo->chave = k;
    novo->prox = T[idx];
    T[idx] = novo;
}

int buscar_chain(No *T[], int k) {
    No *cur = T[h(k)];
    while (cur != NULL) {
        if (cur->chave == k) return 1;
        cur = cur->prox;
    }
    return 0;
}

int main(void) {
    No *T[M] = {NULL};
    inserir_chain(T, 12); /* 12 % 5 = 2 */
    inserir_chain(T, 7);  /* 7 % 5 = 2 -> colisao */
    inserir_chain(T, 22); /* 22 % 5 = 2 -> colisao */
    printf("Busca 7: %d | Busca 9: %d\\n", buscar_chain(T, 7), buscar_chain(T, 9));
    return 0;
}""",
        "logicSteps": [
            "O vetor T possui M ponteiros iniciais apontando para NULL (listas vazias).",
            "Ao inserir 12, 7 e 22 (todos com resto 2 módulo 5), cada novo nó é inserido na cabeça de T[2], formando a lista 22 -> 7 -> 12 -> NULL.",
            "A busca por 7 vai direto ao bucket T[2] e percorre apenas os nós desse bucket, ignorando os demais slots.",
            "Na remoção, deve-se liberar cada nó com free() ao destruir a tabela para evitar memory leak."
        ],
        "pitfall": (
            "Ao remover ou liberar a tabela inteira no encadeamento separado, esquecer de percorrer cada bucket <code>T[i]</code> dando <code>free()</code> em todos os nós da lista "
            "(guardar <code>prox</code> antes de chamar <code>free(cur)</code>) causa <em>memory leak</em> ou <em>use-after-free</em>."
        ),
        "memoryDiagram": {
            "caption": "Tabela T[0..4] após inserir 12, 7 e 22 (inserção no início do bucket T[2]):",
            "cells": [
                {"idx": 0, "addr": "T[0]", "val": "NULL", "tag": "lista vazia"},
                {"idx": 1, "addr": "T[1]", "val": "NULL", "tag": "lista vazia"},
                {"idx": 2, "addr": "T[2]", "val": "22 -> 7 -> 12 -> NULL", "tag": "3 nós colididos", "active": True},
                {"idx": 3, "addr": "T[3]", "val": "NULL", "tag": "lista vazia"},
                {"idx": 4, "addr": "T[4]", "val": "NULL", "tag": "lista vazia"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-6",
                "tabLabel": "Bucket T[2]",
                "badge": "1D • Chaining",
                "title": "Encadeamento separado na cabeça do bucket T[2]",
                "desc": "Veja como cada colisão em h(k)=2 encadeia o novo nó no início da lista.",
                "kind": "1d",
                "codeLines": [
                    "inserir(T, 12); // h=2",
                    "inserir(T, 7);  // h=2",
                    "inserir(T, 22); // h=2"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"k": "12", "h": "2"},
                        "note": "T[2] recebe nó 12 -> NULL.",
                        "cells": [
                            {"idx": 0, "addr": "T[0]", "label": "0", "val": "NULL", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "T[1]", "label": "1", "val": "NULL", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "T[2]", "label": "2", "val": "12", "active": True, "ptrs": ["head"]},
                            {"idx": 3, "addr": "T[3]", "label": "3", "val": "NULL", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "T[4]", "label": "4", "val": "NULL", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"k": "7", "h": "2"},
                        "note": "7 entra no início de T[2]: lista vira 7 -> 12.",
                        "cells": [
                            {"idx": 0, "addr": "T[0]", "label": "0", "val": "NULL", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "T[1]", "label": "1", "val": "NULL", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "T[2]", "label": "2", "val": "7->12", "active": True, "ptrs": ["head"]},
                            {"idx": 3, "addr": "T[3]", "label": "3", "val": "NULL", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "T[4]", "label": "4", "val": "NULL", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"k": "22", "h": "2"},
                        "note": "22 entra na cabeça de T[2]: 22 -> 7 -> 12 -> NULL.",
                        "cells": [
                            {"idx": 0, "addr": "T[0]", "label": "0", "val": "NULL", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "T[1]", "label": "1", "val": "NULL", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "T[2]", "label": "2", "val": "22->7->12", "active": True, "ptrs": ["head"]},
                            {"idx": 3, "addr": "T[3]", "label": "3", "val": "NULL", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "T[4]", "label": "4", "val": "NULL", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-4-7",
        "num": "4.7",
        "title": "Análise do Encadeamento Separado (SUHA e O(1 + α))",
        "pdfRef": "Cormen 3ª ed. Cap. 11 (11.2, pp. 219-222)",
        "summary": "Entenda a Hipótese de Hashing Uniforme Simples (SUHA), por que buscas com sucesso e sem sucesso custam Θ(1 + α) no caso médio e quando ocorre o pior caso Θ(n).",
        "conceptHtml": (
            "<p>Para analisar o desempenho médio do encadeamento separado, adotamos a <strong>Hipótese de Hashing Uniforme Simples (SUHA — <em>Simple Uniform Hashing Assumption</em>)</strong>: "
            "supõe-se que qualquer chave dada tem a mesma probabilidade <code>1/m</code> de ser mapeada para qualquer um dos <code>m</code> slots, independentemente de onde as demais chaves foram colocadas.</p>"
            "<p>Sob SUHA, o comprimento esperado de cada lista <code>T[j]</code> é exatamente <code>E[n_j] = α = n / m</code>. Assim:</p>"
            "<ul>"
            "<li><strong>Busca sem sucesso (Teorema 11.1 de Cormen):</strong> calcula <code>h(k)</code> em <code>O(1)</code> e percorre toda a lista de comprimento esperado <code>α</code>: tempo esperado <strong><code>Θ(1 + α)</code></strong>.</li>"
            "<li><strong>Busca com sucesso (Teorema 11.2 de Cormen):</strong> o número esperado de elementos examinados é <code>1 + α/2 - α/(2n)</code>, resultando também em <strong><code>Θ(1 + α)</code></strong>.</li>"
            "</ul>"
            "<p>Se o número de slots for proporcional ao número de chaves (<code>m = Ω(n)</code>, logo <code>α = n/m = O(1)</code>), todas as operações de dicionário rodam em <strong><code>O(1)</code> esperado</strong>! "
            "Porém, no <strong>pior caso</strong> (todas as <code>n</code> chaves caem no mesmo bucket), a tabela degenera em uma única lista encadeada e a busca custa <strong><code>Θ(n)</code></strong>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

/* Simulacao das estimativas teoricas sob SUHA */
void imprimir_analise_suha(int n, int m) {
    double alpha = (double)n / m;
    double busca_falha = 1.0 + alpha;
    double busca_sucesso = 1.0 + (alpha / 2.0) - (alpha / (2.0 * n));
    printf("n=%d, m=%d -> alpha=%.2f | E[falha]=%.2f | E[sucesso]=%.2f\\n",
           n, m, alpha, busca_falha, busca_sucesso);
}

int main(void) {
    imprimir_analise_suha(100, 100);  /* alpha = 1.0 */
    imprimir_analise_suha(500, 100);  /* alpha = 5.0 */
    imprimir_analise_suha(1000, 100); /* alpha = 10.0 */
    return 0;
}""",
        "logicSteps": [
            "O termo '1' em Θ(1 + α) representa o tempo constante de calcular h(k) e acessar o ponteiro T[h(k)], mesmo quando a lista está vazia (α = 0).",
            "Na busca sem sucesso, percorremos toda a lista esperada de tamanho α até NULL: custo médio 1 + α.",
            "Na busca com sucesso, em média percorremos metade dos elementos inseridos depois da chave procurada: custo médio 1 + α/2 - α/(2n).",
            "Quando m cresce proporcionalmente a n (α constante), Θ(1 + α) reduz-se a Θ(1) esperado."
        ],
        "pitfall": (
            "Dizer que uma tabela hash é <strong>sempre O(1) no pior caso</strong>! Exceto no hashing perfeito estático, o pior caso teórico de busca em tabela hash com encadeamento é <code>Θ(n)</code> "
            "(quando todas as chaves colidem no mesmo slot). O <code>O(1)</code> vale para o <strong>caso esperado</strong> sob SUHA com <code>α = O(1)</code>."
        ),
        "memoryDiagram": {
            "caption": "Relação entre α e custo esperado sob SUHA: se m = n (α = 1), busca média examina apenas ~1,5 elemento.",
            "cells": [
                {"idx": 0, "addr": "α = 0.5", "val": "~1.25", "tag": "sucesso (1 + α/2)"},
                {"idx": 1, "addr": "α = 1.0", "val": "~1.50", "tag": "sucesso ótimo", "active": True},
                {"idx": 2, "addr": "α = 5.0", "val": "~3.50", "tag": "listas maiores"},
                {"idx": 3, "addr": "Pior caso", "val": "n", "tag": "todas em 1 bucket"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-7",
                "tabLabel": "Custo SUHA",
                "badge": "1D • Análise",
                "title": "Comparando Θ(1 + α) à medida que α cresce",
                "desc": "Acompanhe como α determina o número esperado de nós visitados.",
                "kind": "1d",
                "codeLines": [
                    "double alpha = (double)n / m;",
                    "double falha = 1.0 + alpha;",
                    "double sucesso = 1.0 + alpha / 2.0;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "100", "m": "100", "alpha": "1.0"},
                        "note": "Tabela equilibrada: 1 elemento em média por bucket.",
                        "cells": [
                            {"idx": 0, "addr": "alpha", "label": "α", "val": "1.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"alpha": "1.0", "falha": "2.0"},
                        "note": "Busca sem sucesso examina em média ~2 passos (hash + 1 nó).",
                        "cells": [
                            {"idx": 0, "addr": "falha", "label": "E[falha]", "val": "2.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"alpha": "1.0", "sucesso": "1.5"},
                        "note": "Busca com sucesso examina em média ~1.5 elemento.",
                        "cells": [
                            {"idx": 0, "addr": "sucesso", "label": "E[sucesso]", "val": "1.5", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-4-8",
        "num": "4.8",
        "title": "Endereçamento Aberto: Sondagem Linear e Agrupamento Primário",
        "pdfRef": "Cormen 3ª ed. Cap. 11 (11.4, pp. 229-232); Ziviani Cap. 5 (5.5.3, pp. 407-412)",
        "summary": "Entenda como o endereçamento aberto armazena tudo dentro do próprio vetor T e por que a sondagem linear h(k,i) = (h'(k) + i) mod m gera agrupamento primário.",
        "conceptHtml": (
            "<p>No <strong>endereçamento aberto</strong> (<em>Open Addressing</em>), não existem ponteiros nem listas externas: todas as chaves residem diretamente nas posições do vetor <code>T[0..m-1]</code>, garantindo melhor localidade de cache e exigindo sempre <code>n ≤ m</code> (<code>α ≤ 1</code>).</p>"
            "<p>Cada chave gera uma <strong>sequência de sondagem</strong> (<em>probe sequence</em>) <code>⟨h(k, 0), h(k, 1), ..., h(k, m-1)⟩</code>. Na <strong>sondagem linear</strong> (<em>Linear Probing</em>), avançamos de 1 em 1 posição circularmente:</p>"
            "<p><code>h(k, i) = (h'(k) + i) mod m</code>, para <code>i = 0, 1, ..., m - 1</code>.</p>"
            "<p>Embora simples e ótima para cache, a sondagem linear sofre do fenômeno de <strong>agrupamento primário</strong> (<em>primary clustering</em>): blocos contíguos de células ocupadas tendem a crescer cada vez mais rápido, "
            "porque qualquer nova chave que caia em qualquer lugar do bloco precisa percorrê-lo até o final para ser inserida, tornando o bloco ainda maior e elevando o tempo médio de busca.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

#define M 7
#define VAZIO -1

int h_aux(int k) {
    int r = k % M;
    return r < 0 ? r + M : r;
}

int inserir_linear(int T[], int k) {
    int h0 = h_aux(k);
    for (int i = 0; i < M; i++) {
        int pos = (h0 + i) % M;
        if (T[pos] == VAZIO || T[pos] == k) {
            T[pos] = k;
            return pos;
        }
    }
    return -1; /* Tabela cheia */
}

int main(void) {
    int T[M];
    for (int i = 0; i < M; i++) T[i] = VAZIO;
    int chaves[4] = {10, 17, 24, 11}; /* 10,17,24 -> h=3; 11 -> h=4 */
    for (int i = 0; i < 4; i++) {
        int pos = inserir_linear(T, chaves[i]);
        printf("Inserido %d na pos %d\\n", chaves[i], pos);
    }
    return 0;
}""",
        "logicSteps": [
            "10 % 7 = 3: T[3] está VAZIO e recebe 10.",
            "17 % 7 = 3 (colisão): tenta i=1 -> (3+1)%7 = 4, onde insere 17.",
            "24 % 7 = 3 (colisão): tenta pos 3 (ocupada), pos 4 (ocupada), pos 5 (livre) -> insere 24 em T[5], formando o bloco contínuo [3..5].",
            "Ao inserir 11 (11 % 7 = 4), ele cai dentro do bloco já formado e é obrigado a sondar 4, 5 e finalmente ocupar T[6] (agrupamento primário)."
        ],
        "pitfall": (
            "Esquecer o <code>% M</code> dentro do laço de sondagem <code>(h0 + i) % M</code> (o que causa acesso fora do vetor quando a busca passa do índice <code>M - 1</code>) "
            "ou esquecer que em endereçamento aberto a tabela tem capacidade máxima exata de <code>M</code> chaves."
        ),
        "memoryDiagram": {
            "caption": "Sondagem linear em M=7 após inserir 10, 17, 24 e 11: bloco contínuo [3..6] ilustra o agrupamento primário.",
            "cells": [
                {"idx": 0, "addr": "T[0..2]", "val": "VAZIO", "tag": "livres"},
                {"idx": 1, "addr": "T[3]", "val": "10", "tag": "h(10)=3"},
                {"idx": 2, "addr": "T[4]", "val": "17", "tag": "h(17)=3 -> +1"},
                {"idx": 3, "addr": "T[5]", "val": "24", "tag": "h(24)=3 -> +2"},
                {"idx": 4, "addr": "T[6]", "val": "11", "tag": "h(11)=4 -> +2", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-8",
                "tabLabel": "Sondagem Linear",
                "badge": "1D • Linear",
                "title": "Formação de agrupamento primário em T[0..6]",
                "desc": "Acompanhe as sondagens de 10, 17, 24 e 11 com h'(k) = k % 7.",
                "kind": "1d",
                "codeLines": [
                    "inserir_linear(T, 10); // pos 3",
                    "inserir_linear(T, 17); // 3->4",
                    "inserir_linear(T, 24); // 3->4->5",
                    "inserir_linear(T, 11); // 4->5->6"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"k": "10", "h0": "3", "i": "0", "pos": "3"},
                        "note": "10 vai direto para T[3].",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "2", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "3", "label": "3", "val": "10", "active": True, "ptrs": ["i=0"]},
                            {"idx": 4, "addr": "4", "label": "4", "val": "-", "active": False, "ptrs": []},
                            {"idx": 5, "addr": "5", "label": "5", "val": "-", "active": False, "ptrs": []},
                            {"idx": 6, "addr": "6", "label": "6", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"k": "17", "h0": "3", "i": "1", "pos": "4"},
                        "note": "T[3] ocupado; i=1 coloca 17 em T[4].",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "2", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "3", "label": "3", "val": "10", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "4", "label": "4", "val": "17", "active": True, "ptrs": ["i=1"]},
                            {"idx": 5, "addr": "5", "label": "5", "val": "-", "active": False, "ptrs": []},
                            {"idx": 6, "addr": "6", "label": "6", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"k": "24", "h0": "3", "i": "2", "pos": "5"},
                        "note": "T[3] e T[4] ocupados; i=2 coloca 24 em T[5].",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "2", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "3", "label": "3", "val": "10", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "4", "label": "4", "val": "17", "active": False, "ptrs": []},
                            {"idx": 5, "addr": "5", "label": "5", "val": "24", "active": True, "ptrs": ["i=2"]},
                            {"idx": 6, "addr": "6", "label": "6", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"k": "11", "h0": "4", "i": "2", "pos": "6"},
                        "note": "11 tem h0=4, mas entra no bloco [3..5] e acaba em T[6]!",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "2", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "3", "label": "3", "val": "10", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "4", "label": "4", "val": "17", "active": False, "ptrs": []},
                            {"idx": 5, "addr": "5", "label": "5", "val": "24", "active": False, "ptrs": []},
                            {"idx": 6, "addr": "6", "label": "6", "val": "11", "active": True, "ptrs": ["i=2"]}
                        ]
                    }
                ]
            }
        ]
    },
]

TOPICS_HASHING_PART2 = [
    {
        "id": "ed-4-9",
        "num": "4.9",
        "title": "Sondagem Quadrática e Agrupamento Secundário",
        "pdfRef": "Cormen 3ª ed. Cap. 11 (11.4, pp. 232-233); Drozdek 4ª ed. Cap. 10 (10.2, pp. 569-574)",
        "summary": "Entenda como a sondagem quadrática h(k,i) = (h'(k) + c1*i + c2*i^2) mod m elimina o agrupamento primário, cria o agrupamento secundário e exige cuidados com m primo e α < 0,5.",
        "conceptHtml": (
            "<p>Para eliminar o agrupamento primário da sondagem linear, a <strong>sondagem quadrática</strong> (<em>Quadratic Probing</em>) dá saltos crescentes a cada tentativa <code>i</code>:</p>"
            "<p><code>h(k, i) = (h'(k) + c1·i + c2·i^2) mod m</code>, com <code>c2 ≠ 0</code> (forma clássica simplificada: <code>c1 = 0, c2 = 1</code>, ou seja, <code>(h'(k) + i^2) mod m</code>).</p>"
            "<p>Como os saltos crescem quadraticamente (<code>+0, +1, +4, +9, +16...</code>), chaves com hashes iniciais distintos não se fundem no mesmo bloco contíguo. Contudo, surge um efeito mais brando: "
            "o <strong>agrupamento secundário</strong> (<em>secondary clustering</em>), pois quaisquer duas chaves com <code>h'(k1) = h'(k2)</code> percorrem exatamente a <strong>mesma</strong> sequência de sondagem.</p>"
            "<p><strong>Teorema fundamental de cobertura:</strong> na forma <code>(h'(k) + i^2) mod m</code>, nem todos os <code>m</code> slots são visitados! "
            "Se <code>m</code> for <strong>primo</strong> e o fator de carga satisfizer <code>α &lt; 0,5</code> (tabela menos da metade cheia), é matematicamente garantido que uma posição vazia será encontrada nas primeiras <code>(m + 1) / 2</code> tentativas (pois os restos quadráticos módulo primo geram pelo menos metade dos índices distintos).</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

#define M 7
#define VAZIO -1

int inserir_quadratico(int T[], int k) {
    int h0 = ((k % M) + M) % M;
    for (int i = 0; i < M; i++) {
        int pos = (h0 + i * i) % M;
        if (T[pos] == VAZIO || T[pos] == k) {
            T[pos] = k;
            return pos;
        }
    }
    return -1; /* Pode falhar se alpha >= 0.5 mesmo havendo slots vazios! */
}

int main(void) {
    int T[M];
    for (int i = 0; i < M; i++) T[i] = VAZIO;
    /* Todas tem h0 = 3: 10->pos 3, 17->(3+1)%7=4, 24->(3+4)%7=0, 31->(3+9)%7=5 */
    int chaves[4] = {10, 17, 24, 31};
    for (int i = 0; i < 4; i++) {
        printf("k=%d -> pos=%d\\n", chaves[i], inserir_quadratico(T, chaves[i]));
    }
    return 0;
}""",
        "logicSteps": [
            "Chaves com h'(k) = 3: k=10 ocupa T[3] (i=0); k=17 tenta 3 (ocupado) e vai para (3 + 1^2)%7 = 4 (i=1).",
            "k=24 também tem h'(24) = 3, percorre a mesma trilha (3, 4) e salta para (3 + 2^2)%7 = 0 (i=2), evitando formar bloco contíguo até T[5].",
            "k=31 repete exatamente a trilha 3 -> 4 -> 0 antes de achar (3 + 3^2)%7 = 5: eis o agrupamento secundário.",
            "Para evitar que (h0 + i*i) faça overflow para i grande, ou fique preso em ciclo quando m é composto, mantenha m primo e α < 0,5."
        ],
        "pitfall": (
            "Acreditar que a sondagem quadrática sempre encontra uma célula vazia enquanto <code>n &lt; m</code>! Com <code>(h0 + i^2) % m</code>, "
            "a sequência só garante sucesso para <code>m</code> primo e <code>α &lt; 0,5</code>. Para <code>m = 10</code> e <code>h0 = 0</code>, <code>i^2 mod 10</code> só visita <code>{0, 1, 4, 9, 6, 5}</code> — jamais visita <code>2, 3, 7, 8</code>!"
        ),
        "memoryDiagram": {
            "caption": "Sondagem quadrática (h0 + i^2) mod 7 para {10, 17, 24, 31}: saltos em 3, 4, 0, 5 quebram a contiguidade.",
            "cells": [
                {"idx": 0, "addr": "T[0]", "val": "24", "tag": "i=2: (3+4)%7=0", "active": True},
                {"idx": 1, "addr": "T[1..2]", "val": "VAZIO", "tag": "livres"},
                {"idx": 2, "addr": "T[3]", "val": "10", "tag": "i=0: h0=3"},
                {"idx": 3, "addr": "T[4]", "val": "17", "tag": "i=1: (3+1)%7=4"},
                {"idx": 4, "addr": "T[5]", "val": "31", "tag": "i=3: (3+9)%7=5", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-9",
                "tabLabel": "Saltos i^2",
                "badge": "1D • Quadrática",
                "title": "Sequência quadrática de 24 (h0=3) e 31 (h0=3) em M=7",
                "desc": "Veja o agrupamento secundário quando chaves têm o mesmo h0=3.",
                "kind": "1d",
                "codeLines": [
                    "pos = (3 + 0*0) % 7; // 3 (ocupada por 10)",
                    "pos = (3 + 1*1) % 7; // 4 (ocupada por 17)",
                    "pos = (3 + 2*2) % 7; // 0 (insere 24!)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"k": "24", "i": "0", "pos": "3"},
                        "note": "T[3] já contém 10 -> colisão.",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "2", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "3", "label": "3", "val": "10", "active": True, "ptrs": ["i=0"]},
                            {"idx": 4, "addr": "4", "label": "4", "val": "17", "active": False, "ptrs": []},
                            {"idx": 5, "addr": "5", "label": "5", "val": "-", "active": False, "ptrs": []},
                            {"idx": 6, "addr": "6", "label": "6", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"k": "24", "i": "1", "pos": "4"},
                        "note": "T[4] já contém 17 -> colisão.",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "2", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "3", "label": "3", "val": "10", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "4", "label": "4", "val": "17", "active": True, "ptrs": ["i=1"]},
                            {"idx": 5, "addr": "5", "label": "5", "val": "-", "active": False, "ptrs": []},
                            {"idx": 6, "addr": "6", "label": "6", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"k": "24", "i": "2", "pos": "0"},
                        "note": "(3 + 4) % 7 = 0: T[0] livre! 24 é inserido em T[0].",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "24", "active": True, "ptrs": ["i=2"]},
                            {"idx": 1, "addr": "1", "label": "1", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "2", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "3", "label": "3", "val": "10", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "4", "label": "4", "val": "17", "active": False, "ptrs": []},
                            {"idx": 5, "addr": "5", "label": "5", "val": "-", "active": False, "ptrs": []},
                            {"idx": 6, "addr": "6", "label": "6", "val": "-", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-4-10",
        "num": "4.10",
        "title": "Duplo Hashing (Double Hashing)",
        "pdfRef": "Cormen 3ª ed. Cap. 11 (11.4, pp. 233-235); Drozdek 4ª ed. Cap. 10 (10.2, pp. 574-578)",
        "summary": "Domine o melhor método de endereçamento aberto: h(k, i) = (h1(k) + i * h2(k)) mod m, que evita agrupamento primário e secundário desde que h2(k) != 0 e mdc(h2(k), m) == 1.",
        "conceptHtml": (
            "<p>O <strong>duplo hashing</strong> (<em>Double Hashing</em>) é uma das melhores técnicas de endereçamento aberto porque utiliza uma <strong>segunda função hash</strong> <code>h2(k)</code> para definir o tamanho do passo de sondagem de cada chave:</p>"
            "<p><code>h(k, i) = (h1(k) + i · h2(k)) mod m</code>, para <code>i = 0, 1, ..., m - 1</code>.</p>"
            "<p>Como duas chaves distintas que colidem em <code>h1(k)</code> tendem a ter passos <code>h2(k)</code> diferentes, elas seguem trilhas distintas pela tabela — eliminando tanto o <strong>agrupamento primário</strong> quanto o <strong>agrupamento secundário</strong> "
            "e gerando <code>Θ(m^2)</code> sequências de sondagem possíveis (contra apenas <code>m</code> da linear e da quadrática).</p>"
            "<p><strong>Regras obrigatórias para <code>h2(k)</code>:</strong></p>"
            "<ol>"
            "<li><strong><code>h2(k)</code> nunca pode retornar 0:</strong> se <code>h2(k) = 0</code>, todas as tentativas <code>i</code> caem sempre em <code>h1(k)</code> (laço infinito / falha imediata!).</li>"
            "<li><strong><code>h2(k)</code> deve ser coprimo com <code>m</code> (<code>mdc(h2(k), m) = 1</code>):</strong> garante que a sequência visite todas as <code>m</code> posições da tabela. Forma clássica com <code>m</code> primo: <code>h1(k) = k mod m</code> e <code>h2(k) = 1 + (k mod (m - 1))</code> (ou <code>R - (k mod R)</code> com primo <code>R &lt; m</code>).</li>"
            "</ol>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

#define M 7
#define VAZIO -1

int h1(int k) {
    int r = k % M;
    return r < 0 ? r + M : r;
}

int h2(int k) {
    int r = k % (M - 1);
    if (r < 0) r += (M - 1);
    return 1 + r; /* Sempre no intervalo [1, M - 1], nunca zero! */
}

int inserir_duplo(int T[], int k) {
    int base = h1(k);
    int passo = h2(k);
    for (int i = 0; i < M; i++) {
        int pos = (base + i * passo) % M;
        if (T[pos] == VAZIO || T[pos] == k) {
            T[pos] = k;
            return pos;
        }
    }
    return -1;
}

int main(void) {
    int T[M];
    for (int i = 0; i < M; i++) T[i] = VAZIO;
    /* Ambos h1(10)=3 e h1(17)=3, mas h2(10)=5 e h2(17)=6! */
    int chaves[3] = {10, 17, 24};
    for (int i = 0; i < 3; i++) {
        printf("k=%d (h1=%d, h2=%d) -> pos=%d\\n",
               chaves[i], h1(chaves[i]), h2(chaves[i]), inserir_duplo(T, chaves[i]));
    }
    return 0;
}""",
        "logicSteps": [
            "k = 10: h1(10) = 10 % 7 = 3, h2(10) = 1 + (10 % 6) = 5. Ocupa T[3] na tentativa i = 0.",
            "k = 17: h1(17) = 17 % 7 = 3 (colide com 10), mas h2(17) = 1 + (17 % 6) = 6. Para i = 1: (3 + 1*6) % 7 = 2 -> ocupa T[2].",
            "k = 24: h1(24) = 24 % 7 = 3 (colide com 10), h2(24) = 1 + (24 % 6) = 1. Para i = 1: (3 + 1*1) % 7 = 4 -> ocupa T[4].",
            "Mesmo todas tendo h1 = 3, 17 e 24 saltaram para lados opostos (pos 2 e pos 4), evitando agrupamento secundário!"
        ],
        "pitfall": (
            "Definir <code>h2(k) = k % (m - 1)</code> esquecendo o <code>1 + ...</code>! Quando <code>k</code> é múltiplo de <code>m - 1</code> (ex.: <code>k = 24</code> e <code>m = 7</code>), "
            "<code>24 % 6 == 0</code>, fazendo <code>(h1 + i * 0) % m</code> testar a mesma posição <code>m</code> vezes sem avançar."
        ),
        "memoryDiagram": {
            "caption": "Duplo Hashing em M=7 para {10, 17, 24} (todos com h1=3): passos h2 distintos (5, 6, 1) espalham em T[3], T[2] e T[4].",
            "cells": [
                {"idx": 0, "addr": "T[2]", "val": "17", "tag": "(3 + 1*6)%7 = 2", "active": True},
                {"idx": 1, "addr": "T[3]", "val": "10", "tag": "h1=3, i=0"},
                {"idx": 2, "addr": "T[4]", "val": "24", "tag": "(3 + 1*1)%7 = 4", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-10",
                "tabLabel": "Duplo Hash",
                "badge": "1D • Double",
                "title": "Divergência de trilhas com h2(k) = 1 + (k % 6) em M=7",
                "desc": "Veja 17 (passo 6) e 24 (passo 1) escapando da colisão em h1=3.",
                "kind": "1d",
                "codeLines": [
                    "inserir_duplo(T, 10); // h1=3, i=0 -> 3",
                    "inserir_duplo(T, 17); // h1=3, h2=6 -> (3+6)%7=2",
                    "inserir_duplo(T, 24); // h1=3, h2=1 -> (3+1)%7=4"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"k": "10", "h1": "3", "h2": "5", "pos": "3"},
                        "note": "10 entra direto em T[3].",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "2", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "3", "label": "3", "val": "10", "active": True, "ptrs": ["i=0"]},
                            {"idx": 4, "addr": "4", "label": "4", "val": "-", "active": False, "ptrs": []},
                            {"idx": 5, "addr": "5", "label": "5", "val": "-", "active": False, "ptrs": []},
                            {"idx": 6, "addr": "6", "label": "6", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"k": "17", "h1": "3", "h2": "6", "pos": "2"},
                        "note": "17 colide em 3; i=1 dá (3 + 6) % 7 = 2.",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "2", "val": "17", "active": True, "ptrs": ["h2=6"]},
                            {"idx": 3, "addr": "3", "label": "3", "val": "10", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "4", "label": "4", "val": "-", "active": False, "ptrs": []},
                            {"idx": 5, "addr": "5", "label": "5", "val": "-", "active": False, "ptrs": []},
                            {"idx": 6, "addr": "6", "label": "6", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"k": "24", "h1": "3", "h2": "1", "pos": "4"},
                        "note": "24 colide em 3; i=1 dá (3 + 1) % 7 = 4.",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "2", "val": "17", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "3", "label": "3", "val": "10", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "4", "label": "4", "val": "24", "active": True, "ptrs": ["h2=1"]},
                            {"idx": 5, "addr": "5", "label": "5", "val": "-", "active": False, "ptrs": []},
                            {"idx": 6, "addr": "6", "label": "6", "val": "-", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-4-11",
        "num": "4.11",
        "title": "Remoção em Endereçamento Aberto: Estados VAZIO, OCUPADO e REMOVIDO (Tombstone)",
        "pdfRef": "Drozdek 4ª ed. Cap. 10 (10.3, pp. 579-580); Cormen 3ª ed. Cap. 11 (11.4, p. 231)",
        "summary": "Entenda por que remover com VAZIO quebra buscas futuras em endereçamento aberto e como a marcação REMOVIDO (tombstone) preserva a trilha de sondagem.",
        "conceptHtml": (
            "<p>Em endereçamento aberto, <strong>nunca se pode simplesmente marcar um slot removido como <code>VAZIO</code></strong>! "
            "Imagine que inserimos <code>A</code> em <code>T[3]</code> e depois <code>B</code> (com <code>h(B) = 3</code>) foi desviado para <code>T[4]</code>. "
            "Se removermos <code>A</code> colocando <code>VAZIO</code> em <code>T[3]</code>, uma busca posterior por <code>B</code> começará em <code>T[3]</code>, verá <code>VAZIO</code> e concluirá falsamente que <code>B</code> não existe!</p>"
            "<p>A solução clássica usa três estados por célula: <code>VAZIO</code> (nunca usada / fim de cadeia), <code>OCUPADO</code> (chave ativa) e <code>REMOVIDO</code> (<em>tombstone</em> / lápide):</p>"
            "<ul>"
            "<li><strong>Busca:</strong> continua sondando quando encontra <code>OCUPADO</code> (chave diferente) <strong>OU</strong> <code>REMOVIDO</code>; só interrompe (chave ausente) ao achar <code>VAZIO</code> ou após testar <code>m</code> slots.</li>"
            "<li><strong>Remoção:</strong> localiza a chave e troca seu estado de <code>OCUPADO</code> para <code>REMOVIDO</code>.</li>"
            "<li><strong>Inserção:</strong> memoriza o <em>primeiro</em> slot <code>REMOVIDO</code> visto na trilha, mas <strong>continua sondando até achar <code>VAZIO</code> ou a própria chave</strong> (se duplicatas forem proibidas), evitando inserir uma chave duplicada antes da cópia que já está mais adiante!</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

#define M 7

typedef enum { VAZIO, OCUPADO, REMOVIDO } Estado;

typedef struct {
    int chave;
    Estado estado;
} Slot;

int inserir_tombstone(Slot T[], int k) {
    int h0 = ((k % M) + M) % M;
    int primeiro_rem = -1;
    for (int i = 0; i < M; i++) {
        int pos = (h0 + i) % M;
        if (T[pos].estado == OCUPADO && T[pos].chave == k) {
            return pos; /* Ja existe: evita duplicata */
        }
        if (T[pos].estado == REMOVIDO && primeiro_rem == -1) {
            primeiro_rem = pos; /* Reserva vaga para reaproveitar */
        }
        if (T[pos].estado == VAZIO) {
            int alvo = (primeiro_rem != -1) ? primeiro_rem : pos;
            T[alvo].chave = k;
            T[alvo].estado = OCUPADO;
            return alvo;
        }
    }
    if (primeiro_rem != -1) {
        T[primeiro_rem].chave = k;
        T[primeiro_rem].estado = OCUPADO;
        return primeiro_rem;
    }
    return -1;
}

int buscar_tombstone(const Slot T[], int k) {
    int h0 = ((k % M) + M) % M;
    for (int i = 0; i < M; i++) {
        int pos = (h0 + i) % M;
        if (T[pos].estado == VAZIO) return -1;
        if (T[pos].estado == OCUPADO && T[pos].chave == k) return pos;
        /* Se REMOVIDO, continua sondando! */
    }
    return -1;
}

int main(void) {
    Slot T[M];
    for (int i = 0; i < M; i++) { T[i].chave = 0; T[i].estado = VAZIO; }
    inserir_tombstone(T, 10); /* pos 3 */
    inserir_tombstone(T, 17); /* pos 4 */
    T[3].estado = REMOVIDO;   /* Remove 10 deixando tombstone */
    printf("Busca 17 apos remover 10: pos = %d\\n", buscar_tombstone(T, 17));
    return 0;
}""",
        "logicSteps": [
            "10 ocupa T[3] e 17 (que também tem h0=3) desvia para T[4].",
            "Ao remover 10, T[3] passa de OCUPADO para REMOVIDO (tombstone), e NÃO para VAZIO.",
            "Na busca por 17, T[3] está REMOVIDO: a busca NÃO para e avança para T[4], encontrando 17 corretamente.",
            "Se inserirmos 17 novamente, o código guarda primeiro_rem=3, mas continua até T[4], detecta que 17 já é OCUPADO e evita duplicá-lo."
        ],
        "pitfall": (
            "Na inserção, parar e gravar imediatamente no primeiro <code>REMOVIDO</code> encontrado sem verificar o restante da cadeia até <code>VAZIO</code>! "
            "Se a mesma chave já estiver mais adiante após o tombstone, você criará duas cópias da mesma chave na tabela."
        ),
        "memoryDiagram": {
            "caption": "Estado após remover 10 (T[3] = REMOVIDO): a busca por 17 atravessa o tombstone em T[3] e encontra 17 em T[4].",
            "cells": [
                {"idx": 0, "addr": "T[2]", "val": "VAZIO", "tag": "nunca usado"},
                {"idx": 1, "addr": "T[3]", "val": "REMOVIDO", "tag": "tombstone (atravessa)", "active": True},
                {"idx": 2, "addr": "T[4]", "val": "17 (OCUPADO)", "tag": "encontrado!", "active": True},
                {"idx": 3, "addr": "T[5]", "val": "VAZIO", "tag": "fim de cadeia"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-11",
                "tabLabel": "Tombstone",
                "badge": "1D • Remoção",
                "title": "Busca atravessando estado REMOVIDO até encontrar chave 17",
                "desc": "Observe a diferença entre REMOVIDO (continua) e VAZIO (interrompe).",
                "kind": "1d",
                "codeLines": [
                    "T[3].estado = REMOVIDO; // 10 removido",
                    "pos = 3: REMOVIDO -> continua",
                    "pos = 4: OCUPADO (17) -> achou!"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"T[3]": "REMOVIDO", "T[4]": "17"},
                        "note": "Chave 10 foi removida de T[3] usando marcador REMOVIDO.",
                        "cells": [
                            {"idx": 0, "addr": "3", "label": "T[3]", "val": "REM", "active": True, "ptrs": ["tombstone"]},
                            {"idx": 1, "addr": "4", "label": "T[4]", "val": "17", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "5", "label": "T[5]", "val": "VAZIO", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"k": "17", "i": "0", "pos": "3"},
                        "note": "Busca por 17 testa T[3]: como é REMOVIDO (não VAZIO), prossegue.",
                        "cells": [
                            {"idx": 0, "addr": "3", "label": "T[3]", "val": "REM", "active": True, "ptrs": ["pula"]},
                            {"idx": 1, "addr": "4", "label": "T[4]", "val": "17", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "5", "label": "T[5]", "val": "VAZIO", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"k": "17", "i": "1", "pos": "4"},
                        "note": "Testa T[4]: estado OCUPADO e chave == 17. Sucesso!",
                        "cells": [
                            {"idx": 0, "addr": "3", "label": "T[3]", "val": "REM", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "4", "label": "T[4]", "val": "17", "active": True, "ptrs": ["ACHADO"]},
                            {"idx": 2, "addr": "5", "label": "T[5]", "val": "VAZIO", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-4-12",
        "num": "4.12",
        "title": "Redimensionamento Dinâmico (Rehash) e Escolha do Limiar de α",
        "pdfRef": "Drozdek 4ª ed. Cap. 10 (10.5, pp. 586-589)",
        "summary": "Entenda quando disparar o rehash (α >= 0,7 em endereçamento aberto), por que é obrigatório recalcular h'(k) com o novo m' primo e como o custo amortizado permanece O(1).",
        "conceptHtml": (
            "<p>Em endereçamento aberto, quando o fator de carga <code>α = n / m</code> se aproxima de <code>1</code>, o número esperado de sondagens explode (em sondagem linear para busca sem sucesso, chega a <code>~1 / (2(1-α)^2)</code>). "
            "Além disso, o acúmulo de <em>tombstones</em> (<code>REMOVIDO</code>) degrada buscas mesmo com poucos elementos ativos.</p>"
            "<p>A solução é o <strong>redimensionamento dinâmico (<em>Rehash</em>)</strong>:</p>"
            "<ol>"
            "<li>Quando <code>α = (n + tombstones) / m</code> ultrapassa um limiar (tipicamente <strong><code>0,7</code></strong> em endereçamento aberto, ou <code>0,5</code> na sondagem quadrática, ou <code>1,0</code> em encadeamento), dispara-se o rehash.</li>"
            "<li>Aloca-se uma <strong>nova tabela</strong> de tamanho <code>m'</code> (em geral o primeiro primo <code>≥ 2m</code>) inicializada com <code>VAZIO</code>.</li>"
            "<li>Percorre-se a tabela antiga e <strong>reinsere-se cada chave <code>OCUPADO</code></strong> calculando o novo índice <code>k mod m'</code> (descartando todos os <code>REMOVIDO</code>!).</li>"
            "<li>Libera-se o vetor antigo com <code>free()</code> e atualiza-se o ponteiro e <code>m = m'</code>.</li>"
            "</ol>"
            "<p>Como o tamanho dobra a cada rehash, cada inserção tem custo <strong>amortizado <code>O(1)</code></strong>, embora um único rehash custe <code>O(m + m')</code>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef enum { VAZIO, OCUPADO, REMOVIDO } Estado;
typedef struct { int chave; Estado st; } Slot;

typedef struct {
    Slot *vet;
    int m;
    int n; /* Apenas OCUPADO */
} Tabela;

int eh_primo(int x) {
    if (x < 2) return 0;
    for (int d = 2; d * d <= x; d++) {
        if (x % d == 0) return 0;
    }
    return 1;
}

int proximo_primo(int x) {
    while (!eh_primo(x)) x++;
    return x;
}

void rehash(Tabela *t) {
    int m_antigo = t->m;
    Slot *vet_antigo = t->vet;

    int m_novo = proximo_primo(m_antigo * 2);
    Slot *vet_novo = (Slot *)malloc((size_t)m_novo * sizeof(Slot));
    if (vet_novo == NULL) return;
    for (int i = 0; i < m_novo; i++) {
        vet_novo[i].chave = 0;
        vet_novo[i].st = VAZIO;
    }

    t->vet = vet_novo;
    t->m = m_novo;
    t->n = 0;

    for (int i = 0; i < m_antigo; i++) {
        if (vet_antigo[i].st == OCUPADO) {
            int k = vet_antigo[i].chave;
            int h0 = ((k % m_novo) + m_novo) % m_novo;
            for (int p = 0; p < m_novo; p++) {
                int idx = (h0 + p) % m_novo;
                if (t->vet[idx].st == VAZIO) {
                    t->vet[idx].chave = k;
                    t->vet[idx].st = OCUPADO;
                    t->n++;
                    break;
                }
            }
        }
    }
    free(vet_antigo);
}

int main(void) {
    printf("Proximo primo >= 2*7 = %d\\n", proximo_primo(14));
    return 0;
}""",
        "logicSteps": [
            "Ao atingir α >= 0.7 (por exemplo 5 chaves em m = 7 -> α = 5/7 ≈ 0,71), calculamos m_novo = proximo_primo(2 * 7) = 17.",
            "Não podemos usar realloc() direto esperando manter as posições: k % 7 é diferente de k % 17!",
            "Reinserimos apenas os slots OCUPADO na nova tabela usando h_novo(k) = k % 17, limpando automaticamente todos os tombstones REMOVIDO.",
            "Liberamos vet_antigo com free() somente após concluir a migração dos elementos."
        ],
        "pitfall": (
            "Chamar apenas <code>realloc(t->vet, 2 * m * sizeof(Slot))</code> e dobrar <code>m</code> sem recalcular o hash de cada chave! "
            "Depois de mudar <code>m</code> para <code>m'</code>, uma busca por <code>k</code> procurará em <code>k % m'</code>, mas a chave continuaria presa no índice antigo <code>k % m</code>, tornando-a invisível."
        ),
        "memoryDiagram": {
            "caption": "Rehash de m=7 para m'=17: chave 15 muda de 15%7=1 para 15%17=15; tombstones são descartados.",
            "cells": [
                {"idx": 0, "addr": "m=7 [1]", "val": "15", "tag": "15 % 7 = 1"},
                {"idx": 1, "addr": "m=7 [3]", "val": "REMOVIDO", "tag": "descartado no rehash"},
                {"idx": 2, "addr": "->", "val": "REHASH", "tag": "m'=17, α cai de 0.71 para 0.29", "active": True},
                {"idx": 3, "addr": "m'=17 [15]", "val": "15", "tag": "15 % 17 = 15", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-12",
                "tabLabel": "Rehash m->m'",
                "badge": "1D • Rehash",
                "title": "Migração da chave 15 de m=7 para m'=17",
                "desc": "Veja o recálculo obrigatório do índice e queda do fator de carga α.",
                "kind": "1d",
                "codeLines": [
                    "// m=7, alpha=5/7=0.71 >= 0.7 -> rehash!",
                    "m_novo = proximo_primo(14); // 17",
                    "novo_idx = 15 % 17; // 15 (antes era 1)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"m": "7", "n": "5", "alpha": "0.71"},
                        "note": "Limiar 0.70 atingido! Rehash disparado.",
                        "cells": [
                            {"idx": 0, "addr": "old[1]", "label": "old[1]", "val": "15", "active": True, "ptrs": ["15%7=1"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"m_novo": "17"},
                        "note": "Aloca nova tabela vazia de tamanho primo 17.",
                        "cells": [
                            {"idx": 0, "addr": "m_novo", "label": "m'", "val": "17", "active": True, "ptrs": ["2*7->17"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"k": "15", "novo_idx": "15", "alpha": "0.29"},
                        "note": "Chave 15 vai para novo[15] (15 % 17 = 15) e α cai para 5/17 ≈ 0.29.",
                        "cells": [
                            {"idx": 0, "addr": "new[15]", "label": "new[15]", "val": "15", "active": True, "ptrs": ["15%17=15"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-4-13",
        "num": "4.13",
        "title": "Hashing Perfeito (Estático sem Colisões)",
        "pdfRef": "Cormen 3ª ed. Cap. 11 (11.5, pp. 236-240); Ziviani Cap. 5 (5.5.4, pp. 415-425)",
        "summary": "Compreenda o Hashing Perfeito (esquema FKS de dois níveis): como garantir busca O(1) no pior caso com zero colisões e espaço O(n) quando o conjunto de chaves é estático.",
        "conceptHtml": (
            "<p>Quando o conjunto de <code>n</code> chaves é <strong>estático</strong> (conhecido antecipadamente e sem inserções/remoções frequentes, como palavras reservadas de um compilador ou tabela de códigos em ROM), "
            "podemos construir um <strong>hashing perfeito</strong>: busca garantida em <strong><code>O(1)</code> no pior caso</strong>, sem nenhuma colisão na consulta final.</p>"
            "<p><strong>Esquema FKS de dois níveis (Fredman, Komlós e Szemerédi — Cormen 11.5):</strong></p>"
            "<ul>"
            "<li><strong>Nível 1:</strong> uma tabela primária de tamanho <code>m = n</code> usa uma função hash universal <code>h</code> para dividir as <code>n</code> chaves em buckets <code>B_j</code> de tamanho <code>n_j</code>.</li>"
            "<li><strong>Nível 2:</strong> para cada bucket com <code>n_j &gt; 0</code>, cria-se uma tabela secundária <code>S_j</code> de tamanho <strong><code>m_j = n_j^2</code></strong> (quadrado do tamanho do bucket!). "
            "Pelo paradoxo dos aniversários e hashing universal, com probabilidade <code>&gt; 1/2</code> uma função sorteada <code>h_j</code> não produzirá <strong>nenhuma colisão</strong> em <code>S_j</code> (basta sortear em média poucas vezes até zerar colisões!).</li>"
            "</ul>"
            "<p>Embora cada tabela secundária tenha tamanho quadrático <code>n_j^2</code>, Cormen prova que escolhendo bem <code>h</code> no nível 1, o espaço total esperado é <code>E[∑ n_j^2] &lt; 2n</code>, ou seja, espaço linear <strong><code>O(n)</code></strong>!</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

/* Exemplo conceitual de 2 niveis estaticos sem colisoes (busca O(1) pior caso) */
int h_nivel1(int k, int m) {
    return ((3 * k + 1) % 31) % m;
}

int h_nivel2(int k, int a, int b, int mj) {
    return ((a * k + b) % 31) % mj;
}

int main(void) {
    /* Bucket j=2 recebeu n_2 = 2 chaves: {10, 22}; logo m_2 = 2^2 = 4 */
    int S2[4] = {-1, -1, -1, -1};
    int a2 = 5, b2 = 2, m2 = 4;

    int pos10 = h_nivel2(10, a2, b2, m2);
    int pos22 = h_nivel2(22, a2, b2, m2);
    S2[pos10] = 10;
    S2[pos22] = 22;

    printf("S2[%d]=%d, S2[%d]=%d (zero colisoes!)\\n", pos10, S2[pos10], pos22, S2[pos22]);
    return 0;
}""",
        "logicSteps": [
            "No conjunto estático de n chaves, o nível 1 distribui as chaves em n buckets; a maioria tem 0 ou 1 chave, e poucos têm n_j >= 2.",
            "Para um bucket com n_j = 2 chaves, alocamos uma sub-tabela de tamanho m_j = 2^2 = 4.",
            "Testamos parâmetros universais (a_j, b_j) até obter zero colisões internas em S_j.",
            "Em tempo de consulta, calculam-se exatamente 2 hashes (nível 1 e nível 2) e lê-se 1 célula: tempo O(1) no pior caso."
        ],
        "pitfall": (
            "Achar que hashing perfeito serve para tabelas altamente dinâmicas (com muitas inserções aleatórias sem reconstrução) ou esquecer que no nível 2 o tamanho do sub-vetor é "
            "<strong><code>n_j^2</code></strong> (não <code>n_j</code>), justamente para garantir probabilidade &gt; 50% de zero colisões."
        ),
        "memoryDiagram": {
            "caption": "Esquema FKS: Nível 1 (m=n) aponta para sub-tabelas S_j de tamanho m_j = n_j^2 sem colisões.",
            "cells": [
                {"idx": 0, "addr": "T[0]", "val": "S0 (m0=1)", "tag": "n0 = 1"},
                {"idx": 1, "addr": "T[1]", "val": "NULL", "tag": "n1 = 0"},
                {"idx": 2, "addr": "T[2]", "val": "S2 (m2=4)", "tag": "n2 = 2 -> m2 = 2^2", "active": True},
                {"idx": 3, "addr": "T[3]", "val": "S3 (m3=9)", "tag": "n3 = 3 -> m3 = 3^2", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-13",
                "tabLabel": "FKS 2 Níveis",
                "badge": "1D • Perfeito",
                "title": "Consulta em O(1) pior caso no hashing perfeito de 2 níveis",
                "desc": "Veja como uma busca calcula j = h1(k) e depois pos = h2(k) em S_j.",
                "kind": "1d",
                "codeLines": [
                    "int j = h1(k); // bucket j=2",
                    "int pos = h2_j(k, S2.m); // sem colisao!",
                    "return S2[pos] == k;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"k": "22", "j": "2"},
                        "note": "Nível 1 mapeia k=22 para o bucket j=2.",
                        "cells": [
                            {"idx": 0, "addr": "T[0]", "label": "j=0", "val": "S0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "T[1]", "label": "j=1", "val": "NULL", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "T[2]", "label": "j=2", "val": "S2(m=4)", "active": True, "ptrs": ["h1=2"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"k": "22", "pos": "1"},
                        "note": "Nível 2 em S2 usa h2 específica do bucket 2: pos = (5*22+2)%31 % 4 = 19 % 4 = 3 (ou conforme parâmetros).",
                        "cells": [
                            {"idx": 0, "addr": "S2[0]", "label": "0", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "S2[1]", "label": "1", "val": "10", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "S2[2]", "label": "2", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "S2[3]", "label": "3", "val": "22", "active": True, "ptrs": ["direto"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"achou": "1"},
                        "note": "Acesso único a S2[3] confirma chave 22 em O(1) absoluto (sem loops!).",
                        "cells": [
                            {"idx": 0, "addr": "S2[0]", "label": "0", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "S2[1]", "label": "1", "val": "10", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "S2[2]", "label": "2", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "S2[3]", "label": "3", "val": "22", "active": True, "ptrs": ["O(1)"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-4-14",
        "num": "4.14",
        "title": "Hashing em Arquivos e Buckets em Memória Secundária",
        "pdfRef": "Drozdek 4ª ed. Cap. 10 (10.6-10.7, pp. 589-603)",
        "summary": "Entenda o hashing em disco com buckets (blocos de múltiplos registros) para minimizar I/Os e a diferença entre hashing estático, extensível e linear em arquivos.",
        "conceptHtml": (
            "<p>Quando os dados não cabem na RAM e residem em <strong>memória secundária (disco/SSD)</strong>, o gargalo não é CPU, mas o número de <strong>acessos a bloco (I/O)</strong>. "
            "Ler 1 byte ou 1 bloco inteiro (ex.: 4 KB) custa praticamente o mesmo tempo de I/O.</p>"
            "<p>Por isso, em arquivos hash cada endereço calculado por <code>h(k)</code> aponta para um <strong>bucket (cesto)</strong> correspondente a uma página de disco capaz de armazenar <code>b</code> registros (por exemplo, <code>b = 4</code> ou <code>b = 64</code> registros por bucket):</p>"
            "<ul>"
            "<li>Enquanto o bucket tem menos de <code>b</code> registros, novas colisões no mesmo endereço cabem <strong>dentro do próprio bloco</strong> — exigindo <strong>apenas 1 leitura de disco</strong>!</li>"
            "<li>Se o bucket encher (<em>bucket overflow</em>), recorre-se a <strong>buckets de overflow encadeados</strong> em disco ou sondagem de blocos adjacentes.</li>"
            "<li><strong>Hashing Dinâmico em Disco (Drozdek 10.6):</strong> para evitar parar um arquivo gigante inteiro para rehash total, usam-se técnicas como <strong>Hashing Extensível</strong> (diretório em RAM indexado por prefixo de bits com profundidade global e local, dividindo apenas o bucket cheio) e <strong>Hashing Linear</strong> (expande os buckets sequencialmente sem diretório).</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

#define NUM_BUCKETS 4
#define CAP_BUCKET 3

typedef struct {
    int chaves[CAP_BUCKET];
    int qtd;
    int overflow_count;
} BucketDisco;

int inserir_bucket(BucketDisco arq[], int k) {
    int b = ((k % NUM_BUCKETS) + NUM_BUCKETS) % NUM_BUCKETS;
    if (arq[b].qtd < CAP_BUCKET) {
        arq[b].chaves[arq[b].qtd] = k;
        arq[b].qtd++;
        return 1; /* Cabe em 1 unico I/O de bloco */
    }
    arq[b].overflow_count++;
    return 0; /* Bucket cheio: exige bloco de overflow */
}

int main(void) {
    BucketDisco arq[NUM_BUCKETS];
    for (int i = 0; i < NUM_BUCKETS; i++) { arq[i].qtd = 0; arq[i].overflow_count = 0; }

    int ids[5] = {4, 8, 12, 16, 5}; /* 4,8,12,16 -> bucket 0 */
    for (int i = 0; i < 5; i++) {
        int ok = inserir_bucket(arq, ids[i]);
        printf("Chave %d -> %s\\n", ids[i], ok ? "gravada no bucket primario" : "OVERFLOW de bucket!");
    }
    return 0;
}""",
        "logicSteps": [
            "Em memória secundária, cada slot T[b] é uma página/bucket capaz de comportar CAP_BUCKET registros (aqui 3).",
            "As chaves 4, 8 e 12 colidem todas em h(k) = 0, mas cabem no mesmo Bucket 0 (zero I/Os extras!).",
            "Somente na 4ª chave colidida (16) ocorre overflow real do bucket, exigindo leitura/escrita em bloco auxiliar.",
            "Hashing Extensível e Linear permitem que o arquivo cresça dinamicamente dividindo apenas 1 bucket por vez, sem reescrever todo o arquivo."
        ],
        "pitfall": (
            "Aplicar em arquivos de disco a mesma lógica de <code>1 registro por slot</code> ou fazer encadeamento nó-a-nó espalhado pelo arquivo: cada ponteiro seguido em lista encadeada no disco "
            "pode causar um novo <em>seek</em> / I/O aleatório, destruindo a performance."
        ),
        "memoryDiagram": {
            "caption": "Buckets em disco (b=3 registros/bloco): chaves 4, 8, 12 cabem no Bucket 0; 16 dispara bloco de overflow.",
            "cells": [
                {"idx": 0, "addr": "Bucket 0", "val": "[4, 8, 12]", "tag": "3/3 cheio -> overflow: [16]", "active": True},
                {"idx": 1, "addr": "Bucket 1", "val": "[5, -, -]", "tag": "1/3 ocupado"},
                {"idx": 2, "addr": "Bucket 2", "val": "[-, -, -]", "tag": "0/3 vazio"},
                {"idx": 3, "addr": "Bucket 3", "val": "[-, -, -]", "tag": "0/3 vazio"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-14",
                "tabLabel": "Bucket Disco",
                "badge": "1D • Arquivo",
                "title": "Preenchimento de Bucket (b=3) até o overflow",
                "desc": "Acompanhe 4, 8, 12 preenchendo o bloco primário antes de 16 gerar overflow.",
                "kind": "1d",
                "codeLines": [
                    "inserir_bucket(arq, 4);  // qtd=1",
                    "inserir_bucket(arq, 8);  // qtd=2",
                    "inserir_bucket(arq, 12); // qtd=3 (cheio)",
                    "inserir_bucket(arq, 16); // OVERFLOW!"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"b": "0", "qtd": "1/3"},
                        "note": "Chave 4 entra no slot 0 do Bucket 0.",
                        "cells": [
                            {"idx": 0, "addr": "B0[0]", "label": "0", "val": "4", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "B0[1]", "label": "1", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "B0[2]", "label": "2", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"b": "0", "qtd": "2/3"},
                        "note": "Chave 8 entra no mesmo bloco (1 I/O apenas).",
                        "cells": [
                            {"idx": 0, "addr": "B0[0]", "label": "0", "val": "4", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "B0[1]", "label": "1", "val": "8", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "B0[2]", "label": "2", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"b": "0", "qtd": "3/3"},
                        "note": "Chave 12 completa a capacidade do bloco primário.",
                        "cells": [
                            {"idx": 0, "addr": "B0[0]", "label": "0", "val": "4", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "B0[1]", "label": "1", "val": "8", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "B0[2]", "label": "2", "val": "12", "active": True, "ptrs": ["CHEIO"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"b": "0", "overflow": "1"},
                        "note": "Chave 16 não cabe em B0 e é direcionada para bloco de overflow!",
                        "cells": [
                            {"idx": 0, "addr": "B0[0]", "label": "0", "val": "4", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "B0[1]", "label": "1", "val": "8", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "B0[2]", "label": "2", "val": "12", "active": True, "ptrs": ["OVF->16"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-4-15",
        "num": "4.15",
        "title": "Implementação Completa de Tabela Hash em C + Armadilhas",
        "pdfRef": "Ziviani Cap. 5 (5.5.2-5.5.3, pp. 402-414)",
        "summary": "Consolide o TAD completo de Tabela Hash em C (criar, inserir com prevenção de duplicatas e rehash, buscar, remover com tombstone e liberar) e revise as 5 armadilhas clássicas de prova.",
        "conceptHtml": (
            "<p>Uma implementação robusta de Tabela Hash em C com endereçamento aberto exige a integração limpa de todos os conceitos do módulo:</p>"
            "<ul>"
            "<li><strong>Struct de controle:</strong> armazena <code>Slot *vet</code>, capacidade prima <code>m</code>, quantidade de ativos <code>n</code> e quantidade total de slots não-<code>VAZIO</code> (<code>ocupados_ou_rem</code>) para disparar rehash tanto por excesso de chaves quanto por excesso de tombstones.</li>"
            "<li><strong>Hash seguro:</strong> normalizar resto negativo <code>((k % m) + m) % m</code> e, em duplo hashing, garantir <code>h2(k) ∈ [1, m-1]</code>.</li>"
            "<li><strong>Ciclo de vida da memória:</strong> sempre inicializar todos os slots como <code>VAZIO</code> após <code>malloc</code>, checar retorno <code>== NULL</code> e liberar <code>vet</code> e o descritor em <code>liberar_tabela()</code>.</li>"
            "</ul>"
            "<p><strong>Checklist das 5 armadilhas de prova em C:</strong> (1) resto negativo em <code>k % m</code>; (2) <code>char</code> com sinal ao calcular hash de string; (3) apagar com <code>VAZIO</code> em vez de <code>REMOVIDO</code>; "
            "(4) parar a inserção no primeiro <code>REMOVIDO</code> sem checar duplicata até <code>VAZIO</code>; (5) redimensionar com <code>realloc</code> sem fazer rehash das chaves.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef enum { VAZIO, OCUPADO, REMOVIDO } Estado;

typedef struct {
    int chave;
    int valor;
    Estado st;
} Entrada;

typedef struct {
    Entrada *vet;
    int m;
    int n;
    int usados; /* OCUPADO + REMOVIDO */
} HashMap;

int primo_ou_prox(int x) {
    if (x < 2) x = 2;
    while (1) {
        int ok = 1;
        for (int d = 2; d * d <= x; d++) {
            if (x % d == 0) { ok = 0; break; }
        }
        if (ok) return x;
        x++;
    }
}

HashMap *criar_hm(int cap_inicial) {
    HashMap *hm = (HashMap *)malloc(sizeof(HashMap));
    if (!hm) return NULL;
    hm->m = primo_ou_prox(cap_inicial);
    hm->n = 0;
    hm->usados = 0;
    hm->vet = (Entrada *)malloc((size_t)hm->m * sizeof(Entrada));
    if (!hm->vet) { free(hm); return NULL; }
    for (int i = 0; i < hm->m; i++) hm->vet[i].st = VAZIO;
    return hm;
}

int h1_hm(int k, int m) {
    int r = k % m;
    return r < 0 ? r + m : r;
}

int h2_hm(int k, int m) {
    int r = k % (m - 1);
    if (r < 0) r += (m - 1);
    return 1 + r;
}

void inserir_hm(HashMap *hm, int chave, int valor);

void rehash_hm(HashMap *hm) {
    int m_old = hm->m;
    Entrada *v_old = hm->vet;
    hm->m = primo_ou_prox(m_old * 2);
    hm->vet = (Entrada *)malloc((size_t)hm->m * sizeof(Entrada));
    if (!hm->vet) { hm->vet = v_old; hm->m = m_old; return; }
    hm->n = 0;
    hm->usados = 0;
    for (int i = 0; i < hm->m; i++) hm->vet[i].st = VAZIO;
    for (int i = 0; i < m_old; i++) {
        if (v_old[i].st == OCUPADO) inserir_hm(hm, v_old[i].chave, v_old[i].valor);
    }
    free(v_old);
}

void inserir_hm(HashMap *hm, int chave, int valor) {
    if ((double)(hm->usados + 1) / hm->m >= 0.7) rehash_hm(hm);
    int base = h1_hm(chave, hm->m);
    int passo = h2_hm(chave, hm->m);
    int first_rem = -1;
    for (int i = 0; i < hm->m; i++) {
        int pos = (base + i * passo) % hm->m;
        if (hm->vet[pos].st == OCUPADO && hm->vet[pos].chave == chave) {
            hm->vet[pos].valor = valor; /* Atualiza valor existente */
            return;
        }
        if (hm->vet[pos].st == REMOVIDO && first_rem == -1) first_rem = pos;
        if (hm->vet[pos].st == VAZIO) {
            int alvo = (first_rem != -1) ? first_rem : pos;
            if (hm->vet[alvo].st == VAZIO) hm->usados++;
            hm->vet[alvo].chave = chave;
            hm->vet[alvo].valor = valor;
            hm->vet[alvo].st = OCUPADO;
            hm->n++;
            return;
        }
    }
}

int buscar_hm(const HashMap *hm, int chave, int *out_val) {
    int base = h1_hm(chave, hm->m);
    int passo = h2_hm(chave, hm->m);
    for (int i = 0; i < hm->m; i++) {
        int pos = (base + i * passo) % hm->m;
        if (hm->vet[pos].st == VAZIO) return 0;
        if (hm->vet[pos].st == OCUPADO && hm->vet[pos].chave == chave) {
            *out_val = hm->vet[pos].valor;
            return 1;
        }
    }
    return 0;
}

int remover_hm(HashMap *hm, int chave) {
    int base = h1_hm(chave, hm->m);
    int passo = h2_hm(chave, hm->m);
    for (int i = 0; i < hm->m; i++) {
        int pos = (base + i * passo) % hm->m;
        if (hm->vet[pos].st == VAZIO) return 0;
        if (hm->vet[pos].st == OCUPADO && hm->vet[pos].chave == chave) {
            hm->vet[pos].st = REMOVIDO;
            hm->n--;
            return 1;
        }
    }
    return 0;
}

void liberar_hm(HashMap *hm) {
    if (!hm) return;
    free(hm->vet);
    free(hm);
}

int main(void) {
    HashMap *hm = criar_hm(5);
    inserir_hm(hm, -12, 100);
    inserir_hm(hm, 7, 200);
    remover_hm(hm, -12);
    int val = 0;
    printf("Busca 7: %d (val=%d) | Busca -12: %d\\n",
           buscar_hm(hm, 7, &val), val, buscar_hm(hm, -12, &val));
    liberar_hm(hm);
    return 0;
}""",
        "logicSteps": [
            "criar_hm ajusta a capacidade inicial para primo (ex.: 5), garantindo que h2(k) em [1, m-1] seja sempre coprimo com m.",
            "usados conta OCUPADO + REMOVIDO para que muitos tombstones também disparem rehash_hm() quando usados/m >= 0.7.",
            "inserir_hm atualiza o valor se a chave já existir após um REMOVIDO, evitando duplicação silenciosa.",
            "liberar_hm libera primeiro hm->vet e depois hm, fechando 100% dos blocos alocados na Heap."
        ],
        "pitfall": (
            "Contar apenas <code>n</code> (chaves ativas) como gatilho de rehash em tabelas com muitas remoções: se você inserir e remover milhões de chaves, "
            "<code>n</code> fica baixo, mas a tabela fica 100% lotada de <code>REMOVIDO</code> (tombstones), tornando cada busca <code>O(m)</code>!"
        ),
        "memoryDiagram": {
            "caption": "Anatomia na Heap do HashMap: descritor HashMap aponta para vetor contíguo Entrada[m] com estado VAZIO/OCUPADO/REMOVIDO.",
            "cells": [
                {"idx": 0, "addr": "HashMap", "val": "m=5, n=1, usados=2", "tag": "descritor na Heap"},
                {"idx": 1, "addr": "vet[2]", "val": "7:200 (OCUPADO)", "tag": "7 % 5 = 2", "active": True},
                {"idx": 2, "addr": "vet[3]", "val": "-12 (REMOVIDO)", "tag": "((-12%5)+5)%5 = 3"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-4-15",
                "tabLabel": "Ciclo Completo",
                "badge": "1D • TAD C",
                "title": "Inserção negativa, remoção tombstone e busca no HashMap",
                "desc": "Acompanhe n e usados após inserir -12 e 7, e remover -12.",
                "kind": "1d",
                "codeLines": [
                    "inserir_hm(hm, -12, 100); // pos 3",
                    "inserir_hm(hm, 7, 200);   // pos 2",
                    "remover_hm(hm, -12);      // pos 3 -> REM"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"k": "-12", "pos": "3", "n": "1", "usados": "1"},
                        "note": "((-12 % 5) + 5) % 5 = 3. vet[3] fica OCUPADO.",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "VAZ", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "VAZ", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "2", "val": "VAZ", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "3", "label": "3", "val": "-12", "active": True, "ptrs": ["OCUP"]},
                            {"idx": 4, "addr": "4", "label": "4", "val": "VAZ", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"k": "7", "pos": "2", "n": "2", "usados": "2"},
                        "note": "7 % 5 = 2. vet[2] fica OCUPADO.",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "VAZ", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "VAZ", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "2", "val": "7", "active": True, "ptrs": ["OCUP"]},
                            {"idx": 3, "addr": "3", "label": "3", "val": "-12", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "4", "label": "4", "val": "VAZ", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"k": "-12", "n": "1", "usados": "2"},
                        "note": "vet[3] vira REMOVIDO: n cai para 1, mas usados continua 2!",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "0", "val": "VAZ", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "1", "val": "VAZ", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "2", "val": "7", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "3", "label": "3", "val": "REM", "active": True, "ptrs": ["tombstone"]},
                            {"idx": 4, "addr": "4", "label": "4", "val": "VAZ", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
]

TOPICS_HASHING = TOPICS_HASHING + TOPICS_HASHING_PART2

MCQ_HASHING_1 = [
    {
        "id": "ed-hash-q1",
        "category": "ed-hashing",
        "subtopic": "4.1 Endereçamento Direto",
        "level": "Básico",
        "title": "Complexidade e limitação do endereçamento direto",
        "stem": "Sobre uma Tabela de Endereçamento Direto T[0..|U|-1] utilizada para armazenar um conjunto dinâmico K de n chaves (n << |U|), assinale a alternativa CORRETA:",
        "code": "",
        "options": [
            "A busca tem complexidade O(n) no pior caso e o espaço é O(n).",
            "A busca tem complexidade O(1) no pior caso, mas o espaço alocado é Θ(|U|).",
            "O endereçamento direto exige o uso obrigatório de uma função hash polinomial.",
            "Chaves distintas sempre colidem nessa tabela quando n < |U|.",
            "Não é possível remover uma chave em tempo constante O(1)."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: acesso direto T[k] garante busca O(1) no pior caso, ao custo de espaço Θ(|U|).",
        "steps": [
            "Em uma Direct-Address Table, a própria chave k é o índice do vetor T[k], levando tempo O(1) no pior caso para buscar, inserir e remover.",
            "Porém, o vetor precisa ter tamanho igual ao universo |U| inteiro, desperdiçando memória quando n << |U|."
        ],
        "optionExplanations": [
            "Incorreta: busca custa O(1) no pior caso e o espaço é Θ(|U|), não O(n).",
            "Correta: O(1) de tempo no pior caso para operações de dicionário e Θ(|U|) de espaço.",
            "Incorreta: o endereçamento direto não utiliza função hash; a chave indexa diretamente.",
            "Incorreta: cada chave do universo U possui seu próprio slot exclusivo T[k], logo não há colisões.",
            "Incorreta: remover basta marcar T[k] = NULL (ou vazia = 1) em tempo O(1)."
        ]
    },
    {
        "id": "ed-hash-q2",
        "category": "ed-hashing",
        "subtopic": "4.2 Fator de Carga e Colisões",
        "level": "Básico",
        "title": "Fator de carga α = n/m e limites estruturais",
        "stem": "Uma tabela hash possui m = 20 posições (slots) e armazena atualmente n = 25 elementos distintos. Qual é o fator de carga α e qual estratégia de resolução de colisões é compatível com esse cenário?",
        "code": "",
        "options": [
            "α = 0,80; possível apenas em endereçamento aberto.",
            "α = 1,25; possível em endereçamento aberto sem redimensionamento.",
            "α = 1,25; possível apenas em encadeamento separado (ou buckets externos), nunca em endereçamento aberto.",
            "α = 0,80; possível apenas em hashing perfeito estático.",
            "α = 25; indica que há 25 colisões no slot 0."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: α = 25/20 = 1,25 > 1, o que só é possível com encadeamento separado (listas externas).",
        "steps": [
            "Calculamos α = n / m = 25 / 20 = 1,25.",
            "Em endereçamento aberto, cada slot guarda no máximo 1 chave dentro do próprio vetor, exigindo n <= m (α <= 1). Apenas encadeamento separado permite α > 1."
        ],
        "optionExplanations": [
            "Incorreta: α = n/m = 25/20 = 1,25 (não m/n = 0,80).",
            "Incorreta: endereçamento aberto não comporta mais chaves que slots (n > m).",
            "Correta: α = 1,25 > 1 é perfeitamente válido em encadeamento separado, onde listas crescem além de 1 nó por slot.",
            "Incorreta: α = 1,25, e hashing perfeito não permite α > 1 sem colisão.",
            "Incorreta: α é a razão n/m (1,25), não o valor absoluto n."
        ]
    },
    {
        "id": "ed-hash-q3",
        "category": "ed-hashing",
        "subtopic": "4.3 Método da Divisão",
        "level": "Básico",
        "title": "Por que evitar m = 2^p no método da divisão",
        "stem": "Ao projetar uma tabela hash usando o método da divisão h(k) = k mod m, por que Cormen desaconselha escolher m = 2^p (por exemplo, m = 64 ou m = 256)?",
        "code": "",
        "options": [
            "Porque o operador % em C não funciona para potências de 2.",
            "Porque k mod 2^p depende apenas dos p bits menos significativos de k, ignorando os bits superiores.",
            "Porque potências de 2 sempre produzem restos negativos em inteiros sem sinal.",
            "Porque o custo assintótico de k mod 2^p é O(n) em vez de O(1).",
            "Porque m = 2^p impede o uso de listas encadeadas nos buckets."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: k mod 2^p equivale a mascarar apenas os p bits inferiores de k, causando muitas colisões quando os sufixos se repetem.",
        "steps": [
            "Em binário, o resto da divisão por 2^p corresponde exatamente aos p últimos bits da chave k.",
            "Se muitas chaves compartilharem os mesmos p bits finais (por exemplo, endereços alinhados em múltiplos de 4 ou 8, ou strings com mesmo sufixo), todas colidirão nos mesmos slots."
        ],
        "optionExplanations": [
            "Incorreta: % funciona normalmente para qualquer inteiro positivo.",
            "Correta: descartar todos os bits acima do bit p aumenta drasticamente o risco de colisões estruturais.",
            "Incorreta: unsigned int nunca produz resto negativo.",
            "Incorreta: módulo por potência de 2 é até mais rápido em hardware (bitmask), mas tem péssima distribuição.",
            "Incorreta: encadeamento separado funciona com qualquer m, o problema é a concentração nos mesmos buckets."
        ]
    },
    {
        "id": "ed-hash-q4",
        "category": "ed-hashing",
        "subtopic": "4.3 Chaves Negativas em C",
        "level": "Intermediário",
        "title": "Normalização de índice para chaves negativas em C",
        "stem": "Considere m = 11 e uma chave inteira negativa k = -25. Em C (padrão C99/C11), qual é o resultado da expressão (k % m) e qual fórmula devolve o índice válido correspondente em [0, 10]?",
        "code": "int m = 11;\nint k = -25;",
        "options": [
            "k % m vale 8; nenhuma correção é necessária.",
            "k % m vale -3; a correção ((k % m) + m) % m retorna 8.",
            "k % m vale -8; a correção ((k % m) + m) % m retorna 3.",
            "k % m vale 3; a correção (k + m) % m retorna 3.",
            "k % m vale -3; basta usar abs(k % m) que retorna 8."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: em C, -25 % 11 == -3; somando m = 11 obtemos 8 (e % m garante o intervalo se k % m >= 0).",
        "steps": [
            "Em C99+, -25 = (-2) * 11 + (-3), logo -25 % 11 == -3.",
            "Aplicando ((k % m) + m) % m: ((-3) + 11) % 11 = 8 % 11 = 8, índice válido em [0, 10]."
        ],
        "optionExplanations": [
            "Incorreta: C trunca a divisão em direção a zero, tornando -25 % 11 negativo (-3).",
            "Correta: -25 % 11 = -3 e ((-3) + 11) % 11 = 8.",
            "Incorreta: 25 = 2*11 + 3, portanto o resto tem magnitude 3, não 8.",
            "Incorreta: (k + m) % m para k = -25 daria (-14) % 11 = -3, ainda negativo!",
            "Incorreta: abs(-3) retornaria 3, quebrando a congruência modular (-25 ≡ 8 mod 11, não 3)."
        ]
    },
    {
        "id": "ed-hash-q5",
        "category": "ed-hashing",
        "subtopic": "4.4 Método da Multiplicação e Hashing Universal",
        "level": "Intermediário",
        "title": "Propriedade do Hashing Universal",
        "stem": "Qual é a definição matemática fundamental que caracteriza uma família H de funções hash como universal para uma tabela de m posições?",
        "code": "",
        "options": [
            "Toda função h ∈ H garante zero colisões para qualquer entrada.",
            "Para quaisquer duas chaves distintas k1 ≠ k2, ao sortear h aleatoriamente em H, a probabilidade de colisão satisfaz Pr[h(k1) = h(k2)] <= 1/m.",
            "A função usa exclusivamente m primo e A = 0,6180339887.",
            "Cada chave é mapeada para exatamente m/2 posições simultaneamente.",
            "O custo de buscar uma chave no pior caso absoluto torna-se determinístico O(1) mesmo com função fixa."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: por definição de família universal, para todo par k1 != k2, Pr[h(k1) == h(k2)] <= 1/m quando h é sorteada uniformemente em H.",
        "steps": [
            "No hashing universal, escolhemos h aleatoriamente de H em tempo de execução.",
            "Essa aleatorização garante que nenhum par específico de chaves distintas colida com probabilidade maior que 1/m, protegendo contra entradas adversárias."
        ],
        "optionExplanations": [
            "Incorreta: colisões ainda podem ocorrer; apenas a probabilidade esperada é limitada a 1/m.",
            "Correta: definição exata de família universal (Cormen Cap. 11.3.3).",
            "Incorreta: m primo e A = 0,618 são detalhes de divisão/multiplicação fixas, não a definição de hashing universal.",
            "Incorreta: cada função h mapeia cada chave para 1 único índice em {0..m-1}.",
            "Incorreta: hashing universal garante O(1) esperado (aleatorizado), não pior caso determinístico com função fixa."
        ]
    },
    {
        "id": "ed-hash-q6",
        "category": "ed-hashing",
        "subtopic": "4.4 Método da Multiplicação",
        "level": "Intermediário",
        "title": "Cálculo manual do método da multiplicação",
        "stem": "Aplicando o método da multiplicação h(k) = floor(m * ((k * A) mod 1)) com m = 16, A = 0,618 e k = 50, qual será o índice retornado?",
        "code": "",
        "options": [
            "0",
            "9",
            "12",
            "14",
            "15"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: 50 * 0,618 = 30,90; parte fracionária 0,90; floor(16 * 0,90) = floor(14,4) = 14.",
        "steps": [
            "Passo 1: k * A = 50 * 0,618 = 30,90.",
            "Passo 2: Parte fracionária (k * A) mod 1 = 0,90.",
            "Passo 3: floor(16 * 0,90) = floor(14,4) = 14."
        ],
        "optionExplanations": [
            "Incorreta: seria 0 apenas se a parte fracionária fosse < 1/16 = 0,0625.",
            "Incorreta: 16 * 0,90 = 14,4, cujo piso é 14 (não 9).",
            "Incorreta: 12 ocorreria para fração em [0,75, 0,8125).",
            "Correta: floor(16 * 0,90) = floor(14,4) = 14.",
            "Incorreta: 15 exigiria fração >= 15/16 = 0,9375."
        ]
    },
    {
        "id": "ed-hash-q7",
        "category": "ed-hashing",
        "subtopic": "4.5 Hash para Strings",
        "level": "Básico",
        "title": "Problema da soma de ASCII vs. Método de Horner",
        "stem": "Qual é a principal vantagem do hash polinomial calculado pelo método de Horner (h = (h * B + s[i]) % m) em relação à soma simples dos códigos ASCII (sum(s[i]) % m)?",
        "code": "",
        "options": [
            "A soma simples tem complexidade O(L^2), enquanto Horner tem complexidade O(L).",
            "O método de Horner diferencia a ordem dos caracteres, evitando que todos os anagramas colidam obrigatoriamente.",
            "O método de Horner elimina 100% das colisões entre quaisquer duas strings do universo.",
            "A soma simples só funciona para strings de tamanho par.",
            "O método de Horner dispensa o uso de módulo % m."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Horner pondera cada caractere pela posição (potência de B), distinguindo anagramas como 'AMOR' e 'ROMA'.",
        "steps": [
            "A soma simples é comutativa: 'AMOR' e 'ROMA' têm exatamente a mesma soma de bytes e sempre colidem.",
            "No método de Horner, cada posição i recebe um peso diferente B^(L-1-i), quebrando a comutatividade."
        ],
        "optionExplanations": [
            "Incorreta: ambos os métodos percorrem a string uma única vez em O(L).",
            "Correta: o peso posicional faz 'AMOR' e 'ROMA' produzirem valores diferentes.",
            "Incorreta: strings diferentes ainda podem colidir (universo infinito mapeado em m slots), apenas não há colisão garantida em todo anagrama.",
            "Incorreta: a soma simples funciona para qualquer tamanho de string.",
            "Incorreta: % m dentro do laço de Horner é essencial tanto para mapear em [0, m-1] quanto para evitar overflow."
        ]
    },
    {
        "id": "ed-hash-q8",
        "category": "ed-hashing",
        "subtopic": "4.5 Hash Polinomial de Horner",
        "level": "Intermediário",
        "title": "Rastreio do método de Horner em string curta",
        "stem": "Considere o código ASCII 'A' = 65 e 'C' = 67. Usando hash polinomial de Horner h = (h * 31 + s[i]) % 10 com h inicial = 0, qual o valor final retornado para a string \"AC\"?",
        "code": "int h = 0;\nfor (int i = 0; s[i] != '\\0'; i++) {\n    h = (h * 31 + (unsigned char)s[i]) % 10;\n}",
        "options": [
            "2",
            "5",
            "7",
            "8",
            "9"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: passo 1 ('A'): (0*31+65)%10 = 5; passo 2 ('C'): (5*31+67)%10 = 222%10 = 2.",
        "steps": [
            "Para i=0 ('A'=65): h = (0 * 31 + 65) % 10 = 65 % 10 = 5.",
            "Para i=1 ('C'=67): h = (5 * 31 + 67) % 10 = (155 + 67) % 10 = 222 % 10 = 2."
        ],
        "optionExplanations": [
            "Correta: (5 * 31 + 67) % 10 = 222 % 10 = 2.",
            "Incorreta: 5 é apenas o valor intermediário após ler 'A'.",
            "Incorreta: 7 seria o resultado se apenas o último caractere 'C' (67 % 10) fosse considerado.",
            "Incorreta: 8 é a soma simples (65 + 67) % 10 = 132 % 10 = 2 (nem soma daria 8).",
            "Incorreta: verifique a multiplicação 5 * 31 = 155, mais 67 = 222."
        ],
        "solutionCode": "#include <stdio.h>\nint main(void) {\n    const char *s = \"AC\";\n    int h = 0;\n    for (int i = 0; s[i] != '\\0'; i++) h = (h * 31 + (unsigned char)s[i]) % 10;\n    printf(\"%d\\n\", h); /* imprime 2 */\n    return 0;\n}"
    },
    {
        "id": "ed-hash-q9",
        "category": "ed-hashing",
        "subtopic": "4.6 Encadeamento Separado",
        "level": "Básico",
        "title": "Complexidade de inserção sem verificação no encadeamento separado",
        "stem": "Em uma tabela hash com encadeamento separado (listas simplesmente encadeadas por bucket) onde se insere uma nova chave no INÍCIO da lista T[h(k)] sem verificar se já existe duplicata, qual é a complexidade de tempo de uma inserção?",
        "code": "",
        "options": [
            "O(1) no pior caso.",
            "O(1 + α) no pior caso.",
            "O(log n) no caso médio.",
            "O(n) no pior caso, pois é preciso percorrer toda a lista T[h(k)].",
            "O(m) no pior caso."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: se não há busca prévia por duplicata, inserir na cabeça de T[h(k)] exige apenas alocar o nó e ajustar 2 ponteiros em O(1) no pior caso.",
        "steps": [
            "Calcula-se h(k) em O(1).",
            "Como a inserção ocorre na cabeça (T[idx]) e não percorre a lista para checar duplicata, faz-se apenas novo->prox = T[idx]; T[idx] = novo; em O(1) no pior caso."
        ],
        "optionExplanations": [
            "Correta: inserir na cabeça de uma lista encadeada com ponteiro direto T[idx] é O(1) no pior caso.",
            "Incorreta: O(1 + α) seria o custo esperado se houvesse busca prévia por duplicata.",
            "Incorreta: listas encadeadas não suportam busca binária O(log n).",
            "Incorreta: o enunciado especifica explicitamente que NÃO há verificação prévia de duplicata.",
            "Incorreta: a inserção toca apenas o bucket idx = h(k), não os m buckets."
        ]
    },
    {
        "id": "ed-hash-q10",
        "category": "ed-hashing",
        "subtopic": "4.7 Análise SUHA",
        "level": "Intermediário",
        "title": "Tempo esperado de busca em encadeamento separado sob SUHA",
        "stem": "Sob a Hipótese de Hashing Uniforme Simples (SUHA), considere uma tabela com encadeamento separado de tamanho m = 500 contendo n = 1500 chaves. Pelo modelo teórico de Cormen, qual é o número aproximado de elementos examinados em uma busca SEM sucesso e em uma busca COM sucesso?",
        "code": "",
        "options": [
            "Sem sucesso: ~1,0; Com sucesso: ~1,5.",
            "Sem sucesso: ~4,0; Com sucesso: ~2,5.",
            "Sem sucesso: ~3,0; Com sucesso: ~3,0.",
            "Sem sucesso: ~500; Com sucesso: ~250.",
            "Sem sucesso: ~1500; Com sucesso: ~750."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: α = 1500/500 = 3; busca sem sucesso Θ(1 + α) -> ~4,0; busca com sucesso ~1 + α/2 = 2,5.",
        "steps": [
            "Fator de carga α = n / m = 1500 / 500 = 3,0.",
            "Busca sem sucesso: 1 (acesso ao slot) + α = 1 + 3 = 4,0.",
            "Busca com sucesso: 1 + α/2 - α/(2n) = 1 + 1,5 - 3/3000 ≈ 2,5."
        ],
        "optionExplanations": [
            "Incorreta: valeria para α próximo de 0 ou 1, não para α = 3.",
            "Correta: 1 + α = 4,0 para falha e ~1 + α/2 = 2,5 para sucesso.",
            "Incorreta: busca sem sucesso percorre toda a lista (1 + α) e com sucesso cerca da metade (1 + α/2).",
            "Incorreta: confundiu α com m.",
            "Incorreta: 1500 e 750 correspondem ao pior caso absoluto (sem SUHA), onde todas as chaves colidem."
        ]
    },
    {
        "id": "ed-hash-q11",
        "category": "ed-hashing",
        "subtopic": "4.8 Sondagem Linear",
        "level": "Intermediário",
        "title": "Rastreio de inserção por sondagem linear",
        "stem": "Em uma tabela hash inicialmente vazia de tamanho m = 7 usando sondagem linear h(k, i) = (k + i) mod 7, inserimos sequencialmente as chaves: 14, 21, 7, 15, 22. Em qual índice será armazenada a chave 22?",
        "code": "",
        "options": [
            "Índice 1",
            "Índice 2",
            "Índice 3",
            "Índice 4",
            "Índice 5"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: 14->0, 21->1, 7->2, 15(h=1)->3, 22(h=1)->tenta 1,2,3 e entra no índice 4.",
        "steps": [
            "14 % 7 = 0 -> T[0] = 14.",
            "21 % 7 = 0 (ocupado) -> T[1] = 21.",
            "7 % 7 = 0 (0,1 ocupados) -> T[2] = 7.",
            "15 % 7 = 1 (1,2 ocupados) -> T[3] = 15.",
            "22 % 7 = 1 (1,2,3 ocupados) -> T[4] = 22."
        ],
        "optionExplanations": [
            "Incorreta: T[1] já está ocupado por 21.",
            "Incorreta: T[2] já está ocupado por 7.",
            "Incorreta: T[3] já está ocupado por 15.",
            "Correta: após sondar 1, 2 e 3 (todos ocupados), 22 é armazenado em T[4].",
            "Incorreta: T[4] estava livre, portanto a sondagem para em T[4]."
        ]
    },
    {
        "id": "ed-hash-q12",
        "category": "ed-hashing",
        "subtopic": "4.8 Agrupamento Primário",
        "level": "Básico",
        "title": "Identificando o agrupamento primário",
        "stem": "Qual fenômeno é característico da sondagem linear e explica por que seu desempenho degrada rapidamente quando α se aproxima de 1?",
        "code": "",
        "options": [
            "Agrupamento primário: longos blocos contíguos de slots ocupados tendem a crescer pois qualquer chave que caia no bloco alonga sua extremidade.",
            "Agrupamento terciário: listas encadeadas ficam desbalanceadas por ponteiros NULL.",
            "Overflow de pilha recursiva durante a busca no vetor.",
            "Ciclo infinito garantido mesmo quando existem posições vazias na tabela.",
            "Impossibilidade de usar qualquer número primo como tamanho m."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: na sondagem linear, blocos contíguos atuam como ímãs de colisões (agrupamento primário).",
        "steps": [
            "Na sondagem linear, o passo é sempre +1.",
            "Qualquer chave cujo hash inicial caia dentro de uma corrida contígua de B slots ocupados percorre o bloco e é inserida logo ao final, aumentando seu tamanho para B + 1."
        ],
        "optionExplanations": [
            "Correta: definição exata de agrupamento primário (primary clustering).",
            "Incorreta: não há listas encadeadas nem 'agrupamento terciário' em endereçamento aberto.",
            "Incorreta: sondagem linear é iterativa em O(1) de espaço extra.",
            "Incorreta: como passo = 1 e mdc(1, m) = 1, a sondagem linear sempre visita todos os m slots antes de falhar.",
            "Incorreta: m primo funciona normalmente na sondagem linear."
        ]
    },
    {
        "id": "ed-hash-q13",
        "category": "ed-hashing",
        "subtopic": "4.9 Sondagem Quadrática",
        "level": "Intermediário",
        "title": "Rastreio de sondagem quadrática e limitação",
        "stem": "Em uma tabela de tamanho m = 7 usando sondagem quadrática h(k, i) = ((k % 7) + i^2) mod 7, inserimos 10, 17 e depois 24. Em qual posição a chave 24 será colocada?",
        "code": "",
        "options": [
            "Posição 0",
            "Posição 1",
            "Posição 4",
            "Posição 5",
            "Posição 6"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: 10->3; 17->(3+1)%7=4; 24->tenta 3 (i=0), 4 (i=1) e cai em (3+4)%7 = 0 (i=2).",
        "steps": [
            "10 % 7 = 3 -> T[3] = 10 (i=0).",
            "17 % 7 = 3 -> i=0: 3 (ocupado); i=1: (3 + 1)%7 = 4 -> T[4] = 17.",
            "24 % 7 = 3 -> i=0: 3 (ocupado); i=1: 4 (ocupado); i=2: (3 + 2^2)%7 = 7 % 7 = 0 -> T[0] = 24."
        ],
        "optionExplanations": [
            "Correta: (3 + 4) mod 7 = 0.",
            "Incorreta: posição 1 ocorreria somente se i=2 desse +5 ou em outro m.",
            "Incorreta: posição 4 já está ocupada por 17.",
            "Incorreta: posição 5 seria (3 + 3^2)%7, correspondente a i=3.",
            "Incorreta: posição 6 seria (3 + 4^2)%7 = 19 % 7 = 5, nem 6 apareceria nessa sequência."
        ]
    },
    {
        "id": "ed-hash-q14",
        "category": "ed-hashing",
        "subtopic": "4.9 Sondagem Quadrática",
        "level": "Avançado",
        "title": "Agrupamento secundário e condição de cobertura quadrática",
        "stem": "Assinale a alternativa CORRETA sobre a sondagem quadrática da forma h(k, i) = (h'(k) + i^2) mod m:",
        "code": "",
        "options": [
            "Ela elimina completamente tanto o agrupamento primário quanto o agrupamento secundário.",
            "Ela garante visitar todos os m slots da tabela para qualquer inteiro m >= 2.",
            "Ela sofre de agrupamento secundário porque chaves com o mesmo h'(k) seguem exatamente a mesma sequência de sondagem; ademais, exige m primo e α < 0,5 para garantir inserção.",
            "Ela é mais rápida que a sondagem linear para calcular o endereço porque dispensa multiplicação.",
            "Ela permite fator de carga α > 1 mantendo buscas em O(1)."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: chaves com mesmo h'(k) colidem na mesma trilha (agrupamento secundário), e a cobertura requer m primo e α < 0,5.",
        "steps": [
            "Como o deslocamento +i^2 depende apenas de i e não da chave k, todas as chaves com o mesmo h'(k) percorrem os mesmos índices (agrupamento secundário).",
            "Teorema clássico: com m primo e α < 0,5, os primeiros (m+1)/2 restos quadráticos são distintos, garantindo um slot livre."
        ],
        "optionExplanations": [
            "Incorreta: elimina o agrupamento primário, mas mantém o agrupamento secundário.",
            "Incorreta: (h0 + i^2) mod m visita no máximo (m+1)/2 slots distintos (para m primo).",
            "Correta: descreve exatamente o agrupamento secundário e o teorema de m primo + α < 0,5.",
            "Incorreta: exige calcular i^2 (ou acumular 2i - 1) e tem pior localidade de cache que a linear para saltos grandes.",
            "Incorreta: por ser endereçamento aberto, α jamais ultrapassa 1."
        ]
    },
    {
        "id": "ed-hash-q15",
        "category": "ed-hashing",
        "subtopic": "4.10 Duplo Hashing",
        "level": "Intermediário",
        "title": "Rastreio de inserção com Duplo Hashing",
        "stem": "Em uma tabela de tamanho m = 7 usando duplo hashing com h1(k) = k mod 7 e h2(k) = 1 + (k mod 6), já inserimos 10 (em T[3]) e 17 (em T[2]). Agora queremos inserir k = 24. Em qual índice 24 será inserido?",
        "code": "h(k, i) = (h1(k) + i * h2(k)) % 7",
        "options": [
            "Índice 0",
            "Índice 1",
            "Índice 4",
            "Índice 5",
            "Índice 6"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: h1(24) = 3 (ocupado por 10), h2(24) = 1 + (24 % 6) = 1; i=1 -> (3 + 1)%7 = 4.",
        "steps": [
            "h1(24) = 24 % 7 = 3.",
            "h2(24) = 1 + (24 % 6) = 1 + 0 = 1.",
            "i = 0: pos = 3 (ocupado por 10). i = 1: pos = (3 + 1*1) % 7 = 4 (livre) -> insere 24 em T[4]."
        ],
        "optionExplanations": [
            "Incorreta: índice 0 só ocorreria se o passo fosse 4.",
            "Incorreta: índice 1 exigiria passo 5.",
            "Correta: h1=3 e h2=1 levam 24 a T[4] na tentativa i=1.",
            "Incorreta: índice 5 exigiria passo 2.",
            "Incorreta: índice 6 exigiria passo 3."
        ]
    },
]

MCQ_HASHING_2 = [
    {
        "id": "ed-hash-q16",
        "category": "ed-hashing",
        "subtopic": "4.10 Duplo Hashing",
        "level": "Intermediário",
        "title": "Restrições obrigatórias sobre h2(k) no duplo hashing",
        "stem": "No duplo hashing h(k, i) = (h1(k) + i * h2(k)) mod m, quais condições matemáticas h2(k) DEVE satisfazer para que toda chave possa sondar todos os m slots da tabela?",
        "code": "",
        "options": [
            "h2(k) deve retornar sempre 0 quando k for primo.",
            "h2(k) deve ser sempre igual a h1(k).",
            "h2(k) deve ser sempre par, independentemente de m.",
            "h2(k) deve ser maior que m.",
            "h2(k) nunca pode retornar 0 e deve ser relativamente primo (mdc = 1) com o tamanho m da tabela."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: h2(k) != 0 e mdc(h2(k), m) == 1 garantem que a sequência percorra uma permutação completa de {0..m-1}.",
        "steps": [
            "Se h2(k) == 0, então (h1(k) + i * 0) % m fica preso eternamente em h1(k).",
            "Se mdc(h2(k), m) = d > 1, a sequência visita apenas m/d posições antes de repetir o ciclo."
        ],
        "optionExplanations": [
            "Incorreta: se h2(k) retornar 0, o algoritmo fica preso no índice h1(k).",
            "Incorreta: se h1(k) == 0, então h2(k) também seria 0, travando a sondagem.",
            "Incorreta: se m for par e h2(k) for par, mdc(h2, m) >= 2 e metade da tabela jamais será visitada.",
            "Incorreta: passo maior que m apenas dá voltas equivalentes a h2(k) % m, e pode até ser múltiplo de m (passo efetivo 0!).",
            "Correta: condição necessária e suficiente para percorrer todos os m índices."
        ]
    },
    {
        "id": "ed-hash-q17",
        "category": "ed-hashing",
        "subtopic": "4.11 Remoção com Tombstones",
        "level": "Básico",
        "title": "Por que não marcar slot removido como VAZIO",
        "stem": "Em uma tabela hash com endereçamento aberto, por que é um erro grave simplesmente alterar o estado de um slot removido para VAZIO?",
        "code": "",
        "options": [
            "Porque a busca interrompe ao encontrar VAZIO, podendo falhar ao procurar chaves inseridas após o elemento removido que colidiram naquela posição.",
            "Porque VAZIO ocupa mais bytes na memória RAM do que REMOVIDO.",
            "Porque o operador % falha quando encontra uma célula VAZIO.",
            "Porque marcar como VAZIO dispara automaticamente um rehash que apaga a tabela.",
            "Porque em C um enum não pode voltar ao valor inicial."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: VAZIO funciona como sentinela de fim de cadeia de sondagem; REMOVIDO mantém a busca viva para chaves posteriores.",
        "steps": [
            "Durante a busca, a sondagem avança enquanto encontra células ocupadas e para ao encontrar VAZIO.",
            "Se uma chave B desviou da posição X porque A ocupava X, e depois A for apagada como VAZIO, a busca por B para em X e retorna 'não encontrada'."
        ],
        "optionExplanations": [
            "Correta: VAZIO sinaliza fim da sequência de sondagem; REMOVIDO (tombstone) mantém a continuidade da busca.",
            "Incorreta: todos os valores do enum ocupam o mesmo tamanho em memória.",
            "Incorreta: % opera sobre inteiros, não sobre o estado da célula.",
            "Incorreta: rehash não é disparado por marcação VAZIO.",
            "Incorreta: variáveis de tipo enum podem receber qualquer constante do enum."
        ]
    },
    {
        "id": "ed-hash-q18",
        "category": "ed-hashing",
        "subtopic": "4.11 Inserção com Tombstones",
        "level": "Avançado",
        "title": "Armadilha da duplicata ao reutilizar slot REMOVIDO",
        "stem": "Considere uma tabela com sondagem linear onde não são permitidas chaves duplicadas. Na posição T[2] há um tombstone (REMOVIDO) e na posição T[3] está a chave 16 (com h(16)=2). Ao chamar inserir(16), o que a implementação CORRETA deve fazer ao passar por T[2]?",
        "code": "",
        "options": [
            "Gravar 16 imediatamente em T[2] e retornar sem verificar T[3].",
            "Ignorar T[2] para sempre e nunca mais reutilizar nenhum slot REMOVIDO.",
            "Disparar erro de tabela cheia.",
            "Guardar o índice 2 como candidato, mas continuar sondando até encontrar 16 (atualizando/retornando sem duplicar) ou encontrar VAZIO (quando então grava em T[2]).",
            "Trocar T[2] para VAZIO e encerrar a inserção."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: guarda o primeiro REMOVIDO (T[2]), mas continua até VAZIO ou achar a chave 16 em T[3], evitando duplicação.",
        "steps": [
            "Se inseríssemos 16 em T[2] imediatamente, ficaríamos com 16 em T[2] e 16 em T[3] simultaneamente.",
            "Logo, memorizamos first_rem = 2, continuamos sondando T[3], encontramos 16 já OCUPADO e retornamos sem duplicar."
        ],
        "optionExplanations": [
            "Incorreta: causaria duplicata da chave 16 em T[2] e T[3].",
            "Incorreta: não reutilizar REMOVIDO desperdiçaria slots disponíveis até o próximo rehash.",
            "Incorreta: há vaga e a operação é totalmente válida.",
            "Correta: algoritmo padrão seguro de inserção com tombstones sem duplicatas.",
            "Incorreta: mudar T[2] para VAZIO quebraria a busca por T[3]!"
        ]
    },
    {
        "id": "ed-hash-q19",
        "category": "ed-hashing",
        "subtopic": "4.11 Remoção e Busca com Tombstone",
        "level": "Intermediário",
        "title": "Contagem de sondagens em tabela com estado REMOVIDO",
        "stem": "Em uma tabela M=5 (sondagem linear): T[0]=OCUPADO(10), T[1]=REMOVIDO, T[2]=OCUPADO(25), T[3]=VAZIO, T[4]=VAZIO. Quantas posições do vetor a busca pela chave 25 (com h(25)=0) e depois pela chave 30 (com h(30)=0) examinarão, respectivamente?",
        "code": "",
        "options": [
            "25: 1 posição; 30: 2 posições.",
            "25: 2 posições; 30: 2 posições.",
            "25: 3 posições (0, 1, 2); 30: 4 posições (0, 1, 2, 3).",
            "25: 3 posições (0, 1, 2); 30: 5 posições (toda a tabela).",
            "25: falha no índice 1 por estar REMOVIDO; 30: falha no índice 1."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: busca por 25 testa T[0](10), T[1](REMOVIDO) e T[2](25 -> achou!) = 3; busca por 30 testa T[0], T[1], T[2], T[3](VAZIO -> para!) = 4.",
        "steps": [
            "Busca(25): h(25)=0 -> T[0] tem 10 (1), T[1] é REMOVIDO e continua (2), T[2] tem 25 e encontra (3 sondagens).",
            "Busca(30): h(30)=0 -> testa T[0](10), T[1](REM), T[2](25), T[3](VAZIO -> interrompe): 4 sondagens."
        ],
        "optionExplanations": [
            "Incorreta: T[0] tem 10, não 25, e T[1] é REMOVIDO, logo não interrompe a busca.",
            "Incorreta: o slot T[1] (REMOVIDO) precisa ser inspecionado e atravessado em ambas as buscas.",
            "Correta: exatamente 3 sondagens para 25 e 4 sondagens para 30.",
            "Incorreta: a busca por 30 para assim que encontra T[3] == VAZIO, não visita T[4].",
            "Incorreta: apenas VAZIO interrompe a busca; REMOVIDO mantém a sondagem."
        ]
    },
    {
        "id": "ed-hash-q20",
        "category": "ed-hashing",
        "subtopic": "4.12 Rehash Dinâmico",
        "level": "Intermediário",
        "title": "Por que realloc sem rehash quebra a tabela hash",
        "stem": "Um programador redimensionou sua tabela hash de tamanho m = 7 para m' = 17 chamando apenas realloc(tabela, 17 * sizeof(Slot)) e atualizando t->m = 17, sem mover nenhum elemento. O que acontece com as buscas pelas chaves já armazenadas?",
        "code": "",
        "options": [
            "Tudo funciona corretamente porque realloc preserva os dados nos mesmos índices.",
            "Funciona apenas se as chaves forem múltiplas de 7.",
            "Funciona para sondagem linear, mas falha para duplo hashing.",
            "Todas as chaves cujo novo hash (k mod 17) difere do antigo (k mod 7) deixam de ser encontradas na busca, pois estão nos índices antigos.",
            "O programa falha na compilação porque realloc não aceita struct."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: alterar m muda a função hash h(k) = k mod m; logo todas as chaves precisam ser reinseridas no novo vetor.",
        "steps": [
            "Antes do redimensionamento, k = 15 estava em 15 % 7 = 1.",
            "Após mudar m para 17, buscar 15 consultará 15 % 17 = 15, onde encontrará VAZIO e retornará 'não encontrado'."
        ],
        "optionExplanations": [
            "Incorreta: preservar o índice antigo é justamente o bug, pois a função hash agora calcula índices módulo 17!",
            "Incorreta: k = 14 tem 14 % 7 = 0 e 14 % 17 = 14, portanto também quebra para múltiplos de 7!",
            "Incorreta: falha em qualquer método de endereçamento aberto ou encadeamento.",
            "Correta: o rehash exige alocar novo bloco e reinserir toda entrada OCUPADO sob a nova função hash.",
            "Incorreta: realloc funciona com qualquer tipo usando sizeof; o erro é puramente lógico/algorítmico."
        ]
    },
    {
        "id": "ed-hash-q21",
        "category": "ed-hashing",
        "subtopic": "4.12 Limiar de α e Tombstones no Rehash",
        "level": "Intermediário",
        "title": "Limiar de α e limpeza de tombstones",
        "stem": "Em uma tabela hash com endereçamento aberto de tamanho m = 100, inserimos e removemos muitas chaves repetidamente até haver apenas n = 15 chaves OCUPADO, mas 75 slots no estado REMOVIDO. Por que o rehash deve considerar (OCUPADO + REMOVIDO)/m e o que ocorre após o rehash?",
        "code": "",
        "options": [
            "Porque REMOVIDO não afeta buscas e deve ser mantido permanentemente no novo vetor.",
            "Porque na verdade o rehash é O(1) no pior caso.",
            "Porque 90% da tabela bloqueia paradas de busca (apenas 10 slots VAZIO restam), degradando consultas para O(m); após o rehash, todos os 75 tombstones são eliminados.",
            "Porque o rehash converte a tabela de endereçamento aberto para encadeamento separado.",
            "Porque a cada remoção o fator α aumenta."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: tombstones não interrompem buscas sem sucesso; o rehash reinserindo apenas os 15 OCUPADO elimina todos os 75 REMOVIDO.",
        "steps": [
            "Buscas sem sucesso só param em VAZIO: com 75 REMOVIDO + 15 OCUPADO, 90% das células forçam continuação da sondagem.",
            "Durante o rehash, somente os slots OCUPADO são migrados para a nova tabela limpa, zerando o número de tombstones."
        ],
        "optionExplanations": [
            "Incorreta: REMOVIDO degrada severamente buscas sem sucesso, pois a busca não para nele.",
            "Incorreta: um rehash custa O(m + m') no pior caso (O(1) amortizado por inserção).",
            "Correta: explica exatamente o impacto dos tombstones e a limpeza feita pelo rehash.",
            "Incorreta: o rehash mantém a mesma estratégia estrutural da tabela, apenas com nova capacidade e slots limpos.",
            "Incorreta: n/m diminui na remoção, mas (n + tombstones)/m permanece alto."
        ]
    },
    {
        "id": "ed-hash-q22",
        "category": "ed-hashing",
        "subtopic": "4.13 Hashing Perfeito",
        "level": "Avançado",
        "title": "Estrutura de dois níveis do Hashing Perfeito (FKS)",
        "stem": "No esquema FKS de Hashing Perfeito Estático (Cormen Cap. 11.5) para um conjunto fixo de n chaves, qual é o tamanho da tabela secundária S_j alocada para um bucket j que recebeu n_j chaves no primeiro nível, e qual a complexidade de busca resultante?",
        "code": "",
        "options": [
            "Tamanho n_j; busca O(log n) no pior caso.",
            "Tamanho 2 * n_j; busca O(n_j) no pior caso.",
            "Tamanho n_j^2; busca O(1) no pior caso, com espaço total esperado O(n).",
            "Tamanho n^2 no nível 1; busca O(1) com espaço Θ(n^2).",
            "Tamanho m = |U|; equivale a endereçamento direto."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: S_j tem tamanho m_j = n_j^2 para garantir ausência de colisões com alta probabilidade, mantendo espaço total O(n) e busca O(1) no pior caso.",
        "steps": [
            "No nível 2 do algoritmo FKS, cada sub-tabela S_j possui m_j = n_j^2 slots.",
            "Com m_j = n_j^2 e função hash universal, a probabilidade de zero colisões em S_j é > 1/2, permitindo busca determinística O(1) no pior caso em espaço total O(n)."
        ],
        "optionExplanations": [
            "Incorreta: com tamanho n_j a probabilidade de colisão seria altíssima e não garantiria O(1) sem encadeamento.",
            "Incorreta: tamanho 2*n_j não é suficiente pelo paradoxo dos aniversários para zerar colisões rapidamente.",
            "Correta: exatamente o teorema de Fredman-Komlós-Szemerédi (FKS).",
            "Incorreta: usar n^2 no nível 1 gastaria espaço quadrático; o truque de dois níveis reduz o espaço total esperado para O(n).",
            "Incorreta: hashing perfeito usa espaço O(n), independente de |U|."
        ]
    },
    {
        "id": "ed-hash-q23",
        "category": "ed-hashing",
        "subtopic": "4.14 Hashing em Arquivos e Buckets",
        "level": "Intermediário",
        "title": "Objetivo dos buckets em memória secundária",
        "stem": "Quando uma tabela hash é armazenada em disco (memória secundária), por que cada endereço de hash aponta para um bucket com capacidade para b > 1 registros (em geral alinhado ao tamanho de um bloco de disco)?",
        "code": "",
        "options": [
            "Para reduzir o tamanho de cada registro em bytes no disco.",
            "Porque o disco não permite calcular o operador módulo %.",
            "Porque listas encadeadas em RAM não cabem em structs.",
            "Para absorver colisões dentro da mesma página de disco sem realizar acessos de I/O adicionais, já que a unidade de transferência do disco é o bloco.",
            "Para transformar o arquivo em uma árvore B+ automaticamente."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: como o disco lê/escreve blocos inteiros por vez, agrupar b registros por bucket absorve até b-1 colisões sem I/O extra.",
        "steps": [
            "O custo dominante em disco é o número de transferências de página/bloco (I/O).",
            "Armazenando b registros no mesmo bucket (bloco), colisões que não ultrapassem b entradas são resolvidas em uma única leitura de bloco."
        ],
        "optionExplanations": [
            "Incorreta: o tamanho individual de cada registro não muda.",
            "Incorreta: o cálculo do hash ocorre em CPU/RAM antes de ler o bloco.",
            "Incorreta: o motivo é físico/arquitetural de armazenamento em blocos de disco.",
            "Correta: reduz acessos a disco (I/O) absorvendo colisões localmente no bloco.",
            "Incorreta: tabelas hash com buckets não são árvores B+ (não mantêm ordem sequencial de chaves)."
        ]
    },
    {
        "id": "ed-hash-q24",
        "category": "ed-hashing",
        "subtopic": "4.14 Hashing Extensível vs. Estático",
        "level": "Avançado",
        "title": "Hashing Extensível e divisão local de buckets",
        "stem": "Sobre o Hashing Extensível (Extendible Hashing) em arquivos, assinale a afirmação CORRETA:",
        "code": "",
        "options": [
            "Ele mantém um diretório indexado por d bits (profundidade global) do hash; quando um bucket estoura, apenas esse bucket é dividido (aumentando sua profundidade local) e o diretório só dobra se a profundidade local ultrapassar d.",
            "Sempre que um único bucket sofre overflow, todos os outros buckets do arquivo precisam ser reescritos no disco.",
            "Ele não usa função hash, apenas busca sequencial no arquivo binário.",
            "Ele é idêntico à sondagem linear em RAM com limite de 70%.",
            "Ele só permite armazenar chaves inteiras de 1 byte."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: o diretório com profundidade global d permite dividir apenas o bucket que estourou sem rehash global do arquivo.",
        "steps": [
            "No Hashing Extensível, cada bucket possui profundidade local p_i <= d (profundidade global do diretório).",
            "Ao encher um bucket com p_i < d, basta alocar 1 novo bucket e ajustar os ponteiros do diretório; o diretório só dobra (d -> d+1) quando p_i == d."
        ],
        "optionExplanations": [
            "Correta: descreve o mecanismo exato de diretório + profundidade global/local do hashing extensível.",
            "Incorreta: essa é justamente a desvantagem do hashing estático com rehash total, que o hashing extensível evita.",
            "Incorreta: usa função hash binária cujos bits iniciais indexam o diretório.",
            "Incorreta: é uma estrutura dinâmica baseada em diretório de prefixos de bits para disco.",
            "Incorreta: funciona com chaves arbitrárias mapeadas para inteiros de 32 ou 64 bits."
        ]
    },
    {
        "id": "ed-hash-q25",
        "category": "ed-hashing",
        "subtopic": "4.15 Implementação em C",
        "level": "Intermediário",
        "title": "Bug silencioso em hash de strings com char com sinal",
        "stem": "Ao implementar um hash polinomial em C com a linha `h = (h * 31 + s[i]) % M;`, onde `s` é `const char *` contendo palavras acentuadas como `\"ação\"` em sistemas onde `char` é `signed` por padrão, qual bug ocorre?",
        "code": "int hash_str(const char *s, int M) {\n    int h = 0;\n    for (int i = 0; s[i] != '\\0'; i++) {\n        h = (h * 31 + s[i]) % M;\n    }\n    return h;\n}",
        "options": [
            "Erro de compilação porque char não pode ser somado a int.",
            "A string não é terminada com '\\0' em UTF-8.",
            "O operador % ignora caracteres acentuados.",
            "O valor de M é sobrescrito dentro do laço.",
            "Bytes >= 128 são promovidos como valores negativos (-128 a -1), podendo tornar h negativo e causar acesso fora dos limites de T[h]!"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: char signed com bit mais significativo 1 vira negativo ao somar em int, gerando h < 0 no operador %; use (unsigned char)s[i] e tipo sem sinal antes de % M.",
        "steps": [
            "Em muitas plataformas (x86/GCC/MSVC), char equivale a signed char (-128..127).",
            "Caracteres UTF-8 como 'ç' possuem bytes > 127, lidos como negativos; se h ficar negativo, h % M em C será negativo!"
        ],
        "optionExplanations": [
            "Incorreta: em C, char é promovido automaticamente a int em expressões aritméticas.",
            "Incorreta: strings literais em C sempre terminam com '\\0'.",
            "Incorreta: % opera sobre o inteiro resultante normalmente, mas preservando o sinal negativo.",
            "Incorreta: M não é modificado em momento algum.",
            "Correta: o cast (unsigned char)s[i] (e acumulador unsigned long long) previne índices negativos e overflow."
        ]
    },
    {
        "id": "ed-hash-q26",
        "category": "ed-hashing",
        "subtopic": "4.15 Implementação em C — Encadeamento",
        "level": "Intermediário",
        "title": "Remoção segura em lista encadeada de um bucket",
        "stem": "No encadeamento separado em C, considere um bucket cuja cabeça é `T[idx]`. Ao remover um nó `cur` que possui antecessor `ant` (ou `ant == NULL` se for o primeiro nó), qual sequência de instruções evita vazamento de memória e mantém a lista íntegra?",
        "code": "",
        "options": [
            "free(cur); if (ant == NULL) T[idx] = cur->prox; else ant->prox = cur->prox;",
            "T[idx] = NULL; free(cur);",
            "if (ant == NULL) T[idx] = cur->prox; free(cur);",
            "if (ant == NULL) T[idx] = cur->prox; else ant->prox = cur->prox; free(cur);",
            "ant->prox = cur; free(cur);"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: primeiro atualiza o ponteiro (T[idx] se ant==NULL, ou ant->prox caso contrário) para cur->prox, e somente depois chama free(cur).",
        "steps": [
            "Nunca leia cur->prox após chamar free(cur) (use-after-free).",
            "Se cur for o primeiro nó (ant == NULL), atualizamos a cabeça T[idx] = cur->prox; senão, religamos ant->prox = cur->prox; só então liberamos cur."
        ],
        "optionExplanations": [
            "Incorreta: lê cur->prox depois de free(cur) -> use-after-free (comportamento indefinido).",
            "Incorreta: apaga toda a lista do bucket ao atribuir T[idx] = NULL mesmo se cur estiver no meio.",
            "Incorreta: falta o ramo else para quando cur está no meio/fim da lista (ant != NULL).",
            "Correta: trata corretamente remoção no início e no meio/fim antes de chamar free(cur).",
            "Incorreta: ant->prox já apontava para cur; isso cria ciclo/dangling pointer após free(cur)."
        ]
    },
    {
        "id": "ed-hash-q27",
        "category": "ed-hashing",
        "subtopic": "4.6 vs 4.8 Trade-off de Estruturas",
        "level": "Intermediário",
        "title": "Comparando Encadeamento Separado vs. Endereçamento Aberto",
        "stem": "Comparando encadeamento separado e endereçamento aberto quanto ao uso de memória e localidade de cache, assinale a alternativa CORRETA:",
        "code": "",
        "options": [
            "Encadeamento separado dispensa ponteiros e tem melhor localidade de cache que endereçamento aberto.",
            "Endereçamento aberto permite armazenar n = 3m chaves sem redimensionar a tabela.",
            "Endereçamento aberto sempre exige alocação dinâmica individual (malloc) para cada chave inserida.",
            "Endereçamento aberto não funciona com chaves do tipo string.",
            "Endereçamento aberto economiza memória por não armazenar ponteiros de lista e favorece a cache da CPU (vetor contíguo), mas é sensível a α próximo de 1 e exige tombstones na remoção."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: vetor único contíguo dá excelente localidade de cache e zero overhead de ponteiros por nó, ao custo de α <= 1 e necessidade de tombstones.",
        "steps": [
            "Em encadeamento separado, cada nó gasta um ponteiro prox (8 bytes em 64-bit) e pode estar disperso na Heap.",
            "Em endereçamento aberto, tudo reside em um vetor contíguo (ótimo para cache L1/L2), mas exige α <= 1 e estado REMOVIDO."
        ],
        "optionExplanations": [
            "Incorreta: encadeamento separado usa ponteiros e nós espalhados na Heap, tendo pior localidade de cache.",
            "Incorreta: endereçamento aberto comporta no máximo n <= m chaves.",
            "Incorreta: o vetor de slots pode ser alocado de uma só vez (sem malloc por elemento).",
            "Incorreta: qualquer tipo de chave com função hash (inclusive char * / char[N]) funciona em endereçamento aberto.",
            "Correta: resume com precisão os prós e contras clássicos de ambas as abordagens."
        ]
    },
    {
        "id": "ed-hash-q28",
        "category": "ed-hashing",
        "subtopic": "4.8 Sondagem Linear — Custo Esperado",
        "level": "Avançado",
        "title": "Sensibilidade do endereçamento aberto quando α -> 1",
        "stem": "Em endereçamento aberto sob hashing uniforme (sem agrupamento primário), o número esperado de sondagens em uma busca sem sucesso é aproximadamente 1 / (1 - α). Para α = 0,5 e α = 0,9, quais são esses valores esperados, respectivamente?",
        "code": "",
        "options": [
            "1,5 e 1,9 sondagens.",
            "2 e 5 sondagens.",
            "0,5 e 0,9 sondagens.",
            "5 e 90 sondagens.",
            "2 e 10 sondagens (e na sondagem linear o crescimento é ainda pior devido ao agrupamento primário)."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: 1/(1 - 0,5) = 2; 1/(1 - 0,9) = 1/0,1 = 10 sondagens (mostrando por que α costuma ser limitado a <= 0,7).",
        "steps": [
            "Para α = 0,5: 1 / (1 - 0,5) = 1 / 0,5 = 2 sondagens.",
            "Para α = 0,9: 1 / (1 - 0,9) = 1 / 0,1 = 10 sondagens (e na sondagem linear, Knuth mostrou ~50,5!)."
        ],
        "optionExplanations": [
            "Incorreta: 1,5 e 1,9 não correspondem à fórmula 1 / (1 - α).",
            "Incorreta: para α = 0,9 o resultado é 10, não 5.",
            "Incorreta: menor que 1 sondagem é impossível (toda busca faz ao menos 1 acesso).",
            "Incorreta: valores superestimados em relação à fórmula 1 / (1 - α).",
            "Correta: 2 sondagens para α=0,5 e 10 para α=0,9."
        ]
    },
    {
        "id": "ed-hash-q29",
        "category": "ed-hashing",
        "subtopic": "4.10 Duplo Hashing vs. Quadrática",
        "level": "Intermediário",
        "title": "Eliminação do agrupamento secundário",
        "stem": "Duas chaves k1 = 12 e k2 = 25 possuem exatamente o mesmo valor na função primária h1(k) = k mod 13 (ambas dão 12). Em qual técnica de endereçamento aberto elas provavelmente NÃO seguirão a mesma sequência de sondagem após a colisão inicial?",
        "code": "",
        "options": [
            "Sondagem linear.",
            "Sondagem quadrática (h1(k) + i^2) mod 13.",
            "Sondagem quadrática com c1 = 1, c2 = 1.",
            "Endereçamento direto sem função hash.",
            "Duplo hashing, pois o tamanho do salto depende de uma segunda função h2(k) aplicada à chave (h2(12) ≠ h2(25))."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: apenas no duplo hashing o passo da sondagem depende da própria chave k via h2(k), separando trilhas de chaves que colidiram em h1.",
        "steps": [
            "Na sondagem linear e nas variantes quadráticas tradicionais, o deslocamento f(i) depende apenas de i, não de k: logo h1(k1) == h1(k2) força trilhas idênticas.",
            "No duplo hashing, o deslocamento é i * h2(k): como h2(12) e h2(25) tendem a ser diferentes, as trilhas divergem imediatamente."
        ],
        "optionExplanations": [
            "Incorreta: na linear ambas testam 12, 0, 1, 2... (idênticas).",
            "Incorreta: na quadrática ambas testam 12, (12+1)%13, (12+4)%13... (agrupamento secundário).",
            "Incorreta: mesmo com c1=c2=1, o deslocamento i + i^2 não depende de k.",
            "Incorreta: endereçamento direto não realiza sondagem nem colisões.",
            "Correta: h2(k) personaliza o passo para cada chave."
        ]
    },
    {
        "id": "ed-hash-q30",
        "category": "ed-hashing",
        "subtopic": "4.15 Rastreio Completo em C",
        "level": "Avançado",
        "title": "Saída de programa C com duplo hashing e tombstone",
        "stem": "Analise o programa em C abaixo e determine exatamente o que será impresso na saída padrão:",
        "code": """#include <stdio.h>
#define M 5
int main(void) {
    int ch[5] = {0}, st[5] = {0}; /* 0=VAZIO, 1=OCUPADO, 2=REMOVIDO */
    int keys[3] = {6, 11, 16};
    for (int j = 0; j < 3; j++) {
        int k = keys[j], h1 = k % M, h2 = 1 + (k % 4);
        for (int i = 0; i < M; i++) {
            int p = (h1 + i * h2) % M;
            if (st[p] == 0) { ch[p] = k; st[p] = 1; break; }
        }
    }
    st[1] = 2; /* remove 6 */
    int achou = -1;
    int k = 16, h1 = k % M, h2 = 1 + (k % 4);
    for (int i = 0; i < M; i++) {
        int p = (h1 + i * h2) % M;
        if (st[p] == 0) break;
        if (st[p] == 1 && ch[p] == k) { achou = p; break; }
    }
    printf("%d %d\\n", ch[0], achou);
    return 0;
}""",
        "options": [
            "11 -1",
            "16 2",
            "6 2",
            "11 1",
            "11 2"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: 6->pos 1; 11 (h1=1, h2=4)->(1+4)%5=0 (ch[0]=11); 16 (h1=1, h2=1)->(1+1)%5=2; após remover 6 com tombstone, busca por 16 acha pos 2.",
        "steps": [
            "k=6: h1=1, h2=1+(6%4)=3 -> pos 1 recebe 6 (ch[1]=6).",
            "k=11: h1=1, h2=1+(11%4)=4 -> i=0: pos 1 (ocupado); i=1: (1+4)%5=0 -> pos 0 recebe 11 (ch[0]=11).",
            "k=16: h1=1, h2=1+(16%4)=1 -> i=0: pos 1 (ocupado); i=1: (1+1)%5=2 -> pos 2 recebe 16 (ch[2]=16).",
            "Depois st[1]=2 (REMOVIDO). Busca por 16: testa pos 1 (REMOVIDO, continua), pos 2 (st[2]==1 && ch[2]==16) -> achou=2. Imprime '11 2'."
        ],
        "optionExplanations": [
            "Incorreta: a busca por 16 atravessa st[1]==2 (REMOVIDO) e encontra 16 em pos 2 (não retorna -1).",
            "Incorreta: quem está em ch[0] é 11, pois h2(11)=4 deu (1+4)%5 = 0.",
            "Incorreta: 6 está em ch[1], não em ch[0].",
            "Incorreta: 16 foi inserido na posição 2, não na posição 1.",
            "Correta: ch[0] == 11 e achou == 2, imprimindo '11 2'."
        ]
    },
]

MCQ_HASHING = MCQ_HASHING_1 + MCQ_HASHING_2

CERTO_ERRADO_HASHING = [
    {
        "id": "ed-hash-ce1",
        "category": "ed-hashing",
        "subtopic": "4.1 Endereçamento Direto",
        "statement": "Em uma tabela de endereçamento direto T[0..|U|-1], a complexidade de espaço no pior caso depende apenas da quantidade n de chaves efetivamente inseridas (Θ(n)), não do tamanho do universo |U|.",
        "answer": False,
        "steps": [
            "Na tabela de endereçamento direto, é necessário alocar uma posição para cada chave possível do universo U.",
            "Logo, o espaço consumido é Θ(|U|), podendo desperdiçar muita memória quando n << |U|."
        ],
        "keyPoint": "Endereçamento direto: tempo O(1) no pior caso, mas espaço Θ(|U|)."
    },
    {
        "id": "ed-hash-ce2",
        "category": "ed-hashing",
        "subtopic": "4.3 Método da Divisão",
        "statement": "No método da divisão h(k) = k mod m, escolher m como uma potência exata de 2 (m = 2^p) costuma ser desaconselhado porque o resultado passa a depender exclusivamente dos p bits menos significativos da chave.",
        "answer": True,
        "steps": [
            "Em aritmética binária, k mod 2^p é equivalente a uma máscara bit-a-bit com os p bits inferiores de k.",
            "Chaves que compartilham o mesmo sufixo binário colidirão sistematicamente, motivando a escolha de m primo distante de potências de 2."
        ],
        "keyPoint": "Evite m = 2^p no método da divisão; prefira primos longe de potências de 2."
    },
    {
        "id": "ed-hash-ce3",
        "category": "ed-hashing",
        "subtopic": "4.5 Hash de Strings",
        "statement": "A função hash de string baseada apenas na soma dos códigos ASCII módulo m atribui necessariamente o mesmo índice para todos os anagramas de uma mesma palavra (como 'AMOR', 'ROMA' e 'MORA').",
        "answer": True,
        "steps": [
            "A adição inteira é comutativa: a + b + c + d == d + c + b + a.",
            "Para distinguir anagramas, utiliza-se o método polinomial de Horner (h = (h * B + s[i]) % m), sensível à posição de cada caractere."
        ],
        "keyPoint": "Soma simples de ASCII não distingue ordem; Horner pondera cada posição."
    },
    {
        "id": "ed-hash-ce4",
        "category": "ed-hashing",
        "subtopic": "4.6-4.7 Encadeamento Separado",
        "statement": "Em uma tabela hash com encadeamento separado, o fator de carga α = n/m nunca pode ser maior que 1, pois cada slot comporta no máximo um único elemento.",
        "answer": False,
        "steps": [
            "No encadeamento separado, cada slot T[i] aponta para uma lista encadeada que pode conter 0, 1 ou vários nós.",
            "Portanto α > 1 é perfeitamente possível (embora aumente o tamanho médio das listas); a restrição α <= 1 vale apenas para endereçamento aberto."
        ],
        "keyPoint": "α <= 1 é limite do endereçamento aberto; no encadeamento separado α pode superar 1."
    },
    {
        "id": "ed-hash-ce5",
        "category": "ed-hashing",
        "subtopic": "4.7 Análise SUHA",
        "statement": "Sob a Hipótese de Hashing Uniforme Simples (SUHA), se o número de slots m for mantido proporcional ao número de chaves n (α = O(1)), a busca esperada em encadeamento separado é Θ(1), mas o pior caso teórico continua sendo Θ(n).",
        "answer": True,
        "steps": [
            "Sob SUHA, o tempo esperado é Θ(1 + α); se α = O(1), o custo esperado cai para Θ(1).",
            "Contudo, no pior caso absoluto (todas as n chaves mapeadas no mesmo bucket), percorrer a lista custa Θ(n)."
        ],
        "keyPoint": "Tabela hash padrão tem O(1) esperado com α = O(1), e Θ(n) no pior caso."
    },
    {
        "id": "ed-hash-ce6",
        "category": "ed-hashing",
        "subtopic": "4.8-4.9 Sondagens Linear e Quadrática",
        "statement": "A sondagem quadrática elimina o agrupamento primário da sondagem linear e também elimina completamente o agrupamento secundário entre chaves que possuem o mesmo hash inicial h'(k).",
        "answer": False,
        "steps": [
            "A sondagem quadrática elimina o agrupamento primário porque dá saltos +i^2 crescentes.",
            "Porém, duas chaves com h'(k1) == h'(k2) seguem exatamente a mesma sequência de sondagem, caracterizando o agrupamento secundário."
        ],
        "keyPoint": "Quadrática elimina agrupamento primário, mas mantém o agrupamento secundário."
    },
    {
        "id": "ed-hash-ce7",
        "category": "ed-hashing",
        "subtopic": "4.10 Duplo Hashing",
        "statement": "No duplo hashing h(k, i) = (h1(k) + i * h2(k)) mod m, a função auxiliar h2(k) nunca deve retornar 0 e deve ser relativamente prima com m para garantir que a sondagem possa visitar toda a tabela.",
        "answer": True,
        "steps": [
            "Se h2(k) == 0, o índice calculado permanece congelado em h1(k) para qualquer i.",
            "Se mdc(h2(k), m) == 1, os múltiplos i * h2(k) mod m percorrem todos os m resíduos de 0 a m-1."
        ],
        "keyPoint": "Duplo hashing exige h2(k) != 0 e mdc(h2(k), m) == 1."
    },
    {
        "id": "ed-hash-ce8",
        "category": "ed-hashing",
        "subtopic": "4.11 Tombstones",
        "statement": "Ao remover uma chave em endereçamento aberto marcando o slot como REMOVIDO (tombstone), uma operação subsequente de busca deve interromper imediatamente ao encontrar REMOVIDO, retornando 'chave não encontrada'.",
        "answer": False,
        "steps": [
            "O estado REMOVIDO serve exatamente para sinalizar que ali havia um elemento que pode ter empurrado chaves posteriores na sondagem.",
            "Logo, a busca DEVE continuar sondando ao encontrar REMOVIDO e só pode parar (concluindo ausência) ao encontrar VAZIO ou completar m tentativas."
        ],
        "keyPoint": "Na busca em endereçamento aberto: REMOVIDO continua; apenas VAZIO interrompe."
    },
    {
        "id": "ed-hash-ce9",
        "category": "ed-hashing",
        "subtopic": "4.12 Rehash Dinâmico",
        "statement": "Ao dobrar a capacidade da tabela hash de m para m' em um rehash, não basta expandir o bloco com realloc mantendo os elementos em suas posições originais; é obrigatório recalcular os índices de todas as chaves ativas usando a nova função hash com m'.",
        "answer": True,
        "steps": [
            "Como k mod m != k mod m' para a maioria das chaves, manter elementos nos índices antigos faria as buscas futuras (que usam % m') falharem.",
            "O rehash aloca a nova tabela limpa, reinsere apenas os registros OCUPADO com h'(k) e descarta os tombstones REMOVIDO."
        ],
        "keyPoint": "Rehash recalcula h(k) para o novo m' e limpa tombstones; nunca é um simples realloc."
    },
    {
        "id": "ed-hash-ce10",
        "category": "ed-hashing",
        "subtopic": "4.13-4.14 Hashing Perfeito e Buckets em Disco",
        "statement": "O hashing perfeito (esquema FKS de dois níveis) é indicado principalmente para conjuntos dinâmicos de chaves com milhares de inserções e remoções por segundo, sem nunca precisar reconstruir as tabelas secundárias.",
        "answer": False,
        "steps": [
            "O hashing perfeito FKS é projetado para conjuntos ESTÁTICOS de chaves (conhecidos previamente), garantindo busca O(1) no pior caso sem colisões.",
            "Se novas chaves forem inseridas dinamicamente em um bucket de nível 2, o tamanho m_j = n_j^2 e a função h_j livre de colisões podem ser invalidados, exigindo reconstrução."
        ],
        "keyPoint": "Hashing perfeito FKS é estático; para arquivos dinâmicos em disco usam-se buckets, hashing extensível ou linear."
    },
]

CLASSICAL_HASHING = [
    {
        "id": "ed-hash-cl1",
        "module": "ed-hashing",
        "source": "Clássico de Entrevistas & Estruturas de Dados (Two Sum via Hash)",
        "title": "Problema Two Sum em O(n) esperado usando Tabela Hash em C",
        "problem": (
            "Dado um vetor de n inteiros e um alvo S, determine os índices (ou valores) de dois elementos distintos do vetor cuja soma seja exatamente S. "
            "A solução por força bruta com dois laços aninhados custa O(n^2). Implemente em C uma solução em tempo O(n) esperado utilizando Tabela Hash com endereçamento aberto."
        ),
        "idea": (
            "Percorra o vetor uma única vez. Para cada elemento x = v[i], calcule o complemento comp = S - x. "
            "Busque comp na tabela hash: se já estiver lá, encontramos o par (comp, x) em O(1) esperado! "
            "Caso contrário, insira (chave = x, valor = i) na tabela hash com sondagem linear e hashing seguro para inteiros negativos ((k % m + m) % m)."
        ),
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef enum { VAZIO, OCUPADO } Estado;

typedef struct {
    int chave;
    int indice;
    Estado st;
} Slot;

int hash_norm(int k, int m) {
    int r = k % m;
    return r < 0 ? r + m : r;
}

int buscar_comp(const Slot *T, int m, int chave, int *out_idx) {
    int h0 = hash_norm(chave, m);
    for (int i = 0; i < m; i++) {
        int pos = (h0 + i) % m;
        if (T[pos].st == VAZIO) return 0;
        if (T[pos].st == OCUPADO && T[pos].chave == chave) {
            *out_idx = T[pos].indice;
            return 1;
        }
    }
    return 0;
}

void inserir_slot(Slot *T, int m, int chave, int idx) {
    int h0 = hash_norm(chave, m);
    for (int i = 0; i < m; i++) {
        int pos = (h0 + i) % m;
        if (T[pos].st == VAZIO || T[pos].chave == chave) {
            T[pos].chave = chave;
            T[pos].indice = idx;
            T[pos].st = OCUPADO;
            return;
        }
    }
}

int main(void) {
    int v[5] = {11, -3, 7, 15, 2};
    int n = 5, S = 12;
    int m = 13; /* Primo com folga para alpha < 0.5 */

    Slot *T = (Slot *)malloc((size_t)m * sizeof(Slot));
    if (!T) return 1;
    for (int i = 0; i < m; i++) T[i].st = VAZIO;

    for (int i = 0; i < n; i++) {
        int comp = S - v[i];
        int j = -1;
        if (buscar_comp(T, m, comp, &j)) {
            printf("Par encontrado: indices (%d, %d) -> %d + %d = %d\\n",
                   j, i, v[j], v[i], S);
            break;
        }
        inserir_slot(T, m, v[i], i);
    }

    free(T);
    return 0;
}""",
        "trace": (
            "Vetor v = [11, -3, 7, 15, 2], S = 12, m = 13:\n"
            "• i=0 (v[0]=11): comp = 12 - 11 = 1. Busca(1) falha. Insere (11 -> idx 0) em 11 % 13 = 11.\n"
            "• i=1 (v[1]=-3): comp = 12 - (-3) = 15. Busca(15) falha. Insere (-3 -> idx 1) em ((-3 % 13) + 13) % 13 = 10.\n"
            "• i=2 (v[2]=7): comp = 12 - 7 = 5. Busca(5) falha. Insere (7 -> idx 2) em 7 % 13 = 7.\n"
            "• i=3 (v[3]=15): comp = 12 - 15 = -3. Busca(-3) vai para pos 10 e ENCONTRA (-3, idx 1)!\n"
            "• Saída: 'Par encontrado: indices (1, 3) -> -3 + 15 = 12' em apenas 4 iterações O(n)."
        )
    },
    {
        "id": "ed-hash-cl2",
        "module": "ed-hashing",
        "source": "Clássico de Ziviani Cap. 5 / Drozdek Cap. 10 (Índice de Frequência de Palavras)",
        "title": "Contador de frequência de strings com Horner, Encadeamento Separado e Rehash",
        "problem": (
            "Implemente em C uma tabela hash de strings para contar quantas vezes cada palavra aparece em um texto, "
            "usando função hash polinomial de Horner (sem colisão sistemática de anagramas) e encadeamento separado dinâmico "
            "com rehash quando o fator de carga α ultrapassar 1,0, liberando toda a memória ao final."
        ),
        "idea": (
            "Cada nó da lista encadeada guarda uma cópia dinâmica da palavra (ou buffer fixo), um contador freq e ponteiro prox. "
            "O hash de Horner usa base B = 31 e cast (unsigned char)s[i]. Quando (double)n / m > 1.0, alocamos m' = proximo_primo(2 * m) "
            "e movemos os próprios nós existentes (sem precisar dar malloc/free em cada nó!) religando-os na cabeça dos novos buckets."
        ),
        "code": """#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct NoStr {
    char chave[32];
    int freq;
    struct NoStr *prox;
} NoStr;

typedef struct {
    NoStr **buckets;
    int m;
    int n;
} DicPalavras;

int eh_primo_str(int x) {
    if (x < 2) return 0;
    for (int d = 2; d * d <= x; d++) {
        if (x % d == 0) return 0;
    }
    return 1;
}

int prox_primo_str(int x) {
    while (!eh_primo_str(x)) x++;
    return x;
}

int hash_horner_str(const char *s, int m) {
    unsigned long long h = 0;
    for (int i = 0; s[i] != '\\0'; i++) {
        h = (h * 31ULL + (unsigned char)s[i]) % (unsigned long long)m;
    }
    return (int)h;
}

DicPalavras *criar_dic(int m_init) {
    DicPalavras *d = (DicPalavras *)malloc(sizeof(DicPalavras));
    if (!d) return NULL;
    d->m = prox_primo_str(m_init);
    d->n = 0;
    d->buckets = (NoStr **)calloc((size_t)d->m, sizeof(NoStr *));
    if (!d->buckets) { free(d); return NULL; }
    return d;
}

void rehash_dic(DicPalavras *d) {
    int m_old = d->m;
    NoStr **old_b = d->buckets;
    int m_new = prox_primo_str(m_old * 2);
    NoStr **new_b = (NoStr **)calloc((size_t)m_new, sizeof(NoStr *));
    if (!new_b) return;

    for (int i = 0; i < m_old; i++) {
        NoStr *cur = old_b[i];
        while (cur != NULL) {
            NoStr *seg = cur->prox;
            int idx = hash_horner_str(cur->chave, m_new);
            cur->prox = new_b[idx];
            new_b[idx] = cur;
            cur = seg;
        }
    }
    free(old_b);
    d->buckets = new_b;
    d->m = m_new;
}

void contar_palavra(DicPalavras *d, const char *pal) {
    int idx = hash_horner_str(pal, d->m);
    NoStr *cur = d->buckets[idx];
    while (cur != NULL) {
        if (strcmp(cur->chave, pal) == 0) {
            cur->freq++;
            return;
        }
        cur = cur->prox;
    }
    if ((double)(d->n + 1) / d->m > 1.0) {
        rehash_dic(d);
        idx = hash_horner_str(pal, d->m);
    }
    NoStr *novo = (NoStr *)malloc(sizeof(NoStr));
    if (!novo) return;
    strncpy(novo->chave, pal, 31);
    novo->chave[31] = '\\0';
    novo->freq = 1;
    novo->prox = d->buckets[idx];
    d->buckets[idx] = novo;
    d->n++;
}

void liberar_dic(DicPalavras *d) {
    if (!d) return;
    for (int i = 0; i < d->m; i++) {
        NoStr *cur = d->buckets[i];
        while (cur != NULL) {
            NoStr *seg = cur->prox;
            free(cur);
            cur = seg;
        }
    }
    free(d->buckets);
    free(d);
}

int main(void) {
    DicPalavras *d = criar_dic(3);
    const char *palavras[5] = {"amor", "roma", "amor", "hash", "mora"};
    for (int i = 0; i < 5; i++) contar_palavra(d, palavras[i]);

    for (int i = 0; i < d->m; i++) {
        NoStr *cur = d->buckets[i];
        while (cur != NULL) {
            printf("bucket[%d] %s -> %d\\n", i, cur->chave, cur->freq);
            cur = cur->prox;
        }
    }
    liberar_dic(d);
    return 0;
}""",
        "trace": (
            "Inserindo ['amor', 'roma', 'amor', 'hash', 'mora'] com m inicial = 3:\n"
            "• 'amor' (freq=1, n=1), 'roma' (Horner difere de 'amor', freq=1, n=2), 'amor' (encontrada: freq=2, n=2).\n"
            "• 'hash': (n+1)/3 = 3/3 = 1.0 (entra, n=3). 'mora': (3+1)/3 > 1.0 -> dispara rehash_dic para m_new = 7!\n"
            "• Os nós existentes ('amor', 'roma', 'hash') são apenas religados nos novos buckets mod 7 (zero realloc de nós!).\n"
            "• Ao final, liberar_dic percorre todos os 7 buckets dando free() em cada nó antes de liberar d->buckets e d."
        )
    },
]

SIMULADO_HASHING = {
    "id": "ed-sim-4",
    "title": "Simulado Oficial ED 04 — Tabelas Hash e Colisões",
    "subtitle": "Frente ED II: endereçamento direto, divisão/multiplicação/Horner, encadeamento separado, sondagens linear/quadrática/duplo hashing, tombstones, rehash e C.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "ed-s4-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Endereçamento direto vs. Tabela Hash",
            "prompt": "<p>Sobre tabelas de endereçamento direto em comparação com tabelas hash, assinale a alternativa <strong>CORRETA</strong>:</p>",
            "code": "",
            "options": [
                "Endereçamento direto tem espaço Θ(n) e busca O(log n).",
                "Endereçamento direto oferece busca O(1) no pior caso, mas exige espaço Θ(|U|), tornando-se inviável quando n << |U|.",
                "Tabelas hash sempre oferecem busca O(1) determinística no pior caso, mesmo com função fixa e chaves dinâmicas.",
                "No endereçamento direto ocorrem colisões sempre que α > 0,5.",
                "Funções hash reduzem o tempo de pior caso de O(n) para O(1) sem nenhum custo de colisão."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: endereçamento direto tem busca O(1) no pior caso e espaço Θ(|U|).",
                "Correta! Quando |U| é muito maior que o número real de chaves n, o desperdício de memória de Θ(|U|) motiva o uso de tabelas hash.",
                "Incorreta: tabelas hash dinâmicas comuns têm caso esperado O(1) (com α = O(1)), mas pior caso Θ(n).",
                "Incorreta: no endereçamento direto cada chave do universo tem sua própria célula T[k], logo não há colisões.",
                "Incorreta: colisões são inevitáveis pelo Princípio da Casa dos Pombos quando |U| > m."
            ]
        },
        {
            "id": "ed-s4-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Método da divisão e escolha de m",
            "prompt": "<p>Na função hash pelo método da divisão <code>h(k) = k mod m</code>, qual escolha de <code>m</code> é considerada a <strong>melhor prática</strong> segundo Cormen (Cap. 11)?</p>",
            "code": "",
            "options": [
                "Uma potência exata de 2 (ex.: m = 1024) para usar apenas os bits inferiores.",
                "Uma potência exata de 10 (ex.: m = 1000) para facilitar leitura decimal.",
                "Um número primo que não seja muito próximo de uma potência exata de 2.",
                "Sempre um número par múltiplo de 4.",
                "O maior fator comum de todas as chaves possíveis."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: m = 2^p analisa apenas os p bits menos significativos de k.",
                "Incorreta: m = 10^p concentra colisões em chaves com mesmos dígitos finais.",
                "Correta! Um primo distante de potências de 2 reduz drasticamente padrões de colisão.",
                "Incorreta: m par preserva a paridade da chave (chaves pares só caem em slots pares).",
                "Incorreta: isso faria todas as chaves colidirem no índice 0."
            ]
        },
        {
            "id": "ed-s4-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Método da multiplicação com constante de Knuth",
            "prompt": "<p>Aplicando <code>h(k) = floor(m * ((k * A) mod 1))</code> com <code>m = 8</code>, <code>A = 0,618</code> e <code>k = 10</code>, qual índice é obtido?</p>",
            "code": "",
            "options": [
                "0",
                "1",
                "2",
                "4",
                "6"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: 10 * 0,618 = 6,18 -> frac = 0,18 -> 8 * 0,18 = 1,44.",
                "Correta! floor(8 * 0,18) = floor(1,44) = 1.",
                "Incorreta: 1,44 truncado para baixo vale 1, não 2.",
                "Incorreta: exigiria parte fracionária >= 0,5.",
                "Incorreta: 6 é a parte inteira descartada de 6,18, não o resultado do índice."
            ]
        },
        {
            "id": "ed-s4-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Hash de strings: Soma vs. Horner",
            "prompt": "<p>Considerando <code>'R'=82, 'O'=79, 'M'=77, 'A'=65</code> e <code>m = 13</code>, por que o hash polinomial de Horner (<code>h = (h * 31 + s[i]) % 13</code>) supera a soma simples <code>sum(s[i]) % 13</code> para indexar <code>\"ROMA\"</code> e <code>\"AMOR\"</code>?</p>",
            "code": "",
            "options": [
                "Porque a soma simples gera índice negativo para letras maiúsculas.",
                "Porque a soma simples sempre produz o mesmo resto para anagramas (ambas somam 303), enquanto Horner atribui pesos diferentes conforme a posição de cada letra.",
                "Porque Horner executa em O(1) independentemente do tamanho da string.",
                "Porque Horner garante zero colisões entre quaisquer strings do alfabeto.",
                "Porque a soma simples não pode ser implementada com laço for em C."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: letras maiúsculas ASCII estão em 65..90 (positivas).",
                "Correta! A soma é comutativa e colide todo anagrama; Horner pondera cada posição por potências da base 31.",
                "Incorreta: ambos os métodos levam tempo O(L) proporcional ao comprimento L da string.",
                "Incorreta: strings distintas ainda podem colidir módulo m, apenas evita colisão sistemática de anagramas.",
                "Incorreta: ambos usam um laço for simples."
            ]
        },
        {
            "id": "ed-s4-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Análise SUHA no encadeamento separado",
            "prompt": "<p>Em uma tabela com encadeamento separado de tamanho <code>m = 200</code> e <code>n = 800</code> elementos sob SUHA, qual é o fator de carga <code>α</code> e o custo esperado de uma busca <strong>sem sucesso</strong>?</p>",
            "code": "",
            "options": [
                "α = 0,25; custo esperado Θ(1,25).",
                "α = 4,0; custo esperado de 1 + α = 5 exames.",
                "α = 4,0; custo esperado de 800 exames.",
                "Impossível ter n = 800 em m = 200 sem endereçamento aberto.",
                "α = 200; custo esperado O(log 800)."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: α = n/m = 800/200 = 4,0 (não 0,25).",
                "Correta! Sob SUHA, cada lista tem tamanho médio α = 4, e uma busca sem sucesso percorre a lista inteira: 1 + α = 5.",
                "Incorreta: 800 é o pior caso absoluto (sem SUHA), não o esperado.",
                "Incorreta: é justamente o encadeamento separado que permite n > m (α > 1).",
                "Incorreta: α = 4,0 e listas encadeadas são lineares, não logarítmicas."
            ]
        },
        {
            "id": "ed-s4-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Sondagem linear e agrupamento primário",
            "prompt": "<p>Qual alternativa descreve corretamente uma limitação da <strong>sondagem linear</strong> frente à sondagem quadrática e ao duplo hashing?</p>",
            "code": "",
            "options": [
                "A sondagem linear não consegue visitar todos os slots quando m é primo.",
                "A sondagem linear consome mais memória por exigir ponteiros em cada slot.",
                "A sondagem linear só funciona para chaves negativas.",
                "A sondagem linear sofre de agrupamento primário: corridas contíguas de posições ocupadas crescem rapidamente, aumentando a média de sondagens.",
                "A sondagem linear sofre exclusivamente de agrupamento secundário."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: a sondagem linear sempre visita todos os m slots (passo +1 é coprimo com qualquer m).",
                "Incorreta: assim como quadrática e duplo hashing, usa apenas o próprio vetor sem ponteiros extras.",
                "Incorreta: funciona para qualquer tipo de chave após o hash inicial.",
                "Correta! Blocos contínuos atraem novas colisões nas bordas e crescem (agrupamento primário).",
                "Incorreta: o agrupamento secundário é típico da sondagem quadrática."
            ]
        },
        {
            "id": "ed-s4-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Condições de cobertura na sondagem quadrática",
            "prompt": "<p>Sobre a sondagem quadrática <code>h(k, i) = (h'(k) + i^2) mod m</code>, é <strong>CORRETO</strong> afirmar que:</p>",
            "code": "",
            "options": [
                "Sempre encontra uma vaga livre mesmo quando α = 0,95 e m = 10.",
                "Elimina tanto o agrupamento primário quanto o agrupamento secundário.",
                "Garante encontrar posição livre se m for primo e α < 0,5, mas ainda apresenta agrupamento secundário.",
                "Não depende de h'(k) na primeira tentativa i = 0.",
                "Exige que o passo i^2 seja sempre igual a 0."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: com m composto (10) e α alto, i^2 mod 10 deixa quase metade dos slots inalcançáveis.",
                "Incorreta: chaves com o mesmo h'(k) seguem a mesma sequência (agrupamento secundário).",
                "Correta! Teorema clássico da sondagem quadrática: m primo e α < 0,5 garantem inserção nas primeiras (m+1)/2 sondagens.",
                "Incorreta: para i = 0, (h'(k) + 0) mod m = h'(k).",
                "Incorreta: se o passo fosse 0, não sairia do lugar."
            ]
        },
        {
            "id": "ed-s4-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Remoção e Tombstones em endereçamento aberto",
            "prompt": "<p>Em uma tabela com sondagem linear e três estados (<code>VAZIO</code>, <code>OCUPADO</code>, <code>REMOVIDO</code>), o que deve acontecer durante uma <strong>BUSCA</strong> ao encontrar um slot marcado como <code>REMOVIDO</code>?</p>",
            "code": "",
            "options": [
                "Interromper a busca imediatamente e retornar 'não encontrado'.",
                "Disparar automaticamente o rehash da tabela.",
                "Apagar a chave anterior do vetor e reiniciar a busca do índice 0.",
                "Ignorar o conteúdo do slot e continuar avançando na sequência de sondagem até achar a chave, achar VAZIO ou esgotar m tentativas.",
                "Converter o slot de volta para OCUPADO com valor -1."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: parar em REMOVIDO quebraria a busca de chaves que colidiram anteriormente naquele slot.",
                "Incorreta: buscas são operações somente leitura e não disparam rehash por si sós.",
                "Incorreta: reiniciar do índice 0 não faz parte da sequência de sondagem h(k, i).",
                "Correta! REMOVIDO mantém a cadeia de sondagem intacta para buscas futuras.",
                "Incorreta: converter para OCUPADO corromperia os dados e o fator de carga."
            ]
        },
        {
            "id": "ed-s4-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Rehash dinâmico e limiar de ocupação",
            "prompt": "<p>Por que uma tabela hash com endereçamento aberto costuma disparar o <strong>rehash</strong> ao atingir <code>α ≈ 0,7</code> (ou contar <code>OCUPADO + REMOVIDO</code>) e o que esse procedimento deve fazer?</p>",
            "code": "",
            "options": [
                "Porque acima de 0,7 o custo de sondagens cresce drasticamente; o rehash aloca um novo vetor primo m' >= 2m e reinsere todas as chaves OCUPADO recalculando h'(k), descartando os REMOVIDO.",
                "Porque acima de 0,7 o operador % gera erro de divisão por zero em C.",
                "Porque basta chamar realloc no vetor mantendo todas as chaves exatamente nos mesmos índices.",
                "Porque o rehash converte todos os slots VAZIO em REMOVIDO.",
                "Porque em endereçamento aberto cada rehash reduz o tamanho m pela metade."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Descreve exatamente o motivo de desempenho e o procedimento completo de rehash + limpeza de tombstones.",
                "Incorreta: m continua positivo, não há divisão por zero.",
                "Incorreta: mudar m muda k % m, portanto manter os índices antigos torna as chaves inencontráveis.",
                "Incorreta: a nova tabela inicia inteiramente VAZIO e recebe apenas os OCUPADO.",
                "Incorreta: o rehash por crescimento expande (geralmente dobra para o próximo primo), não reduz."
            ]
        },
        {
            "id": "ed-s4-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Hashing Perfeito e Hashing em Disco",
            "prompt": "<p>Assinale a alternativa que associa <strong>CORRETAMENTE</strong> a técnica avançada de hashing à sua finalidade principal:</p>",
            "code": "",
            "options": [
                "Hashing Perfeito (FKS): indicado para discos rígidos com inserções contínuas em tempo real.",
                "Hashing em Disco com Buckets: agrupa múltiplos registros por bloco/página para absorver colisões sem I/Os extras.",
                "Hashing Extensível: exige reescrever 100% do arquivo a cada inserção em bucket cheio.",
                "Hashing Universal: usa sempre m = 2 e h(k) = k % 2.",
                "Sondagem Linear em disco: evita I/O usando listas encadeadas por nó espalhadas pelo HD."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: Hashing Perfeito FKS é para conjuntos estáticos em RAM (busca O(1) pior caso).",
                "Correta! Como cada acesso a disco lê um bloco inteiro, guardar b registros por bucket reduz drasticamente I/Os por colisão.",
                "Incorreta: o Hashing Extensível divide apenas o bucket que estourou usando diretório de bits.",
                "Incorreta: hashing universal sorteia função de uma família parametrizada (ex.: ((a*k + b) mod p) mod m).",
                "Incorreta: listas encadeadas espalhadas no disco causam múltiplos I/Os aleatórios."
            ]
        },
        {
            "id": "ed-s4-q11",
            "part": 2,
            "type": "trace",
            "points": 1.0,
            "title": "Teste de mesa: Duplo Hashing em C",
            "prompt": "<p>Execute o teste de mesa do programa em C abaixo (duplo hashing em tabela de tamanho <code>7</code>) e informe a saída exata e a justificativa da posição de cada chave.</p>",
            "code": (
                "#include <stdio.h>\n\n"
                "int main(void) {\n"
                "    int tab[7] = {-1, -1, -1, -1, -1, -1, -1};\n"
                "    int keys[4] = {10, 17, 24, 3};\n"
                "    int i, j, pos;\n\n"
                "    for (i = 0; i < 4; i++) {\n"
                "        int k = keys[i];\n"
                "        int h1 = k % 7;\n"
                "        int h2 = 1 + (k % 5);\n"
                "        for (j = 0; j < 7; j++) {\n"
                "            pos = (h1 + j * h2) % 7;\n"
                "            if (tab[pos] == -1) {\n"
                "                tab[pos] = k;\n"
                "                break;\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "    printf(\"%d %d %d\\n\", tab[3], tab[6], tab[0]);\n"
                "    return 0;\n"
                "}"
            ),
            "partAPrompt": "Parte A (0,6 pt): Qual é a saída exata impressa por printf (apenas os 3 inteiros separados por espaço)?",
            "partAPoints": 0.6,
            "expectedOutput": "10 17 3\n",
            "partBPrompt": "Parte B (0,4 pt): Explique em qual tentativa j e índice cada uma das chaves {10, 17, 24, 3} é inserida usando h1(k) = k % 7 e h2(k) = 1 + (k % 5).",
            "partBPoints": 0.4,
            "partBKeywords": ["10", "17", "24", "3", "h1", "h2", "colis"],
            "partBModel": "Todas as quatro chaves têm h1 = 3. Para k=10: h2=1, j=0 -> tab[3]=10. Para k=17: h2=3, j=0 colide em 3, j=1 -> (3+3)%7=6 -> tab[6]=17. Para k=24: h2=5, j=0 colide em 3, j=1 -> (3+5)%7=1 -> tab[1]=24. Para k=3: h2=4, j=0 colide em 3, j=1 -> (3+4)%7=0 -> tab[0]=3. Logo tab[3]=10, tab[6]=17, tab[0]=3.",
            "traceSteps": [
                "k=10: h1=3, h2=1 -> j=0 coloca 10 em tab[3].",
                "k=17: h1=3, h2=3 -> j=0 colide em 3; j=1 coloca 17 em (3+3)%7 = tab[6].",
                "k=24: h1=3, h2=5 -> j=0 colide em 3; j=1 coloca 24 em (3+5)%7 = tab[1].",
                "k=3: h1=3, h2=4 -> j=0 colide em 3; j=1 coloca 3 em (3+4)%7 = tab[0].",
                "printf imprime tab[3], tab[6], tab[0] -> '10 17 3'."
            ]
        },
        {
            "id": "ed-s4-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: Busca, Remoção com Tombstone e Hash Negativo",
            "prompt": "<p>O código em C abaixo implementa busca e remoção em endereçamento aberto (sondagem linear), mas possui <strong>4 bugs graves</strong>. Identifique as linhas defeituosas e descreva cada correção.</p>",
            "numberedCode": [
                "#include <stdio.h>",
                "#define M 7",
                "#define VAZIO -1",
                "#define REMOVIDO -2",
                "",
                "int hash(int k) {",
                "    return k % M;",
                "}",
                "",
                "int buscar(int tab[], int k) {",
                "    int h0 = hash(k);",
                "    for (int i = 0; i < M; i++) {",
                "        int pos = h0 + i;",
                "        if (tab[pos] == VAZIO || tab[pos] == REMOVIDO) {",
                "            return -1;",
                "        }",
                "        if (tab[pos] == k) {",
                "            return pos;",
                "        }",
                "    }",
                "    return -1;",
                "}",
                "",
                "void remover(int tab[], int k) {",
                "    int pos = buscar(tab, k);",
                "    if (pos != -1) {",
                "        tab[pos] = VAZIO;",
                "    }",
                "}"
            ],
            "bugs": [
                {
                    "line": 7,
                    "explanation": "k % M em C pode retornar valor negativo se k < 0 (ex.: -5 % 7 == -5), gerando índice inválido. Corrigir para ((k % M) + M) % M.",
                    "fix": "int r = k % M; if (r < 0) r += M; return r;",
                    "keywords": ["negativo", "% m", "((k", "normaliz", "r < 0"]
                },
                {
                    "line": 13,
                    "explanation": "Falta o módulo circular % M em h0 + i, causando acesso fora dos limites do vetor quando h0 + i >= M. Corrigir para (h0 + i) % M.",
                    "fix": "int pos = (h0 + i) % M;",
                    "keywords": ["% m", "circular", "modulo", "h0 + i", "limite"]
                },
                {
                    "line": 14,
                    "explanation": "A busca para ao encontrar REMOVIDO, impedindo encontrar chaves inseridas posteriormente após esse slot. Corrigir para testar apenas tab[pos] == VAZIO.",
                    "fix": "if (tab[pos] == VAZIO) {",
                    "keywords": ["removido", "tombstone", "vazio", "continua"]
                },
                {
                    "line": 27,
                    "explanation": "A remoção atribui VAZIO em vez de REMOVIDO, quebrando a cadeia de sondagem das chaves posteriores. Corrigir para tab[pos] = REMOVIDO;.",
                    "fix": "tab[pos] = REMOVIDO;",
                    "keywords": ["removido", "tombstone", "tab[pos] = removido"]
                }
            ]
        },
        {
            "id": "ed-s4-q13",
            "part": 2,
            "type": "step_code",
            "points": 1.0,
            "title": "Implementação Guiada: Sondagem Linear e Contagem de Colisões",
            "prompt": "<p>Responda à Parte A e implemente na Parte B uma tabela hash em C de tamanho fixo <code>7</code> com sondagem linear e normalização de chaves negativas.</p>",
            "partAPrompt": "Parte A (0,4 pt): Por que a normalização ((k % 7) + 7) % 7 é necessária para chaves negativas em C, e qual fenômeno faz blocos contíguos crescerem na sondagem linear?",
            "partAPoints": 0.4,
            "partAKeywords": ["negativo", "indice", "agrupamento", "primario", "bloco", "modulo"],
            "partAModel": "Em C, o operador % preserva o sinal do dividendo (ex.: -4 % 7 == -4), então somar 7 e aplicar % 7 garante índice válido em [0, 6]. Já o crescimento de blocos contíguos na sondagem linear é o agrupamento primário (primary clustering).",
            "partBPrompt": "Parte B (0,6 pt): Leia n (1 <= n <= 7) e depois n chaves inteiras (podendo ser negativas). Insira-as em uma tabela de tamanho 7 usando sondagem linear h(k, i) = (h0 + i) % 7 (com h0 = ((k % 7) + 7) % 7). Use um vetor auxiliar st[7] (0=vazio, 1=ocupado). Se k já estiver na tabela, ignore sem duplicar; caso um slot esteja ocupado por outra chave, incremente o contador de colisões. Imprima os 7 slots separados por espaço ('_' quando vazio) e na linha seguinte 'Colisoes: <total>'.",
            "partBPoints": 0.6,
            "ioExample": "Entrada:\n4\n10 17 24 -4\n\nSaída:\n_ _ _ 10 17 24 -4\nColisoes: 6",
            "starter": (
                "#include <stdio.h>\n\n"
                "int hash_norm(int k) {\n"
                "    int r = k % 7;\n"
                "    if (r < 0) r = r + 7;\n"
                "    return r;\n"
                "}\n\n"
                "int main(void) {\n"
                "    int tab[7] = {0, 0, 0, 0, 0, 0, 0};\n"
                "    int st[7] = {0, 0, 0, 0, 0, 0, 0};\n"
                "    int n, k, i, j, colisoes = 0;\n"
                "    scanf(\"%d\", &n);\n"
                "    // Leia as n chaves, insira com sondagem linear e conte colisoes\n"
                "    return 0;\n"
                "}\n"
            ),
            "tests": [
                {"stdin": "4\n10 17 24 -4\n", "stdout": "_ _ _ 10 17 24 -4\nColisoes: 6\n"},
                {"stdin": "3\n7 14 7\n", "stdout": "7 14 _ _ _ _ _\nColisoes: 1\n"},
                {"stdin": "3\n-1 -8 6\n", "stdout": "-8 6 _ _ _ _ -1\nColisoes: 3\n"}
            ],
            "modelCode": (
                "#include <stdio.h>\n\n"
                "int hash_norm(int k) {\n"
                "    int r = k % 7;\n"
                "    if (r < 0) r = r + 7;\n"
                "    return r;\n"
                "}\n\n"
                "int main(void) {\n"
                "    int tab[7] = {0, 0, 0, 0, 0, 0, 0};\n"
                "    int st[7] = {0, 0, 0, 0, 0, 0, 0};\n"
                "    int n, k, i, j, colisoes = 0;\n"
                "    scanf(\"%d\", &n);\n\n"
                "    for (i = 0; i < n; i++) {\n"
                "        scanf(\"%d\", &k);\n"
                "        int h0 = hash_norm(k);\n"
                "        for (j = 0; j < 7; j++) {\n"
                "            int pos = (h0 + j) % 7;\n"
                "            if (st[pos] == 0) {\n"
                "                tab[pos] = k;\n"
                "                st[pos] = 1;\n"
                "                break;\n"
                "            }\n"
                "            if (tab[pos] == k) {\n"
                "                break;\n"
                "            }\n"
                "            colisoes++;\n"
                "        }\n"
                "    }\n\n"
                "    for (i = 0; i < 7; i++) {\n"
                "        if (i > 0) printf(\" \");\n"
                "        if (st[i] == 0) printf(\"_\");\n"
                "        else printf(\"%d\", tab[i]);\n"
                "    }\n"
                "    printf(\"\\nColisoes: %d\\n\", colisoes);\n"
                "    return 0;\n"
                "}\n"
            ),
            "solutionNote": "Usa st[7] separado de tab[7] para permitir chaves negativas como -1 sem conflito com sentinela. Normaliza h0 para [0, 6] e conta cada sondagem ocupada por chave distinta."
        },
        {
            "id": "ed-s4-q14",
            "part": 2,
            "type": "code",
            "points": 2.0,
            "title": "Problema Completo: Tabela Hash com Duplo Hashing e Tombstones",
            "prompt": (
                "<p>Implemente em C uma tabela hash de tamanho fixo <code>M = 11</code> com <strong>duplo hashing</strong> e controle completo de estados (<code>0 = VAZIO</code>, <code>1 = OCUPADO</code>, <code>2 = REMOVIDO</code>):</p>"
                "<ol>"
                "<li>Use <code>h1(k) = ((k % 11) + 11) % 11</code> e <code>h2(k) = 1 + (((k % 9) + 9) % 9)</code>, sondando <code>pos = (h1 + i * h2) % 11</code>.</li>"
                "<li>Leia um inteiro <code>Q</code> e, em seguida, <code>Q</code> pares <code>op k</code>:<ul>"
                "<li><code>op == 1</code>: insira <code>k</code> (evitando duplicatas até encontrar <code>VAZIO</code> e reaproveitando o primeiro <code>REMOVIDO</code> visto na cadeia).</li>"
                "<li><code>op == 2</code>: remova <code>k</code> marcando o slot como <code>REMOVIDO</code> (se existir).</li>"
                "<li><code>op == 3</code>: busque <code>k</code> e imprima <code>ACHADO &lt;pos&gt;</code> se estiver <code>OCUPADO</code>, ou <code>AUSENTE</code> caso contrário.</li>"
                "</ul></li>"
                "<li>Ao término das <code>Q</code> operações, imprima exatamente <code>Ativos: &lt;ativos&gt; | Tombstones: &lt;tomb&gt;</code>.</li>"
                "</ol>"
            ),
            "ioExample": "Entrada:\n6\n1 12\n1 23\n2 12\n3 23\n3 12\n1 34\n\nSaída:\nACHADO 7\nAUSENTE\nAtivos: 2 | Tombstones: 0",
            "starter": (
                "#include <stdio.h>\n\n"
                "int h1(int k) {\n"
                "    int r = k % 11;\n"
                "    if (r < 0) r = r + 11;\n"
                "    return r;\n"
                "}\n\n"
                "int h2(int k) {\n"
                "    int r = k % 9;\n"
                "    if (r < 0) r = r + 9;\n"
                "    return 1 + r;\n"
                "}\n\n"
                "int main(void) {\n"
                "    int ch[11] = {0,0,0,0,0,0,0,0,0,0,0};\n"
                "    int st[11] = {0,0,0,0,0,0,0,0,0,0,0};\n"
                "    int q;\n"
                "    scanf(\"%d\", &q);\n"
                "    // Processe as Q operacoes (1=inserir, 2=remover, 3=buscar)\n"
                "    return 0;\n"
                "}\n"
            ),
            "tests": [
                {
                    "stdin": "6\n1 12\n1 23\n2 12\n3 23\n3 12\n1 34\n",
                    "stdout": "ACHADO 7\nAUSENTE\nAtivos: 2 | Tombstones: 0\n"
                },
                {
                    "stdin": "5\n1 5\n1 16\n2 5\n3 16\n3 5\n",
                    "stdout": "ACHADO 2\nAUSENTE\nAtivos: 1 | Tombstones: 1\n"
                },
                {
                    "stdin": "5\n1 -10\n1 1\n1 -10\n2 1\n3 -10\n",
                    "stdout": "ACHADO 1\nAtivos: 1 | Tombstones: 1\n"
                }
            ],
            "modelCode": (
                "#include <stdio.h>\n\n"
                "int h1(int k) {\n"
                "    int r = k % 11;\n"
                "    if (r < 0) r = r + 11;\n"
                "    return r;\n"
                "}\n\n"
                "int h2(int k) {\n"
                "    int r = k % 9;\n"
                "    if (r < 0) r = r + 9;\n"
                "    return 1 + r;\n"
                "}\n\n"
                "void inserir(int ch[], int st[], int k) {\n"
                "    int b = h1(k);\n"
                "    int s = h2(k);\n"
                "    int rem = -1;\n"
                "    int i;\n"
                "    for (i = 0; i < 11; i++) {\n"
                "        int p = (b + i * s) % 11;\n"
                "        if (st[p] == 1 && ch[p] == k) {\n"
                "            return;\n"
                "        }\n"
                "        if (st[p] == 2 && rem == -1) {\n"
                "            rem = p;\n"
                "        }\n"
                "        if (st[p] == 0) {\n"
                "            int alvo = p;\n"
                "            if (rem != -1) alvo = rem;\n"
                "            ch[alvo] = k;\n"
                "            st[alvo] = 1;\n"
                "            return;\n"
                "        }\n"
                "    }\n"
                "    if (rem != -1) {\n"
                "        ch[rem] = k;\n"
                "        st[rem] = 1;\n"
                "    }\n"
                "}\n\n"
                "int buscar(int ch[], int st[], int k) {\n"
                "    int b = h1(k);\n"
                "    int s = h2(k);\n"
                "    int i;\n"
                "    for (i = 0; i < 11; i++) {\n"
                "        int p = (b + i * s) % 11;\n"
                "        if (st[p] == 0) return -1;\n"
                "        if (st[p] == 1 && ch[p] == k) return p;\n"
                "    }\n"
                "    return -1;\n"
                "}\n\n"
                "void remover(int ch[], int st[], int k) {\n"
                "    int p = buscar(ch, st, k);\n"
                "    if (p != -1) {\n"
                "        st[p] = 2;\n"
                "    }\n"
                "}\n\n"
                "int main(void) {\n"
                "    int ch[11] = {0,0,0,0,0,0,0,0,0,0,0};\n"
                "    int st[11] = {0,0,0,0,0,0,0,0,0,0,0};\n"
                "    int q, i, op, k;\n"
                "    scanf(\"%d\", &q);\n\n"
                "    for (i = 0; i < q; i++) {\n"
                "        scanf(\"%d %d\", &op, &k);\n"
                "        if (op == 1) {\n"
                "            inserir(ch, st, k);\n"
                "        } else if (op == 2) {\n"
                "            remover(ch, st, k);\n"
                "        } else if (op == 3) {\n"
                "            int pos = buscar(ch, st, k);\n"
                "            if (pos != -1) {\n"
                "                printf(\"ACHADO %d\\n\", pos);\n"
                "            } else {\n"
                "                printf(\"AUSENTE\\n\");\n"
                "            }\n"
                "        }\n"
                "    }\n\n"
                "    int ativos = 0, tomb = 0;\n"
                "    for (i = 0; i < 11; i++) {\n"
                "        if (st[i] == 1) ativos++;\n"
                "        if (st[i] == 2) tomb++;\n"
                "    }\n"
                "    printf(\"Ativos: %d | Tombstones: %d\\n\", ativos, tomb);\n"
                "    return 0;\n"
                "}\n"
            ),
            "solutionNote": "Implementa duplo hashing com h2 em [1, 9] (coprimo com 11), evita duplicatas sondando até st[p] == 0 antes de reaproveitar o primeiro tombstone rem, e mantém a busca ativa sobre st[p] == 2."
        }
    ]
}


def build_module() -> dict:
    """Retorna o dicionário completo do módulo 'ed-hashing' conforme schema.json."""
    return {
        "topics": TOPICS_HASHING,
        "mcqs": MCQ_HASHING,
        "certo_errado": CERTO_ERRADO_HASHING,
        "classical": CLASSICAL_HASHING,
        "simulado": SIMULADO_HASHING,
    }
