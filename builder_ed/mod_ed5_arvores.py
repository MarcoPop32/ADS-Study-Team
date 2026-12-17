# -*- coding: utf-8 -*-
"""Módulo ED 05 — Árvores Binárias, ABB, AVL e Heaps (Frente ED II)."""
from __future__ import annotations


TOPICS = [
    {
        "id": "ed-5-1",
        "num": "5.1",
        "title": "Conceitos e Terminologia (Raiz, Folha, Grau, Profundidade, Altura)",
        "pdfRef": "Drozdek 4ª ed. Cap. 6 (6.1, pp. 232-237); Cormen 3ª ed. Cap. 10 (10.4, pp. 210-213)",
        "summary": (
            "Compreenda a definição recursiva de árvore enraizada e domine a terminologia oficial: "
            "raiz, nó interno, folha, grau, nível, profundidade e altura."
        ),
        "conceptHtml": (
            "<p>Uma <strong>árvore</strong> é uma estrutura de dados hierárquica não linear composta por um conjunto finito "
            "de elementos denominados <strong>nós</strong> (ou vértices) conectados por <strong>arestas</strong> direcionadas "
            "de pai para filho. Diferentemente de listas, pilhas e filas, um nó em uma árvore pode apontar para múltiplos sucessores.</p>"
            "<ul>"
            "<li><strong>Raiz:</strong> único nó sem predecessor (pai); é o ponto de entrada de toda a árvore.</li>"
            "<li><strong>Folha (nó externo):</strong> nó sem filhos (grau de saída igual a <code>0</code>).</li>"
            "<li><strong>Nó interno:</strong> nó que possui pelo menos um filho (grau &ge; 1).</li>"
            "<li><strong>Grau de um nó:</strong> quantidade de subárvores (filhos diretos) do nó; o <strong>grau da árvore</strong> é o maior grau entre todos os seus nós.</li>"
            "<li><strong>Profundidade (nível) de um nó:</strong> comprimento do único caminho da raiz até o nó (a raiz tem profundidade <code>0</code>).</li>"
            "<li><strong>Altura de um nó:</strong> comprimento do maior caminho descendente do nó até uma folha; folhas têm altura <code>0</code>, e a <strong>altura da árvore</strong> é a altura da raiz (árvore vazia tem altura <code>-1</code> na convenção por arestas).</li>"
            "</ul>"
            "<p>Toda árvore não vazia com <code>n</code> nós possui exatamente <code>n - 1</code> arestas, pois todo nó exceto a raiz tem exatamente um pai.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int chave;
    struct No *esq;
    struct No *dir;
} No;

No *criar_no(int chave);
int altura(const No *raiz);
int contar_folhas(const No *raiz);
void liberar_arvore(No *raiz);

No *criar_no(int chave) {
    No *novo = (No *) malloc(sizeof(No));
    if (novo == NULL) return NULL;
    novo->chave = chave;
    novo->esq = NULL;
    novo->dir = NULL;
    return novo;
}

/* Altura por arestas: arvore vazia = -1, folha = 0 */
int altura(const No *raiz) {
    if (raiz == NULL) return -1;
    int he = altura(raiz->esq);
    int hd = altura(raiz->dir);
    return 1 + (he > hd ? he : hd);
}

int contar_folhas(const No *raiz) {
    if (raiz == NULL) return 0;
    if (raiz->esq == NULL && raiz->dir == NULL) return 1;
    return contar_folhas(raiz->esq) + contar_folhas(raiz->dir);
}

void liberar_arvore(No *raiz) {
    if (raiz == NULL) return;
    liberar_arvore(raiz->esq);
    liberar_arvore(raiz->dir);
    free(raiz);
}

int main(void) {
    No *raiz = criar_no(50);
    raiz->esq = criar_no(30);
    raiz->dir = criar_no(70);
    raiz->esq->esq = criar_no(20);

    printf("Altura: %d | Folhas: %d\\n", altura(raiz), contar_folhas(raiz));
    liberar_arvore(raiz);
    return 0;
}""",
        "logicSteps": [
            "O caso base raiz == NULL retorna -1 para altura, garantindo que uma única folha tenha 1 + max(-1, -1) = 0.",
            "Para cada nó, calcula-se recursivamente a altura das subárvores esquerda (he) e direita (hd), somando 1 aresta até o maior lado.",
            "Um nó só é contado como folha quando ambos os ponteiros esq e dir são NULL simultaneamente.",
            "Ao final, a liberação percorre as subárvores antes de chamar free(raiz) para evitar acesso a memória já liberada.",
        ],
        "pitfall": (
            "Misturar as duas convenções de altura na mesma prova! Pela convenção padrão de Cormen/Drozdek (arestas), "
            "uma árvore vazia tem altura <code>-1</code> e uma folha isolada tem altura <code>0</code>. Alguns autores "
            "contam <em>número de nós</em> no caminho (folha = <code>1</code>, vazia = <code>0</code>). Sempre verifique a convenção usada no enunciado."
        ),
        "memoryDiagram": {
            "caption": "Árvore binária de 4 nós na Heap: raiz (50) com altura 2 e duas folhas (20 e 70).",
            "cells": [
                {"idx": 0, "addr": "0x2000", "val": "50 | 0x2020 | 0x2040", "tag": "raiz (nivel 0, h=2)"},
                {"idx": 1, "addr": "0x2020", "val": "30 | 0x2060 | NULL", "tag": "filho esq (nivel 1, h=1)"},
                {"idx": 2, "addr": "0x2040", "val": "70 | NULL | NULL", "tag": "folha (nivel 1, h=0)"},
                {"idx": 3, "addr": "0x2060", "val": "20 | NULL | NULL", "tag": "folha (nivel 2, h=0)"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-1",
                "tabLabel": "Altura Recursiva",
                "badge": "Recursão • O(n)",
                "title": "Cálculo da altura h(raiz) na árvore [50, 30, 70, 20]",
                "desc": "Acompanhe o retorno bottom-up das alturas de cada subárvore até a raiz.",
                "kind": "1d",
                "codeLines": [
                    "int h20 = altura(no20); // filhos NULL",
                    "int h30 = 1 + max(h20, -1);",
                    "int h70 = altura(no70); // filhos NULL",
                    "int h50 = 1 + max(h30, h70);",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"no": "20", "he": "-1", "hd": "-1", "ret": "0"},
                        "note": "Folha 20 recebe -1 dos dois ponteiros NULL e retorna 1 + (-1) = 0.",
                        "cells": [
                            {"idx": 0, "addr": "h(50)", "label": "raiz 50", "val": "?", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "h(30)", "label": "nó 30", "val": "?", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "h(20)", "label": "folha 20", "val": "0", "active": True, "ptrs": ["ret"]},
                            {"idx": 3, "addr": "h(70)", "label": "folha 70", "val": "?", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"no": "30", "he": "0", "hd": "-1", "ret": "1"},
                        "note": "Nó 30 tem h(esq)=0 e h(dir)=-1; logo sua altura é 1 + max(0, -1) = 1.",
                        "cells": [
                            {"idx": 0, "addr": "h(50)", "label": "raiz 50", "val": "?", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "h(30)", "label": "nó 30", "val": "1", "active": True, "ptrs": ["ret"]},
                            {"idx": 2, "addr": "h(20)", "label": "folha 20", "val": "0", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "h(70)", "label": "folha 70", "val": "?", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"no": "70", "he": "-1", "hd": "-1", "ret": "0"},
                        "note": "Folha 70 retorna altura 0.",
                        "cells": [
                            {"idx": 0, "addr": "h(50)", "label": "raiz 50", "val": "?", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "h(30)", "label": "nó 30", "val": "1", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "h(20)", "label": "folha 20", "val": "0", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "h(70)", "label": "folha 70", "val": "0", "active": True, "ptrs": ["ret"]},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"no": "50", "h30": "1", "h70": "0", "altura": "2"},
                        "note": "Raiz 50 calcula 1 + max(1, 0) = 2. A árvore possui altura 2.",
                        "cells": [
                            {"idx": 0, "addr": "h(50)", "label": "raiz 50", "val": "2", "active": True, "ptrs": ["raiz"]},
                            {"idx": 1, "addr": "h(30)", "label": "nó 30", "val": "1", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "h(20)", "label": "folha 20", "val": "0", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "h(70)", "label": "folha 70", "val": "0", "active": False, "ptrs": []},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-2",
        "num": "5.2",
        "title": "Árvore Binária Estrita, Completa e Cheia (Propriedades Numéricas)",
        "pdfRef": "Drozdek 4ª ed. Cap. 6 (6.1-6.2, pp. 232-240)",
        "summary": (
            "Diferencie árvore binária estrita (própria), completa e cheia (perfeita) e aplique as "
            "fórmulas exatas que relacionam nós, folhas, altura e ponteiros nulos."
        ),
        "conceptHtml": (
            "<p>Uma <strong>árvore binária</strong> é uma árvore ordenada em que cada nó possui no máximo dois filhos, "
            "distinguidos explicitamente como <em>filho esquerdo</em> e <em>filho direito</em>.</p>"
            "<ul>"
            "<li><strong>Árvore Binária Estrita (ou Própria / Full):</strong> todo nó possui exatamente <code>0</code> ou <code>2</code> filhos (ninguém tem apenas 1 filho).</li>"
            "<li><strong>Árvore Binária Cheia (ou Perfeita):</strong> todos os níveis de <code>0</code> até <code>h</code> estão totalmente preenchidos; todas as folhas estão no mesmo nível <code>h</code> e todos os nós internos têm grau 2.</li>"
            "<li><strong>Árvore Binária Completa (Complete):</strong> todos os níveis de <code>0</code> até <code>h - 1</code> estão totalmente preenchidos, e o último nível <code>h</code> está preenchido da esquerda para a direita sem lacunas (base dos <em>Heaps</em>).</li>"
            "</ul>"
            "<p><strong>Propriedades numéricas essenciais (com raiz no nível 0 e altura <code>h</code>):</strong></p>"
            "<ul>"
            "<li>Máximo de nós no nível <code>k</code>: <code>2^k</code>.</li>"
            "<li>Número exato de nós de uma árvore cheia de altura <code>h</code>: <code>n = 2^(h+1) - 1</code>.</li>"
            "<li>Número de folhas em árvore estrita com <code>I</code> nós internos: <code>F = I + 1</code>.</li>"
            "<li>Altura mínima para armazenar <code>n</code> nós: <code>h_min = floor(log2(n))</code>.</li>"
            "<li>Quantidade de ponteiros <code>NULL</code> em qualquer árvore binária de <code>n</code> nós: exatamente <code>n + 1</code>.</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int chave;
    struct No *esq;
    struct No *dir;
} No;

int eh_estrita(const No *r);
int contar_nos(const No *r);
int contar_ponteiros_nulos(const No *r);

int eh_estrita(const No *r) {
    if (r == NULL) return 1;
    if ((r->esq == NULL && r->dir != NULL) || (r->esq != NULL && r->dir == NULL)) {
        return 0; /* possui exatamente 1 filho: viola estrita */
    }
    return eh_estrita(r->esq) && eh_estrita(r->dir);
}

int contar_nos(const No *r) {
    if (r == NULL) return 0;
    return 1 + contar_nos(r->esq) + contar_nos(r->dir);
}

int contar_ponteiros_nulos(const No *r) {
    if (r == NULL) return 1;
    return contar_ponteiros_nulos(r->esq) + contar_ponteiros_nulos(r->dir);
}

int main(void) {
    No n3 = {30, NULL, NULL}, n2 = {20, NULL, NULL};
    No n1 = {10, &n2, &n3};
    int total = contar_nos(&n1);
    int nulos = contar_ponteiros_nulos(&n1);
    printf("Estrita: %d | Nos: %d | Ponteiros NULL: %d\\n",
           eh_estrita(&n1), total, nulos);
    return 0;
}""",
        "logicSteps": [
            "Em eh_estrita(), verifica-se se algum nó tem exatamente um filho (um NULL e o outro não-NULL); se sim, retorna 0 imediatamente.",
            "Em contar_ponteiros_nulos(), cada chamada que encontra NULL contribui com 1 link vazio; para n nós há sempre 2n campos ponteiros e n-1 arestas ocupadas, restando 2n - (n - 1) = n + 1 nulos.",
            "Para n = 3 nós (n1 com dois filhos n2 e n3), o programa confirma eh_estrita = 1 e ponteiros NULL = 4.",
        ],
        "pitfall": (
            "Confundir a terminologia em inglês de Drozdek e Cormen: alguns livros traduzem <em>full binary tree</em> como "
            "\"árvore estritamente binária\" (0 ou 2 filhos) e <em>complete</em> como \"cheia\" ou \"quase completa\". "
            "Na dúvida, descreva a propriedade estrutural (graus 0/2 vs. preenchimento da esquerda para a direita vs. todos os níveis cheios)."
        ),
        "memoryDiagram": {
            "caption": "Relação estrutural em árvore cheia de altura h=2 (n = 7 nós, 4 folhas, 3 nós internos, 8 ponteiros NULL).",
            "cells": [
                {"idx": 0, "addr": "Nível 0", "val": "1 nó (2^0)", "tag": "raiz"},
                {"idx": 1, "addr": "Nível 1", "val": "2 nós (2^1)", "tag": "internos"},
                {"idx": 2, "addr": "Nível 2", "val": "4 nós (2^2)", "tag": "folhas = I + 1"},
                {"idx": 3, "addr": "Links", "val": "6 arestas / 8 NULL", "tag": "total 14 ponteiros (2n)"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-2",
                "tabLabel": "Verificação Estrita",
                "badge": "Validação • O(n)",
                "title": "Testando se uma árvore é estritamente binária",
                "desc": "Observe a detecção imediata quando um nó possui apenas um filho.",
                "kind": "1d",
                "codeLines": [
                    "if (r == NULL) return 1;",
                    "if ((r->esq == NULL) != (r->dir == NULL)) return 0;",
                    "return eh_estrita(r->esq) && eh_estrita(r->dir);",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"r": "10", "esq": "20", "dir": "30"},
                        "note": "Inicia verificação na raiz 10: r != NULL, então segue para testar quantidade de filhos.",
                        "cells": [
                            {"idx": 0, "addr": "nó 10", "label": "raiz", "val": "2 filhos", "active": True, "ptrs": ["r"]},
                            {"idx": 1, "addr": "nó 20", "label": "esq", "val": "1 filho", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "nó 30", "label": "dir", "val": "0 filhos", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"r": "10", "esq": "20", "dir": "30"},
                        "note": "Raiz 10 tem 2 filhos (não-NULL): passa no teste e desce para esq (20).",
                        "cells": [
                            {"idx": 0, "addr": "nó 10", "label": "raiz", "val": "2 filhos", "active": True, "ptrs": ["r"]},
                            {"idx": 1, "addr": "nó 20", "label": "esq", "val": "1 filho", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "nó 30", "label": "dir", "val": "0 filhos", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"r": "20", "esq": "40", "dir": "NULL"},
                        "note": "Nó 20 tem esq != NULL e dir == NULL (apenas 1 filho): viola definição estrita e retorna 0!",
                        "cells": [
                            {"idx": 0, "addr": "nó 10", "label": "raiz", "val": "2 filhos", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "nó 20", "label": "esq", "val": "FALHA (1 filho)", "active": True, "state": "eof", "ptrs": ["r"]},
                            {"idx": 2, "addr": "nó 30", "label": "dir", "val": "0 filhos", "active": False, "ptrs": []},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-3",
        "num": "5.3",
        "title": "Representação Encadeada e Representação Sequencial em Vetor",
        "pdfRef": "Drozdek 4ª ed. Cap. 6 (6.2, pp. 237-240); Ziviani Cap. 5 (5.3.1, pp. 342-345)",
        "summary": (
            "Compare a representação dinâmica por ponteiros (esq/dir) com o mapeamento sequencial em "
            "vetor (2i+1, 2i+2) e entenda quando cada uma oferece melhor uso de memória."
        ),
        "conceptHtml": (
            "<p>Há duas formas clássicas de representar árvores binárias em C:</p>"
            "<ol>"
            "<li><strong>Representação Encadeada (Dinâmica):</strong> cada nó é uma <code>struct</code> alocada com <code>malloc</code> "
            "contendo o dado e dois ponteiros (<code>esq</code> e <code>dir</code>; opcionalmente <code>pai</code>). "
            "Flexível para inserções/remoções arbitrárias e árvores esparsas ou desbalanceadas, com sobrecarga de 2 ponteiros por nó.</li>"
            "<li><strong>Representação Sequencial (em Vetor):</strong> os nós são armazenados por nível em um vetor contíguo. "
            "Na indexação <strong>0-based</strong>, para o nó no índice <code>i</code>:"
            "<ul>"
            "<li>Raiz em <code>0</code>;</li>"
            "<li>Filho esquerdo em <code>2 * i + 1</code>;</li>"
            "<li>Filho direito em <code>2 * i + 2</code>;</li>"
            "<li>Pai (para <code>i &gt; 0</code>) em <code>(i - 1) / 2</code> (divisão inteira).</li>"
            "</ul>"
            "Na indexação <strong>1-based</strong> (comum em Heaps didáticos): filhos em <code>2 * i</code> e <code>2 * i + 1</code>, pai em <code>i / 2</code>."
            "</li>"
            "</ol>"
            "<p>A representação em vetor elimina ponteiros e melhora a localidade de cache, sendo ideal para <strong>árvores completas (Heaps)</strong>. "
            "Porém, em uma árvore degenerada de altura <code>n - 1</code>, o vetor exigiria <code>2^n - 1</code> posições para guardar apenas <code>n</code> nós!</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

#define VAZIO -1

void imprimir_relacoes_vetor(const int v[], int n, int i);

void imprimir_relacoes_vetor(const int v[], int n, int i) {
    if (i < 0 || i >= n || v[i] == VAZIO) return;

    int esq = 2 * i + 1;
    int dir = 2 * i + 2;

    printf("No [%d]=%d -> ", i, v[i]);
    if (i > 0) {
        printf("Pai=[%d](%d) ", (i - 1) / 2, v[(i - 1) / 2]);
    } else {
        printf("Raiz ");
    }

    if (esq < n && v[esq] != VAZIO) printf("Esq=%d ", v[esq]);
    else printf("Esq=NULL ");

    if (dir < n && v[dir] != VAZIO) printf("Dir=%d\\n", v[dir]);
    else printf("Dir=NULL\\n");
}

int main(void) {
    /* Arvore: raiz 50, filhos 30 e 70; 30 tem filho dir 40 */
    int arv[7] = {50, 30, 70, VAZIO, 40, VAZIO, VAZIO};
    for (int i = 0; i < 7; i++) {
        imprimir_relacoes_vetor(arv, 7, i);
    }
    return 0;
}""",
        "logicSteps": [
            "No vetor 0-based, o índice 0 guarda a raiz (50), o índice 1 guarda 30 (2*0+1) e o índice 2 guarda 70 (2*0+2).",
            "Para o índice 4 (valor 40), a fórmula (4 - 1) / 2 = 1 localiza diretamente seu pai (30) em tempo O(1).",
            "Posições sem nó recebem um valor sentinela (VAZIO = -1) ou um vetor auxiliar de booleanos ocupado[i].",
        ],
        "pitfall": (
            "Misturar as fórmulas de índice <strong>0-based</strong> (<code>2i + 1</code>, <code>2i + 2</code>, pai <code>(i - 1) / 2</code>) "
            "com as de índice <strong>1-based</strong> (<code>2i</code>, <code>2i + 1</code>, pai <code>i / 2</code>). "
            "Em C vetores começam no índice <code>0</code>, então verifique sempre se o código da questão usa <code>v[0]</code> como raiz ou deixa <code>v[0]</code> inutilizado!"
        ),
        "memoryDiagram": {
            "caption": "Vetor contíguo 0-based para a árvore [50, 30, 70, -1, 40, -1, -1]: lacunas explícitas consomem espaço.",
            "cells": [
                {"idx": 0, "addr": "v[0]", "val": "50", "tag": "raiz"},
                {"idx": 1, "addr": "v[1]", "val": "30", "tag": "esq(0) = 2*0+1"},
                {"idx": 2, "addr": "v[2]", "val": "70", "tag": "dir(0) = 2*0+2"},
                {"idx": 3, "addr": "v[3]", "val": "-1", "tag": "esq(1) vazio"},
                {"idx": 4, "addr": "v[4]", "val": "40", "tag": "dir(1) = 2*1+2"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-3",
                "tabLabel": "Mapeamento em Vetor",
                "badge": "0-based • O(1)",
                "title": "Navegação Pai ↔ Filhos sem ponteiros",
                "desc": "Acompanhe como as fórmulas aritméticas localizam pai e filhos no vetor contíguo.",
                "kind": "1d",
                "codeLines": [
                    "int i = 1; // no 30",
                    "int esq = 2 * i + 1; // idx 3",
                    "int dir = 2 * i + 2; // idx 4",
                    "int pai = (dir - 1) / 2; // volta para idx 1",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"i": "1", "v[1]": "30"},
                        "note": "Posicionamo-nos no nó de índice 1 (valor 30).",
                        "cells": [
                            {"idx": 0, "addr": "[0]", "label": "v[0]", "val": "50", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "[1]", "label": "v[1]", "val": "30", "active": True, "ptrs": ["i"]},
                            {"idx": 2, "addr": "[2]", "label": "v[2]", "val": "70", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "[3]", "label": "v[3]", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "[4]", "label": "v[4]", "val": "40", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"i": "1", "esq": "3 (-1)", "dir": "4 (40)"},
                        "note": "2*1+1 = 3 (vazio) e 2*1+2 = 4 (filho direito = 40).",
                        "cells": [
                            {"idx": 0, "addr": "[0]", "label": "v[0]", "val": "50", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "[1]", "label": "v[1]", "val": "30", "active": False, "ptrs": ["i"]},
                            {"idx": 2, "addr": "[2]", "label": "v[2]", "val": "70", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "[3]", "label": "v[3]", "val": "-1", "active": False, "ptrs": ["esq"]},
                            {"idx": 4, "addr": "[4]", "label": "v[4]", "val": "40", "active": True, "ptrs": ["dir"]},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"dir": "4", "pai": "(4-1)/2 = 1"},
                        "note": "A divisão inteira (4 - 1) / 2 retorna 1, apontando exatamente de volta para 30.",
                        "cells": [
                            {"idx": 0, "addr": "[0]", "label": "v[0]", "val": "50", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "[1]", "label": "v[1]", "val": "30", "active": True, "ptrs": ["pai"]},
                            {"idx": 2, "addr": "[2]", "label": "v[2]", "val": "70", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "[3]", "label": "v[3]", "val": "-1", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "[4]", "label": "v[4]", "val": "40", "active": False, "ptrs": ["dir"]},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-4",
        "num": "5.4",
        "title": "Percursos em Profundidade: Pré-Ordem, Em-Ordem e Pós-Ordem",
        "pdfRef": "Drozdek 4ª ed. Cap. 6 (6.4, pp. 242-250); Cormen 3ª ed. Cap. 12 (12.1, pp. 244-246)",
        "summary": (
            "Domine os três percursos em profundidade (DFS) recursivos — Pré-Ordem, Em-Ordem e Pós-Ordem — "
            "sua complexidade O(n) e a reconstrução única de uma árvore a partir de pares de percursos."
        ),
        "conceptHtml": (
            "<p>Percorrer (ou atravessar) uma árvore significa visitar cada um de seus <code>n</code> nós exatamente uma vez de forma sistemática. "
            "Nos percursos em profundidade (<strong>DFS</strong>), a posição em que a <strong>Raiz (R)</strong> é processada em relação às subárvores "
            "<strong>Esquerda (E)</strong> e <strong>Direita (D)</strong> define o nome do percurso:</p>"
            "<ul>"
            "<li><strong>Pré-Ordem (R - E - D):</strong> processa a raiz antes dos filhos. Útil para copiar/serializar uma árvore ou gerar notação prefixa.</li>"
            "<li><strong>Em-Ordem / In-Ordem (E - R - D):</strong> processa esquerda, raiz e direita. Em uma <strong>ABB</strong>, imprime as chaves em <strong>ordem crescente</strong>.</li>"
            "<li><strong>Pós-Ordem (E - D - R):</strong> processa os dois filhos antes da raiz. Obrigatório para <strong>liberar memória (<code>free</code>)</strong> e avaliar árvores de expressões (notação pós-fixa).</li>"
            "</ul>"
            "<p><strong>Complexidade:</strong> cada função visita cada nó uma única vez em tempo <code>O(n)</code>, consumindo <code>O(h)</code> "
            "de espaço na pilha de recursão (onde <code>h</code> é a altura da árvore).</p>"
            "<p><strong>Reconstrução:</strong> o par <strong>(Pré-Ordem + Em-Ordem)</strong> ou <strong>(Pós-Ordem + Em-Ordem)</strong> determina "
            "unicamente a árvore binária (quando as chaves são distintas). Já <em>Pré-Ordem + Pós-Ordem</em> sozinhos não identificam de forma única uma árvore binária arbitrária (ambiguidade em nós com 1 filho).</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

typedef struct No {
    int chave;
    struct No *esq;
    struct No *dir;
} No;

void pre_ordem(const No *r);
void em_ordem(const No *r);
void pos_ordem(const No *r);

void pre_ordem(const No *r) {
    if (r == NULL) return;
    printf("%d ", r->chave);
    pre_ordem(r->esq);
    pre_ordem(r->dir);
}

void em_ordem(const No *r) {
    if (r == NULL) return;
    em_ordem(r->esq);
    printf("%d ", r->chave);
    em_ordem(r->dir);
}

void pos_ordem(const No *r) {
    if (r == NULL) return;
    pos_ordem(r->esq);
    pos_ordem(r->dir);
    printf("%d ", r->chave);
}

int main(void) {
    No n1 = {10, NULL, NULL}, n3 = {30, NULL, NULL}, n5 = {50, NULL, NULL};
    No n2 = {20, &n1, &n3};
    No raiz = {40, &n2, &n5};

    printf("Pre: "); pre_ordem(&raiz); printf("\\n");
    printf("Em : "); em_ordem(&raiz);  printf("\\n");
    printf("Pos: "); pos_ordem(&raiz); printf("\\n");
    return 0;
}""",
        "logicSteps": [
            "Na árvore raiz=40, esq=20 (filhos 10, 30) e dir=50, a primeira visita de pre_ordem imprime 40 e desce para 20, resultando em: 40 20 10 30 50.",
            "em_ordem desce até o nó mais à esquerda (10), volta imprimindo 20, desce para 30, volta à raiz 40 e termina em 50: 10 20 30 40 50.",
            "pos_ordem imprime as folhas e subárvores antes de cada pai: 10 30 20 50 40.",
        ],
        "pitfall": (
            "Achar que apenas Pré-Ordem e Pós-Ordem bastam para reconstruir qualquer árvore binária. "
            "Se a raiz <code>A</code> tem um único filho <code>B</code>, tanto <code>B</code> à esquerda quanto <code>B</code> à direita "
            "produzem Pré-Ordem <code>A B</code> e Pós-Ordem <code>B A</code>. O percurso <strong>Em-Ordem</strong> é indispensável para separar o que está à esquerda e à direita!"
        ),
        "memoryDiagram": {
            "caption": "Ordem exata de saída dos três percursos DFS sobre a árvore [40 -> (20 -> 10, 30), (50)].",
            "cells": [
                {"idx": 0, "addr": "Pré (R-E-D)", "val": "40 20 10 30 50", "tag": "raiz primeiro"},
                {"idx": 1, "addr": "Em (E-R-D)", "val": "10 20 30 40 50", "tag": "ordenada em ABB"},
                {"idx": 2, "addr": "Pós (E-D-R)", "val": "10 30 20 50 40", "tag": "raiz por último"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-4",
                "tabLabel": "Em-Ordem (E-R-D)",
                "badge": "DFS • O(n)",
                "title": "Rastreio da pilha de chamadas no percurso Em-Ordem",
                "desc": "Veja em que ordem os nós entram na pilha de chamadas e são impressos no retorno.",
                "kind": "1d",
                "codeLines": [
                    "em_ordem(40) -> chama em_ordem(20)",
                    "em_ordem(20) -> chama em_ordem(10) -> imprime 10",
                    "retorna a 20 -> imprime 20 -> chama em_ordem(30) -> imprime 30",
                    "retorna a 40 -> imprime 40 -> chama em_ordem(50) -> imprime 50",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"pilha": "[40]", "saida": ""},
                        "note": "em_ordem(40) suspende a impressão de 40 e empilha chamada para subárvore esquerda (20).",
                        "cells": [
                            {"idx": 0, "addr": "frame 0", "label": "40", "val": "aguarda esq", "active": True, "ptrs": ["topo"]},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"pilha": "[40, 20, 10]", "saida": "10"},
                        "note": "Desce até 10 (esq=NULL), imprime 10 e retorna ao frame de 20.",
                        "cells": [
                            {"idx": 0, "addr": "frame 0", "label": "40", "val": "aguarda", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "frame 1", "label": "20", "val": "aguarda", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "frame 2", "label": "10", "val": "PRINT 10", "active": True, "ptrs": ["topo"]},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"pilha": "[40, 20]", "saida": "10 20 30"},
                        "note": "20 imprime 20, visita filho direito 30 (imprime 30) e retorna para 40.",
                        "cells": [
                            {"idx": 0, "addr": "frame 0", "label": "40", "val": "aguarda", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "frame 1", "label": "20", "val": "PRINT 20", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "frame 2", "label": "30", "val": "PRINT 30", "active": True, "ptrs": []},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"pilha": "[]", "saida": "10 20 30 40 50"},
                        "note": "40 imprime 40 e visita 50, completando a saída ordenada 10 20 30 40 50.",
                        "cells": [
                            {"idx": 0, "addr": "frame 0", "label": "40", "val": "PRINT 40", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "frame 1", "label": "50", "val": "PRINT 50", "active": True, "ptrs": []},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-5",
        "num": "5.5",
        "title": "Percurso em Largura (Nível por Nível com Fila) e Iterativo com Pilha",
        "pdfRef": "Drozdek 4ª ed. Cap. 6 (6.4, pp. 243-256)",
        "summary": (
            "Implemente o percurso em largura (BFS) utilizando uma Fila explícita e converta percursos "
            "DFS recursivos em versões iterativas usando Pilha."
        ),
        "conceptHtml": (
            "<p>Enquanto os percursos em profundidade usam a <strong>pilha</strong> (implícita na recursão ou explícita), "
            "o <strong>percurso em largura (BFS — Breadth-First Search)</strong> visita a árvore nível a nível, da esquerda "
            "para a direita, utilizando obrigatoriamente uma <strong>Fila (FIFO)</strong>.</p>"
            "<p><strong>Algoritmo do Percurso em Largura:</strong></p>"
            "<ol>"
            "<li>Se <code>raiz != NULL</code>, enfileire <code>raiz</code>.</li>"
            "<li>Enquanto a fila não estiver vazia: desenfileire um nó <code>atual</code>, processe <code>atual-&gt;chave</code>, "
            "e enfileire <code>atual-&gt;esq</code> (se não nulo) e depois <code>atual-&gt;dir</code> (se não nulo).</li>"
            "</ol>"
            "<p>Já para eliminar a recursão em um percurso <strong>Pré-Ordem iterativo com Pilha (LIFO)</strong>, "
            "empilhe <code>raiz</code>; ao desempilhar <code>atual</code>, imprima-o e empilhe primeiro <code>atual-&gt;dir</code> "
            "e depois <code>atual-&gt;esq</code> — pois a pilha inverte a ordem e faz <code>esq</code> ser desempilhado antes de <code>dir</code>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int chave;
    struct No *esq;
    struct No *dir;
} No;

void percurso_largura(No *raiz);
void pre_ordem_iterativo(No *raiz);

void percurso_largura(No *raiz) {
    if (raiz == NULL) return;
    No *fila[128];
    int ini = 0, fim = 0;
    fila[fim++] = raiz;

    while (ini < fim) {
        No *atual = fila[ini++];
        printf("%d ", atual->chave);
        if (atual->esq != NULL) fila[fim++] = atual->esq;
        if (atual->dir != NULL) fila[fim++] = atual->dir;
    }
}

void pre_ordem_iterativo(No *raiz) {
    if (raiz == NULL) return;
    No *pilha[128];
    int topo = 0;
    pilha[topo++] = raiz;

    while (topo > 0) {
        No *atual = pilha[--topo];
        printf("%d ", atual->chave);
        /* Empilha direita antes para esquerda sair primeiro do topo */
        if (atual->dir != NULL) pilha[topo++] = atual->dir;
        if (atual->esq != NULL) pilha[topo++] = atual->esq;
    }
}

int main(void) {
    No n1 = {10, NULL, NULL}, n3 = {30, NULL, NULL}, n5 = {50, NULL, NULL};
    No n2 = {20, &n1, &n3};
    No raiz = {40, &n2, &n5};

    printf("BFS (Largura): "); percurso_largura(&raiz); printf("\\n");
    printf("DFS Iterativo: "); pre_ordem_iterativo(&raiz); printf("\\n");
    return 0;
}""",
        "logicSteps": [
            "Em percurso_largura(), o vetor fila[] usa dois índices ini (frente) e fim (cauda) para manter a ordem FIFO por nível.",
            "Cada nó removido da frente insere seus filhos esquerdo e direito na cauda, garantindo saída 40 20 50 10 30.",
            "Em pre_ordem_iterativo(), a pilha LIFO exige empilhar atual->dir antes de atual->esq para processar o ramo esquerdo primeiro.",
        ],
        "pitfall": (
            "Na versão iterativa de Pré-Ordem com pilha, empilhar <code>esq</code> antes de <code>dir</code>! "
            "Como a pilha é LIFO (último a entrar, primeiro a sair), empilhar <code>esq</code> antes faz o algoritmo "
            "descer pelo lado direito primeiro, produzindo um percurso R-D-E incorreto."
        ),
        "memoryDiagram": {
            "caption": "Estado da Fila (BFS) após processar a raiz 40 e o nó 20 na árvore [40 -> (20, 50); 20 -> (10, 30)].",
            "cells": [
                {"idx": 0, "addr": "fila[0]", "val": "40 (já saiu)", "tag": "nível 0"},
                {"idx": 1, "addr": "fila[1]", "val": "20 (já saiu)", "tag": "nível 1"},
                {"idx": 2, "addr": "fila[2]", "val": "50 <- ini", "tag": "próximo a sair"},
                {"idx": 3, "addr": "fila[3]", "val": "10", "tag": "nível 2"},
                {"idx": 4, "addr": "fila[4]", "val": "30 <- fim-1", "tag": "nível 2"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-5",
                "tabLabel": "Fila no BFS",
                "badge": "FIFO • O(n)",
                "title": "Evolução da fila no percurso em largura",
                "desc": "Acompanhe os índices ini e fim enquanto cada nível enfileira seus filhos.",
                "kind": "1d",
                "codeLines": [
                    "fila[fim++] = raiz; // [40]",
                    "atual = fila[ini++]; print(40); enfileira 20, 50",
                    "atual = fila[ini++]; print(20); enfileira 10, 30",
                    "desenfileira 50, 10, 30 (folhas)",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ini": "0", "fim": "1", "saida": ""},
                        "note": "Raiz 40 entra na fila vazia.",
                        "cells": [
                            {"idx": 0, "addr": "f[0]", "label": "fila[0]", "val": "40", "active": True, "ptrs": ["ini"]},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"ini": "1", "fim": "3", "saida": "40"},
                        "note": "40 sai e é impresso; filhos 20 e 50 entram na fila.",
                        "cells": [
                            {"idx": 0, "addr": "f[0]", "label": "fila[0]", "val": "40", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "f[1]", "label": "fila[1]", "val": "20", "active": True, "ptrs": ["ini"]},
                            {"idx": 2, "addr": "f[2]", "label": "fila[2]", "val": "50", "active": True, "ptrs": []},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"ini": "2", "fim": "5", "saida": "40 20"},
                        "note": "20 sai e é impresso; filhos 10 e 30 entram ao final da fila.",
                        "cells": [
                            {"idx": 1, "addr": "f[1]", "label": "fila[1]", "val": "20", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "f[2]", "label": "fila[2]", "val": "50", "active": True, "ptrs": ["ini"]},
                            {"idx": 3, "addr": "f[3]", "label": "fila[3]", "val": "10", "active": True, "ptrs": []},
                            {"idx": 4, "addr": "f[4]", "label": "fila[4]", "val": "30", "active": True, "ptrs": []},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"ini": "5", "fim": "5", "saida": "40 20 50 10 30"},
                        "note": "50, 10 e 30 não têm filhos; todos são impressos e ini == fim encerra o BFS.",
                        "cells": [
                            {"idx": 2, "addr": "f[2]", "label": "fila[2]", "val": "50", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "f[3]", "label": "fila[3]", "val": "10", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "f[4]", "label": "fila[4]", "val": "30", "active": False, "ptrs": ["ini=fim"]},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-6",
        "num": "5.6",
        "title": "Árvore Binária de Busca (ABB/BST): Propriedade Fundamental",
        "pdfRef": "Cormen 3ª ed. Cap. 12 (12.1, pp. 244-246); Ziviani Cap. 5 (5.3.1, pp. 342-346)",
        "summary": (
            "Entenda a invariante global da Árvore Binária de Busca (ABB) e por que a checagem "
            "apenas contra o pai imediato falha na validação de uma ABB."
        ),
        "conceptHtml": (
            "<p>Uma <strong>Árvore Binária de Busca (ABB / BST — Binary Search Tree)</strong> é uma árvore binária que satisfaz a "
            "<strong>Propriedade Fundamental da ABB</strong> para <em>todo</em> nó <code>x</code>:</p>"
            "<ul>"
            "<li>Todas as chaves na <strong>subárvore esquerda</strong> de <code>x</code> são <strong>menores</strong> que <code>x-&gt;chave</code>;</li>"
            "<li>Todas as chaves na <strong>subárvore direita</strong> de <code>x</code> são <strong>maiores</strong> que <code>x-&gt;chave</code> "
            "(convencionando chaves distintas; caso permita duplicatas, adota-se <code>&le;</code> à esquerda ou <code>&ge;</code> à direita de forma consistente).</li>"
            "</ul>"
            "<p><strong>Consequência imediata:</strong> o percurso <strong>Em-Ordem (E-R-D)</strong> de qualquer ABB sempre produz a sequência "
            "de chaves estritamente <strong>ordenada de forma crescente</strong>.</p>"
            "<p><strong>Erro clássico de validação:</strong> verificar apenas <code>esq-&gt;chave &lt; x-&gt;chave &lt; dir-&gt;chave</code> é <strong>insuficiente</strong>! "
            "Um descendente profundo da subárvore esquerda (ex.: filho direito de um filho esquerdo) pode ser maior que a raiz e violar a invariante. "
            "A validação correta carrega um intervalo <code>(min, max)</code> permitido em cada descida recursiva.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <limits.h>

typedef struct No {
    int chave;
    struct No *esq;
    struct No *dir;
} No;

int eh_abb_intervalo(const No *r, long min_val, long max_val);

int eh_abb_intervalo(const No *r, long min_val, long max_val) {
    if (r == NULL) return 1;
    if (r->chave <= min_val || r->chave >= max_val) {
        return 0; /* fora do intervalo permitido pelos ancestrais */
    }
    return eh_abb_intervalo(r->esq, min_val, r->chave) &&
           eh_abb_intervalo(r->dir, r->chave, max_val);
}

int main(void) {
    /* Contraexemplo: 25 esta a esquerda de 20? Nao, a direita de 10, mas a esquerda da raiz 20! */
    No n25 = {25, NULL, NULL};
    No n10 = {10, NULL, &n25};
    No n30 = {30, NULL, NULL};
    No raiz = {20, &n10, &n30};

    printf("Eh ABB valida? %d\\n", eh_abb_intervalo(&raiz, LONG_MIN, LONG_MAX));
    return 0;
}""",
        "logicSteps": [
            "Ao descer para raiz->esq, o limite superior (max_val) passa a ser raiz->chave: nenhum descendente à esquerda pode ser >= raiz->chave.",
            "Ao descer para raiz->dir, o limite inferior (min_val) passa a ser raiz->chave: nenhum descendente à direita pode ser <= raiz->chave.",
            "No exemplo, o nó 25 é maior que seu pai imediato (10), mas viola o intervalo (-inf, 20) imposto pela raiz 20, fazendo a função retornar 0.",
        ],
        "pitfall": (
            "Testar apenas <code>r-&gt;esq-&gt;chave &lt; r-&gt;chave</code> e <code>r-&gt;dir-&gt;chave &gt; r-&gt;chave</code> para checar se uma árvore é ABB. "
            "No exemplo clássico <code>raiz=20, esq=10, esq-&gt;dir=25</code>, cada nó respeita seu pai imediato, mas <code>25</code> está à esquerda de <code>20</code>!"
        ),
        "memoryDiagram": {
            "caption": "Propagação dos intervalos válidos (min, max) na descida da raiz 20 para suas subárvores.",
            "cells": [
                {"idx": 0, "addr": "raiz 20", "val": "(-inf, +inf)", "tag": "20 válido"},
                {"idx": 1, "addr": "esq 10", "val": "(-inf, 20)", "tag": "10 válido"},
                {"idx": 2, "addr": "dir(10)=25", "val": "(10, 20)", "tag": "25 INVÁLIDO (>=20)"},
                {"idx": 3, "addr": "dir 30", "val": "(20, +inf)", "tag": "30 válido"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-6",
                "tabLabel": "Validação ABB",
                "badge": "Intervalos • O(n)",
                "title": "Detecção de violação global no nó 25",
                "desc": "Veja como os limites (min, max) barram um nó que obedece ao pai mas desobedece ao avô.",
                "kind": "1d",
                "codeLines": [
                    "eh_abb(20, -inf, +inf) -> ok",
                    "eh_abb(10, -inf, 20) -> ok",
                    "eh_abb(25, 10, 20) -> FALHA (25 >= 20)",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"no": "20", "min": "-inf", "max": "+inf"},
                        "note": "Raiz 20 está dentro de (-inf, +inf). Desce à esquerda restringindo max = 20.",
                        "cells": [
                            {"idx": 0, "addr": "nó 20", "label": "raiz", "val": "20 ok", "active": True, "ptrs": ["r"]},
                            {"idx": 1, "addr": "nó 10", "label": "esq", "val": "10", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "nó 25", "label": "esq->dir", "val": "25", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"no": "10", "min": "-inf", "max": "20"},
                        "note": "Nó 10 está dentro de (-inf, 20). Desce à direita restringindo min = 10 e mantendo max = 20.",
                        "cells": [
                            {"idx": 0, "addr": "nó 20", "label": "raiz", "val": "20 ok", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "nó 10", "label": "esq", "val": "10 ok", "active": True, "ptrs": ["r"]},
                            {"idx": 2, "addr": "nó 25", "label": "esq->dir", "val": "25", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"no": "25", "min": "10", "max": "20", "retorno": "0"},
                        "note": "25 >= max (20): a árvore NÃO é uma ABB válida!",
                        "cells": [
                            {"idx": 0, "addr": "nó 20", "label": "raiz", "val": "20", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "nó 10", "label": "esq", "val": "10", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "nó 25", "label": "esq->dir", "val": "25 >= 20!", "active": True, "state": "eof", "ptrs": ["r"]},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-7",
        "num": "5.7",
        "title": "Busca, Mínimo, Máximo, Sucessor e Predecessor em ABB",
        "pdfRef": "Cormen 3ª ed. Cap. 12 (12.2, pp. 246-250)",
        "summary": (
            "Implemente busca iterativa/recursiva, mínimo/máximo e o algoritmo do sucessor e predecessor "
            "em-ordem em tempo O(h)."
        ),
        "conceptHtml": (
            "<p>Todas as operações de consulta em uma ABB têm complexidade de tempo proporcional à altura <code>O(h)</code>:</p>"
            "<ul>"
            "<li><strong>Busca:</strong> compara a chave desejada <code>k</code> com <code>x-&gt;chave</code>; se menor, segue para <code>x-&gt;esq</code>; se maior, para <code>x-&gt;dir</code>. A versão iterativa usa espaço auxiliar <code>O(1)</code>.</li>"
            "<li><strong>Mínimo e Máximo:</strong> o menor elemento é o nó mais à esquerda (<code>while (x-&gt;esq != NULL) x = x-&gt;esq;</code>); o maior é o nó mais à direita.</li>"
            "<li><strong>Sucessor em-ordem de <code>x</code>:</strong>"
            "<ol>"
            "<li>Se <code>x-&gt;dir != NULL</code>, o sucessor é o <strong>mínimo da subárvore direita</strong> (<code>minimo(x-&gt;dir)</code>).</li>"
            "<li>Se <code>x-&gt;dir == NULL</code>, sobe pelos ancestrais até encontrar o primeiro ancestral do qual <code>x</code> está na subárvore esquerda (ou, sem ponteiro <code>pai</code>, guarda o último ancestral onde virou à esquerda durante a descida da raiz até <code>x</code>).</li>"
            "</ol></li>"
            "<li><strong>Predecessor em-ordem de <code>x</code>:</strong> simétrico: se <code>x-&gt;esq != NULL</code>, é <code>maximo(x-&gt;esq)</code>; senão, o ancestral mais próximo em que houve desvio à direita.</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

typedef struct No {
    int chave;
    struct No *esq;
    struct No *dir;
} No;

const No *buscar_iter(const No *r, int k);
const No *minimo(const No *r);
const No *sucessor_sem_pai(const No *raiz, int k);

const No *buscar_iter(const No *r, int k) {
    while (r != NULL && r->chave != k) {
        if (k < r->chave) r = r->esq;
        else r = r->dir;
    }
    return r;
}

const No *minimo(const No *r) {
    if (r == NULL) return NULL;
    while (r->esq != NULL) r = r->esq;
    return r;
}

const No *sucessor_sem_pai(const No *raiz, int k) {
    const No *suc = NULL;
    const No *atual = raiz;
    while (atual != NULL) {
        if (k < atual->chave) {
            suc = atual; /* candidato: desviamos para a esquerda */
            atual = atual->esq;
        } else if (k > atual->chave) {
            atual = atual->dir;
        } else {
            if (atual->dir != NULL) return minimo(atual->dir);
            return suc;
        }
    }
    return NULL;
}

int main(void) {
    No n25 = {25, NULL, NULL}, n35 = {35, NULL, NULL};
    No n30 = {30, &n25, &n35}, n70 = {70, NULL, NULL};
    No raiz = {50, &n30, &n70};

    const No *s = sucessor_sem_pai(&raiz, 35);
    printf("Sucessor de 35 = %d\\n", s ? s->chave : -1);
    return 0;
}""",
        "logicSteps": [
            "buscar_iter() evita chamadas recursivas, rodando em O(h) de tempo e O(1) de memória extra.",
            "Para achar o sucessor de k=35 sem ponteiro pai, descemos da raiz 50: como 35 < 50, registramos suc = 50 e vamos à esquerda (30).",
            "De 30, 35 > 30 vai para a direita sem atualizar suc. Ao chegar em 35 (que não tem filho direito), retornamos suc = 50.",
        ],
        "pitfall": (
            "Assumir que o sucessor de um nó sem filho direito é sempre o seu pai imediato. "
            "Se <code>x</code> é filho <em>direito</em> do pai, o pai é <strong>menor</strong> que <code>x</code>! "
            "Por isso o algoritmo continua subindo (ou guarda o último ancestral onde ocorreu desvio à esquerda), como no caso de <code>35</code> cujo sucessor é a raiz <code>50</code>, e não <code>30</code>."
        ),
        "memoryDiagram": {
            "caption": "Caminho de busca do sucessor de 35 na ABB: desvios à esquerda atualizam o candidato suc.",
            "cells": [
                {"idx": 0, "addr": "Passo 1", "val": "raiz=50 (35 < 50)", "tag": "suc = 50; vai esq"},
                {"idx": 1, "addr": "Passo 2", "val": "nó=30 (35 > 30)", "tag": "suc mantém 50; vai dir"},
                {"idx": 2, "addr": "Passo 3", "val": "nó=35 (dir==NULL)", "tag": "retorna suc = 50"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-7",
                "tabLabel": "Sucessor O(h)",
                "badge": "ABB • O(h)",
                "title": "Encontrando o sucessor de 35 sem ponteiro para pai",
                "desc": "Observe quando a variável suc é atualizada durante a descida da raiz.",
                "kind": "1d",
                "codeLines": [
                    "atual = 50; // 35 < 50 -> suc = 50, atual = 30",
                    "atual = 30; // 35 > 30 -> suc=50 mantido, atual = 35",
                    "atual = 35; // dir == NULL -> retorna suc (50)",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"k": "35", "atual": "50", "suc": "50"},
                        "note": "Como 35 < 50, 50 é maior que 35 e entra como candidato suc = 50.",
                        "cells": [
                            {"idx": 0, "addr": "50", "label": "raiz", "val": "50", "active": True, "ptrs": ["atual", "suc"]},
                            {"idx": 1, "addr": "30", "label": "esq", "val": "30", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "35", "label": "dir(30)", "val": "35", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"k": "35", "atual": "30", "suc": "50"},
                        "note": "35 > 30: vai à direita sem alterar suc (pois 30 < 35).",
                        "cells": [
                            {"idx": 0, "addr": "50", "label": "raiz", "val": "50", "active": False, "ptrs": ["suc"]},
                            {"idx": 1, "addr": "30", "label": "esq", "val": "30", "active": True, "ptrs": ["atual"]},
                            {"idx": 2, "addr": "35", "label": "dir(30)", "val": "35", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"k": "35", "atual": "35", "suc": "50"},
                        "note": "Chegou em 35. Como dir == NULL, retorna suc = 50.",
                        "cells": [
                            {"idx": 0, "addr": "50", "label": "raiz", "val": "50", "active": True, "ptrs": ["suc (ret)"]},
                            {"idx": 1, "addr": "30", "label": "esq", "val": "30", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "35", "label": "dir(30)", "val": "35", "active": True, "ptrs": ["atual"]},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-8",
        "num": "5.8",
        "title": "Inserção em ABB (Recursiva e Iterativa)",
        "pdfRef": "Cormen 3ª ed. Cap. 12 (12.3, pp. 250-251); Drozdek 4ª ed. Cap. 6 (6.5, pp. 258-261); Ziviani Cap. 5 (5.3.1, pp. 347-350)",
        "summary": (
            "Implemente a inserção em ABB tanto retornando o ponteiro da subárvore atualizada quanto "
            "por ponteiro duplo (**raiz) na versão iterativa."
        ),
        "conceptHtml": (
            "<p>Toda nova chave inserida em uma ABB padrão (sem rebalanceamento) entra sempre como uma <strong>nova folha</strong> "
            "exatamente na posição onde uma busca sem sucesso terminaria em <code>NULL</code>.</p>"
            "<ul>"
            "<li><strong>Abordagem Recursiva (retorno de ponteiro):</strong> <code>No *inserir(No *r, int k)</code> retorna "
            "<code>criar_no(k)</code> quando <code>r == NULL</code>, e nos níveis superiores religa <code>r-&gt;esq = inserir(r-&gt;esq, k)</code> "
            "ou <code>r-&gt;dir = inserir(r-&gt;dir, k)</code>, devolvendo <code>r</code>.</li>"
            "<li><strong>Abordagem Iterativa (<code>No **raiz</code> ou par <code>pai/atual</code>):</strong> percorre com dois ponteiros "
            "<code>pai</code> e <code>atual</code> até <code>atual == NULL</code>; então cria o nó e o conecta em <code>*raiz</code> (se árvore vazia), "
            "<code>pai-&gt;esq</code> ou <code>pai-&gt;dir</code>. Complexidade <code>O(h)</code> em tempo e <code>O(1)</code> em espaço auxiliar.</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int chave;
    struct No *esq;
    struct No *dir;
} No;

No *criar_no(int k);
No *inserir_rec(No *r, int k);
void inserir_iter(No **raiz, int k);

No *criar_no(int k) {
    No *n = (No *) malloc(sizeof(No));
    if (n != NULL) {
        n->chave = k;
        n->esq = NULL;
        n->dir = NULL;
    }
    return n;
}

No *inserir_rec(No *r, int k) {
    if (r == NULL) return criar_no(k);
    if (k < r->chave) r->esq = inserir_rec(r->esq, k);
    else if (k > r->chave) r->dir = inserir_rec(r->dir, k);
    return r;
}

void inserir_iter(No **raiz, int k) {
    No *pai = NULL, *atual = *raiz;
    while (atual != NULL) {
        pai = atual;
        if (k < atual->chave) atual = atual->esq;
        else if (k > atual->chave) atual = atual->dir;
        else return; /* chave duplicada ignorada */
    }
    No *novo = criar_no(k);
    if (novo == NULL) return;
    if (pai == NULL) *raiz = novo;
    else if (k < pai->chave) pai->esq = novo;
    else pai->dir = novo;
}

int main(void) {
    No *raiz = NULL;
    raiz = inserir_rec(raiz, 50);
    inserir_iter(&raiz, 30);
    inserir_iter(&raiz, 70);
    inserir_iter(&raiz, 40);
    printf("Raiz=%d, esq->dir=%d\\n", raiz->chave, raiz->esq->dir->chave);
    return 0;
}""",
        "logicSteps": [
            "Na inserção recursiva, a atribuição r->esq = inserir_rec(...) é essencial para ligar o novo nó criado no caso base r == NULL ao pai.",
            "Na inserção iterativa, o ponteiro pai atrasa um passo atrás de atual; quando atual chega a NULL, pai aponta para o futuro genitor da nova folha.",
            "O parâmetro No **raiz permite atualizar diretamente o ponteiro raiz do chamador quando a árvore estava inicialmente vazia (pai == NULL).",
        ],
        "pitfall": (
            "Escrever <code>void inserir(No *r, int k)</code> tentando atribuir <code>r = criar_no(k);</code> sem retornar <code>r</code> "
            "nem usar <code>No **r</code>! Em C, ponteiros são passados por valor: alterar a cópia local <code>r</code> não modifica o ponteiro original no chamador."
        ),
        "memoryDiagram": {
            "caption": "Inserção iterativa de 40 em ABB [50, 30, 70]: pai para em 30 enquanto atual chega em NULL.",
            "cells": [
                {"idx": 0, "addr": "0x3000", "val": "50", "tag": "raiz"},
                {"idx": 1, "addr": "0x3020", "val": "30 | dir=0x3060", "tag": "pai (40 > 30)"},
                {"idx": 2, "addr": "0x3040", "val": "70", "tag": "folha"},
                {"idx": 3, "addr": "0x3060", "val": "40 | NULL | NULL", "tag": "novo nó ligado em pai->dir"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-8",
                "tabLabel": "Inserção Iterativa",
                "badge": "No ** • O(h)",
                "title": "Rastreio de pai e atual inserindo a chave 40",
                "desc": "Observe o avanço coordenado de pai e atual até a ligação final da folha 40.",
                "kind": "1d",
                "codeLines": [
                    "pai = NULL; atual = 50; // 40 < 50",
                    "pai = 50; atual = 30; // 40 > 30",
                    "pai = 30; atual = NULL; // cria 40 em pai->dir",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"k": "40", "pai": "NULL", "atual": "50"},
                        "note": "Inicia na raiz 50. Como 40 < 50, pai guarda 50 e atual desce à esquerda.",
                        "cells": [
                            {"idx": 0, "addr": "0x3000", "label": "50", "val": "50", "active": True, "ptrs": ["atual"]},
                            {"idx": 1, "addr": "0x3020", "label": "30", "val": "30", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x3060", "label": "novo", "val": "?", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"k": "40", "pai": "50", "atual": "30"},
                        "note": "Em 30, 40 > 30: pai avança para 30 e atual vai para 30->dir (NULL).",
                        "cells": [
                            {"idx": 0, "addr": "0x3000", "label": "50", "val": "50", "active": False, "ptrs": ["pai"]},
                            {"idx": 1, "addr": "0x3020", "label": "30", "val": "30", "active": True, "ptrs": ["atual"]},
                            {"idx": 2, "addr": "0x3060", "label": "novo", "val": "?", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"k": "40", "pai": "30", "atual": "NULL", "ligacao": "30->dir"},
                        "note": "atual == NULL encerra o laço; novo nó 40 é alocado e atribuído a pai->dir.",
                        "cells": [
                            {"idx": 0, "addr": "0x3000", "label": "50", "val": "50", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x3020", "label": "30", "val": "30", "active": False, "ptrs": ["pai"]},
                            {"idx": 2, "addr": "0x3060", "label": "40", "val": "40", "active": True, "state": "modified", "ptrs": ["pai->dir"]},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-9",
        "num": "5.9",
        "title": "Remoção em ABB: Os 3 Casos Clássicos",
        "pdfRef": "Cormen 3ª ed. Cap. 12 (12.3, pp. 251-255); Drozdek 4ª ed. Cap. 6 (6.6, pp. 261-267); Ziviani Cap. 5 (5.3.1, pp. 351-356)",
        "summary": (
            "Domine os 3 casos de remoção em ABB preservando a invariante de busca: folha, "
            "nó com 1 filho e nó com 2 filhos (substituição pelo sucessor ou predecessor em-ordem)."
        ),
        "conceptHtml": (
            "<p>A remoção de uma chave <code>k</code> em uma ABB precisa liberar o nó sem quebrar a ordem das chaves restantes. "
            "Após localizar o nó <code>z</code>, tratam-se <strong>3 casos clássicos</strong>:</p>"
            "<ol>"
            "<li><strong>Caso 1 — <code>z</code> é folha (0 filhos):</strong> basta liberar <code>free(z)</code> e retornar <code>NULL</code> para o ponteiro do pai.</li>"
            "<li><strong>Caso 2 — <code>z</code> possui exatamente 1 filho:</strong> salva o endereço do único filho (<code>tmp = z-&gt;esq ? z-&gt;esq : z-&gt;dir</code>), "
            "libera <code>z</code> e retorna <code>tmp</code> para ocupar seu lugar junto ao pai.</li>"
            "<li><strong>Caso 3 — <code>z</code> possui 2 filhos:</strong> não se pode desconectar duas subárvores diretamente. "
            "Substitui-se a chave de <code>z</code> pela chave do seu <strong>sucessor em-ordem</strong> (menor chave de <code>z-&gt;dir</code>) "
            "ou do seu <strong>predecessor em-ordem</strong> (maior chave de <code>z-&gt;esq</code>), e remove-se recursivamente esse substituto — "
            "que garantidamente cai no Caso 1 ou no Caso 2 (pois tem no máximo 1 filho!).</li>"
            "</ol>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int chave;
    struct No *esq;
    struct No *dir;
} No;

No *minimo(No *r);
No *remover_abb(No *r, int k);

No *minimo(No *r) {
    while (r != NULL && r->esq != NULL) r = r->esq;
    return r;
}

No *remover_abb(No *r, int k) {
    if (r == NULL) return NULL;

    if (k < r->chave) {
        r->esq = remover_abb(r->esq, k);
    } else if (k > r->chave) {
        r->dir = remover_abb(r->dir, k);
    } else {
        /* Caso 1 e Caso 2: 0 ou 1 filho */
        if (r->esq == NULL) {
            No *tmp = r->dir;
            free(r);
            return tmp;
        } else if (r->dir == NULL) {
            No *tmp = r->esq;
            free(r);
            return tmp;
        }
        /* Caso 3: 2 filhos -> copia chave do sucessor em-ordem */
        No *suc = minimo(r->dir);
        r->chave = suc->chave;
        r->dir = remover_abb(r->dir, suc->chave);
    }
    return r;
}

int main(void) {
    No *n20 = (No *) malloc(sizeof(No)); n20->chave = 20; n20->esq = n20->dir = NULL;
    No *n40 = (No *) malloc(sizeof(No)); n40->chave = 40; n40->esq = n40->dir = NULL;
    No *n30 = (No *) malloc(sizeof(No)); n30->chave = 30; n30->esq = n20; n30->dir = n40;
    No *n70 = (No *) malloc(sizeof(No)); n70->chave = 70; n70->esq = n70->dir = NULL;
    No *raiz = (No *) malloc(sizeof(No)); raiz->chave = 50; raiz->esq = n30; raiz->dir = n70;

    raiz = remover_abb(raiz, 30); /* Caso 3: 30 vira 40 */
    printf("Nova subarvore esq: %d\\n", raiz->esq->chave);
    return 0;
}""",
        "logicSteps": [
            "Quando r->esq == NULL, retornar r->dir trata simultaneamente o Caso 1 (r->dir também é NULL) e o Caso 2 (apenas filho direito).",
            "No Caso 3 (dois filhos), suc = minimo(r->dir) é garantidamente um nó sem filho esquerdo (esq == NULL).",
            "Ao copiar suc->chave para r->chave e chamar remover_abb(r->dir, suc->chave), a segunda remoção nunca entra novamente no Caso 3.",
        ],
        "pitfall": (
            "No Caso 3, remover pelo sucessor usando <code>remover_abb(r, suc->chave)</code> a partir de <code>r</code> em vez de <code>r->dir</code>! "
            "Como você acabou de sobrescrever <code>r->chave = suc->chave</code>, iniciar a busca em <code>r</code> encontraria a chave recém-copiada e removeria o nó errado."
        ),
        "memoryDiagram": {
            "caption": "Remoção de 30 (Caso 3) em [50, 30(20,40), 70]: chave 40 sobe para o nó 30 e o antigo nó 40 é liberado.",
            "cells": [
                {"idx": 0, "addr": "0x4000", "val": "50", "tag": "raiz"},
                {"idx": 1, "addr": "0x4020", "val": "40 (era 30)", "tag": "recebeu chave do sucessor"},
                {"idx": 2, "addr": "0x4040", "val": "20", "tag": "esq mantido"},
                {"idx": 3, "addr": "0x4060", "val": "LIBERADO (free)", "tag": "antigo sucessor 40"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-9",
                "tabLabel": "Remoção Caso 3",
                "badge": "ABB • O(h)",
                "title": "Remoção do nó 30 (com filhos 20 e 40) via sucessor",
                "desc": "Acompanhe a troca de chave pelo sucessor e a remoção física do sucessor na subárvore direita.",
                "kind": "1d",
                "codeLines": [
                    "suc = minimo(r->dir); // suc = 40",
                    "r->chave = suc->chave; // 30 vira 40",
                    "r->dir = remover_abb(r->dir, 40); // free(n40), retorna NULL",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"r": "30", "suc": "40"},
                        "note": "Localiza o menor nó da subárvore direita de 30: sucessor = 40.",
                        "cells": [
                            {"idx": 0, "addr": "n30", "label": "alvo r", "val": "30", "active": True, "ptrs": ["r"]},
                            {"idx": 1, "addr": "n20", "label": "r->esq", "val": "20", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "n40", "label": "r->dir", "val": "40", "active": True, "ptrs": ["suc"]},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"r->chave": "40", "suc": "40"},
                        "note": "Copia a chave 40 para o nó alvo (preservando os ponteiros de 30).",
                        "cells": [
                            {"idx": 0, "addr": "n30", "label": "alvo r", "val": "40", "active": True, "state": "modified", "ptrs": ["r"]},
                            {"idx": 1, "addr": "n20", "label": "r->esq", "val": "20", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "n40", "label": "r->dir", "val": "40 (dup)", "active": False, "ptrs": ["suc"]},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"r->chave": "40", "r->dir": "NULL"},
                        "note": "Remove o antigo nó 40 em r->dir (Caso 1) e r->dir recebe NULL.",
                        "cells": [
                            {"idx": 0, "addr": "n30", "label": "alvo r", "val": "40", "active": False, "ptrs": ["r"]},
                            {"idx": 1, "addr": "n20", "label": "r->esq", "val": "20", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "n40", "label": "r->dir", "val": "FREE", "active": True, "state": "eof", "ptrs": []},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-10",
        "num": "5.10",
        "title": "Degeneração da ABB (O(h) -> O(n)) e Altura Média",
        "pdfRef": "Cormen 3ª ed. Cap. 12 (12.4, pp. 255-259); Ziviani Cap. 5 (5.3.1, pp. 342-356)",
        "summary": (
            "Analise como inserções ordenadas degeneram uma ABB em lista encadeada O(n) e contraste "
            "com a altura média esperada O(log n) sob inserções aleatórias."
        ),
        "conceptHtml": (
            "<p>A eficiência de uma ABB depende diretamente de sua <strong>altura <code>h</code></strong>:</p>"
            "<ul>"
            "<li><strong>Melhor caso (árvore balanceada):</strong> <code>h = floor(log2(n))</code>, logo busca, inserção e remoção custam <code>O(log n)</code>.</li>"
            "<li><strong>Caso médio (inserções aleatórias equiprováveis):</strong> segundo o teorema analisado em Cormen (Cap. 12.4), "
            "a altura esperada de uma ABB construída aleatoriamente com <code>n</code> chaves distintas é <code>O(log n)</code> "
            "(cerca de <code>2,99 * log2(n)</code> no limite assintótico, com profundidade média de busca <code>~1,39 * log2(n)</code>).</li>"
            "<li><strong>Pior caso (degeneração):</strong> ao inserir chaves <strong>já ordenadas</strong> (crescentes ou decrescentes, ex.: <code>10, 20, 30, 40, 50</code>) "
            "ou em zigue-zague extremo, cada novo nó torna-se filho único do anterior. A altura cresce para <code>h = n - 1</code>, "
            "degradando a ABB para uma <strong>lista simplesmente encadeada</strong> e todas as operações para <code>O(n)</code>.</li>"
            "</ul>"
            "<p>Essa vulnerabilidade no pior caso motiva o estudo das <strong>árvores balanceadas</strong> (AVL, Rubro-Negra, SBB), "
            "que garantem <code>h = O(log n)</code> independentemente da ordem de chegada dos dados.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int chave;
    struct No *esq;
    struct No *dir;
} No;

No *inserir(No *r, int k);
int altura(const No *r);

No *inserir(No *r, int k) {
    if (r == NULL) {
        No *n = (No *) malloc(sizeof(No));
        if (n == NULL) return NULL;
        n->chave = k; n->esq = NULL; n->dir = NULL;
        return n;
    }
    if (k < r->chave) r->esq = inserir(r->esq, k);
    else if (k > r->chave) r->dir = inserir(r->dir, k);
    return r;
}

int altura(const No *r) {
    if (r == NULL) return -1;
    int he = altura(r->esq);
    int hd = altura(r->dir);
    return 1 + (he > hd ? he : hd);
}

int main(void) {
    No *degenerada = NULL;
    No *balanceada = NULL;
    int ord[7] = {10, 20, 30, 40, 50, 60, 70};
    int mid[7] = {40, 20, 60, 10, 30, 50, 70};

    for (int i = 0; i < 7; i++) {
        degenerada = inserir(degenerada, ord[i]);
        balanceada = inserir(balanceada, mid[i]);
    }
    printf("Altura degenerada: %d | Altura balanceada: %d\\n",
           altura(degenerada), altura(balanceada));
    return 0;
}""",
        "logicSteps": [
            "Inserir [10, 20, 30, 40, 50, 60, 70] em ordem crescente faz cada nó cair sempre em r->dir, gerando altura n - 1 = 6.",
            "Inserir as mesmas chaves iniciando pela mediana [40, 20, 60, 10, 30, 50, 70] gera uma árvore cheia de altura floor(log2(7)) = 2.",
            "Além de piorar a busca para O(n), uma ABB degenerada com n = 100.000 pode causar Stack Overflow em funções recursivas.",
        ],
        "pitfall": (
            "Afirmar que \"toda ABB busca em <code>O(log n)</code>\". Isso só vale quando a árvore está balanceada ou foi "
            "gerada por inserções aleatórias; sem rebalanceamento automático, o pior caso assintótico de busca, inserção e remoção é sempre <code>O(n)</code>."
        ),
        "memoryDiagram": {
            "caption": "Mesmas 7 chaves (10..70) com ordens de inserção diferentes: lista degenerada (h=6) vs. árvore cheia (h=2).",
            "cells": [
                {"idx": 0, "addr": "Degenerada", "val": "10->20->30->40->50->60->70", "tag": "h = 6 (n-1), O(n)"},
                {"idx": 1, "addr": "Balanceada", "val": "40 / (20,60) / (10,30,50,70)", "tag": "h = 2 (log2 n), O(log n)"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-10",
                "tabLabel": "Degeneração Crescente",
                "badge": "Pior Caso • O(n)",
                "title": "Inserção ordenada transformando ABB em cadeia linear",
                "desc": "Observe todos os ponteiros esq permanecerem NULL quando as chaves chegam em ordem.",
                "kind": "1d",
                "codeLines": [
                    "inserir(10) -> raiz=10 (h=0)",
                    "inserir(20) -> 10->dir = 20 (h=1)",
                    "inserir(30) -> 20->dir = 30 (h=2)",
                    "inserir(40) -> 30->dir = 40 (h=3 = n-1)",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "1", "h": "0"},
                        "note": "Chave 10 vira raiz.",
                        "cells": [{"idx": 0, "addr": "n0", "label": "10", "val": "esq=NULL | dir=NULL", "active": True, "ptrs": ["raiz"]}],
                    },
                    {
                        "line": 1,
                        "vars": {"n": "2", "h": "1"},
                        "note": "20 > 10 liga-se à direita de 10.",
                        "cells": [
                            {"idx": 0, "addr": "n0", "label": "10", "val": "esq=NULL | dir->20", "active": False, "ptrs": ["raiz"]},
                            {"idx": 1, "addr": "n1", "label": "20", "val": "esq=NULL | dir=NULL", "active": True, "ptrs": []},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"n": "4", "h": "3"},
                        "note": "Após 30 e 40, nenhum nó tem filho esquerdo: árvore virou lista encadeada de altura n - 1.",
                        "cells": [
                            {"idx": 0, "addr": "n0", "label": "10", "val": "dir->20", "active": False, "ptrs": ["raiz"]},
                            {"idx": 1, "addr": "n1", "label": "20", "val": "dir->30", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "n2", "label": "30", "val": "dir->40", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "n3", "label": "40", "val": "dir=NULL", "active": True, "state": "eof", "ptrs": []},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-11",
        "num": "5.11",
        "title": "Árvores AVL: Fator de Balanceamento e Rotações Simples (LL e RR)",
        "pdfRef": "Drozdek 4ª ed. Cap. 6 (6.7, pp. 268-276); Ziviani Cap. 5 (5.3.2.2, pp. 362-378)",
        "summary": (
            "Calcule o Fator de Balanceamento (FB) de cada nó AVL e aplique rotações simples à direita (LL) "
            "e à esquerda (RR) em O(1) para restaurar a altura O(log n)."
        ),
        "conceptHtml": (
            "<p>Proposta por Adelson-Velsky e Landis (1962), a <strong>Árvore AVL</strong> é uma ABB autobalanceada em que, "
            "para <em>todo</em> nó <code>x</code>, as alturas das subárvores esquerda e direita diferem em no máximo <code>1</code>:</p>"
            "<p><code>FB(x) = altura(x-&gt;esq) - altura(x-&gt;dir)</code> (ou <code>hd - he</code> dependendo da convenção; "
            "em ambas, a árvore é AVL se e somente se <code>|FB(x)| &le; 1</code> para todo nó).</p>"
            "<p>Quando uma inserção gera <code>|FB(z)| == 2</code> no ancestral mais próximo <code>z</code>, identificamos os casos simples:</p>"
            "<ul>"
            "<li><strong>Caso LL (Esquerda-Esquerda):</strong> inserção na subárvore esquerda do filho esquerdo de <code>z</code> "
            "(<code>FB(z) = +2</code> e <code>FB(z-&gt;esq) &ge; 0</code> na convenção <code>he - hd</code>). "
            "Corrige-se com <strong>1 rotação simples à direita</strong> em <code>z</code>.</li>"
            "<li><strong>Caso RR (Direita-Direita):</strong> inserção na subárvore direita do filho direito de <code>z</code> "
            "(<code>FB(z) = -2</code> e <code>FB(z-&gt;dir) &le; 0</code>). "
            "Corrige-se com <strong>1 rotação simples à esquerda</strong> em <code>z</code>.</li>"
            "</ul>"
            "<p>Cada rotação altera apenas <code>O(1)</code> ponteiros e preserva estritamente a ordem em-ordem (propriedade de ABB).</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct NoAVL {
    int chave;
    int altura;
    struct NoAVL *esq;
    struct NoAVL *dir;
} NoAVL;

int alt(const NoAVL *n);
int max2(int a, int b);
NoAVL *rotacao_direita(NoAVL *z);
NoAVL *rotacao_esquerda(NoAVL *z);

int alt(const NoAVL *n) {
    return n == NULL ? -1 : n->altura;
}

int max2(int a, int b) {
    return a > b ? a : b;
}

/* Caso LL: rotacao simples a direita */
NoAVL *rotacao_direita(NoAVL *z) {
    NoAVL *y = z->esq;
    NoAVL *T2 = y->dir;

    y->dir = z;
    z->esq = T2;

    z->altura = 1 + max2(alt(z->esq), alt(z->dir));
    y->altura = 1 + max2(alt(y->esq), alt(y->dir));
    return y;
}

/* Caso RR: rotacao simples a esquerda */
NoAVL *rotacao_esquerda(NoAVL *z) {
    NoAVL *y = z->dir;
    NoAVL *T2 = y->esq;

    y->esq = z;
    z->dir = T2;

    z->altura = 1 + max2(alt(z->esq), alt(z->dir));
    y->altura = 1 + max2(alt(y->esq), alt(y->dir));
    return y;
}

int main(void) {
    NoAVL n10 = {10, 0, NULL, NULL};
    NoAVL n20 = {20, 1, &n10, NULL};
    NoAVL n30 = {30, 2, &n20, NULL}; /* FB(30) = 1 - (-1) = +2 (Caso LL) */

    NoAVL *nova_raiz = rotacao_direita(&n30);
    printf("Nova raiz: %d (esq=%d, dir=%d)\\n",
           nova_raiz->chave, nova_raiz->esq->chave, nova_raiz->dir->chave);
    return 0;
}""",
        "logicSteps": [
            "Em rotacao_direita(z), o filho esquerdo y sobe para o lugar de z, z desce para y->dir e a subárvore intermediária T2 (y->dir) passa a ser z->esq.",
            "Atualiza-se primeiro z->altura e depois y->altura, pois após a rotação z tornou-se filho de y.",
            "Na sequência 30 -> 20 -> 10 (Caso LL), uma rotação à direita promove 20 à raiz com filhos 10 e 30 (FB = 0 em todos os nós).",
        ],
        "pitfall": (
            "Atualizar <code>y-&gt;altura</code> antes de <code>z-&gt;altura</code> após a rotação, ou esquecer de reatribuir a subárvore "
            "intermediária <code>T2</code> (que troca de pai durante a rotação sem perder a ordem entre <code>y</code> e <code>z</code>)."
        ),
        "memoryDiagram": {
            "caption": "Rotação simples à direita (LL) sobre 30 -> 20 -> 10: 20 torna-se raiz e 30 passa a ser seu filho direito.",
            "cells": [
                {"idx": 0, "addr": "Antes", "val": "30 (FB=+2) -> esq=20 -> esq=10", "tag": "desbalanceada"},
                {"idx": 1, "addr": "Ponteiro T2", "val": "20->dir (NULL) vai para 30->esq", "tag": "religação O(1)"},
                {"idx": 2, "addr": "Depois", "val": "20 (FB=0) -> esq=10, dir=30", "tag": "AVL restaurada"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-11",
                "tabLabel": "Rotação LL (Direita)",
                "badge": "AVL • O(1)",
                "title": "Passo a passo da rotação simples à direita em [30, 20, 10]",
                "desc": "Veja a troca exata dos ponteiros y = z->esq, T2 = y->dir, y->dir = z e z->esq = T2.",
                "kind": "1d",
                "codeLines": [
                    "y = z->esq; T2 = y->dir; // z=30, y=20, T2=NULL",
                    "y->dir = z; z->esq = T2;",
                    "atualiza alturas: z(h=0), y(h=1); retorna y",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"z": "30 (FB=+2)", "y": "20 (FB=+1)", "T2": "NULL"},
                        "note": "Identificado desequilíbrio LL em z=30.",
                        "cells": [
                            {"idx": 0, "addr": "n30", "label": "z", "val": "30 (FB=+2)", "active": True, "state": "eof", "ptrs": ["z"]},
                            {"idx": 1, "addr": "n20", "label": "y", "val": "20 (FB=+1)", "active": False, "ptrs": ["y"]},
                            {"idx": 2, "addr": "n10", "label": "10", "val": "10 (FB=0)", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"y->dir": "30", "z->esq": "NULL"},
                        "note": "y (20) assume a posição superior e aponta sua direita para z (30).",
                        "cells": [
                            {"idx": 0, "addr": "n20", "label": "nova raiz", "val": "20", "active": True, "state": "modified", "ptrs": ["y"]},
                            {"idx": 1, "addr": "n10", "label": "y->esq", "val": "10", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "n30", "label": "y->dir", "val": "30", "active": True, "ptrs": ["z"]},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"h(30)": "0", "h(20)": "1", "FB(20)": "0"},
                        "note": "Alturas recalculadas de baixo para cima: árvore balanceada com FB = 0 em todos os nós.",
                        "cells": [
                            {"idx": 0, "addr": "n20", "label": "raiz", "val": "20 (h=1, FB=0)", "active": True, "ptrs": ["ret"]},
                            {"idx": 1, "addr": "n10", "label": "esq", "val": "10 (h=0, FB=0)", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "n30", "label": "dir", "val": "30 (h=0, FB=0)", "active": False, "ptrs": []},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-12",
        "num": "5.12",
        "title": "Rotações Duplas em AVL (LR e RL) e Inserção Balanceada",
        "pdfRef": "Drozdek 4ª ed. Cap. 6 (6.7, pp. 270-278); Cormen 3ª ed. Cap. 13 (13.2, pp. 265-267)",
        "summary": (
            "Resolva desequilíbrios em 'joelho' (LR e RL) combinando duas rotações simples e integre "
            "a lógica completa de inserção balanceada em AVL."
        ),
        "conceptHtml": (
            "<p>Quando o nó recém-inserido cria um caminho em <strong>zigue-zague (joelho)</strong>, uma única rotação simples "
            "não resolve o desequilíbrio — ela apenas inverte o joelho para o outro lado! Nesses casos aplicamos <strong>rotações duplas</strong>:</p>"
            "<ul>"
            "<li><strong>Caso LR (Esquerda-Direita):</strong> <code>FB(z) = +2</code> e <code>FB(z-&gt;esq) &lt; 0</code> "
            "(inserção na subárvore direita do filho esquerdo). "
            "Executa-se <code>z-&gt;esq = rotacao_esquerda(z-&gt;esq)</code> seguida de <code>rotacao_direita(z)</code>.</li>"
            "<li><strong>Caso RL (Direita-Esquerda):</strong> <code>FB(z) = -2</code> e <code>FB(z-&gt;dir) &gt; 0</code> "
            "(inserção na subárvore esquerda do filho direito). "
            "Executa-se <code>z-&gt;dir = rotacao_direita(z-&gt;dir)</code> seguida de <code>rotacao_esquerda(z)</code>.</li>"
            "</ul>"
            "<p><strong>Propriedade fundamental da inserção AVL:</strong> após uma inserção, basta no máximo <strong>1 rotação simples ou 1 rotação dupla</strong> "
            "no primeiro ancestral desequilibrado encontrado na volta da recursão para restaurar a altura original de toda a subárvore "
            "(diferente da <em>remoção</em> AVL, que pode exigir até <code>O(log n)</code> rotações subindo até a raiz).</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct NoAVL {
    int chave, altura;
    struct NoAVL *esq, *dir;
} NoAVL;

int alt(const NoAVL *n) { return n ? n->altura : -1; }
int max2(int a, int b) { return a > b ? a : b; }
int fator_bal(const NoAVL *n) { return n ? alt(n->esq) - alt(n->dir) : 0; }

NoAVL *rot_dir(NoAVL *z) {
    NoAVL *y = z->esq, *t2 = y->dir;
    y->dir = z; z->esq = t2;
    z->altura = 1 + max2(alt(z->esq), alt(z->dir));
    y->altura = 1 + max2(alt(y->esq), alt(y->dir));
    return y;
}

NoAVL *rot_esq(NoAVL *z) {
    NoAVL *y = z->dir, *t2 = y->esq;
    y->esq = z; z->dir = t2;
    z->altura = 1 + max2(alt(z->esq), alt(z->dir));
    y->altura = 1 + max2(alt(y->esq), alt(y->dir));
    return y;
}

NoAVL *inserir_avl(NoAVL *r, int k) {
    if (r == NULL) {
        NoAVL *n = (NoAVL *) malloc(sizeof(NoAVL));
        n->chave = k; n->altura = 0; n->esq = n->dir = NULL;
        return n;
    }
    if (k < r->chave) r->esq = inserir_avl(r->esq, k);
    else if (k > r->chave) r->dir = inserir_avl(r->dir, k);
    else return r;

    r->altura = 1 + max2(alt(r->esq), alt(r->dir));
    int fb = fator_bal(r);

    if (fb > 1 && k < r->esq->chave) return rot_dir(r);               /* LL */
    if (fb < -1 && k > r->dir->chave) return rot_esq(r);              /* RR */
    if (fb > 1 && k > r->esq->chave) {                                /* LR */
        r->esq = rot_esq(r->esq);
        return rot_dir(r);
    }
    if (fb < -1 && k < r->dir->chave) {                               /* RL */
        r->dir = rot_dir(r->dir);
        return rot_esq(r);
    }
    return r;
}

int main(void) {
    NoAVL *raiz = NULL;
    raiz = inserir_avl(raiz, 30);
    raiz = inserir_avl(raiz, 10);
    raiz = inserir_avl(raiz, 20); /* Dispara rotacao dupla LR! */
    printf("Raiz AVL: %d (esq=%d, dir=%d)\\n",
           raiz->chave, raiz->esq->chave, raiz->dir->chave);
    return 0;
}""",
        "logicSteps": [
            "Ao inserir 30, 10 e 20, o nó 30 fica com FB = +2 e seu filho esquerdo 10 com FB = -1 (caso LR).",
            "Primeiro aplica-se rot_esq(30->esq): 20 sobe acima de 10, transformando o joelho LR em uma linha reta LL (30 -> 20 -> 10).",
            "Em seguida rot_dir(30) promove 20 à raiz da árvore com filhos 10 e 30.",
        ],
        "pitfall": (
            "Aplicar rotação simples no caso LR/RL (por exemplo, rodar <code>30</code> direto à direita em <code>30 -> 10 -> 20</code>): "
            "isso coloca <code>10</code> na raiz e <code>30</code> à direita com <code>20</code> pendurado à esquerda de <code>30</code>, "
            "mantendo <code>FB(10) = -2</code>!"
        ),
        "memoryDiagram": {
            "caption": "Transformação em duas etapas da rotação dupla LR sobre [30, 10, 20].",
            "cells": [
                {"idx": 0, "addr": "Inicial", "val": "30(FB=+2) -> esq=10 -> dir=20", "tag": "joelho LR"},
                {"idx": 1, "addr": "Passo 1 (rot_esq)", "val": "30 -> esq=20 -> esq=10", "tag": "virou caso LL"},
                {"idx": 2, "addr": "Passo 2 (rot_dir)", "val": "20 -> esq=10, dir=30", "tag": "FB=0 em todos"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-12",
                "tabLabel": "Rotação Dupla LR",
                "badge": "AVL • 2 passos",
                "title": "Rotação dupla Esquerda-Direita ao inserir 20 após 30 e 10",
                "desc": "Acompanhe como a primeira rotação alinha o joelho e a segunda promove o nó intermediário 20.",
                "kind": "1d",
                "codeLines": [
                    "// Estado: 30(esq=10(dir=20)), FB(30)=+2, FB(10)=-1",
                    "r->esq = rot_esq(r->esq); // 30->esq vira 20(esq=10)",
                    "return rot_dir(r); // 20 vira raiz(esq=10, dir=30)",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"r": "30", "fb(30)": "+2", "fb(10)": "-1", "caso": "LR"},
                        "note": "Inserção de 20 à direita de 10 desequilibra 30 no formato LR.",
                        "cells": [
                            {"idx": 0, "addr": "30", "label": "z", "val": "30 (FB=+2)", "active": True, "state": "eof", "ptrs": ["r"]},
                            {"idx": 1, "addr": "10", "label": "y", "val": "10 (FB=-1)", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "20", "label": "x", "val": "20 (novo)", "active": True, "ptrs": []},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"30->esq": "20", "20->esq": "10", "caso": "LL"},
                        "note": "rot_esq(10) coloca 20 acima de 10, alinhando 30 -> 20 -> 10.",
                        "cells": [
                            {"idx": 0, "addr": "30", "label": "z", "val": "30 (FB=+2)", "active": False, "ptrs": ["r"]},
                            {"idx": 1, "addr": "20", "label": "x", "val": "20 (esq=10)", "active": True, "state": "modified", "ptrs": ["r->esq"]},
                            {"idx": 2, "addr": "10", "label": "y", "val": "10", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"nova_raiz": "20", "esq": "10", "dir": "30"},
                        "note": "rot_dir(30) promove 20 à raiz com filhos 10 e 30. Altura volta a 1.",
                        "cells": [
                            {"idx": 0, "addr": "20", "label": "raiz", "val": "20 (FB=0)", "active": True, "ptrs": ["ret"]},
                            {"idx": 1, "addr": "10", "label": "esq", "val": "10 (FB=0)", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "30", "label": "dir", "val": "30 (FB=0)", "active": False, "ptrs": []},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-13",
        "num": "5.13",
        "title": "Visão Geral: Árvores Rubro-Negras, SBB e Árvores B (Bancos de Dados)",
        "pdfRef": "Cormen 3ª ed. Cap. 13 (13.1, pp. 262-265) & Cap. 18 (18.1, pp. 400-405); Ziviani Cap. 5 (5.3.2.1, pp. 360-361) & Cap. 6 (6.3.1, pp. 459-474)",
        "summary": (
            "Entenda os invariantes das Árvores Rubro-Negras (e SBB de Ziviani) e o papel das Árvores B/B+ "
            "para minimizar acessos a disco em SGBDs."
        ),
        "conceptHtml": (
            "<p>Além da AVL (muito rígida, excelente para buscas intensivas), sistemas reais adotam outras estruturas balanceadas:</p>"
            "<ul>"
            "<li><strong>Árvore Rubro-Negra (Red-Black Tree):</strong> ABB em que cada nó tem cor <em>Vermelha</em> ou <em>Preta</em> seguindo 5 invariantes: "
            "(1) todo nó é vermelho ou preto; (2) a raiz é preta; (3) toda folha externa <code>NIL</code> é preta; "
            "(4) um nó vermelho não pode ter filho vermelho; (5) todo caminho simples de um nó às suas folhas descendentes possui a mesma "
            "<strong>altura preta (black-height)</strong>. Garante <code>h &le; 2 * log2(n + 1)</code> com no máximo 2 rotações na inserção e 3 na remoção "
            "(usada em <code>std::map</code>, <code>TreeMap</code> e agendador CFS do Linux).</li>"
            "<li><strong>Árvore SBB (Symmetric Binary B-Tree / Bayer):</strong> tratada por Ziviani como isomorfa às árvores 2-3-4 / Rubro-Negras, "
            "usando ponteiros horizontais (mesmo nível) e verticais para manter balanceamento com menos rotações que a AVL.</li>"
            "<li><strong>Árvore B (B-Tree) e B+ (Bancos de Dados):</strong> árvore <strong>multi-vias</strong> (não binária!) projetada para "
            "<strong>memória secundária (disco/SSD)</strong>. Cada nó (página de disco) armazena centenas ou milhares de chaves ordenadas "
            "(ordem / grau mínimo <code>t</code>), mantendo todas as folhas na mesma profundidade. Com fator de ramificação alto, bilhões de registros "
            "são localizados em apenas <code>3</code> ou <code>4</code> leituras de bloco de disco!</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

#define ORDEM_T 3 /* Grau minimo t=3: ate 2t-1 = 5 chaves por pagina B */

typedef struct PaginaB {
    int n_chaves;
    int folha;
    int chaves[2 * ORDEM_T - 1];
    struct PaginaB *filhos[2 * ORDEM_T];
} PaginaB;

int buscar_em_pagina_b(const PaginaB *p, int k);

int buscar_em_pagina_b(const PaginaB *p, int k) {
    if (p == NULL) return -1;
    int i = 0;
    /* Busca a primeira chave >= k dentro da pagina em RAM */
    while (i < p->n_chaves && k > p->chaves[i]) {
        i++;
    }
    if (i < p->n_chaves && k == p->chaves[i]) {
        return i; /* encontrado nesta pagina */
    }
    if (p->folha) {
        return -1; /* nao existe na arvore */
    }
    return buscar_em_pagina_b(p->filhos[i], k);
}

int main(void) {
    PaginaB folha0 = {2, 1, {10, 20, 0, 0, 0}, {NULL}};
    PaginaB folha1 = {2, 1, {40, 50, 0, 0, 0}, {NULL}};
    PaginaB raiz   = {1, 0, {30, 0, 0, 0, 0}, {&folha0, &folha1, NULL}};

    printf("Busca 40 na pagina destino -> idx %d\\n", buscar_em_pagina_b(&raiz, 40));
    printf("Busca 25 na pagina destino -> idx %d\\n", buscar_em_pagina_b(&raiz, 25));
    return 0;
}""",
        "logicSteps": [
            "Cada PaginaB armazena até 2*t - 1 chaves ordenadas e até 2*t ponteiros para páginas filhas, ajustados ao tamanho de um bloco de disco.",
            "Na busca de k=40, raiz compara 40 > 30 (i avança para 1) e desce diretamente para filhos[1] (folha1), achando 40 no índice 0.",
            "Como cada nó tem centenas de filhos em SGBDs reais, a altura da Árvore B cai drasticamente em comparação a qualquer ABB.",
        ],
        "pitfall": (
            "Confundir <strong>Árvore B</strong> com <strong>Árvore Binária (ABB)</strong>! A Árvore B NÃO é binária: "
            "ela é uma árvore de pesquisa balanceada de múltiplas vias (cada nó guarda um vetor de chaves e um vetor de filhos) "
            "criada especificamente para reduzir operações de I/O em disco."
        ),
        "memoryDiagram": {
            "caption": "Estrutura multi-vias de uma Árvore B (t=2): chaves na raiz particionam os intervalos dos filhos.",
            "cells": [
                {"idx": 0, "addr": "Raiz (disco)", "val": "[30] | f0 (<30) | f1 (>30)", "tag": "1 I/O"},
                {"idx": 1, "addr": "f0 (folha)", "val": "[10, 20]", "tag": "chaves < 30"},
                {"idx": 2, "addr": "f1 (folha)", "val": "[40, 50]", "tag": "chaves > 30"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-13",
                "tabLabel": "Busca em Árvore B",
                "badge": "Disco • O(log_t n)",
                "title": "Roteamento multi-vias na busca da chave 40",
                "desc": "Acompanhe quantas páginas (blocos) são lidas até localizar a chave 40.",
                "kind": "1d",
                "codeLines": [
                    "pag = raiz [30]; // 40 > 30 -> i = 1",
                    "desce para filhos[1] -> folha1 [40, 50]",
                    "i = 0 -> chaves[0] == 40 (encontrado em 2 paginas)",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"pagina": "raiz", "k": "40", "i": "1"},
                        "note": "Na raiz [30], compara 40 > 30 e avança o índice i para 1.",
                        "cells": [
                            {"idx": 0, "addr": "Pag 0", "label": "raiz", "val": "[30]", "active": True, "ptrs": ["i=1"]},
                            {"idx": 1, "addr": "Pag 1", "label": "f0", "val": "[10, 20]", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Pag 2", "label": "f1", "val": "[40, 50]", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"pagina": "folha1", "k": "40", "i": "0"},
                        "note": "Como a raiz não é folha, lê apenas a página filhos[1] do disco: folha1 [40, 50].",
                        "cells": [
                            {"idx": 0, "addr": "Pag 0", "label": "raiz", "val": "[30]", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Pag 1", "label": "f0", "val": "[10, 20]", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Pag 2", "label": "f1", "val": "[40, 50]", "active": True, "ptrs": ["filhos[1]"]},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"pagina": "folha1", "k": "40", "i": "0", "achou": "SIM"},
                        "note": "Em folha1, chaves[0] == 40: encontrado lendo apenas 2 páginas!",
                        "cells": [
                            {"idx": 0, "addr": "Pag 0", "label": "raiz", "val": "[30]", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Pag 1", "label": "f0", "val": "[10, 20]", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Pag 2", "label": "f1", "val": "[40, 50]", "active": True, "ptrs": ["achou"]},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-14",
        "num": "5.14",
        "title": "Heap Binário: Max-Heap, Min-Heap e Mapeamento em Vetor",
        "pdfRef": "Cormen 3ª ed. Cap. 6 (6.1, pp. 134-136); Drozdek 4ª ed. Cap. 6 (6.9, pp. 286-293)",
        "summary": (
            "Domine as duas propriedades definidoras de um Heap Binário (estrutura completa + ordem parcial) "
            "e seu mapeamento sem ponteiros em vetor."
        ),
        "conceptHtml": (
            "<p>Um <strong>Heap Binário</strong> é uma árvore binária que satisfaz simultaneamente duas invariantes:</p>"
            "<ol>"
            "<li><strong>Propriedade Estrutural:</strong> é uma <strong>árvore binária completa</strong> (todos os níveis cheios, "
            "exceto possivelmente o último, preenchido estritamente da esquerda para a direita). Por isso, um heap de <code>n</code> elementos "
            "sempre tem altura <code>floor(log2(n))</code> e cabe sem nenhuma lacuna em um vetor contíguo de tamanho <code>n</code>.</li>"
            "<li><strong>Propriedade de Ordem (parcial):</strong>"
            "<ul>"
            "<li><strong>Max-Heap:</strong> para todo nó <code>i &gt; 0</code>, <code>A[pai(i)] &ge; A[i]</code> (o maior elemento está sempre na raiz <code>A[0]</code>).</li>"
            "<li><strong>Min-Heap:</strong> para todo nó <code>i &gt; 0</code>, <code>A[pai(i)] &le; A[i]</code> (o menor elemento está sempre na raiz <code>A[0]</code>).</li>"
            "</ul></li>"
            "</ol>"
            "<p><strong>Diferença crucial para a ABB:</strong> um Heap <em>não</em> impõe ordenação entre filho esquerdo e filho direito! "
            "Portanto, buscar uma chave arbitrária em um Heap custa <code>O(n)</code>, enquanto consultar o extremo (máximo ou mínimo) custa <code>O(1)</code>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

int validar_max_heap(const int h[], int n);

int validar_max_heap(const int h[], int n) {
    /* Todo no interno i vai de 0 ate (n / 2) - 1 */
    for (int i = 0; i <= (n / 2) - 1; i++) {
        int esq = 2 * i + 1;
        int dir = 2 * i + 2;
        if (esq < n && h[i] < h[esq]) return 0;
        if (dir < n && h[i] < h[dir]) return 0;
    }
    return 1;
}

int main(void) {
    int max_h[6] = {90, 50, 70, 20, 40, 60};
    int nao_h[6] = {90, 50, 70, 20, 80, 60};

    printf("max_h valido? %d\\n", validar_max_heap(max_h, 6));
    printf("nao_h valido? %d\\n", validar_max_heap(nao_h, 6));
    return 0;
}""",
        "logicSteps": [
            "Como os índices de n/2 até n-1 são todas as folhas (sem filhos), basta verificar os nós internos i = 0..(n/2 - 1).",
            "Em max_h = [90, 50, 70, 20, 40, 60], note que o filho direito da raiz (70) é maior que o filho esquerdo (50), e isso é perfeitamente válido em um Max-Heap.",
            "Em nao_h, h[1] = 50 < h[4] = 80 viola a invariante pai >= filho, retornando 0.",
        ],
        "pitfall": (
            "Achar que o segundo maior elemento de um Max-Heap é sempre o filho esquerdo, ou que o filho esquerdo precisa ser menor "
            "que o direito (como em uma ABB). Em um Max-Heap, o segundo maior pode estar tanto em <code>h[1]</code> quanto em <code>h[2]</code>!"
        ),
        "memoryDiagram": {
            "caption": "Max-Heap [90, 50, 70, 20, 40, 60] em vetor 0-based: zero desperdício de memória e altura floor(log2 6) = 2.",
            "cells": [
                {"idx": 0, "addr": "h[0]", "val": "90", "tag": "raiz (máximo global)"},
                {"idx": 1, "addr": "h[1]", "val": "50", "tag": "filhos: 20, 40"},
                {"idx": 2, "addr": "h[2]", "val": "70", "tag": "filho: 60"},
                {"idx": 3, "addr": "h[3]", "val": "20", "tag": "folha"},
                {"idx": 4, "addr": "h[4]", "val": "40", "tag": "folha"},
                {"idx": 5, "addr": "h[5]", "val": "60", "tag": "folha"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-14",
                "tabLabel": "Validação Max-Heap",
                "badge": "Vetor • O(n)",
                "title": "Checando nós internos 0..2 de [90, 50, 70, 20, 80, 60]",
                "desc": "Veja o algoritmo inspecionar cada pai contra seus filhos 2i+1 e 2i+2.",
                "kind": "1d",
                "codeLines": [
                    "// n = 6 -> ultimo pai interno em (6/2)-1 = 2",
                    "i=0 (90): filhos 50 e 70 -> ok",
                    "i=1 (50): filhos 20 e 80 -> 50 < 80 FALHA!",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "6", "ultimo_pai": "2"},
                        "note": "Em um vetor de 6 elementos, folhas estão em h[3..5]; basta verificar os pais h[0..2].",
                        "cells": [
                            {"idx": 0, "addr": "h[0]", "label": "pai 0", "val": "90", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "h[1]", "label": "pai 1", "val": "50", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "h[2]", "label": "pai 2", "val": "70", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "h[3]", "label": "folha", "val": "20", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "h[4]", "label": "folha", "val": "80", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"i": "0", "h[0]": "90", "esq": "50", "dir": "70"},
                        "note": "Pai 90 >= 50 e 90 >= 70: índice 0 válido.",
                        "cells": [
                            {"idx": 0, "addr": "h[0]", "label": "pai", "val": "90", "active": True, "ptrs": ["i"]},
                            {"idx": 1, "addr": "h[1]", "label": "esq", "val": "50", "active": False, "ptrs": ["esq"]},
                            {"idx": 2, "addr": "h[2]", "label": "dir", "val": "70", "active": False, "ptrs": ["dir"]},
                            {"idx": 3, "addr": "h[3]", "label": "h[3]", "val": "20", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "h[4]", "label": "h[4]", "val": "80", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"i": "1", "h[1]": "50", "esq": "20", "dir": "80", "ret": "0"},
                        "note": "h[1] = 50 é menor que seu filho direito h[4] = 80: não é Max-Heap!",
                        "cells": [
                            {"idx": 0, "addr": "h[0]", "label": "h[0]", "val": "90", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "h[1]", "label": "pai", "val": "50", "active": True, "state": "eof", "ptrs": ["i"]},
                            {"idx": 2, "addr": "h[2]", "label": "h[2]", "val": "70", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "h[3]", "label": "esq", "val": "20", "active": False, "ptrs": ["esq"]},
                            {"idx": 4, "addr": "h[4]", "label": "dir", "val": "80 (>50)", "active": True, "state": "eof", "ptrs": ["dir"]},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-15",
        "num": "5.15",
        "title": "Operações Heapify (O(log n)), Build-Heap (O(n)) e Fila de Prioridade",
        "pdfRef": "Cormen 3ª ed. Cap. 6 (6.2-6.3 & 6.5, pp. 136-147)",
        "summary": (
            "Implemente max_heapify (descida), build_max_heap (em surpreendentes O(n)), inserção (subida) "
            "e extração do máximo para Filas de Prioridade."
        ),
        "conceptHtml": (
            "<p>As operações fundamentais sobre um Max-Heap de <code>n</code> elementos estruturam a <strong>Fila de Prioridade</strong> e o <strong>Heapsort</strong>:</p>"
            "<ul>"
            "<li><strong><code>max_heapify(A, n, i)</code> (Sift-Down / Descer):</strong> assume que as subárvores de <code>2i+1</code> e <code>2i+2</code> "
            "já são heaps válidos e faz <code>A[i]</code> descer trocando com o maior de seus filhos até restaurar a invariante. Custo: <code>O(log n)</code>.</li>"
            "<li><strong><code>build_max_heap(A, n)</code>:</strong> chama <code>max_heapify</code> de baixo para cima a partir do último nó interno "
            "<code>i = (n / 2) - 1</code> até <code>0</code>. Embora chame <code>O(n)</code> vezes uma função <code>O(log n)</code>, uma análise justa "
            "pela altura dos nós mostra que a maioria está próxima às folhas, resultando em tempo total exato <strong><code>O(n)</code></strong>!</li>"
            "<li><strong><code>inserir_heap(A, &amp;n, val)</code> (Sift-Up / Subir):</strong> insere no final <code>A[n]</code> e sobe comparando com o pai <code>(i-1)/2</code>. Custo: <code>O(log n)</code>.</li>"
            "<li><strong><code>extrair_max(A, &amp;n)</code>:</strong> salva <code>A[0]</code>, copia o último elemento <code>A[n-1]</code> para <code>A[0]</code>, "
            "decrementa <code>n</code> e chama <code>max_heapify(A, n, 0)</code>. Custo: <code>O(log n)</code>.</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

void trocar(int *a, int *b) {
    int t = *a; *a = *b; *b = t;
}

void max_heapify(int h[], int n, int i) {
    while (1) {
        int maior = i;
        int esq = 2 * i + 1;
        int dir = 2 * i + 2;
        if (esq < n && h[esq] > h[maior]) maior = esq;
        if (dir < n && h[dir] > h[maior]) maior = dir;
        if (maior == i) break;
        trocar(&h[i], &h[maior]);
        i = maior;
    }
}

void build_max_heap(int h[], int n) {
    for (int i = (n / 2) - 1; i >= 0; i--) {
        max_heapify(h, n, i);
    }
}

int extrair_max(int h[], int *n) {
    int topo = h[0];
    h[0] = h[*n - 1];
    *n = *n - 1;
    if (*n > 0) max_heapify(h, *n, 0);
    return topo;
}

int main(void) {
    int h[6] = {10, 40, 20, 50, 30, 60};
    int n = 6;
    build_max_heap(h, n);
    printf("Max: %d | Novo topo: %d\\n", extrair_max(h, &n), h[0]);
    return 0;
}""",
        "logicSteps": [
            "build_max_heap começa em (n / 2) - 1 = 2, pois os índices 3, 4 e 5 são folhas que já formam heaps triviais de 1 elemento.",
            "Após build_max_heap, o vetor [10, 40, 20, 50, 30, 60] reorganiza-se para [60, 50, 20, 40, 30, 10].",
            "extrair_max retira 60, move 10 para h[0], reduz n para 5 e desce 10 com max_heapify, deixando 50 no novo topo.",
        ],
        "pitfall": (
            "Dizer que <code>build_max_heap</code> é <code>O(n log n)</code>! Esse é um limite superior frouxo, mas o limite justo "
            "(Cormen Teorema 6.3) é <strong><code>&Theta;(n)</code></strong> — pois metade dos nós tem altura 0, um quarto tem altura 1, etc. "
            "Já construir um heap inserindo <code>n</code> vezes com <em>Sift-Up</em> em uma árvore inicialmente vazia custa, sim, <code>O(n log n)</code> no pior caso."
        ),
        "memoryDiagram": {
            "caption": "Extração do máximo em [60, 50, 20, 40, 30, 10]: último elemento (10) sobe ao topo e afunda via max_heapify.",
            "cells": [
                {"idx": 0, "addr": "Inicial", "val": "[60, 50, 20, 40, 30, 10]", "tag": "n = 6"},
                {"idx": 1, "addr": "Move último", "val": "[10, 50, 20, 40, 30]", "tag": "n = 5, ret=60"},
                {"idx": 2, "addr": "Após heapify", "val": "[50, 40, 20, 10, 30]", "tag": "Max-Heap restaurado"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-15",
                "tabLabel": "Sift-Down (Heapify)",
                "badge": "Heap • O(log n)",
                "title": "Descida da chave 10 após extrair o máximo 60",
                "desc": "Acompanhe as trocas de h[0]=10 com o maior filho até restaurar a propriedade Max-Heap.",
                "kind": "1d",
                "codeLines": [
                    "h[0] = h[5]; n = 5; // h = [10, 50, 20, 40, 30]",
                    "i=0: maior filho e h[1]=50 -> troca(0, 1)",
                    "i=1: maior filho e h[3]=40 -> troca(1, 3)",
                    "i=3: esq=7 >= 5 -> encerra max_heapify",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"i": "0", "n": "5", "removido": "60"},
                        "note": "60 foi removido; o último elemento (10) ocupa h[0] temporariamente.",
                        "cells": [
                            {"idx": 0, "addr": "h[0]", "label": "h[0]", "val": "10", "active": True, "state": "modified", "ptrs": ["i"]},
                            {"idx": 1, "addr": "h[1]", "label": "h[1]", "val": "50", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "h[2]", "label": "h[2]", "val": "20", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "h[3]", "label": "h[3]", "val": "40", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "h[4]", "label": "h[4]", "val": "30", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"i": "0->1", "maior": "50"},
                        "note": "Entre 50 (esq) e 20 (dir), 50 é maior que 10: troca h[0] com h[1].",
                        "cells": [
                            {"idx": 0, "addr": "h[0]", "label": "h[0]", "val": "50", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "h[1]", "label": "h[1]", "val": "10", "active": True, "ptrs": ["i"]},
                            {"idx": 2, "addr": "h[2]", "label": "h[2]", "val": "20", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "h[3]", "label": "h[3]", "val": "40", "active": False, "ptrs": []},
                            {"idx": 4, "addr": "h[4]", "label": "h[4]", "val": "30", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"i": "1->3", "maior": "40"},
                        "note": "Em i=1, filhos são 40 e 30: troca h[1] com h[3] e para na folha.",
                        "cells": [
                            {"idx": 0, "addr": "h[0]", "label": "h[0]", "val": "50", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "h[1]", "label": "h[1]", "val": "40", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "h[2]", "label": "h[2]", "val": "20", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "h[3]", "label": "h[3]", "val": "10", "active": True, "ptrs": ["i (fim)"]},
                            {"idx": 4, "addr": "h[4]", "label": "h[4]", "val": "30", "active": False, "ptrs": []},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "ed-5-16",
        "num": "5.16",
        "title": "Árvore de Expressões, Contagem de Nós/Folhas e Liberação Pós-Ordem",
        "pdfRef": "Drozdek 4ª ed. Cap. 6 (6.12, pp. 304-307)",
        "summary": (
            "Modele expressões aritméticas em árvores binárias estritas, avalie-as recursivamente em Pós-Ordem "
            "e estruture rotinas seguras de contagem e liberação sem memory leak."
        ),
        "conceptHtml": (
            "<p>Uma <strong>Árvore de Expressões</strong> representa expressões aritméticas sem ambiguidade de precedência ou parênteses:</p>"
            "<ul>"
            "<li><strong>Folhas:</strong> armazenam os <strong>operandos</strong> (constantes numéricas ou variáveis).</li>"
            "<li><strong>Nós internos:</strong> armazenam os <strong>operadores</strong> binários (<code>+</code>, <code>-</code>, <code>*</code>, <code>/</code>) "
            "com exatamente 2 filhos (portanto, para operadores binários, é sempre uma árvore binária estrita!).</li>"
            "</ul>"
            "<p>Os três percursos sobre uma árvore de expressões produzem diretamente as três notações clássicas:</p>"
            "<ul>"
            "<li><strong>Pré-Ordem:</strong> notação polonesa (prefixa), ex.: <code>* + 3 4 5</code>;</li>"
            "<li><strong>Em-Ordem:</strong> notação infixa (exige parênteses para preservar precedência), ex.: <code>(3 + 4) * 5</code>;</li>"
            "<li><strong>Pós-Ordem:</strong> notação polonesa reversa (RPN / pós-fixa), ex.: <code>3 4 + 5 *</code> — exatamente a ordem usada para "
            "<strong>avaliar o resultado numérico</strong> da expressão e também para <strong>liberar toda a árvore com <code>free()</code></strong> sem uso após liberação.</li>"
            "</ul>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct NoExpr {
    int eh_op;
    char op;
    int valor;
    struct NoExpr *esq;
    struct NoExpr *dir;
} NoExpr;

NoExpr *novo_num(int v);
NoExpr *novo_op(char op, NoExpr *e, NoExpr *d);
int avaliar_pos_ordem(const NoExpr *r);
void liberar_pos_ordem(NoExpr *r);

NoExpr *novo_num(int v) {
    NoExpr *n = (NoExpr *) malloc(sizeof(NoExpr));
    if (n == NULL) return NULL;
    n->eh_op = 0; n->op = '\\0'; n->valor = v;
    n->esq = NULL; n->dir = NULL;
    return n;
}

NoExpr *novo_op(char op, NoExpr *e, NoExpr *d) {
    NoExpr *n = (NoExpr *) malloc(sizeof(NoExpr));
    if (n == NULL) return NULL;
    n->eh_op = 1; n->op = op; n->valor = 0;
    n->esq = e; n->dir = d;
    return n;
}

int avaliar_pos_ordem(const NoExpr *r) {
    if (r == NULL) return 0;
    if (!r->eh_op) return r->valor;
    int a = avaliar_pos_ordem(r->esq);
    int b = avaliar_pos_ordem(r->dir);
    if (r->op == '+') return a + b;
    if (r->op == '-') return a - b;
    if (r->op == '*') return a * b;
    return b != 0 ? a / b : 0;
}

void liberar_pos_ordem(NoExpr *r) {
    if (r == NULL) return;
    liberar_pos_ordem(r->esq);
    liberar_pos_ordem(r->dir);
    free(r);
}

int main(void) {
    /* Expressao (3 + 4) * 5 */
    NoExpr *soma = novo_op('+', novo_num(3), novo_num(4));
    NoExpr *raiz = novo_op('*', soma, novo_num(5));

    printf("Resultado: %d\\n", avaliar_pos_ordem(raiz));
    liberar_pos_ordem(raiz);
    raiz = NULL;
    return 0;
}""",
        "logicSteps": [
            "avaliar_pos_ordem() avalia primeiro esq e dir (folhas 3 e 4) para depois aplicar '+' no nó pai, gerando 7.",
            "Na raiz '*', multiplica o retorno 7 da subárvore esquerda pelo operando direito 5, devolvendo 35.",
            "liberar_pos_ordem() chama free() somente após liberar ambos os filhos, garantindo zero use-after-free e zero memory leak.",
        ],
        "pitfall": (
            "Chamar <code>free(r)</code> antes de <code>liberar(r-&gt;esq)</code> e <code>liberar(r-&gt;dir)</code> (liberação em Pré-Ordem). "
            "Assim que <code>free(r)</code> executa, ler <code>r-&gt;esq</code> ou <code>r-&gt;dir</code> caracteriza <em>use-after-free</em> "
            "(comportamento indefinido acusado imediatamente pelo AddressSanitizer/Valgrind)."
        ),
        "memoryDiagram": {
            "caption": "Árvore da expressão (3 + 4) * 5: avaliação e liberação seguem exatamente a ordem Pós-Ordem (3, 4, +, 5, *).",
            "cells": [
                {"idx": 0, "addr": "0x5000", "val": "op '*' | esq=0x5020 | dir=0x5080", "tag": "raiz (5º a avaliar/liberar)"},
                {"idx": 1, "addr": "0x5020", "val": "op '+' | esq=0x5040 | dir=0x5060", "tag": "3º a avaliar/liberar"},
                {"idx": 2, "addr": "0x5040", "val": "num 3", "tag": "1º (folha)"},
                {"idx": 3, "addr": "0x5060", "val": "num 4", "tag": "2º (folha)"},
                {"idx": 4, "addr": "0x5080", "val": "num 5", "tag": "4º (folha)"},
            ],
        },
        "tracers": [
            {
                "id": "tr-ed-5-16",
                "tabLabel": "Avaliação Pós-Ordem",
                "badge": "RPN • O(n)",
                "title": "Avaliação de (3 + 4) * 5 em Pós-Ordem",
                "desc": "Veja os valores calculados das folhas até a raiz da expressão.",
                "kind": "1d",
                "codeLines": [
                    "esq = avaliar(3) -> 3; dir = avaliar(4) -> 4",
                    "op '+' retorna 3 + 4 = 7",
                    "dir = avaliar(5) -> 5; op '*' retorna 7 * 5 = 35",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"esq": "3", "dir": "4"},
                        "note": "As folhas 3 e 4 retornam diretamente seus valores.",
                        "cells": [
                            {"idx": 0, "addr": "n3", "label": "folha", "val": "3", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "n4", "label": "folha", "val": "4", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "n+", "label": "op +", "val": "aguarda", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"a": "3", "b": "4", "soma": "7"},
                        "note": "O nó '+' recebe 3 e 4 e retorna 7 para a raiz '*'.",
                        "cells": [
                            {"idx": 0, "addr": "n+", "label": "op +", "val": "7", "active": True, "state": "modified", "ptrs": ["ret"]},
                            {"idx": 1, "addr": "n5", "label": "folha", "val": "5", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "n*", "label": "op *", "val": "aguarda", "active": False, "ptrs": []},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"a": "7", "b": "5", "resultado": "35"},
                        "note": "A raiz '*' recebe 7 e 5 e retorna o resultado final 35.",
                        "cells": [
                            {"idx": 0, "addr": "n+", "label": "op +", "val": "7", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "n5", "label": "folha", "val": "5", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "n*", "label": "raiz *", "val": "35", "active": True, "ptrs": ["final"]},
                        ],
                    },
                ],
            }
        ],
    },
]


MCQS = [
    {
        "id": "ed-arv-q1",
        "category": "ed-arvores",
        "subtopic": "5.1 Terminologia",
        "level": "Básico",
        "title": "Relação entre nós e arestas em uma árvore",
        "stem": "Uma árvore enraizada não vazia possui exatamente 37 nós. Quantas arestas conectam os nós dessa árvore?",
        "code": "",
        "options": [
            "35",
            "36",
            "37",
            "38",
            "74",
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: toda árvore com n >= 1 nós possui exatamente n - 1 = 36 arestas.",
        "steps": [
            "Cada nó da árvore possui exatamente um pai, com exceção exclusiva da raiz.",
            "Logo, o número de ligações pai-filho (arestas) é sempre n - 1 = 37 - 1 = 36.",
        ],
        "optionExplanations": [
            "Incorreta: 35 corresponderia a n - 2.",
            "Correta: propriedade fundamental de árvores conectadas acíclicas: E = V - 1 = 36.",
            "Incorreta: um grafo conectado com 37 vértices e 37 arestas conteria um ciclo.",
            "Incorreta: 38 implicaria múltiplos ciclos.",
            "Incorreta: 2n é o total de campos ponteiros em árvore binária, não o número de arestas.",
        ],
        "solutionCode": "// Para n = 37 nos, arestas = n - 1 = 36.",
    },
    {
        "id": "ed-arv-q2",
        "category": "ed-arvores",
        "subtopic": "5.1 Altura e Profundidade",
        "level": "Básico",
        "title": "Profundidade da raiz e altura da folha",
        "stem": "Adotando a convenção de comprimento em número de arestas (Cormen/Drozdek), qual é a profundidade da raiz e a altura de uma folha isolada (árvore com apenas 1 nó)?",
        "code": "",
        "options": [
            "Profundidade = 1 e Altura = 1",
            "Profundidade = 0 e Altura = -1",
            "Profundidade = 0 e Altura = 0",
            "Profundidade = -1 e Altura = 0",
            "Profundidade = 1 e Altura = 0",
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: na convenção por arestas, a raiz tem profundidade 0 e uma folha tem altura 0 (vazia = -1).",
        "steps": [
            "A profundidade mede quantas arestas separam a raiz do nó: da raiz até ela mesma há 0 arestas.",
            "A altura mede o maior caminho em arestas até uma folha descendente: para uma folha, são 0 arestas.",
        ],
        "optionExplanations": [
            "Incorreta: profundidade 1 e altura 1 usam contagem de nós, não de arestas.",
            "Incorreta: altura -1 é reservada para a árvore vazia (NULL).",
            "Correta: 0 arestas até a raiz (profundidade 0) e 0 arestas até si mesma como folha (altura 0).",
            "Incorreta: profundidade nunca é negativa para nós existentes.",
            "Incorreta: a raiz sempre inicia no nível/profundidade 0 nessa convenção.",
        ],
        "solutionCode": "int altura(No *r) { return r == NULL ? -1 : 1 + max(altura(r->esq), altura(r->dir)); }",
    },
    {
        "id": "ed-arv-q3",
        "category": "ed-arvores",
        "subtopic": "5.2 Árvore Cheia",
        "level": "Básico",
        "title": "Total de nós de uma árvore binária cheia",
        "stem": "Uma árvore binária cheia (todos os níveis completamente preenchidos) tem altura h = 4 (com raiz no nível 0). Quantos nós e quantas folhas ela possui?",
        "code": "",
        "options": [
            "15 nós e 8 folhas",
            "16 nós e 8 folhas",
            "31 nós e 16 folhas",
            "32 nós e 16 folhas",
            "63 nós e 32 folhas",
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: n = 2^(h+1) - 1 = 2^5 - 1 = 31 nós, e folhas no nível 4 = 2^4 = 16.",
        "steps": [
            "Em uma árvore cheia de altura h = 4, os níveis vão de 0 a 4.",
            "O total de nós é 2^(4+1) - 1 = 32 - 1 = 31, e todas as 2^4 = 16 folhas ficam no nível 4.",
        ],
        "optionExplanations": [
            "Incorreta: 15 nós e 8 folhas correspondem à altura h = 3.",
            "Incorreta: árvore binária cheia tem sempre número ímpar de nós (2^(h+1) - 1).",
            "Correta: soma 1 + 2 + 4 + 8 + 16 = 31 nós e 16 folhas.",
            "Incorreta: 32 é 2^5 sem subtrair 1.",
            "Incorreta: 63 nós e 32 folhas correspondem à altura h = 5.",
        ],
        "solutionCode": "// n = (1 << (h + 1)) - 1 = 31; folhas = (1 << h) = 16.",
    },
    {
        "id": "ed-arv-q4",
        "category": "ed-arvores",
        "subtopic": "5.2 Árvore Estrita",
        "level": "Intermediário",
        "title": "Folhas e ponteiros NULL em árvore estrita",
        "stem": "Uma árvore binária estritamente binária (todo nó tem 0 ou 2 filhos) possui exatamente 18 nós internos. Quantas folhas e quantos ponteiros NULL existem nessa árvore?",
        "code": "",
        "options": [
            "17 folhas e 36 ponteiros NULL",
            "18 folhas e 37 ponteiros NULL",
            "19 folhas e 38 ponteiros NULL",
            "19 folhas e 37 ponteiros NULL",
            "36 folhas e 54 ponteiros NULL",
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: em árvore estrita, folhas F = I + 1 = 19, total n = 18 + 19 = 37 e NULLs = n + 1 = 38.",
        "steps": [
            "Pela propriedade das árvores estritas, o número de folhas é F = I + 1 = 18 + 1 = 19.",
            "O total de nós é n = I + F = 37, e qualquer árvore binária com n nós possui n + 1 = 38 ponteiros NULL.",
        ],
        "optionExplanations": [
            "Incorreta: folhas não é I - 1, e sim I + 1.",
            "Incorreta: apenas árvores degeneradas teriam menos folhas; estrita tem I + 1 = 19.",
            "Correta: F = 19, n = 37 e ponteiros NULL = 37 + 1 = 38.",
            "Incorreta: ponteiros NULL é n + 1 = 38, não n = 37.",
            "Incorreta: 36 folhas exigiria 35 nós internos.",
        ],
        "solutionCode": "// I = 18 -> F = 19 -> n = 37 -> NULLs = 38 (ou 2 * F = 38).",
    },
    {
        "id": "ed-arv-q5",
        "category": "ed-arvores",
        "subtopic": "5.3 Representação em Vetor",
        "level": "Básico",
        "title": "Fórmulas de pai e filho direito em vetor 0-based",
        "stem": "Em uma árvore binária armazenada em um vetor C indexado a partir de 0 (raiz em v[0]), um nó está na posição i = 5. Quais são os índices do seu pai e do seu filho direito, respectivamente?",
        "code": "",
        "options": [
            "Pai em 2 e filho direito em 12",
            "Pai em 2 e filho direito em 11",
            "Pai em 1 e filho direito em 12",
            "Pai em 3 e filho direito em 11",
            "Pai em 2 e filho direito em 10",
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: pai = (5 - 1) / 2 = 2 e filho direito = 2 * 5 + 2 = 12.",
        "steps": [
            "Em indexação 0-based: pai(i) = (i - 1) / 2 = (5 - 1) / 2 = 2.",
            "Filho esquerdo = 2*5 + 1 = 11 e filho direito = 2*5 + 2 = 12.",
        ],
        "optionExplanations": [
            "Correta: pai em 2 e filho direito em 12.",
            "Incorreta: 11 é o filho esquerdo (2i + 1).",
            "Incorreta: (5 - 1) / 2 resulta em 2, não 1.",
            "Incorreta: 5 / 2 = 2 em C, não 3, e o filho direito 0-based é 2i + 2.",
            "Incorreta: 2i = 10 seria o filho esquerdo no modelo 1-based.",
        ],
        "solutionCode": "int pai = (5 - 1) / 2; /* 2 */ int dir = 2 * 5 + 2; /* 12 */",
    },
    {
        "id": "ed-arv-q6",
        "category": "ed-arvores",
        "subtopic": "5.3 Vetor vs. Encadeada",
        "level": "Intermediário",
        "title": "Desvantagem do vetor para árvores esparsas",
        "stem": "Por que a representação sequencial em vetor não é recomendada para uma ABB arbitrária sujeita a desbalanceamento?",
        "code": "",
        "options": [
            "Porque não permite calcular o índice do pai em O(1).",
            "Porque o custo de acesso a um filho no vetor é O(n).",
            "Porque o percurso em largura não funciona sobre vetores.",
            "Porque uma árvore degenerada à direita de n nós exige até 2^n - 1 posições no vetor.",
            "Porque vetores em C não suportam números inteiros negativos como chaves.",
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: cada nível vazio à esquerda dobra os índices à direita, exigindo O(2^n) espaço no pior caso.",
        "steps": [
            "Em um ramo linear à direita de altura h = n - 1, os índices usados são 0, 2, 6, 14, ..., 2^n - 2.",
            "Isso desperdiça exponencialmente quase todas as posições do vetor alocado.",
        ],
        "optionExplanations": [
            "Incorreta: o cálculo do pai em vetor é O(1) via aritmética de índices.",
            "Incorreta: o acesso ao filho 2i+1 ou 2i+2 é O(1).",
            "Incorreta: o vetor já está naturalmente ordenado por nível (BFS).",
            "Correta: o desperdício exponencial de memória para árvores inclinadas inviabiliza o vetor.",
            "Incorreta: int[] aceita negativos normalmente; apenas o sentinela precisaria ser distinto ou flag separada.",
        ],
        "solutionCode": "// Cadeia de 30 nos a direita exigiria vetor de tamanho 2^30 - 1 (~4 GB de ints).",
    },
    {
        "id": "ed-arv-q7",
        "category": "ed-arvores",
        "subtopic": "5.4 Percursos DFS",
        "level": "Básico",
        "title": "Resultado dos percursos Pré, Em e Pós-Ordem",
        "stem": "Considere a árvore binária com raiz A, filho esquerdo B (que tem filhos D e E) e filho direito C (que tem filho direito F). Qual é o percurso em Pós-Ordem dessa árvore?",
        "code": "",
        "options": [
            "A B D E C F",
            "D B E A C F",
            "D E B F C A",
            "D E B C F A",
            "F C A E D B",
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: Pós-Ordem visita Esquerda, Direita e Raiz -> (D E B) (F C) A.",
        "steps": [
            "Subárvore esquerda de A (enraizada em B): visita D, depois E, depois B -> D E B.",
            "Subárvore direita de A (enraizada em C): esquerda é NULL, visita F, depois C -> F C. Por fim, visita A.",
        ],
        "optionExplanations": [
            "Incorreta: A B D E C F é o percurso Pré-Ordem.",
            "Incorreta: D B E A C F é o percurso Em-Ordem.",
            "Correta: D E B F C A segue estritamente E - D - R em todos os nós.",
            "Incorreta: em C, o filho direito F deve ser visitado antes de C.",
            "Incorreta: inverte esquerda e direita.",
        ],
        "solutionCode": "// Pre: A B D E C F | Em: D B E A C F | Pos: D E B F C A",
    },
    {
        "id": "ed-arv-q8",
        "category": "ed-arvores",
        "subtopic": "5.4 Reconstrução de Árvore",
        "level": "Avançado",
        "title": "Reconstrução a partir de Pré-Ordem e Em-Ordem",
        "stem": "Uma árvore binária de chaves distintas possui Pré-Ordem = [10, 5, 2, 8, 15, 20] e Em-Ordem = [2, 5, 8, 10, 15, 20]. Qual é o percurso em Pós-Ordem dessa árvore?",
        "code": "",
        "options": [
            "2 8 5 20 15 10",
            "2 5 8 15 20 10",
            "20 15 8 2 5 10",
            "2 8 5 15 20 10",
            "8 2 5 20 15 10",
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: raiz 10; esq=[2,5,8] (raiz 5, filhos 2 e 8); dir=[15,20] (raiz 15, dir 20) -> Pós = 2 8 5 20 15 10.",
        "steps": [
            "O primeiro da Pré-Ordem é a raiz global (10). Em-Ordem divide em esquerda={2,5,8} e direita={15,20}.",
            "Na esquerda, Pré-Ordem mostra 5 como sub-raiz (filhos 2 e 8 -> Pós: 2 8 5). Na direita, 15 é sub-raiz com 20 à direita (-> Pós: 20 15). Juntando com 10: 2 8 5 20 15 10.",
        ],
        "optionExplanations": [
            "Correta: reconstrução exata gera 2 8 5 20 15 10.",
            "Incorreta: 5 vem após seus dois filhos 2 e 8 na Pós-Ordem.",
            "Incorreta: troca esquerda com direita.",
            "Incorreta: 20 é filho de 15, logo 20 deve aparecer antes de 15.",
            "Incorreta: 2 é filho esquerdo de 5 e deve vir antes de 8.",
        ],
        "solutionCode": "// Raiz 10 -> esq: 5(2, 8) | dir: 15(-, 20)",
    },
    {
        "id": "ed-arv-q9",
        "category": "ed-arvores",
        "subtopic": "5.5 Percurso em Largura",
        "level": "Básico",
        "title": "Estrutura auxiliar do BFS e do DFS iterativo",
        "stem": "Para percorrer uma árvore binária em largura (nível por nível) e para implementar o percurso Pré-Ordem de forma iterativa, quais estruturas auxiliares devem ser usadas respectivamente?",
        "code": "",
        "options": [
            "Pilha e Fila",
            "Fila e Pilha",
            "Heap e Tabela Hash",
            "Vetor ordenado e Fila",
            "Duas Filas simultâneas",
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: BFS usa Fila (FIFO) para processar nível por nível; DFS iterativo usa Pilha (LIFO).",
        "steps": [
            "A Fila (FIFO) garante que todos os nós do nível k sejam visitados antes de qualquer nó do nível k + 1.",
            "A Pilha (LIFO) simula a pilha de chamadas da recursão no percurso em profundidade.",
        ],
        "optionExplanations": [
            "Incorreta: os papéis de Pilha e Fila estão invertidos.",
            "Correta: BFS -> Fila (FIFO); DFS iterativo -> Pilha (LIFO).",
            "Incorreta: Heap e Hash não geram percurso por nível nem em profundidade.",
            "Incorreta: vetor ordenado não conduz busca em largura em árvore arbitrária.",
            "Incorreta: uma única Fila basta para BFS e DFS iterativo requer Pilha.",
        ],
        "solutionCode": "// BFS: enqueue(raiz); while(!vazia) { u = dequeue(); ... }",
    },
    {
        "id": "ed-arv-q10",
        "category": "ed-arvores",
        "subtopic": "5.5 Pré-Ordem Iterativo",
        "level": "Intermediário",
        "title": "Ordem de empilhamento na Pré-Ordem iterativa",
        "stem": "Ao implementar percurso Pré-Ordem (R-E-D) iterativo com uma pilha explícita, após desempilhar e imprimir o nó atual, em que ordem seus filhos não nulos devem ser empilhados?",
        "code": "",
        "options": [
            "Primeiro o esquerdo, depois o direito.",
            "Apenas o esquerdo; o direito é visitado por ponteiro auxiliar.",
            "Em qualquer ordem, pois a pilha ordena automaticamente.",
            "Primeiro o direito, depois o esquerdo.",
            "Não se empilham os filhos na Pré-Ordem.",
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: empilha-se primeiro atual->dir e depois atual->esq para que o esquerdo fique no topo e saia primeiro.",
        "steps": [
            "A pilha segue disciplina LIFO (último a entrar é o primeiro a sair).",
            "Empilhando dir antes de esq, esq fica no topo e será desempilhado na próxima iteração.",
        ],
        "optionExplanations": [
            "Incorreta: empilhar esq antes de dir faz a subárvore direita ser processada antes (R-D-E).",
            "Incorreta: sem empilhar dir, toda a subárvore direita seria perdida.",
            "Incorreta: pilhas não ordenam valores; apenas invertem a ordem de inserção.",
            "Correta: empilhar dir primeiro deixa esq no topo da pilha (R-E-D).",
            "Incorreta: os filhos precisam ser empilhados para continuar a travessia.",
        ],
        "solutionCode": "if (u->dir) push(u->dir); if (u->esq) push(u->esq);",
    },
    {
        "id": "ed-arv-q11",
        "category": "ed-arvores",
        "subtopic": "5.6 Propriedade da ABB",
        "level": "Básico",
        "title": "Sequência resultante do percurso Em-Ordem em ABB",
        "stem": "Se inserirmos as chaves 50, 20, 80, 10, 35, 65 e 90 em uma ABB inicialmente vazia (com chaves distintas), qual percurso produzirá obrigatoriamente a sequência 10 20 35 50 65 80 90?",
        "code": "",
        "options": [
            "Pré-Ordem",
            "Em-Ordem",
            "Pós-Ordem",
            "Largura (BFS)",
            "Pré-Ordem invertido",
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: o percurso Em-Ordem (E-R-D) em qualquer ABB imprime todas as chaves em ordem crescente.",
        "steps": [
            "Pela propriedade da ABB, toda subárvore esquerda tem chaves menores que a raiz e toda direita tem chaves maiores.",
            "Visitar esquerda, raiz e direita (Em-Ordem) garante saída crescente.",
        ],
        "optionExplanations": [
            "Incorreta: Pré-Ordem iniciaria na raiz 50.",
            "Correta: Em-Ordem sempre ordena as chaves de uma ABB.",
            "Incorreta: Pós-Ordem terminaria na raiz 50.",
            "Incorreta: Largura imprimiria nível a nível: 50 20 80 10 35 65 90.",
            "Incorreta: Pré-Ordem invertido também inicia pela raiz.",
        ],
        "solutionCode": "// Em-Ordem(ABB) -> 10 20 35 50 65 80 90",
    },
    {
        "id": "ed-arv-q12",
        "category": "ed-arvores",
        "subtopic": "5.6 Validação de ABB",
        "level": "Intermediário",
        "title": "Falha da checagem local na validação de ABB",
        "stem": "Analise o código C abaixo para testar se uma árvore é ABB válida. Qual árvore faz a função retornar 1 incorretamente?",
        "code": """int eh_abb_ingenuo(const No *r) {
    if (r == NULL) return 1;
    if (r->esq && r->esq->chave >= r->chave) return 0;
    if (r->dir && r->dir->chave <= r->chave) return 0;
    return eh_abb_ingenuo(r->esq) && eh_abb_ingenuo(r->dir);
}""",
        "options": [
            "Raiz 10, esq 15, dir 20",
            "Raiz 20, esq 10 (com esq 5), dir 30",
            "Raiz 10, esq NULL, dir 5",
            "Raiz 50, esq 30, dir 50",
            "Raiz 20, esq 10 (com dir 25), dir 30",
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: 25 > 10 passa na checagem local de 10, mas viola a raiz 20 por estar à esquerda dela.",
        "steps": [
            "A função compara cada nó apenas com seus filhos imediatos, ignorando os limites dos ancestrais.",
            "Em 20 -> esq=10 -> dir=25, tem-se 10 < 20 e 25 > 10, mas 25 > 20 na subárvore esquerda da raiz.",
        ],
        "optionExplanations": [
            "Incorreta: 15 >= 10 é detectado na raiz e retorna 0.",
            "Incorreta: 5 < 10 < 20 < 30 é realmente uma ABB válida.",
            "Incorreta: 5 <= 10 é detectado imediatamente na raiz.",
            "Incorreta: 50 <= 50 é barrado pelo teste r->dir->chave <= r->chave.",
            "Correta: 25 respeita seu pai 10, enganando a função ingênua.",
        ],
        "solutionCode": "// Correto: passar limites (min, max) na recursao.",
    },
    {
        "id": "ed-arv-q13",
        "category": "ed-arvores",
        "subtopic": "5.7 Busca, Mínimo e Sucessor",
        "level": "Intermediário",
        "title": "Sucessor em-ordem sem filho direito",
        "stem": "Em uma ABB construída pela inserção sucessiva de [40, 20, 60, 10, 30, 25, 35], qual é o sucessor em-ordem do nó 35 e qual é o sucessor do nó 20?",
        "code": "",
        "options": [
            "30 e 25",
            "40 e 25",
            "40 e 30",
            "60 e 30",
            "35 não tem sucessor; de 20 é 25",
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Em-Ordem = [10, 20, 25, 30, 35, 40, 60] -> sucessor de 35 é 40 e de 20 é 25.",
        "steps": [
            "O nó 35 não possui filho direito; subindo até o ancestral em que houve desvio à esquerda, encontra-se a raiz 40.",
            "O nó 20 possui filho direito 30, cujo mínimo (30 -> esq = 25) é 25.",
        ],
        "optionExplanations": [
            "Incorreta: 30 é predecessor de 35, não sucessor.",
            "Correta: sucessor(35) = 40 e sucessor(20) = minimo(30) = 25.",
            "Incorreta: o mínimo da subárvore direita de 20 é 25, não 30.",
            "Incorreta: 60 é maior que 40.",
            "Incorreta: apenas o máximo global (60) não tem sucessor.",
        ],
        "solutionCode": "// Em-Ordem: 10 20 25 30 35 40 60",
    },
    {
        "id": "ed-arv-q14",
        "category": "ed-arvores",
        "subtopic": "5.8 Inserção em ABB",
        "level": "Básico",
        "title": "Erro de passagem por valor na inserção",
        "stem": "Um estudante escreveu `void ins(No *r, int k)` em C onde, quando `r == NULL`, executa `r = criar_no(k);`. Após chamar `No *raiz = NULL; ins(raiz, 10);`, qual será o valor de `raiz` no `main`?",
        "code": "",
        "options": [
            "Continuará valendo NULL, pois o ponteiro r foi passado por valor (além de gerar memory leak).",
            "Apontará para o novo nó com chave 10.",
            "Causará erro de compilação por usar malloc dentro de função void.",
            "Apontará para o último nó da pilha.",
            "Será automaticamente inicializado com 0x10.",
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: alterar a cópia local r não altera raiz no main; exige retorno No* ou parâmetro No**.",
        "steps": [
            "Em C, todos os argumentos são passados por valor; r é uma variável local contendo uma cópia de NULL.",
            "Ao sair de ins(), o bloco alocado fica perdido sem referência (memory leak) e raiz permanece NULL.",
        ],
        "optionExplanations": [
            "Correta: para modificar o ponteiro do chamador, use No *ins(No *r, int k) ou void ins(No **r, int k).",
            "Incorreta: raiz no main nunca recebeu o endereço alocado.",
            "Incorreta: malloc em função void compila normalmente.",
            "Incorreta: variáveis não apontam magicamente para a pilha.",
            "Incorreta: NULL permanece NULL.",
        ],
        "solutionCode": "No *ins(No *r, int k) { if (!r) return criar_no(k); ... return r; }",
    },
    {
        "id": "ed-arv-q15",
        "category": "ed-arvores",
        "subtopic": "5.8 Inserção em ABB",
        "level": "Básico",
        "title": "Posição de inserção de uma nova chave",
        "stem": "Ao inserir uma chave inédita k em uma ABB não balanceada, onde o novo nó será sempre conectado?",
        "code": "",
        "options": [
            "Sempre como nova raiz da árvore.",
            "Sempre substituindo o sucessor em-ordem.",
            "Sempre no nível imediatamente abaixo da raiz.",
            "Sempre como nova folha na posição NULL onde a busca falhou.",
            "Sempre à esquerda de uma folha existente, nunca à direita.",
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: toda inserção padrão em ABB adiciona o novo elemento como folha.",
        "steps": [
            "A inserção simula a busca até encontrar um ponteiro NULL.",
            "Nesse ponto cria-se a nova folha com esq = NULL e dir = NULL.",
        ],
        "optionExplanations": [
            "Incorreta: apenas quando a árvore está vazia (ou em variantes como Treap/Splay).",
            "Incorreta: substituição por sucessor ocorre na remoção (Caso 3).",
            "Incorreta: depende do caminho da busca.",
            "Correta: toda inserção em ABB convencional cria uma folha.",
            "Incorreta: se k > chave da folha encontrada, conecta-se em folha->dir.",
        ],
        "solutionCode": "// Novo no entra exatamente no ponteiro NULL alcancado pela busca.",
    },
    {
        "id": "ed-arv-q16",
        "category": "ed-arvores",
        "subtopic": "5.9 Remoção em ABB",
        "level": "Intermediário",
        "title": "Os 3 casos de remoção em ABB",
        "stem": "Ao remover um nó z que possui DOIS filhos em uma ABB, por qual(is) nó(s) podemos substituir a chave de z para manter a propriedade de busca?",
        "code": "",
        "options": [
            "Pelo pai imediato de z ou pela raiz da árvore.",
            "Pelo menor nó da subárvore esquerda ou pelo maior nó da subárvore direita.",
            "Apenas por z->esq, promovendo toda a subárvore esquerda.",
            "Por qualquer folha da árvore escolhida aleatoriamente.",
            "Pelo maior nó da subárvore esquerda (predecessor) ou pelo menor nó da subárvore direita (sucessor).",
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: o predecessor (maximo(z->esq)) e o sucessor (minimo(z->dir)) são os vizinhos imediatos na ordem crescente.",
        "steps": [
            "Qualquer outra chave deixaria elementos da subárvore esquerda maiores que o substituto ou da direita menores que ele.",
            "Além disso, tanto o máximo à esquerda quanto o mínimo à direita possuem no máximo 1 filho, facilitando a remoção física.",
        ],
        "optionExplanations": [
            "Incorreta: o pai não substitui z sem quebrar a árvore inteira.",
            "Incorreta: esses são os extremos opostos (menor global da subárvore esquerda e maior da direita), o que violaria a ordem.",
            "Incorreta: z->esq pode ter um filho direito maior que ele.",
            "Incorreta: uma folha aleatória violaria a propriedade da ABB.",
            "Correta: predecessor em-ordem ou sucessor em-ordem preservam estritamente a invariante da ABB.",
        ],
        "solutionCode": "No *suc = minimo(r->dir); r->chave = suc->chave; r->dir = remover(r->dir, suc->chave);",
    },
    {
        "id": "ed-arv-q17",
        "category": "ed-arvores",
        "subtopic": "5.9 Remoção em ABB",
        "level": "Intermediário",
        "title": "Quantidade de filhos do sucessor em-ordem",
        "stem": "No Caso 3 de remoção (nó z com dois filhos), por que a remoção subsequente do sucessor `s = minimo(z->dir)` nunca recai novamente no Caso 3?",
        "code": "",
        "options": [
            "Porque o sucessor é sempre uma folha sem nenhum filho.",
            "Porque o sucessor sempre aponta para a raiz.",
            "Porque a remoção apaga toda a subárvore direita de s.",
            "Porque o Caso 3 só ocorre na raiz global.",
            "Porque o sucessor é o mínimo de z->dir, logo seu ponteiro esq é obrigatoriamente NULL (tem 0 ou 1 filho).",
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: se s tivesse filho esquerdo, esse filho seria menor que s, contradizendo que s é o mínimo.",
        "steps": [
            "s é obtido caminhando sempre para a esquerda dentro de z->dir até encontrar s->esq == NULL.",
            "Logo s pode ter apenas filho direito (Caso 2) ou nenhum filho (Caso 1), nunca dois filhos.",
        ],
        "optionExplanations": [
            "Incorreta: s pode ter um filho direito (Caso 2), não precisa ser folha.",
            "Incorreta: s não aponta para a raiz.",
            "Incorreta: a subárvore direita de s é religada ao pai de s.",
            "Incorreta: Caso 3 pode ocorrer em qualquer nó interno com dois filhos.",
            "Correta: s->esq == NULL é garantido por construção, restringindo s a 0 ou 1 filho.",
        ],
        "solutionCode": "// s = minimo(r->dir) garante s->esq == NULL (no maximo 1 filho: s->dir).",
    },
    {
        "id": "ed-arv-q18",
        "category": "ed-arvores",
        "subtopic": "5.10 Degeneração da ABB",
        "level": "Básico",
        "title": "Pior caso da altura e complexidade em ABB",
        "stem": "Qual sequência de inserções em uma ABB vazia produz a pior altura possível h = n - 1 e degrada a busca para O(n)?",
        "code": "",
        "options": [
            "10, 20, 30, 40, 50, 60, 70",
            "50, 25, 75, 12, 37, 62, 87",
            "40, 20, 60, 10, 30, 50, 70",
            "50, 40, 60, 30, 70, 20, 80",
            "35, 15, 55, 5, 25, 45, 65",
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: chaves já ordenadas (10..70) produzem uma cadeia linear à direita de altura 6.",
        "steps": [
            "Cada nova chave é maior que todas as anteriores, descendo sempre por r->dir.",
            "Com 7 nós e nenhum filho esquerdo, a árvore vira lista encadeada com altura h = 6 = n - 1.",
        ],
        "optionExplanations": [
            "Correta: entrada ordenada crescente (ou decrescente) degenera a ABB para O(n).",
            "Incorreta: essa sequência gera uma árvore perfeitamente balanceada de altura 2.",
            "Incorreta: também gera uma árvore cheia de altura 2.",
            "Incorreta: alterna esquerda e direita a partir de 50, com altura 3.",
            "Incorreta: também gera árvore cheia de altura 2.",
        ],
        "solutionCode": "// Insercao ordenada -> h = n - 1 -> busca O(n).",
    },
    {
        "id": "ed-arv-q19",
        "category": "ed-arvores",
        "subtopic": "5.10 Altura Média da ABB",
        "level": "Avançado",
        "title": "Altura esperada sob inserções aleatórias",
        "stem": "Segundo a análise probabilística clássica (Cormen Cap. 12.4), qual é a altura esperada de uma ABB construída inserindo n chaves distintas em ordem aleatória equiprovável (sem rebalanceamento)?",
        "code": "",
        "options": [
            "Θ(1)",
            "Θ(log log n)",
            "Θ(log n)",
            "Θ(sqrt(n))",
            "Θ(n)",
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: uma ABB construída aleatoriamente tem altura esperada Θ(log n) (~2,99 log2 n).",
        "steps": [
            "Embora o pior caso (entrada ordenada) seja Θ(n), permutações aleatórias tendem a dividir os subproblemas de forma razoavelmente equilibrada.",
            "O resultado clássico prova que a altura esperada é O(log n).",
        ],
        "optionExplanations": [
            "Incorreta: não é possível manter altura constante em árvore binária.",
            "Incorreta: o grau 2 impõe limite inferior log2(n) para a altura.",
            "Correta: altura média Θ(log n) em inserções aleatórias.",
            "Incorreta: sqrt(n) é mais alto que o caso médio real.",
            "Incorreta: Θ(n) é o pior caso determinístico, não a média aleatória.",
        ],
        "solutionCode": "// Caso medio aleatorio: h = Theta(log n); pior caso sem balanceamento: h = Theta(n).",
    },
    {
        "id": "ed-arv-q20",
        "category": "ed-arvores",
        "subtopic": "5.11 AVL e Fator de Balanceamento",
        "level": "Básico",
        "title": "Condição invariante da Árvore AVL",
        "stem": "Usando FB(x) = altura(x->esq) - altura(x->dir), quais valores de FB são permitidos para todo nó de uma Árvore AVL válida?",
        "code": "",
        "options": [
            "Apenas 0",
            "-2, -1, 0, +1 ou +2",
            "Qualquer inteiro não negativo",
            "-1, 0 ou +1",
            "Apenas -1 e +1 nas folhas",
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: uma AVL exige |FB(x)| <= 1 (ou seja, -1, 0 ou +1) em todos os nós.",
        "steps": [
            "Quando |FB(x)| atinge 2 após uma inserção ou remoção, a árvore deixou de ser AVL naquele instante.",
            "Imediatamente executam-se rotações para devolver o nó ao intervalo {-1, 0, +1}.",
        ],
        "optionExplanations": [
            "Incorreta: exigir FB = 0 em todo nó permitiria apenas árvores cheias com 2^k - 1 nós.",
            "Incorreta: +2 e -2 representam estados desbalanceados que disparam rotações.",
            "Incorreta: subárvores direitas podem ser 1 nível mais altas que as esquerdas (FB = -1).",
            "Correta: |FB(x)| <= 1 garante altura O(log n).",
            "Incorreta: folhas sempre têm FB = 0 (pois ambos os filhos são NULL de altura -1).",
        ],
        "solutionCode": "int fb = alt(n->esq) - alt(n->dir); /* valido se fb >= -1 && fb <= 1 */",
    },
    {
        "id": "ed-arv-q21",
        "category": "ed-arvores",
        "subtopic": "5.11 Rotações Simples AVL",
        "level": "Intermediário",
        "title": "Identificando a rotação LL (Simples à Direita)",
        "stem": "Em uma AVL inicialmente vazia, inserimos na ordem as chaves 50, 30 e 10. Qual rotação é disparada ao inserir 10 e qual passa a ser a raiz da árvore?",
        "code": "",
        "options": [
            "Rotação simples à esquerda; raiz = 30",
            "Rotação simples à direita (LL); raiz = 30",
            "Rotação dupla esquerda-direita (LR); raiz = 30",
            "Rotação simples à direita (LL); raiz = 10",
            "Nenhuma rotação é necessária.",
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: 50 -> esq=30 -> esq=10 configura caso LL em 50 (FB=+2); rotação simples à direita promove 30 à raiz.",
        "steps": [
            "Após inserir 10, FB(10)=0, FB(30)=+1 e FB(50)=+2.",
            "Como o desequilíbrio veio de esq->esq (caso LL), aplica-se rotacao_direita(50), resultando em raiz 30 (esq=10, dir=50).",
        ],
        "optionExplanations": [
            "Incorreta: rotação à esquerda corresponde ao caso RR (ex.: 10, 30, 50).",
            "Correta: caso LL -> rotação simples à direita -> raiz 30.",
            "Incorreta: LR ocorreria em 50, 10, 30.",
            "Incorreta: 10 permanece como filho esquerdo de 30.",
            "Incorreta: FB(50) = +2 viola a condição AVL.",
        ],
        "solutionCode": "// 50, 30, 10 -> LL -> rot_dir(50) -> 30(10, 50)",
    },
    {
        "id": "ed-arv-q22",
        "category": "ed-arvores",
        "subtopic": "5.12 Rotações Duplas AVL",
        "level": "Intermediário",
        "title": "Sequência de rotações no caso RL (Direita-Esquerda)",
        "stem": "Em uma AVL vazia inserimos as chaves 10, 40 e 25. Qual desequilíbrio ocorre em 10 ao inserir 25 e quais rotações restauram a AVL?",
        "code": "",
        "options": [
            "Caso RR; apenas uma rotação simples à esquerda em 10.",
            "Caso LR; rotação à esquerda em 40 e depois à direita em 10.",
            "Caso RL; rotação à direita em 40 seguida de rotação à esquerda em 10, tornando 25 a raiz.",
            "Caso RL; rotação à esquerda em 40 seguida de rotação à direita em 10.",
            "Caso LL; apenas uma rotação simples à direita em 40.",
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: 25 foi inserido à esquerda de 40 (filho direito de 10) -> caso RL: rot_dir(40) depois rot_esq(10), raiz = 25.",
        "steps": [
            "10 (FB = -2) tem filho direito 40 (FB = +1): sinais opostos caracterizam joelho RL.",
            "rot_dir(40) transforma 10->40->25 em 10->25->40 (RR), e rot_esq(10) promove 25 à raiz com filhos 10 e 40.",
        ],
        "optionExplanations": [
            "Incorreta: uma única rotação à esquerda deixaria 40 na raiz e 10 com filho direito 25 (ainda FB=-2).",
            "Incorreta: o joelho começa à direita de 10 (R) e depois vai à esquerda de 40 (L), logo é RL.",
            "Correta: RL = rot_dir no filho direito (40) + rot_esq no pivô (10).",
            "Incorreta: a ordem das rotações está invertida.",
            "Incorreta: 10 está desequilibrado para a direita (FB=-2), não LL.",
        ],
        "solutionCode": "r->dir = rot_dir(r->dir); return rot_esq(r);",
    },
    {
        "id": "ed-arv-q23",
        "category": "ed-arvores",
        "subtopic": "5.12 AVL Inserção vs Remoção",
        "level": "Avançado",
        "title": "Número de rotações na inserção vs. remoção em AVL",
        "stem": "Qual afirmação compara CORRETAMENTE o custo de rebalanceamento entre inserção e remoção em uma Árvore AVL com n nós?",
        "code": "",
        "options": [
            "A inserção pode exigir até O(log n) rotações, enquanto a remoção exige sempre no máximo 1 rotação.",
            "Tanto inserção quanto remoção podem exigir O(n) rotações.",
            "Nenhuma operação em AVL usa rotações duplas após a remoção.",
            "A inserção em AVL roda em O(n) no pior caso.",
            "Na inserção, no máximo 1 rotação (simples ou dupla) restaura toda a árvore; na remoção, o ajuste pode propagar exigindo O(log n) rotações até a raiz.",
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: na inserção AVL a altura original da subárvore rotacionada é restaurada de imediato; na remoção, a redução de altura pode propagar até a raiz.",
        "steps": [
            "Ao inserir, a rotação no primeiro nó com |FB|=2 reduz a altura da subárvore de volta ao valor anterior à inserção, cessando qualquer propagação.",
            "Ao remover, a rotação pode diminuir a altura da subárvore em 1, desequilibrando o ancestral acima e repetindo até O(log n) vezes.",
        ],
        "optionExplanations": [
            "Incorreta: os comportamentos de inserção e remoção estão invertidos.",
            "Incorreta: a altura da AVL é O(log n), nunca exige O(n) rotações.",
            "Incorreta: remoções também podem disparar casos LR e RL (rotações duplas).",
            "Incorreta: a inserção completa em AVL é O(log n).",
            "Correta: propriedade clássica de AVL (Drozdek 6.7 / Ziviani 5.3.2.2).",
        ],
        "solutionCode": "// Insercao AVL: <= 1 rotacao (simples ou dupla); Remocao AVL: O(log n) rotacoes.",
    },
    {
        "id": "ed-arv-q24",
        "category": "ed-arvores",
        "subtopic": "5.13 Rubro-Negra",
        "level": "Intermediário",
        "title": "Propriedades da Árvore Rubro-Negra",
        "stem": "Qual alternativa descreve uma regra OBRIGATÓRIA das Árvores Rubro-Negras (Red-Black Trees)?",
        "code": "",
        "options": [
            "Nenhum nó vermelho pode ter um filho vermelho, e todo caminho de um nó às folhas NIL contém o mesmo número de nós pretos.",
            "Todo nó preto deve ter dois filhos vermelhos.",
            "A raiz deve ser sempre vermelha para facilitar rotações.",
            "A diferença entre as alturas das subárvores de qualquer nó é no máximo 1.",
            "As chaves dentro de cada nó são armazenadas em vetores de ordem t.",
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: proibição de dois vermelhos consecutivos e igualdade da altura preta garantem h <= 2 log2(n+1).",
        "steps": [
            "Não pode haver ligação vermelho-vermelho (regra 4) e todos os caminhos descendentes têm a mesma altura preta (regra 5).",
            "Disso decorre que o caminho mais longo é no máximo o dobro do mais curto, mantendo O(log n).",
        ],
        "optionExplanations": [
            "Correta: resume as duas invariantes estruturais centrais da Rubro-Negra.",
            "Incorreta: nós pretos podem ter filhos pretos ou NIL.",
            "Incorreta: a raiz é obrigatoriamente preta.",
            "Incorreta: diferença máxima de altura 1 é a definição estrita de AVL, não de Rubro-Negra.",
            "Incorreta: vetores multi-chaves pertencem às Árvores B.",
        ],
        "solutionCode": "// Raiz preta | sem vermelho-vermelho | altura preta uniforme -> h <= 2*log2(n+1).",
    },
    {
        "id": "ed-arv-q25",
        "category": "ed-arvores",
        "subtopic": "5.13 Árvores B (Bancos de Dados)",
        "level": "Básico",
        "title": "Motivação das Árvores B em SGBDs",
        "stem": "Por que Sistemas Gerenciadores de Banco de Dados (SGBDs) utilizam Árvores B / B+ para indexar arquivos grandes em disco em vez de Árvores AVL?",
        "code": "",
        "options": [
            "Porque Árvores B usam menos bytes por chave na memória RAM.",
            "Porque Árvores AVL não permitem buscas por igualdade.",
            "Porque Árvores B não precisam de ordenação interna nas chaves.",
            "Porque cada nó da Árvore B agrupa centenas de chaves em um único bloco/página de disco, reduzindo drasticamente a altura da árvore e o número de leituras de disco (I/O).",
            "Porque em disco não é possível armazenar valores negativos.",
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: alto fator de ramificação (muitas chaves por página de disco) mantém altura 3 ou 4 mesmo para bilhões de registros.",
        "steps": [
            "Um acesso a disco/SSD é ordens de grandeza mais lento que operações em RAM.",
            "Agrupando ~1000 chaves por nó, uma Árvore B com 1 bilhão de chaves tem altura ~3, exigindo pouquíssimos I/Os.",
        ],
        "optionExplanations": [
            "Incorreta: páginas B mantêm espaço reservado (fator de ocupação mínimo ~50%).",
            "Incorreta: AVL faz busca por igualdade em O(log2 n), porém com ~30 níveis para 1 bilhão de registros.",
            "Incorreta: cada página B mantém suas chaves ordenadas.",
            "Correta: o objetivo central da Árvore B é minimizar acessos a blocos de disco.",
            "Incorreta: não há restrição de sinal.",
        ],
        "solutionCode": "// Pagina B de ordem t: entre t-1 e 2t-1 chaves; altura = O(log_t n).",
    },
    {
        "id": "ed-arv-q26",
        "category": "ed-arvores",
        "subtopic": "5.14 Heap Binário",
        "level": "Básico",
        "title": "Reconhecendo um Max-Heap válido em vetor",
        "stem": "Qual dos vetores abaixo (indexados a partir de 0) representa um Max-Heap binário VÁLIDO?",
        "code": "",
        "options": [
            "[90, 80, 70, 85, 60, 50]",
            "[90, 50, 80, 40, 30, 75, 60]",
            "[80, 90, 70, 40, 30, 20]",
            "[90, 70, 80, 75, 60, 50]",
            "[100, 60, 80, 50, 65, 70]",
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: todo pai h[i] é >= filhos h[2i+1] e h[2i+2] -> 90>=(50,80), 50>=(40,30), 80>=(75,60).",
        "steps": [
            "Verifique pai >= filhos para i = 0, 1, 2.",
            "Em [90, 50, 80, 40, 30, 75, 60]: h[0]=90 >= 50,80; h[1]=50 >= 40,30; h[2]=80 >= 75,60. Todos válidos!",
        ],
        "optionExplanations": [
            "Incorreta: h[1]=80 < h[3]=85 viola Max-Heap.",
            "Correta: todas as relações pai >= filho são satisfeitas.",
            "Incorreta: h[0]=80 < h[1]=90 viola na raiz.",
            "Incorreta: h[1]=70 < h[3]=75 viola Max-Heap.",
            "Incorreta: h[1]=60 < h[4]=65 viola Max-Heap.",
        ],
        "solutionCode": "// Max-Heap: h[i] >= h[2*i+1] e h[i] >= h[2*i+2]",
    },
    {
        "id": "ed-arv-q27",
        "category": "ed-arvores",
        "subtopic": "5.14 Busca em Heap",
        "level": "Intermediário",
        "title": "Complexidade de buscar o mínimo em um Max-Heap",
        "stem": "Em um Max-Heap com n elementos armazenado em vetor, qual é a complexidade assintótica de pior caso para encontrar o MENOR elemento e onde ele pode estar localizado?",
        "code": "",
        "options": [
            "O(1), sempre em h[n - 1].",
            "O(log n), percorrendo sempre os filhos direitos.",
            "O(1), sempre em h[1].",
            "O(n log n), pois exige ordenar o vetor antes.",
            "O(n), pois o mínimo pode estar em qualquer uma das ceil(n / 2) folhas.",
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: o menor elemento de um Max-Heap está em uma das ~n/2 folhas, exigindo varredura O(n).",
        "steps": [
            "Um Max-Heap não ordena folhas entre si nem distingue esquerda de direita.",
            "Como existem floor(n/2) até n-1 folhas (cerca de n/2 posições), localizar o mínimo exige inspecionar todas elas: O(n).",
        ],
        "optionExplanations": [
            "Incorreta: h[n-1] não precisa ser o menor (pode ser maior que h[n-2] ou outras folhas).",
            "Incorreta: Heap não é ABB; descer à direita não guia até o mínimo.",
            "Incorreta: h[1] é um dos maiores elementos, não o menor.",
            "Incorreta: uma única passagem linear pelas folhas basta (O(n)).",
            "Correta: varrer as folhas de índice n/2 até n-1 leva tempo Θ(n).",
        ],
        "solutionCode": "// Minimo de Max-Heap esta entre h[n/2 .. n-1] -> O(n).",
    },
    {
        "id": "ed-arv-q28",
        "category": "ed-arvores",
        "subtopic": "5.15 Build-Heap e Fila de Prioridade",
        "level": "Intermediário",
        "title": "Complexidade exata de Build-Heap e Fila de Prioridade",
        "stem": "Qual é a complexidade assintótica justa para construir um Max-Heap a partir de um vetor desordenado usando `build_max_heap` (bottom-up) e para extrair o elemento máximo com `extrair_max`, respectivamente?",
        "code": "",
        "options": [
            "O(n) e O(log n)",
            "O(n log n) e O(1)",
            "O(n) e O(1)",
            "O(log n) e O(log n)",
            "O(n^2) e O(log n)",
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: build_max_heap executa em tempo linear Θ(n) e extrair_max executa em O(log n) devido ao max_heapify na raiz.",
        "steps": [
            "A soma ponderada das alturas em build_max_heap converge para uma série geométrica limitada por 2n -> Θ(n).",
            "Já extrair_max substitui a raiz pelo último elemento e o faz afundar até no máximo a altura h = floor(log2 n) -> O(log n).",
        ],
        "optionExplanations": [
            "Correta: Θ(n) para construção bottom-up e O(log n) para extração.",
            "Incorreta: O(n log n) é o custo de construir com n inserções top-down, não com build_max_heap; e extrair exige heapify O(log n).",
            "Incorreta: apenas consultar o máximo sem remover é O(1); extrair exige O(log n).",
            "Incorreta: visitar todos os n elementos não pode custar O(log n).",
            "Incorreta: nenhum passo do heap é quadrático.",
        ],
        "solutionCode": "// build_max_heap: O(n) | inserir: O(log n) | consultar max: O(1) | extrair_max: O(log n)",
    },
    {
        "id": "ed-arv-q29",
        "category": "ed-arvores",
        "subtopic": "5.15 Execução de Build-Max-Heap",
        "level": "Avançado",
        "title": "Resultado do Build-Max-Heap passo a passo",
        "stem": "Aplicando o algoritmo `build_max_heap` (indexado em 0, começando de i = (n/2) - 1 até 0) sobre o vetor `[4, 1, 3, 2, 16, 9, 10]`, qual será o vetor resultante?",
        "code": "",
        "options": [
            "[16, 10, 9, 4, 3, 2, 1]",
            "[16, 9, 10, 2, 1, 4, 3]",
            "[10, 16, 9, 2, 1, 3, 4]",
            "[16, 4, 10, 2, 1, 9, 3]",
            "[16, 4, 9, 2, 1, 10, 3]",
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: i=2 troca 3<->10; i=1 troca 1<->16; i=0 troca 4<->16 e encerra em [16, 4, 10, 2, 1, 9, 3].",
        "steps": [
            "n = 7 -> começa em i = 2 (val 3, filhos 9 e 10): troca 3 com 10 -> [4, 1, 10, 2, 16, 9, 3].",
            "i = 1 (val 1, filhos 2 e 16): troca 1 com 16 -> [4, 16, 10, 2, 1, 9, 3].",
            "i = 0 (val 4, filhos 16 e 10): troca 4 com 16 -> [16, 4, 10, 2, 1, 9, 3]; em i=1, 4 >= 2 e 4 >= 1, encerra!",
        ],
        "optionExplanations": [
            "Incorreta: esse é o vetor inteiramente ordenado decrescente, não a saída do build_max_heap.",
            "Incorreta: 9 nunca sobe para o índice 1.",
            "Incorreta: o máximo global (16) deve ficar em h[0].",
            "Correta: resultado exato das chamadas i=2, i=1 e i=0 de max_heapify.",
            "Incorreta: em i=2, o maior filho de 3 é 10 (não 9).",
        ],
        "solutionCode": "// [4,1,3,2,16,9,10] -> i=2:[4,1,10,2,16,9,3] -> i=1:[4,16,10,2,1,9,3] -> i=0:[16,4,10,2,1,9,3]",
    },
    {
        "id": "ed-arv-q30",
        "category": "ed-arvores",
        "subtopic": "5.16 Árvore de Expressões e Free",
        "level": "Básico",
        "title": "Ordem segura de liberação de memória",
        "stem": "Considere uma árvore de expressões para `(8 - 2) * (3 + 1)`. Qual percurso imprime a notação pós-fixa (RPN) para avaliação e também define a única ordem segura para liberar todos os nós com `free()`?",
        "code": "",
        "options": [
            "Pré-Ordem; imprime * - 8 2 + 3 1",
            "Em-Ordem; imprime 8 - 2 * 3 + 1",
            "Largura; imprime * - + 8 2 3 1",
            "Pós-Ordem; imprime 8 2 3 1 + - *",
            "Pós-Ordem; imprime 8 2 - 3 1 + *",
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: Pós-Ordem gera 8 2 - 3 1 + * e garante que ambos os filhos sejam liberados antes do nó pai.",
        "steps": [
            "Na árvore raiz='*', esq='-' (8, 2) e dir='+' (3, 1), a Pós-Ordem visita (8 2 -) depois (3 1 +) e por último '*'.",
            "Liberar os filhos antes do pai evita acessar r->esq/r->dir após free(r).",
        ],
        "optionExplanations": [
            "Incorreta: Pré-Ordem liberaria a raiz antes dos filhos (use-after-free).",
            "Incorreta: Em-Ordem liberaria r->esq, depois r, e tentaria acessar r->dir após free(r)!",
            "Incorreta: BFS também liberaria o pai antes dos filhos se não salvasse os ponteiros.",
            "Incorreta: a ordem dos operadores nessa RPN está errada.",
            "Correta: Pós-Ordem gera a RPN exata 8 2 - 3 1 + * e libera com segurança.",
        ],
        "solutionCode": "void liberar(No *r) { if (!r) return; liberar(r->esq); liberar(r->dir); free(r); }",
    },
]


CERTO_ERRADO = [
    {
        "id": "ed-arv-ce1",
        "category": "ed-arvores",
        "subtopic": "5.1 Terminologia",
        "statement": "Em qualquer árvore binária não vazia com n nós, a soma das quantidades de ponteiros NULL nos campos esq e dir de todos os nós é exatamente igual a n + 1.",
        "answer": True,
        "steps": [
            "Cada um dos n nós tem 2 campos ponteiros (total de 2n ponteiros na estrutura).",
            "Como existem exatamente n - 1 arestas (ponteiros não nulos apontando para filhos), sobram 2n - (n - 1) = n + 1 ponteiros NULL.",
        ],
        "keyPoint": "n nós -> 2n ponteiros totais -> (n - 1) arestas -> (n + 1) ponteiros NULL.",
    },
    {
        "id": "ed-arv-ce2",
        "category": "ed-arvores",
        "subtopic": "5.2 Árvore Cheia vs Completa",
        "statement": "Toda árvore binária completa é necessariamente cheia (perfeita), pois todos os seus nós internos possuem grau 2.",
        "answer": False,
        "steps": [
            "A recíproca é verdadeira (toda cheia é completa), mas nem toda árvore completa é cheia.",
            "Por exemplo, uma árvore completa com 4 nós possui o nível 2 parcialmente preenchido (apenas o filho esquerdo do nó 1), tendo um nó interno com apenas 1 filho.",
        ],
        "keyPoint": "Cheia => Completa, mas Completa não implica Cheia.",
    },
    {
        "id": "ed-arv-ce3",
        "category": "ed-arvores",
        "subtopic": "5.4 Reconstrução por Percursos",
        "statement": "Dados apenas os percursos Pré-Ordem e Pós-Ordem de uma árvore binária qualquer (com chaves distintas), é sempre possível reconstruir de maneira única a árvore original.",
        "answer": False,
        "steps": [
            "Quando um nó possui apenas 1 filho, Pré-Ordem e Pós-Ordem não distinguem se esse filho é esquerdo ou direito.",
            "Para garantir reconstrução única de uma árvore binária arbitrária, é necessário o percurso Em-Ordem combinado com Pré-Ordem ou com Pós-Ordem.",
        ],
        "keyPoint": "Pré + Pós NÃO basta; é indispensável incluir o percurso Em-Ordem.",
    },
    {
        "id": "ed-arv-ce4",
        "category": "ed-arvores",
        "subtopic": "5.6 Propriedade ABB",
        "statement": "Para verificar se uma árvore binária é uma ABB válida, basta percorrer todos os nós conferindo se r->esq->chave < r->chave e r->dir->chave > r->chave quando os filhos existem.",
        "answer": False,
        "steps": [
            "A verificação apenas local ignora a restrição imposta pelos ancestrais acima do pai imediato.",
            "Por exemplo, raiz=20 com esq=10 e esq->dir=25 passa no teste local, mas 25 > 20 na subárvore esquerda da raiz.",
        ],
        "keyPoint": "A propriedade da ABB é global; valide passando o intervalo (min, max) ou checando se o Em-Ordem é estritamente crescente.",
    },
    {
        "id": "ed-arv-ce5",
        "category": "ed-arvores",
        "subtopic": "5.9 Remoção em ABB",
        "statement": "Ao remover um nó com dois filhos de uma ABB substituindo-o pelo seu sucessor em-ordem, a posição física onde esse sucessor estava originalmente possui garantidamente zero ou um filho.",
        "answer": True,
        "steps": [
            "O sucessor em-ordem é o mínimo da subárvore direita do nó removido.",
            "Por ser o mínimo, ele nunca tem filho esquerdo (esq == NULL), podendo ter no máximo um filho direito.",
        ],
        "keyPoint": "O sucessor em-ordem tem esq == NULL (Caso 1 ou 2); simetricamente, o predecessor tem dir == NULL.",
    },
    {
        "id": "ed-arv-ce6",
        "category": "ed-arvores",
        "subtopic": "5.10 Complexidade da ABB",
        "statement": "A inserção sequencial das chaves 1, 2, 3, ..., n em uma ABB simples sem balanceamento resulta em altura h = n - 1 e degrada busca, inserção e remoção para O(n).",
        "answer": True,
        "steps": [
            "Cada nova chave é maior que todas as anteriores e é inserida sempre à direita da folha anterior.",
            "A árvore assume o formato linear de uma lista encadeada com n nós e altura n - 1.",
        ],
        "keyPoint": "Entradas já ordenadas geram o pior caso O(n) em ABBs não balanceadas.",
    },
    {
        "id": "ed-arv-ce7",
        "category": "ed-arvores",
        "subtopic": "5.11/5.12 Rotações AVL",
        "statement": "Em uma Árvore AVL, se uma inserção causa desequilíbrio LR (FB(z) = +2 e FB(z->esq) = -1), uma única rotação simples à direita em z restaura o balanceamento.",
        "answer": False,
        "steps": [
            "Uma rotação simples à direita em um joelho LR apenas espelha o desequilíbrio para o outro lado (RR).",
            "O caso LR exige rotação dupla: primeiro rotação simples à esquerda em z->esq e depois rotação simples à direita em z.",
        ],
        "keyPoint": "LL e RR usam rotação simples; LR e RL exigem rotação dupla.",
    },
    {
        "id": "ed-arv-ce8",
        "category": "ed-arvores",
        "subtopic": "5.13 Rubro-Negra e Árvore B",
        "statement": "Tanto a Árvore Rubro-Negra quanto a Árvore B são árvores estritamente binárias (grau máximo 2), diferindo apenas no armazenamento de cores nos nós.",
        "answer": False,
        "steps": [
            "A Árvore Rubro-Negra é binária (até 2 filhos por nó).",
            "Já a Árvore B é uma árvore de pesquisa multi-vias (grau maior que 2) onde cada nó/página armazena múltiplas chaves ordenadas para otimizar I/O em disco.",
        ],
        "keyPoint": "Rubro-Negra é binária (RAM); Árvore B é multi-vias (disco/SGBDs).",
    },
    {
        "id": "ed-arv-ce9",
        "category": "ed-arvores",
        "subtopic": "5.14/5.15 Heap Binário",
        "statement": "A função build_max_heap, que aplica max_heapify de baixo para cima a partir do índice (n/2) - 1 até 0 em um vetor de n elementos, executa em tempo Θ(n) no pior caso.",
        "answer": True,
        "steps": [
            "Metade dos nós são folhas (altura 0, custo 0) e apenas 1 nó tem altura floor(log2 n).",
            "Somando os custos por nível (Cormen 6.3), a série converge para O(n), sendo estritamente mais rápida que n inserções top-down O(n log n).",
        ],
        "keyPoint": "Build-Heap bottom-up custa Θ(n); heapify individual e extrair_max custam O(log n).",
    },
    {
        "id": "ed-arv-ce10",
        "category": "ed-arvores",
        "subtopic": "5.16 Liberação de Árvore",
        "statement": "Para liberar toda a memória alocada dinamicamente de uma árvore binária sem incorrer em use-after-free, deve-se percorrer a árvore em Pré-Ordem chamando free(raiz) antes das chamadas recursivas aos filhos.",
        "answer": False,
        "steps": [
            "Se free(raiz) for chamado antes, os campos raiz->esq e raiz->dir passam a residir em memória liberada.",
            "A liberação segura de árvores deve ser feita em Pós-Ordem (libera esq, libera dir, e por último free(raiz)).",
        ],
        "keyPoint": "Sempre libere árvores em Pós-Ordem (E - D - R).",
    },
]


CLASSICAL = [
    {
        "id": "ed-arv-cl1",
        "module": "ed-arvores",
        "source": "Clássico de Estrutura de Dados (Cormen Cap. 12 & Drozdek Cap. 6)",
        "title": "Construção, Remoção Completa (3 Casos) e Validação Global de uma ABB em C",
        "problem": (
            "Implemente em C um conjunto coeso de operações para uma Árvore Binária de Busca (ABB): "
            "(1) inserção recursiva, (2) remoção tratando os 3 casos clássicos via sucessor em-ordem, "
            "(3) verificação global de invariante de ABB usando limites (min, max) e (4) liberação segura em Pós-Ordem."
        ),
        "idea": (
            "Mantenha o retorno atualizado No* nas operações de inserção e remoção para religar corretamente os ponteiros dos pais. "
            "Na remoção com dois filhos, localize minimo(r->dir), copie sua chave para r e remova o nó original do sucessor dentro de r->dir "
            "(que cai obrigatoriamente no Caso 1 ou 2). Valide toda a estrutura passando long min_val e long max_val estreitados a cada descida."
        ),
        "code": """#include <stdio.h>
#include <stdlib.h>
#include <limits.h>

typedef struct No {
    int chave;
    struct No *esq;
    struct No *dir;
} No;

No *criar_no(int k);
No *inserir(No *r, int k);
No *minimo(No *r);
No *remover(No *r, int k);
int eh_abb(const No *r, long min_v, long max_v);
void em_ordem(const No *r);
void liberar(No *r);

No *criar_no(int k) {
    No *n = (No *) malloc(sizeof(No));
    if (n == NULL) return NULL;
    n->chave = k;
    n->esq = NULL;
    n->dir = NULL;
    return n;
}

No *inserir(No *r, int k) {
    if (r == NULL) return criar_no(k);
    if (k < r->chave) r->esq = inserir(r->esq, k);
    else if (k > r->chave) r->dir = inserir(r->dir, k);
    return r;
}

No *minimo(No *r) {
    while (r != NULL && r->esq != NULL) r = r->esq;
    return r;
}

No *remover(No *r, int k) {
    if (r == NULL) return NULL;
    if (k < r->chave) {
        r->esq = remover(r->esq, k);
    } else if (k > r->chave) {
        r->dir = remover(r->dir, k);
    } else {
        if (r->esq == NULL) {
            No *tmp = r->dir;
            free(r);
            return tmp;
        } else if (r->dir == NULL) {
            No *tmp = r->esq;
            free(r);
            return tmp;
        }
        No *suc = minimo(r->dir);
        r->chave = suc->chave;
        r->dir = remover(r->dir, suc->chave);
    }
    return r;
}

int eh_abb(const No *r, long min_v, long max_v) {
    if (r == NULL) return 1;
    if (r->chave <= min_v || r->chave >= max_v) return 0;
    return eh_abb(r->esq, min_v, r->chave) && eh_abb(r->dir, r->chave, max_v);
}

void em_ordem(const No *r) {
    if (r == NULL) return;
    em_ordem(r->esq);
    printf("%d ", r->chave);
    em_ordem(r->dir);
}

void liberar(No *r) {
    if (r == NULL) return;
    liberar(r->esq);
    liberar(r->dir);
    free(r);
}

int main(void) {
    int chaves[7] = {50, 30, 70, 20, 40, 60, 80};
    No *raiz = NULL;
    for (int i = 0; i < 7; i++) raiz = inserir(raiz, chaves[i]);

    raiz = remover(raiz, 50); /* Caso 3 na raiz: sucessor = 60 */
    raiz = remover(raiz, 20); /* Caso 1: folha */

    printf("ABB valida? %d | Em-Ordem: ", eh_abb(raiz, LONG_MIN, LONG_MAX));
    em_ordem(raiz);
    printf("\\n");
    liberar(raiz);
    return 0;
}""",
        "trace": (
            "1) Inserções criam ABB balanceada com raiz 50, esq=30(20,40), dir=70(60,80).\n"
            "2) remover(raiz, 50) entra no Caso 3: minimo(70) = 60 -> raiz->chave vira 60 e remove-se 60 em r->dir (Caso 1).\n"
            "3) remover(raiz, 20) remove folha 20 (Caso 1).\n"
            "4) eh_abb retorna 1 e em_ordem imprime: 30 40 60 70 80."
        ),
    },
    {
        "id": "ed-arv-cl2",
        "module": "ed-arvores",
        "source": "Clássico de Fila de Prioridade & Heapsort (Cormen Cap. 6)",
        "title": "Build-Max-Heap Linear O(n) e Extração K-Maiores em Fila de Prioridade",
        "problem": (
            "Dado um vetor de n inteiros, construa um Max-Heap in-place em tempo O(n) usando build_max_heap "
            "e implemente extrair_max para retirar e imprimir os k maiores elementos em ordem decrescente "
            "em tempo O(n + k log n)."
        ),
        "idea": (
            "Percorra os índices internos de (n / 2) - 1 até 0 chamando max_heapify (descida iterativa em O(log n)). "
            "Como os nós próximos às folhas descem pouco, a construção total é O(n). Para cada uma das k extrações, "
            "leia h[0], mova h[n - 1] para h[0], decremente n e restaure o heap com max_heapify(h, n, 0)."
        ),
        "code": """#include <stdio.h>

void trocar(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

void max_heapify(int h[], int n, int i) {
    while (1) {
        int maior = i;
        int esq = 2 * i + 1;
        int dir = 2 * i + 2;
        if (esq < n && h[esq] > h[maior]) maior = esq;
        if (dir < n && h[dir] > h[maior]) maior = dir;
        if (maior == i) break;
        trocar(&h[i], &h[maior]);
        i = maior;
    }
}

void build_max_heap(int h[], int n) {
    for (int i = (n / 2) - 1; i >= 0; i--) {
        max_heapify(h, n, i);
    }
}

int extrair_max(int h[], int *n) {
    int max_val = h[0];
    h[0] = h[*n - 1];
    *n = *n - 1;
    if (*n > 0) max_heapify(h, *n, 0);
    return max_val;
}

int main(void) {
    int v[7] = {15, 42, 8, 90, 23, 67, 51};
    int n = 7, k = 3;

    build_max_heap(v, n);
    printf("Top %d maiores: ", k);
    for (int j = 0; j < k && n > 0; j++) {
        printf("%d ", extrair_max(v, &n));
    }
    printf("| Novo topo: %d\\n", v[0]);
    return 0;
}""",
        "trace": (
            "• Vetor inicial: [15, 42, 8, 90, 23, 67, 51] (n = 7).\n"
            "• build_max_heap: i=2 (8->67), i=1 (42->90), i=0 (15->90->42->23) => [90, 42, 67, 15, 23, 8, 51].\n"
            "• Extração 1: retorna 90; 51 vai ao topo e desce => [67, 42, 51, 15, 23, 8].\n"
            "• Extração 2: retorna 67; 8 vai ao topo e desce => [51, 42, 8, 15, 23].\n"
            "• Extração 3: retorna 51; 23 vai ao topo e desce => [42, 23, 8, 15].\n"
            "• Saída: Top 3 maiores: 90 67 51 | Novo topo: 42."
        ),
    },
]


SIMULADO = {
    "id": "ed-sim-5",
    "title": "Simulado Oficial ED 05 — Árvores Binárias, ABB, AVL e Heaps",
    "subtitle": (
        "Avaliação estilo IFAM TADS (Frente ED II): propriedades de árvores, percursos DFS/BFS, "
        "ABB, balanceamento AVL, Rubro-Negra/B, Heaps e implementação em C."
    ),
    "durationSec": 7200,
    "questions": [
        {
            "id": "ed-s5-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Propriedades numéricas de árvore binária cheia e estrita",
            "prompt": (
                "<p>Uma árvore binária cheia possui altura <code>h = 5</code> (adotando raiz no nível <code>0</code>). "
                "Quantos nós totais e quantos ponteiros <code>NULL</code> ela possui?</p>"
            ),
            "code": "",
            "options": [
                "31 nós e 32 ponteiros NULL",
                "63 nós e 64 ponteiros NULL",
                "64 nós e 65 ponteiros NULL",
                "63 nós e 62 ponteiros NULL",
                "127 nós e 128 ponteiros NULL",
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: 31 nós corresponde à altura h = 4.",
                "Correta! n = 2^(5+1) - 1 = 63 nós; e toda árvore binária com n nós possui n + 1 = 64 ponteiros NULL.",
                "Incorreta: árvore cheia sempre tem número ímpar de nós.",
                "Incorreta: 62 é o número de arestas (n - 1), não de ponteiros NULL (n + 1).",
                "Incorreta: 127 nós corresponde à altura h = 6.",
            ],
        },
        {
            "id": "ed-s5-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Representação sequencial em vetor (0-based)",
            "prompt": (
                "<p>Em um vetor <code>v</code> indexado a partir de <code>0</code> que representa uma árvore binária completa, "
                "o nó no índice <code>i = 7</code> tem seu pai e seu filho esquerdo respectivamente nos índices:</p>"
            ),
            "code": "",
            "options": [
                "3 e 14",
                "4 e 15",
                "3 e 16",
                "3 e 15",
                "2 e 15",
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: 14 seria o filho esquerdo apenas em indexação 1-based.",
                "Incorreta: (7 - 1) / 2 = 3, não 4.",
                "Incorreta: 2 * 7 + 2 = 16 é o filho direito.",
                "Correta! Pai = (7 - 1) / 2 = 3; filho esquerdo = 2 * 7 + 1 = 15.",
                "Incorreta: 2 é o pai dos índices 5 e 6.",
            ],
        },
        {
            "id": "ed-s5-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Percursos em profundidade e reconstrução",
            "prompt": (
                "<p>Uma árvore binária tem percurso <strong>Pré-Ordem</strong> <code>A B C D E</code> e "
                "<strong>Em-Ordem</strong> <code>B A D C E</code>. Qual é o seu percurso <strong>Pós-Ordem</strong>?</p>"
            ),
            "code": "",
            "options": [
                "B D E C A",
                "B D C E A",
                "D E C B A",
                "B E D C A",
                "D B E C A",
            ],
            "correct": 0,
            "explanations": [
                "Correta! A é raiz; à esquerda só há B; à direita [D, C, E] tem sub-raiz C (por Pré-Ordem) com filhos D e E -> Pós: B D E C A.",
                "Incorreta: na subárvore de C, C é a raiz e deve sair após D e E.",
                "Incorreta: D e E são filhos de C, não de B.",
                "Incorreta: D está à esquerda de C e deve sair antes de E.",
                "Incorreta: B está na subárvore esquerda de A e sai antes de D E C.",
            ],
        },
        {
            "id": "ed-s5-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Percurso em largura (BFS) e iterativo com pilha",
            "prompt": (
                "<p>Qual sequência descreve a saída do <strong>percurso em largura (BFS)</strong> para uma ABB criada pelas inserções "
                "na ordem <code>40, 20, 60, 10, 30, 50</code>?</p>"
            ),
            "code": "",
            "options": [
                "10 20 30 40 50 60",
                "40 20 10 30 60 50",
                "40 20 60 10 30 50",
                "10 30 20 50 60 40",
                "40 60 20 50 30 10",
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: é a saída do percurso Em-Ordem.",
                "Incorreta: é a saída do percurso Pré-Ordem.",
                "Correta! Nível 0: 40; Nível 1: 20, 60; Nível 2: 10, 30, 50.",
                "Incorreta: é a saída do percurso Pós-Ordem.",
                "Incorreta: percorre da direita para a esquerda em vez da esquerda para a direita.",
            ],
        },
        {
            "id": "ed-s5-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Sucessor e predecessor em ABB",
            "prompt": (
                "<p>Em uma ABB com chaves <code>{15, 25, 30, 40, 50, 65, 80}</code>, o nó <code>x = 40</code> possui filho esquerdo e filho direito. "
                "Como localizamos respectivamente seu <strong>predecessor</strong> e seu <strong>sucessor</strong> em-ordem?</p>"
            ),
            "code": "",
            "options": [
                "Mínimo de x->esq e máximo de x->dir",
                "Pai de x e raiz global",
                "Filho esquerdo imediato e filho direito imediato",
                "Raiz global e folha mais à direita",
                "Máximo de x->esq e mínimo de x->dir",
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: mínimo de x->esq é o menor elemento de toda a subárvore esquerda, não o predecessor imediato.",
                "Incorreta: quando ambos os filhos existem, predecessor e sucessor estão nas subárvores descendentes de x.",
                "Incorreta: os filhos imediatos podem ter netos entre eles e x.",
                "Incorreta: a folha mais à direita é o máximo global da árvore.",
                "Correta! O maior da subárvore esquerda (30) e o menor da subárvore direita (50) são os vizinhos imediatos de 40.",
            ],
        },
        {
            "id": "ed-s5-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Remoção em ABB: 3 casos clássicos",
            "prompt": (
                "<p>Ao remover uma chave de uma ABB que possui <strong>exatamente 1 filho</strong> (Caso 2), qual é a ação correta?</p>"
            ),
            "code": "",
            "options": [
                "Proibir a remoção e retornar erro.",
                "Substituir a chave pelo sucessor em-ordem obrigatoriamente.",
                "Promover toda a subárvore do filho para o lugar da raiz global.",
                "Conectar o único filho diretamente ao pai do nó removido e liberar o nó removido com free().",
                "Definir o ponteiro do pai como NULL, descartando o filho.",
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: todos os 3 casos de remoção são válidos em ABB.",
                "Incorreta: a troca pelo sucessor só é necessária quando o nó tem 2 filhos (Caso 3).",
                "Incorreta: a alteração é local junto ao pai do nó removido.",
                "Correta! Como há apenas um filho, ligá-lo diretamente no lugar do nó removido preserva todas as desigualdades da ABB.",
                "Incorreta: descartar o filho causaria perda de dados e memory leak.",
            ],
        },
        {
            "id": "ed-s5-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Degeneração e complexidade assintótica da ABB",
            "prompt": (
                "<p>Assinale a alternativa que apresenta respectivamente a complexidade de busca no <strong>melhor caso / caso médio aleatório</strong> "
                "e no <strong>pior caso</strong> de uma ABB sem balanceamento com <code>n</code> nós:</p>"
            ),
            "code": "",
            "options": [
                "O(log n) e O(n)",
                "O(log n) e O(log n)",
                "O(1) e O(log n)",
                "O(n) e O(n^2)",
                "O(1) e O(n)",
            ],
            "correct": 0,
            "explanations": [
                "Correta! ABB balanceada/aleatória tem altura O(log n), mas inserções ordenadas degeneram para lista encadeada O(n).",
                "Incorreta: O(log n) no pior caso exige árvore balanceada (AVL ou Rubro-Negra).",
                "Incorreta: busca em ABB não é O(1) assintoticamente no caso médio.",
                "Incorreta: uma busca simples visita no máximo n nós.",
                "Incorreta: o caso médio da ABB é logarítmico, não constante.",
            ],
        },
        {
            "id": "ed-s5-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Rotações simples e duplas em Árvore AVL",
            "prompt": (
                "<p>Inserindo as chaves <code>50, 20, 35</code> nessa ordem em uma Árvore AVL inicialmente vazia, "
                "qual rotação ocorre ao inserir <code>35</code> e qual nó passa a ser a raiz?</p>"
            ),
            "code": "",
            "options": [
                "Rotação simples à direita (LL); raiz = 20",
                "Rotação simples à esquerda (RR); raiz = 35",
                "Rotação dupla esquerda-direita (LR); raiz = 35",
                "Rotação dupla direita-esquerda (RL); raiz = 35",
                "Nenhuma rotação; raiz = 50",
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: 35 entrou à direita de 20 (filho esquerdo de 50), formando joelho LR, não linha LL.",
                "Incorreta: RR ocorre quando os três nós pendem para a direita.",
                "Correta! FB(50) = +2 e FB(20) = -1 -> Caso LR: rot_esq(20) e depois rot_dir(50), promovendo 35 à raiz.",
                "Incorreta: RL seria se 20 fosse maior que 50 e 35 entrasse à esquerda.",
                "Incorreta: FB(50) = 1 - (-1) = +2 viola a invariante AVL.",
            ],
        },
        {
            "id": "ed-s5-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Comparativo: AVL, Rubro-Negra e Árvores B",
            "prompt": (
                "<p>Sobre árvores balanceadas avançadas, assinale a afirmação <strong>CORRETA</strong>:</p>"
            ),
            "code": "",
            "options": [
                "Árvores Rubro-Negras mantêm altura mais estrita que AVL e por isso fazem menos rotações que a AVL.",
                "Árvores AVL são mais estritamente balanceadas (ideais para leitura intensiva), enquanto Rubro-Negras toleram altura até 2*log2(n+1) fazendo menos rotações em atualizações.",
                "Árvores B são binárias e utilizadas exclusivamente em memória cache L1.",
                "Na Árvore Rubro-Negra, todos os nós folhas reais devem ter cor vermelha.",
                "Em Árvores B, diferentes folhas podem ficar em profundidades muito distintas.",
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: a AVL tem altura mais estrita (~1,44 log2 n) que a Rubro-Negra (~2 log2 n).",
                "Correta! AVL favorece buscas mais rápidas com balanceamento mais rígido; Rubro-Negra reduz custo de rotações em inserções/remoções.",
                "Incorreta: Árvores B são multi-vias e otimizadas para disco/SSD em SGBDs e sistemas de arquivos.",
                "Incorreta: os nós folha externos (NIL) da Rubro-Negra são sempre pretos.",
                "Incorreta: todas as folhas de uma Árvore B ficam exatamente no mesmo nível.",
            ],
        },
        {
            "id": "ed-s5-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Heap Binário e Build-Heap",
            "prompt": (
                "<p>Em um Max-Heap de <code>n = 15</code> elementos armazenado em um vetor <code>h[0..14]</code>, "
                "a partir de qual índice inicia o laço regressivo de <code>build_max_heap</code> e qual é a complexidade total desse algoritmo?</p>"
            ),
            "code": "",
            "options": [
                "Inicia no índice 14 e custa O(n log n).",
                "Inicia no índice 7 e custa O(n).",
                "Inicia no índice 6 e custa O(log n).",
                "Inicia no índice 0 e custa O(n).",
                "Inicia no índice 6 e custa O(n).",
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: os índices 7..14 são folhas e não precisam de heapify; além disso build_max_heap é O(n).",
                "Incorreta: índice 7 tem filhos 15 e 16 (fora dos limites 0..14), logo já é folha.",
                "Incorreta: visitar os nós internos leva no mínimo Ω(n).",
                "Incorreta: executar top-down de 0 até 6 não garante que subárvores inferiores já sejam heaps.",
                "Correta! (15 / 2) - 1 = 7 - 1 = 6 é o último nó interno (cujos filhos são 13 e 14), e o algoritmo roda em Θ(n).",
            ],
        },
        {
            "id": "ed-s5-q11",
            "part": 2,
            "type": "trace",
            "points": 1.0,
            "title": "Teste de mesa: Restauração de Max-Heap com max_heapify (Sift-Down)",
            "prompt": (
                "<p>Faça o teste de mesa do programa em C abaixo, que corrige uma violação na raiz de um Max-Heap "
                "armazenado em vetor 0-based, e informe a saída exata e a justificativa do processo.</p>"
            ),
            "code": (
                "#include <stdio.h>\n\n"
                "void heapify_baixo(int h[], int n, int i) {\n"
                "    while (1) {\n"
                "        int maior = i;\n"
                "        int esq = 2 * i + 1;\n"
                "        int dir = 2 * i + 2;\n"
                "        if (esq < n && h[esq] > h[maior]) maior = esq;\n"
                "        if (dir < n && h[dir] > h[maior]) maior = dir;\n"
                "        if (maior == i) break;\n"
                "        int tmp = h[i];\n"
                "        h[i] = h[maior];\n"
                "        h[maior] = tmp;\n"
                "        i = maior;\n"
                "    }\n"
                "}\n\n"
                "int main(void) {\n"
                "    int h[7] = {10, 45, 30, 25, 20, 15, 5};\n"
                "    heapify_baixo(h, 7, 0);\n"
                "    for (int k = 0; k < 7; k++) printf(\"%d \", h[k]);\n"
                "    printf(\"\\n\");\n"
                "    return 0;\n"
                "}"
            ),
            "partAPrompt": "Parte A (0,6 pt): Qual é a saída exata impressa no console (stdout)?",
            "partAPoints": 0.6,
            "expectedOutput": "45 25 30 10 20 15 5",
            "partBPrompt": "Parte B (0,4 pt): Explique quais trocas ocorreram entre os índices do vetor até o laço encerrar e qual é a complexidade no pior caso.",
            "partBPoints": 0.4,
            "partBKeywords": ["45", "25", "troca", "filho", "log", "altura"],
            "partBModel": (
                "No passo 1 (i=0, valor 10), os filhos são h[1]=45 e h[2]=30; o maior filho é 45, então troca h[0] com h[1] e i passa a ser 1. "
                "No passo 2 (i=1, valor 10), os filhos são h[3]=25 e h[4]=20; troca h[1] com h[3] e i passa a ser 3. "
                "Como 2*3+1 = 7 >= n, i=3 é folha e o laço encerra com O(log n) passos proporcionais à altura da árvore."
            ),
            "traceSteps": [
                {"line": 19, "vars": {"h": "[10, 45, 30, 25, 20, 15, 5]", "i": "0"}, "note": "Vetor inicial viola Max-Heap apenas na raiz h[0] = 10."},
                {"line": 11, "vars": {"i": "0", "maior": "1 (45)", "h": "[45, 10, 30, 25, 20, 15, 5]"}, "note": "Troca h[0]=10 com o maior filho h[1]=45; i avança para 1."},
                {"line": 11, "vars": {"i": "1", "maior": "3 (25)", "h": "[45, 25, 30, 10, 20, 15, 5]"}, "note": "Em i=1, filhos são 25 e 20; troca h[1]=10 com h[3]=25; i avança para 3."},
                {"line": 10, "vars": {"i": "3", "esq": "7", "n": "7"}, "note": "esq >= n (folha): maior == i aciona break e encerra."},
                {"line": 21, "vars": {"stdout": "45 25 30 10 20 15 5"}, "note": "Imprime os 7 elementos do Max-Heap restaurado."},
            ],
        },
        {
            "id": "ed-s5-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: Alocação, Inserção, Percurso e Liberação de ABB",
            "prompt": (
                "<p>O código em C abaixo deveria criar nós de uma ABB, inserir chaves, imprimir em ordem crescente e liberar a árvore sem erros. "
                "Encontre os <strong>4 bugs</strong> indicando o número da linha e a correção necessária.</p>"
            ),
            "numberedCode": [
                "#include <stdio.h>",
                "#include <stdlib.h>",
                "typedef struct No { int chave; struct No *esq; struct No *dir; } No;",
                "No *criar_no(int x) {",
                "    No *n = (No *) malloc(sizeof(No *));",
                "    if (n == NULL) return NULL;",
                "    n->chave = x; n->esq = NULL; n->dir = NULL;",
                "    return n;",
                "}",
                "No *inserir_abb(No *raiz, int x) {",
                "    if (raiz == NULL) return criar_no(x);",
                "    if (x < raiz->chave)",
                "        inserir_abb(raiz->esq, x);",
                "    else if (x > raiz->chave)",
                "        raiz->dir = inserir_abb(raiz->dir, x);",
                "    return raiz;",
                "}",
                "void liberar_abb(No *raiz) {",
                "    if (raiz == NULL) return;",
                "    free(raiz);",
                "    liberar_abb(raiz->esq);",
                "    liberar_abb(raiz->dir);",
                "}",
                "void em_ordem(No *raiz) {",
                "    if (raiz == NULL) return;",
                "    em_ordem(raiz->dir);",
                "    printf(\"%d \", raiz->chave);",
                "    em_ordem(raiz->esq);",
                "}",
            ],
            "bugs": [
                {
                    "line": 5,
                    "desc": "Aloca apenas sizeof(No *) bytes (tamanho de um ponteiro) em vez de sizeof(No) (tamanho completo da struct).",
                    "fix": "No *n = (No *) malloc(sizeof(No));",
                    "keywords": ["sizeof(No)", "ponteiro", "malloc", "struct"],
                    "explanation": "malloc(sizeof(No *)) aloca 4 ou 8 bytes (apenas um ponteiro) em vez dos bytes da struct No inteira, causando buffer overflow ao gravar chave/esq/dir.",
                },
                {
                    "line": 13,
                    "desc": "Ignora o retorno da chamada recursiva, deixando de atualizar raiz->esq quando um novo nó é criado.",
                    "fix": "raiz->esq = inserir_abb(raiz->esq, x);",
                    "keywords": ["raiz->esq", "atribu", "retorno"],
                    "explanation": "Sem atribuir raiz->esq = inserir_abb(raiz->esq, x), qualquer inserção no ramo esquerdo fica desconectada (memory leak).",
                },
                {
                    "line": 20,
                    "desc": "Libera a raiz antes das chamadas recursivas aos filhos (Pré-Ordem), gerando use-after-free nas linhas 21 e 22.",
                    "fix": "Mover free(raiz); para após liberar_abb(raiz->esq); e liberar_abb(raiz->dir); (Pós-Ordem).",
                    "keywords": ["pos-ordem", "pós-ordem", "use-after-free", "antes", "free"],
                    "explanation": "free(raiz) antes de acessar raiz->esq e raiz->dir causa uso após liberação; a liberação deve ocorrer em Pós-Ordem.",
                },
                {
                    "line": 26,
                    "desc": "Visita a subárvore direita antes da esquerda (linhas 26 e 28 invertidas), imprimindo em ordem decrescente.",
                    "fix": "Chamar em_ordem(raiz->esq); na linha 26 e em_ordem(raiz->dir); na linha 28.",
                    "keywords": ["esq", "dir", "decrescente", "crescente", "invertid"],
                    "explanation": "O percurso Em-Ordem padrão visita primeiro raiz->esq, imprime raiz->chave e depois visita raiz->dir para produzir ordem crescente.",
                },
            ],
        },
        {
            "id": "ed-s5-q13",
            "part": 2,
            "type": "step_code",
            "points": 1.0,
            "title": "Implementação Guiada: Árvore Binária em Vetor e Percurso Em-Ordem",
            "prompt": (
                "<p>Responda à questão conceitual da Parte A e implemente na Parte B o percurso Em-Ordem sobre uma árvore binária representada em vetor.</p>"
            ),
            "partAPrompt": "Parte A (0,4 pt): Por que uma árvore binária em vetor 0-based (esq = 2*i + 1, dir = 2*i + 2) permite acesso aos filhos em O(1) sem ponteiros, e qual tipo de árvore causa desperdício exponencial O(2^n) nessa representação?",
            "partAPoints": 0.4,
            "partAKeywords": ["aritmetica", "aritmética", "indice", "índice", "degenerada", "esparsa", "2^n", "completa"],
            "partAModel": (
                "Como as posições seguem ordem por níveis em memória contígua, o índice dos filhos (2*i+1 e 2*i+2) e do pai ((i-1)/2) "
                "é calculado diretamente por aritmética em O(1), sem armazenar ponteiros. Entretanto, árvores esparsas ou degeneradas "
                "(inclinadas para um lado) exigem até O(2^n) posições vazias no vetor para acomodar os índices da direita."
            ),
            "partBPrompt": (
                "Parte B (0,6 pt): Leia um inteiro n (1 <= n <= 63) e os n inteiros de um vetor v representando uma árvore binária 0-based "
                "(onde o valor -1 indica posição vazia/NULL). Implemente void em_ordem_vet(int v[], int n, int idx) e imprima as chaves válidas "
                "em percurso Em-Ordem separadas por espaço simples, terminando com quebra de linha (não utilize switch, do-while ou operador ternário)."
            ),
            "partBPoints": 0.6,
            "ioExample": "Entrada:\n7\n40 20 60 10 30 50 70\n\nSaída:\n10 20 30 40 50 60 70",
            "starter": (
                "#include <stdio.h>\n\n"
                "void em_ordem_vet(int v[], int n, int idx) {\n"
                "    /* Caso base e chamadas recursivas para 2*idx+1 e 2*idx+2 */\n"
                "}\n\n"
                "int main(void) {\n"
                "    int v[64];\n"
                "    int n, i;\n"
                "    scanf(\"%d\", &n);\n"
                "    for (i = 0; i < n; i++) {\n"
                "        scanf(\"%d\", &v[i]);\n"
                "    }\n"
                "    em_ordem_vet(v, n, 0);\n"
                "    printf(\"\\n\");\n"
                "    return 0;\n"
                "}\n"
            ),
            "tests": [
                {
                    "stdin": "7\n40 20 60 10 30 50 70\n",
                    "stdout": "10 20 30 40 50 60 70",
                    "desc": "ABB cheia de 7 nós",
                },
                {
                    "stdin": "5\n15 8 20 -1 12\n",
                    "stdout": "8 12 15 20",
                    "desc": "Árvore com lacuna -1",
                },
                {
                    "stdin": "3\n50 -1 80\n",
                    "stdout": "50 80",
                    "desc": "Subárvore esquerda ausente",
                },
            ],
            "modelCode": (
                "#include <stdio.h>\n\n"
                "void em_ordem_vet(int v[], int n, int idx) {\n"
                "    if (idx >= n || v[idx] == -1) {\n"
                "        return;\n"
                "    }\n"
                "    em_ordem_vet(v, n, 2 * idx + 1);\n"
                "    printf(\"%d \", v[idx]);\n"
                "    em_ordem_vet(v, n, 2 * idx + 2);\n"
                "}\n\n"
                "int main(void) {\n"
                "    int v[64];\n"
                "    int n, i;\n"
                "    scanf(\"%d\", &n);\n"
                "    for (i = 0; i < n; i++) {\n"
                "        scanf(\"%d\", &v[i]);\n"
                "    }\n"
                "    em_ordem_vet(v, n, 0);\n"
                "    printf(\"\\n\");\n"
                "    return 0;\n"
                "}\n"
            ),
            "solutionNote": "Verifica idx >= n ou v[idx] == -1 como caso base e percorre 2*idx+1, raiz e 2*idx+2 sem usar switch, do-while ou ternário.",
        },
        {
            "id": "ed-s5-q14",
            "part": 2,
            "type": "code",
            "points": 2.0,
            "title": "Problema Completo: Build-Max-Heap e Extração em Fila de Prioridade",
            "prompt": (
                "<p>Implemente um programa completo em C (sem <code>switch</code>, <code>do-while</code> ou operador ternário) que gerencie uma Fila de Prioridade com Max-Heap em vetor 0-based:</p>"
                "<ol>"
                "<li>Leia um inteiro <code>n</code> (<code>1 &lt;= n &lt;= 100</code>) e em seguida leia os <code>n</code> inteiros para o vetor <code>h</code>.</li>"
                "<li>Implemente <code>max_heapify(int h[], int n, int i)</code> e <code>build_max_heap(int h[], int n)</code> para transformar <code>h</code> em um Max-Heap válido em tempo <code>O(n)</code>.</li>"
                "<li>Leia um inteiro <code>k</code> (<code>1 &lt;= k &lt; n</code>) e remova os <code>k</code> maiores elementos do topo usando <code>extrair_max</code> (substituindo <code>h[0]</code> pelo último elemento e restaurando o heap).</li>"
                "<li>Imprima exatamente no formato: <code>Extraidos: &lt;v1&gt; &lt;v2&gt; ... | Topo: &lt;h[0]&gt;</code> seguido de quebra de linha.</li>"
                "</ol>"
            ),
            "ioExample": "Entrada:\n6\n10 40 20 50 30 60\n2\n\nSaída:\nExtraidos: 60 50 | Topo: 40",
            "starter": (
                "#include <stdio.h>\n\n"
                "void max_heapify(int h[], int n, int i) {\n"
                "    /* Desca h[i] ate restaurar Max-Heap */\n"
                "}\n\n"
                "void build_max_heap(int h[], int n) {\n"
                "    /* Chame max_heapify de (n >> 1) - 1 ate 0 */\n"
                "}\n\n"
                "int main(void) {\n"
                "    int h[100];\n"
                "    int n, k, i;\n"
                "    scanf(\"%d\", &n);\n"
                "    for (i = 0; i < n; i++) {\n"
                "        scanf(\"%d\", &h[i]);\n"
                "    }\n"
                "    scanf(\"%d\", &k);\n"
                "    /* Construa o Max-Heap, extraia k maiores e imprima no formato pedido */\n"
                "    return 0;\n"
                "}\n"
            ),
            "tests": [
                {
                    "stdin": "6\n10 40 20 50 30 60\n2\n",
                    "stdout": "Extraidos: 60 50 | Topo: 40",
                    "desc": "Build-Max-Heap e 2 extrações",
                },
                {
                    "stdin": "7\n15 42 8 90 23 67 51\n3\n",
                    "stdout": "Extraidos: 90 67 51 | Topo: 42",
                    "desc": "Top 3 maiores de 7 elementos",
                },
                {
                    "stdin": "5\n4 1 3 2 16\n1\n",
                    "stdout": "Extraidos: 16 | Topo: 4",
                    "desc": "Extração única do máximo",
                },
            ],
            "modelCode": (
                "#include <stdio.h>\n\n"
                "void max_heapify(int h[], int n, int i) {\n"
                "    while (1) {\n"
                "        int maior = i;\n"
                "        int esq = 2 * i + 1;\n"
                "        int dir = 2 * i + 2;\n"
                "        if (esq < n && h[esq] > h[maior]) {\n"
                "            maior = esq;\n"
                "        }\n"
                "        if (dir < n && h[dir] > h[maior]) {\n"
                "            maior = dir;\n"
                "        }\n"
                "        if (maior == i) {\n"
                "            break;\n"
                "        }\n"
                "        int tmp = h[i];\n"
                "        h[i] = h[maior];\n"
                "        h[maior] = tmp;\n"
                "        i = maior;\n"
                "    }\n"
                "}\n\n"
                "void build_max_heap(int h[], int n) {\n"
                "    int i;\n"
                "    for (i = (n >> 1) - 1; i >= 0; i--) {\n"
                "        max_heapify(h, n, i);\n"
                "    }\n"
                "}\n\n"
                "int extrair_max_em(int h[], int n) {\n"
                "    int topo = h[0];\n"
                "    h[0] = h[n - 1];\n"
                "    if (n - 1 > 0) {\n"
                "        max_heapify(h, n - 1, 0);\n"
                "    }\n"
                "    return topo;\n"
                "}\n\n"
                "int main(void) {\n"
                "    int h[100];\n"
                "    int n, k, i;\n"
                "    scanf(\"%d\", &n);\n"
                "    for (i = 0; i < n; i++) {\n"
                "        scanf(\"%d\", &h[i]);\n"
                "    }\n"
                "    scanf(\"%d\", &k);\n"
                "    build_max_heap(h, n);\n"
                "    printf(\"Extraidos:\");\n"
                "    for (i = 0; i < k && n > 0; i++) {\n"
                "        int val = extrair_max_em(h, n);\n"
                "        n = n - 1;\n"
                "        printf(\" %d\", val);\n"
                "    }\n"
                "    printf(\" | Topo: %d\\n\", h[0]);\n"
                "    return 0;\n"
                "}\n"
            ),
            "solutionNote": (
                "build_max_heap percorre os nós internos de (n >> 1) - 1 até 0 em O(n). Cada extração lê h[0], "
                "move h[n - 1] para a raiz, decrementa n e restaura o Max-Heap com max_heapify em O(log n)."
            ),
        },
    ],
}


def build_module() -> dict:
    """Retorna o dicionário completo do módulo ED 05 (ed-arvores)."""
    return {
        "topics": TOPICS,
        "mcqs": MCQS,
        "certo_errado": CERTO_ERRADO,
        "classical": CLASSICAL,
        "simulado": SIMULADO,
    }
