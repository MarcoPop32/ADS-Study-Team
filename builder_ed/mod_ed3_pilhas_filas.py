"""Módulo 3 — Pilhas, Filas e Deques (Frente ED I) para o ADS Study Team."""
from __future__ import annotations

TOPICS_ED3 = [
    {
        "id": "ed-3-1",
        "num": "3.1",
        "title": "Conceito LIFO e Especificação do TAD Pilha",
        "pdfRef": "Ziviani Cap. 3 (3.2, pp. 171-173); Cormen 3ª ed. Cap. 10 (10.1, pp. 199-200)",
        "summary": "Compreenda o princípio LIFO (Last-In, First-Out) e o contrato formal do TAD Pilha com suas operações primitivas em tempo O(1).",
        "language": "c",
        "conceptHtml": (
            "<p>Uma <strong>Pilha</strong> (<em>Stack</em>) é um Tipo Abstrato de Dados (TAD) linear no qual todas as inserções e remoções ocorrem em uma única extremidade denominada <strong>topo</strong>. Essa restrição impõe a disciplina <strong>LIFO</strong> (<em>Last-In, First-Out</em>): o último elemento inserido é sempre o primeiro a ser removido.</p>"
            "<p>Segundo Ziviani e Cormen, a especificação mínima do TAD Pilha define o conjunto de operações:</p>"
            "<ul>"
            "<li><code>criar_pilha()</code>: inicializa uma pilha vazia.</li>"
            "<li><code>empilhar(P, x)</code> (<em>push</em>): insere o elemento <code>x</code> no topo de <code>P</code>.</li>"
            "<li><code>desempilhar(P)</code> (<em>pop</em>): remove e retorna o elemento do topo de <code>P</code> (exige pilha não vazia).</li>"
            "<li><code>topo(P)</code> (<em>peek</em>/<em>top</em>): consulta o elemento do topo sem removê-lo.</li>"
            "<li><code>esta_vazia(P)</code>: verifica se a pilha não possui elementos.</li>"
            "</ul>"
            "<p>O usuário do TAD interage apenas com essa interface pública, sem depender de a pilha usar vetor estático ou lista encadeada internamente.</p>"
        ),
        "code": """#include <stdio.h>

#define MAX_P 5

typedef struct {
    int itens[MAX_P];
    int topo;
} Pilha;

void criar_pilha(Pilha *p) {
    p->topo = -1;
}

int esta_vazia(const Pilha *p) {
    return p->topo == -1;
}

int empilhar(Pilha *p, int x) {
    if (p->topo == MAX_P - 1) return 0;
    p->topo++;
    p->itens[p->topo] = x;
    return 1;
}

int desempilhar(Pilha *p, int *removido) {
    if (esta_vazia(p)) return 0;
    *removido = p->itens[p->topo];
    p->topo--;
    return 1;
}

int main(void) {
    Pilha p;
    int val;
    criar_pilha(&p);
    empilhar(&p, 10);
    empilhar(&p, 20);
    empilhar(&p, 30);
    if (desempilhar(&p, &val)) {
        printf("Removido do topo: %d\\n", val);
    }
    return 0;
}""",
        "logicSteps": [
            "A struct Pilha encapsula o armazenamento e o índice topo, iniciando com topo = -1 para sinalizar pilha vazia.",
            "empilhar(p, x) avança topo e grava x na extremidade superior sem deslocar os elementos abaixo.",
            "desempilhar(p, &val) copia o item de itens[topo] e decrementa topo, mantendo complexidade O(1).",
            "Como 30 foi o último valor empilhado após 10 e 20, ele é o primeiro a sair (LIFO)."
        ],
        "pitfall": (
            "Acessar diretamente posições intermediárias da pilha (como <code>p.itens[0]</code>) fora da implementação do TAD viola o encapsulamento e quebra a invariante LIFO."
        ),
        "memoryDiagram": {
            "caption": "Pilha após empilhar 10, 20 e 30: topo aponta para o índice 2 (último inserido).",
            "cells": [
                {"idx": 0, "addr": "idx 0", "val": "10", "tag": "base (1º inserido)"},
                {"idx": 1, "addr": "idx 1", "val": "20", "tag": "meio"},
                {"idx": 2, "addr": "idx 2", "val": "30", "tag": "<- topo (próximo a sair)", "active": True},
                {"idx": 3, "addr": "idx 3", "val": "?", "tag": "livre"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-1",
                "tabLabel": "Ciclo LIFO",
                "badge": "1D • Pilha",
                "title": "Operações Push e Pop no TAD Pilha",
                "desc": "Observe a movimentação do indicador topo durante inserções e remoções.",
                "kind": "1d",
                "codeLines": [
                    "criar_pilha(&p); // topo = -1",
                    "empilhar(&p, 10);",
                    "empilhar(&p, 20);",
                    "empilhar(&p, 30);",
                    "desempilhar(&p, &val);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"topo": "-1", "val": "?"},
                        "note": "Pilha inicializada vazia: topo = -1.",
                        "cells": [
                            {"idx": 0, "val": "?", "active": False},
                            {"idx": 1, "val": "?", "active": False},
                            {"idx": 2, "val": "?", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"topo": "0", "val": "?"},
                        "note": "empilhar(10): topo passa para 0 e itens[0] recebe 10.",
                        "cells": [
                            {"idx": 0, "val": "10", "active": True, "ptrs": ["topo"]},
                            {"idx": 1, "val": "?", "active": False},
                            {"idx": 2, "val": "?", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"topo": "1", "val": "?"},
                        "note": "empilhar(20): topo passa para 1 e itens[1] recebe 20.",
                        "cells": [
                            {"idx": 0, "val": "10", "active": False},
                            {"idx": 1, "val": "20", "active": True, "ptrs": ["topo"]},
                            {"idx": 2, "val": "?", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"topo": "2", "val": "?"},
                        "note": "empilhar(30): topo passa para 2 e itens[2] recebe 30.",
                        "cells": [
                            {"idx": 0, "val": "10", "active": False},
                            {"idx": 1, "val": "20", "active": False},
                            {"idx": 2, "val": "30", "active": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"topo": "1", "val": "30"},
                        "note": "desempilhar: lê 30 em itens[2] e recua topo para 1 (remoção lógica).",
                        "cells": [
                            {"idx": 0, "val": "10", "active": False},
                            {"idx": 1, "val": "20", "active": True, "ptrs": ["topo"]},
                            {"idx": 2, "val": "30 (lixo)", "active": False}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-3-2",
        "num": "3.2",
        "title": "Pilha Estática por Arranjo (Overflow e Underflow)",
        "pdfRef": "Ziviani Cap. 3 (3.2.1, pp. 174-176); Drozdek 4ª ed. Cap. 4 (4.1, pp. 149-153)",
        "summary": "Implemente pilhas sobre vetores de capacidade fixa, diferenciando as convenções de topo (-1 vs 0) e tratando Stack Overflow e Underflow.",
        "language": "c",
        "conceptHtml": (
            "<p>Na implementação por <strong>arranjo (vetor contíguo)</strong> de tamanho <code>MAX</code>, os elementos ocupam posições adjacentes na memória, garantindo excelente localidade de cache e tempo <strong>O(1)</strong> no pior caso para <code>push</code> e <code>pop</code>.</p>"
            "<p>Existem duas convenções clássicas para o índice <code>topo</code>:</p>"
            "<ul>"
            "<li><strong>Convenção <code>topo = -1</code> (Cormen/Drozdek):</strong> <code>topo</code> indica o índice do elemento atualmente no topo. Vazia quando <code>topo == -1</code>; cheia quando <code>topo == MAX - 1</code>.</li>"
            "<li><strong>Convenção <code>topo = 0</code> (Ziviani):</strong> <code>topo</code> indica a <em>próxima posição livre</em> (e também a quantidade de itens). Vazia quando <code>topo == 0</code>; cheia quando <code>topo == MAX</code>.</li>"
            "</ul>"
            "<p>As duas falhas críticas são <strong>Overflow</strong> (tentar empilhar quando a pilha já atingiu <code>MAX</code>) e <strong>Underflow</strong> (tentar desempilhar ou consultar o topo quando a pilha está vazia).</p>"
        ),
        "code": """#include <stdio.h>

#define MAX 3

typedef struct {
    int item[MAX];
    int topo; /* Convencao Ziviani: proxima posicao livre (0..MAX) */
} PilhaZiviani;

void inicializar(PilhaZiviani *p) {
    p->topo = 0;
}

int push(PilhaZiviani *p, int x) {
    if (p->topo == MAX) {
        printf("Erro: Stack Overflow!\\n");
        return 0;
    }
    p->item[p->topo] = x;
    p->topo++;
    return 1;
}

int pop(PilhaZiviani *p, int *x) {
    if (p->topo == 0) {
        printf("Erro: Stack Underflow!\\n");
        return 0;
    }
    p->topo--;
    *x = p->item[p->topo];
    return 1;
}

int main(void) {
    PilhaZiviani p;
    int x;
    inicializar(&p);
    push(&p, 7);
    push(&p, 14);
    push(&p, 21);
    push(&p, 28); /* Overflow */
    while (pop(&p, &x)) {
        printf("%d ", x);
    }
    printf("\\n");
    return 0;
}""",
        "logicSteps": [
            "Com a convenção topo = 0, push escreve em item[topo] antes de incrementar topo.",
            "Se topo == MAX, o vetor está saturado e push retorna 0 evitando escrita fora dos limites (buffer overflow).",
            "No pop, se topo == 0 ocorre Underflow; caso contrário, decrementa-se topo primeiro para só então ler item[topo].",
            "Observe que desempilhar não apaga fisicamente o dado do vetor: apenas recua o marcador topo."
        ],
        "pitfall": (
            "Misturar as duas convenções no mesmo código — por exemplo, inicializar <code>topo = -1</code> mas testar cheia com <code>topo == MAX</code> — faz gravar em <code>item[MAX]</code>, invadindo memória inválida."
        ),
        "memoryDiagram": {
            "caption": "Convenção topo = 0 (Ziviani) com MAX = 3 após push(7), push(14) e push(21): pilha cheia.",
            "cells": [
                {"idx": 0, "addr": "item[0]", "val": "7", "tag": "1º empilhado"},
                {"idx": 1, "addr": "item[1]", "val": "14", "tag": "2º empilhado"},
                {"idx": 2, "addr": "item[2]", "val": "21", "tag": "último válido"},
                {"idx": 3, "addr": "topo=3", "val": "MAX", "tag": "Overflow se push!", "changed": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-2",
                "tabLabel": "Overflow & Underflow",
                "badge": "1D • Estática",
                "title": "Rastreando Overflow na Pilha Estática (MAX = 3)",
                "desc": "Veja como topo = 0 evolui até atingir MAX = 3 e bloqueia a 4ª inserção.",
                "kind": "1d",
                "codeLines": [
                    "inicializar(&p); // topo = 0",
                    "push(&p, 7);",
                    "push(&p, 14);",
                    "push(&p, 21);",
                    "push(&p, 28); // Overflow!",
                    "pop(&p, &x);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"topo": "0", "MAX": "3", "status": "VAZIA"},
                        "note": "Pilha vazia: topo == 0.",
                        "cells": [
                            {"idx": 0, "val": "?", "active": False, "ptrs": ["topo"]},
                            {"idx": 1, "val": "?", "active": False},
                            {"idx": 2, "val": "?", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"topo": "1", "MAX": "3", "status": "OK"},
                        "note": "Grava 7 em item[0] e avança topo para 1.",
                        "cells": [
                            {"idx": 0, "val": "7", "active": True},
                            {"idx": 1, "val": "?", "active": False, "ptrs": ["topo"]},
                            {"idx": 2, "val": "?", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"topo": "2", "MAX": "3", "status": "OK"},
                        "note": "Grava 14 em item[1] e avança topo para 2.",
                        "cells": [
                            {"idx": 0, "val": "7", "active": False},
                            {"idx": 1, "val": "14", "active": True},
                            {"idx": 2, "val": "?", "active": False, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"topo": "3", "MAX": "3", "status": "CHEIA"},
                        "note": "Grava 21 em item[2] e avança topo para 3 (== MAX).",
                        "cells": [
                            {"idx": 0, "val": "7", "active": False},
                            {"idx": 1, "val": "14", "active": False},
                            {"idx": 2, "val": "21", "active": True}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"topo": "3", "MAX": "3", "status": "OVERFLOW"},
                        "note": "topo == MAX: push(28) é recusado com erro de Stack Overflow!",
                        "cells": [
                            {"idx": 0, "val": "7", "active": False},
                            {"idx": 1, "val": "14", "active": False},
                            {"idx": 2, "val": "21", "changed": True}
                        ]
                    },
                    {
                        "line": 5,
                        "vars": {"topo": "2", "x": "21", "status": "OK"},
                        "note": "pop decrementa topo para 2 e retorna item[2] = 21.",
                        "cells": [
                            {"idx": 0, "val": "7", "active": False},
                            {"idx": 1, "val": "14", "active": False},
                            {"idx": 2, "val": "21 (livre)", "active": True, "ptrs": ["topo"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-3-3",
        "num": "3.3",
        "title": "Pilha Dinâmica por Lista Encadeada",
        "pdfRef": "Ziviani Cap. 3 (3.2.2, pp. 177-184); Drozdek 4ª ed. Cap. 4 (4.1, pp. 153-156)",
        "summary": "Elimine o limite fixo de capacidade implementando a pilha na Heap com nós encadeados, inserindo e removendo sempre na cabeça em O(1).",
        "language": "c",
        "conceptHtml": (
            "<p>Quando o número máximo de elementos não é conhecido previamente, a <strong>pilha encadeada</strong> (dinâmica) aloca cada nó sob demanda na memória <strong>Heap</strong> via <code>malloc</code> e libera via <code>free</code>.</p>"
            "<p>Para manter tanto <code>push</code> quanto <code>pop</code> em <strong>O(1)</strong> sem percorrer a lista, o ponteiro <code>topo</code> aponta sempre para o <strong>primeiro nó</strong> da lista simplesmente encadeada:</p>"
            "<ul>"
            "<li><strong>Empilhar (<code>push</code>):</strong> aloca um novo nó <code>novo</code>, faz <code>novo-&gt;prox = p-&gt;topo</code> e atualiza <code>p-&gt;topo = novo</code>.</li>"
            "<li><strong>Desempilhar (<code>pop</code>):</strong> guarda <code>No *aux = p-&gt;topo</code>, lê <code>aux-&gt;dado</code>, avança <code>p-&gt;topo = aux-&gt;prox</code> e só então executa <code>free(aux)</code>.</li>"
            "</ul>"
            "<p>O único caso de overflow ocorre se <code>malloc</code> retornar <code>NULL</code> (esgotamento de memória RAM do processo).</p>"
        ),
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int dado;
    struct No *prox;
} No;

typedef struct {
    No *topo;
    int tamanho;
} PilhaDin;

void criar(PilhaDin *p) {
    p->topo = NULL;
    p->tamanho = 0;
}

int push(PilhaDin *p, int x) {
    No *novo = (No *) malloc(sizeof(No));
    if (novo == NULL) return 0;
    novo->dado = x;
    novo->prox = p->topo;
    p->topo = novo;
    p->tamanho++;
    return 1;
}

int pop(PilhaDin *p, int *x) {
    if (p->topo == NULL) return 0;
    No *aux = p->topo;
    *x = aux->dado;
    p->topo = aux->prox;
    free(aux);
    p->tamanho--;
    return 1;
}

void destruir(PilhaDin *p) {
    int lixo;
    while (pop(p, &lixo)) {}
}

int main(void) {
    PilhaDin p;
    int v;
    criar(&p);
    push(&p, 10);
    push(&p, 20);
    if (pop(&p, &v)) printf("Pop: %d (tam=%d)\\n", v, p.tamanho);
    destruir(&p);
    return 0;
}""",
        "logicSteps": [
            "p->topo == NULL indica pilha vazia; tamanho contabiliza os nós em O(1).",
            "No push, o novo nó aponta para o antigo topo antes de p->topo ser redirecionado para o novo nó.",
            "No pop, um ponteiro auxiliar aux preserva o nó a ser removido para que p->topo avance antes de free(aux).",
            "destruir() esvazia toda a pilha chamando pop repetidamente para garantir zero memory leaks."
        ],
        "pitfall": (
            "Executar <code>free(p-&gt;topo); p-&gt;topo = p-&gt;topo-&gt;prox;</code> nesta ordem provoca <strong>Use-After-Free</strong> (leitura de memória já liberada) e perda da cadeia."
        ),
        "memoryDiagram": {
            "caption": "Pilha encadeada na Heap após push(10) e push(20): novo nó entra na frente de topo.",
            "cells": [
                {"idx": 0, "addr": "Stack", "val": "topo=0x200", "tag": "PilhaDin p", "active": True},
                {"idx": 1, "addr": "0x200", "val": "20 | 0x100", "tag": "No (topo atual)"},
                {"idx": 2, "addr": "0x100", "val": "10 | NULL", "tag": "No (base)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-3",
                "tabLabel": "Pilha na Heap",
                "badge": "1D • Ponteiros",
                "title": "Inserção e Remoção na Cabeça da Pilha Dinâmica",
                "desc": "Acompanhe a troca de ponteiros em push e pop sem deslocar elementos.",
                "kind": "1d",
                "codeLines": [
                    "criar(&p); // topo = NULL",
                    "push(&p, 10);",
                    "push(&p, 20);",
                    "pop(&p, &v);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"topo": "NULL", "tamanho": "0"},
                        "note": "Pilha vazia: p->topo aponta para NULL.",
                        "cells": [
                            {"idx": 0, "addr": "topo", "val": "NULL", "active": True}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"topo": "0x100", "tamanho": "1"},
                        "note": "Aloca nó 10 em 0x100; prox = NULL; topo = 0x100.",
                        "cells": [
                            {"idx": 0, "addr": "0x100", "val": "10 -> NULL", "active": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"topo": "0x200", "tamanho": "2"},
                        "note": "Aloca nó 20 em 0x200; prox = 0x100; topo = 0x200.",
                        "cells": [
                            {"idx": 0, "addr": "0x200", "val": "20 -> 0x100", "active": True, "ptrs": ["topo"]},
                            {"idx": 1, "addr": "0x100", "val": "10 -> NULL", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"topo": "0x100", "v": "20", "tamanho": "1"},
                        "note": "aux = 0x200; v = 20; topo = 0x100; free(0x200).",
                        "cells": [
                            {"idx": 0, "addr": "0x200", "val": "FREED", "changed": True},
                            {"idx": 1, "addr": "0x100", "val": "10 -> NULL", "active": True, "ptrs": ["topo"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-3-4",
        "num": "3.4",
        "title": "Aplicação: Validação de Parênteses, Colchetes e Chaves",
        "pdfRef": "Drozdek 4ª ed. Cap. 4 (4.1, pp. 149-156)",
        "summary": "Aplique uma pilha de caracteres para verificar em O(n) o balanceamento e o aninhamento correto de delimitadores em expressões e código-fonte.",
        "language": "c",
        "conceptHtml": (
            "<p>Compiladores e analisadores sintáticos usam uma <strong>pilha</strong> para validar delimitadores aninhados como <code>()</code>, <code>[]</code> e <code>{}</code>, pois o delimitador fechado por último deve corresponder exatamente ao aberto mais recentemente (propriedade LIFO).</p>"
            "<p>Um simples contador inteiro <strong>não basta</strong> para múltiplos tipos de delimitadores, porque aceitaria entradas inválidas como <code>\"([)]\"</code>. A pilha resolve o problema em uma única varredura <strong>O(n)</strong>:</p>"
            "<ol>"
            "<li>Ao ler um símbolo de abertura (<code>(</code>, <code>[</code> ou <code>{</code>), empilhe-o.</li>"
            "<li>Ao ler um símbolo de fechamento (<code>)</code>, <code>]</code> ou <code>}</code>): se a pilha estiver vazia, retorne <em>inválido</em>; caso contrário, desempilhe e verifique se forma par exato com o caractere lido.</li>"
            "<li>Ao final da string, a expressão só é válida se a pilha estiver <strong>completamente vazia</strong>.</li>"
            "</ol>"
        ),
        "code": """#include <stdio.h>

int combina(char abre, char fecha) {
    if (abre == '(' && fecha == ')') return 1;
    if (abre == '[' && fecha == ']') return 1;
    if (abre == '{' && fecha == '}') return 1;
    return 0;
}

int balanceada(const char *expr) {
    char pilha[128];
    int topo = -1;
    for (int i = 0; expr[i] != '\\0'; i++) {
        char c = expr[i];
        if (c == '(' || c == '[' || c == '{') {
            if (topo == 127) return 0;
            pilha[++topo] = c;
        } else if (c == ')' || c == ']' || c == '}') {
            if (topo == -1) return 0;
            char ab = pilha[topo--];
            if (!combina(ab, c)) return 0;
        }
    }
    return topo == -1;
}

int main(void) {
    printf("{[()]} -> %d\\n", balanceada("{[()]}"));
    printf("([)]   -> %d\\n", balanceada("([)]"));
    return 0;
}""",
        "logicSteps": [
            "Cada delimitador de abertura encontrado durante a varredura da esquerda para a direita é empilhado.",
            "Ao encontrar um fechamento, o algoritmo checa primeiro Underflow (topo == -1), que indica fechamento sem abertura prévia.",
            "Em seguida, desempilha o último delimitador aberto e testa se ele casa com o fechamento atual via combina(ab, c).",
            "No retorno final, topo == -1 garante que nenhuma abertura ficou sem fechamento."
        ],
        "pitfall": (
            "Retornar <code>1</code> assim que o laço termina sem verificar <code>topo == -1</code> aprovaria erroneamente expressões como <code>\"((a + b)\"</code>."
        ),
        "memoryDiagram": {
            "caption": "Pilha no meio da análise de \"{[()]}\" após ler os 3 símbolos de abertura.",
            "cells": [
                {"idx": 0, "addr": "pilha[0]", "val": "'{'", "tag": "1º aberto"},
                {"idx": 1, "addr": "pilha[1]", "val": "'['", "tag": "2º aberto"},
                {"idx": 2, "addr": "pilha[2]", "val": "'('", "tag": "<- topo (deve fechar 1º)", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-4",
                "tabLabel": "Aninhamento",
                "badge": "1D • Parser",
                "title": "Validação de \"{[()]}\" passo a passo",
                "desc": "Acompanhe cada caractere empilhado e desempilhado durante a varredura.",
                "kind": "1d",
                "codeLines": [
                    "char = '{' -> push('{')",
                    "char = '[' -> push('[')",
                    "char = '(' -> push('(')",
                    "char = ')' -> pop() == '(' OK",
                    "char = ']' -> pop() == '[' OK",
                    "char = '}' -> pop() == '{' OK (vazia)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"c": "'{'", "topo": "0", "status": "push"},
                        "note": "Empilha '{'.",
                        "cells": [{"idx": 0, "val": "{", "active": True, "ptrs": ["topo"]}]
                    },
                    {
                        "line": 1,
                        "vars": {"c": "'['", "topo": "1", "status": "push"},
                        "note": "Empilha '[' sobre '{'.",
                        "cells": [
                            {"idx": 0, "val": "{", "active": False},
                            {"idx": 1, "val": "[", "active": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"c": "'('", "topo": "2", "status": "push"},
                        "note": "Empilha '(' sobre '['.",
                        "cells": [
                            {"idx": 0, "val": "{", "active": False},
                            {"idx": 1, "val": "[", "active": False},
                            {"idx": 2, "val": "(", "active": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"c": "')'", "topo": "1", "status": "casa ()"},
                        "note": "Desempilha '(' e confirma par com ')'.",
                        "cells": [
                            {"idx": 0, "val": "{", "active": False},
                            {"idx": 1, "val": "[", "active": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"c": "']'", "topo": "0", "status": "casa []"},
                        "note": "Desempilha '[' e confirma par com ']'.",
                        "cells": [
                            {"idx": 0, "val": "{", "active": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 5,
                        "vars": {"c": "'}'", "topo": "-1", "status": "VALIDA"},
                        "note": "Desempilha '{', fim da string com topo == -1 -> expressão balanceada!",
                        "cells": [
                            {"idx": 0, "val": "(vazia)", "active": False}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-3-5",
        "num": "3.5",
        "title": "Aplicação: Expressões Infixa, Pós-Fixa (RPN) e Avaliação",
        "pdfRef": "Drozdek 4ª ed. Cap. 6 (6.12, pp. 304-307); Cap. 4 (4.1, pp. 149-156)",
        "summary": "Converta expressões infixas para Notação Polonesa Reversa (RPN) respeitando precedência e avalie expressões pós-fixas em uma única passada com pilha.",
        "language": "c",
        "conceptHtml": (
            "<p>Na notação <strong>infixa</strong> (<code>5 + 3 * 2</code>), a ordem de cálculo depende de precedência e parênteses. Na <strong>notação pós-fixa</strong> ou <strong>RPN</strong> (<em>Reverse Polish Notation</em>: <code>5 3 2 * +</code>), cada operador aparece imediatamente após seus operandos, dispensando parênteses.</p>"
            "<p>Duas pilhas distintas resolvem os dois problemas clássicos:</p>"
            "<ul>"
            "<li><strong>Conversão Infixa → Pós-Fixa (pilha de operadores):</strong> operandos vão direto para a saída; <code>(</code> é empilhado; operadores desempilham operadores no topo com precedência <code>&gt;=</code> antes de se empilharem; <code>)</code> desempilha até encontrar <code>(</code>.</li>"
            "<li><strong>Avaliação Pós-Fixa (pilha de operandos):</strong> ao ler número, empilhe; ao ler operador binário <code>op</code>, desempilhe <strong>primeiro o operando direito <code>b</code></strong> e <strong>depois o operando esquerdo <code>a</code></strong>, calcule <code>a op b</code> e empilhe o resultado.</li>"
            "</ul>"
        ),
        "code": """#include <stdio.h>

int avaliar_rpn(const char *tokens[], int n) {
    int p[64];
    int topo = -1;
    for (int i = 0; i < n; i++) {
        char ch = tokens[i][0];
        if (ch >= '0' && ch <= '9') {
            int val = 0;
            for (int j = 0; tokens[i][j] != '\\0'; j++) {
                val = val * 10 + (tokens[i][j] - '0');
            }
            p[++topo] = val;
        } else {
            int b = p[topo--]; /* 1o pop = operando DIREITO */
            int a = p[topo--]; /* 2o pop = operando ESQUERDO */
            if (ch == '+') p[++topo] = a + b;
            else if (ch == '-') p[++topo] = a - b;
            else if (ch == '*') p[++topo] = a * b;
            else if (ch == '/') p[++topo] = a / b;
        }
    }
    return p[topo];
}

int main(void) {
    const char *expr[] = {"5", "3", "2", "*", "+", "4", "-"};
    printf("Resultado RPN = %d\\n", avaliar_rpn(expr, 7)); /* 7 */
    return 0;
}""",
        "logicSteps": [
            "Os tokens numéricos 5, 3 e 2 são convertidos e empilhados sucessivamente na pilha de inteiros.",
            "Ao encontrar '*', desempilha b = 2 e depois a = 3, calculando 3 * 2 = 6 e empilhando 6.",
            "Ao encontrar '+', desempilha b = 6 e a = 5, empilhando 5 + 6 = 11.",
            "Ao encontrar '-', desempilha b = 4 e a = 11, preservando a ordem a - b = 7."
        ],
        "pitfall": (
            "Inverter a ordem dos dois <code>pop</code> em operadores não comutativos (<code>-</code> e <code>/</code>): o primeiro valor desempilhado é sempre o operando direito <code>b</code>, portanto calcula-se <code>a - b</code> (segundo pop menos primeiro pop), nunca <code>b - a</code>."
        ),
        "memoryDiagram": {
            "caption": "Estado da pilha ao avaliar \"5 3 2 * + 4 -\" imediatamente antes de aplicar '+'.",
            "cells": [
                {"idx": 0, "addr": "p[0]", "val": "5", "tag": "operando esquerdo (a)"},
                {"idx": 1, "addr": "p[1]", "val": "6", "tag": "<- topo: operando direito (b = 3*2)", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-5",
                "tabLabel": "Avaliação RPN",
                "badge": "1D • Expressões",
                "title": "Execução da expressão pós-fixa 5 3 2 * + 4 -",
                "desc": "Observe a ordem dos operandos a (2º pop) e b (1º pop) em cada operador.",
                "kind": "1d",
                "codeLines": [
                    "token '5' -> push(5)",
                    "token '3' -> push(3)",
                    "token '2' -> push(2)",
                    "token '*' -> b=2, a=3 -> push(6)",
                    "token '+' -> b=6, a=5 -> push(11)",
                    "token '4' -> push(4)",
                    "token '-' -> b=4, a=11 -> push(7)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"token": "5", "topo": "0"},
                        "note": "Empilha 5.",
                        "cells": [{"idx": 0, "val": "5", "active": True, "ptrs": ["topo"]}]
                    },
                    {
                        "line": 1,
                        "vars": {"token": "3", "topo": "1"},
                        "note": "Empilha 3.",
                        "cells": [
                            {"idx": 0, "val": "5", "active": False},
                            {"idx": 1, "val": "3", "active": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"token": "2", "topo": "2"},
                        "note": "Empilha 2.",
                        "cells": [
                            {"idx": 0, "val": "5", "active": False},
                            {"idx": 1, "val": "3", "active": False},
                            {"idx": 2, "val": "2", "active": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"token": "*", "a": "3", "b": "2"},
                        "note": "Desempilha b=2 e a=3; empilha 3*2 = 6.",
                        "cells": [
                            {"idx": 0, "val": "5", "active": False},
                            {"idx": 1, "val": "6", "changed": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"token": "+", "a": "5", "b": "6"},
                        "note": "Desempilha b=6 e a=5; empilha 5+6 = 11.",
                        "cells": [
                            {"idx": 0, "val": "11", "changed": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 5,
                        "vars": {"token": "4", "topo": "1"},
                        "note": "Empilha 4.",
                        "cells": [
                            {"idx": 0, "val": "11", "active": False},
                            {"idx": 1, "val": "4", "active": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 6,
                        "vars": {"token": "-", "a": "11", "b": "4"},
                        "note": "Desempilha b=4 e a=11; calcula a - b = 7 e empilha 7.",
                        "cells": [
                            {"idx": 0, "val": "7", "active": True, "ptrs": ["topo"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-3-6",
        "num": "3.6",
        "title": "Pilha na Execução de Sub-rotinas, Recursão e Backtracking",
        "pdfRef": "Drozdek 4ª ed. Cap. 4 (4.8 Maze, pp. 176-182); Cap. 5 (5.3, pp. 192-194)",
        "summary": "Entenda como a Call Stack sustenta chamadas de função e recursão por registros de ativação e como substituí-la por uma pilha explícita em backtracking (Maze/DFS).",
        "language": "c",
        "conceptHtml": (
            "<p>Toda chamada de função em C cria um <strong>registro de ativação</strong> (<em>stack frame</em>) na <strong>Pilha de Execução (Call Stack)</strong>, contendo endereço de retorno, argumentos e variáveis locais. Ao retornar da função, seu frame é desempilhado em ordem LIFO.</p>"
            "<p>Na <strong>recursão</strong>, múltiplas instâncias da mesma função coexistem empilhadas até atingir o <em>caso base</em>; se o caso base faltar ou a profundidade exceder a memória reservada à pilha do sistema, ocorre <strong>Stack Overflow</strong>.</p>"
            "<p>Por isso, qualquer algoritmo recursivo de <strong>backtracking</strong> — como sair de um labirinto (<em>Maze</em>, Drozdek 4.8) ou fazer Busca em Profundidade (DFS) — pode ser convertido em iterativo usando uma <strong>pilha explícita</strong> na Heap ou vetor para guardar estados/coordenadas a explorar.</p>"
        ),
        "code": """#include <stdio.h>

typedef struct {
    int lin;
    int col;
} Celula;

int buscar_saida_iterativo(int lab[3][3], int origL, int origC, int destL, int destC) {
    Celula pilha[16];
    int visitado[3][3] = {0};
    int topo = -1;
    int dl[4] = {-1, 1, 0, 0};
    int dc[4] = {0, 0, -1, 1};

    pilha[++topo].lin = origL;
    pilha[topo].col = origC;
    visitado[origL][origC] = 1;

    while (topo >= 0) {
        Celula atual = pilha[topo--];
        if (atual.lin == destL && atual.col == destC) return 1;
        for (int k = 0; k < 4; k++) {
            int nl = atual.lin + dl[k];
            int nc = atual.col + dc[k];
            if (nl >= 0 && nl < 3 && nc >= 0 && nc < 3 && lab[nl][nc] == 0 && !visitado[nl][nc]) {
                visitado[nl][nc] = 1;
                pilha[++topo].lin = nl;
                pilha[topo].col = nc;
            }
        }
    }
    return 0;
}

int main(void) {
    int lab[3][3] = {{0, 1, 0}, {0, 0, 0}, {1, 1, 0}};
    printf("Achou saida: %d\\n", buscar_saida_iterativo(lab, 0, 0, 2, 2));
    return 0;
}""",
        "logicSteps": [
            "A posição inicial (0,0) é empilhada e marcada em visitado[][] para impedir ciclos infinitos.",
            "A cada iteração, a célula do topo é desempilhada e comparada com o destino (2,2).",
            "Os vizinhos livres (valor 0) ainda não visitados são empilhados para exploração em profundidade.",
            "Se um corredor terminar sem saída, o desempilhamento natural retoma a última bifurcação pendente (backtracking)."
        ],
        "pitfall": (
            "Esquecer a matriz <code>visitado</code> ao usar pilha em labirintos ou grafos com ciclos faz o algoritmo alternar indefinidamente entre duas células vizinhas até estourar a pilha."
        ),
        "memoryDiagram": {
            "caption": "Pilha explícita substituindo a Call Stack durante busca em labirinto 3x3.",
            "cells": [
                {"idx": 0, "addr": "frame 0", "val": "(0,0) visitada", "tag": "origem"},
                {"idx": 1, "addr": "frame 1", "val": "(1,0)", "tag": "desceu linha"},
                {"idx": 2, "addr": "frame 2", "val": "(1,1) -> (1,2)", "tag": "<- topo: ramificação ativa", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-6",
                "tabLabel": "Call Stack & Maze",
                "badge": "1D • Backtracking",
                "title": "Simulando Backtracking com Pilha Explícita",
                "desc": "Acompanhe os estados empilhados ao explorar um caminho sem saída e recuar.",
                "kind": "1d",
                "codeLines": [
                    "push((0,0)) // inicio",
                    "pop -> (0,0); push((1,0))",
                    "pop -> (1,0); push((2,0)); push((1,1))",
                    "pop -> (1,1) // beco sem saida!",
                    "pop -> (2,0) // retoma bifurcação"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"atual": "-", "topo": "0"},
                        "note": "Início em (0,0).",
                        "cells": [{"idx": 0, "val": "(0,0)", "active": True, "ptrs": ["topo"]}]
                    },
                    {
                        "line": 1,
                        "vars": {"atual": "(0,0)", "topo": "0"},
                        "note": "Desempilha (0,0) e empilha vizinho livre (1,0).",
                        "cells": [{"idx": 0, "val": "(1,0)", "active": True, "ptrs": ["topo"]}]
                    },
                    {
                        "line": 2,
                        "vars": {"atual": "(1,0)", "topo": "1"},
                        "note": "Bifurcação em (1,0): empilha (2,0) e depois (1,1) no topo.",
                        "cells": [
                            {"idx": 0, "val": "(2,0)", "active": False},
                            {"idx": 1, "val": "(1,1)", "active": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"atual": "(1,1)", "topo": "0"},
                        "note": "(1,1) não tem vizinhos livres; nenhum novo estado é empilhado.",
                        "cells": [
                            {"idx": 0, "val": "(2,0)", "active": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"atual": "(2,0)", "topo": "-1"},
                        "note": "Backtracking automático: desempilha (2,0) e segue o ramo alternativo.",
                        "cells": [
                            {"idx": 0, "val": "(explora 2,0)", "changed": True}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-3-7",
        "num": "3.7",
        "title": "Conceito FIFO e Especificação do TAD Fila",
        "pdfRef": "Ziviani Cap. 3 (3.3, pp. 185-186); Cormen 3ª ed. Cap. 10 (10.1, pp. 200-202)",
        "summary": "Entenda o comportamento FIFO (First-In, First-Out) do TAD Fila, separando a extremidade de inserção (trás/fim) da extremidade de remoção (frente/início).",
        "language": "c",
        "conceptHtml": (
            "<p>Uma <strong>Fila</strong> (<em>Queue</em>) é um TAD linear que segue estritamente a política <strong>FIFO</strong> (<em>First-In, First-Out</em>): o primeiro elemento a entrar é o primeiro a sair, exatamente como em uma fila de atendimento bancário.</p>"
            "<p>Diferente da pilha, a fila opera em <strong>duas extremidades distintas</strong>:</p>"
            "<ul>"
            "<li><strong><code>enfileirar(F, x)</code> (<em>enqueue</em>):</strong> insere <code>x</code> no final da fila (ponteiro/índice <code>tras</code> ou <code>fim</code>).</li>"
            "<li><strong><code>desenfileirar(F)</code> (<em>dequeue</em>):</strong> remove e retorna o elemento da frente da fila (ponteiro/índice <code>frente</code> ou <code>ini</code>).</li>"
            "<li><strong><code>frente(F)</code> e <code>esta_vazia(F)</code>:</strong> inspecionam o elemento mais antigo e verificam se há itens aguardando.</li>"
            "</ul>"
            "<p>Quando bem implementada (vetor circular ou lista encadeada com ponteiro para frente e trás), todas as operações do TAD Fila executam em tempo <strong>O(1)</strong>.</p>"
        ),
        "code": """#include <stdio.h>

#define MAX_F 5

typedef struct {
    int dados[MAX_F];
    int ini;
    int fim;
    int qtd;
} Fila;

void criar_fila(Fila *f) {
    f->ini = 0;
    f->fim = 0;
    f->qtd = 0;
}

int enfileirar(Fila *f, int x) {
    if (f->qtd == MAX_F) return 0;
    f->dados[f->fim] = x;
    f->fim = (f->fim + 1) % MAX_F;
    f->qtd++;
    return 1;
}

int desenfileirar(Fila *f, int *x) {
    if (f->qtd == 0) return 0;
    *x = f->dados[f->ini];
    f->ini = (f->ini + 1) % MAX_F;
    f->qtd--;
    return 1;
}

int main(void) {
    Fila f;
    int x;
    criar_fila(&f);
    enfileirar(&f, 10);
    enfileirar(&f, 20);
    enfileirar(&f, 30);
    desenfileirar(&f, &x);
    printf("Primeiro a sair (FIFO): %d\\n", x);
    return 0;
}""",
        "logicSteps": [
            "ini marca o próximo elemento a ser atendido; fim marca a próxima posição livre para inserção.",
            "enfileirar grava em dados[fim] e avança fim, preservando os elementos anteriores intactos.",
            "desenfileirar lê dados[ini] e avança ini, removendo o item que estava na fila há mais tempo.",
            "Após enfileirar 10, 20 e 30, o primeiro desenfileiramento retorna 10."
        ],
        "pitfall": (
            "Confundir LIFO com FIFO ao resolver testes de mesa: se entraram 10, 20 e 30, a pilha devolve 30 primeiro, mas a fila devolve 10 primeiro."
        ),
        "memoryDiagram": {
            "caption": "Fila após enfileirar 10, 20 e 30: ini aponta para o mais antigo (10) e fim para a próxima vaga.",
            "cells": [
                {"idx": 0, "addr": "dados[0]", "val": "10", "tag": "<- ini (próximo a sair)", "active": True},
                {"idx": 1, "addr": "dados[1]", "val": "20", "tag": "2º na fila"},
                {"idx": 2, "addr": "dados[2]", "val": "30", "tag": "3º na fila"},
                {"idx": 3, "addr": "dados[3]", "val": "?", "tag": "<- fim (próxima inserção)", "changed": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-7",
                "tabLabel": "Ciclo FIFO",
                "badge": "1D • Fila",
                "title": "Execução FIFO com ini e fim",
                "desc": "Veja como entradas ocorrem em fim e saídas ocorrem em ini.",
                "kind": "1d",
                "codeLines": [
                    "criar_fila(&f);",
                    "enfileirar(&f, 10);",
                    "enfileirar(&f, 20);",
                    "desenfileirar(&f, &x);",
                    "enfileirar(&f, 30);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ini": "0", "fim": "0", "qtd": "0"},
                        "note": "Fila vazia inicializada.",
                        "cells": [
                            {"idx": 0, "val": "?", "active": False, "ptrs": ["ini", "fim"]},
                            {"idx": 1, "val": "?", "active": False},
                            {"idx": 2, "val": "?", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ini": "0", "fim": "1", "qtd": "1"},
                        "note": "10 entra em dados[0]; fim avança para 1.",
                        "cells": [
                            {"idx": 0, "val": "10", "active": True, "ptrs": ["ini"]},
                            {"idx": 1, "val": "?", "active": False, "ptrs": ["fim"]},
                            {"idx": 2, "val": "?", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ini": "0", "fim": "2", "qtd": "2"},
                        "note": "20 entra em dados[1]; fim avança para 2.",
                        "cells": [
                            {"idx": 0, "val": "10", "active": False, "ptrs": ["ini"]},
                            {"idx": 1, "val": "20", "active": True},
                            {"idx": 2, "val": "?", "active": False, "ptrs": ["fim"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"ini": "1", "fim": "2", "qtd": "1", "x": "10"},
                        "note": "Sai 10 de dados[0]; ini avança para 1.",
                        "cells": [
                            {"idx": 0, "val": "10 (saiu)", "changed": True},
                            {"idx": 1, "val": "20", "active": True, "ptrs": ["ini"]},
                            {"idx": 2, "val": "?", "active": False, "ptrs": ["fim"]}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"ini": "1", "fim": "3", "qtd": "2"},
                        "note": "30 entra em dados[2]; fila contém [20, 30].",
                        "cells": [
                            {"idx": 0, "val": "-", "active": False},
                            {"idx": 1, "val": "20", "active": False, "ptrs": ["ini"]},
                            {"idx": 2, "val": "30", "active": True}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-3-8",
        "num": "3.8",
        "title": "Problema da Fila Linear em Vetor e Deslocamento O(n)",
        "pdfRef": "Ziviani Cap. 3 (3.3.1, pp. 187-190); Drozdek 4ª ed. Cap. 4 (4.2, pp. 157-162)",
        "summary": "Diagnostique o falso overflow da fila linear ingênua em vetor e entenda por que deslocar os elementos na remoção degrada o desempenho para O(n).",
        "language": "c",
        "conceptHtml": (
            "<p>Uma tentativa ingênua de implementar fila sobre vetor declara <code>ini = 0</code> e <code>fim = 0</code>, apenas incrementando <code>fim++</code> ao enfileirar e <code>ini++</code> ao desenfileirar, sem reaproveitar o início do vetor.</p>"
            "<p>Essa abordagem produz dois problemas graves:</p>"
            "<ul>"
            "<li><strong>Falso Overflow (deslizamento para a direita):</strong> após <code>MAX</code> inserções e algumas remoções, <code>fim</code> alcança <code>MAX</code> e bloqueia novas inserções, mesmo havendo diversas posições livres entre <code>0</code> e <code>ini - 1</code>.</li>"
            "<li><strong>Solução ingênua com deslocamento (<em>shift</em>):</strong> fixar <code>ini = 0</code> e, a cada remoção, copiar <code>v[i - 1] = v[i]</code> para todos os elementos restantes torna <code>desenfileirar</code> uma operação <strong>O(n)</strong>, inviável para filas grandes.</li>"
            "</ul>"
            "<p>A solução definitiva sem deslocamento é tratar o vetor como um anel (<strong>Fila Circular</strong>).</p>"
        ),
        "code": """#include <stdio.h>

#define MAX 4

typedef struct {
    int v[MAX];
    int fim; /* Quantidade e proxima vaga (ini fixo em 0) */
} FilaShift;

void criar(FilaShift *f) {
    f->fim = 0;
}

int enfileirar(FilaShift *f, int x) {
    if (f->fim == MAX) return 0;
    f->v[f->fim++] = x;
    return 1;
}

/* Custo O(n): desloca todos os elementos restantes para a esquerda */
int desenfileirar_lento(FilaShift *f, int *x) {
    if (f->fim == 0) return 0;
    *x = f->v[0];
    for (int i = 1; i < f->fim; i++) {
        f->v[i - 1] = f->v[i];
    }
    f->fim--;
    return 1;
}

int main(void) {
    FilaShift f;
    int x;
    criar(&f);
    enfileirar(&f, 10);
    enfileirar(&f, 20);
    enfileirar(&f, 30);
    desenfileirar_lento(&f, &x);
    printf("Removido: %d | Novo v[0]: %d\\n", x, f.v[0]);
    return 0;
}""",
        "logicSteps": [
            "Se não houver deslocamento nem aritmética modular, ini e fim avançam sempre para a direita até fim == MAX.",
            "Mesmo com a fila quase vazia (ex.: 1 elemento em v[3]), o vetor declara overflow falso.",
            "Para evitar o falso overflow mantendo ini = 0, desenfileirar_lento precisa copiar fim - 1 elementos.",
            "Em um vetor com n = 100.000 itens, cada remoção faria 99.999 cópias (O(n)) em vez de 1 passo (O(1))."
        ],
        "pitfall": (
            "Achar que aumentar <code>MAX</code> resolve o problema da fila linear sem wrap-around: em um servidor contínuo com milhões de eventos, <code>fim</code> sempre atingirá <code>MAX</code> cedo ou tarde."
        ),
        "memoryDiagram": {
            "caption": "Falso overflow sem wrap-around: posições 0 e 1 livres, mas fim == MAX bloqueia enfileirar().",
            "cells": [
                {"idx": 0, "addr": "v[0]", "val": "LIVRE", "tag": "desperdiçado"},
                {"idx": 1, "addr": "v[1]", "val": "LIVRE", "tag": "desperdiçado"},
                {"idx": 2, "addr": "v[2]", "val": "30", "tag": "<- ini"},
                {"idx": 3, "addr": "v[3]", "val": "40", "tag": "fim=4 (Falso Overflow!)", "changed": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-8",
                "tabLabel": "Falso Overflow",
                "badge": "1D • Linear",
                "title": "Por que a Fila Linear sem módulo desperdiça o vetor",
                "desc": "Acompanhe ini e fim deslizando até fim atingir MAX=4 com duas vagas livres à esquerda.",
                "kind": "1d",
                "codeLines": [
                    "enq(10); enq(20); enq(30); enq(40);",
                    "deq(); // ini=1",
                    "deq(); // ini=2",
                    "enq(50); // FALHA: fim == MAX!"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ini": "0", "fim": "4", "qtd": "4"},
                        "note": "Vetor preenchido de 0 a 3; fim = 4.",
                        "cells": [
                            {"idx": 0, "val": "10", "active": False, "ptrs": ["ini"]},
                            {"idx": 1, "val": "20", "active": False},
                            {"idx": 2, "val": "30", "active": False},
                            {"idx": 3, "val": "40", "active": True}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ini": "1", "fim": "4", "qtd": "3"},
                        "note": "Remove 10; v[0] fica ocioso à esquerda.",
                        "cells": [
                            {"idx": 0, "val": "LIVRE", "changed": True},
                            {"idx": 1, "val": "20", "active": True, "ptrs": ["ini"]},
                            {"idx": 2, "val": "30", "active": False},
                            {"idx": 3, "val": "40", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ini": "2", "fim": "4", "qtd": "2"},
                        "note": "Remove 20; v[0] e v[1] ociosos, apenas 2 itens na fila.",
                        "cells": [
                            {"idx": 0, "val": "LIVRE", "changed": True},
                            {"idx": 1, "val": "LIVRE", "changed": True},
                            {"idx": 2, "val": "30", "active": True, "ptrs": ["ini"]},
                            {"idx": 3, "val": "40", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"ini": "2", "fim": "4", "qtd": "2", "erro": "FALSO OVERFLOW"},
                        "note": "fim == 4 (MAX), logo enq(50) falha apesar de haver 2 vagas livres!",
                        "cells": [
                            {"idx": 0, "val": "LIVRE", "active": False},
                            {"idx": 1, "val": "LIVRE", "active": False},
                            {"idx": 2, "val": "30", "active": False, "ptrs": ["ini"]},
                            {"idx": 3, "val": "40", "changed": True}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-3-9",
        "num": "3.9",
        "title": "Fila Circular em Arranjo (Aritmética Modular (i + 1) % MAX)",
        "pdfRef": "Ziviani Cap. 3 (3.3.1, pp. 187-190); Cormen 3ª ed. Cap. 10 (10.1, pp. 200-202)",
        "summary": "Reaproveite as posições liberadas no início do vetor conectando o último índice ao índice 0 por meio do operador resto (%) e resolva a ambiguidade cheia vs vazia.",
        "language": "c",
        "conceptHtml": (
            "<p>Na <strong>Fila Circular</strong>, o vetor <code>dados[0 .. MAX-1]</code> é tratado como um anel fechado. Sempre que <code>ini</code> ou <code>fim</code> avançam, aplicamos aritmética modular:</p>"
            "<p><code>indice = (indice + 1) % MAX;</code></p>"
            "<p>Quando o índice está em <code>MAX - 1</code>, a expressão <code>((MAX - 1) + 1) % MAX</code> resulta em <code>0</code> (<em>wrap-around</em>), mantendo tanto <code>enfileirar</code> quanto <code>desenfileirar</code> em <strong>O(1)</strong>.</p>"
            "<p><strong>Ambiguidade clássica:</strong> se usarmos apenas <code>ini</code> e <code>fim</code>, a condição <code>ini == fim</code> ocorreria tanto com a fila vazia quanto após preencher todas as <code>MAX</code> posições. Há duas soluções:</p>"
            "<ul>"
            "<li><strong>Com contador <code>qtd</code>:</strong> vazia se <code>qtd == 0</code>; cheia se <code>qtd == MAX</code> (aproveita todas as <code>MAX</code> células).</li>"
            "<li><strong>Sem contador (Ziviani/Cormen):</strong> sacrifica-se <strong>1 célula</strong> do vetor; vazia se <code>ini == fim</code> e cheia se <code>(fim + 1) % MAX == ini</code> (capacidade útil = <code>MAX - 1</code>).</li>"
            "</ul>"
        ),
        "code": """#include <stdio.h>

#define MAX 4

typedef struct {
    int dados[MAX];
    int ini;
    int fim;
} FilaCircZiviani; /* Capacidade util: MAX - 1 = 3 elementos */

void criar(FilaCircZiviani *f) {
    f->ini = 0;
    f->fim = 0;
}

int vazia(const FilaCircZiviani *f) {
    return f->ini == f->fim;
}

int cheia(const FilaCircZiviani *f) {
    return (f->fim + 1) % MAX == f->ini;
}

int enfileirar(FilaCircZiviani *f, int x) {
    if (cheia(f)) return 0;
    f->dados[f->fim] = x;
    f->fim = (f->fim + 1) % MAX;
    return 1;
}

int desenfileirar(FilaCircZiviani *f, int *x) {
    if (vazia(f)) return 0;
    *x = f->dados[f->ini];
    f->ini = (f->ini + 1) % MAX;
    return 1;
}

int main(void) {
    FilaCircZiviani f;
    int x;
    criar(&f);
    enfileirar(&f, 10);
    enfileirar(&f, 20);
    desenfileirar(&f, &x);
    enfileirar(&f, 30);
    enfileirar(&f, 40); /* fim faz wrap-around para 0 */
    printf("ini=%d fim=%d cheia=%d\\n", f.ini, f.fim, cheia(&f));
    return 0;
}""",
        "logicSteps": [
            "Sem contador auxiliar, a fila usa uma posição sentinela vazia apontada por fim quando cheia.",
            "cheia(f) verifica se avançar fim mais uma casa colidiria com ini: (fim + 1) % MAX == ini.",
            "Com MAX = 4, após inserir 10 (idx 0), 20 (idx 1), remover 10 (ini = 1), inserir 30 (idx 2) e 40 (idx 3), fim gira para (3 + 1) % 4 = 0.",
            "Nesse instante (0 + 1) % 4 == 1 == ini, logo a fila está cheia com 3 elementos (MAX - 1)."
        ],
        "pitfall": (
            "Esquecer os parênteses em <code>(fim + 1) % MAX</code> e escrever <code>fim + 1 % MAX</code>: como <code>%</code> tem precedência maior que <code>+</code>, <code>1 % MAX</code> vale <code>1</code> e o wrap-around nunca acontece!"
        ),
        "memoryDiagram": {
            "caption": "Fila circular (MAX = 4, 1 célula reservada): ini=1, fim=0 após wrap-around. Cheia pois (0+1)%4 == 1.",
            "cells": [
                {"idx": 0, "addr": "dados[0]", "val": "SENTINELA", "tag": "<- fim (vaga reservada)", "changed": True},
                {"idx": 1, "addr": "dados[1]", "val": "20", "tag": "<- ini (próximo a sair)", "active": True},
                {"idx": 2, "addr": "dados[2]", "val": "30", "tag": "ocupado"},
                {"idx": 3, "addr": "dados[3]", "val": "40", "tag": "último inserido"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-9",
                "tabLabel": "Wrap-around",
                "badge": "1D • Circular",
                "title": "Aritmética Modular (i + 1) % 4 com Wrap-around",
                "desc": "Acompanhe fim retornando ao índice 0 após preencher dados[3].",
                "kind": "1d",
                "codeLines": [
                    "enq(10); enq(20); // ini=0, fim=2",
                    "deq(); // sai 10, ini=1",
                    "enq(30); // grava em [2], fim=3",
                    "enq(40); // grava em [3], fim=(3+1)%4=0",
                    "enq(50); // (0+1)%4 == ini(1) -> CHEIA!"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ini": "0", "fim": "2"},
                        "note": "10 e 20 gravados em [0] e [1]; fim = 2.",
                        "cells": [
                            {"idx": 0, "val": "10", "active": False, "ptrs": ["ini"]},
                            {"idx": 1, "val": "20", "active": True},
                            {"idx": 2, "val": "?", "active": False, "ptrs": ["fim"]},
                            {"idx": 3, "val": "?", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ini": "1", "fim": "2"},
                        "note": "Remove 10; ini = (0+1)%4 = 1.",
                        "cells": [
                            {"idx": 0, "val": "livre", "changed": True},
                            {"idx": 1, "val": "20", "active": True, "ptrs": ["ini"]},
                            {"idx": 2, "val": "?", "active": False, "ptrs": ["fim"]},
                            {"idx": 3, "val": "?", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ini": "1", "fim": "3"},
                        "note": "30 entra em [2]; fim = (2+1)%4 = 3.",
                        "cells": [
                            {"idx": 0, "val": "livre", "active": False},
                            {"idx": 1, "val": "20", "active": False, "ptrs": ["ini"]},
                            {"idx": 2, "val": "30", "active": True},
                            {"idx": 3, "val": "?", "active": False, "ptrs": ["fim"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"ini": "1", "fim": "0"},
                        "note": "40 entra em [3]; wrap-around leva fim para (3+1)%4 = 0!",
                        "cells": [
                            {"idx": 0, "val": "livre", "active": False, "ptrs": ["fim"]},
                            {"idx": 1, "val": "20", "active": False, "ptrs": ["ini"]},
                            {"idx": 2, "val": "30", "active": False},
                            {"idx": 3, "val": "40", "active": True}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"ini": "1", "fim": "0", "cheia": "(0+1)%4 == 1"},
                        "note": "Sentinela ativa: enq(50) bloqueado para não igualar fim e ini.",
                        "cells": [
                            {"idx": 0, "val": "SENTINELA", "changed": True, "ptrs": ["fim"]},
                            {"idx": 1, "val": "20", "active": False, "ptrs": ["ini"]},
                            {"idx": 2, "val": "30", "active": False},
                            {"idx": 3, "val": "40", "active": False}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-3-10",
        "num": "3.10",
        "title": "Fila Dinâmica por Ponteiros (frente e tras)",
        "pdfRef": "Ziviani Cap. 3 (3.3.2, pp. 191-193); Drozdek 4ª ed. Cap. 4 (4.2, pp. 162-165)",
        "summary": "Implemente filas sem limite prévio de tamanho mantendo dois ponteiros descritores (frente e tras) para garantir inserção e remoção em O(1).",
        "language": "c",
        "conceptHtml": (
            "<p>Em uma lista simplesmente encadeada comum (com apenas <code>head</code>), remover do início é <strong>O(1)</strong>, mas inserir no fim exigiria percorrer toda a lista em <strong>O(n)</strong>. Para que a <strong>Fila Dinâmica</strong> realize ambas as operações em <strong>O(1)</strong>, mantemos uma struct descritora com dois ponteiros: <code>frente</code> (ou <code>ini</code>) e <code>tras</code> (ou <code>fim</code>).</p>"
            "<p>Dois <strong>casos de borda</strong> exigem atenção máxima em C:</p>"
            "<ul>"
            "<li><strong>Inserir na fila vazia:</strong> se <code>f-&gt;tras == NULL</code> (ou <code>f-&gt;frente == NULL</code>), o novo nó passa a ser apontado tanto por <code>frente</code> quanto por <code>tras</code>.</li>"
            "<li><strong>Remover o último nó restante:</strong> ao avançar <code>f-&gt;frente = aux-&gt;prox</code>, se <code>f-&gt;frente</code> se tornar <code>NULL</code>, é obrigatório atribuir também <code>f-&gt;tras = NULL</code> antes/depois de <code>free(aux)</code>, caso contrário <code>tras</code> ficaria como <em>dangling pointer</em>.</li>"
            "</ul>"
        ),
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int dado;
    struct No *prox;
} No;

typedef struct {
    No *frente;
    No *tras;
} FilaDin;

void criar(FilaDin *f) {
    f->frente = NULL;
    f->tras = NULL;
}

int enfileirar(FilaDin *f, int x) {
    No *novo = (No *) malloc(sizeof(No));
    if (novo == NULL) return 0;
    novo->dado = x;
    novo->prox = NULL;
    if (f->tras == NULL) {
        f->frente = novo;
    } else {
        f->tras->prox = novo;
    }
    f->tras = novo;
    return 1;
}

int desenfileirar(FilaDin *f, int *x) {
    if (f->frente == NULL) return 0;
    No *aux = f->frente;
    *x = aux->dado;
    f->frente = aux->prox;
    if (f->frente == NULL) {
        f->tras = NULL; /* Evita dangling pointer ao esvaziar */
    }
    free(aux);
    return 1;
}

int main(void) {
    FilaDin f;
    int val;
    criar(&f);
    enfileirar(&f, 100);
    enfileirar(&f, 200);
    while (desenfileirar(&f, &val)) {
        printf("%d ", val);
    }
    printf("\\n");
    return 0;
}""",
        "logicSteps": [
            "O descritor FilaDin guarda frente (remoção O(1)) e tras (inserção O(1)).",
            "Na primeira inserção (tras == NULL), frente e tras passam a apontar para o novo nó único.",
            "Nas inserções seguintes, tras->prox é conectado ao novo nó e tras avança para o fim.",
            "Ao remover o último nó, frente vira NULL e o if (f->frente == NULL) zera tras para NULL antes da próxima inserção."
        ],
        "pitfall": (
            "Esquecer <code>if (f-&gt;frente == NULL) f-&gt;tras = NULL;</code> ao remover o último nó: na próxima chamada a <code>enfileirar</code>, <code>f-&gt;tras-&gt;prox = novo</code> escreverá em memória já liberada (<em>Use-After-Free</em>)."
        ),
        "memoryDiagram": {
            "caption": "Fila dinâmica com dois nós: frente aponta para o 1º nó (100) e tras aponta para o último (200).",
            "cells": [
                {"idx": 0, "addr": "frente", "val": "0x100", "tag": "FilaDin.frente", "active": True},
                {"idx": 1, "addr": "0x100", "val": "100 | 0x200", "tag": "1º nó"},
                {"idx": 2, "addr": "0x200", "val": "200 | NULL", "tag": "último nó"},
                {"idx": 3, "addr": "tras", "val": "0x200", "tag": "FilaDin.tras", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-10",
                "tabLabel": "Ponteiros frente/tras",
                "badge": "1D • Dinâmica",
                "title": "Inserção na fila vazia e remoção do último nó",
                "desc": "Observe frente e tras sincronizando na entrada do 1º nó e ao esvaziar a fila.",
                "kind": "1d",
                "codeLines": [
                    "criar(&f); // frente=NULL, tras=NULL",
                    "enfileirar(&f, 100);",
                    "enfileirar(&f, 200);",
                    "desenfileirar(&f, &val); // sai 100",
                    "desenfileirar(&f, &val); // sai 200 -> tras=NULL"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"frente": "NULL", "tras": "NULL"},
                        "note": "Fila vazia: ambos os ponteiros nulos.",
                        "cells": [{"idx": 0, "val": "VAZIA (NULL)", "active": False}]
                    },
                    {
                        "line": 1,
                        "vars": {"frente": "0x100", "tras": "0x100"},
                        "note": "1º nó (100) vira frente e tras simultaneamente.",
                        "cells": [{"idx": 0, "addr": "0x100", "val": "100 -> NULL", "active": True, "ptrs": ["frente", "tras"]}]
                    },
                    {
                        "line": 2,
                        "vars": {"frente": "0x100", "tras": "0x200"},
                        "note": "0x100->prox recebe 0x200 e tras avança para 0x200.",
                        "cells": [
                            {"idx": 0, "addr": "0x100", "val": "100 -> 0x200", "active": False, "ptrs": ["frente"]},
                            {"idx": 1, "addr": "0x200", "val": "200 -> NULL", "active": True, "ptrs": ["tras"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"frente": "0x200", "tras": "0x200", "val": "100"},
                        "note": "Remove 0x100; frente e tras agora apontam para 0x200.",
                        "cells": [
                            {"idx": 0, "addr": "0x100", "val": "FREED", "changed": True},
                            {"idx": 1, "addr": "0x200", "val": "200 -> NULL", "active": True, "ptrs": ["frente", "tras"]}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"frente": "NULL", "tras": "NULL", "val": "200"},
                        "note": "Remove 0x200; frente vira NULL e força tras = NULL!",
                        "cells": [
                            {"idx": 0, "addr": "0x200", "val": "FREED", "changed": True}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-3-11",
        "num": "3.11",
        "title": "Fila Duplamente Terminada (Deque)",
        "pdfRef": "Drozdek 4ª ed. Cap. 4 (4.7, pp. 171-175); Cormen 3ª ed. Cap. 10 (10.1, p. 202)",
        "summary": "Generalize pilha e fila com o Deque (Double-Ended Queue), suportando inserções e remoções em ambas as extremidades em O(1).",
        "language": "c",
        "conceptHtml": (
            "<p>Um <strong>Deque</strong> (<em>Double-Ended Queue</em>) é uma estrutura linear que permite inserir e remover elementos tanto no <strong>início (frente)</strong> quanto no <strong>final (trás)</strong>, mantendo todas as quatro operações em <strong>O(1)</strong>.</p>"
            "<p>Por isso, um Deque pode simular tanto uma Pilha quanto uma Fila conforme quais operações sejam restringidas. Suas implementações principais são:</p>"
            "<ul>"
            "<li><strong>Lista Duplamente Encadeada (LDE):</strong> com ponteiros <code>ini</code>, <code>fim</code>, <code>ant</code> e <code>prox</code>, remover do final em O(1) exige o ponteiro <code>ant</code> para recuar <code>fim</code>.</li>"
            "<li><strong>Vetor Circular:</strong> ao recuar <code>ini</code> para inserir na frente em C, não basta escrever <code>(ini - 1) % MAX</code>, pois em C o operador <code>%</code> com dividendo negativo devolve resultado negativo (<code>-1 % 4 == -1</code>). A fórmula segura é <code>ini = (ini - 1 + MAX) % MAX;</code>.</li>"
            "</ul>"
        ),
        "code": """#include <stdio.h>

#define MAX 4

typedef struct {
    int dados[MAX];
    int ini;
    int fim;
    int qtd;
} Deque;

void criar_deque(Deque *d) {
    d->ini = 0;
    d->fim = 0;
    d->qtd = 0;
}

int inserir_frente(Deque *d, int x) {
    if (d->qtd == MAX) return 0;
    d->ini = (d->ini - 1 + MAX) % MAX; /* Soma MAX antes do % */
    d->dados[d->ini] = x;
    d->qtd++;
    return 1;
}

int inserir_tras(Deque *d, int x) {
    if (d->qtd == MAX) return 0;
    d->dados[d->fim] = x;
    d->fim = (d->fim + 1) % MAX;
    d->qtd++;
    return 1;
}

int remover_tras(Deque *d, int *x) {
    if (d->qtd == 0) return 0;
    d->fim = (d->fim - 1 + MAX) % MAX;
    *x = d->dados[d->fim];
    d->qtd--;
    return 1;
}

int main(void) {
    Deque d;
    int x;
    criar_deque(&d);
    inserir_tras(&d, 10);   /* [10] */
    inserir_frente(&d, 5);  /* [5, 10], ini=3 */
    remover_tras(&d, &x);   /* sai 10 */
    printf("Removido de tras: %d | ini=%d\\n", x, d.ini);
    return 0;
}""",
        "logicSteps": [
            "inserir_tras funciona igual à fila circular: grava em dados[fim] e avança fim com (fim + 1) % MAX.",
            "inserir_frente precisa primeiro recuar ini uma posição no sentido anti-horário: (ini - 1 + MAX) % MAX.",
            "Quando ini == 0 e MAX == 4, (0 - 1 + 4) % 4 resulta em 3, posicionando 5 exatamente antes de 10 no anel.",
            "remover_tras recua fim usando a mesma fórmula modular segura antes de ler dados[fim]."
        ],
        "pitfall": (
            "Escrever <code>(ini - 1) % MAX</code> em C quando <code>ini == 0</code>: em C99/C11, <code>-1 % 4</code> avalia para <code>-1</code>, causando acesso fora dos limites em <code>dados[-1]</code>!"
        ),
        "memoryDiagram": {
            "caption": "Deque circular (MAX = 4) após inserir_tras(10) e inserir_frente(5): ini recuou para 3.",
            "cells": [
                {"idx": 0, "addr": "dados[0]", "val": "10", "tag": "inserido atrás"},
                {"idx": 1, "addr": "dados[1]", "val": "?", "tag": "<- fim (livre)"},
                {"idx": 2, "addr": "dados[2]", "val": "?", "tag": "livre"},
                {"idx": 3, "addr": "dados[3]", "val": "5", "tag": "<- ini (inserido na frente!)", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-11",
                "tabLabel": "Deque Circular",
                "badge": "1D • Deque",
                "title": "Inserção na Frente e Remoção Atrás no Deque",
                "desc": "Veja como (ini - 1 + MAX) % MAX evita índice negativo no vetor circular.",
                "kind": "1d",
                "codeLines": [
                    "criar_deque(&d); // ini=0, fim=0, qtd=0",
                    "inserir_tras(&d, 10);",
                    "inserir_frente(&d, 5); // ini=(0-1+4)%4=3",
                    "inserir_frente(&d, 2); // ini=(3-1+4)%4=2",
                    "remover_tras(&d, &x); // fim=(1-1+4)%4=0"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ini": "0", "fim": "0", "qtd": "0"},
                        "note": "Deque vazio.",
                        "cells": [
                            {"idx": 0, "val": "?", "active": False, "ptrs": ["ini", "fim"]},
                            {"idx": 1, "val": "?", "active": False},
                            {"idx": 2, "val": "?", "active": False},
                            {"idx": 3, "val": "?", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ini": "0", "fim": "1", "qtd": "1"},
                        "note": "10 entra em dados[0]; fim = 1.",
                        "cells": [
                            {"idx": 0, "val": "10", "active": True, "ptrs": ["ini"]},
                            {"idx": 1, "val": "?", "active": False, "ptrs": ["fim"]},
                            {"idx": 2, "val": "?", "active": False},
                            {"idx": 3, "val": "?", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ini": "3", "fim": "1", "qtd": "2"},
                        "note": "ini recua para 3 e grava 5. Sequência lógica: [5, 10].",
                        "cells": [
                            {"idx": 0, "val": "10", "active": False},
                            {"idx": 1, "val": "?", "active": False, "ptrs": ["fim"]},
                            {"idx": 2, "val": "?", "active": False},
                            {"idx": 3, "val": "5", "active": True, "ptrs": ["ini"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"ini": "2", "fim": "1", "qtd": "3"},
                        "note": "ini recua para 2 e grava 2. Sequência lógica: [2, 5, 10].",
                        "cells": [
                            {"idx": 0, "val": "10", "active": False},
                            {"idx": 1, "val": "?", "active": False, "ptrs": ["fim"]},
                            {"idx": 2, "val": "2", "active": True, "ptrs": ["ini"]},
                            {"idx": 3, "val": "5", "active": False}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"ini": "2", "fim": "0", "qtd": "2", "x": "10"},
                        "note": "fim recua para 0 e remove 10 de trás. Restam [2, 5].",
                        "cells": [
                            {"idx": 0, "val": "livre", "changed": True, "ptrs": ["fim"]},
                            {"idx": 1, "val": "?", "active": False},
                            {"idx": 2, "val": "2", "active": False, "ptrs": ["ini"]},
                            {"idx": 3, "val": "5", "active": False}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-3-12",
        "num": "3.12",
        "title": "Fila de Prioridade: Conceito e Implementações Simples vs. Heap",
        "pdfRef": "Drozdek 4ª ed. Cap. 4 (4.3, pp. 166-167); Cormen 3ª ed. Cap. 6 (6.5, pp. 143-147)",
        "summary": "Compare implementações simples de Fila de Prioridade (lista ordenada ou não ordenada) com o Heap Binário, analisando os trade-offs assintóticos.",
        "language": "c",
        "conceptHtml": (
            "<p>Em uma <strong>Fila de Prioridade</strong> (<em>Priority Queue</em>), cada elemento possui uma chave de prioridade e a remoção extrai sempre o item de <strong>maior</strong> (max-priority) ou <strong>menor</strong> (min-priority) chave, independentemente da ordem de chegada.</p>"
            "<p>Há um trade-off claro entre as implementações clássicas:</p>"
            "<ul>"
            "<li><strong>Lista/Vetor NÃO ordenado:</strong> inserção <strong>O(1)</strong> no fim, mas extração do máximo exige busca linear em <strong>O(n)</strong>.</li>"
            "<li><strong>Lista/Vetor ordenado:</strong> inserção mantém a ordem deslocando/buscando em <strong>O(n)</strong>, mas extração do máximo na ponta custa <strong>O(1)</strong>.</li>"
            "<li><strong>Heap Binário em vetor (Cormen 6.5):</strong> equilibra ambas as operações em <strong>O(log n)</strong> no pior caso, com consulta ao máximo em <strong>O(1)</strong> — é a estrutura padrão para escalonamento, algoritmo de Dijkstra e Huffman.</li>"
            "</ul>"
        ),
        "code": """#include <stdio.h>

#define MAX 8

typedef struct {
    int chave[MAX];
    int n;
} FilaPrioOrd;

void iniciar(FilaPrioOrd *fp) {
    fp->n = 0;
}

/* Insercao ordenada (decrescente): O(n) */
int inserir(FilaPrioOrd *fp, int prio) {
    if (fp->n == MAX) return 0;
    int i = fp->n - 1;
    while (i >= 0 && fp->chave[i] < prio) {
        fp->chave[i + 1] = fp->chave[i];
        i--;
    }
    fp->chave[i + 1] = prio;
    fp->n++;
    return 1;
}

/* Extracao do maior na extremidade final ou inicial: O(1) */
int extrair_max(FilaPrioOrd *fp, int *saida) {
    if (fp->n == 0) return 0;
    *saida = fp->chave[0];
    for (int i = 1; i < fp->n; i++) {
        fp->chave[i - 1] = fp->chave[i];
    }
    fp->n--;
    return 1;
}

int main(void) {
    FilaPrioOrd fp;
    int top;
    iniciar(&fp);
    inserir(&fp, 15);
    inserir(&fp, 40);
    inserir(&fp, 25);
    extrair_max(&fp, &top);
    printf("Maior prioridade atendida: %d\\n", top);
    return 0;
}""",
        "logicSteps": [
            "Ao inserir em ordem decrescente no vetor, valores menores são deslocados para a direita em O(n).",
            "Se o vetor fosse mantido em ordem crescente (menor em [0], maior em [n-1]), extrair o maior seria O(1) apenas decrementando n.",
            "Em ambos os casos lineares (ordenado ou não), pelo menos uma das operações (inserir ou remover) custa O(n).",
            "O Heap Binário supera essa barreira reduzindo inserção e remoção para O(log n)."
        ],
        "pitfall": (
            "Confundir Fila de Prioridade com Fila FIFO: em uma fila de prioridade, um elemento que acabou de chegar com chave maior passa na frente de todos os elementos anteriores."
        ),
        "memoryDiagram": {
            "caption": "Vetor ordenado crescente [15, 25, 40]: inserção O(n) e extração do máximo no fim em O(1).",
            "cells": [
                {"idx": 0, "addr": "[0]", "val": "15", "tag": "menor prioridade"},
                {"idx": 1, "addr": "[1]", "val": "25", "tag": "intermediário"},
                {"idx": 2, "addr": "[2]", "val": "40", "tag": "maior (sai primeiro)", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-12",
                "tabLabel": "Inserção Ordenada",
                "badge": "1D • Prioridade",
                "title": "Fila de Prioridade por Vetor Ordenado (Decrescente)",
                "desc": "Acompanhe a inserção de 15, 40 e 25 mantendo o maior elemento em chave[0].",
                "kind": "1d",
                "codeLines": [
                    "inserir(&fp, 15);",
                    "inserir(&fp, 40);",
                    "inserir(&fp, 25);",
                    "extrair_max(&fp, &top);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "1", "prio": "15"},
                        "note": "Insere 15 em [0].",
                        "cells": [{"idx": 0, "val": "15", "active": True}]
                    },
                    {
                        "line": 1,
                        "vars": {"n": "2", "prio": "40"},
                        "note": "40 > 15: desloca 15 para [1] e insere 40 em [0].",
                        "cells": [
                            {"idx": 0, "val": "40", "active": True},
                            {"idx": 1, "val": "15", "changed": True}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"n": "3", "prio": "25"},
                        "note": "25 > 15 e < 40: desloca 15 para [2] e insere 25 em [1].",
                        "cells": [
                            {"idx": 0, "val": "40", "active": False},
                            {"idx": 1, "val": "25", "active": True},
                            {"idx": 2, "val": "15", "changed": True}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"n": "2", "top": "40"},
                        "note": "Extrai a maior prioridade (40) e reorganiza [25, 15].",
                        "cells": [
                            {"idx": 0, "val": "25", "active": True},
                            {"idx": 1, "val": "15", "active": False}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-3-13",
        "num": "3.13",
        "title": "Simulando Uma Fila com Duas Pilhas (e Pilha com Duas Filas)",
        "pdfRef": "Cormen 3ª ed. Cap. 10 (10.1 Exercícios, pp. 201-202)",
        "summary": "Construa uma Fila FIFO utilizando duas Pilhas LIFO com custo O(1) amortizado e compreenda a construção inversa de Pilha com duas Filas.",
        "language": "c",
        "conceptHtml": (
            "<p>Um exercício clássico de Cormen (Seção 10.1) pede para implementar uma <strong>Fila com duas Pilhas</strong> (<code>P_in</code> e <code>P_out</code>). Como desempilhar uma pilha e empilhar em outra inverte a ordem dos elementos, o par de inversões restaura o comportamento <strong>FIFO</strong>:</p>"
            "<ul>"
            "<li><strong><code>enfileirar(x)</code>:</strong> sempre faz <code>push(P_in, x)</code> em tempo <strong>O(1)</strong>.</li>"
            "<li><strong><code>desenfileirar()</code>:</strong> se <code>P_out</code> estiver vazia, transfere todos os elementos de <code>P_in</code> para <code>P_out</code> (invertendo a ordem para que o mais antigo fique no topo de <code>P_out</code>) e então dá <code>pop(P_out)</code>.</li>"
            "</ul>"
            "<p><strong>Análise amortizada:</strong> embora uma remoção isolada que dispara a transferência custe O(n), cada elemento é empilhado em <code>P_in</code> uma vez, transferido para <code>P_out</code> no máximo uma vez e removido de <code>P_out</code> uma vez — resultando em custo <strong>O(1) amortizado</strong> por operação.</p>"
            "<p>Já para simular uma <strong>Pilha com duas Filas</strong> (<code>F1</code> e <code>F2</code>), pelo menos uma das operações (<code>push</code> ou <code>pop</code>) custa <strong>O(n)</strong> no pior caso e amortizado, pois é necessário rotacionar <code>n - 1</code> elementos entre as filas a cada inserção ou remoção.</p>"
        ),
        "code": """#include <stdio.h>

#define MAX 16

typedef struct {
    int in[MAX], topIn;
    int out[MAX], topOut;
} Fila2Pilhas;

void criar(Fila2Pilhas *f) {
    f->topIn = -1;
    f->topOut = -1;
}

void enfileirar(Fila2Pilhas *f, int x) {
    if (f->topIn < MAX - 1) f->in[++f->topIn] = x;
}

int desenfileirar(Fila2Pilhas *f, int *x) {
    if (f->topOut == -1) {
        while (f->topIn >= 0) {
            f->out[++f->topOut] = f->in[f->topIn--];
        }
    }
    if (f->topOut == -1) return 0;
    *x = f->out[f->topOut--];
    return 1;
}

int main(void) {
    Fila2Pilhas f;
    int v;
    criar(&f);
    enfileirar(&f, 1);
    enfileirar(&f, 2);
    desenfileirar(&f, &v); /* transfere [2,1] -> out=[2,1], sai 1 */
    printf("1o dequeued: %d\\n", v);
    enfileirar(&f, 3);     /* vai para in sem mexer em out */
    desenfileirar(&f, &v); /* sai 2 direto de out em O(1)! */
    printf("2o dequeued: %d\\n", v);
    return 0;
}""",
        "logicSteps": [
            "Novas inserções vão sempre para a pilha de entrada (in) em O(1).",
            "A transferência de in para out só acontece quando out está completamente vazia.",
            "Transferir enquanto out ainda tiver itens corromperia a ordem FIFO, colocando elementos novos acima dos antigos.",
            "No exemplo, 1 e 2 são transferidos juntos no primeiro desenfileirar; o segundo desenfileirar apenas faz pop em out em O(1)."
        ],
        "pitfall": (
            "Despejar <code>P_in</code> em <code>P_out</code> quando <code>P_out</code> ainda não está vazia, ou devolver tudo para <code>P_in</code> após cada <code>desenfileirar</code>: a primeira quebra a ordem FIFO e a segunda destrói a complexidade O(1) amortizada, degradando para O(n²)."
        ),
        "memoryDiagram": {
            "caption": "Estado após enfileirar(1), enfileirar(2), desenfileirar()->1 e enfileirar(3).",
            "cells": [
                {"idx": 0, "addr": "P_in", "val": "[3]", "tag": "entradas recentes"},
                {"idx": 1, "addr": "P_out", "val": "[2] (topo)", "tag": "próximo FIFO a sair!", "active": True}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-13",
                "tabLabel": "2 Pilhas -> Fila",
                "badge": "1D • Amortizado",
                "title": "Transferência preguiçosa entre P_in e P_out",
                "desc": "Veja como a transferência só ocorre quando P_out esvazia.",
                "kind": "1d",
                "codeLines": [
                    "enq(1); enq(2); // in=[1,2], out=[]",
                    "deq() -> transfere in para out -> pop(out)=1",
                    "enq(3); // in=[3], out=[2]",
                    "deq() -> out nao vazia! pop(out)=2",
                    "deq() -> out vazia! transfere 3 -> pop(out)=3"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"P_in": "[1, 2]", "P_out": "[]", "saida": "-"},
                        "note": "1 e 2 empilhados em P_in (2 no topo).",
                        "cells": [
                            {"idx": 0, "addr": "P_in", "val": "1, 2", "active": True},
                            {"idx": 1, "addr": "P_out", "val": "vazia", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"P_in": "[]", "P_out": "[2]", "saida": "1"},
                        "note": "P_out vazia -> transfere 2 depois 1 para P_out; pop retorna 1.",
                        "cells": [
                            {"idx": 0, "addr": "P_in", "val": "vazia", "active": False},
                            {"idx": 1, "addr": "P_out", "val": "2 (topo)", "changed": True}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"P_in": "[3]", "P_out": "[2]", "saida": "-"},
                        "note": "enq(3) empilha direto em P_in sem tocar em P_out.",
                        "cells": [
                            {"idx": 0, "addr": "P_in", "val": "3", "active": True},
                            {"idx": 1, "addr": "P_out", "val": "2 (topo)", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"P_in": "[3]", "P_out": "[]", "saida": "2"},
                        "note": "P_out ainda tinha 2: remove 2 em O(1) sem transferir P_in!",
                        "cells": [
                            {"idx": 0, "addr": "P_in", "val": "3", "active": False},
                            {"idx": 1, "addr": "P_out", "val": "vazia", "changed": True}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"P_in": "[]", "P_out": "[]", "saida": "3"},
                        "note": "Agora P_out está vazia -> transfere 3 e remove 3.",
                        "cells": [
                            {"idx": 0, "addr": "P_in", "val": "vazia", "active": False},
                            {"idx": 1, "addr": "P_out", "val": "vazia", "active": True}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-3-14",
        "num": "3.14",
        "title": "Aplicações em Sistemas Reais (Buffers, Escalonamento, BFS)",
        "pdfRef": "Drozdek 4ª ed. Cap. 4 (4.2, pp. 162-166)",
        "summary": "Conecte o TAD Fila a aplicações fundamentais de computação: buffers circulares de I/O, escalonamento Round-Robin de CPU e Busca em Largura (BFS).",
        "language": "c",
        "conceptHtml": (
            "<p>A disciplina FIFO está no coração de sistemas operacionais, redes e algoritmos de grafos:</p>"
            "<ul>"
            "<li><strong>Buffers circulares (I/O e streaming):</strong> teclado, placas de rede, spools de impressão e players de áudio usam filas circulares produtor-consumidor para absorver diferenças de velocidade entre quem gera e quem processa dados.</li>"
            "<li><strong>Escalonamento Round-Robin:</strong> o sistema operacional coloca processos prontos em uma fila circular e concede um <em>quantum</em> de tempo a cada um; se não terminar, o processo volta para o <code>fim</code> da fila.</li>"
            "<li><strong>Busca em Largura (BFS — <em>Breadth-First Search</em>):</strong> ao explorar árvores por níveis ou grafos em menor número de arestas, uma fila garante que todos os vértices à distância <em>d</em> sejam visitados antes de qualquer vértice à distância <em>d + 1</em>.</li>"
            "</ul>"
        ),
        "code": """#include <stdio.h>

typedef struct {
    int id;
    int restante;
} Processo;

int main(void) {
    Processo fila[8] = {{1, 5}, {2, 3}};
    int ini = 0, fim = 2, qtd = 2, quantum = 2, tempo = 0;

    while (qtd > 0) {
        Processo p = fila[ini];
        ini = (ini + 1) % 8;
        qtd--;

        int uso = p.restante < quantum ? p.restante : quantum;
        tempo += uso;
        p.restante -= uso;
        printf("t=%d: P%d executou %d (resta %d)\\n", tempo, p.id, uso, p.restante);

        if (p.restante > 0) {
            fila[fim] = p;
            fim = (fim + 1) % 8;
            qtd++;
        }
    }
    return 0;
}""",
        "logicSteps": [
            "Cada processo é retirado da frente da fila circular para receber até quantum = 2 unidades de CPU.",
            "Se ainda restar tempo de execução (p.restante > 0), o processo é reenfileirado no fim da fila.",
            "P1 executa 2 (resta 3) e volta para o fim; P2 executa 2 (resta 1) e volta após P1.",
            "O ciclo garante justiça (sem starvation) entre processos prontos usando apenas operações O(1) de fila."
        ],
        "pitfall": (
            "Usar uma Pilha no lugar de uma Fila na BFS ou no Round-Robin: com pilha, o algoritmo realiza DFS (profundidade) na busca e provoca inanição (<em>starvation</em>) dos processos antigos no escalonamento."
        ),
        "memoryDiagram": {
            "caption": "Escalonamento Round-Robin (quantum = 2): P1 e P2 alternam-se na fila circular até concluir.",
            "cells": [
                {"idx": 0, "addr": "t=0..2", "val": "P1 (resta 3)", "tag": "reenfileirado", "active": True},
                {"idx": 1, "addr": "t=2..4", "val": "P2 (resta 1)", "tag": "reenfileirado"},
                {"idx": 2, "addr": "t=4..6", "val": "P1 (resta 1)", "tag": "reenfileirado"},
                {"idx": 3, "addr": "t=6..7", "val": "P2 conclui", "tag": "sai da fila"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-14",
                "tabLabel": "Round-Robin",
                "badge": "1D • Sistemas",
                "title": "Simulação Round-Robin (P1=5, P2=3, quantum=2)",
                "desc": "Acompanhe os processos sendo atendidos e reenfileirados em fila circular.",
                "kind": "1d",
                "codeLines": [
                    "inicio: fila = [P1(5), P2(3)]",
                    "t=2: P1 usa 2 -> resta 3 -> reenfileira",
                    "t=4: P2 usa 2 -> resta 1 -> reenfileira",
                    "t=6: P1 usa 2 -> resta 1 -> reenfileira",
                    "t=7: P2 usa 1 -> conclui!"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"tempo": "0", "executando": "-"},
                        "note": "Fila inicial pronta com P1(5) na frente e P2(3) atrás.",
                        "cells": [
                            {"idx": 0, "val": "P1(5)", "active": True},
                            {"idx": 1, "val": "P2(3)", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"tempo": "2", "executando": "P1"},
                        "note": "P1 consome 2u, resta 3 e volta para trás de P2.",
                        "cells": [
                            {"idx": 0, "val": "P2(3)", "active": True},
                            {"idx": 1, "val": "P1(3)", "changed": True}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"tempo": "4", "executando": "P2"},
                        "note": "P2 consome 2u, resta 1 e volta para trás de P1.",
                        "cells": [
                            {"idx": 0, "val": "P1(3)", "active": True},
                            {"idx": 1, "val": "P2(1)", "changed": True}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"tempo": "6", "executando": "P1"},
                        "note": "P1 consome 2u, resta 1 e volta para trás de P2.",
                        "cells": [
                            {"idx": 0, "val": "P2(1)", "active": True},
                            {"idx": 1, "val": "P1(1)", "changed": True}
                        ]
                    },
                    {
                        "line": 4,
                        "vars": {"tempo": "7", "executando": "P2"},
                        "note": "P2 consome 1u restante e encerra; resta apenas P1(1).",
                        "cells": [
                            {"idx": 0, "val": "P1(1)", "active": True}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-3-15",
        "num": "3.15",
        "title": "Comparativo Pilha vs. Fila vs. Deque e Erros Clássicos em C",
        "pdfRef": "Ziviani Cap. 3 (3.2-3.3, pp. 171-193)",
        "summary": "Consolide os critérios de escolha entre Pilha, Fila, Deque e Fila de Prioridade e revise os bugs mais cobrados em provas de implementação em C.",
        "language": "c",
        "conceptHtml": (
            "<p>Para escolher o TAD correto em prova ou projeto, avalie a regra de acesso exigida pelo problema:</p>"
            "<ul>"
            "<li><strong>Pilha (LIFO):</strong> desfazer/refazer (Undo), validação de parênteses, avaliação RPN, DFS iterativo e recursão — tudo em <strong>O(1)</strong>.</li>"
            "<li><strong>Fila (FIFO):</strong> buffers, Round-Robin, impressão e BFS por níveis — <strong>O(1)</strong> em vetor circular ou lista encadeada com <code>frente</code> e <code>tras</code>.</li>"
            "<li><strong>Deque:</strong> janelas deslizantes (<em>sliding window</em>), algoritmos 0-1 BFS e escalonadores <em>work-stealing</em> — <strong>O(1)</strong> nas duas pontas.</li>"
            "<li><strong>Fila de Prioridade:</strong> seleção contínua do maior/menor elemento (Dijkstra, Huffman, eventos por timestamp) — <strong>O(log n)</strong> com Heap Binário.</li>"
            "</ul>"
            "<p><strong>Checklist anti-bug em C:</strong> sempre checar <code>vazia</code> antes de remover/consultar; checar <code>cheia</code>/<code>malloc == NULL</code> antes de inserir; usar <code>(i + 1) % MAX</code> e <code>(i - 1 + MAX) % MAX</code>; atualizar <code>tras = NULL</code> ao esvaziar fila dinâmica; e liberar todos os nós em <code>destruir</code> antes de encerrar.</p>"
        ),
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int dado;
    struct No *prox;
} No;

/* Funcao de limpeza segura (evita Use-After-Free e Memory Leak) */
void liberar_nos(No *inicio) {
    while (inicio != NULL) {
        No *prox = inicio->prox;
        free(inicio);
        inicio = prox;
    }
}

int main(void) {
    int ini = 0, max = 4;
    int errado = (ini - 1) % max;
    int seguro = (ini - 1 + max) % max;
    printf("Modulo negativo em C: %d | Seguro: %d\\n", errado, seguro);
    liberar_nos(NULL);
    return 0;
}""",
        "logicSteps": [
            "Em C, o operador % preserva o sinal do dividendo: (-1) % 4 resulta em -1 e jamais em 3.",
            "Somar max antes de aplicar % garante dividendo não negativo e índice válido em [0, max - 1].",
            "Na destruição de pilhas ou filas dinâmicas, salvar inicio->prox antes de free(inicio) elimina Use-After-Free.",
            "Padronizar funções de criação, consulta segura e destruição torna o TAD reutilizável e livre de vazamentos."
        ],
        "pitfall": (
            "Não implementar a função <code>destruir</code> em pilhas e filas dinâmicas alocadas repetidamente dentro de laços: embora cada operação seja O(1), os nós órfãos acumulam <em>memory leak</em> contínuo na Heap."
        ),
        "memoryDiagram": {
            "caption": "Resumo das extremidades ativas em cada TAD linear.",
            "cells": [
                {"idx": 0, "addr": "Pilha", "val": "topo (in & out)", "tag": "LIFO O(1)", "active": True},
                {"idx": 1, "addr": "Fila", "val": "tras(in) / frente(out)", "tag": "FIFO O(1)"},
                {"idx": 2, "addr": "Deque", "val": "frente & tras (ambos)", "tag": "Duas pontas O(1)"},
                {"idx": 3, "addr": "Prio", "val": "maior/menor chave", "tag": "Heap O(log n)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-3-15",
                "tabLabel": "Checklist C",
                "badge": "1D • Bugs C",
                "title": "Comparando índice negativo vs recuo modular seguro",
                "desc": "Veja por que (ini - 1 + MAX) % MAX previne acesso inválido em C.",
                "kind": "1d",
                "codeLines": [
                    "ini = 0; MAX = 4;",
                    "errado = (ini - 1) % MAX; // -1!",
                    "seguro = (ini - 1 + MAX) % MAX; // 3!"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ini": "0", "MAX": "4"},
                        "note": "Cursor posicionado no índice 0 do buffer.",
                        "cells": [
                            {"idx": 0, "val": "A", "active": True, "ptrs": ["ini"]},
                            {"idx": 1, "val": "B", "active": False},
                            {"idx": 2, "val": "-", "active": False},
                            {"idx": 3, "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"errado": "-1", "status": "SEGFAULT / LIXO"},
                        "note": "(-1) % 4 em C dá -1: v[-1] invade memória antes do vetor!",
                        "cells": [
                            {"idx": 0, "val": "A", "changed": True},
                            {"idx": 1, "val": "B", "active": False},
                            {"idx": 2, "val": "-", "active": False},
                            {"idx": 3, "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"seguro": "3", "status": "INDICE VALIDO"},
                        "note": "(0 - 1 + 4) % 4 == 3 % 4 == 3: wrap-around correto!",
                        "cells": [
                            {"idx": 0, "val": "A", "active": False},
                            {"idx": 1, "val": "B", "active": False},
                            {"idx": 2, "val": "-", "active": False},
                            {"idx": 3, "val": "NOVO", "active": True, "ptrs": ["ini"]}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQS_ED3 = [
    {
        "id": "ed-pf-q1",
        "category": "ed-pilhas-filas",
        "subtopic": "3.1 Conceito LIFO",
        "level": "Básico",
        "title": "Sequência resultante de operações LIFO",
        "stem": "Em uma pilha inicialmente vazia, executam-se em ordem: push(10), push(20), pop(), push(30), push(40), pop(), pop(). Qual é a sequência exata de valores retornados pelos três pop()?",
        "options": [
            "10, 20, 30",
            "20, 30, 40",
            "20, 40, 30",
            "40, 30, 20",
            "10, 40, 30"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: o 1º pop() remove 20, e após push(30) e push(40), os dois últimos removem 40 e depois 30.",
        "steps": [
            "push(10), push(20) -> pilha [10, 20].",
            "pop() -> retorna 20; pilha fica [10].",
            "push(30), push(40) -> pilha [10, 30, 40].",
            "Dois pop() consecutivos retornam 40 e depois 30."
        ],
        "optionExplanations": [
            "Incorreta: trata a pilha como se fosse uma fila FIFO.",
            "Incorreta: inverte a ordem de saída entre 30 e 40.",
            "Correta: seguindo LIFO, sai 20, depois 40 e depois 30.",
            "Incorreta: 20 já havia sido desempilhado antes de 30 e 40 entrarem.",
            "Incorreta: 10 permanece na base da pilha até o fim."
        ]
    },
    {
        "id": "ed-pf-q2",
        "category": "ed-pilhas-filas",
        "subtopic": "3.1 TAD Pilha",
        "level": "Básico",
        "title": "Operação peek / topo sem remoção",
        "stem": "Qual a diferença fundamental entre as operações desempilhar (pop) e consultar topo (peek/top) no TAD Pilha?",
        "options": [
            "pop altera o estado da pilha decrementando o topo, enquanto peek apenas lê o elemento do topo em O(1) sem removê-lo.",
            "peek remove o elemento da base da pilha e pop remove do topo.",
            "peek tem complexidade O(n) porque percorre do índice 0 até topo.",
            "pop pode ser chamado em pilha vazia retornando 0 sem erro; peek sempre aborta.",
            "Não há diferença: ambas decrementam o índice topo."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: pop remove e altera a pilha; peek apenas inspeciona o elemento do topo em O(1).",
        "steps": [
            "O TAD Pilha separa consulta (peek/top) de modificação (pop).",
            "Ambas acessam apenas a extremidade topo em tempo constante O(1)."
        ],
        "optionExplanations": [
            "Correta: peek é operação somente-leitura no topo; pop remove o item.",
            "Incorreta: pilha nunca remove pela base.",
            "Incorreta: com índice ou ponteiro topo direto, peek é O(1).",
            "Incorreta: ambas exigem pilha não vazia (pré-condição contra underflow).",
            "Incorreta: peek não modifica o contador/ponteiro de topo."
        ]
    },
    {
        "id": "ed-pf-q3",
        "category": "ed-pilhas-filas",
        "subtopic": "3.2 Pilha Estática",
        "level": "Básico",
        "title": "Convenção topo = -1 vs topo = 0 (Ziviani)",
        "stem": "Em uma pilha estática declarada com vetor int item[10]; segundo a convenção de Ziviani (topo inicializado em 0 indicando a próxima posição livre), quais expressões testam corretamente se a pilha está vazia e cheia, respectivamente?",
        "options": [
            "topo == -1 e topo == 9",
            "topo == 0 e topo == 9",
            "topo == -1 e topo == 10",
            "topo == 1 e topo == 10",
            "topo == 0 e topo == 10"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: na convenção de Ziviani, topo começa em 0 (vazia) e atinge MAX = 10 quando cheia.",
        "steps": [
            "Com topo indicando a próxima posição livre, ao inserir 10 elementos nos índices 0..9, topo é incrementado até 10.",
            "Logo vazia equivale a topo == 0 e cheia equivale a topo == 10 (MAX)."
        ],
        "optionExplanations": [
            "Incorreta: essa é a convenção em que topo começa em -1.",
            "Incorreta: se cheia fosse topo == 9, a última posição item[9] ficaria inutilizada.",
            "Incorreta: mistura início -1 com limite 10, gerando escrita em item[10].",
            "Incorreta: topo == 1 indicaria 1 elemento presente, não pilha vazia.",
            "Correta: topo == 0 significa 0 itens (vazia) e topo == 10 significa 10 itens (cheia)."
        ]
    },
    {
        "id": "ed-pf-q4",
        "category": "ed-pilhas-filas",
        "subtopic": "3.2 Overflow e Underflow",
        "level": "Intermediário",
        "title": "Rastreando pilha estática com falha de Overflow",
        "stem": "Considere uma pilha estática de capacidade MAX = 3 e topo inicialmente -1. Executam-se: push(5), push(8), pop(), push(1), push(4), push(9). Qual será o conteúdo válido final da pilha (da base ao topo) e o valor de topo?",
        "code": "MAX = 3, topo = -1",
        "options": [
            "[5, 1, 4], topo = 2 (push(9) causa Overflow)",
            "[5, 1, 9], topo = 2 (4 foi sobrescrito)",
            "[5, 8, 1], topo = 2 (push(4) causa Overflow)",
            "[8, 1, 4], topo = 2",
            "[5, 1, 4, 9], topo = 3"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: após pop() remove 8, entram 1 e 4 preenchendo os 3 espaços [5, 1, 4] com topo = 2; push(9) é rejeitado.",
        "steps": [
            "push(5), push(8) -> [5, 8], topo=1.",
            "pop() -> remove 8 -> [5], topo=0.",
            "push(1), push(4) -> [5, 1, 4], topo=2 (MAX - 1).",
            "push(9) detecta topo == MAX - 1 e falha por Stack Overflow."
        ],
        "optionExplanations": [
            "Correta: os elementos válidos são 5, 1 e 4 com topo = 2.",
            "Incorreta: push em pilha cheia não sobrescreve o topo existente; retorna erro de overflow.",
            "Incorreta: 8 foi removido no pop().",
            "Incorreta: 5 permaneceu na base e 8 saiu.",
            "Incorreta: vetor de tamanho 3 não possui índice 3."
        ]
    },
    {
        "id": "ed-pf-q5",
        "category": "ed-pilhas-filas",
        "subtopic": "3.3 Pilha Dinâmica",
        "level": "Intermediário",
        "title": "Ordem segura de ponteiros no pop encadeado",
        "stem": "Em uma pilha dinâmica por lista encadeada com descritor PilhaDin *p (campo No *topo), qual sequência de instruções em C realiza o desempilhamento sem causar Use-After-Free nem vazamento de memória?",
        "options": [
            "free(p->topo); p->topo = p->topo->prox;",
            "p->topo = p->topo->prox; free(p->topo);",
            "No *aux = p->topo; p->topo = aux->prox; free(aux);",
            "No *aux = p->topo; free(aux); p->topo = aux->prox;",
            "p->topo = NULL; free(p->topo);"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: salva p->topo em aux, avança p->topo = aux->prox e só depois libera aux com free(aux).",
        "steps": [
            "Primeiro guardamos o endereço do nó a liberar em No *aux = p->topo.",
            "Depois atualizamos p->topo = aux->prox e somente por último chamamos free(aux)."
        ],
        "optionExplanations": [
            "Incorreta: lê p->topo->prox após free(p->topo) (Use-After-Free).",
            "Incorreta: libera o novo topo em vez do nó removido, vazando o antigo topo e corrompendo a pilha.",
            "Correta: preserva o ponteiro do nó antigo em aux, avança topo com segurança e libera aux.",
            "Incorreta: chama free(aux) antes de ler aux->prox, causando Use-After-Free.",
            "Incorreta: zera p->topo para NULL antes de liberar, transformando free(NULL) em no-op e vazando todos os nós."
        ]
    },
    {
        "id": "ed-pf-q6",
        "category": "ed-pilhas-filas",
        "subtopic": "3.3 Pilha Dinâmica",
        "level": "Básico",
        "title": "Complexidade de push e pop em pilha encadeada",
        "stem": "Na implementação de pilha por lista simplesmente encadeada (com ponteiro topo apontando para o primeiro nó), quais são as complexidades de tempo de pior caso de push e pop?",
        "options": [
            "O(n) para push e O(1) para pop.",
            "O(1) para push e O(n) para pop.",
            "O(n) para ambos.",
            "O(1) para ambos.",
            "O(log n) para push e O(1) para pop."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: ambas inserem e removem diretamente no primeiro nó (topo), sem percorrer a lista.",
        "steps": [
            "push aloca 1 nó e ajusta novo->prox = topo; topo = novo em número fixo de passos.",
            "pop avança topo = topo->prox e libera 1 nó em número fixo de passos."
        ],
        "optionExplanations": [
            "Incorreta: não há travessia até o fim da lista porque inserimos no início.",
            "Incorreta: pop também atua apenas no primeiro nó.",
            "Incorreta: nenhuma operação percorre os n nós.",
            "Correta: inserção e remoção na cabeça da lista encadeada são O(1).",
            "Incorreta: não há busca binária ou árvore envolvida."
        ]
    },
    {
        "id": "ed-pf-q7",
        "category": "ed-pilhas-filas",
        "subtopic": "3.4 Balanceamento de Delimitadores",
        "level": "Básico",
        "title": "Limitação de contador simples vs Pilha",
        "stem": "Qual das expressões abaixo seria erroneamente aceita por um algoritmo que apenas conta aberturas e fechamentos sem pilha, mas é corretamente REJEITADA pelo algoritmo com pilha?",
        "options": [
            "\"((a + b))\"",
            "\"([a + b])\"",
            "\"([a + b)]\"",
            "\"(a + b]\"",
            "\"((a + b)\""
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: \"([a + b)]\" possui 1 '(', 1 ')', 1 '[' e 1 ']', enganando contadores independentes, mas falha na pilha ao fechar ')' sobre '['.",
        "steps": [
            "Na expressão \"([a + b)]\", há um par de () e um par de [] em quantidades exatas.",
            "Porém a ordem de fechamento viola LIFO: ao ler ')', o topo da pilha contém '[' e não '('."
        ],
        "optionExplanations": [
            "Incorreta: expressão válida.",
            "Incorreta: expressão válida.",
            "Correta: os contadores zeram (1 '(' = 1 ')', 1 '[' = 1 ']'), mas a pilha detecta o cruzamento inválido.",
            "Incorreta: contadores independentes de '(' e '[' já detectariam erro de contagem nesta.",
            "Incorreta: um contador simples de '(' já acusaria saldo 1 != 0."
        ]
    },
    {
        "id": "ed-pf-q8",
        "category": "ed-pilhas-filas",
        "subtopic": "3.5 Expressões RPN",
        "level": "Intermediário",
        "title": "Avaliação de expressão pós-fixa com subtração e divisão",
        "stem": "Qual é o resultado da avaliação da expressão pós-fixa (RPN): 8 2 / 3 1 - * ?",
        "options": [
            "0",
            "8",
            "4",
            "-8",
            "2"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: 8 / 2 = 4; 3 - 1 = 2; 4 * 2 = 8.",
        "steps": [
            "8, 2 -> '/' calcula 8 / 2 = 4 e empilha 4.",
            "3, 1 -> '-' calcula 3 - 1 = 2 e empilha 2. Pilha agora tem [4, 2].",
            "'*' calcula 4 * 2 = 8."
        ],
        "optionExplanations": [
            "Incorreta: erro de cálculo ou subestimativa.",
            "Correta: (8 / 2) * (3 - 1) = 4 * 2 = 8.",
            "Incorreta: (8 / 2) dá 4, mas falta multiplicar por (3 - 1) = 2.",
            "Incorreta: inverter a ordem em 3 1 - daria 1 - 3 = -2, gerando -8 (erro clássico de pop!).",
            "Incorreta: 2 é apenas o resultado parcial de 3 - 1."
        ]
    },
    {
        "id": "ed-pf-q9",
        "category": "ed-pilhas-filas",
        "subtopic": "3.5 Conversão Infixa para Pós-Fixa",
        "level": "Intermediário",
        "title": "Conversão de expressão infixa para RPN",
        "stem": "Qual é a forma pós-fixa (RPN) equivalente à expressão infixa A + B * C - D?",
        "options": [
            "A B + C * D -",
            "A B C * + D -",
            "A B C + * D -",
            "A B C D - * +",
            "A + B * C - D"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: * tem maior precedência que + e -, portanto B C * ocorre antes da soma com A e da subtração de D.",
        "steps": [
            "Saída recebe A, B, C; * tem precedência sobre +, logo B C * é montado primeiro, seguido por + -> A B C * +.",
            "Ao ler '-', como + já estava no topo com mesma precedência, + sai antes de '-' entrar, finalizando com A B C * + D -."
        ],
        "optionExplanations": [
            "Incorreta: corresponderia a (A + B) * C - D.",
            "Correta: ((A + (B * C)) - D) equivale a A B C * + D -.",
            "Incorreta: corresponderia a A * (B + C) - D.",
            "Incorreta: corresponderia a A + B * (C - D).",
            "Incorreta: esta é a própria expressão infixa."
        ]
    },
    {
        "id": "ed-pf-q10",
        "category": "ed-pilhas-filas",
        "subtopic": "3.6 Call Stack e Recursão",
        "level": "Básico",
        "title": "Papel da pilha na execução de sub-rotinas",
        "stem": "Quando uma função f() chama g(), que por sua vez chama h(), em que ordem os registros de ativação (stack frames) são removidos da Call Stack?",
        "options": [
            "f(), depois g(), depois h().",
            "g(), depois h(), depois f().",
            "h(), depois g(), depois f().",
            "Simultaneamente ao fim de main().",
            "Depende do tamanho em bytes das variáveis locais."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: como os frames são empilhados na ordem f -> g -> h, eles retornam na ordem inversa h -> g -> f (LIFO).",
        "steps": [
            "f empilha frame(f), chama g que empilha frame(g), que chama h que empilha frame(h).",
            "Ao concluir, h desempilha primeiro devolvendo o controle a g, que depois devolve a f."
        ],
        "optionExplanations": [
            "Incorreta: essa seria a ordem FIFO de entrada, impossível na execução síncrona.",
            "Incorreta: g() está pausada aguardando o retorno de h().",
            "Correta: a Call Stack segue estritamente o princípio LIFO.",
            "Incorreta: cada frame é liberado imediatamente quando sua função retorna.",
            "Incorreta: a ordem de retorno independe do tamanho do frame."
        ]
    },
    {
        "id": "ed-pf-q11",
        "category": "ed-pilhas-filas",
        "subtopic": "3.6 Backtracking Iterativo",
        "level": "Intermediário",
        "title": "Substituição de recursão por pilha explícita",
        "stem": "Ao converter um algoritmo recursivo de busca em labirinto (backtracking) em uma versão iterativa em C, por que se utiliza uma Pilha explícita e qual estrutura evita ciclos?",
        "options": [
            "A pilha simula os ramos pendentes de exploração em profundidade e uma matriz/marcador de visitados impede revisitar células.",
            "A pilha garante sempre o menor caminho em número de passos sem precisar de visitados.",
            "Uma fila seria idêntica à pilha, pois ambas exploram o mesmo ramo até o fim primeiro.",
            "A pilha explícita executa sem memória RAM adicional, usando apenas registradores da CPU.",
            "Não é possível simular backtracking iterativamente sem usar ponteiros para funções."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: a pilha guarda bifurcações pendentes (DFS) e o controle de visitados evita loops infinitos.",
        "steps": [
            "A pilha explícita substitui os frames da recursão armazenando as coordenadas candidatas.",
            "Marcar cada célula ao visitá-la garante que o algoritmo termine mesmo se o labirinto contiver laços."
        ],
        "optionExplanations": [
            "Correta: combina exploração em profundidade (pilha) com prevenção de ciclos (visitados).",
            "Incorreta: DFS com pilha não garante caminho mínimo (quem garante em grafos sem peso é BFS com fila).",
            "Incorreta: fila faz busca em largura (nível a nível), não em profundidade.",
            "Incorreta: a pilha explícita ocupa memória na Stack ou Heap do programa.",
            "Incorreta: basta empilhar structs com estados ou coordenadas."
        ]
    },
    {
        "id": "ed-pf-q12",
        "category": "ed-pilhas-filas",
        "subtopic": "3.7 Conceito FIFO",
        "level": "Básico",
        "title": "Rastreio de operações FIFO básicas",
        "stem": "Em uma fila inicialmente vazia, realizam-se: enqueue(A), enqueue(B), dequeue(), enqueue(C), enqueue(D), dequeue(). Qual elemento está na frente da fila após essas operações?",
        "options": [
            "A",
            "B",
            "C",
            "D",
            "A fila está vazia"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: A sai no 1º dequeue e B sai no 2º dequeue, restando C na frente e D atrás.",
        "steps": [
            "enqueue(A), enqueue(B) -> [A, B].",
            "dequeue() remove A -> [B].",
            "enqueue(C), enqueue(D) -> [B, C, D].",
            "dequeue() remove B -> [C, D]. Logo C está na frente."
        ],
        "optionExplanations": [
            "Incorreta: A foi o primeiro a sair.",
            "Incorreta: B foi removido no segundo dequeue().",
            "Correta: restam C (frente) e D (trás).",
            "Incorreta: D está no final da fila, não na frente.",
            "Incorreta: entraram 4 elementos e saíram 2."
        ]
    },
    {
        "id": "ed-pf-q13",
        "category": "ed-pilhas-filas",
        "subtopic": "3.8 Fila Linear e Deslocamento",
        "level": "Básico",
        "title": "Falso overflow e custo do shift na fila em vetor",
        "stem": "Qual é a desvantagem principal de implementar uma fila em vetor fixo deslocando todos os elementos restantes uma posição à esquerda a cada remoção (v[i-1] = v[i])?",
        "options": [
            "A operação enfileirar passa a custar O(n log n).",
            "A operação desenfileirar passa a custar O(n), embora enfileirar continue O(1).",
            "A fila passa a se comportar como pilha LIFO.",
            "Não é possível saber se a fila está vazia.",
            "O vetor perde metade de sua capacidade útil."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: remover o elemento v[0] obriga a copiar até n - 1 itens restantes para a esquerda, tornando dequeue O(n).",
        "steps": [
            "Na remoção com deslocamento, todos os elementos dos índices 1..fim-1 são copiados uma casa atrás.",
            "Isso resulta em complexidade linear O(n) no pior caso, contra O(1) da fila circular."
        ],
        "optionExplanations": [
            "Incorreta: enfileirar no fim ainda é O(1).",
            "Correta: o laço de deslocamento no dequeue custa O(n).",
            "Incorreta: a semântica FIFO é mantida, apenas com baixo desempenho.",
            "Incorreta: fim == 0 continua indicando fila vazia.",
            "Incorreta: todas as posições ficam utilizáveis, ao custo do tempo O(n)."
        ]
    },
    {
        "id": "ed-pf-q14",
        "category": "ed-pilhas-filas",
        "subtopic": "3.8 Fila Linear",
        "level": "Intermediário",
        "title": "Identificando falso overflow em fila sem wrap-around",
        "stem": "Uma fila linear em vetor de capacidade MAX = 5 (sem aritmética circular e sem deslocamento) inicia com ini = 0, fim = 0. Após 5 inserções e 3 remoções consecutivas, quantos elementos existem na fila e o que ocorre ao tentar inserir um novo item?",
        "options": [
            "Existem 2 elementos e a nova inserção ocorre normalmente no índice 0.",
            "Existem 2 elementos, mas ocorre falso overflow pois fim == 5 (MAX).",
            "Existem 3 elementos e o vetor está cheio.",
            "Ocorre underflow porque ini ultrapassou fim.",
            "Existem 5 elementos porque ini não avança na remoção."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: restam 2 itens (índices 3 e 4), mas fim já chegou a 5 e bloqueia novas inserções (falso overflow).",
        "steps": [
            "5 inserções levam fim de 0 para 5.",
            "3 remoções levam ini de 0 para 3 (restam 2 itens).",
            "Sem módulo % MAX, fim == MAX impede novas inserções apesar de [0..2] estarem livres."
        ],
        "optionExplanations": [
            "Incorreta: sem módulo, fim não retorna ao índice 0.",
            "Correta: é a definição exata de falso overflow.",
            "Incorreta: 5 - 3 = 2 elementos restantes.",
            "Incorreta: ini vale 3 e fim vale 5 (ini < fim).",
            "Incorreta: cada remoção incrementa ini em 1."
        ]
    },
    {
        "id": "ed-pf-q15",
        "category": "ed-pilhas-filas",
        "subtopic": "3.9 Fila Circular",
        "level": "Básico",
        "title": "Cálculo modular de avanço no buffer circular",
        "stem": "Em uma fila circular com vetor de tamanho MAX = 6, se o índice fim atualmente vale 5 e inserimos um novo elemento, qual será o novo valor de fim após executar fim = (fim + 1) % MAX;?",
        "options": [
            "6",
            "5",
            "1",
            "0",
            "-1"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: (5 + 1) % 6 = 6 % 6 = 0 (wrap-around para o início do vetor).",
        "steps": [
            "Substituindo fim = 5 e MAX = 6: (5 + 1) % 6 = 6 % 6.",
            "O resto da divisão inteira de 6 por 6 é 0."
        ],
        "optionExplanations": [
            "Incorreta: 6 está fora dos índices válidos 0..5.",
            "Incorreta: fim sempre avança após a inserção.",
            "Incorreta: 6 % 6 vale 0, não 1.",
            "Correta: o operador % promove o retorno circular ao índice 0.",
            "Incorreta: não há subtração na expressão."
        ]
    },
    {
        "id": "ed-pf-q16",
        "category": "ed-pilhas-filas",
        "subtopic": "3.9 Fila Circular",
        "level": "Intermediário",
        "title": "Distinção cheia vs vazia sem contador auxiliar",
        "stem": "Na fila circular implementada sem campo contador qtd (convenção de Ziviani/Cormen com 1 posição reservada), dado um vetor de tamanho MAX = 8, quantos elementos podem ser armazenados simultaneamente e qual é a condição de fila cheia?",
        "options": [
            "8 elementos; cheia quando ini == fim.",
            "7 elementos; cheia quando (fim + 1) % 8 == ini.",
            "7 elementos; cheia quando (ini + 1) % 8 == fim.",
            "8 elementos; cheia quando fim == 7.",
            "6 elementos; cheia quando (fim + 2) % 8 == ini."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: reserva-se 1 célula (capacidade útil MAX - 1 = 7) e testa-se (fim + 1) % 8 == ini para diferenciar de vazia (ini == fim).",
        "steps": [
            "Com ini == fim reservado para fila vazia, evita-se que fim alcance ini ao encher.",
            "Logo cabe no máximo MAX - 1 = 7 elementos e a fila enche quando (fim + 1) % MAX == ini."
        ],
        "optionExplanations": [
            "Incorreta: ini == fim representa fila vazia; permitir 8 elementos geraria ambiguidade.",
            "Correta: capacidade útil 7 e condição modular exata para cheia.",
            "Incorreta: (ini + 1) % 8 == fim ocorre quando há apenas 1 elemento na fila!",
            "Incorreta: fim == 7 não considera o caso de wrap-around quando ini > 0.",
            "Incorreta: desperdiça apenas 1 célula, não 2."
        ]
    },
    {
        "id": "ed-pf-q17",
        "category": "ed-pilhas-filas",
        "subtopic": "3.9 Fila Circular",
        "level": "Avançado",
        "title": "Quantidade de elementos em fila circular via módulo",
        "stem": "Em uma fila circular de capacidade MAX = 10 (sem contador qtd), em dado momento ini = 7 e fim = 2 (onde fim aponta para a próxima posição livre). Quantos elementos estão atualmente na fila?",
        "options": [
            "3",
            "4",
            "5",
            "6",
            "7"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: (fim - ini + MAX) % MAX = (2 - 7 + 10) % 10 = 5 elementos (índices 7, 8, 9, 0 e 1).",
        "steps": [
            "Os elementos ocupados iniciam em ini = 7 e vão até antes de fim = 2: posições 7, 8, 9, 0 e 1.",
            "Pela fórmula geral (fim - ini + MAX) % MAX: (2 - 7 + 10) % 10 = 5."
        ],
        "optionExplanations": [
            "Incorreta: contaria apenas até o índice 9 (7, 8, 9).",
            "Incorreta: esqueceria um dos extremos.",
            "Correta: há 5 elementos ocupando os índices 7, 8, 9, 0 e 1.",
            "Incorreta: incluiria o índice 2, que é a próxima vaga livre (apontada por fim).",
            "Incorreta: 7 é apenas o valor do índice ini."
        ]
    },
    {
        "id": "ed-pf-q18",
        "category": "ed-pilhas-filas",
        "subtopic": "3.10 Fila Dinâmica",
        "level": "Intermediário",
        "title": "Bug clássico ao esvaziar fila dinâmica encadeada",
        "stem": "Em uma fila dinâmica com ponteiros frente e tras, o código de desenfileirar faz: aux = f->frente; f->frente = aux->prox; free(aux);, mas omite o ajuste de f->tras quando a fila fica vazia. Qual erro ocorrerá se um novo nó for enfileirado em seguida?",
        "options": [
            "Nenhum erro, pois frente == NULL já faz enfileirar ignorar tras.",
            "Se enfileirar testar if (f->tras == NULL), o teste falhará e f->tras->prox = novo acessará memória já liberada (Use-After-Free).",
            "A fila passará a remover em O(n).",
            "O ponteiro frente apontará para o último nó automaticamente.",
            "O novo nó será inserido na posição 0 do vetor."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: tras continua apontando para o nó recém-liberado (dangling pointer), causando Use-After-Free na próxima inserção.",
        "steps": [
            "Ao remover o último elemento, f->frente passa a ser NULL, mas f->tras continua guardando o endereço de aux que recebeu free(aux).",
            "Por isso é obrigatório executar if (f->frente == NULL) f->tras = NULL;."
        ],
        "optionExplanations": [
            "Incorreta: na maioria das implementações, enfileirar verifica tras == NULL (ou atualiza tras->prox quando não é nulo).",
            "Correta: tras vira um dangling pointer e desreferenciá-lo gera comportamento indefinido / segfault.",
            "Incorreta: o defeito é de correção de memória, não de complexidade assintótica.",
            "Incorreta: ponteiros em C não se atualizam sozinhos.",
            "Incorreta: fila dinâmica não usa vetor."
        ]
    },
    {
        "id": "ed-pf-q19",
        "category": "ed-pilhas-filas",
        "subtopic": "3.10 Fila Dinâmica",
        "level": "Básico",
        "title": "Por que manter dois ponteiros (frente e tras) na fila encadeada?",
        "stem": "Por que o descritor de uma fila dinâmica por lista simplesmente encadeada armazena tanto frente quanto tras, em vez de apenas frente?",
        "options": [
            "Para reduzir pela metade o tamanho de cada struct No.",
            "Para evitar que malloc retorne NULL.",
            "Para permitir enfileirar no fim da lista em O(1) sem percorrer todos os n nós desde frente.",
            "Para ordenar os nós automaticamente em ordem crescente.",
            "Porque C não permite structs com apenas um ponteiro."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: sem o ponteiro tras, cada enqueue teria que percorrer a lista inteira até prox == NULL em O(n).",
        "steps": [
            "Com frente sozinho, só temos acesso O(1) ao primeiro nó.",
            "Mantendo tras apontando sempre para o último nó, enfileirar cria o nó e faz tras->prox = novo em O(1)."
        ],
        "optionExplanations": [
            "Incorreta: a struct No continua exatamente com os mesmos campos (dado e prox).",
            "Incorreta: tras não altera a disponibilidade de memória na Heap.",
            "Correta: garante tempo constante O(1) para inserção no fim e remoção no início.",
            "Incorreta: fila respeita ordem de chegada, não ordenação por valor.",
            "Incorreta: C permite qualquer quantidade de campos em uma struct."
        ]
    },
    {
        "id": "ed-pf-q20",
        "category": "ed-pilhas-filas",
        "subtopic": "3.11 Deque",
        "level": "Intermediário",
        "title": "Recuo seguro de índice em Deque circular em C",
        "stem": "Em um Deque implementado sobre vetor circular de tamanho MAX = 5, o índice ini atualmente é 0 e desejamos executar inserir_frente(). Qual expressão em C calcula corretamente o novo índice ini?",
        "options": [
            "(ini - 1) % MAX",
            "(ini - 1 + MAX) % MAX",
            "(ini + 1) % MAX",
            "ini - 1",
            "MAX - ini"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: (0 - 1 + 5) % 5 = 4, evitando o resultado negativo -1 de (-1) % 5 em C.",
        "steps": [
            "Em C, -1 % 5 avalia para -1, que é um índice inválido.",
            "Somar MAX antes do operador % mantém o dividendo positivo: (0 - 1 + 5) % 5 = 4."
        ],
        "optionExplanations": [
            "Incorreta: em C retorna -1 quando ini == 0.",
            "Correta: garante wrap-around anti-horário válido para o índice 4.",
            "Incorreta: (ini + 1) % MAX avança para a direita em vez de recuar.",
            "Incorreta: gera -1 diretamente.",
            "Incorreta: 5 - 0 = 5, que ultrapassa o último índice válido (4)."
        ]
    },
    {
        "id": "ed-pf-q21",
        "category": "ed-pilhas-filas",
        "subtopic": "3.11 Deque",
        "level": "Intermediário",
        "title": "Remoção no fim em Deque encadeado",
        "stem": "Para que todas as quatro operações de um Deque dinâmico (inserir e remover tanto na frente quanto atrás) executem em O(1), qual tipo de lista encadeada é necessária?",
        "options": [
            "Lista simplesmente encadeada com apenas ponteiro ini.",
            "Lista simplesmente encadeada com ini e fim (sem ponteiro ant).",
            "Lista duplamente encadeada com ponteiros ant e prox (mantendo ini e fim).",
            "Árvore binária sem ponteiro para o pai.",
            "Vetor linear sem módulo com deslocamento."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: remover o último nó em O(1) exige atualizar fim para o penúltimo nó, acessível diretamente apenas via fim->ant.",
        "steps": [
            "Em uma lista simplesmente encadeada, mesmo tendo fim, descobrir quem vem antes de fim exige percorrer da cabeça até o penúltimo em O(n).",
            "Com ponteiro ant em cada nó (LDE), recuamos fim = fim->ant em O(1)."
        ],
        "optionExplanations": [
            "Incorreta: tanto inserir quanto remover no fim seriam O(n).",
            "Incorreta: remover no fim continuaria O(n) porque não há ponteiro de volta para o penúltimo nó.",
            "Correta: LDE garante O(1) nas 4 operações das duas extremidades.",
            "Incorreta: árvores não implementam deque em O(1) nas extremidades.",
            "Incorreta: deslocamento em vetor custa O(n)."
        ]
    },
    {
        "id": "ed-pf-q22",
        "category": "ed-pilhas-filas",
        "subtopic": "3.11 Deque",
        "level": "Básico",
        "title": "Sequência de operações em um Deque",
        "stem": "Um Deque inicialmente vazio recebe: inserir_frente(10), inserir_tras(20), inserir_frente(30), remover_tras(), inserir_tras(40). Qual é a sequência resultante do início para o fim?",
        "options": [
            "[30, 10, 40]",
            "[10, 20, 40]",
            "[30, 20, 40]",
            "[40, 10, 30]",
            "[30, 10, 20]"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: [10] -> [10,20] -> [30,10,20] -> remove 20 -> [30,10] -> [30,10,40].",
        "steps": [
            "inserir_frente(10) -> [10]; inserir_tras(20) -> [10, 20].",
            "inserir_frente(30) -> [30, 10, 20].",
            "remover_tras() remove 20 -> [30, 10]; inserir_tras(40) -> [30, 10, 40]."
        ],
        "optionExplanations": [
            "Correta: 30 entrou na frente de 10 e 40 substituiu 20 atrás.",
            "Incorreta: ignora inserir_frente(30) e a remoção de 20.",
            "Incorreta: remover_tras removeu 20, não 10.",
            "Incorreta: inverte frente e trás.",
            "Incorreta: falta o passo final inserir_tras(40) no lugar de 20."
        ]
    },
    {
        "id": "ed-pf-q23",
        "category": "ed-pilhas-filas",
        "subtopic": "3.12 Fila de Prioridade",
        "level": "Intermediário",
        "title": "Comparativo assintótico de implementações de Fila de Prioridade",
        "stem": "Assinale a alternativa que apresenta corretamente as complexidades de inserção e extração do máximo/mínimo nas implementações de Fila de Prioridade por (I) lista não ordenada, (II) lista ordenada e (III) Heap Binário:",
        "options": [
            "(I) O(n) / O(n); (II) O(1) / O(1); (III) O(log n) / O(log n)",
            "(I) O(1) / O(n); (II) O(n) / O(1); (III) O(log n) / O(log n)",
            "(I) O(1) / O(1); (II) O(n) / O(n); (III) O(1) / O(log n)",
            "(I) O(log n) / O(n); (II) O(n) / O(log n); (III) O(1) / O(1)",
            "(I) O(1) / O(n); (II) O(n) / O(n); (III) O(n) / O(log n)"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: lista não ordenada insere em O(1) e busca máx em O(n); ordenada insere em O(n) e remove em O(1); Heap faz ambos em O(log n).",
        "steps": [
            "Lista não ordenada: insere na ponta em O(1), busca o maior varrendo n itens em O(n).",
            "Lista ordenada: mantém ordem na inserção em O(n), extrai a extremidade em O(1).",
            "Heap binário: sobe ou desce no máximo a altura h = floor(log2 n) da árvore."
        ],
        "optionExplanations": [
            "Incorreta: lista ordenada não insere em O(1) nem não ordenada insere em O(n).",
            "Correta: reproduz exatamente os custos teóricos de Cormen Cap. 6 e Drozdek Cap. 4.",
            "Incorreta: não existe lista não ordenada com extração de máximo em O(1).",
            "Incorreta: Heap não faz inserção e extração em O(1).",
            "Incorreta: no Heap, a inserção (sift-up) é O(log n), não O(n)."
        ]
    },
    {
        "id": "ed-pf-q24",
        "category": "ed-pilhas-filas",
        "subtopic": "3.12 Fila de Prioridade",
        "level": "Básico",
        "title": "Ordem de atendimento em Fila de Prioridade",
        "stem": "Em uma Fila de Prioridade Máxima (maior número = maior prioridade) inicialmente vazia, inserem-se os pares (tarefa, prioridade): (T1, 3), (T2, 9), (T3, 5), (T4, 9). Se aplicarmos duas remoções consecutivas (considerando critério FIFO no desempate de prioridades iguais), quais tarefas saem?",
        "options": [
            "T1, depois T2",
            "T4, depois T2",
            "T2, depois T4",
            "T2, depois T3",
            "T3, depois T1"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: T2 e T4 têm a maior prioridade (9); respeitando FIFO no empate, T2 sai antes de T4.",
        "steps": [
            "Maior prioridade presente é 9, compartilhada por T2 e T4.",
            "Como T2 chegou antes de T4, a 1ª remoção devolve T2 e a 2ª devolve T4."
        ],
        "optionExplanations": [
            "Incorreta: T1 tem a menor prioridade (3).",
            "Incorreta: inverteria a ordem de chegada entre T2 e T4 no critério de desempate FIFO.",
            "Correta: maior prioridade é 9 e T2 chegou antes de T4.",
            "Incorreta: T4 (prioridade 9) tem prioridade superior a T3 (5).",
            "Incorreta: ignora T2 e T4 de prioridade 9."
        ]
    },
    {
        "id": "ed-pf-q25",
        "category": "ed-pilhas-filas",
        "subtopic": "3.13 Fila com Duas Pilhas",
        "level": "Avançado",
        "title": "Condição de transferência e análise amortizada",
        "stem": "Ao simular uma Fila usando duas pilhas (P_in para entrada e P_out para saída), quando deve ocorrer a transferência de elementos de P_in para P_out e qual é a complexidade amortizada por operação?",
        "options": [
            "A cada enqueue; complexidade amortizada O(n).",
            "Somente durante dequeue quando P_out estiver vazia; complexidade amortizada O(1).",
            "A cada dequeue mesmo que P_out não esteja vazia; complexidade amortizada O(1).",
            "Somente quando P_in ficar cheia; complexidade amortizada O(log n).",
            "Nunca há transferência; basta alternar push entre P_in e P_out."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: transfere-se P_in -> P_out apenas quando P_out está vazia durante dequeue, garantindo O(1) amortizado.",
        "steps": [
            "Transferir enquanto P_out possui itens colocaria itens mais novos em cima dos antigos, quebrando FIFO.",
            "Como cada elemento move-se no máximo 1 vez de P_in para P_out, o custo total de m operações é O(m), logo O(1) amortizado."
        ],
        "optionExplanations": [
            "Incorreta: transferir em todo enqueue custaria O(n) por inserção.",
            "Correta: transferência preguiçosa preserva FIFO e resulta em O(1) amortizado.",
            "Incorreta: transferir com P_out não vazia corrompe a ordem FIFO.",
            "Incorreta: não depende da capacidade máxima de P_in e o custo amortizado é O(1).",
            "Incorreta: sem transferência não é possível inverter LIFO para FIFO."
        ]
    },
    {
        "id": "ed-pf-q26",
        "category": "ed-pilhas-filas",
        "subtopic": "3.13 Pilha com Duas Filas",
        "level": "Avançado",
        "title": "Custo de simular uma Pilha com duas Filas",
        "stem": "Na simulação de uma Pilha usando duas Filas (F1 e F2), se escolhermos manter push em O(1) enfileirando sempre em F1, o que precisa ser feito na operação pop()?",
        "options": [
            "Desenfileirar apenas o primeiro elemento de F1 em O(1).",
            "Desenfileirar n - 1 elementos de F1 para F2, remover e retornar o último restante de F1, e trocar os papéis de F1 e F2 — custando O(n).",
            "Mover F2 para F1 sem remover nada, custando O(1).",
            "Inverter F1 com aritmética modular (i - 1) % MAX em O(1).",
            "Ordenar F1 antes de remover o menor elemento em O(n log n)."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: como o último inserido está no final de F1, é preciso drenar os n - 1 anteriores para F2 em O(n) para alcançá-lo.",
        "steps": [
            "Em uma fila, só é possível remover pela frente.",
            "Para remover o último item inserido (topo da pilha), transferimos os n - 1 itens anteriores para F2 em O(n)."
        ],
        "optionExplanations": [
            "Incorreta: o primeiro elemento de F1 é o mais antigo (base da pilha), não o topo.",
            "Correta: esse é o algoritmo padrão com push O(1) e pop O(n).",
            "Incorreta: mover sem retirar o último não devolve o topo.",
            "Incorreta: fila padrão não permite remoção pelo fim; isso seria um Deque.",
            "Incorreta: ordenação não preserva a ordem de inserção LIFO."
        ]
    },
    {
        "id": "ed-pf-q27",
        "category": "ed-pilhas-filas",
        "subtopic": "3.14 Aplicações Reais",
        "level": "Básico",
        "title": "Estruturas adequadas para BFS, Undo e Round-Robin",
        "stem": "Associe corretamente as aplicações reais às estruturas de dados mais adequadas: (1) Histórico Desfazer/Ctrl+Z em editor de texto; (2) Busca em Largura (BFS) em grafos; (3) Escalonador Round-Robin de CPU.",
        "options": [
            "(1) Fila, (2) Pilha, (3) Pilha",
            "(1) Pilha, (2) Pilha, (3) Fila",
            "(1) Pilha, (2) Fila, (3) Fila",
            "(1) Fila, (2) Fila, (3) Pilha",
            "(1) Deque obrigatório, (2) Pilha, (3) Fila de Prioridade pura"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: Undo desfaz a última ação (Pilha LIFO), enquanto BFS e Round-Robin processam por ordem de chegada/nível (Fila FIFO).",
        "steps": [
            "Ctrl+Z desfaz primeiro a alteração mais recente (LIFO -> Pilha).",
            "BFS explora vértices por camadas de distância (FIFO -> Fila).",
            "Round-Robin atende o próximo processo da fila e reenfileira no fim se restar tempo (FIFO -> Fila)."
        ],
        "optionExplanations": [
            "Incorreta: Ctrl+Z é LIFO (Pilha) e BFS é FIFO (Fila).",
            "Incorreta: BFS usa Fila; Pilha produziria DFS (busca em profundidade).",
            "Correta: Pilha, Fila, Fila.",
            "Incorreta: inverte Undo e Round-Robin.",
            "Incorreta: Ctrl+Z simples usa Pilha e Round-Robin padrão usa Fila FIFO circular."
        ]
    },
    {
        "id": "ed-pf-q28",
        "category": "ed-pilhas-filas",
        "subtopic": "3.14 Round-Robin",
        "level": "Intermediário",
        "title": "Rastreio de escalonamento Round-Robin com Fila",
        "stem": "Três processos P1(4ms), P2(2ms) e P3(3ms) chegam juntos nesta ordem em uma fila Round-Robin com quantum = 2ms. Em qual ordem exata os processos CONCLUEM sua execução?",
        "options": [
            "P1, P2, P3",
            "P2, P1, P3",
            "P2, P3, P1",
            "P3, P2, P1",
            "P1, P3, P2"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: P1 usa 2ms (resta 2), P2 usa 2ms (conclui em t=4), P3 usa 2ms (resta 1), P1 usa 2ms (conclui em t=8) e P3 usa 1ms (conclui em t=9).",
        "steps": [
            "Rodada 1: P1 executa 2ms (resta 2, volta à fila), P2 executa 2ms (CONCLUI 1º), P3 executa 2ms (resta 1, volta à fila).",
            "Rodada 2: P1 executa 2ms restantes (CONCLUI 2º), depois P3 executa 1ms restante (CONCLUI 3º)."
        ],
        "optionExplanations": [
            "Incorreta: P1 precisa de duas rodadas de 2ms.",
            "Correta: ordem de término é P2 (t=4), P1 (t=8), P3 (t=9).",
            "Incorreta: P1 estava na frente de P3 na 2ª rodada, pois foi reenfileirado antes.",
            "Incorreta: P3 é o último a terminar.",
            "Incorreta: P2 termina já na 1ª rodada."
        ]
    },
    {
        "id": "ed-pf-q29",
        "category": "ed-pilhas-filas",
        "subtopic": "3.15 Comparativo Geral",
        "level": "Intermediário",
        "title": "Escolha de TAD e código limpo em C",
        "stem": "Um módulo em C implementa uma fila dinâmica de inteiros. Ao destruir a fila no encerramento do programa, qual laço libera corretamente todos os nós restantes sem causar Use-After-Free ou deixar ponteiros pendentes no descritor?",
        "options": [
            "for (No *p = f->frente; p != NULL; p = p->prox) free(p); f->frente = f->tras = NULL;",
            "while (f->frente != NULL) { free(f->frente); f->frente = f->frente->prox; }",
            "while (f->frente != NULL) { No *aux = f->frente; f->frente = aux->prox; free(aux); } f->tras = NULL;",
            "free(f->frente); free(f->tras);",
            "f->frente = NULL; f->tras = NULL;"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: salva cada nó em aux, avança frente antes de chamar free(aux) e ao final zera tras = NULL.",
        "steps": [
            "O laço percorre todos os nós guardando aux = f->frente e avançando f->frente = aux->prox antes de free(aux).",
            "Ao término do laço, f->frente já é NULL e f->tras = NULL zera o segundo ponteiro descritor."
        ],
        "optionExplanations": [
            "Incorreta: p = p->prox no passo do for lê p após free(p) (Use-After-Free).",
            "Incorreta: acessa f->frente->prox após free(f->frente).",
            "Correta: libera todos os nós na ordem segura e zera ambos os ponteiros do descritor.",
            "Incorreta: vaza todos os nós intermediários e pode causar double free se frente == tras.",
            "Incorreta: apenas zera os ponteiros sem dar free, vazando toda a lista na Heap."
        ]
    },
    {
        "id": "ed-pf-q30",
        "category": "ed-pilhas-filas",
        "subtopic": "3.15 Bugs Clássicos em C",
        "level": "Avançado",
        "title": "Precedência de operadores e erro sutil em Fila Circular",
        "stem": "Um estudante escreveu f->fim = f->fim + 1 % MAX; em vez de f->fim = (f->fim + 1) % MAX; com MAX = 4 e f->fim iniciando em 3. O que acontecerá na execução em C?",
        "options": [
            "f->fim receberá 0 normalmente, pois + tem precedência maior que %.",
            "f->fim receberá 4 (pois 1 % 4 == 1 e 3 + 1 == 4), quebrando o wrap-around e causando acesso fora dos limites do vetor.",
            "O compilador acusará erro de sintaxe obrigatório.",
            "f->fim permanecerá igual a 3.",
            "f->fim receberá -1."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: % tem precedência maior que +, logo 3 + (1 % 4) = 4, invadindo f->dados[4] na próxima inserção.",
        "steps": [
            "Na tabela de precedência de C, multiplicativos (*, /, %) executam antes de aditivos (+, -).",
            "Portanto f->fim + 1 % 4 equivale a f->fim + (1 % 4) = 3 + 1 = 4, ultrapassando MAX - 1 = 3."
        ],
        "optionExplanations": [
            "Incorreta: % tem precedência maior que +, não menor.",
            "Correta: 1 % 4 vale 1, somado a 3 resulta em 4 (buffer overflow na próxima escrita).",
            "Incorreta: a expressão é sintaticamente válida em C, gerando um bug lógico silencioso.",
            "Incorreta: soma 1 ao valor 3.",
            "Incorreta: não há operando negativo."
        ]
    }
]


CERTO_ERRADO_ED3 = [
    {
        "id": "ed-pf-ce1",
        "category": "ed-pilhas-filas",
        "subtopic": "3.1 / 3.2 Pilha LIFO",
        "statement": "Em uma pilha estática por arranjo de tamanho MAX que adota a convenção topo = -1 para pilha vazia, a condição que indica pilha cheia (Stack Overflow iminente) é topo == MAX - 1.",
        "answer": True,
        "steps": [
            "Os índices válidos de um vetor de tamanho MAX em C vão de 0 até MAX - 1.",
            "Quando o último elemento válido ocupa a posição MAX - 1, topo vale MAX - 1 e nenhuma outra inserção cabe."
        ],
        "keyPoint": "Convenção topo = -1: vazia se topo == -1, cheia se topo == MAX - 1."
    },
    {
        "id": "ed-pf-ce2",
        "category": "ed-pilhas-filas",
        "subtopic": "3.3 Pilha Dinâmica",
        "statement": "Em uma pilha dinâmica implementada por lista simplesmente encadeada, a inserção (push) deve ocorrer no final da lista e a remoção (pop) no início para garantir que ambas tenham complexidade O(1).",
        "answer": False,
        "steps": [
            "Se push ocorresse no fim e pop no início, a estrutura se comportaria como Fila (FIFO), e não como Pilha (LIFO).",
            "Na pilha encadeada, tanto push quanto pop operam no início (cabeça/topo) em tempo O(1)."
        ],
        "keyPoint": "Na pilha dinâmica, push e pop atuam sempre na mesma extremidade (topo/cabeça) em O(1)."
    },
    {
        "id": "ed-pf-ce3",
        "category": "ed-pilhas-filas",
        "subtopic": "3.4 Validação de Delimitadores",
        "statement": "Um algoritmo que utiliza apenas três contadores inteiros (um para parênteses, um para colchetes e um para chaves) é suficiente para validar qualquer expressão com aninhamento misto, como \"([a])\" vs \"([a)]\".",
        "answer": False,
        "steps": [
            "Na string inválida \"([a)]\", todos os três contadores terminam zerados porque há um '(' e um ')' e um '[' e um ']'.",
            "Apenas uma Pilha detecta que o fechamento ')' encontrou '[' no topo em vez de '('."
        ],
        "keyPoint": "Contadores não verificam a ordem de aninhamento (LIFO); delimitadores mistos exigem Pilha."
    },
    {
        "id": "ed-pf-ce4",
        "category": "ed-pilhas-filas",
        "subtopic": "3.5 Expressões RPN",
        "statement": "Ao avaliar uma expressão pós-fixa (RPN) com pilha de operandos, ao encontrar o operador '-', o primeiro valor desempilhado corresponde ao operando direito (b) e o segundo corresponde ao operando esquerdo (a), devendo-se calcular a - b.",
        "answer": True,
        "steps": [
            "Na expressão '10 3 -', empilha-se primeiro 10 e depois 3 (no topo).",
            "O 1º pop retorna b = 3 e o 2º pop retorna a = 10, logo a operação correta é a - b = 10 - 3 = 7."
        ],
        "keyPoint": "Em RPN, o 1º pop é o operando direito e o 2º pop é o operando esquerdo."
    },
    {
        "id": "ed-pf-ce5",
        "category": "ed-pilhas-filas",
        "subtopic": "3.8 Fila Linear",
        "statement": "Em uma fila linear sobre vetor fixo que implementa a remoção deslocando todos os elementos restantes uma posição à esquerda (v[i-1] = v[i]), a operação desenfileirar possui complexidade O(n) no pior caso.",
        "answer": True,
        "steps": [
            "Remover v[0] quando há n elementos obriga o algoritmo a copiar n - 1 elementos adjacentes.",
            "Por isso a fila linear com deslocamento custa O(n) na remoção, motivando o uso da fila circular O(1)."
        ],
        "keyPoint": "Deslocamento à esquerda em vetor torna dequeue O(n); fila circular mantém O(1)."
    },
    {
        "id": "ed-pf-ce6",
        "category": "ed-pilhas-filas",
        "subtopic": "3.9 Fila Circular",
        "statement": "Em uma fila circular de tamanho MAX que usa um contador explícito qtd de elementos (sem posição sentinela reservada), a fila pode armazenar até MAX elementos e está cheia quando qtd == MAX.",
        "answer": True,
        "steps": [
            "A reserva de 1 posição só é necessária quando se tenta distinguir cheia de vazia apenas comparando ini == fim.",
            "Com o campo inteiro qtd, ini == fim com qtd == 0 significa vazia, e ini == fim com qtd == MAX significa cheia."
        ],
        "keyPoint": "Contador qtd elimina a ambiguidade ini == fim e libera todas as MAX posições."
    },
    {
        "id": "ed-pf-ce7",
        "category": "ed-pilhas-filas",
        "subtopic": "3.10 Fila Dinâmica",
        "statement": "Ao remover o único elemento restante de uma fila dinâmica por ponteiros (frente e tras), basta atualizar f->frente = NULL e chamar free(aux), pois f->tras não precisa ser alterado até a próxima inserção.",
        "answer": False,
        "steps": [
            "Se f->tras não for atualizado para NULL quando f->frente se torna NULL, f->tras continuará apontando para o nó liberado (dangling pointer).",
            "Na próxima inserção, testar f->tras == NULL falhará e f->tras->prox provocará Use-After-Free."
        ],
        "keyPoint": "Ao esvaziar fila dinâmica, sempre faça f->tras = NULL quando f->frente == NULL."
    },
    {
        "id": "ed-pf-ce8",
        "category": "ed-pilhas-filas",
        "subtopic": "3.11 Deque",
        "statement": "Em C, para recuar um índice circular em um Deque de tamanho MAX, a expressão (ini - 1) % MAX funciona de forma idêntica a (ini - 1 + MAX) % MAX mesmo quando ini == 0.",
        "answer": False,
        "steps": [
            "Na linguagem C, o operador % com dividendo negativo retorna resultado negativo (-1 % MAX == -1).",
            "Somar MAX garante dividendo positivo, levando o índice 0 corretamente para MAX - 1."
        ],
        "keyPoint": "Em C, sempre use (ini - 1 + MAX) % MAX ao recuar índices circulares."
    },
    {
        "id": "ed-pf-ce9",
        "category": "ed-pilhas-filas",
        "subtopic": "3.12 Fila de Prioridade",
        "statement": "Uma Fila de Prioridade implementada com Heap Binário permite inserir elementos e remover o elemento de maior (ou menor) prioridade em tempo O(log n) no pior caso, superando listas lineares ordenadas e não ordenadas.",
        "answer": True,
        "steps": [
            "Listas lineares têm sempre uma das operações em O(n) (inserção na ordenada ou remoção na não ordenada).",
            "O Heap Binário em vetor mantém altura floor(log2 n), garantindo O(log n) em ambas."
        ],
        "keyPoint": "Heap Binário: O(log n) para inserir/extrair e O(1) para consultar o extremo."
    },
    {
        "id": "ed-pf-ce10",
        "category": "ed-pilhas-filas",
        "subtopic": "3.13 / 3.14 Fila com 2 Pilhas e BFS",
        "statement": "Na simulação de uma Fila com duas Pilhas (P_in e P_out), a transferência de todos os itens de P_in para P_out deve ocorrer em toda operação de desenfileirar, independentemente de P_out já conter elementos.",
        "answer": False,
        "steps": [
            "Se P_out ainda contiver elementos antigos e receber novos itens de P_in em cima, os itens recentes sairão antes dos antigos, violando FIFO.",
            "Além disso, a transferência só pode ocorrer quando P_out estiver vazia para preservar a ordem e garantir O(1) amortizado."
        ],
        "keyPoint": "Só transfira P_in -> P_out quando P_out estiver completamente vazia."
    }
]


CLASSICAL_ED3 = [
    {
        "id": "ed-pf-cl1",
        "module": "ed-pilhas-filas",
        "source": "Drozdek 4ª ed. Cap. 4 & Cap. 6 (Notação Polonesa Reversa)",
        "title": "Avaliador Completo de Expressões Pós-Fixas (RPN) com Pilha Dinâmica em C",
        "problem": (
            "Implemente em C um avaliador de expressões em Notação Polonesa Reversa (RPN) utilizando uma pilha dinâmica encadeada de inteiros. "
            "O programa deve ler tokens separados por espaço (inteiros positivos e operadores '+', '-', '*', '/'), respeitar estritamente a ordem "
            "dos operandos (a op b) na subtração e divisão, detectar erros de expressão malformada (underflow ou operandos sobrando no fim) e liberar "
            "toda a memória alocada na Heap ao encerrar."
        ),
        "idea": (
            "Cada operando lido é convertido para inteiro e empilhado na cabeça da lista encadeada em O(1). "
            "Ao encontrar um operador binário, garantimos que haja pelo menos dois operandos na pilha: o primeiro pop fornece o operando direito b "
            "e o segundo pop fornece o operando esquerdo a. Calculamos a op b, empilhamos o resultado e, ao fim da expressão, a pilha válida deve "
            "conter exatamente um único nó (o resultado final). Em qualquer caminho (sucesso ou erro), uma função destruir_pilha() libera todos os nós."
        ),
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int valor;
    struct No *prox;
} No;

typedef struct {
    No *topo;
    int tam;
} PilhaDin;

void iniciar_pilha(PilhaDin *p) {
    p->topo = NULL;
    p->tam = 0;
}

int push(PilhaDin *p, int v) {
    No *novo = (No *) malloc(sizeof(No));
    if (novo == NULL) return 0;
    novo->valor = v;
    novo->prox = p->topo;
    p->topo = novo;
    p->tam++;
    return 1;
}

int pop(PilhaDin *p, int *v) {
    if (p->topo == NULL) return 0;
    No *aux = p->topo;
    *v = aux->valor;
    p->topo = aux->prox;
    free(aux);
    p->tam--;
    return 1;
}

void destruir_pilha(PilhaDin *p) {
    int lixo;
    while (pop(p, &lixo)) {}
}

int eh_digito(char c) {
    return c >= '0' && c <= '9';
}

int avaliar_rpn(const char *tokens[], int n, int *resultado) {
    PilhaDin p;
    iniciar_pilha(&p);

    for (int i = 0; i < n; i++) {
        const char *tok = tokens[i];
        if (eh_digito(tok[0])) {
            int val = 0;
            for (int j = 0; tok[j] != '\\0'; j++) {
                val = val * 10 + (tok[j] - '0');
            }
            if (!push(&p, val)) {
                destruir_pilha(&p);
                return 0;
            }
        } else {
            int a, b, res = 0;
            if (!pop(&p, &b) || !pop(&p, &a)) {
                destruir_pilha(&p);
                return 0;
            }
            if (tok[0] == '+') res = a + b;
            else if (tok[0] == '-') res = a - b;
            else if (tok[0] == '*') res = a * b;
            else if (tok[0] == '/') {
                if (b == 0) {
                    destruir_pilha(&p);
                    return 0;
                }
                res = a / b;
            } else {
                destruir_pilha(&p);
                return 0;
            }
            push(&p, res);
        }
    }

    if (p.tam != 1) {
        destruir_pilha(&p);
        return 0;
    }
    pop(&p, resultado);
    return 1;
}

int main(void) {
    const char *expr[] = {"10", "2", "3", "*", "+", "4", "-"};
    int res;
    if (avaliar_rpn(expr, 7, &res)) {
        printf("Resultado RPN = %d\\n", res);
    } else {
        printf("Expressao invalida!\\n");
    }
    return 0;
}""",
        "trace": (
            "Entrada: [\"10\", \"2\", \"3\", \"*\", \"+\", \"4\", \"-\"] (equivale a (10 + 2 * 3) - 4).\n"
            "• Tokens '10', '2', '3': empilhados -> pilha (base->topo) = [10, 2, 3].\n"
            "• Token '*': pop b=3, pop a=2 -> push(2*3=6) -> pilha = [10, 6].\n"
            "• Token '+': pop b=6, pop a=10 -> push(10+6=16) -> pilha = [16].\n"
            "• Token '4': empilhado -> pilha = [16, 4].\n"
            "• Token '-': pop b=4, pop a=16 -> push(16-4=12) -> pilha = [12] (tam == 1).\n"
            "• Pop final extrai resultado = 12 e deixa a Heap com 0 bytes vazados."
        )
    },
    {
        "id": "ed-pf-cl2",
        "module": "ed-pilhas-filas",
        "source": "Cormen 3ª ed. Cap. 10 (Exercício 10.1-6: Fila com Duas Pilhas)",
        "title": "Simulação de Fila FIFO usando Duas Pilhas com Complexidade O(1) Amortizada",
        "problem": (
            "Implemente uma Fila FIFO completa usando exclusivamente duas Pilhas (P_in e P_out), suportando as operações "
            "enfileirar(x), desenfileirar(&x) e frente(&x), sem utilizar vetor auxiliar de cópia nem deslocamentos em cada operação. "
            "Demonstre por meio de rastreio por que o custo amortizado permanece O(1) mesmo alternando inserções e remoções."
        ),
        "idea": (
            "Mantemos uma pilha de entrada (in) onde enfileirar(x) apenas empilha em O(1), e uma pilha de saída (out) de onde desenfileirar() e frente() "
            "consomem o topo em O(1). Apenas quando out está vazia e precisamos ler ou remover da frente da fila, transferimos todos os elementos de in para out "
            "(desempilhando de in e empilhando em out), invertendo a pilha para restaurar a ordem FIFO. Cada item entra em in 1 vez, passa para out no máximo 1 vez "
            "e sai de out 1 vez, totalizando no máximo 3 operações elementares por item (O(1) amortizado)."
        ),
        "code": """#include <stdio.h>

#define MAX_CAP 64

typedef struct {
    int dados[MAX_CAP];
    int topo;
} Pilha;

void p_iniciar(Pilha *p) { p->topo = -1; }
int p_vazia(const Pilha *p) { return p->topo == -1; }
int p_push(Pilha *p, int x) {
    if (p->topo == MAX_CAP - 1) return 0;
    p->dados[++p->topo] = x;
    return 1;
}
int p_pop(Pilha *p, int *x) {
    if (p_vazia(p)) return 0;
    *x = p->dados[p->topo--];
    return 1;
}

typedef struct {
    Pilha in;
    Pilha out;
} Fila2P;

void f_iniciar(Fila2P *f) {
    p_iniciar(&f->in);
    p_iniciar(&f->out);
}

int f_enfileirar(Fila2P *f, int x) {
    return p_push(&f->in, x);
}

void f_preparar_saida(Fila2P *f) {
    if (p_vazia(&f->out)) {
        int val;
        while (p_pop(&f->in, &val)) {
            p_push(&f->out, val);
        }
    }
}

int f_desenfileirar(Fila2P *f, int *x) {
    f_preparar_saida(f);
    return p_pop(&f->out, x);
}

int f_frente(Fila2P *f, int *x) {
    f_preparar_saida(f);
    if (p_vazia(&f->out)) return 0;
    *x = f->out.dados[f->out.topo];
    return 1;
}

int main(void) {
    Fila2P f;
    int x;
    f_iniciar(&f);
    f_enfileirar(&f, 10);
    f_enfileirar(&f, 20);
    f_enfileirar(&f, 30);
    f_desenfileirar(&f, &x);
    printf("1o removido: %d\\n", x);
    f_enfileirar(&f, 40);
    f_frente(&f, &x);
    printf("Frente atual: %d\\n", x);
    while (f_desenfileirar(&f, &x)) {
        printf("Removido: %d\\n", x);
    }
    return 0;
}""",
        "trace": (
            "Sequência: enq(10), enq(20), enq(30), deq(), enq(40), frente(), deq(), deq(), deq().\n"
            "• Após enq(10,20,30): in=[10, 20, 30], out=[].\n"
            "• 1º deq(): out está vazia -> transfere in para out -> out=[30, 20, 10] (topo=10), in=[] -> pop(out)=10.\n"
            "• enq(40): empilha em in=[40], mantendo out=[30, 20] intacta.\n"
            "• frente(): out não está vazia -> devolve topo de out (20) em O(1).\n"
            "• deq() seguintes: removem 20 e 30 de out em O(1); quando out esvazia, o próximo deq() transfere 40 e remove 40."
        )
    }
]


SIMULADO_ED3 = {
    "id": "ed-sim-3",
    "title": "Simulado Oficial ED 03 — Pilhas, Filas e Deques",
    "subtitle": "Avaliação estilo IFAM ADS (2h): TAD Pilha/Fila, vetor estático e circular, encadeamento dinâmico, RPN, deque, fila de prioridade e simulação com duas pilhas.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "ed-s3-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Disciplina LIFO com operações intercaladas",
            "prompt": "<p>Uma pilha vazia recebe as operações: <code>push(4)</code>, <code>push(7)</code>, <code>pop()</code>, <code>push(9)</code>, <code>push(2)</code>, <code>pop()</code>, <code>push(5)</code>. Qual elemento estará no <strong>topo</strong> da pilha ao término?</p>",
            "code": "",
            "options": [
                "2",
                "4",
                "5",
                "7",
                "9"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: 2 foi removido no segundo pop().",
                "Incorreta: 4 permanece na base da pilha.",
                "Correta! push(5) foi a última inserção após o último pop(), deixando a pilha com [4, 9, 5] e 5 no topo.",
                "Incorreta: 7 foi removido no primeiro pop().",
                "Incorreta: 9 está logo abaixo de 5."
            ]
        },
        {
            "id": "ed-s3-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Pilha Estática: Overflow e Underflow",
            "prompt": "<p>Em uma pilha estática <code>int v[6];</code> implementada segundo a convenção <code>topo = -1</code> para vazia, qual par de condições identifica corretamente <strong>Underflow</strong> (antes de <code>pop</code>) e <strong>Overflow</strong> (antes de <code>push</code>)?</p>",
            "code": "",
            "options": [
                "topo == -1 e topo == 5",
                "topo == 0 e topo == 6",
                "topo == -1 e topo == 6",
                "topo == 0 e topo == 5",
                "topo == 1 e topo == 6"
            ],
            "correct": 0,
            "explanations": [
                "Correta! Com topo = -1 indicando pilha vazia, os índices válidos são 0..5, logo a pilha enche quando topo == 5 (MAX - 1).",
                "Incorreta: topo == 0 significa 1 elemento em v[0], e índice 6 estoura o vetor.",
                "Incorreta: índice 6 está fora dos limites 0..5 de int v[6].",
                "Incorreta: topo == 0 ainda contém v[0] válido.",
                "Incorreta: topo == 1 indica dois elementos."
            ]
        },
        {
            "id": "ed-s3-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Pilha Dinâmica Encadeada",
            "prompt": "<p>Sobre uma pilha dinâmica por lista simplesmente encadeada com ponteiro <code>No *topo</code>, assinale a afirmação <strong>CORRETA</strong>:</p>",
            "code": "",
            "options": [
                "A função push() tem complexidade O(n), pois precisa achar o último nó da lista.",
                "Ao executar pop(), deve-se chamar free(topo) antes de ler topo->prox para economizar uma variável.",
                "A capacidade máxima é fixa em tempo de compilação.",
                "É necessário manter ponteiro ant em cada nó para remover do topo em O(1).",
                "Inserção e remoção ocorrem na cabeça da lista em O(1), exigindo ponteiro auxiliar antes de free() no pop()."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: push insere na cabeça da lista em O(1).",
                "Incorreta: chamar free(topo) antes de ler topo->prox causa Use-After-Free.",
                "Incorreta: a lista cresce dinamicamente na Heap enquanto houver memória.",
                "Incorreta: como toda ação ocorre na cabeça (topo), lista simplesmente encadeada basta para O(1).",
                "Correta! Head insertion/deletion mantém push e pop em O(1) e aux salva o nó antes de liberar."
            ]
        },
        {
            "id": "ed-s3-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Validação de Parênteses e Aninhamento",
            "prompt": "<p>Ao validar a string <code>\"{[()]()}\"</code> com uma pilha de delimitadores, qual é a altura máxima (quantidade máxima simultânea de caracteres) atingida pela pilha durante toda a execução?</p>",
            "code": "",
            "options": [
                "2",
                "3",
                "4",
                "5",
                "8"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: antes do primeiro ')', entram '{', '[' e '(' juntos.",
                "Correta! Ao ler '{', '[' e '(', a pilha atinge 3 itens; ')' desempilha '(', ']' desempilha '[', depois '(' entra e sai, mantendo máximo 3.",
                "Incorreta: os parênteses finais '()' só entram após ')' e ']' fecharem os internos.",
                "Incorreta: nunca há 5 aberturas pendentes.",
                "Incorreta: 8 é o tamanho total da string, não o pico da pilha."
            ]
        },
        {
            "id": "ed-s3-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Avaliação de Expressão Pós-Fixa (RPN)",
            "prompt": "<p>Qual é o resultado da expressão pós-fixa (RPN) <code>12 4 - 2 / 5 +</code>?</p>",
            "code": "",
            "options": [
                "1",
                "7",
                "11",
                "9",
                "-1"
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: erro na ordem dos operadores.",
                "Incorreta: 12 - 4 = 8; 8 / 2 = 4; 4 + 5 = 9.",
                "Incorreta: somou errado após a divisão.",
                "Correta! (12 - 4) = 8; (8 / 2) = 4; (4 + 5) = 9.",
                "Incorreta: inverteria a ordem de subtração para 4 - 12."
            ]
        },
        {
            "id": "ed-s3-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Fila Linear vs Fila Circular",
            "prompt": "<p>Qual é o principal motivo técnico pelo qual se adota aritmética modular <code>(i + 1) % MAX</code> na implementação de filas estáticas em vetor?</p>",
            "code": "",
            "options": [
                "Reduzir a complexidade de consulta da frente de O(n) para O(log n).",
                "Transformar a fila FIFO em uma fila de prioridade máxima.",
                "Reaproveitar as posições liberadas no início do vetor sem deslocar elementos em O(n), mantendo enfileirar e desenfileirar em O(1).",
                "Evitar a necessidade de testar se a fila está vazia.",
                "Permitir armazenar strings de tamanho ilimitado dentro de um vetor de int."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: consultar a frente já é O(1) acessando v[ini].",
                "Incorreta: fila circular mantém política estritamente FIFO.",
                "Correta! O wrap-around elimina tanto o falso overflow quanto o custo O(n) do shift.",
                "Incorreta: continua sendo obrigatório verificar fila vazia antes de remover.",
                "Incorreta: não altera o tipo nem o limite máximo MAX do vetor."
            ]
        },
        {
            "id": "ed-s3-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Capacidade útil na Fila Circular com sentinela",
            "prompt": "<p>Em uma fila circular de vetor <code>int v[10];</code> que não possui contador <code>qtd</code> (usa <code>ini == fim</code> para vazia e <code>(fim + 1) % 10 == ini</code> para cheia), quantos elementos cabem no máximo e em que situação <code>ini == 9</code> e <code>fim == 0</code> indica fila vazia?</p>",
            "code": "",
            "options": [
                "Cabem 10 elementos; indica fila vazia.",
                "Cabem 9 elementos; NÃO indica fila vazia, indica que há 1 elemento em v[9].",
                "Cabem 9 elementos; indica fila cheia.",
                "Cabem 8 elementos; indica fila vazia.",
                "Cabem 10 elementos; indica fila cheia."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: 1 posição fica reservada, logo cabem 9 elementos; além disso ini(9) != fim(0).",
                "Correta! Capacidade útil é MAX - 1 = 9; como (9 + 1) % 10 == 0 == fim, há exatamente 1 elemento (em v[9]).",
                "Incorreta: cheia seria (fim + 1) % 10 == ini, ou seja, fim == 8 quando ini == 9.",
                "Incorreta: apenas 1 célula é reservada (MAX - 1 = 9).",
                "Incorreta: nem a capacidade é 10, nem está cheia."
            ]
        },
        {
            "id": "ed-s3-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Fila Dinâmica e Ponteiros Descritores",
            "prompt": "<p>Considere uma fila dinâmica vazia (<code>f-&gt;frente = NULL; f-&gt;tras = NULL;</code>). Após executar <code>enfileirar(&amp;f, 10)</code>, <code>enfileirar(&amp;f, 20)</code> e <code>desenfileirar(&amp;f, &amp;x)</code>, para onde apontam <code>f.frente</code> e <code>f.tras</code>?</p>",
            "code": "",
            "options": [
                "Ambos apontam para o mesmo nó restante (valor 20).",
                "f.frente aponta para o nó 20 e f.tras vale NULL.",
                "f.frente vale NULL e f.tras aponta para o nó 20.",
                "Ambos valem NULL.",
                "f.frente aponta para o nó 10 e f.tras aponta para o nó 20."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Restando apenas o nó 20, ele é simultaneamente o primeiro (frente) e o último (tras) elemento da fila.",
                "Incorreta: tras só vira NULL quando a fila fica totalmente vazia.",
                "Incorreta: a fila ainda contém 20, logo frente aponta para 20.",
                "Incorreta: apenas 1 elemento foi removido dos 2 inseridos.",
                "Incorreta: o nó 10 já foi removido e liberado com free()."
            ]
        },
        {
            "id": "ed-s3-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Deque Circular e Fila de Prioridade",
            "prompt": "<p>Assinale a alternativa <strong>CORRETA</strong> envolvendo Deques e Filas de Prioridade:</p>",
            "code": "",
            "options": [
                "Um Deque só pode ser implementado com vetor, nunca com lista encadeada.",
                "Em uma Fila de Prioridade sobre lista ordenada, tanto inserção quanto remoção ocorrem em O(1).",
                "No Heap Binário, a remoção do elemento prioritário custa O(n).",
                "Em um Deque circular de tamanho MAX, inserir na frente recua o cursor com ini = (ini - 1 + MAX) % MAX; e na Fila de Prioridade por Heap inserção e extração custam O(log n).",
                "Um Deque não consegue simular uma Pilha."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: LDE (lista duplamente encadeada) implementa Deque em O(1).",
                "Incorreta: lista ordenada insere em O(n).",
                "Incorreta: no Heap Binário a remoção custa O(log n).",
                "Correta! Soma MAX para evitar módulo negativo em C e descreve exatamente a complexidade do Heap.",
                "Incorreta: restringindo um Deque a inserir_tras e remover_tras (ou inserir_frente e remover_frente), ele funciona exatamente como Pilha."
            ]
        },
        {
            "id": "ed-s3-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Simulação Fila com Duas Pilhas e Sistemas Reais",
            "prompt": "<p>Na simulação de uma Fila FIFO com duas Pilhas (<code>P_in</code> e <code>P_out</code>) e nas aplicações de filas em sistemas, é <strong>CORRETO</strong> afirmar:</p>",
            "code": "",
            "options": [
                "A Busca em Largura (BFS) em grafos usa uma Pilha LIFO para visitar os vizinhos mais distantes antes dos mais próximos.",
                "Na fila com duas pilhas, cada chamada a enfileirar() transfere toda P_out de volta para P_in em O(n).",
                "Na fila com duas pilhas, o pior caso individual de desenfileirar() é O(1), nunca O(n).",
                "Round-Robin usa uma Pilha para atender primeiro o processo recém-chegado, evitando starvation.",
                "Na fila com duas pilhas, P_in só é transferida para P_out quando P_out está vazia durante desenfileirar(), resultando em O(1) amortizado por operação."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: BFS usa Fila FIFO para explorar nível por nível; DFS usa Pilha.",
                "Incorreta: devolver tudo a P_in em todo enqueue quebraria a complexidade para O(n).",
                "Incorreta: o pior caso isolado de desenfileirar() é O(n) no momento da transferência; O(1) é o custo amortizado.",
                "Incorreta: Round-Robin usa Fila circular (FIFO); pilha causaria starvation dos antigos.",
                "Correta! É a invariante clássica de Cormen 10.1-6 garantindo ordem FIFO e O(1) amortizado."
            ]
        },
        {
            "id": "ed-s3-q11",
            "part": 2,
            "type": "trace",
            "points": 1.0,
            "title": "Teste de mesa: Fila Circular com Wrap-around",
            "prompt": "<p>Faça o teste de mesa do programa em C abaixo que opera uma <strong>Fila Circular</strong> de tamanho <code>MAX = 4</code> (usando contador <code>qtd</code>) e informe a saída exata e o comportamento dos índices.</p>",
            "code": (
                "#include <stdio.h>\n"
                "#define MAX 4\n\n"
                "int main(void) {\n"
                "    int v[4] = {0, 0, 0, 0};\n"
                "    int ini = 0, fim = 0, qtd = 0;\n"
                "    int ops[6] = {10, 20, 30, 40, 50, 60};\n\n"
                "    for (int i = 0; i < 3; i++) {\n"
                "        v[fim] = ops[i];\n"
                "        fim = (fim + 1) % MAX;\n"
                "        qtd++;\n"
                "    }\n"
                "    int s1 = v[ini]; ini = (ini + 1) % MAX; qtd--;\n"
                "    int s2 = v[ini]; ini = (ini + 1) % MAX; qtd--;\n\n"
                "    for (int i = 3; i < 6; i++) {\n"
                "        if (qtd < MAX) {\n"
                "            v[fim] = ops[i];\n"
                "            fim = (fim + 1) % MAX;\n"
                "            qtd++;\n"
                "        }\n"
                "    }\n"
                "    printf(\"%d %d | ini=%d fim=%d qtd=%d\\n\", s1, s2, ini, fim, qtd);\n"
                "    return 0;\n"
                "}"
            ),
            "partAPrompt": "Parte A (0,6 pt): Qual é a saída exata impressa no console (stdout)?",
            "partAPoints": 0.6,
            "expectedOutput": "10 20 | ini=2 fim=2 qtd=4",
            "partBPrompt": "Parte B (0,4 pt): Explique como ocorre o wrap-around de fim durante a segunda fase e por que ops[5] (60) entra em v[1] deixando ini == fim == 2 sem confundir com fila vazia.",
            "partBPoints": 0.4,
            "partBKeywords": ["wrap", "modulo", "qtd", "v[0]", "v[1]", "cheia", "circular"],
            "partBModel": "Após inserir 10, 20 e 30 (fim=3, ini=0) e remover s1=10 e s2=20 (ini=2, qtd=1), a inserção de 40 grava em v[3] e o módulo (3 + 1) % 4 leva fim para 0 (wrap-around). Em seguida, 50 entra em v[0] (fim=1) e 60 entra em v[1] (fim=2, qtd=4). Apesar de ini == fim == 2, a variável qtd == 4 distingue sem ambiguidade que a fila está cheia e não vazia.",
            "traceSteps": [
                {"line": 9, "vars": {"v": "[10, 20, 30, 0]", "ini": "0", "fim": "3", "qtd": "3"}, "note": "1º laço insere 10, 20 e 30 nas posições 0, 1 e 2."},
                {"line": 14, "vars": {"s1": "10", "s2": "20", "ini": "2", "fim": "3", "qtd": "1"}, "note": "Duas remoções leem s1=10 e s2=20, avançando ini para 2."},
                {"line": 18, "vars": {"v": "[10, 20, 30, 40]", "fim": "0", "qtd": "2"}, "note": "ops[3]=40 vai para v[3]; fim = (3+1)%4 = 0 (wrap-around)."},
                {"line": 18, "vars": {"v": "[50, 20, 30, 40]", "fim": "1", "qtd": "3"}, "note": "ops[4]=50 reaproveita v[0]; fim = 1."},
                {"line": 18, "vars": {"v": "[50, 60, 30, 40]", "fim": "2", "qtd": "4"}, "note": "ops[5]=60 reaproveita v[1]; fim = 2 e qtd = 4 (cheia)."},
                {"line": 23, "vars": {"stdout": "10 20 | ini=2 fim=2 qtd=4"}, "note": "printf exibe os dois removidos e os cursores finais."}
            ]
        },
        {
            "id": "ed-s3-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: Fila Dinâmica Encadeada em C",
            "prompt": "<p>A implementação da <strong>Fila Dinâmica</strong> abaixo possui <strong>4 bugs</strong> graves de ponteiros e gerenciamento de memória. Identifique as linhas defeituosas e descreva a correção de cada bug.</p>",
            "numberedCode": [
                "#include <stdio.h>",
                "#include <stdlib.h>",
                "",
                "typedef struct No { int dado; struct No *prox; } No;",
                "typedef struct { No *frente; No *tras; } Fila;",
                "",
                "void enfileirar(Fila *f, int x) {",
                "    No *novo = (No *) malloc(sizeof(No));",
                "    novo->dado = x; novo->prox = NULL;",
                "    if (f->tras == NULL) {",
                "        f->tras = novo;",
                "    } else {",
                "        f->tras->prox = novo;",
                "        f->tras = novo;",
                "    }",
                "}",
                "",
                "int desenfileirar(Fila *f, int *x) {",
                "    if (f->frente == NULL) return 0;",
                "    No *aux = f->frente;",
                "    *x = aux->dado;",
                "    free(aux);",
                "    f->frente = aux->prox;",
                "    return 1;",
                "}",
                "",
                "void destruir(Fila *f) {",
                "    for (No *p = f->frente; p != NULL; p = p->prox) {",
                "        free(p);",
                "    }",
                "    f->frente = NULL; f->tras = NULL;",
                "}"
            ],
            "bugs": [
                {
                    "line": 11,
                    "altLines": [10, 12],
                    "problem": "Ao inserir na fila vazia (f->tras == NULL), atualiza apenas f->tras = novo e esquece f->frente = novo, deixando frente como NULL.",
                    "desc": "Falta atribuir f->frente = novo quando a fila está vazia.",
                    "fix": "f->frente = novo; f->tras = novo;",
                    "keywords": ["frente", "novo", "11", "vazia"],
                    "explanation": "Na primeira inserção, frente e tras devem apontar ambos para o novo nó."
                },
                {
                    "line": 22,
                    "altLines": [23],
                    "problem": "Use-After-Free: free(aux) é chamado na linha 22 antes de ler aux->prox na linha 23.",
                    "desc": "free(aux) ocorre antes de avançar f->frente = aux->prox.",
                    "fix": "Avançar f->frente = aux->prox; antes de chamar free(aux);",
                    "keywords": ["free", "aux->prox", "22", "23", "use-after-free"],
                    "explanation": "Nunca desreferencie um ponteiro após liberá-lo com free()."
                },
                {
                    "line": 23,
                    "altLines": [24],
                    "problem": "Falta atualizar f->tras = NULL quando f->frente se torna NULL ao remover o último nó (dangling pointer em tras).",
                    "desc": "Ao esvaziar a fila, f->tras continua apontando para o nó liberado.",
                    "fix": "if (f->frente == NULL) f->tras = NULL;",
                    "keywords": ["tras", "null", "dangling", "ultimo", "23", "24"],
                    "explanation": "Sem zerar tras, o próximo enfileirar acessa memória já liberada."
                },
                {
                    "line": 28,
                    "altLines": [29],
                    "problem": "Use-After-Free no laço for de destruir(): p = p->prox é executado depois de free(p) na linha 29.",
                    "desc": "O incremento p = p->prox lê memória já liberada por free(p).",
                    "fix": "Usar while salvando No *prox = p->prox; antes de free(p); e avançando p = prox;",
                    "keywords": ["28", "29", "destruir", "p->prox", "for", "while"],
                    "explanation": "Em listas encadeadas, salve o próximo ponteiro antes de chamar free(p)."
                }
            ]
        },
        {
            "id": "ed-s3-q13",
            "part": 2,
            "type": "step_code",
            "points": 1.0,
            "title": "Implementação Guiada: Fila Circular com Comandos",
            "prompt": "<p>Responda à Parte A teórica e implemente a Fila Circular em C na Parte B.</p>",
            "partAPrompt": "Parte A (0,4 pt): Por que uma fila circular em vetor usa (i + 1) % MAX para avançar e, no caso de um Deque circular, por que é necessário somar MAX em (i - 1 + MAX) % MAX ao recuar?",
            "partAPoints": 0.4,
            "partAKeywords": ["wrap", "modulo", "negativo", "indice", "o(1)", "max", "deslocamento"],
            "partAModel": "O operador (i + 1) % MAX faz o cursor retornar ao índice 0 após MAX - 1 (wrap-around), permitindo reaproveitar o início do vetor em O(1) sem deslocar elementos. Já ao recuar em um deque circular, quando i == 0 a subtração (0 - 1) % MAX em C resultaria em -1 (índice inválido); somar MAX em (i - 1 + MAX) % MAX garante um dividendo positivo e retorno correto para MAX - 1.",
            "partBPrompt": "Parte B (0,6 pt): Leia um inteiro q (quantidade de operações) e implemente uma fila circular de capacidade máxima 4 (com campo qtd). Para cada operação: se op == 1, leia um inteiro x e enfileire (se cheia, imprima 'CHEIA'); se op == 2, desenfileire e imprima o valor removido (se vazia, imprima 'VAZIA'). Ao final, imprima 'Qtd: <qtd>'.",
            "partBPoints": 0.6,
            "ioExample": "Entrada:\n6\n1 10\n1 20\n2\n1 30\n1 40\n2\n\nSaída:\n10\n20\nQtd: 2",
            "starter": (
                "#include <stdio.h>\n\n"
                "int main(void) {\n"
                "    int v[4];\n"
                "    int ini = 0, fim = 0, qtd = 0;\n"
                "    int q;\n"
                "    scanf(\"%d\", &q);\n"
                "    // Leia cada operacao (1 x ou 2) e execute na fila circular de tamanho 4\n"
                "    printf(\"Qtd: %d\\n\", qtd);\n"
                "    return 0;\n"
                "}\n"
            ),
            "tests": [
                {
                    "stdin": "6\n1 10\n1 20\n2\n1 30\n1 40\n2\n",
                    "stdout": "10\n20\nQtd: 2\n"
                },
                {
                    "stdin": "7\n2\n1 5\n1 6\n1 7\n1 8\n1 9\n2\n",
                    "stdout": "VAZIA\nCHEIA\n5\nQtd: 3\n"
                },
                {
                    "stdin": "8\n1 1\n1 2\n1 3\n2\n2\n1 4\n1 5\n2\n",
                    "stdout": "1\n2\n3\nQtd: 2\n"
                }
            ],
            "modelCode": (
                "#include <stdio.h>\n\n"
                "#define MAX 4\n\n"
                "int main(void) {\n"
                "    int v[4];\n"
                "    int ini = 0, fim = 0, qtd = 0;\n"
                "    int q, i, op, x;\n"
                "    scanf(\"%d\", &q);\n"
                "    for (i = 0; i < q; i++) {\n"
                "        scanf(\"%d\", &op);\n"
                "        if (op == 1) {\n"
                "            scanf(\"%d\", &x);\n"
                "            if (qtd == 4) {\n"
                "                printf(\"CHEIA\\n\");\n"
                "            } else {\n"
                "                v[fim] = x;\n"
                "                fim = (fim + 1) % 4;\n"
                "                qtd++;\n"
                "            }\n"
                "        } else if (op == 2) {\n"
                "            if (qtd == 0) {\n"
                "                printf(\"VAZIA\\n\");\n"
                "            } else {\n"
                "                printf(\"%d\\n\", v[ini]);\n"
                "                ini = (ini + 1) % 4;\n"
                "                qtd--;\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "    printf(\"Qtd: %d\\n\", qtd);\n"
                "    return 0;\n"
                "}\n"
            ),
            "solutionNote": "Mantém v[4], ini, fim e qtd. Usa aritmética modular (fim + 1) % 4 e (ini + 1) % 4 para garantir complexidade O(1) e detectar CHEIA (qtd == 4) ou VAZIA (qtd == 0)."
        },
        {
            "id": "ed-s3-q14",
            "part": 2,
            "type": "code",
            "points": 2.0,
            "title": "Problema Completo: Fila FIFO Implementada com Duas Pilhas",
            "prompt": (
                "<p>Implemente em C uma <strong>Fila FIFO utilizando exclusivamente duas Pilhas</strong> (<code>pIn</code> para entrada e <code>pOut</code> para saída), usando vetores estáticos de tamanho 100.</p>"
                "<ol>"
                "<li>Leia um inteiro <code>q</code> representando a quantidade de comandos.</li>"
                "<li>Para cada comando:<ul>"
                "<li><code>1 x</code>: enfileira o inteiro <code>x</code> (empilhando em <code>pIn</code>).</li>"
                "<li><code>2</code>: desenfileira o elemento da frente da fila e imprime seu valor (ou <code>VAZIA</code> se ambas as pilhas estiverem vazias). Lembre-se de transferir <code>pIn</code> para <code>pOut</code> <strong>apenas</strong> quando <code>pOut</code> estiver vazia.</li>"
                "<li><code>3</code>: consulta e imprime o elemento atualmente na frente da fila sem removê-lo (ou <code>VAZIA</code>).</li>"
                "</ul></li>"
                "</ol>"
            ),
            "ioExample": "Entrada:\n7\n1 10\n1 20\n3\n2\n1 30\n2\n2\n\nSaída:\n10\n10\n20\n30",
            "starter": (
                "#include <stdio.h>\n\n"
                "int main(void) {\n"
                "    int pIn[100];\n"
                "    int pOut[100];\n"
                "    int topIn = -1, topOut = -1;\n"
                "    int q, i, op, x;\n"
                "    scanf(\"%d\", &q);\n"
                "    // Processe os comandos 1 x (enfileirar), 2 (desenfileirar) e 3 (frente)\n"
                "    return 0;\n"
                "}\n"
            ),
            "tests": [
                {
                    "stdin": "7\n1 10\n1 20\n3\n2\n1 30\n2\n2\n",
                    "stdout": "10\n10\n20\n30\n"
                },
                {
                    "stdin": "5\n2\n3\n1 42\n3\n2\n",
                    "stdout": "VAZIA\nVAZIA\n42\n42\n"
                },
                {
                    "stdin": "6\n1 5\n1 8\n2\n1 9\n3\n2\n",
                    "stdout": "5\n8\n8\n"
                }
            ],
            "modelCode": (
                "#include <stdio.h>\n\n"
                "int main(void) {\n"
                "    int pIn[100];\n"
                "    int pOut[100];\n"
                "    int topIn = -1, topOut = -1;\n"
                "    int q, i, op, x;\n"
                "    scanf(\"%d\", &q);\n"
                "    for (i = 0; i < q; i++) {\n"
                "        scanf(\"%d\", &op);\n"
                "        if (op == 1) {\n"
                "            scanf(\"%d\", &x);\n"
                "            if (topIn < 99) {\n"
                "                topIn++;\n"
                "                pIn[topIn] = x;\n"
                "            }\n"
                "        } else {\n"
                "            if (topOut == -1) {\n"
                "                while (topIn >= 0) {\n"
                "                    topOut++;\n"
                "                    pOut[topOut] = pIn[topIn];\n"
                "                    topIn--;\n"
                "                }\n"
                "            }\n"
                "            if (topOut == -1) {\n"
                "                printf(\"VAZIA\\n\");\n"
                "            } else if (op == 2) {\n"
                "                printf(\"%d\\n\", pOut[topOut]);\n"
                "                topOut--;\n"
                "            } else if (op == 3) {\n"
                "                printf(\"%d\\n\", pOut[topOut]);\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "    return 0;\n"
                "}\n"
            ),
            "solutionNote": "Implementa a fila FIFO clássica com duas pilhas (Cormen 10.1-6): enfileirar apenas dá push em pIn; desenfileirar e frente transferem pIn -> pOut somente quando topOut == -1, preservando a ordem FIFO e custo O(1) amortizado."
        }
    ]
}


def build_module() -> dict:
    return {
        "topics": TOPICS_ED3,
        "mcqs": MCQS_ED3,
        "certo_errado": CERTO_ERRADO_ED3,
        "classical": CLASSICAL_ED3,
        "simulado": SIMULADO_ED3,
    }
