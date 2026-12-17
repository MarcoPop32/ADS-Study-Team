# -*- coding: utf-8 -*-
"""Módulo 06 — Ordenação, Grafos e Compressão (Frente ED II) para o ADS Study Team."""
from __future__ import annotations

TOPICS_ED6 = [
    {
        "id": "ed-6-1",
        "num": "6.1",
        "title": "Fundamentos de Ordenação: Estabilidade, In-Place e Limite Ω(n log n)",
        "pdfRef": "Ziviani Cap. 4 (4.1, pp. 204-206 & 4.1.6, pp. 253-264); Cormen 3ª ed. Cap. 8 (8.1, pp. 166-168)",
        "summary": "Critérios fundamentais para classificar algoritmos de ordenação interna: estabilidade de chaves iguais, uso de memória auxiliar (in-place) e o limite inferior Ω(n log n) via árvore de decisão.",
        "conceptHtml": (
            "<p><strong>Ordenação interna</strong> ocorre quando todos os registros cabem na memória principal (RAM), permitindo acesso direto por índice em <code>O(1)</code>. "
            "Para escolher o algoritmo adequado em Estrutura de Dados, avaliamos quatro propriedades:</p>"
            "<ul>"
            "<li><strong>Complexidade de Tempo:</strong> número de comparações e movimentações no melhor, médio e pior caso.</li>"
            "<li><strong>Estabilidade:</strong> um algoritmo é <em>estável</em> quando preserva a ordem relativa original de registros com chaves iguais (essencial ao ordenar por múltiplos critérios, como ordenar alunos por nome e depois por turma).</li>"
            "<li><strong>In-Place (no local):</strong> utiliza apenas <code>O(1)</code> ou <code>O(log n)</code> de memória extra (pilha de recursão), sem alocar um vetor auxiliar de tamanho <code>O(n)</code>.</li>"
            "<li><strong>Adaptabilidade:</strong> capacidade de executar mais rápido (ex.: <code>O(n)</code>) quando a entrada já está quase ordenada.</li>"
            "</ul>"
            "<p><strong>Limite Inferior para Ordenação por Comparações:</strong> qualquer algoritmo determinístico baseado exclusivamente em comparações entre chaves pode ser modelado como uma <em>árvore de decisão binária</em> com pelo menos <code>n!</code> folhas (todas as permutações possíveis). "
            "Como uma árvore binária de altura <code>h</code> tem no máximo <code>2^h</code> folhas, vale <code>2^h ≥ n!</code>, donde <code>h ≥ log2(n!) = Ω(n log n)</code> (pela aproximação de Stirling). Logo, nenhum algoritmo baseado apenas em comparações pode bater <code>Ω(n log n)</code> no pior caso.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

typedef struct {
    int nota;
    char nome[20];
    int ordem_chegada;
} Aluno;

int esta_ordenado(const Aluno v[], int n) {
    for (int i = 0; i < n - 1; i++) {
        if (v[i].nota > v[i + 1].nota) return 0;
    }
    return 1;
}

/* Troca estavel preserva quem chegou primeiro em empate de nota */
void ordenar_estavel_exemplo(Aluno v[], int n) {
    for (int i = 1; i < n; i++) {
        Aluno chave = v[i];
        int j = i - 1;
        /* '>' estrito (nao '>=') garante estabilidade */
        while (j >= 0 && v[j].nota > chave.nota) {
            v[j + 1] = v[j];
            j--;
        }
        v[j + 1] = chave;
    }
}

int main(void) {
    Aluno turma[4] = {
        {8, "Ana", 1}, {6, "Bia", 2}, {8, "Caio", 3}, {6, "Duda", 4}
    };
    ordenar_estavel_exemplo(turma, 4);
    for (int i = 0; i < 4; i++) {
        printf("%d-%s(#%d) ", turma[i].nota, turma[i].nome, turma[i].ordem_chegada);
    }
    printf("\\nOrdenado? %s\\n", esta_ordenado(turma, 4) ? "Sim" : "Nao");
    return 0;
}""",
        "logicSteps": [
            "A struct Aluno guarda nota (chave), nome e ordem_chegada para evidenciar a preservação de ordem relativa em empates.",
            "Na condição v[j].nota > chave.nota, o uso de '>' estrito (em vez de '>=') impede que elementos iguais ultrapassem uns aos outros, garantindo estabilidade.",
            "A ordenação ocorre diretamente sobre o vetor turma[] usando apenas uma variável temporária chave, caracterizando algoritmo in-place O(1) de espaço extra.",
            "Pela árvore de decisão, como há n! permutações distintas, a altura mínima h satisfaz 2^h >= n!, provando o piso teórico Ω(n log n) para comparações."
        ],
        "pitfall": (
            "Confundir <strong>algoritmo ótimo</strong> (atinge <code>Θ(n log n)</code>, como Merge Sort e Heapsort) com <strong>algoritmo estável</strong>. "
            "Heapsort e Quicksort clássico são in-place, mas <strong>NÃO são estáveis</strong>; já o Merge Sort é estável, porém requer <code>O(n)</code> de memória auxiliar em vetores."
        ),
        "memoryDiagram": {
            "caption": "Preservação de estabilidade: chaves iguais (6 e 8) mantêm a ordem relativa (#2 antes de #4; #1 antes de #3).",
            "cells": [
                {"idx": 0, "addr": "v[0]", "val": "6 Bia (#2)", "tag": "Antes: #2"},
                {"idx": 1, "addr": "v[1]", "val": "6 Duda (#4)", "tag": "Empate mantido (#2 < #4)"},
                {"idx": 2, "addr": "v[2]", "val": "8 Ana (#1)", "tag": "Antes: #1"},
                {"idx": 3, "addr": "v[3]", "val": "8 Caio (#3)", "tag": "Empate mantido (#1 < #3)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-1",
                "tabLabel": "Estabilidade na Prática",
                "badge": "1D • Estabilidade",
                "title": "Comparação estrita (>) mantendo ordem de chaves iguais",
                "desc": "Observe como (8a, 6a, 8b, 6b) resulta em (6a, 6b, 8a, 8b) sem inverter pares iguais.",
                "kind": "1d",
                "codeLines": [
                    "/* Entrada: [8a, 6a, 8b, 6b] */",
                    "i=1: chave=6a, desloca 8a -> [6a, 8a, 8b, 6b]",
                    "i=2: chave=8b, 8a > 8b falso -> mantem 8b apos 8a",
                    "i=3: chave=6b, desloca 8b e 8a, para em 6a (6a > 6b falso)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"i": "0", "estado": "inicial"},
                        "note": "Vetor inicial com chaves repetidas marcadas por sufixos 'a' e 'b'.",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "8a", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "6a", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "8b", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "6b", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"i": "1", "chave": "6a"},
                        "note": "6a é menor que 8a, então 8a recua e 6a assume v[0].",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "6a", "state": "modified"},
                            {"idx": 1, "label": "v[1]", "val": "8a", "active": True},
                            {"idx": 2, "label": "v[2]", "val": "8b", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "6b", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"i": "2", "chave": "8b"},
                        "note": "Como 8a > 8b é falso, 8b não ultrapassa 8a: estabilidade preservada!",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "6a", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "8a", "active": True},
                            {"idx": 2, "label": "v[2]", "val": "8b", "state": "modified"},
                            {"idx": 3, "label": "v[3]", "val": "6b", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"i": "3", "chave": "6b"},
                        "note": "6b desloca 8b e 8a, mas para logo após 6a. Resultado estável: [6a, 6b, 8a, 8b].",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "6a", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "6b", "state": "modified"},
                            {"idx": 2, "label": "v[2]", "val": "8a", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "8b", "active": False}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-6-2",
        "num": "6.2",
        "title": "Bubble Sort e Selection Sort (O(n²) e Número de Trocas)",
        "pdfRef": "Ziviani Cap. 4 (4.1.1, pp. 207-209); Drozdek 4ª ed. Cap. 9 (9.1, pp. 510-518)",
        "summary": "Métodos elementares O(n²): Bubble Sort troca adjacentes fora de ordem (estável, muitas trocas) enquanto Selection Sort seleciona o mínimo por passada (no máximo n-1 trocas, instável).",
        "conceptHtml": (
            "<p><strong>Selection Sort (Ordenação por Seleção):</strong> a cada posição <code>i</code> de <code>0</code> até <code>n - 2</code>, percorre o subvetor restante <code>[i+1..n-1]</code> para localizar o índice <code>min</code> do menor elemento e realiza uma única troca entre <code>v[i]</code> e <code>v[min]</code>.</p>"
            "<ul>"
            "<li><strong>Comparações:</strong> sempre <code>n(n-1)/2 = Θ(n²)</code>, independentemente de o vetor já estar ordenado ou invertido.</li>"
            "<li><strong>Trocas:</strong> no máximo <code>n - 1 = O(n)</code> movimentações! Excelente quando o registro é muito grande e o custo de cópia domina.</li>"
            "<li><strong>Estabilidade:</strong> <strong>NÃO é estável</strong> na forma clássica, pois a troca de longa distância pode jogar um elemento igual para depois de outro (ex.: <code>[2a, 2b, 1]</code> troca <code>2a</code> com <code>1</code> e vira <code>[1, 2b, 2a]</code>).</li>"
            "</ul>"
            "<p><strong>Bubble Sort (Ordenação por Bolha):</strong> percorre o vetor comparando pares adjacentes <code>v[j]</code> e <code>v[j+1]</code> e trocando-os quando <code>v[j] &gt; v[j+1]</code>, fazendo o maior elemento 'borbulhar' para o final a cada passada.</p>"
            "<ul>"
            "<li><strong>Complexidade:</strong> <code>O(n²)</code> no caso médio e pior caso (tanto comparações quanto trocas). Com flag booleana <code>trocou</code>, o melhor caso (vetor já ordenado) cai para <code>O(n)</code>.</li>"
            "<li><strong>Estabilidade:</strong> <strong>Estável</strong>, pois só troca elementos adjacentes quando há inversão estrita (<code>&gt;</code>).</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

void selection_sort(int v[], int n) {
    for (int i = 0; i < n - 1; i++) {
        int min_idx = i;
        for (int j = i + 1; j < n; j++) {
            if (v[j] < v[min_idx]) {
                min_idx = j;
            }
        }
        if (min_idx != i) {
            int tmp = v[i];
            v[i] = v[min_idx];
            v[min_idx] = tmp;
        }
    }
}

void bubble_sort(int v[], int n) {
    for (int i = 0; i < n - 1; i++) {
        int trocou = 0;
        for (int j = 0; j < n - 1 - i; j++) {
            if (v[j] > v[j + 1]) {
                int tmp = v[j];
                v[j] = v[j + 1];
                v[j + 1] = tmp;
                trocou = 1;
            }
        }
        if (!trocou) break;
    }
}

int main(void) {
    int a[5] = {29, 10, 14, 37, 13};
    int b[5] = {29, 10, 14, 37, 13};
    selection_sort(a, 5);
    bubble_sort(b, 5);
    for (int i = 0; i < 5; i++) printf("%d ", a[i]);
    printf("\\n");
    return 0;
}""",
        "logicSteps": [
            "No Selection Sort, o laço externo fixa a fronteira i e o interno busca min_idx em [i+1..n-1]; a troca só acontece ao fim da varredura, limitando o total a no máximo n-1 trocas.",
            "No Bubble Sort, cada passagem completa i posiciona o maior elemento restante em v[n-1-i], reduzindo o limite do laço interno a cada rodada.",
            "A flag trocou permite saída antecipada em O(n) quando nenhuma inversão ocorre numa passada inteira do Bubble Sort."
        ],
        "pitfall": (
            "Esquecer que o <strong>Selection Sort padrão é instável</strong> por fazer trocas de longo alcance, e esquecer que sem a flag de parada antecipada o Bubble Sort continua fazendo <code>O(n²)</code> comparações mesmo em vetor já ordenado."
        ),
        "memoryDiagram": {
            "caption": "Selection Sort: após i=0 e i=1, os dois menores elementos já estão fixos e ocorreram no máximo 2 trocas.",
            "cells": [
                {"idx": 0, "addr": "v[0]", "val": "10", "tag": "Fixo (i=0)"},
                {"idx": 1, "addr": "v[1]", "val": "13", "tag": "Fixo (i=1)"},
                {"idx": 2, "addr": "v[2]", "val": "29", "tag": "Subvetor não ordenado"},
                {"idx": 3, "addr": "v[3]", "val": "37", "tag": "Subvetor não ordenado"},
                {"idx": 4, "addr": "v[4]", "val": "14", "tag": "Subvetor não ordenado"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-2",
                "tabLabel": "Selection Sort",
                "badge": "1D • O(n) Trocas",
                "title": "Rastreamento do Selection Sort em [29, 10, 14, 37, 13]",
                "desc": "Veja o mínimo de cada sufixo ser trocado uma única vez por iteração.",
                "kind": "1d",
                "codeLines": [
                    "/* Inicial: [29, 10, 14, 37, 13] */",
                    "i=0: min=10 (idx 1) -> troca v[0] e v[1]",
                    "i=1: min=13 (idx 4) -> troca v[1] e v[4]",
                    "i=2: min=14 (idx 2) -> sem troca",
                    "i=3: min=29 (idx 4) -> troca v[3] e v[4]"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"i": "0", "trocas": "0"},
                        "note": "Estado inicial do vetor com 5 elementos.",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "29", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "10", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "14", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "37", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "13", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"i": "0", "min_idx": "1", "trocas": "1"},
                        "note": "Menor em [0..4] é 10 (índice 1). Troca v[0] com v[1].",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "10", "state": "modified"},
                            {"idx": 1, "label": "v[1]", "val": "29", "state": "modified"},
                            {"idx": 2, "label": "v[2]", "val": "14", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "37", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "13", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"i": "1", "min_idx": "4", "trocas": "2"},
                        "note": "Menor em [1..4] é 13 (índice 4). Troca v[1] com v[4].",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "10", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "13", "state": "modified"},
                            {"idx": 2, "label": "v[2]", "val": "14", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "37", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "29", "state": "modified"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"i": "2", "min_idx": "2", "trocas": "2"},
                        "note": "Menor em [2..4] já é 14 no índice 2; nenhuma troca necessária.",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "10", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "13", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "14", "active": True},
                            {"idx": 3, "label": "v[3]", "val": "37", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "29", "active": False}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"i": "3", "min_idx": "4", "trocas": "3"},
                        "note": "Menor em [3..4] é 29 (índice 4). Troca v[3] e v[4] e ordenação conclui.",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "10", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "13", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "14", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "29", "state": "modified"},
                            {"idx": 4, "label": "v[4]", "val": "37", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-6-3",
        "num": "6.3",
        "title": "Insertion Sort e Shellsort (Eficiência em Vetores Quase Ordenados)",
        "pdfRef": "Ziviani Cap. 4 (4.1.2-4.1.3, pp. 210-221); Cormen 3ª ed. Cap. 2 (2.1, pp. 25-30)",
        "summary": "Insertion Sort insere cada chave no prefixo ordenado (O(n) em vetores quase ordenados, estável, in-place); Shellsort generaliza-o com saltos h decrescentes até h=1 para eliminar inversões distantes.",
        "conceptHtml": (
            "<p><strong>Insertion Sort (Ordenação por Inserção):</strong> mantém o subvetor esquerdo <code>v[0..i-1]</code> sempre ordenado e, a cada passo <code>i</code>, retira <code>chave = v[i]</code>, desloca para a direita os elementos maiores que <code>chave</code> e a encaixa na posição correta.</p>"
            "<ul>"
            "<li><strong>Melhor caso:</strong> <code>O(n)</code> (apenas <code>n-1</code> comparações e zero deslocamentos quando já está ordenado). Se houver no máximo <code>k</code> inversões, o custo é <code>O(n + k)</code> — por isso é o método mais rápido para vetores pequenos (<code>n ≤ 20</code>) ou quase ordenados!</li>"
            "<li><strong>Pior caso:</strong> <code>Θ(n²)</code> (entrada em ordem decrescente). É <strong>estável</strong> e <strong>in-place</strong>.</li>"
            "</ul>"
            "<p><strong>Shellsort (Donald Shell, 1959):</strong> melhora o Insertion Sort permitindo trocas/deslocamentos de longo alcance através de uma sequência de incrementos <code>h</code> (<em>gaps</em>) decrescente terminando em <code>h = 1</code> (ex.: sequência de Knuth <code>h = 3h + 1</code>: 1, 4, 13, 40...).</p>"
            "<ul>"
            "<li>Ao ordenar subconjuntos espaçados de <code>h</code> em <code>h</code>, chaves muito fora de lugar saltam rapidamente para perto do destino. Quando chega a <code>h = 1</code>, o vetor já está <em>quase ordenado</em>.</li>"
            "<li><strong>Propriedades:</strong> é in-place (<code>O(1)</code>), <strong>NÃO é estável</strong> (saltos de distância <code>h &gt; 1</code> pulam chaves iguais) e sua complexidade depende da sequência de gaps: <code>O(n²)</code> para Shell (<code>n/2</code>), <code>O(n^{3/2})</code> para Knuth e até <code>O(n log² n)</code> para Pratt.</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

void insertion_sort(int v[], int n) {
    for (int i = 1; i < n; i++) {
        int chave = v[i];
        int j = i - 1;
        while (j >= 0 && v[j] > chave) {
            v[j + 1] = v[j];
            j--;
        }
        v[j + 1] = chave;
    }
}

void shell_sort(int v[], int n) {
    int h = 1;
    while (h < n / 3) h = 3 * h + 1; /* Sequencia de Knuth: 1, 4, 13... */

    while (h >= 1) {
        for (int i = h; i < n; i++) {
            int chave = v[i];
            int j = i;
            while (j >= h && v[j - h] > chave) {
                v[j] = v[j - h];
                j -= h;
            }
            v[j] = chave;
        }
        h /= 3;
    }
}

int main(void) {
    int v[7] = {35, 12, 43, 8, 51, 20, 3};
    shell_sort(v, 7);
    for (int i = 0; i < 7; i++) printf("%d ", v[i]);
    printf("\\n");
    return 0;
}""",
        "logicSteps": [
            "No Insertion Sort, chave = v[i] evita trocas completas a cada passo: apenas desloca os maiores para a direita e grava chave uma única vez.",
            "No Shellsort, calculamos o maior gap h da sequência de Knuth (h = 3*h + 1) menor que n/3 e executamos insertion sort com passo h.",
            "Ao dividir h /= 3 repetidamente, o laço sempre termina com h = 1, garantindo ordenação completa sobre um vetor já quase ordenado."
        ],
        "pitfall": (
            "Achar que Shellsort é estável ou que sua complexidade é sempre <code>O(n log n)</code>. Por causa dos saltos com <code>h &gt; 1</code>, <strong>Shellsort é instável</strong>, e sua complexidade exata varia com a escolha dos incrementos <code>h</code> (ex.: <code>O(n^{3/2})</code> com Knuth)."
        ),
        "memoryDiagram": {
            "caption": "Shellsort com h=4 em 7 elementos: compara e ordena pares separados por 4 posições antes de reduzir h para 1.",
            "cells": [
                {"idx": 0, "addr": "v[0]", "val": "35", "tag": "Grupo A (mod 4 = 0)"},
                {"idx": 1, "addr": "v[1]", "val": "12", "tag": "Grupo B (mod 4 = 1)"},
                {"idx": 2, "addr": "v[2]", "val": "43", "tag": "Grupo C (mod 4 = 2)"},
                {"idx": 3, "addr": "v[3]", "val": "8",  "tag": "Grupo D (mod 4 = 3)"},
                {"idx": 4, "addr": "v[4]", "val": "51", "tag": "Grupo A (mod 4 = 0)"},
                {"idx": 5, "addr": "v[5]", "val": "20", "tag": "Grupo B (mod 4 = 1)"},
                {"idx": 6, "addr": "v[6]", "val": "3",  "tag": "Grupo C (mod 4 = 2)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-3",
                "tabLabel": "Insertion Sort",
                "badge": "1D • Adaptativo",
                "title": "Inserção por deslocamento em [12, 5, 8, 5, 20]",
                "desc": "Acompanhe o prefixo ordenado crescer da esquerda para a direita.",
                "kind": "1d",
                "codeLines": [
                    "/* Inicial: [12, 5, 8, 5, 20] */",
                    "i=1: chave=5, desloca 12 -> [5, 12, 8, 5, 20]",
                    "i=2: chave=8, desloca 12 -> [5, 8, 12, 5, 20]",
                    "i=3: chave=5, desloca 12 e 8 -> [5, 5, 8, 12, 20]",
                    "i=4: chave=20, 12 > 20 falso -> 0 deslocamentos"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"i": "1", "chave": "5"},
                        "note": "Prefixo [12] já é trivialmente ordenado.",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "12", "active": True},
                            {"idx": 1, "label": "v[1]", "val": "5", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "8", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "5", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "20", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"i": "1", "chave": "5", "j": "-1"},
                        "note": "12 > 5 -> 12 desloca para v[1] e chave 5 entra em v[0].",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "5", "state": "modified"},
                            {"idx": 1, "label": "v[1]", "val": "12", "state": "modified"},
                            {"idx": 2, "label": "v[2]", "val": "8", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "5", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "20", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"i": "2", "chave": "8", "j": "0"},
                        "note": "12 > 8 -> 12 desloca; 5 > 8 falso -> 8 entra em v[1].",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "5", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "8", "state": "modified"},
                            {"idx": 2, "label": "v[2]", "val": "12", "state": "modified"},
                            {"idx": 3, "label": "v[3]", "val": "5", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "20", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"i": "3", "chave": "5", "j": "0"},
                        "note": "12 e 8 deslocam; o segundo 5 para em v[1] (estável após o primeiro 5).",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "5", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "5", "state": "modified"},
                            {"idx": 2, "label": "v[2]", "val": "8", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "12", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "20", "active": False}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"i": "4", "chave": "20"},
                        "note": "12 > 20 falso na primeira checagem: custo O(1) para esse elemento!",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "5", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "5", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "8", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "12", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "20", "active": True}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-6-4",
        "num": "6.4",
        "title": "Merge Sort: Divisão, Conquista e Intercalação (O(n log n) Estável)",
        "pdfRef": "Cormen 3ª ed. Cap. 2 (2.3, pp. 35-42); Drozdek 4ª ed. Cap. 9 (9.3, pp. 534-539)",
        "summary": "Algoritmo de divisão e conquista com recorrência T(n) = 2T(n/2) + Θ(n), garantindo Θ(n log n) em TODOS os casos e estabilidade, ao custo de O(n) de memória auxiliar.",
        "conceptHtml": (
            "<p><strong>Merge Sort (Ordenação por Intercalação):</strong> aplica estritamente o paradigma de <strong>Divisão e Conquista</strong> em três etapas:</p>"
            "<ol>"
            "<li><strong>Divisão:</strong> divide o subvetor <code>v[esq..dir]</code> ao meio no índice <code>meio = esq + (dir - esq) / 2</code>.</li>"
            "<li><strong>Conquista:</strong> ordena recursivamente as metades <code>v[esq..meio]</code> e <code>v[meio+1..dir]</code> até o caso base <code>esq &gt;= dir</code> (1 elemento).</li>"
            "<li><strong>Combinação (Merge):</strong> intercala as duas metades ordenadas em tempo linear <code>Θ(n)</code> usando um vetor auxiliar temporário.</li>"
            "</ol>"
            "<p><strong>Análise Assintótica:</strong> a recorrência <code>T(n) = 2T(n/2) + Θ(n)</code> cai no <strong>Caso 2 do Teorema Mestre</strong>, resultando em <code>Θ(n log n)</code> no melhor, médio e pior caso (não existe entrada 'ruim' para Merge Sort!). "
            "Usando <code>&lt;=</code> ao comparar elemento da esquerda com elemento da direita na intercalação, garante-se <strong>estabilidade</strong>. Sua desvantagem em vetores é exigir espaço auxiliar <code>O(n)</code> (não é in-place), embora em <em>listas encadeadas</em> seja possível fazê-lo com <code>O(1)</code> de espaço extra de nós.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

void intercalar(int v[], int tmp[], int esq, int meio, int dir) {
    int i = esq, j = meio + 1, k = esq;
    while (i <= meio && j <= dir) {
        if (v[i] <= v[j]) { /* '<=' preserva estabilidade */
            tmp[k++] = v[i++];
        } else {
            tmp[k++] = v[j++];
        }
    }
    while (i <= meio) tmp[k++] = v[i++];
    while (j <= dir)  tmp[k++] = v[j++];
    for (int p = esq; p <= dir; p++) {
        v[p] = tmp[p];
    }
}

void merge_sort_rec(int v[], int tmp[], int esq, int dir) {
    if (esq >= dir) return;
    int meio = esq + (dir - esq) / 2;
    merge_sort_rec(v, tmp, esq, meio);
    merge_sort_rec(v, tmp, meio + 1, dir);
    intercalar(v, tmp, esq, meio, dir);
}

void merge_sort(int v[], int n) {
    if (n <= 1) return;
    int *tmp = (int *) malloc((size_t)n * sizeof(int));
    if (tmp == NULL) return;
    merge_sort_rec(v, tmp, 0, n - 1);
    free(tmp);
}

int main(void) {
    int v[6] = {38, 27, 43, 3, 9, 82};
    merge_sort(v, 6);
    for (int i = 0; i < 6; i++) printf("%d ", v[i]);
    printf("\\n");
    return 0;
}""",
        "logicSteps": [
            "Alocar um único buffer auxiliar tmp[n] fora da recursão evita múltiplas chamadas a malloc/free em cada nível da árvore.",
            "meio = esq + (dir - esq) / 2 calcula o ponto médio sem risco de overflow em somas grandes de índices.",
            "Na intercalação, a condição v[i] <= v[j] garante que, em caso de empate, o elemento da sub-lista esquerda venha primeiro (estabilidade)."
        ],
        "pitfall": (
            "Usar <code>v[i] &lt; v[j]</code> em vez de <code>v[i] &lt;= v[j]</code> na função <code>intercalar</code> — isso quebra a <strong>estabilidade</strong> do Merge Sort! Também é erro comum alocar <code>malloc</code> dentro de cada chamada recursiva sem liberar ou degradando o desempenho."
        ),
        "memoryDiagram": {
            "caption": "Intercalação (Merge) de dois subvetores ordenados [27, 38, 43] e [3, 9, 82] via buffer tmp[6].",
            "cells": [
                {"idx": 0, "addr": "tmp[0]", "val": "3",  "tag": "Veio de dir (j=3)"},
                {"idx": 1, "addr": "tmp[1]", "val": "9",  "tag": "Veio de dir (j=4)"},
                {"idx": 2, "addr": "tmp[2]", "val": "27", "tag": "Veio de esq (i=0)"},
                {"idx": 3, "addr": "tmp[3]", "val": "38", "tag": "Veio de esq (i=1)"},
                {"idx": 4, "addr": "tmp[4]", "val": "43", "tag": "Veio de esq (i=2)"},
                {"idx": 5, "addr": "tmp[5]", "val": "82", "tag": "Sobra de dir (j=5)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-4",
                "tabLabel": "Intercalação (Merge)",
                "badge": "1D • O(n log n)",
                "title": "Intercalando [27, 38] e [3, 43]",
                "desc": "Acompanhe os dois cursores i (esquerda) e j (direita) preenchendo o vetor ordenado.",
                "kind": "1d",
                "codeLines": [
                    "/* Metades ordenadas: [27, 38] | [3, 43] */",
                    "Compara 27 vs 3 -> escolhe 3 (j avanca)",
                    "Compara 27 vs 43 -> escolhe 27 (i avanca)",
                    "Compara 38 vs 43 -> escolhe 38 (i esgota)",
                    "Copia restante da direita: 43"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"i": "0 (27)", "j": "2 (3)", "k": "0"},
                        "note": "Início da intercalação de dois blocos já ordenados.",
                        "cells": [
                            {"idx": 0, "label": "E[0]", "val": "27", "active": True},
                            {"idx": 1, "label": "E[1]", "val": "38", "active": False},
                            {"idx": 2, "label": "D[0]", "val": "3", "active": True},
                            {"idx": 3, "label": "D[1]", "val": "43", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"i": "0 (27)", "j": "3 (43)", "tmp": "[3]"},
                        "note": "3 < 27: 3 vai para tmp[0] e j avança para 43.",
                        "cells": [
                            {"idx": 0, "label": "tmp[0]", "val": "3", "state": "modified"},
                            {"idx": 1, "label": "tmp[1]", "val": "-", "active": False},
                            {"idx": 2, "label": "tmp[2]", "val": "-", "active": False},
                            {"idx": 3, "label": "tmp[3]", "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"i": "1 (38)", "j": "3 (43)", "tmp": "[3, 27]"},
                        "note": "27 <= 43: 27 vai para tmp[1] e i avança para 38.",
                        "cells": [
                            {"idx": 0, "label": "tmp[0]", "val": "3", "active": False},
                            {"idx": 1, "label": "tmp[1]", "val": "27", "state": "modified"},
                            {"idx": 2, "label": "tmp[2]", "val": "-", "active": False},
                            {"idx": 3, "label": "tmp[3]", "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"i": "2 (fim)", "j": "3 (43)", "tmp": "[3, 27, 38]"},
                        "note": "38 <= 43: 38 vai para tmp[2]. Subvetor esquerdo esgotado.",
                        "cells": [
                            {"idx": 0, "label": "tmp[0]", "val": "3", "active": False},
                            {"idx": 1, "label": "tmp[1]", "val": "27", "active": False},
                            {"idx": 2, "label": "tmp[2]", "val": "38", "state": "modified"},
                            {"idx": 3, "label": "tmp[3]", "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"k": "4", "tmp": "[3, 27, 38, 43]"},
                        "note": "Copia a sobra (43) e transfere tmp de volta ao vetor original.",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "3", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "27", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "38", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "43", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-6-5",
        "num": "6.5",
        "title": "Quicksort: Particionamento (Lomuto/Hoare), Pivô e Pior Caso",
        "pdfRef": "Ziviani Cap. 4 (4.1.4, pp. 222-231); Cormen 3ª ed. Cap. 7 (7.1-7.3, pp. 149-158)",
        "summary": "Algoritmo mais rápido na prática (cache-friendly, in-place O(log n) na pilha), com caso médio Θ(n log n) e pior caso Θ(n²) quando o pivô gera partições desbalanceadas.",
        "conceptHtml": (
            "<p><strong>Quicksort (C. A. R. Hoare, 1960):</strong> escolhe um elemento <strong>pivô</strong> e particiona o subvetor em <code>O(n)</code> de modo que todos os menores ou iguais ao pivô fiquem à esquerda e os maiores à direita, ordenando as duas partes recursivamente.</p>"
            "<ul>"
            "<li><strong>Particionamento de Lomuto (Cormen):</strong> escolhe geralmente <code>v[dir]</code> como pivô e mantém um índice <code>i</code> separando os menores do restante. É mais simples de escrever, mas faz mais trocas e degrada para <code>Θ(n²)</code> em vetores com muitos elementos repetidos ou já ordenados.</li>"
            "<li><strong>Particionamento de Hoare (Ziviani):</strong> usa dois cursores convergentes (<code>i</code> da esquerda e <code>j</code> da direita) até se cruzarem; realiza em média <strong>3× menos trocas</strong> que Lomuto e lida melhor com chaves repetidas.</li>"
            "</ul>"
            "<p><strong>Análise e Mitigação do Pior Caso:</strong> se o pivô for sempre o menor ou maior elemento (ex.: vetor já ordenado com pivô fixo na ponta), a recorrência vira <code>T(n) = T(n-1) + Θ(n) = Θ(n²)</code> e a pilha pode atingir profundidade <code>O(n)</code>. "
            "Soluções clássicas: <strong>pivô aleatório</strong>, <strong>mediana de três</strong> (<code>v[esq]</code>, <code>v[meio]</code>, <code>v[dir]</code>) e chamada recursiva primeiro na menor partição (limitando a pilha a <code>O(log n)</code>).</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

void trocar(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

/* Particionamento de Lomuto (pivo no fim): retorna indice final do pivo */
int particionar_lomuto(int v[], int esq, int dir) {
    int pivo = v[dir];
    int i = esq - 1;
    for (int j = esq; j < dir; j++) {
        if (v[j] <= pivo) {
            i++;
            trocar(&v[i], &v[j]);
        }
    }
    trocar(&v[i + 1], &v[dir]);
    return i + 1;
}

void quicksort(int v[], int esq, int dir) {
    if (esq < dir) {
        int p = particionar_lomuto(v, esq, dir);
        quicksort(v, esq, p - 1);
        quicksort(v, p + 1, dir);
    }
}

int main(void) {
    int v[6] = {10, 80, 30, 90, 40, 50};
    quicksort(v, 0, 5);
    for (int i = 0; i < 6; i++) printf("%d ", v[i]);
    printf("\\n");
    return 0;
}""",
        "logicSteps": [
            "Em particionar_lomuto, pivo = v[dir] (50 na primeira chamada); i rastreia a fronteira dos elementos <= pivo.",
            "Cada v[j] <= pivo encontrado incrementa i e é trocado para v[i], empurrando valores maiores para o meio.",
            "Ao fim do laço, trocar(&v[i+1], &v[dir]) coloca o pivô exatamente entre as duas partições, retornando sua posição definitiva.",
            "A recursão exclui o índice p (já definitivo) e ordena [esq..p-1] e [p+1..dir]."
        ],
        "pitfall": (
            "Afirmar que Quicksort é <code>O(n log n)</code> no pior caso ou que é estável. O Quicksort clássico é <strong>instável</strong> e tem pior caso <strong><code>Θ(n²)</code></strong> (ex.: vetor já ordenado com pivô fixo no extremo), embora no caso médio seja <code>Θ(n log n)</code> com constantes excelentes."
        ),
        "memoryDiagram": {
            "caption": "Após Lomuto em [10, 80, 30, 90, 40, 50] com pivô 50: menores à esquerda, pivô fixo no índice 3, maiores à direita.",
            "cells": [
                {"idx": 0, "addr": "v[0]", "val": "10", "tag": "<= pivô"},
                {"idx": 1, "addr": "v[1]", "val": "30", "tag": "<= pivô"},
                {"idx": 2, "addr": "v[2]", "val": "40", "tag": "<= pivô"},
                {"idx": 3, "addr": "v[3]", "val": "50", "tag": "PIVÔ definitivo", "active": True},
                {"idx": 4, "addr": "v[4]", "val": "90", "tag": "> pivô"},
                {"idx": 5, "addr": "v[5]", "val": "80", "tag": "> pivô"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-5",
                "tabLabel": "Partição Lomuto",
                "badge": "1D • Pivô",
                "title": "Particionando [10, 80, 30, 90, 40, 50] (pivô = 50)",
                "desc": "Acompanhe i e j avançando até posicionar o pivô 50 no índice 3.",
                "kind": "1d",
                "codeLines": [
                    "pivo = v[5] = 50; i = -1",
                    "j=0 (10 <= 50): i=0, troca v[0],v[0]",
                    "j=1 (80 > 50): ignora; j=2 (30 <= 50): i=1, troca v[1],v[2]",
                    "j=3 (90 > 50): ignora; j=4 (40 <= 50): i=2, troca v[2],v[4]",
                    "Fim laco: troca v[i+1]=v[3] com v[5] -> retorna p=3"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"pivo": "50", "i": "-1", "j": "0"},
                        "note": "Estado inicial antes da varredura de Lomuto.",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "10", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "80", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "30", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "90", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "40", "active": False},
                            {"idx": 5, "label": "pivô", "val": "50", "active": True}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"pivo": "50", "i": "0", "j": "0"},
                        "note": "10 <= 50: i avança para 0, 10 permanece em v[0].",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "10", "active": True},
                            {"idx": 1, "label": "v[1]", "val": "80", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "30", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "90", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "40", "active": False},
                            {"idx": 5, "label": "pivô", "val": "50", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"pivo": "50", "i": "1", "j": "2"},
                        "note": "80 > 50 fica; 30 <= 50 troca com v[1] (80).",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "10", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "30", "state": "modified"},
                            {"idx": 2, "label": "v[2]", "val": "80", "state": "modified"},
                            {"idx": 3, "label": "v[3]", "val": "90", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "40", "active": False},
                            {"idx": 5, "label": "pivô", "val": "50", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"pivo": "50", "i": "2", "j": "4"},
                        "note": "90 > 50 fica; 40 <= 50 troca com v[2] (80).",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "10", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "30", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "40", "state": "modified"},
                            {"idx": 3, "label": "v[3]", "val": "90", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "80", "state": "modified"},
                            {"idx": 5, "label": "pivô", "val": "50", "active": False}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"pivo": "50", "p": "3"},
                        "note": "Troca v[3] (90) com o pivô v[5] (50). Pivô assentado no índice 3!",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "10", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "30", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "40", "active": False},
                            {"idx": 3, "label": "p=3", "val": "50", "active": True},
                            {"idx": 4, "label": "v[4]", "val": "80", "active": False},
                            {"idx": 5, "label": "v[5]", "val": "90", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-6-6",
        "num": "6.6",
        "title": "Heapsort: Ordenação In-Place O(n log n) sem Recursão Auxiliar",
        "pdfRef": "Cormen 3ª ed. Cap. 6 (6.4, pp. 141-143); Ziviani Cap. 4 (4.1.5, pp. 232-252)",
        "summary": "Combina o melhor de Merge Sort e Insertion Sort: garante pior caso O(n log n) como o Merge Sort e é in-place O(1) iterativo como o Insertion Sort, usando um Max-Heap no próprio vetor.",
        "conceptHtml": (
            "<p><strong>Heapsort (J. W. J. Williams / Robert Floyd, 1964):</strong> usa uma árvore binária quase completa implícita em vetor (0-indexado: filhos de <code>i</code> são <code>2i+1</code> e <code>2i+2</code>) com propriedade de <strong>Max-Heap</strong> (pai ≥ filhos).</p>"
            "<ol>"
            "<li><strong>Fase 1 — Build-Max-Heap (<code>O(n)</code>):</strong> chama <code>descer</code> (<em>max-heapify</em>) de baixo para cima a partir do último nó interno <code>i = n/2 - 1</code> até <code>0</code>. Como a maioria dos nós está próxima às folhas, a soma converge para tempo linear <code>O(n)</code>!</li>"
            "<li><strong>Fase 2 — Extração Iterativa (<code>O(n log n)</code>):</strong> repete <code>n - 1</code> vezes: troca a raiz <code>v[0]</code> (o maior elemento atual) com o último elemento ativo <code>v[fim]</code>, reduz o tamanho lógico do heap em <code>1</code> e restaura o Max-Heap descendo <code>v[0]</code> em <code>O(log n)</code>.</li>"
            "</ol>"
            "<p><strong>Características-chave:</strong> complexidade garantida de <code>Θ(n log n)</code> no melhor, médio e pior caso (salvo quando todas as chaves são iguais, onde pode ser <code>O(n)</code>), espaço auxiliar <code>O(1)</code> usando <code>descer</code> iterativo (sem recursão!), porém <strong>NÃO é estável</strong> e tem pior localidade de cache que o Quicksort.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

void descer(int v[], int n, int i) {
    while (1) {
        int maior = i;
        int esq = 2 * i + 1;
        int dir = 2 * i + 2;
        if (esq < n && v[esq] > v[maior]) maior = esq;
        if (dir < n && v[dir] > v[maior]) maior = dir;
        if (maior == i) break;
        int tmp = v[i];
        v[i] = v[maior];
        v[maior] = tmp;
        i = maior;
    }
}

void heapsort(int v[], int n) {
    /* 1. Constroi Max-Heap em O(n) */
    for (int i = n / 2 - 1; i >= 0; i--) {
        descer(v, n, i);
    }
    /* 2. Extrai o maximo repetidamente em O(n log n) */
    for (int fim = n - 1; fim > 0; fim--) {
        int tmp = v[0];
        v[0] = v[fim];
        v[fim] = tmp;
        descer(v, fim, 0);
    }
}

int main(void) {
    int v[6] = {4, 10, 3, 5, 1, 8};
    heapsort(v, 6);
    for (int i = 0; i < 6; i++) printf("%d ", v[i]);
    printf("\\n");
    return 0;
}""",
        "logicSteps": [
            "A função descer() usa laço while iterativo: verifica se algum filho (2i+1 ou 2i+2) supera v[i], troca com o maior filho e continua descendo, usando espaço O(1).",
            "O primeiro laço começa em n/2 - 1 (último nó não-folha) e constrói o Max-Heap em tempo linear O(n).",
            "O segundo laço troca v[0] (máximo) com v[fim], encolhe o limite do heap para fim e reequilibra a raiz em O(log n)."
        ],
        "pitfall": (
            "Achar que <code>Build-Heap</code> custa <code>O(n log n)</code> ou usar Min-Heap para ordenar em ordem crescente sem inverter o resultado. Para ordem <strong>crescente</strong> in-place, usa-se <strong>Max-Heap</strong> (o maior vai sendo jogado para o fim do vetor), e <code>Build-Heap</code> bottom-up custa exatamente <strong><code>O(n)</code></strong>."
        ),
        "memoryDiagram": {
            "caption": "Heapsort durante a 2ª extração: [8, 5, 4, 3, 1] ainda é Max-Heap e [10] já está ordenado no final.",
            "cells": [
                {"idx": 0, "addr": "v[0]", "val": "8",  "tag": "Raiz do Heap (tam=5)", "active": True},
                {"idx": 1, "addr": "v[1]", "val": "5",  "tag": "Filho esq de 0"},
                {"idx": 2, "addr": "v[2]", "val": "4",  "tag": "Filho dir de 0"},
                {"idx": 3, "addr": "v[3]", "val": "3",  "tag": "Filho esq de 1"},
                {"idx": 4, "addr": "v[4]", "val": "1",  "tag": "Filho dir de 1"},
                {"idx": 5, "addr": "v[5]", "val": "10", "tag": "Já ordenado (fora do heap)", "state": "modified"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-6",
                "tabLabel": "Heapsort",
                "badge": "1D • In-Place",
                "title": "Build-Max-Heap e extrações em [4, 10, 3, 5, 1]",
                "desc": "Veja o máximo subir para v[0] e ser depositado sucessivamente ao final do vetor.",
                "kind": "1d",
                "codeLines": [
                    "Entrada: [4, 10, 3, 5, 1]",
                    "Build-Max-Heap: [10, 5, 3, 4, 1]",
                    "fim=4: troca v[0]=10 e v[4]=1 -> descer(4,0) -> [5, 4, 3, 1 | 10]",
                    "fim=3: troca v[0]=5 e v[3]=1 -> descer(3,0) -> [4, 1, 3 | 5, 10]",
                    "fim=2..1: extrai 4 e 3 -> [1, 3, 4, 5, 10]"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"fase": "entrada", "heap_tam": "5"},
                        "note": "Vetor original antes de construir o Max-Heap.",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "4", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "10", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "3", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "5", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "1", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"fase": "Build-Heap", "heap_tam": "5"},
                        "note": "Após Build-Max-Heap (O(n)), o maior elemento (10) está na raiz v[0].",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "10", "active": True},
                            {"idx": 1, "label": "v[1]", "val": "5", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "3", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "4", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "1", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"fim": "4", "heap_tam": "4"},
                        "note": "10 vai para v[4]; 1 sobe e desce até v[3], deixando 5 na raiz.",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "5", "active": True},
                            {"idx": 1, "label": "v[1]", "val": "4", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "3", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "1", "active": False},
                            {"idx": 4, "label": "ord", "val": "10", "state": "modified"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"fim": "3", "heap_tam": "3"},
                        "note": "5 vai para v[3]; 1 desce e 4 assume a raiz do heap de tamanho 3.",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "4", "active": True},
                            {"idx": 1, "label": "v[1]", "val": "1", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "3", "active": False},
                            {"idx": 3, "label": "ord", "val": "5", "state": "modified"},
                            {"idx": 4, "label": "ord", "val": "10", "state": "modified"}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"fim": "0", "status": "ordenado"},
                        "note": "Extrações finais de 4 e 3 concluem o vetor ordenado [1, 3, 4, 5, 10].",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "1", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "3", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "4", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "5", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "10", "active": False}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-6-7",
        "num": "6.7",
        "title": "Ordenação em Tempo Linear: Counting Sort e Radix Sort",
        "pdfRef": "Cormen 3ª ed. Cap. 8 (8.2-8.3, pp. 168-173); Drozdek 4ª ed. Cap. 9 (9.3, pp. 539-546)",
        "summary": "Como romper o limite Ω(n log n) sem usar comparações entre chaves: Counting Sort (contagem de frequências para inteiros em [0..k]) e Radix Sort (ordenação dígito a dígito do menos ao mais significativo).",
        "conceptHtml": (
            "<p>A barreira <code>Ω(n log n)</code> aplica-se somente a algoritmos baseados em <strong>comparações</strong>. Se conhecermos a estrutura ou o intervalo das chaves, podemos ordenar em tempo linear:</p>"
            "<ul>"
            "<li><strong>Counting Sort:</strong> assume chaves inteiras em <code>[0..k]</code>. Conta frequências em um vetor <code>C[0..k]</code>, calcula somas prefixadas (que indicam a posição final exata de cada valor) e percorre o vetor original <strong>de trás para a frente</strong> preenchendo o vetor de saída <code>B</code>. Complexidade: <code>Θ(n + k)</code> em tempo e espaço. É <strong>estável</strong> (essencial para o Radix Sort!) e eficiente quando <code>k = O(n)</code>.</li>"
            "<li><strong>Radix Sort (LSD — Least Significant Digit):</strong> ordena inteiros ou strings de <code>d</code> dígitos processando um dígito por vez, do <strong>menos significativo (unidades)</strong> até o mais significativo, utilizando um algoritmo auxiliar <strong>estável</strong> (tipicamente Counting Sort na base <code>b</code>). Complexidade: <code>Θ(d(n + b))</code>; para <code>n</code> inteiros de 32 bits em base <code>b = 256</code> (<code>d = 4</code>), roda em tempo praticamente linear <code>O(n)</code>.</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

void counting_por_digito(int v[], int n, int exp) {
    int *out = (int *) malloc((size_t)n * sizeof(int));
    int count[10] = {0};
    if (!out) return;

    for (int i = 0; i < n; i++) {
        count[(v[i] / exp) % 10]++;
    }
    for (int d = 1; d < 10; d++) {
        count[d] += count[d - 1];
    }
    /* Percorre de tras para frente para garantir ESTABILIDADE */
    for (int i = n - 1; i >= 0; i--) {
        int dig = (v[i] / exp) % 10;
        out[count[dig] - 1] = v[i];
        count[dig]--;
    }
    for (int i = 0; i < n; i++) v[i] = out[i];
    free(out);
}

void radix_sort(int v[], int n) {
    int max_val = v[0];
    for (int i = 1; i < n; i++) {
        if (v[i] > max_val) max_val = v[i];
    }
    for (int exp = 1; max_val / exp > 0; exp *= 10) {
        counting_por_digito(v, n, exp);
    }
}

int main(void) {
    int v[6] = {170, 45, 75, 90, 2, 24};
    radix_sort(v, 6);
    for (int i = 0; i < 6; i++) printf("%d ", v[i]);
    printf("\\n");
    return 0;
}""",
        "logicSteps": [
            "counting_por_digito usa um vetor count[10] (base decimal) e soma prefixada para saber a última posição de cada dígito.",
            "O laço i = n-1 downto 0 é crucial: garante que elementos com o mesmo dígito atual mantenham a ordenação obtida nos dígitos anteriores (estabilidade).",
            "radix_sort avança exp = 1, 10, 100... (unidades, dezenas, centenas) até max_val / exp == 0."
        ],
        "pitfall": (
            "Usar um algoritmo <strong>instável</strong> como sub-rotina do Radix Sort LSD, ou percorrer o laço de saída do Counting Sort de <code>0</code> até <code>n-1</code>: isso inverte empates e destrói o trabalho dos dígitos menos significativos já ordenados!"
        ),
        "memoryDiagram": {
            "caption": "Radix Sort LSD: após exp=1 (unidades) e exp=10 (dezenas), a estabilidade mantém 2 antes de 24 e 75 após 45.",
            "cells": [
                {"idx": 0, "addr": "exp=1",  "val": "170, 90, 2, 24, 45, 75", "tag": "Ordenado pelas unidades (0,0,2,4,5,5)"},
                {"idx": 1, "addr": "exp=10", "val": "2, 24, 45, 170, 75, 90", "tag": "Ordenado pelas dezenas (0,2,4,7,7,9)"},
                {"idx": 2, "addr": "exp=100","val": "2, 24, 45, 75, 90, 170", "tag": "Ordenado pelas centenas (0..0,1)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-7",
                "tabLabel": "Counting & Radix",
                "badge": "1D • O(n + k)",
                "title": "Counting Sort em [4, 2, 2, 1, 3] (k = 4)",
                "desc": "Veja as frequências virarem posições acumuladas no vetor count.",
                "kind": "1d",
                "codeLines": [
                    "Entrada v: [4, 2, 2, 1, 3]",
                    "Frequencia count[0..4]: [0, 1, 2, 1, 1]",
                    "Soma prefixada count: [0, 1, 3, 4, 5]",
                    "Preenche out[] de i=4 ate 0 -> [1, 2, 2, 3, 4]"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "5", "k": "4"},
                        "note": "Chaves inteiras no intervalo [0..4].",
                        "cells": [
                            {"idx": 0, "label": "v[0]", "val": "4", "active": False},
                            {"idx": 1, "label": "v[1]", "val": "2", "active": False},
                            {"idx": 2, "label": "v[2]", "val": "2", "active": False},
                            {"idx": 3, "label": "v[3]", "val": "1", "active": False},
                            {"idx": 4, "label": "v[4]", "val": "3", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"fase": "contagem"},
                        "note": "Conta ocorrências de cada valor: há um 1, dois 2s, um 3 e um 4.",
                        "cells": [
                            {"idx": 0, "label": "C[0]", "val": "0", "active": False},
                            {"idx": 1, "label": "C[1]", "val": "1", "active": True},
                            {"idx": 2, "label": "C[2]", "val": "2", "active": True},
                            {"idx": 3, "label": "C[3]", "val": "1", "active": True},
                            {"idx": 4, "label": "C[4]", "val": "1", "active": True}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"fase": "prefix sum"},
                        "note": "count[x] agora indica o total de elementos <= x (posição final base-1).",
                        "cells": [
                            {"idx": 0, "label": "C[0]", "val": "0", "active": False},
                            {"idx": 1, "label": "C[1]", "val": "1", "state": "modified"},
                            {"idx": 2, "label": "C[2]", "val": "3", "state": "modified"},
                            {"idx": 3, "label": "C[3]", "val": "4", "state": "modified"},
                            {"idx": 4, "label": "C[4]", "val": "5", "state": "modified"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"fase": "saída estável"},
                        "note": "Preenchendo do fim ao início, cada elemento cai exatamente no seu bloco.",
                        "cells": [
                            {"idx": 0, "label": "out[0]", "val": "1", "state": "modified"},
                            {"idx": 1, "label": "out[1]", "val": "2", "state": "modified"},
                            {"idx": 2, "label": "out[2]", "val": "2", "state": "modified"},
                            {"idx": 3, "label": "out[3]", "val": "3", "state": "modified"},
                            {"idx": 4, "label": "out[4]", "val": "4", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-6-8",
        "num": "6.8",
        "title": "Grafos: Terminologia (Dirigido, Ponderado, Grau, Caminho, Ciclo)",
        "pdfRef": "Ziviani Cap. 7 (7.1, pp. 491-506); Drozdek 4ª ed. Cap. 8 (8.1, pp. 409-412)",
        "summary": "Definição formal G = (V, E), diferença entre grafos dirigidos (dígrafos) e não dirigidos, ponderados, graus de entrada/saída, conectividade, caminhos simples, ciclos e árvores livres.",
        "conceptHtml": (
            "<p>Um <strong>grafo</strong> é um par ordenado <code>G = (V, E)</code>, onde <code>V</code> é um conjunto finito de <strong>vértices</strong> (nós) e <code>E</code> é um conjunto de <strong>arestas</strong> que conectam pares de vértices.</p>"
            "<ul>"
            "<li><strong>Não dirigido vs. Dirigido (Dígrafo):</strong> em grafos não dirigidos, a aresta <code>{u, v}</code> é simétrica e vale o <em>Lema do Aperto de Mãos</em>: <code>∑ grau(v) = 2|E|</code>. Em dígrafos, o arco <code>(u, v)</code> tem direção de <code>u</code> para <code>v</code>; cada vértice tem <strong>grau de saída</strong> (<code>out-degree</code>) e <strong>grau de entrada</strong> (<code>in-degree</code>), valendo <code>∑ grau_ent(v) = ∑ grau_sai(v) = |E|</code>.</li>"
            "<li><strong>Ponderado:</strong> cada aresta possui um peso/custo <code>w(u, v)</code> (ex.: distância, latência, custo).</li>"
            "<li><strong>Caminho e Ciclo:</strong> caminho de comprimento <code>k</code> é uma sequência <code>v0, v1, ..., vk</code> com arestas adjacentes; é <em>simples</em> se não repete vértices. Um <strong>ciclo</strong> fecha <code>v0 = vk</code> com <code>k ≥ 1</code> (ou <code>k ≥ 3</code> em grafo simples não dirigido).</li>"
            "<li><strong>Conexo e DAG:</strong> grafo não dirigido é <em>conexo</em> se existe caminho entre qualquer par de vértices (uma árvore livre é um grafo conexo acíclico com exatamente <code>|V| - 1</code> arestas). Um dígrafo sem ciclos direcionados é um <strong>DAG</strong> (<em>Directed Acyclic Graph</em>).</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

#define V_MAX 4

int main(void) {
    /* Digrafo ponderado 4x4: 0 significa ausencia de aresta */
    int g[V_MAX][V_MAX] = {
        {0, 5, 2, 0},
        {0, 0, 0, 3},
        {0, 1, 0, 7},
        {0, 0, 0, 0}
    };
    int grau_entrada[V_MAX] = {0};
    int grau_saida[V_MAX] = {0};
    int total_arestas = 0;

    for (int u = 0; u < V_MAX; u++) {
        for (int v = 0; v < V_MAX; v++) {
            if (g[u][v] != 0) {
                grau_saida[u]++;
                grau_entrada[v]++;
                total_arestas++;
            }
        }
    }
    for (int v = 0; v < V_MAX; v++) {
        printf("Vertice %d: grau_ent=%d, grau_sai=%d\\n", v, grau_entrada[v], grau_saida[v]);
    }
    printf("Total de arcos |E| = %d\\n", total_arestas);
    return 0;
}""",
        "logicSteps": [
            "Percorremos cada célula g[u][v] != 0: cada arco encontrado soma +1 no grau de saída da origem u e +1 no grau de entrada do destino v.",
            "Em dígrafos, a soma dos graus de entrada e a soma dos graus de saída são ambas iguais a |E| (aqui, 5 arcos).",
            "Vértices com grau de entrada 0 (como o vértice 0) são fontes naturais para iniciar ordenações topológicas em DAGs."
        ],
        "pitfall": (
            "Aplicar a fórmula de número máximo de arestas de grafo simples não dirigido <code>|V|(|V|-1)/2</code> a um <strong>dígrafo</strong> (onde o máximo sem laços é <code>|V|(|V|-1)</code>), ou confundir grafo <strong>completo</strong> (<code>K_n</code>) com grafo apenas <strong>conexo</strong>."
        ),
        "memoryDiagram": {
            "caption": "Resumo de graus do dígrafo de 4 vértices: soma de entradas = soma de saídas = |E| = 5.",
            "cells": [
                {"idx": 0, "addr": "v=0", "val": "ent=0 / sai=2", "tag": "Fonte (in-degree 0)"},
                {"idx": 1, "addr": "v=1", "val": "ent=2 / sai=1", "tag": "Recebe de 0 e 2"},
                {"idx": 2, "addr": "v=2", "val": "ent=1 / sai=2", "tag": "Recebe de 0"},
                {"idx": 3, "addr": "v=3", "val": "ent=2 / sai=0", "tag": "Sorvedouro (out-degree 0)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-8",
                "tabLabel": "Graus em Dígrafo",
                "badge": "2D • Terminologia",
                "title": "Contando graus de entrada e saída na matriz",
                "desc": "Linhas somam grau de saída; colunas somam grau de entrada.",
                "kind": "2d",
                "codeLines": [
                    "/* Matriz 4x4: g[u][v] != 0 indica arco u -> v */",
                    "Varre linha u=0: arcos (0->1) e (0->2)",
                    "Varre linha u=1: arco (1->3)",
                    "Varre linha u=2: arcos (2->1) e (2->3)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"|V|": "4", "|E|": "0"},
                        "note": "Matriz de pesos onde 0 indica ausência de arco.",
                        "grid": [
                            ["0", "5", "2", "0"],
                            ["0", "0", "0", "3"],
                            ["0", "1", "0", "7"],
                            ["0", "0", "0", "0"]
                        ],
                        "active2d": []
                    },
                    {
                        "line": 1,
                        "vars": {"u": "0", "sai[0]": "2", "|E|": "2"},
                        "note": "Linha 0 possui dois arcos: (0->1, peso 5) e (0->2, peso 2).",
                        "grid": [
                            ["0", "5", "2", "0"],
                            ["0", "0", "0", "3"],
                            ["0", "1", "0", "7"],
                            ["0", "0", "0", "0"]
                        ],
                        "active2d": [[0, 1], [0, 2]]
                    },
                    {
                        "line": 2,
                        "vars": {"u": "1", "sai[1]": "1", "|E|": "3"},
                        "note": "Linha 1 possui o arco (1->3, peso 3).",
                        "grid": [
                            ["0", "5", "2", "0"],
                            ["0", "0", "0", "3"],
                            ["0", "1", "0", "7"],
                            ["0", "0", "0", "0"]
                        ],
                        "active2d": [[1, 3]]
                    },
                    {
                        "line": 3,
                        "vars": {"u": "2", "sai[2]": "2", "|E|": "5"},
                        "note": "Linha 2 possui (2->1) e (2->3). Total |E| = 5 arcos.",
                        "grid": [
                            ["0", "5", "2", "0"],
                            ["0", "0", "0", "3"],
                            ["0", "1", "0", "7"],
                            ["0", "0", "0", "0"]
                        ],
                        "active2d": [[2, 1], [2, 3]]
                    }
                ]
            }
        ]
    },
]

TOPICS_ED6.extend([
    {
        "id": "ed-6-9",
        "num": "6.9",
        "title": "Representação de Grafos: Matriz de Adjacência vs. Lista de Adjacência",
        "pdfRef": "Cormen 3ª ed. Cap. 22 (22.1, pp. 484-487); Ziviani Cap. 7 (7.2.1-7.2.3, pp. 511-526)",
        "summary": "Trade-off fundamental entre Matriz de Adjacência (Θ(V²) em espaço, consulta O(1) de aresta) e Lista de Adjacência (Θ(V + E) em espaço, ideal para grafos esparsos e buscas BFS/DFS em O(V + E)).",
        "conceptHtml": (
            "<p>A escolha da representação de <code>G = (V, E)</code> impacta diretamente tanto a memória consumida quanto o tempo dos algoritmos de grafos:</p>"
            "<ul>"
            "<li><strong>Matriz de Adjacência (<code>M[V][V]</code>):</strong> matriz quadrada onde <code>M[u][v] = 1</code> (ou o peso <code>w</code>) se existir aresta <code>(u, v)</code>, e <code>0</code> (ou <code>INF</code>) caso contrário. Em grafos não dirigidos, é simétrica em relação à diagonal principal.</li>"
            "<li><strong>Lista de Adjacência (<code>adj[V]</code>):</strong> vetor de <code>|V|</code> listas encadeadas (ou vetores dinâmicos); a lista <code>adj[u]</code> armazena apenas os vizinhos efetivos de <code>u</code>.</li>"
            "</ul>"
            "<p><strong>Comparação de Custos:</strong></p>"
            "<ul>"
            "<li><strong>Espaço:</strong> Matriz usa <code>Θ(|V|²)</code> (desperdício enorme em grafos esparsos, onde <code>|E| ≪ |V|²</code>); Lista usa apenas <code>Θ(|V| + |E|)</code>.</li>"
            "<li><strong>Verificar se existe aresta (u, v):</strong> Matriz responde em <strong><code>O(1)</code></strong>; Lista exige varrer os vizinhos de <code>u</code> em <code>O(grau(u))</code>.</li>"
            "<li><strong>Percorrer todos os vizinhos / rodar BFS ou DFS completo:</strong> Matriz gasta <code>Θ(|V|²)</code> (precisa checar zeros na linha inteira); Lista gasta apenas <strong><code>Θ(|V| + |E|)</code></strong>.</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct NoAdj {
    int dest;
    int peso;
    struct NoAdj *prox;
} NoAdj;

typedef struct {
    int V;
    NoAdj **adj;
} GrafoLista;

GrafoLista *criar_grafo(int V) {
    GrafoLista *g = (GrafoLista *) malloc(sizeof(GrafoLista));
    g->V = V;
    g->adj = (NoAdj **) calloc((size_t)V, sizeof(NoAdj *));
    return g;
}

void adicionar_aresta(GrafoLista *g, int u, int v, int peso) {
    NoAdj *novo = (NoAdj *) malloc(sizeof(NoAdj));
    novo->dest = v;
    novo->peso = peso;
    novo->prox = g->adj[u]; /* Insercao O(1) na cabeca da lista */
    g->adj[u] = novo;
}

void imprimir_grafo(const GrafoLista *g) {
    for (int u = 0; u < g->V; u++) {
        printf("%d:", u);
        for (NoAdj *p = g->adj[u]; p != NULL; p = p->prox) {
            printf(" -> %d(w=%d)", p->dest, p->peso);
        }
        printf("\\n");
    }
}

int main(void) {
    GrafoLista *g = criar_grafo(4);
    adicionar_aresta(g, 0, 1, 4);
    adicionar_aresta(g, 0, 2, 1);
    adicionar_aresta(g, 2, 3, 2);
    imprimir_grafo(g);
    return 0;
}""",
        "logicSteps": [
            "criar_grafo aloca um vetor de V ponteiros inicializados com NULL via calloc.",
            "adicionar_aresta insere o novo vizinho no início da lista encadeada adj[u] em tempo O(1).",
            "imprimir_grafo visita apenas as arestas existentes, totalizando tempo Θ(V + E) em vez de Θ(V²)."
        ],
        "pitfall": (
            "Usar <strong>Matriz de Adjacência</strong> para grafos grandes e esparsos (ex.: <code>V = 100.000</code> vértices e <code>200.000</code> arestas): uma matriz <code>100.000 × 100.000</code> de <code>int</code> exigiria ~<strong>40 GB de RAM</strong>, enquanto uma Lista de Adjacência cabe em poucos megabytes!"
        ),
        "memoryDiagram": {
            "caption": "Lista de Adjacência: cada vértice aponta apenas para seus vizinhos reais (espaço Θ(V + E)).",
            "cells": [
                {"idx": 0, "addr": "adj[0]", "val": "-> [2, w=1] -> [1, w=4] -> NULL", "tag": "2 vizinhos"},
                {"idx": 1, "addr": "adj[1]", "val": "-> NULL", "tag": "0 vizinhos"},
                {"idx": 2, "addr": "adj[2]", "val": "-> [3, w=2] -> NULL", "tag": "1 vizinho"},
                {"idx": 3, "addr": "adj[3]", "val": "-> NULL", "tag": "0 vizinhos"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-9",
                "tabLabel": "Matriz vs. Lista",
                "badge": "2D • Simétrica",
                "title": "Matriz de Adjacência de grafo não dirigido (4 vértices)",
                "desc": "Observe a simetria M[u][v] == M[v][u] ao inserir as arestas {0,1}, {0,2} e {2,3}.",
                "kind": "2d",
                "codeLines": [
                    "Matriz 4x4 zerada",
                    "add_nao_dirigida(0, 1) -> M[0][1]=1, M[1][0]=1",
                    "add_nao_dirigida(0, 2) -> M[0][2]=1, M[2][0]=1",
                    "add_nao_dirigida(2, 3) -> M[2][3]=1, M[3][2]=1"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"espaco": "16 celulas (V^2)"},
                        "note": "Matriz inicialmente sem arestas.",
                        "grid": [
                            ["0", "0", "0", "0"],
                            ["0", "0", "0", "0"],
                            ["0", "0", "0", "0"],
                            ["0", "0", "0", "0"]
                        ],
                        "active2d": []
                    },
                    {
                        "line": 1,
                        "vars": {"aresta": "{0,1}"},
                        "note": "Em grafo não dirigido, marca tanto (0,1) quanto (1,0).",
                        "grid": [
                            ["0", "1", "0", "0"],
                            ["1", "0", "0", "0"],
                            ["0", "0", "0", "0"],
                            ["0", "0", "0", "0"]
                        ],
                        "active2d": [[0, 1], [1, 0]]
                    },
                    {
                        "line": 2,
                        "vars": {"aresta": "{0,2}"},
                        "note": "Marca (0,2) e (2,0).",
                        "grid": [
                            ["0", "1", "1", "0"],
                            ["1", "0", "0", "0"],
                            ["1", "0", "0", "0"],
                            ["0", "0", "0", "0"]
                        ],
                        "active2d": [[0, 2], [2, 0]]
                    },
                    {
                        "line": 3,
                        "vars": {"aresta": "{2,3}", "|E|": "3"},
                        "note": "Marca (2,3) e (3,2). Consulta de aresta é O(1), mas há 10 zeros ociosos.",
                        "grid": [
                            ["0", "1", "1", "0"],
                            ["1", "0", "0", "0"],
                            ["1", "0", "0", "1"],
                            ["0", "0", "1", "0"]
                        ],
                        "active2d": [[2, 3], [3, 2]]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-6-10",
        "num": "6.10",
        "title": "Busca em Largura (BFS): Camadas e Caminho Mínimo Sem Peso",
        "pdfRef": "Cormen 3ª ed. Cap. 22 (22.2, pp. 487-493); Ziviani Cap. 7 (7.4, pp. 537-544)",
        "summary": "Explora o grafo em ondas concêntricas a partir de uma origem s usando uma Fila (FIFO), descobrindo a distância mínima em número de arestas em grafos não ponderados em O(V + E).",
        "conceptHtml": (
            "<p><strong>Busca em Largura (BFS — Breadth-First Search):</strong> a partir de um vértice origem <code>s</code>, visita primeiro todos os vértices à distância <code>1</code> de <code>s</code>, depois todos à distância <code>2</code>, e assim por diante, mantendo uma <strong>Fila (FIFO)</strong> de vértices descobertos.</p>"
            "<ul>"
            "<li><strong>Cores clássicas (Cormen):</strong> <em>Branco</em> (não descoberto), <em>Cinza</em> (na fila, fronteira) e <em>Preto</em> (todos os vizinhos já explorados). Marcar como visitado/cinza <strong>no momento do enfileiramento</strong> (e não apenas ao desenfileirar) evita enfileirar o mesmo vértice várias vezes!</li>"
            "<li><strong>Propriedade Fundamental:</strong> em grafos não ponderados (ou de pesos unitários), o primeiro momento em que a BFS alcança qualquer vértice <code>v</code> garante o <strong>caminho mínimo em número de arestas</strong> <code>dist[v]</code> a partir de <code>s</code>, construindo uma <em>árvore BFS</em> via vetor <code>pai[v]</code>.</li>"
            "<li><strong>Complexidade:</strong> <code>O(|V| + |E|)</code> com Lista de Adjacência e <code>O(|V|²)</code> com Matriz de Adjacência. Aplicações: menor número de saltos, teste de bipartição (2-coloração) e componentes conexos.</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

#define MAXV 5

void bfs(int mat[MAXV][MAXV], int n, int origem) {
    int dist[MAXV], visitado[MAXV];
    int fila[MAXV], ini = 0, fim = 0;

    for (int i = 0; i < n; i++) {
        dist[i] = -1;
        visitado[i] = 0;
    }

    visitado[origem] = 1; /* Marca ANTES de enfileirar */
    dist[origem] = 0;
    fila[fim++] = origem;

    while (ini < fim) {
        int u = fila[ini++];
        printf("Visitou %d (dist=%d)\\n", u, dist[u]);
        for (int v = 0; v < n; v++) {
            if (mat[u][v] && !visitado[v]) {
                visitado[v] = 1;
                dist[v] = dist[u] + 1;
                fila[fim++] = v;
            }
        }
    }
}

int main(void) {
    int g[MAXV][MAXV] = {
        {0, 1, 1, 0, 0},
        {1, 0, 0, 1, 0},
        {1, 0, 0, 1, 1},
        {0, 1, 1, 0, 1},
        {0, 0, 1, 1, 0}
    };
    bfs(g, 5, 0);
    return 0;
}""",
        "logicSteps": [
            "Inicializamos dist[] = -1 e visitado[] = 0 para todos os vértices.",
            "Marcamos visitado[origem] = 1 e dist[origem] = 0 logo antes de inserir na fila.",
            "A cada remoção u = fila[ini++], examinamos seus vizinhos v não visitados, atualizamos dist[v] = dist[u] + 1, marcamos visitado[v] = 1 e enfileiramos v."
        ],
        "pitfall": (
            "Marcar <code>visitado[u] = 1</code> somente ao <strong>retirar</strong> <code>u</code> da fila (em vez de ao enfileirar): isso faz um mesmo vértice entrar múltiplas vezes na fila e corrompe a complexidade. Também não use BFS diretamente para caminhos mínimos em grafos <strong>ponderados</strong> com pesos diferentes (aí exige Dijkstra)."
        ),
        "memoryDiagram": {
            "caption": "Camadas da BFS partindo do vértice 0: dist[0]=0, vizinhos diretos 1 e 2 têm dist=1, e 3 e 4 têm dist=2.",
            "cells": [
                {"idx": 0, "addr": "v=0", "val": "dist = 0", "tag": "Camada 0 (origem)", "active": True},
                {"idx": 1, "addr": "v=1", "val": "dist = 1", "tag": "Camada 1 (pai=0)"},
                {"idx": 2, "addr": "v=2", "val": "dist = 1", "tag": "Camada 1 (pai=0)"},
                {"idx": 3, "addr": "v=3", "val": "dist = 2", "tag": "Camada 2 (pai=1)"},
                {"idx": 4, "addr": "v=4", "val": "dist = 2", "tag": "Camada 2 (pai=2)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-10",
                "tabLabel": "BFS por Camadas",
                "badge": "1D • Fila FIFO",
                "title": "Execução da BFS a partir do vértice 0",
                "desc": "Acompanhe o vetor dist[] evoluindo por ondas (0 -> 1,2 -> 3,4).",
                "kind": "1d",
                "codeLines": [
                    "Enfileira 0: dist[0]=0, Fila=[0]",
                    "Desenfileira 0: descobre 1 e 2 -> Fila=[1, 2]",
                    "Desenfileira 1: descobre 3 (via 1) -> Fila=[2, 3]",
                    "Desenfileira 2: descobre 4 (3 ja visitado!) -> Fila=[3, 4]",
                    "Desenfileira 3 e 4: Fila vazia, BFS encerrada"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"fila": "[0]", "atual": "0"},
                        "note": "Origem 0 marcada com distância 0.",
                        "cells": [
                            {"idx": 0, "label": "d[0]", "val": "0", "active": True},
                            {"idx": 1, "label": "d[1]", "val": "-1", "active": False},
                            {"idx": 2, "label": "d[2]", "val": "-1", "active": False},
                            {"idx": 3, "label": "d[3]", "val": "-1", "active": False},
                            {"idx": 4, "label": "d[4]", "val": "-1", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"fila": "[1, 2]", "atual": "0"},
                        "note": "Vizinhos de 0 (vértices 1 e 2) recebem dist = 1 e entram na fila.",
                        "cells": [
                            {"idx": 0, "label": "d[0]", "val": "0", "active": False},
                            {"idx": 1, "label": "d[1]", "val": "1", "state": "modified"},
                            {"idx": 2, "label": "d[2]", "val": "1", "state": "modified"},
                            {"idx": 3, "label": "d[3]", "val": "-1", "active": False},
                            {"idx": 4, "label": "d[4]", "val": "-1", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"fila": "[2, 3]", "atual": "1"},
                        "note": "Vértice 1 descobre 3 com dist = dist[1] + 1 = 2.",
                        "cells": [
                            {"idx": 0, "label": "d[0]", "val": "0", "active": False},
                            {"idx": 1, "label": "d[1]", "val": "1", "active": True},
                            {"idx": 2, "label": "d[2]", "val": "1", "active": False},
                            {"idx": 3, "label": "d[3]", "val": "2", "state": "modified"},
                            {"idx": 4, "label": "d[4]", "val": "-1", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"fila": "[3, 4]", "atual": "2"},
                        "note": "Vértice 2 ignora 3 (já visitado!) e descobre 4 com dist = 2.",
                        "cells": [
                            {"idx": 0, "label": "d[0]", "val": "0", "active": False},
                            {"idx": 1, "label": "d[1]", "val": "1", "active": False},
                            {"idx": 2, "label": "d[2]", "val": "1", "active": True},
                            {"idx": 3, "label": "d[3]", "val": "2", "active": False},
                            {"idx": 4, "label": "d[4]", "val": "2", "state": "modified"}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"fila": "[]", "status": "fim"},
                        "note": "Todos os vértices alcançáveis tiveram sua menor distância calculada.",
                        "cells": [
                            {"idx": 0, "label": "d[0]", "val": "0", "active": False},
                            {"idx": 1, "label": "d[1]", "val": "1", "active": False},
                            {"idx": 2, "label": "d[2]", "val": "1", "active": False},
                            {"idx": 3, "label": "d[3]", "val": "2", "active": False},
                            {"idx": 4, "label": "d[4]", "val": "2", "active": False}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-6-11",
        "num": "6.11",
        "title": "Busca em Profundidade (DFS), Detecção de Ciclos e Ordenação Topológica",
        "pdfRef": "Cormen 3ª ed. Cap. 22 (22.3-22.4, pp. 493-504); Ziviani Cap. 7 (7.3 & 7.5, pp. 527-536, 545-548)",
        "summary": "Exploração em profundidade usando recursão ou Pilha (LIFO), classificação de arestas com 3 estados (Branco/Cinza/Preto) para detectar ciclos em dígrafos e ordenação topológica em DAGs.",
        "conceptHtml": (
            "<p><strong>Busca em Profundidade (DFS — Depth-First Search):</strong> avança o máximo possível por um ramo antes de retroceder (<em>backtracking</em>), utilizando a pilha de recursão (ou uma pilha explícita) em tempo <code>O(|V| + |E|)</code>.</p>"
            "<ul>"
            "<li><strong>Detecção de Ciclos com 3 Cores:</strong> <code>0 = BRANCO</code> (não visitado), <code>1 = CINZA</code> (ativo na pilha de recursão atual) e <code>2 = PRETO</code> (subárvore totalmente finalizada). Um dígrafo possui ciclo <strong>se e somente se</strong> a DFS encontrar uma <em>aresta de retorno</em> apontando para um vértice <strong>CINZA</strong>!</li>"
            "<li><strong>Ordenação Topológica:</strong> dada uma rede de dependências sem ciclos (<strong>DAG</strong>), produz uma permutação linear dos vértices onde para todo arco <code>u → v</code>, <code>u</code> aparece antes de <code>v</code>. Basta executar a DFS e inserir cada vértice no <strong>início</strong> de uma lista (ou empilhar e inverter) quando ele fica <strong>PRETO</strong> (ordem decrescente do tempo de término <code>f[u]</code>), ou usar o <em>algoritmo de Kahn</em> (fila de grau de entrada 0).</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

#define N 4
/* 0 = BRANCO, 1 = CINZA (na pilha), 2 = PRETO (finalizado) */
int cor[N];
int ordem_topo[N], topo_idx;

int dfs_visit(int g[N][N], int u) {
    cor[u] = 1; /* CINZA */
    for (int v = 0; v < N; v++) {
        if (g[u][v]) {
            if (cor[v] == 1) return 1; /* Aresta de retorno -> CICLO! */
            if (cor[v] == 0) {
                if (dfs_visit(g, v)) return 1;
            }
        }
    }
    cor[u] = 2; /* PRETO */
    ordem_topo[--topo_idx] = u; /* Registra em ordem inversa de termino */
    return 0;
}

int main(void) {
    /* DAG: 0->1, 0->2, 1->3, 2->3 */
    int g[N][N] = {
        {0, 1, 1, 0},
        {0, 0, 0, 1},
        {0, 0, 0, 1},
        {0, 0, 0, 0}
    };
    topo_idx = N;
    int tem_ciclo = 0;
    for (int i = 0; i < N; i++) {
        if (cor[i] == 0 && dfs_visit(g, i)) tem_ciclo = 1;
    }
    if (tem_ciclo) printf("Ciclo detectado!\\n");
    else {
        printf("Ordem topologica: ");
        for (int i = 0; i < N; i++) printf("%d ", ordem_topo[i]);
        printf("\\n");
    }
    return 0;
}""",
        "logicSteps": [
            "Ao entrar em u, marcamos cor[u] = 1 (CINZA) indicando que u está ativo na pilha de chamadas.",
            "Se um vizinho v já estiver CINZA (cor[v] == 1), encontramos uma aresta de retorno e concluímos imediatamente que há ciclo.",
            "Quando todos os vizinhos de u terminam, cor[u] vira 2 (PRETO) e u é gravado de trás para a frente em ordem_topo[--topo_idx]."
        ],
        "pitfall": (
            "Usar apenas 2 estados (visitado / não visitado) para detectar ciclo em <strong>dígrafos</strong>! Em um dígrafo, encontrar um vértice já finalizado (PRETO) via outro caminho (ex.: <code>0→1→3</code> e <code>0→2→3</code>) é uma aresta cruzada/avanço, <strong>NÃO é ciclo</strong>. Ciclo em dígrafo exige encontrar vértice <strong>CINZA</strong>."
        ),
        "memoryDiagram": {
            "caption": "Ordem de finalização da DFS no DAG (0→1, 0→2, 1→3, 2→3): 3 termina primeiro e ocupa o último slot.",
            "cells": [
                {"idx": 0, "addr": "topo[0]", "val": "0", "tag": "Último a terminar (pré-req global)"},
                {"idx": 1, "addr": "topo[1]", "val": "2", "tag": "Terminou após 3"},
                {"idx": 2, "addr": "topo[2]", "val": "1", "tag": "Terminou após 3"},
                {"idx": 3, "addr": "topo[3]", "val": "3", "tag": "1º a virar PRETO"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-11",
                "tabLabel": "DFS 3 Cores",
                "badge": "1D • Pilha & Cores",
                "title": "DFS com detecção de ciclo e ordenação topológica",
                "desc": "Observe os estados BRANCO(0) -> CINZA(1) -> PRETO(2) ao explorar o DAG.",
                "kind": "1d",
                "codeLines": [
                    "Inicia em 0: cor[0]=CINZA",
                    "Visita 1 -> visita 3: todos CINZA na pilha [0,1,3]",
                    "3 sem saida -> cor[3]=PRETO (topo[3]=3)",
                    "1 volta -> cor[1]=PRETO (topo[2]=1)",
                    "0 visita 2 (3 ja PRETO, sem ciclo!) -> finaliza 2 e 0"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"pilha": "[0]", "tempo": "1"},
                        "note": "Vértice 0 entra na pilha como CINZA.",
                        "cells": [
                            {"idx": 0, "label": "cor[0]", "val": "CINZA", "active": True},
                            {"idx": 1, "label": "cor[1]", "val": "BRANCO", "active": False},
                            {"idx": 2, "label": "cor[2]", "val": "BRANCO", "active": False},
                            {"idx": 3, "label": "cor[3]", "val": "BRANCO", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"pilha": "[0, 1, 3]", "tempo": "3"},
                        "note": "DFS mergulha em 1 e depois em 3; os três estão CINZA simultaneamente.",
                        "cells": [
                            {"idx": 0, "label": "cor[0]", "val": "CINZA", "active": False},
                            {"idx": 1, "label": "cor[1]", "val": "CINZA", "active": False},
                            {"idx": 2, "label": "cor[2]", "val": "BRANCO", "active": False},
                            {"idx": 3, "label": "cor[3]", "val": "CINZA", "active": True}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"pilha": "[0, 1]", "topo": "[_,_,_,3]"},
                        "note": "Vértice 3 não tem vizinhos, vira PRETO e vai para o fim da ordem topológica.",
                        "cells": [
                            {"idx": 0, "label": "cor[0]", "val": "CINZA", "active": False},
                            {"idx": 1, "label": "cor[1]", "val": "CINZA", "active": True},
                            {"idx": 2, "label": "cor[2]", "val": "BRANCO", "active": False},
                            {"idx": 3, "label": "cor[3]", "val": "PRETO", "state": "modified"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"pilha": "[0]", "topo": "[_,_,1,3]"},
                        "note": "Vértice 1 encerra seus arcos, vira PRETO e ocupa topo[2].",
                        "cells": [
                            {"idx": 0, "label": "cor[0]", "val": "CINZA", "active": True},
                            {"idx": 1, "label": "cor[1]", "val": "PRETO", "state": "modified"},
                            {"idx": 2, "label": "cor[2]", "val": "BRANCO", "active": False},
                            {"idx": 3, "label": "cor[3]", "val": "PRETO", "active": False}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"pilha": "[]", "topo": "[0,2,1,3]"},
                        "note": "2 vê 3 como PRETO (não é ciclo!), termina como PRETO, e 0 encerra por último.",
                        "cells": [
                            {"idx": 0, "label": "cor[0]", "val": "PRETO", "state": "modified"},
                            {"idx": 1, "label": "cor[1]", "val": "PRETO", "active": False},
                            {"idx": 2, "label": "cor[2]", "val": "PRETO", "state": "modified"},
                            {"idx": 3, "label": "cor[3]", "val": "PRETO", "active": False}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-6-12",
        "num": "6.12",
        "title": "Árvore Geradora Mínima (MST): Algoritmos de Prim e Kruskal",
        "pdfRef": "Cormen 3ª ed. Cap. 23 (23.1-23.2, pp. 511-522); Ziviani Cap. 7 (7.7.1-7.7.3, pp. 557-574)",
        "summary": "Construção gulosa da árvore geradora de custo mínimo (|V|-1 arestas) em grafos conexos ponderados não dirigidos: Kruskal ordena arestas e evita ciclos com Union-Find; Prim expande a árvore a partir de um vértice.",
        "conceptHtml": (
            "<p>Dado um grafo conexo não dirigido e ponderado <code>G = (V, E)</code>, uma <strong>Árvore Geradora Mínima (MST)</strong> é um subgrafo acíclico que conecta todos os <code>|V|</code> vértices usando exatamente <code>|V| - 1</code> arestas e minimizando a soma total dos pesos.</p>"
            "<ul>"
            "<li><strong>Algoritmo de Kruskal (baseado em arestas):</strong> ordena todas as arestas em ordem crescente de peso e percorre a lista adicionando uma aresta <code>(u, v)</code> à MST sempre que <code>u</code> e <code>v</code> estiverem em componentes diferentes (verificado e unido via <strong>Union-Find / Disjoint-Set</strong> com compressão de caminho e união por posto). Complexidade: <code>O(|E| log |E|) = O(|E| log |V|)</code>. Excelente para grafos <em>esparsos</em>.</li>"
            "<li><strong>Algoritmo de Prim (baseado em vértices):</strong> cresce uma única árvore a partir de uma raiz arbitrária <code>r</code>, escolhendo a cada passo a aresta mais barata que cruza o corte entre vértices já na MST e vértices ainda fora. Complexidade: <code>O(|V|²)</code> em matriz/vetor simples (ótimo para grafos <em>densos</em>) ou <code>O((|V|+|E|) log |V|)</code> com heap binário.</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

typedef struct { int u, v, w; } Aresta;

int find_set(int pai[], int x) {
    if (pai[x] != x) pai[x] = find_set(pai, pai[x]); /* Path compression */
    return pai[x];
}

void kruskal(Aresta arestas[], int m, int n) {
    /* Ordena arestas por peso (Insertion Sort simples para didatica) */
    for (int i = 1; i < m; i++) {
        Aresta ch = arestas[i];
        int j = i - 1;
        while (j >= 0 && arestas[j].w > ch.w) {
            arestas[j + 1] = arestas[j];
            j--;
        }
        arestas[j + 1] = ch;
    }
    int pai[10];
    for (int i = 0; i < n; i++) pai[i] = i;

    int custo_mst = 0, escolhidas = 0;
    for (int i = 0; i < m && escolhidas < n - 1; i++) {
        int ru = find_set(pai, arestas[i].u);
        int rv = find_set(pai, arestas[i].v);
        if (ru != rv) {
            pai[ru] = rv;
            custo_mst += arestas[i].w;
            escolhidas++;
            printf("Aresta MST: (%d, %d) w=%d\\n", arestas[i].u, arestas[i].v, arestas[i].w);
        }
    }
    printf("Custo total MST = %d\\n", custo_mst);
}

int main(void) {
    Aresta e[5] = {{0,1,4}, {0,2,1}, {1,2,2}, {1,3,5}, {2,3,3}};
    kruskal(e, 5, 4);
    return 0;
}""",
        "logicSteps": [
            "Kruskal primeiro ordena as arestas pelo menor peso w.",
            "Inicializa a estrutura Union-Find com cada vértice sendo seu próprio representante (pai[i] = i).",
            "Para cada aresta em ordem crescente, verifica find_set(u) != find_set(v): se forem de componentes distintos, une-os e soma o peso à MST; caso contrário, descarta para evitar ciclo.",
            "O algoritmo para assim que exatamente n - 1 arestas forem selecionadas."
        ],
        "pitfall": (
            "Confundir <strong>MST (Prim/Kruskal)</strong> com <strong>Caminho Mínimo (Dijkstra)</strong>! A MST minimiza a <em>soma total das arestas da rede inteira</em>, mas o caminho entre dois vértices específicos na MST pode ser maior que o menor caminho encontrado por Dijkstra."
        ),
        "memoryDiagram": {
            "caption": "Kruskal com Union-Find em 4 vértices: arestas escolhidas (0,2)=1, (1,2)=2, (2,3)=3; aresta (0,1)=4 forma ciclo e é descartada.",
            "cells": [
                {"idx": 0, "addr": "1º", "val": "(0,2) w=1", "tag": "Aceita | comp {0,2}", "active": True},
                {"idx": 1, "addr": "2º", "val": "(1,2) w=2", "tag": "Aceita | comp {0,1,2}", "active": True},
                {"idx": 2, "addr": "3º", "val": "(2,3) w=3", "tag": "Aceita | comp {0,1,2,3} (V-1)", "active": True},
                {"idx": 3, "addr": "4º", "val": "(0,1) w=4", "tag": "Descartada (find(0)==find(1))", "state": "eof"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-12",
                "tabLabel": "Kruskal Union-Find",
                "badge": "1D • Guloso",
                "title": "Evolução dos representantes pai[] no algoritmo de Kruskal",
                "desc": "Acompanhe como os componentes se fundem até formar uma única árvore geradora.",
                "kind": "1d",
                "codeLines": [
                    "Inicial: pai = [0, 1, 2, 3]",
                    "Aresta (0,2) w=1: find(0)!=find(2) -> une 0 e 2",
                    "Aresta (1,2) w=2: find(1)!=find(2) -> une 1 ao grupo",
                    "Aresta (2,3) w=3: find(2)!=find(3) -> une 3 (3 arestas = fim!)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"custo": "0", "arestas": "0/3"},
                        "note": "Cada vértice começa em seu próprio conjunto disjunto.",
                        "cells": [
                            {"idx": 0, "label": "pai[0]", "val": "0", "active": False},
                            {"idx": 1, "label": "pai[1]", "val": "1", "active": False},
                            {"idx": 2, "label": "pai[2]", "val": "2", "active": False},
                            {"idx": 3, "label": "pai[3]", "val": "3", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"custo": "1", "arestas": "1/3"},
                        "note": "Menor aresta (0,2) w=1 é aceita; representante de 0 vira 2.",
                        "cells": [
                            {"idx": 0, "label": "pai[0]", "val": "2", "state": "modified"},
                            {"idx": 1, "label": "pai[1]", "val": "1", "active": False},
                            {"idx": 2, "label": "pai[2]", "val": "2", "active": True},
                            {"idx": 3, "label": "pai[3]", "val": "3", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"custo": "3", "arestas": "2/3"},
                        "note": "Segunda menor (1,2) w=2 é aceita; representante de 1 vira 2.",
                        "cells": [
                            {"idx": 0, "label": "pai[0]", "val": "2", "active": False},
                            {"idx": 1, "label": "pai[1]", "val": "2", "state": "modified"},
                            {"idx": 2, "label": "pai[2]", "val": "2", "active": True},
                            {"idx": 3, "label": "pai[3]", "val": "3", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"custo": "6", "arestas": "3/3"},
                        "note": "(2,3) w=3 une o último vértice. Total = 3 arestas (V-1), custo MST = 6!",
                        "cells": [
                            {"idx": 0, "label": "pai[0]", "val": "3", "active": False},
                            {"idx": 1, "label": "pai[1]", "val": "2", "active": False},
                            {"idx": 2, "label": "pai[2]", "val": "3", "state": "modified"},
                            {"idx": 3, "label": "pai[3]", "val": "3", "active": True}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-6-13",
        "num": "6.13",
        "title": "Caminhos Mínimos de Fonte Única: Algoritmo de Dijkstra",
        "pdfRef": "Cormen 3ª ed. Cap. 24 (24.3, pp. 537-542); Ziviani Cap. 7 (7.8, pp. 575-588)",
        "summary": "Algoritmo guloso para caminhos mínimos de uma origem s até todos os demais vértices em grafos com pesos NÃO negativos (w >= 0), baseado em relaxamento de arestas e seleção da menor estimativa aberta.",
        "conceptHtml": (
            "<p><strong>Algoritmo de Dijkstra (Edsger Dijkstra, 1959):</strong> resolve o problema do <em>caminho mínimo de fonte única</em> em grafos (dirigidos ou não) onde todas as arestas possuem <strong>pesos não negativos</strong> (<code>w(u, v) ≥ 0</code>).</p>"
            "<ul>"
            "<li><strong>Relaxamento:</strong> para uma aresta <code>(u, v)</code> de peso <code>w</code>, se <code>dist[u] + w &lt; dist[v]</code>, atualizamos <code>dist[v] = dist[u] + w</code> e <code>pai[v] = u</code>.</li>"
            "<li><strong>Escolha Gulosa:</strong> a cada passo, seleciona-se o vértice aberto <code>u</code> com menor <code>dist[u]</code> atual e fecha-o (marca como definitivo). Como não há pesos negativos, nenhum caminho futuro passando por outros vértices abertos poderá reduzir <code>dist[u]</code>!</li>"
            "<li><strong>Complexidade:</strong> <code>O(|V|²)</code> usando busca linear pelo mínimo (bom para matriz densa), ou <code>O((|V| + |E|) log |V|)</code> com Fila de Prioridade (Min-Heap). Com arestas negativas, Dijkstra pode falhar — deve-se usar <em>Bellman-Ford</em> em <code>O(|V|·|E|)</code>.</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

#define V 4
#define INF 999999

void dijkstra(int g[V][V], int origem) {
    int dist[V], fechado[V];
    for (int i = 0; i < V; i++) {
        dist[i] = INF;
        fechado[i] = 0;
    }
    dist[origem] = 0;

    for (int passo = 0; passo < V; passo++) {
        int u = -1;
        for (int i = 0; i < V; i++) {
            if (!fechado[i] && (u == -1 || dist[i] < dist[u])) {
                u = i;
            }
        }
        if (u == -1 || dist[u] == INF) break;
        fechado[u] = 1;

        for (int v = 0; v < V; v++) {
            if (g[u][v] > 0 && !fechado[v]) {
                if (dist[u] + g[u][v] < dist[v]) {
                    dist[v] = dist[u] + g[u][v];
                }
            }
        }
    }
    for (int i = 0; i < V; i++) printf("dist[%d] = %d\\n", i, dist[i]);
}

int main(void) {
    int g[V][V] = {
        {0, 10, 3, 0},
        {0,  0, 0, 2},
        {0,  4, 0, 8},
        {0,  0, 0, 0}
    };
    dijkstra(g, 0);
    return 0;
}""",
        "logicSteps": [
            "dist[] inicia com INF para todos os vértices exceto dist[origem] = 0.",
            "Em cada iteração, selecionamos o vértice não fechado u com menor dist[u] e o fechamos definitivamente.",
            "Relaxamos cada vizinho v de u: se dist[u] + g[u][v] < dist[v], atualizamos dist[v] (no exemplo, caminho 0->2->1 custa 3+4=7, vencendo 0->1 que custava 10!)."
        ],
        "pitfall": (
            "Aplicar Dijkstra em grafos com <strong>arestas de peso negativo</strong>! Como Dijkstra fecha um vértice assumindo que seu custo não pode mais diminuir, uma aresta negativa posterior pode invalidar uma distância já fechada (para pesos negativos, use Bellman-Ford)."
        ),
        "memoryDiagram": {
            "caption": "Dijkstra a partir de 0: vértice 1 é relaxado para 10 via (0->1) e depois melhorado para 7 via (0->2->1).",
            "cells": [
                {"idx": 0, "addr": "dist[0]", "val": "0",  "tag": "Fechado (origem)"},
                {"idx": 1, "addr": "dist[1]", "val": "7",  "tag": "Melhorado: 0->2->1 (3+4)"},
                {"idx": 2, "addr": "dist[2]", "val": "3",  "tag": "Fechado (1º menor)"},
                {"idx": 3, "addr": "dist[3]", "val": "9",  "tag": "Via 0->2->1->3 (7+2 < 3+8)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-13",
                "tabLabel": "Relaxamento Dijkstra",
                "badge": "1D • Caminho Mínimo",
                "title": "Rastreamento de dist[] com relaxamento guloso",
                "desc": "Veja como 0->2->1 (peso 7) supera a aresta direta 0->1 (peso 10).",
                "kind": "1d",
                "codeLines": [
                    "Inicio: dist = [0, INF, INF, INF]",
                    "Fecha u=0 (dist=0): relaxa 1->10 e 2->3",
                    "Fecha u=2 (dist=3): relaxa 1->7 (3+4<10!) e 3->11",
                    "Fecha u=1 (dist=7): relaxa 3->9 (7+2<11!)",
                    "Fecha u=3 (dist=9): todos fechados"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"u": "-", "fechados": "{}"},
                        "note": "Origem 0 com distância 0; demais vértices em INF.",
                        "cells": [
                            {"idx": 0, "label": "d[0]", "val": "0", "active": True},
                            {"idx": 1, "label": "d[1]", "val": "INF", "active": False},
                            {"idx": 2, "label": "d[2]", "val": "INF", "active": False},
                            {"idx": 3, "label": "d[3]", "val": "INF", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"u": "0", "fechados": "{0}"},
                        "note": "Fecha 0: dist[1]=10 e dist[2]=3.",
                        "cells": [
                            {"idx": 0, "label": "d[0]", "val": "0", "active": False},
                            {"idx": 1, "label": "d[1]", "val": "10", "state": "modified"},
                            {"idx": 2, "label": "d[2]", "val": "3", "state": "modified"},
                            {"idx": 3, "label": "d[3]", "val": "INF", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"u": "2", "fechados": "{0, 2}"},
                        "note": "Menor aberto é 2 (dist=3). Relaxa 1 para 3+4=7 e 3 para 3+8=11.",
                        "cells": [
                            {"idx": 0, "label": "d[0]", "val": "0", "active": False},
                            {"idx": 1, "label": "d[1]", "val": "7", "state": "modified"},
                            {"idx": 2, "label": "d[2]", "val": "3", "active": True},
                            {"idx": 3, "label": "d[3]", "val": "11", "state": "modified"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"u": "1", "fechados": "{0, 2, 1}"},
                        "note": "Menor aberto é 1 (dist=7). Relaxa 3 para 7+2=9!",
                        "cells": [
                            {"idx": 0, "label": "d[0]", "val": "0", "active": False},
                            {"idx": 1, "label": "d[1]", "val": "7", "active": True},
                            {"idx": 2, "label": "d[2]", "val": "3", "active": False},
                            {"idx": 3, "label": "d[3]", "val": "9", "state": "modified"}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"u": "3", "fechados": "{0,1,2,3}"},
                        "note": "Caminhos mínimos definitivos: [0, 7, 3, 9].",
                        "cells": [
                            {"idx": 0, "label": "d[0]", "val": "0", "active": False},
                            {"idx": 1, "label": "d[1]", "val": "7", "active": False},
                            {"idx": 2, "label": "d[2]", "val": "3", "active": False},
                            {"idx": 3, "label": "d[3]", "val": "9", "active": False}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-6-14",
        "num": "6.14",
        "title": "Compressão de Dados: Taxa de Compressão e Run-Length Encoding (RLE)",
        "pdfRef": "Drozdek 4ª ed. Cap. 11 (11.1 & 11.3, pp. 608-610, 624-625); Ziviani Cap. 8 (8.2-8.2.1, pp. 658-662)",
        "summary": "Fundamentos da compressão sem perdas (lossless): cálculo de taxa e razão de compressão, e o algoritmo Run-Length Encoding (RLE) que substitui sequências repetidas por pares (contagem, símbolo).",
        "conceptHtml": (
            "<p><strong>Compressão de Dados</strong> busca representar a mesma informação (<em>compressão sem perdas / lossless</em>, obrigatória para texto, executáveis e código-fonte) ou uma aproximação aceitável (<em>com perdas / lossy</em>, como JPEG e MP3) utilizando menos bits.</p>"
            "<ul>"
            "<li><strong>Métricas Principais:</strong> seja <code>S_orig</code> o tamanho original e <code>S_comp</code> o tamanho comprimido. A <strong>razão de compressão</strong> é <code>S_orig / S_comp</code> (ex.: 4:1), e a <strong>economia de espaço</strong> (ou taxa de redução) é <code>1 - (S_comp / S_orig)</code> (ex.: 75%).</li>"
            "<li><strong>Run-Length Encoding (RLE):</strong> substitui sequências contíguas de símbolos idênticos (<em>runs</em>) por sua contagem e o símbolo, ex.: <code>AAAAABBBCC</code> → <code>5A3B2C</code>.</li>"
            "<li><strong>Onde brilha e onde falha:</strong> excelente em imagens monocromáticas, faxes e planilhas esparsas com longas repetições; <strong>piora o tamanho (expansão!)</strong> em texto sem repetições consecutivas, como <code>ABCDE</code> → <code>1A1B1C1D1E</code> (dobra o tamanho!).</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <string.h>

void comprimir_rle(const char *src) {
    int n = (int)strlen(src);
    int i = 0;
    while (i < n) {
        char atual = src[i];
        int cont = 1;
        while (i + cont < n && src[i + cont] == atual) {
            cont++;
        }
        printf("%d%c", cont, atual);
        i += cont;
    }
    printf("\\n");
}

int main(void) {
    const char *texto = "AAAAABBBCCCCCCCCDD";
    printf("Original (%zu bytes): %s\\n", strlen(texto), texto);
    printf("RLE: ");
    comprimir_rle(texto);
    return 0;
}""",
        "logicSteps": [
            "O índice i marca o início de cada sequência (run) de caracteres idênticos.",
            "O laço interno conta quantos caracteres consecutivos são iguais a src[i], parando antes de ultrapassar n.",
            "Imprime o par (cont, atual) e salta i += cont diretamente para a próxima sequência distinta em tempo linear O(n)."
        ],
        "pitfall": (
            "Aplicar RLE simples em dados com alta entropia / sem repetições consecutivas (como <code>ABCDEF</code>): cada caractere vira <code>1A1B1C...</code>, causando <strong>expansão negativa</strong> (tamanho final maior que o original!). Além disso, em texto contendo dígitos numéricos, é preciso um caractere de escape ou formato binário para não confundir contagem com dado."
        ),
        "memoryDiagram": {
            "caption": "RLE em 'AAAAABBBCCCCCCCCDD': 18 bytes comprimidos em 8 bytes (5A3B8C2D) -> redução de 55,6%.",
            "cells": [
                {"idx": 0, "addr": "run 1", "val": "5A", "tag": "Substitui AAAAA (5 -> 2 bytes)"},
                {"idx": 1, "addr": "run 2", "val": "3B", "tag": "Substitui BBB (3 -> 2 bytes)"},
                {"idx": 2, "addr": "run 3", "val": "8C", "tag": "Substitui CCCCCCCC (8 -> 2 bytes)"},
                {"idx": 3, "addr": "run 4", "val": "2D", "tag": "Substitui DD (2 -> 2 bytes)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-14",
                "tabLabel": "Compressão RLE",
                "badge": "1D • O(n) Lossless",
                "title": "Varredura RLE em 'AAAABBCC'",
                "desc": "Acompanhe o cursor i saltando cada bloco repetido em O(n).",
                "kind": "1d",
                "codeLines": [
                    "Entrada: A A A A B B C C (8 bytes)",
                    "i=0: conta 4 'A's -> emite '4A', i=4",
                    "i=4: conta 2 'B's -> emite '2B', i=6",
                    "i=6: conta 2 'C's -> emite '2C', i=8 (fim)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"i": "0", "saida": "\"\""},
                        "note": "String original com 8 caracteres.",
                        "cells": [
                            {"idx": 0, "label": "0", "val": "A", "active": False},
                            {"idx": 1, "label": "1", "val": "A", "active": False},
                            {"idx": 2, "label": "2", "val": "A", "active": False},
                            {"idx": 3, "label": "3", "val": "A", "active": False},
                            {"idx": 4, "label": "4", "val": "B", "active": False},
                            {"idx": 5, "label": "5", "val": "B", "active": False},
                            {"idx": 6, "label": "6", "val": "C", "active": False},
                            {"idx": 7, "label": "7", "val": "C", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"i": "0->4", "cont": "4", "saida": "\"4A\""},
                        "note": "Bloco [0..3] possui 4 letras 'A'.",
                        "cells": [
                            {"idx": 0, "label": "0", "val": "A", "active": True},
                            {"idx": 1, "label": "1", "val": "A", "active": True},
                            {"idx": 2, "label": "2", "val": "A", "active": True},
                            {"idx": 3, "label": "3", "val": "A", "active": True},
                            {"idx": 4, "label": "4", "val": "B", "active": False},
                            {"idx": 5, "label": "5", "val": "B", "active": False},
                            {"idx": 6, "label": "6", "val": "C", "active": False},
                            {"idx": 7, "label": "7", "val": "C", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"i": "4->6", "cont": "2", "saida": "\"4A2B\""},
                        "note": "Bloco [4..5] possui 2 letras 'B'.",
                        "cells": [
                            {"idx": 0, "label": "0", "val": "A", "active": False},
                            {"idx": 1, "label": "1", "val": "A", "active": False},
                            {"idx": 2, "label": "2", "val": "A", "active": False},
                            {"idx": 3, "label": "3", "val": "A", "active": False},
                            {"idx": 4, "label": "4", "val": "B", "state": "modified"},
                            {"idx": 5, "label": "5", "val": "B", "state": "modified"},
                            {"idx": 6, "label": "6", "val": "C", "active": False},
                            {"idx": 7, "label": "7", "val": "C", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"i": "6->8", "cont": "2", "saida": "\"4A2B2C\""},
                        "note": "Bloco [6..7] emite '2C'. Saída final '4A2B2C' (6 bytes vs 8 originais).",
                        "cells": [
                            {"idx": 0, "label": "0", "val": "A", "active": False},
                            {"idx": 1, "label": "1", "val": "A", "active": False},
                            {"idx": 2, "label": "2", "val": "A", "active": False},
                            {"idx": 3, "label": "3", "val": "A", "active": False},
                            {"idx": 4, "label": "4", "val": "B", "active": False},
                            {"idx": 5, "label": "5", "val": "B", "active": False},
                            {"idx": 6, "label": "6", "val": "C", "state": "modified"},
                            {"idx": 7, "label": "7", "val": "C", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-6-15",
        "num": "6.15",
        "title": "Codificação de Huffman: Árvore de Prefixos Ótima e Decodificação",
        "pdfRef": "Cormen 3ª ed. Cap. 16 (16.3, pp. 357-364); Ziviani Cap. 8 (8.2.3, pp. 667-691); Drozdek 4ª ed. Cap. 11 (11.2, pp. 610-624)",
        "summary": "Algoritmo guloso ótimo para códigos de tamanho variável livres de prefixo: símbolos mais frequentes recebem códigos mais curtos construindo a árvore de baixo para cima com um Min-Heap.",
        "conceptHtml": (
            "<p><strong>Codificação de Huffman (David Huffman, 1952):</strong> atribui códigos binários de <strong>comprimento variável</strong> aos símbolos de acordo com sua frequência: símbolos muito frequentes ficam perto da raiz (códigos curtos, ex.: 1 bit) e raros ficam mais fundos.</p>"
            "<ul>"
            "<li><strong>Propriedade Livre de Prefixo (Prefix-Free):</strong> nenhum código é prefixo de outro, porque <em>somente as folhas</em> da árvore representam símbolos válidos! Isso torna a decodificação bit a bit unívoca e sem separadores.</li>"
            "<li><strong>Construção Gulosa (<code>O(C log C)</code> para <code>C</code> símbolos):</strong> coloque todos os <code>C</code> símbolos em uma Fila de Prioridade Mínima (Min-Heap). Repita <code>C - 1</code> vezes: extraia os dois nós de menor frequência <code>x</code> e <code>y</code>, crie um nó interno pai com frequência <code>freq(x) + freq(y)</code> ligando <code>x</code> à esquerda (bit <code>0</code>) e <code>y</code> à direita (bit <code>1</code>), e reinsira o pai no heap.</li>"
            "<li><strong>Custo Total em Bits:</strong> <code>B(T) = ∑ freq(c) · profundidade(c)</code>. É provadamente ótimo entre todos os códigos de prefixo estáticos.</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct NoHuff {
    char simbolo;
    int freq;
    struct NoHuff *esq, *dir;
} NoHuff;

NoHuff *novo_no(char s, int f, NoHuff *e, NoHuff *d) {
    NoHuff *no = (NoHuff *) malloc(sizeof(NoHuff));
    no->simbolo = s; no->freq = f; no->esq = e; no->dir = d;
    return no;
}

void imprimir_codigos(const NoHuff *r, char buf[], int prof) {
    if (!r) return;
    if (!r->esq && !r->dir) { /* Folha = simbolo valido */
        buf[prof] = '\\0';
        printf("'%c' (freq=%d): %s\\n", r->simbolo, r->freq, buf);
        return;
    }
    buf[prof] = '0';
    imprimir_codigos(r->esq, buf, prof + 1);
    buf[prof] = '1';
    imprimir_codigos(r->dir, buf, prof + 1);
}

int main(void) {
    /* Arvore Huffman ja combinada para A:45, B:13, C:12, D:16 */
    NoHuff *bc = novo_no('*', 25, novo_no('C', 12, NULL, NULL), novo_no('B', 13, NULL, NULL));
    NoHuff *bcd = novo_no('*', 41, novo_no('D', 16, NULL, NULL), bc);
    NoHuff *raiz = novo_no('*', 86, novo_no('A', 45, NULL, NULL), bcd);
    char buf[16];
    imprimir_codigos(raiz, buf, 0);
    return 0;
}""",
        "logicSteps": [
            "Cada nó armazena símbolo, frequência acumulada e ponteiros esq/dir; nós internos usam marcador '*' pois não emitem saída.",
            "imprimir_codigos percorre a árvore gravando '0' ao descer à esquerda e '1' ao descer à direita.",
            "Ao atingir uma folha (!r->esq && !r->dir), nenhum outro caminho passa por ela, garantindo a propriedade livre de prefixo."
        ],
        "pitfall": (
            "Colocar símbolos válidos em <strong>nós internos</strong> da árvore de Huffman ou confundir <code>O(n log n)</code> no texto com <code>O(C log C)</code> na árvore: se <code>A = 0</code> e <code>B = 01</code>, o código de <code>A</code> seria prefixo de <code>B</code>, tornando a decodificação ambígua!"
        ),
        "memoryDiagram": {
            "caption": "Códigos de Huffman gerados para A(45), D(16), C(12), B(13): soma de bits = 45*1 + 16*2 + 12*3 + 13*3 = 152 bits (contra 172 bits em 2 bits fixos).",
            "cells": [
                {"idx": 0, "addr": "A (45)", "val": "0",   "tag": "1 bit (mais frequente)", "active": True},
                {"idx": 1, "addr": "D (16)", "val": "10",  "tag": "2 bits"},
                {"idx": 2, "addr": "C (12)", "val": "110", "tag": "3 bits"},
                {"idx": 3, "addr": "B (13)", "val": "111", "tag": "3 bits"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-15",
                "tabLabel": "Min-Heap Huffman",
                "badge": "1D • Árvore Ótima",
                "title": "Fusão gulosa dos menores nós em Huffman",
                "desc": "Acompanhe o Min-Heap reduzindo de 4 folhas até 1 raiz com frequência total 86.",
                "kind": "1d",
                "codeLines": [
                    "Heap inicial: [C:12, B:13, D:16, A:45]",
                    "Funde C(12) + B(13) -> *(25); Heap: [D:16, *:25, A:45]",
                    "Funde D(16) + *(25) -> *(41); Heap: [*:41, A:45]",
                    "Funde *(41) + A(45) -> Raiz(86) concluida!"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"nos": "4", "passo": "inicial"},
                        "note": "Quatro folhas ordenadas por frequência no Min-Heap.",
                        "cells": [
                            {"idx": 0, "label": "min1", "val": "C:12", "active": True},
                            {"idx": 1, "label": "min2", "val": "B:13", "active": True},
                            {"idx": 2, "label": "3º",   "val": "D:16", "active": False},
                            {"idx": 3, "label": "4º",   "val": "A:45", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"nos": "3", "novo": "*:25"},
                        "note": "Extrai C:12 e B:13, cria nó interno *:25 e reinsere no heap.",
                        "cells": [
                            {"idx": 0, "label": "min1", "val": "D:16", "active": True},
                            {"idx": 1, "label": "min2", "val": "*:25", "state": "modified"},
                            {"idx": 2, "label": "3º",   "val": "A:45", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"nos": "2", "novo": "*:41"},
                        "note": "Extrai D:16 e *:25, cria nó interno *:41 e reinsere.",
                        "cells": [
                            {"idx": 0, "label": "min1", "val": "*:41", "state": "modified"},
                            {"idx": 1, "label": "min2", "val": "A:45", "active": True}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"nos": "1", "raiz": "86"},
                        "note": "Fusão final forma a raiz com soma 86. Árvore ótima pronta!",
                        "cells": [
                            {"idx": 0, "label": "raiz", "val": "*:86", "active": True}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-6-16",
        "num": "6.16",
        "title": "Quadro Comparativo Final (Estruturas x Operações x Complexidade)",
        "pdfRef": "Ziviani Cap. 4 (4.1.6, pp. 253-264) & Cap. 7-8; Cormen 3ª ed. Cap. 8, 22-24",
        "summary": "Síntese definitiva para prova: comparação assintótica de todos os algoritmos de ordenação (tempo, espaço, estabilidade), algoritmos de grafos (BFS, DFS, Prim, Kruskal, Dijkstra) e compressão.",
        "conceptHtml": (
            "<p>Para fechar a disciplina de <strong>Estrutura de Dados</strong>, saber escolher a estrutura ou algoritmo certo para cada restrição de tempo, memória e entrada é a competência central cobrada em provas e entrevistas:</p>"
            "<ul>"
            "<li><strong>Ordenação Elementar vs. Eficiente:</strong> use <em>Insertion Sort</em> para vetores pequenos (<code>n ≤ 20</code>) ou quase ordenados (<code>O(n)</code>); <em>Selection Sort</em> apenas quando o custo de movimentar registros dominar (<code>O(n)</code> trocas); <em>Merge Sort</em> quando precisar de estabilidade + pior caso garantido <code>O(n log n)</code>; <em>Quicksort</em> para máxima velocidade média em RAM (<code>O(n log n)</code>, boa localidade de cache); <em>Heapsort</em> quando precisar de <code>O(n log n)</code> no pior caso com memória extra estrita <code>O(1)</code>; e <em>Counting/Radix Sort</em> para chaves inteiras pequenas ou de tamanho fixo (<code>O(n + k)</code>).</li>"
            "<li><strong>Grafos:</strong> <em>BFS</em> encontra menor distância sem pesos (<code>O(V + E)</code>); <em>DFS</em> detecta ciclos (aresta para CINZA) e gera ordenação topológica em DAGs (<code>O(V + E)</code>); <em>Kruskal</em> (<code>O(E log V)</code>) e <em>Prim</em> (<code>O((V+E) log V)</code>) constroem MST; <em>Dijkstra</em> calcula menor caminho com pesos <code>w ≥ 0</code>.</li>"
            "<li><strong>Compressão:</strong> <em>RLE</em> comprime longas repetições em <code>O(n)</code>; <em>Huffman</em> gera árvore livre de prefixos ótima para frequências estáticas em <code>O(C log C)</code>.</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

typedef struct {
    const char *algoritmo;
    const char *melhor;
    const char *medio;
    const char *pior;
    const char *espaco;
    const char *estavel;
} ResumoSort;

int main(void) {
    ResumoSort tabela[6] = {
        {"Insertion Sort", "O(n)",       "O(n^2)",     "O(n^2)",     "O(1)",     "Sim"},
        {"Selection Sort", "O(n^2)",     "O(n^2)",     "O(n^2)",     "O(1)",     "Nao"},
        {"Merge Sort",     "O(n log n)", "O(n log n)", "O(n log n)", "O(n)",     "Sim"},
        {"Quicksort",      "O(n log n)", "O(n log n)", "O(n^2)",     "O(log n)", "Nao"},
        {"Heapsort",       "O(n log n)", "O(n log n)", "O(n log n)", "O(1)",     "Nao"},
        {"Counting Sort",  "O(n + k)",   "O(n + k)",   "O(n + k)",   "O(n + k)", "Sim"}
    };
    for (int i = 0; i < 6; i++) {
        printf("%-14s | Pior: %-9s | Espaco: %-8s | Estavel: %s\\n",
               tabela[i].algoritmo, tabela[i].pior, tabela[i].espaco, tabela[i].estavel);
    }
    return 0;
}""",
        "logicSteps": [
            "A struct ResumoSort consolida as cinco dimensões de avaliação de qualquer método de ordenação: melhor, médio, pior caso, espaço extra e estabilidade.",
            "Note que nenhum algoritmo de comparação simples reúne simultaneamente pior caso O(n log n), espaço O(1) e estabilidade (Timsort/Merge otimizado troca espaço por estabilidade; Heapsort troca estabilidade por espaço O(1)).",
            "Em grafos e compressão, o mesmo princípio de compromisso vale: Matriz O(V²) vs. Lista O(V+E), e RLE O(n) vs. Huffman O(C log C)."
        ],
        "pitfall": (
            "Decorar apenas a complexidade de tempo do caso médio e esquecer as restrições críticas: <strong>Quicksort</strong> pode degradar para <code>O(n²)</code>, <strong>Dijkstra</strong> falha com pesos negativos e <strong>RLE</strong> expande arquivos sem repetições consecutivas."
        ),
        "memoryDiagram": {
            "caption": "Matriz de decisão rápida: qual algoritmo escolher dado o requisito dominante do problema.",
            "cells": [
                {"idx": 0, "addr": "Estável + O(n log n)", "val": "Merge Sort", "tag": "Custo: O(n) espaço extra"},
                {"idx": 1, "addr": "In-Place + O(n log n) pior", "val": "Heapsort", "tag": "Instável, O(1) espaço"},
                {"idx": 2, "addr": "Menor distância w>=0", "val": "Dijkstra", "tag": "BFS se todos os pesos=1"},
                {"idx": 3, "addr": "Código prefixo ótimo", "val": "Huffman", "tag": "RLE se houver longas runs"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-6-16",
                "tabLabel": "Guia de Escolha",
                "badge": "1D • Síntese ED",
                "title": "Fluxo de decisão para escolha de algoritmos",
                "desc": "Percorra os critérios de seleção rápida entre Ordenação, Grafos e Compressão.",
                "kind": "1d",
                "codeLines": [
                    "Criterio 1: Chaves inteiras [0..k] pequenas? -> Counting/Radix O(n+k)",
                    "Criterio 2: Precisa pior caso O(n log n) E O(1) espaco? -> Heapsort",
                    "Criterio 3: Precisa estabilidade E O(n log n)? -> Merge Sort",
                    "Criterio 4: Caminho minimo sem pesos -> BFS | com pesos >=0 -> Dijkstra"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"dominio": "Ordenação Linear"},
                        "note": "Sem comparações: rompe Ω(n log n) quando o domínio das chaves é limitado.",
                        "cells": [
                            {"idx": 0, "label": "Linear", "val": "Counting/Radix", "active": True},
                            {"idx": 1, "label": "Espaço O(1)", "val": "Heapsort", "active": False},
                            {"idx": 2, "label": "Estável", "val": "Merge Sort", "active": False},
                            {"idx": 3, "label": "Grafos", "val": "BFS / Dijkstra", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"dominio": "Sistemas Embarcados"},
                        "note": "Memória estrita e garantia de pior caso apontam para Heapsort.",
                        "cells": [
                            {"idx": 0, "label": "Linear", "val": "Counting/Radix", "active": False},
                            {"idx": 1, "label": "Espaço O(1)", "val": "Heapsort", "active": True},
                            {"idx": 2, "label": "Estável", "val": "Merge Sort", "active": False},
                            {"idx": 3, "label": "Grafos", "val": "BFS / Dijkstra", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"dominio": "Multi-critério"},
                        "note": "Estabilidade preservando ordem de empates em Θ(n log n) garante Merge Sort.",
                        "cells": [
                            {"idx": 0, "label": "Linear", "val": "Counting/Radix", "active": False},
                            {"idx": 1, "label": "Espaço O(1)", "val": "Heapsort", "active": False},
                            {"idx": 2, "label": "Estável", "val": "Merge Sort", "active": True},
                            {"idx": 3, "label": "Grafos", "val": "BFS / Dijkstra", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"dominio": "Caminhos em Grafos"},
                        "note": "Sem pesos: BFS O(V+E). Pesos >= 0: Dijkstra O((V+E) log V).",
                        "cells": [
                            {"idx": 0, "label": "Linear", "val": "Counting/Radix", "active": False},
                            {"idx": 1, "label": "Espaço O(1)", "val": "Heapsort", "active": False},
                            {"idx": 2, "label": "Estável", "val": "Merge Sort", "active": False},
                            {"idx": 3, "label": "Grafos", "val": "BFS / Dijkstra", "active": True}
                        ]
                    }
                ]
            }
        ]
    },
])

MCQS_ED6 = [
    {
        "id": "ed-og-q1",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.1 Fundamentos de Ordenação",
        "level": "Básico",
        "title": "Estabilidade na ordenação de registros",
        "stem": "Um sistema acadêmico ordena uma lista de alunos primeiro por nome (ordem alfabética) e, em seguida, aplica um segundo algoritmo de ordenação pela nota final. Para que alunos com a mesma nota permaneçam em ordem alfabética, o segundo algoritmo deve obrigatoriamente ser:",
        "options": [
            "In-place",
            "Adaptativo",
            "Estável",
            "Baseado em partições recursivas",
            "Assintoticamente quadrático"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: apenas algoritmos estáveis preservam a ordem relativa prévia de chaves iguais.",
        "steps": [
            "Após a primeira ordenação por nome, os registros estão em ordem alfabética.",
            "Na segunda ordenação por nota, empates de nota ocorrem entre alunos diferentes; um algoritmo estável mantém a ordem anterior (alfabética) entre esses empatados."
        ],
        "optionExplanations": [
            "Incorreta: in-place refere-se ao uso de memória auxiliar O(1) ou O(log n), não à preservação de empates.",
            "Incorreta: adaptativo significa rodar mais rápido em entradas parcialmente ordenadas.",
            "Correta: estabilidade garante que se A aparece antes de B e chave(A) == chave(B), A continua antes de B.",
            "Incorreta: particionamentos como o Quicksort tradicional não preservam estabilidade.",
            "Incorreta: complexidade quadrática não tem relação com estabilidade (Selection Sort é O(n²) e instável)."
        ]
    },
    {
        "id": "ed-og-q2",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.1 Limite Inferior Ω(n log n)",
        "level": "Intermediário",
        "title": "Árvore de decisão e limite teórico",
        "stem": "Qual argumento matemático demonstra que nenhum algoritmo de ordenação baseado exclusivamente em comparações entre chaves pode ter complexidade de pior caso inferior a Ω(n log n)?",
        "options": [
            "O Teorema Mestre para recorrências lineares T(n) = T(n-1) + O(1).",
            "A árvore binária de decisão precisa ter ao menos n! folhas distintas, logo sua altura mínima h satisfaz 2^h >= n!, implicando h = Ω(n log n).",
            "Todo vetor em C ocupa memória contígua proporcional a n * sizeof(int).",
            "Algoritmos recursivos consomem pelo menos O(n) quadros na pilha.",
            "A soma dos graus de uma árvore com n nós é sempre 2(n - 1)."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: há n! permutações possíveis e cada comparação gera no máximo 2 ramos na árvore de decisão.",
        "steps": [
            "Cada execução de um algoritmo por comparações corresponde a um caminho da raiz até uma folha na árvore de decisão binária.",
            "Como qualquer das n! permutações pode ser a resposta correta, a árvore tem pelo menos n! folhas; logo h >= log2(n!) = Ω(n log n)."
        ],
        "optionExplanations": [
            "Incorreta: T(n) = T(n-1) + O(1) dá O(n), não Ω(n log n).",
            "Correta: 2^h >= n! leva por Stirling a h >= n log2(n) - O(n) = Ω(n log n).",
            "Incorreta: isso diz respeito à alocação de memória, não ao limite de comparações.",
            "Incorreta: recursão pode usar O(log n) de pilha e não justifica limite inferior de comparações.",
            "Incorreta: o lema do aperto de mãos em árvores não estabelece o limite inferior de ordenação."
        ]
    },
    {
        "id": "ed-og-q3",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.2 Selection Sort",
        "level": "Básico",
        "title": "Número de comparações e trocas no Selection Sort",
        "stem": "Ao executar o Selection Sort clássico sobre um vetor de 100 elementos já ordenado em ordem decrescente, quantas comparações entre elementos e no máximo quantas trocas são realizadas?",
        "options": [
            "100 comparações e 0 trocas.",
            "4.950 comparações e no máximo 99 trocas.",
            "4.950 comparações e 4.950 trocas.",
            "99 comparações e 99 trocas.",
            "1.000 comparações e 50 trocas."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: n(n-1)/2 = 100*99/2 = 4.950 comparações e no máximo n - 1 = 99 trocas.",
        "steps": [
            "Selection Sort sempre realiza (n-1) + (n-2) + ... + 1 = n(n-1)/2 = 4.950 comparações.",
            "Como faz apenas uma troca ao final de cada uma das n-1 iterações externas, ocorrem no máximo 99 trocas."
        ],
        "optionExplanations": [
            "Incorreta: Selection Sort não é adaptativo; percorre o sufixo inteiro mesmo ordenado.",
            "Correta: 100*99/2 = 4.950 comparações e até n - 1 = 99 trocas.",
            "Incorreta: 4.950 trocas ocorreria no Bubble Sort no pior caso, não no Selection Sort.",
            "Incorreta: apenas 99 comparações não bastam para achar o mínimo em cada passagem.",
            "Incorreta: valores não correspondem às fórmulas n(n-1)/2 e n-1."
        ]
    },
    {
        "id": "ed-og-q4",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.2 Bubble Sort vs Selection Sort",
        "level": "Básico",
        "title": "Estabilidade e melhor caso de métodos O(n²)",
        "stem": "Comparando Bubble Sort (com flag de parada antecipada) e Selection Sort clássico, assinale a alternativa CORRETA:",
        "options": [
            "Ambos são estáveis e têm melhor caso O(n).",
            "Selection Sort é estável e Bubble Sort é instável.",
            "Bubble Sort com flag é estável e atinge O(n) em vetor já ordenado; Selection Sort é instável e permanece Θ(n²) no melhor caso.",
            "Selection Sort realiza mais trocas que Bubble Sort em vetores invertidos.",
            "Ambos exigem vetor auxiliar de tamanho O(n)."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: Bubble Sort com flag é estável e O(n) no melhor caso; Selection Sort é instável e sempre Θ(n²).",
        "steps": [
            "Bubble Sort só troca adjacentes com '>', sendo estável; com flag, para após 1 passada de O(n) se não houver trocas.",
            "Selection Sort faz trocas à distância (quebrando estabilidade, ex.: [2a, 2b, 1]) e sempre compara n(n-1)/2 pares."
        ],
        "optionExplanations": [
            "Incorreta: Selection Sort é instável e Θ(n²) no melhor caso.",
            "Incorreta: é exatamente o inverso quanto à estabilidade.",
            "Correta: resume exatamente estabilidade e melhor caso de ambos.",
            "Incorreta: Selection Sort faz O(n) trocas, muito menos que O(n²) do Bubble Sort no vetor invertido.",
            "Incorreta: ambos são in-place O(1)."
        ]
    },
    {
        "id": "ed-og-q5",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.3 Insertion Sort",
        "level": "Básico",
        "title": "Desempenho do Insertion Sort em vetor quase ordenado",
        "stem": "Um vetor de tamanho n = 10.000 está quase ordenado, possuindo apenas 5 elementos deslocados por no máximo 2 posições cada. Qual algoritmo de ordenação interna tende a concluir a ordenação mais rapidamente (em tempo O(n))?",
        "options": [
            "Selection Sort",
            "Heapsort",
            "Insertion Sort",
            "Merge Sort",
            "Quicksort com pivô sempre no primeiro elemento"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: Insertion Sort executa em O(n + I), onde I é o número de inversões (aqui O(1)), logo roda em O(n).",
        "steps": [
            "O tempo do Insertion Sort é proporcional a n mais o total de inversões I do vetor.",
            "Com pouquíssimas inversões (vetor quase ordenado), o laço interno quase não executa, resultando em O(n) real."
        ],
        "optionExplanations": [
            "Incorreta: Selection Sort faz sempre Θ(n²) comparações.",
            "Incorreta: Heapsort executa em Θ(n log n) mesmo se o vetor estiver quase ordenado.",
            "Correta: Insertion Sort é fortemente adaptativo com custo O(n + inversões).",
            "Incorreta: Merge Sort faz Θ(n log n) comparações independentemente da ordem inicial.",
            "Incorreta: Quicksort com pivô fixo na ponta em entrada quase ordenada tende ao pior caso Θ(n²)!"
        ]
    },
    {
        "id": "ed-og-q6",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.3 Shellsort",
        "level": "Intermediário",
        "title": "Funcionamento e propriedades do Shellsort",
        "stem": "Sobre o algoritmo Shellsort com sequência de incrementos h decrescente terminando em h = 1, é CORRETO afirmar que:",
        "options": [
            "Ele é estável porque utiliza o Insertion Sort como base em cada passada.",
            "Ele requer O(n) de memória auxiliar para intercalar os subvetores espaçados por h.",
            "A última passada com h = 1 é indispensável para garantir que o vetor fique totalmente ordenado, aproveitando que as passadas anteriores o deixaram quase ordenado.",
            "Sua complexidade de pior caso é garantidamente O(n log n) para qualquer sequência de h.",
            "Ele só funciona se n for potência de 2."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: as passadas com h > 1 reduzem inversões distantes, e h = 1 finaliza a ordenação em vetor quase ordenado.",
        "steps": [
            "Cada passada h-ordena os subvetores espaçados de h em h posições.",
            "Somente h = 1 garante adjacência completa; como o vetor já está quase ordenado, o Insertion Sort final é muito rápido."
        ],
        "optionExplanations": [
            "Incorreta: saltos de distância h > 1 podem trocar elementos além de chaves iguais, tornando o Shellsort instável.",
            "Incorreta: Shellsort é in-place (O(1) espaço auxiliar).",
            "Correta: resume o princípio fundamental do Shellsort.",
            "Incorreta: para h = n/2, n/4, ..., o pior caso ainda é O(n²); Knuth dá O(n^{3/2}).",
            "Incorreta: funciona para qualquer n inteiro positivo."
        ]
    },
    {
        "id": "ed-og-q7",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.4 Merge Sort",
        "level": "Básico",
        "title": "Recorrência e características do Merge Sort",
        "stem": "Considerando a implementação padrão do Merge Sort em vetores contíguos, qual conjunto de propriedades descreve corretamente esse algoritmo?",
        "options": [
            "Pior caso Θ(n²), estável, in-place O(1).",
            "Melhor, médio e pior caso Θ(n log n), estável, espaço auxiliar O(n).",
            "Melhor caso O(n), pior caso Θ(n log n), instável, espaço O(log n).",
            "Pior caso Θ(n log n), instável, espaço auxiliar O(1).",
            "Tempo linear Θ(n) sempre que não houver chaves repetidas."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: T(n) = 2T(n/2) + Θ(n) garante Θ(n log n) em todos os casos, é estável (com <=), e usa O(n) de buffer auxiliar.",
        "steps": [
            "Merge Sort sempre divide o vetor ao meio, independentemente dos valores das chaves -> Θ(n log n) em todos os casos.",
            "A intercalação de vetores contíguos usa vetor temporário de tamanho O(n) e preserva estabilidade."
        ],
        "optionExplanations": [
            "Incorreta: Merge Sort nunca tem pior caso quadrático nem é O(1) em espaço para vetores.",
            "Correta: todas as três características (tempo, estabilidade e espaço) estão exatas.",
            "Incorreta: o melhor caso também é Θ(n log n) e ele é estável.",
            "Incorreta: isso descreveria o Heapsort, não o Merge Sort.",
            "Incorreta: por ser baseado em comparações, obedece ao limite Ω(n log n)."
        ]
    },
    {
        "id": "ed-og-q8",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.4 Merge Sort",
        "level": "Intermediário",
        "title": "Preservação da estabilidade na intercalação",
        "stem": "Na função intercalar(v, tmp, esq, meio, dir) do Merge Sort, por que se deve comparar `if (v[i] <= v[j])` em vez de `if (v[i] < v[j])`?",
        "options": [
            "Para evitar acesso fora dos limites do vetor.",
            "Para reduzir a complexidade de O(n log n) para O(n).",
            "Para que, em caso de chaves iguais entre as duas metades, o elemento da metade esquerda (que vinha antes originalmente) seja copiado primeiro, preservando a estabilidade.",
            "Para impedir que o algoritmo entre em recursão infinita.",
            "Porque o operador '<' não funciona para inteiros negativos em C."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: v[i] está na metade esquerda (anterior no vetor original), logo <= prioriza i sobre j em empates.",
        "steps": [
            "Todos os elementos em v[esq..meio] precediam originalmente todos os elementos em v[meio+1..dir].",
            "Se v[i] == v[j] e usássemos '<', o algoritmo pegaria v[j] (da direita) antes de v[i], quebrando a estabilidade."
        ],
        "optionExplanations": [
            "Incorreta: os limites são controlados por i <= meio && j <= dir.",
            "Incorreta: a complexidade permanece Θ(n log n).",
            "Correta: usar <= em empates garante a ordem relativa original (estabilidade).",
            "Incorreta: a parada da recursão depende de esq >= dir.",
            "Incorreta: '<' funciona normalmente para inteiros negativos."
        ]
    },
    {
        "id": "ed-og-q9",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.5 Quicksort",
        "level": "Intermediário",
        "title": "Pior caso do Quicksort e escolha do pivô",
        "stem": "Considere o Quicksort com particionamento de Lomuto escolhendo sempre o último elemento `v[dir]` como pivô. Em qual cenário ocorrerá o pior caso Θ(n²) e qual estratégia mitiga esse problema na prática?",
        "options": [
            "Vetor aleatório uniforme; mitigado trocando Lomuto por Bubble Sort.",
            "Vetor já ordenado (crescente ou decrescente) ou com todas as chaves iguais; mitigado usando pivô aleatório ou mediana de três.",
            "Vetor de tamanho par; mitigado usando vetor auxiliar de tamanho n.",
            "Vetor com números negativos; mitigado somando uma constante.",
            "Vetor invertido apenas na metade direita; mitigado reduzindo a recursão a 1 nível."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: vetor já ordenado com pivô no extremo gera partições de tamanhos 0 e n-1; pivô aleatório ou mediana de três evita isso.",
        "steps": [
            "Se o pivô for sempre o maior ou menor elemento (como em vetor ordenado usando v[dir]), cada chamada reduz o problema em apenas 1 elemento: T(n) = T(n-1) + Θ(n) = Θ(n²).",
            "Pivô aleatório ou mediana de três tornam essa degeneração extremamente improvável."
        ],
        "optionExplanations": [
            "Incorreta: vetor aleatório gera o caso médio Θ(n log n).",
            "Correta: identifica exatamente o gatilho do pior caso em Lomuto e as técnicas clássicas de mitigação.",
            "Incorreta: paridade de n não provoca pior caso.",
            "Incorreta: sinais das chaves não afetam a árvore de partições.",
            "Incorreta: não faz sentido reduzir recursão a 1 nível sem ordenar."
        ]
    },
    {
        "id": "ed-og-q10",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.5 Particionamento de Lomuto",
        "level": "Intermediário",
        "title": "Rastreamento do particionamento de Lomuto",
        "stem": "Aplicando uma única passada de particionar_lomuto(v, 0, 4) sobre o vetor `v = {30, 10, 50, 40, 20}` (usando `pivo = v[4] = 20`), qual será o estado final do vetor e o índice retornado para o pivô?",
        "code": "int v[5] = {30, 10, 50, 40, 20}; // pivo = v[4] = 20",
        "options": [
            "{10, 20, 50, 40, 30}, índice 1",
            "{10, 20, 30, 40, 50}, índice 1",
            "{20, 10, 50, 40, 30}, índice 0",
            "{10, 30, 20, 40, 50}, índice 2",
            "{10, 20, 40, 50, 30}, índice 1"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: apenas 10 <= 20 troca com v[0] (30); ao final, pivô 20 troca com v[1] (30), resultando em {10, 20, 50, 40, 30} e índice 1.",
        "steps": [
            "pivo = 20, i = -1. j=0 (30>20); j=1 (10<=20): i=0, troca v[0] e v[1] -> {10, 30, 50, 40, 20}.",
            "j=2 (50>20); j=3 (40>20). Fim do laço: troca v[i+1]=v[1] (30) com v[4] (20) -> {10, 20, 50, 40, 30}, retorna 1."
        ],
        "optionExplanations": [
            "Correta: rastreamento exato do algoritmo de Lomuto.",
            "Incorreta: uma única partição não ordena o subvetor direito {50, 40, 30}.",
            "Incorreta: 10 é menor que 20, logo fica à esquerda do pivô no índice 0.",
            "Incorreta: apenas 10 é <= 20, então o pivô fica no índice 1.",
            "Incorreta: 40 não troca de posição com 50 durante a varredura de Lomuto."
        ]
    },
    {
        "id": "ed-og-q11",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.6 Heapsort",
        "level": "Intermediário",
        "title": "Complexidade do Build-Max-Heap e propriedades do Heapsort",
        "stem": "Sobre a fase de construção do heap (Build-Max-Heap) e o algoritmo Heapsort completo sobre um vetor de n elementos, assinale a opção CORRETA:",
        "options": [
            "Build-Max-Heap custa O(n log n) e o Heapsort completo custa O(n²).",
            "Build-Max-Heap bottom-up custa O(n) e o Heapsort completo garante Θ(n log n) no pior caso com espaço extra O(1) na versão iterativa.",
            "Para ordenar em ordem crescente in-place, deve-se usar um Min-Heap e trocar v[0] com v[fim].",
            "Heapsort é estável porque a função descer sempre preserva empates.",
            "Heapsort é mais rápido que Quicksort na maioria dos vetores aleatórios devido à excelente localidade de cache."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Build-Heap custa O(n), a fase de extrações custa O(n log n), e o algoritmo é in-place O(1) porém instável.",
        "steps": [
            "Como metade dos nós são folhas e a maioria está próxima da base, o somatório de alturas no Build-Max-Heap converge para O(n).",
            "As n-1 extrações com descer() iterativo gastam O(n log n) no pior caso e apenas O(1) de espaço."
        ],
        "optionExplanations": [
            "Incorreta: Build-Max-Heap custa O(n) e o Heapsort completo é O(n log n), não quadrático.",
            "Correta: resume exatamente os dois pontos fortes do Heapsort.",
            "Incorreta: trocar v[0] com v[fim] num Min-Heap colocaria o MENOR no final, gerando ordem decrescente.",
            "Incorreta: Heapsort é instável por causa das trocas de longo alcance entre v[0] e v[fim].",
            "Incorreta: Heapsort dá saltos 2i+1, tendo pior localidade espacial de cache que Quicksort."
        ]
    },
    {
        "id": "ed-og-q12",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.7 Counting Sort e Radix Sort",
        "level": "Intermediário",
        "title": "Sub-rotina estável no Radix Sort",
        "stem": "O algoritmo Radix Sort LSD ordena números de d dígitos processando do dígito menos significativo até o mais significativo. Se substituirmos o Counting Sort interno por um algoritmo instável (como Selection Sort) para ordenar cada dígito, o que acontecerá?",
        "options": [
            "Continuará funcionando corretamente, apenas ficará mais lento.",
            "Falhará na ordenação final, pois empates no dígito atual poderão inverter a ordenação já conquistada nos dígitos menos significativos.",
            "Funcionará somente se os números forem negativos.",
            "Passará a ordenar em tempo O(log n).",
            "Reduzirá o uso de memória mantendo o mesmo resultado."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: a correção do Radix Sort LSD depende crucialmente de a ordenação de cada dígito ser estável.",
        "steps": [
            "Suponha [21, 25]: após as unidades está [21, 25].",
            "Ao ordenar pelas dezenas (ambos têm dezena '2'), um método instável pode invertê-los para [25, 21], errando a ordenação."
        ],
        "optionExplanations": [
            "Incorreta: o algoritmo perde a corretude e produz saída errada.",
            "Correta: estabilidade dígito a dígito é condição necessária para a prova de corretude do Radix Sort LSD.",
            "Incorreta: Radix Sort padrão trata inteiros não negativos (ou exige tratamento de sinal).",
            "Incorreta: não há ordenação completa em O(log n).",
            "Incorreta: o resultado final ficará incorreto."
        ]
    },
    {
        "id": "ed-og-q13",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.7 Counting Sort",
        "level": "Básico",
        "title": "Quando Counting Sort NÃO é recomendado",
        "stem": "Counting Sort tem complexidade de tempo e espaço Θ(n + k), onde k é o maior valor chave (intervalo [0..k]). Em qual cenário o Counting Sort torna-se impraticável em memória e tempo?",
        "options": [
            "Quando n = 1.000.000 e as chaves são idades humanas entre 0 e 120.",
            "Quando há muitas chaves repetidas.",
            "Quando n = 1.000 mas as chaves são inteiros esparsos no intervalo [0 .. 2.000.000.000] (k >> n).",
            "Quando o vetor de entrada já está ordenado.",
            "Quando se deseja estabilidade."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: quando k é muito maior que n (ex.: k = 2 bilhões para apenas 1000 itens), alocar e varrer C[0..k] explode em RAM e tempo.",
        "steps": [
            "Counting Sort é linear apenas quando k = O(n).",
            "Se k = 2*10^9 e n = 10^3, Θ(n + k) exige gigabytes para o vetor count[] e bilhões de passos."
        ],
        "optionExplanations": [
            "Incorreta: com k = 120 e n = 10^6, Counting Sort é extremamente rápido e econômico.",
            "Incorreta: muitas chaves repetidas favorecem o Counting Sort.",
            "Correta: k >> n inviabiliza o vetor de contadores C[0..k].",
            "Incorreta: ordem inicial não prejudica o Counting Sort.",
            "Incorreta: Counting Sort é naturalmente estável."
        ]
    },
    {
        "id": "ed-og-q14",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.8 Terminologia de Grafos",
        "level": "Básico",
        "title": "Soma dos graus em grafo não dirigido",
        "stem": "Um grafo simples não dirigido G possui 8 vértices e exatamente 13 arestas. Qual é a soma dos graus de todos os 8 vértices de G?",
        "options": [
            "8",
            "13",
            "21",
            "26",
            "56"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: pelo Lema do Aperto de Mãos, ∑ grau(v) = 2|E| = 2 × 13 = 26.",
        "steps": [
            "Cada aresta {u, v} incide em duas extremidades, contribuindo +1 para grau(u) e +1 para grau(v).",
            "Portanto, a soma total dos graus é sempre 2 * |E| = 2 * 13 = 26."
        ],
        "optionExplanations": [
            "Incorreta: 8 é apenas o número de vértices |V|.",
            "Incorreta: 13 é |E|, mas cada aresta conta duas vezes na soma dos graus.",
            "Incorreta: |V| + |E| = 21 não representa a soma dos graus.",
            "Correta: 2 * 13 = 26.",
            "Incorreta: 8 * 7 = 56 seria o dobro do máximo possível de arestas em K_8."
        ]
    },
    {
        "id": "ed-og-q15",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.8 Árvores e Grafos Conexos",
        "level": "Básico",
        "title": "Relação entre vértices e arestas em árvore livre",
        "stem": "Um grafo não dirigido conexo e acíclico possui 15 vértices. Quantas arestas ele possui necessariamente?",
        "options": [
            "14",
            "15",
            "16",
            "30",
            "105"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: todo grafo conexo acíclico é uma árvore, que possui exatamente |V| - 1 = 14 arestas.",
        "steps": [
            "Um grafo não dirigido conexo e sem ciclos é, por definição, uma árvore livre.",
            "Uma árvore com |V| vértices sempre possui exatamente |V| - 1 arestas (aqui, 15 - 1 = 14)."
        ],
        "optionExplanations": [
            "Correta: |E| = |V| - 1 = 14.",
            "Incorreta: um grafo conexo com 15 vértices e 15 arestas obrigatoriamente contém exatamente 1 ciclo.",
            "Incorreta: com 16 arestas haveria ainda mais ciclos.",
            "Incorreta: 2|V| não é propriedade de árvores.",
            "Incorreta: 15*14/2 = 105 é o número de arestas do grafo completo K_15."
        ]
    },
]

MCQS_ED6.extend([
    {
        "id": "ed-og-q16",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.9 Matriz vs Lista de Adjacência",
        "level": "Básico",
        "title": "Complexidade de espaço em grafo esparso",
        "stem": "Considere um grafo esparso com |V| = 10.000 vértices e |E| = 25.000 arestas. Comparando Matriz de Adjacência e Lista de Adjacência quanto ao consumo de memória e ao custo para verificar se há aresta entre dois vértices u e v, assinale a alternativa CORRETA:",
        "options": [
            "Matriz usa Θ(V + E) e consulta aresta em O(V).",
            "Lista usa Θ(V²) e consulta aresta em O(1).",
            "Matriz usa Θ(V²) e consulta aresta em O(V).",
            "Lista usa Θ(V + E) e consulta aresta em O(grau(u)), enquanto Matriz usa Θ(V²) e consulta em O(1).",
            "Ambas consomem exatamente a mesma memória quando |E| < |V|²."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: Lista gasta Θ(V + E) e consulta em O(grau(u)); Matriz gasta Θ(V²) e consulta em O(1).",
        "steps": [
            "A Matriz aloca V x V células (100 milhões de posições mesmo havendo só 25 mil arestas), permitindo acesso direto M[u][v] em O(1).",
            "A Lista aloca V cabeças + E (ou 2E) nós, economizando memória, mas exige percorrer adj[u] em O(grau(u)) para checar (u, v)."
        ],
        "optionExplanations": [
            "Incorreta: trocou os custos entre Matriz e Lista.",
            "Incorreta: Lista usa Θ(V + E), não Θ(V²).",
            "Incorreta: consulta na Matriz é O(1), não O(V).",
            "Correta: descreve exatamente o trade-off espaço vs. consulta direta.",
            "Incorreta: em grafos esparsos a Lista é ordens de grandeza menor que a Matriz."
        ]
    },
    {
        "id": "ed-og-q17",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.9 Representação de Grafos",
        "level": "Intermediário",
        "title": "Complexidade da BFS/DFS conforme representação",
        "stem": "Ao executar uma Busca em Largura (BFS) completa percorrendo todos os vértices e arestas alcançáveis de um grafo G = (V, E), qual é a complexidade assintótica quando G é representado por Matriz de Adjacência versus Lista de Adjacência?",
        "options": [
            "Θ(V + E) na Matriz e Θ(V²) na Lista.",
            "Θ(V log V) na Matriz e Θ(E log V) na Lista.",
            "Θ(V²) na Matriz e Θ(V + E) na Lista.",
            "Θ(V · E) na Matriz e Θ(V) na Lista.",
            "Θ(1) na Matriz e Θ(V + E) na Lista."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: na Matriz, cada vértice desenfileirado precisa varrer toda a linha de tamanho V (total Θ(V²)); na Lista, percorre apenas suas arestas incidentes (total Θ(V + E)).",
        "steps": [
            "Na Matriz, para achar os vizinhos de u, o laço vai de v = 0 até V - 1 mesmo que u tenha apenas 2 vizinhos.",
            "Na Lista, o laço visita somente os nós em adj[u], somando Θ(V + E) no total."
        ],
        "optionExplanations": [
            "Incorreta: os valores estão invertidos.",
            "Incorreta: BFS não usa log V (usa fila FIFO simples O(1)).",
            "Correta: Θ(V²) com matriz e Θ(V + E) com lista.",
            "Incorreta: matriz não multiplica V por E.",
            "Incorreta: percorrer um grafo nunca custa Θ(1)."
        ]
    },
    {
        "id": "ed-og-q18",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.10 Busca em Largura (BFS)",
        "level": "Básico",
        "title": "Estrutura auxiliar e garantia de caminho mínimo na BFS",
        "stem": "Qual estrutura de dados controla a fronteira de exploração da Busca em Largura (BFS) e o que ela garante em grafos NÃO ponderados?",
        "options": [
            "Pilha (LIFO); garante detectar o ciclo de maior peso.",
            "Heap Máximo; garante a árvore geradora mínima.",
            "Tabela Hash; garante ordenação topológica.",
            "Lista Duplamente Encadeada ordenada; garante caminho mínimo com pesos negativos.",
            "Fila (FIFO); garante o caminho mínimo em quantidade de arestas a partir da origem."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: a BFS usa Fila (FIFO) para explorar por camadas de distância crescente em arestas.",
        "steps": [
            "A disciplina FIFO garante que vértices descobertos à distância d sejam todos expandidos antes de qualquer vértice à distância d + 1.",
            "Logo, o primeiro alcance a qualquer vértice v define seu menor número de saltos desde a origem."
        ],
        "optionExplanations": [
            "Incorreta: Pilha (LIFO) corresponde à DFS, não à BFS.",
            "Incorreta: Heap pertence a Dijkstra/Prim/Heapsort.",
            "Incorreta: ordenação topológica usa DFS/Kahn em DAGs.",
            "Incorreta: BFS não trata pesos negativos nem usa lista ordenada.",
            "Correta: Fila FIFO + garantia de menor número de arestas."
        ]
    },
    {
        "id": "ed-og-q19",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.10 Busca em Largura (BFS)",
        "level": "Intermediário",
        "title": "Ordem de visitação e marcação na BFS",
        "stem": "Em uma BFS corretamente implementada, por que é essencial marcar o vértice `v` como visitado NO MOMENTO em que ele é enfileirado (e não apenas quando ele é desenfileirado)?",
        "options": [
            "Porque em C vetores globais não aceitam escrita após desenfileirar.",
            "Para impedir que um mesmo vértice ainda na fila seja descoberto e enfileirado múltiplas vezes por diferentes vizinhos antes de ser processado.",
            "Para transformar a BFS em uma Busca em Profundidade (DFS).",
            "Para que a distância dist[v] possa ser negativa.",
            "Porque a fila FIFO em C apaga automaticamente vértices não marcados."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: se v só fosse marcado ao sair da fila, vários vértices na camada atual poderiam enfileirar v repetidamente.",
        "steps": [
            "Suponha que os vértices 1 e 2 (ambos na camada 1) sejam vizinhos de 3.",
            "Se 1 apenas enfileirar 3 sem marcá-lo, quando 2 for processado logo em seguida verá 3 como 'não visitado' e o enfileirará de novo!"
        ],
        "optionExplanations": [
            "Incorreta: não existe tal restrição na linguagem C.",
            "Correta: marcar ao enfileirar garante que cada vértice entre na fila no máximo 1 vez.",
            "Incorreta: continua sendo BFS por usar fila FIFO.",
            "Incorreta: distâncias na BFS são sempre >= 0.",
            "Incorreta: não há apagamento automático em C."
        ]
    },
    {
        "id": "ed-og-q20",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.11 DFS e Ciclos",
        "level": "Intermediário",
        "title": "Detecção de ciclo em dígrafo usando DFS de 3 cores",
        "stem": "Durante uma Busca em Profundidade (DFS) com 3 cores (BRANCO = não visitado, CINZA = ativo na pilha de recursão, PRETO = finalizado) em um grafo DIRIGIDO, quando temos certeza de que existe um ciclo?",
        "options": [
            "Sempre que encontramos qualquer vértice já marcado como PRETO.",
            "Quando o grafo tem mais arestas que vértices.",
            "Sempre que há um vértice com grau de entrada igual a 0.",
            "Quando o vértice atual u possui um arco (u, v) apontando para um vértice v atualmente CINZA (aresta de retorno).",
            "Apenas quando o grafo é completo."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: encontrar um vértice CINZA significa alcançar um ancestral ainda ativo na pilha de recursão, fechando um ciclo direcionado.",
        "steps": [
            "Os vértices CINZA formam o caminho ativo da raiz da DFS até o vértice atual u.",
            "Um arco u -> v com v CINZA volta para um ancestral no mesmo ramo, fechando um ciclo direcionado."
        ],
        "optionExplanations": [
            "Incorreta: encontrar um nó PRETO indica aresta cruzada ou de avanço (comum em DAGs em diamante), não ciclo.",
            "Incorreta: um grafo pode ter mais arestas que vértices e ainda ser um DAG (ex.: 0->1, 0->2, 1->2, 1->3, 2->3).",
            "Incorreta: vértice com grau de entrada 0 é apenas uma fonte (comum em DAGs).",
            "Correta: aresta de retorno para nó CINZA caracteriza exatamente a presença de ciclo em dígrafo.",
            "Incorreta: grafos esparsos podem ter ciclos (ex.: 0->1->0)."
        ]
    },
    {
        "id": "ed-og-q21",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.11 Ordenação Topológica",
        "level": "Intermediário",
        "title": "Pré-requisito e algoritmo para Ordenação Topológica",
        "stem": "Sobre a Ordenação Topológica de um grafo dirigido G, assinale a afirmação VERDADEIRA:",
        "options": [
            "Todo grafo dirigido, inclusive os que contêm ciclos, admite ao menos uma ordenação topológica.",
            "A ordenação topológica só existe se G for um DAG (grafo dirigido acíclico), podendo ser obtida em O(V + E) colocando os vértices em ordem decrescente de tempo de término na DFS.",
            "A ordenação topológica é sempre única para qualquer DAG.",
            "É calculada executando o algoritmo de Prim a partir do vértice 0.",
            "Exige que o grafo seja não dirigido e ponderado."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: somente DAGs possuem ordenação topológica, obtida pela ordem inversa de finalização (PRETO) na DFS ou pelo algoritmo de Kahn.",
        "steps": [
            "Se existe um ciclo A -> B -> A, é impossível colocar A antes de B e B antes de A simultaneamente.",
            "Em um DAG, todo arco (u, v) faz v terminar (virar PRETO) antes de u; logo, ordenar decrescentemente por término garante u antes de v."
        ],
        "optionExplanations": [
            "Incorreta: ciclos impossibilitam ordenação topológica.",
            "Correta: condição de existência (DAG) + algoritmo via DFS em O(V + E).",
            "Incorreta: vértices independentes podem aparecer em mais de uma ordem válida (ex.: 0->2 e 1->2 admite [0,1,2] e [1,0,2]).",
            "Incorreta: Prim calcula Árvore Geradora Mínima em grafos não dirigidos.",
            "Incorreta: ordenação topológica aplica-se a dígrafos acíclicos (dependências direcionadas)."
        ]
    },
    {
        "id": "ed-og-q22",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.12 Árvore Geradora Mínima (MST)",
        "level": "Intermediário",
        "title": "Execução de Kruskal e prevenção de ciclos",
        "stem": "Um grafo conexo não dirigido possui 6 vértices e 10 arestas ponderadas. Ao aplicar o algoritmo de Kruskal para encontrar sua Árvore Geradora Mínima (MST), quantas arestas comporão a árvore final e qual estrutura verifica em tempo quase O(1) se uma aresta fecha ciclo?",
        "options": [
            "5 arestas; verificadas com a estrutura Union-Find (Disjoint-Set).",
            "6 arestas; verificadas com uma Pilha.",
            "10 arestas; verificadas com uma Tabela Hash.",
            "4 arestas; verificadas com Busca Binária.",
            "5 arestas; verificadas executando Dijkstra a cada passo."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: toda MST de |V| = 6 vértices tem |V| - 1 = 5 arestas, e Kruskal usa Union-Find para detectar ciclos.",
        "steps": [
            "Uma árvore geradora sobre 6 vértices conecta todos eles sem ciclos usando exatamente 6 - 1 = 5 arestas.",
            "Kruskal ordena as arestas por peso e usa Union-Find (find/union) para rejeitar arestas cujas pontas já estão no mesmo componente."
        ],
        "optionExplanations": [
            "Correta: |V| - 1 = 5 arestas e Union-Find.",
            "Incorreta: 6 arestas em 6 vértices obrigatoriamente fechariam ao menos um ciclo.",
            "Incorreta: 10 arestas incluiriam todas as arestas do grafo original.",
            "Incorreta: 4 arestas deixariam o grafo desconexo (pelo menos 2 componentes).",
            "Incorreta: rodar Dijkstra a cada aresta seria ineficiente e inadequado."
        ]
    },
    {
        "id": "ed-og-q23",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.12 Prim vs Kruskal",
        "level": "Avançado",
        "title": "Escolha entre Prim e Kruskal por densidade do grafo",
        "stem": "Considere dois grafos conexos ponderados: G1 é muito esparso (|E| ≈ |V|) e G2 é muito denso (|E| ≈ |V|²). Considerando Prim com busca simples O(V²) e Kruskal O(E log V), qual escolha é assintoticamente mais vantajosa para cada caso?",
        "options": [
            "Prim O(V²) para G1 (esparso) e Kruskal para G2 (denso).",
            "Kruskal para ambos, pois O(E log V) é sempre menor que O(V²).",
            "Prim O(V²) para ambos, pois nunca ordena arestas.",
            "Kruskal O(E log V) é mais rápido em G1 (O(V log V) < O(V²)), enquanto Prim O(V²) supera Kruskal em G2 (O(V²) < O(V² log V)).",
            "Nenhum dos dois encontra a MST em grafos densos."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: em G1 esparso Kruskal faz O(V log V); em G2 denso Prim com vetor faz O(V²) enquanto Kruskal ordenaria Θ(V²) arestas em O(V² log V).",
        "steps": [
            "Quando |E| = Θ(V), Kruskal roda em O(V log V), batendo Prim O(V²).",
            "Quando |E| = Θ(V²), Kruskal gasta O(V² log V) só para ordenar as arestas, perdendo para Prim O(V²)."
        ],
        "optionExplanations": [
            "Incorreta: a recomendação está invertida.",
            "Incorreta: quando E = Θ(V²), E log V = V² log V > V².",
            "Incorreta: em grafo esparso, Prim sem heap gasta O(V²) desnecessariamente.",
            "Correta: analisa corretamente o comportamento assintótico nos dois extremos de densidade.",
            "Incorreta: ambos garantem MST correta em grafos conexos não dirigidos."
        ]
    },
    {
        "id": "ed-og-q24",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.13 Algoritmo de Dijkstra",
        "level": "Intermediário",
        "title": "Restrição fundamental e funcionamento de Dijkstra",
        "stem": "Qual condição sobre os pesos das arestas é INDISPENSÁVEL para garantir que o algoritmo de Dijkstra encontre corretamente os caminhos mínimos a partir de uma origem?",
        "options": [
            "Todos os pesos devem ser estritamente iguais a 1.",
            "Todos os pesos devem ser distintos entre si.",
            "O grafo não pode conter ciclos positivos.",
            "O grafo deve ser obrigatoriamente uma árvore.",
            "Todas as arestas devem ter pesos não negativos (w >= 0)."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: Dijkstra assume que adicionar arestas a um caminho nunca reduz seu custo total (w >= 0).",
        "steps": [
            "A escolha gulosa de fechar o vértice aberto de menor dist[u] só é segura se todo caminho futuro passando por vértices ainda abertos tiver custo >= dist[u].",
            "Se existir aresta com peso negativo, um caminho indireto futuro poderia baixar a distância de um vértice já fechado, quebrando Dijkstra."
        ],
        "optionExplanations": [
            "Incorreta: Dijkstra aceita quaisquer pesos >= 0 (se fossem todos 1, BFS já bastaria).",
            "Incorreta: pesos repetidos funcionam perfeitamente.",
            "Incorreta: ciclos de peso positivo nunca ajudam um caminho mínimo e não quebram Dijkstra.",
            "Incorreta: funciona em grafos gerais dirigidos ou não dirigidos (com ciclos).",
            "Correta: não negatividade das arestas (w >= 0) é o invariante básico de Dijkstra."
        ]
    },
    {
        "id": "ed-og-q25",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.13 Rastreamento de Dijkstra",
        "level": "Avançado",
        "title": "Caminho mínimo com relaxamento indireto",
        "stem": "Em um dígrafo com vértices {0, 1, 2, 3} e arcos ponderados (0->1: 6), (0->2: 2), (2->1: 3), (1->3: 2), (2->3: 7), quais serão as distâncias mínimas finais `dist[0..3]` calculadas por Dijkstra partindo da origem 0?",
        "options": [
            "[0, 5, 2, 7]",
            "[0, 6, 2, 8]",
            "[0, 5, 2, 9]",
            "[0, 6, 2, 7]",
            "[0, 3, 2, 5]"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: 0->2 (2), depois 0->2->1 (2+3=5 < 6), depois 0->2->1->3 (5+2=7 < 2+7=9).",
        "steps": [
            "Início: [0, INF, INF, INF]. Fecha 0: dist=[0, 6, 2, INF].",
            "Menor aberto é 2 (dist=2): fecha 2, relaxa 1 para 2+3=5 (melhor que 6) e 3 para 2+7=9.",
            "Menor aberto é 1 (dist=5): fecha 1, relaxa 3 para 5+2=7 (melhor que 9). Resultado: [0, 5, 2, 7]."
        ],
        "optionExplanations": [
            "Correta: [0, 5, 2, 7] segue todos os relaxamentos ótimos.",
            "Incorreta: ignorou o atalho 0->2->1 que reduz dist[1] de 6 para 5.",
            "Incorreta: usou 2+7=9 para o vértice 3 em vez de 5+2=7.",
            "Incorreta: inconsistente: 7 em dist[3] só é atingido via dist[1]=5.",
            "Incorreta: 3 é o peso da aresta (2->1), não o caminho acumulado desde 0 (que é 2+3=5)."
        ]
    },
    {
        "id": "ed-og-q26",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.14 Compressão e RLE",
        "level": "Básico",
        "title": "Taxa de compressão e pior caso do RLE",
        "stem": "Uma string de 20 caracteres `\"ABCDEFGHIJKLMNOPQRST\"` (sem caracteres repetidos adjacentes) é comprimida por um algoritmo Run-Length Encoding (RLE) textual que emite `<contagem><caractere>` para cada run (ex.: `'1A1B...'`). O que acontece com o tamanho da saída?",
        "options": [
            "Reduz pela metade (10 caracteres), atingindo razão 2:1.",
            "Permanece exatamente com 20 caracteres.",
            "Expande para 40 caracteres (dobro do tamanho original), resultando em compressão negativa.",
            "Comprime para 2 caracteres.",
            "Gera código livre de prefixos ótimo."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: cada caractere isolado vira 2 caracteres ('1A'), dobrando 20 bytes para 40 bytes.",
        "steps": [
            "Há 20 runs de comprimento 1 cada.",
            "Cada run emite 2 bytes ('1' + letra), totalizando 40 bytes (expansão de 100%)."
        ],
        "optionExplanations": [
            "Incorreta: não há repetições contíguas para reduzir o tamanho.",
            "Incorreta: emitir a contagem '1' dobra os bytes.",
            "Correta: RLE expande dados sem repetições consecutivas.",
            "Incorreta: impossível representar 20 símbolos distintos sem perdas em 2 bytes.",
            "Incorreta: RLE não gera códigos de prefixo (isso é Huffman)."
        ]
    },
    {
        "id": "ed-og-q27",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.15 Codificação de Huffman",
        "level": "Intermediário",
        "title": "Propriedade livre de prefixo em Huffman",
        "stem": "Na codificação de Huffman, por que nenhum código atribuído a um símbolo pode ser prefixo do código de outro símbolo, e qual vantagem prática isso traz na decodificação?",
        "options": [
            "Porque todos os códigos têm exatamente o mesmo número de bits; dispensa leitura da árvore.",
            "Porque apenas as folhas da árvore contêm símbolos válidos (nenhuma folha é ancestral de outra), permitindo decodificação unívoca em fluxo contínuo de bits sem delimitadores.",
            "Porque os símbolos são ordenados alfabeticamente antes de gerar os bits.",
            "Porque Huffman usa tabela hash para mapear bits.",
            "Porque o bit '0' sempre encerra um caractere."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: somente folhas guardam símbolos, logo nenhum caminho até uma folha continua até outra folha; a decodificação é única sem separadores.",
        "steps": [
            "Se o código de X fosse prefixo do código de Y, o nó de X seria ancestral do nó de Y, violando o fato de X ser folha.",
            "Ao ler o fluxo de bits da raiz até atingir uma folha, sabe-se exatamente onde o símbolo termina e o próximo começa."
        ],
        "optionExplanations": [
            "Incorreta: códigos de Huffman têm comprimentos VARIÁVEIS.",
            "Correta: resume o teorema da propriedade livre de prefixo.",
            "Incorreta: a construção usa frequências, não ordem alfabética.",
            "Incorreta: usa árvore binária e Min-Heap.",
            "Incorreta: '0' apenas desce para o filho esquerdo."
        ]
    },
    {
        "id": "ed-og-q28",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.15 Construção de Huffman",
        "level": "Avançado",
        "title": "Cálculo de bits totais na árvore de Huffman",
        "stem": "Um texto possui exatamente 4 símbolos distintos com as frequências: `A: 40`, `B: 30`, `C: 20`, `D: 10` (total = 100 caracteres). Construindo a árvore de Huffman ótima, qual é o número mínimo total de bits necessários para codificar todo o texto?",
        "options": [
            "100 bits",
            "190 bits",
            "200 bits",
            "250 bits",
            "300 bits"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: D(10)+C(20)=30; 30+B(30)=60; 60+A(40)=100 -> comprimentos A:1, B:2, C:3, D:3 -> 40*1 + 30*2 + 20*3 + 10*3 = 190 bits.",
        "steps": [
            "Passo 1: combina D(10) e C(20) -> nó interno 30.",
            "Passo 2: combina nó(30) e B(30) -> nó interno 60.",
            "Passo 3: combina nó(60) e A(40) -> raiz 100. Profundidades: A=1, B=2, C=3, D=3.",
            "Total = 40*1 + 30*2 + 20*3 + 10*3 = 40 + 60 + 60 + 30 = 190 bits (economia de 10 bits frente a 200 bits em código fixo de 2 bits)."
        ],
        "optionExplanations": [
            "Incorreta: 100 bits significaria 1 bit por símbolo para 4 símbolos, violando decodificação única.",
            "Correta: 40*1 + 30*2 + 20*3 + 10*3 = 190 bits.",
            "Incorreta: 200 bits é o custo do código de tamanho FIXO (2 bits para cada um dos 100 caracteres).",
            "Incorreta: superestima as profundidades.",
            "Incorreta: 300 bits corresponderia a 3 bits fixos."
        ]
    },
    {
        "id": "ed-og-q29",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.16 Quadro Comparativo Final",
        "level": "Intermediário",
        "title": "Escolha ótima de algoritmo sob restrições rígidas",
        "stem": "Você precisa ordenar um vetor de 5 milhões de registros em um sistema embarcado com memória RAM extremamente restrita (não pode alocar vetor auxiliar de tamanho O(n)) e, por requisito de tempo real, NÃO pode tolerar degradação para O(n²) em nenhuma entrada. Qual algoritmo atende a ambos os requisitos?",
        "options": [
            "Merge Sort",
            "Quicksort clássico",
            "Insertion Sort",
            "Heapsort iterativo",
            "Counting Sort"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: Heapsort iterativo garante O(n log n) no pior caso com memória auxiliar estritamente O(1).",
        "steps": [
            "Merge Sort exige O(n) de memória extra (inviável pela restrição de RAM).",
            "Quicksort clássico e Insertion Sort têm pior caso O(n²) (inviáveis pelo requisito de tempo real).",
            "Heapsort iterativo é O(n log n) garantido no pior caso e O(1) de espaço extra."
        ],
        "optionExplanations": [
            "Incorreta: Merge Sort em vetor aloca O(n) de memória auxiliar.",
            "Incorreta: Quicksort clássico tem pior caso Θ(n²).",
            "Incorreta: Insertion Sort tem pior caso Θ(n²).",
            "Correta: combina garantia de pior caso O(n log n) com espaço O(1).",
            "Incorreta: Counting Sort aloca O(n + k) de memória extra e depende de chaves inteiras pequenas."
        ]
    },
    {
        "id": "ed-og-q30",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.16 Quadro Comparativo Final",
        "level": "Avançado",
        "title": "Associação correta entre problema e algoritmo",
        "stem": "Assinale a alternativa que associa CORRETAMENTE todos os quatro problemas aos seus algoritmos clássicos ideais em Estrutura de Dados:",
        "options": [
            "Ordenar estável O(n log n): Heapsort | Menor caminho sem pesos: DFS | MST esparsa: Dijkstra | Árvore prefixo ótima: RLE.",
            "Ordenar estável O(n log n): Merge Sort | Menor caminho sem pesos: BFS | MST esparsa: Kruskal | Árvore prefixo ótima: Huffman.",
            "Ordenar estável O(n log n): Quicksort | Menor caminho sem pesos: Prim | MST esparsa: BFS | Árvore prefixo ótima: Huffman.",
            "Ordenar estável O(n log n): Selection Sort | Menor caminho sem pesos: BFS | MST esparsa: Kruskal | Árvore prefixo ótima: Counting Sort.",
            "Ordenar estável O(n log n): Merge Sort | Menor caminho sem pesos: Dijkstra | MST esparsa: DFS | Árvore prefixo ótima: RLE."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Merge Sort (estável Θ(n log n)), BFS (menor distância sem peso O(V+E)), Kruskal (MST esparsa O(E log V)), Huffman (prefixo ótimo).",
        "steps": [
            "Merge Sort é o clássico estável Θ(n log n); BFS acha menor caminho em saltos em O(V+E).",
            "Kruskal brilha em MST de grafos esparsos e Huffman constrói o código livre de prefixos ótimo."
        ],
        "optionExplanations": [
            "Incorreta: Heapsort é instável, DFS não garante menor caminho, Dijkstra acha caminho mínimo (não MST) e RLE não usa árvore de prefixos.",
            "Correta: todas as quatro associações estão exatas.",
            "Incorreta: Quicksort é instável, Prim é MST e BFS não acha MST ponderada.",
            "Incorreta: Selection Sort é O(n²) instável e Counting Sort é ordenação, não compressão.",
            "Incorreta: DFS não calcula MST e RLE não gera árvore de prefixos."
        ]
    },
])

CERTO_ERRADO_ED6 = [
    {
        "id": "ed-og-ce1",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.1 Limite Inferior Ω(n log n)",
        "statement": "Algoritmos como Counting Sort e Radix Sort conseguem ordenar em tempo linear O(n + k) porque não utilizam exclusivamente comparações entre chaves, escapando assim da barreira Ω(n log n) da árvore de decisão.",
        "answer": True,
        "steps": [
            "O teorema do limite inferior Ω(n log n) vale apenas para o modelo de árvore de decisão por comparações (<, <=, >).",
            "Counting Sort e Radix Sort usam os próprios valores numéricos/dígitos das chaves como índices de acesso direto em vetores."
        ],
        "keyPoint": "Ω(n log n) aplica-se somente à ordenação baseada em comparações."
    },
    {
        "id": "ed-og-ce2",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.2 Selection Sort",
        "statement": "O algoritmo Selection Sort tradicional é estável, pois troca apenas o menor elemento encontrado com a posição atual ao final de cada passada.",
        "answer": False,
        "steps": [
            "Por realizar trocas entre elementos distantes, o Selection Sort clássico pode inverter a ordem relativa de chaves iguais.",
            "Exemplo clássico: em [2a, 2b, 1], na 1ª iteração 2a troca com 1, resultando em [1, 2b, 2a] (2b passou à frente de 2a)."
        ],
        "keyPoint": "Selection Sort clássico é instável, embora faça no máximo n - 1 trocas."
    },
    {
        "id": "ed-og-ce3",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.3 Insertion Sort",
        "statement": "Para vetores já ordenados ou com pouquíssimas inversões (quase ordenados), o Insertion Sort executa em tempo linear O(n), superando na prática algoritmos O(n log n) como Merge Sort e Heapsort.",
        "answer": True,
        "steps": [
            "A complexidade exata do Insertion Sort é Θ(n + I), onde I é o número de inversões na entrada.",
            "Quando I = O(n) ou I = O(1), o laço interno faz pouquíssimas iterações, levando a execução a O(n)."
        ],
        "keyPoint": "Insertion Sort é adaptativo e ótimo para entradas pequenas ou quase ordenadas."
    },
    {
        "id": "ed-og-ce4",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.4 / 6.5 Merge Sort vs Quicksort",
        "statement": "Tanto o Merge Sort quanto o Quicksort clássico possuem complexidade de pior caso garantida igual a Θ(n log n).",
        "answer": False,
        "steps": [
            "O Merge Sort garante Θ(n log n) em todos os casos (inclusive no pior caso), pois sempre divide o vetor exatamente ao meio.",
            "Já o Quicksort clássico possui pior caso Θ(n²) quando o pivô gera partições totalmente desbalanceadas (0 e n-1 elementos)."
        ],
        "keyPoint": "Merge Sort tem pior caso Θ(n log n); Quicksort clássico tem pior caso Θ(n²) e caso médio Θ(n log n)."
    },
    {
        "id": "ed-og-ce5",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.6 Heapsort",
        "statement": "Na fase inicial do Heapsort, construir um Max-Heap a partir de um vetor desordenado usando a estratégia bottom-up (de n/2 - 1 até 0) tem complexidade O(n), e não O(n log n).",
        "answer": True,
        "steps": [
            "Embora descer() custe O(h) para um nó na altura h, metade dos nós tem altura 0 (folhas), um quarto tem altura 1, e apenas a raiz tem altura log n.",
            "A soma ∑ (n / 2^(h+1)) * O(h) converge geometricamente para O(n)."
        ],
        "keyPoint": "Build-Heap bottom-up é O(n); a ordenação completa do Heapsort é O(n log n) por causa das n - 1 extrações."
    },
    {
        "id": "ed-og-ce6",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.9 Representação de Grafos",
        "statement": "Em um grafo não dirigido armazenado como Matriz de Adjacência M[V][V], a verificação da existência de uma aresta {u, v} leva tempo O(1), enquanto em Lista de Adjacência leva O(grau(u)).",
        "answer": True,
        "steps": [
            "Na matriz, basta acessar diretamente M[u][v] em tempo constante O(1).",
            "Na lista de adjacência, é necessário percorrer a lista encadeada de vizinhos de u até achar v ou chegar a NULL."
        ],
        "keyPoint": "Matriz ganha na consulta pontual O(1); Lista ganha em espaço Θ(V + E) e percursos Θ(V + E) em grafos esparsos."
    },
    {
        "id": "ed-og-ce7",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.10 / 6.11 BFS e DFS",
        "statement": "Em um grafo ponderado com pesos positivos variados nas arestas, a Busca em Largura (BFS) sempre encontra o caminho de menor soma de pesos entre a origem e todos os outros vértices.",
        "answer": False,
        "steps": [
            "A BFS minimiza apenas a quantidade de arestas (saltos), ignorando os pesos associados.",
            "Um caminho com 2 arestas de peso 1 cada (custo total 2) perde na BFS para uma aresta direta de peso 100 (1 salto). Para pesos >= 0 variados, usa-se Dijkstra."
        ],
        "keyPoint": "BFS encontra caminho mínimo em número de arestas; para pesos variados >= 0, use Dijkstra."
    },
    {
        "id": "ed-og-ce8",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.11 Ordenação Topológica",
        "statement": "Se um grafo dirigido possui ao menos um ciclo direcionado, é matematicamente impossível produzir uma ordenação topológica válida para os seus vértices.",
        "answer": True,
        "steps": [
            "Num ciclo u -> v -> ... -> u, u deveria preceder v e simultaneamente v deveria preceder u na sequência linear.",
            "Essa contradição prova que somente DAGs (Grafos Dirigidos Acíclicos) admitem ordenação topológica."
        ],
        "keyPoint": "Ordenação topológica existe se e somente se o dígrafo for um DAG (acíclico)."
    },
    {
        "id": "ed-og-ce9",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.13 Algoritmo de Dijkstra",
        "statement": "O algoritmo de Dijkstra garante encontrar sempre o caminho mínimo correto mesmo quando o grafo contém arestas de peso negativo, desde que não existam ciclos negativos.",
        "answer": False,
        "steps": [
            "Dijkstra fecha definitivamente o vértice aberto de menor estimativa dist[u], assumindo que nenhum caminho futuro passando por outros vértices poderá reduzi-lo.",
            "Uma única aresta negativa saindo de um vértice fechado posteriormente pode gerar um atalho mais barato para um vértice já fechado, invalidando a resposta."
        ],
        "keyPoint": "Dijkstra exige todas as arestas com peso >= 0; para pesos negativos (sem ciclo negativo), use Bellman-Ford."
    },
    {
        "id": "ed-og-ce10",
        "category": "ed-ordenacao-grafos",
        "subtopic": "6.14 / 6.15 RLE vs Huffman",
        "statement": "Na árvore de Huffman, os símbolos com maior frequência de ocorrência recebem os códigos binários mais curtos (menor profundidade na árvore), enquanto nenhum código é prefixo de outro.",
        "answer": True,
        "steps": [
            "Como os nós de menor frequência são combinados primeiro na base da árvore, eles terminam mais distantes da raiz (códigos mais longos).",
            "Os símbolos mais frequentes ficam próximos à raiz e todos os símbolos residem exclusivamente nas folhas (código livre de prefixos)."
        ],
        "keyPoint": "Huffman atribui códigos curtos a símbolos frequentes mantendo a propriedade livre de prefixo."
    }
]

CLASSICAL_ED6 = [
    {
        "id": "ed-og-cl1",
        "module": "ed-ordenacao-grafos",
        "source": "Clássico de Ordenação & Análise (Cormen Cap. 7 / Ziviani Cap. 4)",
        "title": "Quicksort Otimizado (Mediana de Três + Sub-rotina Insertion Sort) vs. Merge Sort",
        "problem": (
            "Implemente em C um Quicksort robusto que evite a degradação O(n²) em vetores já ordenados utilizando a técnica de "
            "Mediana de Três (escolhendo o pivô como a mediana entre v[esq], v[meio] e v[dir]) e recorrendo ao Insertion Sort "
            "para subvetores pequenos (tamanho <= 8), imprimindo o vetor ordenado e o total de partições realizadas."
        ),
        "idea": (
            "Em mediana_de_tres(v, esq, dir), ordenamos localmente os 3 elementos v[esq], v[meio] e v[dir] e colocamos a mediana em v[dir - 1] "
            "(ou v[dir] para Lomuto). Em seguida, executamos o particionamento padrão em O(n). Quando dir - esq + 1 <= 8, interrompemos a recursão "
            "e deixamos o Insertion Sort finalizar em O(n), eliminando o overhead de chamadas recursivas nas folhas."
        ),
        "code": """#include <stdio.h>

void trocar(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

void insertion_intervalo(int v[], int esq, int dir) {
    for (int i = esq + 1; i <= dir; i++) {
        int ch = v[i];
        int j = i - 1;
        while (j >= esq && v[j] > ch) {
            v[j + 1] = v[j];
            j--;
        }
        v[j + 1] = ch;
    }
}

int mediana_de_tres(int v[], int esq, int dir) {
    int meio = esq + (dir - esq) / 2;
    if (v[esq] > v[meio]) trocar(&v[esq], &v[meio]);
    if (v[esq] > v[dir])  trocar(&v[esq], &v[dir]);
    if (v[meio] > v[dir]) trocar(&v[meio], &v[dir]);
    /* Agora v[esq] <= v[meio] <= v[dir]; coloca mediana no fim para Lomuto */
    trocar(&v[meio], &v[dir]);
    return v[dir];
}

int particionar(int v[], int esq, int dir) {
    int pivo = mediana_de_tres(v, esq, dir);
    int i = esq - 1;
    for (int j = esq; j < dir; j++) {
        if (v[j] <= pivo) {
            i++;
            trocar(&v[i], &v[j]);
        }
    }
    trocar(&v[i + 1], &v[dir]);
    return i + 1;
}

void quicksort_hibrido(int v[], int esq, int dir, int *particoes) {
    if (esq >= dir) return;
    if (dir - esq + 1 <= 8) {
        insertion_intervalo(v, esq, dir);
        return;
    }
    (*particoes)++;
    int p = particionar(v, esq, dir);
    quicksort_hibrido(v, esq, p - 1, particoes);
    quicksort_hibrido(v, p + 1, dir, particoes);
}

int main(void) {
    int v[12] = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12};
    int particoes = 0;
    quicksort_hibrido(v, 0, 11, &particoes);
    printf("Ordenado: ");
    for (int i = 0; i < 12; i++) printf("%d ", v[i]);
    printf("\\nParticoes executadas: %d\\n", particoes);
    return 0;
}""",
        "trace": (
            "Entrada já ordenada [1..12] (n = 12, pior caso do Lomuto ingênuo):\n"
            "• mediana_de_tres(0, 11): compara v[0]=1, v[5]=6, v[11]=12 -> mediana é 6! Pivô=6 vai para v[11].\n"
            "• particionar retorna p = 5, dividindo exatamente ao meio: [1..5] (tam 5 <= 8) e [7..12] (tam 6 <= 8).\n"
            "• Ambas as metades caem no cutoff <= 8 e são finalizadas por insertion_intervalo em 1 passada O(n).\n"
            "• Total de partições executadas: apenas 1 (contra 11 partições O(n²) do Quicksort sem mediana de três!)."
        )
    },
    {
        "id": "ed-og-cl2",
        "module": "ed-ordenacao-grafos",
        "source": "Clássico de Grafos & Caminhos Mínimos (Cormen Cap. 22 & 24 / Ziviani Cap. 7)",
        "title": "Rede de Roteadores: Menor Latência Total (Dijkstra) com Reconstrução de Rota",
        "problem": (
            "Dada uma rede de N roteadores (0..N-1) representada por matriz de adjacência de latências não negativas, "
            "implemente Dijkstra para calcular a menor latência da origem s = 0 até um destino t e reconstruir o caminho completo "
            "usando um vetor pai[]."
        ),
        "idea": (
            "Além de manter dist[v] e fechado[v], atualizamos pai[v] = u toda vez que uma aresta (u, v) relaxa dist[v] com sucesso. "
            "Ao encerrar Dijkstra, se dist[t] < INF, subimos de t até a origem seguindo pai[atual] e armazenamos em um vetor auxiliar "
            "para imprimir a rota na ordem direta origem -> destino."
        ),
        "code": """#include <stdio.h>

#define N 5
#define INF 999999

void dijkstra_rota(int g[N][N], int origem, int destino) {
    int dist[N], pai[N], fechado[N];
    for (int i = 0; i < N; i++) {
        dist[i] = INF;
        pai[i] = -1;
        fechado[i] = 0;
    }
    dist[origem] = 0;

    for (int passo = 0; passo < N; passo++) {
        int u = -1;
        for (int i = 0; i < N; i++) {
            if (!fechado[i] && (u == -1 || dist[i] < dist[u])) u = i;
        }
        if (u == -1 || dist[u] == INF) break;
        fechado[u] = 1;

        for (int v = 0; v < N; v++) {
            if (g[u][v] > 0 && !fechado[v]) {
                if (dist[u] + g[u][v] < dist[v]) {
                    dist[v] = dist[u] + g[u][v];
                    pai[v] = u;
                }
            }
        }
    }

    printf("Menor latencia (%d -> %d): %d ms\\n", origem, destino, dist[destino]);
    int rota[N], k = 0;
    for (int cur = destino; cur != -1; cur = pai[cur]) {
        rota[k++] = cur;
    }
    printf("Rota: ");
    for (int i = k - 1; i >= 0; i--) {
        printf("%d%s", rota[i], i > 0 ? " -> " : "\\n");
    }
}

int main(void) {
    int rede[N][N] = {
        {0, 10,  3,  0,  0},
        {0,  0,  0,  2,  0},
        {0,  4,  0,  8,  2},
        {0,  0,  0,  0,  5},
        {0,  0,  0,  1,  0}
    };
    dijkstra_rota(rede, 0, 3);
    return 0;
}""",
        "trace": (
            "Origem = 0, Destino = 3:\n"
            "• Passo 1: fecha 0 (dist=0). Relaxa 1(10, pai=0) e 2(3, pai=0).\n"
            "• Passo 2: fecha 2 (dist=3). Relaxa 1(3+4=7, pai=2), 3(3+8=11, pai=2) e 4(3+2=5, pai=2).\n"
            "• Passo 3: fecha 4 (dist=5). Relaxa 3(5+1=6 < 11, pai=4)!\n"
            "• Passo 4: fecha 3 (dist=6) e 1 (dist=7).\n"
            "• Reconstrução via pai[]: 3 <- 4 <- 2 <- 0. Saída: Menor latencia (0 -> 3): 6 ms | Rota: 0 -> 2 -> 4 -> 3."
        )
    }
]

SIMULADO_ED6 = {
    "id": "ed-sim-6",
    "title": "Simulado Oficial ED 06 — Ordenação, Grafos e Compressão",
    "subtitle": "Avaliação cronometrada (2h) estilo ED II: algoritmos de classificação O(n²) / O(n log n) / lineares, grafos (representação, BFS, DFS, MST, Dijkstra) e compressão (RLE e Huffman).",
    "durationSec": 7200,
    "questions": [
        {
            "id": "ed-s6-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Estabilidade e complexidade no Insertion Sort",
            "prompt": "<p>Sobre o algoritmo <strong>Insertion Sort</strong> aplicado a um vetor de <code>n</code> elementos, assinale a alternativa <strong>CORRETA</strong>:</p>",
            "code": "",
            "options": [
                "Seu melhor caso é Θ(n log n) e não é estável.",
                "Seu melhor caso é O(n) quando o vetor já está ordenado, é in-place O(1) e é estável.",
                "Faz no máximo n - 1 comparações no pior caso.",
                "Exige vetor auxiliar de tamanho O(n).",
                "É mais lento que o Selection Sort quando o vetor está quase ordenado."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: o melhor caso é O(n) e ele é estável.",
                "Correta! Insertion Sort faz apenas n - 1 comparações quando já ordenado, usa O(1) espaço e preserva chaves iguais.",
                "Incorreta: no pior caso (vetor invertido) faz n(n-1)/2 comparações.",
                "Incorreta: é in-place (apenas uma variável chave).",
                "Incorreta: em vetores quase ordenados é muito mais rápido que Selection Sort (O(n) vs Θ(n²))."
            ]
        },
        {
            "id": "ed-s6-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Merge Sort vs Quicksort vs Heapsort",
            "prompt": "<p>Qual das comparações abaixo entre <strong>Merge Sort</strong>, <strong>Quicksort</strong> e <strong>Heapsort</strong> é <strong>VERDADEIRA</strong>?</p>",
            "code": "",
            "options": [
                "Apenas o Quicksort garante Θ(n log n) no pior caso.",
                "O Heapsort é estável, enquanto o Merge Sort é instável.",
                "O Merge Sort garante Θ(n log n) no pior caso e é estável (com <=), mas usa O(n) de memória auxiliar em vetores; o Heapsort garante O(n log n) in-place O(1), mas é instável.",
                "O Quicksort é sempre estável com particionamento de Lomuto.",
                "Nenhum deles supera O(n²) em vetores de 1 milhão de elementos."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: Quicksort clássico tem pior caso Θ(n²); Merge Sort e Heapsort garantem O(n log n).",
                "Incorreta: é o oposto quanto à estabilidade.",
                "Correta! Descreve exatamente o trade-off clássico entre Merge Sort e Heapsort.",
                "Incorreta: Lomuto e Hoare são instáveis.",
                "Incorreta: todos ordenam em Θ(n log n) na média (e Merge/Heap também no pior caso)."
            ]
        },
        {
            "id": "ed-s6-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Ordenação em tempo linear e barreira Ω(n log n)",
            "prompt": "<p>Por que o <strong>Counting Sort</strong> consegue ordenar <code>n</code> inteiros no intervalo <code>[0..k]</code> em tempo <code>Θ(n + k)</code>, aparentemente quebrando o limite inferior <code>Ω(n log n)</code>?</p>",
            "code": "",
            "options": [
                "Porque utiliza um pivô aleatório para dividir o vetor.",
                "Porque o limite Ω(n log n) vale apenas para algoritmos baseados em comparações entre chaves, e Counting Sort usa indexação direta pelos valores.",
                "Porque Counting Sort usa recursão em cauda otimizada pelo compilador.",
                "Porque ele descarta chaves repetidas durante a contagem.",
                "Porque na verdade Θ(n + k) é maior que Θ(n log n) para todo k."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: pivô é conceito do Quicksort.",
                "Correta! Counting Sort não compara pares de chaves; usa aritmética/endereçamento direto em C[0..k].",
                "Incorreta: Counting Sort é puramente iterativo.",
                "Incorreta: Counting Sort preserva todas as repetições contando suas frequências.",
                "Incorreta: quando k = O(n), Θ(n + k) = Θ(n) < Θ(n log n)."
            ]
        },
        {
            "id": "ed-s6-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Shellsort e sequência de incrementos",
            "prompt": "<p>Sobre o algoritmo <strong>Shellsort</strong>, assinale a afirmação <strong>CORRETA</strong>:</p>",
            "code": "",
            "options": [
                "É um algoritmo estável que ordena em O(n log n) no pior caso para qualquer sequência de gaps.",
                "Generaliza o Selection Sort utilizando vetor auxiliar.",
                "Realiza passadas de Insertion Sort com salto h decrescente até h = 1, eliminando inversões distantes antes da passada final.",
                "Só funciona se o vetor estiver inicialmente ordenado em ordem decrescente.",
                "Exige recursão de profundidade O(n)."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: Shellsort é instável e a complexidade depende dos gaps.",
                "Incorreta: generaliza o Insertion Sort e é in-place.",
                "Correta! As passadas com h > 1 tornam o vetor h-ordenado (quase ordenado) para a passada final h = 1.",
                "Incorreta: funciona para qualquer entrada.",
                "Incorreta: é iterativo e in-place O(1)."
            ]
        },
        {
            "id": "ed-s6-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Representação de grafos: Matriz vs Lista",
            "prompt": "<p>Em um grafo esparso com <code>|V| = 20.000</code> vértices e <code>|E| = 30.000</code> arestas, deseja-se executar múltiplas buscas BFS e DFS consumindo o mínimo de memória RAM. Qual representação deve ser escolhida e qual será a complexidade de cada busca?</p>",
            "code": "",
            "options": [
                "Matriz de Adjacência; busca em Θ(V + E).",
                "Lista de Adjacência; espaço Θ(V + E) e busca em Θ(V + E).",
                "Matriz de Adjacência; espaço Θ(V + E) e busca em Θ(1).",
                "Lista de Adjacência; espaço Θ(V²) e busca em Θ(V²).",
                "Vetor de Heap; busca em O(log V)."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: Matriz de Adjacência gasta Θ(V²) em espaço e Θ(V²) na BFS/DFS.",
                "Correta! Lista de Adjacência ocupa apenas Θ(V + E) e executa BFS/DFS em Θ(V + E).",
                "Incorreta: Matriz ocupa Θ(V²) em RAM (20.000² células!).",
                "Incorreta: Lista ocupa Θ(V + E), não Θ(V²).",
                "Incorreta: não é representação padrão de grafos nem BFS roda em O(log V)."
            ]
        },
        {
            "id": "ed-s6-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "BFS e caminho mínimo sem pesos",
            "prompt": "<p>Ao executar uma <strong>Busca em Largura (BFS)</strong> partindo do vértice <code>0</code> em um grafo não dirigido e não ponderado, qual afirmação é <strong>FALSA</strong>?</p>",
            "code": "",
            "options": [
                "A BFS utiliza uma Fila (FIFO) para gerenciar os vértices descobertos.",
                "Todos os vértices à distância 2 da origem são visitados antes de qualquer vértice à distância 3.",
                "A primeira vez que um vértice v é alcançado fornece a menor quantidade de arestas de 0 até v.",
                "Deve-se marcar visitado[v] = 1 no momento em que v é enfileirado.",
                "Se o grafo for desconexo, uma única chamada bfs(0) visita obrigatoriamente todos os vértices de todos os componentes."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta (afirmação verdadeira): BFS usa fila FIFO.",
                "Incorreta (afirmação verdadeira): BFS explora por camadas de distância crescente.",
                "Incorreta (afirmação verdadeira): em grafos sem peso, o primeiro alcance é ótimo.",
                "Incorreta (afirmação verdadeira): evita reinserções repetidas na fila.",
                "Correta (afirmação FALSA!): bfs(0) alcança apenas o componente conexo de 0; grafos desconexos exigem laço externo sobre vértices não visitados."
            ]
        },
        {
            "id": "ed-s6-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "DFS: detecção de ciclos em dígrafos e Ordenação Topológica",
            "prompt": "<p>Durante uma DFS com 3 cores (<code>BRANCO</code>, <code>CINZA</code>, <code>PRETO</code>) em um grafo dirigido <code>G</code>, encontra-se um arco <code>(u, v)</code> onde <code>v</code> está <code>CINZA</code>. O que isso implica sobre <code>G</code>?</p>",
            "code": "",
            "options": [
                "G é obrigatoriamente um DAG e v deve preceder u na ordenação topológica.",
                "G possui ao menos um ciclo direcionado, portanto NÃO admite ordenação topológica.",
                "u e v pertencem a componentes fortemente conexos distintos sem ciclo.",
                "A DFS deve reiniciar a partir de v com uma fila FIFO.",
                "O grafo possui apenas arestas de peso negativo."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: um arco para vértice CINZA prova a existência de ciclo (logo NÃO é DAG).",
                "Correta! v CINZA está ativo na pilha de recursão atual (é ancestral de u), fechando um ciclo que impede ordenação topológica.",
                "Incorreta: como há caminho de v até u e arco (u, v), u e v estão no mesmo ciclo/componente.",
                "Incorreta: não se converte DFS em BFS.",
                "Incorreta: 3 cores detectam estrutura cíclica, sem relação com pesos negativos."
            ]
        },
        {
            "id": "ed-s6-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Prim e Kruskal (Árvore Geradora Mínima)",
            "prompt": "<p>Um grafo conexo não dirigido ponderado tem <code>8</code> vértices e <code>15</code> arestas de pesos positivos distintos. Aplicando os algoritmos de <strong>Prim</strong> e <strong>Kruskal</strong>, é <strong>CORRETO</strong> afirmar que:</p>",
            "code": "",
            "options": [
                "Ambos encontrarão uma árvore geradora com exatamente 7 arestas e o mesmo custo total mínimo.",
                "Prim encontrará uma árvore com 8 arestas e Kruskal com 7 arestas.",
                "Kruskal calcula a menor distância da raiz até cada vértice individualmente, igual a Dijkstra.",
                "Prim permite que ciclos permaneçam na solução se tiverem peso pequeno.",
                "Kruskal exige matriz de adjacência e não pode usar lista de arestas."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Como os pesos são distintos, a MST é única, possui |V| - 1 = 7 arestas e custo mínimo idêntico em Prim e Kruskal.",
                "Incorreta: toda MST sobre 8 vértices tem exatamente 7 arestas.",
                "Incorreta: MST minimiza a soma global da árvore, não as distâncias individuais de fonte única.",
                "Incorreta: MST é uma árvore, portanto estritamente acíclica.",
                "Incorreta: Kruskal opera justamente sobre uma lista de arestas ordenadas."
            ]
        },
        {
            "id": "ed-s6-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Algoritmo de Dijkstra",
            "prompt": "<p>Qual alternativa descreve corretamente o funcionamento e o limite de validade do algoritmo de <strong>Dijkstra</strong>?</p>",
            "code": "",
            "options": [
                "Funciona com arestas de peso negativo desde que o grafo seja acíclico.",
                "Calcula caminhos mínimos de fonte única em grafos com pesos w >= 0, fechando a cada passo o vértice aberto de menor estimativa e relaxando seus vizinhos.",
                "Constrói sempre uma Árvore Geradora Mínima usando Union-Find.",
                "Executa em O(V + E) para qualquer grafo ponderado sem uso de fila de prioridade.",
                "Usa pilha LIFO em vez de escolha gulosa."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: mesmo em DAGs sem ciclos, uma aresta negativa pode invalidar um vértice já fechado por Dijkstra (em DAGs com negativos usa-se relaxamento em ordem topológica).",
                "Correta! Descreve exatamente a escolha gulosa, o relaxamento e a exigência w >= 0.",
                "Incorreta: quem constrói MST com Union-Find é Kruskal.",
                "Incorreta: Dijkstra custa O(V²) com vetor ou O((V+E) log V) com heap binário.",
                "Incorreta: Dijkstra seleciona o mínimo aberto (fila de prioridade), não LIFO."
            ]
        },
        {
            "id": "ed-s6-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Compressão RLE e Codificação de Huffman",
            "prompt": "<p>Dados os símbolos com frequências <code>X: 50</code>, <code>Y: 25</code>, <code>Z: 15</code> e <code>W: 10</code>, ao construir o código de <strong>Huffman</strong> ótimo, quantos bits terá o código do símbolo mais frequente (<code>X</code>) e por que a decodificação nunca é ambígua?</p>",
            "code": "",
            "options": [
                "3 bits; porque todos os símbolos têm o mesmo tamanho.",
                "2 bits; porque a árvore de Huffman é sempre completa e balanceada.",
                "1 bit; porque W(10)+Z(15)=25, 25+Y(25)=50 e 50+X(50)=100, e nenhum código é prefixo de outro pois apenas folhas guardam símbolos.",
                "4 bits; porque X fica na maior profundidade.",
                "1 bit; porque Huffman usa RLE internamente."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: o símbolo mais frequente fica na menor profundidade, nunca na maior.",
                "Incorreta: árvore de Huffman frequentemente é desbalanceada quando há frequências assimétricas.",
                "Correta! W+Z=25, +Y=50, +X=100 deixa X como filho direto da raiz (1 bit) e garante código livre de prefixos.",
                "Incorreta: 4 bits seria maior que o necessário.",
                "Incorreta: Huffman e RLE são algoritmos distintos."
            ]
        },
        {
            "id": "ed-s6-q11",
            "part": 2,
            "type": "trace",
            "points": 1.0,
            "title": "Teste de mesa: Particionamento de Lomuto (Quicksort)",
            "prompt": "<p>Rastreie manualmente a execução do código C abaixo, que aplica uma chamada de <code>particionar</code> (esquema de Lomuto) sobre o vetor <code>v</code>.</p>",
            "code": (
                "#include <stdio.h>\n\n"
                "int particionar(int v[], int esq, int dir) {\n"
                "    int pivo = v[dir];\n"
                "    int i = esq - 1;\n"
                "    for (int j = esq; j < dir; j++) {\n"
                "        if (v[j] <= pivo) {\n"
                "            i++;\n"
                "            int t = v[i]; v[i] = v[j]; v[j] = t;\n"
                "        }\n"
                "    }\n"
                "    int t = v[i + 1]; v[i + 1] = v[dir]; v[dir] = t;\n"
                "    return i + 1;\n"
                "}\n\n"
                "int main(void) {\n"
                "    int v[5] = {45, 12, 30, 8, 20};\n"
                "    int p = particionar(v, 0, 4);\n"
                "    printf(\"p=%d | %d %d %d %d %d\\n\", p, v[0], v[1], v[2], v[3], v[4]);\n"
                "    return 0;\n"
                "}"
            ),
            "partAPrompt": "Parte A (0,6 pt): Qual é a saída exata impressa no console (stdout)?",
            "partAPoints": 0.6,
            "expectedOutput": "p=2 | 12 8 20 45 30",
            "partBPrompt": "Parte B (0,4 pt): Explique qual propriedade o índice retornado p satisfaz após a partição e por que a chamada recursiva seguinte exclui p.",
            "partBPoints": 0.4,
            "partBKeywords": ["pivo", "esquerda", "direita", "definitiva", "menores", "maiores"],
            "partBModel": "Após a partição, todos os elementos à esquerda de p são menores ou iguais ao pivô (20) e todos à direita são maiores que o pivô. Logo o pivô já está em sua posição ordenada definitiva e não precisa entrar nas chamadas recursivas [esq..p-1] e [p+1..dir].",
            "traceSteps": [
                "Linha 4: pivo = v[4] = 20, i = -1.",
                "j = 0: v[0] = 45 > 20 (não entra no if).",
                "j = 1: v[1] = 12 <= 20 -> i = 0, troca v[0] e v[1] -> [12, 45, 30, 8, 20].",
                "j = 2: v[2] = 30 > 20 (não entra no if).",
                "j = 3: v[3] = 8 <= 20 -> i = 1, troca v[1] e v[3] -> [12, 8, 30, 45, 20].",
                "Linha 12: troca v[i+1]=v[2] (30) com v[4] (20) -> [12, 8, 20, 45, 30], retorna p = 2."
            ]
        },
        {
            "id": "ed-s6-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: Busca em Largura (BFS) em Matriz de Adjacência",
            "prompt": "<p>A função <code>bfs</code> abaixo deveria calcular a menor distância em saltos a partir de <code>origem</code>, mas possui <strong>4 bugs lógicos</strong> graves. Indique as linhas problemáticas e suas correções.</p>",
            "numberedCode": [
                "void bfs(int mat[5][5], int n, int origem) {",
                "    int dist[5], vis[5], fila[5];",
                "    int ini = 0, fim = 0;",
                "    for (int i = 0; i < n; i++) { dist[i] = 0; vis[i] = 0; }",
                "    fila[fim++] = origem;",
                "    while (ini <= fim) {",
                "        int u = fila[ini++];",
                "        for (int v = 0; v < n; v++) {",
                "            if (mat[u][v] == 1 && !vis[v]) {",
                "                dist[v] = dist[u];",
                "                fila[fim++] = v;",
                "            }",
                "        }",
                "    }",
                "}"
            ],
            "bugs": [
                {
                    "line": 4,
                    "altLines": [],
                    "problem": "Inicializou dist[i] = 0 para todos os vértices em vez de -1 (impede distinguir vértice não alcançado da origem, além de dist[origem]=0).",
                    "explanation": "Inicializar dist[i] = -1 para todos e depois definir dist[origem] = 0.",
                    "fix": "for (int i = 0; i < n; i++) { dist[i] = -1; vis[i] = 0; } dist[origem] = 0;",
                    "keywords": ["dist", "-1", "inicializ"]
                },
                {
                    "line": 5,
                    "altLines": [],
                    "problem": "Enfileirou origem sem marcar vis[origem] = 1 (origem pode ser revisitada/reenfileirada por vizinhos).",
                    "explanation": "Marcar vis[origem] = 1; e dist[origem] = 0; antes de enfileirar origem.",
                    "fix": "vis[origem] = 1; dist[origem] = 0; fila[fim++] = origem;",
                    "keywords": ["vis[origem]", "origem", "visitado"]
                },
                {
                    "line": 6,
                    "altLines": [],
                    "problem": "Condição do laço é while (ini <= fim); quando ini == fim a fila já está vazia, lendo lixo além de fim!",
                    "explanation": "Trocar a condição para while (ini < fim) {",
                    "fix": "while (ini < fim) {",
                    "keywords": ["ini < fim", "ini <= fim", "fila"]
                },
                {
                    "line": 10,
                    "altLines": [11],
                    "problem": "Copiou dist[v] = dist[u] (faltou + 1) e esqueceu de marcar vis[v] = 1 antes de enfileirar v!",
                    "explanation": "Atualizar para vis[v] = 1; e dist[v] = dist[u] + 1; antes de enfileirar.",
                    "fix": "vis[v] = 1; dist[v] = dist[u] + 1; fila[fim++] = v;",
                    "keywords": ["+ 1", "vis[v]", "marcar"]
                }
            ]
        },
        {
            "id": "ed-s6-q13",
            "part": 2,
            "type": "step_code",
            "points": 1.0,
            "title": "Implementação Guiada: Insertion Sort com Contagem de Deslocamentos",
            "prompt": "<p>Responda à Parte A conceitual e implemente o programa em C na Parte B (código auto-contido, sem <code>switch</code>, <code>do-while</code> ou operador ternário <code>?:</code>).</p>",
            "partAPrompt": "Parte A (0,4 pt): Explique por que o Insertion Sort atinge complexidade O(n) em vetores já ordenados e qual operador de comparação garante sua estabilidade.",
            "partAPoints": 0.4,
            "partAKeywords": ["invers", "while", "estrito", "estabilidade", "desloca", "ordenado"],
            "partAModel": "Quando o vetor já está ordenado, a condição v[j] > chave falha na 1ª verificação para cada i, fazendo 0 deslocamentos e apenas n - 1 comparações (O(n)). Usar o operador estrito '>' (e não '>=') impede que elementos iguais se ultrapassem, garantindo estabilidade.",
            "partBPrompt": "Parte B (0,6 pt): Leia n (1 <= n <= 100) e n inteiros. Ordene o vetor em ordem crescente usando Insertion Sort contando quantos deslocamentos (v[j + 1] = v[j]) foram executados. Imprima na 1ª linha os elementos ordenados separados por espaço (sem espaço sobrando ou com quebra de linha ao final) e na 2ª linha 'Deslocamentos: <qtd>'.",
            "partBPoints": 0.6,
            "ioExample": "Entrada:\n5\n4 2 5 1 3\n\nSaída:\n1 2 3 4 5\nDeslocamentos: 6",
            "starter": (
                "#include <stdio.h>\n\n"
                "int main(void) {\n"
                "    int n;\n"
                "    int v[100];\n"
                "    scanf(\"%d\", &n);\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        scanf(\"%d\", &v[i]);\n"
                "    }\n"
                "    // Implemente Insertion Sort contando deslocamentos\n"
                "    return 0;\n"
                "}\n"
            ),
            "tests": [
                {
                    "in": "5\n4 2 5 1 3\n",
                    "out": "1 2 3 4 5\nDeslocamentos: 6\n"
                },
                {
                    "in": "4\n10 20 30 40\n",
                    "out": "10 20 30 40\nDeslocamentos: 0\n"
                },
                {
                    "in": "4\n40 30 20 10\n",
                    "out": "10 20 30 40\nDeslocamentos: 6\n"
                }
            ],
            "modelCode": (
                "#include <stdio.h>\n\n"
                "int main(void) {\n"
                "    int n;\n"
                "    int v[100];\n"
                "    scanf(\"%d\", &n);\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        scanf(\"%d\", &v[i]);\n"
                "    }\n\n"
                "    int desloc = 0;\n"
                "    for (int i = 1; i < n; i++) {\n"
                "        int chave = v[i];\n"
                "        int j = i - 1;\n"
                "        while (j >= 0 && v[j] > chave) {\n"
                "            v[j + 1] = v[j];\n"
                "            j--;\n"
                "            desloc++;\n"
                "        }\n"
                "        v[j + 1] = chave;\n"
                "    }\n\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        if (i > 0) {\n"
                "            printf(\" \");\n"
                "        }\n"
                "        printf(\"%d\", v[i]);\n"
                "    }\n"
                "    printf(\"\\nDeslocamentos: %d\\n\", desloc);\n"
                "    return 0;\n"
                "}\n"
            ),
            "solutionNote": "O contador desloc incrementa a cada cópia v[j + 1] = v[j], refletindo exatamente o número de inversões do vetor."
        },
        {
            "id": "ed-s6-q14",
            "part": 2,
            "type": "code",
            "points": 2.0,
            "title": "Implementação Completa: Matriz de Adjacência e Busca em Largura (BFS)",
            "prompt": (
                "<p>Escreva um programa auto-contido em C (sem <code>switch</code>, <code>do-while</code> ou operador ternário <code>?:</code>) que construa um grafo não dirigido via matriz de adjacência e execute uma <strong>BFS</strong>:</p>"
                "<ol>"
                "<li>Leia três inteiros: <code>n</code> (número de vértices, <code>1 &lt;= n &lt;= 20</code>), <code>m</code> (número de arestas) e <code>origem</code> (<code>0 .. n-1</code>).</li>"
                "<li>Leia <code>m</code> pares <code>u v</code> e registre a aresta não dirigida na matriz de adjacência (armazenada em vetor 1D <code>int mat[400];</code> usando índice <code>u * n + v</code> e <code>v * n + u</code>).</li>"
                "<li>Execute BFS a partir de <code>origem</code>, explorando vizinhos <code>v</code> sempre em ordem crescente de índice (<code>0 .. n-1</code>).</li>"
                "<li>Imprima exatamente duas linhas:<br>"
                "<code>Ordem BFS: &lt;lista separada por espacos&gt;</code><br>"
                "<code>Distancias: 0:&lt;d0&gt; 1:&lt;d1&gt; ...</code> (use <code>-1</code> para vértices não alcançáveis).</li>"
                "</ol>"
            ),
            "ioExample": "Entrada:\n4 4 0\n0 1\n0 2\n1 3\n2 3\n\nSaída:\nOrdem BFS: 0 1 2 3\nDistancias: 0:0 1:1 2:1 3:2",
            "starter": (
                "#include <stdio.h>\n\n"
                "int main(void) {\n"
                "    int n, m, origem;\n"
                "    int mat[400];\n"
                "    int dist[20];\n"
                "    int vis[20];\n"
                "    int fila[20];\n"
                "    scanf(\"%d %d %d\", &n, &m, &origem);\n"
                "    // 1. Zere mat, inicialize dist=-1 e vis=0\n"
                "    // 2. Leia m arestas (u, v) nao dirigidas\n"
                "    // 3. Execute BFS a partir de origem e imprima Ordem BFS e Distancias\n"
                "    return 0;\n"
                "}\n"
            ),
            "tests": [
                {
                    "in": "4 4 0\n0 1\n0 2\n1 3\n2 3\n",
                    "out": "Ordem BFS: 0 1 2 3\nDistancias: 0:0 1:1 2:1 3:2\n"
                },
                {
                    "in": "5 3 0\n0 2\n2 4\n1 3\n",
                    "out": "Ordem BFS: 0 2 4\nDistancias: 0:0 1:-1 2:1 3:-1 4:2\n"
                },
                {
                    "in": "4 3 2\n0 1\n1 2\n2 3\n",
                    "out": "Ordem BFS: 2 1 3 0\nDistancias: 0:2 1:1 2:0 3:1\n"
                }
            ],
            "modelCode": (
                "#include <stdio.h>\n\n"
                "int main(void) {\n"
                "    int n, m, origem;\n"
                "    int mat[400];\n"
                "    int dist[20];\n"
                "    int vis[20];\n"
                "    int fila[20];\n"
                "    int ordem[20];\n"
                "    scanf(\"%d %d %d\", &n, &m, &origem);\n\n"
                "    for (int i = 0; i < n * n; i++) {\n"
                "        mat[i] = 0;\n"
                "    }\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        dist[i] = -1;\n"
                "        vis[i] = 0;\n"
                "    }\n\n"
                "    for (int i = 0; i < m; i++) {\n"
                "        int u, v;\n"
                "        scanf(\"%d %d\", &u, &v);\n"
                "        mat[u * n + v] = 1;\n"
                "        mat[v * n + u] = 1;\n"
                "    }\n\n"
                "    int ini = 0, fim = 0, ord_len = 0;\n"
                "    vis[origem] = 1;\n"
                "    dist[origem] = 0;\n"
                "    fila[fim++] = origem;\n\n"
                "    while (ini < fim) {\n"
                "        int u = fila[ini++];\n"
                "        ordem[ord_len++] = u;\n"
                "        for (int v = 0; v < n; v++) {\n"
                "            if (mat[u * n + v] == 1 && vis[v] == 0) {\n"
                "                vis[v] = 1;\n"
                "                dist[v] = dist[u] + 1;\n"
                "                fila[fim++] = v;\n"
                "            }\n"
                "        }\n"
                "    }\n\n"
                "    printf(\"Ordem BFS:\");\n"
                "    for (int i = 0; i < ord_len; i++) {\n"
                "        printf(\" %d\", ordem[i]);\n"
                "    }\n"
                "    printf(\"\\nDistancias:\");\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        printf(\" %d:%d\", i, dist[i]);\n"
                "    }\n"
                "    printf(\"\\n\");\n"
                "    return 0;\n"
                "}\n"
            ),
            "solutionNote": "Representa a matriz de adjacência n x n em vetor contíguo mat[u * n + v], marca vis[v] = 1 ao enfileirar e calcula todas as distâncias mínimas em número de arestas."
        }
    ]
}


def build_module() -> dict:
    """Retorna o dicionário completo do módulo 'ed-ordenacao-grafos' conforme schema.json."""
    return {
        "topics": TOPICS_ED6,
        "mcqs": MCQS_ED6,
        "certo_errado": CERTO_ERRADO_ED6,
        "classical": CLASSICAL_ED6,
        "simulado": SIMULADO_ED6,
    }
