"""Módulo 1 de POO em Java — Do Estruturado ao OO + Java Básico (Frente POO I)."""
from __future__ import annotations


TOPICS_POO1 = [
    {
        "id": "poo-1-1",
        "num": "1.1",
        "title": "Paradigmas (Procedural vs. OO)",
        "pdfRef": "Caelum Cap. 4 (4.1, p. 32); Deitel Cap. 1 (1.5, pp. 43-45); Javanotes Cap. 1 (1.5, p. 25)",
        "summary": "Compreenda a transição do paradigma procedural (funções soltas operando sobre dados passivos) para a Orientação a Objetos (objetos que unem estado e comportamento).",
        "conceptHtml": (
            "<p>No <strong>paradigma procedural</strong> (estruturado), um programa é decomposto em funções ou procedimentos que manipulam estruturas de dados passivas. "
            "Na <strong>Programação Orientada a Objetos (POO)</strong>, o sistema é modelado como uma coleção de <strong>objetos</strong> autônomos que combinam "
            "<em>estado</em> (atributos) e <em>comportamento</em> (métodos) e colaboram trocando mensagens.</p>"
            "<p><strong>Analogia:</strong> Imagine uma oficina mecânica. No modelo procedural, um único mecânico-chefe pega todas as peças espalhadas pelo galpão e faz tudo manualmente. "
            "No modelo OO, cada bancada (Motor, Freio, Elétrica) guarda suas próprias ferramentas e peças e sabe responder a pedidos específicos como <code>revisar()</code>.</p>"
            "<p><strong>Ponte com ATP:</strong> Em C (ATP), você declarava uma <code>struct Conta</code> e funções soltas como <code>sacar(Conta *c, double v)</code> que podiam ter seus campos alterados "
            "de qualquer lugar do código. Em Java (POO), a própria classe <code>Conta</code> agrupa seus atributos e métodos, protegendo suas regras de negócio.</p>"
        ),
        "language": "java",
        "code": """public class ContaSimples {
    String titular;
    double saldo;

    void depositar(double valor) {
        if (valor > 0) {
            saldo += valor;
        }
    }

    boolean sacar(double valor) {
        if (valor > 0 && valor <= saldo) {
            saldo -= valor;
            return true;
        }
        return false;
    }

    public static void main(String[] args) {
        ContaSimples c = new ContaSimples();
        c.titular = "Ana";
        c.depositar(500.0);
        boolean ok = c.sacar(180.0);
        System.out.println(c.titular + " | Saldo: " + c.saldo + " | Saque: " + ok);
    }
}""",
        "logicSteps": [
            "No paradigma procedural, dados (structs) e operações (funções) são entidades separadas, o que dificulta controlar quem altera cada campo.",
            "Na POO, atributos (titular, saldo) e métodos (depositar, sacar) vivem juntos dentro da definição da classe.",
            "Chamar c.sacar(180.0) envia uma mensagem ao objeto c, que decide internamente se o saldo é suficiente antes de alterar seu próprio estado."
        ],
        "pitfall": (
            "Achar que usar a linguagem Java torna o código automaticamente orientado a objetos. "
            "Escrever centenas de linhas dentro de um único método <code>main</code> manipulando variáveis soltas ainda é programação procedural."
        ),
        "memoryDiagram": {
            "caption": "Diferença estrutural: na POO, o objeto na Heap carrega seus atributos e responde aos métodos da sua classe.",
            "cells": [
                {"idx": 0, "addr": "Stack", "val": "ref -> 0x4010", "tag": "ContaSimples c"},
                {"idx": 1, "addr": "0x4010 (Heap)", "val": "\"Ana\"", "tag": "c.titular"},
                {"idx": 2, "addr": "0x4018 (Heap)", "val": "320.0", "tag": "c.saldo (estado protegido por sacar())"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-1",
                "tabLabel": "Mensagem ao Objeto",
                "badge": "1D • Paradigma OO",
                "title": "Estado e comportamento unidos em ContaSimples",
                "desc": "Acompanhe como o objeto c atualiza seu próprio saldo ao receber mensagens.",
                "kind": "1d",
                "codeLines": [
                    "ContaSimples c = new ContaSimples();",
                    "c.depositar(500.0);",
                    "boolean ok = c.sacar(180.0);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"c": "0x4010", "c.saldo": "0.0"},
                        "note": "Instancia o objeto ContaSimples na Heap com saldo padrão 0.0.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "c", "val": "0x4010", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x4010", "label": "c.saldo", "val": "0.0", "active": True, "ptrs": ["c"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"c": "0x4010", "c.saldo": "500.0"},
                        "note": "Mensagem depositar(500.0) valida valor > 0 e soma ao saldo interno.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "c", "val": "0x4010", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x4010", "label": "c.saldo", "val": "500.0", "active": True, "ptrs": ["c"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"c": "0x4010", "c.saldo": "320.0", "ok": "true"},
                        "note": "Mensagem sacar(180.0) verifica 180.0 <= 500.0, subtrai e retorna true.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "c", "val": "0x4010", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x4010", "label": "c.saldo", "val": "320.0", "active": True, "ptrs": ["c"]},
                            {"idx": 2, "addr": "Stack", "label": "ok", "val": "true", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-1-2",
        "num": "1.2",
        "title": "Plataforma Java: JDK, JRE, JVM e Bytecode",
        "pdfRef": "Caelum Cap. 2 (2.3-2.6, pp. 5-8); Javanotes Cap. 1 (1.3, p. 21)",
        "summary": "Entenda como o compilador javac gera bytecode (.class) portátil e como a JVM (dentro da JRE) e o JDK se articulam para garantir portabilidade.",
        "conceptHtml": (
            "<p>Java adota um modelo híbrido de compilação e execução em máquina virtual: o código-fonte (<code>.java</code>) é compilado pelo <code>javac</code> para "
            "<strong>bytecode</strong> (<code>.class</code>), um código intermediário independente de sistema operacional e processador. Na execução, a <strong>JVM</strong> "
            "(<em>Java Virtual Machine</em>) interpreta e compila em tempo real (via compilador <strong>JIT</strong>) esse bytecode para instruções nativas da máquina hospedeira.</p>"
            "<p><strong>Analogia:</strong> O bytecode é uma partitura musical universal: escrita uma única vez, qualquer orquestra local (a JVM no Windows, Linux ou macOS) "
            "consegue lê-la e tocá-la nos instrumentos específicos daquela sala (CPU e SO).</p>"
            "<p><strong>Ponte com ATP:</strong> Em C, <code>gcc main.c -o app</code> gera diretamente código de máquina nativo (um <code>.exe</code> no Windows ou binário ELF no Linux), "
            "exigindo recompilação para cada plataforma. Em Java, o <strong>JRE</strong> (JVM + bibliotecas padrão) executa o <code>.class</code>, enquanto o <strong>JDK</strong> "
            "inclui o JRE mais as ferramentas de desenvolvimento (<code>javac</code>, <code>javadoc</code>, <code>jar</code>).</p>"
        ),
        "language": "java",
        "code": """public class PlataformaJava {
    public static void main(String[] args) {
        // Propriedades fornecidas pela JVM em tempo de execucao
        String versaoJava = System.getProperty("java.version");
        String sistema = System.getProperty("os.name");

        System.out.println("Bytecode rodando na JVM: " + versaoJava);
        System.out.println("Sistema hospedeiro: " + sistema);
    }
}
/* Fluxo no terminal:
 * 1) JDK (javac PlataformaJava.java) -> gera PlataformaJava.class (Bytecode)
 * 2) JRE/JVM (java PlataformaJava)   -> carrega .class, verifica e executa com JIT
 */""",
        "logicSteps": [
            "O arquivo fonte PlataformaJava.java contém código legível por humanos e precisa ser compilado pelo javac (ferramenta do JDK).",
            "O compilador javac gera PlataformaJava.class em bytecode portátil, independente de Windows, Linux ou macOS.",
            "O comando java aciona a JVM (contida no JRE), que carrega o bytecode, verifica segurança de memória e executa via interpretador + JIT."
        ],
        "pitfall": (
            "Confundir JRE com JDK ou achar que a JVM é independente de plataforma: <strong>o bytecode (.class) é portátil</strong>, mas cada sistema operacional "
            "precisa instalar uma <strong>JVM específica</strong> para traduzir esse bytecode para o hardware local."
        ),
        "memoryDiagram": {
            "caption": "Camadas da plataforma Java: JDK engloba ferramentas de build + JRE (que contém a JVM e a API padrão).",
            "cells": [
                {"idx": 0, "addr": "Fonte (.java)", "val": "javac (JDK)", "tag": "Compilação para Bytecode"},
                {"idx": 1, "addr": "Bytecode (.class)", "val": "Portátil (WORA)", "tag": "Mesmo arquivo em qualquer SO"},
                {"idx": 2, "addr": "JVM + API (JRE)", "val": "Interpretador + JIT", "tag": "Execução nativa no SO local"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-2",
                "tabLabel": "Pipeline WORA",
                "badge": "1D • JDK/JRE/JVM",
                "title": "Do código-fonte .java à execução na JVM",
                "desc": "Acompanhe as três fases da plataforma Java.",
                "kind": "1d",
                "codeLines": [
                    "javac PlataformaJava.java",
                    "java PlataformaJava",
                    "JIT compila trechos quentes para CPU nativa"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ferramenta": "javac (JDK)", "saida": "PlataformaJava.class"},
                        "note": "javac valida sintaxe e tipos estáticos e emite o bytecode portátil.",
                        "cells": [
                            {"idx": 0, "addr": "Disco", "label": ".java", "val": "Fonte", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "JDK", "label": ".class", "val": "Bytecode", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"componente": "ClassLoader + Bytecode Verifier", "estado": "JRE/JVM ativa"},
                        "note": "A JVM carrega PlataformaJava.class e valida o bytecode antes de iniciar main.",
                        "cells": [
                            {"idx": 0, "addr": "JDK", "label": ".class", "val": "Bytecode", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "JRE", "label": "JVM", "val": "Carregado", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"otimizacao": "JIT Compiler", "saida": "Código nativo em RAM"},
                        "note": "Trechos executados com frequência são traduzidos pelo JIT para máxima velocidade.",
                        "cells": [
                            {"idx": 0, "addr": "JRE", "label": "JVM", "val": "Nativo JIT", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "SO", "label": "Console", "val": "Saída impressa", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-1-3",
        "num": "1.3",
        "title": "Anatomia de um Programa Java (class, main, javac, java)",
        "pdfRef": "Caelum Cap. 2 (2.10-2.12, pp. 10-12); Deitel Cap. 2 (2.2, pp. 63-68)",
        "summary": "Domine a estrutura obrigatória de uma classe executável em Java: nome de arquivo idêntico à classe pública, método main e linha de comando.",
        "conceptHtml": (
            "<p>Em Java, nenhuma função existe fora de uma <code>class</code>. Para que um programa seja executável diretamente pela JVM, a classe deve declarar o ponto de entrada "
            "exato: <code>public static void main(String[] args)</code>. Além disso, se a classe for <code>public</code>, o arquivo deve ter exatamente o mesmo nome da classe "
            "(respeitando maiúsculas e minúsculas, pois Java é <em>case-sensitive</em>).</p>"
            "<p><strong>Analogia:</strong> A classe é um prédio comercial e o método <code>main</code> é a recepção principal com placa padronizada. "
            "Quando você chama <code>java MeuPrograma</code>, a JVM entra exatamente por essa recepção.</p>"
            "<p><strong>Ponte com ATP:</strong> Em C, o programa começava em uma função global <code>int main(int argc, char *argv[])</code> e retornava um <code>int</code> ao sistema. "
            "Em Java, <code>main</code> é <code>void</code> (não retorna inteiro; usa-se <code>System.exit(codigo)</code> se necessário) e recebe um único array <code>String[] args</code> "
            "cujo tamanho é consultado por <code>args.length</code> (sem precisar de <code>argc</code>).</p>"
        ),
        "language": "java",
        "code": """// Deve ser salvo exatamente como: SaudacaoApp.java
public class SaudacaoApp {
    public static void main(String[] args) {
        System.out.println("Bem-vindo ao Java!");
        System.out.println("Argumentos recebidos: " + args.length);

        if (args.length > 0) {
            System.out.println("Primeiro arg: " + args[0]);
        }
    }
}
/* Compilacao: javac SaudacaoApp.java
 * Execucao:   java SaudacaoApp IFAM (sem .class no comando java!)
 */""",
        "logicSteps": [
            "A classe pública SaudacaoApp obriga que o arquivo se chame SaudacaoApp.java com grafia e maiúsculas idênticas.",
            "public permite acesso à JVM; static dispensa instanciar a classe com new para começar; void indica ausência de retorno; String[] args recebe os parâmetros CLI.",
            "Na compilação passa-se o arquivo com extensão (javac SaudacaoApp.java), mas na execução passa-se apenas o nome da classe (java SaudacaoApp)."
        ],
        "pitfall": (
            "Executar <code>java SaudacaoApp.class</code> (com <code>.class</code> no final) ou salvar a classe <code>public class Teste</code> em um arquivo chamado "
            "<code>teste.java</code> com inicial minúscula — ambos geram erro imediato de compilação ou de carregamento de classe."
        ),
        "memoryDiagram": {
            "caption": "Ao executar `java SaudacaoApp IFAM`, a JVM cria o array String[] args na Heap e inicia o frame de main na Stack.",
            "cells": [
                {"idx": 0, "addr": "Stack (main)", "val": "ref -> 0x3000", "tag": "String[] args"},
                {"idx": 1, "addr": "0x3000 (Heap)", "val": "length = 1", "tag": "Array String[]"},
                {"idx": 2, "addr": "0x3010 (Heap)", "val": "\"IFAM\"", "tag": "args[0]"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-3",
                "tabLabel": "Entrada main",
                "badge": "1D • Anatomia Java",
                "title": "Execução de `java SaudacaoApp IFAM`",
                "desc": "Veja como a JVM entrega os argumentos CLI ao método main.",
                "kind": "1d",
                "codeLines": [
                    "public static void main(String[] args)",
                    "System.out.println(\"Argumentos: \" + args.length);",
                    "System.out.println(\"Primeiro arg: \" + args[0]);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"args": "0x3000", "args.length": "1"},
                        "note": "JVM cria o frame de main com args apontando para o array [\"IFAM\"].",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "args", "val": "0x3000", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x3000", "label": "args[0]", "val": "\"IFAM\"", "active": True, "ptrs": ["args"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"args.length": "1", "stdout": "Argumentos: 1"},
                        "note": "Concatena a string com args.length (1) e imprime linha no console.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "args", "val": "0x3000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x3000", "label": "args[0]", "val": "\"IFAM\"", "active": False, "ptrs": ["args"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"args[0]": "\"IFAM\"", "stdout": "Primeiro arg: IFAM"},
                        "note": "Lê o índice 0 do array args e imprime \"Primeiro arg: IFAM\".",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "args", "val": "0x3000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x3000", "label": "args[0]", "val": "\"IFAM\"", "active": True, "ptrs": ["args"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-1-4",
        "num": "1.4",
        "title": "Tipos Primitivos (byte..boolean) e Literais",
        "pdfRef": "Caelum Cap. 3 (3.1-3.2, pp. 16-19); Deitel Cap. 4 (4.14, p. 140)",
        "summary": "Conheça os 8 tipos primitivos de tamanho fixo em Java (byte, short, int, long, float, double, char e boolean) e as regras de escrita de literais.",
        "conceptHtml": (
            "<p>Java possui exatamente <strong>8 tipos primitivos</strong> divididos em inteiros com sinal (<code>byte</code> 8 bits, <code>short</code> 16 bits, <code>int</code> 32 bits, "
            "<code>long</code> 64 bits), ponto flutuante IEEE 754 (<code>float</code> 32 bits, <code>double</code> 64 bits), caractere Unicode UTF-16 sem sinal (<code>char</code> 16 bits) "
            "e lógico (<code>boolean</code>: apenas <code>true</code> ou <code>false</code>).</p>"
            "<p><strong>Analogia:</strong> Os tipos primitivos são caixas padronizadas de fábrica com dimensões idênticas em qualquer país (32 bits para <code>int</code> no Windows, Linux ou Android), "
            "ao contrário de caixas artesanais cujo tamanho muda conforme o fabricante.</p>"
            "<p><strong>Ponte com ATP:</strong> Em C, o tamanho de <code>int</code> e <code>long</code> depende da arquitetura (e você usava <code>sizeof</code>), <code>char</code> ocupa 1 byte ASCII "
            "e inteiros <code>0</code>/<code>1</code> servem como falso/verdadeiro. Em Java, os tamanhos são garantidos pela especificação, não existe <code>sizeof</code>, e <code>boolean</code> não aceita números.</p>"
        ),
        "language": "java",
        "code": """public class TiposPrimitivos {
    public static void main(String[] args) {
        byte idade = 20;                // 8 bits (-128 a 127)
        short ano = 2026;               // 16 bits (-32.768 a 32.767)
        int populacao = 2_300_000;      // 32 bits (sublinhado melhora leitura)
        long distancia = 9_500_000_000L;// 64 bits (sufixo L obrigatorio!)

        float taxa = 3.5f;              // 32 bits (sufixo f obrigatorio!)
        double pi = 3.14159265;         // 64 bits (padrao para decimais)

        char turma = 'A';               // 16 bits Unicode (aspas simples)
        boolean aprovado = true;        // true ou false (nunca 1 ou 0)

        System.out.println(idade + " | " + ano + " | " + populacao + " | " + distancia);
        System.out.println(taxa + " | " + pi + " | " + turma + " | " + aprovado);
    }
}""",
        "logicSteps": [
            "Todo literal inteiro sem sufixo é interpretado pelo compilador como int (32 bits); valores acima de ~2,14 bilhões exigem o sufixo L.",
            "Todo literal decimal com ponto é interpretado como double (64 bits); atribuir 3.5 a um float sem o sufixo f gera erro de compilação.",
            "char usa aspas simples ('A' ou '\\u0041') em 16 bits UTF-16, enquanto boolean aceita exclusivamente true ou false."
        ],
        "pitfall": (
            "Escrever <code>float x = 2.5;</code> ou <code>long pop = 3000000000;</code> esquecendo os sufixos <code>f</code> e <code>L</code>, "
            "ou tentar fazer <code>boolean ativo = 1;</code> trazendo o hábito da linguagem C."
        ),
        "memoryDiagram": {
            "caption": "Largura fixa na Stack dos 8 tipos primitivos na JVM (independente do sistema operacional).",
            "cells": [
                {"idx": 0, "addr": "8 bits", "val": "20", "tag": "byte idade (-128..127)"},
                {"idx": 1, "addr": "32 bits", "val": "2300000", "tag": "int populacao"},
                {"idx": 2, "addr": "64 bits", "val": "9500000000L", "tag": "long distancia"},
                {"idx": 3, "addr": "32 bits", "val": "3.5f", "tag": "float taxa"},
                {"idx": 4, "addr": "64 bits", "val": "3.14159", "tag": "double pi"},
                {"idx": 5, "addr": "16 bits", "val": "'A' (65)", "tag": "char turma"},
                {"idx": 6, "addr": "lógico", "val": "true", "tag": "boolean aprovado"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-4",
                "tabLabel": "Slots Primitivos",
                "badge": "1D • Stack Primitiva",
                "title": "Alocação direta de primitivos na Stack",
                "desc": "Observe que cada variável primitiva armazena o próprio valor na Stack.",
                "kind": "1d",
                "codeLines": [
                    "int populacao = 2_300_000;",
                    "float taxa = 3.5f;",
                    "char turma = 'A';",
                    "boolean aprovado = true;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"populacao": "2300000 (int 32b)"},
                        "note": "Sublinhados em 2_300_000 são ignorados pelo compilador; grava 2300000 na Stack.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "populacao", "val": "2300000", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"populacao": "2300000", "taxa": "3.5 (float 32b)"},
                        "note": "Sufixo f permite armazenar 3.5 em 32 bits sem perda de compilação.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "populacao", "val": "2300000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "taxa", "val": "3.5f", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"turma": "'A' (UTF-16: 65)"},
                        "note": "Grava código Unicode 65 ('A') em 16 bits sem sinal.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "populacao", "val": "2300000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "taxa", "val": "3.5f", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Stack", "label": "turma", "val": "'A'", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"aprovado": "true (boolean)"},
                        "note": "Variável lógica recebe o literal booleano true.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "turma", "val": "'A'", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "aprovado", "val": "true", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-1-5",
        "num": "1.5",
        "title": "Tipos Primitivos vs. Tipos por Referência (Ponte ATP)",
        "pdfRef": "Deitel Cap. 3 (3.3, p. 99); Caelum Cap. 4 (4.7, p. 41)",
        "summary": "Diferencie o armazenamento direto de valores (primitivos) do armazenamento de referências a objetos na Heap (classes e arrays), entendendo atribuição e aliasing.",
        "conceptHtml": (
            "<p>Em Java, toda variável tem um <strong>tipo primitivo</strong> (os 8 básicos) ou um <strong>tipo por referência</strong> (qualquer classe, interface, enum ou array). "
            "Uma variável primitiva guarda o próprio valor dentro do seu espaço na Stack; uma variável por referência guarda apenas um <em>endereço lógico</em> (referência) "
            "que aponta para o objeto real alocado na <strong>Heap</strong> (ou o valor especial <code>null</code> quando não aponta para nenhum objeto).</p>"
            "<p><strong>Analogia:</strong> Uma variável primitiva é o dinheiro em espécie dentro da sua carteira; se você copia a quantia para um amigo, cada um gasta o seu. "
            "Uma referência é o cartão de acesso ao mesmo cofre na Heap: se você entrega uma cópia do cartão (<code>b = a;</code>), ambos abrem e alteram o mesmo cofre (<em>aliasing</em>).</p>"
            "<p><strong>Ponte com ATP:</strong> Em C você diferenciava valor (<code>int x</code>) de ponteiro (<code>int *p</code>) explicitamente com <code>*</code> e <code>&amp;</code>. "
            "Em Java, todos os objetos e arrays funcionam internamente como ponteiros gerenciados (referências), porém sem operadores <code>&amp;</code>, <code>*</code> nem aritmética de endereços.</p>"
        ),
        "language": "java",
        "code": """public class PrimitivoVsReferencia {
    public static void main(String[] args) {
        // Primitivos: copia independente de valor
        int a = 10;
        int b = a;
        b = 99; // Nao afeta 'a'

        // Referencia (array/objeto): copia da referencia (aliasing)
        int[] v1 = {10, 20};
        int[] v2 = v1; // v1 e v2 apontam para o MESMO vetor na Heap
        v2[0] = 99;    // Afeta v1[0] tambem!

        System.out.println("Primitivos: a=" + a + ", b=" + b);
        System.out.println("Referencias: v1[0]=" + v1[0] + ", v2[0]=" + v2[0]);
    }
}""",
        "logicSteps": [
            "Na atribuição int b = a, o valor 10 é copiado para b; alterar b deixa a intacto em 10.",
            "Na atribuição int[] v2 = v1, não há clonagem do vetor: apenas a referência (ex.: 0x5000) é copiada para v2.",
            "Como v1 e v2 apontam para o mesmo objeto na Heap, modificar v2[0] altera também o que v1[0] enxerga."
        ],
        "pitfall": (
            "Acreditar que <code>Aluno a2 = a1;</code> cria um segundo objeto independente na memória, ou tentar acessar métodos em uma referência "
            "<code>null</code> (o que dispara <code>NullPointerException</code> em tempo de execução)."
        ),
        "memoryDiagram": {
            "caption": "Primitivos isolados na Stack vs. duas referências na Stack compartilhando o mesmo objeto na Heap.",
            "cells": [
                {"idx": 0, "addr": "Stack", "val": "10", "tag": "int a (independente)"},
                {"idx": 1, "addr": "Stack", "val": "99", "tag": "int b (cópia alterada)"},
                {"idx": 2, "addr": "Stack", "val": "ref -> 0x5000", "tag": "int[] v1"},
                {"idx": 3, "addr": "Stack", "val": "ref -> 0x5000", "tag": "int[] v2 (aliasing)"},
                {"idx": 4, "addr": "0x5000 (Heap)", "val": "[99, 20]", "tag": "Vetor compartilhado"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-5",
                "tabLabel": "Valor vs Referência",
                "badge": "1D • Stack × Heap",
                "title": "Cópia de valor vs. Aliasing de referência",
                "desc": "Veja por que b = 99 não afeta a, mas v2[0] = 99 afeta v1[0].",
                "kind": "1d",
                "codeLines": [
                    "int a = 10; int b = a; b = 99;",
                    "int[] v1 = {10, 20};",
                    "int[] v2 = v1;",
                    "v2[0] = 99;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"a": "10", "b": "99"},
                        "note": "a e b são primitivos independentes na Stack: mudar b não muda a.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "a", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "b", "val": "99", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"v1": "0x5000", "v1[0]": "10", "v1[1]": "20"},
                        "note": "new int[]{10, 20} cria objeto na Heap em 0x5000 e grava endereço em v1.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "v1", "val": "0x5000", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x5000", "label": "Heap[0]", "val": "10", "active": True, "ptrs": ["v1"]},
                            {"idx": 2, "addr": "0x5004", "label": "Heap[1]", "val": "20", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"v1": "0x5000", "v2": "0x5000"},
                        "note": "v2 recebe cópia da referência 0x5000: aliasing estabelecido!",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "v1", "val": "0x5000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "v2", "val": "0x5000", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x5000", "label": "Heap[0]", "val": "10", "active": False, "ptrs": ["v1", "v2"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"v1[0]": "99", "v2[0]": "99"},
                        "note": "Alteração em v2[0] modifica 0x5000, refletindo imediatamente em v1[0].",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "v1", "val": "0x5000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "v2", "val": "0x5000", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x5000", "label": "Heap[0]", "val": "99", "active": True, "ptrs": ["v1", "v2"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-1-6",
        "num": "1.6",
        "title": "Casting, Promoção Numérica e Operadores",
        "pdfRef": "Caelum Cap. 3 (3.5, pp. 20-22); Javanotes Cap. 2 (2.5, pp. 62-68)",
        "summary": "Domine conversões implícitas (widening) e explícitas (narrowing cast), regras de promoção em expressões e precedência de operadores.",
        "conceptHtml": (
            "<p>Java realiza automaticamente conversões de <strong>alargamento (widening)</strong> sem risco de perda de alcance (<code>byte → short → int → long → float → double</code>, "
            "além de <code>char → int</code>). Já o <strong>estreitamento (narrowing)</strong> — como converter <code>double</code> para <code>int</code> — exige <em>casting explícito</em> "
            "<code>(int) valor</code>, truncando a parte fracionária (sem arredondar).</p>"
            "<p><strong>Analogia:</strong> Despejar água de um copo de 200 ml em uma jarra de 1 litro é seguro e automático (<em>widening</em>). "
            "Passar da jarra para o copo exige assumir o risco de derramar o excesso com uma autorização explícita (<em>cast</em>).</p>"
            "<p><strong>Ponte com ATP:</strong> Em C, atribuir um <code>double</code> a um <code>int</code> apenas trunca silenciosamente (no máximo um warning). "
            "Em Java, o compilador <strong>bloqueia com erro</strong> qualquer narrowing sem cast explícito, e também promove automaticamente <code>byte</code>/<code>short</code>/<code>char</code> "
            "para <code>int</code> antes de somar (<code>byte c = a + b;</code> não compila sem cast!).</p>"
        ),
        "language": "java",
        "code": """public class CastingOperadores {
    public static void main(String[] args) {
        int a = 7, b = 2;
        double divInteira = a / b;          // 7 / 2 -> 3 -> promovido para 3.0!
        double divReal = (double) a / b;    // 7.0 / 2 -> 3.5

        double nota = 8.95;
        int inteira = (int) nota;           // Cast explicito: trunca para 8

        byte x = 10, y = 20;
        byte soma = (byte) (x + y);         // x + y resulta em int; exige cast

        int k = 5;
        int pos = k++;                      // pos recebe 5; k vira 6
        boolean ok = (k > 0) && (soma == 30);

        System.out.println(divInteira + " | " + divReal + " | " + inteira + " | " + pos + " | " + ok);
    }
}""",
        "logicSteps": [
            "A expressão a / b entre dois int executa divisão inteira (3) antes mesmo de atribuir o resultado a double (3.0).",
            "Aplicar (double) em um dos operandos promove o outro para double, produzindo divisão real (3.5).",
            "Operações aritméticas com byte, short ou char sempre promovem os operandos para int; guardar de volta em byte exige (byte) (...)."
        ],
        "pitfall": (
            "Escrever <code>double media = (nota1 + nota2) / 2;</code> quando as notas são <code>int</code> (perdendo o <code>.5</code>) "
            "ou esquecer parênteses em <code>(byte) (x + y)</code> — pois <code>(byte) x + y</code> faz cast só em <code>x</code> e volta a somar como <code>int</code>."
        ),
        "memoryDiagram": {
            "caption": "Promoção e truncamento passo a passo: divisão inteira vs. cast antes da divisão.",
            "cells": [
                {"idx": 0, "addr": "Expr 1", "val": "7 / 2 = 3 -> 3.0", "tag": "divInteira (perdeu .5)"},
                {"idx": 1, "addr": "Expr 2", "val": "7.0 / 2 = 3.5", "tag": "divReal (cast antes)"},
                {"idx": 2, "addr": "Expr 3", "val": "(int) 8.95 = 8", "tag": "Narrowing trunca"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-6",
                "tabLabel": "Cast e Promoção",
                "badge": "1D • Expressões",
                "title": "Avaliação de divisão inteira, cast e pós-incremento",
                "desc": "Veja o resultado exato gravado em cada variável.",
                "kind": "1d",
                "codeLines": [
                    "int a = 7, b = 2;",
                    "double divInteira = a / b;",
                    "double divReal = (double) a / b;",
                    "int k = 5; int pos = k++;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"a": "7", "b": "2"},
                        "note": "Inicializa dois inteiros na Stack.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "a", "val": "7", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "b", "val": "2", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"a": "7", "b": "2", "divInteira": "3.0"},
                        "note": "7 / 2 é divisão inteira = 3; só depois é alargada para 3.0.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "divInteira", "val": "3.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"divInteira": "3.0", "divReal": "3.5"},
                        "note": "Cast (double) tem precedência sobre /; 7.0 / 2 promove b e gera 3.5.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "divInteira", "val": "3.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "divReal", "val": "3.5", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"k": "6", "pos": "5"},
                        "note": "Pós-incremento entrega 5 a pos e só depois incrementa k para 6.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "pos", "val": "5", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "k", "val": "6", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-1-7",
        "num": "1.7",
        "title": "Saída Formatada (System.out.println e printf)",
        "pdfRef": "Deitel Cap. 2 (2.2 & 2.4, pp. 63-70); Javanotes Cap. 2 (2.4.1, p. 53)",
        "summary": "Domine os métodos System.out.print, println e printf, entendendo precedência da concatenação de strings e especificadores de formato.",
        "conceptHtml": (
            "<p>Para exibir dados no console padrão, Java oferece o objeto <code>System.out</code> com três métodos principais: <code>print(...)</code> (mantém o cursor na mesma linha), "
            "<code>println(...)</code> (imprime e quebra a linha) e <code>printf(formato, args...)</code> (saída formatada com especificadores como <code>%d</code>, <code>%.2f</code>, "
            "<code>%s</code> e <code>%n</code>).</p>"
            "<p><strong>Analogia:</strong> <code>println</code> é como uma impressora de etiquetas simples que cola textos em sequência; <code>printf</code> é um formulário "
            "com caixas de largura e precisão definidas para alinhar relatórios e casas decimais.</p>"
            "<p><strong>Ponte com ATP:</strong> O <code>System.out.printf</code> herda diretamente o estilo do <code>printf</code> de C (<code>&lt;stdio.h&gt;</code>), mas traz duas novidades: "
            "o especificador <code>%n</code> (quebra de linha portátil entre Windows <code>\\r\\n</code> e Linux <code>\\n</code>) e o uso do operador <code>+</code> para concatenar "
            "textos sem precisar de <code>sprintf</code>.</p>"
        ),
        "language": "java",
        "code": """public class SaidaFormatada {
    public static void main(String[] args) {
        String aluno = "Lucas";
        int faltas = 2;
        double media = 8.467;

        // Cuidado com a precedencia da concatenacao!
        System.out.println("Soma errada: " + 2 + 3);     // "Soma errada: 23"
        System.out.println("Soma certa: " + (2 + 3));    // "Soma certa: 5"

        // Tabela alinhada com printf (%n e quebra portatil)
        System.out.printf("%-10s | Faltas: %02d | Media: %.2f%n", aluno, faltas, media);
    }
}""",
        "logicSteps": [
            "O operador + avalia da esquerda para a direita: se o operando esquerdo já for String, o operando direito vira texto (concatenação, não soma!).",
            "Use parênteses em expressões aritméticas dentro de println, como \"Total: \" + (a + b), para forçar a soma numérica antes da concatenação.",
            "No printf, %-10s alinha texto à esquerda em 10 colunas, %02d preenche inteiro com zero à esquerda e %.2f arredonda a exibição para 2 casas decimais."
        ],
        "pitfall": (
            "Esquecer parênteses ao somar dentro de <code>println</code> (<code>\"Total: \" + 4 + 6</code> imprime <code>Total: 46</code> em vez de <code>Total: 10</code>) "
            "ou usar <code>%d</code> para imprimir um <code>double</code> em <code>printf</code> (lança <code>IllegalFormatConversionException</code> em tempo de execução)."
        ),
        "memoryDiagram": {
            "caption": "Avaliação da esquerda para a direita de \"Soma: \" + 2 + 3 vs. \"Soma: \" + (2 + 3).",
            "cells": [
                {"idx": 0, "addr": "Passo 1", "val": "\"Soma: \" + 2 -> \"Soma: 2\"", "tag": "String + int = String"},
                {"idx": 1, "addr": "Passo 2", "val": "\"Soma: 2\" + 3 -> \"Soma: 23\"", "tag": "Sem parênteses"},
                {"idx": 2, "addr": "Com ( )", "val": "\"Soma: \" + (2 + 3) -> \"Soma: 5\"", "tag": "Parênteses priorizam soma"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-7",
                "tabLabel": "Concatenação vs printf",
                "badge": "1D • Saída Console",
                "title": "Precedência do operador + e formatação printf",
                "desc": "Compare a construção da String antes e depois de usar parênteses.",
                "kind": "1d",
                "codeLines": [
                    "int a = 2, b = 3;",
                    "String s1 = \"R: \" + a + b;",
                    "String s2 = \"R: \" + (a + b);",
                    "System.out.printf(\"%.1f%n\", 8.46);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"a": "2", "b": "3"},
                        "note": "Define dois inteiros na Stack.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "a", "val": "2", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "b", "val": "3", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"s1": "\"R: 23\""},
                        "note": "\"R: \" + 2 gera \"R: 2\"; depois \"R: 2\" + 3 gera \"R: 23\".",
                        "cells": [
                            {"idx": 0, "addr": "Heap", "label": "s1", "val": "\"R: 23\"", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"s1": "\"R: 23\"", "s2": "\"R: 5\""},
                        "note": "Parênteses calculam 2 + 3 = 5 primeiro; depois \"R: \" + 5 gera \"R: 5\".",
                        "cells": [
                            {"idx": 0, "addr": "Heap", "label": "s1", "val": "\"R: 23\"", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Heap", "label": "s2", "val": "\"R: 5\"", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"stdout": "8.5 (ou 8,5 conforme Locale)"},
                        "note": "printf formata com 1 casa decimal arredondando 8.46 na exibição e quebra linha (%n).",
                        "cells": [
                            {"idx": 0, "addr": "Console", "label": "stdout", "val": "8.5\\n", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-1-8",
        "num": "1.8",
        "title": "Entrada de Dados com Scanner e Armadilha do Buffer",
        "pdfRef": "Deitel Cap. 2 (2.5.3, pp. 72-74); Javanotes Cap. 2 (2.4.6, p. 61)",
        "summary": "Aprenda a ler inteiros, decimais e textos via java.util.Scanner e a evitar o erro clássico do '\\n' deixado no buffer antes de nextLine().",
        "conceptHtml": (
            "<p>Para ler do teclado (<code>System.in</code>), importamos <code>java.util.Scanner</code> e criamos uma instância com <code>Scanner sc = new Scanner(System.in);</code>. "
            "Métodos orientados a token como <code>nextInt()</code>, <code>nextDouble()</code> e <code>next()</code> pulam espaços/quebras de linha iniciais, leem até o delimitador "
            "e <strong>deixam o caractere <code>\\n</code> (Enter) no buffer</strong>. Já <code>nextLine()</code> lê tudo até o próximo <code>\\n</code> e o consome.</p>"
            "<p><strong>Analogia:</strong> Imagine um leitor de código de barras (<code>nextInt()</code>) que lê o número da etiqueta e para exatamente antes da linha divisória (<code>\\n</code>). "
            "Se logo em seguida uma tesoura (<code>nextLine()</code>) cortar até a próxima linha divisória, ela corta um pedaço vazio!</p>"
            "<p><strong>Ponte com ATP:</strong> É exatamente a mesma armadilha de <code>scanf(\"%d\", &amp;n);</code> seguido de <code>fgets(nome, 50, stdin);</code> em C! "
            "Em Java, resolvemos chamando um <code>sc.nextLine();</code> extra para limpar o <code>\\n</code> pendente (ou lendo sempre com <code>nextLine()</code> e convertendo com <code>Integer.parseInt</code>).</p>"
        ),
        "language": "java",
        "code": """import java.util.Scanner;

public class LeituraSegura {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Idade: ");
        int idade = sc.nextInt();
        sc.nextLine(); // Limpa o '\\n' deixado pelo nextInt()!

        System.out.print("Nome completo: ");
        String nome = sc.nextLine();

        System.out.println("Aluno: " + nome + " (" + idade + " anos)");
        sc.close();
    }
}""",
        "logicSteps": [
            "import java.util.Scanner; disponibiliza a classe Scanner fora do pacote java.lang.",
            "sc.nextInt() lê apenas os dígitos do número e deixa a quebra de linha '\\n' aguardando no fluxo System.in.",
            "Chamar sc.nextLine() imediatamente após nextInt() descarta o '\\n' residual, permitindo que o próximo nextLine() leia o nome completo."
        ],
        "pitfall": (
            "Chamar <code>nextLine()</code> logo depois de <code>nextInt()</code> ou <code>nextDouble()</code> sem limpar o buffer — a variável <code>String</code> recebe uma string vazia <code>\"\"</code> "
            "e o programa parece \"pular\" a leitura do nome. Também atenção ao separador decimal do sistema operacional em <code>nextDouble()</code> (ponto vs. vírgula)."
        ),
        "memoryDiagram": {
            "caption": "Cursor de leitura no buffer de System.in durante `nextInt()` -> limpeza `nextLine()` -> `nextLine()` do nome.",
            "cells": [
                {"idx": 0, "addr": "Buffer [0..1]", "val": "'2' '0'", "tag": "Consumido por nextInt()"},
                {"idx": 1, "addr": "Buffer [2]", "val": "'\\n'", "tag": "Fica pendente! Limpo por nextLine() extra"},
                {"idx": 2, "addr": "Buffer [3..11]", "val": "\"Ana Silva\\n\"", "tag": "Lido por nome = sc.nextLine()"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-8",
                "tabLabel": "Buffer Scanner",
                "badge": "1D • Entrada System.in",
                "title": "Movimento do cursor no buffer `\"20\\nAna Silva\\n\"`",
                "desc": "Veja por que o nextLine() intermediário é indispensável.",
                "kind": "1d",
                "codeLines": [
                    "int idade = sc.nextInt();",
                    "sc.nextLine(); // consome \\n",
                    "String nome = sc.nextLine();"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"idade": "20", "bufferRestante": "\"\\nAna Silva\\n\""},
                        "note": "nextInt() lê '20' e para exatamente antes do '\\n'.",
                        "cells": [
                            {"idx": 0, "addr": "Token", "label": "20", "val": "Lido", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Buf", "label": "\\n", "val": "Pendente", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Buf", "label": "Texto", "val": "Ana Silva\\n", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"idade": "20", "descartado": "\"\"", "bufferRestante": "\"Ana Silva\\n\""},
                        "note": "sc.nextLine() lê até o '\\n' (string vazia) e remove o '\\n' do buffer.",
                        "cells": [
                            {"idx": 0, "addr": "Token", "label": "20", "val": "Lido", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Buf", "label": "\\n", "val": "Consumido", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "Buf", "label": "Texto", "val": "Ana Silva\\n", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"idade": "20", "nome": "\"Ana Silva\"", "bufferRestante": "\"\""},
                        "note": "Agora sim nextLine() lê toda a linha \"Ana Silva\" com espaços.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "idade", "val": "20", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Heap", "label": "nome", "val": "\"Ana Silva\"", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-1-9",
        "num": "1.9",
        "title": "Controle de Fluxo: if/else, switch e Escopo de Blocos",
        "pdfRef": "Caelum Cap. 3 (3.6 & 3.10, pp. 23-24, 27); Deitel Cap. 4-5 (pp. 117, 165)",
        "summary": "Use condicionais estritamente booleanas, switch (inclusive com String) e entenda as regras rigorosas de escopo de blocos em Java.",
        "conceptHtml": (
            "<p>Em Java, a condição dentro de <code>if (...)</code> deve resultar obrigatoriamente em um valor <code>boolean</code>. "
            "O comando <code>switch</code> aceita expressões dos tipos <code>byte</code>, <code>short</code>, <code>char</code>, <code>int</code>, <code>enum</code> e <code>String</code> "
            "(desde o Java 7), exigindo <code>break;</code> ao final de cada <code>case</code> para evitar execução em cascata (<em>fall-through</em>). "
            "Toda variável declarada dentro de um bloco <code>{ ... }</code> só existe até a chave de fechamento <code>}</code>.</p>"
            "<p><strong>Analogia:</strong> Cada bloco <code>{ ... }</code> é uma sala fechada com lousa própria: o que você escreve na lousa dentro da sala do <code>if</code> "
            "é apagado assim que sai pela porta <code>}</code> — quem está no corredor externo não consegue mais ler.</p>"
            "<p><strong>Ponte com ATP:</strong> Em C, <code>if (x = 5)</code> compila (atribui 5 e entra no <code>if</code> por ser diferente de zero!) e você pode redeclarar "
            "uma variável interna com mesmo nome de uma externa (sombreamento). Em Java, <code>if (x = 5)</code> é erro de compilação (pois <code>5</code> não é <code>boolean</code>) "
            "e Java proíbe sombrear outra variável local no mesmo método.</p>"
        ),
        "language": "java",
        "code": """public class FluxoEscopo {
    public static void main(String[] args) {
        double media = 7.5;
        String conceito; // Declarada fora para sobreviver ao if/else

        if (media >= 9.0) {
            conceito = "A";
        } else if (media >= 7.0) {
            conceito = "B";
        } else {
            conceito = "C";
        }

        switch (conceito) {
            case "A":
                System.out.println("Excelente");
                break;
            case "B":
                System.out.println("Aprovado com conceito B");
                break;
            default:
                System.out.println("Em recuperacao");
                break;
        }
    }
}""",
        "logicSteps": [
            "Como conceito é usada após o if/else, ela precisa ser declarada antes do bloco condicional.",
            "A condição media >= 7.0 retorna boolean (true); sem atribuir em todos os caminhos possíveis, o compilador acusaria variável não inicializada.",
            "switch (conceito) compara o conteúdo da String usando equivalência interna (como equals) e salta ao case \"B\", encerrando no break."
        ],
        "pitfall": (
            "Declarar <code>String msg = \"Ok\";</code> dentro do bloco <code>if { ... }</code> e tentar imprimi-la depois do <code>}</code> (erro de escopo), "
            "ou esquecer o <code>break;</code> em um <code>case</code> do <code>switch</code>, executando o próximo caso por acidente."
        ),
        "memoryDiagram": {
            "caption": "Tempo de vida das variáveis na Stack entre blocos aninhados.",
            "cells": [
                {"idx": 0, "addr": "Escopo main", "val": "7.5", "tag": "double media (visível em todo main)"},
                {"idx": 1, "addr": "Escopo main", "val": "\"B\"", "tag": "String conceito (sobrevive após if/else)"},
                {"idx": 2, "addr": "Bloco if", "val": "(apagado na })", "tag": "Variáveis locais ao bloco morrem no }"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-9",
                "tabLabel": "Desvio e switch",
                "badge": "1D • Controle de Fluxo",
                "title": "Execução encadeada de if/else if e switch(String)",
                "desc": "Acompanhe a seleção de conceito e o desvio direto para case \"B\".",
                "kind": "1d",
                "codeLines": [
                    "double media = 7.5; String conceito;",
                    "else if (media >= 7.0) conceito = \"B\";",
                    "switch (conceito) -> case \"B\":",
                    "break;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"media": "7.5", "conceito": "<não inicializada>"},
                        "note": "Declara media = 7.5 e reserva conceito no escopo de main.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "media", "val": "7.5", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "conceito", "val": "?", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"media": "7.5", "conceito": "\"B\""},
                        "note": "media >= 9.0 é false; media >= 7.0 é true -> conceito recebe \"B\".",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "media", "val": "7.5", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "conceito", "val": "\"B\"", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"conceito": "\"B\"", "stdout": "Aprovado com conceito B"},
                        "note": "switch salta diretamente para case \"B\" e imprime a mensagem.",
                        "cells": [
                            {"idx": 0, "addr": "Console", "label": "stdout", "val": "Aprovado B", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"controle": "saiu do switch"},
                        "note": "break interrompe o switch evitando entrar no bloco default.",
                        "cells": [
                            {"idx": 0, "addr": "PC", "label": "fluxo", "val": "Fim switch", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-1-10",
        "num": "1.10",
        "title": "Laços de Repetição: while, do..while, for e break/continue",
        "pdfRef": "Caelum Cap. 3 (3.7-3.9, pp. 25-27); Deitel Cap. 5 (5.3-5.8, pp. 156-172)",
        "summary": "Escolha adequadamente entre while, do..while e for, dominando escopo de contador e desvios com break e continue.",
        "conceptHtml": (
            "<p>Java oferece três estruturas clássicas de repetição: <code>while</code> (testa antes, executa 0 ou mais vezes), <code>do ... while (cond);</code> (executa o corpo ao menos 1 vez "
            "antes de testar) e <code>for (inicializacao; condicao; passo)</code> (ideal para iterações contadas). O comando <code>break</code> encerra o laço imediatamente; "
            "<code>continue</code> salta o restante da iteração atual e avança para o próximo teste (no <code>for</code>, executando antes a etapa de passo/incremento).</p>"
            "<p><strong>Analogia:</strong> Em uma linha de produção, <code>continue</code> descarta apenas a peça defeituosa atual e puxa a próxima da esteira; "
            "<code>break</code> aperta o botão vermelho que desliga a esteira inteira.</p>"
            "<p><strong>Ponte com ATP:</strong> A sintaxe é idêntica à de C99/C11, com destaque para a segurança de tipos (condição estritamente <code>boolean</code>) "
            "e para a possibilidade de usar <em>rótulos</em> (<code>externo: for (...) { break externo; }</code>) para sair de laços aninhados sem precisar de variáveis flag ou <code>goto</code> (<code>goto</code> é palavra reservada proibida em Java).</p>"
        ),
        "language": "java",
        "code": """public class LacosJava {
    public static void main(String[] args) {
        int soma = 0;
        for (int i = 1; i <= 6; i++) {
            if (i % 2 != 0) {
                continue; // Pula impares, mas executa i++!
            }
            if (i == 6) {
                break;    // Encerra o laco ao chegar em 6
            }
            soma += i;    // Soma apenas 2 + 4 = 6
        }

        int tent = 0;
        do {
            tent++;
        } while (tent < 1); // Executa exatamente 1 vez

        System.out.println("soma=" + soma + " | tent=" + tent);
    }
}""",
        "logicSteps": [
            "Quando i é ímpar (1, 3, 5), continue ignora soma += i e salta direto para o incremento i++.",
            "Quando i vale 2 e 4, o código acumula em soma (2 + 4 = 6).",
            "Quando i chega a 6, break encerra o laço for antes de somar 6; em seguida, do..while roda ao menos uma vez deixando tent = 1."
        ],
        "pitfall": (
            "Usar <code>continue</code> dentro de um laço <code>while</code> esquecendo de incrementar o contador antes do <code>continue</code> (causando loop infinito!), "
            "ou esquecer o ponto e vírgula obrigatório ao final de <code>do { ... } while (cond);</code>."
        ),
        "memoryDiagram": {
            "caption": "Estado do acumulador soma e do contador i ao longo das iterações com continue e break.",
            "cells": [
                {"idx": 0, "addr": "i=1", "val": "continue", "tag": "ímpar: soma continua 0"},
                {"idx": 1, "addr": "i=2", "val": "soma=2", "tag": "par: acumula +2"},
                {"idx": 2, "addr": "i=3", "val": "continue", "tag": "ímpar: soma continua 2"},
                {"idx": 3, "addr": "i=4", "val": "soma=6", "tag": "par: acumula +4"},
                {"idx": 4, "addr": "i=6", "val": "break", "tag": "sai do laço com soma=6"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-10",
                "tabLabel": "continue e break",
                "badge": "1D • Repetição",
                "title": "Traço de `for` com `continue` e `break`",
                "desc": "Observe que `continue` não pula o `i++` do `for`.",
                "kind": "1d",
                "codeLines": [
                    "int soma = 0; // inicio i=1",
                    "if (i % 2 != 0) continue;",
                    "if (i == 6) break;",
                    "soma += i;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"i": "1", "soma": "0"},
                        "note": "Inicia o for com i = 1 e soma = 0.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "i", "val": "1", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "soma", "val": "0", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"i": "2", "soma": "0"},
                        "note": "1 % 2 != 0 é true: continue pula para i++, levando i para 2.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "i", "val": "2", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "soma", "val": "0", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"i": "2", "soma": "2"},
                        "note": "i=2 é par e !=6: soma recebe 0 + 2 = 2.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "i", "val": "2", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "soma", "val": "2", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"i": "6", "soma": "6"},
                        "note": "Após i=4 somar +4 (soma=6) e i=5 pular, em i=6 o break encerra o laço.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "i", "val": "6", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "soma", "val": "6", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-1-11",
        "num": "1.11",
        "title": "Arrays Unidimensionais em Java (.length, Inicialização e Heap)",
        "pdfRef": "Caelum Cap. 5 (5.1-5.3, pp. 57-60); Deitel Cap. 7 (7.2-7.4, pp. 227-235)",
        "summary": "Entenda arrays como objetos alocados dinamicamente na Heap com inicialização padrão garantida, atributo .length e verificação automática de limites.",
        "conceptHtml": (
            "<p>Em Java, todo array é um <strong>objeto alocado na Heap</strong> através de <code>new</code> (ou lista inicializadora <code>{...}</code>). "
            "Ao criar <code>int[] v = new int[4];</code>, a JVM zera todas as posições automaticamente (<code>0</code> para números, <code>false</code> para boolean, "
            "<code>null</code> para referências) e armazena a capacidade fixa no atributo imutável <code>v.length</code>.</p>"
            "<p><strong>Analogia:</strong> Um array em Java é como um armário numerado de <code>0</code> a <code>n-1</code> entregue limpo e trancado com segurança: "
            "o número total de gavetas fica gravado na porta (<code>.length</code>) e tentar abrir a gaveta <code>n</code> dispara um alarme imediato.</p>"
            "<p><strong>Ponte com ATP:</strong> Em C, <code>int v[4];</code> na Stack nasce com lixo de memória, você precisa passar o tamanho <code>n</code> separado para funções "
            "e acessar <code>v[4]</code> corrompe memória silenciosamente. Em Java, arrays carregam <code>v.length</code> consigo e qualquer índice fora de <code>0 .. length-1</code> "
            "lança <code>ArrayIndexOutOfBoundsException</code>.</p>"
        ),
        "language": "java",
        "code": """public class ArraysUnidimensionais {
    public static double media(double[] notas) {
        double soma = 0.0;
        for (int i = 0; i < notas.length; i++) {
            soma += notas[i];
        }
        return soma / notas.length;
    }

    public static void main(String[] args) {
        int[] zeros = new int[3];         // Nasce [0, 0, 0] na Heap
        double[] provas = {7.0, 8.5, 9.5};// length == 3
        zeros[1] = 42;

        System.out.println("zeros[0]=" + zeros[0] + ", zeros[1]=" + zeros[1]);
        System.out.println("Tamanho=" + provas.length + ", Media=" + media(provas));
    }
}""",
        "logicSteps": [
            "int[] zeros = new int[3] cria o array na Heap com valores padrão 0 e atributo length igual a 3.",
            "notas.length é um atributo final do array (sem parênteses!), diferente de String.length() que é um método.",
            "Ao passar provas para media(double[] notas), passa-se uma cópia da referência ao array na Heap, sem duplicar os elementos."
        ],
        "pitfall": (
            "Escrever <code>notas.length()</code> com parênteses (erro de compilação: <code>length</code> em array é campo, não método) "
            "ou usar <code>i &lt;= notas.length</code> no laço, disparando <code>ArrayIndexOutOfBoundsException</code> no último passo."
        ),
        "memoryDiagram": {
            "caption": "Array de inteiros na Heap: referência na Stack aponta para o bloco que guarda .length e os elementos.",
            "cells": [
                {"idx": 0, "addr": "Stack", "val": "ref -> 0x6000", "tag": "int[] zeros"},
                {"idx": 1, "addr": "0x6000 (Heap)", "val": "length = 3", "tag": "Metadado imutável"},
                {"idx": 2, "addr": "0x6004 (Heap)", "val": "0", "tag": "zeros[0] (default)"},
                {"idx": 3, "addr": "0x6008 (Heap)", "val": "42", "tag": "zeros[1] (modificado)"},
                {"idx": 4, "addr": "0x600C (Heap)", "val": "0", "tag": "zeros[2] (default)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-11",
                "tabLabel": "Array na Heap",
                "badge": "1D • Vetores Java",
                "title": "Alocação zero-inicializada e escrita por índice",
                "desc": "Acompanhe a criação de zeros na Heap e o acesso seguro com .length.",
                "kind": "1d",
                "codeLines": [
                    "int[] zeros = new int[3];",
                    "zeros[1] = 42;",
                    "int tam = zeros.length;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"zeros": "0x6000", "zeros.length": "3"},
                        "note": "Aloca 3 inteiros na Heap inicializados com 0.",
                        "cells": [
                            {"idx": 0, "addr": "0x6004", "label": "[0]", "val": "0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x6008", "label": "[1]", "val": "0", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x600C", "label": "[2]", "val": "0", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"zeros[1]": "42"},
                        "note": "JVM valida 0 <= 1 < 3 e grava 42 na posição [1].",
                        "cells": [
                            {"idx": 0, "addr": "0x6004", "label": "[0]", "val": "0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x6008", "label": "[1]", "val": "42", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x600C", "label": "[2]", "val": "0", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"tam": "3", "zeros[1]": "42"},
                        "note": "Lê o atributo .length do objeto array (3).",
                        "cells": [
                            {"idx": 0, "addr": "0x6004", "label": "[0]", "val": "0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x6008", "label": "[1]", "val": "42", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "0x600C", "label": "[2]", "val": "0", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "Stack", "label": "tam", "val": "3", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-1-12",
        "num": "1.12",
        "title": "for-each (Enhanced for) e Matrizes 2D",
        "pdfRef": "Caelum Cap. 5 (5.4, p. 60); Deitel Cap. 7 (7.7 & 7.11, pp. 241, 248); Javanotes Cap. 7 (7.5, p. 377)",
        "summary": "Percorra coleções e arrays com o for aprimorado (for-each) e entenda matrizes 2D em Java como arrays de referências a linhas.",
        "conceptHtml": (
            "<p>O laço <strong>for-each</strong> (<code>for (Tipo elem : array)</code>) percorre todos os elementos sem usar índice explícito, evitando erros de limite. "
            "Contudo, <code>elem</code> é uma <em>cópia local</em> de cada elemento: reatribuir <code>elem = 0;</code> não altera o array original! "
            "Já uma <strong>matriz 2D</strong> (<code>int[][] m = new int[2][3];</code>) em Java não é um bloco contínuo único, e sim um <strong>array de arrays</strong>: "
            "<code>m</code> guarda referências para cada linha (inclusive permitindo linhas de tamanhos diferentes — matrizes irregulares ou <em>ragged</em>).</p>"
            "<p><strong>Analogia:</strong> O <code>for-each</code> é como um guia turístico lendo os cartões de cada passageiro sem saber o número da poltrona; "
            "a matriz 2D é um fichário suspenso onde a gaveta principal guarda pastas (linhas), e cada pasta pode ter quantidade própria de folhas (colunas).</p>"
            "<p><strong>Ponte com ATP:</strong> Em C, <code>int m[2][3]</code> ocupa um bloco único contíguo em <em>row-major order</em>. Em Java, <code>m.length</code> retorna o número de linhas, "
            "e <code>m[i].length</code> retorna o número de colunas da linha <code>i</code> (que pode até variar entre linhas!).</p>"
        ),
        "language": "java",
        "code": """public class MatrizesEForEach {
    public static void main(String[] args) {
        int[][] m = {
            {1, 2, 3},
            {4, 5, 6}
        };

        int soma = 0;
        // Percorrendo matriz 2D com for-each aninhado
        for (int[] linha : m) {
            for (int valor : linha) {
                soma += valor;
            }
        }
        System.out.println("Linhas=" + m.length + " Cols=" + m[0].length + " Soma=" + soma);

        // Matriz irregular (ragged): cada linha alocada com seu tamanho
        int[][] tri = new int[2][];
        tri[0] = new int[1];
        tri[1] = new int[3];
        System.out.println("tri[0].len=" + tri[0].length + " tri[1].len=" + tri[1].length);
    }
}""",
        "logicSteps": [
            "No for-each externo, cada elemento de m (do tipo int[][]) é uma linha do tipo int[].",
            "No for-each interno, cada elemento de linha é um int copiado para valor, acumulando soma = 21.",
            "Em int[][] tri = new int[2][], apenas o vetor de referências às linhas é alocado primeiro, permitindo linhas de comprimentos distintos."
        ],
        "pitfall": (
            "Tentar modificar os valores de um array de primitivos dentro de um <code>for (int x : v) { x = x * 2; }</code> — a alteração ocorre apenas na variável local <code>x</code>, "
            "deixando <code>v</code> intacto (para modificar elementos, use o <code>for</code> tradicional com índice)."
        ),
        "memoryDiagram": {
            "caption": "Matriz 2D em Java como array de referências: m aponta para vetor de linhas, e cada m[i] aponta para seu array na Heap.",
            "cells": [
                {"idx": 0, "addr": "Stack", "val": "ref -> 0x7000", "tag": "int[][] m"},
                {"idx": 1, "addr": "0x7000 (Heap)", "val": "[0x7100, 0x7200]", "tag": "m[0] e m[1] (length=2)"},
                {"idx": 2, "addr": "0x7100 (Heap)", "val": "[1, 2, 3]", "tag": "linha 0 (m[0].length=3)"},
                {"idx": 3, "addr": "0x7200 (Heap)", "val": "[4, 5, 6]", "tag": "linha 1 (m[1].length=3)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-12",
                "tabLabel": "Matriz 2D",
                "badge": "2D • Array de Arrays",
                "title": "Soma na diagonal principal de matriz 2×3",
                "desc": "Acompanhe o percurso em grade 2D acessando m[i][j].",
                "kind": "2d",
                "codeLines": [
                    "int[][] m = {{1, 2, 3}, {4, 5, 6}};",
                    "soma += m[0][0]; // 1",
                    "soma += m[1][1]; // 1 + 5 = 6",
                    "soma += m[1][2]; // 6 + 6 = 12"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"m.length": "2", "m[0].length": "3", "soma": "0"},
                        "note": "Matriz 2x3 inicializada na Heap.",
                        "grid": [[1, 2, 3], [4, 5, 6]],
                        "active2d": []
                    },
                    {
                        "line": 1,
                        "vars": {"i": "0", "j": "0", "soma": "1"},
                        "note": "Lê m[0][0] = 1 e acumula em soma.",
                        "grid": [[1, 2, 3], [4, 5, 6]],
                        "active2d": [[0, 0]]
                    },
                    {
                        "line": 2,
                        "vars": {"i": "1", "j": "1", "soma": "6"},
                        "note": "Lê m[1][1] = 5 e soma passa para 6.",
                        "grid": [[1, 2, 3], [4, 5, 6]],
                        "active2d": [[1, 1]]
                    },
                    {
                        "line": 3,
                        "vars": {"i": "1", "j": "2", "soma": "12"},
                        "note": "Lê m[1][2] = 6 e soma fecha em 12.",
                        "grid": [[1, 2, 3], [4, 5, 6]],
                        "active2d": [[1, 2]]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-1-13",
        "num": "1.13",
        "title": "String Imutável em Java: Pool, Métodos e .equals() vs. ==",
        "pdfRef": "Caelum Cap. 14 (14.8, pp. 190-192); Deitel Cap. 14 (pp. 506-515); Javanotes Cap. 2 (2.3.3, p. 49)",
        "summary": "Entenda a imutabilidade de String, o String Constant Pool, os métodos essenciais de texto e por que usar .equals() em vez de ==.",
        "conceptHtml": (
            "<p>Em Java, <code>String</code> é uma <strong>classe</strong> (tipo por referência), e toda instância de <code>String</code> é <strong>imutável</strong>: "
            "operações como <code>toUpperCase()</code>, <code>trim()</code> ou <code>replace()</code> jamais modificam a String original — elas criam e retornam uma <em>nova</em> String. "
            "Para economizar memória, a JVM mantém um <strong>String Constant Pool</strong> reutilizando literais idênticos; porém, <code>new String(...)</code> ou concatenações "
            "em tempo de execução criam novos objetos na Heap. Por isso, o operador <code>==</code> compara apenas <em>endereços de referência</em>, enquanto <code>.equals()</code> "
            "compara o <em>conteúdo caractere a caractere</em>.</p>"
            "<p><strong>Analogia:</strong> Uma <code>String</code> é um documento impresso e plastificado: para colocar todas as letras em maiúsculas você imprime uma folha nova. "
            "Perguntar <code>s1 == s2</code> verifica se os dois ponteiros seguram a <em>mesma folha física</em>; perguntar <code>s1.equals(s2)</code> verifica se o <em>texto escrito</em> é igual.</p>"
            "<p><strong>Ponte com ATP:</strong> Em C, string era um vetor mutável <code>char s[]</code> terminado em <code>'\\0'</code> e comparado com <code>strcmp(a, b) == 0</code> "
            "(já que <code>a == b</code> também comparava ponteiros!). Em Java não existe terminador <code>'\\0'</code> nem mutação direta; usa-se <code>s.length()</code>, <code>s.charAt(i)</code> e <code>s1.equals(s2)</code>.</p>"
        ),
        "language": "java",
        "code": """public class StringsJava {
    public static void main(String[] args) {
        String s1 = "IFAM";
        String s2 = "IFAM";             // Reaproveita o mesmo literal do Pool
        String s3 = new String("IFAM"); // Forca novo objeto fora do Pool

        System.out.println(s1 == s2);        // true (mesma referencia no Pool)
        System.out.println(s1 == s3);        // false (objetos distintos!)
        System.out.println(s1.equals(s3));   // true (conteudo identico!)

        String curso = "  ads java  ";
        curso.trim().toUpperCase();          // Resultado descartado: curso NAO muda!
        String limpo = curso.trim().toUpperCase();

        System.out.println("Original: [" + curso + "] | Limpo: [" + limpo + "]");
        System.out.println("Sub: " + limpo.substring(0, 3) + " | Tam: " + limpo.length());
    }
}""",
        "logicSteps": [
            "s1 e s2 recebem o mesmo literal \"IFAM\" e costumam compartilhar a mesma referência no String Pool, tornando s1 == s2 verdadeiro por acidente de otimização.",
            "new String(\"IFAM\") aloca um objeto separado na Heap, fazendo s1 == s3 retornar false, enquanto s1.equals(s3) retorna true.",
            "Chamar curso.trim().toUpperCase() sem atribuir o retorno descarta a nova String gerada, mantendo curso intacta com os espaços originais."
        ],
        "pitfall": (
            "Comparar strings lidas do usuário com <code>senha == \"1234\"</code> (quase sempre dá <code>false</code>!) "
            "ou chamar <code>s.equals(\"1234\")</code> quando <code>s</code> pode ser <code>null</code> (prefira <code>\"1234\".equals(s)</code> para evitar <code>NullPointerException</code>)."
        ),
        "memoryDiagram": {
            "caption": "String Constant Pool vs. objeto avulso na Heap: == compara referências, .equals() compara caracteres.",
            "cells": [
                {"idx": 0, "addr": "Stack", "val": "ref -> 0x8000", "tag": "s1 (aponta ao Pool)"},
                {"idx": 1, "addr": "Stack", "val": "ref -> 0x8000", "tag": "s2 (mesma ref do Pool)"},
                {"idx": 2, "addr": "Stack", "val": "ref -> 0x8500", "tag": "s3 (novo obj na Heap)"},
                {"idx": 3, "addr": "0x8000 (Pool)", "val": "\"IFAM\"", "tag": "Literal compartilhado"},
                {"idx": 4, "addr": "0x8500 (Heap)", "val": "\"IFAM\"", "tag": "Instância distinta via new"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-13",
                "tabLabel": "Pool e Imutabilidade",
                "badge": "1D • Strings Java",
                "title": "Comparação == vs. .equals() e retorno imutável",
                "desc": "Veja por que s1 == s3 é false e por que é preciso capturar o retorno de métodos de String.",
                "kind": "1d",
                "codeLines": [
                    "String s1 = \"IFAM\";",
                    "String s3 = new String(\"IFAM\");",
                    "boolean eqRef = (s1 == s3);",
                    "boolean eqTxt = s1.equals(s3);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"s1": "0x8000 (\"IFAM\")"},
                        "note": "Literal \"IFAM\" é internado no String Pool em 0x8000.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "s1", "val": "0x8000", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x8000", "label": "Pool", "val": "\"IFAM\"", "active": True, "ptrs": ["s1"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"s1": "0x8000", "s3": "0x8500 (\"IFAM\")"},
                        "note": "new String cria um objeto separado em 0x8500 na Heap.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "s1", "val": "0x8000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "s3", "val": "0x8500", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x8500", "label": "Heap", "val": "\"IFAM\"", "active": True, "ptrs": ["s3"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"eqRef": "false"},
                        "note": "0x8000 != 0x8500: o operador == compara apenas endereços e devolve false.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "eqRef", "val": "false", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"eqRef": "false", "eqTxt": "true"},
                        "note": ".equals() compara 'I','F','A','M' posição a posição e devolve true.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "eqRef", "val": "false", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "eqTxt", "val": "true", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-1-14",
        "num": "1.14",
        "title": "Métodos Estáticos, Sobrecarga e Call Stack",
        "pdfRef": "Deitel Cap. 6 (6.2-6.6 & 6.12, pp. 193-200, 211); Javanotes Cap. 4 (4.2-4.3, pp. 151-162)",
        "summary": "Modularize código com métodos static, compreenda a pilha de chamadas (Call Stack) e aplique sobrecarga de métodos (overloading) pelas assinaturas de parâmetros.",
        "conceptHtml": (
            "<p>Um <strong>método estático</strong> (<code>static</code>) pertence à classe, não a uma instância particular, podendo ser invocado diretamente a partir de <code>main</code> "
            "(como <code>Math.sqrt(16)</code>). Cada chamada de método empilha um novo <strong>stack frame</strong> na <em>Call Stack</em> contendo seus parâmetros (sempre passados por valor) "
            "e variáveis locais, que é desempilhado no <code>return</code>. Java também permite <strong>sobrecarga (overloading)</strong>: declarar vários métodos com o mesmo nome na mesma classe, "
            "desde que tenham listas de parâmetros diferentes (quantidade, tipos ou ordem).</p>"
            "<p><strong>Analogia:</strong> A Call Stack é uma pilha de pratos de tarefas: ao chamar um método auxiliar, você coloca um prato novo no topo com o rascunho daquela tarefa; "
            "ao concluir, retira o prato e devolve o resultado ao prato de baixo.</p>"
            "<p><strong>Ponte com ATP:</strong> Em C, você não podia ter duas funções chamadas <code>area</code> na mesma compilação — precisava inventar nomes como <code>area_quad</code> e <code>area_ret</code>. "
            "Em Java, a sobrecarga permite reutilizar o mesmo nome <code>area(...)</code> desde que os parâmetros difiram; apenas mudar o tipo de retorno NÃO diferencia sobrecargas!</p>"
        ),
        "language": "java",
        "code": """public class MetodosSobrecarga {
    // Sobrecarga 1: 1 parametro int (quadrado)
    public static int area(int lado) {
        return lado * lado;
    }

    // Sobrecarga 2: 2 parametros double (retangulo)
    public static double area(double base, double altura) {
        return base * altura;
    }

    public static void main(String[] args) {
        int a1 = area(5);           // Chama sobrecarga (int)
        double a2 = area(4.0, 2.5); // Chama sobrecarga (double, double)
        System.out.println("Quadrado=" + a1 + " | Retangulo=" + a2);
    }
}""",
        "logicSteps": [
            "O compilador resolve qual versão de area(...) chamar em tempo de compilação analisando o número e os tipos dos argumentos.",
            "Durante area(5), a Call Stack empilha um frame com lado=5; no return 25, o frame é destruído e o valor volta para a1 em main.",
            "Métodos com mesma lista de parâmetros que mudem apenas o tipo de retorno (ex.: int f(int x) e double f(int x)) causam erro de compilação."
        ],
        "pitfall": (
            "Tentar criar duas sobrecargas mudando apenas o tipo de retorno (o compilador rejeita com erro de método duplicado) "
            "ou esperar que trocar um parâmetro <code>int x</code> dentro do método altere a variável original passada por <code>main</code>."
        ),
        "memoryDiagram": {
            "caption": "Call Stack durante `int a1 = area(5);`: frame de area(int) empilhado acima de main.",
            "cells": [
                {"idx": 0, "addr": "Frame Base", "val": "args, a1=?", "tag": "main(String[] args)"},
                {"idx": 1, "addr": "Frame Topo", "val": "lado=5 -> ret 25", "tag": "area(int lado) (desempilhado no return)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-14",
                "tabLabel": "Call Stack",
                "badge": "1D • Pilha de Chamadas",
                "title": "Empilhamento e retorno em sobrecarga de métodos",
                "desc": "Acompanhe os frames na Call Stack entre main e area.",
                "kind": "1d",
                "codeLines": [
                    "int a1 = area(5);",
                    "return lado * lado; // em area(int)",
                    "double a2 = area(4.0, 2.5);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"frameAtual": "main -> area(5)", "lado": "5"},
                        "note": "main empilha frame de area(int) passando cópia do valor 5.",
                        "cells": [
                            {"idx": 0, "addr": "Stack[0]", "label": "main", "val": "a1=?", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack[1]", "label": "area(5)", "val": "lado=5", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"retorno": "25", "a1": "25"},
                        "note": "area calcula 5*5=25, desempilha seu frame e entrega 25 para a1.",
                        "cells": [
                            {"idx": 0, "addr": "Stack[0]", "label": "main", "val": "a1=25", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Stack[1]", "label": "(livre)", "val": "popped", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"frameAtual": "main -> area(4.0, 2.5)", "a1": "25", "a2": "10.0"},
                        "note": "Sobrecarga (double, double) empilha base=4.0, altura=2.5 e retorna 10.0.",
                        "cells": [
                            {"idx": 0, "addr": "Stack[0]", "label": "main", "val": "a1=25, a2=10.0", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-1-15",
        "num": "1.15",
        "title": "De struct + Funções em C (ATP) para Classes em Java",
        "pdfRef": "Caelum Cap. 4 (4.1-4.3, pp. 32-36); Deitel Cap. 3 (3.2, pp. 91-98)",
        "summary": "Faça a síntese direta entre struct + ponteiro + funções em C (ATP) e a modelagem de uma classe Java com atributos, métodos e coleta de lixo automática.",
        "conceptHtml": (
            "<p>Para fechar a transição do módulo introdutório, compare lado a lado o que você fazia em ATP e o que passa a fazer em POO: em C, você definia uma <code>struct Produto</code> "
            "com dados e escrevia funções externas recebendo <code>Produto *p</code> e usando <code>p-&gt;preco</code>. Em Java, a <code>class Produto</code> reúne esses dados (atributos) "
            "e essas funções (métodos) em um único molde; o operador <code>new</code> aloca o objeto na Heap (como <code>malloc</code> fazia) e o <strong>Garbage Collector</strong> "
            "libera automaticamente objetos sem referência (dispensando <code>free</code>).</p>"
            "<p><strong>Analogia:</strong> Em C, você entregava uma planta de caixa (<code>struct</code>) e um manual avulso de instruções para terceiros montarem e manipularem. "
            "Em Java, a <code>class</code> já fabrica aparelhos prontos que carregam seus próprios botões internos (métodos) funcionando via operador ponto <code>.</code>.</p>"
            "<p><strong>Ponte com ATP:</strong> O ponteiro implícito <code>this</code> dentro de um método Java cumpre o papel do parâmetro <code>Produto *p</code> explícito em C: "
            "quando você chama <code>p1.aplicarDesconto(10)</code>, o Java sabe automaticamente qual instância na Heap terá seu campo <code>preco</code> atualizado.</p>"
        ),
        "language": "java",
        "code": """public class Produto {
    String nome;
    double preco;
    int estoque;

    // Equivalente a: void aplicar_desconto(Produto *p, double pct) em C
    void aplicarDesconto(double percentual) {
        if (percentual > 0 && percentual <= 50) {
            this.preco = this.preco * (1.0 - percentual / 100.0);
        }
    }

    String resumo() {
        return nome + " | R$ " + preco + " | Qtd: " + estoque;
    }

    public static void main(String[] args) {
        Produto p1 = new Produto(); // Equivalente a malloc(sizeof(Produto))
        p1.nome = "Teclado";
        p1.preco = 200.0;
        p1.estoque = 5;

        p1.aplicarDesconto(15.0);
        System.out.println(p1.resumo());
    }
}""",
        "logicSteps": [
            "Atributos (nome, preco, estoque) substituem os campos de uma struct em C, mas ficam encapsulados junto dos métodos da classe.",
            "new Produto() aloca o objeto na Heap (zerando campos padrão) e devolve sua referência para p1 na Stack.",
            "Ao invocar p1.aplicarDesconto(15.0), a referência this dentro do método aponta automaticamente para p1 (0x9000), reduzindo preco de 200.0 para 170.0."
        ],
        "pitfall": (
            "Declarar a variável <code>Produto p1;</code> e tentar fazer <code>p1.preco = 200.0;</code> antes de chamar <code>new Produto()</code> — "
            "diferente de declarar <code>Produto p1;</code> na Stack em C, em Java <code>p1</code> nasce sem objeto na Heap (ou não inicializada) e exige <code>new</code>."
        ),
        "memoryDiagram": {
            "caption": "Transição ATP -> POO: p1 na Stack referencia o objeto Produto na Heap que responde a aplicarDesconto().",
            "cells": [
                {"idx": 0, "addr": "Stack (main)", "val": "ref -> 0x9000", "tag": "Produto p1"},
                {"idx": 1, "addr": "0x9000 (Heap)", "val": "\"Teclado\"", "tag": "p1.nome"},
                {"idx": 2, "addr": "0x9008 (Heap)", "val": "170.0", "tag": "p1.preco (após -15%)"},
                {"idx": 3, "addr": "0x9010 (Heap)", "val": "5", "tag": "p1.estoque"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-1-15",
                "tabLabel": "struct -> class",
                "badge": "1D • Objeto na Heap",
                "title": "Instanciação com `new` e mutação via método",
                "desc": "Veja como `p1` atua como receptor implícito (`this`) do método.",
                "kind": "1d",
                "codeLines": [
                    "Produto p1 = new Produto();",
                    "p1.nome = \"Teclado\"; p1.preco = 200.0;",
                    "p1.aplicarDesconto(15.0);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p1": "0x9000", "p1.nome": "null", "p1.preco": "0.0"},
                        "note": "new Produto() aloca a instância na Heap com valores padrão (null e 0.0).",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "p1", "val": "0x9000", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x9000", "label": "nome", "val": "null", "active": False, "ptrs": ["p1"]},
                            {"idx": 2, "addr": "0x9008", "label": "preco", "val": "0.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p1.nome": "\"Teclado\"", "p1.preco": "200.0"},
                        "note": "Preenche os atributos do objeto em 0x9000 usando o operador ponto.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "p1", "val": "0x9000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x9000", "label": "nome", "val": "\"Teclado\"", "active": True, "ptrs": ["p1"]},
                            {"idx": 2, "addr": "0x9008", "label": "preco", "val": "200.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"this": "0x9000", "p1.preco": "170.0"},
                        "note": "aplicarDesconto recebe this=0x9000 e atualiza preco para 200 * 0.85 = 170.0.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "p1", "val": "0x9000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x9000", "label": "nome", "val": "\"Teclado\"", "active": False, "ptrs": ["p1"]},
                            {"idx": 2, "addr": "0x9008", "label": "preco", "val": "170.0", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQ_POO1 = [
    {
        "id": "poo-par-q1",
        "category": "poo-paradigma",
        "subtopic": "1.1 Paradigmas (Procedural vs. OO)",
        "level": "Básico",
        "title": "Diferença central entre Procedural e Orientação a Objetos",
        "stem": "Ao migrar de um projeto estruturado em C (ATP) para Programação Orientada a Objetos em Java, qual mudança estrutural caracteriza o paradigma OO?",
        "code": "",
        "options": [
            "Eliminar completamente o uso de estruturas de decisão e laços de repetição.",
            "Substituir todas as variáveis locais da Stack por variáveis globais estáticas.",
            "Agrupar dados (atributos) e operações que os manipulam (métodos) dentro de objetos coesos.",
            "Compilar o código diretamente para Assembly sem passar por compilação.",
            "Impedir que métodos recebam argumentos ou retornem valores."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: na POO, estado (atributos) e comportamento (métodos) coabitam nos objetos, que interagem via mensagens.",
        "steps": [
            "No paradigma procedural, funções ficam separadas das structs que manipulam.",
            "Na POO, a classe reúne dados e comportamentos responsáveis por manter os invariantes daquela entidade."
        ],
        "optionExplanations": [
            "Incorreta: if/else, while e for continuam essenciais dentro dos métodos OO.",
            "Incorreta: POO busca justamente evitar estado global compartilhado sem controle.",
            "Correta: unir estado e comportamento é a essência dos objetos na POO.",
            "Incorreta: Java compila para bytecode executado pela JVM, e paradigma não define modelo de compilação.",
            "Incorreta: métodos OO recebem parâmetros e retornam valores normalmente."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q2",
        "category": "poo-paradigma",
        "subtopic": "1.1 Paradigmas (Procedural vs. OO)",
        "level": "Intermediário",
        "title": "Troca de mensagens vs. manipulação direta de struct",
        "stem": "Em uma classe `Conta` em Java, por que é preferível chamar `conta.sacar(100)` do que alterar `conta.saldo = conta.saldo - 100` diretamente fora da classe?",
        "code": "",
        "options": [
            "Porque o método sacar() concentra a validação da regra de negócio (ex.: impedir saldo negativo) no próprio objeto.",
            "Porque Java não permite usar o operador '-' fora do método main.",
            "Porque atributos numéricos não podem ser lidos fora da classe onde foram declarados.",
            "Porque alterar um atributo diretamente apaga o objeto da Heap.",
            "Porque métodos void são compilados como constantes final."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: enviar uma mensagem via método permite que o objeto valide e proteja sua própria integridade.",
        "steps": [
            "Alterações diretas em saldo permitem valores inválidos como saldo negativo ou saque negativo.",
            "O método sacar() encapsula a regra de validação em um único ponto."
        ],
        "optionExplanations": [
            "Correta: o objeto controla seu estado validando invariantes dentro dos métodos.",
            "Incorreta: operadores aritméticos funcionam em qualquer método ou expressão válida.",
            "Incorreta: atributos não privados podem ser lidos, embora o encapsulamento recomende restringi-los.",
            "Incorreta: atribuição simples altera o campo sem destruir o objeto.",
            "Incorreta: métodos void apenas não retornam valor."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q3",
        "category": "poo-paradigma",
        "subtopic": "1.2 Plataforma Java: JDK, JRE, JVM e Bytecode",
        "level": "Básico",
        "title": "Papel do javac, do bytecode e da JVM",
        "stem": "Sobre o ciclo de compilação e execução da plataforma Java (Caelum Cap. 2; Javanotes Cap. 1), assinale a alternativa CORRETA:",
        "code": "",
        "options": [
            "O comando javac executa diretamente o código-fonte .java sem gerar arquivos intermediários.",
            "O bytecode (.class) só roda no sistema operacional em que foi compilado.",
            "A JRE contém o compilador javac e o gerador de documentação javadoc, mas não possui JVM.",
            "A JVM é exatamente a mesma em todos os sistemas operacionais, sem variação por plataforma.",
            "O compilador javac (do JDK) gera bytecode portátil (.class), que é executado pela JVM específica do sistema hospedeiro."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: o bytecode (.class) é independente de plataforma, enquanto a JVM é implementada para cada SO/arquitetura.",
        "steps": [
            "javac faz parte do JDK e traduz .java em bytecode (.class).",
            "A JVM (contida no JRE) interpreta e compila via JIT o bytecode para instruções nativas do SO local."
        ],
        "optionExplanations": [
            "Incorreta: javac é o compilador e gera os arquivos .class.",
            "Incorreta: o bytecode .class é justamente portátil entre sistemas operacionais (WORA).",
            "Incorreta: javac e javadoc pertencem ao JDK; o JRE traz a JVM e bibliotecas de execução.",
            "Incorreta: cada sistema operacional (Windows, Linux, macOS) precisa da sua própria implementação de JVM.",
            "Correta: bytecode é portátil e a JVM específica do SO executa (com interpretador e JIT)."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q4",
        "category": "poo-paradigma",
        "subtopic": "1.2 Plataforma Java: JDK, JRE, JVM e Bytecode",
        "level": "Intermediário",
        "title": "Função do compilador JIT na JVM",
        "stem": "Qual é a responsabilidade do compilador JIT (Just-In-Time) presente dentro da JVM moderna?",
        "code": "",
        "options": [
            "Converter arquivos .class de volta para código-fonte .java legível.",
            "Traduzir trechos de bytecode frequentemente executados para código de máquina nativo durante a execução, acelerando o desempenho.",
            "Substituir o javac na etapa de desenvolvimento antes mesmo do programa iniciar.",
            "Impedir que o programador declare variáveis primitivas fora de main.",
            "Compactar arquivos .java em pacotes .zip sem compilá-los."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: o JIT compila hotspots de bytecode para código nativo em runtime, unindo portabilidade e alta performance.",
        "steps": [
            "Inicialmente a JVM pode interpretar instruções do bytecode.",
            "Ao detectar laços ou métodos muito executados, o JIT os compila para instruções nativas da CPU."
        ],
        "optionExplanations": [
            "Incorreta: isso seria um decompilador, não o JIT.",
            "Correta: o JIT otimiza e traduz bytecode quente para instruções nativas em tempo de execução.",
            "Incorreta: javac gera o .class antes da execução; o JIT atua na JVM durante a execução.",
            "Incorreta: não tem relação com regras sintáticas de declaração de variáveis.",
            "Incorreta: empacotamento é feito pela ferramenta jar."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q5",
        "category": "poo-paradigma",
        "subtopic": "1.3 Anatomia de um Programa Java",
        "level": "Básico",
        "title": "Assinatura obrigatória de main e execução CLI",
        "stem": "Um estudante escreveu `public class Calculadora { ... }` e salvou em `Calculadora.java`. Após compilar sem erros, qual comando executa o programa passando o argumento `10`, e qual assinatura `main` deve ter?",
        "code": "",
        "options": [
            "Executar `java Calculadora.class 10` com assinatura `int main(void)`.",
            "Executar `javac Calculadora 10` com assinatura `public void main()`.",
            "Executar `java Calculadora.java 10` esperando que `args.length` seja 2.",
            "Executar `java Calculadora 10` com assinatura `public static void main(String[] args)`.",
            "Executar `run Calculadora 10` com assinatura `private static int main(String args)`."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: executa-se `java NomeDaClasse arg` (sem `.class`) e o ponto de entrada exige `public static void main(String[] args)`.",
        "steps": [
            "O comando java recebe o nome qualificado da classe, nunca a extensão .class.",
            "A JVM exige os modificadores public, static, retorno void e parâmetro String[] para iniciar a execução."
        ],
        "optionExplanations": [
            "Incorreta: passar .class faz a JVM buscar uma classe chamada class dentro do pacote Calculadora.",
            "Incorreta: javac apenas compila arquivos .java; não executa o programa.",
            "Incorreta: passando apenas 10, args.length vale 1 (args[0] == \"10\").",
            "Correta: comando e assinatura seguem exatamente a especificação da JVM.",
            "Incorreta: não existe comando run padrão no JDK e main não pode ser private nem retornar int."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q6",
        "category": "poo-paradigma",
        "subtopic": "1.3 Anatomia de um Programa Java",
        "level": "Intermediário",
        "title": "Case-sensitivity e nome de arquivo público",
        "stem": "O que ocorre ao tentar compilar um arquivo chamado `teste.java` cujo conteúdo declara `public class Teste { public static void main(String[] args) {} }`?",
        "code": "// Arquivo salvo como: teste.java\npublic class Teste {\n    public static void main(String[] args) {}\n}",
        "options": [
            "Compila normalmente gerando Teste.class sem qualquer erro.",
            "Erro de compilação, pois uma classe public deve estar em um arquivo de nome exatamente igual (Teste.java).",
            "Compila gerando teste.exe específico para Windows.",
            "Executa normalmente, mas imprime um aviso de depreciação.",
            "A JVM renomeia automaticamente o arquivo para Teste.java durante a execução."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Java é case-sensitive e exige que a classe public Teste esteja em Teste.java.",
        "steps": [
            "O compilador verifica o nome da classe declarada como public.",
            "Como 'teste.java' difere de 'Teste.java' na inicial maiúscula, javac aborta com erro."
        ],
        "optionExplanations": [
            "Incorreta: apenas classes não-públicas podem estar em arquivo com outro nome.",
            "Correta: classe public X exige obrigatoriamente arquivo X.java com grafia exata.",
            "Incorreta: javac gera bytecode .class, nunca .exe.",
            "Incorreta: é erro fatal de compilação, não mero warning.",
            "Incorreta: o compilador não renomeia arquivos do usuário."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q7",
        "category": "poo-paradigma",
        "subtopic": "1.4 Tipos Primitivos e Literais",
        "level": "Básico",
        "title": "Erros de literais em long, float e boolean",
        "stem": "Qual linha abaixo COMPILA sem erro em Java?",
        "code": "",
        "options": [
            "float preco = 19.90;",
            "long populacao = 3000000000;",
            "boolean ativo = 1;",
            "char letra = \"A\";",
            "double taxa = 2.5f;"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: 2.5f é um float, que sofre conversão implícita (widening) válida para double.",
        "steps": [
            "19.90 sem sufixo é double e não cabe em float sem 'f'.",
            "3000000000 excede o limite de int (~2.14e9) e exige sufixo 'L'.",
            "boolean não aceita 1, char usa aspas simples 'A', mas float cabe perfeitamente em double."
        ],
        "optionExplanations": [
            "Incorreta: 19.90 é double; atribuir a float exige 19.90f.",
            "Incorreta: 3 bilhões estoura 32 bits de int; exige sufixo L (3000000000L).",
            "Incorreta: em Java, boolean aceita apenas true ou false (nunca 0/1).",
            "Incorreta: aspas duplas definem String, não char.",
            "Correta: float (32 bits) converte implicitamente para double (64 bits)."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q8",
        "category": "poo-paradigma",
        "subtopic": "1.4 Tipos Primitivos e Literais",
        "level": "Intermediário",
        "title": "Tamanhos dos 8 tipos primitivos",
        "stem": "Sobre os tipos primitivos da linguagem Java, qual afirmação é VERDADEIRA?",
        "code": "",
        "options": [
            "O tipo int pode ocupar 16 bits em sistemas embarcados e 64 bits em servidores, como em C.",
            "String faz parte da lista dos 8 tipos primitivos básicos de Java.",
            "Os 8 tipos primitivos têm larguras fixas em bits definidas pela especificação (byte=8, short=16, int=32, long=64, float=32, double=64, char=16, boolean).",
            "O tipo char em Java ocupa 8 bits e representa apenas ASCII com sinal (-128 a 127).",
            "Java possui o operador sizeof(int) para consultar tamanhos em tempo de compilação."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: para garantir portabilidade WORA, a largura de todos os primitivos é fixa na especificação Java.",
        "steps": [
            "Diferente de C, Java fixa 32 bits para int e 64 bits para long em qualquer JVM.",
            "char é 16 bits UTF-16 sem sinal (0 a 65535) e String é uma classe, não primitivo."
        ],
        "optionExplanations": [
            "Incorreta: em Java int tem sempre 32 bits em qualquer arquitetura.",
            "Incorreta: String é uma classe (tipo por referência) em java.lang.",
            "Correta: descreve exatamente os 8 primitivos e suas larguras fixas.",
            "Incorreta: char em Java é UTF-16 de 16 bits sem sinal.",
            "Incorreta: Java não possui operador sizeof."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q9",
        "category": "poo-paradigma",
        "subtopic": "1.5 Primitivos vs. Referência",
        "level": "Intermediário",
        "title": "Aliasing de referências vs. cópia primitiva",
        "stem": "Qual será a saída exata impressa pelo trecho Java abaixo?",
        "code": "int x = 5;\nint y = x;\ny = 12;\nint[] a = {5, 10};\nint[] b = a;\nb[0] = 12;\nSystem.out.println(x + \" \" + a[0]);",
        "options": [
            "5 12",
            "12 12",
            "5 5",
            "12 5",
            "Erro de compilação por falta de ponteiro *"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: primitivos copiam o valor (x permanece 5), enquanto arrays copiam a referência (b[0]=12 altera a[0]).",
        "steps": [
            "y = x copia o valor 5; alterar y para 12 não muda x.",
            "b = a copia a referência do array na Heap; alterar b[0] modifica a[0] para 12."
        ],
        "optionExplanations": [
            "Correta: x segue 5 e a[0] passa a ser 12.",
            "Incorreta: x é primitivo e não sofre aliasing com y.",
            "Incorreta: a e b apontam para o mesmo array na Heap.",
            "Incorreta: inverso do comportamento real de primitivo e referência.",
            "Incorreta: Java usa referências implícitas sem operador *."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q10",
        "category": "poo-paradigma",
        "subtopic": "1.5 Primitivos vs. Referência",
        "level": "Básico",
        "title": "Significado de null em Java",
        "stem": "Em Java, o literal `null` pode ser atribuído a qual categoria de variáveis?",
        "code": "",
        "options": [
            "A qualquer variável primitiva numérica como int ou double para indicar zero.",
            "Apenas ao tipo boolean quando não inicializado.",
            "Exclusivamente a variáveis declaradas fora da classe.",
            "A qualquer variável de tipo por referência (classes, interfaces ou arrays), indicando ausência de objeto apontado.",
            "A nenhum tipo, pois Java proibiu referências nulas desde a versão 1.0."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: null representa uma referência que não aponta para nenhum objeto na Heap (jamais pode ser atribuído a primitivos).",
        "steps": [
            "Primitivos guardam valores diretos (0, 0.0, false), nunca null.",
            "Qualquer variável de classe, String ou array pode receber null."
        ],
        "optionExplanations": [
            "Incorreta: int x = null; não compila.",
            "Incorreta: boolean só aceita true ou false.",
            "Incorreta: variáveis locais e atributos por referência aceitam null.",
            "Correta: null é o valor de referência nula válido para qualquer tipo por referência.",
            "Incorreta: null existe em Java (e exige cuidado contra NullPointerException)."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q11",
        "category": "poo-paradigma",
        "subtopic": "1.6 Casting, Promoção e Operadores",
        "level": "Intermediário",
        "title": "Divisão inteira, promoção e cast explícito",
        "stem": "Considere `int a = 9, b = 4;`. Qual é o resultado impresso por `System.out.println((a / b) + \" \" + ((double) a / b) + \" \" + (int) 7.99);`?",
        "code": "int a = 9, b = 4;\nSystem.out.println((a / b) + \" \" + ((double) a / b) + \" \" + (int) 7.99);",
        "options": [
            "2 2.25 7",
            "2.25 2.25 8",
            "2 2.0 7",
            "2 2.25 8",
            "2.0 2.25 7"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: 9/4 vale 2 (divisão inteira), (double)9/4 vale 2.25 e (int)7.99 trunca para 7.",
        "steps": [
            "a / b entre dois ints resulta no quociente inteiro 2.",
            "(double) a / b promove b para double e calcula 9.0 / 4.0 = 2.25.",
            "Cast (int) trunca a parte decimal de 7.99 sem arredondar, gerando 7."
        ],
        "optionExplanations": [
            "Correta: 2, 2.25 e 7 exatamente na ordem.",
            "Incorreta: a / b é divisão inteira (2) e (int) 7.99 trunca para 7, não arredonda para 8.",
            "Incorreta: (double) a é aplicado antes da divisão, portanto dá 2.25.",
            "Incorreta: cast (int) nunca arredonda para cima; sempre trunca em direção a zero.",
            "Incorreta: a / b tem tipo int e imprime 2, não 2.0."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q12",
        "category": "poo-paradigma",
        "subtopic": "1.6 Casting, Promoção e Operadores",
        "level": "Avançado",
        "title": "Promoção binária de byte e short",
        "stem": "Observe o código abaixo. Por que a linha `byte c = a + b;` gera erro de compilação em Java?",
        "code": "byte a = 10;\nbyte b = 20;\nbyte c = a + b; // Erro de compilacao!",
        "options": [
            "Porque o tipo byte não suporta o operador de soma '+'.",
            "Porque 10 + 20 ultrapassa o limite máximo de um byte (que é 25).",
            "Porque Java só permite somar variáveis dentro de um laço for.",
            "Porque operadores aritméticos promovem automaticamente byte, short e char para int, exigindo cast `(byte) (a + b)`.",
            "Porque variáveis byte devem ser declaradas como static."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: na promoção numérica binária do Java, byte + byte resulta em int, exigindo cast explícito para voltar a byte.",
        "steps": [
            "A especificação Java promove operandos menores que int (byte, short, char) para int antes de operar.",
            "Logo, a + b tem tipo int, e atribuir int para byte sem cast é narrowing proibido."
        ],
        "optionExplanations": [
            "Incorreta: é possível somar bytes, mas o resultado da expressão é promovido a int.",
            "Incorreta: byte vai de -128 a 127; 30 cabe perfeitamente em byte.",
            "Incorreta: somas ocorrem em qualquer expressão válida.",
            "Correta: promoção automática para int impede atribuição direta para byte sem cast.",
            "Incorreta: static não altera regras de promoção numérica."
        ],
        "solutionCode": "byte c = (byte) (a + b);"
    },
    {
        "id": "poo-par-q13",
        "category": "poo-paradigma",
        "subtopic": "1.7 Saída Formatada",
        "level": "Básico",
        "title": "Precedência do operador + com String",
        "stem": "Qual será a saída exata no console ao executar as duas linhas abaixo?",
        "code": "int a = 4, b = 5;\nSystem.out.println(\"Total=\" + a + b);\nSystem.out.println(a + b + \"=Total\");",
        "options": [
            "Total=9 e 9=Total",
            "Total=45 e 9=Total",
            "Total=45 e 45=Total",
            "Total=9 e 45=Total",
            "Erro de compilação por misturar String e int com +"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: a associatividade à esquerda faz `\"Total=\" + 4 + 5` concatenar tudo (`Total=45`), enquanto `4 + 5 + \"=Total\"` soma primeiro (`9=Total`).",
        "steps": [
            "Na 1ª linha, \"Total=\" + 4 vira \"Total=4\", que concatenado com 5 gera \"Total=45\".",
            "Na 2ª linha, 4 + 5 são dois ints: soma primeiro dando 9, depois 9 + \"=Total\" gera \"9=Total\"."
        ],
        "optionExplanations": [
            "Incorreta: na 1ª linha não há parênteses ao redor de a + b.",
            "Correta: associatividade esquerda-direita explica exatamente os dois resultados.",
            "Incorreta: na 2ª linha a + b ocorre antes da String.",
            "Incorreta: resultados trocados.",
            "Incorreta: Java sobrecarrega + para concatenar Strings com outros tipos."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q14",
        "category": "poo-paradigma",
        "subtopic": "1.7 Saída Formatada",
        "level": "Intermediário",
        "title": "Especificadores de System.out.printf",
        "stem": "Em `System.out.printf(\"%-8s %03d %.2f%n\", \"ADS\", 7, 9.5);`, qual é o papel dos marcadores `%-8s`, `%03d` e `%n`?",
        "code": "",
        "options": [
            "Imprime \"ADS\" em 8 linhas, 7 dividido por 3 e pula uma palavra.",
            "Exige importação de stdio.h para reconhecer %s e %d.",
            "Arredonda o inteiro 7 para float e converte %n em caractere literal 'n'.",
            "Centraliza \"ADS\" e imprime 9.5 com 8 casas decimais.",
            "Alinha \"ADS\" à esquerda em 8 caracteres, formata 7 com zeros à esquerda em 3 dígitos (007) e emite quebra de linha portátil do sistema."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: %-8s alinha à esquerda em largura 8, %03d preenche com zeros até 3 dígitos e %n é o separador de linha portátil.",
        "steps": [
            "O sinal '-' em %-8s indica alinhamento à esquerda.",
            "'03' em %03d preenche espaços à esquerda com zeros; %n usa line.separator do SO."
        ],
        "optionExplanations": [
            "Incorreta: 8 é largura em caracteres, não linhas; 03 é largura com zero padding.",
            "Incorreta: stdio.h é de C; printf pertence a java.io.PrintStream já disponível via System.out.",
            "Incorreta: %n é formatador de quebra de linha portátil, não letra 'n'.",
            "Incorreta: %.2f fixa 2 casas decimais e '-' alinha à esquerda.",
            "Correta: cada especificador está descrito com precisão."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q15",
        "category": "poo-paradigma",
        "subtopic": "1.8 Scanner e Armadilha do Buffer",
        "level": "Intermediário",
        "title": "Armadilha de nextInt() seguido de nextLine()",
        "stem": "Um usuário digita `18`, pressiona Enter, e depois digita `Maria Clara`. No código abaixo, o que será armazenado em `nome` e por quê?",
        "code": "Scanner sc = new Scanner(System.in);\nint idade = sc.nextInt();\nString nome = sc.nextLine();",
        "options": [
            "nome receberá \"Maria Clara\" normalmente.",
            "O programa lançará InputMismatchException na linha 2.",
            "nome receberá uma string vazia \"\", pois nextInt() deixou o '\\n' do Enter no buffer e nextLine() o consumiu imediatamente.",
            "nome receberá \"18\", porque nextLine() relê o último número.",
            "nome receberá null até que sc.close() seja chamado."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: nextInt() lê apenas os dígitos '18' e deixa o '\\n' no buffer, fazendo o nextLine() seguinte ler uma linha vazia.",
        "steps": [
            "nextInt() consome apenas o token numérico '18' e para antes do '\\n'.",
            "nextLine() lê tudo até o próximo '\\n' — que já está ali imediatamente — retornando \"\"."
        ],
        "optionExplanations": [
            "Incorreta: sem um sc.nextLine() de limpeza, \"Maria Clara\" fica esperando no buffer.",
            "Incorreta: 18 é um inteiro válido para nextInt().",
            "Correta: explica exatamente o comportamento residual do '\\n' no buffer de System.in.",
            "Incorreta: os dígitos '18' já foram removidos do fluxo por nextInt().",
            "Incorreta: nextLine() retorna String vazia \"\", não null."
        ],
        "solutionCode": "int idade = sc.nextInt();\nsc.nextLine(); // limpa o \\n\nString nome = sc.nextLine();"
    },
    {
        "id": "poo-par-q16",
        "category": "poo-paradigma",
        "subtopic": "1.8 Scanner e Armadilha do Buffer",
        "level": "Básico",
        "title": "Diferença entre next() e nextLine() no Scanner",
        "stem": "Se o usuário digitar `Instituto Federal do Amazonas` e pressionar Enter, qual é a diferença entre ler com `sc.next()` e `sc.nextLine()`?",
        "code": "",
        "options": [
            "sc.next() lê a linha inteira com espaços e sc.nextLine() lê só a primeira letra.",
            "Ambos leem exatamente a frase inteira incluindo espaços.",
            "sc.next() só lê números inteiros e sc.nextLine() só lê doubles.",
            "sc.next() lê apenas o primeiro token até o espaço (\"Instituto\"), enquanto sc.nextLine() lê a linha inteira até a quebra de linha.",
            "sc.nextLine() exige fechar o Scanner após cada palavra lida."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: next() usa espaço/quebra de linha como delimitador (lê uma palavra); nextLine() consome toda a linha até '\\n'.",
        "steps": [
            "next() para no primeiro whitespace (espaço, tab ou newline).",
            "nextLine() lê todos os caracteres, inclusive espaços, até encontrar '\\n'."
        ],
        "optionExplanations": [
            "Incorreta: é exatamente o oposto.",
            "Incorreta: next() interrompe no primeiro espaço em branco.",
            "Incorreta: ambos retornam String.",
            "Correta: distingue corretamente leitura por token vs. leitura por linha.",
            "Incorreta: sc.close() é chamado apenas uma vez ao encerrar o uso."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q17",
        "category": "poo-paradigma",
        "subtopic": "1.9 Controle de Fluxo e Escopo",
        "level": "Intermediário",
        "title": "Condição booleana obrigatória e escopo de bloco",
        "stem": "Analise os dois trechos em Java. Qual deles compila sem erros?",
        "code": "// Trecho 1:\nint x = 1;\nif (x) { System.out.println(\"Sim\"); }\n\n// Trecho 2:\nint y = 1;\nif (y == 1) {\n    int z = 10;\n    System.out.println(z);\n}",
        "options": [
            "Apenas o Trecho 1 compila, pois 1 equivale a true.",
            "Apenas o Trecho 2 compila, pois if exige boolean e z é usada apenas dentro de seu bloco.",
            "Ambos os trechos compilam perfeitamente como em C.",
            "Nenhum compila, pois z não pode ser declarada dentro de um if.",
            "Apenas o Trecho 1 compila porque y == 1 precisa de parênteses duplos."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Java proíbe int como condição de if (Trecho 1 falha) e permite variáveis locais restritas ao bloco (Trecho 2).",
        "steps": [
            "No Trecho 1, x é int, causando erro 'incompatible types: int cannot be converted to boolean'.",
            "No Trecho 2, y == 1 produz boolean e z é acessada exclusivamente dentro do escopo onde nasceu."
        ],
        "optionExplanations": [
            "Incorreta: Java não converte int para boolean em condições.",
            "Correta: Trecho 2 respeita tipagem booleana e escopo de bloco.",
            "Incorreta: somente C aceita if(x) com inteiro.",
            "Incorreta: blocos if podem declarar variáveis locais normalmente.",
            "Incorreta: parênteses simples bastam em if (y == 1)."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q18",
        "category": "poo-paradigma",
        "subtopic": "1.9 Controle de Fluxo e Escopo",
        "level": "Básico",
        "title": "Fall-through no comando switch sem break",
        "stem": "O que será impresso pelo comando `switch` abaixo quando `op = 2`?",
        "code": "int op = 2;\nswitch (op) {\n    case 1: System.out.print(\"A\");\n    case 2: System.out.print(\"B\");\n    case 3: System.out.print(\"C\"); break;\n    default: System.out.print(\"D\");\n}",
        "options": [
            "BC",
            "B",
            "ABCD",
            "BCD",
            "Erro de compilação por falta de break nos cases 1 e 2"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: sem break no case 2, ocorre fall-through para o case 3 (imprimindo 'B' e 'C') até encontrar o break do case 3.",
        "steps": [
            "op == 2 salta diretamente para case 2 e imprime 'B'.",
            "Sem break em case 2, o fluxo cai no case 3, imprime 'C' e para no break."
        ],
        "optionExplanations": [
            "Correta: imprime 'B' e continua executando case 3 imprimindo 'C'.",
            "Incorreta: só imprimiria 'B' se houvesse break; ao final do case 2.",
            "Incorreta: o fluxo entra apenas a partir do case 2 (não passa no case 1) e para antes do default.",
            "Incorreta: o break do case 3 impede chegar ao default.",
            "Incorreta: a ausência de break é permitida pela sintaxe Java (é o fall-through clássico)."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q19",
        "category": "poo-paradigma",
        "subtopic": "1.10 Laços de Repetição",
        "level": "Intermediário",
        "title": "Efeito de continue em laço for",
        "stem": "Qual é o valor final impresso para `soma` ao executar o código abaixo?",
        "code": "int soma = 0;\nfor (int i = 1; i <= 5; i++) {\n    if (i == 3) {\n        continue;\n    }\n    soma += i;\n}\nSystem.out.println(soma);",
        "options": [
            "3",
            "15",
            "12",
            "10",
            "Loop infinito"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: soma 1 + 2 + 4 + 5 = 12, pulando apenas i == 3 sem interromper o incremento i++.",
        "steps": [
            "Para i=1 e i=2: soma = 1 + 2 = 3.",
            "Para i=3: continue salta soma += i e executa i++ (i vai para 4).",
            "Para i=4 e i=5: soma = 3 + 4 + 5 = 12."
        ],
        "optionExplanations": [
            "Incorreta: 3 seria o resultado se tivesse usado break em vez de continue.",
            "Incorreta: 15 incluiria o 3 (1+2+3+4+5).",
            "Correta: 1 + 2 + 4 + 5 = 12.",
            "Incorreta: 10 somaria apenas até 4.",
            "Incorreta: no for, a cláusula de passo i++ é executada normalmente após continue."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q20",
        "category": "poo-paradigma",
        "subtopic": "1.10 Laços de Repetição",
        "level": "Básico",
        "title": "Garantia mínima de execução em while vs. do..while",
        "stem": "Se a condição booleana inicial já for `false` antes de entrar no laço, quantas vezes o corpo de `while (cond)` e o corpo de `do { ... } while (cond);` executam, respectivamente?",
        "code": "",
        "options": [
            "1 vez e 0 vezes",
            "1 vez e 1 vez",
            "0 vezes e 0 vezes",
            "Infinitas vezes e 1 vez",
            "0 vezes e 1 vez"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: while testa antes (0 execuções se false); do..while testa depois do bloco (garante ao menos 1 execução).",
        "steps": [
            "while avalia cond antes da 1ª entrada -> 0 vezes.",
            "do..while executa o bloco uma vez e só então avalia cond -> 1 vez."
        ],
        "optionExplanations": [
            "Incorreta: ordem invertida.",
            "Incorreta: while não entra se cond for false na entrada.",
            "Incorreta: do..while sempre executa ao menos uma vez.",
            "Incorreta: condição falsa não gera loop infinito.",
            "Correta: 0 vezes no while e 1 vez no do..while."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q21",
        "category": "poo-paradigma",
        "subtopic": "1.11 Arrays Unidimensionais",
        "level": "Básico",
        "title": "Inicialização padrão e acesso fora dos limites",
        "stem": "Após executar `int[] v = new int[4];`, qual é o valor de `v[2]` e o que acontece ao tentar ler `v[4]`?",
        "code": "int[] v = new int[4];\nSystem.out.println(v[2]);\nSystem.out.println(v[4]);",
        "options": [
            "v[2] contém lixo de memória e v[4] imprime 0.",
            "v[2] vale 0 e v[4] retorna null.",
            "v[2] vale -1 e v[4] encerra o compilador com erro de sintaxe.",
            "v[2] vale 0 e v[4] lê silenciosamente a próxima variável da Stack como em C.",
            "v[2] vale 0 (zero-inicializado na Heap) e v[4] lança ArrayIndexOutOfBoundsException em tempo de execução."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: arrays numéricos nascem zerados na Heap e a JVM verifica limites (0..length-1), lançando exceção no índice 4.",
        "steps": [
            "new int[4] inicializa os 4 elementos [0..3] com 0.",
            "O índice 4 está fora de [0..3], disparando ArrayIndexOutOfBoundsException em runtime."
        ],
        "optionExplanations": [
            "Incorreta: Java não deixa lixo de memória em arrays recém-alocados.",
            "Incorreta: v[4] é int, não referência, e nunca acessa além de length-1.",
            "Incorreta: erro de índice acontece em tempo de execução (exceção), não na compilação.",
            "Incorreta: comportamento inseguro de C não ocorre em Java.",
            "Correta: inicialização padrão para 0 e bounds check em runtime."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q22",
        "category": "poo-paradigma",
        "subtopic": "1.11 Arrays Unidimensionais",
        "level": "Intermediário",
        "title": "Atributo .length vs. método .length()",
        "stem": "Qual expressão retorna corretamente o número de elementos de um array `int[] dados` e o número de caracteres de uma `String texto`, respectivamente?",
        "code": "",
        "options": [
            "dados.length() e texto.length()",
            "dados.length e texto.length",
            "dados.length e texto.length()",
            "sizeof(dados) e strlen(texto)",
            "dados.size() e texto.size()"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: em arrays, length é um campo público final (`dados.length`); em String, é um método (`texto.length()`).",
        "steps": [
            "Arrays têm o atributo imutável .length (sem parênteses).",
            "A classe String expõe o método .length() (com parênteses)."
        ],
        "optionExplanations": [
            "Incorreta: dados.length() não compila porque arrays não possuem método length().",
            "Incorreta: texto.length não compila porque o campo interno de String é encapsulado.",
            "Correta: dados.length (atributo) e texto.length() (método).",
            "Incorreta: sizeof e strlen são de C, não de Java.",
            "Incorreta: size() pertence a coleções como ArrayList, não a arrays nem Strings."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q23",
        "category": "poo-paradigma",
        "subtopic": "1.12 for-each e Matrizes 2D",
        "level": "Intermediário",
        "title": "Limitação de mutação no laço for-each",
        "stem": "Qual será a saída impressa pelo programa abaixo?",
        "code": "int[] v = {2, 4, 6};\nfor (int x : v) {\n    x = x * 10;\n}\nSystem.out.println(v[0] + \" \" + v[1] + \" \" + v[2]);",
        "options": [
            "20 40 60",
            "20 4 6",
            "0 0 0",
            "2 4 6",
            "Erro de compilação porque x é final no for-each"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: no for-each, x é uma variável local que recebe cópia do valor; alterar x não altera o array v.",
        "steps": [
            "A cada iteração, x recebe uma cópia de v[i].",
            "Multiplicar x por 10 altera apenas x na Stack, mantendo {2, 4, 6} intacto na Heap."
        ],
        "optionExplanations": [
            "Incorreta: ocorreria apenas em um for com índice escrevendo em v[i] = v[i] * 10.",
            "Incorreta: nenhuma posição é modificada.",
            "Incorreta: os valores permanecem {2, 4, 6}.",
            "Correta: alteração em x não se propaga de volta para v[i].",
            "Incorreta: x pode ser reatribuída localmente sem erro de compilação."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q24",
        "category": "poo-paradigma",
        "subtopic": "1.12 for-each e Matrizes 2D",
        "level": "Avançado",
        "title": "Matrizes 2D como array de arrays (Irregulares)",
        "stem": "Sobre a matriz 2D `int[][] m = new int[3][];` seguida de `m[0] = new int[2]; m[1] = new int[5]; m[2] = new int[1];`, qual alternativa é VERDADEIRA?",
        "code": "",
        "options": [
            "O código não compila, pois matrizes 2D em Java exigem todas as linhas com o mesmo tamanho.",
            "É válido: Java representa matrizes 2D como arrays de referências a linhas, resultando em m.length == 3 e m[1].length == 5.",
            "m[0][0] e m[1][0] ficam obrigatoriamente contíguos na Stack como em C.",
            "m.length retorna o total de células (2 + 5 + 1 = 8).",
            "m[2][1] é válido porque o compilador completa automaticamente as colunas faltantes com zeros."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Java suporta matrizes irregulares (ragged arrays) porque cada linha m[i] é um objeto array independente na Heap.",
        "steps": [
            "new int[3][] cria um vetor com 3 referências null para int[].",
            "Cada linha pode receber um tamanho distinto; m.length é 3 e m[1].length é 5."
        ],
        "optionExplanations": [
            "Incorreta: matrizes irregulares (ragged) são totalmente suportadas em Java.",
            "Correta: m tem 3 referências de linha e a linha 1 tem comprimento 5.",
            "Incorreta: em Java cada linha é um objeto separado na Heap (não há bloco único na Stack).",
            "Incorreta: m.length conta apenas o número de linhas (3).",
            "Incorreta: m[2] tem tamanho 1 (índice 0); acessar m[2][1] lança ArrayIndexOutOfBoundsException."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q25",
        "category": "poo-paradigma",
        "subtopic": "1.13 String Imutável e .equals()",
        "level": "Básico",
        "title": "Imutabilidade da classe String",
        "stem": "O que será impresso ao executar as 3 linhas abaixo?",
        "code": "String s = \"ads\";\ns.toUpperCase();\nSystem.out.println(s);",
        "options": [
            "ads",
            "ADS",
            "Ads",
            "null",
            "Erro de compilação por descartar retorno de método"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: Strings são imutáveis; s.toUpperCase() devolve uma nova String \"ADS\" que foi descartada, mantendo s como \"ads\".",
        "steps": [
            "toUpperCase() nunca altera o conteúdo interno da instância apontada por s.",
            "Como o retorno não foi reatribuído (s = s.toUpperCase()), s continua apontando para \"ads\"."
        ],
        "optionExplanations": [
            "Correta: o objeto original permanece \"ads\".",
            "Incorreta: imprimiria \"ADS\" apenas se fizéssemos s = s.toUpperCase().",
            "Incorreta: toUpperCase() converte todas as letras, quando capturado.",
            "Incorreta: s segue referenciando \"ads\".",
            "Incorreta: Java permite ignorar o valor de retorno de métodos."
        ],
        "solutionCode": "s = s.toUpperCase();"
    },
    {
        "id": "poo-par-q26",
        "category": "poo-paradigma",
        "subtopic": "1.13 String Imutável e .equals()",
        "level": "Intermediário",
        "title": "Comparação de Strings: == vs .equals()",
        "stem": "Analise o trecho abaixo e indique a saída impressa:",
        "code": "String a = \"Java\";\nString b = new String(\"Java\");\nSystem.out.println((a == b) + \" \" + a.equals(b));",
        "options": [
            "true true",
            "false true",
            "true false",
            "false false",
            "Lança NullPointerException"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: a == b compara endereços (false, pois new String cria objeto fora do Pool), enquanto a.equals(b) compara caracteres (true).",
        "steps": [
            "a aponta para o literal \"Java\" no String Pool; b aponta para um novo objeto na Heap.",
            "a == b testa identidade de referência (false); a.equals(b) testa igualdade de texto (true)."
        ],
        "optionExplanations": [
            "Incorreta: new String força alocação de uma instância distinta, logo a == b é false.",
            "Correta: referências diferentes (false), conteúdos idênticos (true).",
            "Incorreta: ordem invertida.",
            "Incorreta: ambos os textos são \"Java\", então .equals() retorna true.",
            "Incorreta: nem a nem b são null."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q27",
        "category": "poo-paradigma",
        "subtopic": "1.14 Métodos Estáticos e Sobrecarga",
        "level": "Intermediário",
        "title": "Regra válida de sobrecarga (overloading)",
        "stem": "Considere o método `public static int calc(int a, double b)` em uma classe. Qual assinatura abaixo pode coexistir na MESMA classe como uma sobrecarga VÁLIDA?",
        "code": "",
        "options": [
            "public static double calc(int a, double b)",
            "private static int calc(int x, double y)",
            "public static void calc(int a, double b)",
            "public int calc(int a, double b)",
            "public static double calc(double a, int b)"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: sobrecarga exige alteração na lista de parâmetros (quantidade, tipos ou ordem dos tipos); mudar só retorno ou modificadores não basta.",
        "steps": [
            "A assinatura para sobrecarga considera nome + tipos/ordem/quantidade dos parâmetros.",
            "(int, double) vs. (double, int) altera a ordem dos tipos dos parâmetros, sendo uma sobrecarga válida."
        ],
        "optionExplanations": [
            "Incorreta: muda apenas o tipo de retorno, mantendo (int, double) — erro de compilação.",
            "Incorreta: mudar nomes dos parâmetros (x, y) ou visibilidade não altera a assinatura.",
            "Incorreta: retorno void mantendo (int, double) continua duplicado.",
            "Incorreta: remover static mantendo (int, double) continua duplicado.",
            "Correta: inverte a ordem dos tipos para (double, int), diferenciando a lista de parâmetros."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q28",
        "category": "poo-paradigma",
        "subtopic": "1.14 Métodos Estáticos e Sobrecarga",
        "level": "Básico",
        "title": "Passagem por valor na Call Stack",
        "stem": "Qual é a saída impressa pelo programa abaixo?",
        "code": "public class TesteStack {\n    static void dobrar(int n) {\n        n = n * 2;\n    }\n    public static void main(String[] args) {\n        int k = 7;\n        dobrar(k);\n        System.out.println(k);\n    }\n}",
        "options": [
            "7",
            "14",
            "0",
            "49",
            "Erro de compilação por não usar &k"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: em Java, parâmetros primitivos são passados por valor; n recebe cópia de 7 no frame de dobrar, deixando k=7 em main.",
        "steps": [
            "Ao chamar dobrar(k), um novo frame é empilhado com n = 7.",
            "n = 14 modifica apenas o frame de dobrar, que é descartado no retorno; k em main segue 7."
        ],
        "optionExplanations": [
            "Correta: k permanece 7.",
            "Incorreta: k não foi passado por referência (e em Java não há passagem por referência de primitivos).",
            "Incorreta: k foi inicializado com 7.",
            "Incorreta: mesmo n multiplicado seria 14, nunca 49.",
            "Incorreta: Java não possui operador & para endereço."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q29",
        "category": "poo-paradigma",
        "subtopic": "1.15 De struct (ATP) para class (Java)",
        "level": "Básico",
        "title": "Correspondência entre struct em C e class em Java",
        "stem": "Ao converter um TAD escrito em C com `struct Aluno` e função `void exibir(Aluno *a)` para uma classe `Aluno` em Java, qual afirmação é CORRETA?",
        "code": "",
        "options": [
            "Em Java continua sendo obrigatório usar o operador seta (->) para acessar atributos de objetos.",
            "Em Java é preciso chamar free(a) manualmente ao fim de main para não vazar memória.",
            "Declarar `Aluno a;` na Stack já instancia automaticamente o objeto pronto para uso sem `new`.",
            "Os campos da struct viram atributos da classe, a função vira método usando `this` implícito, instancia-se com `new` na Heap e o Garbage Collector cuida da liberação.",
            "Métodos dentro da classe Java precisam receber `Aluno *this` explicitamente no primeiro parâmetro."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: classes unem atributos e métodos com acesso via ponto (.), alocação na Heap via new e coleta de lixo automática.",
        "steps": [
            "Java usa apenas operador ponto (.), nunca seta (->).",
            "new aloca na Heap (papel análogo ao malloc) e o Garbage Collector libera objetos inalcançáveis."
        ],
        "optionExplanations": [
            "Incorreta: Java não tem operador ->; usa-se ponto (.) sempre.",
            "Incorreta: não existe free() manual em Java; o Garbage Collector atua automaticamente.",
            "Incorreta: Aluno a; cria apenas a variável de referência sem objeto alocado até chamar new.",
            "Correta: resume fielmente a ponte entre struct+funções em C e class em Java.",
            "Incorreta: this é passado implicitamente pela JVM em métodos de instância."
        ],
        "solutionCode": ""
    },
    {
        "id": "poo-par-q30",
        "category": "poo-paradigma",
        "subtopic": "1.15 De struct (ATP) para class (Java)",
        "level": "Intermediário",
        "title": "Objeto não instanciado e NullPointerException",
        "stem": "O que acontece ao executar o código abaixo em Java?",
        "code": "class Livro {\n    String titulo;\n}\npublic class Main {\n    public static void main(String[] args) {\n        Livro l = null;\n        l.titulo = \"Java\";\n    }\n}",
        "options": [
            "Imprime \"Java\" normalmente pois Livro é uma struct automática.",
            "Erro de compilação na linha `Livro l = null;`.",
            "Lança NullPointerException em tempo de execução ao tentar acessar `l.titulo` sem instanciar com `new Livro()`.",
            "A JVM instancia automaticamente um objeto Livro vazio antes de atribuir o título.",
            "O compilador converte l em variável primitiva String."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: desreferenciar uma variável de referência que vale null dispara NullPointerException em runtime.",
        "steps": [
            "l = null significa que l não aponta para nenhum objeto na Heap.",
            "Ao tentar acessar l.titulo, a JVM detecta referência nula e lança NullPointerException."
        ],
        "optionExplanations": [
            "Incorreta: em Java objetos só nascem na Heap mediante new (ou desserialização/reflexão).",
            "Incorreta: atribuir null a uma referência é sintaticamente válido.",
            "Correta: tentar acessar atributo ou método de referência null causa NullPointerException.",
            "Incorreta: a JVM não cria objetos implicitamente ao detectar null.",
            "Incorreta: l mantém seu tipo estático Livro."
        ],
        "solutionCode": "Livro l = new Livro();\nl.titulo = \"Java\";"
    }
]


CERTO_ERRADO_POO1 = [
    {
        "id": "poo-par-ce1",
        "category": "poo-paradigma",
        "subtopic": "1.2 Plataforma Java",
        "statement": "O bytecode Java armazenado em um arquivo `.class` é independente de plataforma, mas a JVM responsável por executá-lo varia conforme o sistema operacional e a arquitetura da máquina.",
        "answer": True,
        "steps": [
            "O compilador javac traduz .java para bytecode padronizado (.class).",
            "Para executar esse mesmo .class no Windows, Linux ou macOS, cada sistema instala uma JVM específica capaz de traduzi-lo para instruções nativas."
        ],
        "keyPoint": "Bytecode é portátil (WORA); a JVM é específica de cada plataforma."
    },
    {
        "id": "poo-par-ce2",
        "category": "poo-paradigma",
        "subtopic": "1.3 Anatomia Java",
        "statement": "Para executar uma classe compilada `Programa.class` no terminal, o comando correto é `java Programa.class`.",
        "answer": False,
        "steps": [
            "Ao passar `.class`, o launcher `java` procura uma classe chamada `class` dentro de um pacote chamado `Programa`.",
            "O comando correto omite a extensão do arquivo: `java Programa`."
        ],
        "keyPoint": "Use `javac Programa.java` para compilar e `java Programa` (sem `.class`) para executar."
    },
    {
        "id": "poo-par-ce3",
        "category": "poo-paradigma",
        "subtopic": "1.4 Tipos Primitivos",
        "statement": "Em Java, todos os 8 tipos primitivos têm tamanho em bits fixo pela especificação da linguagem, independentemente do hardware ou sistema operacional.",
        "answer": True,
        "steps": [
            "Diferente de C (em que int e long podem variar entre 16, 32 ou 64 bits), Java fixa int em 32 bits e long em 64 bits em qualquer plataforma.",
            "Essa padronização garante comportamento aritmético consistente para a portabilidade do bytecode."
        ],
        "keyPoint": "Largura fixa dos primitivos (int=32b, long=64b, char=16b) elimina ambiguidades de arquitetura."
    },
    {
        "id": "poo-par-ce4",
        "category": "poo-paradigma",
        "subtopic": "1.5 Primitivos vs. Referência",
        "statement": "Em Java, ao executar `int[] b = a;` para dois arrays de inteiros, todos os elementos de `a` são copiados para um novo vetor independente `b` na Heap.",
        "answer": False,
        "steps": [
            "Arrays em Java são objetos manipulados por referência.",
            "Atribuir `b = a` copia apenas a referência de memória: `a` e `b` passam a apontar para o mesmo array na Heap (aliasing)."
        ],
        "keyPoint": "Atribuição entre variáveis por referência copia o endereço lógico, nunca clona o objeto."
    },
    {
        "id": "poo-par-ce5",
        "category": "poo-paradigma",
        "subtopic": "1.6 Casting e Promoção",
        "statement": "Na linguagem Java, a expressão `byte a = 5; byte b = 10; byte c = a + b;` compila normalmente sem necessidade de cast explícito, pois 15 cabe no intervalo de um `byte`.",
        "answer": False,
        "steps": [
            "Operadores aritméticos binários em Java promovem automaticamente operandos `byte`, `short` e `char` para `int`.",
            "Portanto, `a + b` resulta em um `int`, exigindo `(byte) (a + b)` para voltar a `byte`."
        ],
        "keyPoint": "Promoção binária eleva byte/short/char para int antes da soma."
    },
    {
        "id": "poo-par-ce6",
        "category": "poo-paradigma",
        "subtopic": "1.8 Scanner e Buffer",
        "statement": "Quando `sc.nextInt()` é chamado antes de `sc.nextLine()`, o caractere de quebra de linha `'\\n'` permanece no buffer de entrada e pode fazer com que o `nextLine()` seguinte retorne uma string vazia `\"\"`.",
        "answer": True,
        "steps": [
            "nextInt() lê apenas os caracteres numéricos do token e deixa o '\\n' no fluxo System.in.",
            "O nextLine() imediato encontra esse '\\n' logo na frente e devolve \"\", exigindo um nextLine() extra para limpar o buffer."
        ],
        "keyPoint": "Sempre consuma o '\\n' residual com `sc.nextLine()` após `nextInt()`/`nextDouble()`."
    },
    {
        "id": "poo-par-ce7",
        "category": "poo-paradigma",
        "subtopic": "1.9 Controle de Fluxo",
        "statement": "Assim como em C, a instrução `if (x = 1)` em Java compila corretamente, atribuindo `1` a `x` e entrando no bloco `if`.",
        "answer": False,
        "steps": [
            "A expressão `x = 1` resulta no valor inteiro `1`, não em um `boolean`.",
            "Como Java exige estritamente tipo `boolean` no `if (...)`, o compilador rejeita a linha com erro de tipos incompatíveis."
        ],
        "keyPoint": "`if` em Java aceita exclusivamente expressões `boolean` (`true` ou `false`)."
    },
    {
        "id": "poo-par-ce8",
        "category": "poo-paradigma",
        "subtopic": "1.11 Arrays em Java",
        "statement": "Ao instanciar `double[] notas = new double[5];` em Java, todas as cinco posições são inicializadas automaticamente com `0.0` na Heap e o tamanho fica acessível em `notas.length`.",
        "answer": True,
        "steps": [
            "Objetos e arrays criados com `new` recebem valores padrão determinísticos (0, 0.0, false ou null).",
            "`notas.length` é um atributo final que armazena o comprimento fixo do array."
        ],
        "keyPoint": "Arrays Java nascem zero-inicializados na Heap e verificam limites em runtime."
    },
    {
        "id": "poo-par-ce9",
        "category": "poo-paradigma",
        "subtopic": "1.13 String Imutável",
        "statement": "Instâncias da classe `String` são imutáveis em Java; por isso, métodos como `replace()` e `toUpperCase()` retornam uma nova `String` sem modificar o objeto original.",
        "answer": True,
        "steps": [
            "Uma vez criado o conteúdo interno de uma String, ele não pode ser alterado.",
            "Para preservar o novo texto, é obrigatório capturar o retorno (ex.: `s = s.toUpperCase();`)."
        ],
        "keyPoint": "String imutável exige captura do retorno e comparação de conteúdo com `.equals()`."
    },
    {
        "id": "poo-par-ce10",
        "category": "poo-paradigma",
        "subtopic": "1.14 Sobrecarga de Métodos",
        "statement": "É válido sobrecarregar dois métodos na mesma classe mantendo exatamente o mesmo nome e os mesmos tipos de parâmetros, alterando apenas o tipo de retorno (ex.: `int f(int x)` e `double f(int x)`).",
        "answer": False,
        "steps": [
            "Na chamada `f(5);` sem usar o retorno, o compilador não teria como saber qual método invocar.",
            "Sobrecarga exige diferença na lista de parâmetros (quantidade, tipos ou ordem dos tipos)."
        ],
        "keyPoint": "Tipo de retorno isolado NÃO faz parte da assinatura de sobrecarga em Java."
    }
]


CLASSICAL_POO1 = [
    {
        "id": "poo-par-cl1",
        "module": "poo-paradigma",
        "source": "Deitel Cap. 7 (7.4-7.7) & Caelum Cap. 5 (5.1-5.4) — Análise Estatística de Notas com Arrays e Métodos Estáticos",
        "title": "Processamento de Vetor de Notas (Média, Máxima e Acima da Média)",
        "problem": (
            "Leia um inteiro `n` (`1 <= n <= 100`) e `n` notas inteiras (`0..100`) com `Scanner`. "
            "Modularize a solução com métodos `static` para calcular a média real (`double`), encontrar a maior nota (`int`) e contar quantas notas são maiores ou iguais à média."
        ),
        "idea": (
            "Armazene as notas em um array `int[] notas = new int[n]` na Heap. Use o atributo `notas.length` para percorrer o vetor com segurança, "
            "aplique casting `(double) soma / v.length` para evitar divisão inteira e utilize um laço `for-each` no método de contagem."
        ),
        "code": """import java.util.Scanner;

public class EstatisticaNotas {
    public static double calcularMedia(int[] v) {
        int soma = 0;
        for (int nota : v) {
            soma += nota;
        }
        return (double) soma / v.length; // Cast evita divisao inteira
    }

    public static int encontrarMaior(int[] v) {
        int maior = v[0];
        for (int i = 1; i < v.length; i++) {
            if (v[i] > maior) {
                maior = v[i];
            }
        }
        return maior;
    }

    public static int contarAcimaOuIgual(int[] v, double media) {
        int cont = 0;
        for (int nota : v) {
            if (nota >= media) {
                cont++;
            }
        }
        return cont;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] notas = new int[n];
        for (int i = 0; i < notas.length; i++) {
            notas[i] = sc.nextInt();
        }
        double media = calcularMedia(notas);
        int maior = encontrarMaior(notas);
        int acima = contarAcimaOuIgual(notas, media);

        System.out.printf("Media: %.2f | Maior: %d | Acima: %d%n", media, maior, acima);
        sc.close();
    }
}""",
        "trace": (
            "Entrada: n=4, notas=[60, 80, 75, 85]\n"
            "• calcularMedia: soma = 60+80+75+85 = 300 -> (double) 300 / 4 = 75.00.\n"
            "• encontrarMaior: maior começa em 60, atualiza para 80 e depois para 85.\n"
            "• contarAcimaOuIgual(notas, 75.0): 80, 75 e 85 satisfazem >= 75.0 -> 3.\n"
            "• Saída: Media: 75.00 | Maior: 85 | Acima: 3"
        )
    },
    {
        "id": "poo-par-cl2",
        "module": "poo-paradigma",
        "source": "Caelum Cap. 4 (4.1-4.3) & Cap. 14 (14.8) — De struct em C para Classe Java com String e Métodos",
        "title": "Normalização de Cadastro e Migração de struct para Classe Produto",
        "problem": (
            "Converta o padrão de cadastro em C (`struct Produto` + funções soltas) para uma classe Java `Produto` capaz de normalizar o nome recebido (removendo espaços extras e convertendo para maiúsculas), "
            "validar a senha de operador com `.equals()` e aplicar reajuste percentual no preço via método da própria instância."
        ),
        "idea": (
            "Modele `class Produto` com atributos `String nome` e `double preco`. Como `String` é imutável, capture o retorno de `nome.trim().toUpperCase()`. "
            "Compare a senha recebida usando `\"ADMIN\".equals(senha)` (evitando `==` e protegendo contra `null`) e encapsule o reajuste no método `reajustar(double pct)`."
        ),
        "code": """import java.util.Scanner;

public class Produto {
    String nome;
    double preco;

    void normalizarNome() {
        if (this.nome != null) {
            this.nome = this.nome.trim().toUpperCase(); // Captura nova String!
        }
    }

    void reajustar(double percentual) {
        if (percentual > -50.0 && percentual <= 100.0) {
            this.preco = this.preco * (1.0 + percentual / 100.0);
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String senha = sc.nextLine();

        if (!"ADMIN".equals(senha)) {
            System.out.println("Acesso negado");
            sc.close();
            return;
        }

        Produto p = new Produto();
        p.nome = sc.nextLine();
        p.preco = sc.nextDouble();

        p.normalizarNome();
        p.reajustar(10.0);

        System.out.printf("%s -> R$ %.2f%n", p.nome, p.preco);
        sc.close();
    }
}""",
        "trace": (
            "Entrada: senha=\"ADMIN\", nome=\"  mouse gamer \", preco=100.0\n"
            "• \"ADMIN\".equals(senha) retorna true.\n"
            "• new Produto() aloca instância na Heap; normalizarNome() gera \"MOUSE GAMER\".\n"
            "• reajustar(10.0) atualiza this.preco de 100.0 para 110.00.\n"
            "• Saída: MOUSE GAMER -> R$ 110.00"
        )
    }
]


SIMULADO_POO1 = {
    "id": "poo-sim-1",
    "title": "Simulado Oficial POO 01 — Paradigma OO e Java Básico",
    "subtitle": "JDK/JRE/JVM, tipos primitivos e referências, casting, Scanner, controle de fluxo, arrays 1D/2D, String imutável, métodos estáticos e transição de struct C para class Java.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "poo-s1-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Componentes da plataforma Java (JDK, JRE e JVM)",
            "prompt": "<p>Um desenvolvedor precisa apenas <strong>executar</strong> um arquivo <code>Sistema.class</code> já compilado em um servidor Linux, sem precisar compilar novos arquivos <code>.java</code>. Qual afirmação descreve corretamente o papel de <strong>bytecode</strong>, <strong>JVM</strong> e <strong>JDK</strong>?</p>",
            "code": "",
            "options": [
                "O arquivo .class contém código de máquina nativo x86-64 gerado diretamente pelo javac.",
                "O arquivo .class contém bytecode portátil executado pela JVM (presente no JRE); o JDK só é necessário para desenvolver e compilar com javac.",
                "Sem o JDK instalado não existe JVM para rodar arquivos .class.",
                "A JVM lê o arquivo .java em texto puro e gera um executável .exe.",
                "O bytecode precisa ser recompilado com javac toda vez que muda de sistema operacional."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: javac gera bytecode independente de arquitetura, não código nativo.",
                "Correta! O JRE fornece a JVM e bibliotecas para execução do bytecode; o JDK adiciona compilador e ferramentas.",
                "Incorreta: o JRE inclui a JVM suficiente para execução.",
                "Incorreta: a JVM executa bytecode .class, não código-fonte .java diretamente.",
                "Incorreta: essa é justamente a vantagem WORA do bytecode."
            ]
        },
        {
            "id": "poo-s1-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Tipos primitivos e literais válidos",
            "prompt": "<p>Qual das declarações abaixo compila <strong>sem erro</strong> em Java?</p>",
            "code": "",
            "options": [
                "float f = 3.14;",
                "long id = 5000000000;",
                "boolean flag = 0;",
                "long id = 5_000_000_000L;",
                "char c = \"X\";"
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: 3.14 é double; float exige 3.14f.",
                "Incorreta: 5 bilhões excede int e exige sufixo L.",
                "Incorreta: boolean aceita apenas true ou false.",
                "Correta! Sublinhados melhoram a leitura e o sufixo L define literal long de 64 bits.",
                "Incorreta: aspas duplas definem String, não char."
            ]
        },
        {
            "id": "poo-s1-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Divisão inteira, casting e promoção numérica",
            "prompt": "<p>Qual é a saída impressa pelo trecho abaixo?</p>",
            "code": "int x = 5, y = 2;\ndouble r1 = x / y;\ndouble r2 = (double) x / y;\nint k = (int) 4.9;\nSystem.out.println(r1 + \" \" + r2 + \" \" + k);",
            "options": [
                "2.0 2.5 4",
                "2.5 2.5 5",
                "2.0 2.0 4",
                "2 2.5 4",
                "2.0 2.5 5"
            ],
            "correct": 0,
            "explanations": [
                "Correta! x/y vale 2 (que vira 2.0 em double), (double)x/y vale 2.5, e (int)4.9 trunca para 4.",
                "Incorreta: x/y é divisão inteira (2 -> 2.0) e (int)4.9 não arredonda.",
                "Incorreta: (double) x promove a divisão para 2.5.",
                "Incorreta: r1 é double, portanto imprime 2.0.",
                "Incorreta: cast (int) trunca para 4."
            ]
        },
        {
            "id": "poo-s1-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Concatenação com + e precedência",
            "prompt": "<p>Considere <code>int a = 3, b = 7;</code>. Qual expressão imprime exatamente <code>Soma: 10</code>?</p>",
            "code": "",
            "options": [
                "System.out.println(\"Soma: \" + a + b);",
                "System.out.println(\"Soma: \" + a * b);",
                "System.out.println(a + \"Soma: \" + b);",
                "System.out.println(\"Soma: \" + a - b);",
                "System.out.println(\"Soma: \" + (a + b));"
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: imprime 'Soma: 37' por concatenar da esquerda para a direita.",
                "Incorreta: imprime 'Soma: 21'.",
                "Incorreta: imprime '3Soma: 7'.",
                "Incorreta: erro de compilação porque operador '-' não se aplica a String.",
                "Correta! Os parênteses garantem que 3 + 7 seja somado antes da concatenação."
            ]
        },
        {
            "id": "poo-s1-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Armadilha do buffer no Scanner",
            "prompt": "<p>Após ler um número com <code>int cod = sc.nextInt();</code>, o programador chama imediatamente <code>String desc = sc.nextLine();</code> e nota que <code>desc</code> recebeu <code>\"\"</code>. Qual é a causa e a correção?</p>",
            "code": "",
            "options": [
                "sc.nextInt() fecha o System.in; deve-se abrir um segundo Scanner.",
                "sc.nextLine() só lê inteiros; deve-se trocar para sc.nextDouble().",
                "sc.nextInt() deixou o '\\n' do Enter no buffer; deve-se chamar um sc.nextLine() extra antes de ler desc.",
                "sc.nextInt() apaga a linha seguinte do teclado automaticamente.",
                "Ocorre apenas porque String é primitivo em Java."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: nunca se deve abrir múltiplos Scanners fechando System.in.",
                "Incorreta: nextLine() retorna String.",
                "Correta! Consumir o '\\n' pendente com um nextLine() extra resolve o salto de leitura.",
                "Incorreta: o buffer guarda o '\\n' sem apagar os dados digitados depois.",
                "Incorreta: String é classe (tipo por referência)."
            ]
        },
        {
            "id": "poo-s1-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Controle de fluxo e escopo de blocos",
            "prompt": "<p>Analise o código abaixo. Qual afirmação sobre sua compilação/execução está CORRETA?</p>",
            "code": "int n = 10;\nif (n > 5) {\n    int bonus = 2;\n}\nSystem.out.println(n + bonus);",
            "options": [
                "Imprime 12 normalmente.",
                "Imprime 10 porque bonus vale 0 fora do if.",
                "Lança NullPointerException na linha 5.",
                "Compila com aviso, pois bonus é inicializada apenas dentro do if.",
                "Erro de compilação na linha 5: a variável bonus está fora de escopo após a chave '}' do if."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: o código não chega a compilar.",
                "Incorreta: variáveis locais não sobrevivem após o fim de seu bloco.",
                "Incorreta: NullPointerException só ocorre em runtime com referências nulas.",
                "Incorreta: não é mero aviso; é erro fatal de símbolo não encontrado.",
                "Correta! Toda variável declarada dentro de { ... } morre ao fechar o bloco '}'."
            ]
        },
        {
            "id": "poo-s1-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Laço for-each vs. modificação de elementos",
            "prompt": "<p>Dado <code>int[] nums = {1, 2, 3};</code>, o que ocorre após executar <code>for (int n : nums) { n += 10; }</code>?</p>",
            "code": "",
            "options": [
                "O vetor nums continua exatamente {1, 2, 3}, pois n é uma cópia local de cada elemento.",
                "O vetor nums passa a valer {11, 12, 13}.",
                "Apenas nums[0] muda para 11.",
                "Erro de compilação por modificar n dentro de for-each.",
                "Lança ArrayIndexOutOfBoundsException na última volta."
            ],
            "correct": 0,
            "explanations": [
                "Correta! for-each copia cada valor para n; alterar n não modifica o array original.",
                "Incorreta: para alterar posições do array, é necessário usar for com índice (nums[i] += 10).",
                "Incorreta: nenhum elemento do array é alterado.",
                "Incorreta: reatribuir a variável local n compila normalmente.",
                "Incorreta: for-each garante percurso exato de 0 até length-1."
            ]
        },
        {
            "id": "poo-s1-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Matrizes 2D em Java",
            "prompt": "<p>Considere <code>int[][] mat = new int[4][3];</code>. Quais valores retornam, respectivamente, <code>mat.length</code> e <code>mat[0].length</code>?</p>",
            "code": "",
            "options": [
                "12 e 3",
                "3 e 4",
                "4 e 3",
                "4 e 12",
                "Erro de compilação, pois matrizes usam .length()"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: mat.length é o número de linhas (4), não o total de células.",
                "Incorreta: ordem invertida entre linhas e colunas.",
                "Correta! mat é um array de 4 linhas, onde cada linha mat[i] é um array de 3 inteiros.",
                "Incorreta: mat[0].length é o comprimento da linha 0 (3).",
                "Incorreta: arrays em Java usam o atributo .length sem parênteses."
            ]
        },
        {
            "id": "poo-s1-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "String imutável e comparação com .equals()",
            "prompt": "<p>Qual será a saída exata do código abaixo?</p>",
            "code": "String s = \"poo\";\ns.concat(\"2026\");\nString t = new String(\"poo\");\nSystem.out.println((s == t) + \" \" + s.equals(t) + \" \" + s);",
            "options": [
                "true true poo2026",
                "false true poo",
                "false false poo",
                "true true poo",
                "false true poo2026"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: s == t é false e s.concat(\"2026\") não altera s.",
                "Correta! s e t apontam para instâncias distintas (== é false), têm o mesmo texto (.equals() é true) e s continua \"poo\" por imutabilidade.",
                "Incorreta: s.equals(t) compara conteúdo e retorna true.",
                "Incorreta: new String(\"poo\") cria instância separada na Heap, logo s == t é false.",
                "Incorreta: o retorno de s.concat(\"2026\") não foi atribuído a s."
            ]
        },
        {
            "id": "poo-s1-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "De struct em C para Classe em Java",
            "prompt": "<p>Ao migrar um sistema de C (<code>struct Conta</code> + funções) para Java (<code>class Conta</code>), qual alternativa descreve corretamente a alocação, o acesso aos membros e a liberação de memória?</p>",
            "code": "",
            "options": [
                "Instancia-se na Stack sem new, acessa-se com -> e libera-se com free().",
                "Instancia-se com malloc(), acessa-se com ponto (.) e o destrutor ~Conta() libera imediatamente.",
                "Toda classe Java exige ponteiros explícitos Conta *c.",
                "Instancia-se na Heap com new, acessa-se membros com ponto (.) e o Garbage Collector coleta objetos inalcançáveis automaticamente.",
                "Atributos e métodos continuam separados fora da classe em arquivos .h."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: Java não usa -> nem free(), e objetos são alocados na Heap com new.",
                "Incorreta: Java não possui malloc() nem destrutor ~Classe() determinístico como C++.",
                "Incorreta: Java usa referências implícitas sem sintaxe de ponteiro *.",
                "Correta! Resume o modelo de objetos na Heap com operador ponto e Garbage Collector.",
                "Incorreta: Java não possui arquivos .h e une atributos e métodos dentro da class."
            ]
        },
        {
            "id": "poo-s1-q11",
            "part": 2,
            "type": "trace",
            "points": 1.0,
            "title": "Teste de mesa: Passagem por valor, aliasing de array e String imutável",
            "prompt": "<p>Execute manualmente o programa Java abaixo, informe a saída exata impressa no console e explique por que cada uma das três variáveis (<code>a</code>, <code>nums[1]</code> e <code>txt</code>) termina com aquele valor.</p>",
            "code": (
                "public class Main {\n"
                "    public static void alterar(int x, int[] v, String s) {\n"
                "        x = x + 10;\n"
                "        v[1] = v[1] + x;\n"
                "        s = s.toUpperCase();\n"
                "    }\n\n"
                "    public static void main(String[] args) {\n"
                "        int a = 5;\n"
                "        int[] nums = {10, 20, 30};\n"
                "        String txt = \"java\";\n"
                "        alterar(a, nums, txt);\n"
                "        System.out.println(a + \" \" + nums[1] + \" \" + txt);\n"
                "    }\n"
                "}"
            ),
            "partAPrompt": "Parte A (0,6 pt): Qual é a saída exata impressa no console (stdout)?",
            "partAPoints": 0.6,
            "expectedOutput": "5 35 java\n",
            "partBPrompt": "Parte B (0,4 pt): Explique o comportamento da Call Stack e da Heap para os parâmetros x (primitivo), v (array) e s (String).",
            "partBPoints": 0.4,
            "partBKeywords": ["valor", "referencia", "imutavel", "35", "5", "java", "copia"],
            "partBModel": "Em Java, toda passagem de parâmetro é por valor. Para 'a' (primitivo int), 'x' recebe uma cópia de 5, virando 15 localmente enquanto 'a' segue 5. Para 'nums' (array), 'v' recebe uma cópia da referência ao mesmo vetor na Heap, logo v[1] = 20 + 15 = 35 altera nums[1]. Para 'txt' (String), além de ser imutável, s.toUpperCase() cria uma nova String 'JAVA' e reatribui apenas o parâmetro local 's', preservando txt = 'java'.",
            "traceSteps": [
                "main inicializa a=5, nums={10, 20, 30} na Heap e txt=\"java\".",
                "alterar(a, nums, txt) empilha novo frame: x=5, v->nums, s->\"java\".",
                "x = 5 + 10 = 15 (apenas no frame de alterar; a em main segue 5).",
                "v[1] = 20 + 15 = 35 (modifica a posição 1 do array compartilhado na Heap).",
                "s = s.toUpperCase() cria \"JAVA\" e atualiza só a variável local s; txt em main segue \"java\".",
                "Retorna ao main e imprime exatamente: 5 35 java"
            ]
        },
        {
            "id": "poo-s1-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: Scanner, divisão inteira, array e String",
            "prompt": "<p>O programa Java abaixo deveria ler um inteiro <code>n</code> e um código textual <code>codigo</code>, preencher o vetor <code>notas</code> e verificar se o código é <code>\"ADS\"</code> para imprimir <code>Bonus: 2.5</code>. Encontre os <strong>4 bugs</strong> indicando o número da linha e a correção.</p>",
            "numberedCode": [
                "import java.util.Scanner;",
                "",
                "public class Main {",
                "    public static void main(String[] args) {",
                "        Scanner sc = new Scanner(System.in);",
                "        int n = sc.nextInt();",
                "        String codigo = sc.nextLine();",
                "        int[] notas = new int[n];",
                "        double bonus = 5 / 2;",
                "        for (int i = 0; i <= notas.length; i++) {",
                "            notas[i] = i * 10;",
                "        }",
                "        if (codigo == \"ADS\") {",
                "            System.out.println(\"Bonus: \" + bonus);",
                "        }",
                "        sc.close();",
                "    }",
                "}"
            ],
            "bugs": [
                {
                    "line": 7,
                    "altLines": [6],
                    "explanation": "Armadilha do buffer no Scanner: nextInt() na linha 6 deixa o '\\n' no buffer, fazendo sc.nextLine() na linha 7 ler uma string vazia \"\".",
                    "fix": "Adicionar sc.nextLine(); antes da linha 7 (ou ler tudo com nextLine() e usar Integer.parseInt).",
                    "keywords": ["buffer", "nextline", "nextint", "\\n", "vazia"]
                },
                {
                    "line": 9,
                    "altLines": [],
                    "explanation": "Divisão inteira 5 / 2 resulta em 2, armazenando 2.0 em bonus em vez de 2.5.",
                    "fix": "double bonus = 5.0 / 2;",
                    "keywords": ["5.0", "divisao", "inteira", "double", "2.5"]
                },
                {
                    "line": 10,
                    "altLines": [],
                    "explanation": "Condição i <= notas.length ultrapassa o último índice válido (notas.length - 1), lançando ArrayIndexOutOfBoundsException.",
                    "fix": "for (int i = 0; i < notas.length; i++) {",
                    "keywords": ["i < notas.length", "<=", "outofbounds", "limite", "indice"]
                },
                {
                    "line": 13,
                    "altLines": [],
                    "explanation": "Comparação de Strings com == testa referências de memória em vez de conteúdo textual.",
                    "fix": "if (\"ADS\".equals(codigo)) {",
                    "keywords": ["equals", "==", "string", "referencia", "conteudo"]
                }
            ]
        },
        {
            "id": "poo-s1-q13",
            "part": 2,
            "type": "step_code",
            "points": 1.0,
            "title": "Implementação Guiada: Busca Case-Insensitive em Array de Strings",
            "prompt": "<p>Responda à questão conceitual da Parte A e complete a classe Java <code>Main</code> na Parte B.</p>",
            "partAPrompt": "Parte A (0,4 pt): Por que não devemos usar == para comparar o conteúdo de duas Strings em Java e o que acontece com a String original quando chamamos métodos como toUpperCase() ou trim()?",
            "partAPoints": 0.4,
            "partAKeywords": ["referencia", "equals", "imutavel", "nova", "conteudo"],
            "partAModel": "O operador == compara apenas se duas variáveis apontam para o mesmo endereço de referência na memória, enquanto .equals() (ou .equalsIgnoreCase()) compara os caracteres do texto. Além disso, String é imutável: métodos como toUpperCase() e trim() não alteram o objeto original, mas devolvem uma nova String que precisa ser capturada.",
            "partBPrompt": "Parte B (0,6 pt): Leia um inteiro `n` (`1 <= n <= 50`), leia `n` palavras com `sc.next()` para um vetor `String[] palavras` e leia uma palavra `alvo` com `sc.next()`. Implemente `public static int contarOcorrencias(String[] palavras, String alvo)` comparando sem distinguir maiúsculas/minúsculas (`equalsIgnoreCase`) e imprima exatamente `Ocorrencias: <qtd>`.",
            "partBPoints": 0.6,
            "ioExample": "Entrada:\n4\nJava python JAVA c\njava\n\nSaída:\nOcorrencias: 2",
            "starter": (
                "import java.util.Scanner;\n\n"
                "public class Main {\n"
                "    public static int contarOcorrencias(String[] palavras, String alvo) {\n"
                "        // Conte quantas posicoes coincidem com alvo ignorando maiusculas/minusculas\n"
                "        return 0;\n"
                "    }\n\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        // Leia as n palavras e o alvo, chame contarOcorrencias e imprima o resultado\n"
                "        sc.close();\n"
                "    }\n"
                "}\n"
            ),
            "tests": [
                {"in": "4\nJava python JAVA c\njava\n", "out": "Ocorrencias: 2\n"},
                {"in": "3\nPOO ATP ED\nbd\n", "out": "Ocorrencias: 0\n"},
                {"in": "5\nIfam IFAM ads ifam poO\nifam\n", "out": "Ocorrencias: 3\n"}
            ],
            "modelCode": (
                "import java.util.Scanner;\n\n"
                "public class Main {\n"
                "    public static int contarOcorrencias(String[] palavras, String alvo) {\n"
                "        int cont = 0;\n"
                "        for (int i = 0; i < palavras.length; i++) {\n"
                "            if (palavras[i].equalsIgnoreCase(alvo)) {\n"
                "                cont++;\n"
                "            }\n"
                "        }\n"
                "        return cont;\n"
                "    }\n\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        String[] palavras = new String[n];\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            palavras[i] = sc.next();\n"
                "        }\n"
                "        String alvo = sc.next();\n"
                "        int qtd = contarOcorrencias(palavras, alvo);\n"
                "        System.out.println(\"Ocorrencias: \" + qtd);\n"
                "        sc.close();\n"
                "    }\n"
                "}\n"
            ),
            "solutionNote": "O método contarOcorrencias percorre palavras usando palavras.length e aplica equalsIgnoreCase(alvo) em cada elemento."
        },
        {
            "id": "poo-s1-q14",
            "part": 2,
            "type": "code",
            "points": 2.0,
            "title": "Problema Completo: Soma e Contagem Acima do Corte com Métodos Estáticos",
            "prompt": (
                "<p>Escreva um programa completo em Java (<code>public class Main</code>) que:</p>"
                "<ol>"
                "<li>Leia um inteiro <code>n</code> (1 &lt;= n &lt;= 50) e leia <code>n</code> pontuações inteiras em um array <code>int[] notas = new int[n]</code>.</li>"
                "<li>Implemente o método estático <code>public static int calcularSoma(int[] v)</code> retornando a soma total dos elementos do array.</li>"
                "<li>Implemente o método estático <code>public static int contarAcima(int[] v, int limite)</code> retornando quantos elementos são maiores ou iguais a <code>limite</code>.</li>"
                "<li>No <code>main</code>, leia o inteiro <code>corte</code>, invoque os dois métodos e imprima exatamente: <code>Soma: &lt;soma&gt; | Acima: &lt;qtd&gt;</code> seguido de quebra de linha.</li>"
                "</ol>"
            ),
            "ioExample": "Entrada:\n4\n50 80 70 90\n70\n\nSaída:\nSoma: 290 | Acima: 3",
            "starter": (
                "import java.util.Scanner;\n\n"
                "public class Main {\n"
                "    public static int calcularSoma(int[] v) {\n"
                "        return 0;\n"
                "    }\n\n"
                "    public static int contarAcima(int[] v, int limite) {\n"
                "        return 0;\n"
                "    }\n\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        // Leia as n notas, leia o corte, chame os metodos e imprima o resultado\n"
                "        sc.close();\n"
                "    }\n"
                "}\n"
            ),
            "tests": [
                {"in": "4\n50 80 70 90\n70\n", "out": "Soma: 290 | Acima: 3\n"},
                {"in": "3\n40 55 60\n70\n", "out": "Soma: 155 | Acima: 0\n"},
                {"in": "5\n10 20 30 40 50\n30\n", "out": "Soma: 150 | Acima: 3\n"}
            ],
            "modelCode": (
                "import java.util.Scanner;\n\n"
                "public class Main {\n"
                "    public static int calcularSoma(int[] v) {\n"
                "        int soma = 0;\n"
                "        for (int i = 0; i < v.length; i++) {\n"
                "            soma += v[i];\n"
                "        }\n"
                "        return soma;\n"
                "    }\n\n"
                "    public static int contarAcima(int[] v, int limite) {\n"
                "        int cont = 0;\n"
                "        for (int i = 0; i < v.length; i++) {\n"
                "            if (v[i] >= limite) {\n"
                "                cont++;\n"
                "            }\n"
                "        }\n"
                "        return cont;\n"
                "    }\n\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int[] notas = new int[n];\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            notas[i] = sc.nextInt();\n"
                "        }\n"
                "        int corte = sc.nextInt();\n"
                "        int soma = calcularSoma(notas);\n"
                "        int qtd = contarAcima(notas, corte);\n"
                "        System.out.println(\"Soma: \" + soma + \" | Acima: \" + qtd);\n"
                "        sc.close();\n"
                "    }\n"
                "}\n"
            ),
            "solutionNote": "Separa o cálculo da soma e a filtragem >= corte em dois métodos estáticos reutilizáveis usando v.length para percurso seguro do array."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo poo-paradigma."""
    return {
        "topics": TOPICS_POO1,
        "mcqs": MCQ_POO1,
        "certo_errado": CERTO_ERRADO_POO1,
        "classical": CLASSICAL_POO1,
        "simulado": SIMULADO_POO1,
    }
