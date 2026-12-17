"""Módulo 1 de Estrutura de Dados I — TAD, Alocação Dinâmica e Complexidade."""
from __future__ import annotations


TOPICS_ED1 = [
    {
        "id": "ed-1-1",
        "num": "1.1",
        "title": "Conceito de TAD (Interface vs. Implementação)",
        "pdfRef": "Ziviani Cap. 1 (Seção 1.2, pp. 7-9); Drozdek 4ª ed. Cap. 1 (1.1, p. 19)",
        "summary": "Entenda o Tipo Abstrato de Dados como um contrato matemático que separa o que as operações fazem (interface pública) de como os dados são representados na memória (implementação oculta).",
        "conceptHtml": (
            "<p>Um <strong>Tipo Abstrato de Dados (TAD)</strong> define um conjunto de valores (domínio) e um conjunto de operações permitidas sobre esses valores, "
            "especificados apenas pelo seu comportamento observado — nunca pelos detalhes internos de armazenamento.</p>"
            "<p><strong>Analogia:</strong> Pense no painel de um carro (volante, pedais, câmbio). Você usa a <em>interface</em> sem precisar saber se a injeção eletrônica "
            "ou a bateria usam componentes da marca A ou B; a montadora pode trocar o motor por baixo do capô sem mudar o modo como você dirige.</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP você já criava <code>struct</code> e funções soltas no mesmo arquivo; em ED I, damos um passo além usando <strong>encapsulamento</strong> "
            "e <strong>ocultamento de informação</strong>: o código cliente manipula apenas funções e ponteiros opacos, preservando invariantes e permitindo trocar um vetor por uma lista encadeada sem quebrar o restante do programa.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

/* Interface logica do TAD ContaBancaria (contrato) */
typedef struct conta Conta;

struct conta {
    int numero;
    double saldo; /* Detalhe interno encapsulado */
};

Conta *conta_criar(int numero, double saldo_inicial) {
    Conta *c = (Conta *) malloc(sizeof(Conta));
    if (c == NULL) return NULL;
    c->numero = numero;
    c->saldo = (saldo_inicial >= 0.0) ? saldo_inicial : 0.0;
    return c;
}

int conta_sacar(Conta *c, double valor) {
    if (c == NULL || valor <= 0.0 || valor > c->saldo) {
        return 0; /* Falha: preserva invariante saldo >= 0 */
    }
    c->saldo -= valor;
    return 1;
}

double conta_consultar_saldo(const Conta *c) {
    return (c != NULL) ? c->saldo : -1.0;
}

void conta_destruir(Conta **c) {
    if (c != NULL && *c != NULL) {
        free(*c);
        *c = NULL;
    }
}

int main(void) {
    Conta *c = conta_criar(101, 500.0);
    if (conta_sacar(c, 180.0)) {
        printf("Saldo atual: %.2f\\n", conta_consultar_saldo(c));
    }
    conta_destruir(&c);
    return 0;
}""",
        "logicSteps": [
            "O TAD define quais operações existem (criar, sacar, consultar, destruir) e quais invariantes devem valer sempre (ex.: saldo >= 0).",
            "O cliente interage apenas através das funções da interface, evitando acessos diretos a campos internos.",
            "Se a representação interna mudar (ex.: adicionar histórico ou trocar double por centavos inteiros), o código cliente continua compilando sem alterações."
        ],
        "pitfall": (
            "Confundir <strong>Tipo de Dados</strong> (apenas a representação física, como <code>struct</code>) com <strong>TAD</strong> (modelo + operações + encapsulamento). "
            "Permitir que o usuário faça <code>c-&gt;saldo = -999</code> fora das operações do TAD quebra a abstração e viola os invariantes."
        ),
        "memoryDiagram": {
            "caption": "Cliente guarda apenas o ponteiro opaco c (Stack); a struct real reside encapsulada na Heap.",
            "cells": [
                {"idx": 0, "addr": "0x1000", "val": "0x5020", "tag": "Conta *c (Stack / Cliente)"},
                {"idx": 1, "addr": "0x5020", "val": "101", "tag": "c->numero (Heap / TAD)"},
                {"idx": 2, "addr": "0x5028", "val": "320.0", "tag": "c->saldo (Heap / TAD)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-1",
                "tabLabel": "Contrato TAD",
                "badge": "1D • Encapsulamento",
                "title": "Ciclo de vida do TAD ContaBancaria",
                "desc": "Observe a criação na Heap, a validação de invariante no saque e a destruição segura.",
                "kind": "1d",
                "codeLines": [
                    "Conta *c = conta_criar(101, 500.0);",
                    "int ok = conta_sacar(c, 180.0);",
                    "conta_destruir(&c);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"c": "0x5020", "c->numero": "101", "c->saldo": "500.0"},
                        "note": "conta_criar aloca a struct na Heap e inicializa os campos válidos.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "c", "val": "0x5020", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x5020", "label": "numero", "val": "101", "active": False, "ptrs": ["c"]},
                            {"idx": 2, "addr": "0x5028", "label": "saldo", "val": "500.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"c": "0x5020", "ok": "1", "c->saldo": "320.0"},
                        "note": "conta_sacar valida 180 <= 500 e atualiza c->saldo para 320.0.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "c", "val": "0x5020", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x5020", "label": "numero", "val": "101", "active": False, "ptrs": ["c"]},
                            {"idx": 2, "addr": "0x5028", "label": "saldo", "val": "320.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"c": "NULL", "ok": "1"},
                        "note": "conta_destruir libera 0x5020 e zera o ponteiro c para NULL.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "c", "val": "NULL", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x5020", "label": "numero", "val": "LIVRE", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x5028", "label": "saldo", "val": "LIVRE", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-1-2",
        "num": "1.2",
        "title": "Separação em Arquivos .h e .c em C",
        "pdfRef": "Drozdek 4ª ed. Cap. 1 (1.2, pp. 19-24); Ziviani Cap. 1 (1.2, p. 8)",
        "summary": "Aprenda a implementar a ocultação de informação em C dividindo o módulo entre arquivo de cabeçalho (.h, interface com include guards e tipo opaco) e arquivo-fonte (.c, implementação).",
        "conceptHtml": (
            "<p>Em C, a fronteira física de um TAD acontece na separação entre o arquivo <code>.h</code> (<em>header</em>) e o arquivo <code>.c</code> (<em>source</em>). "
            "No <code>.h</code> ficam apenas a declaração antecipada (<em>forward declaration</em>) como <code>typedef struct ponto Ponto;</code> e os protótipos das funções; "
            "já no <code>.c</code> fica a definição completa da <code>struct ponto { ... };</code> e o corpo das funções.</p>"
            "<p><strong>Analogia:</strong> O arquivo <code>.h</code> é o cardápio de um restaurante (mostra os pratos e preços), enquanto o <code>.c</code> é a cozinha fechada "
            "onde a receita é executada. O cliente lê o cardápio, mas não mexe diretamente nas panelas.</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP quase todo programa cabia em um único <code>main.c</code>; em ED I você compila módulos separados (<code>gcc -c ponto.c</code> e <code>gcc main.c ponto.o</code>) "
            "e protege o cabeçalho com <strong>include guards</strong> (<code>#ifndef</code>/<code>#define</code>/<code>#endif</code>) contra inclusões múltiplas.</p>"
        ),
        "language": "c",
        "code": """/* === ponto.h (Interface publica) === */
#ifndef PONTO_H
#define PONTO_H

typedef struct ponto Ponto; /* Tipo opaco: cliente nao ve os campos */

Ponto *ponto_criar(double x, double y);
void ponto_destruir(Ponto **p);
double ponto_distancia(const Ponto *a, const Ponto *b);

#endif

/* === ponto.c (Implementacao encapsulada) === */
#include <stdlib.h>
#include <math.h>
/* #include "ponto.h" */

struct ponto {
    double x;
    double y;
};

Ponto *ponto_criar(double x, double y) {
    Ponto *p = (Ponto *) malloc(sizeof(Ponto));
    if (p != NULL) {
        p->x = x;
        p->y = y;
    }
    return p;
}

void ponto_destruir(Ponto **p) {
    if (p != NULL && *p != NULL) {
        free(*p);
        *p = NULL;
    }
}

double ponto_distancia(const Ponto *a, const Ponto *b) {
    double dx = b->x - a->x;
    double dy = b->y - a->y;
    return sqrt(dx * dx + dy * dy);
}""",
        "logicSteps": [
            "O include guard (#ifndef PONTO_H ... #endif) garante que o cabeçalho seja processado apenas uma vez por unidade de tradução.",
            "Declarar typedef struct ponto Ponto; no .h cria um tipo incompleto: o cliente só pode declarar Ponto *p, sem acessar p->x nem fazer sizeof(Ponto).",
            "O arquivo ponto.c inclui ponto.h, define struct ponto completa e implementa os construtores, seletores e destrutores."
        ],
        "pitfall": (
            "Colocar definições de funções ou variáveis globais sem <code>extern</code> dentro do arquivo <code>.h</code> causa erro de <em>multiple definition</em> na linkedição "
            "quando dois arquivos <code>.c</code> incluem o mesmo cabeçalho."
        ),
        "memoryDiagram": {
            "caption": "Visibilidade entre unidades de compilação: main.c enxerga apenas o ponteiro Ponto *; ponto.c conhece o layout de bytes.",
            "cells": [
                {"idx": 0, "addr": "main.c", "val": "Ponto *p", "tag": "Tipo incompleto (só ponteiro)"},
                {"idx": 1, "addr": "ponto.c", "val": "sizeof=16B", "tag": "struct ponto { double x, y; }"},
                {"idx": 2, "addr": "linker", "val": "main.o + ponto.o", "tag": "Binário final ligado"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-2",
                "tabLabel": "Compilação Modular",
                "badge": "1D • Módulos",
                "title": "Etapas da construção modular .h / .c",
                "desc": "Veja como pré-processador, compilador e linker resolvem um TAD opaco.",
                "kind": "1d",
                "codeLines": [
                    "gcc -c ponto.c -o ponto.o",
                    "gcc -c main.c -o main.o",
                    "gcc main.o ponto.o -lm -o app"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ponto.o": "gerado", "struct ponto": "completa"},
                        "note": "ponto.c compila conhecendo o tamanho e os offsets de x e y.",
                        "cells": [
                            {"idx": 0, "addr": "ponto.h", "label": "Header", "val": "Protótipos", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "ponto.c", "label": "Fonte", "val": "ponto.o", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"main.o": "gerado", "Ponto*": "opaco"},
                        "note": "main.c compila usando apenas ponteiros Ponto * e chamadas de função.",
                        "cells": [
                            {"idx": 0, "addr": "main.c", "label": "Cliente", "val": "main.o", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "ponto.c", "label": "Fonte", "val": "ponto.o", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"app": "executável", "referencias": "resolvidas"},
                        "note": "O linker une main.o e ponto.o resolvendo os endereços das funções do TAD.",
                        "cells": [
                            {"idx": 0, "addr": "main.o", "label": "Main", "val": "ligado", "active": False, "ptrs": ["app"]},
                            {"idx": 1, "addr": "ponto.o", "label": "TAD", "val": "ligado", "active": True, "ptrs": ["app"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-1-3",
        "num": "1.3",
        "title": "Revisão de Ponteiros, &/* e Stack vs. Heap",
        "pdfRef": "Drozdek 4ª ed. Cap. 1 (1.4 Pointers, pp. 27-38)",
        "summary": "Revise o modelo de memória em C diferenciando variáveis automáticas na Stack (escopo de função) de blocos dinâmicos na Heap (tempo de vida controlado pelo programador).",
        "conceptHtml": (
            "<p>Para construir listas, pilhas e árvores em ED I, é essencial dominar onde cada dado nasce e morre: na <strong>Stack</strong> (pilha de execução), "
            "variáveis locais nascem na entrada da função e são destruídas automaticamente no <code>return</code>; na <strong>Heap</strong>, blocos persistem após o fim da função até um <code>free()</code> explícito.</p>"
            "<p><strong>Analogia:</strong> A Stack é como uma mesa de rascunho que é limpa automaticamente ao fim de cada tarefa; a Heap é um depósito alugado "
            "que guarda caixas entre tarefas diferentes, exigindo que você devolva a chave ao terminar.</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP você aprendeu <code>&amp;</code> (obter endereço) e <code>*</code> (desreferenciar). Agora em ED I, esse mecanismo permite que "
            "funções retornem novas estruturas criadas na Heap sem perder o endereço ao desempilhar o <em>stack frame</em>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

int *criar_inteiro_heap(int valor) {
    int *p = (int *) malloc(sizeof(int)); /* Vive na Heap */
    if (p != NULL) {
        *p = valor;
    }
    return p; /* Seguro: o bloco na Heap sobrevive ao return */
}

void dobrar_via_ponteiro(int *alvo) {
    if (alvo != NULL) {
        *alvo = (*alvo) * 2;
    }
}

int main(void) {
    int local = 10;              /* Stack */
    int *ptr_stack = &local;     /* Aponta para Stack */
    int *ptr_heap = criar_inteiro_heap(25); /* Aponta para Heap */

    dobrar_via_ponteiro(ptr_stack);
    dobrar_via_ponteiro(ptr_heap);

    printf("Stack=%d | Heap=%d\\n", local, *ptr_heap);
    free(ptr_heap);
    ptr_heap = NULL;
    return 0;
}""",
        "logicSteps": [
            "O operador & obtém o endereço inicial de um objeto; * acessa ou modifica o conteúdo naquele endereço.",
            "Variáveis locais (como local) residem na Stack e nunca devem ter seu endereço retornado após o encerramento da função.",
            "Blocos alocados na Heap sobrevivem ao retorno da função, permitindo retornar int * com segurança até serem liberados."
        ],
        "pitfall": (
            "Retornar o endereço de uma variável local da Stack (<code>int x = 5; return &amp;x;</code>) gera um <strong>dangling pointer</strong> (ponteiro pendente), "
            "pois o frame da função é invalidado no retorno."
        ),
        "memoryDiagram": {
            "caption": "Separação Stack vs. Heap durante a execução do main.",
            "cells": [
                {"idx": 0, "addr": "0x1000 (Stack)", "val": "20", "tag": "int local"},
                {"idx": 1, "addr": "0x1008 (Stack)", "val": "0x5000", "tag": "int *ptr_heap"},
                {"idx": 2, "addr": "0x5000 (Heap)", "val": "50", "tag": "bloco malloc(4)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-3",
                "tabLabel": "Stack vs Heap",
                "badge": "1D • Memória",
                "title": "Persistência na Heap após retorno de função",
                "desc": "Veja como ptr_heap mantém acesso válido a 0x5000 enquanto a Stack muda.",
                "kind": "1d",
                "codeLines": [
                    "int *ptr_heap = criar_inteiro_heap(25);",
                    "dobrar_via_ponteiro(ptr_heap);",
                    "free(ptr_heap); ptr_heap = NULL;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ptr_heap": "0x5000", "*ptr_heap": "25"},
                        "note": "criar_inteiro_heap retorna 0x5000; o bloco na Heap sobrevive.",
                        "cells": [
                            {"idx": 0, "addr": "0x1008", "label": "ptr_heap", "val": "0x5000", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x5000", "label": "*ptr_heap", "val": "25", "active": True, "ptrs": ["ptr_heap"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ptr_heap": "0x5000", "*ptr_heap": "50"},
                        "note": "dobrar_via_ponteiro altera diretamente o conteúdo em 0x5000 para 50.",
                        "cells": [
                            {"idx": 0, "addr": "0x1008", "label": "ptr_heap", "val": "0x5000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x5000", "label": "*ptr_heap", "val": "50", "active": True, "ptrs": ["ptr_heap"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ptr_heap": "NULL"},
                        "note": "free devolve 0x5000 ao sistema e ptr_heap é aterrado com NULL.",
                        "cells": [
                            {"idx": 0, "addr": "0x1008", "label": "ptr_heap", "val": "NULL", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x5000", "label": "Heap", "val": "LIVRE", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-1-4",
        "num": "1.4",
        "title": "Alocação Dinâmica (malloc, calloc, realloc, free)",
        "pdfRef": "Drozdek 4ª ed. Cap. 1 (1.4, pp. 27-38); Cormen 3ª ed. Cap. 10 (10.3, p. 206)",
        "summary": "Domine as quatro funções da biblioteca <stdlib.h> para requisitar, inicializar com zeros, redimensionar com segurança e liberar blocos dinâmicos na Heap.",
        "conceptHtml": (
            "<p>Estruturas de dados precisam crescer e encolher conforme a entrada do usuário. Em <code>&lt;stdlib.h&gt;</code>, <code>malloc(bytes)</code> reserva memória bruta com lixo; "
            "<code>calloc(qtd, tam)</code> reserva e zera todos os bits; <code>realloc(ptr, novo_tam)</code> redimensiona preservando o prefixo existente; e <code>free(ptr)</code> libera o bloco.</p>"
            "<p><strong>Analogia:</strong> <code>malloc</code> entrega uma sala vazia com móveis antigos (lixo); <code>calloc</code> entrega a sala faxinada (zeros); "
            "<code>realloc</code> muda você para uma sala maior copiando seus objetos se não houver espaço contíguo ao lado.</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP você usou vetores dinâmicos simples com <code>malloc</code>; em ED I o redimensionamento com <code>realloc</code> (dobrando a capacidade) "
            "é a base para implementar listas sequenciais e tabelas dinâmicas eficientes.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int cap = 2;
    int *v = (int *) calloc(cap, sizeof(int)); /* [0, 0] */
    if (v == NULL) return 1;

    v[0] = 10;
    v[1] = 20;

    /* Redimensionamento seguro com ponteiro temporario */
    int nova_cap = cap * 2;
    int *tmp = (int *) realloc(v, nova_cap * sizeof(int));
    if (tmp == NULL) {
        free(v); /* Evita leak caso realloc falhe */
        return 1;
    }
    v = tmp;
    v[2] = 30;
    v[3] = 40;

    printf("%d %d %d %d\\n", v[0], v[1], v[2], v[3]);
    free(v);
    v = NULL;
    return 0;
}""",
        "logicSteps": [
            "calloc(2, sizeof(int)) aloca 2 inteiros contíguos já zerados e exige checagem de retorno NULL.",
            "realloc pode mover o bloco para outro endereço caso não haja espaço livre adjacente, retornando o novo ponteiro.",
            "Usar um ponteiro auxiliar tmp preserva a referência original v caso realloc falhe e retorne NULL."
        ],
        "pitfall": (
            "Fazer <code>v = realloc(v, novo_tam);</code> diretamente: se <code>realloc</code> falhar e devolver <code>NULL</code>, "
            "o endereço antigo de <code>v</code> é sobrescrito e perdido, causando <strong>memory leak</strong>."
        ),
        "memoryDiagram": {
            "caption": "Expansão do vetor dinâmico na Heap de capacidade 2 para 4 com realloc.",
            "cells": [
                {"idx": 0, "addr": "0x6000", "val": "10", "tag": "v[0] (preservado)"},
                {"idx": 1, "addr": "0x6004", "val": "20", "tag": "v[1] (preservado)"},
                {"idx": 2, "addr": "0x6008", "val": "30", "tag": "v[2] (novo)"},
                {"idx": 3, "addr": "0x600C", "val": "40", "tag": "v[3] (novo)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-4",
                "tabLabel": "Ciclo Heap",
                "badge": "1D • Alocação",
                "title": "calloc seguido de realloc seguro",
                "desc": "Acompanhe a mudança de endereço e a preservação dos elementos após realloc.",
                "kind": "1d",
                "codeLines": [
                    "int *v = calloc(2, sizeof(int));",
                    "v[0] = 10; v[1] = 20;",
                    "int *tmp = realloc(v, 4 * sizeof(int)); v = tmp;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"v": "0x5100", "cap": "2"},
                        "note": "calloc reserva 8 bytes em 0x5100 e inicializa todos com 0.",
                        "cells": [
                            {"idx": 0, "addr": "0x5100", "label": "v[0]", "val": "0", "active": True, "ptrs": ["v"]},
                            {"idx": 1, "addr": "0x5104", "label": "v[1]", "val": "0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"v": "0x5100", "v[0]": "10", "v[1]": "20"},
                        "note": "Elementos iniciais são gravados no bloco antigo.",
                        "cells": [
                            {"idx": 0, "addr": "0x5100", "label": "v[0]", "val": "10", "active": False, "ptrs": ["v"]},
                            {"idx": 1, "addr": "0x5104", "label": "v[1]", "val": "20", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"v": "0x6000", "cap": "4"},
                        "note": "realloc realoca em 0x6000, copia 10 e 20 e disponibiliza mais 2 posições.",
                        "cells": [
                            {"idx": 0, "addr": "0x6000", "label": "v[0]", "val": "10", "active": False, "ptrs": ["v"]},
                            {"idx": 1, "addr": "0x6004", "label": "v[1]", "val": "20", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x6008", "label": "v[2]", "val": "LIXO", "active": True, "ptrs": []},
                            {"idx": 3, "addr": "0x600C", "label": "v[3]", "val": "LIXO", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-1-5",
        "num": "1.5",
        "title": "Structs Dinâmicas e Operador Seta (->) para Nós",
        "pdfRef": "Cormen 3ª ed. Cap. 10 (10.3, pp. 206-209)",
        "summary": "Aprenda a declarar structs autorreferenciadas alocadas dinamicamente e a encadear nós na Heap usando ponteiros e o operador seta (->).",
        "conceptHtml": (
            "<p>Listas ligadas, pilhas dinâmicas, filas e árvores nascem de um único bloco construtor: o <strong>nó</strong> (<em>node</em>), uma <code>struct</code> autorreferenciada "
            "que guarda um dado e um ponteiro para a própria estrutura (<code>struct no *prox;</code>). Como manipulamos nós por ponteiros retornados por <code>malloc</code>, "
            "o acesso aos campos usa o operador seta <code>p-&gt;campo</code>, equivalente a <code>(*p).campo</code>.</p>"
            "<p><strong>Analogia:</strong> Cada nó é um vagão de trem acoplado ao próximo por um engate (<code>prox</code>); o último vagão aponta para <code>NULL</code> (fim da linha).</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP você usou <code>p-&gt;nota</code> em registros isolados; em ED I o campo <code>prox</code> transforma registros soltos em cadeias dinâmicas de tamanho arbitrário.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct no {
    int dado;
    struct no *prox;
} No;

No *criar_no(int valor) {
    No *novo = (No *) malloc(sizeof(No));
    if (novo != NULL) {
        novo->dado = valor;
        novo->prox = NULL;
    }
    return novo;
}

int main(void) {
    No *primeiro = criar_no(10);
    No *segundo = criar_no(20);
    primeiro->prox = segundo; /* Encadeia 10 -> 20 -> NULL */

    No *atual = primeiro;
    while (atual != NULL) {
        printf("%d -> ", atual->dado);
        atual = atual->prox;
    }
    printf("NULL\\n");

    free(segundo);
    free(primeiro);
    return 0;
}""",
        "logicSteps": [
            "A struct precisa de uma tag (struct no) antes do typedef para poder declarar o ponteiro struct no *prox internamente.",
            "criar_no aloca sizeof(No) bytes na Heap, inicializa dado e sempre aterra prox com NULL.",
            "Ligar primeiro->prox = segundo conecta os dois nós; um ponteiro cursor atual percorre a cadeia usando atual = atual->prox."
        ],
        "pitfall": (
            "Escrever <code>struct no prox;</code> (sem asterisco) dentro da própria definição: em C isso é impossível porque exigiria tamanho infinito de memória. "
            "Outro erro clássico é tentar escrever <code>*p.dado</code> em vez de <code>(*p).dado</code> ou <code>p-&gt;dado</code>."
        ),
        "memoryDiagram": {
            "caption": "Dois nós na Heap encadeados pelo ponteiro prox.",
            "cells": [
                {"idx": 0, "addr": "0x7000", "val": "10 | 0x7020", "tag": "No *primeiro"},
                {"idx": 1, "addr": "0x7020", "val": "20 | NULL", "tag": "No *segundo"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-5",
                "tabLabel": "Nós na Heap",
                "badge": "1D • Encadeamento",
                "title": "Criação, ligação e percurso de nós",
                "desc": "Veja o cursor atual caminhando de 0x7000 até 0x7020 e NULL.",
                "kind": "1d",
                "codeLines": [
                    "No *primeiro = criar_no(10); No *segundo = criar_no(20);",
                    "primeiro->prox = segundo;",
                    "No *atual = primeiro; atual = atual->prox;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"primeiro": "0x7000", "segundo": "0x7020"},
                        "note": "Dois nós isolados nascem na Heap com prox = NULL.",
                        "cells": [
                            {"idx": 0, "addr": "0x7000", "label": "no1", "val": "10 | NULL", "active": True, "ptrs": ["primeiro"]},
                            {"idx": 1, "addr": "0x7020", "label": "no2", "val": "20 | NULL", "active": True, "ptrs": ["segundo"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"primeiro->prox": "0x7020", "segundo->prox": "NULL"},
                        "note": "primeiro->prox passa a armazenar o endereço de segundo (0x7020).",
                        "cells": [
                            {"idx": 0, "addr": "0x7000", "label": "no1", "val": "10 | 0x7020", "active": True, "ptrs": ["primeiro"]},
                            {"idx": 1, "addr": "0x7020", "label": "no2", "val": "20 | NULL", "active": False, "ptrs": ["segundo"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"atual": "0x7020", "atual->dado": "20"},
                        "note": "atual inicia em 0x7000 e avança via atual->prox para 0x7020.",
                        "cells": [
                            {"idx": 0, "addr": "0x7000", "label": "no1", "val": "10 | 0x7020", "active": False, "ptrs": ["primeiro"]},
                            {"idx": 1, "addr": "0x7020", "label": "no2", "val": "20 | NULL", "active": True, "ptrs": ["segundo", "atual"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-1-6",
        "num": "1.6",
        "title": "Análise de Algoritmos e Modelo de Custo",
        "pdfRef": "Ziviani Cap. 1 (1.3, pp. 10-32); Cormen 3ª ed. Cap. 2 (2.2, pp. 30-35)",
        "summary": "Compreenda por que analisamos algoritmos contando operações elementares no modelo RAM em função do tamanho n da entrada, em vez de apenas cronometrar segundos.",
        "conceptHtml": (
            "<p>Medir o tempo de execução com um relógio depende da CPU, do compilador, da carga do sistema e da linguagem. Para comparar algoritmos de forma justa e universal, "
            "usamos o <strong>modelo RAM (Random Access Machine)</strong>: cada operação primitiva (atribuição, soma, comparação, acesso indexado) custa tempo constante <code>c</code>, "
            "e expressamos o custo total <code>T(n)</code> como função do tamanho da entrada <code>n</code>.</p>"
            "<p><strong>Analogia:</strong> Medir algoritmos em segundos é como medir a distância entre cidades pelo tempo de viagem sem considerar se você foi a pé ou de avião; "
            "contar operações elementares é medir a distância real em quilômetros.</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP sua preocupação era fazer o código produzir a resposta correta; em ED I passamos a perguntar quanto <code>T(n)</code> cresce quando <code>n</code> passa de 10 para 10 milhões.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

/* Modelo de custo: contar comparacoes/operacoes em funcao de n */
int encontrar_maximo(const int v[], int n, int *ops) {
    int max = v[0]; /* Custo 1 (executado 1 vez) */
    *ops = 0;

    for (int i = 1; i < n; i++) { /* Executa (n - 1) iteracoes */
        (*ops)++;                 /* 1 comparacao por iteracao */
        if (v[i] > max) {
            max = v[i];
        }
    }
    return max; /* T(n) = c1 + c2*(n - 1) -> linear em n */
}

int main(void) {
    int v[5] = {7, 2, 19, 4, 11};
    int ops = 0;
    int m = encontrar_maximo(v, 5, &ops);
    printf("Max=%d | Comparacoes=%d (n-1)\\n", m, ops);
    return 0;
}""",
        "logicSteps": [
            "No modelo RAM, instruções simples (acesso a vetor, aritmética, desvios) executam sequencialmente em custo unitário constante.",
            "Identificamos a operação dominante (ex.: comparação v[i] > max) e contamos quantas vezes ela executa para uma entrada de tamanho n.",
            "O polinômio de custo T(n) = a*n + b revela como o tempo escala independentemente do hardware específico."
        ],
        "pitfall": (
            "Achar que duas funções com tempos experimentais parecidos para <code>n = 20</code> têm a mesma escalabilidade: para entradas pequenas, constantes ocultas dominam; "
            "as diferenças estruturais aparecem quando <code>n</code> cresce."
        ),
        "memoryDiagram": {
            "caption": "Contagem de comparações da busca do máximo para n=5 elementos.",
            "cells": [
                {"idx": 0, "addr": "i=1", "val": "2 > 7 (F)", "tag": "comp #1"},
                {"idx": 1, "addr": "i=2", "val": "19 > 7 (V)", "tag": "comp #2 (max=19)"},
                {"idx": 2, "addr": "i=3", "val": "4 > 19 (F)", "tag": "comp #3"},
                {"idx": 3, "addr": "i=4", "val": "11 > 19 (F)", "tag": "comp #4 (total=n-1)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-6",
                "tabLabel": "Modelo RAM",
                "badge": "1D • Contagem",
                "title": "Contando comparações em T(n) = n - 1",
                "desc": "Acompanhe o contador ops crescendo linearmente a cada passo do laço.",
                "kind": "1d",
                "codeLines": [
                    "max = v[0]; ops = 0;",
                    "i=1: ops++; if (v[1] > max) ...",
                    "i=2: ops++; max = v[2];"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"max": "7", "ops": "0", "n": "5"},
                        "note": "Inicialização O(1): max começa com v[0] = 7 e 0 comparações.",
                        "cells": [
                            {"idx": 0, "addr": "v[0]", "label": "0", "val": "7", "active": True, "ptrs": ["max"]},
                            {"idx": 1, "addr": "v[1]", "label": "1", "val": "2", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "v[2]", "label": "2", "val": "19", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"max": "7", "ops": "1", "i": "1"},
                        "note": "1ª comparação (2 > 7 é falsa); ops=1, max permanece 7.",
                        "cells": [
                            {"idx": 0, "addr": "v[0]", "label": "0", "val": "7", "active": False, "ptrs": ["max"]},
                            {"idx": 1, "addr": "v[1]", "label": "1", "val": "2", "active": True, "ptrs": ["i"]},
                            {"idx": 2, "addr": "v[2]", "label": "2", "val": "19", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"max": "19", "ops": "2", "i": "2"},
                        "note": "2ª comparação (19 > 7 é verdadeira); ops=2 e max atualiza para 19.",
                        "cells": [
                            {"idx": 0, "addr": "v[0]", "label": "0", "val": "7", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "v[1]", "label": "1", "val": "2", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "v[2]", "label": "2", "val": "19", "active": True, "ptrs": ["i", "max"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-1-7",
        "num": "1.7",
        "title": "Notação Assintótica: Big-O (O), Ômega (Ω) e Teta (Θ)",
        "pdfRef": "Cormen 3ª ed. Cap. 3 (3.1, pp. 47-54); Drozdek 4ª ed. Cap. 2 (2.2-2.4, pp. 70-74); Ziviani Cap. 1 (1.3.1, pp. 33-43)",
        "summary": "Aprenda a formalizar limites assintóticos de crescimento: O (limite superior), Ω (limite inferior) e Θ (limite justo/exato a menos de constantes).",
        "conceptHtml": (
            "<p>Para classificar funções de custo <code>f(n)</code> quando <code>n → ∞</code>, ignoramos constantes multiplicativas e termos de menor ordem:</p>"
            "<p>• <strong>Big-O:</strong> <code>f(n) = O(g(n))</code> se existem constantes <code>c &gt; 0</code> e <code>n₀ ≥ 1</code> tais que <code>0 ≤ f(n) ≤ c·g(n)</code> para todo <code>n ≥ n₀</code> (limite assintótico <strong>superior</strong>).<br>"
            "• <strong>Ômega:</strong> <code>f(n) = Ω(g(n))</code> se <code>f(n) ≥ c·g(n)</code> para todo <code>n ≥ n₀</code> (limite assintótico <strong>inferior</strong>).<br>"
            "• <strong>Teta:</strong> <code>f(n) = Θ(g(n))</code> se e somente se <code>f(n) = O(g(n))</code> e <code>f(n) = Ω(g(n))</code> (limite assintótico <strong>justo</strong>).</p>"
            "<p><strong>Analogia:</strong> Pense em faixas de preço: <code>O</code> diz 'custa no máximo tanto', <code>Ω</code> diz 'custa pelo menos tanto', e <code>Θ</code> crava a ordem exata de crescimento.</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP contávamos passos de cabeça; agora você justifica formalmente por que <code>3n² + 5n + 10</code> pertence a <code>Θ(n²)</code> (e também a <code>O(n²)</code> e <code>O(n³)</code>).</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

/* Exemplo: f(n) = 3*n + 4 pertence a Theta(n)
   Prova para O(n): 3n + 4 <= 4n para todo n >= 4 (c = 4, n0 = 4)
   Prova para Omega(n): 3n + 4 >= 3n para todo n >= 1 (c = 3, n0 = 1) */
int main(void) {
    for (int n = 1; n <= 6; n++) {
        int fn = 3 * n + 4;
        int upper = 4 * n;
        int lower = 3 * n;
        printf("n=%d | 3n=%d <= f(n)=%d <= 4n=%d\\n", n, lower, fn, upper);
    }
    return 0;
}""",
        "logicSteps": [
            "Descarte constantes multiplicativas e termos de menor grau: em 5n² + 20n + 100, o termo dominante é n².",
            "Big-O (O) estabelece um teto: toda função em Θ(n) também é O(n) e até O(n²), embora O(n) seja mais informativo.",
            "Para provar f(n) = Θ(g(n)), basta exibir constantes c1, c2 > 0 e n0 tais que c1*g(n) <= f(n) <= c2*g(n) para n >= n0."
        ],
        "pitfall": (
            "Confundir <strong>Big-O</strong> com <strong>pior caso</strong>! Notação assintótica (<code>O</code>, <code>Ω</code>, <code>Θ</code>) descreve o crescimento de uma função matemática; "
            "você pode usar <code>Θ</code> para o pior caso E também para o melhor caso (ex.: Insertion Sort tem melhor caso <code>Θ(n)</code> e pior caso <code>Θ(n²)</code>)."
        ),
        "memoryDiagram": {
            "caption": "Verificação numérica de c1*n <= 3n + 4 <= c2*n com c1=3, c2=4 a partir de n0=4.",
            "cells": [
                {"idx": 0, "addr": "n=2", "val": "6 <= 10 <= 8 (F)", "tag": "Antes de n0"},
                {"idx": 1, "addr": "n=4", "val": "12 <= 16 <= 16 (V)", "tag": "Ponto n0=4"},
                {"idx": 2, "addr": "n=6", "val": "18 <= 22 <= 24 (V)", "tag": "Para todo n>=4"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-7",
                "tabLabel": "Limites O/Ω/Θ",
                "badge": "1D • Assintótica",
                "title": "Encontrando o ponto de corte n0",
                "desc": "Observe quando 4n alcança e ultrapassa 3n + 4.",
                "kind": "1d",
                "codeLines": [
                    "n = 2: f(n) = 10, c2*g(n) = 8",
                    "n = 4: f(n) = 16, c2*g(n) = 16",
                    "n = 5: f(n) = 19, c2*g(n) = 20"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "2", "f(n)": "10", "4n": "8"},
                        "note": "Em n=2, f(n) ainda é maior que 4n; esse n está antes de n0.",
                        "cells": [
                            {"idx": 0, "addr": "n=2", "label": "f(2)", "val": "10", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "n=2", "label": "4*2", "val": "8", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"n": "4", "f(n)": "16", "4n": "16"},
                        "note": "Em n0=4 ocorre a igualdade f(4) = 16 <= 4*4 = 16.",
                        "cells": [
                            {"idx": 0, "addr": "n=4", "label": "f(4)", "val": "16", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "n=4", "label": "4*4", "val": "16", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"n": "5", "f(n)": "19", "4n": "20"},
                        "note": "Para todo n >= 4, 3n <= 3n + 4 <= 4n permanece verdadeiro.",
                        "cells": [
                            {"idx": 0, "addr": "n=5", "label": "f(5)", "val": "19", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "n=5", "label": "4*5", "val": "20", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-1-8",
        "num": "1.8",
        "title": "Classes de Complexidade (O(1), O(log n), O(n), O(n log n), O(n²), O(2^n))",
        "pdfRef": "Ziviani Cap. 1 (1.3.2, pp. 44-54); Drozdek 4ª ed. Cap. 2 (2.6, pp. 75-77)",
        "summary": "Compare as principais ordens de grandeza de complexidade de tempo e entenda o impacto prático de cada classe quando n cresce para milhares ou milhões.",
        "conceptHtml": (
            "<p>A hierarquia clássica de crescimento em ED I é: <code>O(1) &lt; O(log n) &lt; O(n) &lt; O(n log n) &lt; O(n²) &lt; O(n³) &lt; O(2^n) &lt; O(n!)</code>. "
            "Para <code>n = 1.000.000</code>: <code>O(1)</code> faz ~1 passo; <code>O(log₂ n)</code> faz ~20 passos; <code>O(n)</code> faz 10⁶ passos; "
            "<code>O(n log n)</code> faz ~2·10⁷ passos; já <code>O(n²)</code> faz 10¹² passos (minutos/horas) e <code>O(2^n)</code> é intratável.</p>"
            "<p><strong>Analogia:</strong> <code>O(1)</code> é pegar um livro na mesa; <code>O(log n)</code> é abrir um dicionário no meio; <code>O(n)</code> é folhear página por página; "
            "<code>O(n²)</code> é comparar cada pessoa de uma sala com todas as outras.</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP dois <code>for</code> aninhados de <code>0..n</code> pareciam inofensivos para vetores de 10 posições; em ED I você reconhece imediatamente esse padrão como <code>O(n²)</code> e busca alternativas <code>O(n log n)</code> ou <code>O(n)</code>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

/* O(1): acesso direto */
int primeiro_elemento(const int v[]) {
    return v[0];
}

/* O(log n): divisao sucessiva por 2 */
int passos_log(int n) {
    int passos = 0;
    while (n > 1) {
        n = n / 2;
        passos++;
    }
    return passos;
}

/* O(n^2): pares (i, j) com dois lacos dependentes de n */
long long contar_pares(int n) {
    long long c = 0;
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            c++;
        }
    }
    return c; /* n*(n-1)/2 -> Theta(n^2) */
}

int main(void) {
    int v[3] = {10, 20, 30};
    printf("O(1)=%d | O(log 1024)=%d | O(n^2 para 100)=%lld\\n",
           primeiro_elemento(v), passos_log(1024), contar_pares(100));
    return 0;
}""",
        "logicSteps": [
            "O(1) não depende do tamanho n da entrada (ex.: acesso v[k], empilhar em pilha encadeada).",
            "O(log n) aparece quando cada passo reduz o problema por um fator constante (ex.: dividir por 2 na pesquisa binária).",
            "O(n²) surge tipicamente em dois laços aninhados sobre n, mesmo quando o interno vai de i+1 até n (soma de PA = n(n-1)/2)."
        ],
        "pitfall": (
            "Pensar que um laço triangular <code>for (j = i + 1; j &lt; n; j++)</code> é <code>O(n)</code>: a soma <code>(n-1) + (n-2) + ... + 1 = n(n-1)/2</code> "
            "ainda tem grau quadrático <code>Θ(n²)</code>."
        ),
        "memoryDiagram": {
            "caption": "Comparação de operações aproximadas para n = 1.024 elementos.",
            "cells": [
                {"idx": 0, "addr": "O(1)", "val": "1 op", "tag": "Constante"},
                {"idx": 1, "addr": "O(log n)", "val": "10 ops", "tag": "Logarítmica"},
                {"idx": 2, "addr": "O(n)", "val": "1.024 ops", "tag": "Linear"},
                {"idx": 3, "addr": "O(n log n)", "val": "10.240 ops", "tag": "Linearítmica"},
                {"idx": 4, "addr": "O(n^2)", "val": "1.048.576 ops", "tag": "Quadrática"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-8",
                "tabLabel": "Crescimento Log vs N²",
                "badge": "1D • Classes",
                "title": "Redução por metade em O(log n)",
                "desc": "Observe n caindo exponencialmente (8 -> 4 -> 2 -> 1) em apenas 3 passos.",
                "kind": "1d",
                "codeLines": [
                    "n = 8; passos = 0;",
                    "n = n / 2; passos++;",
                    "n = n / 2; passos++;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "8", "passos": "0"},
                        "note": "Início com n = 8.",
                        "cells": [
                            {"idx": 0, "addr": "estado", "label": "n", "val": "8", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "cont", "label": "passos", "val": "0", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"n": "4", "passos": "1"},
                        "note": "1ª divisão reduz metade da entrada: n = 4.",
                        "cells": [
                            {"idx": 0, "addr": "estado", "label": "n", "val": "4", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "cont", "label": "passos", "val": "1", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"n": "2", "passos": "2"},
                        "note": "2ª divisão leva n para 2; mais 1 passo atinge n = 1 (log2(8) = 3).",
                        "cells": [
                            {"idx": 0, "addr": "estado", "label": "n", "val": "2", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "cont", "label": "passos", "val": "2", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-1-9",
        "num": "1.9",
        "title": "Melhor Caso, Caso Médio e Pior Caso",
        "pdfRef": "Drozdek 4ª ed. Cap. 2 (2.8, pp. 79-82); Cormen 3ª ed. Cap. 2 (2.2, pp. 30-35)",
        "summary": "Entenda como a disposição dos dados de entrada altera o tempo de um mesmo algoritmo e por que o pior caso serve como garantia de desempenho.",
        "conceptHtml": (
            "<p>Para um mesmo tamanho <code>n</code>, entradas diferentes podem exigir quantidades distintas de passos. Por isso analisamos três cenários:<br>"
            "• <strong>Melhor caso:</strong> entrada mais favorável possível para tamanho <code>n</code> (ex.: elemento buscado está em <code>v[0]</code>, <code>O(1)</code>).<br>"
            "• <strong>Caso médio:</strong> valor esperado considerando uma distribuição de probabilidade das entradas (ex.: busca linear bem-sucedida uniforme faz <code>(n+1)/2 = Θ(n)</code> comparações).<br>"
            "• <strong>Pior caso:</strong> limite máximo de passos para qualquer entrada de tamanho <code>n</code> (garantia de contrato).</p>"
            "<p><strong>Analogia:</strong> Ao procurar as chaves no bolso da mochila, no melhor caso você acerta no 1º bolso; na média, olha metade dos bolsos; no pior caso, só acha no último (ou não estão lá).</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP você já usava <code>break</code> ao achar um valor; em ED I você quantifica o impacto dessa saída antecipada nos três cenários.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

/* Busca sequencial: ilustra melhor, medio e pior caso */
int busca_linear(const int v[], int n, int chave, int *comps) {
    *comps = 0;
    for (int i = 0; i < n; i++) {
        (*comps)++;
        if (v[i] == chave) {
            return i; /* Melhor caso: i == 0 -> 1 comparacao = O(1) */
        }
    }
    return -1; /* Pior caso: nao encontrado -> n comparacoes = O(n) */
}

int main(void) {
    int v[5] = {10, 20, 30, 40, 50};
    int c1, c2;
    busca_linear(v, 5, 10, &c1); /* Melhor caso: 1 comp */
    busca_linear(v, 5, 99, &c2); /* Pior caso: 5 comps */
    printf("Melhor=%d | Pior=%d\\n", c1, c2);
    return 0;
}""",
        "logicSteps": [
            "O melhor caso ocorre na configuração de menor trabalho possível (mas não dá garantia geral para entradas arbitrárias).",
            "O pior caso determina o teto de tempo que o algoritmo jamais ultrapassará para qualquer entrada de tamanho n.",
            "O caso médio pondera cada cenário pela probabilidade de ocorrência (ex.: soma de 1..n dividida por n resulta em (n+1)/2 = Θ(n))."
        ],
        "pitfall": (
            "Relatar a complexidade geral de um algoritmo usando seu <strong>melhor caso</strong> (por exemplo, afirmar que busca sequencial é <code>O(1)</code>). "
            "Na engenharia de software, a referência padrão sem qualificadores é quase sempre o <strong>pior caso</strong>."
        ),
        "memoryDiagram": {
            "caption": "Busca sequencial em vetor de 5 posições nos três cenários.",
            "cells": [
                {"idx": 0, "addr": "Melhor", "val": "v[0] == 10", "tag": "1 comp -> O(1)"},
                {"idx": 1, "addr": "Médio", "val": "v[2] == 30", "tag": "(n+1)/2 = 3 -> Θ(n)"},
                {"idx": 2, "addr": "Pior", "val": "chave=99", "tag": "n = 5 comps -> Θ(n)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-9",
                "tabLabel": "3 Cenários",
                "badge": "1D • Casos",
                "title": "Comparando melhor e pior caso na busca",
                "desc": "Veja como a posição da chave muda radicalmente a contagem de comparações.",
                "kind": "1d",
                "codeLines": [
                    "Melhor: chave = 10 -> compara v[0], retorna 0",
                    "Medio: chave = 30 -> compara v[0..2], retorna 2",
                    "Pior: chave = 99 -> compara v[0..4], retorna -1"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"chave": "10", "comps": "1", "ret": "0"},
                        "note": "Melhor caso: acha logo no índice 0 (1 comparação).",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "v[0]", "val": "10", "active": True, "ptrs": ["achou"]},
                            {"idx": 1, "addr": "1", "label": "v[1]", "val": "20", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "v[2]", "val": "30", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"chave": "30", "comps": "3", "ret": "2"},
                        "note": "Caso médio típico: percorre aproximadamente metade do vetor (3 comparações).",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "v[0]", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "v[1]", "val": "20", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "v[2]", "val": "30", "active": True, "ptrs": ["achou"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"chave": "99", "comps": "5", "ret": "-1"},
                        "note": "Pior caso: percorre todas as n=5 posições sem sucesso.",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "v[0..3]", "val": "...", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "4", "label": "v[4]", "val": "50", "active": True, "ptrs": ["fim"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-1-10",
        "num": "1.10",
        "title": "Análise de Laços e Recorrências Simples (Teorema Mestre intro)",
        "pdfRef": "Drozdek 4ª ed. Cap. 2 (2.7, pp. 77-79); Cormen 3ª ed. Cap. 4 (4.3-4.5, pp. 80-90)",
        "summary": "Aprenda a calcular a complexidade de laços sequenciais, aninhados e multiplicativos, além de resolver recorrências de divisão e conquista pelo Teorema Mestre.",
        "conceptHtml": (
            "<p>Para laços iterativos: blocos sequenciais <strong>somam</strong> custos (<code>O(A) + O(B) = O(max(A, B))</code>), e laços aninhados <strong>multiplicam</strong> "
            "(se o passo for <code>i++</code>, conta-se linearmente; se o passo for <code>i *= 2</code>, o laço executa <code>O(log n)</code> vezes).</p>"
            "<p>Para algoritmos recursivos do tipo <code>T(n) = a·T(n/b) + f(n)</code> (<code>a ≥ 1, b &gt; 1</code>), comparamos <code>f(n)</code> com a folha crítica <code>n^(log_b a)</code> pelo <strong>Teorema Mestre</strong>:<br>"
            "1. Se <code>f(n)</code> cresce polinomialmente menor que <code>n^(log_b a)</code> → <code>T(n) = Θ(n^(log_b a))</code>.<br>"
            "2. Se <code>f(n) = Θ(n^(log_b a))</code> → <code>T(n) = Θ(n^(log_b a) · log n)</code> (ex.: Merge Sort: <code>T(n) = 2T(n/2) + Θ(n) → Θ(n log n)</code>).<br>"
            "3. Se <code>f(n)</code> domina regularmente → <code>T(n) = Θ(f(n))</code>.</p>"
            "<p><strong>Analogia:</strong> Na árvore de recursão, ou o trabalho pesado fica nas folhas (caso 1), ou divide-se igualmente em cada andar (caso 2), ou fica concentrado na raiz (caso 3).</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP você já escreveu funções recursivas simples como fatorial <code>T(n) = T(n-1) + O(1) = Θ(n)</code>; agora o Teorema Mestre resolve divisões por <code>b</code> em segundos.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

/* Laco externo O(n) com laco interno multiplicativo O(log n) -> O(n log n) */
int contar_n_log_n(int n) {
    int total = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 1; j < n; j = j * 2) {
            total++;
        }
    }
    return total;
}

/* Recorrencia da busca binaria: T(n) = T(n/2) + O(1)
   a=1, b=2 -> n^(log_2 1) = n^0 = 1 -> Caso 2 -> Theta(log n) */
int rec_binaria(int n) {
    if (n <= 1) return 1;
    return 1 + rec_binaria(n / 2);
}

int main(void) {
    printf("Iterativo n*log(n) para n=16: %d ops\\n", contar_n_log_n(16));
    printf("Profundidade T(n)=T(n/2)+1 para n=16: %d\\n", rec_binaria(16));
    return 0;
}""",
        "logicSteps": [
            "Laços com passo multiplicativo (j *= 2) executam log₂(n) vezes; aninhados dentro de um laço de 0..n geram O(n log n).",
            "Na recorrência T(n) = a*T(n/b) + f(n), calcule n^(log_b a) para determinar quem domina a árvore de recursão.",
            "Exemplos essenciais: T(n) = T(n/2) + 1 -> Θ(log n); T(n) = 2T(n/2) + n -> Θ(n log n); T(n) = T(n-1) + n -> Θ(n²)."
        ],
        "pitfall": (
            "Aplicar o Teorema Mestre diretamente a recorrências com subtração como <code>T(n) = T(n - 1) + 1</code>! "
            "O Teorema Mestre exige divisão por fator <code>b &gt; 1</code> (<code>n / b</code>); para <code>n - 1</code>, usa-se expansão/iteração ou substituição."
        ),
        "memoryDiagram": {
            "caption": "Três casos do Teorema Mestre para T(n) = aT(n/b) + f(n) comparando f(n) com n^(log_b a).",
            "cells": [
                {"idx": 0, "addr": "T(n)=T(n/2)+1", "val": "n^0=1 == f(n)", "tag": "Caso 2 -> Θ(log n)"},
                {"idx": 1, "addr": "T(n)=2T(n/2)+n", "val": "n^1=n == f(n)", "tag": "Caso 2 -> Θ(n log n)"},
                {"idx": 2, "addr": "T(n)=4T(n/2)+n", "val": "n^2 > n", "tag": "Caso 1 -> Θ(n²)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-10",
                "tabLabel": "Laço & Recorrência",
                "badge": "1D • Recorrência",
                "title": "Expansão de T(n) = T(n/2) + 1 para n = 16",
                "desc": "Veja cada chamada recursiva reduzindo o problema pela metade até a base.",
                "kind": "1d",
                "codeLines": [
                    "rec_binaria(16) -> 1 + rec_binaria(8)",
                    "rec_binaria(8)  -> 1 + rec_binaria(4)",
                    "rec_binaria(4)  -> 1 + rec_binaria(2) -> ... -> 1"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "16", "nivel": "0", "custo_local": "1"},
                        "note": "Raiz com n=16 consome O(1) e chama subproblema de tamanho 8.",
                        "cells": [
                            {"idx": 0, "addr": "nível 0", "label": "T(16)", "val": "1 + T(8)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"n": "8", "nivel": "1", "soma": "2"},
                        "note": "Nível 1 com n=8 soma +1 e chama T(4).",
                        "cells": [
                            {"idx": 0, "addr": "nível 0", "label": "T(16)", "val": "1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "nível 1", "label": "T(8)", "val": "1 + T(4)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"n": "1", "altura": "4", "total": "5"},
                        "note": "São log₂(16) + 1 = 5 níveis de custo O(1) cada, totalizando Θ(log n).",
                        "cells": [
                            {"idx": 0, "addr": "nível 0", "label": "T(16)", "val": "1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "nível 1", "label": "T(8)", "val": "1", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "nível 2..4", "label": "T(4..1)", "val": "3", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-1-11",
        "num": "1.11",
        "title": "Complexidade de Espaço e Complexidade Amortizada (noção)",
        "pdfRef": "Drozdek 4ª ed. Cap. 2 (2.9, pp. 82-86); Cormen 3ª ed. Cap. 17 (17.1, pp. 375-378)",
        "summary": "Avalie o consumo adicional de memória RAM (espaço auxiliar) e entenda por que operações caras eventuais podem ter custo médio O(1) amortizado.",
        "conceptHtml": (
            "<p>A <strong>complexidade de espaço</strong> mede quanta memória extra (além da entrada) o algoritmo utiliza: algoritmos <em>in-place</em> usam <code>O(1)</code> de espaço auxiliar; "
            "já duplicar um vetor ou manter uma pilha recursiva de profundidade <code>n</code> usa <code>O(n)</code> de espaço.</p>"
            "<p>A <strong>complexidade amortizada</strong> analisa uma sequência de <code>m</code> operações seguidas. Em um vetor dinâmico que dobra de capacidade ao encher (<code>1, 2, 4, 8, ..., n</code>): "
            "a maioria das inserções custa <code>O(1)</code>, e as raras expansões custam <code>O(k)</code>. Somando tudo: <code>n + (1 + 2 + 4 + ... + n) &lt; 3n</code>, logo o custo amortizado é <code>O(1)</code> por inserção!</p>"
            "<p><strong>Analogia:</strong> Você paga R$ 1 por café todos os dias e, a cada 100 cafés, gasta R$ 50 trocando o filtro da máquina: na média amortizada ao longo do ano, cada café custa apenas R$ 1,50.</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP você aumentava um vetor com <code>cap + 1</code> a cada inserção; em ED I você descobre que aumentar de 1 em 1 custa <code>O(n²)</code> no total, enquanto dobrar a capacidade cai para <code>O(1)</code> amortizado.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int *dados;
    int tam;
    int cap;
    long long copias_totais;
} VetorDin;

void inserir_dobrando(VetorDin *vd, int x) {
    if (vd->tam == vd->cap) {
        int nova_cap = vd->cap * 2;
        int *novo = (int *) malloc(nova_cap * sizeof(int));
        for (int i = 0; i < vd->tam; i++) {
            novo[i] = vd->dados[i];
            vd->copias_totais++;
        }
        free(vd->dados);
        vd->dados = novo;
        vd->cap = nova_cap;
    }
    vd->dados[vd->tam++] = x;
}

int main(void) {
    VetorDin vd = {(int *) malloc(sizeof(int)), 0, 1, 0};
    for (int i = 1; i <= 8; i++) inserir_dobrando(&vd, i * 10);
    printf("Tam=%d Cap=%d Copias=%lld (O(1) amortizado)\\n",
           vd.tam, vd.cap, vd.copias_totais);
    free(vd.dados);
    return 0;
}""",
        "logicSteps": [
            "Espaço auxiliar O(1) significa que não alocamos vetores proporcionais a n nem criamos O(n) frames na pilha de recursão.",
            "Se a expansão somar +1 posição por vez, n inserções fazem 1 + 2 + ... + (n-1) = Θ(n²) cópias.",
            "Dobrando a capacidade (fator 2), o somatório geométrico de cópias para n inserções é menor que 2n, garantindo custo amortizado O(1) por inserção."
        ],
        "pitfall": (
            "Confundir <strong>análise amortizada</strong> com <strong>caso médio probabilístico</strong>: a análise amortizada NÃO depende de entradas aleatórias — "
            "ela garante o limite para a <em>pior sequência possível</em> de <code>n</code> operações consecutivas."
        ),
        "memoryDiagram": {
            "caption": "Custo acumulado de cópias ao inserir 8 elementos dobrando a capacidade (1 -> 2 -> 4 -> 8).",
            "cells": [
                {"idx": 0, "addr": "ins 1..2", "val": "1 cópia", "tag": "cap 1 -> 2"},
                {"idx": 1, "addr": "ins 3..4", "val": "2 cópias", "tag": "cap 2 -> 4"},
                {"idx": 2, "addr": "ins 5..8", "val": "4 cópias", "tag": "cap 4 -> 8 (total=7 < 8)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-11",
                "tabLabel": "Custo Amortizado",
                "badge": "1D • Amortizada",
                "title": "Inserção com dobra de capacidade",
                "desc": "Veja quando ocorrem cópias e como a capacidade dobra de 1 para 2 e 4.",
                "kind": "1d",
                "codeLines": [
                    "inserir(10) // tam=1, cap=1, copias=0",
                    "inserir(20) // dobra cap 1->2, copias=1",
                    "inserir(30) // dobra cap 2->4, copias=1+2=3"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"tam": "1", "cap": "1", "copias": "0"},
                        "note": "1º elemento cabe direto no espaço inicial.",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "d[0]", "val": "10", "active": True, "ptrs": ["tam=1"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"tam": "2", "cap": "2", "copias": "1"},
                        "note": "Vetor cheio: dobra para cap=2, copia 10 (1 cópia) e insere 20.",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "d[0]", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "d[1]", "val": "20", "active": True, "ptrs": ["tam=2"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"tam": "3", "cap": "4", "copias": "3"},
                        "note": "Vetor cheio: dobra para cap=4, copia 10 e 20 (+2 cópias) e insere 30.",
                        "cells": [
                            {"idx": 0, "addr": "0", "label": "d[0]", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "1", "label": "d[1]", "val": "20", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "2", "label": "d[2]", "val": "30", "active": True, "ptrs": ["tam=3"]},
                            {"idx": 3, "addr": "3", "label": "d[3]", "val": "LIVRE", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-1-12",
        "num": "1.12",
        "title": "Recursividade: Pilha de Chamadas e Custo de Memória",
        "pdfRef": "Ziviani Cap. 2 (2.2-2.2.2, pp. 105-112); Drozdek 4ª ed. Cap. 5 (5.1-5.5, pp. 187-201)",
        "summary": "Entenda como cada chamada recursiva empilha um novo frame na Stack (consumindo espaço proporcional à profundidade) e como distinguir recursão linear de recursão exponencial.",
        "conceptHtml": (
            "<p>Toda função recursiva exige um <strong>caso base</strong> (condição de parada) e um <strong>passo recursivo</strong> que aproxima a entrada desse caso base. "
            "Na execução, cada chamada pendente ocupa um <em>stack frame</em> (parâmetros, variáveis locais e endereço de retorno). Assim, um algoritmo recursivo de profundidade <code>h</code> "
            "consome <code>O(h)</code> de espaço na Stack — mesmo sem usar <code>malloc</code>!</p>"
            "<p><strong>Analogia:</strong> Abrir caixas russas (matrioskas): você precisa deixar cada tampa aberta na mesa até chegar à menor boneca, e só então fecha todas na volta.</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP vimos fatorial e Fibonacci recursivos; em ED I você identifica que Fibonacci recursivo ingênuo <code>fib(n-1)+fib(n-2)</code> "
            "recalcula os mesmos subproblemas gerando uma árvore de tempo <code>O(2^n)</code> (ou <code>O(φ^n)</code>), enquanto a versão iterativa roda em <code>O(n)</code> e espaço <code>O(1)</code>.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

/* Recursao linear: profundidade n -> Tempo O(n), Espaco na Stack O(n) */
int soma_rec(const int v[], int n) {
    if (n <= 0) return 0; /* Caso base */
    return v[n - 1] + soma_rec(v, n - 1);
}

/* Recursao binaria ingenua: arvore exponencial O(2^n), Espaco O(n) */
long long fib_ingenuo(int n) {
    if (n <= 1) return n;
    return fib_ingenuo(n - 1) + fib_ingenuo(n - 2);
}

int main(void) {
    int v[4] = {3, 5, 2, 10};
    printf("Soma=%d | Fib(6)=%lld\\n", soma_rec(v, 4), fib_ingenuo(6));
    return 0;
}""",
        "logicSteps": [
            "Cada chamada recursiva ativa mantém seu próprio registro de ativação (stack frame) na pilha de execução.",
            "Sem caso base atingível, a pilha cresce até esgotar a memória reservada e causar Stack Overflow.",
            "A complexidade de espaço da recursão corresponde à profundidade máxima da árvore de chamadas (altura), não ao número total de nós da árvore."
        ],
        "pitfall": (
            "Achar que recursão é sempre mais eficiente ou usa espaço <code>O(1)</code> por não ter laços nem <code>malloc</code>. "
            "Na verdade, empilhar <code>n</code> frames custa <code>O(n)</code> de espaço e pode estourar a Stack para <code>n</code> muito grande (ex.: <code>n = 10⁶</code>)."
        ),
        "memoryDiagram": {
            "caption": "Pilha de chamadas (Call Stack) no ponto mais fundo de soma_rec(v, 3).",
            "cells": [
                {"idx": 0, "addr": "Frame 1", "val": "n=3 -> espera soma(2)", "tag": "Base da pilha"},
                {"idx": 1, "addr": "Frame 2", "val": "n=2 -> espera soma(1)", "tag": "Intermediário"},
                {"idx": 2, "addr": "Frame 3", "val": "n=1 -> espera soma(0)", "tag": "Intermediário"},
                {"idx": 3, "addr": "Frame 4", "val": "n=0 -> retorna 0", "tag": "Topo (Caso base)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-12",
                "tabLabel": "Call Stack",
                "badge": "1D • Recursão",
                "title": "Empilhamento e desempilhamento em soma_rec",
                "desc": "Acompanhe a descida até o caso base e o retorno acumulado na volta.",
                "kind": "1d",
                "codeLines": [
                    "soma_rec(v, 2) -> v[1] + soma_rec(v, 1)",
                    "soma_rec(v, 1) -> v[0] + soma_rec(v, 0)",
                    "soma_rec(v, 0) = 0 -> volta 0 + 3 = 3 -> 3 + 5 = 8"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n": "2", "pilha": "[n=2]"},
                        "note": "Empilha frame n=2 aguardando resultado de soma_rec(v, 1).",
                        "cells": [
                            {"idx": 0, "addr": "SP=0", "label": "frame 0", "val": "n=2", "active": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"n": "1", "pilha": "[n=2, n=1]"},
                        "note": "Empilha frame n=1 aguardando soma_rec(v, 0).",
                        "cells": [
                            {"idx": 0, "addr": "SP=0", "label": "frame 0", "val": "n=2", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "SP=1", "label": "frame 1", "val": "n=1", "active": True, "ptrs": ["topo"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"n": "0", "retorno": "8"},
                        "note": "Caso base retorna 0; frames desempilham somando 0+3=3 e 3+5=8.",
                        "cells": [
                            {"idx": 0, "addr": "SP=0", "label": "retorno", "val": "8", "active": True, "ptrs": ["resultado"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-1-13",
        "num": "1.13",
        "title": "Pesquisa Sequencial e Pesquisa Binária (O(n) vs. O(log n))",
        "pdfRef": "Ziviani Cap. 5 (5.1-5.2, pp. 332-340)",
        "summary": "Compare a busca linear em vetores não ordenados O(n) com a pesquisa binária em vetores ordenados O(log n), tanto na forma iterativa quanto recursiva.",
        "conceptHtml": (
            "<p>A <strong>pesquisa sequencial</strong> examina elemento por elemento; funciona em qualquer coleção (ordenada ou não), com custo <code>O(n)</code> no pior caso. "
            "Já a <strong>pesquisa binária</strong> exige que o vetor esteja <strong>previamente ordenado</strong>: a cada comparação com o elemento central <code>meio</code>, "
            "descarta metade do intervalo restante, atingindo <code>O(log₂ n)</code> comparações.</p>"
            "<p><strong>Analogia:</strong> Procurar um nome na lista telefônica: na sequencial você lê desde a página 1; na binária você abre exatamente no meio, "
            "vê se o nome está antes ou depois, e repete o corte pela metade até achar.</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP você já implementava buscas com <code>for</code>; agora analisa formalmente o ganho exponencial de <code>O(log n)</code> e cuida de bugs sutis como "
            "overflow em <code>(ini + fim)/2</code> (preferindo <code>ini + (fim - ini) / 2</code>).</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

/* Pesquisa binaria iterativa: Tempo O(log n), Espaco O(1) */
int pesquisa_binaria(const int v[], int n, int chave) {
    int ini = 0;
    int fim = n - 1;
    while (ini <= fim) {
        int meio = ini + (fim - ini) / 2; /* Evita overflow */
        if (v[meio] == chave) return meio;
        if (v[meio] < chave) {
            ini = meio + 1;
        } else {
            fim = meio - 1;
        }
    }
    return -1;
}

int main(void) {
    int v[7] = {5, 11, 18, 24, 31, 45, 60};
    int idx = pesquisa_binaria(v, 7, 45);
    printf("Indice de 45: %d\\n", idx);
    return 0;
}""",
        "logicSteps": [
            "Pré-condição obrigatória da pesquisa binária: os dados devem estar ordenados e permitir acesso indexado O(1) (vetor, não lista encadeada).",
            "A condição do laço é ini <= fim para cobrir o subvetor unitário quando ini == fim.",
            "Atualize ini = meio + 1 ou fim = meio - 1 (nunca apenas meio), garantindo que o intervalo encolha e o laço sempre termine."
        ],
        "pitfall": (
            "Aplicar pesquisa binária em um vetor <strong>não ordenado</strong> ou tentar usá-la esperando <code>O(log n)</code> em uma <strong>lista simplesmente encadeada</strong> "
            "(na lista, caminhar até o nó do meio já custa <code>O(n)</code>!)."
        ),
        "memoryDiagram": {
            "caption": "Busca pela chave 45 em v = [5, 11, 18, 24, 31, 45, 60].",
            "cells": [
                {"idx": 0, "addr": "0", "val": "5", "tag": "descartado"},
                {"idx": 1, "addr": "1", "val": "11", "tag": "descartado"},
                {"idx": 2, "addr": "2", "val": "18", "tag": "descartado"},
                {"idx": 3, "addr": "3", "val": "24", "tag": "1º meio (24<45)"},
                {"idx": 4, "addr": "4", "val": "31", "tag": "ini=4"},
                {"idx": 5, "addr": "5", "val": "45", "tag": "2º meio (ACHOU!)"},
                {"idx": 6, "addr": "6", "val": "60", "tag": "fim=6"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-13",
                "tabLabel": "Pesquisa Binária",
                "badge": "1D • O(log n)",
                "title": "Rastreio de ini, meio e fim na busca por 45",
                "desc": "Acompanhe o encolhimento do intervalo [ini..fim] em apenas 2 comparações.",
                "kind": "1d",
                "codeLines": [
                    "ini=0, fim=6 -> meio=3 (v[3]=24 < 45)",
                    "ini=4, fim=6 -> meio=5 (v[5]=45 == 45)",
                    "retorna indice 5"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ini": "0", "fim": "6", "meio": "3", "v[meio]": "24"},
                        "note": "24 < 45: descarta a metade esquerda e move ini para meio + 1 = 4.",
                        "cells": [
                            {"idx": 0, "addr": "0..2", "label": "esq", "val": "5..18", "active": False, "ptrs": ["ini=0"]},
                            {"idx": 1, "addr": "3", "label": "v[3]", "val": "24", "active": True, "ptrs": ["meio"]},
                            {"idx": 2, "addr": "4..6", "label": "dir", "val": "31,45,60", "active": False, "ptrs": ["fim=6"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ini": "4", "fim": "6", "meio": "5", "v[meio]": "45"},
                        "note": "Novo intervalo [4..6]: meio=5, onde v[5] == 45!",
                        "cells": [
                            {"idx": 0, "addr": "4", "label": "v[4]", "val": "31", "active": False, "ptrs": ["ini"]},
                            {"idx": 1, "addr": "5", "label": "v[5]", "val": "45", "active": True, "ptrs": ["meio", "ACHOU"]},
                            {"idx": 2, "addr": "6", "label": "v[6]", "val": "60", "active": False, "ptrs": ["fim"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"retorno": "5", "comps": "2"},
                        "note": "Retorna índice 5 em apenas 2 comparações (vs. 6 na busca linear).",
                        "cells": [
                            {"idx": 0, "addr": "5", "label": "resultado", "val": "idx 5", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-1-14",
        "num": "1.14",
        "title": "Arquivos como Armazenamento: Acesso Sequencial vs. Direto",
        "pdfRef": "Drozdek 4ª ed. Cap. 1 (1.10, pp. 53-63); Ziviani Cap. 6 (6.2, pp. 455-458)",
        "summary": "Compare arquivos texto de tamanho variável (acesso sequencial) com arquivos binários de registros de tamanho fixo (acesso direto em O(1) por posição via fseek).",
        "conceptHtml": (
            "<p>Quando os dados excedem a RAM ou precisam persistir após o encerramento do programa, usamos memória secundária (arquivos). "
            "Em <strong>arquivos texto</strong>, linhas possuem comprimentos variáveis (ex.: <code>\"Ana 9.5\"</code> vs <code>\"Alexandre 10.0\"</code>), obrigando a leitura <strong>sequencial</strong> "
            "desde o byte 0 para alcançar o <code>k</code>-ésimo registro (<code>O(n)</code>).</p>"
            "<p>Em <strong>arquivos binários com registros de tamanho fixo</strong> (<code>sizeof(Reg)</code> bytes cada), o byte inicial do registro de índice <code>k</code> é calculado diretamente como "
            "<code>k * sizeof(Reg)</code>, permitindo <strong>acesso direto (aleatório)</strong> via <code>fseek</code> em tempo <code>O(1)</code>.</p>"
            "<p><strong>Analogia:</strong> Acesso sequencial é uma fita K7 (precisa avançar todas as faixas anteriores); acesso direto é um vinil ou faixa de CD (pula direto para o ponto exato).</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP você aprendeu <code>fopen</code>, <code>fread</code>/<code>fwrite</code> e <code>fseek</code>; em ED I enxergamos o arquivo como uma estrutura de dados persistente e comparamos sua complexidade de busca e atualização.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>

typedef struct {
    int id;
    double valor;
} Item;

int main(void) {
    FILE *fp = fopen("itens.bin", "wb+");
    if (fp == NULL) return 1;

    Item vet[3] = {{1, 10.5}, {2, 20.0}, {3, 35.5}};
    fwrite(vet, sizeof(Item), 3, fp); /* Grava 3 registros fixos */

    /* Acesso direto O(1) ao registro de indice 2 (3o registro) */
    Item lido;
    fseek(fp, 2L * (long)sizeof(Item), SEEK_SET);
    fread(&lido, sizeof(Item), 1, fp);

    printf("Registro[2]: id=%d valor=%.1f\\n", lido.id, lido.valor);
    fclose(fp);
    return 0;
}""",
        "logicSteps": [
            "Registros de tamanho fixo permitem calcular o deslocamento exato em bytes: offset = indice * sizeof(Registro).",
            "fseek(fp, offset, SEEK_SET) posiciona o cursor do arquivo diretamente no registro desejado sem ler os anteriores.",
            "Para atualizar um registro in-place no disco, use modo binário de leitura/escrita (\"rb+\") e posicione com fseek antes de fwrite."
        ],
        "pitfall": (
            "Gravar <code>struct</code> contendo ponteiros (como <code>char *nome</code> ou <code>No *prox</code>) diretamente com <code>fwrite</code>: "
            "o arquivo gravará apenas o endereço de memória RAM daquela execução, que será inválido (lixo) quando o programa rodar de novo!"
        ),
        "memoryDiagram": {
            "caption": "Layout de bytes de um arquivo binário com 3 registros de 16 bytes cada.",
            "cells": [
                {"idx": 0, "addr": "offset 0", "val": "id=1 | 10.5", "tag": "índice 0"},
                {"idx": 1, "addr": "offset 16", "val": "id=2 | 20.0", "tag": "índice 1"},
                {"idx": 2, "addr": "offset 32", "val": "id=3 | 35.5", "tag": "índice 2 (fseek 2*16)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-14",
                "tabLabel": "Acesso Direto",
                "badge": "1D • Arquivo",
                "title": "Posicionamento com fseek(SEEK_SET) e ftell",
                "desc": "Acompanhe o cursor de arquivo saltando diretamente para o registro 2.",
                "kind": "1d",
                "codeLines": [
                    "fwrite(vet, sizeof(Item), 3, fp);",
                    "fseek(fp, 2 * sizeof(Item), SEEK_SET);",
                    "fread(&lido, sizeof(Item), 1, fp);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ftell(fp)": "48", "registros": "3"},
                        "note": "Após gravar 3 itens de 16 B, o cursor encontra-se no byte 48 (EOF).",
                        "cells": [
                            {"idx": 0, "addr": "0..15", "label": "reg[0]", "val": "id=1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "16..31", "label": "reg[1]", "val": "id=2", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "32..47", "label": "reg[2]", "val": "id=3", "active": False, "ptrs": ["EOF"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ftell(fp)": "32", "origem": "SEEK_SET"},
                        "note": "fseek salta diretamente para o byte 2 * 16 = 32 em O(1).",
                        "cells": [
                            {"idx": 0, "addr": "0..15", "label": "reg[0]", "val": "id=1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "16..31", "label": "reg[1]", "val": "id=2", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "32..47", "label": "reg[2]", "val": "id=3", "active": True, "ptrs": ["cursor"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"lido.id": "3", "lido.valor": "35.5", "ftell(fp)": "48"},
                        "note": "fread lê 16 bytes preenchendo lido e avança o cursor para 48.",
                        "cells": [
                            {"idx": 0, "addr": "32..47", "label": "lido", "val": "id=3 | 35.5", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "ed-1-15",
        "num": "1.15",
        "title": "TAD Completo em C: Arquivos Binários de Registros com fseek",
        "pdfRef": "Drozdek 4ª ed. Cap. 1 (1.10, pp. 53-63); Ziviani Cap. 1 (1.2, pp. 7-9)",
        "summary": "Integre os conceitos do módulo construindo um TAD repositório em C que encapsula um ponteiro FILE *, mantém metadados e realiza operações CRUD em arquivo binário.",
        "conceptHtml": (
            "<p>Chegou a hora de unir TAD, alocação dinâmica, complexidade e persistência: podemos modelar um <strong>TAD Banco de Registros</strong> cuja representação interna "
            "(oculta no <code>.c</code>) guarda o ponteiro <code>FILE *</code>, o contador de registros e o estado de abertura. O cliente apenas chama "
            "<code>repo_abrir</code>, <code>repo_inserir</code>, <code>repo_ler(idx)</code> e <code>repo_atualizar(idx)</code> sem saber nada de <code>fseek</code> ou offsets.</p>"
            "<p><strong>Analogia:</strong> É como um cofre automatizado: você envia comandos 'guardar ficha' ou 'buscar ficha nº 5', e o mecanismo interno posiciona a gaveta certa no arquivo binário.</p>"
            "<p><strong>Ponte com ATP:</strong> Em ATP cada função abria e fechava o arquivo manualmente no <code>main</code>; em ED I o próprio TAD gerencia o recurso <code>FILE *</code>, valida índices e garante <code>fclose</code> + <code>free</code> no destrutor.</p>"
        ),
        "language": "c",
        "code": """#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int matricula;
    char nome[24];
    double cr;
} AlunoReg;

typedef struct {
    FILE *fp;
    long qtd;
} Repositorio;

Repositorio *repo_abrir(const char *caminho) {
    Repositorio *r = (Repositorio *) malloc(sizeof(Repositorio));
    if (r == NULL) return NULL;
    r->fp = fopen(caminho, "rb+");
    if (r->fp == NULL) r->fp = fopen(caminho, "wb+");
    if (r->fp == NULL) { free(r); return NULL; }
    fseek(r->fp, 0L, SEEK_END);
    r->qtd = ftell(r->fp) / (long)sizeof(AlunoReg);
    return r;
}

int repo_inserir(Repositorio *r, AlunoReg a) {
    if (r == NULL) return 0;
    fseek(r->fp, 0L, SEEK_END);
    if (fwrite(&a, sizeof(AlunoReg), 1, r->fp) != 1) return 0;
    r->qtd++;
    return 1;
}

int repo_buscar(Repositorio *r, long idx, AlunoReg *out) {
    if (r == NULL || idx < 0 || idx >= r->qtd) return 0;
    fseek(r->fp, idx * (long)sizeof(AlunoReg), SEEK_SET);
    return fread(out, sizeof(AlunoReg), 1, r->fp) == 1;
}

void repo_fechar(Repositorio **r) {
    if (r != NULL && *r != NULL) {
        if ((*r)->fp != NULL) fclose((*r)->fp);
        free(*r);
        *r = NULL;
    }
}

int main(void) {
    Repositorio *rep = repo_abrir("alunos.bin");
    AlunoReg a = {20251, "Marina", 9.1}, out;
    repo_inserir(rep, a);
    if (repo_buscar(rep, rep->qtd - 1, &out)) {
        printf("Ultima matricula: %d (%s)\\n", out.matricula, out.nome);
    }
    repo_fechar(&rep);
    return 0;
}""",
        "logicSteps": [
            "repo_abrir tenta \"rb+\" para preservar dados existentes; se o arquivo ainda não existir, cria com \"wb+\" e calcula qtd via fseek(SEEK_END) + ftell.",
            "repo_inserir posiciona no fim do arquivo, grava sizeof(AlunoReg) bytes e incrementa r->qtd.",
            "repo_buscar valida os limites [0, qtd) antes do fseek em O(1), protegendo o cliente contra leituras fora do arquivo."
        ],
        "pitfall": (
            "Abrir um arquivo existente direto com <code>\"wb+\"</code> na inicialização do TAD: o modo <code>w</code> <strong>trunca (zera)</strong> imediatamente todos os registros gravados anteriormente!"
        ),
        "memoryDiagram": {
            "caption": "Estado do TAD Repositorio na Heap conectado ao fluxo FILE * em disco.",
            "cells": [
                {"idx": 0, "addr": "0x1000 (Stack)", "val": "0x8000", "tag": "Repositorio *rep"},
                {"idx": 1, "addr": "0x8000 (Heap)", "val": "FILE* | qtd=1", "tag": "Estrutura do TAD"},
                {"idx": 2, "addr": "alunos.bin", "val": "20251 | Marina | 9.1", "tag": "Registro 0 no disco"}
            ]
        },
        "tracers": [
            {
                "id": "tr-ed-1-15",
                "tabLabel": "TAD Arquivo",
                "badge": "1D • Integração",
                "title": "Operações CRUD encapsuladas no TAD Repositorio",
                "desc": "Veja como o TAD mantém qtd sincronizado com o arquivo binário até repo_fechar.",
                "kind": "1d",
                "codeLines": [
                    "rep = repo_abrir(\"alunos.bin\");",
                    "repo_inserir(rep, {20251, \"Marina\", 9.1});",
                    "repo_buscar(rep, 0, &out); repo_fechar(&rep);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"rep": "0x8000", "rep->qtd": "0"},
                        "note": "Repositório inicializado vazio com FILE * aberto em modo leitura/escrita.",
                        "cells": [
                            {"idx": 0, "addr": "0x8000", "label": "rep->qtd", "val": "0", "active": True, "ptrs": ["rep"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"rep->qtd": "1", "bytes_arquivo": "sizeof(AlunoReg)"},
                        "note": "repo_inserir grava 1 registro no fim e atualiza qtd para 1.",
                        "cells": [
                            {"idx": 0, "addr": "0x8000", "label": "rep->qtd", "val": "1", "active": True, "ptrs": ["rep"]},
                            {"idx": 1, "addr": "disco[0]", "label": "reg[0]", "val": "20251 Marina", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"out.matricula": "20251", "rep": "NULL"},
                        "note": "repo_buscar lê em O(1) via fseek e repo_fechar fecha FILE * e libera rep.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "rep", "val": "NULL", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "out", "val": "20251 Marina", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQ_ED1 = [
    {
        "id": "ed-tad-q1",
        "category": "ed-tad",
        "subtopic": "1.1 Conceito de TAD",
        "level": "Básico",
        "title": "Separação entre interface e implementação",
        "stem": "Segundo Ziviani e Drozdek, qual é o objetivo principal de projetar uma estrutura de dados como um Tipo Abstrato de Dados (TAD)?",
        "code": "",
        "options": [
            "Separar a especificação do comportamento das operações (interface) da representação interna na memória (implementação).",
            "Permitir que o código cliente acesse e altere livremente todos os campos da struct para ganhar velocidade.",
            "Eliminar completamente o uso de ponteiros e alocação dinâmica em linguagem C.",
            "Substituir qualquer laço de repetição por chamadas recursivas obrigatórias.",
            "Forçar que todas as variáveis do programa sejam declaradas como globais."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: o TAD isola a interface lógica da implementação física para garantir encapsulamento e manutenibilidade.",
        "steps": [
            "Um TAD define o domínio dos valores e o contrato das operações (o quê), ocultando a representação concreta (como).",
            "Isso permite trocar a estrutura interna (ex.: vetor por lista ligada) sem afetar o código cliente."
        ],
        "optionExplanations": [
            "Correta: separar interface e implementação é a essência do conceito de TAD.",
            "Incorreta: expor campos viola o princípio de ocultamento de informação (information hiding).",
            "Incorreta: TADs em C frequentemente usam ponteiros opacos e alocação dinâmica.",
            "Incorreta: TAD diz respeito à abstração de dados, não à obrigatoriedade de recursão.",
            "Incorreta: variáveis globais quebram o isolamento modular."
        ],
        "solutionCode": """typedef struct pilha Pilha; /* Interface opaca */
Pilha *pilha_criar(void);
void pilha_empilhar(Pilha *p, int v);"""
    },
    {
        "id": "ed-tad-q2",
        "category": "ed-tad",
        "subtopic": "1.2 Arquivos .h e .c",
        "level": "Básico",
        "title": "Tipo opaco e erro de sizeof no cliente",
        "stem": "Um arquivo lista.h contém apenas `typedef struct lista Lista;` e os protótipos das funções. A definição `struct lista { int *v; int n; };` está apenas em lista.c. O que acontece se main.c (que inclui apenas lista.h) tentar compilar `Lista x;` ou `sizeof(Lista)`?",
        "code": "// lista.h\ntypedef struct lista Lista;\n\n// main.c\n#include \"lista.h\"\nint main(void) {\n    Lista x;\n    return 0;\n}",
        "options": [
            "Compila normalmente e aloca 8 bytes na Stack para x.",
            "O compilador assume automaticamente que Lista equivale a int.",
            "Erro de compilação, pois Lista é um tipo incompleto em main.c e seu tamanho é desconhecido.",
            "O código compila, mas gera vazamento de memória em tempo de execução.",
            "O pré-processador copia automaticamente struct lista de lista.c para main.c."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: como struct lista não foi definida no .h, Lista é um tipo incompleto em main.c, permitindo apenas ponteiros (Lista *).",
        "steps": [
            "Em C, declarações antecipadas como typedef struct lista Lista; criam um tipo incompleto.",
            "O compilador aceita declarar ponteiros (Lista *p), cujo tamanho é fixo pela arquitetura, mas rejeita instanciar Lista x ou calcular sizeof(Lista)."
        ],
        "optionExplanations": [
            "Incorreta: o compilador não conhece os campos nem o tamanho de Lista ao compilar main.c.",
            "Incorreta: structs nunca são convertidas implicitamente para int.",
            "Correta: tipo incompleto gera erro de compilação (storage size of 'x' isn't known).",
            "Incorreta: o programa sequer passa da fase de compilação.",
            "Incorreta: o pré-processador só lê arquivos explicitamente incluídos com #include."
        ],
        "solutionCode": """/* No cliente main.c, use sempre ponteiro opaco: */
Lista *p = lista_criar();
/* ... operacoes ... */
lista_destruir(&p);"""
    },
    {
        "id": "ed-tad-q3",
        "category": "ed-tad",
        "subtopic": "1.2 Arquivos .h e .c",
        "level": "Básico",
        "title": "Função dos Include Guards",
        "stem": "Por que arquivos de cabeçalho (.h) em C utilizam diretivas `#ifndef NOME_H`, `#define NOME_H` e `#endif`?",
        "code": "#ifndef TAD_H\n#define TAD_H\ntypedef struct { int x; } Ponto;\n#endif",
        "options": [
            "Para criptografar o código-fonte do arquivo .c durante a compilação.",
            "Para evitar erros de redefinição de tipos caso o mesmo .h seja incluído múltiplas vezes na mesma unidade de tradução.",
            "Para liberar automaticamente ponteiros alocados com malloc ao fim do arquivo.",
            "Para transformar funções normais em funções inline obrigatórias.",
            "Para impedir que o arquivo .c correspondente seja compilado."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: os include guards tornam a inclusão idempotente na mesma unidade de compilação.",
        "steps": [
            "Quando a.h e b.h incluem ambos tad.h, e main.c inclui a.h e b.h, tad.h seria colado duas vezes.",
            "Na primeira inclusão TAD_H é definido; na segunda, #ifndef TAD_H é falso e o conteúdo é ignorado."
        ],
        "optionExplanations": [
            "Incorreta: diretivas #ifndef são condicionais do pré-processador, sem relação com criptografia.",
            "Correta: evitam redefinição de structs, typedefs e enums na mesma unidade de tradução.",
            "Incorreta: pré-processador atua antes da compilação e não gerencia Heap.",
            "Incorreta: não há relação com o qualificador inline.",
            "Incorreta: arquivos .c precisam ser compilados normalmente."
        ],
        "solutionCode": """#ifndef TAD_H
#define TAD_H
/* declaracoes do modulo */
#endif"""
    },
    {
        "id": "ed-tad-q4",
        "category": "ed-tad",
        "subtopic": "1.3 Ponteiros e Stack vs Heap",
        "level": "Básico",
        "title": "Tempo de vida Stack vs Heap",
        "stem": "Analise a função abaixo. Qual problema crítico ocorre ao executar `int *p = criar(); printf(\"%d\", *p);`?",
        "code": "int *criar(void) {\n    int v = 42;\n    return &v;\n}",
        "options": [
            "Memory leak, pois v foi alocado na Heap e não recebeu free().",
            "A função imprime exatamente 42 de forma garantida pelo padrão ISO C.",
            "Overflow aritmético ao retornar o endereço de uma variável inteira.",
            "Dangling pointer / comportamento indefinido, pois v reside na Stack e deixa de existir quando criar() retorna.",
            "Erro de sintaxe porque o operador & não pode ser usado com return."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: v é variável automática na Stack; seu endereço torna-se inválido ao desempilhar o frame de criar().",
        "steps": [
            "Variáveis locais sem static nem malloc residem no stack frame da função.",
            "Ao retornar de criar(), o stack frame é liberado, tornando &v um ponteiro pendente (dangling pointer)."
        ],
        "optionExplanations": [
            "Incorreta: v não foi alocado na Heap; não há vazamento, há referência a memória morta.",
            "Incorreta: embora às vezes aparente funcionar por acaso, é inválido segundo o padrão C.",
            "Incorreta: não há operação aritmética envolvendo overflow.",
            "Correta: acessar *p gera comportamento indefinido (undefined behavior).",
            "Incorreta: return &v; é sintaticamente válido (gera apenas warning nos compiladores modernos)."
        ],
        "solutionCode": """int *criar(void) {
    int *v = (int *) malloc(sizeof(int));
    if (v != NULL) *v = 42;
    return v;
}"""
    },
    {
        "id": "ed-tad-q5",
        "category": "ed-tad",
        "subtopic": "1.3 Ponteiros e Stack vs Heap",
        "level": "Intermediário",
        "title": "Rastreamento com ponteiros duplos e aliasing",
        "stem": "Qual será a saída exata do programa em C abaixo?",
        "code": "#include <stdio.h>\nvoid f(int *a, int *b) {\n    *a = *a + *b;\n    *b = *a - *b;\n    *a = *a - *b;\n}\nint main(void) {\n    int x = 10;\n    f(&x, &x);\n    printf(\"%d\\n\", x);\n    return 0;\n}",
        "options": [
            "10",
            "20",
            "Erro de compilação por passar &x duas vezes",
            "30",
            "0"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: como a e b apontam para o mesmo endereço (&x), *a - *b zera a variável x!",
        "steps": [
            "a e b são aliases para x: *a = *a + *b faz x = 10 + 10 = 20.",
            "Em seguida *b = *a - *b faz x = 20 - 20 = 0 (pois *a e *b leem ambos o novo valor 20!).",
            "Por fim *a = *a - *b faz 0 - 0 = 0."
        ],
        "optionExplanations": [
            "Incorreta: o truque de troca sem variável auxiliar falha quando há aliasing (a == b).",
            "Incorreta: após x virar 20, a linha seguinte faz 20 - 20 = 0.",
            "Incorreta: passar o mesmo endereço para dois ponteiros é sintaticamente válido em C.",
            "Incorreta: x nunca atinge 30.",
            "Correta: *a e *b referem-se à mesma célula de memória, resultando em 0."
        ],
        "solutionCode": """void trocar_seguro(int *a, int *b) {
    int tmp = *a;
    *a = *b;
    *b = tmp;
}"""
    },
    {
        "id": "ed-tad-q6",
        "category": "ed-tad",
        "subtopic": "1.4 Alocação Dinâmica",
        "level": "Básico",
        "title": "Diferença entre malloc e calloc",
        "stem": "Qual alternativa descreve corretamente a diferença prática entre `malloc` e `calloc` na alocação de um vetor de `n` inteiros?",
        "code": "",
        "options": [
            "malloc recebe o total em bytes e não inicializa o bloco; calloc recebe (quantidade, tamanho_elemento) e inicializa todos os bits com zero.",
            "malloc recebe dois argumentos e zera a memória; calloc recebe um argumento e mantém lixo.",
            "calloc aloca na Stack e não precisa de free(); malloc aloca na Heap.",
            "calloc é sempre O(1) porque não toca nos bytes alocados, ao contrário de malloc.",
            "malloc retorna int * enquanto calloc retorna void *."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: malloc(n * sizeof(int)) mantém conteúdo indeterminado; calloc(n, sizeof(int)) zera todos os bytes.",
        "steps": [
            "malloc(size_t bytes) solicita um bloco bruto sem inicialização.",
            "calloc(size_t num, size_t size) calcula num * size e preenche os bytes com zero."
        ],
        "optionExplanations": [
            "Correta: descreve exatamente assinatura e comportamento de inicialização de ambas.",
            "Incorreta: os papéis estão invertidos.",
            "Incorreta: ambas alocam na Heap e exigem free().",
            "Incorreta: calloc precisa zerar os bytes alocados (ou usar páginas zeradas do SO).",
            "Incorreta: ambas retornam void *."
        ],
        "solutionCode": """int *a = (int *) malloc(10 * sizeof(int));
int *b = (int *) calloc(10, sizeof(int)); /* todos 0 */
free(a); free(b);"""
    },
    {
        "id": "ed-tad-q7",
        "category": "ed-tad",
        "subtopic": "1.4 Alocação Dinâmica",
        "level": "Intermediário",
        "title": "Uso seguro de realloc e memory leak",
        "stem": "Analise o trecho: `v = (int *) realloc(v, novo_tam * sizeof(int));`. Qual é a falha de engenharia presente nessa linha?",
        "code": "int *v = (int *) malloc(10 * sizeof(int));\nv = (int *) realloc(v, 1000000000 * sizeof(int));",
        "options": [
            "realloc sempre libera o bloco antigo mesmo quando retorna NULL.",
            "Se realloc falhar e retornar NULL, o ponteiro original em v é perdido, causando memory leak do bloco antigo.",
            "realloc só aceita ponteiros criados com calloc, nunca com malloc.",
            "O cast (int *) antes de realloc causa comportamento indefinido no GCC.",
            "realloc não preserva os dados antigos quando precisa mudar o endereço do bloco."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: em caso de falha, realloc retorna NULL sem liberar o bloco antigo; atribuir direto a v perde essa referência.",
        "steps": [
            "Quando não há memória suficiente, realloc devolve NULL e mantém o bloco original intacto.",
            "Sem uma variável temporária tmp, v vira NULL e ninguém mais guarda o endereço antigo para chamar free()."
        ],
        "optionExplanations": [
            "Incorreta: se falhar, o bloco antigo permanece alocado.",
            "Correta: é o motivo clássico de se usar int *tmp = realloc(v, ...).",
            "Incorreta: realloc funciona com blocos de malloc, calloc ou realloc (e até com NULL).",
            "Incorreta: em C o cast de void * é opcional, mas válido.",
            "Incorreta: se mover o bloco, realloc copia os dados até o menor entre tamanho antigo e novo."
        ],
        "solutionCode": """int *tmp = (int *) realloc(v, novo_tam * sizeof(int));
if (tmp != NULL) {
    v = tmp;
} else {
    free(v);
}"""
    },
    {
        "id": "ed-tad-q8",
        "category": "ed-tad",
        "subtopic": "1.5 Structs Dinâmicas e Operador ->",
        "level": "Básico",
        "title": "Precedência de * e . versus operador ->",
        "stem": "Dado `typedef struct { int chave; } No;` e `No *p = (No *) malloc(sizeof(No));`, qual expressão está INCORRETA em C?",
        "code": "No *p = (No *) malloc(sizeof(No));",
        "options": [
            "p->chave = 15;",
            "(*p).chave = 15;",
            "*p.chave = 15;",
            "(&(*p))->chave = 15;",
            "No x; x.chave = 15;"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: o operador ponto (.) tem precedência maior que *, então *p.chave tenta fazer *(p.chave), o que falha porque p é ponteiro.",
        "steps": [
            "Em C, operadores pós-fixos (. e ->) têm maior precedência que o unário *.",
            "Logo, *p.chave é interpretado como *(p.chave), gerando erro de compilação pois p não é struct."
        ],
        "optionExplanations": [
            "Incorreta: p->chave é a forma idiomática correta.",
            "Incorreta: os parênteses forçam a desreferência antes do ponto: (*p).chave equivale a p->chave.",
            "Correta: *p.chave falha na compilação por precedência do operador ponto.",
            "Incorreta: &(*p) equivale a p, logo (&(*p))->chave funciona.",
            "Incorreta: x é instância direta, então x.chave é válido."
        ],
        "solutionCode": """p->chave = 15;   /* equivalente a (*p).chave = 15; */"""
    },
    {
        "id": "ed-tad-q9",
        "category": "ed-tad",
        "subtopic": "1.5 Structs Dinâmicas e Operador ->",
        "level": "Intermediário",
        "title": "Liberação segura de lista encadeada de nós",
        "stem": "Considere uma cadeia de nós `No *head` alocada na Heap onde cada nó possui `struct no *prox`. Qual trecho libera todos os nós SEM incorrer em `use-after-free`?",
        "code": "typedef struct no { int v; struct no *prox; } No;",
        "options": [
            "for (No *p = head; p != NULL; p = p->prox) { free(p); }",
            "while (head != NULL) { free(head); head = head->prox; }",
            "free(head); head = NULL;",
            "while (head != NULL) { No *aux = head->prox; free(head); head = aux; }",
            "No *aux = head; free(aux); free(head->prox);"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: devemos salvar head->prox em aux ANTES de chamar free(head).",
        "steps": [
            "Após free(p), acessar p->prox é comportamento indefinido (use-after-free).",
            "Salvando aux = head->prox antes de free(head), preservamos o caminho para o próximo nó com segurança."
        ],
        "optionExplanations": [
            "Incorreta: no incremento do for, p = p->prox lê memória já liberada por free(p).",
            "Incorreta: lê head->prox depois de free(head).",
            "Incorreta: libera apenas o primeiro nó, vazando todo o restante da lista.",
            "Correta: salva o próximo ponteiro antes de liberar o nó atual.",
            "Incorreta: aux e head apontam para o mesmo nó; libera só o início e ainda acessa head->prox após free(aux)."
        ],
        "solutionCode": """void liberar_lista(No **head) {
    while (*head != NULL) {
        No *aux = (*head)->prox;
        free(*head);
        *head = aux;
    }
}"""
    },
    {
        "id": "ed-tad-q10",
        "category": "ed-tad",
        "subtopic": "1.6 Modelo de Custo",
        "level": "Básico",
        "title": "Por que usar o modelo RAM em vez de cronômetro",
        "stem": "Na análise de algoritmos (Ziviani / Cormen), por que avaliamos eficiência contando operações primitivas em função de `n` (modelo RAM) em lugar de apenas medir o tempo em milissegundos?",
        "code": "",
        "options": [
            "Porque o tempo em milissegundos independe do tamanho da entrada n.",
            "Porque o tempo em segundos varia com CPU, compilador e carga do SO, enquanto a função de custo T(n) no modelo RAM isola a eficiência intrínseca do algoritmo.",
            "Porque no modelo RAM operações de ordenação inteira custam sempre 1 unidade.",
            "Porque linguagens compiladas como C não permitem medir tempo de execução.",
            "Porque a memória RAM tem acesso estritamente sequencial."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: o modelo RAM fornece uma abstração independente de hardware e compilador para comparar algoritmos.",
        "steps": [
            "Tempos absolutos em ms dependem da máquina onde o teste rodou.",
            "O modelo RAM assume custo constante para operações elementares, revelando a taxa de crescimento com n."
        ],
        "optionExplanations": [
            "Incorreta: o tempo em ms depende diretamente de n.",
            "Correta: independência de máquina/compilador e foco na escalabilidade com n.",
            "Incorreta: apenas operações simples (soma, atribuição, acesso a índice) custam O(1), não algoritmos completos.",
            "Incorreta: C possui <time.h> (clock, timespec), mas medições empíricas são complementares, não substitutas.",
            "Incorreta: RAM significa Random Access Machine (acesso aleatório/direto)."
        ],
        "solutionCode": """/* T(n) = c1 + c2*n mede passos abstratos no modelo RAM */"""
    },
    {
        "id": "ed-tad-q11",
        "category": "ed-tad",
        "subtopic": "1.7 Notação Assintótica",
        "level": "Intermediário",
        "title": "Significado formal de Big-O, Ω e Θ",
        "stem": "Seja `f(n) = 4n² + 15n + 90`. Sobre a pertinência assintótica dessa função segundo Cormen, assinale a única alternativa **FALSA**:",
        "code": "",
        "options": [
            "f(n) = Θ(n²)",
            "f(n) = O(n²)",
            "f(n) = O(n³)",
            "f(n) = Ω(n)",
            "f(n) = Ω(n³)"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E é falsa: n³ cresce estritamente mais rápido que 4n² + 15n + 90, portanto n² NÃO pode ser limitado inferiormente por c·n³.",
        "steps": [
            "Como f(n) tem grau quadrático, f(n) = Θ(n²), logo também é O(n²) e Ω(n²).",
            "Big-O é um teto (limite superior), então O(n²) está dentro de O(n³); Ômega é um piso, então Ω(n²) implica Ω(n).",
            "Porém f(n) não cresce pelo menos tão rápido quanto n³, logo f(n) ≠ Ω(n³)."
        ],
        "optionExplanations": [
            "Incorreta (afirmação verdadeira): termo dominante é n², então f(n) = Θ(n²).",
            "Incorreta (afirmação verdadeira): Θ(n²) implica O(n²).",
            "Incorreta (afirmação verdadeira): todo polinômio de grau 2 é limitado superiormente por c·n³.",
            "Incorreta (afirmação verdadeira): 4n² + 15n + 90 >= 4n para todo n >= 1.",
            "Correta (afirmação falsa!): não existe c > 0 tal que 4n² + 15n + 90 >= c·n³ para todo n suficientemente grande."
        ],
        "solutionCode": """/* Para n >= 10: 4n^2 <= 4n^2 + 15n + 90 <= 7n^2 => Theta(n^2) */"""
    },
    {
        "id": "ed-tad-q12",
        "category": "ed-tad",
        "subtopic": "1.7 Notação Assintótica",
        "level": "Avançado",
        "title": "Comparação assintótica envolvendo logaritmos e exponenciais",
        "stem": "Ordene as funções abaixo da **menor** para a **maior** ordem de crescimento assintótico quando `n → ∞`:\n(I) `n log₂ n`  (II) `2^n`  (III) `n^(1.5)`  (IV) `(log₂ n)²`",
        "code": "",
        "options": [
            "(IV) < (I) < (III) < (II)",
            "(I) < (IV) < (III) < (II)",
            "(IV) < (III) < (I) < (II)",
            "(III) < (I) < (IV) < (II)",
            "(IV) < (I) < (II) < (III)"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: (log n)² cresce menos que qualquer potência positiva de n (até n^0.5), seguido por n log n, n^1.5 e 2^n.",
        "steps": [
            "Qualquer potência polinomial de log n cresce assintoticamente mais devagar que n^ε para todo ε > 0: logo (log n)² = o(n) < n log n.",
            "Entre n log n e n^1.5 = n · n^0.5, como log n < n^0.5 assintoticamente, temos n log n < n^1.5.",
            "A exponencial 2^n domina qualquer polinômio n^k."
        ],
        "optionExplanations": [
            "Correta: (log n)² < n log n < n^1.5 < 2^n.",
            "Incorreta: (log n)² é muito menor que n log n.",
            "Incorreta: n log n cresce mais devagar que n^1.5.",
            "Incorreta: n^1.5 domina n log n e (log n)².",
            "Incorreta: a exponencial 2^n é maior que o polinômio n^1.5."
        ],
        "solutionCode": """/* lim (log2 n)^2 / n = 0  e  lim (n log2 n) / n^1.5 = lim (log2 n)/sqrt(n) = 0 */"""
    },
    {
        "id": "ed-tad-q13",
        "category": "ed-tad",
        "subtopic": "1.8 Classes de Complexidade",
        "level": "Básico",
        "title": "Impacto de escala ao dobrar o tamanho da entrada",
        "stem": "Um algoritmo de complexidade exatamente `T(n) = c · n²` leva 2 segundos para processar uma entrada de tamanho `n = 10.000`. Se o tamanho da entrada dobrar para `n = 20.000` na mesma máquina, quanto tempo aproximado ele levará?",
        "code": "",
        "options": [
            "2 segundos",
            "4 segundos",
            "40 segundos",
            "16 segundos",
            "8 segundos"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: em algoritmos quadráticos O(n²), dobrar n multiplica o tempo por 2² = 4 (2 s × 4 = 8 s).",
        "steps": [
            "Calculamos a razão T(2n) / T(n) = c·(2n)² / (c·n²) = 4.",
            "Logo, 2 segundos × 4 = 8 segundos."
        ],
        "optionExplanations": [
            "Incorreta: tempo constante só ocorreria em algoritmo O(1).",
            "Incorreta: multiplicar por 2 ocorreria em algoritmo linear O(n).",
            "Incorreta: não há fator 20.",
            "Incorreta: multiplicar por 8 ocorreria em O(n³).",
            "Correta: (2n)² = 4n², logo 2 s × 4 = 8 s."
        ],
        "solutionCode": """/* T(2n) / T(n) = (2n)^2 / n^2 = 4 => 4 * 2s = 8s */"""
    },
    {
        "id": "ed-tad-q14",
        "category": "ed-tad",
        "subtopic": "1.8 Classes de Complexidade",
        "level": "Intermediário",
        "title": "Complexidade de soma triangular aninhada",
        "stem": "Qual é a classe de complexidade assintótica justa (`Θ`) da função `soma_pares` abaixo em função de `n`?",
        "code": "long long soma_pares(int n) {\n    long long acc = 0;\n    for (int i = 0; i < n; i++) {\n        for (int j = i; j < n; j++) {\n            acc += (i + j);\n        }\n    }\n    return acc;\n}",
        "options": [
            "Θ(n)",
            "Θ(n log n)",
            "Θ(n²)",
            "Θ(n³)",
            "Θ(2^n)"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: o laço interno executa n + (n-1) + ... + 1 = n(n+1)/2 vezes, que é Θ(n²).",
        "steps": [
            "Para i=0 o laço interno roda n vezes; para i=1, n-1 vezes; até 1 vez para i=n-1.",
            "A soma aritmética vale n(n+1)/2 = (1/2)n² + (1/2)n, pertencente a Θ(n²)."
        ],
        "optionExplanations": [
            "Incorreta: executa muito mais que c·n iterações.",
            "Incorreta: nenhum índice avança por multiplicação/divisão.",
            "Correta: soma de progressão aritmética até n resulta em grau quadrático Θ(n²).",
            "Incorreta: há apenas dois níveis de laços dependentes de n.",
            "Incorreta: crescimento polinomial, não exponencial."
        ],
        "solutionCode": """/* Somatorio_{i=0}^{n-1} (n - i) = n*(n+1)/2 = Theta(n^2) */"""
    },
    {
        "id": "ed-tad-q15",
        "category": "ed-tad",
        "subtopic": "1.9 Melhor, Médio e Pior Caso",
        "level": "Básico",
        "title": "Análise dos três casos na busca linear",
        "stem": "Em um vetor de `n` elementos distintos onde qualquer elemento tem igual probabilidade `1/n` de ser procurado, qual é o número médio de comparações da pesquisa sequencial para uma busca **bem-sucedida**?",
        "code": "",
        "options": [
            "1",
            "log₂(n)",
            "(n + 1) / 2",
            "n",
            "n² / 2"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: média de 1, 2, ..., n comparações com probabilidade 1/n é (1/n) * n(n+1)/2 = (n + 1)/2.",
        "steps": [
            "O k-ésimo elemento exige exatamente k comparações.",
            "Somando k de 1 até n e dividindo por n obtemos (n(n+1)/2) / n = (n + 1)/2."
        ],
        "optionExplanations": [
            "Incorreta: 1 é o melhor caso (quando está em v[0]).",
            "Incorreta: log₂(n) refere-se à busca binária.",
            "Correta: esperança matemática uniforme resulta em (n + 1)/2 = Θ(n).",
            "Incorreta: n é o pior caso (última posição ou ausente).",
            "Incorreta: busca linear nunca faz n² comparações."
        ],
        "solutionCode": """/* E[C] = (1 + 2 + ... + n) / n = (n + 1) / 2 */"""
    },
    {
        "id": "ed-tad-q16",
        "category": "ed-tad",
        "subtopic": "1.9 Melhor, Médio e Pior Caso",
        "level": "Intermediário",
        "title": "Quando melhor caso e pior caso coincidem",
        "stem": "Considere uma função que verifica o maior elemento de um vetor não ordenado de tamanho `n` percorrendo todos os índices de `1` a `n - 1`. Sobre suas complexidades de melhor, médio e pior caso, é correto afirmar:",
        "code": "int max_elem(const int v[], int n) {\n    int m = v[0];\n    for (int i = 1; i < n; i++) {\n        if (v[i] > m) m = v[i];\n    }\n    return m;\n}",
        "options": [
            "Melhor caso O(1), médio Θ(n) e pior caso Θ(n).",
            "Pior caso Θ(n²) se o vetor estiver em ordem decrescente.",
            "Melhor caso Θ(log n) se o vetor já estiver ordenado.",
            "Todos os três casos (melhor, médio e pior) são Θ(n), pois o laço sempre realiza n - 1 iterações.",
            "Melhor caso Θ(n), mas pior caso Θ(n²)."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: não existe condição de parada antecipada (break/return), então todo arranjo executa n - 1 passos.",
        "steps": [
            "Independentemente da ordem dos elementos, o laço for percorre i = 1 até n - 1.",
            "A única diferença é quantas vezes m = v[i] executa, o que não muda o número de iterações Θ(n)."
        ],
        "optionExplanations": [
            "Incorreta: não há saída antecipada para atingir O(1).",
            "Incorreta: há apenas um laço simples.",
            "Incorreta: o algoritmo não explora ordenação.",
            "Correta: ausência de desvio de saída torna melhor, médio e pior caso todos Θ(n).",
            "Incorreta: o laço executa exatamente n - 1 vezes sempre."
        ],
        "solutionCode": """/* T_melhor(n) = T_medio(n) = T_pior(n) = Theta(n) */"""
    },
    {
        "id": "ed-tad-q17",
        "category": "ed-tad",
        "subtopic": "1.10 Laços e Recorrências",
        "level": "Intermediário",
        "title": "Laço com passo multiplicativo dentro de laço linear",
        "stem": "Qual é a complexidade de tempo assintótica (`Θ`) do trecho em C abaixo?",
        "code": "int cont = 0;\nfor (int i = 1; i <= n; i++) {\n    for (int j = 1; j <= n; j *= 2) {\n        cont++;\n    }\n}",
        "options": [
            "Θ(n)",
            "Θ(log n)",
            "Θ(2^n)",
            "Θ(n²)",
            "Θ(n log n)"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: o laço externo roda n vezes e o interno dobra j a cada passo, rodando Θ(log n) vezes por iteração externa.",
        "steps": [
            "No laço interno, j assume valores 1, 2, 4, ..., 2^k <= n, portanto k <= log₂(n).",
            "Como ele é independente de i e executa dentro do laço externo de n passos, o produto é Θ(n · log n)."
        ],
        "optionExplanations": [
            "Incorreta: o laço interno depende de n (não é O(1)).",
            "Incorreta: o laço externo executa n vezes.",
            "Incorreta: dobrar o índice do laço torna o laço logarítmico, não exponencial.",
            "Incorreta: j dobra multiplicativamente em vez de somar +1.",
            "Correta: n iterações × (⌊log₂ n⌋ + 1) iterações = Θ(n log n)."
        ],
        "solutionCode": """/* Externo: n passos; Interno: floor(log2(n)) + 1 passos => Theta(n log n) */"""
    },
    {
        "id": "ed-tad-q18",
        "category": "ed-tad",
        "subtopic": "1.10 Laços e Recorrências",
        "level": "Avançado",
        "title": "Aplicação direta do Teorema Mestre",
        "stem": "Um algoritmo recursivo de divisão e conquista satisfaz a recorrência `T(n) = 4·T(n/2) + n` com `T(1) = 1`. Usando o Teorema Mestre, qual é a solução assintótica justa para `T(n)`?",
        "code": "",
        "options": [
            "Θ(n)",
            "Θ(n log n)",
            "Θ(n²)",
            "Θ(n² log n)",
            "Θ(4^n)"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: a=4, b=2 -> n^(log₂ 4) = n². Como f(n) = n = O(n^(2 - ε)), aplica-se o Caso 1 do Teorema Mestre: Θ(n²).",
        "steps": [
            "Identifique a = 4, b = 2 e f(n) = n.",
            "Calcule n^(log_b a) = n^(log₂ 4) = n².",
            "Como f(n) = n cresce polinomialmente mais devagar que n² (ε = 1), o Caso 1 determina T(n) = Θ(n²)."
        ],
        "optionExplanations": [
            "Incorreta: o trabalho nas folhas n² domina f(n) = n.",
            "Incorreta: n log n ocorreria se fosse 2T(n/2) + n.",
            "Correta: Caso 1 do Teorema Mestre com n^(log₂ 4) = n².",
            "Incorreta: só teria o fator log n no Caso 2 (se f(n) fosse Θ(n²)).",
            "Incorreta: o tamanho é dividido por 2 a cada nível, não reduzido de 1."
        ],
        "solutionCode": """/* T(n) = 4T(n/2) + n -> a=4, b=2, n^(log_2 4) = n^2 -> Caso 1 => Theta(n^2) */"""
    },
    {
        "id": "ed-tad-q19",
        "category": "ed-tad",
        "subtopic": "1.10 Laços e Recorrências",
        "level": "Intermediário",
        "title": "Caso 2 do Teorema Mestre (Merge Sort)",
        "stem": "Qual recorrência e qual solução pelo Teorema Mestre modelam um algoritmo que divide o vetor ao meio em duas chamadas recursivas e gasta tempo linear `Θ(n)` para combinar os resultados?",
        "code": "",
        "options": [
            "T(n) = 2T(n/2) + Θ(n) -> Θ(n log n)",
            "T(n) = 2T(n/2) + Θ(1) -> Θ(n log n)",
            "T(n) = T(n/2) + Θ(n) -> Θ(n log n)",
            "T(n) = 2T(n - 1) + Θ(n) -> Θ(n²)",
            "T(n) = 2T(n/2) + Θ(n) -> Θ(n)"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: a=2, b=2 -> n^(log₂ 2) = n = Θ(f(n)), caindo no Caso 2 do Teorema Mestre: Θ(n log n).",
        "steps": [
            "Duas metades de tamanho n/2 geram 2T(n/2), mais custo linear Θ(n) na combinação.",
            "Como n^(log₂ 2) = n e f(n) = Θ(n), o Caso 2 acrescenta um fator log n: Θ(n log n)."
        ],
        "optionExplanations": [
            "Correta: modela exatamente o Merge Sort e resulta em Θ(n log n).",
            "Incorreta: 2T(n/2) + Θ(1) resulta em Θ(n) pelo Caso 1.",
            "Incorreta: T(n/2) + Θ(n) cai no Caso 3 e resulta em Θ(n).",
            "Incorreta: 2T(n-1) gera custo exponencial Θ(2^n).",
            "Incorreta: esqueceu o fator log n do Caso 2."
        ],
        "solutionCode": """/* a=2, b=2 => n^(log_2 2) = n == f(n) => Caso 2: Theta(n log n) */"""
    },
    {
        "id": "ed-tad-q20",
        "category": "ed-tad",
        "subtopic": "1.11 Espaço e Amortizada",
        "level": "Intermediário",
        "title": "Estratégia de redimensionamento: +1 vs dobrar (×2)",
        "stem": "Ao inserir `n` elementos em um vetor dinâmico inicialmente de capacidade 1, compare o custo total de cópias ao expandir a capacidade em `+1` posição a cada inserção versus **dobrar** a capacidade (`×2`) quando cheio:",
        "code": "",
        "options": [
            "Ambas as estratégias fazem Θ(n) cópias no total.",
            "Somar +1 faz Θ(n²) cópias no total (O(n) amortizado por inserção), enquanto dobrar faz Θ(n) cópias no total (O(1) amortizado por inserção).",
            "Dobrar a capacidade faz Θ(n log n) cópias no total.",
            "Somar +1 é mais rápido assintoticamente porque copia menos elementos por vez.",
            "Dobrar a capacidade desperdiça espaço exponencial Θ(2^n)."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: +1 gera soma PA Θ(n²); ×2 gera série geométrica 1 + 2 + 4 + ... < 2n = Θ(n), logo O(1) amortizado.",
        "steps": [
            "Com +1: 1 + 2 + ... + (n-1) = n(n-1)/2 = Θ(n²) cópias no total.",
            "Com ×2: a soma das potências de 2 menores que n é no máximo 2n = Θ(n), ou seja, O(1) amortizado."
        ],
        "optionExplanations": [
            "Incorreta: +1 é quadrática no total.",
            "Correta: justifica por que std::vector e listas dinâmicas usam fator multiplicativo (geralmente 2 ou 1.5).",
            "Incorreta: a série geométrica converge linearmente em n (< 2n).",
            "Incorreta: somar +1 dispara realocações em todas as inserções, totalizando Θ(n²).",
            "Incorreta: dobrar aloca no máximo 2n posições, portanto o espaço continua O(n)."
        ],
        "solutionCode": """/* Expansao geometrica: espaco O(n) e insercao O(1) amortizado */"""
    },
    {
        "id": "ed-tad-q21",
        "category": "ed-tad",
        "subtopic": "1.11 Espaço e Amortizada",
        "level": "Básico",
        "title": "Diferença entre complexidade de espaço auxiliar O(1) e O(n)",
        "stem": "Considere duas funções que invertem um vetor `v` de tamanho `n`: (A) usa dois índices `i` e `j` trocando elementos no próprio `v`; (B) aloca um vetor auxiliar `aux` de tamanho `n` com `malloc`, copia invertido e devolve para `v`. Quanto ao **espaço auxiliar**, afirma-se:",
        "code": "",
        "options": [
            "(A) usa O(n) e (B) usa O(1).",
            "Ambas usam espaço O(n²) por percorrerem o vetor.",
            "Ambas usam espaço auxiliar O(1) porque liberam a memória depois.",
            "(A) é in-place com espaço auxiliar O(1); (B) usa espaço auxiliar O(n).",
            "(A) não compila em C porque não se pode trocar elementos sem vetor auxiliar."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: (A) usa apenas quantidade fixa de variáveis locais O(1); (B) aloca n elementos extras O(n).",
        "steps": [
            "Espaço auxiliar mede o pico de memória extra consumida além do vetor de entrada.",
            "Em (A) usamos apenas i, j e tmp (constante O(1)); em (B) alocamos aux de tamanho n (O(n))."
        ],
        "optionExplanations": [
            "Incorreta: inverte os dois casos.",
            "Incorreta: percorrer o vetor não multiplica memória.",
            "Incorreta: o pico de memória usada durante a execução em (B) é proporcional a n.",
            "Correta: (A) é in-place O(1) e (B) requer O(n) extra.",
            "Incorreta: basta uma variável temporária int tmp para trocar dois elementos."
        ],
        "solutionCode": """void inverter_in_place(int *v, int n) {
    for (int i = 0, j = n - 1; i < j; i++, j--) {
        int tmp = v[i]; v[i] = v[j]; v[j] = tmp;
    }
}"""
    },
    {
        "id": "ed-tad-q22",
        "category": "ed-tad",
        "subtopic": "1.12 Recursividade e Call Stack",
        "level": "Básico",
        "title": "Consumo de memória na recursão",
        "stem": "Sobre a função recursiva `int fat(int n) { return (n <= 1) ? 1 : n * fat(n - 1); }`, qual é a complexidade de **tempo** e de **espaço na pilha de chamadas (Stack)** para `n`?",
        "code": "int fat(int n) {\n    if (n <= 1) return 1;\n    return n * fat(n - 1);\n}",
        "options": [
            "Tempo O(1) e Espaço O(1)",
            "Tempo O(n) e Espaço O(1)",
            "Tempo O(n) e Espaço O(n)",
            "Tempo O(log n) e Espaço O(log n)",
            "Tempo O(2^n) e Espaço O(n)"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: fat(n) faz n chamadas aninhadas pendentes antes de retornar, resultando em tempo O(n) e espaço O(n) na Stack.",
        "steps": [
            "Cada chamada decrementa n de 1 até 1, executando n vezes em tempo O(n).",
            "Como a multiplicação n * fat(n-1) acontece após o retorno, todos os n frames ficam simultaneamente na Stack: espaço O(n)."
        ],
        "optionExplanations": [
            "Incorreta: executa n chamadas, não 1.",
            "Incorreta: a versão recursiva não otimizada empilha n frames na Stack (espaço O(n)), diferente da iterativa que usa O(1).",
            "Correta: tempo linear O(n) e espaço na Stack linear O(n).",
            "Incorreta: n diminui por subtração (-1), não divisão (/2).",
            "Incorreta: há apenas uma chamada recursiva por nível, não duas."
        ],
        "solutionCode": """int fat_iterativo(int n) { /* Tempo O(n), Espaco O(1) */
    int res = 1;
    for (int i = 2; i <= n; i++) res *= i;
    return res;
}"""
    },
    {
        "id": "ed-tad-q23",
        "category": "ed-tad",
        "subtopic": "1.12 Recursividade e Call Stack",
        "level": "Avançado",
        "title": "Árvore de recursão do Fibonacci ingênuo",
        "stem": "Por que calcular `fib(50)` com `return fib(n-1) + fib(n-2);` trava por minutos ou horas, enquanto um laço `for` resolve instantaneamente?",
        "code": "long long fib(int n) {\n    if (n <= 1) return n;\n    return fib(n - 1) + fib(n - 2);\n}",
        "options": [
            "Porque o compilador C proíbe duas chamadas recursivas na mesma linha.",
            "Porque a versão recursiva tem complexidade O(n²).",
            "Porque o caso base n <= 1 nunca é atingido para n = 50.",
            "Porque cada frame ocupa 1 GB na Stack, causando Stack Overflow imediato em n = 50.",
            "Porque a recursão dupla sem memorização recalcula os mesmos subproblemas repetidamente, gerando complexidade exponencial Θ(φ^n) ≈ O(2^n)."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: há superposição massiva de subproblemas (ex.: fib(3) é recalculado milhões de vezes), levando a crescimento exponencial.",
        "steps": [
            "A recorrência T(n) = T(n-1) + T(n-2) + O(1) cresce proporcionalmente ao próprio número de Fibonacci, que é Θ(φ^n) com φ ≈ 1,618.",
            "A altura da Stack é apenas O(n) (50 frames cabem facilmente), mas o número de nós da árvore explode exponencialmente."
        ],
        "optionExplanations": [
            "Incorreta: múltiplas chamadas na mesma expressão são válidas em C.",
            "Incorreta: é exponencial, muito maior que n².",
            "Incorreta: a recursão termina, apenas leva tempo astronômico.",
            "Incorreta: 50 frames ocupam apenas alguns kilobytes na Stack.",
            "Correta: subproblemas sobrepostos causam explosão exponencial de chamadas."
        ],
        "solutionCode": """long long fib_iter(int n) {
    if (n <= 1) return n;
    long long a = 0, b = 1;
    for (int i = 2; i <= n; i++) { long long c = a + b; a = b; b = c; }
    return b;
}"""
    },
    {
        "id": "ed-tad-q24",
        "category": "ed-tad",
        "subtopic": "1.13 Pesquisa Sequencial e Binária",
        "level": "Básico",
        "title": "Pré-requisito e limite da pesquisa binária",
        "stem": "Em um vetor ordenado com `1.000.000` (um milhão) de inteiros, qual é o número máximo aproximado de comparações que a **pesquisa binária** realiza no pior caso?",
        "code": "",
        "options": [
            "Cerca de 20 comparações (⌈log₂(1.000.000)⌉)",
            "1 comparação",
            "500.000 comparações",
            "1.000.000 de comparações",
            "1.000 comparações (√1.000.000)"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: como 2^20 = 1.048.576 > 1.000.000, bastam no máximo ~20 comparações.",
        "steps": [
            "Cada comparação reduz o espaço de busca pela metade.",
            "Como 2^19 = 524.288 e 2^20 = 1.048.576, em até 20 passos o intervalo cai a 0 ou 1 elemento."
        ],
        "optionExplanations": [
            "Correta: ⌊log₂(10⁶)⌋ + 1 = 20 comparações no pior caso.",
            "Incorreta: 1 comparação só ocorre no melhor caso (chave exatamente no meio inicial).",
            "Incorreta: 500.000 seria o caso médio da busca sequencial.",
            "Incorreta: 1.000.000 seria o pior caso da busca sequencial.",
            "Incorreta: √n é da Jump Search, não da pesquisa binária."
        ],
        "solutionCode": """/* log2(1.000.000) ~= 19.93 => no maximo 20 passos */"""
    },
    {
        "id": "ed-tad-q25",
        "category": "ed-tad",
        "subtopic": "1.13 Pesquisa Sequencial e Binária",
        "level": "Intermediário",
        "title": "Trade-off: ordenar para buscar ou usar busca linear",
        "stem": "Você tem um vetor desordenado com `n` registros e precisa fazer **apenas uma única consulta** de busca por chave. Assumindo que ordenar o vetor custa `Θ(n log n)`, qual abordagem tem melhor complexidade assintótica total para essa única busca?",
        "code": "",
        "options": [
            "Ordenar em Θ(n log n) e usar busca binária em Θ(log n), totalizando Θ(log n).",
            "Executar pesquisa sequencial diretamente em O(n), pois ordenar antes custaria Θ(n log n).",
            "Usar pesquisa binária sem ordenar, pois ela corrige a ordem durante a busca.",
            "Copiar para um arquivo texto para transformar a busca em O(1).",
            "Ambas custam Θ(n²)."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: para uma única busca, pagar Θ(n log n) para ordenar é mais caro que varrer uma vez em O(n).",
        "steps": [
            "Ordenar + buscar binariamente custa Θ(n log n) + Θ(log n) = Θ(n log n).",
            "Para k = 1 busca, pesquisa sequencial O(n) vence; ordenar só compensa quando faremos muitas buscas repetidas (k >> log n)."
        ],
        "optionExplanations": [
            "Incorreta: o custo total soma a ordenação (Θ(n log n)), não fica Θ(log n).",
            "Correta: trade-off clássico entre pré-processamento e número de consultas.",
            "Incorreta: pesquisa binária em vetor desordenado produz respostas erradas.",
            "Incorreta: arquivos texto têm acesso sequencial O(n).",
            "Incorreta: nenhuma das duas opções citadas é quadrática."
        ],
        "solutionCode": """/* 1 busca: Sequencial O(n) < Ordenar + Binaria O(n log n) */"""
    },
    {
        "id": "ed-tad-q26",
        "category": "ed-tad",
        "subtopic": "1.14 Arquivos: Sequencial vs Direto",
        "level": "Básico",
        "title": "Por que arquivos texto não permitem acesso direto em O(1) por linha",
        "stem": "Por que não conseguimos usar `fseek` para pular diretamente em `O(1)` para a 500ª linha de um arquivo texto CSV comum (sem índice externo), ao contrário de um arquivo binário de structs de tamanho fixo?",
        "code": "",
        "options": [
            "Porque a função fseek() falha se o arquivo for aberto sem modo binário ou com linhas de tamanho variável.",
            "Porque cada linha CSV ocupa sempre 4096 bytes fixos.",
            "Porque arquivos texto não podem ser abertos em modo leitura.",
            "Porque linhas de texto possuem comprimentos variáveis em bytes; sem ler os caracteres '\\n' anteriores não se sabe em qual byte começa a 500ª linha.",
            "Porque fopen() sempre carrega o arquivo inteiro em um vetor dinâmico na RAM."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: o offset da linha k depende da soma dos tamanhos de todas as linhas 0..k-1.",
        "steps": [
            "Em um CSV, uma linha pode ter 12 bytes e a próxima 85 bytes.",
            "Em registros binários fixos, todo registro ocupa exatamente sizeof(Reg) bytes, permitindo offset = k * sizeof(Reg)."
        ],
        "optionExplanations": [
            "Incorreta: o motivo fundamental é o tamanho variável dos registros/linhas.",
            "Incorreta: linhas CSV variam conforme os campos.",
            "Incorreta: arquivos texto abrem normalmente com \"r\".",
            "Correta: sem tamanho fixo (ou arquivo de índice), não existe fórmula fechada k * tam.",
            "Incorreta: fopen abre um stream/buffer sob demanda, não carrega tudo em vetor indexável."
        ],
        "solutionCode": """/* Acesso direto O(1) exige registros de tamanho fixo: k * sizeof(Reg) */"""
    },
    {
        "id": "ed-tad-q27",
        "category": "ed-tad",
        "subtopic": "1.14 Arquivos: Sequencial vs Direto",
        "level": "Intermediário",
        "title": "Cálculo de deslocamento e constantes de fseek",
        "stem": "Um arquivo binário `" + "dados.bin" + "` contém 20 registros do tipo `Produto` (`sizeof(Produto) == 32` bytes), indexados de `0` a `19`. Qual chamada posiciona o cursor exatamente no início do **último** registro (índice `19`)?",
        "code": "",
        "options": [
            "fseek(fp, 19 * sizeof(Produto), SEEK_END);",
            "fseek(fp, 0, SEEK_END);",
            "fseek(fp, 20 * sizeof(Produto), SEEK_SET);",
            "fseek(fp, sizeof(Produto), SEEK_CUR);",
            "fseek(fp, -(long)sizeof(Produto), SEEK_END);"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: recuar exatamente 1 registro (-sizeof(Produto)) a partir de SEEK_END posiciona no início do índice 19.",
        "steps": [
            "SEEK_END refere-se ao byte imediatamente após o último registro (byte 20 * 32 = 640).",
            "Deslocando -(long)sizeof(Produto) (-32 bytes) a partir de SEEK_END chegamos ao byte 608, que é 19 * 32 (início do registro 19)."
        ],
        "optionExplanations": [
            "Incorreta: avançar +19*32 a partir de SEEK_END joga o cursor muito além do fim do arquivo.",
            "Incorreta: 0 a partir de SEEK_END aponta para o EOF, não para o início do registro 19.",
            "Incorreta: 20 * sizeof(Produto) aponta para o EOF (após o último registro).",
            "Incorreta: SEEK_CUR depende de onde o cursor estava antes.",
            "Correta: equivale a fseek(fp, 19L * sizeof(Produto), SEEK_SET)."
        ],
        "solutionCode": """fseek(fp, -(long)sizeof(Produto), SEEK_END); /* ou 19L * sizeof(Produto) com SEEK_SET */"""
    },
    {
        "id": "ed-tad-q28",
        "category": "ed-tad",
        "subtopic": "1.15 TAD em Arquivo Binário",
        "level": "Intermediário",
        "title": "Armadilha de ponteiros dentro de struct em fwrite",
        "stem": "Um estudante definiu `typedef struct { int id; char *nome; } Pessoa;` para gravar no TAD de arquivo binário com `fwrite(&p, sizeof(Pessoa), 1, fp)`. Qual problema grave acontecerá ao reabrir o programa e ler com `fread`?",
        "code": "typedef struct {\n    int id;\n    char *nome;\n} Pessoa;",
        "options": [
            "Será gravado no disco o endereço de memória RAM onde nome estava; ao reabrir o programa, esse endereço será inválido (lixo / segmentation fault).",
            "fwrite se recusa a compilar se a struct contiver ponteiro.",
            "fwrite segue automaticamente o ponteiro char * e grava a string inteira no arquivo.",
            "O arquivo se transforma automaticamente em arquivo texto UTF-8.",
            "O campo id será sobrescrito por NULL."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: fwrite copia os bytes literais da struct (o endereço numérico em nome, não os caracteres apontados).",
        "steps": [
            "fwrite(&p, sizeof(Pessoa), 1, fp) copia exatamente os bytes contidos em p.",
            "Como nome é char *, o campo guarda apenas um endereço de memória (8 bytes em 64-bit), não o texto da string.",
            "Em outra execução (ASLR / nova Heap), aquele endereço não contém mais o nome."
        ],
        "optionExplanations": [
            "Correta: serialização binária direta exige arrays de tamanho fixo (char nome[50]) em vez de ponteiros.",
            "Incorreta: compila sem erros, pois fwrite recebe const void *.",
            "Incorreta: C não possui serialização profunda automática.",
            "Incorreta: fwrite sempre escreve bytes brutos.",
            "Incorreta: o campo id é gravado corretamente, mas nome aponta para lixo."
        ],
        "solutionCode": """typedef struct {
    int id;
    char nome[50]; /* Array embutido: os 50 bytes vao juntos no fwrite */
} Pessoa;"""
    },
    {
        "id": "ed-tad-q29",
        "category": "ed-tad",
        "subtopic": "1.15 TAD em Arquivo Binário",
        "level": "Intermediário",
        "title": "Modos de abertura preservando dados vs truncando",
        "stem": "No construtor do TAD `Repositorio`, queremos abrir um arquivo binário existente para ler e atualizar registros no meio do arquivo sem apagar os registros já salvos. Qual modo deve ser passado a `fopen`?",
        "code": "",
        "options": [
            "\"wb+\"",
            "\"rb+\"",
            "\"wb\"",
            "\"ab\"",
            "\"r\""
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: \"rb+\" abre arquivo binário existente para leitura e escrita preservando o conteúdo atual.",
        "steps": [
            "\"wb+\" zera (trunca) o arquivo se ele já existir.",
            "\"rb+\" exige que o arquivo exista, mantém o conteúdo intacto e permite fseek + fread/fwrite em qualquer posição."
        ],
        "optionExplanations": [
            "Incorreta: o prefixo 'w' sempre apaga todo o conteúdo anterior do arquivo.",
            "Correta: leitura + escrita binária sem truncamento.",
            "Incorreta: apenas escrita binária e trunca o arquivo.",
            "Incorreta: 'ab' abre em append (escrita sempre forçada para o final, não sobrescreve registros no meio).",
            "Incorreta: modo texto somente leitura."
        ],
        "solutionCode": """FILE *fp = fopen("dados.bin", "rb+");
if (fp == NULL) fp = fopen("dados.bin", "wb+");"""
    },
    {
        "id": "ed-tad-q30",
        "category": "ed-tad",
        "subtopic": "1.15 TAD em Arquivo Binário",
        "level": "Avançado",
        "title": "Contagem de registros via fseek + ftell",
        "stem": "Dado um arquivo binário `fp` contendo exclusivamente registros `Reg` (onde `sizeof(Reg) == 40`), após executar `fseek(fp, 0L, SEEK_END); long bytes = ftell(fp);`, se `bytes == 360`, quantos registros existem e qual a complexidade dessa descoberta de tamanho?",
        "code": "fseek(fp, 0L, SEEK_END);\nlong qtd = ftell(fp) / (long)sizeof(Reg);",
        "options": [
            "9 registros; complexidade O(n), pois ftell lê todos os registros.",
            "360 registros; complexidade O(1).",
            "10 registros; complexidade O(log n).",
            "9 registros; complexidade O(1), pois o sistema consulta o tamanho em bytes diretamente nos metadados do arquivo.",
            "8 registros; complexidade O(n)."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: 360 / 40 = 9 registros, obtido em O(1) consultando o tamanho do arquivo sem varrer os dados.",
        "steps": [
            "Dividindo 360 bytes pelo tamanho unitário de 40 bytes temos 9 registros (índices 0 a 8).",
            "fseek para SEEK_END + ftell apenas consulta os metadados do descritor de arquivo no SO, custando O(1)."
        ],
        "optionExplanations": [
            "Incorreta: não lê registro a registro; é O(1).",
            "Incorreta: 360 é o total de bytes, não de registros.",
            "Incorreta: 360 / 40 = 9, não 10.",
            "Correta: cálculo exato (360 / 40 = 9) e custo constante O(1).",
            "Incorreta: erro aritmético na divisão."
        ],
        "solutionCode": """fseek(fp, 0L, SEEK_END);
long qtd = ftell(fp) / (long)sizeof(Reg); /* 360 / 40 = 9 */"""
    }
]


CERTO_ERRADO_ED1 = [
    {
        "id": "ed-tad-ce1",
        "category": "ed-tad",
        "subtopic": "1.1 Conceito de TAD",
        "statement": "Em um TAD bem projetado em C, o código cliente manipula os dados apenas por meio das funções da interface, permitindo alterar a implementação interna no arquivo .c sem precisar reescrever o código cliente.",
        "answer": True,
        "steps": [
            "O encapsulamento desacopla o contrato lógico (assinaturas no .h) da estrutura física de armazenamento (struct no .c).",
            "Desde que as assinaturas e invariantes sejam mantidos, a implementação interna pode evoluir livremente."
        ],
        "keyPoint": "Interface estável + implementação oculta = independência entre módulos."
    },
    {
        "id": "ed-tad-ce2",
        "category": "ed-tad",
        "subtopic": "1.2 Arquivos .h e .c",
        "statement": "Quando um arquivo .h contém apenas `typedef struct lista Lista;` (sem os campos da struct), outro arquivo .c que inclua esse .h pode declarar normalmente variáveis locais `Lista l;` na Stack.",
        "answer": False,
        "steps": [
            "Sem a definição completa da struct, Lista é um tipo incompleto: o compilador não sabe quantos bytes reservar na Stack.",
            "O cliente só pode declarar ponteiros (Lista *l) e delegar a criação para uma função como lista_criar()."
        ],
        "keyPoint": "Tipo opaco permite ponteiros (T *), mas proíbe instanciar valor direto (T) ou usar sizeof(T)."
    },
    {
        "id": "ed-tad-ce3",
        "category": "ed-tad",
        "subtopic": "1.4 Alocação Dinâmica",
        "statement": "Se `realloc(ptr, novo_tam)` falhar por falta de memória e retornar `NULL`, o bloco antigo apontado originalmente por `ptr` NÃO é liberado automaticamente pelo sistema.",
        "answer": True,
        "steps": [
            "Pelo padrão ISO C, quando realloc retorna NULL o bloco original permanece intacto e válido na Heap.",
            "Por isso usa-se um ponteiro temporário tmp: se tmp == NULL, ainda temos ptr para usar ou liberar com free(ptr)."
        ],
        "keyPoint": "Nunca faça ptr = realloc(ptr, ...); guarde em tmp e teste != NULL antes."
    },
    {
        "id": "ed-tad-ce4",
        "category": "ed-tad",
        "subtopic": "1.5 Structs e ->",
        "statement": "Em linguagem C, uma struct autorreferenciada pode conter diretamente um campo do próprio tipo por valor, como `struct no { int dado; struct no prox; };`.",
        "answer": False,
        "steps": [
            "Conter uma cópia direta de si mesma tornaria o tamanho da struct recursivamente infinito, causando erro de compilação.",
            "É obrigatório declarar um ponteiro para o próprio tipo: `struct no *prox;`, cujo tamanho é fixo."
        ],
        "keyPoint": "Structs recursivas em C devem usar ponteiro (struct no *prox), nunca instância direta."
    },
    {
        "id": "ed-tad-ce5",
        "category": "ed-tad",
        "subtopic": "1.7 Notação Assintótica",
        "statement": "Toda função `f(n)` que satisfaz `f(n) = Θ(g(n))` também satisfaz simultaneamente `f(n) = O(g(n))` e `f(n) = Ω(g(n))`.",
        "answer": True,
        "steps": [
            "Por definição (Cormen Cap. 3), f(n) = Θ(g(n)) se e somente se existem c1, c2 > 0 e n0 tais que c1·g(n) <= f(n) <= c2·g(n) para n >= n0.",
            "A desigualdade superior garante O(g(n)) e a desigualdade inferior garante Ω(g(n))."
        ],
        "keyPoint": "Θ(g(n)) é a interseção exata entre O(g(n)) e Ω(g(n))."
    },
    {
        "id": "ed-tad-ce6",
        "category": "ed-tad",
        "subtopic": "1.8 Classes de Complexidade",
        "statement": "Um algoritmo com dois laços aninhados onde o laço interno começa em `j = i + 1` até `n - 1` tem complexidade linear `O(n)`, pois o laço interno não percorre todo o vetor.",
        "answer": False,
        "steps": [
            "O total de iterações internas é (n-1) + (n-2) + ... + 1 = n(n-1)/2.",
            "Embora faça metade do trabalho de um laço completo n×n, o fator 1/2 é constante e o termo dominante continua sendo Θ(n²)."
        ],
        "keyPoint": "Laço triangular n(n-1)/2 ainda é Θ(n²), não O(n)."
    },
    {
        "id": "ed-tad-ce7",
        "category": "ed-tad",
        "subtopic": "1.10 Teorema Mestre",
        "statement": "Para a recorrência `T(n) = 2·T(n/2) + n`, aplicando o Teorema Mestre com `a = 2`, `b = 2` e `f(n) = n`, obtemos `T(n) = Θ(n log n)`.",
        "answer": True,
        "steps": [
            "Calculamos n^(log_b a) = n^(log₂ 2) = n¹ = n.",
            "Como f(n) = Θ(n) coincide com n^(log_b a), cai no Caso 2 do Teorema Mestre, multiplicando por log n -> Θ(n log n)."
        ],
        "keyPoint": "Caso 2 do Teorema Mestre: empate entre f(n) e n^(log_b a) gera fator adicional log n."
    },
    {
        "id": "ed-tad-ce8",
        "category": "ed-tad",
        "subtopic": "1.11 Complexidade Amortizada",
        "statement": "Ao inserir `n` elementos em um vetor dinâmico que dobra de capacidade toda vez que enche, o custo de pior caso de uma única inserção isolada é `O(n)`, mas o custo amortizado por inserção ao longo da sequência é `O(1)`.",
        "answer": True,
        "steps": [
            "No instante em que ocorre redimensionamento de tamanho k para 2k, copiar os k elementos custa O(k) = O(n).",
            "Contudo, a soma de todas as cópias em n inserções é menor que 2n, resultando em custo médio garantido de O(1) amortizado."
        ],
        "keyPoint": "Pior caso individual O(n) pode conviver com custo amortizado O(1) em sequências de operações."
    },
    {
        "id": "ed-tad-ce9",
        "category": "ed-tad",
        "subtopic": "1.13 Pesquisa Binária",
        "statement": "A pesquisa binária atinge complexidade `O(log n)` tanto em vetores ordenados quanto em listas simplesmente encadeadas ordenadas.",
        "answer": False,
        "steps": [
            "A pesquisa binária precisa acessar a posição `meio` diretamente em tempo O(1).",
            "Em uma lista simplesmente encadeada, avançar do início até o meio exige percorrer ponteiros em O(n), tornando a busca linear O(n) no total."
        ],
        "keyPoint": "Pesquisa binária O(log n) requer ordenação + acesso aleatório O(1) (vetores)."
    },
    {
        "id": "ed-tad-ce10",
        "category": "ed-tad",
        "subtopic": "1.14 / 1.15 Arquivos Binários",
        "statement": "Em um arquivo binário formado por registros de tamanho fixo `sizeof(Reg)`, o acesso direto ao registro de índice `k` com `fseek(fp, k * sizeof(Reg), SEEK_SET)` executa em tempo `O(1)` sem precisar ler os `k` registros anteriores.",
        "answer": True,
        "steps": [
            "Como todos os registros têm o mesmo tamanho em bytes, a posição exata no arquivo é calculada aritmeticamente.",
            "fseek atualiza o ponteiro lógico do arquivo diretamente para o offset calculado em tempo constante."
        ],
        "keyPoint": "Tamanho fixo de registro habilita acesso direto O(1) em disco via fseek."
    }
]


CLASSICAL_ED1 = [
    {
        "id": "ed-tad-cl1",
        "module": "ed-tad",
        "source": "Ziviani Cap. 1 (1.2-1.3) & Cormen 3ª ed. Cap. 17 (17.1) — Vetor Dinâmico Amortizado como TAD",
        "title": "TAD Vetor Dinâmico com Expansão Geométrica (O(1) amortizado)",
        "problem": (
            "Projete um TAD `VetorDin` em C capaz de armazenar inteiros com crescimento sob demanda (capacidade inicial 2, dobrando sempre que encher com `realloc` seguro), "
            "suportando criação, inserção no final, consulta por índice em O(1) e destruição sem vazamentos de memória."
        ),
        "idea": (
            "Mantenha internamente `int *dados`, `int tam` e `int cap`. Quando `tam == cap`, dobre `cap` para `2 * cap` usando um ponteiro temporário `tmp` no `realloc`. "
            "A expansão por fator multiplicativo garante que, em `n` inserções, o total de elementos copiados é limitado por `1 + 2 + 4 + ... < 2n`, resultando em custo amortizado `O(1)` por inserção."
        ),
        "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int *dados;
    int tam;
    int cap;
} VetorDin;

VetorDin *vd_criar(void) {
    VetorDin *vd = (VetorDin *) malloc(sizeof(VetorDin));
    if (vd == NULL) return NULL;
    vd->cap = 2;
    vd->tam = 0;
    vd->dados = (int *) malloc((size_t)vd->cap * sizeof(int));
    if (vd->dados == NULL) {
        free(vd);
        return NULL;
    }
    return vd;
}

int vd_inserir(VetorDin *vd, int valor) {
    if (vd == NULL) return 0;
    if (vd->tam == vd->cap) {
        int nova_cap = vd->cap * 2;
        int *tmp = (int *) realloc(vd->dados, (size_t)nova_cap * sizeof(int));
        if (tmp == NULL) return 0;
        vd->dados = tmp;
        vd->cap = nova_cap;
    }
    vd->dados[vd->tam++] = valor;
    return 1;
}

int vd_obter(const VetorDin *vd, int idx, int *out) {
    if (vd == NULL || idx < 0 || idx >= vd->tam) return 0;
    *out = vd->dados[idx];
    return 1;
}

void vd_destruir(VetorDin **vd) {
    if (vd != NULL && *vd != NULL) {
        free((*vd)->dados);
        free(*vd);
        *vd = NULL;
    }
}

int main(void) {
    VetorDin *v = vd_criar();
    for (int i = 1; i <= 5; i++) vd_inserir(v, i * 10);
    int val = 0;
    if (vd_obter(v, 3, &val)) {
        printf("v[3]=%d | tam=%d | cap=%d\\n", val, v->tam, v->cap);
    }
    vd_destruir(&v);
    return 0;
}""",
        "trace": (
            "• Criação: cap=2, tam=0.\n"
            "• Inserções 10 e 20: cabem no bloco inicial (tam=2, cap=2, 0 expansões).\n"
            "• Inserção 30: tam == cap (2 == 2) -> realloc dobra cap para 4 e insere 30 (tam=3, cap=4).\n"
            "• Inserção 40: cabe (tam=4, cap=4).\n"
            "• Inserção 50: tam == cap (4 == 4) -> realloc dobra cap para 8 e insere 50 (tam=5, cap=8).\n"
            "• Saída: v[3]=40 | tam=5 | cap=8; vd_destruir libera dados e struct sem leak."
        )
    },
    {
        "id": "ed-tad-cl2",
        "module": "ed-tad",
        "source": "Ziviani Cap. 5 (5.2, pp. 334-340) & Drozdek 4ª ed. Cap. 1 (1.10, pp. 53-63) — Busca Binária em Arquivo Binário Ordenado",
        "title": "Pesquisa Binária Direta em Disco (O(log n) acessos fseek + fread)",
        "problem": (
            "Dado um arquivo binário contendo `n` registros de tamanho fixo `Reg { int chave; double valor; }` ordenados crescentemente por `chave`, "
            "implemente uma função `int buscar_binaria_disco(FILE *fp, int chave, Reg *out)` que encontre o registro em tempo `O(log n)` sem carregar o arquivo inteiro para a RAM."
        ),
        "idea": (
            "Determine `n = ftell(fp) / sizeof(Reg)` após `fseek(fp, 0L, SEEK_END)` em `O(1)`. Mantenha os índices `ini = 0` e `fim = n - 1` e, em cada iteração, "
            "calcule `meio = ini + (fim - ini) / 2`, posicione com `fseek(fp, meio * sizeof(Reg), SEEK_SET)` e leia apenas 1 registro com `fread` (espaço auxiliar `O(1)` na RAM)."
        ),
        "code": """#include <stdio.h>

typedef struct {
    int chave;
    double valor;
} Reg;

int buscar_binaria_disco(FILE *fp, int chave, Reg *out) {
    if (fp == NULL || out == NULL) return 0;
    fseek(fp, 0L, SEEK_END);
    long n = ftell(fp) / (long)sizeof(Reg);
    long ini = 0, fim = n - 1;

    while (ini <= fim) {
        long meio = ini + (fim - ini) / 2;
        Reg atual;
        fseek(fp, meio * (long)sizeof(Reg), SEEK_SET);
        if (fread(&atual, sizeof(Reg), 1, fp) != 1) return 0;

        if (atual.chave == chave) {
            *out = atual;
            return 1;
        }
        if (atual.chave < chave) {
            ini = meio + 1;
        } else {
            fim = meio - 1;
        }
    }
    return 0;
}

int main(void) {
    FILE *fp = fopen("indice.bin", "wb+");
    if (fp == NULL) return 1;
    Reg base[5] = {{10, 1.5}, {25, 2.0}, {40, 3.5}, {55, 4.0}, {70, 5.5}};
    fwrite(base, sizeof(Reg), 5, fp);

    Reg achado;
    if (buscar_binaria_disco(fp, 55, &achado)) {
        printf("Encontrado: chave=%d valor=%.1f\\n", achado.chave, achado.valor);
    }
    fclose(fp);
    return 0;
}""",
        "trace": (
            "Arquivo com 5 registros ordenados: [10, 25, 40, 55, 70], busca por chave=55:\n"
            "• Passo 1: ini=0, fim=4 -> meio=2. fseek para registro 2 (chave=40). 40 < 55 -> ini=3.\n"
            "• Passo 2: ini=3, fim=4 -> meio=3. fseek para registro 3 (chave=55). 55 == 55 -> retorna 1 com valor=4.0.\n"
            "• Complexidade: apenas 2 acessos a disco (O(log n)) e espaço O(1) em RAM."
        )
    }
]


SIMULADO_ED1 = {
    "id": "ed-sim-1",
    "title": "Simulado Oficial ED 01 — TAD, Complexidade e Arquivos",
    "subtitle": "TADs (.h/.c), alocação dinâmica, nós com ->, notação assintótica (O, Ω, Θ), Teorema Mestre, complexidade amortizada, busca binária e arquivos binários.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "ed-s1-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Tipo opaco em arquivo .h",
            "prompt": "<p>Em um TAD implementado em C, o arquivo <code>pilha.h</code> declara apenas <code>typedef struct pilha Pilha;</code> e os protótipos, deixando a definição de <code>struct pilha</code> em <code>pilha.c</code>. O que o arquivo <code>main.c</code> (que inclui <code>pilha.h</code>) pode fazer?</p>",
            "code": "",
            "options": [
                "Declarar uma variável direta Pilha p; na Stack e acessar p.topo.",
                "Calcular sizeof(Pilha) para alocar memória manualmente.",
                "Declarar ponteiros Pilha *p e manipulá-los exclusivamente pelas funções do cabeçalho.",
                "Modificar os campos internos usando p->topo diretamente.",
                "Incluir pilha.c via #include para copiar a struct."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: tipo incompleto impede instanciar Pilha p; na Stack.",
                "Incorreta: sizeof de tipo incompleto gera erro de compilação.",
                "Correta! Ponteiros para tipos incompletos são totalmente válidos e garantem o encapsulamento.",
                "Incorreta: os campos são desconhecidos em main.c.",
                "Incorreta: incluir .c quebra a compilação separada e gera redefinições."
            ]
        },
        {
            "id": "ed-s1-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Destruição segura de TAD com ponteiro duplo",
            "prompt": "<p>Por que destrutores de TAD em C costumam receber ponteiro para ponteiro, como <code>void tad_destruir(Tad **p)</code>, em vez de apenas <code>Tad *p</code>?</p>",
            "code": "void tad_destruir(Tad **p) {\n    if (p != NULL && *p != NULL) {\n        free(*p);\n        *p = NULL;\n    }\n}",
            "options": [
                "Porque free() só aceita ponteiro duplo em C99.",
                "Para poder liberar a estrutura (*p) e também aterrar o ponteiro do chamador para NULL, evitando dangling pointer.",
                "Porque structs sempre exigem dois níveis de free().",
                "Para transformar a alocação da Heap em Stack.",
                "Porque NULL ocupa dois ponteiros na arquitetura 64-bit."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: free() recebe void * simples (*p).",
                "Correta! Sem **, p = NULL alteraria apenas a cópia local do parâmetro, deixando o ponteiro original pendurado.",
                "Incorreta: cada malloc exige um free correspondente.",
                "Incorreta: não há conversão de Heap para Stack.",
                "Incorreta: NULL é apenas um valor de ponteiro nulo."
            ]
        },
        {
            "id": "ed-s1-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Alocação e redimensionamento na Heap",
            "prompt": "<p>Qual alternativa apresenta o padrão <strong>CORRETO</strong> ao expandir um vetor dinâmico com <code>realloc</code>?</p>",
            "code": "",
            "options": [
                "v = (int *) realloc(v, novo * sizeof(int));",
                "int *tmp = (int *) realloc(v, novo * sizeof(int)); if (tmp != NULL) v = tmp;",
                "free(v); v = (int *) realloc(v, novo * sizeof(int));",
                "v = (int *) calloc(v, novo * sizeof(int));",
                "realloc(v, novo);"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: se realloc falhar (retornar NULL), v original é perdido (memory leak).",
                "Correta! Verifica tmp != NULL antes de sobrescrever v.",
                "Incorreta: chamar free(v) antes invalida v e causa use-after-free no realloc.",
                "Incorreta: calloc não recebe ponteiro existente como primeiro argumento.",
                "Incorreta: esquece sizeof(int) e descarta o novo ponteiro retornado."
            ]
        },
        {
            "id": "ed-s1-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Operador seta e encadeamento de nós",
            "prompt": "<p>Considere dois nós <code>a</code> e <code>b</code> alocados na Heap (<code>a-&gt;dado = 10; b-&gt;dado = 20; a-&gt;prox = b; b-&gt;prox = NULL;</code>). Qual é o valor de <code>a-&gt;prox-&gt;dado</code>?</p>",
            "code": "",
            "options": [
                "10",
                "20",
                "NULL",
                "O endereço de memória de b",
                "Erro de compilação por encadear dois operadores ->"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: 10 é a->dado.",
                "Correta! a->prox vale b, portanto (a->prox)->dado é b->dado = 20.",
                "Incorreta: b->prox é NULL, mas b->dado é 20.",
                "Incorreta: a->prox é o endereço de b, mas ->dado lê o inteiro 20.",
                "Incorreta: o operador -> associa da esquerda para a direita perfeitamente."
            ]
        },
        {
            "id": "ed-s1-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Hierarquia assintótica de funções",
            "prompt": "<p>Qual das funções abaixo cresce <strong>mais lentamente</strong> quando <code>n → ∞</code>?</p>",
            "code": "",
            "options": [
                "n^(0.5)",
                "n log₂ n",
                "(log₂ n)³",
                "0.001 n",
                "1.01^n"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: n^(0.5) domina qualquer potência de log n.",
                "Incorreta: n log n é maior que n e que n^(0.5).",
                "Correta! Qualquer polilogaritmo (log n)^k cresce estritamente mais devagar que n^ε para todo ε > 0.",
                "Incorreta: constante pequena 0.001 não muda o grau linear Θ(n).",
                "Incorreta: 1.01^n é exponencial (base > 1) e domina todas as outras."
            ]
        },
        {
            "id": "ed-s1-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Análise de laço dependente",
            "prompt": "<p>Qual a complexidade de tempo assintótica (<code>Θ</code>) da função abaixo em função de <code>n</code>?</p>",
            "code": "int calc(int n) {\n    int s = 0;\n    for (int i = 1; i <= n; i *= 2) {\n        for (int j = 0; j < i; j++) {\n            s++;\n        }\n    }\n    return s;\n}",
            "options": [
                "Θ(log n)",
                "Θ(n)",
                "Θ(n log n)",
                "Θ(n²)",
                "Θ(n² log n)"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: o laço interno não é O(1), ele soma i iterações.",
                "Correta! O laço interno executa 1 + 2 + 4 + ... + n = 2n - 1 (ou < 2n) passos no total, resultando em Θ(n)!",
                "Incorreta: atenção! O interno vai até i (que dobra), não até n; por isso é série geométrica Θ(n), não Θ(n log n).",
                "Incorreta: muito abaixo de quadrático.",
                "Incorreta: crescimento linear em n."
            ]
        },
        {
            "id": "ed-s1-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Teorema Mestre na prática",
            "prompt": "<p>Resolva a recorrência <code>T(n) = 8·T(n/2) + n²</code> (com <code>T(1) = 1</code>) pelo Teorema Mestre:</p>",
            "code": "",
            "options": [
                "Θ(n²)",
                "Θ(n² log n)",
                "Θ(n³)",
                "Θ(n³ log n)",
                "Θ(8^n)"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: f(n) = n² perde para n^(log₂ 8) = n³.",
                "Incorreta: não há empate entre f(n) e n³.",
                "Correta! a=8, b=2 -> n^(log₂ 8) = n³. Como n² = O(n^(3 - 1)), aplica-se o Caso 1 -> Θ(n³).",
                "Incorreta: fator log n só aparece no Caso 2 (empate).",
                "Incorreta: divisão por 2 gera crescimento polinomial em n, não exponencial."
            ]
        },
        {
            "id": "ed-s1-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Complexidade amortizada e pior caso",
            "prompt": "<p>Em um vetor dinâmico com estratégia de dobrar a capacidade ao encher, qual afirmação é verdadeira sobre uma sequência de <code>n</code> inserções ao final?</p>",
            "code": "",
            "options": [
                "Toda inserção individual custa O(1) no pior caso.",
                "Uma inserção isolada pode custar O(n) no pior caso (quando realoca), mas o custo amortizado por inserção é O(1).",
                "O custo amortizado é O(log n) porque a capacidade dobra em potências de 2.",
                "O espaço total alocado cresce para O(n²).",
                "O custo total das n inserções é Θ(n log n)."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: quando tam == cap, a cópia dos elementos custa O(n).",
                "Correta! A soma geométrica das cópias é < 2n, mantendo o custo total das n inserções em Θ(n), isto é, O(1) amortizado.",
                "Incorreta: o número de realocações é O(log n), mas a soma das cópias é O(n), logo por inserção dá O(1).",
                "Incorreta: a capacidade máxima é no máximo 2n = O(n).",
                "Incorreta: o custo total é Θ(n)."
            ]
        },
        {
            "id": "ed-s1-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Recursão e espaço na Call Stack",
            "prompt": "<p>Qual é a complexidade de <strong>espaço auxiliar na pilha de chamadas</strong> da pesquisa binária implementada de forma <strong>recursiva</strong> sobre um vetor ordenado de <code>n</code> elementos?</p>",
            "code": "",
            "options": [
                "O(1)",
                "O(log n)",
                "O(n)",
                "O(n log n)",
                "O(n²)"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: O(1) é o espaço da versão iterativa (while); a versão recursiva empilha frames.",
                "Correta! A árvore de chamadas tem profundidade máxima ⌊log₂ n⌋ + 1, consumindo O(log n) na Stack.",
                "Incorreta: só seria O(n) se o problema diminuísse de 1 em 1.",
                "Incorreta: cada nível guarda apenas O(1) variáveis locais.",
                "Incorreta: profundidade é logarítmica."
            ]
        },
        {
            "id": "ed-s1-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Acesso direto em arquivos binários",
            "prompt": "<p>Um TAD gerencia um arquivo binário de registros <code>Cliente</code> de tamanho 64 bytes cada, aberto em modo <code>\"rb+\"</code>. Para atualizar diretamente o registro de índice <code>4</code> (5º registro), qual sequência está correta?</p>",
            "code": "",
            "options": [
                "fseek(fp, 4L * sizeof(Cliente), SEEK_SET); fwrite(&c, sizeof(Cliente), 1, fp);",
                "fseek(fp, 5L * sizeof(Cliente), SEEK_SET); fwrite(&c, sizeof(Cliente), 1, fp);",
                "rewind(fp); fwrite(&c, sizeof(Cliente), 4, fp);",
                "fseek(fp, 4L * sizeof(Cliente), SEEK_END); fwrite(&c, sizeof(Cliente), 1, fp);",
                "fprintf(fp, \"%d\", c.id);"
            ],
            "correct": 0,
            "explanations": [
                "Correta! Índice 0 está em 0, índice 4 está exatamente em 4 * sizeof(Cliente) a partir de SEEK_SET.",
                "Incorreta: 5 * sizeof(Cliente) gravaria no 6º registro (índice 5).",
                "Incorreta: tentaria gravar 4 registros consecutivos no início do arquivo.",
                "Incorreta: avança além do fim do arquivo a partir de SEEK_END.",
                "Incorreta: fprintf grava texto formatado, corrompendo o layout binário fixo."
            ]
        },
        {
            "id": "ed-s1-q11",
            "part": 2,
            "type": "trace",
            "points": 1.0,
            "title": "Teste de mesa: Pesquisa binária com contagem de comparações",
            "prompt": "<p>Execute manualmente o programa em C abaixo, informe a saída exata no console e explique o funcionamento das variáveis <code>ini</code>, <code>fim</code> e <code>meio</code>.</p>",
            "code": (
                "#include <stdio.h>\n\n"
                "int main(void) {\n"
                "    int v[6] = {4, 8, 15, 16, 23, 42};\n"
                "    int ini = 0, fim = 5, comps = 0, alvo = 23;\n"
                "    int achou = -1;\n"
                "    while (ini <= fim) {\n"
                "        int meio = (ini + fim) / 2;\n"
                "        comps++;\n"
                "        if (v[meio] == alvo) {\n"
                "            achou = meio;\n"
                "            break;\n"
                "        }\n"
                "        if (v[meio] < alvo) {\n"
                "            ini = meio + 1;\n"
                "        } else {\n"
                "            fim = meio - 1;\n"
                "        }\n"
                "    }\n"
                "    printf(\"%d %d\\n\", achou, comps);\n"
                "    return 0;\n"
                "}"
            ),
            "partAPrompt": "Parte A (0,6 pt): Qual é a saída exata impressa no console (stdout)?",
            "partAPoints": 0.6,
            "expectedOutput": "4 2\n",
            "partBPrompt": "Parte B (0,4 pt): Explique as duas iterações executadas (valores de ini, fim, meio e v[meio]) e indique a complexidade no pior caso.",
            "partBPoints": 0.4,
            "partBKeywords": ["meio", "ini", "fim", "2", "4", "15", "23", "log"],
            "partBModel": "Na 1ª iteração, ini=0 e fim=5 dão meio=2 (v[2]=15, comps=1). Como 15 < 23, ini passa para 3. Na 2ª iteração, ini=3 e fim=5 dão meio=4 (v[4]=23, comps=2), encontrando o alvo no índice 4. A complexidade no pior caso é O(log n).",
            "traceSteps": [
                {"line": 4, "vars": {"ini": "0", "fim": "5", "comps": "0", "achou": "-1"}, "note": "Inicializa intervalo [0..5] para buscar alvo = 23."},
                {"line": 8, "vars": {"meio": "2", "v[2]": "15", "comps": "1"}, "note": "1ª iteração: (0+5)/2 = 2; v[2]=15 < 23."},
                {"line": 14, "vars": {"ini": "3", "fim": "5"}, "note": "Descarta metade esquerda: ini = 2 + 1 = 3."},
                {"line": 8, "vars": {"meio": "4", "v[4]": "23", "comps": "2"}, "note": "2ª iteração: (3+5)/2 = 4; v[4]=23 == alvo."},
                {"line": 10, "vars": {"achou": "4", "comps": "2"}, "note": "Armazena achou = 4 e encerra o laço com break."},
                {"line": 19, "vars": {"stdout": "4 2"}, "note": "Imprime '4 2'."}
            ]
        },
        {
            "id": "ed-s1-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: TAD Lista Dinâmica e Ponteiros",
            "prompt": "<p>O código abaixo deveria criar uma estrutura <code>Vetor</code> na Heap, preencher seus <code>n</code> elementos e liberá-la corretamente. Encontre os <strong>4 bugs</strong> indicando a linha e a correção.</p>",
            "numberedCode": [
                "#include <stdio.h>",
                "#include <stdlib.h>",
                "",
                "typedef struct {",
                "    int *dados;",
                "    int n;",
                "} Vetor;",
                "",
                "Vetor *criar_vetor(int n) {",
                "    Vetor *v = (Vetor *) malloc(sizeof(Vetor *));",
                "    v.n = n;",
                "    v->dados = (int *) malloc(n * sizeof(int));",
                "    return v;",
                "}",
                "",
                "int main(void) {",
                "    Vetor *v = criar_vetor(3);",
                "    for (int i = 0; i <= v->n; i++) {",
                "        v->dados[i] = i * 10;",
                "    }",
                "    free(v);",
                "    free(v->dados);",
                "    return 0;",
                "}"
            ],
            "bugs": [
                {
                    "line": 10,
                    "altLines": [],
                    "problem": "malloc(sizeof(Vetor *)) aloca apenas o tamanho de um ponteiro (4/8 bytes) em vez de sizeof(Vetor) bytes (e não checa NULL).",
                    "fix": "Vetor *v = (Vetor *) malloc(sizeof(Vetor)); if (v == NULL) return NULL;",
                    "keywords": ["sizeof(vetor)", "ponteiro", "malloc"]
                },
                {
                    "line": 11,
                    "altLines": [],
                    "problem": "Usa operador ponto (v.n) em um ponteiro Vetor *v em vez do operador seta (v->n).",
                    "fix": "v->n = n;",
                    "keywords": ["->", "seta", "v->n", "ponto"]
                },
                {
                    "line": 18,
                    "altLines": [],
                    "problem": "Condição i <= v->n escreve em v->dados[v->n], causando buffer overflow.",
                    "fix": "for (int i = 0; i < v->n; i++) {",
                    "keywords": ["i < v->n", "overflow", "limite", "<="]
                },
                {
                    "line": 22,
                    "altLines": [21],
                    "problem": "Ordem invertida de liberação (use-after-free): free(v) libera a struct antes de acessar v->dados em free(v->dados).",
                    "fix": "Chamar free(v->dados); antes de free(v); e depois atribuir v = NULL;.",
                    "keywords": ["free", "ordem", "use-after-free", "antes", "dados"]
                }
            ]
        },
        {
            "id": "ed-s1-q13",
            "part": 2,
            "type": "step_code",
            "points": 1.0,
            "title": "Implementação Guiada: Pesquisa Binária Dinâmica O(log n)",
            "prompt": "<p>Responda à pergunta teórica da Parte A e complete o programa em C na Parte B.</p>",
            "partAPrompt": "Parte A (0,4 pt): Qual é a diferença assintótica entre pesquisa sequencial e pesquisa binária em um vetor de tamanho n, e qual pré-condição obrigatória a pesquisa binária exige?",
            "partAPoints": 0.4,
            "partAKeywords": ["ordenado", "log", "n", "sequencial", "binaria", "metade"],
            "partAModel": "A pesquisa sequencial tem pior caso O(n), enquanto a pesquisa binária tem pior caso O(log n) por descartar metade do intervalo a cada comparação. Porém, a pesquisa binária exige obrigatoriamente que o vetor esteja previamente ordenado e permita acesso direto por índice.",
            "partBPrompt": "Parte B (0,6 pt): Leia um inteiro n (>= 1), aloque dinamicamente um vetor de n inteiros com malloc, leia os n valores ordenados e um inteiro alvo x. Implemente `int busca_binaria(int *v, int n, int x, int *comps)` que retorna o índice de x (ou -1 se não encontrar) e grava em `*comps` a quantidade de comparações `v[meio]` realizadas. Imprima exatamente `Idx: <idx> | Comps: <comps>\\n` e libere a memória com `free`.",
            "partBPoints": 0.6,
            "ioExample": "Entrada:\n5\n10 20 30 40 50\n40\n\nSaída:\nIdx: 3 | Comps: 2",
            "starter": (
                "#include <stdio.h>\n"
                "#include <stdlib.h>\n\n"
                "int busca_binaria(int *v, int n, int x, int *comps) {\n"
                "    // Retorne o indice de x (ou -1) e conte as comparacoes em *comps\n"
                "    return -1;\n"
                "}\n\n"
                "int main(void) {\n"
                "    int n, x, i, idx;\n"
                "    int comps = 0;\n"
                "    scanf(\"%d\", &n);\n"
                "    // Aloque v com malloc, leia os n valores e x, chame busca_binaria, imprima e libere\n"
                "    return 0;\n"
                "}\n"
            ),
            "tests": [
                {"in": "5\n10 20 30 40 50\n40\n", "out": "Idx: 3 | Comps: 2\n"},
                {"in": "4\n5 12 18 25\n7\n", "out": "Idx: -1 | Comps: 2\n"},
                {"in": "6\n2 4 6 8 10 12\n6\n", "out": "Idx: 2 | Comps: 1\n"}
            ],
            "modelCode": (
                "#include <stdio.h>\n"
                "#include <stdlib.h>\n\n"
                "int busca_binaria(int *v, int n, int x, int *comps) {\n"
                "    int ini = 0;\n"
                "    int fim = n - 1;\n"
                "    *comps = 0;\n"
                "    while (ini <= fim) {\n"
                "        int meio = (ini + fim) / 2;\n"
                "        *comps = *comps + 1;\n"
                "        if (v[meio] == x) {\n"
                "            return meio;\n"
                "        }\n"
                "        if (v[meio] < x) {\n"
                "            ini = meio + 1;\n"
                "        } else {\n"
                "            fim = meio - 1;\n"
                "        }\n"
                "    }\n"
                "    return -1;\n"
                "}\n\n"
                "int main(void) {\n"
                "    int n, x, i, idx;\n"
                "    int comps = 0;\n"
                "    scanf(\"%d\", &n);\n"
                "    int *v = (int *) malloc(n * sizeof(int));\n"
                "    for (i = 0; i < n; i++) {\n"
                "        scanf(\"%d\", &v[i]);\n"
                "    }\n"
                "    scanf(\"%d\", &x);\n"
                "    idx = busca_binaria(v, n, x, &comps);\n"
                "    printf(\"Idx: %d | Comps: %d\\n\", idx, comps);\n"
                "    free(v);\n"
                "    return 0;\n"
                "}\n"
            ),
            "solutionNote": "busca_binaria mantém *comps atualizado a cada iteração do laço O(log n) e devolve o índice ou -1; main aloca com malloc e libera com free."
        },
        {
            "id": "ed-s1-q14",
            "part": 2,
            "type": "code",
            "points": 2.0,
            "title": "Problema Completo: Resumo Dinâmico e Ponteiro de Struct",
            "prompt": (
                "<p>Escreva um programa em C que:</p>"
                "<ol>"
                "<li>Defina uma struct <code>Registro</code> com dois campos inteiros: <code>id</code> e <code>pontos</code>.</li>"
                "<li>Leia um inteiro <code>n</code> (1 &lt;= n &lt;= 50) e leia <code>n</code> pares <code>id pontos</code> para um vetor <code>Registro lista[50]</code>.</li>"
                "<li>Implemente uma função <code>int buscar_maior_idx(Registro *v, int n, int *soma_total)</code> que percorre o vetor usando <code>v[i]</code>, acumula em <code>*soma_total</code> a soma dos pontos de todos os registros e retorna o índice do registro com maior pontuação (em caso de empate, o de menor índice).</li>"
                "<li>No <code>main</code>, obtenha um ponteiro <code>Registro *melhor = &amp;lista[idx];</code> e imprima usando o operador seta (<code>-&gt;</code>) exatamente: <code>Melhor ID: &lt;id&gt; (&lt;pontos&gt; pts) | Total: &lt;soma_total&gt;</code> seguido de quebra de linha.</li>"
                "</ol>"
            ),
            "ioExample": "Entrada:\n3\n101 40\n102 85\n103 60\n\nSaída:\nMelhor ID: 102 (85 pts) | Total: 185",
            "starter": (
                "#include <stdio.h>\n\n"
                "typedef struct {\n"
                "    int id;\n"
                "    int pontos;\n"
                "} Registro;\n\n"
                "int buscar_maior_idx(Registro *v, int n, int *soma_total) {\n"
                "    // Retorne o indice do maior e grave a soma total em *soma_total\n"
                "    return 0;\n"
                "}\n\n"
                "int main(void) {\n"
                "    Registro lista[50];\n"
                "    int n, i, soma = 0, idx;\n"
                "    scanf(\"%d\", &n);\n"
                "    // Leia os n registros, chame buscar_maior_idx e imprima via ponteiro ->\n"
                "    return 0;\n"
                "}\n"
            ),
            "tests": [
                {"in": "3\n101 40\n102 85\n103 60\n", "out": "Melhor ID: 102 (85 pts) | Total: 185\n"},
                {"in": "4\n10 50\n20 50\n30 20\n40 10\n", "out": "Melhor ID: 10 (50 pts) | Total: 130\n"},
                {"in": "1\n77 95\n", "out": "Melhor ID: 77 (95 pts) | Total: 95\n"}
            ],
            "modelCode": (
                "#include <stdio.h>\n\n"
                "typedef struct {\n"
                "    int id;\n"
                "    int pontos;\n"
                "} Registro;\n\n"
                "int buscar_maior_idx(Registro *v, int n, int *soma_total) {\n"
                "    int i;\n"
                "    int melhor_idx = 0;\n"
                "    *soma_total = 0;\n"
                "    for (i = 0; i < n; i++) {\n"
                "        *soma_total = *soma_total + v[i].pontos;\n"
                "        if (v[i].pontos > v[melhor_idx].pontos) {\n"
                "            melhor_idx = i;\n"
                "        }\n"
                "    }\n"
                "    return melhor_idx;\n"
                "}\n\n"
                "int main(void) {\n"
                "    Registro lista[50];\n"
                "    int n, i;\n"
                "    int soma = 0;\n"
                "    scanf(\"%d\", &n);\n"
                "    for (i = 0; i < n; i++) {\n"
                "        scanf(\"%d %d\", &lista[i].id, &lista[i].pontos);\n"
                "    }\n"
                "    int idx = buscar_maior_idx(lista, n, &soma);\n"
                "    Registro *melhor = &lista[idx];\n"
                "    printf(\"Melhor ID: %d (%d pts) | Total: %d\\n\", melhor->id, melhor->pontos, soma);\n"
                "    return 0;\n"
                "}\n"
            ),
            "solutionNote": "A função varre os n registros em O(n), devolvendo o índice máximo com desempate estrito (>) pelo menor índice e somando os pontos via *soma_total; no main, melhor->id e melhor->pontos usam o operador seta."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo ed-tad."""
    return {
        "topics": TOPICS_ED1,
        "mcqs": MCQ_ED1,
        "certo_errado": CERTO_ERRADO_ED1,
        "classical": CLASSICAL_ED1,
        "simulado": SIMULADO_ED1,
    }
