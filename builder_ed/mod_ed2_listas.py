"""Módulo 2 de Estrutura de Dados (Frente ED I) — Listas Sequenciais e Encadeadas.

Exporta `build_module() -> dict` seguindo o contrato de `schema.json`:
- 16 tópicos (`ed-2-1` .. `ed-2-16`)
- 30 questões objetivas A–E (`ed-listas-q1` .. `ed-listas-q30`)
- 10 itens Certo/Errado (`ed-listas-ce1` .. `ed-listas-ce10`)
- 2 problemas clássicos (`ed-listas-cl1`, `ed-listas-cl2`)
- 1 simulado oficial (`ed-sim-2`, 14 questões: `ed-s2-q1` .. `ed-s2-q14`)
"""
from __future__ import annotations


TOPICS_ED_LISTAS = [
    {
        "id": "ed-2-1",
        "num": "2.1",
        "title": "Conceito e Operações do TAD Lista Linear",
        "pdfRef": "Ziviani Cap. 3 (3.1, pp. 148-151)",
        "summary": "Compreenda a Lista Linear como um Tipo Abstrato de Dados (TAD) caracterizado pela relação de ordem posicional entre elementos e suas operações contratuais.",
        "conceptHtml": (
            "<p>Imagine uma <strong>fila de vagões numerados</strong> onde cada posição <code>0, 1, ..., n-1</code> guarda uma carga e possui um único predecessor (exceto o primeiro) e um único sucessor (exceto o último). "
            "Na <strong>ponte com ATP</strong>, você já manipulou vetores e <code>struct</code> em C; agora elevamos esses mecanismos ao nível de <strong>Tipo Abstrato de Dados (TAD)</strong>: definimos <em>o que</em> a lista faz antes de escolher <em>como</em> os bytes ficam na RAM.</p>"
            "<p>Formalmente, uma <strong>Lista Linear</strong> é uma sequência finita de <code>n >= 0</code> elementos homogêneos <code>(a_0, a_1, ..., a_{n-1})</code>. "
            "Quando <code>n == 0</code>, temos uma lista vazia. Ao contrário de pilhas e filas (que restringem acesso às extremidades), a lista linear permite consultar, inserir e remover em <strong>qualquer posição válida</strong>.</p>"
            "<p>As operações essenciais do contrato do TAD Lista incluem: <code>criar()</code>, <code>vazia()</code>, <code>tamanho()</code>, <code>obter(pos)</code>, <code>buscar(chave)</code>, <code>inserir(pos, elem)</code>, <code>remover(pos)</code> e <code>destruir()</code>. "
            "A escolha da representação interna (contígua em vetor ou encadeada por ponteiros) não muda a assinatura do TAD, mas altera drasticamente a complexidade assintótica de cada operação.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

/* Contrato de TAD Lista Linear (interface abstrata via struct opaca) */
typedef struct {
    int *dados;
    int tamanho;
    int capacidade;
} ListaTAD;

ListaTAD *lista_criar(int cap) {
    ListaTAD *L = (ListaTAD *) malloc(sizeof(ListaTAD));
    if (L == NULL) return NULL;
    L->dados = (int *) malloc(cap * sizeof(int));
    L->tamanho = 0;
    L->capacidade = cap;
    return L;
}

int lista_inserir_fim(ListaTAD *L, int valor) {
    if (L == NULL || L->tamanho >= L->capacidade) return 0;
    L->dados[L->tamanho] = valor;
    L->tamanho++;
    return 1;
}

int lista_obter(const ListaTAD *L, int pos, int *out) {
    if (L == NULL || pos < 0 || pos >= L->tamanho) return 0;
    *out = L->dados[pos];
    return 1;
}

void lista_destruir(ListaTAD *L) {
    if (L == NULL) return;
    free(L->dados);
    free(L);
}

int main(void) {
    ListaTAD *L = lista_criar(4);
    int val = 0;
    lista_inserir_fim(L, 10);
    lista_inserir_fim(L, 25);
    if (lista_obter(L, 1, &val)) {
        printf("Posicao 1 = %d | Tam = %d\\n", val, L->tamanho);
    }
    lista_destruir(L);
    return 0;
}""",
        "logicSteps": [
            "lista_criar aloca a estrutura descritora do TAD e o armazenamento interno com tamanho inicial zero.",
            "lista_inserir_fim valida a pré-condição de capacidade antes de gravar o elemento e incrementar tamanho.",
            "lista_obter verifica os limites [0, tamanho - 1] e devolve o dado por referência via ponteiro int *out.",
            "lista_destruir libera primeiro o buffer interno e depois a struct descritora, evitando memory leak."
        ],
        "pitfall": (
            "Misturar <strong>especificação do TAD</strong> com <strong>detalhes de implementação</strong>: o código cliente nunca deve alterar "
            "<code>L->tamanho</code> diretamente ou assumir que existe um vetor contíguo por trás, pois isso quebra o encapsulamento caso a lista passe a ser encadeada."
        ),
        "memoryDiagram": {
            "caption": "Descritor do TAD ListaTAD na Heap apontando para o bloco contíguo de elementos.",
            "cells": [
                {"idx": 0, "addr": "0x3000", "val": "0x3100", "tag": "L->dados (ponteiro)"},
                {"idx": 1, "addr": "0x3008", "val": "2", "tag": "L->tamanho"},
                {"idx": 2, "addr": "0x300C", "val": "4", "tag": "L->capacidade"},
                {"idx": 3, "addr": "0x3100", "val": "10", "tag": "dados[0]"},
                {"idx": 4, "addr": "0x3104", "val": "25", "tag": "dados[1]"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-1",
                "tabLabel": "Operações TAD",
                "badge": "1D • TAD Lista",
                "title": "Ciclo de vida de uma Lista Linear via TAD",
                "desc": "Acompanhe criação, inserções e consulta respeitando as invariantes tamanho <= capacidade.",
                "kind": "1d",
                "codeLines": [
                    "ListaTAD *L = lista_criar(4);",
                    "lista_inserir_fim(L, 10);",
                    "lista_inserir_fim(L, 25);",
                    "lista_obter(L, 1, &val);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"tamanho": "0", "capacidade": "4", "val": "0"},
                        "note": "TAD inicializado vazio com capacidade para 4 inteiros.",
                        "cells": [
                            {"idx": 0, "addr": "0x3100", "label": "[0]", "val": "-", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x3104", "label": "[1]", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x3108", "label": "[2]", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "0x310C", "label": "[3]", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"tamanho": "1", "capacidade": "4", "val": "0"},
                        "note": "Insere 10 no índice 0 e atualiza tamanho para 1.",
                        "cells": [
                            {"idx": 0, "addr": "0x3100", "label": "[0]", "val": "10", "active": True, "ptrs": ["tam"]},
                            {"idx": 1, "addr": "0x3104", "label": "[1]", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x3108", "label": "[2]", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "0x310C", "label": "[3]", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"tamanho": "2", "capacidade": "4", "val": "0"},
                        "note": "Insere 25 no índice 1 e atualiza tamanho para 2.",
                        "cells": [
                            {"idx": 0, "addr": "0x3100", "label": "[0]", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x3104", "label": "[1]", "val": "25", "active": True, "ptrs": ["tam"]},
                            {"idx": 2, "addr": "0x3108", "label": "[2]", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "0x310C", "label": "[3]", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"tamanho": "2", "capacidade": "4", "val": "25"},
                        "note": "lista_obter lê o índice 1 em O(1) e grava 25 em val via ponteiro.",
                        "cells": [
                            {"idx": 0, "addr": "0x3100", "label": "[0]", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x3104", "label": "[1]", "val": "25", "active": True, "ptrs": ["pos=1"]},
                            {"idx": 2, "addr": "0x3108", "label": "[2]", "val": "-", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "0x310C", "label": "[3]", "val": "-", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-2",
        "num": "2.2",
        "title": "Lista Sequencial por Arranjo Estático",
        "pdfRef": "Ziviani Cap. 3 (3.1.1, pp. 152-156)",
        "summary": "Analise a implementação em vetor fixo contíguo: acesso direto O(1) por índice versus deslocamentos O(n) em inserções e remoções intermediárias.",
        "conceptHtml": (
            "<p>Pense em uma <strong>fileira de cadeiras fixas no cinema</strong>: você chega direto à cadeira 7 calculando a distância a partir da primeira, mas se alguém quiser sentar na cadeira 2 sem deixar buraco, todos da cadeira 2 em diante precisam levantar e andar uma cadeira para o lado. "
            "Na <strong>ponte com ATP</strong>, isso usa diretamente um vetor estático dentro de uma <code>struct</code> e aritmética de endereços <code>base + i * sizeof(T)</code>.</p>"
            "<p>Na lista sequencial estática, os <code>n</code> elementos válidos ocupam exatamente as posições contíguas <code>0 .. n-1</code> de um array de tamanho <code>MAX</code>. "
            "O acesso por posição <code>obter(k)</code> é <strong>O(1)</strong>. Porém, inserir na posição <code>k</code> exige deslocar <code>n - k</code> elementos para a direita (de trás para frente, para não sobrescrever dados), resultando em <strong>O(n)</strong> no pior caso (inserção no início, <code>k = 0</code>).</p>"
            "<p>De forma simétrica, remover da posição <code>k</code> exige deslocar <code>n - k - 1</code> elementos para a esquerda (da esquerda para a direita), também custando <strong>O(n)</strong> no pior caso. A inserção e remoção no final são <strong>O(1)</strong>, desde que <code>n < MAX</code>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#define MAX 5

typedef struct {
    int itens[MAX];
    int n;
} ListaSeq;

int inserir_pos(ListaSeq *L, int pos, int x) {
    if (L->n >= MAX || pos < 0 || pos > L->n) return 0;
    /* Desloca da direita para a esquerda para evitar sobrescrita */
    for (int i = L->n; i > pos; i--) {
        L->itens[i] = L->itens[i - 1];
    }
    L->itens[pos] = x;
    L->n++;
    return 1;
}

int remover_pos(ListaSeq *L, int pos, int *removido) {
    if (L->n <= 0 || pos < 0 || pos >= L->n) return 0;
    *removido = L->itens[pos];
    /* Desloca da esquerda para a direita tapando a lacuna */
    for (int i = pos; i < L->n - 1; i++) {
        L->itens[i] = L->itens[i + 1];
    }
    L->n--;
    return 1;
}

int main(void) {
    ListaSeq L = {{10, 30, 40}, 3};
    int rem = 0;
    inserir_pos(&L, 1, 20);
    remover_pos(&L, 2, &rem);
    for (int i = 0; i < L.n; i++) printf("%d ", L.itens[i]);
    printf("| rem=%d\\n", rem);
    return 0;
}""",
        "logicSteps": [
            "inserir_pos recusa posições fora de [0, n] ou quando n == MAX (overflow estático).",
            "Para inserir em pos, o laço retrocede de i = n até pos + 1 copiando itens[i-1] para itens[i].",
            "remover_pos guarda L->itens[pos] em *removido e puxa itens[i+1] para itens[i] até n - 2.",
            "Ambas as operações mantêm a invariante de contiguidade sem lacunas entre 0 e n - 1."
        ],
        "pitfall": (
            "Deslocar os elementos na <strong>ordem errada</strong> durante a inserção: fazer <code>for (i = pos; i &lt; n; i++) itens[i+1] = itens[i];</code> "
            "replica o mesmo valor por todo o vetor e apaga os dados seguintes. Na inserção desloca-se de trás para frente; na remoção, de frente para trás."
        ),
        "memoryDiagram": {
            "caption": "Inserção do valor 20 na posição 1 em um vetor contíguo de capacidade MAX = 5.",
            "cells": [
                {"idx": 0, "addr": "0x4000", "val": "10", "tag": "itens[0] (inalterado)"},
                {"idx": 1, "addr": "0x4004", "val": "20", "tag": "itens[1] (novo)"},
                {"idx": 2, "addr": "0x4008", "val": "30", "tag": "itens[2] (deslocado)"},
                {"idx": 3, "addr": "0x400C", "val": "40", "tag": "itens[3] (deslocado)"},
                {"idx": 4, "addr": "0x4010", "val": "n=4", "tag": "L.n atualizado"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-2",
                "tabLabel": "Shift na Inserção",
                "badge": "1D • Vetor Contíguo",
                "title": "Deslocamento para inserção em pos = 1",
                "desc": "Observe os deslocamentos da direita para a esquerda antes de gravar 20 em itens[1].",
                "kind": "1d",
                "codeLines": [
                    "// L = [10, 30, 40], n = 3",
                    "L->itens[3] = L->itens[2]; // 40",
                    "L->itens[2] = L->itens[1]; // 30",
                    "L->itens[1] = 20; L->n++;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"pos": "1", "x": "20", "n": "3"},
                        "note": "Estado inicial: [10, 30, 40] ocupando índices 0..2.",
                        "cells": [
                            {"idx": 0, "addr": "0x4000", "label": "[0]", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x4004", "label": "[1]", "val": "30", "active": False, "ptrs": ["pos"]},
                            {"idx": 2, "addr": "0x4008", "label": "[2]", "val": "40", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "0x400C", "label": "[3]", "val": "-", "active": False, "ptrs": ["n"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"i": "3", "n": "3"},
                        "note": "Copia itens[2] (40) para itens[3].",
                        "cells": [
                            {"idx": 0, "addr": "0x4000", "label": "[0]", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x4004", "label": "[1]", "val": "30", "active": False, "ptrs": ["pos"]},
                            {"idx": 2, "addr": "0x4008", "label": "[2]", "val": "40", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "0x400C", "label": "[3]", "val": "40", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"i": "2", "n": "3"},
                        "note": "Copia itens[1] (30) para itens[2].",
                        "cells": [
                            {"idx": 0, "addr": "0x4000", "label": "[0]", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x4004", "label": "[1]", "val": "30", "active": False, "ptrs": ["pos"]},
                            {"idx": 2, "addr": "0x4008", "label": "[2]", "val": "30", "active": True, "ptrs": []},
                            {"idx": 3, "addr": "0x400C", "label": "[3]", "val": "40", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"pos": "1", "x": "20", "n": "4"},
                        "note": "Grava 20 em itens[1] e incrementa n para 4.",
                        "cells": [
                            {"idx": 0, "addr": "0x4000", "label": "[0]", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x4004", "label": "[1]", "val": "20", "active": True, "ptrs": ["pos"]},
                            {"idx": 2, "addr": "0x4008", "label": "[2]", "val": "30", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "0x400C", "label": "[3]", "val": "40", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-3",
        "num": "2.3",
        "title": "Lista Sequencial Dinâmica (Redimensionamento Amortizado)",
        "pdfRef": "Cormen 3ª ed. Cap. 17 (17.4, pp. 384-392); Ziviani Cap. 3 (3.1.1, pp. 152-156)",
        "summary": "Entenda como dobrar a capacidade com realloc() garante custo amortizado O(1) por inserção ao final, em contraste com o crescimento linear O(n²).",
        "conceptHtml": (
            "<p>Se uma <strong>mochila fica pequena a cada viagem</strong> e você troca por uma apenas 1 bolso maior, acabará reempacotando tudo quase toda hora; se você <strong>dobra o tamanho da mochila</strong> sempre que enche, as trocas ficam exponencialmente mais raras. "
            "Na <strong>ponte com ATP</strong>, aplicamos <code>realloc</code> na Heap usando um ponteiro temporário <code>tmp</code> para não perder o bloco antigo se a realocação falhar.</p>"
            "<p>Em uma lista sequencial dinâmica (como <code>std::vector</code> ou <code>ArrayList</code>), quando <code>tamanho == capacidade</code>, dobramos a capacidade (<code>nova_cap = 2 * capacidade</code>) e copiamos os <code>n</code> elementos para o novo bloco. "
            "Embora uma única inserção que dispara o redimensionamento custe <code>O(n)</code>, ao longo de <code>n</code> inserções sucessivas a partir da capacidade 1 o número total de cópias é <code>1 + 2 + 4 + ... + n/2 &lt; n</code>. Portanto, o <strong>custo amortizado por inserção é O(1)</strong>.</p>"
            "<p>Por outro lado, crescer a capacidade por uma constante fixa (<code>cap + k</code>) força realocações a cada <code>k</code> passos, somando <code>O(n²/k) = O(n²)</code> no total, ou seja, <strong>O(n) amortizado</strong> por inserção.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int *dados;
    int tam;
    int cap;
} VetorDin;

int vet_push(VetorDin *v, int x) {
    if (v->tam == v->cap) {
        int nova_cap = (v->cap == 0) ? 2 : v->cap * 2;
        int *tmp = (int *) realloc(v->dados, nova_cap * sizeof(int));
        if (tmp == NULL) return 0; /* preserva v->dados intacto */
        v->dados = tmp;
        v->cap = nova_cap;
    }
    v->dados[v->tam] = x;
    v->tam++;
    return 1;
}

int main(void) {
    VetorDin v = {NULL, 0, 0};
    for (int i = 1; i <= 5; i++) {
        vet_push(&v, i * 10);
        printf("Inserido %d -> tam=%d, cap=%d\\n", i * 10, v.tam, v.cap);
    }
    free(v.dados);
    return 0;
}""",
        "logicSteps": [
            "Quando v->tam == v->cap, calcula-se nova_cap dobrando a capacidade atual.",
            "Usa-se int *tmp = realloc(...) para checar NULL antes de sobrescrever v->dados.",
            "Os redimensionamentos ocorrem nas potências de 2 (2, 4, 8, ...), mantendo o custo médio amortizado em O(1).",
            "Ao encerrar o programa, free(v.dados) devolve o bloco contíguo da Heap."
        ],
        "pitfall": (
            "Escrever <code>v->dados = realloc(v->dados, ...);</code> diretamente: se <code>realloc</code> retornar <code>NULL</code> por falta de memória, "
            "você perde o único endereço do bloco antigo e cria um <strong>memory leak</strong> imediato. Também evite encolher a capacidade imediatamente ao atingir metade (oscilação <em>thrashing</em>); use limiar de 1/4 da capacidade."
        ),
        "memoryDiagram": {
            "caption": "Dobrando capacidade de cap=2 para cap=4 na Heap ao inserir o 3º elemento (30).",
            "cells": [
                {"idx": 0, "addr": "0x5200", "val": "10", "tag": "copiado"},
                {"idx": 1, "addr": "0x5204", "val": "20", "tag": "copiado"},
                {"idx": 2, "addr": "0x5208", "val": "30", "tag": "novo (tam=3)"},
                {"idx": 3, "addr": "0x520C", "val": "?", "tag": "reserva (cap=4)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-3",
                "tabLabel": "Crescimento 2x",
                "badge": "1D • Amortizado",
                "title": "Dobra de capacidade no 3º push_back",
                "desc": "Veja tam atingir cap=2 e disparar realloc para cap=4.",
                "kind": "1d",
                "codeLines": [
                    "vet_push(&v, 10); // tam=1, cap=2",
                    "vet_push(&v, 20); // tam=2, cap=2",
                    "vet_push(&v, 30); // dobra cap->4!"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"tam": "1", "cap": "2"},
                        "note": "Aloca bloco cap=2 e grava 10 em dados[0].",
                        "cells": [
                            {"idx": 0, "addr": "0x5000", "label": "[0]", "val": "10", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x5004", "label": "[1]", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"tam": "2", "cap": "2"},
                        "note": "Grava 20 em dados[1]; vetor atinge lotação (tam == cap).",
                        "cells": [
                            {"idx": 0, "addr": "0x5000", "label": "[0]", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x5004", "label": "[1]", "val": "20", "active": True, "ptrs": ["cheio"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"tam": "3", "cap": "4"},
                        "note": "realloc dobra para cap=4 em novo endereço 0x5200 e grava 30.",
                        "cells": [
                            {"idx": 0, "addr": "0x5200", "label": "[0]", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x5204", "label": "[1]", "val": "20", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x5208", "label": "[2]", "val": "30", "active": True, "ptrs": ["tam"]},
                            {"idx": 3, "addr": "0x520C", "label": "[3]", "val": "-", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-4",
        "num": "2.4",
        "title": "Lista Simplesmente Encadeada: Estrutura de Nó e Cabeça",
        "pdfRef": "Drozdek 4ª ed. Cap. 3 (3.1, pp. 93-98); Ziviani Cap. 3 (3.1.2, pp. 157-162)",
        "summary": "Modele nós autorreferenciados na Heap encadeados pelo ponteiro prox e representados por um ponteiro cabeça (head) que vale NULL quando vazia.",
        "conceptHtml": (
            "<p>Diferente do trem em trilho único contínuo, pense em uma <strong>caça ao tesouro por pistas</strong>: cada envelope guarda uma informação e o endereço do próximo envelope em qualquer lugar da sala. "
            "Na <strong>ponte com ATP</strong>, combinamos <code>struct</code> autorreferenciada (<code>struct No *prox;</code>) com alocação individual via <code>malloc</code> e acesso por seta <code>-&gt;</code>.</p>"
            "<p>Em C, a lista não pode conter uma instância inteira de si mesma por valor (<code>struct No prox;</code> geraria tamanho infinito), mas pode conter um <strong>ponteiro</strong> para outro nó do mesmo tipo, pois ponteiros têm tamanho fixo (4 ou 8 bytes). "
            "O ponteiro <code>head</code> (cabeça) aponta para o primeiro nó; se a lista está vazia, <code>head == NULL</code>. O último nó sempre aponta para <code>NULL</code>, marcando o fim da cadeia.</p>"
            "<p>Cada nó é alocado dinamicamente sob demanda na Heap, eliminando limite fixo de tamanho, ao custo de memória extra por nó para o ponteiro <code>prox</code> e perda de acesso direto por índice (buscar a posição <code>k</code> custa <strong>O(k)</strong>).</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int dado;
    struct No *prox;
} No;

No *criar_no(int valor) {
    No *novo = (No *) malloc(sizeof(No));
    if (novo == NULL) return NULL;
    novo->dado = valor;
    novo->prox = NULL;
    return novo;
}

void imprimir_lista(const No *head) {
    const No *p = head;
    while (p != NULL) {
        printf("%d -> ", p->dado);
        p = p->prox;
    }
    printf("NULL\\n");
}

int main(void) {
    No *head = criar_no(10);
    head->prox = criar_no(20);
    head->prox->prox = criar_no(30);
    imprimir_lista(head);

    while (head != NULL) {
        No *tmp = head->prox;
        free(head);
        head = tmp;
    }
    return 0;
}""",
        "logicSteps": [
            "typedef struct No precisa do rótulo 'struct No' interno para permitir o campo struct No *prox.",
            "criar_no aloca sizeof(No) bytes na Heap, inicializa dado e garante prox = NULL.",
            "imprimir_lista percorre a cadeia seguindo p = p->prox até encontrar NULL sem modificar head.",
            "A liberação salva head->prox antes de free(head) para evitar uso após liberação."
        ],
        "pitfall": (
            "Usar um <code>typedef</code> anônimo <code>typedef struct { int dado; No *prox; } No;</code> causa erro de compilação porque o apelido <code>No</code> ainda não existe dentro do bloco da struct. Sempre nomeie <code>typedef struct No { ... struct No *prox; } No;</code>."
        ),
        "memoryDiagram": {
            "caption": "Três nós dispersos na Heap ligados via ponteiro prox; o último aponta para NULL.",
            "cells": [
                {"idx": 0, "addr": "Stack", "val": "0x6100", "tag": "head"},
                {"idx": 1, "addr": "0x6100", "val": "10 | 0x6240", "tag": "Nó 1 (dado|prox)"},
                {"idx": 2, "addr": "0x6240", "val": "20 | 0x6080", "tag": "Nó 2 (dado|prox)"},
                {"idx": 3, "addr": "0x6080", "val": "30 | NULL", "tag": "Nó 3 (fim)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-4",
                "tabLabel": "Percurso com p",
                "badge": "1D • Encadeamento",
                "title": "Percurso de lista simplesmente encadeada",
                "desc": "Acompanhe o ponteiro auxiliar p saltando pelos endereços não contíguos da Heap.",
                "kind": "1d",
                "codeLines": [
                    "No *p = head;",
                    "while (p != NULL) {",
                    "  printf(\"%d \", p->dado);",
                    "  p = p->prox; }"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"head": "0x6100", "p": "0x6100"},
                        "note": "p inicia apontando para o mesmo nó que head (0x6100).",
                        "cells": [
                            {"idx": 0, "addr": "0x6100", "label": "Nó1", "val": "10 -> 0x6240", "active": True, "ptrs": ["head", "p"]},
                            {"idx": 1, "addr": "0x6240", "label": "Nó2", "val": "20 -> 0x6080", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x6080", "label": "Nó3", "val": "30 -> NULL", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"p": "0x6240", "impresso": "10"},
                        "note": "Imprime 10 e avança p = p->prox (0x6240).",
                        "cells": [
                            {"idx": 0, "addr": "0x6100", "label": "Nó1", "val": "10 -> 0x6240", "active": False, "ptrs": ["head"]},
                            {"idx": 1, "addr": "0x6240", "label": "Nó2", "val": "20 -> 0x6080", "active": True, "ptrs": ["p"]},
                            {"idx": 2, "addr": "0x6080", "label": "Nó3", "val": "30 -> NULL", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"p": "0x6080", "impresso": "10 20"},
                        "note": "Imprime 20 e avança p = p->prox (0x6080).",
                        "cells": [
                            {"idx": 0, "addr": "0x6100", "label": "Nó1", "val": "10 -> 0x6240", "active": False, "ptrs": ["head"]},
                            {"idx": 1, "addr": "0x6240", "label": "Nó2", "val": "20 -> 0x6080", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x6080", "label": "Nó3", "val": "30 -> NULL", "active": True, "ptrs": ["p"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p": "NULL", "impresso": "10 20 30"},
                        "note": "Após imprimir 30, p recebe NULL e o laço while termina.",
                        "cells": [
                            {"idx": 0, "addr": "0x6100", "label": "Nó1", "val": "10 -> 0x6240", "active": False, "ptrs": ["head"]},
                            {"idx": 1, "addr": "0x6240", "label": "Nó2", "val": "20 -> 0x6080", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x6080", "label": "Nó3", "val": "30 -> NULL", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-5",
        "num": "2.5",
        "title": "Inserção no Início, no Fim (ponteiro cauda) e em Posição k",
        "pdfRef": "Drozdek 4ª ed. Cap. 3 (3.1, pp. 98-102); Cormen 3ª ed. Cap. 10 (10.2, pp. 202-205)",
        "summary": "Implemente inserções O(1) no início e no fim (mantendo ponteiro tail) e inserção O(k) em posição arbitrária ligando primeiro o novo nó ao sucessor.",
        "conceptHtml": (
            "<p>Conectar um novo elo em uma <strong>corrente fechada</strong> exige segurar o restante da corrente antes de soltar o elo anterior, senão o pedaço da frente cai no chão. "
            "Na <strong>ponte com ATP</strong>, lembre-se de que alterar o ponteiro <code>head</code> dentro de uma função exige retornar o novo <code>head</code> ou usar uma struct descritora <code>Lista *L</code> contendo <code>head</code> e <code>tail</code>.</p>"
            "<p>Na <strong>inserção no início</strong> (<code>O(1)</code>), fazemos <code>novo-&gt;prox = L-&gt;head; L-&gt;head = novo;</code> (e se <code>tail == NULL</code>, <code>L-&gt;tail = novo;</code>). "
            "Na <strong>inserção no fim</strong> sem ponteiro cauda, percorrer até o último nó custa <code>O(n)</code>; mantendo <code>L-&gt;tail</code>, basta <code>L-&gt;tail-&gt;prox = novo; L-&gt;tail = novo;</code> em <strong>O(1)</strong>.</p>"
            "<p>Na <strong>inserção em posição <code>k &gt; 0</code></strong> (<code>O(k)</code>), caminhamos até o nó antecessor (posição <code>k - 1</code>). A ordem de ligação é vital: primeiro <code>novo-&gt;prox = ant-&gt;prox;</code> e só depois <code>ant-&gt;prox = novo;</code>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int dado;
    struct No *prox;
} No;

typedef struct {
    No *head;
    No *tail;
    int tam;
} Lista;

void inserir_inicio(Lista *L, int val) {
    No *novo = (No *) malloc(sizeof(No));
    novo->dado = val;
    novo->prox = L->head;
    L->head = novo;
    if (L->tail == NULL) L->tail = novo;
    L->tam++;
}

void inserir_fim(Lista *L, int val) {
    No *novo = (No *) malloc(sizeof(No));
    novo->dado = val;
    novo->prox = NULL;
    if (L->head == NULL) {
        L->head = novo;
        L->tail = novo;
    } else {
        L->tail->prox = novo;
        L->tail = novo;
    }
    L->tam++;
}

int inserir_pos(Lista *L, int k, int val) {
    if (k < 0 || k > L->tam) return 0;
    if (k == 0) { inserir_inicio(L, val); return 1; }
    if (k == L->tam) { inserir_fim(L, val); return 1; }
    No *ant = L->head;
    for (int i = 0; i < k - 1; i++) ant = ant->prox;
    No *novo = (No *) malloc(sizeof(No));
    novo->dado = val;
    novo->prox = ant->prox; /* 1º conecta no sucessor */
    ant->prox = novo;       /* 2º aponta antecessor para novo */
    L->tam++;
    return 1;
}

int main(void) {
    Lista L = {NULL, NULL, 0};
    inserir_inicio(&L, 10);
    inserir_fim(&L, 30);
    inserir_pos(&L, 1, 20);
    for (No *p = L.head; p != NULL; p = p->prox) printf("%d ", p->dado);
    printf("\\n");
    return 0;
}""",
        "logicSteps": [
            "O descritor Lista agrupa head, tail e tam, evitando ponteiro duplo (**head) nas assinaturas.",
            "inserir_inicio atualiza tail se a lista estava vazia (primeiro nó é também o último).",
            "inserir_fim usa tail->prox = novo para rodar em O(1) em vez de varrer toda a lista.",
            "inserir_pos avança k - 1 saltos para parar no antecessor e preserva o sucessor antes de religar ant->prox."
        ],
        "pitfall": (
            "Inverter as linhas de religação escrevendo <code>ant-&gt;prox = novo; novo-&gt;prox = ant-&gt;prox;</code>: "
            "isso faz <code>novo-&gt;prox</code> apontar para si mesmo (auto-ciclo infinito) e perde toda a cauda da lista."
        ),
        "memoryDiagram": {
            "caption": "Inserção de 20 na posição k=1 entre 10 (ant) e 30 (tail).",
            "cells": [
                {"idx": 0, "addr": "0x7000", "val": "10 -> 0x7080", "tag": "head (ant)"},
                {"idx": 1, "addr": "0x7080", "val": "20 -> 0x7040", "tag": "novo (k=1)"},
                {"idx": 2, "addr": "0x7040", "val": "30 -> NULL", "tag": "tail"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-5",
                "tabLabel": "Religação em k",
                "badge": "1D • Ponteiros",
                "title": "Inserção na posição k=1 preservando a cauda",
                "desc": "Veja porque novo->prox deve ser ligado antes de atualizar ant->prox.",
                "kind": "1d",
                "codeLines": [
                    "No *ant = L->head; // 10",
                    "novo->prox = ant->prox;",
                    "ant->prox = novo;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"head": "0x7000", "ant": "0x7000", "tail": "0x7040"},
                        "note": "Lista atual: 10 -> 30 -> NULL. ant aponta para 10.",
                        "cells": [
                            {"idx": 0, "addr": "0x7000", "label": "Nó10", "val": "10 -> 0x7040", "active": True, "ptrs": ["head", "ant"]},
                            {"idx": 1, "addr": "0x7040", "label": "Nó30", "val": "30 -> NULL", "active": False, "ptrs": ["tail"]},
                            {"idx": 2, "addr": "0x7080", "label": "Novo", "val": "20 -> ?", "active": False, "ptrs": ["novo"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ant->prox": "0x7040", "novo->prox": "0x7040"},
                        "note": "1º passo: novo->prox recebe ant->prox (0x7040), segurando o nó 30.",
                        "cells": [
                            {"idx": 0, "addr": "0x7000", "label": "Nó10", "val": "10 -> 0x7040", "active": False, "ptrs": ["head", "ant"]},
                            {"idx": 1, "addr": "0x7040", "label": "Nó30", "val": "30 -> NULL", "active": False, "ptrs": ["tail"]},
                            {"idx": 2, "addr": "0x7080", "label": "Novo", "val": "20 -> 0x7040", "active": True, "ptrs": ["novo"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ant->prox": "0x7080", "tam": "3"},
                        "note": "2º passo: ant->prox passa a apontar para novo (0x7080). Lista: 10 -> 20 -> 30.",
                        "cells": [
                            {"idx": 0, "addr": "0x7000", "label": "Nó10", "val": "10 -> 0x7080", "active": True, "ptrs": ["head", "ant"]},
                            {"idx": 1, "addr": "0x7080", "label": "Novo", "val": "20 -> 0x7040", "active": True, "ptrs": ["novo"]},
                            {"idx": 2, "addr": "0x7040", "label": "Nó30", "val": "30 -> NULL", "active": False, "ptrs": ["tail"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-6",
        "num": "2.6",
        "title": "Remoção em Lista Encadeada e Tratamento de Casos de Borda",
        "pdfRef": "Drozdek 4ª ed. Cap. 3 (3.1, pp. 103-107); Cormen 3ª ed. Cap. 10 (10.2, pp. 202-205)",
        "summary": "Domine a remoção por chave ou posição em lista simplesmente encadeada tratando lista vazia, único nó, remoção da cabeça e remoção da cauda.",
        "conceptHtml": (
            "<p>Retirar um vagão do meio do trem sem descarrilar os outros exige primeiro acoplar o vagão de trás ao da frente e <strong>só depois</strong> enviar o vagão retirado para a oficina (<code>free</code>). "
            "Na <strong>ponte com ATP</strong>, qualquer leitura em <code>alvo-&gt;prox</code> depois de <code>free(alvo)</code> é um bug grave de <em>use-after-free</em>.</p>"
            "<p>Em uma lista simplesmente encadeada, os ponteiros só andam para frente; por isso, para remover um nó <code>atual</code>, precisamos manter também o ponteiro <code>ant</code> (antecessor). "
            "Os <strong>quatro casos de borda</strong> obrigatórios são: (1) lista vazia (<code>head == NULL</code>); (2) elemento inexistente; (3) remoção do 1º nó (<code>ant == NULL</code>, atualizando <code>head = atual-&gt;prox</code>); e (4) remoção do último nó (atualizando <code>tail = ant</code>, ou <code>tail = NULL</code> se a lista tinha 1 nó).</p>"
            "<p>Remover o primeiro nó custa <strong>O(1)</strong>; remover o último ou um nó arbitrário por valor custa <strong>O(n)</strong> em lista simplesmente encadeada, porque mesmo tendo <code>tail</code> é necessário descobrir quem é o penúltimo nó.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int dado;
    struct No *prox;
} No;

typedef struct {
    No *head;
    No *tail;
} Lista;

int remover_chave(Lista *L, int chave) {
    if (L == NULL || L->head == NULL) return 0; /* Borda 1: vazia */
    No *ant = NULL;
    No *atual = L->head;
    while (atual != NULL && atual->dado != chave) {
        ant = atual;
        atual = atual->prox;
    }
    if (atual == NULL) return 0; /* Borda 2: nao encontrado */

    if (ant == NULL) {
        L->head = atual->prox; /* Borda 3: remove primeiro */
    } else {
        ant->prox = atual->prox;
    }
    if (atual == L->tail) {
        L->tail = ant; /* Borda 4: remove ultimo (ou unico -> NULL) */
    }
    free(atual);
    return 1;
}

int main(void) {
    No *n2 = (No *) malloc(sizeof(No));
    No *n1 = (No *) malloc(sizeof(No));
    n1->dado = 10; n1->prox = n2;
    n2->dado = 20; n2->prox = NULL;
    Lista L = {n1, n2};
    remover_chave(&L, 20);
    printf("head=%d tail=%d\\n", L.head->dado, L.tail->dado);
    free(L.head);
    return 0;
}""",
        "logicSteps": [
            "Retorna 0 imediatamente se L->head == NULL (lista vazia).",
            "Avança o par (ant, atual) até encontrar dado == chave ou atingir NULL.",
            "Se ant == NULL, o nó removido é a cabeça e L->head avança para atual->prox.",
            "Se atual == L->tail, L->tail recua para ant (que será NULL caso fosse o único elemento); por fim executa free(atual)."
        ],
        "pitfall": (
            "Esquecer de atualizar <code>L-&gt;tail</code> ao remover o último nó (ou o único nó): <code>L-&gt;tail</code> passa a ser um <strong>dangling pointer</strong> apontando para memória já liberada por <code>free(atual)</code>."
        ),
        "memoryDiagram": {
            "caption": "Remoção do nó 20 (tail): ant->prox recebe NULL e L->tail recua para ant.",
            "cells": [
                {"idx": 0, "addr": "0x8100", "val": "10 -> NULL", "tag": "head & tail (ant)"},
                {"idx": 1, "addr": "0x8140", "val": "20 (liberado)", "tag": "free(atual)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-6",
                "tabLabel": "Remoção com ant",
                "badge": "1D • Casos de Borda",
                "title": "Remoção do nó 20 mantendo ant e atual",
                "desc": "Acompanhe a busca de (ant, atual) e o desvio de ponteiro antes do free.",
                "kind": "1d",
                "codeLines": [
                    "ant = NULL; atual = L->head;",
                    "while (atual && atual->dado != 20) { ant=atual; atual=atual->prox; }",
                    "ant->prox = atual->prox;",
                    "if (atual == L->tail) L->tail = ant; free(atual);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ant": "NULL", "atual": "0x8100"},
                        "note": "Início da busca: atual está em 10, ant vale NULL.",
                        "cells": [
                            {"idx": 0, "addr": "0x8100", "label": "Nó10", "val": "10 -> 0x8140", "active": True, "ptrs": ["head", "atual"]},
                            {"idx": 1, "addr": "0x8140", "label": "Nó20", "val": "20 -> NULL", "active": False, "ptrs": ["tail"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ant": "0x8100", "atual": "0x8140"},
                        "note": "10 != 20: ant vai para 10 e atual avança para 20 (encontrado!).",
                        "cells": [
                            {"idx": 0, "addr": "0x8100", "label": "Nó10", "val": "10 -> 0x8140", "active": False, "ptrs": ["head", "ant"]},
                            {"idx": 1, "addr": "0x8140", "label": "Nó20", "val": "20 -> NULL", "active": True, "ptrs": ["tail", "atual"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ant->prox": "NULL", "atual": "0x8140"},
                        "note": "ant->prox recebe atual->prox (NULL), isolando o nó 20.",
                        "cells": [
                            {"idx": 0, "addr": "0x8100", "label": "Nó10", "val": "10 -> NULL", "active": True, "ptrs": ["head", "ant"]},
                            {"idx": 1, "addr": "0x8140", "label": "Nó20", "val": "20 -> NULL", "active": False, "ptrs": ["atual"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"L->tail": "0x8100", "atual": "liberado"},
                        "note": "L->tail recua para ant (0x8100) e free(atual) libera 0x8140.",
                        "cells": [
                            {"idx": 0, "addr": "0x8100", "label": "Nó10", "val": "10 -> NULL", "active": True, "ptrs": ["head", "tail"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-7",
        "num": "2.7",
        "title": "Busca, Contagem, Inversão In-Place e Liberação (free)",
        "pdfRef": "Cormen 3ª ed. Cap. 10 (10.2, pp. 202-205); Drozdek 4ª ed. Cap. 3 (3.1, pp. 93-107)",
        "summary": "Implemente busca linear O(n), contagem de nós, inversão iterativa in-place com três ponteiros em O(n)/O(1) e liberação segura sem use-after-free.",
        "conceptHtml": (
            "<p>Inverter uma fila encadeada <strong>in-place</strong> é como pedir para cada pessoa de uma fila indiana dar meia-volta e segurar o ombro de quem estava <em>atrás</em> dela — usando apenas 3 marcadores de posição, sem alocar uma segunda fila. "
            "Na <strong>ponte com ATP</strong>, isso reforça o padrão de salvar ponteiros temporários antes de alterar referências ou chamar <code>free</code>.</p>"
            "<p>A <strong>busca linear</strong> e a <strong>contagem</strong> percorrem <code>p = head</code> até <code>NULL</code> em <strong>O(n)</strong> tempo e <strong>O(1)</strong> espaço extra. "
            "Já a <strong>inversão in-place</strong> mantém três ponteiros: <code>ant = NULL</code>, <code>atual = head</code> e <code>prox = NULL</code>. A cada passo, salvamos <code>prox = atual-&gt;prox</code>, invertemos a seta <code>atual-&gt;prox = ant</code> e avançamos <code>ant = atual; atual = prox;</code>. Ao fim, <code>ant</code> é a nova cabeça.</p>"
            "<p>Por fim, na <strong>liberação total</strong>, jamais faça <code>free(p)</code> dentro de um <code>for (...; p = p-&gt;prox)</code>: salve sempre <code>No *seg = p-&gt;prox;</code> antes de liberar <code>p</code>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int dado;
    struct No *prox;
} No;

No *buscar(No *head, int chave) {
    for (No *p = head; p != NULL; p = p->prox) {
        if (p->dado == chave) return p;
    }
    return NULL;
}

int contar(const No *head) {
    int c = 0;
    for (const No *p = head; p != NULL; p = p->prox) c++;
    return c;
}

No *inverter(No *head) {
    No *ant = NULL;
    No *atual = head;
    while (atual != NULL) {
        No *prox = atual->prox; /* salva futuro */
        atual->prox = ant;      /* inverte seta */
        ant = atual;
        atual = prox;
    }
    return ant; /* nova cabeca */
}

No *liberar_tudo(No *head) {
    while (head != NULL) {
        No *prox = head->prox;
        free(head);
        head = prox;
    }
    return NULL;
}

int main(void) {
    No *c = (No *) malloc(sizeof(No)); c->dado = 3; c->prox = NULL;
    No *b = (No *) malloc(sizeof(No)); b->dado = 2; b->prox = c;
    No *a = (No *) malloc(sizeof(No)); a->dado = 1; a->prox = b;
    a = inverter(a);
    printf("Qtd=%d | Novo head=%d | Achou 2=%d\\n", contar(a), a->dado, buscar(a, 2) != NULL);
    a = liberar_tudo(a);
    return 0;
}""",
        "logicSteps": [
            "buscar retorna o ponteiro para o nó encontrado ou NULL após percorrer até o fim.",
            "inverter salva prox = atual->prox antes de redirecionar atual->prox = ant.",
            "Quando atual chega a NULL, ant aponta para o antigo último nó, agora a nova cabeça.",
            "liberar_tudo retorna NULL para que o chamador faça head = liberar_tudo(head), evitando dangling pointer."
        ],
        "pitfall": (
            "Liberar nós usando <code>for (No *p = head; p != NULL; p = p-&gt;prox) free(p);</code>: após executar <code>free(p)</code>, "
            "a expressão de incremento <code>p = p-&gt;prox</code> lê memória já devolvida ao sistema (<strong>Use-After-Free</strong>)."
        ),
        "memoryDiagram": {
            "caption": "Inversão in-place da lista 1 -> 2 -> 3 resultando em 3 -> 2 -> 1 -> NULL.",
            "cells": [
                {"idx": 0, "addr": "0x9000", "val": "1 -> NULL", "tag": "antigo head (virou fim)"},
                {"idx": 1, "addr": "0x9020", "val": "2 -> 0x9000", "tag": "seta invertida"},
                {"idx": 2, "addr": "0x9040", "val": "3 -> 0x9020", "tag": "novo head (ant)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-7",
                "tabLabel": "Inversão 3 Ponteiros",
                "badge": "1D • In-Place O(1)",
                "title": "Inversão iterativa de 1 -> 2 -> 3",
                "desc": "Acompanhe ant, atual e prox invertendo cada ponteiro prox sem alocar novos nós.",
                "kind": "1d",
                "codeLines": [
                    "ant = NULL; atual = head;",
                    "prox = atual->prox; atual->prox = ant;",
                    "ant = atual; atual = prox;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ant": "NULL", "atual": "1", "prox": "?"},
                        "note": "Estado inicial: 1 -> 2 -> 3 -> NULL.",
                        "cells": [
                            {"idx": 0, "addr": "0x9000", "label": "1", "val": "1 -> 2", "active": True, "ptrs": ["atual"]},
                            {"idx": 1, "addr": "0x9020", "label": "2", "val": "2 -> 3", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x9040", "label": "3", "val": "3 -> NULL", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ant": "1", "atual": "2", "prox": "2"},
                        "note": "Iteração 1: 1->prox = NULL; ant=1, atual=2.",
                        "cells": [
                            {"idx": 0, "addr": "0x9000", "label": "1", "val": "1 -> NULL", "active": True, "ptrs": ["ant"]},
                            {"idx": 1, "addr": "0x9020", "label": "2", "val": "2 -> 3", "active": False, "ptrs": ["atual"]},
                            {"idx": 2, "addr": "0x9040", "label": "3", "val": "3 -> NULL", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ant": "2", "atual": "3", "prox": "3"},
                        "note": "Iteração 2: 2->prox = 1; ant=2, atual=3.",
                        "cells": [
                            {"idx": 0, "addr": "0x9000", "label": "1", "val": "1 -> NULL", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x9020", "label": "2", "val": "2 -> 1", "active": True, "ptrs": ["ant"]},
                            {"idx": 2, "addr": "0x9040", "label": "3", "val": "3 -> NULL", "active": False, "ptrs": ["atual"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ant": "3", "atual": "NULL", "novo_head": "3"},
                        "note": "Iteração 3: 3->prox = 2; atual=NULL, retorna ant (3).",
                        "cells": [
                            {"idx": 0, "addr": "0x9000", "label": "1", "val": "1 -> NULL", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x9020", "label": "2", "val": "2 -> 1", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x9040", "label": "3", "val": "3 -> 2", "active": True, "ptrs": ["novo_head"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-8",
        "num": "2.8",
        "title": "Lista Ordenada Encadeada e Mesclagem (Merge de 2 listas)",
        "pdfRef": "Ziviani Cap. 3 (3.1.2, pp. 157-170)",
        "summary": "Mantenha invariantes de ordenação na inserção O(n) e combine duas listas ordenadas em O(n + m) religando nós sem alocar novas células.",
        "conceptHtml": (
            "<p>Mesclar dois baralhos já ordenados é muito mais rápido do que embaralhar tudo e reordenar: basta olhar apenas as duas cartas do topo e pegar sempre a menor. "
            "Na <strong>ponte com ATP</strong>, usamos ponteiros <code>No *</code> e um nó cabeça temporário na Stack para costurar as duas cadeias sem copiar structs.</p>"
            "<p>Em uma <strong>lista ordenada encadeada</strong>, a busca pela posição de inserção para assim que <code>atual-&gt;dado &gt;= novo_val</code> (<code>O(n)</code> no pior caso, permitindo parada antecipada em buscas sem sucesso).</p>"
            "<p>No <strong>Merge de duas listas ordenadas</strong> <code>A</code> (tamanho <code>n</code>) e <code>B</code> (tamanho <code>m</code>), comparamos <code>A-&gt;dado &lt;= B-&gt;dado</code>, anexamos o menor nó à cauda da lista resultante e avançamos apenas o ponteiro vencedor. Quando uma das listas termina, ligamos o restante da outra em <strong>O(1)</strong>. Tempo total: <strong>O(n + m)</strong> e espaço extra <strong>O(1)</strong>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int dado;
    struct No *prox;
} No;

No *inserir_ordenado(No *head, int val) {
    No *novo = (No *) malloc(sizeof(No));
    novo->dado = val;
    if (head == NULL || val <= head->dado) {
        novo->prox = head;
        return novo;
    }
    No *ant = head;
    while (ant->prox != NULL && ant->prox->dado < val) {
        ant = ant->prox;
    }
    novo->prox = ant->prox;
    ant->prox = novo;
    return head;
}

No *merge_listas(No *a, No *b) {
    No dummy;
    dummy.prox = NULL;
    No *cauda = &dummy;
    while (a != NULL && b != NULL) {
        if (a->dado <= b->dado) {
            cauda->prox = a;
            a = a->prox;
        } else {
            cauda->prox = b;
            b = b->prox;
        }
        cauda = cauda->prox;
    }
    cauda->prox = (a != NULL) ? a : b;
    return dummy.prox;
}

int main(void) {
    No *a = NULL, *b = NULL;
    a = inserir_ordenado(a, 30); a = inserir_ordenado(a, 10);
    b = inserir_ordenado(b, 25); b = inserir_ordenado(b, 15);
    No *m = merge_listas(a, b);
    for (No *p = m; p != NULL; p = p->prox) printf("%d ", p->dado);
    printf("\\n");
    return 0;
}""",
        "logicSteps": [
            "inserir_ordenado testa primeiro se a lista está vazia ou se val <= head->dado para inserir na frente.",
            "Caso contrário, avança ant até o último nó com ant->prox->dado < val.",
            "merge_listas cria um nó dummy local na Stack para evitar if especial no primeiro nó da saída.",
            "Ao fim do laço while, o restante não-nulo de a ou b é conectado diretamente em O(1)."
        ],
        "pitfall": (
            "Esquecer de avançar <code>cauda = cauda-&gt;prox;</code> dentro do laço de merge: "
            "sem esse passo, todos os nós seguintes sobrescrevem <code>dummy.prox</code> e apenas o último elemento permanece."
        ),
        "memoryDiagram": {
            "caption": "Merge de A=[10, 30] e B=[15, 25] religando os mesmos nós na Heap.",
            "cells": [
                {"idx": 0, "addr": "Stack", "val": "dummy -> 0xA1", "tag": "cabeça auxiliar"},
                {"idx": 1, "addr": "0xA1", "val": "10 -> 0xB1", "tag": "de A"},
                {"idx": 2, "addr": "0xB1", "val": "15 -> 0xB2", "tag": "de B"},
                {"idx": 3, "addr": "0xB2", "val": "25 -> 0xA2", "tag": "de B"},
                {"idx": 4, "addr": "0xA2", "val": "30 -> NULL", "tag": "resto de A"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-8",
                "tabLabel": "Merge Ordenado",
                "badge": "1D • O(n+m)",
                "title": "Mesclagem de A=[10,30] e B=[15,25]",
                "desc": "Veja os ponteiros a, b e cauda costurando a lista ordenada resultante.",
                "kind": "1d",
                "codeLines": [
                    "if (a->dado <= b->dado) { cauda->prox = a; a = a->prox; }",
                    "else { cauda->prox = b; b = b->prox; }",
                    "cauda->prox = (a != NULL) ? a : b;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"a": "10", "b": "15", "res": "[]"},
                        "note": "10 <= 15: escolhe 10 de A e avança a para 30.",
                        "cells": [
                            {"idx": 0, "addr": "0xA1", "label": "A0", "val": "10", "active": True, "ptrs": ["cauda"]},
                            {"idx": 1, "addr": "0xB1", "label": "B0", "val": "15", "active": False, "ptrs": ["b"]},
                            {"idx": 2, "addr": "0xB2", "label": "B1", "val": "25", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "0xA2", "label": "A1", "val": "30", "active": False, "ptrs": ["a"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"a": "30", "b": "15", "res": "[10]"},
                        "note": "15 < 30: escolhe 15 de B e avança b para 25.",
                        "cells": [
                            {"idx": 0, "addr": "0xA1", "label": "A0", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0xB1", "label": "B0", "val": "15", "active": True, "ptrs": ["cauda"]},
                            {"idx": 2, "addr": "0xB2", "label": "B1", "val": "25", "active": False, "ptrs": ["b"]},
                            {"idx": 3, "addr": "0xA2", "label": "A1", "val": "30", "active": False, "ptrs": ["a"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"a": "30", "b": "25", "res": "[10, 15]"},
                        "note": "25 < 30: escolhe 25 de B; b vira NULL.",
                        "cells": [
                            {"idx": 0, "addr": "0xA1", "label": "A0", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0xB1", "label": "B0", "val": "15", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0xB2", "label": "B1", "val": "25", "active": True, "ptrs": ["cauda"]},
                            {"idx": 3, "addr": "0xA2", "label": "A1", "val": "30", "active": False, "ptrs": ["a"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"a": "30", "b": "NULL", "res": "[10, 15, 25, 30]"},
                        "note": "b acabou: conecta cauda->prox diretamente em a (30).",
                        "cells": [
                            {"idx": 0, "addr": "0xA1", "label": "0", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0xB1", "label": "1", "val": "15", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0xB2", "label": "2", "val": "25", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "0xA2", "label": "3", "val": "30", "active": True, "ptrs": ["cauda->prox"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-9",
        "num": "2.9",
        "title": "Nó Cabeça / Sentinela (dummy node e nil)",
        "pdfRef": "Cormen 3ª ed. Cap. 10 (10.2, pp. 204-205); Ziviani Cap. 3 (3.1.2, pp. 157-165)",
        "summary": "Elimine casos especiais de borda (lista vazia e alteração do primeiro nó) usando um nó cabeça fixo (dummy) ou sentinela circular nil.",
        "conceptHtml": (
            "<p>Um <strong>poste fixo na entrada da fila</strong> faz com que mesmo a primeira pessoa real tenha alguém à frente — eliminando a dúvida de 'quem segura o início da fila quando ninguém chegou ainda'. "
            "Na <strong>ponte com ATP</strong>, o nó cabeça é apenas uma <code>struct No</code> cujo campo <code>dado</code> não faz parte da lista lógica, e cujo <code>prox</code> aponta para o 1º elemento útil.</p>"
            "<p>Na abordagem com <strong>Nó Cabeça (Dummy Node)</strong> (Ziviani), uma lista vazia já possui o nó cabeça com <code>cabeca-&gt;prox == NULL</code>. Assim, toda inserção ou remoção (inclusive na posição 0) possui um nó antecessor garantido, reduzindo ramificações <code>if (head == NULL)</code> e dispensando retorno de novo <code>head</code>.</p>"
            "<p>Na variante <strong>Sentinela <code>L.nil</code></strong> (Cormen Cap. 10.2), um único nó sentinela substitui todos os ponteiros <code>NULL</code> em listas duplamente encadeadas circulares: <code>nil.prox</code> é o primeiro nó e <code>nil.ant</code> é o último, unificando inserções e remoções sem qualquer teste de <code>NULL</code>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int dado;
    struct No *prox;
} No;

No *criar_com_sentinela(void) {
    No *dummy = (No *) malloc(sizeof(No));
    dummy->dado = 0; /* nao utilizado */
    dummy->prox = NULL;
    return dummy;
}

void inserir_inicio_dummy(No *dummy, int val) {
    No *novo = (No *) malloc(sizeof(No));
    novo->dado = val;
    novo->prox = dummy->prox;
    dummy->prox = novo;
}

int remover_valor_dummy(No *dummy, int chave) {
    No *ant = dummy;
    while (ant->prox != NULL && ant->prox->dado != chave) {
        ant = ant->prox;
    }
    if (ant->prox == NULL) return 0;
    No *alvo = ant->prox;
    ant->prox = alvo->prox;
    free(alvo);
    return 1;
}

int main(void) {
    No *L = criar_com_sentinela();
    inserir_inicio_dummy(L, 20);
    inserir_inicio_dummy(L, 10);
    remover_valor_dummy(L, 10); /* sem caso especial para head! */
    for (No *p = L->prox; p != NULL; p = p->prox) printf("%d ", p->dado);
    printf("\\n");
    return 0;
}""",
        "logicSteps": [
            "criar_com_sentinela aloca o nó dummy permanente cujo ponteiro não muda durante a vida da lista.",
            "inserir_inicio_dummy não precisa testar se a lista estava vazia: dummy->prox já é NULL nesse caso.",
            "remover_valor_dummy usa ant iniciando em dummy; mesmo removendo o 1º elemento real, há sempre um ant válido.",
            "Para imprimir ou contar elementos reais, o percurso começa em L->prox (pulando o dummy)."
        ],
        "pitfall": (
            "Incluir o nó dummy na <strong>contagem de elementos</strong>, na <strong>impressão</strong> ou esquecer de dar <code>free(dummy)</code> ao destruir a lista: o campo <code>dado</code> do dummy contém lixo/valor irrelevante."
        ),
        "memoryDiagram": {
            "caption": "Lista com Nó Cabeça (dummy): dummy nunca muda de endereço mesmo quando o 1º dado é removido.",
            "cells": [
                {"idx": 0, "addr": "0x2000", "val": "DUMMY -> 0x2040", "tag": "nó cabeça fixo"},
                {"idx": 1, "addr": "0x2040", "val": "20 -> NULL", "tag": "1º elemento real (L->prox)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-9",
                "tabLabel": "Remoção com Dummy",
                "badge": "1D • Sentinela",
                "title": "Remoção do 1º dado (10) sem alterar L",
                "desc": "Veja como ant começa em dummy e remove o nó 10 pelo mesmo código de qualquer posição.",
                "kind": "1d",
                "codeLines": [
                    "No *ant = dummy;",
                    "No *alvo = ant->prox; // 10",
                    "ant->prox = alvo->prox; free(alvo);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"L": "0x2000", "ant": "dummy"},
                        "note": "Lista lógica [10, 20]. ant aponta para dummy (0x2000).",
                        "cells": [
                            {"idx": 0, "addr": "0x2000", "label": "DUMMY", "val": "- -> 10", "active": True, "ptrs": ["L", "ant"]},
                            {"idx": 1, "addr": "0x2020", "label": "Nó10", "val": "10 -> 20", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x2040", "label": "Nó20", "val": "20 -> NULL", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ant": "dummy", "alvo": "Nó10"},
                        "note": "ant->prox->dado == 10: alvo marca 0x2020.",
                        "cells": [
                            {"idx": 0, "addr": "0x2000", "label": "DUMMY", "val": "- -> 10", "active": False, "ptrs": ["L", "ant"]},
                            {"idx": 1, "addr": "0x2020", "label": "Nó10", "val": "10 -> 20", "active": True, "ptrs": ["alvo"]},
                            {"idx": 2, "addr": "0x2040", "label": "Nó20", "val": "20 -> NULL", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"L": "0x2000", "L->prox": "Nó20"},
                        "note": "dummy->prox aponta para 20 e Nó10 é liberado; L continua 0x2000.",
                        "cells": [
                            {"idx": 0, "addr": "0x2000", "label": "DUMMY", "val": "- -> 20", "active": True, "ptrs": ["L"]},
                            {"idx": 1, "addr": "0x2040", "label": "Nó20", "val": "20 -> NULL", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-10",
        "num": "2.10",
        "title": "Lista Duplamente Encadeada: Ponteiros ant e prox",
        "pdfRef": "Drozdek 4ª ed. Cap. 3 (3.2, pp. 108-112)",
        "summary": "Adicione navegação bidirecional mantendo ponteiros ant e prox em cada nó, compreendendo o custo de memória adicional e a simetria das ligações.",
        "conceptHtml": (
            "<p>Se a lista simples é uma <strong>rua de mão única</strong>, a lista duplamente encadeada é uma <strong>avenida de mão dupla</strong>: de qualquer endereço você avança para o próximo ou recua para o anterior sem precisar voltar ao começo da rua. "
            "Na <strong>ponte com ATP</strong>, cada <code>struct NoDuplo</code> passa a ter dois ponteiros autorreferenciados: <code>ant</code> e <code>prox</code>.</p>"
            "<p>Em uma lista duplamente encadeada com ponteiros <code>head</code> e <code>tail</code>, vale a invariante estrutural: para qualquer nó interno <code>p</code>, <code>p-&gt;prox-&gt;ant == p</code> e <code>p-&gt;ant-&gt;prox == p</code>; além disso, <code>head-&gt;ant == NULL</code> e <code>tail-&gt;prox == NULL</code>.</p>"
            "<p>O custo dessa flexibilidade é gastar um ponteiro extra por nó (mais 4 bytes em 32-bit ou 8 bytes em 64-bit) e atualizar até 4 ponteiros em inserções/remoções, mas o retorno inclui percurso reverso direto e remoção em <code>O(1)</code> a partir de qualquer ponteiro de nó.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct NoD {
    int dado;
    struct NoD *ant;
    struct NoD *prox;
} NoD;

typedef struct {
    NoD *head;
    NoD *tail;
} ListaDupla;

void imprimir_reverso(const ListaDupla *L) {
    const NoD *p = L->tail;
    while (p != NULL) {
        printf("%d ", p->dado);
        p = p->ant;
    }
    printf("\\n");
}

int main(void) {
    NoD *n1 = (NoD *) malloc(sizeof(NoD));
    NoD *n2 = (NoD *) malloc(sizeof(NoD));
    n1->dado = 10; n1->ant = NULL; n1->prox = n2;
    n2->dado = 20; n2->ant = n1;   n2->prox = NULL;
    ListaDupla L = {n1, n2};
    imprimir_reverso(&L);
    free(n1); free(n2);
    return 0;
}""",
        "logicSteps": [
            "NoD armazena dado e os dois ponteiros struct NoD *ant e struct NoD *prox.",
            "n1->ant é NULL (início) e n2->prox é NULL (fim), enquanto n1->prox == n2 e n2->ant == n1.",
            "imprimir_reverso começa em L->tail e caminha para trás usando p = p->ant em O(n) sem recursão nem pilha auxiliar."
        ],
        "pitfall": (
            "Atualizar apenas o ponteiro <code>prox</code> e esquecer o ponteiro <code>ant</code> (ou deixá-lo não inicializado): "
            "a impressão direta parece funcionar, mas o percurso reverso e futuras remoções corrompem a estrutura."
        ),
        "memoryDiagram": {
            "caption": "Ligação simétrica entre n1 (0xA000) e n2 (0xA020) em Lista Duplamente Encadeada.",
            "cells": [
                {"idx": 0, "addr": "0xA000", "val": "NULL | 10 | 0xA020", "tag": "head (ant|dado|prox)"},
                {"idx": 1, "addr": "0xA020", "val": "0xA000 | 20 | NULL", "tag": "tail (ant|dado|prox)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-10",
                "tabLabel": "Percurso Reverso",
                "badge": "1D • Dupla",
                "title": "Navegação de tail até head usando p->ant",
                "desc": "Observe a leitura reversa direta a partir do ponteiro L->tail.",
                "kind": "1d",
                "codeLines": [
                    "NoD *p = L->tail;",
                    "while (p != NULL) {",
                    "  printf(\"%d \", p->dado); p = p->ant; }"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p": "0xA020", "head": "0xA000", "tail": "0xA020"},
                        "note": "p inicia em L->tail (nó 20).",
                        "cells": [
                            {"idx": 0, "addr": "0xA000", "label": "Nó10", "val": "NULL <- 10 -> 20", "active": False, "ptrs": ["head"]},
                            {"idx": 1, "addr": "0xA020", "label": "Nó20", "val": "10 <- 20 -> NULL", "active": True, "ptrs": ["tail", "p"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"p": "0xA000", "impresso": "20"},
                        "note": "Imprime 20 e segue p = p->ant (0xA000).",
                        "cells": [
                            {"idx": 0, "addr": "0xA000", "label": "Nó10", "val": "NULL <- 10 -> 20", "active": True, "ptrs": ["head", "p"]},
                            {"idx": 1, "addr": "0xA020", "label": "Nó20", "val": "10 <- 20 -> NULL", "active": False, "ptrs": ["tail"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"p": "NULL", "impresso": "20 10"},
                        "note": "Imprime 10 e p recebe p->ant (NULL), encerrando o laço.",
                        "cells": [
                            {"idx": 0, "addr": "0xA000", "label": "Nó10", "val": "NULL <- 10 -> 20", "active": False, "ptrs": ["head"]},
                            {"idx": 1, "addr": "0xA020", "label": "Nó20", "val": "10 <- 20 -> NULL", "active": False, "ptrs": ["tail"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-11",
        "num": "2.11",
        "title": "Inserção e Remoção O(1) em Lista Duplamente Encadeada",
        "pdfRef": "Drozdek 4ª ed. Cap. 3 (3.2, pp. 108-112); Cormen 3ª ed. Cap. 10 (10.2, pp. 202-205)",
        "summary": "Execute inserção nas extremidades ou após um nó e remoção direta O(1) dado um ponteiro NoD *alvo, sem precisar de laço de busca pelo antecessor.",
        "conceptHtml": (
            "<p>A grande vantagem da lista duplamente encadeada aparece quando já temos o ponteiro para um nó <code>alvo</code> (por exemplo, retornado por uma Tabela Hash em caches LRU): como o próprio nó conhece <code>alvo-&gt;ant</code> e <code>alvo-&gt;prox</code>, podemos removê-lo em <strong>tempo constante O(1)</strong>! "
            "Na <strong>ponte com ATP</strong>, basta religar os vizinhos via operador <code>-&gt;</code> e validar se algum vizinho é <code>NULL</code> antes de desreferenciar.</p>"
            "<p>Para <strong>remover <code>alvo</code></strong> em <code>O(1)</code>: se <code>alvo-&gt;ant != NULL</code>, fazemos <code>alvo-&gt;ant-&gt;prox = alvo-&gt;prox</code>; senão, <code>L-&gt;head = alvo-&gt;prox</code>. "
            "Simetricamente, se <code>alvo-&gt;prox != NULL</code>, fazemos <code>alvo-&gt;prox-&gt;ant = alvo-&gt;ant</code>; senão, <code>L-&gt;tail = alvo-&gt;ant</code>. Por fim, <code>free(alvo)</code>.</p>"
            "<p>Na <strong>inserção após um nó <code>p</code></strong>, ligamos primeiro o novo nó (<code>novo-&gt;ant = p; novo-&gt;prox = p-&gt;prox;</code>), atualizamos <code>p-&gt;prox-&gt;ant = novo</code> (se <code>p-&gt;prox != NULL</code>, senão atualizamos <code>L-&gt;tail = novo</code>) e por último <code>p-&gt;prox = novo</code>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct NoD {
    int dado;
    struct NoD *ant, *prox;
} NoD;

typedef struct {
    NoD *head, *tail;
} ListaD;

void inserir_apos(ListaD *L, NoD *p, int val) {
    NoD *novo = (NoD *) malloc(sizeof(NoD));
    novo->dado = val;
    novo->ant = p;
    novo->prox = p->prox;
    if (p->prox != NULL) {
        p->prox->ant = novo;
    } else {
        L->tail = novo;
    }
    p->prox = novo;
}

void remover_no_O1(ListaD *L, NoD *alvo) {
    if (alvo == NULL) return;
    if (alvo->ant != NULL) {
        alvo->ant->prox = alvo->prox;
    } else {
        L->head = alvo->prox;
    }
    if (alvo->prox != NULL) {
        alvo->prox->ant = alvo->ant;
    } else {
        L->tail = alvo->ant;
    }
    free(alvo);
}

int main(void) {
    NoD *n1 = (NoD *) malloc(sizeof(NoD));
    n1->dado = 10; n1->ant = NULL; n1->prox = NULL;
    ListaD L = {n1, n1};
    inserir_apos(&L, n1, 20);
    inserir_apos(&L, n1, 15);
    remover_no_O1(&L, n1->prox); /* remove 15 em O(1) */
    printf("head=%d tail=%d\\n", L.head->dado, L.tail->dado);
    return 0;
}""",
        "logicSteps": [
            "inserir_apos configura novo->ant e novo->prox antes de alterar p->prox.",
            "Se p era a cauda (p->prox == NULL), L->tail passa a apontar para novo.",
            "remover_no_O1 desconecta alvo tanto do antecessor quanto do sucessor em O(1) sem nenhum while.",
            "As verificações != NULL evitam desreferenciar NULL quando alvo está em head ou tail."
        ],
        "pitfall": (
            "Fazer <code>alvo-&gt;ant-&gt;prox = alvo-&gt;prox;</code> sem testar <code>if (alvo-&gt;ant != NULL)</code>: "
            "ao remover o primeiro nó da lista, <code>alvo-&gt;ant</code> vale <code>NULL</code> e tentar acessar <code>NULL-&gt;prox</code> causa <strong>Segmentation Fault</strong> imediato."
        ),
        "memoryDiagram": {
            "caption": "Remoção O(1) do nó central 15: 10->prox pula para 20 e 20->ant volta para 10.",
            "cells": [
                {"idx": 0, "addr": "0xB000", "val": "NULL | 10 | 0xB040", "tag": "head"},
                {"idx": 1, "addr": "0xB020", "val": "15 (liberado)", "tag": "free(alvo)"},
                {"idx": 2, "addr": "0xB040", "val": "0xB000 | 20 | NULL", "tag": "tail"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-11",
                "tabLabel": "Remoção O(1)",
                "badge": "1D • Lista Dupla",
                "title": "Remoção direta do nó 15 entre 10 e 20",
                "desc": "Veja os dois ponteiros vizinhos sendo religados em O(1) antes de free(alvo).",
                "kind": "1d",
                "codeLines": [
                    "alvo->ant->prox = alvo->prox;",
                    "alvo->prox->ant = alvo->ant;",
                    "free(alvo);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"alvo": "15", "head": "10", "tail": "20"},
                        "note": "Estado inicial: 10 <-> 15 <-> 20. alvo->ant->prox passa a apontar para 20.",
                        "cells": [
                            {"idx": 0, "addr": "0xB000", "label": "10", "val": "NULL<-10->20", "active": True, "ptrs": ["head"]},
                            {"idx": 1, "addr": "0xB020", "label": "15", "val": "10<-15->20", "active": False, "ptrs": ["alvo"]},
                            {"idx": 2, "addr": "0xB040", "label": "20", "val": "15<-20->NULL", "active": False, "ptrs": ["tail"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"alvo": "15", "20->ant": "10"},
                        "note": "alvo->prox->ant passa a apontar para 10. O nó 15 está isolado.",
                        "cells": [
                            {"idx": 0, "addr": "0xB000", "label": "10", "val": "NULL<-10->20", "active": False, "ptrs": ["head"]},
                            {"idx": 1, "addr": "0xB020", "label": "15", "val": "10<-15->20", "active": False, "ptrs": ["alvo"]},
                            {"idx": 2, "addr": "0xB040", "label": "20", "val": "10<-20->NULL", "active": True, "ptrs": ["tail"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"head": "10", "tail": "20", "alvo": "liberado"},
                        "note": "free(alvo) devolve 0xB020 para a Heap; lista fica 10 <-> 20.",
                        "cells": [
                            {"idx": 0, "addr": "0xB000", "label": "10", "val": "NULL<-10->20", "active": False, "ptrs": ["head"]},
                            {"idx": 1, "addr": "0xB040", "label": "20", "val": "10<-20->NULL", "active": False, "ptrs": ["tail"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-12",
        "num": "2.12",
        "title": "Lista Circular (Simples e Dupla) e Problema de Josephus",
        "pdfRef": "Drozdek 4ª ed. Cap. 3 (3.3, pp. 112-114)",
        "summary": "Conecte o último nó ao primeiro formando um anel sem ponteiros NULL e resolva o problema clássico de eliminação circular de Josephus.",
        "conceptHtml": (
            "<p>Pense em um <strong>carrossel ou roda de amigos</strong>: após o último assento, o próximo volta a ser o primeiro, sem fim abrupto. "
            "Na <strong>ponte com ATP</strong>, em vez de encerrar a cadeia com <code>prox = NULL</code>, gravamos o endereço do primeiro nó no campo <code>prox</code> do último.</p>"
            "<p>Em uma <strong>Lista Circular Simples</strong>, manter um ponteiro para a <strong>cauda (<code>tail</code>)</strong> é mais esperto do que manter só <code>head</code>: pois <code>tail-&gt;prox</code> já é a cabeça em <code>O(1)</code>, permitindo inserir tanto no início quanto no fim em <strong>O(1)</strong>! "
            "Em uma <strong>Lista Circular Dupla</strong>, além de <code>tail-&gt;prox == head</code>, temos <code>head-&gt;ant == tail</code>.</p>"
            "<p>Atenção ao laço de percurso: nunca use <code>while (p != NULL)</code> (loop infinito!), e sim <code>do { ... p = p-&gt;prox; } while (p != inicio);</code> após checar se a lista não está vazia. Essa estrutura modela naturalmente escalonadores Round-Robin e o <strong>Problema de Josephus</strong> (eliminar cada <code>m</code>-ésima pessoa até restar uma).</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int id;
    struct No *prox;
} No;

No *criar_anel(int n) {
    No *tail = NULL;
    for (int i = 1; i <= n; i++) {
        No *novo = (No *) malloc(sizeof(No));
        novo->id = i;
        if (tail == NULL) {
            novo->prox = novo; /* aponta para si mesmo */
            tail = novo;
        } else {
            novo->prox = tail->prox; /* aponta para head */
            tail->prox = novo;
            tail = novo;
        }
    }
    return tail;
}

int josephus(int n, int m) {
    No *ant = criar_anel(n);      /* ant comeca no ultimo (tail) */
    No *atual = ant->prox;        /* atual comeca no 1 */
    while (atual->prox != atual) {
        for (int passo = 1; passo < m; passo++) {
            ant = atual;
            atual = atual->prox;
        }
        ant->prox = atual->prox;
        free(atual);
        atual = ant->prox;
    }
    int vencedor = atual->id;
    free(atual);
    return vencedor;
}

int main(void) {
    printf("Sobrevivente Josephus(5, 2) = %d\\n", josephus(5, 2));
    return 0;
}""",
        "logicSteps": [
            "criar_anel mantém tail; quando o 1º nó entra, novo->prox = novo garante a propriedade circular.",
            "Para cada novo nó, novo->prox recebe tail->prox (a cabeça) e tail avança para novo em O(1).",
            "No laço de Josephus, while (atual->prox != atual) para exatamente quando resta 1 único nó.",
            "Após remover atual, atual continua a contagem a partir de ant->prox até sobrar o vencedor."
        ],
        "pitfall": (
            "Percorrer uma lista circular usando <code>while (p != NULL)</code> ou esquecer de tratar o caso de <strong>1 único nó</strong> "
            "(onde <code>novo-&gt;prox == novo</code>): a remoção desse único nó sem zerar <code>tail = NULL</code> deixa um ponteiro pendente."
        ),
        "memoryDiagram": {
            "caption": "Anel circular com 3 nós (1 -> 2 -> 3 -> 1) referenciado pelo ponteiro tail.",
            "cells": [
                {"idx": 0, "addr": "0xC000", "val": "1 -> 0xC020", "tag": "head (tail->prox)"},
                {"idx": 1, "addr": "0xC020", "val": "2 -> 0xC040", "tag": "meio"},
                {"idx": 2, "addr": "0xC040", "val": "3 -> 0xC000", "tag": "tail (volta ao 1)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-12",
                "tabLabel": "Josephus(4,2)",
                "badge": "1D • Circular",
                "title": "Eliminação circular para n=4, passo m=2",
                "desc": "Acompanhe a eliminação de cada 2º elemento no anel até restar o vencedor.",
                "kind": "1d",
                "codeLines": [
                    "Anel inicial: 1 -> 2 -> 3 -> 4 -> (1)",
                    "Passo m=2: remove 2 (anel: 1 -> 3 -> 4)",
                    "Passo m=2: remove 4 (anel: 1 -> 3)",
                    "Passo m=2: remove 3 (sobrevivente = 1)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"atual": "1", "vivos": "4"},
                        "note": "Roda fechada com 4 participantes; contagem inicia no 1.",
                        "cells": [
                            {"idx": 0, "addr": "0xC0", "label": "1", "val": "1 -> 2", "active": True, "ptrs": ["atual"]},
                            {"idx": 1, "addr": "0xC2", "label": "2", "val": "2 -> 3", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0xC4", "label": "3", "val": "3 -> 4", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "0xC6", "label": "4", "val": "4 -> 1", "active": False, "ptrs": ["ant"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"removido": "2", "atual": "3", "vivos": "3"},
                        "note": "Salta 1 vez: cai no 2 e elimina. 1->prox = 3; próximo é 3.",
                        "cells": [
                            {"idx": 0, "addr": "0xC0", "label": "1", "val": "1 -> 3", "active": False, "ptrs": ["ant"]},
                            {"idx": 1, "addr": "0xC4", "label": "3", "val": "3 -> 4", "active": True, "ptrs": ["atual"]},
                            {"idx": 2, "addr": "0xC6", "label": "4", "val": "4 -> 1", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"removido": "4", "atual": "1", "vivos": "2"},
                        "note": "Salta de 3 para 4 e elimina 4. 3->prox = 1; próximo é 1.",
                        "cells": [
                            {"idx": 0, "addr": "0xC0", "label": "1", "val": "1 -> 3", "active": True, "ptrs": ["atual"]},
                            {"idx": 1, "addr": "0xC4", "label": "3", "val": "3 -> 1", "active": False, "ptrs": ["ant"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"removido": "3", "vencedor": "1", "vivos": "1"},
                        "note": "De 1 salta para 3 e elimina 3. Resta apenas 1 (atual->prox == atual).",
                        "cells": [
                            {"idx": 0, "addr": "0xC0", "label": "1", "val": "1 -> 1", "active": True, "ptrs": ["vencedor"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-13",
        "num": "2.13",
        "title": "Listas Genéricas com void * e Callbacks em C",
        "pdfRef": "Cormen 3ª ed. Cap. 10 (10.3, pp. 206-209); Ziviani Cap. 3 (3.1.2, pp. 157-170)",
        "summary": "Construa uma única lista encadeada reutilizável para qualquer tipo de dado usando void * para o payload e ponteiros para função (callbacks) para imprimir, comparar e liberar.",
        "conceptHtml": (
            "<p>Escrever uma lista inteira para <code>Aluno</code>, outra para <code>Produto</code> e outra para <code>int</code> é como construir uma transportadora diferente para cada marca de caixa. "
            "Na <strong>ponte com ATP</strong>, usamos o ponteiro genérico <code>void *</code> (visto no final de ponteiros) junto com <strong>ponteiros para função</strong> (callbacks) para que a mesma lista transporte qualquer tipo.</p>"
            "<p>Cada nó genérico guarda <code>void *dado;</code> e <code>struct NoGen *prox;</code>. Como <code>void *</code> não sabe o tamanho nem o layout da <code>struct</code> apontada, a biblioteca delega ao usuário operações específicas através de callbacks, como <code>int (*cmp)(const void *, const void *)</code> e <code>void (*liberar)(void *)</code>.</p>"
            "<p>Essa é exatamente a filosofia de funções padrão da biblioteca C como <code>qsort</code> e <code>bsearch</code>. O cuidado essencial é gerenciar a propriedade (<em>ownership</em>) do dado: ao destruir a lista, se o payload foi alocado na Heap, a função precisa receber um callback <code>liberar</code> para não vazar os dados apontados por <code>void *dado</code>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct NoGen {
    void *dado;
    struct NoGen *prox;
} NoGen;

NoGen *inserir_gen(NoGen *head, void *elem) {
    NoGen *novo = (NoGen *) malloc(sizeof(NoGen));
    novo->dado = elem;
    novo->prox = head;
    return novo;
}

NoGen *buscar_gen(NoGen *head, const void *chave, int (*cmp)(const void *, const void *)) {
    for (NoGen *p = head; p != NULL; p = p->prox) {
        if (cmp(p->dado, chave) == 0) return p;
    }
    return NULL;
}

void imprimir_gen(const NoGen *head, void (*visitar)(const void *)) {
    for (const NoGen *p = head; p != NULL; p = p->prox) {
        visitar(p->dado);
    }
}

void destruir_gen(NoGen *head, void (*liberar_dado)(void *)) {
    while (head != NULL) {
        NoGen *seg = head->prox;
        if (liberar_dado != NULL) liberar_dado(head->dado);
        free(head);
        head = seg;
    }
}

void print_int(const void *p) { printf("%d ", *(const int *)p); }
int cmp_int(const void *a, const void *b) { return *(const int *)a - *(const int *)b; }

int main(void) {
    int *x = (int *) malloc(sizeof(int)); *x = 42;
    int *y = (int *) malloc(sizeof(int)); *y = 17;
    int chave = 42;
    NoGen *L = NULL;
    L = inserir_gen(L, x);
    L = inserir_gen(L, y);
    imprimir_gen(L, print_int);
    printf("| Achou 42=%d\\n", buscar_gen(L, &chave, cmp_int) != NULL);
    destruir_gen(L, free);
    return 0;
}""",
        "logicSteps": [
            "NoGen guarda void *dado para apontar para qualquer objeto sem conhecer seu tipo em compilação.",
            "buscar_gen recebe um callback cmp(const void *, const void *) e delega a comparação semântica.",
            "print_int faz o cast explícito *(const int *)p antes de desreferenciar o void *.",
            "destruir_gen invoca liberar_dado(head->dado) (como free) antes de dar free(head) no nó invólucro."
        ],
        "pitfall": (
            "Chamar apenas <code>free(head)</code> ao destruir uma lista genérica cujos dados foram alocados com <code>malloc</code>: "
            "libera-se apenas a casca do nó (<code>NoGen</code>) e vaza-se toda a memória apontada por <code>head-&gt;dado</code>. Também nunca desreferencie <code>*p</code> diretamente em um <code>void *</code> sem cast."
        ),
        "memoryDiagram": {
            "caption": "Nó genérico apontando via void * para o payload inteiro alocado separadamente na Heap.",
            "cells": [
                {"idx": 0, "addr": "0xD000", "val": "dado=0xD100 | prox=NULL", "tag": "NoGen (casca)"},
                {"idx": 1, "addr": "0xD100", "val": "42", "tag": "payload int na Heap"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-13",
                "tabLabel": "Callback Genérico",
                "badge": "1D • void * & Callback",
                "title": "Busca e liberação em lista genérica",
                "desc": "Veja como buscar_gen aciona cmp_int via ponteiro de função.",
                "kind": "1d",
                "codeLines": [
                    "L = inserir_gen(L, x); // *x=42",
                    "L = inserir_gen(L, y); // *y=17",
                    "buscar_gen(L, &chave, cmp_int);",
                    "destruir_gen(L, free);"
                ],
                "steps": [
                    {
                        "line": 1,
                        "vars": {"L": "No(y)", "y": "17", "x": "42"},
                        "note": "Lista contém dois nós genéricos: 17 -> 42 -> NULL.",
                        "cells": [
                            {"idx": 0, "addr": "0xD020", "label": "No(y)", "val": "void*->17", "active": True, "ptrs": ["L"]},
                            {"idx": 1, "addr": "0xD000", "label": "No(x)", "val": "void*->42", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"p": "No(x)", "cmp_int": "42 - 42 == 0"},
                        "note": "cmp_int(p->dado, &chave) retorna 0 no segundo nó e retorna No(x).",
                        "cells": [
                            {"idx": 0, "addr": "0xD020", "label": "No(y)", "val": "void*->17", "active": False, "ptrs": ["L"]},
                            {"idx": 1, "addr": "0xD000", "label": "No(x)", "val": "void*->42", "active": True, "ptrs": ["match"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"L": "NULL", "heap": "limpa"},
                        "note": "destruir_gen libera payload (free(dado)) e depois free(no) em cada célula.",
                        "cells": [
                            {"idx": 0, "addr": "Heap", "label": "Status", "val": "0 bytes vazados", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-14",
        "num": "2.14",
        "title": "Skip Lists e Listas Auto-Organizáveis (Visão Geral)",
        "pdfRef": "Drozdek 4ª ed. Cap. 3 (3.4-3.5, pp. 114-124)",
        "summary": "Explore técnicas para acelerar buscas em listas encadeadas: vias expressas multinível probabilísticas (Skip Lists) e heurísticas Move-to-Front / Transpose.",
        "conceptHtml": (
            "<p>Uma lista encadeada comum é como um trem parador que para em todas as estações; já uma <strong>Skip List</strong> acrescenta linhas de trem expresso por cima que pulam 2, 4, 8 estações de uma vez! "
            "Na <strong>ponte com ATP</strong>, cada nó passa a conter um pequeno vetor dinâmico de ponteiros <code>struct SkipNo **prox;</code> (um ponteiro para cada nível em que o nó participa).</p>"
            "<p>Proposta por William Pugh, a <strong>Skip List</strong> mantém elementos ordenados com múltiplos níveis de encadeamento decididos probabilisticamente (como cara-ou-coroa). O nível 0 liga todos os nós; níveis superiores pulam blocos cada vez maiores, alcançando busca, inserção e remoção em <strong>O(log n) esperado</strong> (com pior caso teórico <code>O(n)</code>), sem rotações complexas de árvores balanceadas.</p>"
            "<p>Já em listas não ordenadas com acessos concentrados em poucos itens (regra 80/20), <strong>Listas Auto-Organizáveis</strong> reordenam dinamicamente após uma busca bem-sucedida: <em>Move-to-Front (MTF)</em> traz o elemento achado para o início; <em>Transpose</em> troca-o apenas com o antecessor; e <em>Count</em> ordena por frequência de acesso.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int dado;
    struct No *prox;
} No;

/* Heuristica Move-to-Front (MTF) em lista auto-organizavel */
No *buscar_mtf(No *head, int chave) {
    if (head == NULL || head->dado == chave) return head;
    No *ant = head;
    No *atual = head->prox;
    while (atual != NULL && atual->dado != chave) {
        ant = atual;
        atual = atual->prox;
    }
    if (atual != NULL) {
        /* Desconecta atual e promove para a cabeca */
        ant->prox = atual->prox;
        atual->prox = head;
        head = atual;
    }
    return head;
}

int main(void) {
    No *n3 = (No *) malloc(sizeof(No)); n3->dado = 30; n3->prox = NULL;
    No *n2 = (No *) malloc(sizeof(No)); n2->dado = 20; n2->prox = n3;
    No *n1 = (No *) malloc(sizeof(No)); n1->dado = 10; n1->prox = n2;
    No *head = buscar_mtf(n1, 30); /* 30 sobe para o inicio */
    for (No *p = head; p != NULL; p = p->prox) printf("%d ", p->dado);
    printf("\\n");
    return 0;
}""",
        "logicSteps": [
            "Se a chave já está em head, buscar_mtf retorna head imediatamente sem alterar ligações.",
            "Encontrando chave em atual, ant->prox salta sobre atual para mantê-lo desconectado com segurança.",
            "atual->prox aponta para o antigo head e atual se torna a nova cabeça da lista.",
            "Em acessos repetidos à mesma chave (localidade temporal), futuras buscas tornam-se O(1)."
        ],
        "pitfall": (
            "Confundir a complexidade <strong>esperada O(log n)</strong> da Skip List com <strong>O(log n) garantido no pior caso</strong>: "
            "como os níveis são sorteados aleatoriamente, existe probabilidade extremamente baixa de todos os nós ficarem no nível 0, levando a um pior caso teórico O(n)."
        ),
        "memoryDiagram": {
            "caption": "Skip List de 2 níveis: nível 1 (expresso) salta de 10 para 30; nível 0 percorre 10->20->30->40.",
            "cells": [
                {"idx": 0, "addr": "Nível 1", "val": "HEAD -> 10 -> 30 -> NULL", "tag": "via expressa"},
                {"idx": 1, "addr": "Nível 0", "val": "HEAD -> 10 -> 20 -> 30 -> 40 -> NULL", "tag": "lista base ordenada"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-14",
                "tabLabel": "Move-to-Front",
                "badge": "1D • Auto-Organizável",
                "title": "Promoção MTF ao buscar chave 30",
                "desc": "Acompanhe a busca por 30 e sua subida imediata para a cabeça da lista.",
                "kind": "1d",
                "codeLines": [
                    "// Lista inicial: 10 -> 20 -> 30",
                    "ant = 20; atual = 30;",
                    "ant->prox = atual->prox; // NULL",
                    "atual->prox = head; head = atual;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"head": "10", "chave": "30"},
                        "note": "Estado inicial antes da busca: 10 -> 20 -> 30.",
                        "cells": [
                            {"idx": 0, "addr": "0x10", "label": "10", "val": "10 -> 20", "active": False, "ptrs": ["head"]},
                            {"idx": 1, "addr": "0x20", "label": "20", "val": "20 -> 30", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x30", "label": "30", "val": "30 -> NULL", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ant": "20", "atual": "30"},
                        "note": "Busca encontra 30 na terceira posição com ant=20.",
                        "cells": [
                            {"idx": 0, "addr": "0x10", "label": "10", "val": "10 -> 20", "active": False, "ptrs": ["head"]},
                            {"idx": 1, "addr": "0x20", "label": "20", "val": "20 -> 30", "active": False, "ptrs": ["ant"]},
                            {"idx": 2, "addr": "0x30", "label": "30", "val": "30 -> NULL", "active": True, "ptrs": ["atual"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"head": "30", "ordem": "30 -> 10 -> 20"},
                        "note": "20->prox recebe NULL e 30->prox aponta para 10. Nova ordem: 30 -> 10 -> 20.",
                        "cells": [
                            {"idx": 0, "addr": "0x30", "label": "30", "val": "30 -> 10", "active": True, "ptrs": ["head"]},
                            {"idx": 1, "addr": "0x10", "label": "10", "val": "10 -> 20", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x20", "label": "20", "val": "20 -> NULL", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-15",
        "num": "2.15",
        "title": "Matrizes Esparsas com Listas Encadeadas",
        "pdfRef": "Drozdek 4ª ed. Cap. 3 (3.6, pp. 124-127)",
        "summary": "Armazene apenas elementos não nulos de matrizes gigantes usando um vetor de listas encadeadas por linha ou listas ortogonais (lin/col).",
        "conceptHtml": (
            "<p>Imagine uma planilha 10.000 × 10.000 onde apenas 500 células têm valores diferentes de zero: alocar os 100 milhões de zeros desperdiçaria ~400 MB de RAM para guardar nada. "
            "Na <strong>ponte com ATP</strong>, substituímos a matriz 2D <code>int m[L][C]</code> por um vetor de ponteiros para listas encadeadas (<code>NoEsp **linhas</code>) onde cada nó guarda <code>(col, val, prox)</code>.</p>"
            "<p>Na representação por <strong>listas de linhas</strong> (<em>Array of Linked Lists</em>), armazenamos apenas os <code>k</code> elementos não nulos ordenados por coluna em cada linha <code>i</code>. A economia de memória é drástica quando <code>k &lt;&lt; L * C</code>, reduzindo o espaço de <code>O(L * C)</code> para <strong>O(L + k)</strong>.</p>"
            "<p>Em implementações completas <strong>ortogonais</strong> (Drozdek Cap. 3.6), cada célula não nula participa simultaneamente de duas listas: uma na linha (<code>prox_col</code>) e outra na coluna (<code>prox_lin</code>), permitindo transposição e multiplicação eficientes em <code>O(k)</code> sobre os não nulos.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct NoEsp {
    int col;
    int val;
    struct NoEsp *prox;
} NoEsp;

void definir_valor(NoEsp *linhas[], int i, int j, int v) {
    if (v == 0) return; /* simplificacao: apenas insere nao nulos */
    NoEsp *novo = (NoEsp *) malloc(sizeof(NoEsp));
    novo->col = j;
    novo->val = v;
    /* Insercao ordenada por coluna */
    if (linhas[i] == NULL || j < linhas[i]->col) {
        novo->prox = linhas[i];
        linhas[i] = novo;
        return;
    }
    NoEsp *p = linhas[i];
    while (p->prox != NULL && p->prox->col < j) p = p->prox;
    novo->prox = p->prox;
    p->prox = novo;
}

int consultar(NoEsp *linhas[], int i, int j) {
    for (NoEsp *p = linhas[i]; p != NULL && p->col <= j; p = p->prox) {
        if (p->col == j) return p->val;
    }
    return 0;
}

int main(void) {
    NoEsp *linhas[3] = {NULL, NULL, NULL};
    definir_valor(linhas, 0, 2, 15);
    definir_valor(linhas, 2, 1, 99);
    printf("M[0][2]=%d | M[1][1]=%d | M[2][1]=%d\\n",
           consultar(linhas, 0, 2), consultar(linhas, 1, 1), consultar(linhas, 2, 1));
    return 0;
}""",
        "logicSteps": [
            "O vetor linhas[L] guarda apenas um ponteiro de cabeça por linha (NULL se a linha for toda zero).",
            "definir_valor aloca um nó (col, val) somente para valores diferentes de zero e mantém as colunas ordenadas.",
            "consultar interrompe o laço assim que p->col > j (parada antecipada) e retorna 0 se não encontrar."
        ],
        "pitfall": (
            "Inserir um novo nó quando já existe entrada em <code>(i, j)</code> sem atualizar o nó existente, ou atribuir <code>0</code> a uma célula não nula sem <strong>remover o nó</strong> da lista — o que criaria duplicatas ou zeros armazenados desperdiçando memória."
        ),
        "memoryDiagram": {
            "caption": "Matriz esparsa 3x4 representada por 3 cabeças de linha e apenas 2 nós não nulos.",
            "cells": [
                {"idx": 0, "addr": "linhas[0]", "val": "-> (col=2, val=15)", "tag": "1 não nulo"},
                {"idx": 1, "addr": "linhas[1]", "val": "NULL", "tag": "linha nula (0 bytes extra)"},
                {"idx": 2, "addr": "linhas[2]", "val": "-> (col=1, val=99)", "tag": "1 não nulo"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-15",
                "tabLabel": "Consulta Esparsa",
                "badge": "1D • Matriz Esparsa",
                "title": "Inserção e consulta sem armazenar zeros",
                "desc": "Acompanhe as listas das linhas 0, 1 e 2 armazenando apenas M[0][2]=15 e M[2][1]=99.",
                "kind": "1d",
                "codeLines": [
                    "definir_valor(linhas, 0, 2, 15);",
                    "definir_valor(linhas, 2, 1, 99);",
                    "consultar(linhas, 1, 1); // 0"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"i": "0", "j": "2", "v": "15"},
                        "note": "Aloca nó (col=2, val=15) e liga em linhas[0].",
                        "cells": [
                            {"idx": 0, "addr": "L[0]", "label": "linhas[0]", "val": "(2,15)->NULL", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "L[1]", "label": "linhas[1]", "val": "NULL", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "L[2]", "label": "linhas[2]", "val": "NULL", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"i": "2", "j": "1", "v": "99"},
                        "note": "Aloca nó (col=1, val=99) e liga em linhas[2].",
                        "cells": [
                            {"idx": 0, "addr": "L[0]", "label": "linhas[0]", "val": "(2,15)->NULL", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "L[1]", "label": "linhas[1]", "val": "NULL", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "L[2]", "label": "linhas[2]", "val": "(1,99)->NULL", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"consulta": "M[1][1]", "retorno": "0"},
                        "note": "linhas[1] é NULL; retorna 0 imediatamente em O(1).",
                        "cells": [
                            {"idx": 0, "addr": "L[0]", "label": "linhas[0]", "val": "(2,15)->NULL", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "L[1]", "label": "linhas[1]", "val": "NULL -> 0", "active": True, "ptrs": ["hit"]},
                            {"idx": 2, "addr": "L[2]", "label": "linhas[2]", "val": "(1,99)->NULL", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-2-16",
        "num": "2.16",
        "title": "Trade-offs: Vetor Contíguo vs. Lista Encadeada (Cache, Memória e O)",
        "pdfRef": "Ziviani Cap. 3 (3.1, pp. 148-170); Drozdek 4ª ed. Cap. 3 (3.8, pp. 131-132)",
        "summary": "Compare custo assintótico, localidade de cache L1/L2, sobrecarga de ponteiros por elemento e fragmentação para escolher a melhor estrutura.",
        "conceptHtml": (
            "<p>Comparar vetor contíguo e lista encadeada é como comparar uma <strong>biblioteca com prateleira única contínua</strong> versus <strong>livros guardados em armários espalhados com etiquetas de endereço</strong>: o vetor brilha ao ler em sequência, enquanto a lista brilha ao encaixar um livro no meio sem mover nenhum outro. "
            "Na <strong>ponte com ATP</strong>, lembre-se da diferença entre um array contínuo na memória e nós individuais alocados via <code>malloc</code>.</p>"
            "<p><strong>1) Complexidade Big-O:</strong> Acesso por índice <code>v[k]</code> é <strong>O(1)</strong> no vetor e <strong>O(n)</strong> na lista. Inserção/remoção no início (ou com ponteiro já em mãos em lista dupla) é <strong>O(1)</strong> na lista encadeada e <strong>O(n)</strong> no vetor (deslocamentos). Inserção no fim é <strong>O(1) amortizado</strong> no vetor dinâmico e <strong>O(1)</strong> na lista com <code>tail</code>.</p>"
            "<p><strong>2) Cache e Memória:</strong> Em hardware moderno, a CPU lê blocos contíguos (<em>cache lines</em> de ~64 bytes). Percorrer um vetor aproveita <strong>localidade espacial de cache</strong> e pré-busca (<em>prefetching</em>), sendo muitas vezes mais rápido na prática até para <code>n</code> moderado! Já a lista encadeada sofre <em>cache misses</em> frequentes e paga 8 bytes extras de ponteiro (16 bytes na dupla) por nó em 64 bits, além de metadados de cada <code>malloc</code>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int x;
    struct No *prox;
} No;

int main(void) {
    /* Vetor: 4 bytes por int (100% dados uteis, contiguo em cache) */
    int *vet = (int *) malloc(4 * sizeof(int));
    for (int i = 0; i < 4; i++) vet[i] = (i + 1) * 10;

    /* Lista (64 bits): sizeof(No) tipicamente = 16 bytes (4 int + 4 padding + 8 ptr) */
    printf("sizeof(int) = %zu bytes | sizeof(No) = %zu bytes\\n",
           sizeof(int), sizeof(No));
    printf("Acesso O(1) vet[2] = %d\\n", vet[2]);
    free(vet);
    return 0;
}""",
        "logicSteps": [
            "sizeof(int) ocupa 4 bytes contíguos por elemento sem metadados internos por item.",
            "sizeof(No) inclui o ponteiro prox (8 bytes em 64 bits) mais eventuais bytes de padding de alinhamento.",
            "Acesso direto vet[2] traduz-se em uma única instrução base + 2*4, enquanto na lista exige seguir 2 ponteiros.",
            "Listas encadeadas vencem quando há muitas inserções/remoções no meio/início com ponteiros estáveis (sem realocação que invalide endereços)."
        ],
        "pitfall": (
            "Achar que 'lista encadeada é sempre melhor porque não desperdiça posições vazias': para tipos pequenos (como <code>int</code> de 4 bytes), "
            "uma lista simplesmente encadeada em 64 bits gasta <strong>16 bytes por nó</strong> (4x mais memória!) por causa do ponteiro de 8 bytes + padding, fora a perda de localidade de cache."
        ),
        "memoryDiagram": {
            "caption": "Vetor contíguo (1 cache line lê vários ints juntos) vs. Lista dispersa (cada salto pode causar cache miss).",
            "cells": [
                {"idx": 0, "addr": "Vetor", "val": "[10 | 20 | 30 | 40]", "tag": "contíguo (cache hit)"},
                {"idx": 1, "addr": "Lista N1", "val": "10 | pad | 0x9F10", "tag": "16B/nó (64-bit)"},
                {"idx": 2, "addr": "Lista N2", "val": "20 | pad | 0x3A40", "tag": "disperso na Heap"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-2-16",
                "tabLabel": "Vetor vs Lista",
                "badge": "1D • Trade-offs",
                "title": "Comparação de acesso ao 3º elemento e custo de memória",
                "desc": "Compare o acesso direto O(1) em vetor com o percurso O(k) em lista.",
                "kind": "1d",
                "codeLines": [
                    "int x = vet[2]; // 1 calculo de endereco",
                    "No *p = head; p = p->prox; p = p->prox;",
                    "int y = p->x; // 3 saltos de ponteiro"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"vet[2]": "30", "passos_vetor": "1"},
                        "note": "No vetor, base + 2*4 lê 30 diretamente em O(1) na mesma cache line.",
                        "cells": [
                            {"idx": 0, "addr": "0x100", "label": "v[0]", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x104", "label": "v[1]", "val": "20", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x108", "label": "v[2]", "val": "30", "active": True, "ptrs": ["O(1)"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p": "Nó1", "saltos": "1"},
                        "note": "Na lista, precisamos primeiro ler head (Nó0) e depois seguir prox para Nó1.",
                        "cells": [
                            {"idx": 0, "addr": "0x100", "label": "N0", "val": "10->0x9F", "active": False, "ptrs": ["head"]},
                            {"idx": 1, "addr": "0x9F0", "label": "N1", "val": "20->0x3A", "active": True, "ptrs": ["p"]},
                            {"idx": 2, "addr": "0x3A0", "label": "N2", "val": "30->NULL", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"y": "30", "saltos": "2"},
                        "note": "Somente no próximo salto p chega ao endereço 0x3A0 e lê 30 em O(k).",
                        "cells": [
                            {"idx": 0, "addr": "0x100", "label": "N0", "val": "10->0x9F", "active": False, "ptrs": ["head"]},
                            {"idx": 1, "addr": "0x9F0", "label": "N1", "val": "20->0x3A", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x3A0", "label": "N2", "val": "30->NULL", "active": True, "ptrs": ["p (O(k))"]}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQS_ED_LISTAS = [
    {
        "id": "ed-listas-q1",
        "category": "ed-listas",
        "subtopic": "2.1 TAD Lista Linear",
        "level": "Básico",
        "title": "Característica central do TAD Lista Linear",
        "stem": "Sobre o Tipo Abstrato de Dados (TAD) Lista Linear, qual afirmação descreve corretamente seu modelo conceitual?",
        "code": "",
        "options": [
            "É uma sequência ordenada por posição em que cada elemento (exceto extremos) possui único antecessor e sucessor, aceitando acesso, inserção e remoção em qualquer posição válida.",
            "Define um conjunto não ordenado sem relação de antecessor e sucessor.",
            "Permite inserções e remoções exclusivamente no início da sequência.",
            "Obriga que os dados estejam sempre ordenados crescentemente por valor numérico.",
            "Exige obrigatoriamente alocação dinâmica via malloc() para ser chamada de lista."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: a lista linear modela uma sequência posicional geral sem restringir operações às extremidades nem exigir ordenação por chave.",
        "steps": [
            "No TAD Lista Linear, a ordem refere-se à posição (0, 1, ..., n-1), não ao valor.",
            "Diferente de pilhas e filas, qualquer posição válida suporta inserção, remoção e consulta."
        ],
        "optionExplanations": [
            "Correta: define precisamente a estrutura posicional e a generalidade das operações do TAD Lista.",
            "Incorreta: listas lineares preservam relação linear de antecessor e sucessor.",
            "Incorreta: restringir operações a uma extremidade descreve Pilha (LIFO), não Lista geral.",
            "Incorreta: lista ordenada por valor é um caso particular; uma lista linear comum mantém a ordem de inserção.",
            "Incorreta: o TAD independe da implementação (pode usar vetor estático ou nós dinâmicos)."
        ],
        "solutionCode": "#include <stdio.h>\nint main(void) { printf(\"TAD Lista: sequencia posicional (a0, a1, ..., an-1)\\n\"); return 0; }"
    },
    {
        "id": "ed-listas-q2",
        "category": "ed-listas",
        "subtopic": "2.2 Lista Sequencial Estática",
        "level": "Básico",
        "title": "Complexidade de acesso e inserção no início em vetor",
        "stem": "Em uma lista sequencial implementada sobre um array estático de capacidade MAX com n elementos atuais, quais são respectivamente as complexidades de pior caso de obter(pos) e inserir(0, valor)?",
        "code": "",
        "options": [
            "O(1) e O(1)",
            "O(n) e O(1)",
            "O(1) e O(n)",
            "O(log n) e O(n)",
            "O(n) e O(n)"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: o acesso indexado v[pos] é O(1), enquanto inserir na posição 0 desloca todos os n elementos em O(n).",
        "steps": [
            "Acesso aleatório em array calcula base + pos * sizeof(T) em tempo constante O(1).",
            "Inserir em pos = 0 obriga mover n elementos uma posição à direita, custando Θ(n)."
        ],
        "optionExplanations": [
            "Incorreta: inserir no início de um array contíguo requer deslocar todos os elementos existentes.",
            "Incorreta: acesso por posição em array não faz busca linear; é imediato O(1).",
            "Correta: O(1) para acesso direto por índice e O(n) no pior caso para inserção no início.",
            "Incorreta: acesso por índice não exige busca binária O(log n).",
            "Incorreta: apenas a inserção no início é O(n); obter(pos) é O(1)."
        ],
        "solutionCode": "#include <stdio.h>\nint main(void){ int v[5]={10,20,30}; printf(\"%d\\n\", v[2]); return 0; }"
    },
    {
        "id": "ed-listas-q3",
        "category": "ed-listas",
        "subtopic": "2.2 Lista Sequencial Estática",
        "level": "Básico",
        "title": "Ordem de deslocamento na remoção em vetor",
        "stem": "Qual laço implementa corretamente o deslocamento de elementos ao remover o item do índice pos em uma lista sequencial com n elementos válidos (0 <= pos < n)?",
        "code": "",
        "options": [
            "for (int i = n - 1; i > pos; i--) L->v[i] = L->v[i - 1];",
            "for (int i = n - 2; i >= pos; i--) L->v[i] = L->v[i + 1];",
            "for (int i = pos; i <= n; i++) L->v[i] = L->v[i + 1];",
            "for (int i = pos; i < n - 1; i++) L->v[i] = L->v[i + 1];",
            "for (int i = 0; i < pos; i++) L->v[i] = L->v[i + 1];"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: na remoção puxa-se da esquerda para a direita até n - 2 para não ler além do limite nem sobrescrever vizinhos.",
        "steps": [
            "L->v[pos] deve receber L->v[pos + 1], depois L->v[pos + 1] recebe L->v[pos + 2], até L->v[n - 2] = L->v[n - 1].",
            "Em seguida decrementa-se n."
        ],
        "optionExplanations": [
            "Incorreta: esse laço desloca para a direita (usado na inserção), e não para a esquerda.",
            "Incorreta: indo de n - 2 até pos copiando v[i + 1] em v[i] sobrescreve toda a faixa com v[n - 1].",
            "Incorreta: quando i == n - 1 ou i == n, acessa L->v[n] e L->v[n + 1] fora dos dados válidos.",
            "Correta: desloca da esquerda para a direita parando em i = n - 2, evitando acesso fora dos limites.",
            "Incorreta: altera os elementos antes de pos em vez daqueles após pos."
        ],
        "solutionCode": "#include <stdio.h>\nint main(void){ int v[4]={10,20,30,40}, n=4, pos=1; for(int i=pos;i<n-1;i++) v[i]=v[i+1]; n--; for(int i=0;i<n;i++) printf(\"%d \",v[i]); return 0; }"
    },
    {
        "id": "ed-listas-q4",
        "category": "ed-listas",
        "subtopic": "2.3 Lista Sequencial Dinâmica",
        "level": "Intermediário",
        "title": "Análise amortizada ao dobrar capacidade vs. incremento fixo",
        "stem": "Considere inserir n elementos ao final de uma lista sequencial dinâmica inicialmente com capacidade 1. Comparando a estratégia A (dobrar a capacidade quando cheia) com a estratégia B (somar +4 à capacidade quando cheia), qual afirmação é verdadeira?",
        "code": "",
        "options": [
            "Ambas têm custo total O(n) e custo amortizado O(1) por inserção.",
            "A estratégia A tem custo total O(n²) e a B tem custo total O(n log n).",
            "A estratégia A tem pior caso individual O(1) em todas as n inserções.",
            "A estratégia B economiza tempo de CPU porque faz cópias menores.",
            "A estratégia A realiza O(n) cópias no total (O(1) amortizado), enquanto a B realiza O(n²) cópias no total (O(n) amortizado)."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: dobrar a capacidade gera série geométrica 1+2+4+...+n < 2n (O(1) amortizado); somar constante gera PA O(n²).",
        "steps": [
            "Na estratégia A, a soma das cópias é bounded por 2n, logo o custo médio por operação é O(1).",
            "Na estratégia B, acontecem n/4 realocações copiando 4, 8, 12, ..., n itens -> soma O(n²)."
        ],
        "optionExplanations": [
            "Incorreta: somar uma constante fixa (+4) resulta em custo total quadrático O(n²).",
            "Incorreta: dobrar a capacidade não é O(n²); é linear O(n) no total das n inserções.",
            "Incorreta: no momento exato da dobra, o pior caso individual é O(n), embora o amortizado seja O(1).",
            "Incorreta: B faz muito mais realocações e cópias repetidas dos mesmos prefixos.",
            "Correta: série geométrica na estratégia A (O(1) amortizado) versus progressão aritmética na B (O(n) amortizado)."
        ],
        "solutionCode": "#include <stdio.h>\nint main(void){ int cap=1, copias=0; for(int i=1;i<=16;i++){ if(i>cap){ copias+=cap; cap*=2; } } printf(\"Copias totais=%d\\n\", copias); return 0; }"
    },
    {
        "id": "ed-listas-q5",
        "category": "ed-listas",
        "subtopic": "2.3 Lista Sequencial Dinâmica",
        "level": "Básico",
        "title": "Uso seguro de realloc na expansão da lista",
        "stem": "Por que o trecho `L->dados = realloc(L->dados, nova_cap * sizeof(int));` é considerado perigoso em C?",
        "code": "",
        "options": [
            "Porque realloc nunca preserva os dados antigos do vetor.",
            "Porque se realloc falhar e retornar NULL, o ponteiro L->dados original é sobrescrito por NULL, causando memory leak do bloco antigo.",
            "Porque realloc retorna um ponteiro na Stack em vez da Heap.",
            "Porque realloc exige que free(L->dados) seja chamado antes da realocação.",
            "Porque realloc não aceita multiplicar nova_cap por sizeof(int)."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: em caso de falha, realloc retorna NULL e mantém o bloco original vivo; sem variável tmp perde-se a referência.",
        "steps": [
            "realloc pode retornar NULL se não houver memória disponível.",
            "Sem ponteiro auxiliar tmp, L->dados vira NULL e o bloco antigo nunca mais pode ser liberado."
        ],
        "optionExplanations": [
            "Incorreta: quando bem-sucedido, realloc copia os bytes antigos até o menor tamanho.",
            "Correta: usar int *tmp = realloc(...) evita sobrescrever L->dados com NULL em falha.",
            "Incorreta: realloc opera sempre na Heap.",
            "Incorreta: chamar free antes tornaria o ponteiro inválido antes de copiar os dados.",
            "Incorreta: realloc espera o tamanho total em bytes, logo nova_cap * sizeof(int) é o correto."
        ],
        "solutionCode": "#include <stdlib.h>\nint expandir(int **v, int nova_cap){ int *tmp = (int*)realloc(*v, nova_cap*sizeof(int)); if(!tmp) return 0; *v=tmp; return 1; }"
    },
    {
        "id": "ed-listas-q6",
        "category": "ed-listas",
        "subtopic": "2.4 Estrutura de Nó",
        "level": "Básico",
        "title": "Declaração correta de struct autorreferenciada",
        "stem": "Por que em C uma struct de nó encadeado deve declarar `struct No *prox;` e NÃO `struct No prox;`?",
        "code": "",
        "options": [
            "Porque struct No prox geraria recursão infinita de tamanho (tamanho indefinido em compilação), enquanto um ponteiro tem tamanho fixo conhecido.",
            "Porque ponteiros são sempre alocados na Stack.",
            "Porque structs em C só podem ter um único campo inteiro.",
            "Porque o operador seta (->) funciona com campos não ponteiros.",
            "Porque struct No prox só compila se for declarado dentro de main()."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: um nó contendo outro nó por valor teria tamanho infinito; o ponteiro para o mesmo tipo tem tamanho fixo (4 ou 8 bytes).",
        "steps": [
            "Para calcular sizeof(struct No), o compilador precisa saber o tamanho de todos os campos.",
            "Um ponteiro struct No * sempre ocupa o tamanho de um endereço de memória da arquitetura."
        ],
        "optionExplanations": [
            "Correta: struct contendo a si própria por valor é impossível em tamanho finito; ponteiros têm tamanho constante.",
            "Incorreta: ponteiros podem existir na Stack, na Heap ou dentro de structs na Heap.",
            "Incorreta: structs podem ter quantos campos e tipos forem necessários.",
            "Incorreta: o operador -> exige ponteiro para struct à esquerda.",
            "Incorreta: o escopo da declaração não permite recursão infinita por valor."
        ],
        "solutionCode": "#include <stdio.h>\ntypedef struct No { int dado; struct No *prox; } No;\nint main(void){ printf(\"sizeof(No)=%zu\\n\", sizeof(No)); return 0; }"
    },
    {
        "id": "ed-listas-q7",
        "category": "ed-listas",
        "subtopic": "2.5 Inserção em Lista Encadeada",
        "level": "Intermediário",
        "title": "Armadilha na ordem de religação de ponteiros",
        "stem": "No trecho abaixo, deseja-se inserir `novo` logo após o nó `ant`. O que acontece ao executar as duas linhas na ordem apresentada?",
        "code": "ant->prox = novo;\nnovo->prox = ant->prox;",
        "options": [
            "O nó novo é inserido corretamente antes de ant.",
            "O nó novo é inserido corretamente após ant e antes do antigo sucessor.",
            "Perde-se o ponteiro para o restante da lista após ant e novo->prox passa a apontar para si mesmo (auto-laço).",
            "Ocorre erro de compilação por atribuição circular.",
            "O nó ant é liberado automaticamente da memória."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: após ant->prox = novo, a segunda linha lê o valor recém-gravado (novo), criando ciclo novo->prox == novo.",
        "steps": [
            "Na 1ª linha, perde-se o endereço do antigo sucessor de ant.",
            "Na 2ª linha, ant->prox já vale novo, logo novo->prox = novo."
        ],
        "optionExplanations": [
            "Incorreta: o trecho tenta ligar após ant, mas corrompe o encadeamento.",
            "Incorreta: a ordem está invertida e gera um ciclo infinito.",
            "Correta: primeiro deve-se fazer novo->prox = ant->prox e só depois ant->prox = novo.",
            "Incorreta: o código compila normalmente sem erro sintático.",
            "Incorreta: C não possui coletor de lixo nem libera nós em atribuições."
        ],
        "solutionCode": "/* Ordem correta:\n   novo->prox = ant->prox;\n   ant->prox = novo; */"
    },
    {
        "id": "ed-listas-q8",
        "category": "ed-listas",
        "subtopic": "2.5 Inserção no Fim com Cauda",
        "level": "Básico",
        "title": "Efeito do ponteiro tail (cauda) na inserção",
        "stem": "Em uma lista simplesmente encadeada com n nós mantendo os ponteiros `head` e `tail`, quais operações passam a ter complexidade de pior caso O(1)?",
        "code": "",
        "options": [
            "Inserção no início, inserção no fim e remoção no fim.",
            "Remoção no fim e inversão da lista.",
            "Acesso ao índice k, inserção no fim e busca por valor.",
            "Inserção no início, inserção no fim e remoção no início.",
            "Apenas a busca binária."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: head garante O(1) no início e tail garante O(1) para inserir no fim, mas remover o último ainda exige achar o penúltimo em O(n).",
        "steps": [
            "Inserir/remover em head: O(1).",
            "Inserir após tail: O(1).",
            "Remover tail em lista simples exige percorrer desde head para achar o penúltimo nó -> O(n)."
        ],
        "optionExplanations": [
            "Incorreta: remover o último nó em lista simplesmente encadeada continua O(n) porque tail não tem ponteiro para trás.",
            "Incorreta: remoção do fim e inversão custam O(n).",
            "Incorreta: acesso ao índice k e busca por valor são O(n).",
            "Correta: inserção no início, inserção no fim e remoção do primeiro nó executam em O(1).",
            "Incorreta: busca binária não é O(1) nem eficiente em lista encadeada comum."
        ],
        "solutionCode": "/* Com head e tail: push_front O(1), pop_front O(1), push_back O(1), pop_back O(n). */"
    },
    {
        "id": "ed-listas-q9",
        "category": "ed-listas",
        "subtopic": "2.5 Passagem de head por referência",
        "level": "Intermediário",
        "title": "Alterando head dentro de uma função em C",
        "stem": "Ao chamar `inserir_inicio(head, 10)` para a função abaixo a partir do `main` com `No *head = NULL;`, o que acontece após o retorno da função?",
        "code": "void inserir_inicio(No *head, int val) {\n    No *novo = malloc(sizeof(No));\n    novo->dado = val;\n    novo->prox = head;\n    head = novo;\n}",
        "options": [
            "head no main passa a apontar para o novo nó com valor 10.",
            "O ponteiro novo é automaticamente liberado ao fim de inserir_inicio.",
            "O compilador recusa passar NULL como argumento para No *.",
            "O novo nó é inserido no fim da lista.",
            "head no main continua sendo NULL e o nó alocado vaza na memória (memory leak)."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: C passa argumentos por valor; modificar a cópia local head não altera o ponteiro head do main.",
        "steps": [
            "head dentro de inserir_inicio é uma cópia local do ponteiro.",
            "Alterar head = novo muda apenas a cópia na Stack da função; o main continua com NULL."
        ],
        "optionExplanations": [
            "Incorreta: para alterar o ponteiro do chamador é preciso retornar No * ou passar No **head (ou Lista *L).",
            "Incorreta: memória alocada com malloc na Heap não é liberada automaticamente no fim da função.",
            "Incorreta: NULL é um argumento perfeitamente válido para ponteiros.",
            "Incorreta: novo->prox = head ligaria no início, se o ponteiro fosse retornado.",
            "Correta: passagem por valor não propaga a reatribuição de head ao chamador, gerando vazamento do nó."
        ],
        "solutionCode": "No *inserir_inicio_ok(No *head, int val){ No *n=malloc(sizeof(No)); n->dado=val; n->prox=head; return n; }"
    },
    {
        "id": "ed-listas-q10",
        "category": "ed-listas",
        "subtopic": "2.6 Remoção e Casos de Borda",
        "level": "Intermediário",
        "title": "Remoção do último nó quando a lista possui único elemento",
        "stem": "Em uma lista simplesmente encadeada com `head` e `tail` contendo exatamente 1 nó (`head == tail != NULL`), o que deve ocorrer ao remover esse único nó?",
        "code": "",
        "options": [
            "Basta chamar free(head); sem alterar tail.",
            "Tanto head quanto tail devem receber NULL após salvar/liberar o nó.",
            "head = NULL; e tail continua apontando para o nó liberado para reaproveitamento.",
            "tail deve receber head->prox antes de free(head) sem alterar head.",
            "Não é permitido remover o último nó restante de uma lista encadeada."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: quando o único nó é removido, a lista fica vazia e tanto head quanto tail devem tornar-se NULL.",
        "steps": [
            "Com 1 nó, atual == head e atual == tail, enquanto ant == NULL.",
            "Atualizando head = NULL e tail = NULL evitam-se ponteiros pendentes (dangling pointers)."
        ],
        "optionExplanations": [
            "Incorreta: tanto head quanto tail ficariam apontando para endereço já liberado.",
            "Correta: lista vazia exige invariante head == NULL && tail == NULL.",
            "Incorreta: manter endereço liberado em tail causa dangling pointer / use-after-free.",
            "Incorreta: head também ficaria com o endereço liberado.",
            "Incorreta: remover o único nó é uma operação padrão que deixa a lista vazia."
        ],
        "solutionCode": "/* Em remover(Lista *L): if(ant==NULL) L->head=atual->prox; if(atual==L->tail) L->tail=ant; free(atual); */"
    },
    {
        "id": "ed-listas-q11",
        "category": "ed-listas",
        "subtopic": "2.6 Remoção e Use-After-Free",
        "level": "Básico",
        "title": "Rastreio de código com erro de Use-After-Free",
        "stem": "Qual falha crítica existe na função `liberar` abaixo?",
        "code": "void liberar(No *head) {\n    No *p = head;\n    while (p != NULL) {\n        free(p);\n        p = p->prox;\n    }\n}",
        "options": [
            "Acessa p->prox depois que p já foi liberado com free(p), configurando Use-After-Free.",
            "Falta testar p == NULL antes do while.",
            "O último nó nunca é liberado.",
            "free(p) libera todos os nós da lista de uma só vez na primeira iteração.",
            "O laço entra em loop infinito garantido mesmo se p for NULL."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: ler p->prox após free(p) é comportamento indefinido (Use-After-Free).",
        "steps": [
            "free(p) invalida o bloco apontado por p.",
            "Deve-se salvar No *prox = p->prox; antes de free(p)."
        ],
        "optionExplanations": [
            "Correta: usar p->prox após free(p) viola as regras de tempo de vida da Heap.",
            "Incorreta: o próprio while (p != NULL) já protege a entrada se head for NULL.",
            "Incorreta: na primeira iteração o 1º nó já causa acesso inválido ao ler p->prox.",
            "Incorreta: free libera somente o bloco apontado pelo ponteiro passado.",
            "Incorreta: se head for NULL, o while nem executa."
        ],
        "solutionCode": "void liberar_ok(No *head){ while(head){ No *seg=head->prox; free(head); head=seg; } }"
    },
    {
        "id": "ed-listas-q12",
        "category": "ed-listas",
        "subtopic": "2.7 Inversão In-Place",
        "level": "Intermediário",
        "title": "Resultado da inversão iterativa in-place",
        "stem": "Qual será a saída impressa após executar a função `misterio` sobre a lista `5 -> 10 -> 15 -> 20 -> NULL`?",
        "code": "No *misterio(No *head) {\n    No *ant = NULL, *atual = head;\n    while (atual != NULL) {\n        No *prox = atual->prox;\n        atual->prox = ant;\n        ant = atual;\n        atual = prox;\n    }\n    return ant;\n}",
        "options": [
            "5 10 15 20",
            "20 5 10 15",
            "20 15 10 5",
            "5 20 15 10",
            "NULL (lista vazia)"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: a função inverte todos os ponteiros prox in-place em O(n) e retorna o antigo último nó (20) como nova cabeça.",
        "steps": [
            "Cada iteração aponta atual->prox para ant.",
            "Ao final, atual é NULL e ant aponta para 20, cuja cadeia segue 20 -> 15 -> 10 -> 5 -> NULL."
        ],
        "optionExplanations": [
            "Incorreta: essa era a ordem original antes da inversão.",
            "Incorreta: todos os nós são invertidos, não apenas rotacionados.",
            "Correta: a inversão in-place reverte exatamente a ordem dos elementos.",
            "Incorreta: o nó 5 passa a ser o último apontando para NULL.",
            "Incorreta: ant termina apontando para o último nó visitado (20), nunca para NULL em lista não vazia."
        ],
        "solutionCode": "/* Inversao in-place: O(n) tempo e O(1) espaco auxiliar. */"
    },
    {
        "id": "ed-listas-q13",
        "category": "ed-listas",
        "subtopic": "2.7 Contagem e Busca",
        "level": "Básico",
        "title": "Percurso recursivo vs. iterativo na busca e contagem",
        "stem": "Sobre implementar a busca ou contagem em uma lista simplesmente encadeada com n nós de forma recursiva versus iterativa, assinale a correta:",
        "code": "",
        "options": [
            "A versão recursiva reduz a complexidade de tempo para O(log n).",
            "A versão iterativa altera permanentemente o ponteiro head do chamador.",
            "A versão recursiva não precisa de caso base para lista vazia.",
            "A versão iterativa usa O(1) de espaço auxiliar na Stack, enquanto a recursiva simples usa O(n) de pilha de chamadas (risco de stack overflow para listas enormes).",
            "Ambas consomem O(n) de memória extra na Heap."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: o tempo é O(n) nas duas, mas a recursão linear empilha n frames na Stack (O(n) espaço).",
        "steps": [
            "Percorrer n nós visita n elementos em ambas: O(n) tempo.",
            "Na recursão não otimizada em cauda, cada nó gera um frame na Stack até atingir NULL."
        ],
        "optionExplanations": [
            "Incorreta: a lista ainda precisa ser percorrida linearmente em O(n).",
            "Incorreta: usar um ponteiro auxiliar p = head preserva head.",
            "Incorreta: o caso base if (head == NULL) return 0; é obrigatório.",
            "Correta: iterativo usa O(1) espaço; recursivo usa O(n) frames na Stack.",
            "Incorreta: nenhuma das duas aloca novos nós na Heap."
        ],
        "solutionCode": "int contar_rec(const No *h){ return h ? 1 + contar_rec(h->prox) : 0; }"
    },
    {
        "id": "ed-listas-q14",
        "category": "ed-listas",
        "subtopic": "2.8 Lista Ordenada Encadeada",
        "level": "Intermediário",
        "title": "Busca em lista encadeada ordenada vs. não ordenada",
        "stem": "Qual é o ganho assintótico de pior caso e o ganho prático de buscar um elemento inexistente em uma lista simplesmente encadeada mantida em ordem crescente?",
        "code": "",
        "options": [
            "O pior caso cai para O(log n) aplicando busca binária diretamente sobre os nós.",
            "A inserção ordenada cai para O(1) em todos os casos.",
            "O pior caso cai para O(1) usando ponteiro tail.",
            "Não há nenhuma diferença nem prática nem teórica em relação à lista desordenada.",
            "O pior caso continua O(n), mas na prática pode-se interromper o laço assim que p->dado > chave (parada antecipada)."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: sem acesso aleatório O(1) ao meio, o pior caso continua O(n), mas há parada antecipada quando p->dado > chave.",
        "steps": [
            "Achar o meio de uma lista encadeada comum leva O(n), impedindo busca binária O(log n).",
            "Contudo, se chave=15 e encontramos 20, já sabemos que 15 não existe à frente."
        ],
        "optionExplanations": [
            "Incorreta: busca binária exige acesso aleatório O(1) ao meio (vetores) ou níveis extras (Skip List).",
            "Incorreta: inserção ordenada em lista encadeada custa O(n) no pior caso.",
            "Incorreta: tail só dá acesso ao último elemento.",
            "Incorreta: a parada antecipada evita percorrer o restante da lista em muitas buscas sem sucesso.",
            "Correta: pior caso O(n), porém com parada antecipada quando o valor atual ultrapassa a chave."
        ],
        "solutionCode": "No *buscar_ord(No *h, int k){ No *p=h; while(p && p->dado<k) p=p->prox; return (p && p->dado==k)?p:NULL; }"
    },
    {
        "id": "ed-listas-q15",
        "category": "ed-listas",
        "subtopic": "2.8 Merge de 2 Listas",
        "level": "Intermediário",
        "title": "Complexidade do Merge de duas listas encadeadas ordenadas",
        "stem": "Dadas duas listas simplesmente encadeadas já ordenadas A (com n nós) e B (com m nós), deseja-se mesclá-las em uma única lista ordenada religando seus próprios nós. Quais as complexidades de tempo e espaço auxiliar (sem contar os nós de entrada)?",
        "code": "",
        "options": [
            "O(n * m) tempo e O(n + m) espaço auxiliar",
            "O(n + m) tempo e O(1) espaço auxiliar",
            "O((n + m) log(n + m)) tempo e O(1) espaço auxiliar",
            "O(max(n, m)) tempo e O(n + m) espaço auxiliar",
            "O(log n + log m) tempo e O(1) espaço auxiliar"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: cada passo do laço avança um nó de A ou B até esgotar uma delas, consumindo O(n+m) tempo e O(1) espaço extra.",
        "steps": [
            "Cada comparação consome pelo menos 1 nó de A ou B, logo ocorrem no máximo n + m iterações.",
            "Religando os nós existentes com apenas um nó dummy local, o espaço adicional é O(1)."
        ],
        "optionExplanations": [
            "Incorreta: não há laços aninhados entre A e B.",
            "Correta: algoritmo de dois ponteiros linear O(n + m) in-place nos nós existentes (O(1) espaço auxiliar).",
            "Incorreta: como A e B já vêm ordenadas, não é necessário reordenar com fator logarítmico.",
            "Incorreta: no pior caso (elementos intercalados), todas as n + m comparações são realizadas.",
            "Incorreta: é necessário visitar os elementos para religar os ponteiros."
        ],
        "solutionCode": "/* Merge iterativo: O(n + m) tempo, O(1) espaco extra usando dummy na Stack. */"
    },
    {
        "id": "ed-listas-q16",
        "category": "ed-listas",
        "subtopic": "2.9 Nó Cabeça / Sentinela",
        "level": "Básico",
        "title": "Função do nó cabeça (dummy node)",
        "stem": "Qual é o principal benefício estrutural de implementar uma lista encadeada com nó cabeça (dummy node) em vez de ponteiro cabeça simples que vale NULL quando vazia?",
        "code": "",
        "options": [
            "Uniformizar inserções e remoções no início com as demais posições, pois mesmo o 1º nó útil passa a ter um antecessor válido (o dummy).",
            "Permitir acesso aleatório O(1) a qualquer elemento por índice.",
            "Reduzir pela metade o tamanho em bytes de todos os nós de dados.",
            "Eliminar a necessidade de chamar free() nos nós removidos.",
            "Converter automaticamente uma lista simples em uma lista ordenada."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: o nó dummy garante que o primeiro elemento lógico sempre tenha um predecessor, simplificando inserção e remoção.",
        "steps": [
            "Sem dummy, remover ou inserir na posição 0 altera o próprio ponteiro head.",
            "Com dummy, altera-se apenas dummy->prox, usando exatamente a mesma lógica de qualquer ant->prox."
        ],
        "optionExplanations": [
            "Correta: elimina casos especiais para lista vazia e modificações no início.",
            "Incorreta: o encadeamento continua sequencial O(n) para acesso por posição.",
            "Incorreta: o dummy ocupa um nó extra (custo O(1) de espaço), não reduz o tamanho dos nós.",
            "Incorreta: todo nó de dado removido ainda deve ser liberado com free().",
            "Incorreta: ordenação depende da regra de inserção, não da presença do dummy."
        ],
        "solutionCode": "/* Lista vazia com dummy: dummy->prox == NULL. */"
    },
    {
        "id": "ed-listas-q17",
        "category": "ed-listas",
        "subtopic": "2.9 Sentinela L.nil (Cormen)",
        "level": "Avançado",
        "title": "Sentinela circular L.nil de Cormen",
        "stem": "Na implementação de lista duplamente encadeada circular com sentinela `L.nil` descrita por Cormen (Cap. 10.2), o que indicam `L.nil.prox` e `L.nil.ant` quando a lista está VAZIA?",
        "code": "",
        "options": [
            "Ambos apontam para NULL.",
            "L.nil.prox aponta para o próprio L.nil e L.nil.ant aponta para NULL.",
            "Ambos apontam para o próprio nó sentinela L.nil.",
            "L.nil.prox aponta para um nó dummy secundário e L.nil.ant para o heap.",
            "A lista não possui nó sentinela quando está vazia."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: na lista circular com sentinela vazia, L.nil.prox == &L.nil e L.nil.ant == &L.nil.",
        "steps": [
            "Na convenção de Cormen, L.nil substitui qualquer ponteiro NULL.",
            "Quando não há nós de dados, a cabeça e a cauda coincidem com o próprio sentinela."
        ],
        "optionExplanations": [
            "Incorreta: o objetivo de L.nil é justamente eliminar ponteiros NULL na lista.",
            "Incorreta: ambos os ponteiros do sentinela fecham o ciclo nele mesmo.",
            "Correta: L.nil.prox == L.nil.ant == &L.nil representa lista vazia.",
            "Incorreta: existe apenas um nó sentinela por lista.",
            "Incorreta: L.nil existe antes mesmo de qualquer inserção."
        ],
        "solutionCode": "/* Vazia em Cormen: nil->prox = nil; nil->ant = nil; */"
    },
    {
        "id": "ed-listas-q18",
        "category": "ed-listas",
        "subtopic": "2.10 Lista Duplamente Encadeada",
        "level": "Básico",
        "title": "Invariantes em Lista Duplamente Encadeada",
        "stem": "Em uma lista duplamente encadeada não circular com 3 nós (`A <-> B <-> C`), qual conjunto de igualdades é verdadeiro?",
        "code": "",
        "options": [
            "A->ant == C  e  C->prox == A",
            "B->ant == NULL  e  B->prox == NULL",
            "A->prox == NULL  e  C->ant == NULL",
            "B->ant->prox == B  e  B->prox->ant == B  e  A->ant == NULL",
            "A->prox->prox == A"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: na lista duplamente encadeada não circular, as ligações internas são simétricas e os extremos apontam para NULL.",
        "steps": [
            "A é head (A->ant == NULL) e C é tail (C->prox == NULL).",
            "Para o nó interno B, ir para trás e voltar (B->ant->prox) ou ir para frente e voltar (B->prox->ant) leva ao próprio B."
        ],
        "optionExplanations": [
            "Incorreta: A->ant == C e C->prox == A valem apenas na lista circular.",
            "Incorreta: B está ligado a A e C, não a NULL.",
            "Incorreta: inverte os ponteiros dos extremos.",
            "Correta: simetria entre ant e prox no nó B e extremidade inicial NULL em A.",
            "Incorreta: A->prox->prox leva a C, nunca de volta a A."
        ],
        "solutionCode": "/* Invariante de consistencia: p->prox->ant == p e p->ant->prox == p */"
    },
    {
        "id": "ed-listas-q19",
        "category": "ed-listas",
        "subtopic": "2.11 Inserção e Remoção O(1) Dupla",
        "level": "Intermediário",
        "title": "Remoção em O(1) dado o ponteiro do nó",
        "stem": "Você recebe diretamente o ponteiro `NoD *alvo` para um nó interno válido de uma lista duplamente encadeada (isto é, `alvo->ant != NULL` e `alvo->prox != NULL`). Quais instruções desconectam `alvo` corretamente antes de `free(alvo)`?",
        "code": "",
        "options": [
            "alvo->ant = alvo->prox; alvo->prox = alvo->ant;",
            "L->head = alvo->prox; L->tail = alvo->ant;",
            "alvo->ant->ant = alvo->prox; alvo->prox->prox = alvo->ant;",
            "free(alvo); alvo->ant->prox = alvo->prox;",
            "alvo->ant->prox = alvo->prox; alvo->prox->ant = alvo->ant;"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: o sucessor do antecessor passa a ser o sucessor de alvo, e o antecessor do sucessor passa a ser o antecessor de alvo.",
        "steps": [
            "alvo->ant->prox = alvo->prox pula alvo no sentido direto.",
            "alvo->prox->ant = alvo->ant pula alvo no sentido reverso."
        ],
        "optionExplanations": [
            "Incorreta: altera apenas os ponteiros dentro do próprio nó alvo que será destruído, deixando os vizinhos ligados a ele.",
            "Incorreta: destrói o acesso ao restante da lista movendo head e tail indevidamente.",
            "Incorreta: corrompe os ponteiros ant do antecessor e prox do sucessor.",
            "Incorreta: executa free(alvo) antes de ler alvo->ant e alvo->prox (Use-After-Free).",
            "Correta: atualiza os ponteiros dos dois nós vizinhos em O(1) antes de chamar free(alvo)."
        ],
        "solutionCode": "void desconectar_interno(NoD *alvo){ alvo->ant->prox = alvo->prox; alvo->prox->ant = alvo->ant; free(alvo); }"
    },
    {
        "id": "ed-listas-q20",
        "category": "ed-listas",
        "subtopic": "2.11 Inserção Antes de Nó na Dupla",
        "level": "Avançado",
        "title": "Inserção de novo nó antes de p em lista dupla",
        "stem": "Considere inserir `novo` imediatamente ANTES de um nó `p` (onde `p != head` e `p != NULL`) em uma lista duplamente encadeada. Qual sequência de 4 atribuições preserva todas as ligações?",
        "code": "",
        "options": [
            "p->ant = novo; novo->prox = p; novo->ant = p->ant; p->ant->prox = novo;",
            "novo->prox = p; novo->ant = p->ant; p->ant->prox = novo; p->ant = novo;",
            "p->ant->prox = novo; p->ant = novo; novo->ant = p->ant; novo->prox = p;",
            "novo->ant = p; novo->prox = p->prox; p->prox->ant = novo; p->prox = novo;",
            "novo->prox = p->ant; novo->ant = p; p->ant = novo; p->prox = novo;"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: leia e salve p->ant em novo->ant e p->ant->prox = novo ANTES de sobrescrever p->ant = novo.",
        "steps": [
            "Se sobrescrevermos p->ant = novo cedo demais, perdemos o endereço do antigo antecessor.",
            "Na opção B, p->ant só é atualizado na 4ª instrução."
        ],
        "optionExplanations": [
            "Incorreta: altera p->ant = novo na 1ª linha, fazendo novo->ant = novo (auto-ciclo) na 3ª linha.",
            "Correta: configura novo->prox e novo->ant, atualiza o antigo antecessor e só então atualiza p->ant.",
            "Incorreta: sobrescreve p->ant na 2ª linha antes de copiar para novo->ant.",
            "Incorreta: insere DEPOIS de p, não antes de p.",
            "Incorreta: mistura direções e cria ciclo em p."
        ],
        "solutionCode": "/* Antes de p (p != head): novo->prox=p; novo->ant=p->ant; p->ant->prox=novo; p->ant=novo; */"
    },
    {
        "id": "ed-listas-q21",
        "category": "ed-listas",
        "subtopic": "2.12 Lista Circular",
        "level": "Básico",
        "title": "Por que manter tail em lista circular simples",
        "stem": "Em uma lista simplesmente encadeada circular, qual vantagem prática de armazenar o ponteiro `tail` (último nó) em vez de apenas `head` (primeiro nó)?",
        "code": "",
        "options": [
            "Torna possível acessar o início (tail->prox) e inserir tanto no início quanto no fim em O(1), mantendo apenas um ponteiro.",
            "Permite percorrer a lista de trás para frente em O(1) por salto.",
            "Elimina a necessidade de armazenar o ponteiro prox em cada nó.",
            "Reduz a complexidade de remoção do último nó para O(1).",
            "Impede que a lista entre em loop infinito caso o usuário use while (p != NULL)."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: com tail, o último nó está à mão e tail->prox dá acesso imediato à cabeça em O(1).",
        "steps": [
            "Inserir no início: novo->prox = tail->prox; tail->prox = novo; (O(1)).",
            "Inserir no fim: faz o mesmo e depois tail = novo; (O(1))."
        ],
        "optionExplanations": [
            "Correta: com um único ponteiro tail acessam-se ambas as extremidades em O(1).",
            "Incorreta: lista circular simples continua tendo apenas prox; andar para trás exigiria percorrer n-1 nós.",
            "Incorreta: o campo prox é indispensável para formar o anel.",
            "Incorreta: remover tail ainda exige achar o penúltimo nó em O(n).",
            "Incorreta: while (p != NULL) ainda seria infinito pois nenhum nó aponta para NULL."
        ],
        "solutionCode": "/* Inserir no fim via tail: novo->prox=tail->prox; tail->prox=novo; tail=novo; */"
    },
    {
        "id": "ed-listas-q22",
        "category": "ed-listas",
        "subtopic": "2.12 Problema de Josephus",
        "level": "Intermediário",
        "title": "Rastreio do Problema de Josephus",
        "stem": "Em uma roda circular numerada de 1 a 5 (1 -> 2 -> 3 -> 4 -> 5 -> 1), iniciamos a contagem no 1 e eliminamos sempre o 2º elemento a partir do atual (passo m = 2: o primeiro eliminado é 2). Qual elemento sobrevive ao final?",
        "code": "",
        "options": [
            "1",
            "2",
            "3",
            "4",
            "5"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: para n = 5 e passo m = 2, a sequência de eliminações é 2, 4, 1, 5, restando o nó 3.",
        "steps": [
            "Roda inicial [1,2,3,4,5]: elimina 2 -> próximo é 3.",
            "Roda [1,3,4,5]: de 3 conta 2 -> elimina 4 -> próximo é 5.",
            "Roda [1,3,5]: de 5 conta 2 -> elimina 1 -> próximo é 3.",
            "Roda [3,5]: de 3 conta 2 -> elimina 5 -> sobrevive 3."
        ],
        "optionExplanations": [
            "Incorreta: 1 é eliminado na 3ª rodada.",
            "Incorreta: 2 é o primeiro a ser eliminado.",
            "Correta: pela simulação (ou fórmula J(5)=2*(5-4)+1=3), o sobrevivente é 3.",
            "Incorreta: 4 é eliminado na 2ª rodada.",
            "Incorreta: 5 é eliminado na 4ª rodada."
        ],
        "solutionCode": "/* J(n, 2) = 2*(n - 2^floor(log2(n))) + 1 -> J(5,2) = 2*(5-4)+1 = 3. */"
    },
    {
        "id": "ed-listas-q23",
        "category": "ed-listas",
        "subtopic": "2.13 Listas Genéricas void *",
        "level": "Intermediário",
        "title": "Desreferenciação correta de payload void *",
        "stem": "Em uma lista genérica com nó `typedef struct No { void *dado; struct No *prox; } No;`, onde `dado` aponta para uma `struct Produto { int id; double preco; }`, como imprimir o campo `preco` a partir de `No *p`?",
        "code": "",
        "options": [
            "printf(\"%.2f\", p->dado->preco);",
            "printf(\"%.2f\", (Produto)p->dado.preco);",
            "printf(\"%.2f\", *(p->dado).preco);",
            "printf(\"%.2f\", ((Produto *)p->dado)->preco);",
            "printf(\"%.2f\", (*p)->dado->preco);"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: um ponteiro void * exige cast explícito para (Produto *) antes de acessar o campo via seta (->).",
        "steps": [
            "p->dado tem tipo void *.",
            "Convertendo para (Produto *)p->dado, o operador -> acessa o campo preco."
        ],
        "optionExplanations": [
            "Incorreta: não é possível aplicar -> diretamente em void * porque void é tipo incompleto.",
            "Incorreta: não se converte ponteiro diretamente para struct por valor.",
            "Incorreta: o operador ponto tem precedência sobre *, além de tentar desreferenciar void *.",
            "Correta: faz o cast de void * para Produto * e usa ->preco.",
            "Incorreta: p já é No *, então *p é uma struct, não aceitando ->."
        ],
        "solutionCode": "typedef struct { int id; double preco; } Produto;\nvoid show(const void *d){ printf(\"%.2f\\n\", ((const Produto *)d)->preco); }"
    },
    {
        "id": "ed-listas-q24",
        "category": "ed-listas",
        "subtopic": "2.13 Callbacks em C",
        "level": "Avançado",
        "title": "Assinatura de callback comparador para busca genérica",
        "stem": "Observe a função `buscar_gen` abaixo. Qual declaração de função usuária pode ser passada como terceiro argumento `cmp` sem incompatibilidade de tipo?",
        "code": "NoGen *buscar_gen(NoGen *h, const void *k,\n                  int (*cmp)(const void *, const void *));",
        "options": [
            "void cmp_id(void *a, void *b);",
            "double cmp_id(const void *a);",
            "int *cmp_id(const void *a, const void *b);",
            "int cmp_id(int a, int b);",
            "int cmp_id(const void *a, const void *b);"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: o ponteiro de função int (*cmp)(const void *, const void *) exige retorno int e dois parâmetros const void *.",
        "steps": [
            "O contrato de ponteiro de função em C exige compatibilidade exata de tipo de retorno e parâmetros.",
            "Retorno int, dois parâmetros const void * coincidem exatamente com int (*cmp)(const void *, const void *)."
        ],
        "optionExplanations": [
            "Incorreta: retorna void em vez de int e omite const.",
            "Incorreta: retorna double e recebe apenas um parâmetro.",
            "Incorreta: retorna int * em vez de int.",
            "Incorreta: espera dois ints por valor em vez de dois ponteiros const void *.",
            "Correta: assinatura exatamente compatível com o callback especificado."
        ],
        "solutionCode": "int cmp_id(const void *a, const void *b){ return *(const int*)a - *(const int*)b; }"
    },
    {
        "id": "ed-listas-q25",
        "category": "ed-listas",
        "subtopic": "2.14 Skip Lists",
        "level": "Intermediário",
        "title": "Complexidade esperada de busca em Skip List",
        "stem": "Qual é o principal motivo de utilizar uma Skip List em vez de uma lista simplesmente encadeada ordenada tradicional?",
        "code": "",
        "options": [
            "Reduzir o uso de ponteiros para zero em cada nó.",
            "Alcançar busca, inserção e remoção em tempo esperado O(log n) usando múltiplos níveis de ponteiros expressos sorteados probabilisticamente.",
            "Garantir tempo O(1) determinístico no pior caso para qualquer busca.",
            "Eliminar a necessidade de manter os elementos ordenados por chave.",
            "Substituir a memória Heap pela Stack."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: os atalhos multinível permitem descartar grandes porções da lista, resultando em O(log n) esperado.",
        "steps": [
            "Cada nível superior reduz aproximadamente pela metade a distância percorrida.",
            "Isso produz altura média O(log n) e busca esperada O(log n), sem rotações de árvore."
        ],
        "optionExplanations": [
            "Incorreta: uma Skip List usa MAIS ponteiros por nó (em média 2, no caso p=1/2) do que uma lista simples.",
            "Correta: é exatamente a definição e a vantagem assintótica da Skip List.",
            "Incorreta: a busca esperada é O(log n), não O(1) no pior caso.",
            "Incorreta: a Skip List depende de os nós estarem ordenados por chave.",
            "Incorreta: nós de Skip List são alocados dinamicamente na Heap."
        ],
        "solutionCode": "/* Skip List: tempo esperado O(log n) para busca, insercao e remocao. */"
    },
    {
        "id": "ed-listas-q26",
        "category": "ed-listas",
        "subtopic": "2.14 Listas Auto-Organizáveis",
        "level": "Básico",
        "title": "Heurísticas Move-to-Front vs. Transpose",
        "stem": "Considere a lista não ordenada `[10, 20, 30, 40]`. Após uma busca pelo elemento `40`, qual será a nova ordem da lista usando respectivamente as heurísticas Move-to-Front (MTF) e Transpose?",
        "code": "",
        "options": [
            "MTF: [40, 10, 20, 30]  |  Transpose: [10, 20, 40, 30]",
            "MTF: [10, 20, 40, 30]  |  Transpose: [40, 10, 20, 30]",
            "MTF: [40, 20, 30, 10]  |  Transpose: [40, 10, 20, 30]",
            "MTF: [40, 10, 20, 30]  |  Transpose: [10, 40, 20, 30]",
            "MTF: [10, 20, 30, 40]  |  Transpose: [10, 20, 30, 40]"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: MTF move o elemento encontrado diretamente para o início; Transpose troca apenas com o seu antecessor imediato.",
        "steps": [
            "Com MTF, 40 sai do fim e vai para a cabeça -> [40, 10, 20, 30].",
            "Com Transpose, 40 troca de lugar somente com 30 -> [10, 20, 40, 30]."
        ],
        "optionExplanations": [
            "Correta: aplica exatamente a regra de cada heurística auto-organizável.",
            "Incorreta: inverte os resultados de MTF e Transpose.",
            "Incorreta: MTF não troca 40 com 10 no fim; ela desloca 40 para a frente preservando 10, 20, 30.",
            "Incorreta: Transpose avança apenas 1 posição por busca, não 2.",
            "Incorreta: ambas as heurísticas modificam a ordem ao encontrar um elemento fora do início."
        ],
        "solutionCode": "/* MTF sobe para head; Transpose troca apenas com o predecessor. */"
    },
    {
        "id": "ed-listas-q27",
        "category": "ed-listas",
        "subtopic": "2.15 Matrizes Esparsas",
        "level": "Intermediário",
        "title": "Consumo de memória de Matriz Esparsa com listas",
        "stem": "Uma matriz 10.000 x 10.000 possui apenas k = 2.000 elementos não nulos. Comparando a matriz densa tradicional `int M[10000][10000]` (int = 4B) com uma representação esparsa por lista de linhas em 64 bits (cabeça = 8B, nó = 16B), qual conclusão é verdadeira?",
        "code": "",
        "options": [
            "A matriz densa consome menos memória porque não armazena ponteiros.",
            "Ambas consomem exatamente a mesma quantidade de RAM.",
            "A matriz densa consome cerca de 400 MB, enquanto a representação esparsa consome ~112 KB (80 KB de cabeças + 32 KB de nós), economizando mais de 99,9% de RAM.",
            "A matriz esparsa consome O(L * C) bytes independentemente de k.",
            "A matriz esparsa não consegue responder ao valor de posições zeradas."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: 10^8 * 4B = 400 MB na matriz densa, contra 10.000*8B + 2.000*16B = 112.000 bytes na esparsa.",
        "steps": [
            "Densa: 10.000 * 10.000 * 4 bytes = 400.000.000 bytes (~381 MiB / 400 MB).",
            "Esparsa: 10.000 * 8 bytes (cabeças) + 2.000 * 16 bytes (nós) = 112.000 bytes (~109 KiB)."
        ],
        "optionExplanations": [
            "Incorreta: a matriz densa aloca 100 milhões de inteiros, sendo 99.998.000 zeros inúteis.",
            "Incorreta: há diferença de mais de três ordens de grandeza.",
            "Correta: reproduz exatamente o cálculo de espaço O(L*C) versus O(L+k).",
            "Incorreta: o espaço da lista esparsa por linhas é O(L + k).",
            "Incorreta: qualquer posição ausente na lista retorna 0 por definição."
        ],
        "solutionCode": "/* Espaco esparsa por linhas = L * sizeof(NoEsp*) + k * sizeof(NoEsp). */"
    },
    {
        "id": "ed-listas-q28",
        "category": "ed-listas",
        "subtopic": "2.16 Trade-offs Cache e Memória",
        "level": "Avançado",
        "title": "Por que percorrer um vetor pode superar uma lista em CPU moderna",
        "stem": "Embora percorrer um vetor e uma lista simplesmente encadeada de n elementos tenham a mesma complexidade assintótica O(n), por que a varredura sequencial de um vetor costuma ser significativamente mais rápida em processadores modernos?",
        "code": "",
        "options": [
            "Porque vetores executam em O(1) durante a varredura de n elementos.",
            "Porque laços for sobre vetores não utilizam registradores da CPU.",
            "Porque ponteiros de listas encadeadas são processados exclusivamente em disco rígido.",
            "Porque os elementos do vetor são contíguos na RAM, maximizando hits na cache L1/L2 (localidade espacial) e ativando hardware prefetching, enquanto nós de lista dispersos causam cache misses.",
            "Porque listas encadeadas não cabem na memória RAM."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: localidade espacial em cache lines contíguas reduz drasticamente acessos à RAM principal frente à perseguição de ponteiros.",
        "steps": [
            "A CPU traz blocos contíguos (ex.: 64 bytes) da RAM para a cache L1 de cada vez.",
            "Um vetor aproveita todos os elementos vizinhos na mesma linha de cache; nós dispersos da lista exigem esperar cada endereço ser resolvido (pointer chasing)."
        ],
        "optionExplanations": [
            "Incorreta: varrer n elementos continua sendo Θ(n) em ambos os casos.",
            "Incorreta: todos os laços usam registradores da CPU.",
            "Incorreta: listas dinâmicas residem na Heap (memória RAM).",
            "Correta: explica o impacto físico de cache hits/misses e prefetching em arquiteturas reais.",
            "Incorreta: listas cabem na RAM; o problema é a não contiguidade dos nós."
        ],
        "solutionCode": "/* Localidade espacial: acesso sequencial em vetor reduz cache misses. */"
    },
    {
        "id": "ed-listas-q29",
        "category": "ed-listas",
        "subtopic": "2.16 Trade-offs Vetor vs. Lista",
        "level": "Avançado",
        "title": "Estabilidade de ponteiros/iteradores durante inserções",
        "stem": "Você precisa armazenar registros grandes em memória e manter ponteiros externos apontando diretamente para certos registros já inseridos, enquanto novos registros são inseridos no início com alta frequência. Qual estrutura preserva esses ponteiros válidos sem precisar atualizar referências externas?",
        "code": "",
        "options": [
            "Vetor sequencial dinâmico com realloc, pois realloc sempre mantém o mesmo endereço base.",
            "Vetor sequencial estático com deslocamentos à direita.",
            "Nenhuma estrutura em C mantém endereços estáveis na Heap.",
            "Qualquer vetor, porque índices nunca mudam quando inserimos na posição 0.",
            "Lista encadeada (simples ou dupla), pois nós já alocados permanecem em seus endereços fixos na Heap durante inserções em outros nós."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: em listas encadeadas, inserir ou remover outros nós não move os nós existentes na Heap; no vetor, shifts e realloc invalidam endereços.",
        "steps": [
            "Em vetores, inserir na posição 0 desloca dados e realloc pode mover todo o bloco para outro endereço.",
            "Em listas encadeadas, cada nó tem seu bloco próprio na Heap e seu endereço nunca muda até o free() daquele nó."
        ],
        "optionExplanations": [
            "Incorreta: realloc frequentemente move o bloco para outra região da RAM, invalidando ponteiros antigos.",
            "Incorreta: deslocar elementos no vetor move o registro para outro índice/endereço.",
            "Incorreta: blocos individuais de malloc permanecem imóveis até serem liberados com free.",
            "Incorreta: inserir na posição 0 incrementa em +1 o índice de todos os elementos seguintes.",
            "Correta: estabilidade de referência (pointer stability) é um dos trunfos clássicos de listas encadeadas."
        ],
        "solutionCode": "/* Lista encadeada garante estabilidade de ponteiro para nos nao removidos. */"
    },
    {
        "id": "ed-listas-q30",
        "category": "ed-listas",
        "subtopic": "2.10 / 2.16 Escolha de Estrutura",
        "level": "Intermediário",
        "title": "Escolha da estrutura ideal para Cache LRU",
        "stem": "Em um sistema de Cache LRU (Least Recently Used), ao acessar um item via ponteiro obtido em uma Tabela Hash, é necessário movê-lo para o início e ocasionalmente remover o item mais antigo do final, tudo em O(1). Qual variação de lista atende exatamente a esses requisitos?",
        "code": "",
        "options": [
            "Lista sequencial estática.",
            "Lista duplamente encadeada com head e tail (ou com sentinela circular).",
            "Lista simplesmente encadeada com head e tail.",
            "Lista simplesmente encadeada sem tail.",
            "Matriz esparsa ordenada por colunas."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: apenas a lista duplamente encadeada com acesso às duas pontas permite desconectar um nó arbitrário e remover a cauda em O(1).",
        "steps": [
            "Desconectar um nó intermediário a partir do seu próprio ponteiro exige p->ant -> lista dupla.",
            "Remover o item menos recentemente usado no fim exige tail em O(1) -> dupla com head e tail."
        ],
        "optionExplanations": [
            "Incorreta: mover para o início em vetor custa O(n) por deslocamentos.",
            "Correta: lista duplamente encadeada oferece O(1) para promover nó conhecido e remover a cauda.",
            "Incorreta: mesmo com tail, remover a própria cauda ou nó intermediário em lista simples exige O(n) para achar o antecessor.",
            "Incorreta: desconectar um nó do meio ou remover do fim em lista simples custa O(n).",
            "Incorreta: matriz esparsa não é estrutura adequada para política LRU em O(1)."
        ],
        "solutionCode": "/* Cache LRU = Tabela Hash + Lista Duplamente Encadeada (O(1) get e put). */"
    }
]


CE_ED_LISTAS = [
    {
        "id": "ed-listas-ce1",
        "category": "ed-listas",
        "subtopic": "2.2 Lista Sequencial",
        "statement": "Em uma lista sequencial implementada por arranjo estático de tamanho máximo MAX, tanto a inserção na primeira posição quanto a inserção na última posição (quando há espaço livre) possuem complexidade O(n) no pior caso.",
        "answer": False,
        "steps": [
            "Inserir na posição 0 exige deslocar todos os n elementos para a direita, custando O(n).",
            "Inserir ao final (posição n, com n < MAX) grava diretamente em L->itens[n] e incrementa n, custando O(1)."
        ],
        "keyPoint": "Em vetor contíguo: início é O(n) por deslocamento; fim (com espaço) é O(1)."
    },
    {
        "id": "ed-listas-ce2",
        "category": "ed-listas",
        "subtopic": "2.3 Redimensionamento Amortizado",
        "statement": "Ao dobrar a capacidade de uma lista sequencial dinâmica sempre que ela atinge lotação máxima, embora uma realocação isolada custe O(n), a sequência de n inserções ao final resulta em custo amortizado O(1) por inserção.",
        "answer": True,
        "steps": [
            "Os redimensionamentos ocorrem apenas nos tamanhos 1, 2, 4, 8, ..., 2^k, cuja soma de cópias é menor que 2n.",
            "Dividindo o custo total O(n) pelas n inserções, obtém-se custo médio amortizado O(1)."
        ],
        "keyPoint": "Crescimento exponencial (fator 2x) -> O(1) amortizado; crescimento aditivo (+k) -> O(n) amortizado."
    },
    {
        "id": "ed-listas-ce3",
        "category": "ed-listas",
        "subtopic": "2.4 / 2.5 Lista Encadeada Simples",
        "statement": "Manter um ponteiro para o último nó (tail) em uma lista simplesmente encadeada reduz tanto a inserção no fim quanto a remoção do último nó para complexidade O(1).",
        "answer": False,
        "steps": [
            "A inserção no fim realmente cai para O(1) via tail->prox = novo; tail = novo;.",
            "Porém, a remoção do último nó em lista simplesmente encadeada ainda exige achar o penúltimo nó desde head, mantendo complexidade O(n)."
        ],
        "keyPoint": "Em lista simples com tail: push_back é O(1), mas pop_back ainda é O(n)."
    },
    {
        "id": "ed-listas-ce4",
        "category": "ed-listas",
        "subtopic": "2.6 Casos de Borda e Free",
        "statement": "Durante a liberação completa de uma lista simplesmente encadeada, é obrigatório guardar o endereço do próximo nó (prox = p->prox) antes de executar free(p), evitando comportamento indefinido por Use-After-Free.",
        "answer": True,
        "steps": [
            "Após free(p), o bloco de memória retorna ao gerenciador da Heap e ler p->prox é inválido.",
            "Armazenar No *prox = p->prox antes do free garante avanço seguro até NULL."
        ],
        "keyPoint": "Sempre salve p->prox em variável temporária antes de chamar free(p)."
    },
    {
        "id": "ed-listas-ce5",
        "category": "ed-listas",
        "subtopic": "2.7 Inversão In-Place",
        "statement": "Não é possível inverter uma lista simplesmente encadeada de n nós sem alocar O(n) de memória adicional para copiar os elementos ou empilhar ponteiros.",
        "answer": False,
        "steps": [
            "A inversão iterativa utiliza apenas três ponteiros locais na Stack (ant, atual e prox).",
            "Ela redireciona atual->prox = ant em cada nó, executando em O(n) tempo e O(1) espaço extra."
        ],
        "keyPoint": "Inversão iterativa de lista encadeada é in-place: O(n) tempo e O(1) espaço."
    },
    {
        "id": "ed-listas-ce6",
        "category": "ed-listas",
        "subtopic": "2.8 Merge Ordenado",
        "statement": "A mesclagem (merge) de duas listas simplesmente encadeadas já ordenadas de tamanhos n e m pode ser feita em O(n + m) apenas religando os nós existentes, sem necessidade de alocar novos nós de dados.",
        "answer": True,
        "steps": [
            "Comparando as cabeças atuais das duas listas, anexamos o menor nó à cauda da lista resultante.",
            "Ao esgotar uma lista, ligamos o restante da outra diretamente em O(1)."
        ],
        "keyPoint": "Merge de duas listas encadeadas ordenadas: O(n + m) tempo e O(1) espaço extra."
    },
    {
        "id": "ed-listas-ce7",
        "category": "ed-listas",
        "subtopic": "2.9 Nó Cabeça / Sentinela",
        "statement": "Ao utilizar um nó cabeça (dummy node), a lista lógica é considerada vazia quando dummy->prox == NULL, mesmo que o ponteiro para o próprio nó cabeça não seja NULL.",
        "answer": True,
        "steps": [
            "O nó dummy permanece sempre alocado como âncora fixa da estrutura.",
            "Os elementos reais começam em dummy->prox; portanto, dummy->prox == NULL significa zero elementos úteis."
        ],
        "keyPoint": "Com nó cabeça, lista vazia equivale a dummy->prox == NULL."
    },
    {
        "id": "ed-listas-ce8",
        "category": "ed-listas",
        "subtopic": "2.11 Lista Duplamente Encadeada",
        "statement": "Em uma lista duplamente encadeada, dado diretamente um ponteiro para um nó qualquer válido da lista, é possível removê-lo em tempo O(1) sem percorrer a lista desde a cabeça.",
        "answer": True,
        "steps": [
            "O próprio nó já armazena alvo->ant e alvo->prox.",
            "Basta religar alvo->ant->prox (ou head) e alvo->prox->ant (ou tail) em número constante de passos."
        ],
        "keyPoint": "Acesso ao nó por ponteiro em lista dupla garante remoção O(1)."
    },
    {
        "id": "ed-listas-ce9",
        "category": "ed-listas",
        "subtopic": "2.12 Lista Circular",
        "statement": "Em uma lista circular simplesmente encadeada não vazia, o critério de parada padrão para um laço que percorre todos os nós exatamente uma vez é testar while (p != NULL).",
        "answer": False,
        "steps": [
            "Em uma lista circular, o último nó aponta de volta para o primeiro, logo nenhum nó aponta para NULL.",
            "Usar while (p != NULL) geraria loop infinito; deve-se comparar com o nó de partida (ex.: do ... while (p != inicio))."
        ],
        "keyPoint": "Em listas circulares, a parada compara ponteiros contra o nó inicial (ou sentinela), nunca contra NULL."
    },
    {
        "id": "ed-listas-ce10",
        "category": "ed-listas",
        "subtopic": "2.16 Trade-offs",
        "statement": "Em arquiteturas de 64 bits (onde um ponteiro ocupa 8 bytes), uma lista simplesmente encadeada armazenando valores int de 4 bytes apresenta sobrecarga de memória por elemento nula em comparação a um vetor contíguo.",
        "answer": False,
        "steps": [
            "Um vetor de ints gasta 4 bytes por elemento sem nenhum ponteiro auxiliar.",
            "Um nó { int dado; No *prox; } em 64 bits ocupa tipicamente 16 bytes (4B int + 4B padding + 8B ponteiro), quadruplicando a memória por dado."
        ],
        "keyPoint": "Listas encadeadas têm sobrecarga significativa de ponteiros (e padding) para tipos pequenos."
    }
]


CLASSICAL_ED_LISTAS = [
    {
        "id": "ed-listas-cl1",
        "module": "ed-listas",
        "source": "Clássico de Algoritmos (Floyd's Tortoise and Hare) — Cormen / Entrevistas",
        "title": "Detecção e localização do início de ciclo em lista encadeada (O(n) tempo, O(1) espaço)",
        "problem": (
            "Dada a cabeça `head` de uma lista simplesmente encadeada, determine se existe um ciclo (algum nó cujo ponteiro `prox` aponta para um nó anterior, causando loop infinito) "
            "e, caso exista, retorne o ponteiro exato para o nó onde o ciclo começa — utilizando apenas O(1) de memória adicional (sem tabela hash nem modificação dos nós)."
        ),
        "idea": (
            "Use dois ponteiros partindo de `head`: `lento` (avança 1 nó por passo) e `rapido` (avança 2 nós por passo). "
            "Se `rapido` ou `rapido->prox` chegar a `NULL`, não há ciclo. Se houver ciclo, a velocidade relativa de 1 nó/passo garante que `lento` e `rapido` se encontrarão dentro do ciclo. "
            "Na segunda fase, reposicione `lento = head` e mantenha `rapido` no ponto de encontro, avançando ambos 1 nó por passo: pela aritmética modular das distâncias (L passos antes do ciclo + k dentro do ciclo), eles se reencontrarão exatamente no nó inicial do ciclo."
        ),
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int dado;
    struct No *prox;
} No;

No *detectar_inicio_ciclo(No *head) {
    No *lento = head;
    No *rapido = head;
    int tem_ciclo = 0;

    while (rapido != NULL && rapido->prox != NULL) {
        lento = lento->prox;
        rapido = rapido->prox->prox;
        if (lento == rapido) {
            tem_ciclo = 1;
            break;
        }
    }
    if (!tem_ciclo) return NULL;

    lento = head;
    while (lento != rapido) {
        lento = lento->prox;
        rapido = rapido->prox;
    }
    return lento;
}

int main(void) {
    No *n1 = (No *) malloc(sizeof(No));
    No *n2 = (No *) malloc(sizeof(No));
    No *n3 = (No *) malloc(sizeof(No));
    No *n4 = (No *) malloc(sizeof(No));
    n1->dado = 10; n1->prox = n2;
    n2->dado = 20; n2->prox = n3;
    n3->dado = 30; n3->prox = n4;
    n4->dado = 40; n4->prox = n2; /* ciclo volta para n2 (20) */

    No *inicio = detectar_inicio_ciclo(n1);
    if (inicio != NULL) {
        printf("Ciclo inicia no no de valor %d\\n", inicio->dado);
    }
    n4->prox = NULL; /* quebra ciclo antes de liberar */
    free(n1); free(n2); free(n3); free(n4);
    return 0;
}""",
        "trace": (
            "Lista: 10(n1) -> 20(n2) -> 30(n3) -> 40(n4) -> volta para 20(n2).\n"
            "• Fase 1 (Detecção): início lento=n1, rapido=n1.\n"
            "  - Passo 1: lento=n2, rapido=n3.\n"
            "  - Passo 2: lento=n3, rapido=n2 (n3->n4->n2).\n"
            "  - Passo 3: lento=n4, rapido=n4 (n2->n3->n4). Encontro em n4! tem_ciclo=1.\n"
            "• Fase 2 (Início do ciclo): lento volta para n1, rapido permanece em n4.\n"
            "  - Passo 1 (1 salto cada): lento=n2, rapido=n2 (n4->n2). Ambos apontam para n2 (valor 20)!"
        )
    },
    {
        "id": "ed-listas-cl2",
        "module": "ed-listas",
        "source": "Drozdek 4ª ed. Cap. 3 (3.3, pp. 112-114) — Problema Clássico de Lista Circular",
        "title": "Problema de Josephus com Lista Circular Simplesmente Encadeada",
        "problem": (
            "N pessoas numeradas de 1 a N estão sentadas em círculo. Começando da pessoa 1, conta-se de 1 até M em sentido horário e elimina-se a M-ésima pessoa da roda, "
            "recomeçando a contagem na pessoa seguinte à eliminada. Implemente em C uma simulação exata com Lista Circular Simplesmente Encadeada que imprima a ordem de eliminação e o sobrevivente final."
        ),
        "idea": (
            "Construa uma lista circular com N nós (1..N) mantendo o ponteiro `ant` na cauda (nó N) e `atual` no nó 1 (`ant->prox`). "
            "Enquanto houver mais de 1 nó (`atual->prox != atual`), avance `M - 1` passos movendo `(ant, atual)`. "
            "Desconecte `atual` com `ant->prox = atual->prox;`, libere `atual` com `free`, e retome a próxima contagem definindo `atual = ant->prox;`. "
            "A complexidade é O(N * M) em tempo e O(N) em espaço."
        ),
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int id;
    struct No *prox;
} No;

int resolver_josephus(int n, int m) {
    if (n <= 0 || m <= 0) return -1;
    No *tail = NULL;
    for (int i = 1; i <= n; i++) {
        No *novo = (No *) malloc(sizeof(No));
        novo->id = i;
        if (tail == NULL) {
            novo->prox = novo;
            tail = novo;
        } else {
            novo->prox = tail->prox;
            tail->prox = novo;
            tail = novo;
        }
    }

    No *ant = tail;
    No *atual = tail->prox;
    printf("Eliminados: ");
    while (atual->prox != atual) {
        for (int k = 1; k < m; k++) {
            ant = atual;
            atual = atual->prox;
        }
        printf("%d ", atual->id);
        ant->prox = atual->prox;
        free(atual);
        atual = ant->prox;
    }
    int vencedor = atual->id;
    free(atual);
    printf("\\nSobrevivente: %d\\n", vencedor);
    return vencedor;
}

int main(void) {
    resolver_josephus(6, 3);
    return 0;
}""",
        "trace": (
            "Execução para N = 6, M = 3 (anel 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 1):\n"
            "• Começa em atual=1 (ant=6). Avança 2 saltos -> atual=3 (ant=2). Elimina 3; atual=4.\n"
            "• De 4 avança 2 saltos -> atual=6 (ant=5). Elimina 6; atual=1.\n"
            "• De 1 avança 2 saltos -> atual=4 (ant=2). Elimina 4; atual=5.\n"
            "• De 5 avança 2 saltos (5->1->2) -> atual=2 (ant=1). Elimina 2; atual=5.\n"
            "• Anel [5 -> 1 -> 5]: de 5 avança 2 saltos (5->1->5) -> atual=5 (ant=1). Elimina 5; resta 1.\n"
            "• Eliminados: 3 6 4 2 5 | Sobrevivente: 1."
        )
    }
]


SIMULADO_ED_LISTAS = {
    "id": "ed-sim-2",
    "title": "Simulado Oficial ED 02 — Listas Sequenciais e Encadeadas",
    "subtitle": "Prova estilo IFAM TADS / ED I: TAD Lista, lista sequencial estática e dinâmica, encadeamento simples/duplo/circular, nó cabeça, listas genéricas e trade-offs de cache.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "ed-s2-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Complexidade em Lista Sequencial Estática",
            "prompt": "<p>Em uma lista sequencial com <code>n</code> elementos armazenada em vetor estático de capacidade <code>MAX &gt; n</code>, quais operações executam em tempo <strong>O(1)</strong> no pior caso?</p>",
            "code": "",
            "options": [
                "Acesso ao elemento de índice k e inserção na última posição (L->n).",
                "Inserção no início e busca por valor não ordenado.",
                "Remoção da posição 0 e remoção de posição k aleatória.",
                "Inserção ordenada e remoção por chave.",
                "Apenas destruição da struct na Stack."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Indexação direta v[k] e gravação em v[n] com n < MAX têm custo constante O(1).",
                "Incorreta: inserção no início desloca n elementos O(n) e busca linear também é O(n).",
                "Incorreta: remover da posição 0 exige deslocar n - 1 elementos para a esquerda em O(n).",
                "Incorreta: inserção ordenada e remoção por chave percorrem até O(n) elementos.",
                "Incorreta: acesso e inserção no fim (com espaço livre) são operações reais O(1)."
            ]
        },
        {
            "id": "ed-s2-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Custo amortizado de redimensionamento",
            "prompt": "<p>Qual fator de crescimento garante complexidade <strong>amortizada O(1)</strong> por inserção ao final de uma lista sequencial dinâmica?</p>",
            "code": "",
            "options": [
                "Aumentar a capacidade em +1 elemento a cada lotação.",
                "Aumentar a capacidade em +10 elementos fixos a cada lotação.",
                "Multiplicar a capacidade por uma constante > 1 (ex.: 2x) quando cheia.",
                "Alocar um novo bloco aleatório sem copiar os dados antigos.",
                "Reduzir a capacidade pela metade imediatamente após cada inserção."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: incremento +1 gera n(n-1)/2 cópias -> O(n²) total, O(n) amortizado.",
                "Incorreta: incremento constante +k também resulta em custo total O(n²).",
                "Correta! O crescimento geométrico (como dobrar a capacidade) soma menos que 2n cópias em n passos, dando O(1) amortizado.",
                "Incorreta: perderia os elementos já inseridos na lista.",
                "Incorreta: reduziria espaço útil e perderia dados."
            ]
        },
        {
            "id": "ed-s2-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Ordem segura de ponteiros na inserção",
            "prompt": "<p>Deseja-se inserir o nó <code>novo</code> logo após o nó <code>ant</code> em uma lista simplesmente encadeada. Qual par de instruções funciona corretamente em qualquer caso (inclusive quando <code>ant</code> é o último nó)?</p>",
            "code": "",
            "options": [
                "ant->prox = novo; novo->prox = ant->prox;",
                "novo = ant->prox; ant->prox = novo;",
                "novo->prox = ant; ant->prox = NULL;",
                "ant->prox = NULL; novo->prox = ant;",
                "novo->prox = ant->prox; ant->prox = novo;"
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: cria um auto-laço novo->prox = novo e perde o restante da lista.",
                "Incorreta: descarta o nó recém-alocado novo causando memory leak.",
                "Incorreta: aponta novo para trás (criando ciclo de tamanho 2 se ant->prox fosse ajustado) e zera a cauda.",
                "Incorreta: descarta toda a lista seguinte ao zerar ant->prox.",
                "Correta! Primeiro novo aponta para o antigo sucessor (que pode ser NULL se ant for o último) e só então ant->prox aponta para novo."
            ]
        },
        {
            "id": "ed-s2-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Operações com head e tail na lista simples",
            "prompt": "<p>Uma lista simplesmente encadeada mantém ponteiros <code>head</code> (primeiro nó) e <code>tail</code> (último nó). Qual operação abaixo <strong>NÃO</strong> pode ser feita em O(1)?</p>",
            "code": "",
            "options": [
                "Inserir um nó no início da lista.",
                "Inserir um nó após o último nó (tail).",
                "Remover o primeiro nó da lista.",
                "Remover o último nó da lista (atualizando tail para o penúltimo).",
                "Consultar o valor do último nó."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: inserir no início com head é O(1).",
                "Incorreta: com tail, tail->prox = novo; tail = novo; é O(1).",
                "Incorreta: remover o 1º nó apenas avança head = head->prox em O(1).",
                "Correta! Para atualizar tail para o penúltimo nó em lista simplesmente encadeada, é obrigatório percorrer desde head em O(n).",
                "Incorreta: consultar tail->dado é O(1)."
            ]
        },
        {
            "id": "ed-s2-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Remoção e Use-After-Free",
            "prompt": "<p>Qual dos trechos abaixo libera corretamente todos os nós de uma lista simplesmente encadeada sem incorrer em <em>use-after-free</em> nem vazamento de memória?</p>",
            "code": "",
            "options": [
                "while (head != NULL) { free(head); head = head->prox; }",
                "while (head != NULL) { No *prox = head->prox; free(head); head = prox; }",
                "for (No *p = head; p != NULL; p = p->prox) free(p);",
                "free(head); head = NULL;",
                "while (head->prox != NULL) { free(head); }"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: lê head->prox após free(head) (use-after-free).",
                "Correta! Preserva o endereço do próximo nó antes de liberar o nó atual.",
                "Incorreta: o passo p = p->prox do for executa após free(p) (use-after-free).",
                "Incorreta: libera apenas o primeiro nó, vazando todos os demais.",
                "Incorreta: falha se head == NULL e entra em loop/double free quando há >= 2 nós."
            ]
        },
        {
            "id": "ed-s2-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Nó cabeça (dummy node)",
            "prompt": "<p>Em uma lista simplesmente encadeada construída com um <strong>nó cabeça (dummy node)</strong> permanente apontado por <code>L</code>, qual condição testa corretamente se a lista está vazia?</p>",
            "code": "",
            "options": [
                "L->prox == NULL",
                "L == NULL",
                "L->dado == 0",
                "L->prox == L",
                "L != NULL"
            ],
            "correct": 0,
            "explanations": [
                "Correta! Os dados reais começam em L->prox; logo, L->prox == NULL indica zero elementos lógicos.",
                "Incorreta: L aponta para o nó cabeça dummy já alocado, logo L não é NULL na lista inicializada.",
                "Incorreta: o campo dado do dummy não armazena dado nem estado válido da lista.",
                "Incorreta: L->prox == L indica lista vazia em lista circular com sentinela, não em lista linear com dummy.",
                "Incorreta: L != NULL é verdadeiro tanto na lista vazia quanto na lista cheia."
            ]
        },
        {
            "id": "ed-s2-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Lista Duplamente Encadeada",
            "prompt": "<p>Ao remover um nó <code>alvo</code> (que não é o primeiro nem o último) em uma lista duplamente encadeada, por que a operação ocorre em tempo constante <strong>O(1)</strong>?</p>",
            "code": "",
            "options": [
                "Porque a lista duplamente encadeada é armazenada contiguamente na Stack.",
                "Porque nós em listas duplas nunca são liberados com free().",
                "Porque o próprio nó alvo guarda os endereços alvo->ant e alvo->prox, permitindo religar os vizinhos diretamente sem laço de busca.",
                "Porque a lista dupla mantém índice numérico automático em cada nó.",
                "Porque o compilador C otimiza qualquer while sobre structs para O(1)."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: os nós continuam dispersos na Heap.",
                "Incorreta: o nó removido continua devendo ser liberado com free(alvo).",
                "Correta! Conhecendo alvo, o acesso a ambos os vizinhos é imediato via alvo->ant e alvo->prox.",
                "Incorreta: listas duplas não possuem índice direto O(1).",
                "Incorreta: não existe otimização desse tipo para laços lineares."
            ]
        },
        {
            "id": "ed-s2-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Lista Circular e Condição de Parada",
            "prompt": "<p>Em uma lista circular simplesmente encadeada não vazia cuja cabeça é <code>head</code>, qual estrutura de repetição percorre e visita cada nó da lista exatamente uma vez?</p>",
            "code": "",
            "options": [
                "No *p = head; while (p != NULL) { visitar(p); p = p->prox; }",
                "No *p = head; while (p != head) { visitar(p); p = p->prox; }",
                "for (No *p = head; p->prox != NULL; p = p->prox) visitar(p);",
                "No *p = head->prox; while (p != NULL) { visitar(p); p = p->prox; }",
                "No *p = head; do { visitar(p); p = p->prox; } while (p != head);"
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: loop infinito porque nenhum nó aponta para NULL.",
                "Incorreta: como p inicia igual a head, a condição p != head é falsa de imediato e não visita nenhum nó.",
                "Incorreta: loop infinito pois p->prox nunca é NULL.",
                "Incorreta: loop infinito por testar p != NULL.",
                "Correta! O do-while visita head na primeira passagem e só para quando p completa a volta e reencontra head."
            ]
        },
        {
            "id": "ed-s2-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Listas Genéricas com void *",
            "prompt": "<p>Sobre uma lista genérica em C cujo nó armazena <code>void *dado</code>, assinale a alternativa <strong>CORRETA</strong>:</p>",
            "code": "",
            "options": [
                "É possível ordenar ou buscar elementos usando *a < *b diretamente em void * sem cast nem callback.",
                "Destruir a lista com free(no) libera automaticamente qualquer struct alocada dinamicamente para a qual no->dado aponta.",
                "void * ocupa 0 bytes na struct do nó.",
                "Callbacks como int (*cmp)(const void *, const void *) permitem que a lista compare ou imprima qualquer tipo concreto fornecido pelo cliente.",
                "void * impede armazenar structs definidas com typedef."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: o compilador proíbe desreferenciar void * diretamente.",
                "Incorreta: é necessário passar um callback de liberação para dar free em no->dado antes de liberar no.",
                "Incorreta: void * ocupa o mesmo tamanho de qualquer ponteiro da plataforma (4 ou 8 bytes).",
                "Correta! Ponteiros para função (callbacks) desacoplam a lógica da lista do tipo concreto do dado.",
                "Incorreta: void * aceita o endereço de qualquer tipo, inclusive structs."
            ]
        },
        {
            "id": "ed-s2-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Skip Lists e Trade-offs de Cache",
            "prompt": "<p>Analise as afirmativas sobre Skip Lists e comparação vetor vs. lista encadeada, e marque a única <strong>CORRETA</strong>:</p>",
            "code": "",
            "options": [
                "Em arquiteturas de 64 bits, um nó de lista encadeada para inteiros gasta exatamente a mesma memória por elemento que um vetor de int.",
                "Skip Lists alcançam busca esperada O(log n) acrescentando níveis superiores probabilísticos sobre uma lista ordenada.",
                "A busca em uma lista encadeada dispersa na Heap tem melhor localidade espacial de cache L1 do que a varredura de um vetor contíguo.",
                "Matrizes esparsas com listas encadeadas são recomendadas quando mais de 95% das células da matriz são não nulas.",
                "Listas auto-organizáveis Move-to-Front ordenam a lista numericamente em ordem decrescente."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: em 64 bits, o ponteiro prox (8B) e padding tornam o nó muito maior que um int de 4B.",
                "Correta! Skip Lists mantêm múltiplos níveis probabilísticos para acelerar buscas para O(log n) esperado.",
                "Incorreta: vetores contíguos têm localidade espacial muito superior à de nós dispersos.",
                "Incorreta: matrizes densas (95% não nulas) devem usar matriz contígua tradicional, pois listas esparsas gastam espaço extra com índices e ponteiros.",
                "Incorreta: Move-to-Front organiza por recência de acesso (temporal), não por ordem numérica."
            ]
        },
        {
            "id": "ed-s2-q11",
            "part": 2,
            "type": "trace",
            "points": 1.0,
            "title": "Teste de mesa: Encadeamento via Cursor em Structs",
            "prompt": "<p>Faça o teste de mesa do programa em C abaixo, que simula uma lista encadeada usando índices de nó (<code>prox</code>), informe a saída exata e explique o efeito da religação no laço.</p>",
            "code": (
                "#include <stdio.h>\n"
                "\n"
                "typedef struct {\n"
                "    int dado;\n"
                "    int prox;\n"
                "} No;\n"
                "\n"
                "int main(void) {\n"
                "    No nos[4];\n"
                "    nos[0].dado = 10; nos[0].prox = 1;\n"
                "    nos[1].dado = 20; nos[1].prox = 2;\n"
                "    nos[2].dado = 30; nos[2].prox = 3;\n"
                "    nos[3].dado = 40; nos[3].prox = -1;\n"
                "\n"
                "    int head = 0;\n"
                "    nos[0].prox = nos[1].prox;\n"
                "    nos[1].prox = head;\n"
                "    head = 1;\n"
                "\n"
                "    int p = head;\n"
                "    while (p != -1) {\n"
                "        printf(\"%d \", nos[p].dado);\n"
                "        p = nos[p].prox;\n"
                "    }\n"
                "    printf(\"\\n\");\n"
                "    return 0;\n"
                "}"
            ),
            "partAPrompt": "Parte A (0,6 pt): Qual é a saída exata impressa no console (stdout)?",
            "partAPoints": 0.6,
            "expectedOutput": "20 10 30 40 \n",
            "partBPrompt": "Parte B (0,4 pt): Explique o que as três atribuições entre nos[0].prox, nos[1].prox e head realizaram estruturalmente na lista.",
            "partBPoints": 0.4,
            "partBKeywords": ["cabeca", "inicio", "move", "10", "20", "30", "remove", "religa"],
            "partBModel": "As três linhas desconectaram o nó 1 (valor 20) de sua posição após o nó 0 (10 -> 30) e o promoveram para o início da lista (head = 1, 20 -> 10), funcionando como uma operação Move-to-Front.",
            "traceSteps": [
                {"line": 14, "vars": {"head": "0", "cadeia": "10 -> 20 -> 30 -> 40 -> -1"}, "note": "Lista encadeada inicial pelos índices 0 -> 1 -> 2 -> 3 -> -1."},
                {"line": 15, "vars": {"nos[0].prox": "2", "nos[1].prox": "2"}, "note": "nos[0].prox pula o nó 1 e aponta diretamente para o nó 2 (valor 30)."},
                {"line": 16, "vars": {"nos[1].prox": "0", "head": "0"}, "note": "nos[1].prox passa a apontar para head (nó 0, valor 10)."},
                {"line": 17, "vars": {"head": "1", "cadeia": "20 -> 10 -> 30 -> 40 -> -1"}, "note": "head é atualizado para 1, tornando o nó 20 a nova cabeça."},
                {"line": 21, "vars": {"saida": "20 10 30 40 "}, "note": "O laço percorre 1 -> 0 -> 2 -> 3 -> -1 e imprime '20 10 30 40 '."}
            ]
        },
        {
            "id": "ed-s2-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: Remoção e Liberação em Lista Encadeada",
            "prompt": "<p>A função <code>remover_e_limpar</code> deveria remover a primeira ocorrência de <code>chave</code> em uma lista simplesmente encadeada (sem nó cabeça) e depois liberar uma lista auxiliar. Encontre os <strong>4 bugs</strong> indicando a linha e a correção.</p>",
            "numberedCode": [
                "#include <stdlib.h>",
                "",
                "typedef struct No { int dado; struct No *prox; } No;",
                "",
                "No *remover_chave(No *head, int chave) {",
                "    if (head->dado == chave) {",
                "        No *tmp = head->prox;",
                "        free(head);",
                "        return tmp;",
                "    }",
                "    No *ant = head, *atual = head->prox;",
                "    while (atual != NULL && atual->dado != chave) {",
                "        ant = atual;",
                "        atual = atual->prox;",
                "    }",
                "    if (atual != NULL) {",
                "        free(atual);",
                "        ant->prox = atual->prox;",
                "    }",
                "    return head;",
                "}",
                "",
                "void liberar_tudo(No *head) {",
                "    for (No *p = head; p != NULL; p = p->prox) {",
                "        free(p);",
                "    }",
                "}",
                "",
                "No *inserir_inicio(No *head, int v) {",
                "    No *novo = (No *) malloc(sizeof(No));",
                "    novo->dado = v;",
                "    head = novo;",
                "    novo->prox = head;",
                "    return head;",
                "}"
            ],
            "bugs": [
                {
                    "line": 6,
                    "altLines": [],
                    "problem": "Acessa head->dado sem verificar se head == NULL (lista vazia), causando Segmentation Fault.",
                    "explanation": "Linha 6: Acessa head->dado sem checar if (head == NULL) return NULL; antes.",
                    "fix": "if (head == NULL) return NULL; if (head->dado == chave) { ... }",
                    "keywords": ["null", "vazia", "head == null", "6"]
                },
                {
                    "line": 17,
                    "altLines": [18],
                    "problem": "Use-After-Free: chama free(atual) na linha 17 antes de ler atual->prox na linha 18.",
                    "explanation": "Linhas 17-18: Executa free(atual) antes de religar ant->prox = atual->prox (Use-After-Free).",
                    "fix": "ant->prox = atual->prox; free(atual);",
                    "keywords": ["use-after-free", "atual->prox", "antes", "17", "18"]
                },
                {
                    "line": 24,
                    "altLines": [25],
                    "problem": "Use-After-Free no laço for: p = p->prox executa após free(p) na linha 25.",
                    "explanation": "Linhas 24-25: No for, p = p->prox lê memória já liberada por free(p); precisa salvar prox antes.",
                    "fix": "while (head != NULL) { No *prox = head->prox; free(head); head = prox; }",
                    "keywords": ["for", "p->prox", "prox", "24", "25"]
                },
                {
                    "line": 32,
                    "altLines": [33],
                    "problem": "Ordem invertida na inserção no início: head = novo antes de novo->prox = head cria auto-ciclo novo->prox = novo e perde a lista.",
                    "explanation": "Linhas 32-33: head = novo sobrescreve o antigo início antes de novo->prox = head, gerando auto-laço.",
                    "fix": "novo->prox = head; head = novo; return head;",
                    "keywords": ["ordem", "ciclo", "novo->prox", "32", "33"]
                }
            ]
        },
        {
            "id": "ed-s2-q13",
            "part": 2,
            "type": "step_code",
            "points": 1.0,
            "title": "Implementação Guiada: Inserção Posicional em Lista Sequencial",
            "prompt": "<p>Responda à Parte A sobre complexidade e implemente a inserção posicional em uma lista sequencial na Parte B.</p>",
            "partAPrompt": "Parte A (0,4 pt): Por que inserir um elemento na posição k de uma lista sequencial exige deslocar elementos de trás para frente, e qual é a complexidade no pior caso (k = 0)?",
            "partAPoints": 0.4,
            "partAKeywords": ["sobrescrever", "direita", "esquerda", "o(n)", "deslocar", "contiguo"],
            "partAModel": "Em uma lista sequencial contígua, deslocar da direita para a esquerda evita sobrescrever os elementos ainda não movidos. No pior caso (k = 0), todos os n elementos são deslocados, resultando em complexidade O(n).",
            "partBPrompt": "Parte B (0,6 pt): Leia n (1 <= n <= 50), leia n inteiros para uma lista sequencial, depois leia uma posição k (0 <= k <= n) e um valor x. Insira x na posição k deslocando os elementos necessários e imprima todos os n+1 elementos separados por espaço simples (sem espaço sobrando ou com quebra de linha no fim — imprima um espaço entre eles e '\\n' ao final).",
            "partBPoints": 0.6,
            "ioExample": "Entrada:\n4\n10 20 40 50\n2 30\n\nSaída:\n10 20 30 40 50",
            "starter": (
                "#include <stdio.h>\n\n"
                "int main(void) {\n"
                "    int v[60];\n"
                "    int n, k, x;\n"
                "    scanf(\"%d\", &n);\n"
                "    // Leia n elementos, leia k e x, desloque, insira e imprima separado por espaco\n"
                "    return 0;\n"
                "}\n"
            ),
            "tests": [
                {"stdin": "4\n10 20 40 50\n2 30\n", "stdout": "10 20 30 40 50\n"},
                {"stdin": "3\n2 3 4\n0 1\n", "stdout": "1 2 3 4\n"},
                {"stdin": "2\n7 8\n2 9\n", "stdout": "7 8 9\n"}
            ],
            "modelCode": (
                "#include <stdio.h>\n\n"
                "void inserir_seq(int v[], int n, int k, int x) {\n"
                "    for (int i = n; i > k; i--) {\n"
                "        v[i] = v[i - 1];\n"
                "    }\n"
                "    v[k] = x;\n"
                "}\n\n"
                "int main(void) {\n"
                "    int v[60];\n"
                "    int n, k, x;\n"
                "    scanf(\"%d\", &n);\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        scanf(\"%d\", &v[i]);\n"
                "    }\n"
                "    scanf(\"%d %d\", &k, &x);\n"
                "    inserir_seq(v, n, k, x);\n"
                "    n = n + 1;\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        if (i > 0) printf(\" \");\n"
                "        printf(\"%d\", v[i]);\n"
                "    }\n"
                "    printf(\"\\n\");\n"
                "    return 0;\n"
                "}\n"
            ),
            "solutionNote": "Desloca de i = n até k + 1 copiando v[i - 1] para v[i], grava v[k] = x e imprime os n + 1 elementos separados por espaço simples."
        },
        {
            "id": "ed-s2-q14",
            "part": 2,
            "type": "code",
            "points": 2.0,
            "title": "Problema Completo: Lista Encadeada Ordenada e Remoção por Chave",
            "prompt": (
                "<p>Implemente uma lista simplesmente encadeada ordenada usando a estrutura de nós por cursor (<code>No nos[100]</code> com campos <code>dado</code> e <code>prox</code>, onde <code>-1</code> representa <code>NULL</code>):</p>"
                "<ol>"
                "<li>Leia um inteiro <code>n</code> (<code>1 &lt;= n &lt;= 50</code>) seguido de <code>n</code> inteiros e insira cada um em <strong>ordem crescente</strong> na lista encadeada (religando os campos <code>prox</code>).</li>"
                "<li>Leia um inteiro <code>alvo</code> e remova a <strong>primeira ocorrência</strong> de <code>alvo</code> da lista (se existir), ajustando <code>head</code> ou <code>nos[ant].prox</code>.</li>"
                "<li>Percorra a lista do início (<code>head</code>) até <code>-1</code> e imprima os valores restantes separados por espaço único e quebra de linha ao final. Se a lista ficar vazia, imprima <code>VAZIA</code>.</li>"
                "</ol>"
            ),
            "ioExample": "Entrada:\n5\n40 10 30 20 50\n30\n\nSaída:\n10 20 40 50",
            "starter": (
                "#include <stdio.h>\n\n"
                "typedef struct {\n"
                "    int dado;\n"
                "    int prox;\n"
                "} No;\n\n"
                "int main(void) {\n"
                "    No nos[100];\n"
                "    int head = -1;\n"
                "    int n, x, alvo;\n"
                "    scanf(\"%d\", &n);\n"
                "    // Insira n valores em ordem crescente, remova alvo e imprima a lista\n"
                "    return 0;\n"
                "}\n"
            ),
            "tests": [
                {"stdin": "5\n40 10 30 20 50\n30\n", "stdout": "10 20 40 50\n"},
                {"stdin": "4\n15 5 25 10\n5\n", "stdout": "10 15 25\n"},
                {"stdin": "1\n99\n99\n", "stdout": "VAZIA\n"}
            ],
            "modelCode": (
                "#include <stdio.h>\n\n"
                "typedef struct {\n"
                "    int dado;\n"
                "    int prox;\n"
                "} No;\n\n"
                "int inserir_ord(No nos[], int head, int idx, int val) {\n"
                "    nos[idx].dado = val;\n"
                "    if (head == -1 || val <= nos[head].dado) {\n"
                "        nos[idx].prox = head;\n"
                "        return idx;\n"
                "    }\n"
                "    int ant = head;\n"
                "    while (nos[ant].prox != -1 && nos[nos[ant].prox].dado < val) {\n"
                "        ant = nos[ant].prox;\n"
                "    }\n"
                "    nos[idx].prox = nos[ant].prox;\n"
                "    nos[ant].prox = idx;\n"
                "    return head;\n"
                "}\n\n"
                "int remover_chave(No nos[], int head, int alvo) {\n"
                "    if (head == -1) return -1;\n"
                "    if (nos[head].dado == alvo) {\n"
                "        return nos[head].prox;\n"
                "    }\n"
                "    int ant = head;\n"
                "    int atual = nos[head].prox;\n"
                "    while (atual != -1 && nos[atual].dado != alvo) {\n"
                "        ant = atual;\n"
                "        atual = nos[atual].prox;\n"
                "    }\n"
                "    if (atual != -1) {\n"
                "        nos[ant].prox = nos[atual].prox;\n"
                "    }\n"
                "    return head;\n"
                "}\n\n"
                "int main(void) {\n"
                "    No nos[100];\n"
                "    int head = -1;\n"
                "    int n, x, alvo;\n"
                "    scanf(\"%d\", &n);\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        scanf(\"%d\", &x);\n"
                "        head = inserir_ord(nos, head, i, x);\n"
                "    }\n"
                "    scanf(\"%d\", &alvo);\n"
                "    head = remover_chave(nos, head, alvo);\n"
                "    if (head == -1) {\n"
                "        printf(\"VAZIA\\n\");\n"
                "        return 0;\n"
                "    }\n"
                "    int p = head;\n"
                "    int primeiro = 1;\n"
                "    while (p != -1) {\n"
                "        if (!primeiro) printf(\" \");\n"
                "        printf(\"%d\", nos[p].dado);\n"
                "        primeiro = 0;\n"
                "        p = nos[p].prox;\n"
                "    }\n"
                "    printf(\"\\n\");\n"
                "    return 0;\n"
                "}\n"
            ),
            "solutionNote": "Mantém uma lista encadeada ordenada usando cursores (prox = -1 para NULL). Trata inserção na cabeça, inserção intermediária/final, remoção da cabeça e lista resultante vazia."
        }
    ]
}


def build_module() -> dict:
    """Retorna o dicionário completo do módulo 'ed-listas' seguindo o schema.json."""
    return {
        "topics": TOPICS_ED_LISTAS,
        "mcqs": MCQS_ED_LISTAS,
        "certo_errado": CE_ED_LISTAS,
        "classical": CLASSICAL_ED_LISTAS,
        "simulado": SIMULADO_ED_LISTAS,
    }
