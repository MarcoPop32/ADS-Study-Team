"""Módulo 3 de POO I — Encapsulamento, Invariantes e Relacionamentos UML."""
from __future__ import annotations


TOPICS_POO3 = [
    {
        "id": "poo-3-1",
        "num": "3.1",
        "title": "Conceito de Encapsulamento e Ocultamento de Informação",
        "pdfRef": "Caelum Cap. 6 (6.2, pp. 70-72); Deitel Cap. 1 (1.5.7, p. 44)",
        "summary": "Compreenda o encapsulamento como a união entre dados e métodos por trás de uma interface pública estável, escondendo detalhes internos sujeitos a mudança.",
        "conceptHtml": (
            "<p><strong>Encapsulamento</strong> é o mecanismo de reunir atributos (dados) e métodos (comportamento) dentro de uma classe, expondo apenas o necessário "
            "para o código cliente e ocultando como o estado é armazenado e atualizado internamente (<em>information hiding</em>).</p>"
            "<p><strong>Analogia:</strong> Ao dirigir um carro ou usar um caixa eletrônico, você interage com botões e pedais padronizados (a <em>interface pública</em>). "
            "O fabricante pode trocar o sistema de injeção eletrônica ou o algoritmo interno de contagem de cédulas sem que você precise aprender tudo de novo.</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> Assim como em Banco de Dados separamos o modelo lógico visível às aplicações da organização física em páginas e índices, "
            "em POO ocultamos a estrutura interna da classe por trás de operações bem definidas — que no Diagrama de Classes UML aparecem com visibilidade privada (<code>-</code>) para dados e pública (<code>+</code>) para o contrato.</p>"
        ),
        "language": "java",
        "code": """public class ContaBancaria {
    private String titular;
    private double saldo; // Oculto: cliente nao altera diretamente

    public ContaBancaria(String titular, double saldoInicial) {
        this.titular = titular;
        this.saldo = (saldoInicial >= 0) ? saldoInicial : 0.0;
    }

    public void depositar(double valor) {
        if (valor > 0) {
            this.saldo += valor;
        }
    }

    public boolean sacar(double valor) {
        if (valor > 0 && valor <= this.saldo) {
            this.saldo -= valor;
            return true;
        }
        return false;
    }

    public double getSaldo() {
        return this.saldo;
    }
}""",
        "logicSteps": [
            "O campo saldo é declarado como private, impedindo atribuições diretas externas como conta.saldo = -500.",
            "Os métodos públicos depositar, sacar e getSaldo formam o contrato seguro de interação com o objeto.",
            "Se amanhã o saldo passar a ser armazenado em centavos (long saldoCentavos), a assinatura pública continua idêntica para quem usa a classe."
        ],
        "pitfall": (
            "Achar que encapsular significa apenas colocar <code>private</code> nos atributos e gerar getters e setters automáticos sem regra alguma. "
            "Se qualquer pessoa pode chamar <code>setSaldo(-999)</code> sem validação, o ocultamento de informação foi violado na prática."
        ),
        "memoryDiagram": {
            "caption": "Na Heap, o objeto ContaBancaria protege seus campos privados; o cliente na Stack só enxerga a referência e os métodos públicos.",
            "cells": [
                {"idx": 0, "addr": "Stack", "val": "ref -> 0x3A10", "tag": "ContaBancaria c (cliente)"},
                {"idx": 1, "addr": "0x3A10.titular", "val": "\"Ana\"", "tag": "private String (oculto)"},
                {"idx": 2, "addr": "0x3A10.saldo", "val": "500.0", "tag": "private double (oculto)"},
                {"idx": 3, "addr": "Contrato +", "val": "depositar / sacar", "tag": "Interface pública"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-1",
                "tabLabel": "Contrato Encapsulado",
                "badge": "1D • Encapsulamento",
                "title": "Proteção de estado via interface pública",
                "desc": "Acompanhe a criação da conta, uma tentativa de saque inválido bloqueada e um depósito válido.",
                "kind": "1d",
                "codeLines": [
                    "ContaBancaria c = new ContaBancaria(\"Ana\", 200.0);",
                    "boolean ok = c.sacar(350.0);",
                    "c.depositar(100.0);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"c": "0x3A10", "c.saldo": "200.0"},
                        "note": "Construtor inicializa titular=\"Ana\" e saldo=200.0 de forma consistente.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "c", "val": "0x3A10", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Heap", "label": "saldo", "val": "200.0", "active": True, "ptrs": ["c"]},
                            {"idx": 2, "addr": "Heap", "label": "ok", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"c": "0x3A10", "ok": "false", "c.saldo": "200.0"},
                        "note": "sacar(350.0) verifica valor <= saldo (350 <= 200 é falso) e rejeita sem corromper o saldo.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "c", "val": "0x3A10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Heap", "label": "saldo", "val": "200.0", "active": True, "ptrs": ["c"]},
                            {"idx": 2, "addr": "Stack", "label": "ok", "val": "false", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"c": "0x3A10", "ok": "false", "c.saldo": "300.0"},
                        "note": "depositar(100.0) passa na guarda (valor > 0) e atualiza o campo privado para 300.0.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "c", "val": "0x3A10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Heap", "label": "saldo", "val": "300.0", "active": True, "ptrs": ["c"]},
                            {"idx": 2, "addr": "Stack", "label": "ok", "val": "false", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-3-2",
        "num": "3.2",
        "title": "Modificadores de Acesso: private, public, Pacote e protected",
        "pdfRef": "Caelum Cap. 6 (6.1, pp. 66-69) & Cap. 12 (12.4, p. 166); Deitel Cap. 8 (8.3, p. 287)",
        "summary": "Domine os quatro níveis de visibilidade em Java (private, package-private, protected e public) e saiba exatamente quem enxerga cada membro.",
        "conceptHtml": (
            "<p>Java controla a visibilidade de classes, atributos e métodos por meio de quatro níveis: <code>private</code> (apenas a própria classe), "
            "<strong>padrão de pacote</strong> (sem palavra-chave; visível apenas a classes do mesmo <code>package</code>), <code>protected</code> (mesmo pacote + subclasses em outros pacotes) "
            "e <code>public</code> (visível a qualquer classe de qualquer pacote).</p>"
            "<p><strong>Analogia:</strong> Imagine os crachás de uma empresa: <code>private</code> é o cofre pessoal da sala; acesso de pacote é a copa do mesmo andar; "
            "<code>protected</code> inclui as filiais ligadas à matriz (subclasses); e <code>public</code> é o saguão aberto ao público.</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> Em projetos de BD, permissões como <code>GRANT SELECT</code> e <em>views</em> isolam colunas sensíveis; "
            "na notação UML de classes, os quatro níveis em Java correspondem diretamente aos símbolos <code>-</code> (<code>private</code>), <code>~</code> (pacote), <code>#</code> (<code>protected</code>) e <code>+</code> (<code>public</code>).</p>"
        ),
        "language": "java",
        "code": """package br.edu.ifam.banco;

public class RegistroInterno {
    private String segredo = "CHAVE-99";       // (-) So esta classe
    String lotePacote = "LOTE-04";             // (~) Mesmo package
    protected double taxaBase = 0.02;          // (#) Mesmo package + subclasses
    public String codigoPublico = "REG-2026";  // (+) Visivel em todo lugar

    public String resumirParaPacote() {
        return codigoPublico + " | " + lotePacote + " | " + segredo;
    }
}""",
        "logicSteps": [
            "Membros private (-) são invisíveis inclusive para classes irmãs no mesmo pacote e para subclasses.",
            "Sem modificador explícito, o membro assume visibilidade package-private (~): acessível apenas dentro do mesmo package.",
            "Membros protected (#) ampliam a visibilidade do pacote para permitir acesso por herança (extends) em pacotes distintos, enquanto public (+) abre acesso irrestrito."
        ],
        "pitfall": (
            "Esquecer o modificador antes de um atributo achando que ele fica privado por padrão. Em Java, omitir o modificador torna o membro "
            "<strong>package-private</strong> (visível a todo o pacote), e não <code>private</code>!"
        ),
        "memoryDiagram": {
            "caption": "Matriz de visibilidade dos 4 modificadores Java da classe RegistroInterno.",
            "cells": [
                {"idx": 0, "addr": "- private", "val": "Própria classe", "tag": "segredo"},
                {"idx": 1, "addr": "~ pacote", "val": "Classe + Pacote", "tag": "lotePacote"},
                {"idx": 2, "addr": "# protected", "val": "Classe + Pacote + Subclasse", "tag": "taxaBase"},
                {"idx": 3, "addr": "+ public", "val": "Todos os pacotes", "tag": "codigoPublico"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-2",
                "tabLabel": "Regras de Visibilidade",
                "badge": "1D • Modificadores",
                "title": "Avaliação de acesso em diferentes escopos",
                "desc": "Veja quais acessos compilam dentro da classe, no mesmo pacote e em pacote externo.",
                "kind": "1d",
                "codeLines": [
                    "// Dentro de RegistroInterno: le this.segredo",
                    "// Classe Auditoria (mesmo pacote): le r.lotePacote",
                    "// Classe Externa (outro pacote): le apenas r.codigoPublico"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"escopo": "propria classe", "acesso": "private/pkg/prot/pub"},
                        "note": "Dentro de RegistroInterno todos os 4 membros são acessíveis, inclusive private.",
                        "cells": [
                            {"idx": 0, "addr": "private", "label": "segredo", "val": "OK", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "pacote", "label": "lote", "val": "OK", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "public", "label": "codigo", "val": "OK", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"escopo": "mesmo package", "acesso": "pkg/prot/pub"},
                        "note": "Auditoria no mesmo pacote lê lotePacote (~) e taxaBase (#), mas o compilador bloqueia r.segredo (-).",
                        "cells": [
                            {"idx": 0, "addr": "private", "label": "segredo", "val": "BLOQUEADO", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "pacote", "label": "lote", "val": "OK", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "public", "label": "codigo", "val": "OK", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"escopo": "outro package (nao subclasse)", "acesso": "public"},
                        "note": "Classe externa não-subclasse enxerga somente r.codigoPublico (+); os outros três geram erro de compilação.",
                        "cells": [
                            {"idx": 0, "addr": "private", "label": "segredo", "val": "BLOQUEADO", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "pacote", "label": "lote", "val": "BLOQUEADO", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "public", "label": "codigo", "val": "OK", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-3-3",
        "num": "3.3",
        "title": "Getters, Setters e Proteção de Invariantes do Objeto",
        "pdfRef": "Caelum Cap. 6 (6.3, pp. 72-74); Deitel Cap. 3 (3.2.6, p. 98) & Cap. 8 (8.7, p. 294)",
        "summary": "Entenda o papel real de getters, setters e construtores na garantia de que o objeto nunca entre em um estado inválido.",
        "conceptHtml": (
            "<p>Uma <strong>invariante de classe</strong> é uma condição que deve permanecer verdadeira durante toda a vida útil do objeto (por exemplo, "
            "<code>preco &gt; 0</code> ou <code>0 &lt;= hora &lt;= 23</code>). Construtores estabelecem a invariante no nascimento; setters e métodos mutadores a preservam.</p>"
            "<p><strong>Analogia:</strong> Pense em um termostato digital de laboratório: você pode ajustar a temperatura alvo, mas o aparelho recusa entradas abaixo de 0°C "
            "ou acima de 100°C para não queimar o equipamento.</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> No MER e em SQL usamos restrições <code>NOT NULL</code> e <code>CHECK (preco &gt; 0 AND estoque &gt;= 0)</code> para barrar tuplas inválidas no SGBD; "
            "em Java, a validação no construtor e nos métodos de atualização cumpre exatamente a mesma defesa de domínio antes que o dado sujo seja persistido.</p>"
        ),
        "language": "java",
        "code": """public class Produto {
    private final String sku;
    private double preco;
    private int estoque;

    public Produto(String sku, double preco, int estoque) {
        if (sku == null || sku.trim().isEmpty()) {
            throw new IllegalArgumentException("SKU obrigatorio");
        }
        this.sku = sku;
        setPreco(preco);
        this.estoque = (estoque >= 0) ? estoque : 0;
    }

    public void setPreco(double novoPreco) {
        if (novoPreco <= 0.0) {
            throw new IllegalArgumentException("Preco deve ser positivo");
        }
        this.preco = novoPreco;
    }

    public double getPreco() { return this.preco; }
    public int getEstoque() { return this.estoque; }
    public String getSku() { return this.sku; }
}""",
        "logicSteps": [
            "O campo sku é private final e só possui getter: uma vez criado, o identificador nunca muda.",
            "O construtor delega para setPreco(preco), evitando duplicar a regra de validação (preco > 0).",
            "Se alguém tentar chamar setPreco(-15.0), uma exceção é lançada e o estado anterior de preco permanece intacto."
        ],
        "pitfall": (
            "Validar regras no <code>setPreco</code>, mas atribuir <code>this.preco = preco;</code> diretamente no construtor sem chamar a validação. "
            "Isso permite nascer objetos já inválidos na memória!"
        ),
        "memoryDiagram": {
            "caption": "Guardião de invariantes: valores inválidos são barrados antes de gravar nos campos na Heap.",
            "cells": [
                {"idx": 0, "addr": "Regra 1", "val": "sku != vazio", "tag": "private final String"},
                {"idx": 1, "addr": "Regra 2", "val": "preco > 0.0", "tag": "Validado no construtor + setter"},
                {"idx": 2, "addr": "Regra 3", "val": "estoque >= 0", "tag": "Invariante de domínio"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-3",
                "tabLabel": "Invariantes",
                "badge": "1D • Validação",
                "title": "Preservação de invariantes em Produto",
                "desc": "Observe a construção válida, uma atualização permitida e uma tentativa inválida bloqueada.",
                "kind": "1d",
                "codeLines": [
                    "Produto p = new Produto(\"SKU-1\", 50.0, 10);",
                    "p.setPreco(65.0);",
                    "p.setPreco(-5.0); // lanca IllegalArgumentException"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"sku": "SKU-1", "preco": "50.0", "estoque": "10"},
                        "note": "Construtor valida SKU e chama setPreco(50.0), estabelecendo as invariantes.",
                        "cells": [
                            {"idx": 0, "addr": "0x10", "label": "sku", "val": "SKU-1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x18", "label": "preco", "val": "50.0", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x20", "label": "estoque", "val": "10", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"sku": "SKU-1", "preco": "65.0", "estoque": "10"},
                        "note": "65.0 > 0.0 passa na guarda; campo preco atualizado para 65.0.",
                        "cells": [
                            {"idx": 0, "addr": "0x10", "label": "sku", "val": "SKU-1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x18", "label": "preco", "val": "65.0", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x20", "label": "estoque", "val": "10", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"sku": "SKU-1", "preco": "65.0", "erro": "IllegalArgumentException"},
                        "note": "novoPreco <= 0.0 dispara exceção antes da atribuição; preco continua 65.0!",
                        "cells": [
                            {"idx": 0, "addr": "0x10", "label": "sku", "val": "SKU-1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x18", "label": "preco", "val": "65.0 (intacto)", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x20", "label": "estoque", "val": "10", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-3-4",
        "num": "3.4",
        "title": "Comportamento Rico vs. Modelo Anêmico (Evitando Setters Cegos)",
        "pdfRef": "Caelum Cap. 6 (6.2-6.3, pp. 70-74); Javanotes Cap. 5 (5.1.3, p. 210)",
        "summary": "Substitua getters/setters indiscriminados por operações de domínio expressivas (Tell, Don't Ask), evitando classes que funcionam como meras structs.",
        "conceptHtml": (
            "<p>Um <strong>Modelo Anêmico</strong> ocorre quando uma classe possui apenas atributos privados e um par <code>get/set</code> mecânico para cada campo, "
            "deixando toda a lógica de negócio espalhada em classes externas. Em contraste, um <strong>Modelo Rico</strong> concentra as operações significativas dentro do próprio objeto.</p>"
            "<p><strong>Analogia:</strong> Você não pede ao caixa do banco o valor do saldo, faz a subtração na calculadora do seu celular e depois ordena \"grave este novo número na gaveta\" (<code>setSaldo</code>); "
            "você solicita a operação de negócio <code>sacar(valor)</code> ou <code>transferirPara(destino, valor)</code>.</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> No MER modelamos entidades puramente de dados (como tabelas relacionais sem comportamento); quando um programador cria uma classe Java com 10 getters/setters e zero regras, "
            "ele apenas copiou a tabela do MER para Java. Na UML, o 3º compartimento da classe existe justamente para capturar o comportamento rico do domínio.</p>"
        ),
        "language": "java",
        "code": """public class ContaRica {
    private double saldo;
    private boolean bloqueada;

    public ContaRica(double saldoInicial) {
        this.saldo = Math.max(0.0, saldoInicial);
        this.bloqueada = false;
    }

    // Sem setSaldo() cego! Apenas acoes de dominio:
    public boolean transferirPara(ContaRica destino, double valor) {
        if (this.bloqueada || destino == null || valor <= 0 || valor > this.saldo) {
            return false;
        }
        this.saldo -= valor;
        destino.saldo += valor;
        return true;
    }

    public void bloquear() { this.bloqueada = true; }
    public double getSaldo() { return this.saldo; }
}""",
        "logicSteps": [
            "Não existe setSaldo(double) nem setBloqueada(boolean) públicos: ninguém manipula o estado cru de fora.",
            "transferirPara encapsula todas as pré-condições (conta desbloqueada, destino não nulo, valor positivo e saldo suficiente) em uma única operação atômica.",
            "O código cliente segue o princípio Tell, Don't Ask: ordena à conta que realize a transferência em vez de extrair dados para decidir fora."
        ],
        "pitfall": (
            "Gerar <code>get/set</code> na IDE para todos os atributos logo ao criar a classe. Cada setter público que você evita reduz pontos de corrupção de estado e elimina duplicação de regras."
        ),
        "memoryDiagram": {
            "caption": "Em transferirPara, origem e destino coordenam a regra atômica sem expor setSaldo.",
            "cells": [
                {"idx": 0, "addr": "0x2000", "val": "saldo=300.0, blq=false", "tag": "ContaRica origem"},
                {"idx": 1, "addr": "0x2040", "val": "saldo=100.0, blq=false", "tag": "ContaRica destino"},
                {"idx": 2, "addr": "Ação", "val": "transferirPara(dest, 80)", "tag": "Regra encapsulada"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-4",
                "tabLabel": "Modelo Rico",
                "badge": "1D • Comportamento",
                "title": "Transferência atômica entre dois objetos ContaRica",
                "desc": "Acompanhe a validação das pré-condições e o bloqueio posterior impedindo nova transferência.",
                "kind": "1d",
                "codeLines": [
                    "ContaRica a = new ContaRica(300.0), b = new ContaRica(100.0);",
                    "boolean t1 = a.transferirPara(b, 80.0);",
                    "a.bloquear(); boolean t2 = a.transferirPara(b, 20.0);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"a.saldo": "300.0", "b.saldo": "100.0", "a.bloqueada": "false"},
                        "note": "Duas contas criadas na Heap com saldos iniciais válidos.",
                        "cells": [
                            {"idx": 0, "addr": "0x2000", "label": "a.saldo", "val": "300.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x2040", "label": "b.saldo", "val": "100.0", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "flag", "label": "a.bloqueada", "val": "false", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"a.saldo": "220.0", "b.saldo": "180.0", "t1": "true"},
                        "note": "transferirPara valida saldo e status, debitando 80 de a e creditando 80 em b.",
                        "cells": [
                            {"idx": 0, "addr": "0x2000", "label": "a.saldo", "val": "220.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x2040", "label": "b.saldo", "val": "180.0", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "Stack", "label": "t1", "val": "true", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"a.saldo": "220.0", "b.saldo": "180.0", "t2": "false"},
                        "note": "Após a.bloquear(), a segunda transferência retorna false e mantém os saldos inalterados.",
                        "cells": [
                            {"idx": 0, "addr": "0x2000", "label": "a.saldo", "val": "220.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x2040", "label": "b.saldo", "val": "180.0", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "flag", "label": "a.bloqueada", "val": "true (t2=false)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-3-5",
        "num": "3.5",
        "title": "Fábricas Estáticas Simples e Cópia Defensiva",
        "pdfRef": "Caelum Cap. 6 (6.4-6.5, pp. 75-78); Deitel Cap. 8 (8.5, p. 289)",
        "summary": "Aprenda a controlar a criação de objetos com métodos fábrica estáticos e a blindar coleções/arrays internos por meio de cópias defensivas.",
        "conceptHtml": (
            "<p><strong>Fábricas estáticas simples</strong> (<em>static factory methods</em>) são métodos <code>public static</code> com nomes expressivos que encapsulam o construtor "
            "(muitas vezes <code>private</code>), permitindo validar parâmetros, reutilizar instâncias ou deixar clara a intenção (ex.: <code>Temperatura.emCelsius(25)</code>). "
            "Já a <strong>cópia defensiva</strong> consiste em clonar objetos mutáveis recebidos no construtor ou retornados em getters.</p>"
            "<p><strong>Analogia:</strong> Quando um cartório emite uma certidão, entrega uma cópia autenticada e não o livro-mestre original; "
            "mesmo que o cliente rasure o papel que levou para casa, o registro oficial no livro continua intacto.</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> Em SQL, uma consulta devolve um conjunto de resultados desconectado do bloco físico da tabela; "
            "em Java, clonar arrays (<code>Arrays.copyOf</code>) ou envolver listas (<code>Collections.unmodifiableList(new ArrayList&lt;&gt;(lista))</code>) impede que o chamador altere diretamente o armazenamento interno da classe.</p>"
        ),
        "language": "java",
        "code": """import java.util.Arrays;

public class Boletim {
    private final String aluno;
    private final double[] notas;

    private Boletim(String aluno, double[] notasCopia) {
        this.aluno = aluno;
        this.notas = notasCopia;
    }

    public static Boletim criar(String aluno, double[] notasOriginais) {
        if (aluno == null || notasOriginais == null || notasOriginais.length == 0) {
            throw new IllegalArgumentException("Dados invalidos");
        }
        return new Boletim(aluno, Arrays.copyOf(notasOriginais, notasOriginais.length));
    }

    public double[] getNotas() {
        return Arrays.copyOf(this.notas, this.notas.length); // Copia defensiva na saida
    }
}""",
        "logicSteps": [
            "O construtor é private, obrigando o uso da fábrica estática Boletim.criar(...), que valida entradas e copia o array na entrada.",
            "Arrays.copyOf cria um novo vetor independente na Heap, isolando o Boletim caso o código chamador altere o vetor original.",
            "getNotas() também retorna Arrays.copyOf(...), impedindo que boletim.getNotas()[0] = 10.0 adultere o estado interno."
        ],
        "pitfall": (
            "Fazer cópia defensiva apenas no construtor e esquecer o getter (ou vice-versa). Se apenas um lado estiver protegido, o objeto continua vulnerável a mutações externas via aliasing."
        ),
        "memoryDiagram": {
            "caption": "Dois vetores distintos na Heap: entrada do cliente (0x7010) e cópia privada do Boletim (0x7080).",
            "cells": [
                {"idx": 0, "addr": "0x7010", "val": "[0.0, 9.0]", "tag": "Array original do cliente (mutado depois)"},
                {"idx": 1, "addr": "0x7080", "val": "[8.0, 9.0]", "tag": "this.notas privado (intacto)"},
                {"idx": 2, "addr": "0x70F0", "val": "[8.0, 9.0]", "tag": "Cópia devolvida por getNotas()"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-5",
                "tabLabel": "Cópia Defensiva",
                "badge": "1D • Isolamento",
                "title": "Blindagem contra aliasing na entrada e saída",
                "desc": "Veja como mutações no vetor original do chamador e no retorno de getNotas() não afetam o Boletim.",
                "kind": "1d",
                "codeLines": [
                    "double[] orig = {8.0, 9.0}; Boletim b = Boletim.criar(\"Lia\", orig);",
                    "orig[0] = 0.0; // cliente altera seu proprio vetor",
                    "double[] copia = b.getNotas(); copia[1] = 2.0;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"orig[0]": "8.0", "b.notas[0]": "8.0"},
                        "note": "Boletim.criar aloca um novo vetor [8.0, 9.0] em 0x7080 separado de orig (0x7010).",
                        "cells": [
                            {"idx": 0, "addr": "0x7010", "label": "orig", "val": "[8.0, 9.0]", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x7080", "label": "b.notas", "val": "[8.0, 9.0]", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x70F0", "label": "copia", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"orig[0]": "0.0", "b.notas[0]": "8.0"},
                        "note": "orig[0] vira 0.0, mas b.notas em 0x7080 permanece [8.0, 9.0] graças à cópia na entrada.",
                        "cells": [
                            {"idx": 0, "addr": "0x7010", "label": "orig", "val": "[0.0, 9.0]", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x7080", "label": "b.notas", "val": "[8.0, 9.0]", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x70F0", "label": "copia", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"copia[1]": "2.0", "b.notas[1]": "9.0"},
                        "note": "getNotas() retorna outra cópia (0x70F0); alterar copia[1] para 2.0 não toca b.notas.",
                        "cells": [
                            {"idx": 0, "addr": "0x7010", "label": "orig", "val": "[0.0, 9.0]", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x7080", "label": "b.notas", "val": "[8.0, 9.0]", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x70F0", "label": "copia", "val": "[8.0, 2.0]", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-3-6",
        "num": "3.6",
        "title": "Diagramas de Classes UML: Notação (-, +, #, ~)",
        "pdfRef": "Deitel Cap. 1 (1.5.11, p. 45) & Cap. 3 (3.2.4, p. 96)",
        "summary": "Leia e desenhe diagramas de classes UML em três compartimentos, traduzindo visibilidade, tipos de atributos e assinaturas de métodos diretamente para Java.",
        "conceptHtml": (
            "<p>Na <strong>UML (Unified Modeling Language)</strong>, uma classe é desenhada como um retângulo dividido em três compartimentos horizontais: "
            "(1) <strong>Nome da Classe</strong> (em negrito, ou itálico se abstrata); (2) <strong>Atributos</strong> no formato <code>visibilidade nome : Tipo</code>; "
            "e (3) <strong>Operações/Métodos</strong> no formato <code>visibilidade nome(param : Tipo) : Retorno</code>. Membros <code>static</code> são sublinhados.</p>"
            "<p><strong>Analogia:</strong> O diagrama de classes é a planta baixa arquitetônica do software: antes de levantar as paredes em Java, a equipe enxerga contratos, "
            "visibilidades (<code>-</code> private, <code>+</code> public, <code>#</code> protected, <code>~</code> package) e conexões em uma única tela.</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> Enquanto o MER (Peter Chen) usa retângulos apenas para entidades e elipses para atributos de dados sem visibilidade nem métodos, "
            "o Diagrama de Classes UML unifica estrutura e comportamento no mesmo bloco — servindo tanto para projetar objetos Java quanto para derivar tabelas relacionais.</p>"
        ),
        "language": "java",
        "code": """/* Mapeamento fiel do UML:
 * +------------------------------------+
 * |              Aluno                 |
 * +------------------------------------+
 * | - matricula : String               |
 * | - cr : double                      |
 * | ~ campus : String                  |
 * +------------------------------------+
 * | + Aluno(matricula: String)         |
 * | + atualizarCr(novoCr: double):void |
 * | # calcularBonus() : double         |
 * | + getCr() : double                 |
 * +------------------------------------+ */
public class Aluno {
    private String matricula;
    private double cr;
    String campus = "CMC";

    public Aluno(String matricula) {
        this.matricula = matricula;
        this.cr = 0.0;
    }

    public void atualizarCr(double novoCr) {
        if (novoCr >= 0.0 && novoCr <= 10.0) this.cr = novoCr;
    }

    protected double calcularBonus() { return this.cr >= 8.0 ? 0.5 : 0.0; }
    public double getCr() { return this.cr; }
}""",
        "logicSteps": [
            "O prefixo - na UML traduz-se para private, + para public, # para protected e ~ para package-private (sem palavra-chave).",
            "Na UML o tipo vem depois dos dois-pontos (cr : double); em Java o tipo antecede o identificador (private double cr;).",
            "Membros estáticos aparecem sublinhados no diagrama UML e levam a palavra-chave static no código Java."
        ],
        "pitfall": (
            "Inverter a ordem ao traduzir UML para Java e escrever <code>cr : double</code> no código, ou confundir <code>#</code> (<code>protected</code>) com comentário ou atributo privado."
        ),
        "memoryDiagram": {
            "caption": "Tradução direta dos 3 compartimentos UML para a estrutura de uma classe Java.",
            "cells": [
                {"idx": 0, "addr": "Comp. 1", "val": "Aluno", "tag": "public class Aluno"},
                {"idx": 1, "addr": "Comp. 2", "val": "- matricula, - cr, ~ campus", "tag": "Atributos & visibilidade"},
                {"idx": 2, "addr": "Comp. 3", "val": "+ Aluno(), + atualizarCr(), # calcularBonus()", "tag": "Métodos & retornos"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-6",
                "tabLabel": "UML -> Java",
                "badge": "1D • Notação UML",
                "title": "Execução de instância derivada do diagrama UML",
                "desc": "Acompanhe a instanciação de Aluno, atualização válida do CR privado e cálculo protegido.",
                "kind": "1d",
                "codeLines": [
                    "Aluno a = new Aluno(\"202601\");",
                    "a.atualizarCr(8.7);",
                    "double bonus = a.calcularBonus();"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"a.matricula": "202601", "a.cr": "0.0", "a.campus": "CMC"},
                        "note": "+ Aluno(String) inicializa os campos - matricula, - cr e ~ campus.",
                        "cells": [
                            {"idx": 0, "addr": "-", "label": "matricula", "val": "202601", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "-", "label": "cr", "val": "0.0", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "~", "label": "campus", "val": "CMC", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"a.cr": "8.7"},
                        "note": "+ atualizarCr(8.7) valida intervalo [0, 10] e altera - cr para 8.7.",
                        "cells": [
                            {"idx": 0, "addr": "-", "label": "matricula", "val": "202601", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "-", "label": "cr", "val": "8.7", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "~", "label": "campus", "val": "CMC", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"a.cr": "8.7", "bonus": "0.5"},
                        "note": "# calcularBonus() verifica cr >= 8.0 e retorna 0.5.",
                        "cells": [
                            {"idx": 0, "addr": "-", "label": "matricula", "val": "202601", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "-", "label": "cr", "val": "8.7", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "#", "label": "bonus", "val": "0.5", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-3-7",
        "num": "3.7",
        "title": "Relacionamento de Dependência (\"Usa-um\")",
        "pdfRef": "Deitel Cap. 1 (1.5, pp. 43-45) & Cap. 8 (8.8, p. 295)",
        "summary": "Identifique a dependência UML (seta tracejada) como o acoplamento mais fraco entre classes, quando uma usa outra temporariamente sem guardá-la em atributos.",
        "conceptHtml": (
            "<p>Há <strong>dependência</strong> (notação UML: seta tracejada <code>- - - &gt;</code>) quando a classe A utiliza temporariamente a classe B — recebendo B como parâmetro "
            "de um método, retornando B ou instanciando B como variável local — <strong>sem manter um atributo permanente do tipo B</strong>.</p>"
            "<p><strong>Analogia:</strong> Um eletricista <em>usa</em> um multímetro durante uma visita técnica; o multímetro não faz parte da anatomia permanente da ordem de serviço, "
            "apenas participa momentaneamente da execução de um método.</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> No MER não representamos dependências temporárias porque o MER enxerga apenas dados persistentes (colunas e chaves estrangeiras). "
            "Na UML, a dependência revela impacto de compilação: se a assinatura pública de <code>B</code> mudar, <code>A</code> pode precisar ser ajustada.</p>"
        ),
        "language": "java",
        "code": """class Recibo {
    private final String texto;
    public Recibo(String texto) { this.texto = texto; }
    public String getTexto() { return this.texto; }
}

public class CaixaService {
    // Sem atributo Recibo! Dependencia apenas por parametro/local:
    public String formatarComCabecalho(Recibo recibo) {
        return "[IFAM-ADS] " + recibo.getTexto();
    }
}""",
        "logicSteps": [
            "CaixaService não possui campo private Recibo; o vínculo existe somente enquanto formatarComCabecalho está na pilha de chamadas.",
            "Se Recibo alterar o nome do método getTexto(), CaixaService será afetado — exatamente o que a seta tracejada sinaliza.",
            "Assim que formatarComCabecalho retorna, CaixaService não guarda nenhuma referência para aquele Recibo."
        ],
        "pitfall": (
            "Confundir dependência com associação: se a classe guarda um atributo de instância (<code>private Impressora imp;</code>), "
            "já não é mera dependência (<code>- - -&gt;</code>), e sim associação/agregação/composição (linha sólida)."
        ),
        "memoryDiagram": {
            "caption": "Vínculo transitório na Stack: o parâmetro recibo aponta para 0x9100 apenas durante a chamada do método.",
            "cells": [
                {"idx": 0, "addr": "0x9000", "val": "(sem campos Recibo)", "tag": "CaixaService na Heap"},
                {"idx": 1, "addr": "Frame Stack", "val": "recibo -> 0x9100", "tag": "Parâmetro temporário"},
                {"idx": 2, "addr": "0x9100", "val": "texto=\"Pago\"", "tag": "Recibo na Heap"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-7",
                "tabLabel": "Usa-um (Stack)",
                "badge": "1D • Dependência",
                "title": "Ciclo transitório de uma dependência",
                "desc": "Veja o vínculo surgir na entrada do método e desaparecer ao retornar.",
                "kind": "1d",
                "codeLines": [
                    "CaixaService cx = new CaixaService(); Recibo r = new Recibo(\"Pago\");",
                    "String out = cx.formatarComCabecalho(r);",
                    "// Fim do metodo: frame desempilhado"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"cx": "0x9000", "r": "0x9100"},
                        "note": "cx e r existem de forma totalmente independente na Heap.",
                        "cells": [
                            {"idx": 0, "addr": "0x9000", "label": "cx", "val": "sem refs", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "param", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x9100", "label": "r", "val": "Pago", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"param recibo": "0x9100", "out": "[IFAM-ADS] Pago"},
                        "note": "Durante formatarComCabecalho, o frame da Stack recebe temporariamente a referência 0x9100.",
                        "cells": [
                            {"idx": 0, "addr": "0x9000", "label": "cx", "val": "sem refs", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "param", "val": "0x9100", "active": True, "ptrs": ["r"]},
                            {"idx": 2, "addr": "0x9100", "label": "r", "val": "Pago", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"cx": "0x9000", "out": "[IFAM-ADS] Pago"},
                        "note": "Após o return, o frame é removido e cx não retém nenhum ponteiro para r.",
                        "cells": [
                            {"idx": 0, "addr": "0x9000", "label": "cx", "val": "sem refs", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "param", "val": "(desempilhado)", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x9100", "label": "r", "val": "Pago", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-3-8",
        "num": "3.8",
        "title": "Associação Simples (Unidirecional vs. Bidirecional)",
        "pdfRef": "Caelum Cap. 4 (4.9, pp. 46-48); Javanotes Cap. 5 (5.4, p. 226)",
        "summary": "Diferencie associações unidirecionais e bidirecionais por meio de atributos de referência e aprenda a evitar inconsistência ao sincronizar dois lados.",
        "conceptHtml": (
            "<p>Uma <strong>associação</strong> (linha sólida na UML) representa um vínculo estrutural duradouro: um objeto mantém uma referência para outro objeto como <strong>atributo de instância</strong>. "
            "Na associação <strong>unidirecional</strong> (<code>A → B</code>), apenas A conhece B; na <strong>bidirecional</strong> (<code>A — B</code>), ambos mantêm referências mútuas.</p>"
            "<p><strong>Analogia:</strong> Em uma associação unidirecional, o pedido sabe quem é o cliente, mas o cliente não guarda a lista de pedidos; "
            "na bidirecional, tanto a turma conhece seus alunos quanto cada aluno sabe sua turma atual — o que exige manter os dois lados sempre em sincronia.</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> No MER e em SQL, toda chave estrangeira é naturalmente navegável nos dois sentidos via <code>JOIN</code>; "
            "já na memória da JVM (OO), a navegabilidade é explícita pelas referências: se <code>Turma</code> não tiver atributo <code>List&lt;Aluno&gt;</code>, ela não consegue navegar diretamente até os alunos sem busca externa.</p>"
        ),
        "language": "java",
        "code": """class Professor {
    private final String nome;
    public Professor(String nome) { this.nome = nome; }
    public String getNome() { return this.nome; }
}

public class Turma {
    private final String codigo;
    private Professor titular; // Associacao unidirecional: Turma -> Professor

    public Turma(String codigo, Professor titular) {
        this.codigo = codigo;
        this.titular = titular;
    }

    public void trocarTitular(Professor novoTitular) {
        this.titular = novoTitular;
    }

    public String resumo() {
        return codigo + " - Prof. " + (titular != null ? titular.getNome() : "A definir");
    }
}""",
        "logicSteps": [
            "Turma possui o atributo de instância private Professor titular, materializando a associação unidirecional Turma -> Professor.",
            "Professor não possui atributo Turma; isso reduz acoplamento e elimina o risco de ponteiros dessincronizados.",
            "Quando a bidirecionalidade for realmente necessária, um único método coordenador deve atualizar os dois lados juntos."
        ],
        "pitfall": (
            "Implementar associação bidirecional permitindo alterar um lado sem atualizar o outro (ex.: <code>aluno.setTurma(t2)</code> sem remover o aluno da lista de <code>t1</code>), "
            "deixando o grafo de objetos em estado contraditório."
        ),
        "memoryDiagram": {
            "caption": "Associação unidirecional na Heap: Turma aponta para Professor, mas Professor não aponta de volta.",
            "cells": [
                {"idx": 0, "addr": "0x4100", "val": "codigo=\"ADS2\", titular->0x4200", "tag": "Turma (tem atributo)"},
                {"idx": 1, "addr": "0x4200", "val": "nome=\"Joyce\"", "tag": "Professor (independente)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-8",
                "tabLabel": "Associação",
                "badge": "1D • Navegabilidade",
                "title": "Reatribuição de referência em associação unidirecional",
                "desc": "Observe a troca do professor titular da turma sem destruir o objeto anterior.",
                "kind": "1d",
                "codeLines": [
                    "Professor p1 = new Professor(\"Joyce\"), p2 = new Professor(\"Carlos\");",
                    "Turma t = new Turma(\"POO-I\", p1);",
                    "t.trocarTitular(p2);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p1": "0x4200", "p2": "0x4300"},
                        "note": "Dois professores independentes são criados na Heap.",
                        "cells": [
                            {"idx": 0, "addr": "0x4200", "label": "p1", "val": "Joyce", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x4300", "label": "p2", "val": "Carlos", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x4100", "label": "t.titular", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"t.codigo": "POO-I", "t.titular": "0x4200"},
                        "note": "Turma t guarda referência para p1 (0x4200).",
                        "cells": [
                            {"idx": 0, "addr": "0x4200", "label": "p1", "val": "Joyce", "active": False, "ptrs": ["t.titular"]},
                            {"idx": 1, "addr": "0x4300", "label": "p2", "val": "Carlos", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x4100", "label": "t.titular", "val": "0x4200", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"t.titular": "0x4300"},
                        "note": "trocarTitular(p2) atualiza o ponteiro interno da turma para 0x4300; p1 continua vivo.",
                        "cells": [
                            {"idx": 0, "addr": "0x4200", "label": "p1", "val": "Joyce", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x4300", "label": "p2", "val": "Carlos", "active": False, "ptrs": ["t.titular"]},
                            {"idx": 2, "addr": "0x4100", "label": "t.titular", "val": "0x4300", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-3-9",
        "num": "3.9",
        "title": "Agregação (\"Tem-um\" com Ciclo de Vida Independente ◇)",
        "pdfRef": "Deitel Cap. 8 (8.8, pp. 295-297); Caelum Cap. 4 (4.9, p. 46)",
        "summary": "Modele relações Todo-Parte onde as partes existem antes e depois do todo (losango vazado ◇), recebendo referências prontas de fora.",
        "conceptHtml": (
            "<p>A <strong>agregação</strong> é uma forma especializada de associação com semântica <em>\"Todo-Parte\"</em> e <strong>ciclo de vida independente</strong>: "
            "as partes podem ser criadas antes do todo, compartilhadas por outros objetos e continuam existindo se o todo for destruído. Na UML, usa-se o <strong>losango vazado (◇)</strong> do lado do todo.</p>"
            "<p><strong>Analogia:</strong> Uma <em>Equipe</em> e seus <em>Jogadores</em> (ou um <em>Departamento</em> e seus <em>Professores</em>): se a equipe for dissolvida, "
            "os jogadores não deixam de existir — apenas podem ingressar em outro time.</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> No MER/SQL, a agregação equivale a uma chave estrangeira onde a exclusão do registro pai não apaga o registro filho "
            "(ex.: <code>ON DELETE SET NULL</code> ou tabela associativa N:M). Em Java, o todo recebe os objetos parte já instanciados via construtor ou método <code>adicionar(...)</code>.</p>"
        ),
        "language": "java",
        "code": """import java.util.*;

class Jogador {
    private final String nome;
    public Jogador(String nome) { this.nome = nome; }
    public String getNome() { return this.nome; }
}

public class Time {
    private final String nome;
    private final List<Jogador> elenco = new ArrayList<>(); // Agregacao ◇

    public Time(String nome) { this.nome = nome; }

    public void contratar(Jogador j) {
        if (j != null && !elenco.contains(j)) {
            elenco.add(j); // Recebe instancia criada fora
        }
    }

    public List<Jogador> getElenco() {
        return Collections.unmodifiableList(elenco);
    }
}""",
        "logicSteps": [
            "Os objetos Jogador são instanciados fora de Time e injetados pelo método contratar(Jogador).",
            "Time armazena referências para esses jogadores em uma lista interna, sem ser dono exclusivo do ciclo de vida deles.",
            "Se a referência ao Time for anulada (time = null), os objetos Jogador referenciados fora continuam vivos na Heap."
        ],
        "pitfall": (
            "Retornar diretamente <code>return elenco;</code> em <code>getElenco()</code> ou confundir agregação com composição ao assumir que o Garbage Collector destruirá os objetos parte automaticamente mesmo havendo referências externas."
        ),
        "memoryDiagram": {
            "caption": "Time◇—Jogador: o time aponta para Jogadores que também têm referências vivas no chamador.",
            "cells": [
                {"idx": 0, "addr": "0x5000", "val": "nome=\"IFAM FC\", elenco=[0x5100]", "tag": "Time (Todo ◇)"},
                {"idx": 1, "addr": "Stack", "val": "j1 -> 0x5100", "tag": "Referência externa ativa"},
                {"idx": 2, "addr": "0x5100", "val": "nome=\"Lucas\"", "tag": "Jogador (ciclo independente)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-9",
                "tabLabel": "Agregação ◇",
                "badge": "1D • Ciclo Independente",
                "title": "Sobrevivência da parte após fim do todo",
                "desc": "Veja Jogador nascendo fora, integrando o Time e sobrevivendo após time = null.",
                "kind": "1d",
                "codeLines": [
                    "Jogador j1 = new Jogador(\"Lucas\");",
                    "Time t = new Time(\"IFAM FC\"); t.contratar(j1);",
                    "t = null; // Time descartado, j1 segue vivo"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"j1": "0x5100", "t": "null"},
                        "note": "Jogador j1 já existe na Heap antes mesmo do Time ser criado.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "j1", "val": "0x5100", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Heap", "label": "0x5100", "val": "Lucas", "active": True, "ptrs": ["j1"]},
                            {"idx": 2, "addr": "Stack", "label": "t", "val": "null", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"j1": "0x5100", "t": "0x5000", "t.elenco": "[0x5100]"},
                        "note": "t.contratar(j1) adiciona a referência 0x5100 na lista do Time.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "j1", "val": "0x5100", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Heap", "label": "0x5100", "val": "Lucas", "active": True, "ptrs": ["j1", "t"]},
                            {"idx": 2, "addr": "Heap", "label": "t (0x5000)", "val": "[0x5100]", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"j1": "0x5100", "t": "null"},
                        "note": "Time 0x5000 fica inalcançável (elegível ao GC), mas j1 mantém 0x5100 vivo e acessível.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "j1", "val": "0x5100", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Heap", "label": "0x5100", "val": "Lucas (VIVO)", "active": True, "ptrs": ["j1"]},
                            {"idx": 2, "addr": "Stack", "label": "t", "val": "null (GC em 0x5000)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-3-10",
        "num": "3.10",
        "title": "Composição (\"Parte-de\" com Ciclo de Vida Dependente ◆)",
        "pdfRef": "Deitel Cap. 8 (8.8 Composição, pp. 295-297)",
        "summary": "Implemente a composição forte (losango preenchido ◆), em que o objeto Todo cria, controla e encerra exclusivamente o ciclo de vida de suas Partes.",
        "conceptHtml": (
            "<p>A <strong>composição</strong> (losango preenchido <strong>◆</strong> na UML) expressa uma relação <em>\"Parte-de\"</em> forte com <strong>posse exclusiva</strong> "
            "e <strong>ciclo de vida dependente</strong>: o Todo instancia as Partes internamente e não vaza referências mutáveis delas para o exterior.</p>"
            "<p><strong>Analogia:</strong> Uma <em>Nota Fiscal</em> e suas <em>Linhas de Item</em>, ou um <em>Coração</em> dentro de um <em>Organismo</em>: "
            "a linha do item não nasce avulsa antes do pedido nem é transferida para outro pedido; quando o pedido morre, os itens morrem com ele.</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> No MER (MPIBD), a composição corresponde diretamente à <strong>entidade fraca</strong> (identificada pela chave do dono) "
            "e, em SQL, à regra <code>ON DELETE CASCADE</code>: ao remover o registro mestre, todas as partes filhas desaparecem juntas.</p>"
        ),
        "language": "java",
        "code": """import java.util.*;

class ItemPedido {
    private final String descricao;
    private final int qtd;
    private final double precoUnit;

    ItemPedido(String descricao, int qtd, double precoUnit) {
        this.descricao = descricao;
        this.qtd = qtd;
        this.precoUnit = precoUnit;
    }

    public double subtotal() { return this.qtd * this.precoUnit; }
    public String getDescricao() { return this.descricao; }
}

public class Pedido {
    private final int numero;
    private final List<ItemPedido> itens = new ArrayList<>(); // Composicao ◆

    public Pedido(int numero) { this.numero = numero; }

    public void adicionarItem(String desc, int qtd, double preco) {
        if (qtd > 0 && preco > 0) {
            this.itens.add(new ItemPedido(desc, qtd, preco)); // Todo cria a Parte!
        }
    }

    public double calcularTotal() {
        double total = 0.0;
        for (ItemPedido it : this.itens) total += it.subtotal();
        return total;
    }
}""",
        "logicSteps": [
            "Pedido não recebe ItemPedido pronto por parâmetro; quem dá new ItemPedido(...) é o próprio método adicionarItem.",
            "Não há setter para itens nem retorno da lista mutável interna, preservando a posse exclusiva.",
            "Quando o objeto Pedido perde todas as referências externas, tanto o Pedido quanto todos os seus ItemPedido tornam-se inalcançáveis juntos."
        ],
        "pitfall": (
            "Chamar de composição uma classe que recebe a parte pronta por parâmetro no construtor (<code>new Pedido(itemExterno)</code>) e ainda mantém outro ponteiro externo apontando para essa parte."
        ),
        "memoryDiagram": {
            "caption": "Pedido◆—ItemPedido: somente o Pedido possui ponteiros para as instâncias de ItemPedido.",
            "cells": [
                {"idx": 0, "addr": "Stack", "val": "p -> 0x6000", "tag": "Única referência externa"},
                {"idx": 1, "addr": "0x6000", "val": "itens=[0x6050, 0x6090]", "tag": "Pedido (Todo ◆)"},
                {"idx": 2, "addr": "0x6050", "val": "Mouse x2 (100.0)", "tag": "ItemPedido exclusivo"},
                {"idx": 3, "addr": "0x6090", "val": "Cabo x1 (30.0)", "tag": "ItemPedido exclusivo"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-10",
                "tabLabel": "Composição ◆",
                "badge": "1D • Posse Exclusiva",
                "title": "Nascimento e coleta conjunta na Composição",
                "desc": "Veja as partes sendo instanciadas dentro do Pedido e coletadas juntas quando p vira null.",
                "kind": "1d",
                "codeLines": [
                    "Pedido p = new Pedido(10);",
                    "p.adicionarItem(\"Mouse\", 2, 50.0);",
                    "p = null; // Pedido e ItemPedido ficam inalcancaveis"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p": "0x6000", "p.itens": "[]"},
                        "note": "Pedido é criado vazio na Heap.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "p", "val": "0x6000", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x6000", "label": "Pedido", "val": "itens=[]", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x6050", "label": "Item", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p": "0x6000", "total": "100.0"},
                        "note": "adicionarItem instancia ItemPedido em 0x6050; apenas Pedido 0x6000 aponta para ele.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "p", "val": "0x6000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x6000", "label": "Pedido", "val": "itens=[0x6050]", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x6050", "label": "Item", "val": "Mouse (100.0)", "active": True, "ptrs": ["Pedido"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"p": "null", "GC": "0x6000 e 0x6050"},
                        "note": "Ao anular p, não sobra nenhum ponteiro para 0x6000 nem para 0x6050: ambos morrem juntos.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "p", "val": "null", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x6000", "label": "Pedido", "val": "INALCANÇÁVEL", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x6050", "label": "Item", "val": "INALCANÇÁVEL", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-3-11",
        "num": "3.11",
        "title": "Multiplicidade em UML (1, 0..1, *, 1..*) e Mapeamento para Campos/List",
        "pdfRef": "Deitel Cap. 3 (3.2.4, p. 96) & Cap. 8 (8.8, p. 295)",
        "summary": "Traduza multiplicidades UML (1, 0..1, 0..* / *, 1..*) diretamente para campos únicos obrigatórios, opcionais e coleções List em Java.",
        "conceptHtml": (
            "<p>A <strong>multiplicidade</strong> em UML indica quantas instâncias da classe destino podem estar ligadas a uma instância da classe origem: "
            "<code>1</code> (exatamente um, obrigatório), <code>0..1</code> (zero ou um, opcional), <code>0..*</code> ou <code>*</code> (zero ou muitos) e <code>1..*</code> (ao menos um).</p>"
            "<p><strong>Analogia:</strong> Em um cadastro de motorista: todo motorista tem exatamente <code>1</code> CPF (obrigatório), <code>0..1</code> CNH ativa (pode ainda não ter), "
            "<code>*</code> multas (zero ou várias) e uma corrida de aplicativo exige <code>1..*</code> passageiros.</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> Esta é a tradução mais direta do curso de MPIBD para Java! As cardinalidades do MER <code>(1,1)</code>, <code>(0,1)</code>, <code>(0,n)</code> e <code>(1,n)</code> "
            "viram multiplicidades UML <code>1</code>, <code>0..1</code>, <code>*</code> e <code>1..*</code> — e em Java mapeiam para: campo validado não-nulo (<code>1</code>), campo anulável/<code>Optional</code> (<code>0..1</code>) e <code>List&lt;T&gt;</code> com checagem de tamanho mínimo para <code>1..*</code>.</p>"
        ),
        "language": "java",
        "code": """import java.util.*;

public class NotaFiscal {
    private final String cliente;                 // Multiplicidade 1 (obrigatorio)
    private String transportadora;                // Multiplicidade 0..1 (opcional)
    private final List<String> itens = new ArrayList<>(); // Multiplicidade 1..* na emissao

    public NotaFiscal(String cliente) {
        if (cliente == null || cliente.trim().isEmpty()) {
            throw new IllegalArgumentException("Cliente (1) obrigatorio");
        }
        this.cliente = cliente;
        this.transportadora = null;
    }

    public void definirTransportadora(String transp) { this.transportadora = transp; }
    public void adicionarItem(String item) { if (item != null) itens.add(item); }

    public boolean emitir() {
        return !this.itens.isEmpty(); // Garante 1..* no fechamento
    }
}""",
        "logicSteps": [
            "Multiplicidade 1 exige validação no construtor para que o atributo cliente nunca seja null.",
            "Multiplicidade 0..1 permite inicializar transportadora como null e defini-la posteriormente apenas se aplicável.",
            "Multiplicidade 1..* mapeia para List<T> combinada com uma guarda de invariante (!itens.isEmpty()) na operação crítica (emitir) ou no construtor."
        ],
        "pitfall": (
            "Criar um <code>List&lt;Item&gt;</code> e achar que o compilador garante a multiplicidade <code>1..*</code> sozinho. "
            "Um <code>ArrayList</code> nasce vazio (0 elementos); sem validação explícita, <code>1..*</code> vira <code>0..*</code>."
        ),
        "memoryDiagram": {
            "caption": "Mapeamento de multiplicidade UML para representação na memória Java.",
            "cells": [
                {"idx": 0, "addr": "1", "val": "String cliente (non-null)", "tag": "Campo obrigatório"},
                {"idx": 1, "addr": "0..1", "val": "String transportadora (null ok)", "tag": "Campo opcional"},
                {"idx": 2, "addr": "1..*", "val": "List<String> itens (size >= 1)", "tag": "Coleção validada"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-11",
                "tabLabel": "Multiplicidade",
                "badge": "1D • Cardinalidade",
                "title": "Validação de multiplicidades 1, 0..1 e 1..*",
                "desc": "Acompanhe emissão bloqueada com 0 itens e liberada após atender 1..*.",
                "kind": "1d",
                "codeLines": [
                    "NotaFiscal nf = new NotaFiscal(\"Mercado Silva\");",
                    "boolean e1 = nf.emitir(); // 0 itens viola 1..*",
                    "nf.adicionarItem(\"Teclado\"); boolean e2 = nf.emitir();"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"cliente": "Mercado Silva", "transportadora": "null", "itens.size": "0"},
                        "note": "cliente (1) validado; transportadora (0..1) começa null; itens vazio.",
                        "cells": [
                            {"idx": 0, "addr": "1", "label": "cliente", "val": "Mercado Silva", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0..1", "label": "transp.", "val": "null", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "1..*", "label": "itens", "val": "size=0", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"e1": "false", "itens.size": "0"},
                        "note": "emitir() retorna false porque 0 itens não satisfaz a multiplicidade 1..*.",
                        "cells": [
                            {"idx": 0, "addr": "1", "label": "cliente", "val": "Mercado Silva", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0..1", "label": "transp.", "val": "null", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "1..*", "label": "e1", "val": "false (size=0)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"e2": "true", "itens.size": "1"},
                        "note": "Com 1 item adicionado, !itens.isEmpty() é verdadeiro e emitir() retorna true.",
                        "cells": [
                            {"idx": 0, "addr": "1", "label": "cliente", "val": "Mercado Silva", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0..1", "label": "transp.", "val": "null", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "1..*", "label": "e2", "val": "true (size=1)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-3-12",
        "num": "3.12",
        "title": "Coesão e Acoplamento (Alta Coesão, Baixo Acoplamento)",
        "pdfRef": "Caelum Cap. 10 (10.8, p. 139); Javanotes Cap. 5 (5.3.4, p. 225)",
        "summary": "Projete classes focadas em uma única responsabilidade (alta coesão) e com o mínimo de dependências entre si (baixo acoplamento).",
        "conceptHtml": (
            "<p><strong>Coesão</strong> mede o quanto os métodos e atributos de uma mesma classe pertencem a um propósito único e bem definido. "
            "<strong>Acoplamento</strong> mede o grau de dependência entre classes distintas: quanto menos uma classe conhece os detalhes internos de outra, menor o acoplamento.</p>"
            "<p><strong>Analogia:</strong> Um canivete suíço de 60 lâminas mistura serrote, lupa e talher no mesmo cabo (baixa coesão); "
            "já tomadas USB padronizadas permitem trocar o carregador sem abrir o celular (baixo acoplamento).</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> Em MPIBD, a <strong>normalização (3FN)</strong> evita misturar atributos de entidades diferentes na mesma tabela para impedir anomalias; "
            "em POO, a <strong>alta coesão</strong> cumpre papel equivalente: uma classe <code>Venda</code> não deve conter código JDBC de banco e formatação HTML misturados ao cálculo de desconto.</p>"
        ),
        "language": "java",
        "code": """class CalculadoraFrete {
    public double calcular(double pesoKg) {
        return 12.0 + Math.max(0.0, pesoKg) * 3.5;
    }
}

public class PedidoCoeso {
    private final double valorItens;
    private final double pesoKg;

    public PedidoCoeso(double valorItens, double pesoKg) {
        this.valorItens = valorItens;
        this.pesoKg = pesoKg;
    }

    // Baixo acoplamento: delega frete para especialista coeso
    public double totalComFrete(CalculadoraFrete calc) {
        return this.valorItens + calc.calcular(this.pesoKg);
    }
}""",
        "logicSteps": [
            "CalculadoraFrete tem foco único (alta coesão) na fórmula logística de peso.",
            "PedidoCoeso conhece apenas o contrato calcular(double) de CalculadoraFrete, sem depender de tabelas internas de CEP ou transportadora (baixo acoplamento).",
            "Se a regra de frete mudar, apenas CalculadoraFrete é editada sem quebrar PedidoCoeso."
        ],
        "pitfall": (
            "Criar classes \"Deus\" (<em>God Classes</em>) com milhares de linhas que validam formulário, calculam imposto, imprimem relatório e gravam arquivo ao mesmo tempo."
        ),
        "memoryDiagram": {
            "caption": "Separação de responsabilidades: cada objeto cuida de seu domínio e conversa via contrato mínimo.",
            "cells": [
                {"idx": 0, "addr": "Módulo A", "val": "PedidoCoeso (itens, peso)", "tag": "Alta coesão em pedido"},
                {"idx": 1, "addr": "Contrato", "val": "calc.calcular(pesoKg)", "tag": "Baixo acoplamento"},
                {"idx": 2, "addr": "Módulo B", "val": "CalculadoraFrete (tarifa)", "tag": "Alta coesão em frete"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-12",
                "tabLabel": "Coesão & Acoplamento",
                "badge": "1D • Modularidade",
                "title": "Delegação limpa entre módulos coesos",
                "desc": "Acompanhe a colaboração entre PedidoCoeso e CalculadoraFrete via contrato público.",
                "kind": "1d",
                "codeLines": [
                    "PedidoCoeso ped = new PedidoCoeso(100.0, 2.0);",
                    "CalculadoraFrete calc = new CalculadoraFrete();",
                    "double total = ped.totalComFrete(calc);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ped.valorItens": "100.0", "ped.pesoKg": "2.0"},
                        "note": "PedidoCoeso guarda apenas estado essencial do pedido.",
                        "cells": [
                            {"idx": 0, "addr": "Heap", "label": "ped", "val": "100.0 | 2kg", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Heap", "label": "calc", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Stack", "label": "total", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"calc": "CalculadoraFrete"},
                        "note": "Especialista de frete instanciado isoladamente.",
                        "cells": [
                            {"idx": 0, "addr": "Heap", "label": "ped", "val": "100.0 | 2kg", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Heap", "label": "calc", "val": "pronta", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "Stack", "label": "total", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"frete": "19.0", "total": "119.0"},
                        "note": "calc.calcular(2.0) devolve 12 + 7 = 19.0; totalComFrete retorna 119.0.",
                        "cells": [
                            {"idx": 0, "addr": "Heap", "label": "ped", "val": "100.0 | 2kg", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Heap", "label": "calc", "val": "ret=19.0", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Stack", "label": "total", "val": "119.0", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-3-13",
        "num": "3.13",
        "title": "Favorecer Composição em Relação à Herança",
        "pdfRef": "Caelum Cap. 10 (10.8, p. 139)",
        "summary": "Entenda por que reutilizar comportamento compondo objetos ('tem-um') preserva o encapsulamento melhor do que herdar ('é-um') apenas para reaproveitar código.",
        "conceptHtml": (
            "<p>A herança cria um acoplamento forte e estático em tempo de compilação: mudanças internas na superclasse podem quebrar subclasses (o problema da <em>superclasse frágil</em>). "
            "Por isso, um princípio clássico de design OO recomenda <strong>favorecer composição sobre herança</strong> sempre que o objetivo for apenas reutilizar ou variar comportamento.</p>"
            "<p><strong>Analogia:</strong> Um notebook que se conecta a impressoras via cabo/rede (<em>tem-uma</em> impressora — composição) permite trocar o modelo na hora; "
            "já soldar a impressora na placa-mãe do notebook (<em>é-uma</em> impressora — herança) trava os dois para sempre.</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> No EER (MPIBD), especialização cria hierarquias rígidas para tipos disjuntos/sobrepostos; na UML, substituir herança indevida por composição (◆/◇) "
            "mantém cada classe encapsulada atrás de sua interface pública e permite até trocar o componente em execução.</p>"
        ),
        "language": "java",
        "code": """class MotorLog {
    public String registrar(String msg) {
        return "[LOG] " + msg;
    }
}

public class ServicoPagamento {
    private final MotorLog log; // Composicao ("tem-um") em vez de extends MotorLog

    public ServicoPagamento() {
        this.log = new MotorLog();
    }

    public String pagar(double valor) {
        if (valor <= 0) return this.log.registrar("Valor invalido");
        return this.log.registrar("Pago R$ " + valor);
    }
}""",
        "logicSteps": [
            "ServicoPagamento NÃO herda de MotorLog (não é um MotorLog!); ele encapsula um MotorLog como atributo privado.",
            "Os métodos públicos de MotorLog não vazam automaticamente para os clientes de ServicoPagamento.",
            "Se MotorLog ganhar métodos extras no futuro, a interface pública de ServicoPagamento permanece limpa e protegida."
        ],
        "pitfall": (
            "Usar <code>extends</code> apenas para economizar 5 linhas de código (ex.: <code>class Pilha extends ArrayList</code>). "
            "Isso expõe <code>add(index, elem)</code> e <code>remove(index)</code> da lista e destrói a invariante LIFO da pilha!"
        ),
        "memoryDiagram": {
            "caption": "ServicoPagamento encapsula MotorLog via composição em vez de expor herança.",
            "cells": [
                {"idx": 0, "addr": "0x8100", "val": "log -> 0x8150", "tag": "ServicoPagamento (Todo)"},
                {"idx": 1, "addr": "0x8150", "val": "MotorLog()", "tag": "Componente encapsulado"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-13",
                "tabLabel": "Composição > Herança",
                "badge": "1D • Delegação",
                "title": "Delegação encapsulada ao componente interno",
                "desc": "Veja ServicoPagamento delegar ao MotorLog privado sem expô-lo ao cliente.",
                "kind": "1d",
                "codeLines": [
                    "ServicoPagamento sp = new ServicoPagamento();",
                    "String r1 = sp.pagar(-10);",
                    "String r2 = sp.pagar(50);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"sp": "0x8100", "sp.log": "0x8150"},
                        "note": "Construtor de ServicoPagamento instancia internamente seu componente MotorLog.",
                        "cells": [
                            {"idx": 0, "addr": "0x8100", "label": "sp", "val": "log->0x8150", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x8150", "label": "MotorLog", "val": "pronto", "active": True, "ptrs": ["sp"]},
                            {"idx": 2, "addr": "Stack", "label": "retorno", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"r1": "[LOG] Valor invalido"},
                        "note": "pagar(-10) rejeita valor negativo e delega formatação ao log privado.",
                        "cells": [
                            {"idx": 0, "addr": "0x8100", "label": "sp", "val": "valida -10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x8150", "label": "MotorLog", "val": "registrar(...)", "active": True, "ptrs": ["sp"]},
                            {"idx": 2, "addr": "Stack", "label": "r1", "val": "[LOG] Valor invalido", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"r2": "[LOG] Pago R$ 50.0"},
                        "note": "pagar(50) valida e delega normalmente ao componente encapsulado.",
                        "cells": [
                            {"idx": 0, "addr": "0x8100", "label": "sp", "val": "valida 50", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x8150", "label": "MotorLog", "val": "registrar(...)", "active": True, "ptrs": ["sp"]},
                            {"idx": 2, "addr": "Stack", "label": "r2", "val": "[LOG] Pago R$ 50.0", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-3-14",
        "num": "3.14",
        "title": "Estudo de Caso Banco/Empresa (De Structs para Objetos Encapsulados)",
        "pdfRef": "Caelum Cap. 4 & 6 (pp. 36-50, 70-80); Deitel Cap. 3 (3.5, pp. 101-104)",
        "summary": "Consolide todos os conceitos em um estudo de caso completo: migre de structs passivas em C para uma modelagem OO com agregação, composição e invariantes.",
        "conceptHtml": (
            "<p>Em ATP (C), representávamos contas bancárias como <code>typedef struct { int num; double saldo; } Conta;</code> e funções soltas, onde qualquer trecho do <code>main</code> podia sobrescrever <code>c.saldo = -999;</code>. "
            "Em POO (Java), evoluímos para um modelo coeso combinando <strong>encapsulamento</strong>, <strong>agregação</strong> (◇ com <code>Titular</code>) e <strong>composição</strong> (◆ com <code>Movimento</code>).</p>"
            "<p><strong>Analogia:</strong> É a diferença entre deixar uma planilha aberta para qualquer pessoa editar à mão livre e implantar um sistema bancário onde toda movimentação passa pelo caixa, valida limite e gera registro de auditoria automático.</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> No MER temos <code>Titular (1) — possui — (1..*) Conta</code> e a entidade fraca <code>Conta (1) ◆— (0..*) Movimento</code>. "
            "Ao passar para Java, <code>ContaEmpresa</code> recebe <code>Titular</code> (agregação ◇) no construtor e cria internamente cada <code>Movimento</code> (composição ◆) a cada depósito ou saque bem-sucedido.</p>"
        ),
        "language": "java",
        "code": """import java.util.*;

class Titular {
    private final String nome;
    public Titular(String nome) { this.nome = nome; }
    public String getNome() { return this.nome; }
}

class Movimento {
    private final String tipo;
    private final double valor;
    Movimento(String tipo, double valor) { this.tipo = tipo; this.valor = valor; }
    public String resumo() { return tipo + ": " + valor; }
}

public class ContaEmpresa {
    private final Titular titular;                 // Agregacao ◇ (1)
    private double saldo;
    private final double limite;
    private final List<Movimento> extrato = new ArrayList<>(); // Composicao ◆ (*)

    public ContaEmpresa(Titular titular, double limite) {
        if (titular == null || limite < 0) throw new IllegalArgumentException();
        this.titular = titular;
        this.limite = limite;
    }

    public void depositar(double v) {
        if (v > 0) {
            this.saldo += v;
            this.extrato.add(new Movimento("DEP", v));
        }
    }

    public boolean sacar(double v) {
        if (v > 0 && v <= this.saldo + this.limite) {
            this.saldo -= v;
            this.extrato.add(new Movimento("SAQ", v));
            return true;
        }
        return false;
    }

    public List<Movimento> getExtrato() { return Collections.unmodifiableList(extrato); }
    public double getSaldo() { return this.saldo; }
}""",
        "logicSteps": [
            "Titular é agregado (◇): existe independentemente da conta e tem multiplicidade 1 (validado não-nulo no construtor).",
            "Movimento é composto (◆): só nasce dentro de depositar/sacar quando a operação tem sucesso, garantindo coerência entre saldo e extrato.",
            "getExtrato() devolve visão não modificável (Collections.unmodifiableList), impedindo inserções fantasmas no histórico."
        ],
        "pitfall": (
            "Permitir <code>getExtrato().add(...)</code> externamente ou calcular o saldo fora da classe somando movimentos sem manter o contrato atômico dentro de <code>ContaEmpresa</code>."
        ),
        "memoryDiagram": {
            "caption": "Arquitetura OO completa: ContaEmpresa agrega Titular (◇) e compõe Movimentos (◆).",
            "cells": [
                {"idx": 0, "addr": "0xA000", "val": "titular->0xA100, saldo=150, lim=200", "tag": "ContaEmpresa"},
                {"idx": 1, "addr": "0xA100", "val": "nome=\"IFAM Tech\"", "tag": "Titular (◇)"},
                {"idx": 2, "addr": "0xA200", "val": "DEP: 300.0 | SAQ: 150.0", "tag": "Movimentos internos (◆)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-14",
                "tabLabel": "Caso Banco OO",
                "badge": "1D • Integração",
                "title": "Fluxo completo com agregação, composição e limite",
                "desc": "Acompanhe abertura, depósito, saque usando parte do limite e auditoria automática.",
                "kind": "1d",
                "codeLines": [
                    "ContaEmpresa c = new ContaEmpresa(new Titular(\"Tech\"), 200.0);",
                    "c.depositar(100.0); boolean s1 = c.sacar(250.0);",
                    "boolean s2 = c.sacar(100.0); // excede saldo(-150)+limite(200)=50"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"saldo": "0.0", "limite": "200.0", "extrato.size": "0"},
                        "note": "ContaEmpresa criada com Titular não-nulo (1), saldo 0 e limite 200.",
                        "cells": [
                            {"idx": 0, "addr": "saldo", "label": "saldo", "val": "0.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "disp.", "label": "saldo+lim", "val": "200.0", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "◆", "label": "extrato", "val": "0 movs", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"saldo": "-150.0", "s1": "true", "extrato.size": "2"},
                        "note": "depositar(100) eleva saldo a 100; sacar(250) é permitido (250 <= 100+200), deixando saldo=-150 e 2 movimentos.",
                        "cells": [
                            {"idx": 0, "addr": "saldo", "label": "saldo", "val": "-150.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "disp.", "label": "saldo+lim", "val": "50.0", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "◆", "label": "extrato", "val": "2 movs", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"saldo": "-150.0", "s2": "false", "extrato.size": "2"},
                        "note": "sacar(100) falha pois 100 > 50 disponível; saldo segue -150 e nenhum movimento falso é gravado.",
                        "cells": [
                            {"idx": 0, "addr": "saldo", "label": "saldo", "val": "-150.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "disp.", "label": "s2", "val": "false (max 50)", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "◆", "label": "extrato", "val": "2 movs", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-3-15",
        "num": "3.15",
        "title": "Erros Clássicos de Encapsulamento e Referências Expostas",
        "pdfRef": "Caelum Cap. 6 (6.1-6.3, pp. 66-74); Deitel Cap. 8 (8.7, p. 294)",
        "summary": "Diagnostique e corrija vazamentos sutis de encapsulamento: retorno de coleções mutáveis, alias de construtor, setters sem validação e campos estáticos expostos.",
        "conceptHtml": (
            "<p>Mesmo declarando todos os atributos como <code>private</code>, uma classe pode sofrer <strong>quebra silenciosa de encapsulamento</strong> (<em>representation exposure</em>) "
            "ao receber ou retornar referências diretas a objetos mutáveis internos como <code>List</code>, arrays ou <code>Date</code>.</p>"
            "<p><strong>Analogia:</strong> De nada adianta instalar porta blindada com senha se você deixa uma cópia da chave-mestra pendurada do lado de fora no método <code>getLista()</code>.</p>"
            "<p><strong>Ponte com MPIBD (MER/UML):</strong> Em Bancos de Dados, expor uma <em>view</em> atualizável sem restrição permite <code>DELETE</code> na tabela base sem passar pelas regras da aplicação; "
            "em Java, retornar <code>this.lista</code> direto permite que o chamador execute <code>obj.getLista().clear()</code> destruindo todas as invariantes sem chamar nenhum setter.</p>"
        ),
        "language": "java",
        "code": """import java.util.*;

public class TurmaBlindada {
    private final List<String> alunos;

    public TurmaBlindada(List<String> iniciais) {
        // Copia defensiva na ENTRADA: evita aliasing com lista externa
        this.alunos = (iniciais != null) ? new ArrayList<>(iniciais) : new ArrayList<>();
    }

    public void matricular(String nome) {
        if (nome != null && !nome.trim().isEmpty()) {
            this.alunos.add(nome);
        }
    }

    public List<String> getAlunos() {
        // Copia/visao imutavel na SAIDA: bloqueia getAlunos().clear()
        return Collections.unmodifiableList(new ArrayList<>(this.alunos));
    }
}""",
        "logicSteps": [
            "Erro 1 (Exposição na entrada): atribuir this.alunos = iniciais permite que iniciais.clear() fora da classe esvazie a turma.",
            "Erro 2 (Exposição na saída): return this.alunos permite que turma.getAlunos().add(null) burle a validação de matricular().",
            "Solução dupla: copiar na entrada (new ArrayList<>(iniciais)) e devolver visão imutável/cópia na saída (Collections.unmodifiableList)."
        ],
        "pitfall": (
            "Usar apenas <code>Collections.unmodifiableList(this.alunos)</code> sem copiar na saída pode ainda expor alterações futuras caso outro código observe a lista; "
            "combinar <code>Collections.unmodifiableList(new ArrayList&lt;&gt;(this.alunos))</code> blinda completamente um snapshot seguro."
        ),
        "memoryDiagram": {
            "caption": "Antes vs. Depois: sem cópia defensiva há aliasing (mesmo endereço); com cópia, os objetos ficam isolados.",
            "cells": [
                {"idx": 0, "addr": "0xB010", "val": "[\"Ana\", \"Bia\"] -> limpa!", "tag": "Lista externa (chamador)"},
                {"idx": 1, "addr": "0xB050", "val": "[\"Ana\", \"Bia\"] (salva!)", "tag": "this.alunos privado"},
                {"idx": 2, "addr": "0xB090", "val": "Unmodifiable Snapshot", "tag": "Retorno de getAlunos()"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-3-15",
                "tabLabel": "Referência Exposta",
                "badge": "1D • Blindagem",
                "title": "Bloqueio de mutação externa por aliasing e getter",
                "desc": "Acompanhe a proteção da lista interna contra clear() na lista original e no retorno do getter.",
                "kind": "1d",
                "codeLines": [
                    "List<String> ext = new ArrayList<>(List.of(\"Ana\")); TurmaBlindada tb = new TurmaBlindada(ext);",
                    "ext.clear(); // tenta apagar via alias de entrada",
                    "List<String> vis = tb.getAlunos(); // vis.clear() lanca UnsupportedOperationException"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ext": "[\"Ana\"]", "tb.alunos": "[\"Ana\"]"},
                        "note": "Construtor cria cópia em 0xB050 separada de ext (0xB010).",
                        "cells": [
                            {"idx": 0, "addr": "0xB010", "label": "ext", "val": "[\"Ana\"]", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0xB050", "label": "tb.alunos", "val": "[\"Ana\"]", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0xB090", "label": "vis", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ext.size": "0", "tb.alunos.size": "1"},
                        "note": "ext.clear() zera apenas 0xB010; tb.alunos em 0xB050 mantém \"Ana\".",
                        "cells": [
                            {"idx": 0, "addr": "0xB010", "label": "ext", "val": "[]", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0xB050", "label": "tb.alunos", "val": "[\"Ana\"]", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0xB090", "label": "vis", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"vis": "Unmodifiable[\"Ana\"]", "tb.alunos.size": "1"},
                        "note": "getAlunos() devolve snapshot não-modificável; qualquer tentativa de vis.clear() falha com UnsupportedOperationException.",
                        "cells": [
                            {"idx": 0, "addr": "0xB010", "label": "ext", "val": "[]", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0xB050", "label": "tb.alunos", "val": "[\"Ana\"]", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0xB090", "label": "vis", "val": "ReadOnly[\"Ana\"]", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQ_POO3 = [
    {
        "id": "poo-enc-q1",
        "category": "poo-encapsulamento",
        "subtopic": "3.1 Encapsulamento e Ocultamento",
        "level": "Básico",
        "title": "Objetivo central do ocultamento de informação",
        "stem": "Qual é o principal benefício arquitetural do ocultamento de informação (information hiding) ao declarar atributos de uma classe como `private` e expor métodos públicos?",
        "code": "",
        "options": [
            "Eliminar a necessidade de instanciar objetos com o operador new.",
            "Fazer com que a JVM execute todos os métodos automaticamente em paralelo.",
            "Permitir que a representação interna da classe mude sem quebrar o código cliente que respeita sua interface pública.",
            "Garantir que todos os objetos da classe sejam salvos automaticamente em banco de dados.",
            "Impedir que métodos da própria classe acessem seus atributos."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: o ocultamento de informação isola detalhes internos sujeitos a mudança atrás de uma interface pública estável.",
        "steps": [
            "O código cliente passa a depender apenas do contrato público (métodos), não de campos internos.",
            "Alterar a estrutura interna (ex.: trocar double por centavos em long) preserva compatibilidade com quem chama os métodos."
        ],
        "optionExplanations": [
            "Incorreta: encapsulamento não dispensa a instanciação de objetos com new.",
            "Incorreta: modificadores de acesso não criam paralelismo automático.",
            "Correta: desacopla clientes da representação interna e protege invariantes.",
            "Incorreta: persistência exige código específico (JDBC/arquivos), não apenas private.",
            "Incorreta: métodos da própria classe têm acesso total aos seus campos private."
        ],
        "solutionCode": """// Se 'private double saldo' virar 'private long saldoCentavos', getSaldo() continua igual."""
    },
    {
        "id": "poo-enc-q2",
        "category": "poo-encapsulamento",
        "subtopic": "3.1 Encapsulamento e Ocultamento",
        "level": "Básico",
        "title": "Encapsulamento além da sintaxe",
        "stem": "Um estudante declara todos os atributos de `Pedido` como `private`, mas cria `getTotal()` e `setTotal(double t)` públicos que apenas atribuem `this.total = t;` sem qualquer validação. Sobre essa prática, é correto afirmar:",
        "code": "",
        "options": [
            "Há encapsulamento sintático dos campos, mas o modelo continua frágil porque não protege invariantes nem encapsula regras de negócio.",
            "Trata-se do padrão mais recomendado em Java, pois todo atributo privado deve obrigatoriamente ter um par get/set.",
            "O compilador bloqueará qualquer chamada a setTotal(-100) automaticamente.",
            "A classe passa a ser imutável por usar private.",
            "O desempenho cai pela metade por causa da verificação de visibilidade em tempo de execução."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: private com setters cegos protege apenas o nome do campo, mas permite estados inválidos como total negativo.",
        "steps": [
            "Encapsular de verdade envolve proteger invariantes e expor operações de negócio.",
            "Um setter cego permite que código externo coloque total = -100, violando o domínio."
        ],
        "optionExplanations": [
            "Correta: sem proteção de invariantes e operações coesas, o setter cego equivale quase a um campo público.",
            "Incorreta: nem todo atributo privado deve ter setter público.",
            "Incorreta: o compilador só verifica tipos, não regras de domínio como valor >= 0.",
            "Incorreta: ter setter público torna a classe mutável.",
            "Incorreta: visibilidade é verificada em compilação e não degrada desempenho."
        ],
        "solutionCode": """// Melhor: remover setTotal() e calcular o total internamente a partir dos itens."""
    },
    {
        "id": "poo-enc-q3",
        "category": "poo-encapsulamento",
        "subtopic": "3.2 Modificadores de Acesso",
        "level": "Básico",
        "title": "Visibilidade padrão (package-private) em Java",
        "stem": "Considere o atributo `double taxa;` declarado dentro de `class Tarifa` no pacote `br.ifam.financas`, sem nenhum modificador explícito (`private`, `protected` ou `public`). Quem pode acessar `taxa` diretamente?",
        "code": "",
        "options": [
            "Apenas a própria classe Tarifa.",
            "Qualquer classe de qualquer pacote do projeto.",
            "Apenas subclasses de Tarifa em qualquer pacote.",
            "Nenhuma classe, pois o código não compila sem modificador.",
            "A própria classe Tarifa e todas as demais classes declaradas no mesmo pacote br.ifam.financas."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: omitir o modificador em Java define visibilidade de pacote (package-private / default).",
        "steps": [
            "Em Java existem 4 níveis de acesso: private, padrão de pacote, protected e public.",
            "Sem palavra-chave explícita, o membro fica acessível a todo o pacote atual, mas oculto para outros pacotes."
        ],
        "optionExplanations": [
            "Incorreta: acesso exclusivo à própria classe exige a palavra-chave private.",
            "Incorreta: acesso irrestrito exige public.",
            "Incorreta: subclasses de outros pacotes só acessam membros protected ou public.",
            "Incorreta: omitir modificador é totalmente válido em Java.",
            "Correta: padrão de pacote libera acesso dentro do mesmo package."
        ],
        "solutionCode": """// package br.ifam.financas; class Tarifa { double taxa; } // visivel no pacote (~)"""
    },
    {
        "id": "poo-enc-q4",
        "category": "poo-encapsulamento",
        "subtopic": "3.2 Modificadores de Acesso",
        "level": "Intermediário",
        "title": "Diferença entre protected e package-private",
        "stem": "Uma classe `B` está no pacote `pacote2` e herda (`extends`) da classe `A`, que está no pacote `pacote1`. Quais membros de `A` a classe `B` consegue acessar diretamente por herança?",
        "code": "",
        "options": [
            "Apenas os membros public.",
            "Os membros public e protected.",
            "Os membros public, protected e package-private.",
            "Todos os membros, inclusive private.",
            "Apenas os membros package-private."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: fora do pacote original, uma subclasse acessa membros public e protected, mas não package-private nem private.",
        "steps": [
            "Como B está em pacote2 (diferente de pacote1), membros sem modificador (package-private) ficam bloqueados.",
            "Membros private nunca são visíveis fora de A.",
            "Restam apenas public (+) e protected (#)."
        ],
        "optionExplanations": [
            "Incorreta: protected existe justamente para liberar acesso a subclasses mesmo em outro pacote.",
            "Correta: public e protected são visíveis para subclasses em outros pacotes.",
            "Incorreta: package-private não atravessa fronteira de pacote nem mesmo via herança.",
            "Incorreta: private é estritamente restrito à própria classe A.",
            "Incorreta: package-private fica inacessível em pacote2."
        ],
        "solutionCode": """// Em pacote1.A: protected int x;  // Em pacote2.B extends A: x e visivel!"""
    },
    {
        "id": "poo-enc-q5",
        "category": "poo-encapsulamento",
        "subtopic": "3.2 Modificadores de Acesso",
        "level": "Intermediário",
        "title": "Visibilidade de private entre objetos da mesma classe",
        "stem": "No método `transferirPara(Conta destino, double valor)` dentro da classe `Conta`, o código executa `destino.saldo += valor;`, sendo `saldo` declarado como `private double saldo;`. O que acontece ao compilar?",
        "code": "public class Conta {\n    private double saldo;\n    public void transferirPara(Conta destino, double valor) {\n        this.saldo -= valor;\n        destino.saldo += valor;\n    }\n}",
        "options": [
            "Erro de compilação, pois private impede acessar o atributo de outro objeto (destino).",
            "Erro em tempo de execução (IllegalAccessException).",
            "Compila apenas se destino e this apontarem para o mesmo endereço.",
            "Compila e executa normalmente, pois em Java o controle de private é por classe, e não por instância.",
            "Compila apenas se saldo for declarado como protected."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: em Java, private restringe o acesso ao nível da classe; métodos de Conta podem acessar campos private de qualquer outra instância de Conta.",
        "steps": [
            "A regra de acesso em Java é verificada no escopo da classe (Conta), não de um objeto isolado.",
            "Como transferirPara está definido dentro de Conta e destino é do tipo Conta, destino.saldo é perfeitamente legal."
        ],
        "optionExplanations": [
            "Incorreta: private é por classe, permitindo acesso em destino (outro objeto Conta) dentro de métodos de Conta.",
            "Incorreta: não lança exceção alguma.",
            "Incorreta: funciona para qualquer instância válida de Conta.",
            "Correta: é exatamente por isso que equals(Object) e transferirPara(Conta) acessam atributos privados do outro objeto.",
            "Incorreta: não há necessidade de relaxar para protected."
        ],
        "solutionCode": """// Dentro de class Conta: outro.saldo funciona normalmente mesmo com private double saldo."""
    },
    {
        "id": "poo-enc-q6",
        "category": "poo-encapsulamento",
        "subtopic": "3.3 Getters, Setters e Invariantes",
        "level": "Básico",
        "title": "O que é uma invariante de objeto",
        "stem": "Na modelagem de uma classe `Data` com campos privados `dia`, `mes` e `ano`, qual afirmação descreve corretamente o conceito de **invariante**?",
        "code": "",
        "options": [
            "Um atributo que nunca pode ser lido por getters.",
            "Uma condição lógica de consistência (como mes entre 1 e 12 e dia válido para aquele mês) que deve valer após o construtor e após qualquer método público.",
            "Qualquer variável local declarada dentro de um método static.",
            "Um método que não recebe parâmetros e retorna void.",
            "Um comentário Javadoc escrito antes da assinatura da classe."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: invariante é a propriedade de consistência que o objeto garante manter verdadeira durante todo o seu ciclo de vida.",
        "steps": [
            "O construtor estabelece a invariante inicial (ex.: 1 <= mes <= 12).",
            "Todos os métodos mutadores preservam essa invariante, rejeitando entradas que a quebrem."
        ],
        "optionExplanations": [
            "Incorreta: getters podem ler normalmente atributos envolvidos em invariantes.",
            "Correta: invariante = regra de integridade que sempre vale para o objeto observável.",
            "Incorreta: variáveis locais não definem invariante de instância.",
            "Incorreta: isso descreve apenas uma assinatura de método.",
            "Incorreta: documentação ajuda a comunicar a invariante, mas não é a invariante em si."
        ],
        "solutionCode": """// Invariante de Data: 1 <= mes <= 12 e 1 <= dia <= diasDoMes(mes, ano)."""
    },
    {
        "id": "poo-enc-q7",
        "category": "poo-encapsulamento",
        "subtopic": "3.3 Getters, Setters e Invariantes",
        "level": "Intermediário",
        "title": "Brecha de invariante no construtor",
        "stem": "Analise a classe `Funcionario` abaixo. Por que a invariante `salario >= 1412.0` pode ser violada mesmo com `setSalario` validado?",
        "code": "public class Funcionario {\n    private double salario;\n    public Funcionario(double salario) {\n        this.salario = salario;\n    }\n    public void setSalario(double salario) {\n        if (salario < 1412.0) throw new IllegalArgumentException();\n        this.salario = salario;\n    }\n}",
        "options": [
            "Porque o construtor atribui this.salario = salario diretamente sem chamar setSalario(salario) nem validar o valor inicial.",
            "Porque o método setSalario retorna void em vez de boolean.",
            "Porque private double salario deveria ser static.",
            "Porque IllegalArgumentException não existe em Java.",
            "Porque o construtor não é static."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: new Funcionario(500.0) cria um objeto já com salário inválido porque o construtor ignorou a validação.",
        "steps": [
            "O construtor faz atribuição direta this.salario = salario.",
            "Chamar setSalario(salario) no construtor fecha a brecha e evita duplicar a regra."
        ],
        "optionExplanations": [
            "Correta: sem validação no construtor, objetos já nascem quebrando a invariante.",
            "Incorreta: lançar exceção em setter void é idiomático para invariantes.",
            "Incorreta: salário é atributo de instância, jamais static.",
            "Incorreta: IllegalArgumentException faz parte de java.lang.",
            "Incorreta: construtores nunca levam static."
        ],
        "solutionCode": """public Funcionario(double salario) { setSalario(salario); }"""
    },
    {
        "id": "poo-enc-q8",
        "category": "poo-encapsulamento",
        "subtopic": "3.4 Comportamento Rico vs. Modelo Anêmico",
        "level": "Intermediário",
        "title": "Identificando um Modelo Anêmico",
        "stem": "Qual característica denuncia fortemente que um sistema está usando um **Modelo de Domínio Anêmico**?",
        "code": "",
        "options": [
            "As classes encapsulam regras de negócio em métodos como aprovar() e calcularJuros().",
            "Os atributos de instância são privados e imutáveis.",
            "Os objetos possuem construtores validados e métodos fábrica.",
            "As classes de domínio possuem apenas atributos com getters e setters mecânicos, enquanto toda a lógica fica em classes externas tipo ContaService ou Utils.",
            "As classes utilizam composição com losango preenchido na UML."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: modelo anêmico separa dados (classes apenas com get/set) da lógica (procedimentos externos), reproduzindo estilo procedural.",
        "steps": [
            "Na OO rica, cada objeto é responsável por suas próprias regras e transições de estado.",
            "Quando uma classe vira só um saco de getters e setters, perde-se coesão e proteção de invariantes."
        ],
        "optionExplanations": [
            "Incorreta: isso é sinal de modelo rico, não anêmico.",
            "Incorreta: imutabilidade com comportamento é prática saudável.",
            "Incorreta: fábricas e construtores validados reforçam o domínio.",
            "Correta: classes sem comportamento real (só get/set) caracterizam o antipadrão de modelo anêmico.",
            "Incorreta: composição é técnica estrutural positiva."
        ],
        "solutionCode": """// Anemico: c.setSaldo(c.getSaldo() - v);  |  Rico: c.sacar(v);"""
    },
    {
        "id": "poo-enc-q9",
        "category": "poo-encapsulamento",
        "subtopic": "3.4 Comportamento Rico vs. Modelo Anêmico",
        "level": "Intermediário",
        "title": "Princípio Tell, Don't Ask",
        "stem": "Considere o princípio *Tell, Don't Ask* na refatoração de código orientado a objetos. Qual trecho exemplifica melhor esse princípio para aplicar um desconto em um `Pedido`?",
        "code": "",
        "options": [
            "if (p.getStatus().equals(\"ABERTO\")) { p.setTotal(p.getTotal() * 0.9); }",
            "double t = p.total; p.total = t * 0.9;",
            "p.aplicarDesconto(10.0);",
            "PedidoUtils.calcularNovoTotal(p.getItens(), p.getCupom());",
            "p.setItens(new ArrayList<>());"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: em vez de perguntar o estado para alterar por fora, dizemos ao objeto Pedido para aplicar o desconto internamente.",
        "steps": [
            "Pedir dados com getters para tomar decisões e gravar via setters espalha regras de negócio.",
            "p.aplicarDesconto(10.0) mantém a verificação de status e o cálculo dentro de Pedido."
        ],
        "optionExplanations": [
            "Incorreta: pergunta status e total e muta via setTotal externo (viola Tell, Don't Ask).",
            "Incorreta: acessa campo público diretamente.",
            "Correta: delega a decisão e atualização ao próprio objeto detentor do estado.",
            "Incorreta: extrai coleções internas para um procedimento externo.",
            "Incorreta: apenas substitui a lista via setter cego."
        ],
        "solutionCode": """// Dentro de Pedido: public void aplicarDesconto(double pct) { if (aberto && pct > 0 && pct <= 50) ... }"""
    },
    {
        "id": "poo-enc-q10",
        "category": "poo-encapsulamento",
        "subtopic": "3.5 Fábricas Estáticas e Cópia Defensiva",
        "level": "Intermediário",
        "title": "Vantagem de fábrica estática simples",
        "stem": "Por que classes Java frequentemente usam métodos fábrica estáticos (como `Temperatura.deCelsius(25.0)` e `Temperatura.deFahrenheit(77.0)`) com construtor `private` em vez de múltiplos construtores públicos?",
        "code": "",
        "options": [
            "Porque Java permite no máximo um construtor por classe.",
            "Porque métodos estáticos não alocam memória na Heap.",
            "Porque métodos estáticos executam sem JVM.",
            "Porque construtores privados tornam a classe abstrata.",
            "Porque métodos fábrica têm nomes descritivos que evitam ambiguidade de assinatura (dois construtores com 1 double não compilam) e podem validar ou reutilizar instâncias."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: não é possível ter dois construtores com a mesma assinatura Temperatura(double); fábricas estáticas dão nomes claros à intenção.",
        "steps": [
            "Construtores têm sempre o mesmo nome da classe, impedindo duas assinaturas (double) distintas.",
            "deCelsius(double) e deFahrenheit(double) resolvem a ambiguidade com clareza e controle de criação."
        ],
        "optionExplanations": [
            "Incorreta: Java aceita sobrecarga de vários construtores desde que mudem os parâmetros.",
            "Incorreta: a fábrica chama new internamente e aloca o objeto na Heap normalmente.",
            "Incorreta: todo bytecode Java roda na JVM.",
            "Incorreta: construtor private não torna a classe abstract.",
            "Correta: nomes expressivos, desambiguação de assinaturas e controle de instanciação."
        ],
        "solutionCode": """Temperatura t = Temperatura.deCelsius(36.5);"""
    },
    {
        "id": "poo-enc-q11",
        "category": "poo-encapsulamento",
        "subtopic": "3.5 Fábricas Estáticas e Cópia Defensiva",
        "level": "Avançado",
        "title": "Cópia defensiva de objeto mutável Date",
        "stem": "Uma classe imutável `Evento` possui `private final Date inicio;` (lembrando que `java.util.Date` é mutável). Como o construtor e `getInicio()` devem ser escritos para impedir mutação externa?",
        "code": "",
        "options": [
            "Apenas usar private final Date inicio; já impede que inicio.setTime(0) altere a data.",
            "Clonar na entrada (this.inicio = new Date(inicio.getTime())) e clonar na saída (return new Date(this.inicio.getTime())).",
            "Fazer cópia defensiva apenas no construtor, pois o getter é somente leitura.",
            "Retornar this.inicio diretamente, pois final congela todos os atributos internos de Date.",
            "Converter o campo para public Date inicio."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: final impede apenas reatribuir a referência; para blindar um objeto mutável como Date é obrigatório copiar na entrada e na saída.",
        "steps": [
            "Sem cópia na entrada, o chamador guarda a referência original e muda a data via original.setTime(...).",
            "Sem cópia na saída, evento.getInicio().setTime(...) altera o objeto interno de Evento."
        ],
        "optionExplanations": [
            "Incorreta: final impede reatribuir this.inicio = outra, não impede chamar métodos mutadores em Date.",
            "Correta: cópia defensiva dupla (entrada e saída) isola totalmente a referência mutável.",
            "Incorreta: esquecer o getter deixa a porta aberta para getInicio().setTime(...).",
            "Incorreta: final em referência não torna o objeto apontado imutável.",
            "Incorreta: expor como public destrói o encapsulamento."
        ],
        "solutionCode": """public Date getInicio() { return new Date(this.inicio.getTime()); }"""
    },
    {
        "id": "poo-enc-q12",
        "category": "poo-encapsulamento",
        "subtopic": "3.6 Diagramas de Classes UML",
        "level": "Básico",
        "title": "Símbolos de visibilidade na UML",
        "stem": "Em um Diagrama de Classes UML, um atributo aparece anotado como `# limiteCredito : double` e um método como `~ recalcular() : void`. Quais são, respectivamente, as visibilidades em Java?",
        "code": "",
        "options": [
            "private e public",
            "public e protected",
            "protected e package-private (padrão de pacote)",
            "package-private e private",
            "protected e private"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: na UML, # representa protected e ~ representa visibilidade de pacote (package-private).",
        "steps": [
            "Tabela UML: '-' = private, '+' = public, '#' = protected, '~' = package-private.",
            "Portanto, # -> protected e ~ -> package-private."
        ],
        "optionExplanations": [
            "Incorreta: private é '-' e public é '+'.",
            "Incorreta: public é '+'.",
            "Correta: # mapeia para protected e ~ mapeia para acesso de pacote.",
            "Incorreta: inverteria a notação.",
            "Incorreta: private usa '-'."
        ],
        "solutionCode": """// - private | + public | # protected | ~ package"""
    },
    {
        "id": "poo-enc-q13",
        "category": "poo-encapsulamento",
        "subtopic": "3.6 Diagramas de Classes UML",
        "level": "Básico",
        "title": "Três compartimentos da classe UML",
        "stem": "Na notação padrão de um Diagrama de Classes UML, o que representam, de cima para baixo, os três compartimentos de uma classe?",
        "code": "",
        "options": [
            "Nome da classe; Atributos; Operações (métodos).",
            "Pacote; Construtores; Destrutores.",
            "Chave primária; Chave estrangeira; Índices.",
            "Atributos; Nome da classe; Dependências.",
            "Interfaces; Métodos privados; Variáveis locais."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: o retângulo UML divide-se em (1) Nome da Classe, (2) Atributos e (3) Operações/Métodos.",
        "steps": [
            "Topo: identificação da classe.",
            "Meio: atributos com visibilidade e tipo.",
            "Base: operações com visibilidade, parâmetros e tipo de retorno."
        ],
        "optionExplanations": [
            "Correta: ordem padrão da especificação UML.",
            "Incorreta: UML não divide compartimentos dessa forma.",
            "Incorreta: PK/FK são conceitos do modelo relacional, não dos 3 compartimentos UML de classe.",
            "Incorreta: o nome vem sempre no topo.",
            "Incorreta: variáveis locais de métodos não aparecem no diagrama de classes."
        ],
        "solutionCode": """/* [ Nome ] / [ - atr : Tipo ] / [ + op() : Ret ] */"""
    },
    {
        "id": "poo-enc-q14",
        "category": "poo-encapsulamento",
        "subtopic": "3.7 Dependência (Usa-um)",
        "level": "Intermediário",
        "title": "Reconhecendo Dependência no código Java",
        "stem": "Qual trecho de código Java caracteriza um relacionamento de **Dependência** (`A - - -> B`) entre `A` e `B`, e não uma Associação?",
        "code": "",
        "options": [
            "class A { private B b; }",
            "class A { private List<B> bs = new ArrayList<>(); }",
            "class A extends B { }",
            "class A implements B { }",
            "class A { public void processar(B b) { b.executar(); } } (sem atributo do tipo B)"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: quando A apenas recebe B como parâmetro, retorna B ou usa B localmente sem armazená-lo como atributo, temos dependência ('usa-um').",
        "steps": [
            "Atributo de instância (private B b ou List<B>) indica vínculo estrutural (associação/agregação/composição).",
            "extends indica herança; implements indica realização.",
            "Uso pontual em parâmetro/variável local sem atributo é dependência."
        ],
        "optionExplanations": [
            "Incorreta: atributo de instância configura associação.",
            "Incorreta: lista como atributo configura associação de multiplicidade *.",
            "Incorreta: extends é herança (generalização).",
            "Incorreta: implements é realização de interface.",
            "Correta: uso transitório via parâmetro sem reter referência em atributo é dependência."
        ],
        "solutionCode": """// Dependencia: B aparece em parametro, retorno ou variavel local de metodo de A."""
    },
    {
        "id": "poo-enc-q15",
        "category": "poo-encapsulamento",
        "subtopic": "3.7 Dependência (Usa-um)",
        "level": "Básico",
        "title": "Notação gráfica da Dependência na UML",
        "stem": "Como o relacionamento de dependência entre duas classes é desenhado em um Diagrama de Classes UML?",
        "code": "",
        "options": [
            "Linha contínua com losango preenchido na classe cliente.",
            "Linha contínua com losango vazado na classe fornecedora.",
            "Linha contínua com triângulo fechado apontando para a superclasse.",
            "Seta tracejada apontando da classe que usa para a classe usada.",
            "Duas linhas paralelas sem setas."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: dependência é representada por linha tracejada com seta aberta partindo do dependente para o fornecedor.",
        "steps": [
            "Losango preenchido = composição; losango vazado = agregação.",
            "Triângulo fechado + linha contínua = herança.",
            "Linha tracejada + seta aberta = dependência."
        ],
        "optionExplanations": [
            "Incorreta: descreve composição.",
            "Incorreta: descreve agregação.",
            "Incorreta: descreve generalização/herança.",
            "Correta: notação padrão UML para dependência.",
            "Incorreta: não existe essa notação em UML."
        ],
        "solutionCode": """// ClasseA - - - -> ClasseB  (A usa temporariamente B)"""
    },
    {
        "id": "poo-enc-q16",
        "category": "poo-encapsulamento",
        "subtopic": "3.8 Associação Simples",
        "level": "Intermediário",
        "title": "Navegabilidade Unidirecional vs. Bidirecional",
        "stem": "Em um sistema acadêmico, `Matricula` possui um campo `private Aluno aluno;`, mas `Aluno` não possui nenhuma referência nem lista para `Matricula`. Como esse relacionamento é classificado?",
        "code": "",
        "options": [
            "Dependência semântica transitória.",
            "Associação unidirecional navegável de Matricula para Aluno.",
            "Associação bidirecional obrigatória.",
            "Composição onde Aluno é parte destruída com Matricula.",
            "Herança múltipla."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: existe atributo de instância apenas em Matricula apontando para Aluno, caracterizando associação unidirecional.",
        "steps": [
            "Como Matricula guarda private Aluno aluno como atributo, é uma associação (não mera dependência).",
            "Como apenas Matricula conhece Aluno, a navegabilidade é unidirecional (Matricula -> Aluno)."
        ],
        "optionExplanations": [
            "Incorreta: há atributo permanente de instância, logo não é mera dependência.",
            "Correta: navegabilidade em um único sentido.",
            "Incorreta: bidirecional exigiria referência também em Aluno.",
            "Incorreta: Aluno existe independentemente da matrícula (não é parte composta).",
            "Incorreta: não há relação 'é-um'."
        ],
        "solutionCode": """// Matricula ---> Aluno (apenas Matricula tem atributo Aluno)"""
    },
    {
        "id": "poo-enc-q17",
        "category": "poo-encapsulamento",
        "subtopic": "3.8 Associação Simples",
        "level": "Avançado",
        "title": "Risco da associação bidirecional sem sincronia",
        "stem": "Qual é o principal cuidado de engenharia ao implementar uma associação bidirecional entre `Departamento` (lista de funcionários) e `Funcionario` (referência ao departamento)?",
        "code": "",
        "options": [
            "Garantir que ambos os atributos sejam public static.",
            "Evitar o uso de construtores nas duas classes.",
            "Manter os dois lados sincronizados em um único método coordenador para que um funcionário não aponte para o Depto B enquanto ainda consta na lista do Depto A.",
            "Declarar a lista do departamento como array de tamanho fixo 1.",
            "Usar apenas tipos primitivos int em vez de referências."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: associações bidirecionais exigem invariante de integridade referencial em memória mantendo ambos os ponteiros consistentes.",
        "steps": [
            "Se só um lado for atualizado, os objetos passam a se contradizer na Heap.",
            "Por isso prefere-se associação unidirecional sempre que possível; quando bidirecional, sincronize remoção e adição juntas."
        ],
        "optionExplanations": [
            "Incorreta: static compartilharia o mesmo valor entre todas as instâncias.",
            "Incorreta: construtores ajudam a inicializar de modo válido.",
            "Correta: sincronizar os dois sentidos preserva a consistência do grafo de objetos.",
            "Incorreta: impede múltiplos funcionários.",
            "Incorreta: deixaria de ser associação direta entre objetos."
        ],
        "solutionCode": """// Ao transferir depto: deptoAntigo.remover(f); deptoNovo.adicionar(f); f.atualizarDepto(deptoNovo);"""
    },
    {
        "id": "poo-enc-q18",
        "category": "poo-encapsulamento",
        "subtopic": "3.9 Agregação (◇)",
        "level": "Básico",
        "title": "Semântica da Agregação UML",
        "stem": "Qual exemplo representa melhor um relacionamento de **Agregação** (losango vazado `◇`), com partes de ciclo de vida independente do todo?",
        "code": "",
        "options": [
            "Playlist ◇— Musica: se o usuário apagar a Playlist, as músicas do catálogo continuam existindo e podem estar em outras playlists.",
            "NotaFiscal ◆— ItemNotaFiscal: os itens só existem dentro daquela nota e somem se ela for cancelada.",
            "Relatorio - - -> Impressora: o relatório apenas recebe a impressora como parâmetro em imprimir().",
            "Gerente —▷ Funcionario: Gerente é um tipo especializado de Funcionario.",
            "Casa ◆— Comodo: um quarto não existe isolado fora da casa."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: Playlist agrega Músicas; as músicas existem antes da playlist, podem ser compartilhadas e sobrevivem ao fim dela.",
        "steps": [
            "Agregação = todo-parte fraco (◇) com existência independente e possibilidade de compartilhamento.",
            "Playlist e Musica atendem perfeitamente a essa definição."
        ],
        "optionExplanations": [
            "Correta: músicas são independentes e compartilháveis entre playlists.",
            "Incorreta: relação dependente exclusiva é composição (◆).",
            "Incorreta: uso pontual em método é dependência.",
            "Incorreta: relação 'é-um' é herança.",
            "Incorreta: cômodo não sobrevive sem a casa (composição)."
        ],
        "solutionCode": """// Playlist recebe Musica ja existente: playlist.adicionar(musica);"""
    },
    {
        "id": "poo-enc-q19",
        "category": "poo-encapsulamento",
        "subtopic": "3.9 Agregação (◇)",
        "level": "Intermediário",
        "title": "Implementação idiomática de Agregação em Java",
        "stem": "Como a agregação (`Departamento ◇— Professor`) costuma ser codificada em Java para refletir o ciclo de vida independente da parte?",
        "code": "",
        "options": [
            "Departamento faz extends Professor.",
            "Departamento instancia new Professor() dentro de um bloco privado sem jamais aceitar parâmetros externos.",
            "Professor não pode ser referenciado por nenhuma variável na classe Main.",
            "As instâncias de Professor são criadas externamente e passadas ao Departamento por parâmetro (construtor ou método adicionar).",
            "Departamento armazena apenas o número inteiro de professores, sem referências."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: na agregação, a parte nasce fora do todo e sua referência é injetada nele.",
        "steps": [
            "Como Professor tem ciclo de vida próprio, ele é instanciado fora de Departamento.",
            "Departamento recebe Professor via construtor ou método adicionarProfessor(Professor p)."
        ],
        "optionExplanations": [
            "Incorreta: extends significa herança ('é-um'), não agregação ('tem-um').",
            "Incorreta: criação exclusiva interna caracteriza composição.",
            "Incorreta: justamente por ser independente, costuma haver referências externas.",
            "Correta: injeção da referência pronta caracteriza agregação.",
            "Incorreta: não modelaria a associação estrutural entre os objetos."
        ],
        "solutionCode": """Professor p = new Professor("Marina"); depto.adicionar(p);"""
    },
    {
        "id": "poo-enc-q20",
        "category": "poo-encapsulamento",
        "subtopic": "3.10 Composição (◆)",
        "level": "Intermediário",
        "title": "Características essenciais da Composição UML",
        "stem": "Quais duas propriedades distinguem rigorosamente uma **Composição (`◆`)** de uma simples Agregação (`◇`)?",
        "code": "",
        "options": [
            "Uso obrigatório de herança e métodos estáticos.",
            "Navegabilidade sempre bidirecional e atributos públicos.",
            "Compartilhamento livre da parte entre vários todos e ciclo independente.",
            "Seta tracejada na UML e ausência de atributos de instância.",
            "Posse exclusiva da parte pelo todo e dependência de ciclo de vida (quando o todo morre, suas partes não sobrevivem isoladas)."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: na composição, uma parte pertence a um único todo por vez e seu ciclo de vida está atrelado ao dele.",
        "steps": [
            "Composição (◆) implica posse exclusiva (uma parte não é compartilhada entre dois todos simultaneamente).",
            "Também implica vida dependente: o todo cria/gerencia as partes e não as deixa escapar como referências soltas."
        ],
        "optionExplanations": [
            "Incorreta: composição não depende de herança nem de static.",
            "Incorreta: composição normalmente tem encapsulamento privado e pode ser unidirecional.",
            "Incorreta: isso descreve agregação, não composição.",
            "Incorreta: descreve dependência.",
            "Correta: posse exclusiva + ciclo de vida dependente."
        ],
        "solutionCode": """// Pedido cria e guarda exclusivamente suas instancias de ItemPedido."""
    },
    {
        "id": "poo-enc-q21",
        "category": "poo-encapsulamento",
        "subtopic": "3.10 Composição (◆)",
        "level": "Avançado",
        "title": "Equivalência entre Composição UML e MPIBD (MER/SQL)",
        "stem": "Ao cruzar POO com Modelagem e Projeto de Banco de Dados (MPIBD), a composição UML (`Pedido ◆— ItemPedido`) corresponde mais fielmente a qual construção do MER/SQL?",
        "code": "",
        "options": [
            "Visão materializada sem chave primária.",
            "Relacionamento N:M com tabela associativa independente sem restrições.",
            "Entidade fraca no MER cuja existência depende da entidade forte e, no SQL, chave estrangeira com ON DELETE CASCADE.",
            "Chave estrangeira anulável com ON DELETE SET NULL.",
            "Tabela isolada sem nenhuma chave estrangeira."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: entidade fraca no MER e ON DELETE CASCADE no SQL refletem a dependência de existência da composição.",
        "steps": [
            "Na composição, se o todo (Pedido) for destruído, as partes (ItemPedido) também são removidas.",
            "No MER isso é modelado como entidade fraca, traduzida para FK NOT NULL + ON DELETE CASCADE em SQL."
        ],
        "optionExplanations": [
            "Incorreta: não modela dependência existencial.",
            "Incorreta: relacionamentos N:M entre entidades fortes equivalem a associações/agregações.",
            "Correta: entidade fraca + cascata de exclusão capturam perfeitamente a composição.",
            "Incorreta: SET NULL indica sobrevivência da parte sem o todo (agregação/associação opcional).",
            "Incorreta: sem FK não há vínculo estrutural."
        ],
        "solutionCode": """/* SQL: FOREIGN KEY (pedido_id) REFERENCES pedido(id) ON DELETE CASCADE */"""
    },
    {
        "id": "poo-enc-q22",
        "category": "poo-encapsulamento",
        "subtopic": "3.11 Multiplicidade em UML",
        "level": "Básico",
        "title": "Tradução de multiplicidade 0..1 e 1..*",
        "stem": "No diagrama UML, `Pedido` possui multiplicidade `1` para `Cliente`, `0..1` para `Cupom` e `1..*` para `ItemPedido`. Como esses três campos são mapeados em Java?",
        "code": "",
        "options": [
            "Três listas ArrayList distintas sem nenhuma validação.",
            "Cliente como campo obrigatório não-nulo; Cupom como campo que pode ser null (ou Optional); e ItemPedido como List<ItemPedido> validada para ter ao menos 1 elemento.",
            "Cliente como String, Cupom como boolean e ItemPedido como int.",
            "Apenas atributos static para economizar memória.",
            "Cliente opcional, Cupom obrigatório e ItemPedido permitindo lista vazia sem restrição."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: 1 exige referência não-nula; 0..1 admite ausência (null/Optional); 1..* mapeia para coleção com checagem de tamanho >= 1.",
        "steps": [
            "Multiplicidade 1 -> referência obrigatória (checagem != null no construtor).",
            "Multiplicidade 0..1 -> referência opcional (pode iniciar null).",
            "Multiplicidade 1..* -> coleção (List) com invariante de pelo menos 1 item."
        ],
        "optionExplanations": [
            "Incorreta: 1 e 0..1 são referências singulares, não listas.",
            "Correta: traduz exatamente cada cardinalidade com suas respectivas invariantes.",
            "Incorreta: altera os tipos de domínio e remove a coleção de itens.",
            "Incorreta: static compartilharia dados entre pedidos diferentes.",
            "Incorreta: inverte os significados de 1 e 0..1 e ignora o limite mínimo de 1..*."
        ],
        "solutionCode": """// 1: Cliente cliente (non-null) | 0..1: Cupom cupom | 1..*: List<ItemPedido> itens (size >= 1)"""
    },
    {
        "id": "poo-enc-q23",
        "category": "poo-encapsulamento",
        "subtopic": "3.11 Multiplicidade em UML",
        "level": "Intermediário",
        "title": "Lado correto da multiplicidade na associação",
        "stem": "Considere a leitura de multiplicidade na linha `Empresa [1] ——— [*] Funcionario`. O que essa notação significa?",
        "code": "",
        "options": [
            "Cada Funcionario está vinculado a exatamente 1 Empresa, e cada Empresa pode possuir 0 ou muitos Funcionarios.",
            "Cada Empresa possui exatamente 1 Funcionario.",
            "Cada Funcionario possui muitas Empresas e nenhuma Empresa possui funcionários.",
            "A associação é obrigatoriamente de dependência sem atributos.",
            "Nem Empresa nem Funcionario podem ser instanciados."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: lê-se a multiplicidade na extremidade oposta — uma Empresa tem * Funcionários; um Funcionário pertence a 1 Empresa.",
        "steps": [
            "Partindo de Empresa em direção a Funcionario, olhamos o '*' junto a Funcionario (uma Empresa -> muitos Funcionarios).",
            "Partindo de Funcionario em direção a Empresa, olhamos o '1' junto a Empresa (um Funcionario -> 1 Empresa)."
        ],
        "optionExplanations": [
            "Correta: leitura padrão da UML (igual à leitura de cardinalidade em direção à entidade alvo).",
            "Incorreta: inverteu os lados da multiplicidade.",
            "Incorreta: leu ao contrário.",
            "Incorreta: linha sólida com multiplicidade indica associação.",
            "Incorreta: multiplicidade descreve instâncias em tempo de execução."
        ],
        "solutionCode": """// Empresa (1) --- (*) Funcionario  =>  Empresa tem List<Funcionario>."""
    },
    {
        "id": "poo-enc-q24",
        "category": "poo-encapsulamento",
        "subtopic": "3.12 Coesão e Acoplamento",
        "level": "Básico",
        "title": "O binômio ideal de projeto OO",
        "stem": "Segundo boas práticas de projeto orientado a objetos (Caelum / Javanotes), qual combinação de **coesão** e **acoplamento** devemos buscar ao estruturar classes?",
        "code": "",
        "options": [
            "Baixa coesão e alto acoplamento.",
            "Baixa coesão e baixo acoplamento.",
            "Alta coesão e alto acoplamento.",
            "Coesão zero e herança múltipla.",
            "Alta coesão e baixo acoplamento."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: classes devem ter propósito único e focado (alta coesão) e depender o mínimo possível dos detalhes internos de outras classes (baixo acoplamento).",
        "steps": [
            "Alta coesão facilita leitura, testes e reutilização de cada classe.",
            "Baixo acoplamento evita efeito cascata quando uma classe muda internamente."
        ],
        "optionExplanations": [
            "Incorreta: produz código espaguete difícil de manter.",
            "Incorreta: classes confusas com muitas responsabilidades misturadas.",
            "Incorreta: alto acoplamento propaga quebras pelo sistema inteiro.",
            "Incorreta: Java nem permite herança múltipla de classes e coesão zero é caos estrutural.",
            "Correta: meta fundamental da modularidade OO."
        ],
        "solutionCode": """// Cada classe com 1 responsabilidade clara (coesao) conversando por contratos enxutos (baixo acoplamento)."""
    },
    {
        "id": "poo-enc-q25",
        "category": "poo-encapsulamento",
        "subtopic": "3.12 Coesão e Acoplamento",
        "level": "Intermediário",
        "title": "Diagnóstico de alto acoplamento",
        "stem": "A classe `RelatorioVendas` acessa diretamente campos públicos de `Cliente`, `Pedido`, `Estoque` e abre uma conexão SQL no mesmo método. Que problemas arquiteturais estão presentes?",
        "code": "",
        "options": [
            "Alta coesão e excelente encapsulamento.",
            "Excesso de imutabilidade e uso abusivo de cópias defensivas.",
            "Baixo acoplamento e conformidade total com Tell, Don't Ask.",
            "Baixa coesão (mistura regra de venda, dados e banco) e alto acoplamento (depende de detalhes internos de 3 classes).",
            "Uso correto de fábrica estática simples."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: acumular múltiplas responsabilidades reduz a coesão; acessar campos internos alheios gera alto acoplamento.",
        "steps": [
            "Misturar lógica de relatório, estoque e conexão SQL na mesma classe destrói a coesão.",
            "Ler campos diretos de outras classes faz qualquer renomeação interna quebrar RelatorioVendas."
        ],
        "optionExplanations": [
            "Incorreta: ocorre exatamente o oposto.",
            "Incorreta: não há cópia defensiva nem imutabilidade envolvida.",
            "Incorreta: depender de campos internos de 3 classes é acoplamento alto.",
            "Correta: diagnóstico preciso dos dois problemas.",
            "Incorreta: não há fábrica estática descrita."
        ],
        "solutionCode": """// Solucao: encapsular campos privados e separar DAO/Repositorio da logica de dominio."""
    },
    {
        "id": "poo-enc-q26",
        "category": "poo-encapsulamento",
        "subtopic": "3.13 Favorecer Composição sobre Herança",
        "level": "Avançado",
        "title": "Por que evitar herança apenas para reutilizar ArrayList",
        "stem": "Um programador cria `class MinhaPilha extends ArrayList<Integer>` para reaproveitar os métodos prontos de lista, acrescentando `push()` e `pop()`. Qual é a grande falha desse design?",
        "code": "",
        "options": [
            "ArrayList não aceita tipos Integer.",
            "A herança vaza métodos públicos como add(0, x) e remove(int) da superclasse, permitindo violar a invariante LIFO da pilha.",
            "Código com extends não compila em Java.",
            "Composição consumiria 100x mais memória que herança.",
            "extends cria automaticamente uma composição com losango preenchido."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: herdar de ArrayList expõe toda a API de lista indexada e quebra o contrato LIFO; usar composição (private List<Integer> dados) oculta a lista.",
        "steps": [
            "Uma Pilha NÃO 'é-uma' Lista de acesso aleatório (não deve permitir inserir no meio).",
            "Compondo private final List<Integer> dados = new ArrayList<>();, apenas push, pop e peek ficam visíveis."
        ],
        "optionExplanations": [
            "Incorreta: ArrayList<Integer> é perfeitamente válido.",
            "Correta: vazamento da API da superclasse viola o encapsulamento e as invariantes da pilha.",
            "Incorreta: extends compila normalmente.",
            "Incorreta: o custo de 1 referência privada extra é desprezível.",
            "Incorreta: extends é herança, nunca composição."
        ],
        "solutionCode": """public class MinhaPilha { private final List<Integer> dados = new ArrayList<>(); /* so push/pop */ }"""
    },
    {
        "id": "poo-enc-q27",
        "category": "poo-encapsulamento",
        "subtopic": "3.13 Favorecer Composição sobre Herança",
        "level": "Intermediário",
        "title": "Flexibilidade em tempo de execução com Composição",
        "stem": "Em comparação à herança estática, por que compor objetos colaboradores (`tem-um`) costuma tornar o sistema mais flexível?",
        "code": "",
        "options": [
            "Porque elimina todos os métodos da classe composta.",
            "Porque dispensa a criação de construtores.",
            "Porque o componente colaborador pode ser substituído ou reconfigurado dinamicamente sem alterar a hierarquia de classes nem expor detalhes internos.",
            "Porque composição permite acessar membros private de qualquer outra classe.",
            "Porque a composição transforma código Java em código C."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: composição favorece delegação por contrato e troca dinâmica de componentes sem acoplamento à superclasse.",
        "steps": [
            "Herança fixa o comportamento em tempo de compilação.",
            "Composição permite injetar ou trocar o objeto colaborador mantendo a interface do todo estável."
        ],
        "optionExplanations": [
            "Incorreta: o todo expõe seus métodos e delega internamente ao colaborador.",
            "Incorreta: construtores continuam fundamentais para inicializar o colaborador.",
            "Correta: substituição dinâmica e encapsulamento preservado.",
            "Incorreta: composição respeita integralmente private.",
            "Incorreta: não há conversão de linguagem."
        ],
        "solutionCode": """// Ex.: ServicoFrete compoe uma PoliticaCalculo que pode ser trocada sem criar subclasses."""
    },
    {
        "id": "poo-enc-q28",
        "category": "poo-encapsulamento",
        "subtopic": "3.14 Estudo de Caso Banco/Empresa",
        "level": "Intermediário",
        "title": "Migração de struct em C para classe encapsulada",
        "stem": "Na transição de `struct Conta { double saldo; double limite; };` (ATP em C) para `class Conta` em Java, qual combinação representa a evolução correta para proteger o domínio bancário?",
        "code": "",
        "options": [
            "Tornar saldo e limite private, validar abertura no construtor e expor apenas operações de negócio (depositar, sacar, getDisponivel) que mantêm saldo + limite >= 0.",
            "Manter saldo e limite como public e usar apenas métodos static no Main.",
            "Criar setSaldo(double) e setLimite(double) sem nenhuma checagem.",
            "Transformar todos os atributos em arrays de char.",
            "Eliminar o construtor e inicializar o saldo fora da classe."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: atributos privados + construtor validado + operações de domínio garantem que a invariante bancária nunca seja quebrada.",
        "steps": [
            "Protege os campos com private.",
            "Garante no construtor e nos métodos sacar/depositar que nenhuma regra de saldo/limite seja violada."
        ],
        "optionExplanations": [
            "Correta: aplica encapsulamento real e modelo rico.",
            "Incorreta: reproduz o problema da struct aberta.",
            "Incorreta: setters cegos permitem estados ilegais.",
            "Incorreta: piora a representação dos tipos numéricos.",
            "Incorreta: inicialização externa fere a coesão."
        ],
        "solutionCode": """public boolean sacar(double v) { if (v > 0 && v <= saldo + limite) { saldo -= v; return true; } return false; }"""
    },
    {
        "id": "poo-enc-q29",
        "category": "poo-encapsulamento",
        "subtopic": "3.15 Referências Expostas",
        "level": "Avançado",
        "title": "Quebra de encapsulamento em getter de lista",
        "stem": "Observe o código abaixo. O que será impresso ao executar o método `main`?",
        "code": "class Carrinho {\n    private List<String> itens = new ArrayList<>();\n    public void add(String s) { if (s != null) itens.add(s); }\n    public List<String> getItens() { return this.itens; }\n}\n// No main:\nCarrinho c = new Carrinho();\nc.add(\"Livro\");\nc.getItens().clear();\nSystem.out.println(c.getItens().size());",
        "options": [
            "1, porque itens é private.",
            "Erro de compilação na linha c.getItens().clear().",
            "UnsupportedOperationException em tempo de execução.",
            "NullPointerException.",
            "0, porque getItens() retornou a própria referência da lista mutável interna, permitindo esvaziá-la por fora."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: private protege o nome da variável itens, mas retornar sua referência mutável permite que clear() apague os dados internos -> imprime 0.",
        "steps": [
            "c.add(\"Livro\") coloca 1 item em itens.",
            "c.getItens() devolve o ponteiro direto para this.itens.",
            ".clear() esvazia a lista real na Heap, então size() passa a ser 0."
        ],
        "optionExplanations": [
            "Incorreta: private não impede mutação se você entrega a referência do objeto mutável.",
            "Incorreta: List possui clear() e o retorno é List<String>, logo compila normalmente.",
            "Incorreta: só ocorreria se o getter envolvesse com Collections.unmodifiableList.",
            "Incorreta: itens foi inicializado com new ArrayList<>(), não é null.",
            "Correta: exemplo clássico de referência exposta (representation exposure)."
        ],
        "solutionCode": """public List<String> getItens() { return Collections.unmodifiableList(new ArrayList<>(this.itens)); }"""
    },
    {
        "id": "poo-enc-q30",
        "category": "poo-encapsulamento",
        "subtopic": "3.15 Referências Expostas",
        "level": "Avançado",
        "title": "Blindagem completa de lista recebida e retornada",
        "stem": "Uma classe `Turma` recebe `List<String> nomes` no construtor e possui `getNomes()`. Qual implementação protege `Turma` tanto contra alterações na lista original passada ao construtor quanto contra `turma.getNomes().add(\"X\")`?",
        "code": "",
        "options": [
            "this.nomes = nomes; e return this.nomes;",
            "this.nomes = nomes; e return Collections.unmodifiableList(this.nomes);",
            "this.nomes = new ArrayList<>(nomes); e return this.nomes;",
            "this.nomes = new ArrayList<>(nomes); e return Collections.unmodifiableList(new ArrayList<>(this.nomes));",
            "Declarar public static List<String> nomes;"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: cópia defensiva na entrada (new ArrayList<>(nomes)) isola do chamador, e unmodifiableList de uma cópia na saída impede mutação pelo getter.",
        "steps": [
            "Sem new ArrayList<>(nomes) na entrada, o chamador poderia limpar a lista original depois de construir Turma.",
            "Sem unmodifiableList na saída, o chamador poderia mutar a lista retornada por getNomes()."
        ],
        "optionExplanations": [
            "Incorreta: vulnerável na entrada e na saída.",
            "Incorreta: vulnerável na entrada (mutação via referência original passada ao construtor).",
            "Incorreta: embora não mude this.nomes diretamente, devolve uma lista que engana ou expõe referência interna; na opção C retorna this.nomes direto (vulnerável na saída!).",
            "Correta: blinda entrada (cópia defensiva) e saída (snapshot não-modificável).",
            "Incorreta: torna público e compartilhado por todas as turmas."
        ],
        "solutionCode": """this.nomes = new ArrayList<>(nomes);\npublic List<String> getNomes() { return Collections.unmodifiableList(new ArrayList<>(this.nomes)); }"""
    }
]


CERTO_ERRADO_POO3 = [
    {
        "id": "poo-enc-ce1",
        "category": "poo-encapsulamento",
        "subtopic": "3.1 Encapsulamento e Invariantes",
        "statement": "O encapsulamento adequado permite alterar a representação interna dos dados de uma classe (por exemplo, trocar um array fixo por um `ArrayList` privado) sem exigir alterações no código cliente que utiliza apenas sua interface pública.",
        "answer": True,
        "steps": [
            "Se os campos são private e o código cliente interage somente por métodos públicos com contratos mantidos, detalhes de implementação ficam isolados.",
            "Isso concretiza o princípio de ocultamento de informação (information hiding)."
        ],
        "keyPoint": "Interface pública estável isola mudanças internas de representação."
    },
    {
        "id": "poo-enc-ce2",
        "category": "poo-encapsulamento",
        "subtopic": "3.2 Modificadores de Acesso",
        "statement": "Em Java, quando nenhum modificador de acesso é escrito antes de um atributo ou método de uma classe, o compilador assume automaticamente visibilidade `private`.",
        "answer": False,
        "steps": [
            "A ausência de modificador em Java define acesso padrão de pacote (package-private / ~).",
            "Qualquer outra classe dentro do mesmo package poderá ler e modificar esse membro diretamente."
        ],
        "keyPoint": "Sem modificador = visibilidade de pacote (~), não private (-)."
    },
    {
        "id": "poo-enc-ce3",
        "category": "poo-encapsulamento",
        "subtopic": "3.2 Modificadores de Acesso",
        "statement": "Na notação UML de Diagrama de Classes, os símbolos `-`, `+`, `#` e `~` indicam, respectivamente, visibilidade `private`, `public`, `protected` e de pacote (`package-private`).",
        "answer": True,
        "steps": [
            "'-' restringe à própria classe (private); '+' libera a todos (public).",
            "'#' inclui subclasses (protected); '~' restringe ao mesmo pacote."
        ],
        "keyPoint": "Tabela padrão UML: - private, + public, # protected, ~ pacote."
    },
    {
        "id": "poo-enc-ce4",
        "category": "poo-encapsulamento",
        "subtopic": "3.4 Modelo Anêmico",
        "statement": "Todo atributo `private` de uma classe Java deve obrigatoriamente possuir um método `get` e um método `set` públicos para que o encapsulamento seja considerado completo.",
        "answer": False,
        "steps": [
            "Criar getters e setters automáticos para todos os campos gera o antipadrão de Modelo Anêmico.",
            "Atributos derivados ou protegidos por regras de negócio (como saldo ou extrato) devem ser alterados apenas por métodos ricos de domínio, sem setters cegos."
        ],
        "keyPoint": "Encapsulamento exige controle de estado e comportamento rico, não pares get/set automáticos."
    },
    {
        "id": "poo-enc-ce5",
        "category": "poo-encapsulamento",
        "subtopic": "3.5 / 3.15 Cópia Defensiva",
        "statement": "Retornar diretamente a referência de um campo `private List<Item> itens` em um método `getItens()` quebra o encapsulamento, pois o chamador pode executar `obj.getItens().clear()` e modificar o estado interno do objeto sem passar pelas validações da classe.",
        "answer": True,
        "steps": [
            "private impede acessar o nome do campo diretamente, mas não torna o objeto apontado na Heap imutável.",
            "Devolver cópia defensiva ou Collections.unmodifiableList evita essa brecha."
        ],
        "keyPoint": "Não devolva referências diretas a coleções ou arrays mutáveis internos."
    },
    {
        "id": "poo-enc-ce6",
        "category": "poo-encapsulamento",
        "subtopic": "3.7 Dependência vs. Associação",
        "statement": "Quando uma classe `Pedido` mantém um atributo de instância `private Cliente cliente;`, esse relacionamento na UML é classificado estritamente como Dependência (`- - ->`), e não como Associação.",
        "answer": False,
        "steps": [
            "Manter referência em um atributo de instância caracteriza um vínculo estrutural duradouro: Associação (linha sólida).",
            "A Dependência (- - ->) ocorre apenas quando uma classe usa outra temporariamente via parâmetro, retorno ou variável local de método."
        ],
        "keyPoint": "Atributo de instância = Associação; uso pontual em método = Dependência."
    },
    {
        "id": "poo-enc-ce7",
        "category": "poo-encapsulamento",
        "subtopic": "3.9 / 3.10 Agregação vs. Composição",
        "statement": "Na UML, a composição (`◆`) representa relação Todo-Parte com posse exclusiva e ciclo de vida dependente, enquanto a agregação (`◇`) representa relação Todo-Parte onde as partes têm existência independente e podem ser compartilhadas.",
        "answer": True,
        "steps": [
            "Exemplo clássico de Composição (◆): Pedido e ItemPedido (o item não existe sem o pedido).",
            "Exemplo clássico de Agregação (◇): Departamento e Professor (o professor sobrevive se o departamento fechar)."
        ],
        "keyPoint": "◆ = ciclo dependente e exclusivo; ◇ = ciclo independente."
    },
    {
        "id": "poo-enc-ce8",
        "category": "poo-encapsulamento",
        "subtopic": "3.11 Multiplicidade UML",
        "statement": "Ao traduzir uma multiplicidade UML `1..*` para Java usando `private List<Item> itens = new ArrayList<>();`, o próprio tipo `ArrayList` já garante automaticamente em tempo de compilação que a lista terá pelo menos 1 elemento.",
        "answer": False,
        "steps": [
            "new ArrayList<>() instancia uma lista inicialmente vazia (0 elementos).",
            "A restrição de multiplicidade mínima '1..*' precisa ser garantida explicitamente por validação no construtor ou método de negócio (ex.: exigindo o 1º item ou checando !itens.isEmpty())."
        ],
        "keyPoint": "Multiplicidade 1..* exige validação em código; ArrayList começa vazio."
    },
    {
        "id": "poo-enc-ce9",
        "category": "poo-encapsulamento",
        "subtopic": "3.12 Coesão e Acoplamento",
        "statement": "Uma classe com alta coesão concentra atributos e operações fortemente ligados a uma única responsabilidade bem definida, o que facilita sua manutenção e reduz o acoplamento desnecessário com o restante do sistema.",
        "answer": True,
        "steps": [
            "Alta coesão evita classes inchadas ('God Classes') que misturam regras de domínio, interface gráfica e acesso a banco.",
            "Com responsabilidades bem divididas, cada classe depende apenas do mínimo necessário das vizinhas (baixo acoplamento)."
        ],
        "keyPoint": "Alta coesão + baixo acoplamento = base da modularidade OO."
    },
    {
        "id": "poo-enc-ce10",
        "category": "poo-encapsulamento",
        "subtopic": "3.13 Composição vs. Herança",
        "statement": "Sempre que precisarmos reaproveitar métodos de uma classe existente (como `ArrayList` para implementar uma `Pilha`), devemos preferir herança (`extends ArrayList`) em vez de composição, pois a herança esconde os métodos extras da superclasse automaticamente.",
        "answer": False,
        "steps": [
            "A herança pública NÃO esconde métodos da superclasse: pelo contrário, expõe toda a API de ArrayList (como add(index, elem) e remove(index)), quebrando a invariante LIFO.",
            "O princípio correto é favorecer composição sobre herança: encapsular private final List como atributo interno."
        ],
        "keyPoint": "Herança expõe a superclasse; composição encapsula e protege invariantes."
    }
]


CLASSICAL_POO3 = [
    {
        "id": "poo-enc-cl1",
        "module": "poo-encapsulamento",
        "source": "Caelum FJ-11 Cap. 6 (6.2-6.5) & Deitel Cap. 8 (8.7-8.8) — Conta Bancária Rica com Extrato Imutável",
        "title": "Conta Encapsulada com Agregação de Titular (◇), Composição de Lançamentos (◆) e Cópia Defensiva",
        "problem": (
            "Modele um sistema bancário em Java evitando setters cegos e exposição de listas internas: "
            "`Cliente` (agregado ◇, multiplicidade `1` obrigatória) existe fora da conta; `Conta` possui `saldo` privado (invariante `saldo >= -limite`), "
            "não possui `setSaldo`, registra internamente objetos `Lancamento` (composição ◆) apenas em operações válidas e devolve um extrato protegido contra mutação externa."
        ),
        "idea": (
            "Valide `cliente != null` e `limite >= 0` no construtor de `Conta`. Encapsule toda transição em `depositar(double)` e `sacar(double)` "
            "(ou `transferirPara`). Crie instâncias de `Lancamento` apenas dentro de `Conta` e retorne `Collections.unmodifiableList(new ArrayList<>(historico))` em `getExtrato()`."
        ),
        "code": """import java.util.*;

class Cliente {
    private final String cpf;
    private final String nome;

    public Cliente(String cpf, String nome) {
        if (cpf == null || nome == null || nome.trim().isEmpty()) {
            throw new IllegalArgumentException("Cliente invalido");
        }
        this.cpf = cpf;
        this.nome = nome;
    }

    public String getNome() { return this.nome; }
    public String getCpf() { return this.cpf; }
}

class Lancamento {
    private final String tipo;
    private final double valor;

    Lancamento(String tipo, double valor) {
        this.tipo = tipo;
        this.valor = valor;
    }

    @Override
    public String toString() {
        return String.format(Locale.US, "%s: %.2f", tipo, valor);
    }
}

public class Conta {
    private final Cliente titular;                   // Agregacao ◇ (1)
    private double saldo;
    private final double limite;
    private final List<Lancamento> historico = new ArrayList<>(); // Composicao ◆ (*)

    public Conta(Cliente titular, double saldoInicial, double limite) {
        if (titular == null || saldoInicial < 0 || limite < 0) {
            throw new IllegalArgumentException("Dados invalidos na abertura");
        }
        this.titular = titular;
        this.saldo = saldoInicial;
        this.limite = limite;
        if (saldoInicial > 0) {
            this.historico.add(new Lancamento("ABERTURA", saldoInicial));
        }
    }

    public boolean depositar(double valor) {
        if (valor <= 0) return false;
        this.saldo += valor;
        this.historico.add(new Lancamento("DEP", valor));
        return true;
    }

    public boolean sacar(double valor) {
        if (valor <= 0 || valor > this.saldo + this.limite) return false;
        this.saldo -= valor;
        this.historico.add(new Lancamento("SAQ", valor));
        return true;
    }

    public double getSaldo() { return this.saldo; }
    public Cliente getTitular() { return this.titular; }

    public List<Lancamento> getExtrato() {
        return Collections.unmodifiableList(new ArrayList<>(this.historico));
    }

    public static void main(String[] args) {
        Cliente ana = new Cliente("111.222.333-44", "Ana");
        Conta c = new Conta(ana, 200.0, 100.0);
        c.depositar(50.0);
        boolean s1 = c.sacar(400.0); // bloqueado: max 350.0
        boolean s2 = c.sacar(300.0); // permitido: usa 50 do limite
        System.out.printf(Locale.US, "Titular=%s | s1=%b | s2=%b | Saldo=%.2f | Movs=%d%n",
                c.getTitular().getNome(), s1, s2, c.getSaldo(), c.getExtrato().size());
    }
}""",
        "trace": (
            "• Cliente ana criado fora de Conta (agregação ◇).\n"
            "• Conta iniciada com saldo=200.0, limite=100.0 -> historico=[ABERTURA: 200.00].\n"
            "• depositar(50.0) -> saldo=250.0, historico ganha DEP: 50.00 (2 itens).\n"
            "• sacar(400.0) -> 400.0 > 250.0 + 100.0 -> retorna false sem tocar saldo nem extrato.\n"
            "• sacar(300.0) -> 300.0 <= 350.0 -> saldo=-50.0, historico ganha SAQ: 300.00 (3 itens).\n"
            "• Saída: Titular=Ana | s1=false | s2=true | Saldo=-50.00 | Movs=3."
        )
    },
    {
        "id": "poo-enc-cl2",
        "module": "poo-encapsulamento",
        "source": "Deitel Cap. 8 (8.8 Composição) & Caelum Cap. 4/6 — Pedido de Loja com Composição ◆ e Multiplicidade 1..*",
        "title": "Pedido Encapsulado: Agregação de Produto (◇), Composição de ItemPedido (◆) e Fechamento 1..*",
        "problem": (
            "Implemente a modelagem UML de um `Pedido` de e-commerce onde `Produto` existe no catálogo de forma independente (agregação ◇), "
            "`ItemPedido` só existe dentro do `Pedido` (composição ◆), e o pedido só pode ser finalizado se respeitar a multiplicidade `1..*` (ao menos 1 item válido)."
        ),
        "idea": (
            "O método `Pedido.adicionarItem(Produto p, int qtd)` valida `p != null && qtd > 0` e instancia internamente `new ItemPedido(p, qtd)`, "
            "congelando o preço unitário no momento da compra. `fecharPedido()` verifica `!itens.isEmpty()` para impor a multiplicidade `1..*`."
        ),
        "code": """import java.util.*;

class Produto {
    private final String nome;
    private double preco;

    public Produto(String nome, double preco) {
        if (nome == null || preco <= 0) throw new IllegalArgumentException();
        this.nome = nome;
        this.preco = preco;
    }

    public String getNome() { return this.nome; }
    public double getPreco() { return this.preco; }
    public void reajustarPreco(double novoPreco) { if (novoPreco > 0) this.preco = novoPreco; }
}

class ItemPedido {
    private final Produto produto; // Agregacao ◇
    private final int qtd;
    private final double precoCongelado;

    ItemPedido(Produto produto, int qtd) {
        this.produto = produto;
        this.qtd = qtd;
        this.precoCongelado = produto.getPreco();
    }

    public double subtotal() { return this.qtd * this.precoCongelado; }
    public String getNomeProduto() { return this.produto.getNome(); }
}

public class Pedido {
    private final int numero;
    private boolean fechado = false;
    private final List<ItemPedido> itens = new ArrayList<>(); // Composicao ◆ (1..*)

    public Pedido(int numero) { this.numero = numero; }

    public boolean adicionarItem(Produto p, int qtd) {
        if (this.fechado || p == null || qtd <= 0) return false;
        this.itens.add(new ItemPedido(p, qtd));
        return true;
    }

    public boolean fechar() {
        if (this.itens.isEmpty()) return false; // Garante multiplicidade 1..*
        this.fechado = true;
        return true;
    }

    public double calcularTotal() {
        double soma = 0.0;
        for (ItemPedido it : this.itens) soma += it.subtotal();
        return soma;
    }

    public static void main(String[] args) {
        Produto mouse = new Produto("Mouse", 50.0);
        Pedido ped = new Pedido(101);
        boolean f1 = ped.fechar();           // false: 0 itens viola 1..*
        ped.adicionarItem(mouse, 2);         // 2 * 50.0 = 100.0
        mouse.reajustarPreco(80.0);          // reajuste posterior nao muda item ja congelado
        boolean f2 = ped.fechar();           // true: 1 item atende 1..*
        System.out.printf(Locale.US, "f1=%b | f2=%b | Total=%.2f | Mouse=%.2f%n",
                f1, f2, ped.calcularTotal(), mouse.getPreco());
    }
}""",
        "trace": (
            "• Produto mouse criado no catálogo com preco=50.0 (ciclo independente ◇).\n"
            "• Pedido 101 tenta fechar vazio -> f1=false (invariante 1..* protegida).\n"
            "• adicionarItem(mouse, 2) cria ItemPedido interno (◆) congelando precoCongelado=50.0.\n"
            "• mouse.reajustarPreco(80.0) atualiza o catálogo sem adulterar o pedido já lançado.\n"
            "• ped.fechar() retorna f2=true; calcularTotal()=100.00; mouse.getPreco()=80.00."
        )
    }
]


SIMULADO_POO3 = {
    "id": "poo-sim-3",
    "title": "Simulado Oficial POO 03 — Encapsulamento, Invariantes e UML",
    "subtitle": "Modificadores de acesso, proteção de invariantes, modelo rico vs. anêmico, cópia defensiva, diagrama de classes UML, dependência, associação, agregação (◇), composição (◆) e multiplicidade.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "poo-s3-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Modificadores de acesso e visibilidade padrão",
            "prompt": "<p>Em Java, a classe <code>Auditoria</code> está no pacote <code>br.edu.ifam.seg</code> e a classe <code>Conta</code> está no pacote <code>br.edu.ifam.core</code>. Na classe <code>Conta</code>, o atributo <code>double saldo;</code> foi declarado sem modificador de acesso. O que ocorre se <code>Auditoria</code> (que não herda de <code>Conta</code>) tentar ler <code>conta.saldo</code>?</p>",
            "code": "",
            "options": [
                "Compila e lê o saldo normalmente, pois atributos sem modificador são public em Java.",
                "Erro de compilação, pois a ausência de modificador confere acesso package-private (restrito ao pacote br.edu.ifam.core).",
                "Lança NullPointerException em tempo de execução.",
                "Compila se saldo for inicializado no construtor.",
                "Converte o atributo automaticamente para protected."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: omitir modificador em Java não torna public; torna package-private (~).",
                "Correta! Classes em pacotes diferentes não enxergam membros package-private.",
                "Incorreta: o bloqueio acontece em tempo de compilação.",
                "Incorreta: inicialização não altera regras de visibilidade.",
                "Incorreta: não há conversão automática para protected."
            ]
        },
        {
            "id": "poo-s3-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Notação UML de visibilidade",
            "prompt": "<p>No diagrama de classes UML de um sistema escolar, o atributo <code># notaMinima : double</code> e a operação <code>- validarCpf(cpf : String) : boolean</code> devem ser implementados em Java usando quais modificadores, respectivamente?</p>",
            "code": "",
            "options": [
                "private e public",
                "public e protected",
                "package-private e private",
                "protected e private",
                "protected e package-private"
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: '-' é private e '+' é public.",
                "Incorreta: '+' é public.",
                "Incorreta: package-private usa '~'.",
                "Correta! Na UML, '#' representa protected e '-' representa private.",
                "Incorreta: '-' significa private, não package-private."
            ]
        },
        {
            "id": "poo-s3-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Proteção de invariantes contra modelo anêmico",
            "prompt": "<p>Uma classe <code>ReservaHotel</code> exige que a invariante <code>diarias &gt;= 1</code> valha sempre. Qual implementação segue o princípio de <strong>modelo rico com encapsulamento real</strong>?</p>",
            "code": "",
            "options": [
                "Declarar private int diarias, validar diarias >= 1 no construtor e oferecer apenas estenderEstadia(int extras) validando extras > 0, sem setDiarias() cego.",
                "Declarar public int diarias e validar dentro de Main.main().",
                "Declarar private int diarias e gerar setDiarias(int d) { this.diarias = d; }.",
                "Validar apenas no setDiarias() e aceitar qualquer inteiro direto no construtor.",
                "Armazenar diarias em uma variável static compartilhada."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Construtor estabelece a invariante e operações de domínio preservam o contrato sem expor setters cegos.",
                "Incorreta: espalha regra no Main e deixa o campo aberto.",
                "Incorreta: setter sem validação permite diarias = -5.",
                "Incorreta: permite construir ReservaHotel com 0 ou -3 diárias.",
                "Incorreta: static faria todas as reservas dividirem a mesma quantidade de diárias."
            ]
        },
        {
            "id": "poo-s3-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Fábrica estática simples",
            "prompt": "<p>Por que uma classe <code>Angulo</code> pode preferir um construtor <code>private</code> acompanhado de <code>Angulo.emGraus(double g)</code> e <code>Angulo.emRadianos(double r)</code> em vez de dois construtores públicos?</p>",
            "code": "",
            "options": [
                "Porque construtores privados ocupam metade da memória na Heap.",
                "Porque métodos estáticos não podem ser chamados fora do pacote.",
                "Porque Java proíbe mais de um construtor na mesma classe.",
                "Porque métodos fábrica sempre retornam null em caso de sucesso.",
                "Porque dois construtores públicos com exatamente a mesma assinatura (double) causariam erro de compilação, enquanto fábricas estáticas têm nomes claros."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: a instância criada na Heap ocupa exatamente o mesmo espaço.",
                "Incorreta: sendo public static, podem ser chamados de qualquer pacote.",
                "Incorreta: Java permite sobrecarga de construtores, desde que os tipos dos parâmetros difiram.",
                "Incorreta: retornam a nova instância configurada.",
                "Correta! emGraus(double) e emRadianos(double) desambiguam a assinatura e deixam explícita a unidade."
            ]
        },
        {
            "id": "poo-s3-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Cópia defensiva de arrays internos",
            "prompt": "<p>Uma classe <code>Grade</code> guarda <code>private final int[] pesos;</code>. Se o getter retornar <code>return this.pesos;</code> diretamente, o que pode acontecer no código cliente?</p>",
            "code": "",
            "options": [
                "Nada, pois final torna todos os elementos do array imutáveis.",
                "Erro de compilação ao ler grade.getPesos()[0].",
                "O cliente pode executar grade.getPesos()[0] = -999; e adulterar o estado privado interno de Grade.",
                "A JVM cria automaticamente uma cópia do array em todo return.",
                "O Garbage Collector apaga o array imediatamente."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: final trava apenas a variável pesos (não pode apontar para outro array), não congela as posições do vetor.",
                "Incorreta: leitura e escrita no array retornado compilam normalmente.",
                "Correta! Sem Arrays.copyOf(...) no retorno, a referência ao vetor interno fica exposta.",
                "Incorreta: Java retorna referências a objetos/arrays sem copiá-los automaticamente.",
                "Incorreta: o array continua vivo enquanto houver referência."
            ]
        },
        {
            "id": "poo-s3-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Dependência vs. Associação",
            "prompt": "<p>Na classe <code>ExportadorPdf</code>, não existe nenhum atributo do tipo <code>Documento</code>, mas há o método <code>public byte[] gerar(Documento doc)</code>. Qual é o relacionamento UML de <code>ExportadorPdf</code> para <code>Documento</code>?</p>",
            "code": "",
            "options": [
                "Dependência (- - ->), pois ExportadorPdf apenas usa Documento temporariamente como parâmetro.",
                "Composição (◆), pois Documento morre após gerar().",
                "Agregação (◇), pois há atributo permanente em ExportadorPdf.",
                "Herança (—▷), pois ExportadorPdf é um Documento.",
                "Associação bidirecional."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Uso pontual via parâmetro/local sem atributo de instância define dependência.",
                "Incorreta: composição exige posse estrutural por atributo e controle de ciclo de vida.",
                "Incorreta: não existe atributo em ExportadorPdf.",
                "Incorreta: não há relação 'é-um' (extends).",
                "Incorreta: nenhum dos dois guarda atributo apontando para o outro."
            ]
        },
        {
            "id": "poo-s3-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Agregação ◇ vs. Composição ◆",
            "prompt": "<p>Em um sistema hospitalar: (I) Um <code>Medico</code> pode atuar em uma <code>EquipeCirurgica</code> e continuar existindo se a equipe for encerrada. (II) Cada <code>Prontuario</code> possui <code>EvolucaoClinica</code> criada exclusivamente dentro dele e sem sentido fora dele. Como os casos (I) e (II) devem ser modelados?</p>",
            "code": "",
            "options": [
                "(I) Composição e (II) Agregação.",
                "(I) Herança e (II) Dependência.",
                "(I) Agregação (◇) e (II) Composição (◆).",
                "Ambos obrigatoriamente como Herança múltipla.",
                "Ambos sem atributos de instância."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: os tipos foram trocados.",
                "Incorreta: Medico não é uma EquipeCirurgica e Evolucao pertence estruturalmente ao Prontuario.",
                "Correta! (I) ciclo independente -> Agregação (◇); (II) posse exclusiva e ciclo dependente -> Composição (◆).",
                "Incorreta: são relações Todo-Parte, não 'é-um'.",
                "Incorreta: Todo-Parte exige atributos de referência."
            ]
        },
        {
            "id": "poo-s3-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Multiplicidade UML na prática",
            "prompt": "<p>Em uma relação <code>Turma [1] ——— [1..*] Matricula</code>, o que é garantido pelo modelo e como deve ser implementado em <code>Turma</code>?</p>",
            "code": "",
            "options": [
                "Turma tem exatamente 1 Matricula.",
                "Turma pode existir sem nenhuma Matricula e Matricula pode ter várias Turmas.",
                "Turma deve herdar de Matricula.",
                "Turma mantém uma coleção de Matriculas (List<Matricula>) e garante invariante de ter pelo menos 1 matrícula.",
                "Matricula é apenas uma variável primitiva int dentro de Turma."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: 1..* significa uma ou muitas, não exatamente 1.",
                "Incorreta: 1..* proíbe zero matrículas e o lado Turma é 1 (cada Matricula pertence a 1 Turma).",
                "Incorreta: associação com multiplicidade não é herança.",
                "Correta! Multiplicidade 1..* mapeia para List<Matricula> com checagem de tamanho >= 1.",
                "Incorreta: Matricula é entidade/classe associada."
            ]
        },
        {
            "id": "poo-s3-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Coesão e Acoplamento",
            "prompt": "<p>Ao dividir uma classe gigante <code>SistemaLoja</code> em três classes focadas — <code>Carrinho</code> (itens), <code>CalculadoraFrete</code> (logística) e <code>ImpressoraCupom</code> (saída) — que se comunicam apenas por métodos públicos enxutos, o projeto alcança:</p>",
            "code": "",
            "options": [
                "Menor coesão e maior acoplamento.",
                "Maior coesão em cada classe e menor acoplamento entre elas.",
                "Eliminação completa do encapsulamento.",
                "Obrigação de transformar todas as classes em atributos static.",
                "Duplicação de todas as invariantes no Main."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: separar responsabilidades aumenta a coesão e reduz o acoplamento.",
                "Correta! Cada classe tem foco único (alta coesão) e conhece apenas o contrato público das demais (baixo acoplamento).",
                "Incorreta: cada classe encapsula melhor seu próprio estado.",
                "Incorreta: objetos continuam usando instâncias normais.",
                "Incorreta: cada classe concentra suas próprias invariantes."
            ]
        },
        {
            "id": "poo-s3-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Favorecer Composição sobre Herança",
            "prompt": "<p>Para implementar uma classe <code>FilaAtendimento</code> que armazena senhas internamente com ajuda de um <code>ArrayList</code>, por que devemos declarar <code>private final List&lt;Integer&gt; fila = new ArrayList&lt;&gt;();</code> em vez de escrever <code>class FilaAtendimento extends ArrayList&lt;Integer&gt;</code>?</p>",
            "code": "",
            "options": [
                "Porque ArrayList é uma classe final em Java e não pode ser herdada.",
                "Porque herdar de ArrayList impede criar métodos novos na subclasse.",
                "Porque composição permite acessar atributos private de ArrayList.",
                "Porque a composição encapsula o ArrayList e impede que clientes chamem métodos como add(0, x) ou remove(int) que violariam a regra FIFO da fila.",
                "Porque composition não usa memória na Heap."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: ArrayList não é final; a restrição é de design, não de sintaxe.",
                "Incorreta: subclasses podem adicionar novos métodos.",
                "Incorreta: composição também respeita private da classe encapsulada.",
                "Correta! Ocultar o ArrayList por composição preserva integralmente a disciplina FIFO.",
                "Incorreta: new ArrayList<>() aloca na Heap normalmente."
            ]
        },
        {
            "id": "poo-s3-q11",
            "part": 2,
            "type": "trace",
            "points": 1.0,
            "title": "Teste de mesa: Invariante de saldo e cópia defensiva de histórico",
            "prompt": "<p>Execute mentalmente o programa Java abaixo, informe a saída exata impressa no console e explique como o encapsulamento protegeu o objeto <code>c</code> nas duas situações testadas.</p>",
            "code": (
                "import java.util.*;\n\n"
                "class Carteira {\n"
                "    private double saldo;\n"
                "    private List<Double> historico;\n\n"
                "    public Carteira(double inicial) {\n"
                "        this.saldo = (inicial > 0) ? inicial : 0.0;\n"
                "        this.historico = new ArrayList<>();\n"
                "        if (this.saldo > 0) this.historico.add(this.saldo);\n"
                "    }\n\n"
                "    public boolean gastar(double valor) {\n"
                "        if (valor <= 0 || valor > this.saldo) return false;\n"
                "        this.saldo -= valor;\n"
                "        this.historico.add(-valor);\n"
                "        return true;\n"
                "    }\n\n"
                "    public double getSaldo() { return this.saldo; }\n\n"
                "    public List<Double> getHistorico() {\n"
                "        return new ArrayList<>(this.historico);\n"
                "    }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Carteira c = new Carteira(100.0);\n"
                "        boolean ok1 = c.gastar(150.0);\n"
                "        boolean ok2 = c.gastar(40.0);\n"
                "        List<Double> copia = c.getHistorico();\n"
                "        copia.clear();\n"
                "        System.out.println(ok1 + \" \" + ok2 + \" \" + (int) c.getSaldo() + \" \" + c.getHistorico().size());\n"
                "    }\n"
                "}"
            ),
            "partAPrompt": "Parte A (0,6 pt): Qual é a saída exata impressa no console (stdout)?",
            "partAPoints": 0.6,
            "expectedOutput": "false true 60 2\n",
            "partBPrompt": "Parte B (0,4 pt): Explique o que ocorreu em gastar(150.0), em gastar(40.0) e por que copia.clear() não zerou c.getHistorico().size().",
            "partBPoints": 0.4,
            "partBKeywords": ["saldo", "false", "true", "60", "copia", "defensiva", "2"],
            "partBModel": "Na criação, saldo=100.0 e historico tem 1 item ([100.0]). gastar(150.0) falha porque 150 > 100, retornando false e mantendo o saldo intacto. gastar(40.0) é válido: reduz o saldo para 60.0 e adiciona -40.0 ao histórico (tamanho 2), retornando true. Por fim, getHistorico() devolve uma cópia defensiva (new ArrayList<>(this.historico)), portanto copia.clear() apaga apenas a cópia, mantendo o tamanho interno igual a 2.",
            "traceSteps": [
                {"line": 28, "vars": {"c.saldo": "100.0", "c.historico.size": "1"}, "note": "Construtor inicializa saldo=100.0 e historico=[100.0]."},
                {"line": 29, "vars": {"ok1": "false", "c.saldo": "100.0", "c.historico.size": "1"}, "note": "gastar(150.0) rejeitado pela guarda valor > saldo."},
                {"line": 30, "vars": {"ok2": "true", "c.saldo": "60.0", "c.historico.size": "2"}, "note": "gastar(40.0) aceito: saldo cai para 60.0 e historico=[100.0, -40.0]."},
                {"line": 31, "vars": {"copia": "[100.0, -40.0] (novo ArrayList)"}, "note": "getHistorico() cria uma cópia defensiva independente na Heap."},
                {"line": 32, "vars": {"copia.size": "0", "c.historico.size": "2"}, "note": "copia.clear() limpa apenas o novo ArrayList, preservando c.historico."},
                {"line": 33, "vars": {"stdout": "false true 60 2"}, "note": "Imprime 'false true 60 2'."}
            ]
        },
        {
            "id": "poo-s3-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: Quebra de Encapsulamento e Exposição de Lista",
            "prompt": "<p>A classe <code>Carrinho</code> abaixo deveria proteger o campo <code>total</code>, isolar a lista recebida no construtor, validar itens positivos e impedir alterações externas na lista via getter. Encontre os <strong>4 bugs de encapsulamento</strong> indicando a linha e a correção.</p>",
            "numberedCode": [
                "import java.util.*;",
                "public class Carrinho {",
                "    public double total;",
                "    private List<String> itens;",
                "",
                "    public Carrinho(List<String> iniciais) {",
                "        this.itens = iniciais;",
                "        this.total = 0.0;",
                "    }",
                "",
                "    public void adicionar(String nome, double preco) {",
                "        this.itens.add(nome);",
                "        this.total += preco;",
                "    }",
                "",
                "    public List<String> getItens() {",
                "        return this.itens;",
                "    }",
                "}"
            ],
            "bugs": [
                {
                    "line": 3,
                    "altLines": [],
                    "problem": "Campo total declarado como public permite adulteração direta externa (ex.: c.total = -500).",
                    "fix": "Declarar private double total; e expor apenas public double getTotal() { return this.total; }.",
                    "keywords": ["public", "private", "total", "gettotal"]
                },
                {
                    "line": 7,
                    "altLines": [],
                    "problem": "Atribuição direta this.itens = iniciais cria aliasing com a lista externa (e não trata iniciais == null).",
                    "fix": "Usar cópia defensiva: this.itens = (iniciais != null) ? new ArrayList<>(iniciais) : new ArrayList<>();.",
                    "keywords": ["iniciais", "copia", "defensiva", "new arraylist", "aliasing"]
                },
                {
                    "line": 13,
                    "altLines": [11, 12],
                    "problem": "adicionar() não valida invariantes (preco > 0 e nome não vazio), permitindo preços negativos reduzirem o total.",
                    "fix": "Validar no início: if (nome == null || nome.trim().isEmpty() || preco <= 0) return;",
                    "keywords": ["preco", "negativo", "valida", "invariante", "nome"]
                },
                {
                    "line": 17,
                    "altLines": [16],
                    "problem": "getItens() retorna this.itens diretamente, expondo a lista interna mutável para clear()/add() externos.",
                    "fix": "return Collections.unmodifiableList(new ArrayList<>(this.itens));",
                    "keywords": ["getitens", "unmodifiable", "copia", "exposta", "mutavel", "return"]
                }
            ]
        },
        {
            "id": "poo-s3-q13",
            "part": 2,
            "type": "step_code",
            "points": 1.0,
            "title": "Implementação Guiada: ContaSimples Encapsulada com Scanner",
            "prompt": "<p>Responda à pergunta conceitual da Parte A e implemente o programa Java completo na Parte B.</p>",
            "partAPrompt": "Parte A (0,4 pt): Explique por que uma classe `ContaSimples` deve manter `saldo` como `private` com métodos `depositar` e `sacar` validados em vez de um `setSaldo(int s)` público, e qual invariante é garantida.",
            "partAPoints": 0.4,
            "partAKeywords": ["private", "invariante", "saldo", "valida", "set", "negativo"],
            "partAModel": "Manter saldo como private impede alterações arbitrárias de fora da classe. Substituir um setSaldo cego por depositar(v) (que exige v > 0) e sacar(v) (que exige v > 0 e v <= saldo) garante a invariante fundamental saldo >= 0 durante toda a vida útil do objeto.",
            "partBPrompt": "Parte B (0,6 pt): Implemente `ContaSimples` com `private int saldo` (construtor inicializa com `saldoInicial >= 0 ? saldoInicial : 0`), `boolean depositar(int v)` (aceita `v > 0`) e `boolean sacar(int v)` (aceita `v > 0 && v <= saldo`). No `Main`, leia via `Scanner` um inteiro `saldoInicial`, um inteiro `q` e `q` operações no formato `D <valor>` ou `S <valor>`. Conte quantas operações foram rejeitadas e imprima exatamente `Saldo: <saldo> | Rejeitadas: <rejeitadas>`.",
            "partBPoints": 0.6,
            "ioExample": "Entrada:\n100\n4\nD 50\nS 200\nS 30\nD -10\n\nSaída:\nSaldo: 120 | Rejeitadas: 2",
            "starter": (
                "import java.util.Scanner;\n\n"
                "class ContaSimples {\n"
                "    private int saldo;\n\n"
                "    public ContaSimples(int saldoInicial) {\n"
                "        // Garanta invariante saldo >= 0\n"
                "    }\n\n"
                "    public boolean depositar(int v) {\n"
                "        return false;\n"
                "    }\n\n"
                "    public boolean sacar(int v) {\n"
                "        return false;\n"
                "    }\n\n"
                "    public int getSaldo() { return this.saldo; }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        // Leia saldoInicial, q e as q operacoes D/S <valor>\n"
                "    }\n"
                "}\n"
            ),
            "tests": [
                {"in": "100\n4\nD 50\nS 200\nS 30\nD -10\n", "out": "Saldo: 120 | Rejeitadas: 2\n"},
                {"in": "-50\n3\nD 80\nS 80\nS 1\n", "out": "Saldo: 0 | Rejeitadas: 1\n"},
                {"in": "500\n2\nS 125\nD 75\n", "out": "Saldo: 450 | Rejeitadas: 0\n"}
            ],
            "modelCode": (
                "import java.util.Scanner;\n\n"
                "class ContaSimples {\n"
                "    private int saldo;\n\n"
                "    public ContaSimples(int saldoInicial) {\n"
                "        this.saldo = (saldoInicial >= 0) ? saldoInicial : 0;\n"
                "    }\n\n"
                "    public boolean depositar(int v) {\n"
                "        if (v <= 0) return false;\n"
                "        this.saldo += v;\n"
                "        return true;\n"
                "    }\n\n"
                "    public boolean sacar(int v) {\n"
                "        if (v <= 0 || v > this.saldo) return false;\n"
                "        this.saldo -= v;\n"
                "        return true;\n"
                "    }\n\n"
                "    public int getSaldo() {\n"
                "        return this.saldo;\n"
                "    }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int saldoInicial = sc.nextInt();\n"
                "        int q = sc.nextInt();\n"
                "        ContaSimples conta = new ContaSimples(saldoInicial);\n"
                "        int rejeitadas = 0;\n"
                "        for (int i = 0; i < q; i++) {\n"
                "            String op = sc.next();\n"
                "            int val = sc.nextInt();\n"
                "            boolean ok = op.equals(\"D\") ? conta.depositar(val) : conta.sacar(val);\n"
                "            if (!ok) rejeitadas++;\n"
                "        }\n"
                "        System.out.println(\"Saldo: \" + conta.getSaldo() + \" | Rejeitadas: \" + rejeitadas);\n"
                "    }\n"
                "}\n"
            ),
            "solutionNote": "ContaSimples encapsula saldo como private, valida o valor inicial e rejeita depósitos não-positivos ou saques acima do saldo, contabilizando falhas no Main."
        },
        {
            "id": "poo-s3-q14",
            "part": 2,
            "type": "code",
            "points": 2.0,
            "title": "Problema Completo: Composição UML (Pedido ◆ ItemPedido) em Java",
            "prompt": (
                "<p>Implemente em Java um sistema encapsulado modelando a composição <code>Pedido ◆— ItemPedido</code>:</p>"
                "<ol>"
                "<li>Crie a classe <code>ItemPedido</code> com atributos privados <code>nome</code> (<code>String</code>), <code>qtd</code> (<code>int</code>) e <code>precoUnit</code> (<code>int</code>), além do método <code>public int subtotal()</code> que retorna <code>qtd * precoUnit</code>.</li>"
                "<li>Crie a classe <code>Pedido</code> com atributos privados <code>numero</code> (<code>int</code>) e <code>itens</code> (<code>List&lt;ItemPedido&gt;</code> inicializada internamente). Não exponha a lista mutável nem receba <code>ItemPedido</code> pronto por parâmetro.</li>"
                "<li>Implemente <code>public boolean adicionarItem(String nome, int qtd, int precoUnit)</code>: se <code>qtd &lt;= 0 || precoUnit &lt;= 0</code>, retorna <code>false</code> sem alterar a lista; caso contrário, instancia internamente <code>new ItemPedido(nome, qtd, precoUnit)</code>, adiciona em <code>itens</code> e retorna <code>true</code>.</li>"
                "<li>Implemente <code>getQtdItensValidos()</code>, <code>calcularTotal()</code> e <code>getItens()</code> retornando visão não-modificável (<code>Collections.unmodifiableList(new ArrayList&lt;&gt;(this.itens))</code>).</li>"
                "<li>No <code>Main</code>, leia com <code>Scanner</code> o inteiro <code>numero</code>, o inteiro <code>n</code> e <code>n</code> linhas com <code>&lt;nome&gt; &lt;qtd&gt; &lt;precoUnit&gt;</code>, tente adicionar cada item e imprima exatamente: <code>Pedido #&lt;numero&gt; | Itens: &lt;qtdItensValidos&gt; | Total: &lt;total&gt;</code>.</li>"
                "</ol>"
            ),
            "ioExample": "Entrada:\n101\n3\nMouse 2 50\nTeclado 1 120\nCabo 0 30\n\nSaída:\nPedido #101 | Itens: 2 | Total: 220",
            "starter": (
                "import java.util.*;\n\n"
                "class ItemPedido {\n"
                "    private final String nome;\n"
                "    private final int qtd;\n"
                "    private final int precoUnit;\n\n"
                "    public ItemPedido(String nome, int qtd, int precoUnit) {\n"
                "        this.nome = nome;\n"
                "        this.qtd = qtd;\n"
                "        this.precoUnit = precoUnit;\n"
                "    }\n\n"
                "    public int subtotal() {\n"
                "        return 0;\n"
                "    }\n"
                "}\n\n"
                "class Pedido {\n"
                "    private final int numero;\n"
                "    private final List<ItemPedido> itens = new ArrayList<>();\n\n"
                "    public Pedido(int numero) {\n"
                "        this.numero = numero;\n"
                "    }\n\n"
                "    public boolean adicionarItem(String nome, int qtd, int precoUnit) {\n"
                "        return false;\n"
                "    }\n\n"
                "    public int getQtdItensValidos() { return 0; }\n"
                "    public int calcularTotal() { return 0; }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        // Leia numero, n e os n itens; imprima o resumo do pedido\n"
                "    }\n"
                "}\n"
            ),
            "tests": [
                {"in": "101\n3\nMouse 2 50\nTeclado 1 120\nCabo 0 30\n", "out": "Pedido #101 | Itens: 2 | Total: 220\n"},
                {"in": "205\n4\nLivro 1 80\nCaneta 3 5\nCaderno 2 -10\nMochila 1 150\n", "out": "Pedido #205 | Itens: 3 | Total: 245\n"},
                {"in": "309\n2\nMonitor 0 900\nWebcam -1 200\n", "out": "Pedido #309 | Itens: 0 | Total: 0\n"}
            ],
            "modelCode": (
                "import java.util.*;\n\n"
                "class ItemPedido {\n"
                "    private final String nome;\n"
                "    private final int qtd;\n"
                "    private final int precoUnit;\n\n"
                "    public ItemPedido(String nome, int qtd, int precoUnit) {\n"
                "        this.nome = nome;\n"
                "        this.qtd = qtd;\n"
                "        this.precoUnit = precoUnit;\n"
                "    }\n\n"
                "    public int subtotal() {\n"
                "        return this.qtd * this.precoUnit;\n"
                "    }\n\n"
                "    public String getNome() { return this.nome; }\n"
                "}\n\n"
                "class Pedido {\n"
                "    private final int numero;\n"
                "    private final List<ItemPedido> itens = new ArrayList<>();\n\n"
                "    public Pedido(int numero) {\n"
                "        this.numero = numero;\n"
                "    }\n\n"
                "    public boolean adicionarItem(String nome, int qtd, int precoUnit) {\n"
                "        if (nome == null || nome.trim().isEmpty() || qtd <= 0 || precoUnit <= 0) {\n"
                "            return false;\n"
                "        }\n"
                "        this.itens.add(new ItemPedido(nome, qtd, precoUnit));\n"
                "        return true;\n"
                "    }\n\n"
                "    public int getQtdItensValidos() {\n"
                "        return this.itens.size();\n"
                "    }\n\n"
                "    public int calcularTotal() {\n"
                "        int total = 0;\n"
                "        for (ItemPedido it : this.itens) {\n"
                "            total += it.subtotal();\n"
                "        }\n"
                "        return total;\n"
                "    }\n\n"
                "    public List<ItemPedido> getItens() {\n"
                "        return Collections.unmodifiableList(new ArrayList<>(this.itens));\n"
                "    }\n\n"
                "    public int getNumero() { return this.numero; }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int numero = sc.nextInt();\n"
                "        int n = sc.nextInt();\n"
                "        Pedido pedido = new Pedido(numero);\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            String nome = sc.next();\n"
                "            int qtd = sc.nextInt();\n"
                "            int preco = sc.nextInt();\n"
                "            pedido.adicionarItem(nome, qtd, preco);\n"
                "        }\n"
                "        System.out.println(\"Pedido #\" + pedido.getNumero() + \" | Itens: \" + pedido.getQtdItensValidos() + \" | Total: \" + pedido.calcularTotal());\n"
                "    }\n"
                "}\n"
            ),
            "solutionNote": "Pedido materializa a composição ◆ criando ItemPedido exclusivamente dentro de adicionarItem após validar qtd > 0 e precoUnit > 0, além de proteger getItens() com visão não-modificável."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo poo-encapsulamento."""
    return {
        "topics": TOPICS_POO3,
        "mcqs": MCQ_POO3,
        "certo_errado": CERTO_ERRADO_POO3,
        "classical": CLASSICAL_POO3,
        "simulado": SIMULADO_POO3,
    }
