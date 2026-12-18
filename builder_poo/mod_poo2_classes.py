"""Módulo 2 de Programação Orientada a Objetos — Classes, Objetos e Referências na Heap."""
from __future__ import annotations


TOPICS_POO2 = [
    {
        "id": "poo-2-1",
        "num": "2.1",
        "title": "Abstração: Do Domínio Real à Classe e ao Objeto (Instância)",
        "pdfRef": "Caelum Cap. 4 (4.2-4.4, pp. 34-37); Javanotes Cap. 5 (5.1.1, p. 203)",
        "summary": "Compreenda como a abstração extrai apenas os dados e comportamentos relevantes de uma entidade do domínio para definir uma classe (molde) e instanciar objetos independentes na memória.",
        "conceptHtml": (
            "<p>A <strong>abstração</strong> consiste em observar uma entidade do mundo real (como uma conta bancária, um aluno ou um produto) e filtrar apenas "
            "os <em>atributos</em> (estado) e <em>métodos</em> (comportamento) relevantes para o sistema que está sendo construído. "
            "A <strong>classe</strong> é o projeto ou molde abstrato que descreve essa estrutura; o <strong>objeto</strong> (ou <em>instância</em>) é a materialização concreta criada em tempo de execução a partir desse molde.</p>"
            "<p><strong>Analogia:</strong> A classe é a planta arquitetônica de uma casa (define que toda casa terá quartos, cor da fachada e porta que abre). "
            "Os objetos são as casas construídas no condomínio a partir da mesma planta: cada uma ocupa seu próprio lote na memória e possui valores próprios (uma é azul com 2 quartos, outra é branca com 3 quartos).</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, você modelava dados com <code>struct Conta { int numero; double saldo; };</code> alocada com <code>malloc</code> "
            "e liberada com <code>free</code>, mantendo as funções separadas da estrutura. Em POO com Java, a <code>class Conta</code> une os dados e as operações no mesmo molde, "
            "e o operador <code>new</code> substitui o <code>malloc</code> enquanto o Garbage Collector dispensa o <code>free</code> manual.</p>"
        ),
        "language": "java",
        "code": """class Conta {
    int numero;
    String titular;
    double saldo;

    void exibirResumo() {
        System.out.println("Conta #" + numero + " (" + titular + "): R$ " + saldo);
    }
}

public class Main {
    public static void main(String[] args) {
        Conta c1 = new Conta();
        c1.numero = 101;
        c1.titular = "Ana";
        c1.saldo = 500.0;

        Conta c2 = new Conta();
        c2.numero = 102;
        c2.titular = "Bruno";
        c2.saldo = 1200.0;

        c1.exibirResumo();
        c2.exibirResumo();
    }
}""",
        "logicSteps": [
            "Definir a classe Conta estabelece um novo tipo de dado composto com atributos (numero, titular, saldo) e comportamento (exibirResumo).",
            "A classe em si não guarda valores de cliente: ela funciona apenas como especificação em tempo de compilação e metadado na JVM.",
            "Cada execução de new Conta() instancia um objeto distinto na Heap, permitindo que c1 e c2 possuam estados independentes."
        ],
        "pitfall": (
            "Confundir <strong>classe</strong> com <strong>objeto</strong>: tentar acessar atributos de instância usando o nome da classe (ex.: <code>Conta.saldo = 100;</code>) "
            "gera erro de compilação, pois <code>saldo</code> só existe dentro de uma instância criada com <code>new</code>."
        ),
        "memoryDiagram": {
            "caption": "Na Stack ficam as referências c1 e c2; na Heap ficam dois objetos Conta independentes criados pelo molde da classe.",
            "cells": [
                {"idx": 0, "addr": "Stack:c1", "val": "0x1A00", "tag": "Referência c1"},
                {"idx": 1, "addr": "Stack:c2", "val": "0x2B40", "tag": "Referência c2"},
                {"idx": 2, "addr": "0x1A00", "val": "101 | Ana | 500.0", "tag": "Objeto Conta (Heap)"},
                {"idx": 3, "addr": "0x2B40", "val": "102 | Bruno | 1200.0", "tag": "Objeto Conta (Heap)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-1",
                "tabLabel": "Classe vs Objeto",
                "badge": "1D • Instanciação",
                "title": "Moldando duas instâncias independentes de Conta",
                "desc": "Acompanhe como c1 e c2 recebem endereços distintos na Heap ao executar new Conta().",
                "kind": "1d",
                "codeLines": [
                    "Conta c1 = new Conta();",
                    "c1.numero = 101; c1.saldo = 500.0;",
                    "Conta c2 = new Conta();",
                    "c2.numero = 102; c2.saldo = 1200.0;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"c1": "0x1A00", "c1.saldo": "0.0"},
                        "note": "new Conta() aloca o 1º objeto na Heap e retorna a referência 0x1A00 para c1.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "c1", "val": "0x1A00", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x1A00", "label": "Conta #1", "val": "0 | null | 0.0", "active": True, "ptrs": ["c1"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"c1": "0x1A00", "c1.numero": "101", "c1.saldo": "500.0"},
                        "note": "Os campos do objeto em 0x1A00 são preenchidos via referência c1.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "c1", "val": "0x1A00", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x1A00", "label": "Conta #1", "val": "101 | 500.0", "active": True, "ptrs": ["c1"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"c1": "0x1A00", "c2": "0x2B40"},
                        "note": "new Conta() aloca um 2º objeto separado em 0x2B40, sem sobrescrever c1.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "c1", "val": "0x1A00", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x1A00", "label": "Conta #1", "val": "101 | 500.0", "active": False, "ptrs": ["c1"]},
                            {"idx": 2, "addr": "Stack", "label": "c2", "val": "0x2B40", "active": True, "ptrs": []},
                            {"idx": 3, "addr": "0x2B40", "label": "Conta #2", "val": "0 | 0.0", "active": True, "ptrs": ["c2"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"c1.saldo": "500.0", "c2.saldo": "1200.0"},
                        "note": "Alterar c2 afeta exclusivamente o objeto 0x2B40; c1 permanece intacto.",
                        "cells": [
                            {"idx": 0, "addr": "0x1A00", "label": "Conta #1", "val": "101 | 500.0", "active": False, "ptrs": ["c1"]},
                            {"idx": 1, "addr": "0x2B40", "label": "Conta #2", "val": "102 | 1200.0", "active": True, "ptrs": ["c2"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-2-2",
        "num": "2.2",
        "title": "Atributos (Variáveis de Instância) e Valores Padrão na Heap",
        "pdfRef": "Caelum Cap. 4 (4.3-4.4, pp. 36-37); Javanotes Cap. 5 (5.2.1, p. 212)",
        "summary": "Entenda a diferença entre variáveis locais na Stack (sem valor padrão) e variáveis de instância na Heap (zeradas automaticamente pela JVM na alocação).",
        "conceptHtml": (
            "<p><strong>Atributos</strong> (ou <em>variáveis de instância</em>) são declarados diretamente no corpo da classe, fora de qualquer método. "
            "Quando um objeto é criado na Heap com <code>new</code>, a JVM garante que todos os seus atributos recebam um <strong>valor padrão</strong> determinístico antes de qualquer uso: "
            "<code>0</code> para inteiros (<code>byte</code>, <code>short</code>, <code>int</code>, <code>long</code>), <code>0.0</code> para ponto flutuante (<code>float</code>, <code>double</code>), "
            "<code>false</code> para <code>boolean</code>, <code>'\\u0000'</code> para <code>char</code> e <code>null</code> para qualquer tipo por referência (como <code>String</code>).</p>"
            "<p><strong>Analogia:</strong> Ao comprar um caderno pautado novo (objeto na Heap), todas as páginas vêm limpas e padronizadas; já um rascunho solto na mesa (variável local na Stack) "
            "não é preenchido por padrão e o compilador exige que você escreva nele antes de lê-lo.</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, alocar uma struct com <code>malloc</code> deixava lixo de memória nos campos, exigindo <code>calloc</code> ou atribuição manual até o <code>free</code>. "
            "Em Java, <code>new</code> comporta-se como <code>calloc</code> para atributos da Heap (zerando bits) e o Garbage Collector (GC) cuida da liberação sem <code>free</code>, enquanto variáveis locais na Stack não recebem valor padrão e falham na compilação se lidas antes de inicializadas.</p>"
        ),
        "language": "java",
        "code": """class Produto {
    int codigo;        // default: 0
    double preco;      // default: 0.0
    boolean ativo;     // default: false
    String descricao;  // default: null
}

public class Main {
    public static void main(String[] args) {
        Produto p = new Produto();
        System.out.println("codigo=" + p.codigo);
        System.out.println("preco=" + p.preco);
        System.out.println("ativo=" + p.ativo);
        System.out.println("descricao=" + p.descricao);

        int local;
        // System.out.println(local); // ERRO DE COMPILACAO: local nao inicializada
        local = 10;
        System.out.println("local=" + local);
    }
}""",
        "logicSteps": [
            "Ao executar new Produto(), a JVM reserva espaço na Heap para todos os atributos e zera os bytes da instância.",
            "Campos primitivos numéricos iniciam em 0 / 0.0, boolean inicia em false e referências como String iniciam em null.",
            "Variáveis locais declaradas dentro de métodos residem na Stack e não recebem inicialização automática."
        ],
        "pitfall": (
            "Assumir que uma <code>String</code> ou outro atributo de referência começa como texto vazio <code>\"\"</code>: "
            "o padrão na Heap é <code>null</code>, e chamar <code>p.descricao.length()</code> sem verificar causa <code>NullPointerException</code>."
        ),
        "memoryDiagram": {
            "caption": "Objeto Produto na Heap recebe valores padrão da JVM; variável local na Stack exige atribuição explícita.",
            "cells": [
                {"idx": 0, "addr": "Stack:p", "val": "0x3000", "tag": "Referência p"},
                {"idx": 1, "addr": "Stack:local", "val": "10", "tag": "Variável local (sem default)"},
                {"idx": 2, "addr": "0x3000+0", "val": "0", "tag": "p.codigo (int default)"},
                {"idx": 3, "addr": "0x3000+4", "val": "0.0", "tag": "p.preco (double default)"},
                {"idx": 4, "addr": "0x3000+12", "val": "false", "tag": "p.ativo (boolean default)"},
                {"idx": 5, "addr": "0x3000+16", "val": "null", "tag": "p.descricao (ref default)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-2",
                "tabLabel": "Defaults na Heap",
                "badge": "1D • Inicialização",
                "title": "Valores padrão atribuídos pelo operador new",
                "desc": "Observe os valores iniciais imediatos após a alocação de Produto na Heap.",
                "kind": "1d",
                "codeLines": [
                    "Produto p = new Produto();",
                    "p.codigo = 7;",
                    "p.ativo = true;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p.codigo": "0", "p.preco": "0.0", "p.ativo": "false", "p.descricao": "null"},
                        "note": "A JVM aloca o objeto em 0x3000 e inicializa todos os 4 atributos com seus defaults.",
                        "cells": [
                            {"idx": 0, "addr": "0x3000", "label": "codigo", "val": "0", "active": True, "ptrs": ["p"]},
                            {"idx": 1, "addr": "0x3004", "label": "preco", "val": "0.0", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x300C", "label": "ativo", "val": "false", "active": True, "ptrs": []},
                            {"idx": 3, "addr": "0x3010", "label": "descricao", "val": "null", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p.codigo": "7", "p.preco": "0.0", "p.ativo": "false", "p.descricao": "null"},
                        "note": "p.codigo passa de 0 para 7; os demais campos mantêm seus valores padrão.",
                        "cells": [
                            {"idx": 0, "addr": "0x3000", "label": "codigo", "val": "7", "active": True, "ptrs": ["p"]},
                            {"idx": 1, "addr": "0x3004", "label": "preco", "val": "0.0", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x300C", "label": "ativo", "val": "false", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "0x3010", "label": "descricao", "val": "null", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"p.codigo": "7", "p.preco": "0.0", "p.ativo": "true", "p.descricao": "null"},
                        "note": "p.ativo passa a true; descricao continua null até ser associada a uma String.",
                        "cells": [
                            {"idx": 0, "addr": "0x3000", "label": "codigo", "val": "7", "active": False, "ptrs": ["p"]},
                            {"idx": 1, "addr": "0x3004", "label": "preco", "val": "0.0", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x300C", "label": "ativo", "val": "true", "active": True, "ptrs": []},
                            {"idx": 3, "addr": "0x3010", "label": "descricao", "val": "null", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-2-3",
        "num": "2.3",
        "title": "Métodos de Instância, Retorno e Troca de Mensagens (transfere)",
        "pdfRef": "Caelum Cap. 4 (4.5-4.8, pp. 37-45); Deitel Cap. 1 (1.5.5, p. 44)",
        "summary": "Entenda como objetos colaboram enviando mensagens uns aos outros por meio de métodos de instância com parâmetros e valores de retorno (como saca, deposita e transfere).",
        "conceptHtml": (
            "<p>Um <strong>método de instância</strong> define uma ação que o objeto sabe executar sobre o próprio estado. Em OO, invocar <code>origem.transfere(destino, 200)</code> "
            "significa enviar uma <strong>mensagem</strong> ao objeto <code>origem</code> solicitando que ele realize a operação e retorne um resultado (como <code>boolean</code> indicando sucesso ou falha).</p>"
            "<p><strong>Analogia:</strong> Você não abre o cofre de uma agência para subtrair notas manualmente; você envia uma solicitação ao caixa (mensagem <code>sacar</code> ou <code>transferir</code>). "
            "O próprio objeto valida se há saldo suficiente e decide o próximo passo, preservando a consistência da operação.</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, você escrevia funções avulsas que recebiam um ponteiro de struct explicitamente, como <code>int sacar(Conta *c, double v)</code> "
            "após alocar com <code>malloc</code> (e antes de liberar com <code>free</code>). Em Java, o receptor vai à esquerda do ponto (<code>origem.sacar(v)</code>) após ser criado com <code>new</code>, "
            "não há <code>-&gt;</code>, o GC libera objetos sem uso e o método reutiliza outros métodos do próprio objeto ou do objeto destino recebido por parâmetro.</p>"
        ),
        "language": "java",
        "code": """class Conta {
    String titular;
    double saldo;

    void deposita(double valor) {
        if (valor > 0) {
            saldo += valor;
        }
    }

    boolean saca(double valor) {
        if (valor > 0 && saldo >= valor) {
            saldo -= valor;
            return true;
        }
        return false;
    }

    boolean transfere(Conta destino, double valor) {
        if (saca(valor)) {
            destino.deposita(valor);
            return true;
        }
        return false;
    }
}

public class Main {
    public static void main(String[] args) {
        Conta c1 = new Conta();
        c1.titular = "Alice";
        c1.deposita(500.0);

        Conta c2 = new Conta();
        c2.titular = "Caio";
        c2.deposita(100.0);

        boolean ok = c1.transfere(c2, 200.0);
        System.out.println("Transferiu? " + ok);
        System.out.println("Alice: " + c1.saldo + " | Caio: " + c2.saldo);
    }
}""",
        "logicSteps": [
            "saca(valor) verifica a pré-condição (valor > 0 e saldo >= valor) antes de debitar o atributo saldo e devolve true ou false.",
            "transfere(destino, valor) reaproveita saca(valor) no objeto receptor e, se bem-sucedido, envia a mensagem destino.deposita(valor).",
            "Se a origem não tiver saldo suficiente, saca(valor) retorna false e destino.deposita(valor) nunca é chamado, mantendo o total preservado."
        ],
        "pitfall": (
            "Implementar <code>transfere</code> fazendo <code>saldo -= valor; destino.saldo += valor;</code> sem checar o retorno de <code>saca</code>: "
            "isso permite saldo negativo ou cria dinheiro do nada se o saque falhar."
        ),
        "memoryDiagram": {
            "caption": "Troca de mensagens: c1.transfere(c2, 200) debita 0x1000 e envia deposita(200) para 0x2000.",
            "cells": [
                {"idx": 0, "addr": "Stack:c1", "val": "0x1000", "tag": "Receptor da mensagem"},
                {"idx": 1, "addr": "Stack:c2", "val": "0x2000", "tag": "Parâmetro destino"},
                {"idx": 2, "addr": "0x1000", "val": "Alice | saldo=300.0", "tag": "Conta c1 após saca(200)"},
                {"idx": 3, "addr": "0x2000", "val": "Caio | saldo=300.0", "tag": "Conta c2 após deposita(200)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-3",
                "tabLabel": "Mensagem transfere",
                "badge": "1D • Colaboração",
                "title": "Execução de c1.transfere(c2, 200.0)",
                "desc": "Veja o fluxo de mensagens entre duas instâncias na Heap.",
                "kind": "1d",
                "codeLines": [
                    "c1.deposita(500.0); c2.deposita(100.0);",
                    "boolean ok = c1.transfere(c2, 200.0);",
                    "if (saca(valor)) destino.deposita(valor);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"c1.saldo": "500.0", "c2.saldo": "100.0"},
                        "note": "Estado inicial antes da transferência: c1 tem 500.0 e c2 tem 100.0.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "c1.saldo", "val": "500.0", "active": True, "ptrs": ["c1"]},
                            {"idx": 1, "addr": "0x2000", "label": "c2.saldo", "val": "100.0", "active": True, "ptrs": ["c2"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"c1.saldo": "300.0", "c2.saldo": "100.0"},
                        "note": "Dentro de c1.transfere, saca(200.0) aprova e reduz c1.saldo para 300.0.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "c1.saldo", "val": "300.0", "active": True, "ptrs": ["c1"]},
                            {"idx": 1, "addr": "0x2000", "label": "c2.saldo", "val": "100.0", "active": False, "ptrs": ["c2", "destino"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"c1.saldo": "300.0", "c2.saldo": "300.0", "ok": "true"},
                        "note": "destino.deposita(200.0) soma ao saldo de c2 (300.0) e transfere retorna true.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "c1.saldo", "val": "300.0", "active": False, "ptrs": ["c1"]},
                            {"idx": 1, "addr": "0x2000", "label": "c2.saldo", "val": "300.0", "active": True, "ptrs": ["c2"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-2-4",
        "num": "2.4",
        "title": "O Operador new: Stack (Referência) x Heap (Objeto Alocado)",
        "pdfRef": "Caelum Cap. 4 (4.7, pp. 41-43); Javanotes Cap. 5 (5.1.2, pp. 205-209)",
        "summary": "Diferencie a variável de referência na Stack (que armazena apenas um ponteiro gerenciado/endereço) do objeto propriamente dito alocado dinamicamente na Heap pelo operador new.",
        "conceptHtml": (
            "<p>Em Java, declarar <code>Conta c;</code> cria apenas uma <strong>variável de referência</strong> na Stack (inicialmente vazia ou com <code>null</code>, se for atributo). "
            "Nenhum objeto existe ainda! O objeto só nasce quando executamos o operador <code>new Conta()</code>, que aloca memória na <strong>Heap</strong>, inicializa os campos "
            "e devolve a referência (o endereço lógico do objeto) para ser guardada na variável da Stack.</p>"
            "<p><strong>Analogia:</strong> A variável na Stack é um cartão com o endereço de um apartamento; o objeto na Heap é o apartamento em si. "
            "Guardar um endereço no bolso não cria um prédio — construir o apartamento equivale ao <code>new</code>.</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, <code>Conta *c;</code> ficava na Stack (ponteiro não inicializado) até receber o retorno de <code>malloc(sizeof(Conta))</code> na Heap, "
            "exigindo <code>free(c)</code> depois. Em Java, <code>Conta c;</code> também é um ponteiro na Stack (chamado referência, sem aritmética de ponteiros), "
            "e <code>new Conta()</code> substitui o <code>malloc</code> enquanto o Garbage Collector substitui o <code>free</code>.</p>"
        ),
        "language": "java",
        "code": """class Ponto {
    int x;
    int y;
}

public class Main {
    public static void main(String[] args) {
        Ponto p;              // Apenas referencia na Stack (ainda nao aponta para objeto)
        p = new Ponto();      // Aloca objeto Ponto na Heap e grava referencia em p
        p.x = 3;
        p.y = 4;

        Ponto q = new Ponto(); // Segundo objeto distinto na Heap
        q.x = 10;
        System.out.println("p=(" + p.x + "," + p.y + ") q=(" + q.x + "," + q.y + ")");
    }
}""",
        "logicSteps": [
            "A declaração Ponto p; reserva apenas espaço na Stack para uma referência, sem alocar nenhum objeto na Heap.",
            "new Ponto() aloca o objeto na Heap com campos zerados (x=0, y=0) e retorna sua referência para p.",
            "O operador ponto (p.x) segue automaticamente a referência da Stack até a Heap, dispensando o -> do C."
        ],
        "pitfall": (
            "Achar que <code>Conta c;</code> já cria um objeto pronto para uso, como ocorria com <code>struct Conta c;</code> na Stack em C. "
            "Em Java, todos os objetos de classe ficam exclusivamente na Heap; tentar usar <code>c.saldo</code> antes de <code>new</code> impede a compilação (ou gera <code>NullPointerException</code> se <code>c = null</code>)."
        ),
        "memoryDiagram": {
            "caption": "Separação física: referências residem no frame da Stack; instâncias residem na Heap.",
            "cells": [
                {"idx": 0, "addr": "Stack:p", "val": "0x4100", "tag": "Referência na Stack"},
                {"idx": 1, "addr": "Stack:q", "val": "0x4200", "tag": "Referência na Stack"},
                {"idx": 2, "addr": "Heap:0x4100", "val": "x=3, y=4", "tag": "Objeto 1 na Heap"},
                {"idx": 3, "addr": "Heap:0x4200", "val": "x=10, y=0", "tag": "Objeto 2 na Heap"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-4",
                "tabLabel": "Stack x Heap",
                "badge": "1D • Alocação new",
                "title": "Ciclo de alocação Stack vs. Heap com new",
                "desc": "Acompanhe a transição de variável local sem objeto para referência apontando à Heap.",
                "kind": "1d",
                "codeLines": [
                    "Ponto p = null;",
                    "p = new Ponto();",
                    "p.x = 3; p.y = 4;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p": "null"},
                        "note": "p existe na Stack, mas ainda não aponta para nenhum bloco na Heap.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "p", "val": "null", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p": "0x4100", "p.x": "0", "p.y": "0"},
                        "note": "new Ponto() aloca x e y na Heap (0x4100) e devolve o endereço para p.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "p", "val": "0x4100", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x4100", "label": "Ponto", "val": "x=0, y=0", "active": True, "ptrs": ["p"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"p": "0x4100", "p.x": "3", "p.y": "4"},
                        "note": "p.x e p.y desreferenciam p até 0x4100 e gravam 3 e 4 na Heap.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "p", "val": "0x4100", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x4100", "label": "Ponto", "val": "x=3, y=4", "active": True, "ptrs": ["p"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-2-5",
        "num": "2.5",
        "title": "Aliasing (Duas Referências para o Mesmo Objeto) e Comparação ==",
        "pdfRef": "Caelum Cap. 4 (4.7, pp. 41-44); Javanotes Cap. 5 (5.1.2, pp. 205-209)",
        "summary": "Entenda por que atribuir c2 = c1 copia apenas a referência (criando aliasing), como alterações via c2 afetam c1 e o que o operador == realmente compara.",
        "conceptHtml": (
            "<p>Quando fazemos <code>Conta c2 = c1;</code> em Java, <strong>não</strong> há clonagem do objeto na Heap! Copia-se apenas o valor da referência armazenado em <code>c1</code> "
            "para a variável <code>c2</code>. Ambas passam a apontar para o exato mesmo endereço de memória — fenômeno conhecido como <strong>aliasing</strong>. "
            "Além disso, o operador <code>==</code> aplicado a referências compara apenas se os dois endereços apontam para a <em>mesma instância</em> (identidade), e não se seus atributos possuem conteúdo igual.</p>"
            "<p><strong>Analogia:</strong> Duas chaves diferentes que abrem o mesmo cofre (ou dois atalhos na área de trabalho apontando para o mesmo arquivo). "
            "Quem entrar com a segunda chave e retirar dinheiro altera o saldo que o dono da primeira chave verá depois.</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, fazer <code>Conta *c2 = c1;</code> após <code>malloc</code> criava dois ponteiros para o mesmo bloco (com risco de double-<code>free</code>!). "
            "Em Java, <code>Conta c2 = c1;</code> tem exatamente essa semântica de cópia de endereço para um objeto criado com <code>new</code>, porém sem perigo de double-<code>free</code> porque o Garbage Collector (GC) só coleta quando nenhuma referência restar.</p>"
        ),
        "language": "java",
        "code": """class Conta {
    double saldo;
}

public class Main {
    public static void main(String[] args) {
        Conta c1 = new Conta();
        c1.saldo = 100.0;

        Conta c2 = c1; // Aliasing: c2 aponta para o MESMO objeto de c1
        c2.saldo += 50.0;

        Conta c3 = new Conta();
        c3.saldo = 150.0;

        System.out.println("c1.saldo = " + c1.saldo); // 150.0
        System.out.println("c1 == c2 ? " + (c1 == c2)); // true (mesmo objeto)
        System.out.println("c1 == c3 ? " + (c1 == c3)); // false (objetos distintos!)
    }
}""",
        "logicSteps": [
            "Conta c2 = c1 copia apenas a referência (endereço na Heap) de c1 para c2, sem invocar new.",
            "Qualquer modificação feita através de c2 (c2.saldo += 50) altera o único objeto compartilhado, sendo visível em c1.saldo.",
            "c1 == c2 resulta em true (mesmo endereço), enquanto c1 == c3 resulta em false mesmo com saldos idênticos (150.0), pois estão em endereços distintos."
        ],
        "pitfall": (
            "Usar <code>c1 == c3</code> esperando comparar o conteúdo dos atributos ou achar que <code>Conta c2 = c1;</code> cria uma cópia independente. "
            "<code>==</code> compara <strong>identidade de referência</strong>; para igualdade de conteúdo é necessário usar/sobrescrever <code>equals()</code>."
        ),
        "memoryDiagram": {
            "caption": "Aliasing: c1 e c2 apontam para 0x5000 (c1 == c2 é true); c3 aponta para outro objeto 0x5100 (c1 == c3 é false).",
            "cells": [
                {"idx": 0, "addr": "Stack:c1", "val": "0x5000", "tag": "Ref c1"},
                {"idx": 1, "addr": "Stack:c2", "val": "0x5000", "tag": "Ref c2 (alias)"},
                {"idx": 2, "addr": "Stack:c3", "val": "0x5100", "tag": "Ref c3"},
                {"idx": 3, "addr": "Heap:0x5000", "val": "saldo = 150.0", "tag": "Objeto compartilhado"},
                {"idx": 4, "addr": "Heap:0x5100", "val": "saldo = 150.0", "tag": "Outro objeto na Heap"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-5",
                "tabLabel": "Aliasing & ==",
                "badge": "1D • Identidade",
                "title": "Aliasing entre c1 e c2 vs. nova instância c3",
                "desc": "Observe como c2 = c1 compartilha 0x5000 enquanto new cria 0x5100.",
                "kind": "1d",
                "codeLines": [
                    "Conta c1 = new Conta(); c1.saldo = 100;",
                    "Conta c2 = c1; c2.saldo += 50;",
                    "Conta c3 = new Conta(); c3.saldo = 150;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"c1": "0x5000", "c1.saldo": "100.0"},
                        "note": "c1 aponta para 0x5000 com saldo 100.0.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "c1", "val": "0x5000", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x5000", "label": "Conta", "val": "saldo=100.0", "active": True, "ptrs": ["c1"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"c1": "0x5000", "c2": "0x5000", "c1.saldo": "150.0", "c1==c2": "true"},
                        "note": "c2 copia o endereço 0x5000 e soma 50; c1.saldo passa a ser 150.0.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "c1", "val": "0x5000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "c2", "val": "0x5000", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x5000", "label": "Conta", "val": "saldo=150.0", "active": True, "ptrs": ["c1", "c2"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"c1": "0x5000", "c3": "0x5100", "c1==c3": "false"},
                        "note": "new Conta() aloca 0x5100. Embora saldo=150.0, c1 == c3 é false.",
                        "cells": [
                            {"idx": 0, "addr": "0x5000", "label": "Conta A", "val": "saldo=150.0", "active": False, "ptrs": ["c1", "c2"]},
                            {"idx": 1, "addr": "0x5100", "label": "Conta B", "val": "saldo=150.0", "active": True, "ptrs": ["c3"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-2-6",
        "num": "2.6",
        "title": "A Referência this (Desambiguação e Encadeamento)",
        "pdfRef": "Deitel Cap. 8 (8.4, pp. 287-288); Javanotes Cap. 5 (5.6.1, p. 247)",
        "summary": "Aprenda o papel da referência implícita this dentro de métodos de instância para desambiguar atributos sombreados por parâmetros e encadear chamadas (return this).",
        "conceptHtml": (
            "<p>Todo método não estático recebe implicitamente uma referência oculta chamada <strong><code>this</code></strong>, que aponta para o próprio objeto receptor da chamada. "
            "Seu uso mais frequente é a <strong>desambiguação</strong> quando um parâmetro ou variável local possui o mesmo nome de um atributo da classe (shadowing): "
            "<code>this.nome</code> refere-se ao atributo na Heap, enquanto <code>nome</code> refere-se ao parâmetro na Stack. Além disso, retornar <code>this</code> permite <strong>encadeamento fluente</strong> de métodos.</p>"
            "<p><strong>Analogia:</strong> Dentro de uma reunião com vários funcionários chamados 'Carlos', dizer 'eu' (<code>this</code>) elimina qualquer dúvida sobre quem está falando de si mesmo.</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, quando você alocava com <code>malloc</code> e chamava <code>conta_depositar(Conta *self, double valor)</code> "
            "(antes do <code>free</code>), o ponteiro do receptor era o primeiro parâmetro explícito. Em Java, após instanciar com <code>new</code> (gerenciado pelo GC), a JVM passa esse ponteiro automaticamente nos bastidores com o nome reservado <code>this</code>.</p>"
        ),
        "language": "java",
        "code": """class Pedido {
    String cliente;
    double total;

    Pedido definirCliente(String cliente) {
        this.cliente = cliente; // this.cliente (Heap) = cliente (parametro Stack)
        return this;            // Permite encadeamento de chamadas
    }

    Pedido adicionarItem(double valor) {
        if (valor > 0) {
            this.total += valor;
        }
        return this;
    }
}

public class Main {
    public static void main(String[] args) {
        Pedido p = new Pedido()
            .definirCliente("Marina")
            .adicionarItem(45.0)
            .adicionarItem(30.0);
        System.out.println(p.cliente + " -> R$ " + p.total);
    }
}""",
        "logicSteps": [
            "No método definirCliente(String cliente), o parâmetro local sombreia o atributo cliente da instância.",
            "Escrever this.cliente = cliente acessa explicitamente o campo do objeto na Heap e atribui o valor recebido na Stack.",
            "Retornar this devolve a própria referência do objeto, permitindo encadear .adicionarItem(...) na mesma expressão."
        ],
        "pitfall": (
            "Escrever <code>cliente = cliente;</code> esquecendo o <code>this.</code>: o Java atribui o parâmetro a ele mesmo, "
            "sem erro de compilação, deixando o atributo da Heap com <code>null</code> (ou <code>0</code>)!"
        ),
        "memoryDiagram": {
            "caption": "Durante p.definirCliente(\"Marina\"), o parâmetro oculto this guarda o mesmo endereço de p (0x6000).",
            "cells": [
                {"idx": 0, "addr": "Stack:p", "val": "0x6000", "tag": "Referência em main"},
                {"idx": 1, "addr": "Frame:this", "val": "0x6000", "tag": "Referência implícita do método"},
                {"idx": 2, "addr": "Frame:cliente", "val": "\"Marina\"", "tag": "Parâmetro local (sombreia)"},
                {"idx": 3, "addr": "Heap:0x6000", "val": "cliente=\"Marina\" | total=75.0", "tag": "Objeto Pedido"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-6",
                "tabLabel": "Uso de this",
                "badge": "1D • Desambiguação",
                "title": "this apontando para o receptor durante chamadas encadeadas",
                "desc": "Veja como this resolve o sombreamento e retorna o endereço do próprio objeto.",
                "kind": "1d",
                "codeLines": [
                    "Pedido p = new Pedido();",
                    "p.definirCliente(\"Marina\");",
                    "p.adicionarItem(45.0).adicionarItem(30.0);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p": "0x6000", "p.cliente": "null", "p.total": "0.0"},
                        "note": "Objeto Pedido criado em 0x6000 com valores padrão.",
                        "cells": [
                            {"idx": 0, "addr": "0x6000", "label": "Pedido", "val": "null | 0.0", "active": True, "ptrs": ["p"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"this": "0x6000", "param cliente": "\"Marina\"", "this.cliente": "\"Marina\""},
                        "note": "this recebe 0x6000; this.cliente atualiza o campo na Heap sem colisão com o parâmetro.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "this", "val": "0x6000", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x6000", "label": "Pedido", "val": "Marina | 0.0", "active": True, "ptrs": ["p", "this"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"this": "0x6000", "this.total": "75.0"},
                        "note": "O primeiro adicionarItem soma 45.0 e retorna this (0x6000); o segundo soma 30.0.",
                        "cells": [
                            {"idx": 0, "addr": "0x6000", "label": "Pedido", "val": "Marina | 75.0", "active": True, "ptrs": ["p"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-2-7",
        "num": "2.7",
        "title": "Construtores: Padrão, Parametrizados e Encadeamento this(...)",
        "pdfRef": "Caelum Cap. 6 (6.4-6.5, pp. 75-78); Deitel Cap. 3 (3.4, pp. 99-100) & Cap. 8 (8.5-8.6, pp. 289-294)",
        "summary": "Entenda como construtores garantem objetos nascendo em estado válido, a regra do construtor padrão implícito e como evitar duplicação com this(...).",
        "conceptHtml": (
            "<p>Um <strong>construtor</strong> é um bloco especial executado automaticamente pelo operador <code>new</code> no momento da criação do objeto. "
            "Ele tem exatamente o <strong>mesmo nome da classe</strong> e <strong>não possui tipo de retorno</strong> (nem mesmo <code>void</code>). "
            "Se nenhum construtor for escrito, o compilador gera um <em>construtor padrão</em> sem parâmetros; porém, assim que você declara qualquer construtor parametrizado, "
            "o construtor padrão automático deixa de existir. Múltiplos construtores podem delegar a inicialização principal usando <code>this(...)</code> como primeira instrução.</p>"
            "<p><strong>Analogia:</strong> É a linha de montagem obrigatória da fábrica: nenhum carro sai do pátio sem número de chassi e motor instalados — não depende do cliente lembrar de chamar <code>instalarMotor()</code> depois.</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, após <code>malloc</code> era obrigatório chamar manualmente uma função <code>criar_conta(...)</code> para não deixar a struct inválida até o <code>free</code>. "
            "Em Java, <code>new Conta(...)</code> funde a alocação na Heap e a execução do construtor em uma única etapa atômica, ficando a coleta posterior a cargo do Garbage Collector (GC).</p>"
        ),
        "language": "java",
        "code": """class Conta {
    int numero;
    String titular;
    double saldo;

    Conta(int numero, String titular) {
        this(numero, titular, 0.0); // Delega ao construtor completo (1a linha!)
    }

    Conta(int numero, String titular, double saldoInicial) {
        this.numero = numero;
        this.titular = titular;
        this.saldo = (saldoInicial >= 0.0) ? saldoInicial : 0.0;
    }
}

public class Main {
    public static void main(String[] args) {
        Conta c1 = new Conta(10, "Lucas");
        Conta c2 = new Conta(20, "Eva", 350.0);
        System.out.println(c1.titular + ": " + c1.saldo);
        System.out.println(c2.titular + ": " + c2.saldo);
    }
}""",
        "logicSteps": [
            "O construtor tem o nome exato da classe e nenhum tipo de retorno; colocá-lo com void o transformaria em um método comum.",
            "Como definimos construtores com 2 e 3 parâmetros, new Conta() (sem argumentos) não compila a menos que seja explicitamente declarado.",
            "this(numero, titular, 0.0) deve ser obrigatoriamente a primeira instrução do construtor delegante, reutilizando a validação de saldoInicial."
        ],
        "pitfall": (
            "Colocar <code>void</code> na assinatura do construtor (<code>void Conta(...)</code>) ou tentar chamar <code>new Conta()</code> após criar um construtor parametrizado sem redeclarar o padrão. "
            "Também é erro de compilação colocar qualquer comando antes de <code>this(...)</code>."
        ),
        "memoryDiagram": {
            "caption": "new Conta(10, \"Lucas\") aciona o construtor de 2 parâmetros, que delega via this(...) ao de 3 parâmetros.",
            "cells": [
                {"idx": 0, "addr": "Stack:c1", "val": "0x7000", "tag": "Referência c1"},
                {"idx": 1, "addr": "Heap:0x7000", "val": "10 | Lucas | 0.0", "tag": "Inicializado pelo construtor"},
                {"idx": 2, "addr": "Stack:c2", "val": "0x7100", "tag": "Referência c2"},
                {"idx": 3, "addr": "Heap:0x7100", "val": "20 | Eva | 350.0", "tag": "Inicializado pelo construtor"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-7",
                "tabLabel": "Encadeamento this()",
                "badge": "1D • Construtores",
                "title": "Execução de new Conta(10, \"Lucas\") com this(...)",
                "desc": "Acompanhe a alocação, a delegação para o construtor completo e a gravação na Heap.",
                "kind": "1d",
                "codeLines": [
                    "Conta c1 = new Conta(10, \"Lucas\");",
                    "this(numero, titular, 0.0);",
                    "this.numero = numero; this.saldo = 0.0;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"Heap": "0x7000 alocado", "numero": "0", "saldo": "0.0"},
                        "note": "new reserva o objeto em 0x7000 e entra no construtor de 2 parâmetros.",
                        "cells": [
                            {"idx": 0, "addr": "0x7000", "label": "Conta", "val": "0 | null | 0.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"numero": "10", "titular": "\"Lucas\"", "saldoInicial": "0.0"},
                        "note": "this(10, \"Lucas\", 0.0) chama o construtor de 3 parâmetros como 1ª instrução.",
                        "cells": [
                            {"idx": 0, "addr": "0x7000", "label": "Conta", "val": "0 | null | 0.0", "active": True, "ptrs": ["this"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"c1": "0x7000", "c1.numero": "10", "c1.titular": "\"Lucas\"", "c1.saldo": "0.0"},
                        "note": "Atributos validados e gravados em 0x7000; referência retornada para c1.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "c1", "val": "0x7000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x7000", "label": "Conta", "val": "10 | Lucas | 0.0", "active": True, "ptrs": ["c1"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-2-8",
        "num": "2.8",
        "title": "Membros static: Atributos Compartilhados e Métodos Utilitários",
        "pdfRef": "Caelum Cap. 6 (6.6, pp. 79-80); Deitel Cap. 6 (6.3, p. 195) & Cap. 8 (8.11, pp. 300-302)",
        "summary": "Compreenda a diferença entre estado da instância e estado da classe (static): uma única cópia compartilhada por todas as instâncias e métodos que não dependem de this.",
        "conceptHtml": (
            "<p>Atributos marcados com <strong><code>static</code></strong> pertencem à <strong>classe</strong>, e não a cada objeto individual. "
            "Existe apenas uma única cópia dessa variável na memória da JVM (área de metadados/classe), compartilhada por todas as instâncias — ideal para contadores globais de objetos ou taxas comuns. "
            "Da mesma forma, um <strong>método <code>static</code></strong> (como <code>Math.sqrt</code> ou <code>Conta.getTotalContas()</code>) pode ser chamado diretamente pelo nome da classe, "
            "sem precisar de <code>new</code>, mas por isso <strong>não possui referência <code>this</code></strong>.</p>"
            "<p><strong>Analogia:</strong> Cada conta bancária tem seu próprio número e saldo (atributos de instância), mas todas as contas exibem o mesmo placar na parede da agência indicando "
            "'Total de contas abertas hoje: 42' (atributo <code>static</code>).</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, variáveis globais ou <code>static</code> fora de funções existiam em endereço fixo durante todo o programa, independentes de <code>malloc</code> e <code>free</code>. "
            "Em Java, não existem variáveis globais soltas fora de classes: o papel de variável compartilhada e função utilitária é cumprido pelos membros <code>static</code> dentro de uma classe (sem depender de <code>new</code> nem serem recolhidos pelo GC enquanto a classe estiver carregada).</p>"
        ),
        "language": "java",
        "code": """class Conta {
    static int totalContas = 0; // Unico na classe, compartilhado
    int numero;

    Conta() {
        totalContas++;
        this.numero = totalContas;
    }

    static int getTotalContas() {
        // Nao pode acessar this.numero diretamente aqui!
        return totalContas;
    }
}

public class Main {
    public static void main(String[] args) {
        System.out.println("Inicio: " + Conta.getTotalContas()); // 0
        Conta a = new Conta();
        Conta b = new Conta();
        System.out.println("a=" + a.numero + " b=" + b.numero); // a=1 b=2
        System.out.println("Total: " + Conta.getTotalContas()); // 2
    }
}""",
        "logicSteps": [
            "Conta.totalContas existe antes mesmo da criação de qualquer objeto e pode ser lido via Conta.getTotalContas().",
            "Cada new Conta() incrementa o mesmo contador compartilhado e atribui o valor sequencial ao atributo de instância numero.",
            "Um método static não recebe this, portanto só pode acessar diretamente outros membros static da classe."
        ],
        "pitfall": (
            "Tentar acessar um atributo ou método de instância diretamente dentro de um método <code>static</code> (como em <code>main</code>): "
            "o erro <code>non-static variable cannot be referenced from a static context</code> ocorre porque não há objeto <code>this</code> associado."
        ),
        "memoryDiagram": {
            "caption": "totalContas reside único na área da classe Conta; cada instância na Heap guarda apenas seu numero próprio.",
            "cells": [
                {"idx": 0, "addr": "Classe:Conta", "val": "totalContas = 2", "tag": "Membro static único"},
                {"idx": 1, "addr": "Heap:0x8000", "val": "numero = 1", "tag": "Instância a"},
                {"idx": 2, "addr": "Heap:0x8100", "val": "numero = 2", "tag": "Instância b"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-8",
                "tabLabel": "Contador static",
                "badge": "1D • Classe vs Instância",
                "title": "Compartilhamento de Conta.totalContas entre objetos",
                "desc": "Veja totalContas sendo atualizado em um único local compartilhado a cada new.",
                "kind": "1d",
                "codeLines": [
                    "int n0 = Conta.getTotalContas();",
                    "Conta a = new Conta();",
                    "Conta b = new Conta();"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"Conta.totalContas": "0", "n0": "0"},
                        "note": "Sem nenhuma instância na Heap, Conta.totalContas já existe e vale 0.",
                        "cells": [
                            {"idx": 0, "addr": "Classe", "label": "totalContas", "val": "0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"Conta.totalContas": "1", "a.numero": "1"},
                        "note": "1º new incrementa totalContas para 1 e grava a.numero = 1.",
                        "cells": [
                            {"idx": 0, "addr": "Classe", "label": "totalContas", "val": "1", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x8000", "label": "a.numero", "val": "1", "active": True, "ptrs": ["a"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Conta.totalContas": "2", "a.numero": "1", "b.numero": "2"},
                        "note": "2º new incrementa o mesmo totalContas para 2 e grava b.numero = 2.",
                        "cells": [
                            {"idx": 0, "addr": "Classe", "label": "totalContas", "val": "2", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x8000", "label": "a.numero", "val": "1", "active": False, "ptrs": ["a"]},
                            {"idx": 2, "addr": "0x8100", "label": "b.numero", "val": "2", "active": True, "ptrs": ["b"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-2-9",
        "num": "2.9",
        "title": "Constantes final e Classes Imutáveis (Introdução)",
        "pdfRef": "Deitel Cap. 8 (8.13, p. 304); Javanotes Cap. 4 (4.7.2, p. 191)",
        "summary": "Entenda como o modificador final trava o valor de variáveis/atributos (em primitivos e referências) e como isso fundamenta objetos imutáveis seguros.",
        "conceptHtml": (
            "<p>Em Java, a palavra-chave <strong><code>final</code></strong> indica atribuição única: uma variável ou atributo <code>final</code> não pode ser reatribuído após receber seu valor inicial "
            "(na declaração ou, no caso de atributos de instância, até o fim de todo construtor). "
            "Quando combinado com <code>static final</code> em letras maiúsculas, cria constantes da classe (ex.: <code>TAXA_JUROS</code>). "
            "Se uma classe possui apenas atributos <code>final</code> (e tipos imutáveis como primitivos ou <code>String</code>) sem métodos modificadores, ela forma um <strong>objeto imutável</strong>.</p>"
            "<p><strong>Analogia:</strong> Gravar um CPF em um cartão plastificado (<code>final</code>): depois de emitido no construtor, o número nunca mais muda. "
            "Atenção: se o campo <code>final</code> guardar a chave de um armário (referência a um objeto mutável ou array), você não pode trocar a chave por outra, mas ainda pode mudar o que está dentro do armário!</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, você usava <code>#define</code> ou <code>const</code> em C (inclusive com ponteiros <code>Conta * const p</code> após <code>malloc</code> e antes do <code>free</code>). "
            "Em Java, <code>final Conta c = new Conta();</code> equivale a <code>Conta * const c</code> (gerenciado pelo GC): a referência <code>c</code> não pode apontar para outro objeto, embora atributos não finais dentro do objeto ainda possam mudar.</p>"
        ),
        "language": "java",
        "code": """class PontoImutavel {
    static final double ORIGEM = 0.0; // Constante de classe
    final int x; // blank final: inicializado obrigatoriamente no construtor
    final int y;

    PontoImutavel(int x, int y) {
        this.x = x;
        this.y = y;
    }

    PontoImutavel deslocar(int dx, int dy) {
        return new PontoImutavel(this.x + dx, this.y + dy); // Retorna novo objeto
    }
}

public class Main {
    public static void main(String[] args) {
        final PontoImutavel p1 = new PontoImutavel(2, 5);
        // p1.x = 10; // ERRO: campo final nao pode ser alterado
        PontoImutavel p2 = p1.deslocar(3, 1);
        System.out.println("p1=(" + p1.x + "," + p1.y + ") p2=(" + p2.x + "," + p2.y + ")");
    }
}""",
        "logicSteps": [
            "Atributos final não inicializados na declaração (blank final) devem receber valor exatamente uma vez dentro de cada construtor.",
            "Para 'alterar' um objeto imutável, o método deslocar preserva p1 intacto e devolve uma nova instância p2 via new.",
            "Na variável final p1, não é permitido fazer p1 = p2 (reatribuição da referência), garantindo vínculo fixo ao endereço original."
        ],
        "pitfall": (
            "Achar que <code>final Conta c = new Conta();</code> torna o objeto inteiro imutável: <code>final</code> trava apenas a <em>variável de referência</em> <code>c</code> "
            "(não pode fazer <code>c = outra;</code>), mas <code>c.saldo = 999;</code> continua compilando se <code>saldo</code> não for <code>final</code>/encapsulado."
        ),
        "memoryDiagram": {
            "caption": "p1 é imutável na Heap (0x9000); deslocar cria novo PontoImutavel em 0x9100 sem alterar p1.",
            "cells": [
                {"idx": 0, "addr": "Stack:p1 (final)", "val": "0x9000 (travada)", "tag": "Referência final"},
                {"idx": 1, "addr": "Heap:0x9000", "val": "final x=2, final y=5", "tag": "Objeto imutável"},
                {"idx": 2, "addr": "Stack:p2", "val": "0x9100", "tag": "Nova referência"},
                {"idx": 3, "addr": "Heap:0x9100", "val": "final x=5, final y=6", "tag": "Novo objeto gerado"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-9",
                "tabLabel": "Imutabilidade",
                "badge": "1D • final",
                "title": "Operação sobre objeto imutável preservando o original",
                "desc": "Veja p1 permanecer intacto enquanto deslocar gera uma nova instância.",
                "kind": "1d",
                "codeLines": [
                    "final PontoImutavel p1 = new PontoImutavel(2, 5);",
                    "PontoImutavel p2 = p1.deslocar(3, 1);",
                    "System.out.println(p1.x + \" \" + p2.x);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p1": "0x9000", "p1.x": "2", "p1.y": "5"},
                        "note": "Construtor grava x=2 e y=5 como finais em 0x9000.",
                        "cells": [
                            {"idx": 0, "addr": "0x9000", "label": "p1 (final)", "val": "x=2, y=5", "active": True, "ptrs": ["p1"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p1": "0x9000", "p2": "0x9100", "p2.x": "5", "p2.y": "6"},
                        "note": "deslocar aloca novo objeto em 0x9100 com (5, 6); p1 não é modificado.",
                        "cells": [
                            {"idx": 0, "addr": "0x9000", "label": "p1 (final)", "val": "x=2, y=5", "active": False, "ptrs": ["p1"]},
                            {"idx": 1, "addr": "0x9100", "label": "p2", "val": "x=5, y=6", "active": True, "ptrs": ["p2"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"stdout": "2 5"},
                        "note": "p1 continua (2,5) e p2 vale (5,6), seguro para compartilhamento.",
                        "cells": [
                            {"idx": 0, "addr": "0x9000", "label": "p1 (final)", "val": "x=2, y=5", "active": False, "ptrs": ["p1"]},
                            {"idx": 1, "addr": "0x9100", "label": "p2", "val": "x=5, y=6", "active": False, "ptrs": ["p2"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-2-10",
        "num": "2.10",
        "title": "Passagem de Parâmetros em Java (Valor da Primitiva vs. Valor da Referência)",
        "pdfRef": "Deitel Cap. 7 (7.9, p. 244); Javanotes Cap. 4 (4.3.2, p. 161)",
        "summary": "Desmistifique a passagem de parâmetros em Java: tudo é passado por valor, mas quando o argumento é um objeto, o valor copiado é a referência ao objeto na Heap.",
        "conceptHtml": (
            "<p>Em Java, <strong>toda passagem de parâmetro é feita estritamente por valor</strong> (cópia). Para tipos primitivos (<code>int</code>, <code>double</code>), "
            "copia-se o valor numérico: alterar o parâmetro dentro do método não afeta a variável do chamador. "
            "Para objetos, copia-se o <strong>valor da referência</strong> (o endereço): por isso o método consegue modificar os <em>atributos internos</em> do objeto na Heap, "
            "mas se o método reatribuir o parâmetro local (<code>c = new Conta();</code>), a variável do chamador continua apontando para o objeto original!</p>"
            "<p><strong>Analogia:</strong> Você entrega uma cópia da chave da sua casa a um pintor. Ele consegue pintar a parede da sala (alterar o objeto), "
            "mas se ele jogar a chave dele fora e pegar a chave de outra casa, a sua chave original continua abrindo a sua casa.</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, para fazer <code>swap(int *a, int *b)</code> ou trocar para onde um ponteiro de <code>malloc</code> aponta (antes do <code>free</code>), "
            "você usava <code>&amp;x</code> e ponteiro duplo (<code>Conta **</code>). Java não possui ponteiro para variável da Stack nem operador <code>&amp;</code>: um método nunca consegue reatribuir a variável do chamador, e objetos temporários criados com <code>new</code> dentro do método ficam elegíveis ao GC no retorno.</p>"
        ),
        "language": "java",
        "code": """class Caixa {
    int valor;
}

public class Main {
    static void alterarPrimitivo(int x) {
        x = 99; // Altera apenas a copia no frame do metodo
    }

    static void alterarObjeto(Caixa c) {
        c.valor = 50;      // Modifica o objeto compartilhado na Heap
        c = new Caixa();   // Reatribui apenas o parametro local c
        c.valor = 999;     // Nao afeta a referencia original em main!
    }

    public static void main(String[] args) {
        int n = 10;
        alterarPrimitivo(n);

        Caixa cx = new Caixa();
        cx.valor = 10;
        alterarObjeto(cx);

        System.out.println("n=" + n + " cx.valor=" + cx.valor); // n=10 cx.valor=50
    }
}""",
        "logicSteps": [
            "alterarPrimitivo(n) copia 10 para o parâmetro x; atribuir x = 99 não altera n em main.",
            "alterarObjeto(cx) copia a referência (ex.: 0xA000) para o parâmetro c; assim c.valor = 50 muda o objeto original na Heap.",
            "Na linha seguinte, c = new Caixa() redireciona apenas o parâmetro local c para outro endereço, preservando cx apontando para 0xA000."
        ],
        "pitfall": (
            "Acreditar que Java tem 'passagem por referência' para objetos e tentar escrever um método <code>swap(Conta a, Conta b)</code> esperando trocar as referências no chamador: "
            "a troca ocorre apenas nas cópias locais <code>a</code> e <code>b</code> do método."
        ),
        "memoryDiagram": {
            "caption": "cx continua apontando para 0xA000 (valor=50); o parâmetro c foi redirecionado para 0xB000 (valor=999) e sumirá ao fim do método.",
            "cells": [
                {"idx": 0, "addr": "Stack(main):n", "val": "10", "tag": "Primitivo intacto"},
                {"idx": 1, "addr": "Stack(main):cx", "val": "0xA000", "tag": "Referência intacta"},
                {"idx": 2, "addr": "Stack(metodo):c", "val": "0xB000", "tag": "Parâmetro reatribuído"},
                {"idx": 3, "addr": "Heap:0xA000", "val": "valor = 50", "tag": "Objeto original alterado"},
                {"idx": 4, "addr": "Heap:0xB000", "val": "valor = 999", "tag": "Novo objeto temporário"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-10",
                "tabLabel": "Valor da Ref",
                "badge": "1D • Parâmetros",
                "title": "Mutação na Heap vs. reatribuição do parâmetro local",
                "desc": "Veja por que cx.valor vira 50 e não 999 após alterarObjeto(cx).",
                "kind": "1d",
                "codeLines": [
                    "Caixa cx = new Caixa(); cx.valor = 10;",
                    "c.valor = 50; // dentro de alterarObjeto(cx)",
                    "c = new Caixa(); c.valor = 999;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"cx": "0xA000", "cx.valor": "10"},
                        "note": "cx aponta para 0xA000; ao chamar alterarObjeto(cx), c recebe cópia de 0xA000.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "cx", "val": "0xA000", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "c (param)", "val": "0xA000", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0xA000", "label": "Caixa A", "val": "valor=10", "active": False, "ptrs": ["cx", "c"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"cx": "0xA000", "c": "0xA000", "0xA000.valor": "50"},
                        "note": "c.valor = 50 altera o objeto em 0xA000, afetando também o que cx enxerga.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "cx", "val": "0xA000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "c (param)", "val": "0xA000", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0xA000", "label": "Caixa A", "val": "valor=50", "active": True, "ptrs": ["cx", "c"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"cx": "0xA000", "cx.valor": "50", "c": "0xB000", "c.valor": "999"},
                        "note": "c = new Caixa() muda apenas a variável c para 0xB000; cx segue em 0xA000 com valor 50.",
                        "cells": [
                            {"idx": 0, "addr": "0xA000", "label": "Caixa A", "val": "valor=50", "active": False, "ptrs": ["cx"]},
                            {"idx": 1, "addr": "0xB000", "label": "Caixa B", "val": "valor=999", "active": True, "ptrs": ["c"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-2-11",
        "num": "2.11",
        "title": "Pacotes (package), Diretórios e import",
        "pdfRef": "Caelum Cap. 12 (12.1-12.3, pp. 161-165); Deitel Cap. 8 (8.12 & 8.14, pp. 303, 305)",
        "summary": "Entenda como pacotes organizam classes em namespaces hierárquicos ligados à estrutura de pastas, resolvem conflitos de nomes e são importados com import.",
        "conceptHtml": (
            "<p>Um <strong>pacote (<code>package</code>)</strong> é um agrupamento lógico de classes relacionadas que corresponde diretamente a uma estrutura de diretórios no disco "
            "(por exemplo, <code>br.edu.ifam.banco</code> deve estar na pasta <code>br/edu/ifam/banco/</code>). "
            "Pacotes evitam colisões de nomes entre classes homônimas (como <code>java.util.Date</code> vs. <code>java.sql.Date</code>) e funcionam como fronteira de visibilidade padrão (package-private). "
            "A instrução <code>import</code> apenas cria um atalho de compilação para você não precisar digitar o nome totalmente qualificado toda vez.</p>"
            "<p><strong>Analogia:</strong> Pacotes são pastas e subpastas organizadas por domínio em um arquivo de escritório; dois documentos chamados <code>Contrato.pdf</code> "
            "podem coexistir sem conflito desde que estejam em pastas distintas (<code>vendas/</code> e <code>compras/</code>).</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, para modularizar código que usava <code>malloc</code> e <code>free</code> em vários arquivos, você criava cabeçalhos <code>.h</code> e usava <code>#include</code> "
            "(que copia texto antes da compilação). Em Java, não há <code>#include</code> nem arquivos <code>.h</code>: <code>package</code> e <code>import</code> resolvem classes instanciadas com <code>new</code> (e coletadas pelo GC) diretamente no bytecode, e <code>java.lang.*</code> é importado automaticamente.</p>"
        ),
        "language": "java",
        "code": """// Arquivo: br/edu/ifam/banco/Conta.java
// package br.edu.ifam.banco;
// public class Conta { ... }

// Arquivo: br/edu/ifam/app/Main.java
// package br.edu.ifam.app;
import java.util.Scanner;
// import br.edu.ifam.banco.Conta;

public class Main {
    public static void main(String[] args) {
        // Nome qualificado evita conflito entre java.util.Date e java.sql.Date
        java.util.Scanner sc = new Scanner("101");
        int num = sc.nextInt();
        System.out.println("Lido do pacote java.util: " + num);
        sc.close();
    }
}""",
        "logicSteps": [
            "A declaração package (quando usada) deve ser obrigatoriamente a primeira instrução não comentada do arquivo .java.",
            "As instruções import vêm logo após package e apenas encurtam nomes qualificados em tempo de compilação (sem copiar código nem aumentar o .class).",
            "Classes do pacote java.lang (como String, System, Math, Integer) ficam disponíveis sem import explícito."
        ],
        "pitfall": (
            "Achar que <code>import br.edu.ifam.*;</code> importa subpacotes recursivamente (não importa: <code>*</code> traz apenas as classes diretas daquele pacote) "
            "ou imaginar que <code>import</code> funciona como <code>#include</code> copiando código."
        ),
        "memoryDiagram": {
            "caption": "Mapeamento lógico entre namespace de pacotes e pastas no disco / classpath da JVM.",
            "cells": [
                {"idx": 0, "addr": "Raiz/classpath", "val": "br/edu/ifam/", "tag": "Diretório base"},
                {"idx": 1, "addr": "banco/", "val": "Conta.class", "tag": "br.edu.ifam.banco.Conta"},
                {"idx": 2, "addr": "app/", "val": "Main.class", "tag": "br.edu.ifam.app.Main"},
                {"idx": 3, "addr": "JDK/java.lang", "val": "String, System, Math", "tag": "Import implícito"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-11",
                "tabLabel": "Resolução package",
                "badge": "1D • Namespaces",
                "title": "Ordem de resolução de nomes com package e import",
                "desc": "Veja como o compilador resolve nomes curtos para nomes totalmente qualificados.",
                "kind": "1d",
                "codeLines": [
                    "package br.edu.ifam.app;",
                    "import java.util.Scanner;",
                    "Scanner sc = new Scanner(System.in);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"namespace": "br.edu.ifam.app", "pasta": "br/edu/ifam/app/"},
                        "note": "Define que a classe atual pertence ao pacote br.edu.ifam.app.",
                        "cells": [
                            {"idx": 0, "addr": "Disco", "label": "package", "val": "br/edu/ifam/app/", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"atalho": "Scanner -> java.util.Scanner"},
                        "note": "import registra o atalho Scanner na tabela de símbolos do compilador.",
                        "cells": [
                            {"idx": 0, "addr": "Disco", "label": "package", "val": "br/edu/ifam/app/", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Tabela", "label": "import", "val": "java.util.Scanner", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Scanner": "java.util.Scanner", "System": "java.lang.System"},
                        "note": "O bytecode final grava os nomes completos java.util.Scanner e java.lang.System.",
                        "cells": [
                            {"idx": 0, "addr": "Bytecode", "label": "sc tipo", "val": "java.util.Scanner", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Bytecode", "label": "System", "val": "java.lang.System", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-2-12",
        "num": "2.12",
        "title": "Garbage Collector (Coleta de Lixo): Quando Um Objeto Fica Inacessível",
        "pdfRef": "Caelum Cap. 17 (17.3, p. 242); Deitel Cap. 8 (8.10, p. 299); Javanotes Cap. 5 (5.2.3, p. 219)",
        "summary": "Entenda como a JVM rastreia alcançabilidade a partir das raízes da Stack e coleta automaticamente objetos órfãos na Heap, eliminando vazamentos de free() esquecido.",
        "conceptHtml": (
            "<p>Em Java, o programador aloca objetos na Heap com <code>new</code>, mas nunca chama uma instrução de desalocação manual. "
            "Um subsistema da JVM chamado <strong>Garbage Collector (GC)</strong> monitora os objetos na Heap partindo das referências ativas (variáveis da Stack e campos <code>static</code>). "
            "Quando um objeto deixa de ter qualquer caminho de referência alcançável — por exemplo, a referência recebeu <code>null</code>, foi redirecionada para outro objeto ou a variável local saiu de escopo — "
            "ele se torna <strong>elegível para coleta</strong>.</p>"
            "<p><strong>Analogia:</strong> É como a equipe de limpeza automática de um restaurante: enquanto houver um cliente com a bandeja na mesa (referência ativa), ninguém recolhe o prato; "
            "quando todos saem ou trocam de bandeja, o prato sem dono é recolhido quando a equipe passar.</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, cada <code>malloc</code> exigia exatamente um <code>free</code>: esquecer causava <em>memory leak</em>, liberar cedo causava <em>dangling pointer</em>, e liberar duas vezes causava <em>double free</em>. "
            "Em Java, <code>new</code> cria o objeto e o GC substitui o <code>free</code> rastreando acessibilidade — eliminando <em>dangling pointers</em> e <em>double free</em>, mas ainda exigindo atenção para não manter referências mortas em arrays ou coleções (leak lógico).</p>"
        ),
        "language": "java",
        "code": """class Recurso {
    int id;
    Recurso(int id) { this.id = id; }
}

public class Main {
    public static void main(String[] args) {
        Recurso r1 = new Recurso(1); // Obj #1 (alcancavel por r1)
        Recurso r2 = new Recurso(2); // Obj #2 (alcancavel por r2)

        r1 = r2;   // Obj #1 perde sua unica referencia -> elegivel ao GC!
        r2 = null; // Obj #2 ainda e alcancavel por r1 (nao e coletado!)
        r1 = null; // Agora Obj #2 tambem fica inacessivel -> elegivel ao GC!

        System.out.println("Ambos objetos agora sao elegiveis para o GC.");
    }
}""",
        "logicSteps": [
            "Após r1 = r2, nenhuma variável da Stack aponta para o objeto Recurso(1): ele fica inacessível e elegível ao GC.",
            "Após r2 = null, o objeto Recurso(2) NÃO fica elegível ainda porque r1 continua apontando para ele.",
            "Somente após r1 = null (ou fim do método) o objeto Recurso(2) perde sua última referência alcançável."
        ],
        "pitfall": (
            "Achar que chamar <code>System.gc()</code> garante coleta imediata e determinística ou achar que atribuir <code>r2 = null</code> "
            "destrói o objeto imediatamente quando ainda existe outro alias (<code>r1</code>) apontando para ele."
        ),
        "memoryDiagram": {
            "caption": "Após r1 = r2 e r2 = null: Obj #1 (0xC100) está órfão para o GC; Obj #2 (0xC200) segue vivo via r1.",
            "cells": [
                {"idx": 0, "addr": "Stack:r1", "val": "0xC200", "tag": "Mantém Obj #2 vivo"},
                {"idx": 1, "addr": "Stack:r2", "val": "null", "tag": "Referência zerada"},
                {"idx": 2, "addr": "Heap:0xC100", "val": "id=1 (órfão)", "tag": "Elegível ao GC"},
                {"idx": 3, "addr": "Heap:0xC200", "val": "id=2 (vivo)", "tag": "Alcançável via r1"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-12",
                "tabLabel": "Alcançabilidade GC",
                "badge": "1D • Garbage Collector",
                "title": "Rastreamento de alcançabilidade até a coleta",
                "desc": "Identifique o exato instante em que cada objeto fica elegível para o GC.",
                "kind": "1d",
                "codeLines": [
                    "Recurso r1 = new Recurso(1); Recurso r2 = new Recurso(2);",
                    "r1 = r2;",
                    "r2 = null;",
                    "r1 = null;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"r1": "0xC100", "r2": "0xC200", "elegiveis_GC": "0"},
                        "note": "Ambos os objetos (0xC100 e 0xC200) possuem 1 referência ativa cada.",
                        "cells": [
                            {"idx": 0, "addr": "0xC100", "label": "Obj #1", "val": "id=1", "active": True, "ptrs": ["r1"]},
                            {"idx": 1, "addr": "0xC200", "label": "Obj #2", "val": "id=2", "active": True, "ptrs": ["r2"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"r1": "0xC200", "r2": "0xC200", "elegiveis_GC": "Obj #1"},
                        "note": "r1 = r2 deixa Obj #1 sem nenhuma referência: torna-se elegível ao GC.",
                        "cells": [
                            {"idx": 0, "addr": "0xC100", "label": "Obj #1", "val": "ORFAO (GC)", "state": "eof", "ptrs": []},
                            {"idx": 1, "addr": "0xC200", "label": "Obj #2", "val": "id=2", "active": True, "ptrs": ["r1", "r2"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"r1": "0xC200", "r2": "null", "elegiveis_GC": "Obj #1"},
                        "note": "r2 = null zera r2, mas Obj #2 continua vivo pois r1 ainda aponta para 0xC200.",
                        "cells": [
                            {"idx": 0, "addr": "0xC100", "label": "Obj #1", "val": "ORFAO (GC)", "state": "eof", "ptrs": []},
                            {"idx": 1, "addr": "0xC200", "label": "Obj #2", "val": "id=2", "active": True, "ptrs": ["r1"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"r1": "null", "r2": "null", "elegiveis_GC": "Obj #1, Obj #2"},
                        "note": "r1 = null remove a última referência de Obj #2; ambos estão elegíveis ao GC.",
                        "cells": [
                            {"idx": 0, "addr": "0xC100", "label": "Obj #1", "val": "ORFAO (GC)", "state": "eof", "ptrs": []},
                            {"idx": 1, "addr": "0xC200", "label": "Obj #2", "val": "ORFAO (GC)", "state": "eof", "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-2-13",
        "num": "2.13",
        "title": "A Superclasse Object: toString(), equals() e hashCode()",
        "pdfRef": "Caelum Cap. 14 (14.3 & 14.5, pp. 183-187); Javanotes Cap. 5 (5.3.2, p. 222)",
        "summary": "Descubra os métodos herdados implicitamente de java.lang.Object por toda classe Java e como sobrescrever toString() e equals() para representação legível e igualdade lógica.",
        "conceptHtml": (
            "<p>Toda classe em Java herda implicitamente de <strong><code>java.lang.Object</code></strong>, recebendo comportamentos padrão como <code>toString()</code>, <code>equals(Object)</code> e <code>hashCode()</code>. "
            "Por padrão, <code>toString()</code> imprime <code>NomeClasse@hashHexa</code> e <code>equals()</code> usa <code>==</code> (comparando apenas endereços!). "
            "Sobrescrevendo esses métodos com <code>@Override</code>, fazemos <code>System.out.println(obj)</code> imprimir um resumo legível e <code>a.equals(b)</code> comparar atributos lógicos (mantendo o contrato de que objetos iguais devem gerar o mesmo <code>hashCode()</code>).</p>"
            "<p><strong>Analogia:</strong> Por padrão, o crachá do sistema exibe apenas o código interno do registro na memória (<code>Aluno@3f99bd52</code>). "
            "Sobrescrever <code>toString()</code> é personalizar o crachá para exibir o nome e a matrícula; sobrescrever <code>equals()</code> é ensinar que duas fichas com a mesma matrícula representam o mesmo aluno.</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, após alocar duas structs com <code>malloc</code> (antes do <code>free</code>), você precisava escrever funções manuais como <code>imprimir_aluno(a)</code> e <code>iguais_aluno(a, b)</code> "
            "(já que <code>memcmp</code> falhava com bytes de padding ou ponteiros). Em Java, toda classe instanciada com <code>new</code> (e gerenciada pelo GC) já nasce com o contrato padrão <code>toString</code>/<code>equals</code>/<code>hashCode</code> pronto para ser personalizado.</p>"
        ),
        "language": "java",
        "code": """import java.util.Objects;

class Aluno {
    int matricula;
    String nome;

    Aluno(int matricula, String nome) {
        this.matricula = matricula;
        this.nome = nome;
    }

    @Override
    public String toString() {
        return "Aluno{matricula=" + matricula + ", nome='" + nome + "'}";
    }

    @Override
    public boolean equals(Object obj) {
        if (this == obj) return true;
        if (!(obj instanceof Aluno)) return false;
        Aluno outro = (Aluno) obj;
        return this.matricula == outro.matricula;
    }

    @Override
    public int hashCode() {
        return Objects.hash(matricula);
    }
}

public class Main {
    public static void main(String[] args) {
        Aluno a1 = new Aluno(2026, "Lara");
        Aluno a2 = new Aluno(2026, "Lara");
        System.out.println(a1); // chama a1.toString() automaticamente
        System.out.println("== : " + (a1 == a2));       // false
        System.out.println("equals : " + a1.equals(a2)); // true
    }
}""",
        "logicSteps": [
            "System.out.println(a1) invoca implicitamente String.valueOf(a1), que chama a1.toString().",
            "equals(Object obj) recebe Object para realmente sobrescrever Object.equals: primeiro checa identidade (this == obj) e tipo (instanceof), depois compara matricula.",
            "Sempre que sobrescrever equals, sobrescreva hashCode usando os mesmos campos para preservar a compatibilidade com HashSet e HashMap."
        ],
        "pitfall": (
            "Declarar <code>public boolean equals(Aluno outro)</code> em vez de <code>equals(Object obj)</code>: "
            "isso cria uma sobrecarga em vez de sobrescrever <code>Object.equals</code>, fazendo coleções continuarem usando <code>==</code>! "
            "O uso de <code>@Override</code> faz o compilador pegar esse erro imediatamente."
        ),
        "memoryDiagram": {
            "caption": "a1 e a2 estão em endereços distintos (== é false), mas possuem mesma matricula (equals é true e hashCode igual).",
            "cells": [
                {"idx": 0, "addr": "Heap:0xD100", "val": "mat=2026 | Lara", "tag": "a1 (hash=2057)"},
                {"idx": 1, "addr": "Heap:0xD200", "val": "mat=2026 | Lara", "tag": "a2 (hash=2057)"},
                {"idx": 2, "addr": "Comparação", "val": "a1 == a2 -> false", "tag": "Identidade física"},
                {"idx": 3, "addr": "Comparação", "val": "a1.equals(a2) -> true", "tag": "Igualdade lógica"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-13",
                "tabLabel": "Object: equals",
                "badge": "1D • Contrato Object",
                "title": "Passo a passo de a1.equals(a2) e a1.toString()",
                "desc": "Observe a diferença entre identidade de endereço (==) e igualdade lógica (equals).",
                "kind": "1d",
                "codeLines": [
                    "Aluno a1 = new Aluno(2026, \"Lara\");",
                    "Aluno a2 = new Aluno(2026, \"Lara\");",
                    "boolean eq = a1.equals(a2);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"a1": "0xD100", "a1.matricula": "2026"},
                        "note": "a1 aponta para 0xD100; toString() retorna \"Aluno{matricula=2026, nome='Lara'}\".",
                        "cells": [
                            {"idx": 0, "addr": "0xD100", "label": "a1", "val": "2026 | Lara", "active": True, "ptrs": ["a1"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"a1": "0xD100", "a2": "0xD200", "a1==a2": "false"},
                        "note": "a2 aloca um segundo objeto em 0xD200; portanto a1 == a2 é false.",
                        "cells": [
                            {"idx": 0, "addr": "0xD100", "label": "a1", "val": "2026 | Lara", "active": False, "ptrs": ["a1"]},
                            {"idx": 1, "addr": "0xD200", "label": "a2", "val": "2026 | Lara", "active": True, "ptrs": ["a2"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"this": "0xD100", "obj": "0xD200", "eq": "true"},
                        "note": "equals verifica instanceof Aluno, faz cast e compara 2026 == 2026, retornando true.",
                        "cells": [
                            {"idx": 0, "addr": "0xD100", "label": "this (a1)", "val": "mat=2026", "active": True, "ptrs": ["a1"]},
                            {"idx": 1, "addr": "0xD200", "label": "obj (a2)", "val": "mat=2026", "active": True, "ptrs": ["a2"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-2-14",
        "num": "2.14",
        "title": "Arrays de Referências a Objetos + NullPointerException",
        "pdfRef": "Caelum Cap. 5 (5.2, p. 59); Javanotes Cap. 5 (5.1.4, p. 211)",
        "summary": "Entenda a alocação em duas etapas de arrays de objetos: new Conta[3] cria apenas 3 slots null na Heap; cada posição ainda exige new Conta() antes de ser acessada.",
        "conceptHtml": (
            "<p>Em Java, um array também é um objeto na Heap. Quando você declara <code>Conta[] carteira = new Conta[3];</code>, "
            "a JVM aloca um array de <strong>3 referências</strong>, todas inicializadas automaticamente com <code>null</code> — nenhum objeto <code>Conta</code> foi criado ainda! "
            "Tentar acessar <code>carteira[0].saldo</code> ou chamar um método em uma posição ainda <code>null</code> dispara imediatamente <strong><code>NullPointerException</code></strong> em tempo de execução.</p>"
            "<p><strong>Analogia:</strong> Executar <code>new Conta[3]</code> constrói uma estante com 3 nichos vazios rotulados para pastas. "
            "Você só pode ler um saldo depois de colocar uma pasta real (<code>carteira[i] = new Conta(...)</code>) dentro do nicho.</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, isso equivale exatamente a alocar um vetor de ponteiros <code>Conta **v = calloc(3, sizeof(Conta *));</code> "
            "e depois precisar dar <code>malloc</code> em cada <code>v[i]</code> (e lembrar de dar <code>free</code> em cada <code>v[i]</code> antes de <code>free(v)</code>). "
            "Em Java, além de <code>new</code> em duas etapas (com coleta automática pelo GC), o acesso fora dos limites gera <code>ArrayIndexOutOfBoundsException</code> e desreferenciar <code>null</code> gera <code>NullPointerException</code>.</p>"
        ),
        "language": "java",
        "code": """class Conta {
    int numero;
    double saldo;
    Conta(int numero, double saldo) {
        this.numero = numero;
        this.saldo = saldo;
    }
}

public class Main {
    public static void main(String[] args) {
        Conta[] carteira = new Conta[3]; // Cria array com 3 posicoes null!
        // carteira[0].saldo = 100;      // NullPointerException!

        carteira[0] = new Conta(10, 200.0);
        carteira[1] = new Conta(20, 450.0);
        // carteira[2] permanece null propositalmente

        for (int i = 0; i < carteira.length; i++) {
            if (carteira[i] != null) {
                System.out.println("Pos " + i + ": #" + carteira[i].numero + " R$ " + carteira[i].saldo);
            }
        }
    }
}""",
        "logicSteps": [
            "new Conta[3] cria somente o objeto array na Heap com 3 posições valendo null.",
            "Cada elemento útil precisa ser instanciado individualmente com new Conta(...), alocando objetos separados na Heap.",
            "Antes de acessar atributos ou métodos de carteira[i] em arrays parcialmente preenchidos, verifique carteira[i] != null para evitar NullPointerException."
        ],
        "pitfall": (
            "Acreditar que <code>Conta[] v = new Conta[5];</code> já cria 5 contas prontas com saldo 0.0: "
            "em arrays de tipos de referência, todos os slots nascem <code>null</code> (diferente de <code>int[]</code>, que nasce com zeros)."
        ),
        "memoryDiagram": {
            "caption": "Array carteira na Heap (0xE000) armazena endereços: slots 0 e 1 apontam para Contas; slot 2 está null.",
            "cells": [
                {"idx": 0, "addr": "Stack:carteira", "val": "0xE000", "tag": "Ref para o array"},
                {"idx": 1, "addr": "Heap:0xE000[0]", "val": "0xE100", "tag": "Aponta p/ Conta 10"},
                {"idx": 2, "addr": "Heap:0xE000[1]", "val": "0xE200", "tag": "Aponta p/ Conta 20"},
                {"idx": 3, "addr": "Heap:0xE000[2]", "val": "null", "tag": "Vazio (NPE se acessado)"},
                {"idx": 4, "addr": "Heap:0xE100", "val": "10 | 200.0", "tag": "Conta 0"},
                {"idx": 5, "addr": "Heap:0xE200", "val": "20 | 450.0", "tag": "Conta 1"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-14",
                "tabLabel": "Array de Refs",
                "badge": "1D • 2 Etapas + NPE",
                "title": "Alocação de array de referências e prevenção de NPE",
                "desc": "Veja os slots começarem null e receberem endereços individuais.",
                "kind": "1d",
                "codeLines": [
                    "Conta[] carteira = new Conta[3];",
                    "carteira[0] = new Conta(10, 200.0);",
                    "carteira[1] = new Conta(20, 450.0);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"carteira.length": "3", "[0]": "null", "[1]": "null", "[2]": "null"},
                        "note": "Etapa 1: aloca o array de 3 referências, todas null.",
                        "cells": [
                            {"idx": 0, "addr": "0xE000[0]", "label": "carteira[0]", "val": "null", "state": "eof", "ptrs": []},
                            {"idx": 1, "addr": "0xE000[1]", "label": "carteira[1]", "val": "null", "state": "eof", "ptrs": []},
                            {"idx": 2, "addr": "0xE000[2]", "label": "carteira[2]", "val": "null", "state": "eof", "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"[0]": "0xE100", "[1]": "null", "[2]": "null"},
                        "note": "Etapa 2: instancia Conta(10, 200.0) em 0xE100 e guarda a ref em carteira[0].",
                        "cells": [
                            {"idx": 0, "addr": "0xE000[0]", "label": "carteira[0]", "val": "0xE100", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0xE100", "label": "Conta #10", "val": "200.0", "active": True, "ptrs": ["[0]"]},
                            {"idx": 2, "addr": "0xE000[1]", "label": "carteira[1]", "val": "null", "state": "eof", "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"[0]": "0xE100", "[1]": "0xE200", "[2]": "null"},
                        "note": "carteira[1] aponta para 0xE200; carteira[2] segue null e exige guarda != null.",
                        "cells": [
                            {"idx": 0, "addr": "0xE100", "label": "Conta #10", "val": "200.0", "active": False, "ptrs": ["[0]"]},
                            {"idx": 1, "addr": "0xE200", "label": "Conta #20", "val": "450.0", "active": True, "ptrs": ["[1]"]},
                            {"idx": 2, "addr": "0xE000[2]", "label": "carteira[2]", "val": "null", "state": "eof", "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-2-15",
        "num": "2.15",
        "title": "Classes Wrappers (Integer, Double), Autoboxing e enum com Atributos",
        "pdfRef": "Caelum Cap. 14 (14.6-14.7, pp. 188-189); Deitel Cap. 8 (8.9, pp. 297-298)",
        "summary": "Entenda como classes empacotadoras (Wrappers) representam primitivos como objetos na Heap com autoboxing/unboxing e como enum define conjuntos fechados de instâncias com atributos.",
        "conceptHtml": (
            "<p>Como tipos primitivos (<code>int</code>, <code>double</code>, <code>boolean</code>) não são objetos e não herdam de <code>Object</code>, o Java oferece as <strong>classes Wrappers</strong> "
            "(<code>Integer</code>, <code>Double</code>, <code>Boolean</code>, etc.), que encapsulam um valor primitivo de forma imutável na Heap. "
            "O compilador converte automaticamente entre primitivo e wrapper via <strong>autoboxing</strong> (<code>Integer x = 10;</code>) e <strong>unboxing</strong> (<code>int y = x;</code>). "
            "Já o <strong><code>enum</code></strong> cria uma classe especial com um conjunto fixo e seguro de instâncias constantes, podendo inclusive possuir atributos, construtor privado e métodos.</p>"
            "<p><strong>Analogia:</strong> O Wrapper é uma caixa transparente que envolve um número solto para que ele possa ser guardado em prateleiras que só aceitam objetos (como listas); "
            "o <code>enum</code> é um semáforo ou naipe de baralho: não existem valores fora das constantes pré-fabricadas.</p>"
            "<p><strong>Ponte com ATP (C vs. Java):</strong> Em ATP, <code>enum</code> em C era apenas um apelido para números inteiros (<code>0, 1, 2...</code>) sem segurança de tipo, e colocar um <code>int</code> na Heap exigia <code>malloc(sizeof(int))</code> e <code>free</code>. "
            "Em Java, <code>enum</code> é uma classe tipada com instâncias reais (com atributos e métodos), e <code>Integer</code>/<code>Double</code> alocam valores como objetos imutáveis (equivalentes a <code>new</code>) gerenciados pelo GC.</p>"
        ),
        "language": "java",
        "code": """enum TipoConta {
    CORRENTE(15.0),
    POUPANCA(0.0);

    final double taxaMensal;

    TipoConta(double taxaMensal) {
        this.taxaMensal = taxaMensal;
    }
}

public class Main {
    public static void main(String[] args) {
        Integer caixa = 200;        // Autoboxing: Integer.valueOf(200)
        int prim = caixa + 50;      // Unboxing + soma + atribuicao

        Integer a = 200, b = 200;
        System.out.println("a == b ? " + (a == b));       // false (fora do cache -128..127!)
        System.out.println("a.equals(b) ? " + a.equals(b)); // true

        TipoConta tipo = TipoConta.CORRENTE;
        System.out.println(tipo + " taxa=" + tipo.taxaMensal + " prim=" + prim);
    }
}""",
        "logicSteps": [
            "Autoboxing converte 200 em Integer.valueOf(200) na Heap; unboxing extrai o int de volta quando ocorre operação aritmética ou atribuição para int.",
            "Comparar Wrappers com == testa identidade de referência (falhando para valores fora do cache -128..127); use sempre .equals().",
            "Cada constante de TipoConta (CORRENTE, POUPANCA) é uma instância única criada no carregamento da classe, carregando seu próprio atributo taxaMensal."
        ],
        "pitfall": (
            "Comparar objetos <code>Integer</code> com <code>==</code> (funciona por acidente entre <code>-128</code> e <code>127</code> por causa do cache interno, mas falha em <code>200 == 200</code>!) "
            "ou causar <code>NullPointerException</code> ao fazer unboxing de um <code>Integer</code> que vale <code>null</code>."
        ),
        "memoryDiagram": {
            "caption": "Wrappers a e b fora do cache (-128..127) geram dois objetos Integer distintos na Heap; TipoConta guarda constantes únicas.",
            "cells": [
                {"idx": 0, "addr": "Stack:a", "val": "0xF100", "tag": "Ref Integer 200"},
                {"idx": 1, "addr": "Stack:b", "val": "0xF200", "tag": "Ref Integer 200"},
                {"idx": 2, "addr": "Heap:0xF100", "val": "Integer(200)", "tag": "Objeto imutável 1"},
                {"idx": 3, "addr": "Heap:0xF200", "val": "Integer(200)", "tag": "Objeto imutável 2"},
                {"idx": 4, "addr": "Enum:CORRENTE", "val": "taxaMensal=15.0", "tag": "Instância única enum"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-2-15",
                "tabLabel": "Boxing & Enum",
                "badge": "1D • Wrappers & Enum",
                "title": "Autoboxing fora do cache vs. equals e leitura de enum",
                "desc": "Veja por que a == b é false para 200, enquanto a.equals(b) é true.",
                "kind": "1d",
                "codeLines": [
                    "Integer a = 200; Integer b = 200;",
                    "boolean id = (a == b); boolean eq = a.equals(b);",
                    "TipoConta t = TipoConta.CORRENTE; double tx = t.taxaMensal;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"a": "0xF100 (200)", "b": "0xF200 (200)"},
                        "note": "Como 200 está fora do cache [-128, 127], autoboxing gera dois objetos Integer distintos.",
                        "cells": [
                            {"idx": 0, "addr": "0xF100", "label": "Integer a", "val": "200", "active": True, "ptrs": ["a"]},
                            {"idx": 1, "addr": "0xF200", "label": "Integer b", "val": "200", "active": True, "ptrs": ["b"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"id (a==b)": "false", "eq (equals)": "true"},
                        "note": "a == b compara 0xF100 == 0xF200 (false); a.equals(b) compara 200 == 200 (true).",
                        "cells": [
                            {"idx": 0, "addr": "0xF100", "label": "Integer a", "val": "200", "active": False, "ptrs": ["a"]},
                            {"idx": 1, "addr": "0xF200", "label": "Integer b", "val": "200", "active": False, "ptrs": ["b"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"t": "TipoConta.CORRENTE", "tx": "15.0"},
                        "note": "t referencia a instância singleton CORRENTE e lê seu atributo taxaMensal = 15.0.",
                        "cells": [
                            {"idx": 0, "addr": "Enum", "label": "CORRENTE", "val": "taxaMensal=15.0", "active": True, "ptrs": ["t"]}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQ_POO2 = [
    {
        "id": "poo-cls-q1",
        "category": "poo-classes",
        "subtopic": "2.1 Abstração, Classe e Objeto",
        "level": "Básico",
        "title": "Relação entre classe e instância",
        "stem": "No paradigma de Programação Orientada a Objetos em Java, qual afirmação distingue corretamente uma classe de um objeto (instância)?",
        "code": "",
        "options": [
            "A classe é o molde que define atributos e métodos; o objeto é uma instância concreta alocada na Heap com seu próprio estado.",
            "A classe ocupa memória na Heap para cada método declarado, enquanto o objeto existe apenas no código-fonte.",
            "Só é possível criar no máximo um objeto para cada classe definida no programa.",
            "Um objeto é criado apenas para armazenar métodos static, sem possuir atributos próprios.",
            "Em Java, declarar `Conta c;` sem usar `new` já cria um objeto completo na Stack."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: a classe descreve a estrutura (molde) e cada `new` cria um objeto distinto na Heap.",
        "steps": [
            "Uma classe especifica quais dados e comportamentos seus objetos terão.",
            "Cada execução do operador new instancia um objeto independente na Heap com espaço próprio para seus atributos."
        ],
        "optionExplanations": [
            "Correta: define exatamente o papel da classe como molde e do objeto como instância em tempo de execução.",
            "Incorreta: a classe é a definição/metadado; os objetos são alocados na Heap em execução.",
            "Incorreta: podem existir quantas instâncias forem necessárias a partir da mesma classe.",
            "Incorreta: membros static pertencem à classe; objetos armazenam atributos de instância.",
            "Incorreta: `Conta c;` declara apenas uma variável de referência na Stack."
        ],
        "solutionCode": """Conta c1 = new Conta();
Conta c2 = new Conta(); // Duas instancias independentes do mesmo molde"""
    },
    {
        "id": "poo-cls-q2",
        "category": "poo-classes",
        "subtopic": "2.1 Abstração, Classe e Objeto",
        "level": "Intermediário",
        "title": "Acesso a atributo de instância pelo nome da classe",
        "stem": "Considere a classe `Livro { String titulo; int paginas; }`. O que ocorre ao tentar compilar `Livro.paginas = 120;` dentro de `main`?",
        "code": "class Livro {\n    String titulo;\n    int paginas;\n}\npublic class Main {\n    public static void main(String[] args) {\n        Livro.paginas = 120;\n    }\n}",
        "options": [
            "Compila normalmente e altera todas as instâncias de Livro para 120 páginas.",
            "Erro de compilação, pois `paginas` é um atributo de instância (não static) e exige uma referência a um objeto.",
            "Lança NullPointerException em tempo de execução.",
            "Cria automaticamente uma instância anônima de Livro na Heap.",
            "Atribui 120 à variável local `paginas` da classe Main."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: variáveis de instância pertencem a objetos criados com `new`, nunca diretamente ao nome da classe.",
        "steps": [
            "O campo `paginas` não foi declarado como `static`.",
            "Sem uma referência a uma instância (`new Livro()`), o compilador rejeita `Livro.paginas` com erro de contexto estático."
        ],
        "optionExplanations": [
            "Incorreta: só atributos `static` são acessados diretamente via `NomeClasse.campo`.",
            "Correta: o compilador acusa `non-static variable paginas cannot be referenced from a static context`.",
            "Incorreta: o erro é detectado já na compilação, antes da execução.",
            "Incorreta: Java nunca instancia objetos implicitamente ao acessar campos de classe.",
            "Incorreta: `Main` não possui variável local chamada `paginas`."
        ],
        "solutionCode": """Livro l = new Livro();
l.paginas = 120;"""
    },
    {
        "id": "poo-cls-q3",
        "category": "poo-classes",
        "subtopic": "2.2 Atributos e Valores Padrão",
        "level": "Básico",
        "title": "Valores padrão de atributos na Heap",
        "stem": "Ao executar `Registro r = new Registro();` sem construtor explícito, quais são respectivamente os valores impressos por `r.qtd`, `r.taxa`, `r.ativo` e `r.nome`?",
        "code": "class Registro {\n    int qtd;\n    double taxa;\n    boolean ativo;\n    String nome;\n}",
        "options": [
            "0, 0.0, false, \"\"",
            "lixo de memória, 0.0, false, null",
            "Erro de compilação por ler campos não inicializados.",
            "1, 1.0, true, null",
            "0, 0.0, false, null"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: na Heap, atributos recebem 0 (int), 0.0 (double), false (boolean) e null (referências como String).",
        "steps": [
            "Variáveis de instância alocadas via `new` sempre recebem valores padrão da JVM.",
            "Tipos numéricos iniciam em zero, boolean em false e qualquer tipo por referência em null (não string vazia)."
        ],
        "optionExplanations": [
            "Incorreta: `String` é referência, logo seu valor padrão é `null` e não `\"\"`.",
            "Incorreta: lixo de memória acontece em C com `malloc`, não em atributos Java na Heap.",
            "Incorreta: apenas variáveis locais na Stack exigem inicialização explícita antes da leitura.",
            "Incorreta: nenhum campo numérico ou booleano inicia em 1 ou true por padrão.",
            "Correta: `0`, `0.0`, `false` e `null` são os valores padrão exatos definidos pela especificação Java."
        ],
        "solutionCode": "Registro r = new Registro(); // 0, 0.0, false, null"
    },
    {
        "id": "poo-cls-q4",
        "category": "poo-classes",
        "subtopic": "2.2 Atributos e Valores Padrão",
        "level": "Intermediário",
        "title": "Variável de instância vs. variável local na Stack",
        "stem": "Analise o trecho Java abaixo. Por que a linha marcada com (1) compila, enquanto a linha marcada com (2) gera erro de compilação?",
        "code": "class Teste {\n    int a;\n    void rodar() {\n        int b;\n        System.out.println(a); // (1)\n        System.out.println(b); // (2)\n    }\n}",
        "options": [
            "Porque `a` é constante e `b` é variável global.",
            "Porque `int` não pode ser declarado dentro de métodos.",
            "Porque variáveis locais precisam ser declaradas como `static`.",
            "Porque `a` é atributo de instância (recebe 0 por padrão na Heap), enquanto `b` é variável local na Stack e não recebe valor padrão.",
            "Porque `System.out.println` só aceita atributos da classe."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: atributos de instância têm inicialização padrão na Heap; variáveis locais na Stack não são inicializadas automaticamente.",
        "steps": [
            "A variável `a` vive no objeto na Heap e nasce zerada pela JVM.",
            "A variável `b` é local ao método `rodar()` e o compilador exige inicialização explícita antes da leitura."
        ],
        "optionExplanations": [
            "Incorreta: `a` não é `final` e Java não possui variáveis globais avulsas.",
            "Incorreta: variáveis locais primitivas são perfeitamente válidas quando inicializadas.",
            "Incorreta: variáveis locais nunca podem usar o modificador `static`.",
            "Correta: diferencia exatamente o comportamento da Heap (default) e da Stack (sem default).",
            "Incorreta: `println` aceita qualquer variável local devidamente inicializada."
        ],
        "solutionCode": "int b = 0; // Inicialize variaveis locais antes de ler"
    },
    {
        "id": "poo-cls-q5",
        "category": "poo-classes",
        "subtopic": "2.3 Métodos e Troca de Mensagens",
        "level": "Básico",
        "title": "Troca de mensagens no método transfere",
        "stem": "Em uma classe `Conta` com métodos `saca(double v)` (que retorna `boolean`) e `deposita(double v)`, qual é a forma correta e segura de implementar `boolean transfere(Conta destino, double valor)`?",
        "code": "",
        "options": [
            "Subtrair `saldo -= valor;` diretamente e chamar `destino.deposita(valor);` sem testar se havia saldo.",
            "Criar uma nova `Conta` dentro do método e retornar `true` sempre.",
            "Chamar `saca(valor)` apenas se `destino` tiver saldo suficiente.",
            "Invocar `if (saca(valor)) { destino.deposita(valor); return true; } return false;`.",
            "Declarar `transfere` como `static` para não precisar de objeto origem."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: `transfere` delega o débito ao próprio `saca(valor)` e só credita `destino` se o saque for aprovado.",
        "steps": [
            "Chamar `saca(valor)` reutiliza a validação de saldo suficiente e valor positivo.",
            "Somente se `saca(valor)` retornar `true`, envia-se a mensagem `destino.deposita(valor)`."
        ],
        "optionExplanations": [
            "Incorreta: permite saldo negativo e desrespeita as regras de saque.",
            "Incorreta: criaria um objeto inútil na Heap sem transferir valores reais.",
            "Incorreta: quem precisa de saldo é a conta de origem (`this`), não a conta `destino`.",
            "Correta: garante atomicidade lógica e reutilização entre os métodos da classe.",
            "Incorreta: `transfere` opera sobre uma conta origem específica, devendo ser método de instância."
        ],
        "solutionCode": """boolean transfere(Conta destino, double valor) {
    if (destino != null && saca(valor)) {
        destino.deposita(valor);
        return true;
    }
    return false;
}"""
    },
    {
        "id": "poo-cls-q6",
        "category": "poo-classes",
        "subtopic": "2.3 Métodos e Troca de Mensagens",
        "level": "Intermediário",
        "title": "Execução sequencial de mensagens entre instâncias",
        "stem": "Considere `a.saldo = 300`, `b.saldo = 100`. Executando `boolean r1 = a.transfere(b, 350);` e em seguida `boolean r2 = b.transfere(a, 40);`, usando o `transfere` seguro com `saca`, quais serão `r1`, `r2`, `a.saldo` e `b.saldo`?",
        "code": "",
        "options": [
            "r1=false, r2=true, a.saldo=340.0, b.saldo=60.0",
            "r1=true, r2=true, a.saldo=-10.0, b.saldo=410.0",
            "r1=false, r2=false, a.saldo=300.0, b.saldo=100.0",
            "r1=true, r2=false, a.saldo=0.0, b.saldo=400.0",
            "r1=false, r2=true, a.saldo=300.0, b.saldo=60.0"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: a 1ª transferência falha (350 > 300), mantendo saldos intactos; a 2ª transfere 40 de b para a (340 e 60).",
        "steps": [
            "Em `a.transfere(b, 350)`, `a.saca(350)` retorna `false` porque 300 < 350; nada muda e `r1 = false`.",
            "Em `b.transfere(a, 40)`, `b.saca(40)` reduz `b.saldo` para 60 e `a.deposita(40)` eleva `a.saldo` para 340, com `r2 = true`."
        ],
        "optionExplanations": [
            "Correta: reproduz fielmente a falha da 1ª operação e o sucesso da 2ª.",
            "Incorreta: `saca` bloqueia transferências acima do saldo disponível.",
            "Incorreta: `b` tem saldo 100, suficiente para transferir 40.",
            "Incorreta: `a` não tem 350 para enviar a `b`.",
            "Incorreta: esqueceu de somar os 40 creditados em `a.saldo`."
        ],
        "solutionCode": "// r1 = false (300 < 350); r2 = true -> a=340.0, b=60.0"
    },
    {
        "id": "poo-cls-q7",
        "category": "poo-classes",
        "subtopic": "2.4 Operador new (Stack x Heap)",
        "level": "Básico",
        "title": "O que reside na Stack e o que reside na Heap",
        "stem": "Ao executar `Cliente cli = new Cliente();` dentro de um método `main`, onde são alocados respectivamente a variável `cli` e o objeto `Cliente` com seus atributos?",
        "code": "",
        "options": [
            "Ambos são alocados diretamente na Stack do método main.",
            "A variável de referência `cli` fica na Stack e o objeto `Cliente` fica na Heap.",
            "A variável `cli` fica na Heap e o objeto `Cliente` fica na Stack.",
            "Ambos são alocados na área static de metadados da classe.",
            "Apenas os métodos da classe são copiados para a Heap."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: variáveis locais de referência ficam no frame da Stack, enquanto objetos instanciados com `new` residem na Heap.",
        "steps": [
            "Variáveis declaradas dentro de métodos (primitivas ou referências) pertencem ao frame da Call Stack.",
            "Todo objeto criado pelo operador `new` é alocado dinamicamente na Heap."
        ],
        "optionExplanations": [
            "Incorreta: em Java, objetos de classes não são alocados na Stack pelo programador como structs em C.",
            "Correta: Stack guarda a referência `cli`; Heap guarda a instância completa.",
            "Incorreta: os papéis de Stack e Heap estão invertidos.",
            "Incorreta: a área da classe armazena metadados e membros `static`, não instâncias.",
            "Incorreta: o código dos métodos não é duplicado por instância na Heap."
        ],
        "solutionCode": "Cliente cli = new Cliente(); // cli (Stack) -> objeto (Heap)"
    },
    {
        "id": "poo-cls-q8",
        "category": "poo-classes",
        "subtopic": "2.4 Operador new (Stack x Heap)",
        "level": "Intermediário",
        "title": "Comparação entre malloc/free (ATP) e new/GC (Java)",
        "stem": "Fazendo a ponte com a alocação dinâmica em C (ATP), qual opção descreve corretamente a equivalência entre C e Java?",
        "code": "",
        "options": [
            "Em Java, `new` substitui `malloc` e `calloc` (aloca na Heap e zera atributos), enquanto o Garbage Collector substitui o `free` manual.",
            "Em Java, `new` aloca na Stack e o programador deve chamar `delete` ao final do método.",
            "Em Java, referências permitem aritmética de ponteiros (`c + 1`) exatamente como ponteiros em C.",
            "Em C e em Java, `malloc` e `new` deixam os atributos numéricos com lixo de memória até atribuição manual.",
            "Java não possui Heap; todos os objetos vivem em variáveis globais estáticas."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: `new` aloca e inicializa na Heap (como `calloc` + construtor) e o GC libera objetos inacessíveis sem `free`.",
        "steps": [
            "Em C, alocação dinâmica na Heap usa `malloc`/`calloc` e liberação explícita usa `free`.",
            "Em Java, `new` aloca na Heap, inicializa os campos e executa o construtor, cabendo ao GC coletar objetos sem referências."
        ],
        "optionExplanations": [
            "Correta: resume fielmente o paralelo entre gerenciamento manual (C) e automático (JVM).",
            "Incorreta: `new` aloca na Heap e não existe operador `delete` em Java.",
            "Incorreta: Java proíbe aritmética de ponteiros por segurança de memória.",
            "Incorreta: `new` sempre inicializa atributos com valores padrão antes do construtor.",
            "Incorreta: a Heap é a região principal de objetos em Java."
        ],
        "solutionCode": "// C: Conta *c = calloc(1, sizeof(Conta)); ... free(c);\n// Java: Conta c = new Conta();"
    },
    {
        "id": "poo-cls-q9",
        "category": "poo-classes",
        "subtopic": "2.5 Aliasing e Comparação ==",
        "level": "Básico",
        "title": "Efeito de aliasing entre duas referências",
        "stem": "Qual será a saída exata impressa no console pelo código Java abaixo?",
        "code": "class Caixa { int x; }\npublic class Main {\n    public static void main(String[] args) {\n        Caixa a = new Caixa();\n        a.x = 10;\n        Caixa b = a;\n        b.x = 25;\n        System.out.println(a.x + \" \" + (a == b));\n    }\n}",
        "options": [
            "10 false",
            "10 true",
            "25 true",
            "25 false",
            "0 true"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: `b = a` cria aliasing (mesmo endereço na Heap), logo `b.x = 25` altera `a.x` e `a == b` é `true`.",
        "steps": [
            "`a` recebe a referência do único objeto `Caixa` criado com `new`.",
            "`Caixa b = a;` copia a mesma referência para `b`, então `b.x = 25` modifica o mesmo objeto e `a == b` resulta em `true`."
        ],
        "optionExplanations": [
            "Incorreta: ocorreria se `b` fosse um objeto clonado separadamente.",
            "Incorreta: como `a == b` é `true`, ambos enxergam o novo valor `25`.",
            "Correta: há apenas um objeto na Heap compartilhado por `a` e `b`.",
            "Incorreta: `a` e `b` apontam para o mesmo endereço, logo `a == b` é `true`.",
            "Incorreta: o campo `x` foi alterado de 0 para 10 e depois para 25."
        ],
        "solutionCode": "// Saida: 25 true"
    },
    {
        "id": "poo-cls-q10",
        "category": "poo-classes",
        "subtopic": "2.5 Aliasing e Comparação ==",
        "level": "Avançado",
        "title": "Comparação == entre objetos distintos com mesmo conteúdo",
        "stem": "Considere duas instâncias `p1 = new Ponto(3, 4);` e `p2 = new Ponto(3, 4);` de uma classe `Ponto` que **não** sobrescreve `equals`. Qual é o resultado de `(p1 == p2)` e `p1.equals(p2)`?",
        "code": "",
        "options": [
            "true e true",
            "true e false",
            "false e true",
            "Erro de compilação por `equals` não ter sido implementado em `Ponto`.",
            "false e false"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: como são dois `new` distintos, `p1 == p2` é `false`; e o `equals` herdado de `Object` também usa `==`, retornando `false`.",
        "steps": [
            "Dois `new Ponto(3, 4)` alocam dois objetos em endereços diferentes na Heap, logo `p1 == p2` é `false`.",
            "Sem sobrescrever `equals`, `Ponto` herda `Object.equals`, que apenas executa `return (this == obj);`, retornando `false`."
        ],
        "optionExplanations": [
            "Incorreta: `==` compara endereços, que são distintos.",
            "Incorreta: `p1 == p2` jamais é `true` para dois objetos recém-alocados com `new`.",
            "Incorreta: `p1.equals(p2)` só retornaria `true` se `Ponto` tivesse sobrescrito `equals`.",
            "Incorreta: toda classe herda `equals(Object)` de `java.lang.Object` automaticamente.",
            "Correta: ambos retornam `false` até que `equals` seja sobrescrito em `Ponto`."
        ],
        "solutionCode": "// Sem sobrescrever equals: p1 == p2 -> false; p1.equals(p2) -> false"
    },
    {
        "id": "poo-cls-q11",
        "category": "poo-classes",
        "subtopic": "2.6 A Referência this",
        "level": "Básico",
        "title": "Sombreamento de atributo sem uso de this",
        "stem": "Um estudante escreveu o método `setIdade` abaixo esquecendo `this.`. Ao criar `Pessoa p = new Pessoa(); p.setIdade(21);`, qual será o valor impresso por `System.out.println(p.idade);`?",
        "code": "class Pessoa {\n    int idade;\n    void setIdade(int idade) {\n        idade = idade;\n    }\n}",
        "options": [
            "21",
            "0",
            "null",
            "Erro de compilação por nomes repetidos",
            "NullPointerException em tempo de execução"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: `idade = idade;` atribui o parâmetro a si mesmo; o atributo `this.idade` na Heap permanece no padrão `0`.",
        "steps": [
            "O parâmetro `int idade` sombreia o atributo de instância `idade`.",
            "Sem `this.idade`, ambos os lados de `idade = idade;` referem-se à variável local na Stack, deixando o atributo na Heap com 0."
        ],
        "optionExplanations": [
            "Incorreta: `21` só seria gravado no objeto se estivesse escrito `this.idade = idade;`.",
            "Correta: o atributo da Heap nunca foi modificado e mantém o valor padrão `0`.",
            "Incorreta: `int` é primitivo e nunca vale `null`.",
            "Incorreta: o compilador permite sombreamento (no máximo emite aviso na IDE).",
            "Incorreta: não há referência nula sendo desreferenciada."
        ],
        "solutionCode": "void setIdade(int idade) {\n    this.idade = idade;\n}"
    },
    {
        "id": "poo-cls-q12",
        "category": "poo-classes",
        "subtopic": "2.6 A Referência this",
        "level": "Intermediário",
        "title": "Encadeamento fluente retornando this",
        "stem": "Por que métodos no estilo builder/fluente retornam `this` (por exemplo, `Conta depositar(double v) { this.saldo += v; return this; }`)?",
        "code": "",
        "options": [
            "Para que a variável de referência original na Stack seja destruída pelo Garbage Collector.",
            "Para transformar o método de instância em um método `static`.",
            "Para devolver a referência do próprio objeto receptor, permitindo encadear novas chamadas na mesma expressão.",
            "Porque todo método que usa `this` no corpo é obrigado a retornar `this`.",
            "Para copiar o objeto inteiro para um novo endereço na Heap a cada chamada."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: retornar `this` entrega a mesma referência do objeto receptor para o próximo ponto da cadeia de chamadas.",
        "steps": [
            "Em `c.depositar(100).depositar(50)`, a primeira chamada retorna `this` (referência de `c`).",
            "A segunda chamada `.depositar(50)` é invocada exatamente sobre essa referência retornada."
        ],
        "optionExplanations": [
            "Incorreta: retornar `this` mantém o objeto ativo, não o destrói.",
            "Incorreta: métodos `static` nem sequer possuem `this`.",
            "Correta: habilita a chamada fluente `obj.m1().m2()` sobre a mesma instância.",
            "Incorreta: métodos `void` ou com outros retornos também usam `this` normalmente.",
            "Incorreta: `return this` devolve a referência existente, sem criar novos objetos."
        ],
        "solutionCode": "c.depositar(100).depositar(50);"
    },
    {
        "id": "poo-cls-q13",
        "category": "poo-classes",
        "subtopic": "2.7 Construtores e this(...)",
        "level": "Básico",
        "title": "Desaparecimento do construtor padrão implícito",
        "stem": "A classe `Produto` abaixo declara apenas `Produto(String nome)`. O que acontece quando o método `main` tenta executar `Produto p = new Produto();`?",
        "code": "class Produto {\n    String nome;\n    Produto(String nome) {\n        this.nome = nome;\n    }\n}",
        "options": [
            "Compila e inicializa `p.nome` com `null` usando o construtor padrão automático.",
            "Compila e define `p.nome` como `\"\"`.",
            "Lança exceção em tempo de execução.",
            "Erro de compilação: como foi definido um construtor parametrizado, o compilador não gera mais o construtor sem argumentos.",
            "Chama `Produto(String)` passando `null` automaticamente."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: o compilador só fornece o construtor padrão sem parâmetros quando nenhum construtor explícito foi declarado na classe.",
        "steps": [
            "Ao escrever `Produto(String nome)`, o programador assumiu o controle da construção da classe.",
            "Portanto, `new Produto()` deixa de existir a menos que seja escrito explicitamente `Produto() { ... }`."
        ],
        "optionExplanations": [
            "Incorreta: o construtor padrão implícito só existe quando não há nenhum construtor declarado.",
            "Incorreta: além de não compilar, o default de String nunca é `\"\"`.",
            "Incorreta: o erro impede a compilação do código.",
            "Correta: regra fundamental dos construtores em Java (Caelum 6.4 / Deitel 8.5).",
            "Incorreta: Java não preenche argumentos omitidos com `null` automaticamente."
        ],
        "solutionCode": """Produto() {
    this("Sem nome");
}"""
    },
    {
        "id": "poo-cls-q14",
        "category": "poo-classes",
        "subtopic": "2.7 Construtores e this(...)",
        "level": "Intermediário",
        "title": "Regras do encadeamento this(...) e assinatura de construtor",
        "stem": "Qual das declarações abaixo dentro de uma classe `Conta` é **VÁLIDA** e utiliza corretamente um construtor com delegação `this(...)`?",
        "code": "",
        "options": [
            "`void Conta(int n) { this.numero = n; }`",
            "`Conta(int n) { System.out.println(n); this(n, 0.0); }`",
            "`static Conta(int n) { this.numero = n; }`",
            "`Conta(int n) { this.Conta(n, 0.0); }`",
            "`Conta(int n) { this(n, 0.0); }` onde `Conta(int n, double s)` existe na mesma classe."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: construtor não tem tipo de retorno nem `static`, e a chamada `this(...)` deve ser a primeira instrução.",
        "steps": [
            "Construtores não declaram `void` e não podem ser `static`.",
            "Para delegar a outro construtor da mesma classe, usa-se `this(args)` obrigatoriamente na primeira linha do corpo."
        ],
        "optionExplanations": [
            "Incorreta: colocar `void` transforma em método comum, não em construtor.",
            "Incorreta: `System.out.println(n)` antes de `this(...)` viola a regra de ser a primeira instrução.",
            "Incorreta: construtores não podem ser marcados como `static`.",
            "Incorreta: não se invoca construtor com `this.Conta(...)`, e sim com `this(...)`.",
            "Correta: sintaxe exata de construtor + delegação `this(...)` na primeira linha."
        ],
        "solutionCode": """Conta(int n) {
    this(n, 0.0);
}"""
    },
    {
        "id": "poo-cls-q15",
        "category": "poo-classes",
        "subtopic": "2.8 Membros static",
        "level": "Básico",
        "title": "Comportamento de atributo static entre múltiplas instâncias",
        "stem": "Analise o programa abaixo e determine a saída exata impressa no console.",
        "code": "class Item {\n    static int cont = 0;\n    int id;\n    Item() { cont++; id = cont; }\n}\npublic class Main {\n    public static void main(String[] args) {\n        Item i1 = new Item();\n        Item i2 = new Item();\n        Item i3 = new Item();\n        System.out.println(i1.id + \"-\" + i3.id + \"-\" + Item.cont);\n    }\n}",
        "options": [
            "1-1-1",
            "1-3-1",
            "3-3-3",
            "1-3-3",
            "0-2-3"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: `cont` é compartilhado (chega a 3), enquanto `id` é de instância (`i1.id = 1`, `i3.id = 3`).",
        "steps": [
            "`i1`: `cont` vai a 1, `i1.id = 1`. `i2`: `cont` vai a 2, `i2.id = 2`. `i3`: `cont` vai a 3, `i3.id = 3`.",
            "Portanto, `i1.id` é 1, `i3.id` é 3 e `Item.cont` é 3."
        ],
        "optionExplanations": [
            "Incorreta: `cont` é `static`, logo não reinicia em 0 a cada instância.",
            "Incorreta: `Item.cont` acumulou os 3 incrementos.",
            "Incorreta: `id` não é `static`, logo `i1.id` preserva o valor 1 recebido na criação.",
            "Correta: `1-3-3` reflete exatamente a separação entre atributo de instância e atributo de classe.",
            "Incorreta: `cont++` executa antes de `id = cont`."
        ],
        "solutionCode": "// Saida: 1-3-3"
    },
    {
        "id": "poo-cls-q16",
        "category": "poo-classes",
        "subtopic": "2.8 Membros static",
        "level": "Intermediário",
        "title": "Restrição de contexto estático",
        "stem": "Por que um método `static` (como `public static void exibir()`) **não** pode acessar diretamente um atributo de instância `saldo` usando apenas `saldo` ou `this.saldo`?",
        "code": "",
        "options": [
            "Porque métodos `static` só podem ser executados após destruir todos os objetos da Heap.",
            "Porque atributos de instância só existem dentro de objetos criados com `new`, e um método `static` é chamado pela classe sem nenhuma referência `this`.",
            "Porque `static` torna todos os atributos da classe imutáveis.",
            "Porque métodos `static` não possuem variáveis locais na Stack.",
            "Porque em Java nenhum método pode ler atributos numéricos."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: sem instância associada (`this`), não existe um objeto específico de onde ler o atributo de instância.",
        "steps": [
            "Um método `static` pode ser chamado por `Conta.exibir()` mesmo antes de existir qualquer objeto `Conta`.",
            "Sem uma referência explícita a uma instância (recebida por parâmetro ou criada localmente), não há `this`."
        ],
        "optionExplanations": [
            "Incorreta: métodos `static` executam a qualquer momento, com ou sem objetos vivos na Heap.",
            "Correta: explica exatamente a ausência do ponteiro implícito `this` em métodos `static`.",
            "Incorreta: quem impede alteração é `final`, não `static`.",
            "Incorreta: métodos `static` possuem seu próprio frame e variáveis locais na Stack normalmente.",
            "Incorreta: métodos de instância (e métodos `static` que recebem uma referência por parâmetro) leem atributos normalmente."
        ],
        "solutionCode": "static void exibirSaldo(Conta c) { System.out.println(c.saldo); }"
    },
    {
        "id": "poo-cls-q17",
        "category": "poo-classes",
        "subtopic": "2.9 Constantes final e Imutabilidade",
        "level": "Básico",
        "title": "Significado de final em variável de referência",
        "stem": "Considere `final Conta c = new Conta(1, 100.0);` em que `saldo` não é `final`. Qual afirmação sobre `c` é **VERDADEIRA**?",
        "code": "",
        "options": [
            "É proibido executar `c.saldo = 250.0;` porque `final` congela todos os campos do objeto.",
            "É permitido executar `c = new Conta(2, 500.0);`, mas proibido alterar `c.saldo`.",
            "A referência `c` não pode ser reatribuída para outro objeto (`c = ...`), mas `c.saldo` pode ser modificado.",
            "O objeto `c` passa a ser coletado pelo Garbage Collector imediatamente após a linha da declaração.",
            "Variáveis locais dentro de `main` não podem usar o modificador `final`."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: `final` na variável impede reatribuir a referência `c`, mas não torna automaticamente imutáveis os atributos mutáveis do objeto apontado.",
        "steps": [
            "`final` protege a ligação da variável `c` ao endereço inicial na Heap.",
            "A mutabilidade dos campos internos depende de os próprios campos serem `final` ou encapsulados."
        ],
        "optionExplanations": [
            "Incorreta: `final` na referência não se propaga aos atributos mutáveis do objeto.",
            "Incorreta: é exatamente o oposto — `c = new Conta(...)` é que dá erro de compilação.",
            "Correta: distingue claramente referência constante de objeto imutável.",
            "Incorreta: enquanto `c` estiver no escopo, o objeto permanece alcançável.",
            "Incorreta: variáveis locais e parâmetros usam `final` normalmente em Java."
        ],
        "solutionCode": "final Conta c = new Conta(1, 100.0);\nc.saldo = 250.0; // Valido\n// c = new Conta(2, 500.0); // Erro de compilacao"
    },
    {
        "id": "poo-cls-q18",
        "category": "poo-classes",
        "subtopic": "2.9 Constantes final e Imutabilidade",
        "level": "Intermediário",
        "title": "Inicialização de atributo blank final",
        "stem": "Quando um atributo de instância é declarado sem valor inicial como `final int cpf;` (blank final), onde ele **obrigatoriamente** precisa receber um valor?",
        "code": "",
        "options": [
            "Apenas no método `main` logo após o `new`.",
            "Em qualquer método `setter`, como `setCpf(int cpf)`.",
            "Em nenhum lugar, pois a JVM assume o valor padrão `0` definitivamente.",
            "Em todos os construtores da classe (ou em bloco de inicialização de instância), exatamente uma vez.",
            "Somente se a classe também for declarada como `static`."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: um `blank final` de instância deve ser atribuído até o término de cada construtor da classe.",
        "steps": [
            "Atributos `final` não ficam apenas com o default sem atribuição explícita.",
            "Se houver 2 construtores independentes, ambos devem garantir a atribuição de `cpf` (ou delegar via `this(...)` ao que atribui)."
        ],
        "optionExplanations": [
            "Incorreta: fora do construtor já é tarde demais — um campo `final` não pode ser escrito após a construção.",
            "Incorreta: setters não podem alterar campos `final`.",
            "Incorreta: o compilador rejeita `blank final` não inicializado nos construtores.",
            "Correta: garante que o objeto nasça com o campo constante definitivamente inicializado.",
            "Incorreta: classes de topo não usam `static` e `blank final` funciona em qualquer classe."
        ],
        "solutionCode": "class Pessoa {\n    final int cpf;\n    Pessoa(int cpf) { this.cpf = cpf; }\n}"
    },
    {
        "id": "poo-cls-q19",
        "category": "poo-classes",
        "subtopic": "2.10 Passagem de Parâmetros",
        "level": "Intermediário",
        "title": "Passagem por valor da referência vs. reatribuição local",
        "stem": "Qual será a saída exata impressa pelo programa abaixo?",
        "code": "class Conta { double saldo; }\npublic class Main {\n    static void ajustar(Conta c, double bonus) {\n        c.saldo += bonus;\n        c = new Conta();\n        c.saldo = 9999.0;\n        bonus = 0.0;\n    }\n    public static void main(String[] args) {\n        Conta minha = new Conta();\n        minha.saldo = 100.0;\n        double b = 50.0;\n        ajustar(minha, b);\n        System.out.println(minha.saldo + \" | \" + b);\n    }\n}",
        "options": [
            "150.0 | 50.0",
            "9999.0 | 0.0",
            "9999.0 | 50.0",
            "100.0 | 50.0",
            "150.0 | 0.0"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: `c.saldo += bonus` altera o objeto original (150.0), mas `c = new Conta()` e `bonus = 0.0` afetam apenas as cópias locais.",
        "steps": [
            "`ajustar` recebe cópia da referência de `minha` em `c` e cópia de `50.0` em `bonus`.",
            "`c.saldo += 50.0` eleva o saldo do objeto original para `150.0`.",
            "Depois, `c = new Conta()` redireciona apenas a variável local `c`, e `bonus = 0.0` altera apenas a variável local `bonus`."
        ],
        "optionExplanations": [
            "Correta: `minha.saldo` virou `150.0` e `b` permaneceu `50.0`.",
            "Incorreta: nenhuma reatribuição local de parâmetro altera variáveis do `main`.",
            "Incorreta: `c = new Conta()` não troca a referência de `minha` no chamador.",
            "Incorreta: antes de `c = new Conta()`, a linha `c.saldo += bonus` alterou o objeto original na Heap.",
            "Incorreta: `bonus` é primitivo passado por valor, logo `b` segue `50.0`."
        ],
        "solutionCode": "// Saida: 150.0 | 50.0"
    },
    {
        "id": "poo-cls-q20",
        "category": "poo-classes",
        "subtopic": "2.10 Passagem de Parâmetros",
        "level": "Básico",
        "title": "Tentativa de método trocar(Conta a, Conta b)",
        "stem": "Um aluno escreveu `static void trocar(Conta a, Conta b) { Conta tmp = a; a = b; b = tmp; }` e chamou `trocar(c1, c2);` no `main`. O que acontece com `c1` e `c2` no `main` após a chamada?",
        "code": "",
        "options": [
            "`c1` e `c2` trocam os objetos para os quais apontam no `main`.",
            "Nada muda em `c1` e `c2` no `main`, pois apenas as cópias das referências nos parâmetros locais `a` e `b` foram trocadas.",
            "`c1` e `c2` passam a apontar ambos para o mesmo objeto.",
            "O compilador impede copiar referências para uma variável `tmp`.",
            "Ambos os objetos são coletados pelo Garbage Collector ao fim de `trocar`."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Java passa a referência por valor; trocar `a` e `b` locais não altera `c1` e `c2` na Stack do chamador.",
        "steps": [
            "`a` e `b` são variáveis locais no frame de `trocar` contendo cópias dos endereços de `c1` e `c2`.",
            "Ao trocar `a` e `b` e encerrar `trocar`, o frame é descartado e `c1`/`c2` permanecem intocados."
        ],
        "optionExplanations": [
            "Incorreta: Java não possui passagem por referência real (como `&` em C++ ou `Conta **` em C).",
            "Correta: explica exatamente por que `swap` de referências não funciona no chamador em Java.",
            "Incorreta: cada variável mantém seu endereço original.",
            "Incorreta: o código compila normalmente sem erro.",
            "Incorreta: `c1` e `c2` no `main` continuam mantendo os objetos alcançáveis."
        ],
        "solutionCode": "// Para trocar estados, troque os atributos internos ou use um wrapper/array"
    },
    {
        "id": "poo-cls-q21",
        "category": "poo-classes",
        "subtopic": "2.11 Pacotes e import",
        "level": "Básico",
        "title": "Estrutura de diretórios e pacote automático java.lang",
        "stem": "Sobre pacotes (`package`) e instruções `import` em Java, assinale a alternativa **CORRETA**.",
        "code": "",
        "options": [
            "A instrução `import java.util.*;` importa também todas as classes de subpacotes como `java.util.concurrent`.",
            "É obrigatório escrever `import java.lang.String;` em todo arquivo que utilize `String`.",
            "A declaração `package` pode aparecer após os `import`s, antes da declaração da classe.",
            "A instrução `import` copia o código-fonte do arquivo importado para dentro do `.java` atual, igual ao `#include` em C.",
            "Um arquivo com `package br.ifam.modelo;` deve estar organizado na hierarquia de pastas `br/ifam/modelo/`, e `java.lang` já é importado automaticamente."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: `package` espelha diretórios no sistema de arquivos e `java.lang.*` é importado implicitamente.",
        "steps": [
            "Cada segmento separado por ponto em `package` corresponde a uma subpasta física.",
            "`java.lang` (onde vivem `String`, `System`, `Object`, `Math`, `Integer`) dispensa `import`."
        ],
        "optionExplanations": [
            "Incorreta: o curinga `*` importa apenas classes diretas do pacote, não subpacotes.",
            "Incorreta: `java.lang` é importado automaticamente em todas as unidades de compilação.",
            "Incorreta: `package` deve ser a primeira instrução não comentada do arquivo.",
            "Incorreta: `import` apenas orienta o compilador na resolução de nomes qualificados.",
            "Correta: descreve corretamente a correspondência de pastas e o import implícito."
        ],
        "solutionCode": "package br.ifam.modelo;\nimport java.util.Scanner;\n// String e System vêm de java.lang automaticamente"
    },
    {
        "id": "poo-cls-q22",
        "category": "poo-classes",
        "subtopic": "2.11 Pacotes e import",
        "level": "Intermediário",
        "title": "Conflito de nomes homônimos entre pacotes",
        "stem": "Se uma classe precisa usar tanto `java.util.Date` quanto `java.sql.Date` no mesmo arquivo `.java`, qual estratégia evita ambiguidade na compilação?",
        "code": "",
        "options": [
            "Importar ambas com `import java.util.*;` e `import java.sql.*;` e escrever apenas `Date`.",
            "Importar ambas explicitamente (`import java.util.Date;` e `import java.sql.Date;`).",
            "Não é permitido usar duas classes com o mesmo nome simples na mesma aplicação Java.",
            "Renomear a classe dentro do JDK.",
            "Importar uma delas (ou nenhuma) e usar o nome totalmente qualificado (`java.sql.Date`) para desambiguar."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: usar o nome totalmente qualificado (`pacote.Classe`) resolve qualquer colisão de nomes simples.",
        "steps": [
            "Importar duas classes com mesmo nome simples causa erro de colisão ou ambiguidade.",
            "Usar o nome qualificado completo (ex.: `java.sql.Date`) informa ao compilador exatamente qual pacote usar."
        ],
        "optionExplanations": [
            "Incorreta: gera erro `reference to Date is ambiguous`.",
            "Incorreta: dois imports específicos com mesmo nome simples geram erro de colisão.",
            "Incorreta: pacotes existem justamente para permitir classes homônimas coexistirem.",
            "Incorreta: jamais se alteram nomes das classes padrão do JDK.",
            "Correta: o nome qualificado é o mecanismo oficial de desambiguação."
        ],
        "solutionCode": "import java.util.Date;\nDate utilDate = new Date();\njava.sql.Date sqlDate = new java.sql.Date(utilDate.getTime());"
    },
    {
        "id": "poo-cls-q23",
        "category": "poo-classes",
        "subtopic": "2.12 Garbage Collector",
        "level": "Básico",
        "title": "Identificando objetos elegíveis para coleta de lixo",
        "stem": "Quantos objetos `String` ou `Conta` criados pelas linhas 1 e 2 estarão elegíveis para o Garbage Collector imediatamente **após** a execução da linha 4?",
        "code": "Conta a = new Conta(); // Obj1 (linha 1)\nConta b = new Conta(); // Obj2 (linha 2)\nConta c = a;           // (linha 3)\na = b;                 // (linha 4)",
        "options": [
            "0 objetos elegíveis (ambos continuam alcançáveis: Obj1 por `c` e Obj2 por `a` e `b`).",
            "1 objeto elegível (Obj1 ficou sem referência).",
            "1 objeto elegível (Obj2 ficou sem referência).",
            "2 objetos elegíveis (ambos ficaram sem referência).",
            "Erro de compilação na linha 4 por perder `a`."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: `c` salvou uma referência para `Obj1` na linha 3, então após `a = b` nenhum objeto ficou órfão.",
        "steps": [
            "Linha 3 cria um alias `c` apontando para `Obj1`.",
            "Linha 4 move `a` para `Obj2`, mas `c` ainda aponta para `Obj1` e `a`/`b` apontam para `Obj2`."
        ],
        "optionExplanations": [
            "Correta: todo objeto ainda tem pelo menos uma referência ativa na Stack.",
            "Incorreta: `Obj1` ainda é alcançável pela variável `c`.",
            "Incorreta: `Obj2` é alcançável tanto por `a` quanto por `b`.",
            "Incorreta: nenhum objeto está inacessível.",
            "Incorreta: reatribuir referências não gera erro de compilação."
        ],
        "solutionCode": "// Obj1 -> alcancavel por c; Obj2 -> alcancavel por a e b"
    },
    {
        "id": "poo-cls-q24",
        "category": "poo-classes",
        "subtopic": "2.12 Garbage Collector",
        "level": "Intermediário",
        "title": "Momento em que um objeto se torna elegível ao GC",
        "stem": "Sobre o funcionamento do Garbage Collector (GC) na JVM, assinale a alternativa **CORRETA**.",
        "code": "",
        "options": [
            "Chamar `System.gc()` força a destruição síncrona e imediata de todos os objetos no instante da chamada.",
            "Um objeto torna-se elegível para coleta assim que não existe nenhum caminho de referência alcançável a partir das raízes ativas (Stack, variáveis static etc.).",
            "Em Java, variáveis locais primitivas na Stack também são coletadas pelo Garbage Collector.",
            "Atribuir `null` a uma de duas variáveis que apontam para o mesmo objeto já coleta o objeto imediatamente.",
            "Para evitar memory leaks, é obrigatório chamar `free(obj)` antes de sair de um método."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: a elegibilidade ao GC baseia-se em inalcançabilidade a partir das raízes vivas da execução.",
        "steps": [
            "O GC realiza análise de alcançabilidade a partir de raízes (frames da Stack e campos `static`).",
            "Mesmo ilhas de objetos que apontam uns aos outros em ciclo são coletadas se estiverem desconectadas das raízes."
        ],
        "optionExplanations": [
            "Incorreta: `System.gc()` é apenas uma sugestão à JVM, sem garantia de execução imediata.",
            "Correta: critério exato de coleta baseado em alcançabilidade na Heap.",
            "Incorreta: frames da Stack são desempilhados automaticamente ao retorno do método, fora do GC.",
            "Incorreta: se ainda houver outro alias ativo, o objeto continua alcançável.",
            "Incorreta: não existe `free()` em Java."
        ],
        "solutionCode": "// Elegivel ao GC <-> nenhuma cadeia de referencias alcancaveis a partir das raizes"
    },
    {
        "id": "poo-cls-q25",
        "category": "poo-classes",
        "subtopic": "2.13 Superclasse Object",
        "level": "Básico",
        "title": "Saída padrão de System.out.println(obj) sem toString()",
        "stem": "Uma classe `Cliente` não sobrescreveu `toString()`. Ao executar `Cliente c = new Cliente(); System.out.println(c);`, o que é impresso?",
        "code": "",
        "options": [
            "Todos os atributos do cliente formatados em JSON.",
            "Uma linha em branco.",
            "O nome qualificado da classe seguido de `@` e do hashCode em hexadecimal (ex.: `Cliente@1b6d3586`).",
            "Erro de compilação por passar um objeto a `println`.",
            "O texto literal `\"Object\"`."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: `Object.toString()` retorna `getClass().getName() + \"@\" + Integer.toHexString(hashCode())`.",
        "steps": [
            "`println(Object)` chama `String.valueOf(c)`, que por sua vez chama `c.toString()`.",
            "Sem sobrescrita, executa a implementação padrão herdada de `java.lang.Object`."
        ],
        "optionExplanations": [
            "Incorreta: Java não serializa objetos para JSON automaticamente em `toString()`.",
            "Incorreta: `Object.toString()` sempre produz texto não vazio com classe e hash.",
            "Correta: formato padrão definido na documentação oficial de `java.lang.Object`.",
            "Incorreta: `PrintStream` possui sobrecarga `println(Object)`.",
            "Incorreta: exibe o nome real da classe da instância, não o texto literal `\"Object\"`."
        ],
        "solutionCode": "@Override\npublic String toString() { return \"Cliente{...}\"; }"
    },
    {
        "id": "poo-cls-q26",
        "category": "poo-classes",
        "subtopic": "2.13 Superclasse Object",
        "level": "Avançado",
        "title": "Contrato entre equals() e hashCode()",
        "stem": "De acordo com o contrato oficial da classe `java.lang.Object`, qual regra **DEVE** ser obedecida sempre que sobrescrevemos `equals(Object)` e `hashCode()`?",
        "code": "",
        "options": [
            "Se `a.equals(b)` retorna `false`, então `a.hashCode()` e `b.hashCode()` são obrigados a serem diferentes.",
            "Se `a.hashCode() == b.hashCode()`, então `a.equals(b)` é obrigatoriamente `true`.",
            "Dois objetos distintos nunca podem retornar `true` em `equals()`.",
            "Se `a.equals(b)` retorna `true`, então `a.hashCode()` deve ser obrigatoriamente igual a `b.hashCode()`.",
            "`equals` deve receber como parâmetro o tipo concreto da classe (ex.: `equals(Conta)`), nunca `Object`."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: objetos considerados iguais por `equals` devem produzir o mesmo inteiro em `hashCode`.",
        "steps": [
            "Igualdade implica mesmo hash: `a.equals(b) == true => a.hashCode() == b.hashCode()`.",
            "A recíproca não é obrigatória (colisões de hash são permitidas quando objetos são diferentes)."
        ],
        "optionExplanations": [
            "Incorreta: objetos diferentes podem colidir no mesmo `hashCode`, embora distribuições boas minimizem colisões.",
            "Incorreta: mesmo `hashCode` não garante igualdade (colisão).",
            "Incorreta: o propósito de `equals` é justamente definir igualdade lógica entre instâncias diferentes.",
            "Correta: é o invariante central exigido por estruturas baseadas em hash (`HashMap`, `HashSet`).",
            "Incorreta: a assinatura herdada de `Object` exige `Object` como parâmetro."
        ],
        "solutionCode": "@Override public int hashCode() { return Objects.hash(numero); }"
    },
    {
        "id": "poo-cls-q27",
        "category": "poo-classes",
        "subtopic": "2.14 Arrays de Referências e NPE",
        "level": "Básico",
        "title": "O que acontece logo após new Conta[4]",
        "stem": "Ao executar `Conta[] contas = new Conta[4];`, qual é o conteúdo imediato de `contas[0]` e o que ocorre ao executar `contas[0].saldo = 50.0;` na linha seguinte?",
        "code": "",
        "options": [
            "`contas[0]` vale `null`, e acessar `contas[0].saldo` lança `NullPointerException`.",
            "`contas[0]` já aponta para uma `Conta` com saldo `0.0`, então a atribuição funciona.",
            "O compilador impede declarar arrays de classes em Java.",
            "`contas[0]` vale `0` e o programa imprime `50.0`.",
            "Lança `ArrayIndexOutOfBoundsException` porque o índice inicial em Java é 1."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: `new Conta[4]` cria 4 referências `null`; é obrigatório fazer `contas[i] = new Conta()` antes de acessar atributos.",
        "steps": [
            "Na alocação de um array de referências, todos os slots nascem com o valor padrão `null`.",
            "Desreferenciar `null` com o operador `.` dispara `NullPointerException` em execução."
        ],
        "optionExplanations": [
            "Correta: representa a armadilha clássica de alocação em duas etapas de arrays de objetos.",
            "Incorreta: objetos `Conta` só existem após chamar `new Conta()` para cada posição.",
            "Incorreta: arrays de referências são plenamente suportados e muito comuns.",
            "Incorreta: `0` é o padrão de `int[]`, nunca de `Conta[]`.",
            "Incorreta: índices em Java começam em `0` (válidos de `0` a `3`)."
        ],
        "solutionCode": "Conta[] contas = new Conta[4];\ncontas[0] = new Conta();\ncontas[0].saldo = 50.0;"
    },
    {
        "id": "poo-cls-q28",
        "category": "poo-classes",
        "subtopic": "2.14 Arrays de Referências e NPE",
        "level": "Intermediário",
        "title": "Soma segura em array parcialmente preenchido",
        "stem": "Um vetor `Produto[] estoque = new Produto[5];` recebeu instâncias apenas nas posições `0`, `1` e `3`. Como percorrer o array somando os preços sem risco de `NullPointerException`?",
        "code": "",
        "options": [
            "Usar `for (Produto p : estoque) soma += p.preco;` diretamente.",
            "Usar `for (int i = 0; i <= estoque.length; i++)` verificando `estoque[i] != null`.",
            "Verificar `if (p != null)` antes de acessar `p.preco` em cada elemento do laço.",
            "Substituir `null` por `0` dentro do array `Produto[]`.",
            "Usar `estoque.length - 1` e ignorar checagens de `null`."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: checar `p != null` (ou `estoque[i] != null`) protege as posições ainda vazias (`2` e `4`).",
        "steps": [
            "Em `estoque`, os índices `2` e `4` continuam `null`.",
            "Testar `p != null` dentro de `for-each` (ou `for` indexado com `< estoque.length`) evita NPE."
        ],
        "optionExplanations": [
            "Incorreta: ao chegar no índice 2 (`p == null`), `p.preco` lança `NullPointerException`.",
            "Incorreta: `i <= estoque.length` tenta ler o índice 5 e lança `ArrayIndexOutOfBoundsException`.",
            "Correta: guarda defensiva obrigatória para arrays esparsos ou parcialmente preenchidos.",
            "Incorreta: `0` não é atribuível a uma referência `Produto`.",
            "Incorreta: `2` também está no meio do array e é `null`."
        ],
        "solutionCode": "for (Produto p : estoque) {\n    if (p != null) soma += p.preco;\n}"
    },
    {
        "id": "poo-cls-q29",
        "category": "poo-classes",
        "subtopic": "2.15 Wrappers, Autoboxing e enum",
        "level": "Avançado",
        "title": "Cache de Integer (-128 a 127) e comparação com ==",
        "stem": "Qual será a saída exata produzida pelo trecho Java abaixo?",
        "code": "Integer x = 100;\nInteger y = 100;\nInteger p = 300;\nInteger q = 300;\nSystem.out.println((x == y) + \" \" + (p == q) + \" \" + p.equals(q));",
        "options": [
            "true true true",
            "false false true",
            "false true true",
            "true false false",
            "true false true"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: `100` reutiliza o cache interno de `Integer` (`x == y` é `true`), mas `300` gera duas instâncias distintas (`p == q` é `false`, `p.equals(q)` é `true`).",
        "steps": [
            "`Integer.valueOf(int)` mantém cache de objetos para o intervalo `[-128, 127]`, então `x` e `y` apontam para o mesmo objeto.",
            "Para `300` (fora do cache), são criados dois objetos `Integer` separados: `==` dá `false` e `.equals()` dá `true`."
        ],
        "optionExplanations": [
            "Incorreta: `300` está fora do cache padrão de `-128..127`.",
            "Incorreta: `100` está dentro do cache, logo `x == y` resulta `true`.",
            "Incorreta: inverte quem está no cache.",
            "Incorreta: `p.equals(q)` compara o valor `300`, retornando `true`.",
            "Correta: demonstra exatamente o perigo de usar `==` em Wrappers em vez de `.equals()`."
        ],
        "solutionCode": "// Use sempre p.equals(q) para comparar objetos Wrapper"
    },
    {
        "id": "poo-cls-q30",
        "category": "poo-classes",
        "subtopic": "2.15 Wrappers, Autoboxing e enum",
        "level": "Intermediário",
        "title": "Características de enum com atributos em Java",
        "stem": "Sobre a declaração de tipos `enum` em Java (como `enum Status { ABERTO(1), FECHADO(2); ... }`), qual afirmação é **VERDADEIRA**?",
        "code": "",
        "options": [
            "Em Java, um `enum` é apenas um apelido para números inteiros como em C, não podendo ter atributos nem métodos.",
            "É possível instanciar novas constantes de `enum` em tempo de execução usando `new Status(3)` no `main`.",
            "Um `enum` é uma classe especial com conjunto fixo de instâncias, podendo declarar atributos, construtor (privado) e métodos.",
            "As constantes de um `enum` não podem ser comparadas com `==`.",
            "Um `enum` não pode ser usado dentro de uma estrutura `switch`."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: `enum` em Java é um tipo de classe segura com instâncias fixas que aceita atributos, construtores e métodos.",
        "steps": [
            "Diferente do `enum` em C, cada constante Java é uma instância única (singleton) daquele `enum`.",
            "Por ter instâncias únicas controladas pela JVM, `==` funciona com segurança em enums, assim como `switch`."
        ],
        "optionExplanations": [
            "Incorreta: essa limitação era do `enum` em C, não de Java.",
            "Incorreta: construtores de `enum` são implícita ou explicitamente privados — `new` fora do enum não compila.",
            "Correta: resume o poder do `enum` orientado a objetos em Java.",
            "Incorreta: como cada constante é instância única, `s == Status.ABERTO` é totalmente seguro e idiomático.",
            "Incorreta: `switch` suporta `enum` nativamente."
        ],
        "solutionCode": "enum Status {\n    ABERTO(1), FECHADO(2);\n    final int codigo;\n    Status(int codigo) { this.codigo = codigo; }\n}"
    }
]


CERTO_ERRADO_POO2 = [
    {
        "id": "poo-cls-ce1",
        "category": "poo-classes",
        "subtopic": "2.2 Valores Padrão na Heap",
        "statement": "Em Java, ao instanciar um objeto com `new`, todos os atributos de instância na Heap recebem valores padrão (`0`, `0.0`, `false` ou `null`), enquanto variáveis locais declaradas dentro de métodos na Stack não recebem inicialização automática.",
        "answer": True,
        "steps": [
            "A especificação da JVM garante zeragem dos campos na Heap durante a alocação com `new`.",
            "Já o compilador exige atribuição explícita a qualquer variável local antes de sua leitura."
        ],
        "keyPoint": "Atributos na Heap têm default automático; variáveis locais na Stack não."
    },
    {
        "id": "poo-cls-ce2",
        "category": "poo-classes",
        "subtopic": "2.4 / 2.5 Aliasing e ==",
        "statement": "Executar `Conta c2 = c1;` em Java cria uma cópia independente do objeto na Heap, de modo que alterar `c2.saldo` não modifica `c1.saldo`.",
        "answer": False,
        "steps": [
            "A atribuição `Conta c2 = c1;` copia apenas o valor da referência (endereço), sem chamar `new`.",
            "Ambas as variáveis passam a apontar para o mesmo objeto na Heap (aliasing), compartilhando todas as mutações."
        ],
        "keyPoint": "Atribuir referências gera aliasing (mesmo objeto), nunca clonagem."
    },
    {
        "id": "poo-cls-ce3",
        "category": "poo-classes",
        "subtopic": "2.6 Referência this",
        "statement": "Quando um método recebe um parâmetro com o mesmo nome de um atributo da classe (como `void setNome(String nome)`), escrever `this.nome = nome;` resolve a ambiguidade gravando o valor do parâmetro no atributo do objeto receptor.",
        "answer": True,
        "steps": [
            "O identificador simples `nome` refere-se ao parâmetro local que sombreou o campo.",
            "O prefixo `this.` acessa explicitamente o atributo da instância apontada por `this`."
        ],
        "keyPoint": "`this.campo` desambigua atributo na Heap de parâmetro local na Stack."
    },
    {
        "id": "poo-cls-ce4",
        "category": "poo-classes",
        "subtopic": "2.7 Construtores",
        "statement": "Se uma classe definir um construtor parametrizado `Cliente(String nome)`, o compilador Java continua gerando automaticamente o construtor padrão sem argumentos `Cliente()`.",
        "answer": False,
        "steps": [
            "O construtor padrão sem parâmetros só é sintetizado pelo compilador quando nenhum construtor explícito foi escrito.",
            "Ao declarar `Cliente(String nome)`, chamadas a `new Cliente()` passam a exigir declaração explícita de `Cliente()`."
        ],
        "keyPoint": "Declarar qualquer construtor suprime o construtor padrão implícito."
    },
    {
        "id": "poo-cls-ce5",
        "category": "poo-classes",
        "subtopic": "2.8 Membros static",
        "statement": "Um método declarado como `static` pertence à classe e pode ser invocado sem criar nenhuma instância, razão pela qual ele não possui a referência implícita `this`.",
        "answer": True,
        "steps": [
            "Membros `static` associam-se diretamente à classe, como `Conta.getTotalContas()`.",
            "Como não existe um objeto receptor obrigatório na chamada, `this` não existe dentro de métodos `static`."
        ],
        "keyPoint": "Métodos `static` são da classe e não têm acesso a `this`."
    },
    {
        "id": "poo-cls-ce6",
        "category": "poo-classes",
        "subtopic": "2.9 Modificador final",
        "statement": "Declarar uma variável local como `final Conta c = new Conta();` impede completamente que qualquer atributo mutável interno do objeto (como `c.saldo`) tenha seu valor alterado.",
        "answer": False,
        "steps": [
            "O modificador `final` na variável `c` impede apenas reatribuir a referência (`c = outraConta;`).",
            "Os atributos internos do objeto continuam mutáveis a menos que eles mesmos sejam `final` ou devidamente encapsulados."
        ],
        "keyPoint": "`final` na referência trava o ponteiro, não os campos mutáveis do objeto."
    },
    {
        "id": "poo-cls-ce7",
        "category": "poo-classes",
        "subtopic": "2.10 Passagem de Parâmetros",
        "statement": "Em Java, quando passamos uma referência de objeto como argumento para um método, o método recebe uma cópia dessa referência: ele consegue alterar os atributos do objeto na Heap, mas reatribuir o parâmetro local (`param = new ...`) não altera a variável do chamador.",
        "answer": True,
        "steps": [
            "Java realiza exclusivamente passagem por valor (cópia do primitivo ou cópia da referência).",
            "A cópia do endereço dá acesso ao mesmo objeto na Heap, mas desconecta a variável local em caso de reatribuição."
        ],
        "keyPoint": "Java passa o valor da referência: mutações na Heap persistem, reatribuições locais não."
    },
    {
        "id": "poo-cls-ce8",
        "category": "poo-classes",
        "subtopic": "2.12 Garbage Collector",
        "statement": "Sempre que atribuímos `null` a uma referência `r1`, a JVM garante que o objeto apontado será destruído imediatamente antes mesmo de executar a próxima linha de código, independentemente de outras referências apontarem para ele.",
        "answer": False,
        "steps": [
            "Se outra referência ativa (alias) ainda apontar para o objeto, ele continua alcançável e não pode ser coletado.",
            "Além disso, o Garbage Collector executa de forma não determinística quando a JVM julgar oportuno, nunca garantido na linha imediata."
        ],
        "keyPoint": "GC depende de inalcançabilidade total e tem execução assíncrona."
    },
    {
        "id": "poo-cls-ce9",
        "category": "poo-classes",
        "subtopic": "2.13 Superclasse Object",
        "statement": "Toda classe em Java herda de `java.lang.Object`; por padrão, `equals(Object)` compara identidades de referência (`==`), devendo ser sobrescrito junto com `hashCode()` quando desejamos igualdade por conteúdo.",
        "answer": True,
        "steps": [
            "A implementação herdada de `Object.equals` resume-se a `this == obj`.",
            "Ao redefinir `equals` pelos atributos lógicos, `hashCode` deve usar os mesmos atributos para manter o contrato."
        ],
        "keyPoint": "Sobrescrever `equals` exige manter o contrato coerente com `hashCode`."
    },
    {
        "id": "poo-cls-ce10",
        "category": "poo-classes",
        "subtopic": "2.14 / 2.15 Arrays de Refs e Wrappers",
        "statement": "Ao executar `Aluno[] turma = new Aluno[10];`, a JVM cria automaticamente 10 instâncias válidas de `Aluno` prontas para receberem nome e nota sem risco de `NullPointerException`.",
        "answer": False,
        "steps": [
            "`new Aluno[10]` aloca apenas o array de 10 referências inicializadas com `null`.",
            "Acessar `turma[0].nome` antes de executar `turma[0] = new Aluno(...)` lança `NullPointerException`."
        ],
        "keyPoint": "Arrays de objetos exigem alocação em 2 etapas: array + cada elemento."
    }
]


CLASSICAL_POO2 = [
    {
        "id": "poo-cls-cl1",
        "module": "poo-classes",
        "source": "Caelum FJ-11 Cap. 4 (4.8) & Cap. 6 (6.4-6.6) — Conta Bancária com Construtores, static e Transferência",
        "title": "Conta Bancária com Numeração Automática (static), this(...) e Troca de Mensagens",
        "problem": (
            "Modele uma classe `Conta` em Java onde cada nova conta receba automaticamente um número sequencial usando um atributo `static totalContas`, "
            "suporte dois construtores encadeados com `this(...)` (apenas titular ou titular + depósito inicial), e implemente `deposita`, `saca` e `transfere(Conta destino, double valor)` "
            "sem permitir saldo negativo."
        ),
        "idea": (
            "Mantenha `static int totalContas = 0;` compartilhado na classe e incremente-o no construtor completo para gerar o `numero` único de cada instância. "
            "O construtor resumido delega via `this(titular, 0.0)`. Em `transfere`, reaproveite `this.saca(valor)` antes de chamar `destino.deposita(valor)`, "
            "mantendo um array de referências `Conta[]` no `main` (verificando `!= null`) para simular a carteira do banco."
        ),
        "code": """class Conta {
    static int totalContas = 0;
    final int numero;
    String titular;
    double saldo;

    Conta(String titular) {
        this(titular, 0.0);
    }

    Conta(String titular, double saldoInicial) {
        totalContas++;
        this.numero = totalContas;
        this.titular = titular;
        this.saldo = (saldoInicial >= 0.0) ? saldoInicial : 0.0;
    }

    void deposita(double valor) {
        if (valor > 0.0) {
            this.saldo += valor;
        }
    }

    boolean saca(double valor) {
        if (valor > 0.0 && this.saldo >= valor) {
            this.saldo -= valor;
            return true;
        }
        return false;
    }

    boolean transfere(Conta destino, double valor) {
        if (destino != null && this.saca(valor)) {
            destino.deposita(valor);
            return true;
        }
        return false;
    }

    @Override
    public String toString() {
        return "Conta #" + numero + " (" + titular + "): R$ " + saldo;
    }
}

public class Main {
    public static void main(String[] args) {
        Conta[] banco = new Conta[3];
        banco[0] = new Conta("Alice", 500.0);
        banco[1] = new Conta("Bruno");
        // banco[2] permanece null

        banco[0].transfere(banco[1], 180.0);

        for (int i = 0; i < banco.length; i++) {
            if (banco[i] != null) {
                System.out.println(banco[i]);
            }
        }
        System.out.println("Total criadas: " + Conta.totalContas);
    }
}""",
        "trace": (
            "• Criação: `banco` nasce com 3 referências `null` na Heap.\n"
            "• `banco[0] = new Conta(\"Alice\", 500.0)`: `totalContas` vira `1`, `numero=1`, `saldo=500.0`.\n"
            "• `banco[1] = new Conta(\"Bruno\")`: `this(\"Bruno\", 0.0)` delega ao construtor completo -> `totalContas=2`, `numero=2`, `saldo=0.0`.\n"
            "• `banco[0].transfere(banco[1], 180.0)`: `saca(180)` aprova (`saldo=320.0`) e `banco[1].deposita(180)` atualiza para `180.0`.\n"
            "• Laço ignora `banco[2] == null` evitando `NullPointerException` e imprime as 2 contas + `Total criadas: 2`."
        )
    },
    {
        "id": "poo-cls-cl2",
        "module": "poo-classes",
        "source": "Deitel Cap. 8 (8.4, 8.13) & Javanotes Cap. 5 (5.3.2) — Tipo Valor Imutável com Contrato Object",
        "title": "Classe Imutável Ponto2D com final, toString(), equals() e hashCode()",
        "problem": (
            "Projete uma classe imutável `Ponto2D` para representar coordenadas inteiras `(x, y)` no plano cartesiano. "
            "Garanta que instâncias nunca mudem após criadas, implemente o método `deslocar(int dx, int dy)` retornando um novo `Ponto2D`, "
            "e sobrescreva `toString()`, `equals(Object)` e `hashCode()` para que dois pontos com mesmas coordenadas sejam logicamente iguais."
        ),
        "idea": (
            "Declare os atributos `final int x` e `final int y` inicializados exclusivamente no construtor. Em vez de modificar o objeto atual em `deslocar`, "
            "retorne `new Ponto2D(this.x + dx, this.y + dy)` (preservando referências antigas de aliasing com segurança). "
            "Em `equals(Object)`, valide `this == obj`, `obj instanceof Ponto2D` e compare `x` e `y`, mantendo `hashCode()` consistente via `Objects.hash(x, y)`."
        ),
        "code": """import java.util.Objects;

class Ponto2D {
    final int x;
    final int y;

    Ponto2D() {
        this(0, 0);
    }

    Ponto2D(int x, int y) {
        this.x = x;
        this.y = y;
    }

    Ponto2D deslocar(int dx, int dy) {
        return new Ponto2D(this.x + dx, this.y + dy);
    }

    @Override
    public String toString() {
        return "(" + x + ", " + y + ")";
    }

    @Override
    public boolean equals(Object obj) {
        if (this == obj) return true;
        if (!(obj instanceof Ponto2D)) return false;
        Ponto2D outro = (Ponto2D) obj;
        return this.x == outro.x && this.y == outro.y;
    }

    @Override
    public int hashCode() {
        return Objects.hash(x, y);
    }
}

public class Main {
    public static void main(String[] args) {
        Ponto2D p1 = new Ponto2D(2, 3);
        Ponto2D p2 = p1.deslocar(4, -1); // (6, 2)
        Ponto2D p3 = new Ponto2D(6, 2);

        System.out.println("p1=" + p1 + " p2=" + p2);
        System.out.println("p2 == p3 ? " + (p2 == p3));
        System.out.println("p2.equals(p3) ? " + p2.equals(p3));
    }
}""",
        "trace": (
            "• `p1 = new Ponto2D(2, 3)`: objeto imutável em Heap₁ com `x=2, y=3`.\n"
            "• `p2 = p1.deslocar(4, -1)`: `p1` permanece `(2, 3)`; novo objeto criado em Heap₂ com `(6, 2)`.\n"
            "• `p3 = new Ponto2D(6, 2)`: terceiro objeto criado em Heap₃ com `(6, 2)`.\n"
            "• `p2 == p3` resulta `false` (endereços Heap₂ ≠ Heap₃); `p2.equals(p3)` resulta `true` e `p2.hashCode() == p3.hashCode()`."
        )
    }
]


SIMULADO_POO2 = {
    "id": "poo-sim-2",
    "title": "Simulado Oficial POO 02 — Classes, Referências na Heap e Construtores",
    "subtitle": "Abstração, atributos default na Heap, métodos e mensagens, Stack x Heap, aliasing, this, construtores, static, final, passagem por valor, package, GC, Object, arrays de referências, wrappers e enum.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "poo-s2-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Atributos na Heap vs. Variáveis Locais na Stack",
            "prompt": "<p>Ao criar um objeto <code>Conta c = new Conta();</code> cujos atributos não receberam valor explícito, qual combinação de valores padrão ocorre na Heap?</p>",
            "code": "class Conta {\n    int numero;\n    double saldo;\n    boolean especial;\n    String titular;\n}",
            "options": [
                "0, 0.0, false e null",
                "0, 0.0, false e \"\"",
                "lixo de memória, 0.0, false e null",
                "1, 0.0, true e null",
                "Erro de compilação por ausência de construtor explícito"
            ],
            "correct": 0,
            "explanations": [
                "Correta! A JVM inicializa campos na Heap com 0, 0.0, false e null.",
                "Incorreta: String é referência e começa em null, nunca em string vazia.",
                "Incorreta: lixo de memória acontece em C (malloc), não em Java (new).",
                "Incorreta: número e booleano começam respectivamente em 0 e false.",
                "Incorreta: o compilador gera o construtor padrão quando nenhum construtor é escrito."
            ]
        },
        {
            "id": "poo-s2-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Operador new, Stack e Heap",
            "prompt": "<p>Em comparação direta com ATP (C), qual afirmativa descreve <strong>corretamente</strong> o papel de <code>Conta c = new Conta();</code> em Java?</p>",
            "code": "",
            "options": [
                "Aloca o objeto inteiro na Stack e exige chamar free(c) ao fim do método.",
                "Cria a referência c na Stack, aloca e zera o objeto na Heap (como calloc + construtor) e delega a liberação futura ao Garbage Collector.",
                "Permite fazer c++ para avançar para o próximo objeto da Heap.",
                "Cria apenas um alias para a classe sem reservar memória na Heap.",
                "Deixa os atributos com lixo de memória até serem atribuídos."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: objetos em Java ficam na Heap e não existe free() manual.",
                "Correta! Resume Stack (referência), Heap (objeto zerado + construtor) e GC.",
                "Incorreta: Java não permite aritmética de ponteiros em referências.",
                "Incorreta: o operador new sempre aloca uma nova instância na Heap.",
                "Incorreta: campos de instância na Heap sempre recebem valores padrão antes do construtor."
            ]
        },
        {
            "id": "poo-s2-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Aliasing e operador ==",
            "prompt": "<p>Considere <code>Conta c1 = new Conta(); c1.saldo = 200; Conta c2 = c1; c2.saldo = 50; Conta c3 = new Conta(); c3.saldo = 50;</code>. Quais são os valores de <code>c1.saldo</code>, <code>c1 == c2</code> e <code>c1 == c3</code>?</p>",
            "code": "",
            "options": [
                "200.0, false, false",
                "50.0, true, true",
                "50.0, true, false",
                "200.0, true, false",
                "50.0, false, true"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: c2 = c1 gera aliasing, portanto c2.saldo = 50 altera c1.saldo.",
                "Incorreta: c3 foi criado com outro new, então c1 == c3 é false.",
                "Correta! c1 e c2 apontam para o mesmo objeto (saldo 50.0, == true), diferente de c3 (== false).",
                "Incorreta: c1.saldo não permanece 200.0 após c2.saldo = 50.",
                "Incorreta: c1 e c2 têm o mesmo endereço, não c1 e c3."
            ]
        },
        {
            "id": "poo-s2-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Desambiguação com this",
            "prompt": "<p>O que acontece se um construtor <code>Aluno(String nome)</code> escrever apenas <code>nome = nome;</code> sem o prefixo <code>this.</code>?</p>",
            "code": "",
            "options": [
                "O compilador infere automaticamente que o lado esquerdo é o atributo da Heap.",
                "A JVM copia o parâmetro para todas as instâncias static da classe.",
                "O programa lança NullPointerException durante a execução do construtor.",
                "O compilador transforma a atribuição em chamada recursiva de construtor.",
                "O código atribui o parâmetro a si mesmo na Stack e o atributo da instância permanece null."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: sem this., o escopo local do parâmetro sombreia o atributo.",
                "Incorreta: não envolve membros static.",
                "Incorreta: atribuir uma referência a si mesma não lança NPE.",
                "Incorreta: atribuição simples não invoca construtores.",
                "Correta! Ambos os lados referem-se ao parâmetro, deixando o campo na Heap intacto (null)."
            ]
        },
        {
            "id": "poo-s2-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Construtores e encadeamento this(...)",
            "prompt": "<p>Sobre construtores e encadeamento com <code>this(...)</code> em Java, qual afirmação é <strong>FALSA</strong>?</p>",
            "code": "",
            "options": [
                "Um construtor deve ter exatamente o mesmo nome da classe e não possui tipo de retorno (nem void).",
                "A chamada this(...) deve ser a primeira instrução executável dentro do construtor.",
                "Ao definir um construtor parametrizado, o construtor padrão sem parâmetros deixa de ser gerado automaticamente.",
                "Colocar void antes do nome do construtor mantém seu funcionamento normal como construtor, apenas sem retornar nada.",
                "É possível ter um construtor de 1 parâmetro delegando para um construtor de 2 parâmetros via this(arg, 0.0)."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta (afirmação verdadeira): construtores não têm tipo de retorno e levam o nome da classe.",
                "Incorreta (afirmação verdadeira): this(...) precisa estar na primeira linha do construtor.",
                "Incorreta (afirmação verdadeira): o padrão implícito só existe se nenhum construtor for declarado.",
                "Correta (afirmação FALSA)! Colocar void transforma o bloco em um método comum, e não mais em um construtor.",
                "Incorreta (afirmação verdadeira): delegação entre construtores evita duplicação de código."
            ]
        },
        {
            "id": "poo-s2-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Membros static e contexto estático",
            "prompt": "<p>Por que o código abaixo falha ao compilar na linha marcada?</p>",
            "code": "class Banco {\n    int agencia = 10;\n    static void mostrar() {\n        System.out.println(agencia); // linha com erro\n    }\n}",
            "options": [
                "Porque static não pode imprimir números inteiros.",
                "Porque agencia não foi marcada como final.",
                "Porque métodos static não possuem referência this para acessar atributos de instância diretamente.",
                "Porque a classe Banco não possui método main.",
                "Porque variáveis de instância não podem ser inicializadas na declaração."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: println aceita inteiros em qualquer método.",
                "Incorreta: final não é exigido para acesso em métodos.",
                "Correta! Um método static pertence à classe e não sabe a qual instância agencia pertence.",
                "Incorreta: classes auxiliares não precisam de main para compilar.",
                "Incorreta: inicializar atributos na declaração é válido em Java."
            ]
        },
        {
            "id": "poo-s2-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Passagem de parâmetros em Java",
            "prompt": "<p>Considere um método <code>void redefinir(Conta c)</code> que executa <code>c.saldo = 10; c = new Conta(); c.saldo = 99;</code>. Se o <code>main</code> cria <code>Conta x = new Conta(); x.saldo = 500;</code> e chama <code>redefinir(x);</code>, qual será <code>x.saldo</code> após o retorno?</p>",
            "code": "",
            "options": [
                "500",
                "10",
                "99",
                "0",
                "NullPointerException"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: antes de reatribuir c, a linha c.saldo = 10 alterou o objeto original na Heap.",
                "Correta! c.saldo = 10 modificou o objeto de x; c = new Conta() mudou apenas o parâmetro local c.",
                "Incorreta: 99 foi gravado apenas no novo objeto apontado localmente por c.",
                "Incorreta: o objeto teve saldo alterado para 10.",
                "Incorreta: x não é null."
            ]
        },
        {
            "id": "poo-s2-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Garbage Collector e alcançabilidade",
            "prompt": "<p>Analise: <code>Conta a = new Conta(); Conta b = new Conta(); Conta c = b; a = null; b = null;</code>. Após essas 5 instruções, qual é a situação dos dois objetos criados?</p>",
            "code": "",
            "options": [
                "Apenas o 1º objeto está elegível para o Garbage Collector; o 2º continua alcançável através de c.",
                "Ambos os objetos estão elegíveis para o Garbage Collector.",
                "Apenas o 2º objeto está elegível para o Garbage Collector.",
                "Nenhum dos dois objetos está elegível para o Garbage Collector.",
                "Ocorre double-free em tempo de execução."
            ],
            "correct": 0,
            "explanations": [
                "Correta! O 1º objeto perdeu sua única referência (a = null), mas o 2º segue vivo via c.",
                "Incorreta: c ainda aponta para o 2º objeto.",
                "Incorreta: b = null não afeta c; quem perdeu toda referência foi o 1º objeto.",
                "Incorreta: o 1º objeto não possui mais nenhuma referência ativa.",
                "Incorreta: Java não possui free manual nem double-free."
            ]
        },
        {
            "id": "poo-s2-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Contrato Object (toString, equals e hashCode)",
            "prompt": "<p>Ao sobrescrever <code>equals</code> em uma classe <code>Produto</code> comparando pelo campo <code>codigo</code>, qual assinatura e regra devem ser seguidas?</p>",
            "code": "",
            "options": [
                "public boolean equals(Produto p) sem precisar mexer em hashCode.",
                "public int equals(Object o) retornando 0 ou 1.",
                "Não é possível sobrescrever equals porque Object é final.",
                "static boolean equals(Produto a, Produto b).",
                "public boolean equals(Object o) e sobrescrever hashCode() usando o mesmo campo codigo."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: equals(Produto) sobrecarrega em vez de sobrescrever equals(Object), além de quebrar o contrato de hashCode.",
                "Incorreta: o tipo de retorno obrigatório de equals é boolean.",
                "Incorreta: Object não é final; suas classes filhas herdam e sobrescrevem seus métodos.",
                "Incorreta: métodos de instância de Object não podem ser sobrescritos como static.",
                "Correta! Mantém a assinatura exata de Object e garante consistência com hashCode()."
            ]
        },
        {
            "id": "poo-s2-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Arrays de referências e Wrappers",
            "prompt": "<p>Assinale a alternativa que apresenta um comportamento <strong>CORRETO</strong> envolvendo arrays de objetos ou classes Wrappers em Java.</p>",
            "code": "",
            "options": [
                "Executar Conta[] v = new Conta[3]; já instancia 3 objetos Conta prontos na Heap.",
                "Comparar dois Integer de valor 500 com == garante true pelo cache interno da JVM.",
                "Um enum em Java nunca pode possuir atributos nem construtor.",
                "Em Conta[] v = new Conta[3]; cada posição nasce null (gerando NullPointerException se acessada antes de new Conta()), e Integer fora de -128..127 deve ser comparado com .equals().",
                "Autoboxing impede converter um Integer de volta para int primitivo."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: new Conta[3] cria 3 referências null, sem instanciar nenhuma Conta.",
                "Incorreta: o cache padrão de Integer cobre apenas o intervalo -128..127.",
                "Incorreta: enums em Java são classes completas que suportam atributos, construtores privados e métodos.",
                "Correta! Combina com precisão a alocação em 2 etapas de arrays de referências e o cuidado com Wrappers.",
                "Incorreta: o unboxing converte Integer para int automaticamente."
            ]
        },
        {
            "id": "poo-s2-q11",
            "part": 2,
            "type": "trace",
            "points": 1.0,
            "title": "Teste de mesa: Aliasing, transferência e passagem de referência",
            "prompt": "<p>Execute manualmente o programa Java abaixo, informe a saída exata no console e explique o estado das referências na Stack e dos objetos na Heap.</p>",
            "code": (
                "class Conta {\n"
                "    double saldo;\n"
                "    Conta(double saldo) { this.saldo = saldo; }\n"
                "    void deposita(double v) { this.saldo += v; }\n"
                "    boolean saca(double v) {\n"
                "        if (this.saldo >= v) { this.saldo -= v; return true; }\n"
                "        return false;\n"
                "    }\n"
                "    boolean transfere(Conta dest, double v) {\n"
                "        if (this.saca(v)) { dest.deposita(v); return true; }\n"
                "        return false;\n"
                "    }\n"
                "}\n"
                "public class Main {\n"
                "    static void resetar(Conta p) {\n"
                "        p.deposita(20.0);\n"
                "        p = new Conta(999.0);\n"
                "    }\n"
                "    public static void main(String[] args) {\n"
                "        Conta c1 = new Conta(100.0);\n"
                "        Conta c2 = c1;\n"
                "        Conta c3 = new Conta(50.0);\n"
                "        c2.transfere(c3, 40.0);\n"
                "        resetar(c1);\n"
                "        System.out.println((int) c1.saldo + \" \" + (int) c3.saldo + \" \" + (c1 == c2));\n"
                "    }\n"
                "}"
            ),
            "partAPrompt": "Parte A (0,6 pt): Qual é a saída exata impressa no console (stdout)?",
            "partAPoints": 0.6,
            "expectedOutput": "80 90 true\n",
            "partBPrompt": "Parte B (0,4 pt): Explique o papel do aliasing entre c1 e c2, o efeito da transferência para c3 e por que o objeto de saldo 999.0 em resetar(c1) não altera c1.",
            "partBPoints": 0.4,
            "partBKeywords": ["aliasing", "c2", "mesmo", "80", "90", "true", "valor", "999"],
            "partBModel": "c2 = c1 cria aliasing para o objeto de saldo 100.0. c2.transfere(c3, 40.0) reduz esse objeto para 60.0 e aumenta c3 para 90.0. Depois, resetar(c1) recebe cópia da referência em p: p.deposita(20.0) eleva o mesmo objeto de c1/c2 para 80.0, mas p = new Conta(999.0) redireciona apenas a variável local p. Logo c1.saldo é 80, c3.saldo é 90 e c1 == c2 é true.",
            "traceSteps": [
                {"line": 20, "vars": {"c1": "ObjA(100.0)"}, "note": "new Conta(100.0) cria ObjA na Heap."},
                {"line": 21, "vars": {"c1": "ObjA", "c2": "ObjA"}, "note": "c2 = c1 cria aliasing apontando para ObjA."},
                {"line": 22, "vars": {"c3": "ObjB(50.0)"}, "note": "new Conta(50.0) cria ObjB na Heap."},
                {"line": 23, "vars": {"ObjA.saldo": "60.0", "ObjB.saldo": "90.0"}, "note": "c2.transfere(c3, 40) debita ObjA (60.0) e credita ObjB (90.0)."},
                {"line": 16, "vars": {"p": "ObjA", "ObjA.saldo": "80.0"}, "note": "Dentro de resetar(c1), p.deposita(20) altera ObjA para 80.0."},
                {"line": 17, "vars": {"p": "ObjC(999.0)", "c1": "ObjA(80.0)"}, "note": "p = new Conta(999.0) redireciona só o parâmetro local p; c1 segue em ObjA."},
                {"line": 25, "vars": {"stdout": "80 90 true"}, "note": "Imprime '80 90 true'."}
            ]
        },
        {
            "id": "poo-s2-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: Construtor, this, static e Array de Referências",
            "prompt": "<p>O código Java abaixo possui <strong>4 bugs</strong> relacionados a construtores, <code>this</code>, contexto <code>static</code> e arrays de objetos. Indique o número de cada linha errada e sua correção.</p>",
            "numberedCode": [
                "class Conta {",
                "    int numero;",
                "    double saldo;",
                "    void Conta(int numero, double saldo) {",
                "        numero = numero;",
                "        this.saldo = saldo;",
                "    }",
                "    static void imprimirSaldo() {",
                "        System.out.println(this.saldo);",
                "    }",
                "}",
                "public class Main {",
                "    public static void main(String[] args) {",
                "        Conta[] lista = new Conta[2];",
                "        lista[0].numero = 10;",
                "        System.out.println(lista[0].numero);",
                "    }",
                "}"
            ],
            "bugs": [
                {
                    "line": 4,
                    "altLines": [],
                    "problem": "O construtor foi declarado com tipo de retorno `void` (`void Conta(...)`), tornando-se um método comum e impedindo sua chamada via `new Conta(10, 100.0)`.",
                    "explanation": "O construtor tem tipo de retorno `void` (`void Conta(...)`). Remover `void` para declarar `Conta(int numero, double saldo)`.",
                    "fix": "Conta(int numero, double saldo) {",
                    "keywords": ["void", "construtor", "retorno"]
                },
                {
                    "line": 5,
                    "altLines": [],
                    "problem": "Sombreamento sem `this`: `numero = numero;` atribui o parâmetro a ele mesmo e deixa `this.numero` zerado na Heap.",
                    "explanation": "Sombreamento em `numero = numero;`. Corrigir para `this.numero = numero;`.",
                    "fix": "this.numero = numero;",
                    "keywords": ["this.numero", "this", "sombreamento", "numero"]
                },
                {
                    "line": 9,
                    "altLines": [8],
                    "problem": "Uso de `this.saldo` dentro de método `static` (`imprimirSaldo`): métodos estáticos pertencem à classe e não possuem referência `this`.",
                    "explanation": "Acesso a `this.saldo` em método `static`. Remover `static` do método (ou receber `Conta c` por parâmetro e imprimir `c.saldo`).",
                    "fix": "void imprimirSaldo() { System.out.println(this.saldo); }",
                    "keywords": ["static", "this", "instancia", "saldo"]
                },
                {
                    "line": 15,
                    "altLines": [14],
                    "problem": "`NullPointerException`: `new Conta[2]` cria apenas referências `null`; é preciso instanciar `lista[0] = new Conta(10, 0.0);` antes de acessar `lista[0].numero`.",
                    "explanation": "`lista[0]` ainda vale `null` após `new Conta[2]`, causando `NullPointerException`. Instanciar `lista[0] = new Conta(10, 0.0);` antes do acesso.",
                    "fix": "lista[0] = new Conta(10, 0.0);",
                    "keywords": ["null", "new conta", "nullpointer", "instanciar", "lista[0]"]
                }
            ]
        },
        {
            "id": "poo-s2-q13",
            "part": 2,
            "type": "step_code",
            "points": 1.0,
            "title": "Implementação Guiada: Conta com Construtor, static e Transferência",
            "prompt": "<p>Responda à pergunta teórica da Parte A e complete o programa em Java na Parte B.</p>",
            "partAPrompt": "Parte A (0,4 pt): Explique a diferença entre um atributo de instância (como `saldo`) e um atributo `static` (como `totalContas`), e diga o que acontece quando executamos `Conta b = a;`.",
            "partAPoints": 0.4,
            "partAKeywords": ["instancia", "static", "compartilhado", "referencia", "aliasing", "mesmo"],
            "partAModel": "Um atributo de instância existe em cada objeto alocado na Heap com valor próprio, enquanto um atributo static existe em cópia única na classe, compartilhada por todas as instâncias. Já `Conta b = a;` copia apenas o endereço da referência (aliasing), fazendo `a` e `b` apontarem para o mesmo objeto na Heap.",
            "partBPrompt": "Parte B (0,6 pt): Complete a classe `Conta` (com `static int totalContas`, `int numero`, `double saldo` e construtor `Conta(double saldoInicial)` que incrementa `totalContas` e define `numero = totalContas`) e o método `main`: leia dois saldos iniciais (`s1` e `s2`) e um valor de transferência `v` usando `Scanner` (com `Locale.US`). Crie `c1` e `c2`, tente executar `c1.transfere(c2, v)` e imprima exatamente `OK:<true|false> | C1:#<num1>=<saldo1> | C2:#<num2>=<saldo2> | Total:<totalContas>` usando `Locale.US` com 1 casa decimal nos saldos.",
            "partBPoints": 0.6,
            "ioExample": "Entrada:\n500.0 100.0 150.0\n\nSaída:\nOK:true | C1:#1=350.0 | C2:#2=250.0 | Total:2",
            "starter": (
                "import java.util.Locale;\n"
                "import java.util.Scanner;\n\n"
                "class Conta {\n"
                "    static int totalContas = 0;\n"
                "    int numero;\n"
                "    double saldo;\n\n"
                "    Conta(double saldoInicial) {\n"
                "        // Incremente totalContas, defina this.numero e this.saldo\n"
                "    }\n\n"
                "    boolean saca(double valor) {\n"
                "        // Retorne true se valor > 0 e saldo >= valor\n"
                "        return false;\n"
                "    }\n\n"
                "    void deposita(double valor) {\n"
                "        if (valor > 0) this.saldo += valor;\n"
                "    }\n\n"
                "    boolean transfere(Conta destino, double valor) {\n"
                "        // Reutilize saca e deposita\n"
                "        return false;\n"
                "    }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        sc.useLocale(Locale.US);\n"
                "        double s1 = sc.nextDouble();\n"
                "        double s2 = sc.nextDouble();\n"
                "        double v = sc.nextDouble();\n"
                "        // Crie c1 e c2, chame c1.transfere(c2, v) e imprima no formato pedido\n"
                "        sc.close();\n"
                "    }\n"
                "}\n"
            ),
            "tests": [
                {"in": "500.0 100.0 150.0\n", "out": "OK:true | C1:#1=350.0 | C2:#2=250.0 | Total:2\n"},
                {"in": "80.0 200.0 120.0\n", "out": "OK:false | C1:#1=80.0 | C2:#2=200.0 | Total:2\n"},
                {"in": "300.0 0.0 300.0\n", "out": "OK:true | C1:#1=0.0 | C2:#2=300.0 | Total:2\n"}
            ],
            "modelCode": (
                "import java.util.Locale;\n"
                "import java.util.Scanner;\n\n"
                "class Conta {\n"
                "    static int totalContas = 0;\n"
                "    int numero;\n"
                "    double saldo;\n\n"
                "    Conta(double saldoInicial) {\n"
                "        totalContas++;\n"
                "        this.numero = totalContas;\n"
                "        this.saldo = (saldoInicial >= 0.0) ? saldoInicial : 0.0;\n"
                "    }\n\n"
                "    boolean saca(double valor) {\n"
                "        if (valor > 0.0 && this.saldo >= valor) {\n"
                "            this.saldo -= valor;\n"
                "            return true;\n"
                "        }\n"
                "        return false;\n"
                "    }\n\n"
                "    void deposita(double valor) {\n"
                "        if (valor > 0.0) {\n"
                "            this.saldo += valor;\n"
                "        }\n"
                "    }\n\n"
                "    boolean transfere(Conta destino, double valor) {\n"
                "        if (destino != null && this.saca(valor)) {\n"
                "            destino.deposita(valor);\n"
                "            return true;\n"
                "        }\n"
                "        return false;\n"
                "    }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        sc.useLocale(Locale.US);\n"
                "        double s1 = sc.nextDouble();\n"
                "        double s2 = sc.nextDouble();\n"
                "        double v = sc.nextDouble();\n"
                "        Conta c1 = new Conta(s1);\n"
                "        Conta c2 = new Conta(s2);\n"
                "        boolean ok = c1.transfere(c2, v);\n"
                "        System.out.printf(Locale.US, \"OK:%b | C1:#%d=%.1f | C2:#%d=%.1f | Total:%d%n\", ok, c1.numero, c1.saldo, c2.numero, c2.saldo, Conta.totalContas);\n"
                "        sc.close();\n"
                "    }\n"
                "}\n"
            ),
            "solutionNote": "totalContas gera numeração sequencial única (#1 e #2), this.saca(v) protege o saldo antes de destino.deposita(v) e Locale.US garante ponto decimal padrão."
        },
        {
            "id": "poo-s2-q14",
            "part": 2,
            "type": "code",
            "points": 2.0,
            "title": "Problema Completo: Carteira de Contas (Array de Referências + equals + toString)",
            "prompt": (
                "<p>Escreva um programa Java com uma classe <code>Conta</code> e uma classe pública <code>Main</code> seguindo as especificações:</p>"
                "<ol>"
                "<li>A classe <code>Conta</code> possui atributos <code>int numero</code> e <code>double saldo</code>, construtor <code>Conta(int numero, double saldo)</code>, "
                "método <code>toString()</code> retornando <code>\"#&lt;numero&gt;:&lt;saldo com 2 casas&gt;\"</code> (use <code>Locale.US</code>), e sobrescreve <code>equals(Object obj)</code> comparando apenas <code>numero</code>.</li>"
                "<li>No <code>main</code>, leia um inteiro <code>n</code> (1 &lt;= n &lt;= 20) e aloque um array <code>Conta[] carteira = new Conta[n];</code>.</li>"
                "<li>Leia <code>n</code> pares <code>numero saldo</code> e instancie cada posição <code>carteira[i] = new Conta(num, sal);</code> apenas quando <code>sal &gt;= 0</code> (se <code>sal &lt; 0</code>, deixe <code>carteira[i]</code> como <code>null</code>).</li>"
                "<li>Por fim, leia um inteiro <code>alvo</code>, crie um objeto temporário <code>Conta busca = new Conta(alvo, 0.0);</code> e percorra <code>carteira</code> verificando <code>carteira[i] != null</code>: "
                "some os saldos de todas as contas válidas e verifique se existe alguma conta onde <code>carteira[i].equals(busca)</code> (guardando a referência encontrada).</li>"
                "<li>Imprima exatamente uma linha: <code>Validas:&lt;qtd&gt; | Soma:&lt;soma com 2 casas&gt; | Busca:&lt;toString da encontrada ou Nao encontrada&gt;</code> seguido de quebra de linha.</li>"
                "</ol>"
            ),
            "ioExample": "Entrada:\n3\n101 250.50\n102 -10.00\n103 149.50\n103\n\nSaída:\nValidas:2 | Soma:400.00 | Busca:#103:149.50",
            "starter": (
                "import java.util.Locale;\n"
                "import java.util.Scanner;\n\n"
                "class Conta {\n"
                "    int numero;\n"
                "    double saldo;\n\n"
                "    Conta(int numero, double saldo) {\n"
                "        this.numero = numero;\n"
                "        this.saldo = saldo;\n"
                "    }\n\n"
                "    @Override\n"
                "    public String toString() {\n"
                "        return String.format(Locale.US, \"#%d:%.2f\", numero, saldo);\n"
                "    }\n\n"
                "    @Override\n"
                "    public boolean equals(Object obj) {\n"
                "        // Compare numero apos checar this == obj e instanceof Conta\n"
                "        return false;\n"
                "    }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        sc.useLocale(Locale.US);\n"
                "        int n = sc.nextInt();\n"
                "        Conta[] carteira = new Conta[n];\n"
                "        // Leia os n pares, popule apenas sal >= 0, leia alvo e imprima o resumo\n"
                "        sc.close();\n"
                "    }\n"
                "}\n"
            ),
            "tests": [
                {"in": "3\n101 250.50\n102 -10.00\n103 149.50\n103\n", "out": "Validas:2 | Soma:400.00 | Busca:#103:149.50\n"},
                {"in": "2\n10 100.00\n20 50.25\n99\n", "out": "Validas:2 | Soma:150.25 | Busca:Nao encontrada\n"},
                {"in": "2\n55 -5.00\n77 300.00\n55\n", "out": "Validas:1 | Soma:300.00 | Busca:Nao encontrada\n"}
            ],
            "modelCode": (
                "import java.util.Locale;\n"
                "import java.util.Scanner;\n\n"
                "class Conta {\n"
                "    int numero;\n"
                "    double saldo;\n\n"
                "    Conta(int numero, double saldo) {\n"
                "        this.numero = numero;\n"
                "        this.saldo = saldo;\n"
                "    }\n\n"
                "    @Override\n"
                "    public String toString() {\n"
                "        return String.format(Locale.US, \"#%d:%.2f\", numero, saldo);\n"
                "    }\n\n"
                "    @Override\n"
                "    public boolean equals(Object obj) {\n"
                "        if (this == obj) return true;\n"
                "        if (!(obj instanceof Conta)) return false;\n"
                "        Conta outra = (Conta) obj;\n"
                "        return this.numero == outra.numero;\n"
                "    }\n\n"
                "    @Override\n"
                "    public int hashCode() {\n"
                "        return numero;\n"
                "    }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        sc.useLocale(Locale.US);\n"
                "        int n = sc.nextInt();\n"
                "        Conta[] carteira = new Conta[n];\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            int num = sc.nextInt();\n"
                "            double sal = sc.nextDouble();\n"
                "            if (sal >= 0.0) {\n"
                "                carteira[i] = new Conta(num, sal);\n"
                "            }\n"
                "        }\n"
                "        int alvo = sc.nextInt();\n"
                "        Conta busca = new Conta(alvo, 0.0);\n"
                "        int validas = 0;\n"
                "        double soma = 0.0;\n"
                "        Conta encontrada = null;\n"
                "        for (int i = 0; i < carteira.length; i++) {\n"
                "            if (carteira[i] != null) {\n"
                "                validas++;\n"
                "                soma += carteira[i].saldo;\n"
                "                if (encontrada == null && carteira[i].equals(busca)) {\n"
                "                    encontrada = carteira[i];\n"
                "                }\n"
                "            }\n"
                "        }\n"
                "        String buscaTxt = (encontrada != null) ? encontrada.toString() : \"Nao encontrada\";\n"
                "        System.out.printf(Locale.US, \"Validas:%d | Soma:%.2f | Busca:%s%n\", validas, soma, buscaTxt);\n"
                "        sc.close();\n"
                "    }\n"
                "}\n"
            ),
            "solutionNote": "O array de referências inicia com posições null; a guarda carteira[i] != null evita NullPointerException ao somar saldos e ao comparar via equals(busca)."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo poo-classes."""
    return {
        "topics": TOPICS_POO2,
        "mcqs": MCQ_POO2,
        "certo_errado": CERTO_ERRADO_POO2,
        "classical": CLASSICAL_POO2,
        "simulado": SIMULADO_POO2,
    }
