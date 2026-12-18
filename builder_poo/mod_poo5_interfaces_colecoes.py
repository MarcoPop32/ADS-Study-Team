"""Módulo 5 de POO em Java — Interfaces, Exceções e Coleções (Frente POO II)."""
from __future__ import annotations


TOPICS_POO5 = [
    {
        "id": "poo-5-1",
        "num": "5.1",
        "title": "Interfaces em Java: Contratos Puros e Múltiplas Implementações",
        "pdfRef": "Caelum Cap. 10 (10.1-10.3, pp. 124-133); Deitel Cap. 10 (10.9, pp. 366-374)",
        "summary": "Entenda a interface como um contrato de capacidades puras que uma classe assina com implements, permitindo múltiplas implementações independentes da árvore de herança.",
        "conceptHtml": (
            "<p>Uma <strong>interface</strong> em Java define um <em>contrato puramente comportamental</em>: ela especifica <strong>o que</strong> uma classe deve fazer (assinaturas de métodos), sem impor <strong>como</strong> os dados serão armazenados internamente.</p>"
            "<p><strong>Diferença crucial em relação a classes abstratas:</strong> Em Java, uma classe só pode estender (<code>extends</code>) <strong>uma</strong> única superclasse (herança simples de estado), mas pode implementar (<code>implements</code>) <strong>várias interfaces</strong> separadas por vírgula (ex.: <code>class Gerente extends Funcionario implements Autenticavel, Bonificavel</code>).</p>"
            "<p><strong>Regras clássicas de membros em interfaces:</strong> Métodos declarados sem corpo são implicitamente <code>public abstract</code>; atributos declarados em interfaces são obrigatoriamente constantes <code>public static final</code> (não há atributos de instância). Além disso, não é possível instanciar uma interface diretamente com <code>new Autenticavel()</code> (salvo classes anônimas/lambdas).</p>"
        ),
        "language": "java",
        "code": """public interface Autenticavel {
    int TAM_MIN_SENHA = 6; // public static final implicito
    boolean autenticar(String senha); // public abstract implicito
}

public interface Auditavel {
    void registrarLog(String evento);
}

public class UsuarioAdmin implements Autenticavel, Auditavel {
    private String login;
    private String senhaHash;

    public UsuarioAdmin(String login, String senhaHash) {
        this.login = login;
        this.senhaHash = senhaHash;
    }

    @Override
    public boolean autenticar(String senha) {
        return senha != null && senha.length() >= TAM_MIN_SENHA
            && senha.equals(this.senhaHash);
    }

    @Override
    public void registrarLog(String evento) {
        System.out.println("[LOG " + login + "] " + evento);
    }
}""",
        "logicSteps": [
            "A interface declara assinaturas sem estado de instância; todo método sem modificador de implementação é public abstract.",
            "A classe concreta assina um ou mais contratos com implements A, B e é obrigada pelo compilador a implementar todos os métodos abstratos.",
            "Os métodos implementados na classe devem manter visibilidade public (nunca reduzir para default/package ou private)."
        ],
        "pitfall": (
            "Esquecer a palavra-chave <code>public</code> ao sobrescrever um método de interface na classe concreta. Como na interface o método é implicitamente <code>public</code>, omitir <code>public</code> na classe gera visibilidade de pacote (package-private) e falha na compilação: <em>attempting to assign weaker access privileges</em>."
        ),
        "memoryDiagram": {
            "caption": "Objeto UsuarioAdmin na Heap possui um único corpo de dados, mas atende simultaneamente aos contratos Autenticavel e Auditavel.",
            "cells": [
                {"idx": 0, "addr": "Stack", "val": "0x4100", "tag": "Autenticavel ref = u"},
                {"idx": 1, "addr": "Stack", "val": "0x4100", "tag": "Auditavel log = u"},
                {"idx": 2, "addr": "Heap 0x4100", "val": "UsuarioAdmin{login, senhaHash}", "tag": "implements Autenticavel, Auditavel"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-1",
                "tabLabel": "Múltiplos Contratos",
                "badge": "1D • Interface",
                "title": "Mesmo objeto visto por duas interfaces",
                "desc": "Acompanhe a referenciação polimórfica de um único objeto UsuarioAdmin por dois tipos de interface.",
                "kind": "1d",
                "codeLines": [
                    "UsuarioAdmin u = new UsuarioAdmin(\"ana\", \"segredo1\");",
                    "Autenticavel auth = u;",
                    "boolean ok = auth.autenticar(\"segredo1\");",
                    "Auditavel aud = u; aud.registrarLog(\"LOGIN=\" + ok);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"u": "0x4100", "u.login": "\"ana\""},
                        "note": "Instancia UsuarioAdmin na Heap em 0x4100.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "u", "val": "0x4100", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Heap 0x4100", "label": "UsuarioAdmin", "val": "ana / segredo1", "active": True, "ptrs": ["u"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"u": "0x4100", "auth": "0x4100"},
                        "note": "Atribuição válida porque UsuarioAdmin implements Autenticavel (aliasing sob contrato restrito).",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "u", "val": "0x4100", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "auth", "val": "0x4100", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "Heap 0x4100", "label": "UsuarioAdmin", "val": "ana / segredo1", "active": False, "ptrs": ["u", "auth"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"auth": "0x4100", "ok": "true"},
                        "note": "Despacho dinâmico invoca UsuarioAdmin.autenticar(\"segredo1\"), retornando true.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "auth", "val": "0x4100", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "ok", "val": "true", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "Heap 0x4100", "label": "UsuarioAdmin", "val": "autenticar() -> true", "active": True, "ptrs": ["auth"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"aud": "0x4100", "stdout": "[LOG ana] LOGIN=true"},
                        "note": "A mesma instância é vista como Auditavel e executa registrarLog().",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "aud", "val": "0x4100", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Heap 0x4100", "label": "UsuarioAdmin", "val": "registrarLog()", "active": True, "ptrs": ["aud"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-5-2",
        "num": "5.2",
        "title": "Interfaces como Tipos, Desacoplamento e Métodos default",
        "pdfRef": "Caelum Cap. 10 (10.4-10.8, pp. 133-139); Deitel Cap. 10 (10.10, p. 375); Javanotes Cap. 5 (5.7, pp. 251-255)",
        "summary": "Programe voltado à interface (não à implementação) para desacoplar módulos, e evolua contratos existentes no Java 8+ usando métodos default e static.",
        "conceptHtml": (
            "<p><strong>Programar para a interface, não para a implementação</strong> significa declarar parâmetros, atributos e retornos usando o tipo da interface (ex.: <code>Tributavel</code> ou <code>List&lt;String&gt;</code>) em vez da classe concreta. Assim, uma classe cliente (como <code>CalculadoraImposto</code>) funciona com qualquer implementação futura sem ser recompilada ou alterada.</p>"
            "<p><strong>Evolução de interfaces (Java 8+):</strong> Antes do Java 8, adicionar um método a uma interface quebrava todas as classes existentes que a implementavam. Para resolver isso, surgiram os <strong>métodos <code>default</code></strong> (que fornecem uma implementação padrão opcional, podendo ser sobrescrita com <code>@Override</code>) e <strong>métodos <code>static</code></strong> utilitários diretamente na interface.</p>"
            "<p><strong>Conflito diamante com <code>default</code>:</strong> Se uma classe implementar duas interfaces que definem um método <code>default</code> com a mesma assinatura, o compilador obriga a classe a sobrescrever o método e resolver a ambiguidade (podendo delegar com <code>InterfaceA.super.metodo()</code>).</p>"
        ),
        "language": "java",
        "code": """public interface Tributavel {
    double calcularImposto();

    default double calcularComTaxaFixa(double taxa) {
        return calcularImposto() + taxa;
    }

    static double somarImpostos(Tributavel[] itens) {
        double total = 0.0;
        for (Tributavel t : itens) {
            total += t.calcularImposto();
        }
        return total;
    }
}

public class SeguroDeVida implements Tributavel {
    @Override
    public double calcularImposto() {
        return 42.0;
    }
}

public class ContaCorrente implements Tributavel {
    private double saldo;
    public ContaCorrente(double saldo) { this.saldo = saldo; }

    @Override
    public double calcularImposto() {
        return saldo * 0.01;
    }
}""",
        "logicSteps": [
            "Tributavel.somarImpostos(Tributavel[]) aceita qualquer objeto cujo tipo implemente Tributavel, promovendo baixo acoplamento.",
            "O método default calcularComTaxaFixa() chama calcularImposto() polimorficamente sobre this, sem exigir reescrita nas classes.",
            "Métodos static em interfaces pertencem apenas à interface (chamados via Tributavel.somarImpostos(...)) e não são herdados por classes implementadoras."
        ],
        "pitfall": (
            "Achar que métodos <code>static</code> de uma interface são herdados pelas classes que fazem <code>implements</code> ou podem ser chamados via referência da classe implementadora. Sempre invoque via <code>NomeDaInterface.metodoEstatico()</code>."
        ),
        "memoryDiagram": {
            "caption": "Vetor polimórfico Tributavel[] aponta para instâncias heterogêneas (SeguroDeVida e ContaCorrente).",
            "cells": [
                {"idx": 0, "addr": "Heap[0]", "val": "0x7010", "tag": "SeguroDeVida (imposto=42.0)"},
                {"idx": 1, "addr": "Heap[1]", "val": "0x7050", "tag": "ContaCorrente (saldo=1000.0)"},
                {"idx": 2, "addr": "Stack", "val": "52.0", "tag": "somarImpostos(itens)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-2",
                "tabLabel": "Desacoplamento + default",
                "badge": "1D • Polimorfismo",
                "title": "Despacho dinâmico com vetor de interface e método default",
                "desc": "Veja como somarImpostos e default calcularComTaxaFixa operam sem conhecer classes concretas.",
                "kind": "1d",
                "codeLines": [
                    "Tributavel[] itens = {new SeguroDeVida(), new ContaCorrente(1000)};",
                    "double total = Tributavel.somarImpostos(itens);",
                    "double comTaxa = itens[1].calcularComTaxaFixa(5.0);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"itens[0]": "SeguroDeVida@7010", "itens[1]": "ContaCorrente@7050"},
                        "note": "Vetor tipado pela interface armazena duas classes sem parentesco de herança.",
                        "cells": [
                            {"idx": 0, "addr": "itens[0]", "label": "SeguroDeVida", "val": "0x7010", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "itens[1]", "label": "ContaCorrente", "val": "saldo=1000", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"total": "52.0"},
                        "note": "t.calcularImposto() devolve 42.0 para SeguroDeVida e 10.0 para ContaCorrente (42 + 10 = 52.0).",
                        "cells": [
                            {"idx": 0, "addr": "itens[0]", "label": "SeguroDeVida", "val": "42.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "itens[1]", "label": "ContaCorrente", "val": "10.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"comTaxa": "15.0"},
                        "note": "Método default executa calcularImposto() da ContaCorrente (10.0) + 5.0 = 15.0.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "comTaxa", "val": "15.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "itens[1]", "label": "ContaCorrente", "val": "10.0 + 5.0", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-5-3",
        "num": "5.3",
        "title": "Comparable<T> e Comparator<T>: Ordenação Natural vs. Personalizada",
        "pdfRef": "Caelum Cap. 16 (16.5, pp. 218-221); Deitel Cap. 16 (16.7, p. 581)",
        "summary": "Implemente Comparable<T> para definir a ordem natural intrínseca de uma classe e use Comparator<T> para criar múltiplos critérios externos de ordenação.",
        "conceptHtml": (
            "<p>Para ordenar objetos com <code>Collections.sort</code>, <code>list.sort</code> ou mantê-los ordenados em <code>TreeSet</code>/<code>TreeMap</code>, o Java precisa saber comparar dois elementos.</p>"
            "<p><strong><code>Comparable&lt;T&gt;</code> (pacote <code>java.lang</code>):</strong> Define a <strong>ordem natural única</strong> dentro da própria classe através do método <code>int compareTo(T outro)</code>. Convenção matemática de retorno: <strong>negativo (&lt; 0)</strong> se <code>this &lt; outro</code>; <strong>zero (0)</strong> se equivalentes; <strong>positivo (&gt; 0)</strong> se <code>this &gt; outro</code>.</p>"
            "<p><strong><code>Comparator&lt;T&gt;</code> (pacote <code>java.util</code>):</strong> Interface funcional externa à classe com o método <code>int compare(T a, T b)</code>. Permite ordenar pelo preço, depois pelo nome ou em ordem decrescente sem modificar a classe de domínio (Princípio Aberto/Fechado). No Java 8+, métodos fábrica como <code>Comparator.comparing(Produto::getPreco).thenComparing(Produto::getNome)</code> tornam a escrita concisa e segura contra overflow.</p>"
        ),
        "language": "java",
        "code": """import java.util.*;

public class Produto implements Comparable<Produto> {
    private String nome;
    private double preco;

    public Produto(String nome, double preco) {
        this.nome = nome;
        this.preco = preco;
    }

    public String getNome() { return nome; }
    public double getPreco() { return preco; }

    @Override
    public int compareTo(Produto outro) {
        // Ordem natural: alfabetica por nome
        return this.nome.compareTo(outro.nome);
    }
}

class OrdenacaoDemo {
    public static void main(String[] args) {
        List<Produto> lista = new ArrayList<>();
        lista.add(new Produto("Teclado", 150.0));
        lista.add(new Produto("Mouse", 80.0));
        lista.add(new Produto("Monitor", 900.0));

        Collections.sort(lista); // usa Comparable (nome)
        lista.sort(Comparator.comparingDouble(Produto::getPreco)); // Comparator (preco)
    }
}""",
        "logicSteps": [
            "compareTo retorna negativo, zero ou positivo; prefira Double.compare(a, b) ou Integer.compare(a, b) em vez de subtração (a - b) para evitar overflow.",
            "Collections.sort(lista) exige que T implemente Comparable<T> (ordem natural).",
            "list.sort(comparator) recebe uma estratégia externa de comparação, permitindo inúmeros critérios sem alterar Produto."
        ],
        "pitfall": (
            "Implementar <code>compareTo</code> ou <code>compare</code> usando subtração direta <code>return this.id - outro.id;</code> quando os inteiros podem ser grandes (ex.: <code>Integer.MAX_VALUE - (-1)</code> causa overflow e inverte o sinal!). Use sempre <code>Integer.compare(this.id, outro.id)</code> ou <code>Double.compare(...)</code>."
        ),
        "memoryDiagram": {
            "caption": "Mesma ArrayList ordenada primeiro pelo critério intrínseco (Comparable: nome) e depois pelo critério externo (Comparator: preço).",
            "cells": [
                {"idx": 0, "addr": "Natural", "val": "[Monitor, Mouse, Teclado]", "tag": "Comparable<Produto> (nome)"},
                {"idx": 1, "addr": "Custom", "val": "[Mouse(80), Teclado(150), Monitor(900)]", "tag": "Comparator (preço)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-3",
                "tabLabel": "Comparable vs Comparator",
                "badge": "1D • Ordenação",
                "title": "Alternando critérios de ordenação em lista",
                "desc": "Observe os valores retornados nas comparações e o estado da lista após cada sort.",
                "kind": "1d",
                "codeLines": [
                    "lista = [Teclado(150), Mouse(80), Monitor(900)];",
                    "Collections.sort(lista);",
                    "lista.sort(Comparator.comparingDouble(Produto::getPreco));"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ordem": "inserção"},
                        "note": "Lista inicial mantém ordem de inserção: Teclado, Mouse, Monitor.",
                        "cells": [
                            {"idx": 0, "addr": "[0]", "label": "0", "val": "Teclado(150)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "[1]", "label": "1", "val": "Mouse(80)", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "[2]", "label": "2", "val": "Monitor(900)", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"critério": "Produto.compareTo (nome)"},
                        "note": "\"Monitor\".compareTo(\"Mouse\") < 0 e \"Mouse\".compareTo(\"Teclado\") < 0.",
                        "cells": [
                            {"idx": 0, "addr": "[0]", "label": "0", "val": "Monitor(900)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "[1]", "label": "1", "val": "Mouse(80)", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "[2]", "label": "2", "val": "Teclado(150)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"critério": "Comparator (preço)"},
                        "note": "Comparator ordena por Double.compare(preco): 80.0 < 150.0 < 900.0.",
                        "cells": [
                            {"idx": 0, "addr": "[0]", "label": "0", "val": "Mouse(80)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "[1]", "label": "1", "val": "Teclado(150)", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "[2]", "label": "2", "val": "Monitor(900)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-5-4",
        "num": "5.4",
        "title": "Exceções em Java: Conceito, Pilha e Família Throwable",
        "pdfRef": "Caelum Cap. 11 (11.1 & 11.5, pp. 140-142, 151); Deitel Cap. 11 (11.5 & 11.7, pp. 390, 396)",
        "summary": "Compreenda como a JVM modela falhas como objetos da hierarquia Throwable e desempilha frames na Call Stack até encontrar um bloco catch compatível.",
        "conceptHtml": (
            "<p>Em C (ATP/ED), falhas costumam ser sinalizadas por códigos mágicos de retorno (<code>-1</code>, <code>NULL</code>, <code>0</code>), facilmente ignorados pelo chamador. Em Java, uma condição anormal é representada por um <strong>objeto exceção</strong> lançado na execução, separando o fluxo normal do tratamento de erros.</p>"
            "<p><strong>Hierarquia <code>java.lang.Throwable</code>:</strong> Toda classe lançável por <code>throw</code> ou capturável por <code>catch</code> descende de <code>Throwable</code>, que se divide em dois ramos principais:</p>"
            "<ul><li><strong><code>Error</code>:</strong> Falhas graves de infraestrutura da JVM (ex.: <code>OutOfMemoryError</code>, <code>StackOverflowError</code>). Aplicações normais <em>não</em> devem tentar capturar ou recuperar desses erros.</li>"
            "<li><strong><code>Exception</code>:</strong> Condições excepcionais que a aplicação pode tratar e recuperar (ex.: arquivo inexistente, entrada inválida, regra de negócio violada).</li></ul>"
            "<p><strong>Desempilhamento (Stack Unwinding):</strong> Se um método lança uma exceção e não a captura, seu stack frame é descartado imediatamente e a exceção propaga ao método chamador na Call Stack. Se chegar até <code>main</code> sem tratamento, a JVM encerra a thread e imprime o <em>stack trace</em>.</p>"
        ),
        "language": "java",
        "code": """public class PilhaExcecaoDemo {
    static void metodoB() {
        int[] v = {10, 20};
        System.out.println(v[5]); // Lanca ArrayIndexOutOfBoundsException
        System.out.println("Nunca executa");
    }

    static void metodoA() {
        System.out.println("Entrou em A");
        metodoB();
        System.out.println("Saiu de A"); // Ignorado durante unwinding
    }

    public static void main(String[] args) {
        try {
            metodoA();
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("Capturada no main: " + e.getMessage());
        }
    }
}""",
        "logicSteps": [
            "Ao acessar v[5], a JVM cria uma instância de ArrayIndexOutOfBoundsException contendo mensagem e snapshot da Call Stack.",
            "Como metodoB() e metodoA() não têm catch compatível, seus frames são desempilhados abruptamente (linhas após a chamada não executam).",
            "O bloco try/catch no main() intercepta o objeto por compatibilidade de tipo e retoma o controle normal após o catch."
        ],
        "pitfall": (
            "Capturar <code>Throwable</code> ou <code>Error</code> indiscriminadamente (<code>catch (Throwable t)</code>), engolindo falhas fatais da JVM como <code>OutOfMemoryError</code> como se fossem erros de negócio recuperáveis."
        ),
        "memoryDiagram": {
            "caption": "Call Stack durante o desempilhamento: metodoB lança exceção, metodoA é abortado e main captura.",
            "cells": [
                {"idx": 0, "addr": "Frame 2 (Topo)", "val": "metodoB() -> THROW", "tag": "Descartado no unwinding"},
                {"idx": 1, "addr": "Frame 1", "val": "metodoA() -> sem catch", "tag": "Descartado no unwinding"},
                {"idx": 2, "addr": "Frame 0 (Base)", "val": "main() -> catch(AIOOBE)", "tag": "Captura objeto e continua"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-4",
                "tabLabel": "Stack Unwinding",
                "badge": "1D • Call Stack",
                "title": "Propagação de exceção pela pilha de chamadas",
                "desc": "Acompanhe o empilhamento de frames e o desempilhamento abrupto até o catch no main.",
                "kind": "1d",
                "codeLines": [
                    "main() { try { metodoA(); }",
                    "metodoA() { metodoB(); }",
                    "metodoB() { int x = v[5]; } // throw AIOOBE",
                    "catch (ArrayIndexOutOfBoundsException e) { ... }"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"pilha": "[main]", "estado": "normal"},
                        "note": "main inicia bloco try e invoca metodoA().",
                        "cells": [
                            {"idx": 0, "addr": "Base", "label": "main", "val": "try ativo", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"pilha": "[main, metodoA]", "estado": "normal"},
                        "note": "Frame de metodoA empilhado; chama metodoB().",
                        "cells": [
                            {"idx": 0, "addr": "Base", "label": "main", "val": "try ativo", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Topo", "label": "metodoA", "val": "chamando B", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"pilha": "[main, metodoA, metodoB]", "excecao": "AIOOBE"},
                        "note": "v[5] falha e lança ArrayIndexOutOfBoundsException; metodoB e metodoA são desempilhados.",
                        "cells": [
                            {"idx": 0, "addr": "Base", "label": "main", "val": "try ativo", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Meio", "label": "metodoA", "val": "ABORTADO", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "Topo", "label": "metodoB", "val": "THROW AIOOBE", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"pilha": "[main]", "e": "Index 5 out of bounds"},
                        "note": "catch no main captura a exceção e impede o encerramento da JVM.",
                        "cells": [
                            {"idx": 0, "addr": "Topo", "label": "main", "val": "catch(e) executado", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-5-5",
        "num": "5.5",
        "title": "Exceções Checked vs. Unchecked (RuntimeException)",
        "pdfRef": "Caelum Cap. 11 (11.3-11.4, pp. 147-150); Javanotes Cap. 8 (8.3.1-8.3.4, pp. 409-417)",
        "summary": "Distinga exceções verificadas em tempo de compilação (checked) de exceções não verificadas (unchecked) derivadas de RuntimeException ou Error.",
        "conceptHtml": (
            "<p>O compilador Java impõe a regra <strong>Catch or Specify</strong> (trate com <code>try/catch</code> ou declare com <code>throws</code>) apenas para uma categoria específica de exceções:</p>"
            "<ul><li><strong>Checked Exceptions (Verificadas):</strong> Subclasses diretas de <code>Exception</code> que <em>não</em> herdam de <code>RuntimeException</code> (ex.: <code>IOException</code>, <code>SQLException</code>, <code>ParseException</code>). Representam falhas externas ou contingências recuperáveis que o programador é <strong>obrigado pelo compilador</strong> a tratar ou declarar com <code>throws</code>.</li>"
            "<li><strong>Unchecked Exceptions (Não Verificadas):</strong> Subclasses de <code>RuntimeException</code> (ex.: <code>NullPointerException</code>, <code>IllegalArgumentException</code>, <code>IndexOutOfBoundsException</code>, <code>ArithmeticException</code>) e de <code>Error</code>. O compilador <strong>não obriga</strong> <code>try/catch</code> nem <code>throws</code>, pois costumam indicar erros de lógica/programação ou violação de pré-condições evitáveis com <code>if</code>.</li></ul>"
        ),
        "language": "java",
        "code": """import java.io.FileReader;
import java.io.IOException;

public class CheckedVsUnchecked {
    // Unchecked: RuntimeException -> compilador NAO exige throws
    public static int dividir(int a, int b) {
        if (b == 0) {
            throw new IllegalArgumentException("Divisor nao pode ser zero");
        }
        return a / b;
    }

    // Checked: IOException -> compilador EXIGE try/catch OU throws na assinatura
    public static void abrirArquivo(String caminho) throws IOException {
        FileReader fr = new FileReader(caminho); // FileNotFoundException e Checked
        fr.close();
    }
}""",
        "logicSteps": [
            "Se uma exceção herda de RuntimeException (ou Error), é unchecked: compila sem try/catch ou throws.",
            "Se herda de Exception sem passar por RuntimeException (como IOException), é checked: o compilador rejeita o código se não houver catch ou throws.",
            "Boas práticas: use checked para falhas externas recuperáveis (disco/rede) e unchecked para bugs de contrato (argumento inválido, índice fora de faixa)."
        ],
        "pitfall": (
            "Confundir a hierarquia achando que <code>RuntimeException</code> não é subclasse de <code>Exception</code>. Ela <strong>é</strong> filha de <code>Exception</code>, mas recebe tratamento especial do compilador como raiz das exceções <em>unchecked</em>."
        ),
        "memoryDiagram": {
            "caption": "Árvore de herança de Throwable separando ramos Unchecked (Error, RuntimeException) de Checked (demais Exception).",
            "cells": [
                {"idx": 0, "addr": "Raiz", "val": "Throwable", "tag": "Superclasse de tudo lançável"},
                {"idx": 1, "addr": "Unchecked", "val": "Error / RuntimeException", "tag": "Sem obrigação no compilador"},
                {"idx": 2, "addr": "Checked", "val": "IOException / SQLException", "tag": "Exige try/catch ou throws"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-5",
                "tabLabel": "Compilador & Ramos",
                "badge": "1D • Verificação",
                "title": "Decisão do compilador para Checked vs. Unchecked",
                "desc": "Veja como o javac valida três métodos com diferentes tipos de exceção.",
                "kind": "1d",
                "codeLines": [
                    "void m1() { throw new IllegalArgumentException(); }",
                    "void m2() { throw new IOException(); } // ERRO!",
                    "void m3() throws IOException { throw new IOException(); }"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"tipo": "IllegalArgumentException", "compila": "SIM"},
                        "note": "Herda de RuntimeException (Unchecked): javac permite omitir throws.",
                        "cells": [
                            {"idx": 0, "addr": "m1()", "label": "Unchecked", "val": "COMPILA", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"tipo": "IOException", "compila": "NÃO"},
                        "note": "Checked sem try/catch e sem throws: erro 'unreported exception IOException'.",
                        "cells": [
                            {"idx": 0, "addr": "m1()", "label": "Unchecked", "val": "COMPILA", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "m2()", "label": "Checked", "val": "ERRO COMPIL.", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"tipo": "IOException", "compila": "SIM"},
                        "note": "Com throws IOException na assinatura, o chamador assume a responsabilidade.",
                        "cells": [
                            {"idx": 0, "addr": "m2()", "label": "Checked", "val": "ERRO COMPIL.", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "m3()", "label": "throws IOException", "val": "COMPILA", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-5-6",
        "num": "5.6",
        "title": "try, Múltiplos catch, finally e try-with-resources",
        "pdfRef": "Caelum Cap. 11 (11.6-11.10, pp. 151-157); Deitel Cap. 11 (11.3 & 11.6, pp. 386, 392)",
        "summary": "Domine a ordem de captura do mais específico ao mais genérico, a garantia de execução do bloco finally e o fechamento automático via AutoCloseable.",
        "conceptHtml": (
            "<p>Um bloco <code>try</code> pode ser seguido por múltiplos blocos <code>catch</code>. A JVM testa os blocos <code>catch</code> <strong>de cima para baixo</strong> e entra apenas no <strong>primeiro</strong> cujo tipo seja compatível (polimorfismo). Por isso, exceções <strong>mais específicas</strong> (subclasses) devem vir <em>antes</em> das mais genéricas (superclasses); inverter gera código inalcançável e erro de compilação.</p>"
            "<p><strong>Bloco <code>finally</code>:</strong> Executa <strong>sempre</strong> ao sair do <code>try/catch</code> — ocorra exceção ou não, e mesmo havendo <code>return</code> dentro do <code>try</code> ou <code>catch</code> (só não roda em <code>System.exit()</code> ou queda de energia/morte do processo). Serve para liberar conexões e arquivos.</p>"
            "<p><strong><code>try-with-resources</code> (Java 7+):</strong> Ao declarar recursos que implementam <code>AutoCloseable</code> entre parênteses <code>try (Scanner sc = ...)</code>, a própria JVM garante a chamada a <code>close()</code> em ordem inversa à abertura, evitando vazamentos e o problema de exceção mascarada no <code>finally</code>.</p>"
        ),
        "language": "java",
        "code": """import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;

public class TratamentoCompleto {
    public static int lerPrimeiraLinhaComoInt(String arq) {
        try (BufferedReader br = new BufferedReader(new FileReader(arq))) {
            String linha = br.readLine();
            return Integer.parseInt(linha.trim());
        } catch (NumberFormatException e) {
            System.out.println("Formato invalido: " + e.getMessage());
            return -1;
        } catch (IOException | NullPointerException e) { // multi-catch (Java 7+)
            System.out.println("Falha de leitura: " + e.getClass().getSimpleName());
            return -2;
        } finally {
            System.out.println("Bloco finally sempre executa.");
        }
    }
}""",
        "logicSteps": [
            "No try-with-resources, br.close() é invocado automaticamente assim que o bloco try termina (antes mesmo dos catch/finally explícitos).",
            "Os blocos catch seguem ordem do mais específico ao mais geral; o multi-catch (A | B) exige que A e B não tenham relação de herança entre si.",
            "O bloco finally executa mesmo após um return no try ou no catch, antes de o método efetivamente devolver o valor ao chamador."
        ],
        "pitfall": (
            "Colocar <code>catch (Exception e)</code> antes de <code>catch (NumberFormatException e)</code> (ou usar <code>catch (IOException | FileNotFoundException e)</code> no multi-catch, onde uma herda da outra): ambos causam erro de compilação por captura redundante/inalcançável."
        ),
        "memoryDiagram": {
            "caption": "Ordem garantida de execução no try-with-resources + catch + finally quando ocorre NumberFormatException.",
            "cells": [
                {"idx": 0, "addr": "Passo 1", "val": "try { parseInt }", "tag": "Lança NumberFormatException"},
                {"idx": 1, "addr": "Passo 2", "val": "br.close()", "tag": "Fechamento automático AutoCloseable"},
                {"idx": 2, "addr": "Passo 3", "val": "catch(NFE) -> finally", "tag": "Trata e roda finally antes do return -1"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-6",
                "tabLabel": "try / catch / finally",
                "badge": "1D • Fluxo",
                "title": "Ordem exata com return e finally",
                "desc": "Acompanhe o fluxo quando há return dentro do catch e um bloco finally presente.",
                "kind": "1d",
                "codeLines": [
                    "try { int x = Integer.parseInt(\"abc\"); return x; }",
                    "catch (NumberFormatException e) { log += \"C\"; return -1; }",
                    "finally { log += \"F\"; }"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"log": "\"\"", "excecao": "NumberFormatException"},
                        "note": "parseInt(\"abc\") falha e aborta o try antes do return x.",
                        "cells": [
                            {"idx": 0, "addr": "Fluxo", "label": "try", "val": "THROW NFE", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Var", "label": "log", "val": "\"\"", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"log": "\"C\"", "retornoPendente": "-1"},
                        "note": "catch captura NFE, concatena \"C\" e agenda retorno -1 (suspenso para rodar finally).",
                        "cells": [
                            {"idx": 0, "addr": "Fluxo", "label": "catch", "val": "return -1 pendente", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Var", "label": "log", "val": "\"C\"", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"log": "\"CF\"", "retornoFinal": "-1"},
                        "note": "finally executa obrigatoriamente (log=\"CF\") e então o método retorna -1.",
                        "cells": [
                            {"idx": 0, "addr": "Fluxo", "label": "finally", "val": "executado -> -1", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Var", "label": "log", "val": "\"CF\"", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-5-7",
        "num": "5.7",
        "title": "throw, throws e Exceções Próprias de Domínio",
        "pdfRef": "Caelum Cap. 11 (11.7-11.9, pp. 152-156); Deitel Cap. 11 (11.9, p. 399)",
        "summary": "Aprenda a lançar falhas explicitamente com throw, declarar propagação com throws e modelar exceções específicas do seu domínio de negócio.",
        "conceptHtml": (
            "<p>É muito comum confundir as duas palavras-chave:</p>"
            "<ul><li><strong><code>throw</code></strong> (verbo no singular, dentro do corpo do método): dispara efetivamente uma instância de exceção naquele instante (ex.: <code>throw new SaldoInsuficienteException(saldo, valor);</code>).</li>"
            "<li><strong><code>throws</code></strong> (na assinatura do método): avisa aos chamadores que aquele método <em>pode</em> propagar determinada(s) exceção(ões) sem capturá-la(s) internamente.</li></ul>"
            "<p><strong>Exceções de Domínio:</strong> Em vez de lançar <code>RuntimeException</code> ou <code>Exception</code> genérica, criamos classes próprias que estendem <code>Exception</code> (quando queremos forçar o tratamento pelo chamador) ou <code>RuntimeException</code> (para violações de regra de negócio/contrato sem poluir assinaturas). Essas classes carregam contexto rico (saldo atual, valor pedido, código de erro) e chamam <code>super(mensagem)</code>.</p>"
        ),
        "language": "java",
        "code": """public class SaldoInsuficienteException extends Exception {
    private final double saldoAtual;
    private final double valorTentado;

    public SaldoInsuficienteException(double saldoAtual, double valorTentado) {
        super(String.format("Saldo %.2f insuficiente para saque de %.2f", saldoAtual, valorTentado));
        this.saldoAtual = saldoAtual;
        this.valorTentado = valorTentado;
    }

    public double getSaldoAtual() { return saldoAtual; }
    public double getValorTentado() { return valorTentado; }
}

public class Conta {
    private double saldo;
    public Conta(double saldoInicial) { this.saldo = saldoInicial; }

    public void sacar(double valor) throws SaldoInsuficienteException {
        if (valor <= 0) {
            throw new IllegalArgumentException("Valor deve ser positivo");
        }
        if (valor > saldo) {
            throw new SaldoInsuficienteException(saldo, valor);
        }
        saldo -= valor;
    }
}""",
        "logicSteps": [
            "SaldoInsuficienteException herda de Exception (checked) e preserva os dados numéricos do erro em campos final.",
            "sacar() usa throw new IllegalArgumentException(...) para parâmetro inválido (unchecked) e throw new SaldoInsuficienteException(...) para regra de negócio (checked).",
            "Como SaldoInsuficienteException é checked, sacar() declara throws SaldoInsuficienteException em sua assinatura."
        ],
        "pitfall": (
            "Escrever <code>throw</code> na assinatura do método ou <code>throws</code> dentro do corpo do método, ou ainda esquecer de chamar <code>super(mensagem)</code> no construtor da exceção própria (fazendo <code>e.getMessage()</code> retornar <code>null</code>)."
        ),
        "memoryDiagram": {
            "caption": "Objeto SaldoInsuficienteException na Heap carrega a mensagem (via super) e metadados do domínio.",
            "cells": [
                {"idx": 0, "addr": "Heap 0x9100", "val": "detailMessage=\"Saldo 100.00...\"", "tag": "herdado de Throwable"},
                {"idx": 1, "addr": "Heap 0x9100+8", "val": "saldoAtual=100.0, valorTentado=250.0", "tag": "campos próprios da exceção"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-7",
                "tabLabel": "Exceção de Domínio",
                "badge": "1D • Negócio",
                "title": "Lançamento e captura de SaldoInsuficienteException",
                "desc": "Observe a preservação do invariante saldo >= 0 quando o saque excede o saldo disponível.",
                "kind": "1d",
                "codeLines": [
                    "Conta c = new Conta(100.0);",
                    "try { c.sacar(250.0); }",
                    "catch (SaldoInsuficienteException e) { faltou = e.getValorTentado() - e.getSaldoAtual(); }"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"c.saldo": "100.0"},
                        "note": "Conta criada na Heap com saldo inicial 100.0.",
                        "cells": [
                            {"idx": 0, "addr": "Heap c", "label": "saldo", "val": "100.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"c.saldo": "100.0", "valor": "250.0"},
                        "note": "250 > 100: sacar() lança SaldoInsuficienteException antes de subtrair o saldo.",
                        "cells": [
                            {"idx": 0, "addr": "Heap c", "label": "saldo", "val": "100.0 (intacto)", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Heap e", "label": "Exceção", "val": "100.0 vs 250.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"c.saldo": "100.0", "faltou": "150.0"},
                        "note": "Bloco catch extrai getters da exceção própria e calcula faltou = 150.0.",
                        "cells": [
                            {"idx": 0, "addr": "Heap c", "label": "saldo", "val": "100.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "faltou", "val": "150.0", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-5-8",
        "num": "5.8",
        "title": "Collections Framework: List, Set, Queue e Map",
        "pdfRef": "Caelum Cap. 16 (16.1-16.8, pp. 211-226); Deitel Cap. 16 (16.2-16.5, pp. 573-576)",
        "summary": "Conheça a arquitetura do pacote java.util: a família Collection (List, Set, Queue) e a hierarquia separada Map para pares chave-valor.",
        "conceptHtml": (
            "<p>O <strong>Java Collections Framework (JCF)</strong> fornece estruturas de dados reutilizáveis separadas em <em>interfaces</em> (contratos) e <em>implementações</em> (algoritmos e armazenamento):</p>"
            "<ul><li><strong><code>List&lt;E&gt;</code>:</strong> Sequência ordenada por índice (0..n-1) que <strong>permite duplicatas</strong> (ex.: <code>ArrayList</code>, <code>LinkedList</code>).</li>"
            "<li><strong><code>Set&lt;E&gt;</code>:</strong> Conjunto matemático que <strong>proíbe elementos duplicados</strong> (ex.: <code>HashSet</code>, <code>LinkedHashSet</code>, <code>TreeSet</code>).</li>"
            "<li><strong><code>Queue&lt;E&gt;</code> / <code>Deque&lt;E&gt;</code>:</strong> Fila FIFO ou fila dupla/pilha (ex.: <code>ArrayDeque</code>, <code>PriorityQueue</code>, <code>LinkedList</code>).</li>"
            "<li><strong><code>Map&lt;K, V&gt;</code>:</strong> Dicionário associativo chave → valor (chaves únicas). <strong>Atenção:</strong> <code>Map</code> <em>não</em> herda da interface <code>Collection</code>!</li></ul>"
        ),
        "language": "java",
        "code": """import java.util.*;

public class JcfVisaoGeral {
    public static void main(String[] args) {
        List<String> lista = new ArrayList<>();
        lista.add("Java");
        lista.add("Java"); // List aceita duplicata -> size 2

        Set<String> conjunto = new HashSet<>(lista); // Set deduplica -> size 1

        Queue<String> fila = new ArrayDeque<>();
        fila.offer("Req1");
        fila.offer("Req2");
        String primeiro = fila.poll(); // "Req1" (FIFO)

        Map<String, Integer> notas = new HashMap<>();
        notas.put("Ana", 9);
        notas.put("Ana", 10); // sobrescreve valor da chave "Ana"
    }
}""",
        "logicSteps": [
            "Collection<E> é superinterface de List, Set e Queue (e herda de Iterable<E>, habilitando for-each).",
            "Map<K, V> forma uma hierarquia própria porque cada entrada associa dois objetos (chave e valor), embora exponha visões como keySet(), values() e entrySet().",
            "Sempre declare variáveis pelo tipo da interface (List<String> x = new ArrayList<>()) para trocar implementações com baixo acoplamento."
        ],
        "pitfall": (
            "Achar que <code>Map&lt;K, V&gt;</code> estende <code>Collection</code> e tentar iterar diretamente com <code>for (var x : meuMap)</code>. Para iterar um mapa, use <code>meuMap.entrySet()</code>, <code>meuMap.keySet()</code> ou <code>meuMap.forEach((k, v) -&gt; ...)</code>."
        ),
        "memoryDiagram": {
            "caption": "Comparação entre as quatro famílias principais do JCF para as mesmas entradas.",
            "cells": [
                {"idx": 0, "addr": "List", "val": "[\"Java\", \"Java\"]", "tag": "Indexada, aceita duplicatas"},
                {"idx": 1, "addr": "Set", "val": "{\"Java\"}", "tag": "Sem duplicatas"},
                {"idx": 2, "addr": "Queue", "val": "poll() -> \"Req1\"", "tag": "Ordem FIFO"},
                {"idx": 3, "addr": "Map", "val": "{\"Ana\": 10}", "tag": "Chave única -> valor"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-8",
                "tabLabel": "List vs Set vs Map",
                "badge": "1D • Coleções",
                "title": "Comportamento de inserção em List, Set e Map",
                "desc": "Compare o tamanho e o conteúdo ao inserir chaves/elementos repetidos.",
                "kind": "1d",
                "codeLines": [
                    "lista.add(\"Java\"); lista.add(\"Java\");",
                    "Set<String> set = new HashSet<>(lista);",
                    "notas.put(\"Ana\", 9); notas.put(\"Ana\", 10);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"lista.size()": "2"},
                        "note": "List preserva todas as inserções por índice [0] e [1].",
                        "cells": [
                            {"idx": 0, "addr": "lista[0]", "label": "0", "val": "\"Java\"", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "lista[1]", "label": "1", "val": "\"Java\"", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"set.size()": "1"},
                        "note": "HashSet descarta a segunda cópia porque \"Java\".equals(\"Java\") é true.",
                        "cells": [
                            {"idx": 0, "addr": "set", "label": "único", "val": "\"Java\"", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"notas.size()": "1", "notas.get(\"Ana\")": "10"},
                        "note": "Map.put com chave já existente substitui o valor antigo (9 -> 10).",
                        "cells": [
                            {"idx": 0, "addr": "map", "label": "Ana", "val": "10 (antigo 9)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-5-9",
        "num": "5.9",
        "title": "ArrayList<T> vs. LinkedList<T> (Ponte Direta ED)",
        "pdfRef": "Caelum Cap. 16 (16.2-16.3, pp. 212-217); Deitel Cap. 16 (16.6, pp. 575-580)",
        "summary": "Conecte a teoria de Estrutura de Dados à prática em Java: compare vetor dinâmico contíguo (ArrayList) com lista duplamente encadeada (LinkedList).",
        "conceptHtml": (
            "<p>Ambas implementam <code>List&lt;T&gt;</code>, mas possuem representações físicas opostas na Heap — exatamente como estudado em ED I:</p>"
            "<ul><li><strong><code>ArrayList&lt;T&gt;</code>:</strong> Baseada em um <strong>array contíguo redimensionável</strong> (<code>Object[] elementData</code>). O acesso aleatório <code>get(i)</code> e <code>set(i, x)</code> custa <strong>O(1)</strong>; inserir no fim custa <strong>O(1) amortizado</strong> (dobra/cresce ~50% ao lotar); inserir ou remover no início/meio custa <strong>O(n)</strong> por causa do deslocamento de elementos (<code>System.arraycopy</code>). Excelente localidade de cache!</li>"
            "<li><strong><code>LinkedList&lt;T&gt;</code>:</strong> Baseada em <strong>nós duplamente encadeados</strong> (<code>Node { item, next, prev }</code>) espalhados na Heap, implementando também <code>Deque&lt;T&gt;</code>. Inserir/remover nas pontas (<code>addFirst</code>/<code>removeFirst</code>/<code>addLast</code>) custa <strong>O(1)</strong>, mas <code>get(i)</code> custa <strong>O(n)</strong> pois precisa caminhar pelos ponteiros (a partir do início ou fim mais próximo).</li></ul>"
        ),
        "language": "java",
        "code": """import java.util.*;

public class ComparativoListas {
    public static void main(String[] args) {
        List<Integer> arr = new ArrayList<>();
        arr.add(10);
        arr.add(20);
        arr.add(0, 5); // Desloca [10, 20] -> O(n)
        int x = arr.get(2); // Acesso direto -> O(1)

        LinkedList<Integer> link = new LinkedList<>();
        link.addFirst(5); // Religacao de ponteiros -> O(1)
        link.addLast(20); // O(1)
        int y = link.get(1); // Travessia de nos -> O(n)
    }
}""",
        "logicSteps": [
            "ArrayList implementa RandomAccess: loops indexados for (int i = 0; i < n; i++) list.get(i) são O(n) no ArrayList, mas viram O(n²) em LinkedList!",
            "Para percorrer qualquer List sem degradar LinkedList, use for-each ou Iterator (ambos O(n)).",
            "Na prática, ArrayList vence quase sempre por menor consumo de memória por elemento e melhor uso do cache da CPU; LinkedList/ArrayDeque brilham em filas."
        ],
        "pitfall": (
            "Percorrer uma <code>LinkedList</code> de 100.000 elementos usando <code>for (int i = 0; i &lt; lista.size(); i++) lista.get(i)</code>. Como cada <code>get(i)</code> é O(n), o laço inteiro explode para <strong>O(n²)</strong>!"
        ),
        "memoryDiagram": {
            "caption": "Heap: ArrayList mantém bloco contíguo de referências; LinkedList espalha nós com ponteiros prev/next.",
            "cells": [
                {"idx": 0, "addr": "ArrayList", "val": "[5 | 10 | 20 | _ ]", "tag": "get(i) O(1), add(0, x) O(n)"},
                {"idx": 1, "addr": "LinkedList", "val": "head <-> [5] <-> [20] <-> tail", "tag": "addFirst O(1), get(i) O(n)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-9",
                "tabLabel": "ArrayList vs LinkedList",
                "badge": "1D • Complexidade",
                "title": "Inserção no início e acesso por índice",
                "desc": "Compare o custo físico na Heap das duas implementações de List.",
                "kind": "1d",
                "codeLines": [
                    "arr = [10, 20]; arr.add(0, 5);",
                    "int x = arr.get(2);",
                    "link.addFirst(5); int y = link.get(1);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"custo_arr": "O(n) shift", "arr": "[5, 10, 20]"},
                        "note": "ArrayList copia 10 e 20 uma posição à direita para abrir o índice 0.",
                        "cells": [
                            {"idx": 0, "addr": "arr[0]", "label": "[0]", "val": "5", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "arr[1]", "label": "[1]", "val": "10 (movido)", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "arr[2]", "label": "[2]", "val": "20 (movido)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"x": "20", "custo_get": "O(1)"},
                        "note": "Acesso indexado arr.get(2) calcula base + 2 em tempo constante.",
                        "cells": [
                            {"idx": 0, "addr": "arr[0]", "label": "[0]", "val": "5", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "arr[1]", "label": "[1]", "val": "10", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "arr[2]", "label": "[2]", "val": "20 -> x", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"y": "20", "custo_addFirst": "O(1)", "custo_get": "O(n)"},
                        "note": "LinkedList insere nó na ponta em O(1), mas caminha nos ponteiros para ler índice 1.",
                        "cells": [
                            {"idx": 0, "addr": "Node A", "label": "first", "val": "5 -> next", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Node B", "label": "next", "val": "20 -> y", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-5-10",
        "num": "5.10",
        "title": "HashSet<T> e TreeSet<T>: Unicidade e equals + hashCode (Ponte ED)",
        "pdfRef": "Caelum Cap. 16 (16.7 & 16.13, pp. 224-225, 232); Javanotes Cap. 10 (10.2, pp. 504-512)",
        "summary": "Entenda como HashSet usa tabela hash com O(1) esperado (exigindo equals e hashCode consistentes) e como TreeSet usa Árvore Rubro-Negra com O(log n) ordenado.",
        "conceptHtml": (
            "<p>Conjuntos (<code>Set&lt;T&gt;</code>) garantem unicidade, mas usam estruturas internas bem diferentes:</p>"
            "<ul><li><strong><code>HashSet&lt;T&gt;</code>:</strong> Implementado internamente sobre um <code>HashMap</code> (tabela hash com buckets e encadeamento/árvore). Operações <code>add</code>, <code>contains</code> e <code>remove</code> têm tempo <strong>O(1) esperado</strong>, porém <strong>não garantem ordem</strong> de iteração.</li>"
            "<li><strong>Contrato <code>equals</code> + <code>hashCode</code>:</strong> Para localizar o bucket certo em O(1) e confirmar igualdade, vale a regra de ouro: <strong>se <code>a.equals(b)</code> é <code>true</code>, então <code>a.hashCode() == b.hashCode()</code> é obrigatório</strong>. Se você sobrescrever <code>equals</code> sem sobrescrever <code>hashCode</code>, dois objetos iguais irão para buckets diferentes e o <code>HashSet</code> aceitará duplicatas!</li>"
            "<li><strong><code>TreeSet&lt;T&gt;</code>:</strong> Implementado como <strong>Árvore Rubro-Negra</strong> (árvore binária de busca balanceada — ponte direta com ED!). Mantém os elementos <strong>sempre ordenados</strong> (via <code>Comparable</code> ou <code>Comparator</code>) com custo <strong>O(log n)</strong>.</li></ul>"
        ),
        "language": "java",
        "code": """import java.util.*;

public class Aluno {
    private final int ra;
    private final String nome;

    public Aluno(int ra, String nome) {
        this.ra = ra;
        this.nome = nome;
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof Aluno)) return false;
        Aluno outro = (Aluno) o;
        return this.ra == outro.ra;
    }

    @Override
    public int hashCode() {
        return Objects.hash(ra); // Consistente com equals!
    }
}""",
        "logicSteps": [
            "Ao chamar set.add(aluno), o HashSet calcula aluno.hashCode() para achar o bucket e depois compara com equals() apenas os ocupantes daquele bucket.",
            "Objetos distintos podem ter o mesmo hashCode (colisão), mas objetos iguais pelo equals() nunca podem ter hashCodes diferentes.",
            "TreeSet ignora hashCode e decide ordem e unicidade via compareTo/compare (onde retorno 0 significa elemento duplicado)."
        ],
        "pitfall": (
            "Inserir um objeto mutável em um <code>HashSet</code> (ou como chave de <code>HashMap</code>) e depois alterar um atributo usado no cálculo do <code>hashCode</code>: o objeto fica 'perdido' no bucket antigo e <code>contains()</code> / <code>remove()</code> passam a retornar <code>false</code>!"
        ),
        "memoryDiagram": {
            "caption": "HashSet direciona a1 e a2 (mesmo RA) para o mesmo bucket via hashCode() e bloqueia duplicata via equals().",
            "cells": [
                {"idx": 0, "addr": "Bucket 3", "val": "Aluno(ra=101, \"Ana\")", "tag": "hashCode(101) -> slot 3"},
                {"idx": 1, "addr": "a2 (ra=101)", "val": "a2.hashCode()==a1.hashCode() & a2.equals(a1)", "tag": "Rejeitado (já existe)"},
                {"idx": 2, "addr": "TreeSet", "val": "Rubro-Negra O(log n)", "tag": "Ordem crescente automática"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-10",
                "tabLabel": "Bucket + equals",
                "badge": "1D • Tabela Hash",
                "title": "Inserção em HashSet com contrato equals/hashCode",
                "desc": "Acompanhe o cálculo do bucket e a detecção de duplicata lógica.",
                "kind": "1d",
                "codeLines": [
                    "Set<Aluno> turma = new HashSet<>();",
                    "boolean r1 = turma.add(new Aluno(101, \"Ana\"));",
                    "boolean r2 = turma.add(new Aluno(101, \"Ana Maria\"));"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"turma.size()": "0"},
                        "note": "Tabela hash inicializada vazia.",
                        "cells": [
                            {"idx": 0, "addr": "Bucket 0", "label": "[0]", "val": "vazio", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Bucket 3", "label": "[3]", "val": "vazio", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"r1": "true", "turma.size()": "1", "bucket": "3"},
                        "note": "hashCode(101) mapeia para bucket 3; bucket vazio -> insere e retorna true.",
                        "cells": [
                            {"idx": 0, "addr": "Bucket 0", "label": "[0]", "val": "vazio", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Bucket 3", "label": "[3]", "val": "Aluno(101, Ana)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"r2": "false", "turma.size()": "1", "equals": "true"},
                        "note": "Mesmo ra=101 cai no bucket 3; equals() retorna true -> duplicata rejeitada (r2=false).",
                        "cells": [
                            {"idx": 0, "addr": "Bucket 0", "label": "[0]", "val": "vazio", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Bucket 3", "label": "[3]", "val": "Aluno(101, Ana) [mantido]", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-5-11",
        "num": "5.11",
        "title": "HashMap<K, V> e TreeMap<K, V>: Dicionários e Operações",
        "pdfRef": "Caelum Cap. 16 (16.11, pp. 230-231); Javanotes Cap. 10 (10.3, pp. 513-518)",
        "summary": "Armazene e recupere pares chave-valor em O(1) esperado com HashMap ou ordenados por chave em O(log n) com TreeMap, usando getOrDefault e entrySet.",
        "conceptHtml": (
            "<p>A interface <code>Map&lt;K, V&gt;</code> associa cada <strong>chave única <code>K</code></strong> a um <strong>valor <code>V</code></strong> (que pode repetir entre chaves diferentes).</p>"
            "<ul><li><strong><code>HashMap&lt;K, V&gt;</code>:</strong> Tabela hash para <code>put</code>, <code>get</code>, <code>containsKey</code> e <code>remove</code> em <strong>O(1) esperado</strong>; aceita uma chave <code>null</code> e valores <code>null</code>; ordem arbitrária. (Use <code>LinkedHashMap</code> se quiser preservar ordem de inserção).</li>"
            "<li><strong><code>TreeMap&lt;K, V&gt;</code>:</strong> Árvore Rubro-Negra ordenada pelas chaves <code>K</code> em <strong>O(log n)</strong>; não aceita chave <code>null</code> (pois precisa comparar chaves).</li></ul>"
            "<p><strong>Idiomas modernos úteis:</strong> <code>map.getOrDefault(chave, 0)</code> evita <code>NullPointerException</code> ao somar contadores, e <code>for (Map.Entry&lt;K, V&gt; par : map.entrySet())</code> percorre chave e valor juntos sem precisar fazer novo <code>map.get(k)</code>.</p>"
        ),
        "language": "java",
        "code": """import java.util.*;

public class FrequenciaPalavras {
    public static void main(String[] args) {
        String[] palavras = {"poo", "java", "poo", "map", "java", "poo"};
        Map<String, Integer> freq = new HashMap<>();

        for (String p : palavras) {
            freq.put(p, freq.getOrDefault(p, 0) + 1);
        }

        // Visao ordenada por chave usando TreeMap
        Map<String, Integer> ordenado = new TreeMap<>(freq);
        for (Map.Entry<String, Integer> e : ordenado.entrySet()) {
            System.out.println(e.getKey() + " -> " + e.getValue());
        }
    }
}""",
        "logicSteps": [
            "getOrDefault(p, 0) retorna o contador atual de p ou 0 caso p ainda não esteja no mapa.",
            "put(p, novoValor) insere o par se a chave for inédita ou substitui o valor antigo (retornando o valor anterior).",
            "new TreeMap<>(freq) constrói um dicionário ordenado alfabeticamente pelas chaves (java, map, poo)."
        ],
        "pitfall": (
            "Fazer <code>int qtd = map.get(chave);</code> sem checar se <code>map.get(chave)</code> retornou <code>null</code>: o <em>unboxing</em> automático de <code>Integer null</code> para <code>int</code> dispara <code>NullPointerException</code> em tempo de execução!"
        ),
        "memoryDiagram": {
            "caption": "HashMap acumula frequências em O(1) esperado; TreeMap ordena as chaves em Árvore Rubro-Negra.",
            "cells": [
                {"idx": 0, "addr": "HashMap", "val": "{poo=3, map=1, java=2}", "tag": "Ordem de hash (O(1))"},
                {"idx": 1, "addr": "TreeMap", "val": "{java=2, map=1, poo=3}", "tag": "Ordenado por chave (O(log n))"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-11",
                "tabLabel": "Contagem no Map",
                "badge": "1D • Dicionário",
                "title": "Construindo tabela de frequência com getOrDefault",
                "desc": "Acompanhe as atualizações das chaves \"poo\", \"java\" e \"map\" no HashMap.",
                "kind": "1d",
                "codeLines": [
                    "freq.put(\"poo\", freq.getOrDefault(\"poo\", 0) + 1);",
                    "freq.put(\"java\", freq.getOrDefault(\"java\", 0) + 1);",
                    "freq.put(\"poo\", freq.getOrDefault(\"poo\", 0) + 1);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"chave": "\"poo\"", "anterior": "0 (default)"},
                        "note": "\"poo\" não existia -> getOrDefault devolve 0 -> armazena \"poo\"=1.",
                        "cells": [
                            {"idx": 0, "addr": "Entry 0", "label": "poo", "val": "1", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"chave": "\"java\"", "anterior": "0 (default)"},
                        "note": "Insere nova chave \"java\"=1.",
                        "cells": [
                            {"idx": 0, "addr": "Entry 0", "label": "poo", "val": "1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Entry 1", "label": "java", "val": "1", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"chave": "\"poo\"", "anterior": "1"},
                        "note": "Chave \"poo\" já existe -> sobrescreve 1 por 2.",
                        "cells": [
                            {"idx": 0, "addr": "Entry 0", "label": "poo", "val": "2", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Entry 1", "label": "java", "val": "1", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-5-12",
        "num": "5.12",
        "title": "Generics (<T>): Segurança de Tipo e Classes Genéricas",
        "pdfRef": "Caelum Cap. 16 (16.3, p. 216); Deitel Cap. 20 (pp. 690-705); Javanotes Cap. 10 (10.1 & 10.5, pp. 493, 529)",
        "summary": "Elimine casts manuais e ClassCastException em tempo de execução parametrizando classes, interfaces e métodos com Generics (<T>) e wildcards limitados.",
        "conceptHtml": (
            "<p>Antes do Java 5, coleções armazenavam apenas <code>Object</code> (raw types), obrigando o programador a fazer <em>casts</em> manuais arriscados que só falhavam em execução com <code>ClassCastException</code>. Com <strong>Generics (<code>&lt;T&gt;</code>)</strong>, o tipo é verificado <strong>em tempo de compilação</strong> (<em>compile-time type safety</em>).</p>"
            "<p><strong>Diamond Operator (<code>&lt;&gt;</code>):</strong> Desde o Java 7, você escreve <code>Caixa&lt;String&gt; c = new Caixa&lt;&gt;();</code> e o compilador infere o parâmetro de tipo no lado direito.</p>"
            "<p><strong>Type Erasure e Limites:</strong> Em tempo de execução, a JVM apaga os parâmetros genéricos (<em>type erasure</em>), substituindo <code>T</code> por <code>Object</code> (ou pelo limite, como <code>Comparable</code> em <code>&lt;T extends Comparable&lt;T&gt;&gt;</code>). Por isso não se pode fazer <code>new T()</code> nem <code>new T[10]</code>. Além disso, Generics são <strong>invariantes</strong>: <code>List&lt;Integer&gt;</code> <em>não</em> é subtipo de <code>List&lt;Number&gt;</code>; para leitura flexível usamos wildcards <code>List&lt;? extends Number&gt;</code>.</p>"
        ),
        "language": "java",
        "code": """import java.util.*;

public class Caixa<T> {
    private T conteudo;

    public void guardar(T item) {
        this.conteudo = item;
    }

    public T abrir() {
        return conteudo;
    }

    public static <E extends Comparable<E>> E maior(E a, E b) {
        return (a.compareTo(b) >= 0) ? a : b;
    }

    public static double somar(List<? extends Number> nums) {
        double s = 0.0;
        for (Number n : nums) s += n.doubleValue();
        return s;
    }
}""",
        "logicSteps": [
            "Caixa<T> parametriza o tipo armazenado: Caixa<String> rejeita Integer ainda na compilação.",
            "<E extends Comparable<E>> restringe o método genérico apenas a tipos que possuem compareTo.",
            "List<? extends Number> aceita List<Integer> ou List<Double> para leitura segura (covariância limitada)."
        ],
        "pitfall": (
            "Tentar passar uma <code>List&lt;Integer&gt;</code> para um método que espera <code>List&lt;Number&gt;</code>, ou usar tipos primitivos como argumento genérico (<code>ArrayList&lt;int&gt;</code> não compila — use o wrapper <code>ArrayList&lt;Integer&gt;</code>)."
        ),
        "memoryDiagram": {
            "caption": "Em compilação, Caixa<String> garante segurança de tipo; no bytecode (Type Erasure), T vira Object com cast inserido pelo compilador.",
            "cells": [
                {"idx": 0, "addr": "Compile-time", "val": "Caixa<String> / Caixa<Integer>", "tag": "Bloqueia tipos incompatíveis"},
                {"idx": 1, "addr": "Runtime (JVM)", "val": "Caixa { Object conteudo }", "tag": "Type Erasure após compilação"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-12",
                "tabLabel": "Caixa<T> & Limites",
                "badge": "1D • Generics",
                "title": "Instanciação genérica e método com bound <E extends Comparable<E>>",
                "desc": "Acompanhe a verificação em compilação e execução da classe e método genéricos.",
                "kind": "1d",
                "codeLines": [
                    "Caixa<String> cs = new Caixa<>();",
                    "cs.guardar(\"ADS\"); String txt = cs.abrir();",
                    "Integer m = Caixa.maior(12, 30);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"cs": "Caixa<String>@3000", "conteudo": "null"},
                        "note": "Operador diamante <> infere String; criar cs.guardar(42) seria rejeitado pelo javac.",
                        "cells": [
                            {"idx": 0, "addr": "Heap 0x3000", "label": "cs.conteudo", "val": "null", "active": True, "ptrs": ["cs"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"cs.conteudo": "\"ADS\"", "txt": "\"ADS\""},
                        "note": "cs.abrir() retorna String diretamente sem cast explícito.",
                        "cells": [
                            {"idx": 0, "addr": "Heap 0x3000", "label": "cs.conteudo", "val": "\"ADS\"", "active": False, "ptrs": ["cs"]},
                            {"idx": 1, "addr": "Stack", "label": "txt", "val": "\"ADS\"", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"E": "Integer", "m": "30"},
                        "note": "Integer implementa Comparable<Integer>; 12.compareTo(30) < 0 -> retorna 30.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "m", "val": "30", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-5-13",
        "num": "5.13",
        "title": "Iterator<T> e Remoção Segura Durante Iteração",
        "pdfRef": "Caelum Cap. 16 (16.9-16.10, pp. 227-229); Deitel Cap. 16 (16.6, pp. 575-580)",
        "summary": "Entenda por que remover elementos dentro de um for-each lança ConcurrentModificationException e como usar Iterator.remove() ou removeIf() com segurança.",
        "conceptHtml": (
            "<p>O laço <em>for-each</em> (<code>for (T item : colecao)</code>) é apenas açúcar sintático gerado pelo compilador para um <code>Iterator&lt;T&gt;</code> oculto. Cada coleção mantém um contador interno de modificações estruturais chamado <code>modCount</code>.</p>"
            "<p><strong>Por que <code>list.remove(x)</code> dentro do <code>for-each</code> quebra?</strong> Ao chamar <code>list.remove(x)</code> diretamente na coleção, o <code>modCount</code> da lista muda, mas o <code>expectedModCount</code> do iterador oculto não é atualizado. Na próxima chamada a <code>next()</code>, o iterador detecta a divergência e lança <strong><code>ConcurrentModificationException</code></strong> (comportamento <em>fail-fast</em>).</p>"
            "<p><strong>Duas formas seguras de remover durante a travessia:</strong></p>"
            "<ol><li>Usar explicitamente <code>Iterator&lt;T&gt; it = colecao.iterator();</code> e chamar <strong><code>it.remove()</code></strong> após <code>it.next()</code> (único método que sincroniza <code>expectedModCount</code>).</li>"
            "<li>No Java 8+, usar <strong><code>colecao.removeIf(condicaoLambda)</code></strong>, que é mais limpo e evita deslocamentos quadráticos em <code>ArrayList</code>.</li></ol>"
        ),
        "language": "java",
        "code": """import java.util.*;

public class RemocaoSegura {
    public static void main(String[] args) {
        List<Integer> nums = new ArrayList<>(Arrays.asList(10, 15, 20, 25, 30));

        // ERRADO (lanca ConcurrentModificationException):
        // for (Integer n : nums) { if (n % 2 != 0) nums.remove(n); }

        // CORRETO com Iterator:
        Iterator<Integer> it = nums.iterator();
        while (it.hasNext()) {
            int n = it.next();
            if (n % 2 != 0) {
                it.remove(); // Remove o ultimo elemento retornado por next()
            }
        }
        // Alternativa Java 8+: nums.removeIf(n -> n % 2 != 0);
        System.out.println(nums); // [10, 20, 30]
    }
}""",
        "logicSteps": [
            "it.hasNext() verifica se ainda há elementos sem avançar o cursor.",
            "it.next() avança o cursor e retorna o elemento atual (lança NoSuchElementException se não houver mais).",
            "it.remove() remove da coleção o último item retornado por next() e atualiza expectedModCount, evitando ConcurrentModificationException."
        ],
        "pitfall": (
            "Chamar <code>it.remove()</code> antes de chamar <code>it.next()</code> (ou chamar <code>it.remove()</code> duas vezes seguidas sem um novo <code>it.next()</code>): isso dispara <code>IllegalStateException</code>. E jamais misture <code>for-each</code> com <code>lista.remove(...)</code>."
        ),
        "memoryDiagram": {
            "caption": "Iterator mantém cursor e expectedModCount sincronizados com modCount da ArrayList quando usa it.remove().",
            "cells": [
                {"idx": 0, "addr": "Antes", "val": "[10, 15, 20, 25, 30]", "tag": "modCount=0, expected=0"},
                {"idx": 1, "addr": "it.remove(15)", "val": "[10, 20, 25, 30]", "tag": "modCount=1, expected=1 (OK)"},
                {"idx": 2, "addr": "nums.remove()", "val": "modCount != expected", "tag": "ConcurrentModificationException!"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-13",
                "tabLabel": "Iterator.remove()",
                "badge": "1D • Fail-Fast",
                "title": "Remoção segura de ímpares com Iterator<Integer>",
                "desc": "Observe o cursor, modCount e expectedModCount mantendo sincronia a cada remoção.",
                "kind": "1d",
                "codeLines": [
                    "nums = [10, 15, 20]; it = nums.iterator();",
                    "n = it.next(); // 10 (par -> mantem)",
                    "n = it.next(); // 15 (impar -> it.remove())",
                    "n = it.next(); // 20 (par -> fim)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"cursor": "0", "modCount": "0", "expected": "0"},
                        "note": "Iterador posicionado antes do primeiro elemento.",
                        "cells": [
                            {"idx": 0, "addr": "[0]", "label": "0", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "[1]", "label": "1", "val": "15", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "[2]", "label": "2", "val": "20", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"n": "10", "cursor": "1", "modCount": "0"},
                        "note": "10 é par, permanece na lista; cursor avança para 1.",
                        "cells": [
                            {"idx": 0, "addr": "[0]", "label": "0", "val": "10", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "[1]", "label": "1", "val": "15", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "[2]", "label": "2", "val": "20", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"n": "15", "cursor": "1", "modCount": "1", "expected": "1"},
                        "note": "it.remove() apaga 15, recua cursor para 1 e iguala expectedModCount = modCount = 1.",
                        "cells": [
                            {"idx": 0, "addr": "[0]", "label": "0", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "[1]", "label": "1", "val": "20 (deslocado)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"n": "20", "hasNext": "false", "nums": "[10, 20]"},
                        "note": "Último next() lê 20 sem lançar ConcurrentModificationException; laço encerra.",
                        "cells": [
                            {"idx": 0, "addr": "[0]", "label": "0", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "[1]", "label": "1", "val": "20", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-5-14",
        "num": "5.14",
        "title": "Interfaces Funcionais e Lambdas Básicas",
        "pdfRef": "Deitel Cap. 17 (17.1-17.2, pp. 607-610); Javanotes Cap. 5 (5.8.4, p. 258)",
        "summary": "Substitua classes anônimas verbosas por expressões lambda concisas implementando interfaces funcionais (@FunctionalInterface) como Predicate, Function e Consumer.",
        "conceptHtml": (
            "<p>Uma <strong>interface funcional</strong> é qualquer interface que possui <strong>exatamente um método abstrato</strong> (SAM — <em>Single Abstract Method</em>), podendo conter outros métodos <code>default</code> ou <code>static</code>. A anotação <code>@FunctionalInterface</code> pede ao compilador que garanta essa regra.</p>"
            "<p>Uma <strong>expressão lambda</strong> fornece uma implementação compacta do método abstrato na forma <code>(parâmetros) -&gt; corpo</code>, evitando classes anônimas prolixas:</p>"
            "<ul><li><strong><code>Predicate&lt;T&gt;</code>:</strong> <code>boolean test(T t)</code> — testa condições (ex.: <code>n -&gt; n &gt; 10</code>).</li>"
            "<li><strong><code>Function&lt;T, R&gt;</code>:</strong> <code>R apply(T t)</code> — transforma <code>T</code> em <code>R</code> (ex.: <code>s -&gt; s.length()</code>).</li>"
            "<li><strong><code>Consumer&lt;T&gt;</code>:</strong> <code>void accept(T t)</code> — consome/imprime sem retornar valor (ex.: <code>System.out::println</code>).</li>"
            "<li><strong><code>Comparator&lt;T&gt;</code> e <code>Runnable</code>:</strong> também são interfaces funcionais!</li></ul>"
        ),
        "language": "java",
        "code": """import java.util.*;
import java.util.function.*;

@FunctionalInterface
interface RegraDesconto {
    double aplicar(double preco);
}

public class LambdasDemo {
    public static void main(String[] args) {
        RegraDesconto blackFriday = preco -> preco * 0.80;
        System.out.println(blackFriday.aplicar(100.0)); // 80.0

        Predicate<String> longa = s -> s.length() > 4;
        Function<String, Integer> tamanho = String::length; // Method reference
        Consumer<String> exibir = s -> System.out.println("Item: " + s);

        List<String> nomes = Arrays.asList("Ana", "Carlos", "Bia");
        nomes.forEach(n -> {
            if (longa.test(n)) exibir.accept(n + " (" + tamanho.apply(n) + ")");
        });
    }
}""",
        "logicSteps": [
            "O tipo da lambda é inferido pelo contexto (target typing): a interface funcional esperada determina os tipos dos parâmetros e do retorno.",
            "Variáveis locais capturadas de fora da lambda devem ser final ou efetivamente final (não podem ser reatribuídas).",
            "Referências a método (String::length, System.out::println) são atalhos quando a lambda apenas repassa argumentos a um método existente."
        ],
        "pitfall": (
            "Tentar modificar uma variável local externa dentro de uma lambda (ex.: <code>int soma = 0; lista.forEach(x -&gt; soma += x);</code>): gera erro de compilação porque variáveis locais capturadas precisam ser <em>efetivamente finais</em>."
        ),
        "memoryDiagram": {
            "caption": "Interfaces funcionais padrão do pacote java.util.function e assinatura de seus métodos únicos.",
            "cells": [
                {"idx": 0, "addr": "Predicate<T>", "val": "T -> boolean", "tag": "test(t)"},
                {"idx": 1, "addr": "Function<T,R>", "val": "T -> R", "tag": "apply(t)"},
                {"idx": 2, "addr": "Consumer<T>", "val": "T -> void", "tag": "accept(t)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-14",
                "tabLabel": "Pipeline Funcional",
                "badge": "1D • Lambda",
                "title": "Execução de Predicate, Function e RegraDesconto",
                "desc": "Veja o fluxo de avaliação das interfaces funcionais sobre elementos da lista.",
                "kind": "1d",
                "codeLines": [
                    "RegraDesconto desc = p -> p * 0.8;",
                    "double v = desc.aplicar(100.0);",
                    "Predicate<String> longa = s -> s.length() > 4;",
                    "boolean b1 = longa.test(\"Ana\"); boolean b2 = longa.test(\"Carlos\");"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"desc": "lambda(p -> p * 0.8)"},
                        "note": "Instancia implementação funcional de RegraDesconto.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "desc", "val": "p -> p * 0.8", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"p": "100.0", "v": "80.0"},
                        "note": "Invoca aplicar(100.0) e obtém 80.0.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "v", "val": "80.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"b1": "false", "b2": "true"},
                        "note": "\"Ana\".length()==3 (false); \"Carlos\".length()==6 > 4 (true).",
                        "cells": [
                            {"idx": 0, "addr": "test(\"Ana\")", "label": "b1", "val": "false", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "test(\"Carlos\")", "label": "b2", "val": "true", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-5-15",
        "num": "5.15",
        "title": "Introdução à API Stream (filter, map, collect)",
        "pdfRef": "Deitel Cap. 17 (17.3-17.6, pp. 611-626)",
        "summary": "Processe coleções de forma declarativa com pipelines de Stream compostos por operações intermediárias preguiçosas (filter, map, sorted) e operações terminais (collect, count, sum).",
        "conceptHtml": (
            "<p>Introduzida no Java 8 (<code>java.util.stream</code>), uma <strong><code>Stream&lt;T&gt;</code></strong> representa um fluxo de elementos para processamento declarativo (estilo SQL/funcional), <strong>sem modificar a coleção de origem</strong>.</p>"
            "<p>Todo pipeline de Stream possui três etapas:</p>"
            "<ol><li><strong>Fonte:</strong> <code>colecao.stream()</code> ou <code>Arrays.stream(vetor)</code>.</li>"
            "<li><strong>Operações intermediárias (preguiçosas / <em>lazy</em>):</strong> Retornam outra <code>Stream</code> e não processam nada até existir uma operação terminal. Ex.: <code>filter(Predicate)</code>, <code>map(Function)</code>, <code>sorted()</code>, <code>distinct()</code>.</li>"
            "<li><strong>Operação terminal (ansiosa / <em>eager</em>):</strong> Dispara a execução do pipeline e produz um resultado ou efeito colateral, fechando a Stream. Ex.: <code>collect(Collectors.toList())</code>, <code>count()</code>, <code>forEach(...)</code>, <code>mapToDouble(...).sum()</code>.</li></ol>"
        ),
        "language": "java",
        "code": """import java.util.*;
import java.util.stream.Collectors;

public class StreamDemo {
    public static void main(String[] args) {
        List<Integer> notas = Arrays.asList(5, 8, 9, 4, 10);

        List<Integer> aprovadasDobradas = notas.stream()
            .filter(n -> n >= 7)          // intermediaria: [8, 9, 10]
            .map(n -> n * 2)              // intermediaria: [16, 18, 20]
            .sorted()                     // intermediaria
            .collect(Collectors.toList()); // terminal

        long qtdAprovados = notas.stream().filter(n -> n >= 7).count();
        System.out.println(aprovadasDobradas + " | qtd=" + qtdAprovados);
    }
}""",
        "logicSteps": [
            "filter() recebe um Predicate e deixa passar apenas os elementos que retornam true.",
            "map() recebe uma Function e transforma cada elemento (podendo inclusive mudar o tipo, ex.: Produto -> String).",
            "Uma Stream não pode ser reutilizada após uma operação terminal; para processar novamente, abra outra colecao.stream()."
        ],
        "pitfall": (
            "Escrever um pipeline apenas com operações intermediárias (<code>lista.stream().filter(...).map(...)</code>) esquecendo a operação terminal (como <code>collect</code> ou <code>forEach</code>): por avaliação preguiçosa (<em>lazy</em>), nada é executado! Além disso, tentar reutilizar a mesma instância de <code>Stream</code> após um <code>collect</code> lança <code>IllegalStateException</code>."
        ),
        "memoryDiagram": {
            "caption": "Pipeline declarativo preserva a lista original notas e gera uma nova lista coletada.",
            "cells": [
                {"idx": 0, "addr": "Fonte", "val": "[5, 8, 9, 4, 10]", "tag": "Lista original intacta"},
                {"idx": 1, "addr": "filter(>=7)", "val": "8 -> 9 -> 10", "tag": "Operação intermediária (lazy)"},
                {"idx": 2, "addr": "map(*2) + collect", "val": "[16, 18, 20]", "tag": "Operação terminal gera nova List"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-5-15",
                "tabLabel": "Pipeline Stream",
                "badge": "1D • Stream",
                "title": "Execução elemento a elemento até collect(toList())",
                "desc": "Acompanhe filter(n >= 7), map(n * 2) e coleta final preservando notas.",
                "kind": "1d",
                "codeLines": [
                    "Stream<Integer> s1 = notas.stream().filter(n -> n >= 7);",
                    "Stream<Integer> s2 = s1.map(n -> n * 2);",
                    "List<Integer> res = s2.collect(Collectors.toList());"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"estado": "lazy (aguardando terminal)", "notas": "[5, 8, 9, 4, 10]"},
                        "note": "filter() apenas monta o estágio no pipeline; nenhum elemento foi testado ainda.",
                        "cells": [
                            {"idx": 0, "addr": "Pipeline", "label": "s1", "val": "filter(n>=7) [lazy]", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"estado": "lazy (aguardando terminal)"},
                        "note": "map() encadeia a transformação n * 2 após o filtro.",
                        "cells": [
                            {"idx": 0, "addr": "Pipeline", "label": "s2", "val": "filter -> map(*2) [lazy]", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"res": "[16, 18, 20]", "notas": "[5, 8, 9, 4, 10]"},
                        "note": "collect() dispara o pipeline: 5 e 4 são descartados; 8->16, 9->18, 10->20 são coletados.",
                        "cells": [
                            {"idx": 0, "addr": "Saída", "label": "res", "val": "[16, 18, 20]", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "Original", "label": "notas", "val": "[5, 8, 9, 4, 10]", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQ_POO5 = [
    {
        "id": "poo-ic-q1",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.1 Interfaces em Java",
        "level": "Básico",
        "title": "Múltiplas implementações e contratos puros",
        "stem": "Em Java, qual afirmação descreve corretamente o relacionamento entre classes e interfaces?",
        "code": "",
        "options": [
            "Uma classe pode estender apenas uma superclasse (extends), mas pode implementar várias interfaces separadas por vírgula (implements).",
            "Uma interface pode ser instanciada diretamente com new MinhaInterface() sem corpo algum.",
            "Atributos declarados dentro de uma interface são variáveis de instância mutáveis por padrão.",
            "Métodos implementados a partir de uma interface podem ter visibilidade private na classe concreta.",
            "Uma classe que implementa uma interface é proibida de declarar construtores próprios."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: Java adota herança simples de classes, mas permite múltiplas assinaturas de contratos via implements A, B.",
        "steps": [
            "Uma classe só pode ter uma superclasse direta com extends, evitando ambiguidades de estado.",
            "Com implements, a classe assume vários contratos comportamentais simultaneamente."
        ],
        "optionExplanations": [
            "Correta: herança simples de classe e múltipla implementação de interfaces.",
            "Incorreta: não se instancia interface diretamente (exceto via classe anônima ou lambda).",
            "Incorreta: atributos em interfaces são implicitamente public static final (constantes).",
            "Incorreta: métodos de interface são public; a classe não pode restringir para private.",
            "Incorreta: classes que implementam interfaces possuem construtores normalmente."
        ],
        "solutionCode": "public class Pix implements Pagavel, Rastreavel { /* ... */ }"
    },
    {
        "id": "poo-ic-q2",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.1 Interfaces em Java",
        "level": "Intermediário",
        "title": "Erro de visibilidade ao implementar método de interface",
        "stem": "Considere a interface `Imprimivel` e a classe `Relatorio`. O que ocorre ao compilar o código abaixo?",
        "code": "interface Imprimivel {\n    void imprimir();\n}\nclass Relatorio implements Imprimivel {\n    void imprimir() {\n        System.out.println(\"OK\");\n    }\n}",
        "options": [
            "Compila e imprime OK normalmente.",
            "Compila, mas lança IllegalAccessException em execução.",
            "Não compila, pois imprimir() em Relatorio tem visibilidade de pacote, mais restritiva que public na interface.",
            "Não compila porque a interface não usou a palavra abstract explicitamente.",
            "Compila apenas se Relatorio for declarada como abstract."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: todo método abstrato de interface é implicitamente public; omitir public na classe viola a regra de visibilidade na sobrescrita.",
        "steps": [
            "Na interface Imprimivel, void imprimir() equivale a public abstract void imprimir().",
            "Em Relatorio, void imprimir() sem modificador assume acesso package-private (mais fraco que public), causando erro de compilação."
        ],
        "optionExplanations": [
            "Incorreta: há erro de compilação por redução de privilégio de acesso.",
            "Incorreta: o erro é detectado pelo javac antes da execução.",
            "Correta: é obrigatório declarar public void imprimir() na classe implementadora.",
            "Incorreta: abstract é implícito em métodos sem corpo de interfaces.",
            "Incorreta: mesmo sendo abstract, sobrescrever reduzindo visibilidade continua proibido."
        ],
        "solutionCode": "public void imprimir() { System.out.println(\"OK\"); }"
    },
    {
        "id": "poo-ic-q3",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.2 Interfaces como Tipos e default",
        "level": "Intermediário",
        "title": "Métodos default e static em interfaces (Java 8+)",
        "stem": "Qual afirmação sobre métodos `default` e `static` definidos em uma interface Java 8+ está correta?",
        "code": "",
        "options": [
            "Métodos default não podem chamar métodos abstratos da própria interface.",
            "Classes implementadoras podem herdar o método default diretamente ou sobrescrevê-lo com @Override; já métodos static da interface devem ser chamados via NomeDaInterface.metodo().",
            "Se duas interfaces implementadas tiverem o mesmo método default, a JVM escolhe aleatoriamente um deles.",
            "Métodos default permitem declarar novos atributos de instância na interface.",
            "Métodos static em interfaces tornam-se automaticamente métodos de instância nas classes filhas."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: métodos default oferecem implementação herdável/sobrescrevível; métodos static pertencem exclusivamente à interface.",
        "steps": [
            "Métodos default foram criados para evoluir interfaces sem quebrar implementações antigas.",
            "Métodos static em interfaces não são herdados pelas classes implementadoras."
        ],
        "optionExplanations": [
            "Incorreta: um método default frequentemente chama métodos abstratos da própria interface (Template).",
            "Correta: descreve exatamente o comportamento de default e static em interfaces.",
            "Incorreta: em conflito diamante, o compilador exige que a classe sobrescreva o método para desambiguar.",
            "Incorreta: interfaces continuam sem atributos de instância.",
            "Incorreta: métodos static não são herdados por instância nem pela subclasse."
        ],
        "solutionCode": "default double dobrar() { return valor() * 2; }"
    },
    {
        "id": "poo-ic-q4",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.2 Interfaces como Tipos e default",
        "level": "Básico",
        "title": "Programação voltada à interface e baixo acoplamento",
        "stem": "Um método possui a assinatura `public void processar(Notificador n)`, onde `Notificador` é uma interface implementada por `EmailNotificador` e `SmsNotificador`. Qual é o principal benefício arquitetural dessa escolha?",
        "code": "",
        "options": [
            "Impedir que novas classes implementem Notificador no futuro.",
            "Permitir que processar() acesse diretamente os campos private de EmailNotificador.",
            "Obrigar que EmailNotificador e SmsNotificador herdem de uma mesma superclasse concreta.",
            "Eliminar a necessidade de ligação dinâmica na JVM.",
            "Desacoplar o método processar() das classes concretas, permitindo adicionar novos canais (ex.: PushNotificador) sem alterar seu código."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: depender da abstração (interface) em vez de classes concretas reduz acoplamento e facilita extensibilidade.",
        "steps": [
            "O parâmetro aceita qualquer objeto que cumpra o contrato Notificador.",
            "Novas implementações funcionam imediatamente sem modificar o código cliente."
        ],
        "optionExplanations": [
            "Incorreta: exatamente o oposto — facilita novas implementações.",
            "Incorreta: a interface não expõe campos privados das classes concretas.",
            "Incorreta: as implementações podem estar em hierarquias completamente distintas.",
            "Incorreta: a chamada pelo tipo da interface usa despacho dinâmico em tempo de execução.",
            "Correta: programação para a interface garante baixo acoplamento."
        ],
        "solutionCode": "public void processar(Notificador n) { n.enviar(\"Alerta\"); }"
    },
    {
        "id": "poo-ic-q5",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.3 Comparable e Comparator",
        "level": "Intermediário",
        "title": "Semântica de retorno em compareTo",
        "stem": "Uma classe `Tarefa` implementa `Comparable<Tarefa>` ordenando da menor prioridade numérica para a maior (ex.: prioridade 1 vem antes de prioridade 5). Qual implementação de `compareTo` é segura contra overflow?",
        "code": "",
        "options": [
            "return this.prioridade + outra.prioridade;",
            "return outra.prioridade - this.prioridade;",
            "return (this.prioridade == outra.prioridade) ? 1 : 0;",
            "return Integer.compare(this.prioridade, outra.prioridade);",
            "return this.prioridade > outra.prioridade ? -1 : 1;"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: Integer.compare(a, b) retorna <0 se a<b, 0 se a==b e >0 se a>b, sem risco de overflow aritmético.",
        "steps": [
            "Ordem crescente exige retorno negativo quando this < outra e positivo quando this > outra.",
            "Integer.compare trata todos os valores de int (incluindo extremos) com segurança."
        ],
        "optionExplanations": [
            "Incorreta: soma não define relação de ordem.",
            "Incorreta: outra - this inverteria para ordem decrescente e ainda sofreria overflow.",
            "Incorreta: viola a antissimetria retornando 1 para iguais e 0 para diferentes.",
            "Correta: Integer.compare é a forma idiomática e segura em Java.",
            "Incorreta: inverte a ordem (decrescente) e nunca retorna 0 em empate."
        ],
        "solutionCode": "@Override public int compareTo(Tarefa o) { return Integer.compare(this.prioridade, o.prioridade); }"
    },
    {
        "id": "poo-ic-q6",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.3 Comparable e Comparator",
        "level": "Avançado",
        "title": "Desempate composto com Comparator",
        "stem": "Dada uma `List<Aluno> alunos`, deseja-se ordenar primeiro pela **maior nota** (decrescente) e, em caso de empate, pelo **nome em ordem alfabética crescente**. Qual expressão Java 8+ atende exatamente a esse critério?",
        "code": "",
        "options": [
            "alunos.sort(Comparator.comparingDouble(Aluno::getNota).reversed().thenComparing(Aluno::getNome));",
            "alunos.sort(Comparator.comparingDouble(Aluno::getNota).thenComparing(Aluno::getNome).reversed());",
            "Collections.sort(alunos, Comparator.comparing(Aluno::getNome));",
            "alunos.sort((a, b) -> Double.compare(a.getNota(), b.getNota()));",
            "alunos.sort(Comparator.reverseOrder());"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: reversed() após comparingDouble(nota) inverte só a nota; thenComparing(nome) mantém o desempate alfabético crescente.",
        "steps": [
            "comparingDouble(Aluno::getNota).reversed() ordena nota do maior para o menor.",
            "thenComparing(Aluno::getNome) desempata em ordem natural crescente de String."
        ],
        "optionExplanations": [
            "Correta: aplica reversed() apenas ao primeiro comparador e encadeia o nome crescente.",
            "Incorreta: chamar reversed() no final inverte também o nome (ficando Z->A).",
            "Incorreta: ordena apenas por nome, ignorando a nota.",
            "Incorreta: ordena nota crescente e não trata empate por nome.",
            "Incorreta: inverte apenas a ordem natural (Comparable), sem compor os dois critérios."
        ],
        "solutionCode": "alunos.sort(Comparator.comparingDouble(Aluno::getNota).reversed().thenComparing(Aluno::getNome));"
    },
    {
        "id": "poo-ic-q7",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.4 Família Throwable e Pilha",
        "level": "Básico",
        "title": "Hierarquia Throwable: Error vs. Exception",
        "stem": "Na hierarquia padrão `java.lang.Throwable`, qual é a diferença fundamental entre a ramificação `Error` e a ramificação `Exception`?",
        "code": "",
        "options": [
            "Error representa erros de sintaxe corrigidos automaticamente pela JVM; Exception é apenas para banco de dados.",
            "Exception não herda de Throwable, enquanto Error herda diretamente de Object.",
            "Error indica problemas graves da JVM (como OutOfMemoryError) dos quais a aplicação normalmente não deve tentar se recuperar; Exception modela falhas tratáveis pela aplicação.",
            "Apenas subclasses de Error podem ser lançadas com a palavra-chave throw.",
            "Subclasses de Error são obrigatoriamente checked e exigem declaração throws em todo método."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: Throwable divide-se em Error (falhas graves de ambiente/JVM) e Exception (condições recuperáveis da aplicação).",
        "steps": [
            "Tanto Error quanto Exception estendem Throwable.",
            "Error é unchecked e sinaliza falhas de infraestrutura; Exception abriga exceções checked e unchecked."
        ],
        "optionExplanations": [
            "Incorreta: erros de sintaxe impedem a compilação; Error ocorre em tempo de execução.",
            "Incorreta: tanto Error quanto Exception herdam de Throwable.",
            "Correta: distinção clássica segundo Caelum e Deitel.",
            "Incorreta: qualquer Throwable pode ser lançado, mas aplicações lançam subclasses de Exception.",
            "Incorreta: Error é unchecked (não exige throws)."
        ],
        "solutionCode": "// Throwable -> { Error (JVM), Exception -> { RuntimeException, IOException, ... } }"
    },
    {
        "id": "poo-ic-q8",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.4 Família Throwable e Pilha",
        "level": "Intermediário",
        "title": "Propagação na Call Stack (Stack Unwinding)",
        "stem": "No programa abaixo, `main` chama `a()`, que chama `b()`. Qual será a saída exata no console?",
        "code": "static void b() {\n    System.out.print(\"1 \");\n    int x = 10 / 0;\n    System.out.print(\"2 \");\n}\nstatic void a() {\n    b();\n    System.out.print(\"3 \");\n}\npublic static void main(String[] args) {\n    try {\n        a();\n    } catch (ArithmeticException e) {\n        System.out.print(\"4\");\n    }\n}",
        "options": [
            "1 2 3 4",
            "1 4",
            "1 3 4",
            "4",
            "1 2 4"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: imprime '1 ', a divisão por zero aborta b() e a() durante o unwinding e o catch no main imprime '4'.",
        "steps": [
            "b() imprime '1 ' antes de 10 / 0 lançar ArithmeticException.",
            "Como nem b() nem a() capturam, '2 ' e '3 ' nunca executam; o catch no main imprime '4'."
        ],
        "optionExplanations": [
            "Incorreta: '2 ' e '3 ' são pulados pelo desempilhamento.",
            "Correta: saída exata é '1 4'.",
            "Incorreta: '3 ' não executa porque a() é desempilhado antes de retornar normalmente.",
            "Incorreta: '1 ' foi impresso antes do lançamento da exceção.",
            "Incorreta: '2 ' está após a linha da exceção."
        ],
        "solutionCode": "// Saida: 1 4"
    },
    {
        "id": "poo-ic-q9",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.5 Checked vs. Unchecked",
        "level": "Básico",
        "title": "Regra Catch or Specify do compilador",
        "stem": "Qual das exceções abaixo é **Checked** (isto é, o compilador Java exige que seja tratada com `try/catch` ou declarada com `throws` na assinatura do método)?",
        "code": "",
        "options": [
            "NullPointerException",
            "IllegalArgumentException",
            "ArrayIndexOutOfBoundsException",
            "ArithmeticException",
            "IOException"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: IOException estende Exception diretamente (sem passar por RuntimeException), sendo portanto Checked.",
        "steps": [
            "NullPointerException, IllegalArgumentException, ArrayIndexOutOfBoundsException e ArithmeticException herdam de RuntimeException (unchecked).",
            "IOException é checked e obriga tratamento ou propagação explícita."
        ],
        "optionExplanations": [
            "Incorreta: NullPointerException é RuntimeException (unchecked).",
            "Incorreta: IllegalArgumentException é RuntimeException (unchecked).",
            "Incorreta: ArrayIndexOutOfBoundsException é RuntimeException (unchecked).",
            "Incorreta: ArithmeticException é RuntimeException (unchecked).",
            "Correta: IOException é uma clássica exceção checked."
        ],
        "solutionCode": "public void ler() throws IOException { /* ... */ }"
    },
    {
        "id": "poo-ic-q10",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.5 Checked vs. Unchecked",
        "level": "Intermediário",
        "title": "Herança de RuntimeException vs. Exception",
        "stem": "Um desenvolvedor cria `class LimiteExcedidoException extends RuntimeException`. O que acontece quando um método faz `throw new LimiteExcedidoException();` sem declarar `throws` na assinatura e sem bloco `try/catch`?",
        "code": "",
        "options": [
            "Não compila, pois toda exceção customizada criada pelo usuário é checked.",
            "Não compila a menos que a classe implemente AutoCloseable.",
            "Compila, mas a JVM ignora o throw silenciosamente sem interromper o método.",
            "Compila normalmente, porque subclasses de RuntimeException são unchecked; se não for capturada em execução, propagará pela pilha até encerrar a thread.",
            "Compila apenas se estiver dentro de um bloco finally."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: estender RuntimeException torna a exceção própria unchecked, dispensando throws obrigatório no compilador, mas ela continua sendo lançada normalmente.",
        "steps": [
            "O compilador verifica apenas se a classe estende Exception sem estender RuntimeException.",
            "Exceções unchecked continuam interrompendo o fluxo e propagando normalmente na Call Stack."
        ],
        "optionExplanations": [
            "Incorreta: exceções customizadas podem ser checked (extends Exception) ou unchecked (extends RuntimeException).",
            "Incorreta: AutoCloseable não tem relação com lançamento de exceções.",
            "Incorreta: a exceção é lançada e interrompe o método normalmente.",
            "Correta: comportamento exato de RuntimeException customizada.",
            "Incorreta: throw funciona em qualquer bloco executável."
        ],
        "solutionCode": "public class LimiteExcedidoException extends RuntimeException { public LimiteExcedidoException(String m) { super(m); } }"
    },
    {
        "id": "poo-ic-q11",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.6 try, catch, finally e try-with-resources",
        "level": "Intermediário",
        "title": "Ordem de blocos catch e compilação",
        "stem": "Por que o trecho abaixo falha na compilação em Java?",
        "code": "try {\n    int n = Integer.parseInt(\"x\");\n} catch (Exception e) {\n    System.out.println(\"Generico\");\n} catch (NumberFormatException e) {\n    System.out.println(\"Numero invalido\");\n}",
        "options": [
            "Porque NumberFormatException é subclasse de Exception e já foi capturada pelo primeiro catch, tornando o segundo catch código inalcançável.",
            "Porque Integer.parseInt não pode lançar NumberFormatException dentro de try.",
            "Porque não é permitido ter mais de um bloco catch por try.",
            "Porque falta obrigatoriamente um bloco finally após múltiplos catch.",
            "Porque Exception não pode aparecer em blocos catch."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: blocos catch são avaliados de cima para baixo; exceções mais específicas devem preceder as mais genéricas.",
        "steps": [
            "NumberFormatException herda de IllegalArgumentException -> RuntimeException -> Exception.",
            "Colocar catch (Exception) primeiro impede que o catch seguinte seja alcançado."
        ],
        "optionExplanations": [
            "Correta: erro de compilação 'exception NumberFormatException has already been caught'.",
            "Incorreta: Integer.parseInt lança exatamente NumberFormatException.",
            "Incorreta: múltiplos catch são válidos desde que do mais específico ao mais geral.",
            "Incorreta: finally é opcional.",
            "Incorreta: Exception pode ser capturada, desde que após suas subclasses."
        ],
        "solutionCode": "try { ... } catch (NumberFormatException e) { ... } catch (Exception e) { ... }"
    },
    {
        "id": "poo-ic-q12",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.6 try, catch, finally e try-with-resources",
        "level": "Avançado",
        "title": "Requisito do try-with-resources",
        "stem": "Para que um objeto `Recurso r` possa ser declarado nos parênteses de `try (Recurso r = new Recurso()) { ... }` e fechado automaticamente, qual interface ele precisa implementar?",
        "code": "",
        "options": [
            "Serializable",
            "Cloneable",
            "AutoCloseable (ou Closeable, que estende AutoCloseable)",
            "Iterable",
            "Comparable"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: o try-with-resources exige que o tipo do recurso implemente java.lang.AutoCloseable (método close()).",
        "steps": [
            "AutoCloseable define void close() throws Exception.",
            "Scanner, BufferedReader e Connection implementam AutoCloseable/Closeable."
        ],
        "optionExplanations": [
            "Incorreta: Serializable trata de serialização de bytes.",
            "Incorreta: Cloneable trata de cópia via Object.clone().",
            "Correta: AutoCloseable é o contrato exigido pelo try-with-resources.",
            "Incorreta: Iterable habilita for-each.",
            "Incorreta: Comparable define ordenação natural."
        ],
        "solutionCode": "class Conexao implements AutoCloseable { public void close() { System.out.println(\"Fechada\"); } }"
    },
    {
        "id": "poo-ic-q13",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.7 throw, throws e Exceções Próprias",
        "level": "Básico",
        "title": "Diferença sintática entre throw e throws",
        "stem": "Qual par de uso de `throw` e `throws` compila corretamente em Java?",
        "code": "",
        "options": [
            "public void validar(int x) throw Exception { if (x < 0) throws new Exception(); }",
            "public void validar(int x) throws Exception { if (x < 0) throw new Exception(\"Negativo\"); }",
            "public void validar(int x) throws { if (x < 0) throw Exception; }",
            "public void validar(int x) { if (x < 0) throws new RuntimeException(); }",
            "public throws void validar(int x) { throw new Exception(); }"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: throws vai na assinatura declarando o tipo propagável; throw vai no corpo disparando uma instância de exceção.",
        "steps": [
            "Na assinatura: throws TipoExcecao1, TipoExcecao2.",
            "No corpo: throw new TipoExcecao(...);."
        ],
        "optionExplanations": [
            "Incorreta: inverteu throw e throws.",
            "Correta: sintaxe padrão do Java.",
            "Incorreta: throws exige o nome da classe de exceção e throw exige uma instância (objeto).",
            "Incorreta: dentro do corpo usa-se throw (sem s).",
            "Incorreta: throws vai após a lista de parâmetros, não antes do tipo de retorno."
        ],
        "solutionCode": "public void validar(int x) throws Exception { if (x < 0) throw new Exception(\"Negativo\"); }"
    },
    {
        "id": "poo-ic-q14",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.7 throw, throws e Exceções Próprias",
        "level": "Intermediário",
        "title": "Preservando mensagem em exceção própria",
        "stem": "Ao criar uma exceção de domínio `class EstoqueVazioException extends Exception`, por que o construtor costuma chamar `super(mensagem)`?",
        "code": "",
        "options": [
            "Para converter a exceção checked em unchecked automaticamente.",
            "Para impedir que o bloco finally seja executado.",
            "Para obrigar a JVM a reiniciar a aplicação.",
            "Para permitir que a classe tenha herança múltipla.",
            "Para inicializar o campo interno detailMessage em Throwable, garantindo que e.getMessage() retorne a descrição do erro."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: Throwable armazena a mensagem recebida via super(mensagem) e a expõe em getMessage() e no stack trace.",
        "steps": [
            "O método getMessage() é herdado de Throwable.",
            "Sem repassar a string para super(mensagem), getMessage() retorna null."
        ],
        "optionExplanations": [
            "Incorreta: chamar super não muda a superclasse.",
            "Incorreta: finally executa independentemente da mensagem.",
            "Incorreta: não reinicia a JVM.",
            "Incorreta: não existe herança múltipla de classes em Java.",
            "Correta: integra a mensagem da regra de negócio ao mecanismo padrão de Throwable."
        ],
        "solutionCode": "public EstoqueVazioException(String msg) { super(msg); }"
    },
    {
        "id": "poo-ic-q15",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.8 Collections Framework",
        "level": "Básico",
        "title": "Hierarquia do Java Collections Framework",
        "stem": "Sobre as interfaces principais de `java.util`, qual afirmação é verdadeira?",
        "code": "",
        "options": [
            "List, Set, Queue e Map estendem diretamente a interface Collection.",
            "Set permite elementos duplicados desde que estejam em ordem alfabética.",
            "List garante unicidade automática e proíbe índices numéricos.",
            "List, Set e Queue estendem Collection, enquanto Map forma uma hierarquia separada para pares chave-valor.",
            "Queue não aceita inserção de elementos repetidos."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: Collection é raiz de List, Set e Queue; Map não estende Collection.",
        "steps": [
            "Collection<E> agrupa coleções de elementos individuais.",
            "Map<K, V> modela associações chave->valor e oferece visões (keySet, values, entrySet)."
        ],
        "optionExplanations": [
            "Incorreta: Map não estende Collection.",
            "Incorreta: Set proíbe duplicatas por definição.",
            "Incorreta: List permite duplicatas e é indexada.",
            "Correta: arquitetura oficial do JCF.",
            "Incorreta: Queue aceita elementos repetidos normalmente."
        ],
        "solutionCode": "Collection<String> c = new ArrayList<>(); Map<String, Integer> m = new HashMap<>();"
    },
    {
        "id": "poo-ic-q16",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.8 Collections Framework",
        "level": "Intermediário",
        "title": "Escolha adequada de interface de coleção",
        "stem": "Você precisa armazenar uma fila de impressão na ordem de chegada (FIFO), permitindo pedidos idênticos em sequência e removendo sempre o primeiro da fila. Qual interface do JCF modela melhor esse requisito?",
        "code": "",
        "options": [
            "Queue<Pedido> (ex.: ArrayDeque<Pedido>)",
            "Set<Pedido> (ex.: HashSet<Pedido>)",
            "Map<Pedido, Pedido>",
            "TreeSet<Pedido>",
            "SortedSet<Pedido>"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: Queue (com ArrayDeque) oferece semântica FIFO com offer() e poll() em O(1) e aceita duplicatas.",
        "steps": [
            "Set/TreeSet/SortedSet rejeitam pedidos iguais, violando o requisito.",
            "Queue modela filas FIFO com inserção no fim e remoção no início."
        ],
        "optionExplanations": [
            "Correta: Queue/ArrayDeque é a escolha idiomática para fila FIFO.",
            "Incorreta: HashSet descarta duplicatas e não preserva ordem de chegada.",
            "Incorreta: Map é dicionário de chaves únicas.",
            "Incorreta: TreeSet ordena pelo valor e descarta duplicatas.",
            "Incorreta: SortedSet também proíbe duplicatas."
        ],
        "solutionCode": "Queue<Pedido> fila = new ArrayDeque<>(); fila.offer(p); Pedido prox = fila.poll();"
    },
    {
        "id": "poo-ic-q17",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.9 ArrayList vs. LinkedList",
        "level": "Intermediário",
        "title": "Complexidade assintótica de get(i) e add(0, elem)",
        "stem": "Comparando `ArrayList<T>` e `LinkedList<T>` para `n` elementos, quais são respectivamente as complexidades de `lista.get(i)` e `lista.add(0, elem)`?",
        "code": "",
        "options": [
            "ArrayList: O(n) e O(1) | LinkedList: O(1) e O(n)",
            "ArrayList: O(1) e O(1) | LinkedList: O(1) e O(1)",
            "ArrayList: O(1) e O(n) | LinkedList: O(n) e O(1)",
            "ArrayList: O(log n) e O(n) | LinkedList: O(log n) e O(1)",
            "ArrayList: O(n) e O(n) | LinkedList: O(n) e O(n)"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: ArrayList tem acesso aleatório O(1) e deslocamento O(n) no índice 0; LinkedList percorre ponteiros em O(n) no get(i) e insere no início em O(1).",
        "steps": [
            "ArrayList usa vetor contíguo: get(i) é cálculo direto de endereço O(1), mas inserir no índice 0 desloca n elementos O(n).",
            "LinkedList usa nós duplamente encadeados: add(0, x) religa head em O(1), mas get(i) caminha até i em O(n)."
        ],
        "optionExplanations": [
            "Incorreta: inverteu as estruturas.",
            "Incorreta: nenhuma das duas faz ambas em O(1).",
            "Correta: compromisso clássico vetor dinâmico vs. lista duplamente encadeada.",
            "Incorreta: listas lineares não têm busca por índice O(log n).",
            "Incorreta: get(i) em ArrayList é O(1) e add(0) em LinkedList é O(1)."
        ],
        "solutionCode": "// Preferencia geral: ArrayList; para fila/deque: ArrayDeque ou LinkedList"
    },
    {
        "id": "poo-ic-q18",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.9 ArrayList vs. LinkedList",
        "level": "Avançado",
        "title": "Degradação O(n²) em loop indexado sobre LinkedList",
        "stem": "Um código percorre uma `List<Integer> dados` com `for (int i = 0; i < dados.size(); i++) soma += dados.get(i);`. Se `dados` receber uma `LinkedList` com 100.000 itens em vez de um `ArrayList`, qual será o impacto?",
        "code": "",
        "options": [
            "A complexidade continua O(n) porque o compilador converte LinkedList para ArrayList.",
            "O laço passa de O(n) para O(n²), pois cada chamada dados.get(i) percorre a lista encadeada a partir de uma das pontas.",
            "O código lança UnsupportedOperationException porque LinkedList não possui o método get(int).",
            "O consumo de tempo reduz pela metade devido à ausência de redimensionamento.",
            "Lança ConcurrentModificationException na segunda iteração."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: somar n chamadas get(i) de custo O(i) resulta em O(n²); usar for-each/Iterator mantém O(n) em ambas.",
        "steps": [
            "LinkedList não implementa RandomAccess; get(i) custa min(i, n - i) passos.",
            "Iterar via for-each usa o cursor interno do Iterator em O(1) por passo, totalizando O(n)."
        ],
        "optionExplanations": [
            "Incorreta: o compilador nunca troca a classe instanciada.",
            "Correta: 1 + 2 + ... + n/2 resulta em Θ(n²).",
            "Incorreta: LinkedList implementa List e possui get(int).",
            "Incorreta: o tempo piora drasticamente.",
            "Incorreta: leitura com get(i) não altera a estrutura."
        ],
        "solutionCode": "for (int v : dados) { soma += v; } // O(n) garantido para ArrayList e LinkedList"
    },
    {
        "id": "poo-ic-q19",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.10 HashSet e TreeSet",
        "level": "Intermediário",
        "title": "Contrato equals e hashCode no HashSet",
        "stem": "Uma classe `Livro` sobrescreveu `equals(Object)` comparando o campo `isbn`, mas **não** sobrescreveu `hashCode()`. Ao inserir dois objetos `new Livro(\"978-1\")` distintos em um `HashSet<Livro>`, o que ocorre?",
        "code": "",
        "options": [
            "O HashSet rejeita o segundo livro porque equals() retorna true.",
            "O compilador recusa a criação de HashSet<Livro> sem hashCode sobrescrito.",
            "O HashSet converte automaticamente a estrutura para TreeSet.",
            "Lança HashCollisionException em tempo de execução.",
            "Os dois livros provavelmente irão para buckets diferentes (pelo hashCode de Object baseado em identidade) e o HashSet armazenará a duplicata!"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: se dois objetos são iguais por equals(), devem obrigatoriamente gerar o mesmo hashCode(); sem isso, o HashSet nem procura no mesmo bucket.",
        "steps": [
            "Object.hashCode() retorna valores distintos para instâncias distintas.",
            "HashSet só chama equals() entre elementos que caíram no mesmo bucket."
        ],
        "optionExplanations": [
            "Incorreta: equals() nem chega a ser comparado se os buckets forem diferentes.",
            "Incorreta: não há erro de compilação porque Object já define hashCode().",
            "Incorreta: nunca há conversão implícita para TreeSet.",
            "Incorreta: não existe HashCollisionException.",
            "Correta: quebra do contrato equals/hashCode gera duplicatas silenciosas."
        ],
        "solutionCode": "@Override public int hashCode() { return Objects.hash(isbn); }"
    },
    {
        "id": "poo-ic-q20",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.10 HashSet e TreeSet",
        "level": "Básico",
        "title": "Estrutura interna e complexidade do TreeSet",
        "stem": "Qual estrutura de dados interna fundamenta `TreeSet<T>` em Java e qual é a complexidade garantida de `add`, `contains` e `remove`?",
        "code": "",
        "options": [
            "Vetor dinâmico ordenado; O(1) para inserção e busca.",
            "Tabela hash com sondagem linear; O(1) no pior caso.",
            "Lista duplamente encadeada circular; O(n) para busca.",
            "Árvore Rubro-Negra (balanceada); O(log n) garantido mantendo os elementos ordenados.",
            "Heap binário máximo; O(n log n) para busca."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: TreeSet usa TreeMap (Árvore Rubro-Negra), mantendo ordem via Comparable/Comparator com custo O(log n).",
        "steps": [
            "Árvore Rubro-Negra mantém altura O(log n) após inserções e remoções.",
            "Elementos devem implementar Comparable ou ser acompanhados de Comparator no construtor."
        ],
        "optionExplanations": [
            "Incorreta: inserção em vetor ordenado custa O(n).",
            "Incorreta: tabela hash é usada pelo HashSet e não mantém ordenação.",
            "Incorreta: lista encadeada não garante O(log n).",
            "Correta: Árvore Rubro-Negra com tempo logarítmico garantido.",
            "Incorreta: Heap é usado em PriorityQueue, não em TreeSet."
        ],
        "solutionCode": "Set<Integer> ordenados = new TreeSet<>();"
    },
    {
        "id": "poo-ic-q21",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.11 HashMap e TreeMap",
        "level": "Básico",
        "title": "Uso seguro de getOrDefault e chaves em HashMap",
        "stem": "Considere `Map<String, Integer> estoque = new HashMap<>();`. Qual instrução incrementa com segurança a quantidade do produto `\"Caneta\"` em `+1`, iniciando em `1` caso ainda não exista no mapa?",
        "code": "",
        "options": [
            "estoque.put(\"Caneta\", estoque.getOrDefault(\"Caneta\", 0) + 1);",
            "estoque.put(\"Caneta\", estoque.get(\"Caneta\") + 1);",
            "estoque.add(\"Caneta\", 1);",
            "estoque.get(\"Caneta\")++;",
            "estoque.contains(\"Caneta\");"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: getOrDefault(\"Caneta\", 0) evita NullPointerException quando a chave ainda não existe no HashMap.",
        "steps": [
            "Se \"Caneta\" não está no mapa, get(\"Caneta\") retorna null e somar +1 causaria NullPointerException.",
            "getOrDefault retorna 0 nesse caso, gravando 0 + 1 = 1."
        ],
        "optionExplanations": [
            "Correta: idioma padrão e seguro para contadores em Map.",
            "Incorreta: lança NullPointerException se a chave não existir.",
            "Incorreta: Map usa put(k, v), não add(k, v).",
            "Incorreta: get() retorna um valor, não uma variável incrementável.",
            "Incorreta: Map não possui método contains(k), e sim containsKey(k)."
        ],
        "solutionCode": "estoque.put(\"Caneta\", estoque.getOrDefault(\"Caneta\", 0) + 1);"
    },
    {
        "id": "poo-ic-q22",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.11 HashMap e TreeMap",
        "level": "Intermediário",
        "title": "Iteração eficiente por pares chave-valor",
        "stem": "Qual forma percorre todas as chaves e valores de um `Map<String, Double> precos` sem realizar uma segunda busca `precos.get(chave)` para cada entrada?",
        "code": "",
        "options": [
            "for (String k : precos.keySet()) { double v = precos.get(k); }",
            "for (int i = 0; i < precos.size(); i++) { precos.get(i); }",
            "for (Map.Entry<String, Double> e : precos.entrySet()) { String k = e.getKey(); double v = e.getValue(); }",
            "for (Object x : precos) { System.out.println(x); }",
            "precos.values().getKeys();"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: entrySet() expõe objetos Map.Entry contendo diretamente a chave e o valor associados.",
        "steps": [
            "keySet() devolve apenas as chaves, obrigando um get(k) extra dentro do laço.",
            "entrySet() entrega o par completo em cada passo."
        ],
        "optionExplanations": [
            "Incorreta: funciona, mas executa lookup get(k) extra a cada iteração.",
            "Incorreta: Map não é indexado por inteiros.",
            "Correta: iteração direta via Map.Entry.",
            "Incorreta: Map não implementa Iterable.",
            "Incorreta: Collection<Double> não possui getKeys()."
        ],
        "solutionCode": "for (Map.Entry<String, Double> e : precos.entrySet()) { System.out.println(e.getKey() + \"=\" + e.getValue()); }"
    },
    {
        "id": "poo-ic-q23",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.12 Generics (<T>)",
        "level": "Intermediário",
        "title": "Invariância de Generics e wildcards",
        "stem": "Em Java, `Integer` é subclasse de `Number`. Porém, `List<Integer>` **não** é subtipo de `List<Number>`. Qual assinatura permite receber tanto `List<Integer>` quanto `List<Double>` para apenas ler os valores numéricos?",
        "code": "",
        "options": [
            "double somar(List<Number> lista)",
            "double somar(List<? extends Number> lista)",
            "double somar(List<T> lista)",
            "double somar(List<Object> lista)",
            "double somar(ArrayList<Integer> lista)"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: o wildcard limitado superior List<? extends Number> torna o parâmetro covariante para leitura segura de qualquer subtipo de Number.",
        "steps": [
            "Se List<Integer> fosse aceita como List<Number>, seria possível tentar inserir um Double dentro da lista de inteiros.",
            "List<? extends Number> permite ler Number com segurança e impede inserções inválidas."
        ],
        "optionExplanations": [
            "Incorreta: por invariância, List<Number> rejeita List<Integer> na compilação.",
            "Correta: ? extends Number é o wildcard produtor (PECS: Producer Extends).",
            "Incorreta: falta declarar o parâmetro de tipo <T> no método e T não garante ser Number.",
            "Incorreta: List<Object> também rejeita List<Integer>.",
            "Incorreta: aceita apenas ArrayList<Integer>, rejeitando List<Double>."
        ],
        "solutionCode": "public static double somar(List<? extends Number> lista) { /* ... */ }"
    },
    {
        "id": "poo-ic-q24",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.12 Generics (<T>)",
        "level": "Avançado",
        "title": "Type Erasure e restrições em tempo de execução",
        "stem": "Devido ao mecanismo de **Type Erasure** (apagamento de tipos) nos Generics do Java, qual instrução dentro de uma classe genérica `class Box<T>` **NÃO** compila?",
        "code": "",
        "options": [
            "private T valor;",
            "public T getValor() { return valor; }",
            "public void setValor(T v) { this.valor = v; }",
            "List<T> itens = new ArrayList<>();",
            "T obj = new T();"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: após o Type Erasure, a JVM não conhece a classe concreta de T em tempo de execução, proibindo new T() e new T[n].",
        "steps": [
            "Durante a compilação, T é substituído por Object (ou pelo seu bound).",
            "Instanciar diretamente new T() ou checar instanceof List<String> não é possível por falta da informação de tipo em runtime."
        ],
        "optionExplanations": [
            "Incorreta: campos do tipo T são totalmente válidos.",
            "Incorreta: retornos do tipo T são válidos.",
            "Incorreta: parâmetros do tipo T são válidos.",
            "Incorreta: usar T como argumento de outra coleção genérica compila normalmente.",
            "Correta: cannot instantiate the type T."
        ],
        "solutionCode": "// Para criar instancias dinamicamente, passe Class<T> ou Supplier<T> como fabrica."
    },
    {
        "id": "poo-ic-q25",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.13 Iterator e Remoção Segura",
        "level": "Intermediário",
        "title": "ConcurrentModificationException no for-each",
        "stem": "Ao executar o código abaixo sobre `List<String> nomes = new ArrayList<>(Arrays.asList(\"Ana\", \"Bia\", \"Caio\"));`, o que ocorre?",
        "code": "for (String nome : nomes) {\n    if (nome.equals(\"Bia\")) {\n        nomes.remove(nome);\n    }\n}",
        "options": [
            "Remove \"Bia\" e termina normalmente deixando [\"Ana\", \"Caio\"].",
            "Não compila porque remove() não existe em List.",
            "Remove todos os elementos da lista.",
            "Lança ConcurrentModificationException na iteração seguinte porque a coleção foi modificada fora do Iterator.",
            "Entra em laço infinito imprimindo \"Ana\"."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: alterar estruturalmente uma coleção diretamente enquanto o for-each (Iterator oculto) está ativo dispara ConcurrentModificationException (fail-fast).",
        "steps": [
            "for-each usa um Iterator implícito com expectedModCount.",
            "nomes.remove(nome) incrementa modCount da lista sem atualizar expectedModCount do iterador."
        ],
        "optionExplanations": [
            "Incorreta: falha no passo seguinte (ou ao chamar next() após remover).",
            "Incorreta: List.remove(Object) existe e compila.",
            "Incorreta: interrompe com exceção.",
            "Correta: comportamento fail-fast clássico do JCF.",
            "Incorreta: não há laço infinito."
        ],
        "solutionCode": "nomes.removeIf(nome -> nome.equals(\"Bia\"));"
    },
    {
        "id": "poo-ic-q26",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.13 Iterator e Remoção Segura",
        "level": "Básico",
        "title": "Sequência correta com Iterator<T>",
        "stem": "Qual trecho remove com segurança todos os números negativos de uma `List<Integer> nums` usando `Iterator`?",
        "code": "",
        "options": [
            "Iterator<Integer> it = nums.iterator(); while (it.hasNext()) { if (it.next() < 0) it.remove(); }",
            "Iterator<Integer> it = nums.iterator(); while (it.hasNext()) { it.remove(); if (it.next() < 0) {} }",
            "Iterator<Integer> it = nums.iterator(); while (it.hasNext()) { if (it.next() < 0) nums.remove(0); }",
            "for (Iterator<Integer> it = nums.iterator(); it.hasNext(); ) { nums.clear(); }",
            "Iterator<Integer> it = nums.iterator(); it.remove();"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: it.remove() deve ser chamado após it.next(), removendo o último elemento visitado e sincronizando o iterador.",
        "steps": [
            "it.hasNext() checa se há próximo elemento.",
            "it.next() obtém o item e avança o cursor; it.remove() remove exatamente esse item."
        ],
        "optionExplanations": [
            "Correta: padrão seguro com Iterator.",
            "Incorreta: chamar it.remove() antes de it.next() lança IllegalStateException.",
            "Incorreta: chamar nums.remove() diretamente dispara ConcurrentModificationException.",
            "Incorreta: nums.clear() limpa toda a lista e quebra o iterador.",
            "Incorreta: it.remove() sem it.next() prévio lança IllegalStateException."
        ],
        "solutionCode": "Iterator<Integer> it = nums.iterator(); while (it.hasNext()) { if (it.next() < 0) it.remove(); }"
    },
    {
        "id": "poo-ic-q27",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.14 Interfaces Funcionais e Lambdas",
        "level": "Básico",
        "title": "Identificando interfaces funcionais (SAM)",
        "stem": "Segundo a especificação do Java 8+, o que caracteriza uma **interface funcional** apta a ser implementada por uma expressão lambda?",
        "code": "",
        "options": [
            "Qualquer classe abstrata com pelo menos um método protegido.",
            "Qualquer interface sem nenhum método.",
            "Uma interface que possui exatamente um método abstrato (SAM), podendo ainda conter métodos default e static.",
            "Uma interface marcada obrigatoriamente com @Override em todos os métodos.",
            "Uma interface que não possui métodos static nem default."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: SAM (Single Abstract Method) — exatamente 1 método abstrato, admitindo zero ou mais métodos default/static.",
        "steps": [
            "A lambda implementa o único método abstrato da interface.",
            "A anotação @FunctionalInterface é recomendada para o compilador validar a unicidade do método abstrato."
        ],
        "optionExplanations": [
            "Incorreta: classes abstratas não são alvos de lambdas em Java.",
            "Incorreta: interface marcadora (0 métodos abstratos) não pode virar lambda.",
            "Correta: definição exata de interface funcional.",
            "Incorreta: @Override não é usada na declaração de métodos novos da interface.",
            "Incorreta: interfaces funcionais como Comparator e Predicate possuem vários métodos default e static."
        ],
        "solutionCode": "@FunctionalInterface interface Operacao { int calc(int a, int b); }"
    },
    {
        "id": "poo-ic-q28",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.14 Interfaces Funcionais e Lambdas",
        "level": "Intermediário",
        "title": "Papéis de Predicate, Function e Consumer",
        "stem": "No pacote `java.util.function`, quais são respectivamente os contratos de `Predicate<T>`, `Function<T, R>` e `Consumer<T>`?",
        "code": "",
        "options": [
            "Predicate: T -> void | Function: () -> T | Consumer: T -> boolean",
            "Predicate: T -> boolean (test) | Function: T -> R (apply) | Consumer: T -> void (accept)",
            "Predicate: T -> R | Function: T -> boolean | Consumer: () -> R",
            "Predicate: (T, T) -> int | Function: T -> T | Consumer: T -> boolean",
            "Todos os três retornam void e recebem dois argumentos."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Predicate testa (boolean), Function mapeia (T para R) e Consumer executa efeito colateral (void).",
        "steps": [
            "filter() recebe Predicate<T>.",
            "map() recebe Function<T, R> e forEach() recebe Consumer<T>."
        ],
        "optionExplanations": [
            "Incorreta: trocou os papéis e assinaturas.",
            "Correta: correspondência exata com java.util.function.",
            "Incorreta: trocou Predicate e Function.",
            "Incorreta: (T, T) -> int é Comparator<T>.",
            "Incorreta: apenas Consumer retorna void."
        ],
        "solutionCode": "Predicate<Integer> par = x -> x % 2 == 0; Function<Integer, String> fmt = Object::toString;"
    },
    {
        "id": "poo-ic-q29",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.15 API Stream",
        "level": "Intermediário",
        "title": "Avaliação preguiçosa (Lazy) vs. Operações terminais",
        "stem": "Analise o código abaixo. O que será impresso no console ao executá-lo?",
        "code": "List<String> itens = Arrays.asList(\"A\", \"B\", \"C\");\nitens.stream()\n    .filter(s -> {\n        System.out.print(s);\n        return true;\n    });\nSystem.out.print(\"FIM\");",
        "options": [
            "ABCFIM",
            "FIMABC",
            "A B C FIM",
            "Erro de compilação por falta de collect().",
            "FIM"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: filter() é uma operação intermediária preguiçosa (lazy); sem uma operação terminal (como collect, count ou forEach), o pipeline não é disparado.",
        "steps": [
            "Operações intermediárias apenas constroem estágios do pipeline.",
            "Como não há operação terminal após filter(), o predicado nunca é avaliado e apenas 'FIM' é impresso."
        ],
        "optionExplanations": [
            "Incorreta: o filtro não executa sem operação terminal.",
            "Incorreta: o filtro nunca é disparado.",
            "Incorreta: nenhum elemento passa pelo filter.",
            "Incorreta: compila normalmente (apenas não produz efeitos do stream).",
            "Correta: apenas FIM é impresso."
        ],
        "solutionCode": "// Adicione .count() ou .collect(Collectors.toList()) para disparar o pipeline."
    },
    {
        "id": "poo-ic-q30",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.15 API Stream",
        "level": "Avançado",
        "title": "Transformação e redução com filter, map e collect",
        "stem": "Qual é o resultado impresso pelo pipeline de Stream abaixo?",
        "code": "List<Integer> nums = Arrays.asList(1, 2, 3, 4, 5);\nList<Integer> saida = nums.stream()\n    .filter(n -> n % 2 == 0)\n    .map(n -> n * 10)\n    .collect(Collectors.toList());\nSystem.out.println(nums.size() + \":\" + saida);",
        "options": [
            "2:[20, 40]",
            "5:[10, 20, 30, 40, 50]",
            "5:[2, 4]",
            "5:[20, 40]",
            "3:[10, 30, 50]"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: Streams não alteram a coleção fonte (nums continua com tamanho 5); filter mantém pares [2, 4] e map multiplica por 10 -> [20, 40].",
        "steps": [
            "nums permanece inalterada com 5 elementos.",
            "filter(n -> n % 2 == 0) seleciona 2 e 4; map(n -> n * 10) gera 20 e 40."
        ],
        "optionExplanations": [
            "Incorreta: nums não é modificada pela Stream, mantendo size() == 5.",
            "Incorreta: os ímpares foram filtrados.",
            "Incorreta: falta aplicar map(n -> n * 10).",
            "Correta: 5:[20, 40].",
            "Incorreta: n % 2 == 0 seleciona pares, não ímpares."
        ],
        "solutionCode": "// Saida: 5:[20, 40]"
    }
]


CERTO_ERRADO_POO5 = [
    {
        "id": "poo-ic-ce1",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.1 Interfaces em Java",
        "statement": "Em Java, uma classe pode implementar múltiplas interfaces simultaneamente usando `implements InterfaceA, InterfaceB`, mesmo que essas interfaces não pertençam à mesma hierarquia de herança.",
        "answer": True,
        "steps": [
            "Embora Java restrinja extends a uma única superclasse, uma classe pode assinar vários contratos com implements separados por vírgula.",
            "Basta que a classe implemente todos os métodos abstratos exigidos pelas interfaces assinadas (ou seja declarada abstract)."
        ],
        "keyPoint": "Herança simples de classe (extends) + implementação múltipla de interfaces (implements)."
    },
    {
        "id": "poo-ic-ce2",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.2 Métodos default e static",
        "statement": "Se uma interface definir um método `static`, todas as classes que a implementam herdam esse método e podem invocá-lo como método de instância através de `objeto.metodoEstatico()`.",
        "answer": False,
        "steps": [
            "Métodos static definidos em interfaces pertencem exclusivamente ao escopo da interface.",
            "Eles não são herdados pelas classes implementadoras e devem ser invocados como NomeDaInterface.metodoEstatico()."
        ],
        "keyPoint": "Métodos static em interface nunca são herdados pela classe implementadora."
    },
    {
        "id": "poo-ic-ce3",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.3 Comparable e Comparator",
        "statement": "Enquanto `Comparable<T>` define uma única ordenação natural dentro da própria classe (`compareTo`), `Comparator<T>` permite definir múltiplos critérios externos de ordenação (`compare`) sem modificar o código-fonte da classe ordenada.",
        "answer": True,
        "steps": [
            "Comparable<T> reside na própria classe de domínio (um único compareTo).",
            "Comparator<T> é um objeto externo (estratégia) passado a list.sort(comp) ou ao construtor de TreeSet/TreeMap."
        ],
        "keyPoint": "Comparable = ordem natural interna; Comparator = critérios flexíveis externos."
    },
    {
        "id": "poo-ic-ce4",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.5 Checked vs. Unchecked",
        "statement": "Toda classe que herda de `RuntimeException` é classificada como exceção *checked*, obrigando o programador a declará-la com `throws` na assinatura do método ou capturá-la com `try/catch` para que o programa compile.",
        "answer": False,
        "steps": [
            "Subclasses de RuntimeException (como NullPointerException e IllegalArgumentException) e subclasses de Error são exceções UNCHECKED.",
            "O compilador só exige Catch or Specify para subclasses de Exception que NÃO estendem RuntimeException (como IOException)."
        ],
        "keyPoint": "RuntimeException é a raiz das exceções unchecked (não verificadas pelo javac)."
    },
    {
        "id": "poo-ic-ce5",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.6 finally e try-with-resources",
        "statement": "Se um bloco `catch` executar uma instrução `return -1;` e houver um bloco `finally` associado ao mesmo `try`, o bloco `finally` ainda será executado antes de o método devolver `-1` ao chamador.",
        "answer": True,
        "steps": [
            "A JVM garante a execução do bloco finally na saída de try ou catch, mesmo diante de return, break ou lançamento de exceção.",
            "A única exceção prática é encerramento abrupto do processo (como System.exit(0))."
        ],
        "keyPoint": "finally executa mesmo antes de um return no try ou no catch."
    },
    {
        "id": "poo-ic-ce6",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.9 ArrayList vs. LinkedList",
        "statement": "Por usar nós duplamente encadeados com ponteiros `prev` e `next`, a `LinkedList<T>` oferece acesso aleatório por índice `get(i)` em tempo constante `O(1)`, superando a `ArrayList<T>` em laços com índice.",
        "answer": False,
        "steps": [
            "Em uma lista encadeada, chegar ao índice i exige percorrer ponteiros a partir da extremidade mais próxima em O(n).",
            "É a ArrayList<T> (vetor contíguo) que fornece get(i) em O(1); usar get(i) em laço sobre LinkedList degrada para O(n²)."
        ],
        "keyPoint": "ArrayList: get(i) O(1). LinkedList: get(i) O(n)."
    },
    {
        "id": "poo-ic-ce7",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.10 HashSet e equals/hashCode",
        "statement": "Pelo contrato entre `equals` e `hashCode` exigido por `HashSet` e `HashMap`, sempre que `a.equals(b)` retornar `true`, `a.hashCode()` e `b.hashCode()` devem obrigatoriamente retornar o mesmo inteiro.",
        "answer": True,
        "steps": [
            "HashSet e HashMap usam hashCode() primeiro para escolher o bucket na tabela hash.",
            "Se dois objetos iguais tivessem hashes diferentes, cairiam em buckets distintos e não seriam reconhecidos como iguais."
        ],
        "keyPoint": "a.equals(b) == true => a.hashCode() == b.hashCode() (a recíproca não é obrigatória devido a colisões)."
    },
    {
        "id": "poo-ic-ce8",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.11 HashMap e TreeMap",
        "statement": "Tanto `HashMap<K, V>` quanto `TreeMap<K, V>` mantêm as chaves ordenadas em ordem crescente natural e aceitam `null` como chave.",
        "answer": False,
        "steps": [
            "HashMap usa tabela hash (não garante ordem de chaves) e aceita uma chave null.",
            "TreeMap usa Árvore Rubro-Negra (mantém chaves ordenadas em O(log n)), mas lança NullPointerException se tentar inserir chave null com ordenação natural."
        ],
        "keyPoint": "HashMap = O(1) esperado sem ordem, aceita 1 chave null; TreeMap = O(log n) ordenado, rejeita chave null."
    },
    {
        "id": "poo-ic-ce9",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.12 Generics",
        "statement": "Em Java, é permitido instanciar coleções com tipos primitivos diretamente como parâmetro de tipo, como `List<int>` ou `Map<double, boolean>`.",
        "answer": False,
        "steps": [
            "Generics em Java trabalham com Type Erasure para Object (referências), não aceitando tipos primitivos como argumentos de tipo.",
            "É necessário usar as classes wrapper correspondentes, como List<Integer> ou Map<Double, Boolean>, contando com autoboxing/unboxing."
        ],
        "keyPoint": "Generics exigem tipos de referência (Integer, Double), nunca primitivos (int, double)."
    },
    {
        "id": "poo-ic-ce10",
        "category": "poo-interfaces-colecoes",
        "subtopic": "5.13 / 5.15 Iterator e Streams",
        "statement": "Remover elementos diretamente de uma `ArrayList` usando `lista.remove(...)` dentro de um laço `for-each` dispara `ConcurrentModificationException`, sendo recomendado usar `Iterator.remove()` ou `lista.removeIf(...)`.",
        "answer": True,
        "steps": [
            "O laço for-each cria um Iterator fail-fast que detecta divergência entre modCount da lista e expectedModCount do iterador.",
            "it.remove() e removeIf() atualizam ambos corretamente sem lançar ConcurrentModificationException."
        ],
        "keyPoint": "Nunca modifique a coleção diretamente durante um for-each; use Iterator.remove() ou removeIf()."
    }
]


CLASSICAL_POO5 = [
    {
        "id": "poo-ic-cl1",
        "module": "poo-interfaces-colecoes",
        "source": "Caelum Cap. 10, 11 & 16 — Sistema de Pagamentos Desacoplado com Contrato, Exceção e Ordenação",
        "title": "Pipeline de Pagamentos: Interface Pagavel, Exceção de Domínio e Ordenação Híbrida",
        "problem": (
            "Projete um sistema desacoplado de processamento de cobranças onde diferentes meios (`Boleto`, `CartaoCredito`) "
            "assinam uma interface `Pagavel` (`double getValor()`, `void processar() throws PagamentoException`). "
            "Valide valores negativos ou limites excedidos lançando uma exceção própria `PagamentoException`, processe uma lista polimórfica "
            "isolando falhas individuais sem abortar o lote inteiro e ordene os pagamentos bem-sucedidos por valor decrescente via `Comparator`."
        ),
        "idea": (
            "A interface `Pagavel` desacopla o processador de lote das classes concretas. Cada item tem seu `try/catch (PagamentoException e)` "
            "dentro do laço para registrar a falha e continuar o lote. Os itens aprovados entram em uma `ArrayList<Pagavel>` ordenada por "
            "`Comparator.comparingDouble(Pagavel::getValor).reversed()`."
        ),
        "code": """import java.util.*;

class PagamentoException extends Exception {
    public PagamentoException(String msg) { super(msg); }
}

interface Pagavel {
    String getDescricao();
    double getValor();
    void processar() throws PagamentoException;
}

class Boleto implements Pagavel {
    private final String codigo;
    private final double valor;
    public Boleto(String codigo, double valor) { this.codigo = codigo; this.valor = valor; }
    @Override public String getDescricao() { return "Boleto#" + codigo; }
    @Override public double getValor() { return valor; }
    @Override public void processar() throws PagamentoException {
        if (valor <= 0) throw new PagamentoException("Valor invalido no boleto " + codigo);
    }
}

class CartaoCredito implements Pagavel {
    private final String titular;
    private final double valor;
    private final double limite;
    public CartaoCredito(String titular, double valor, double limite) {
        this.titular = titular; this.valor = valor; this.limite = limite;
    }
    @Override public String getDescricao() { return "Cartao(" + titular + ")"; }
    @Override public double getValor() { return valor; }
    @Override public void processar() throws PagamentoException {
        if (valor <= 0 || valor > limite) {
            throw new PagamentoException("Limite excedido para " + titular);
        }
    }
}

public class LotePagamentos {
    public static void main(String[] args) {
        List<Pagavel> lote = Arrays.asList(
            new Boleto("B1", 250.0),
            new CartaoCredito("Ana", 1800.0, 1000.0),
            new CartaoCredito("Bruno", 620.0, 1500.0)
        );
        List<Pagavel> aprovados = new ArrayList<>();
        for (Pagavel p : lote) {
            try {
                p.processar();
                aprovados.add(p);
            } catch (PagamentoException e) {
                System.out.println("Recusado: " + e.getMessage());
            }
        }
        aprovados.sort(Comparator.comparingDouble(Pagavel::getValor).reversed());
        for (Pagavel p : aprovados) {
            System.out.println(p.getDescricao() + " -> R$ " + p.getValor());
        }
    }
}""",
        "trace": (
            "1. Boleto B1 (250.0): processar() OK -> entra em aprovados.\n"
            "2. Cartao Ana (1800.0 > limite 1000.0): lança PagamentoException -> catch imprime 'Recusado: Limite excedido para Ana'; lote NÃO aborta.\n"
            "3. Cartao Bruno (620.0 <= 1500.0): processar() OK -> entra em aprovados.\n"
            "4. Ordenação decrescente por Comparator: [Cartao(Bruno) -> 620.0, Boleto#B1 -> 250.0]."
        )
    },
    {
        "id": "poo-ic-cl2",
        "module": "poo-interfaces-colecoes",
        "source": "Javanotes Cap. 10 (10.2-10.3) & Caelum Cap. 16 — Índice de Frequência, Remoção com Iterator e Ordenação em TreeMap",
        "title": "Dicionário de Frequências com HashMap, Limpeza Segura com Iterator e Visão Ordenada em TreeMap",
        "problem": (
            "Dado um texto com palavras possivelmente repetidas e uma lista de *stop-words* (palavras irrelevantes a ignorar), "
            "conte a frequência de cada termo válido usando `HashMap<String, Integer>` em tempo esperado `O(n)`. "
            "Em seguida, remova com segurança (sem `ConcurrentModificationException`) todos os termos que ocorreram apenas 1 vez "
            "usando `Iterator<Map.Entry<String, Integer>>` e imprima os termos restantes em ordem alfabética usando `TreeMap`."
        ),
        "idea": (
            "Use um `HashSet<String>` para checar *stop-words* em `O(1)`. Acumule contagens no `HashMap` com `getOrDefault`. "
            "Percorra `freq.entrySet().iterator()` chamando `it.remove()` quando `entry.getValue() < 2`. "
            "Por fim, transfira para `new TreeMap<>(freq)` para exibir as chaves ordenadas em `O(k log k)`."
        ),
        "code": """import java.util.*;

public class AnalisadorFrequencia {
    public static void main(String[] args) {
        String[] texto = {"java", "e", "poo", "com", "java", "e", "colecoes", "poo", "hash"};
        Set<String> stopWords = new HashSet<>(Arrays.asList("e", "com", "de"));

        Map<String, Integer> freq = new HashMap<>();
        for (String palavra : texto) {
            if (!stopWords.contains(palavra)) {
                freq.put(palavra, freq.getOrDefault(palavra, 0) + 1);
            }
        }

        // Remocao segura de termos com frequencia < 2
        Iterator<Map.Entry<String, Integer>> it = freq.entrySet().iterator();
        while (it.hasNext()) {
            Map.Entry<String, Integer> entrada = it.next();
            if (entrada.getValue() < 2) {
                it.remove();
            }
        }

        Map<String, Integer> ordenado = new TreeMap<>(freq);
        for (Map.Entry<String, Integer> e : ordenado.entrySet()) {
            System.out.println(e.getKey() + ": " + e.getValue());
        }
    }
}""",
        "trace": (
            "• stopWords (HashSet): {\"e\", \"com\", \"de\"} (busca O(1)).\n"
            "• Após contagem no HashMap: {java=2, poo=2, colecoes=1, hash=1}.\n"
            "• Iterator sobre entrySet() remove colecoes=1 e hash=1 via it.remove() sem ConcurrentModificationException.\n"
            "• TreeMap ordena as chaves restantes alfabeticamente -> imprime 'java: 2' e 'poo: 2'."
        )
    }
]


SIMULADO_POO5 = {
    "id": "poo-sim-5",
    "title": "Simulado Oficial POO 05 — Interfaces, Exceções e Coleções",
    "subtitle": "Interfaces e default, Comparable/Comparator, Throwable, checked vs. unchecked, try/catch/finally e try-with-resources, List/Set/Map, Generics, Iterator, lambdas e Streams.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "poo-s5-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Múltiplas interfaces e métodos implícitos",
            "prompt": "<p>Em Java, ao declarar um método sem corpo dentro de uma <code>interface</code> (ex.: <code>void executar();</code>), quais modificadores o compilador aplica implicitamente a esse método?</p>",
            "code": "",
            "options": [
                "private final",
                "public abstract",
                "protected static",
                "package-private synchronized",
                "public final"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: métodos sem corpo em interface nunca são private nem final.",
                "Correta! Todo método sem implementação em uma interface é implicitamente public abstract.",
                "Incorreta: métodos de contrato de interface não são protected nem static.",
                "Incorreta: a visibilidade padrão na interface é public, não package-private.",
                "Incorreta: métodos abstratos não podem ser final porque precisam ser implementados."
            ]
        },
        {
            "id": "poo-s5-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Desacoplamento e métodos default",
            "prompt": "<p>Uma classe <code>Relatorio</code> implementa duas interfaces <code>ExportavelA</code> e <code>ExportavelB</code>, e ambas definem um método <code>default String cabecalho()</code> com exatamente a mesma assinatura. O que acontece na compilação?</p>",
            "code": "",
            "options": [
                "O compilador escolhe automaticamente o método da primeira interface listada após implements.",
                "Ocorre erro apenas em tempo de execução via AmbiguousMethodException.",
                "A JVM executa os dois métodos em sequência.",
                "Erro de compilação por conflito de métodos default, exigindo que Relatorio sobrescreva cabecalho() para resolver a ambiguidade.",
                "Ambas as implementações default são ignoradas e o método vira static."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: Java não escolhe pela ordem de declaração em implements.",
                "Incorreta: o conflito é bloqueado em tempo de compilação.",
                "Incorreta: nunca executa os dois automaticamente.",
                "Correta! A classe deve implementar cabecalho(), podendo chamar ExportavelA.super.cabecalho() se desejar delegar.",
                "Incorreta: não se tornam static."
            ]
        },
        {
            "id": "poo-s5-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Comparable vs. Comparator",
            "prompt": "<p>Considere uma classe <code>Pedido</code> que já implementa <code>Comparable&lt;Pedido&gt;</code> ordenando por <code>id</code> crescente. Precisamos agora ordenar uma <code>List&lt;Pedido&gt;</code> pelo campo <code>valorTotal</code> decrescente sem alterar a classe <code>Pedido</code>. Qual abordagem é a mais adequada?</p>",
            "code": "",
            "options": [
                "Passar um Comparator externo para lista.sort(Comparator.comparingDouble(Pedido::getValorTotal).reversed()).",
                "Sobrescrever equals() para retornar o valorTotal.",
                "Mudar compareTo dentro de Pedido e quebrar quem dependia da ordenação por id.",
                "Converter a List para HashSet para ordenar automaticamente.",
                "Criar uma subclasse de String."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Comparator define ordenações alternativas externas sem modificar a classe Pedido.",
                "Incorreta: equals() retorna boolean e serve para igualdade, não ordenação.",
                "Incorreta: viola o requisito de não alterar Pedido e quebra a ordem natural existente.",
                "Incorreta: HashSet não mantém ordenação.",
                "Incorreta: String é final e não tem relação com ordenação de Pedido."
            ]
        },
        {
            "id": "poo-s5-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Exceções Checked vs. Unchecked",
            "prompt": "<p>Assinale a alternativa que lista <strong>apenas</strong> exceções <strong>unchecked</strong> (que não exigem <code>try/catch</code> nem <code>throws</code> obrigatório no compilador):</p>",
            "code": "",
            "options": [
                "IOException e SQLException",
                "FileNotFoundException e NullPointerException",
                "NullPointerException, IllegalArgumentException e IndexOutOfBoundsException",
                "ParseException e IOException",
                "ClassNotFoundException e ArithmeticException"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: ambas são checked.",
                "Incorreta: FileNotFoundException herda de IOException (checked).",
                "Correta! Todas as três são subclasses de RuntimeException (unchecked).",
                "Incorreta: ambas são checked.",
                "Incorreta: ClassNotFoundException é checked."
            ]
        },
        {
            "id": "poo-s5-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "try-with-resources e AutoCloseable",
            "prompt": "<p>Qual vantagem direta o <code>try (Scanner sc = new Scanner(System.in)) { ... }</code> oferece em relação ao fechamento manual no <code>finally</code>?</p>",
            "code": "",
            "options": [
                "Impede que qualquer exceção seja lançada dentro do bloco try.",
                "Converte todas as exceções checked em RuntimeException.",
                "Elimina a necessidade da classe Scanner existir no pacote java.util.",
                "Permite usar tipos primitivos dentro dos parênteses do try.",
                "Garante a chamada automática a close() ao sair do try (mesmo com exceção) e preserva a exceção principal em caso de falha dupla (suppressed exceptions)."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: exceções continuam sendo lançadas e tratadas normalmente.",
                "Incorreta: não muda a natureza checked/unchecked das exceções.",
                "Incorreta: Scanner continua em java.util.",
                "Incorreta: exige recursos que implementem AutoCloseable.",
                "Correta! Garante fechamento automático seguro e rastreia exceções suprimidas."
            ]
        },
        {
            "id": "poo-s5-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "ArrayList vs. LinkedList na prática",
            "prompt": "<p>Uma aplicação realiza 99% de consultas aleatórias pelo índice <code>lista.get(idx)</code> e apenas inserções no final da lista. Qual implementação de <code>List&lt;T&gt;</code> deve ser escolhida?</p>",
            "code": "",
            "options": [
                "LinkedList, pois acesso por índice nela é O(1).",
                "ArrayList, pois get(idx) é O(1) e inserção no fim é O(1) amortizado com excelente localidade de cache.",
                "HashSet, pois suporta get(idx) em O(1).",
                "TreeSet, pois mantém índices numéricos contíguos.",
                "PriorityQueue, pois ordena por índice."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: get(idx) em LinkedList é O(n).",
                "Correta! ArrayList é ideal para leitura indexada intensiva e acréscimo no final.",
                "Incorreta: Set não possui acesso por índice get(int).",
                "Incorreta: TreeSet não é indexado e custa O(log n).",
                "Incorreta: PriorityQueue é um Heap sem acesso aleatório por índice."
            ]
        },
        {
            "id": "poo-s5-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "HashSet, TreeSet e contrato equals/hashCode",
            "prompt": "<p>Sobre <code>HashSet&lt;T&gt;</code> e <code>TreeSet&lt;T&gt;</code>, qual afirmação é correta?</p>",
            "code": "",
            "options": [
                "HashSet mantém os elementos ordenados em ordem alfabética crescente.",
                "TreeSet aceita elementos que não possuem Comparable nem Comparator.",
                "HashSet usa hashCode() sem precisar de equals().",
                "HashSet oferece O(1) esperado dependendo de equals+hashCode consistentes; TreeSet usa Árvore Rubro-Negra em O(log n) mantendo os elementos ordenados.",
                "Ambos permitem inserir o mesmo elemento repetido várias vezes."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: HashSet não garante ordem.",
                "Incorreta: TreeSet lança ClassCastException se não houver Comparable nem Comparator.",
                "Incorreta: em colisões no mesmo bucket, HashSet precisa de equals() para distinguir objetos.",
                "Correta! Resume perfeitamente estrutura, complexidade e pré-requisitos de ambos.",
                "Incorreta: ambos implementam Set e rejeitam duplicatas."
            ]
        },
        {
            "id": "poo-s5-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Comportamento de HashMap.put em chave repetida",
            "prompt": "<p>Qual será a saída impressa pelo trecho abaixo?</p>",
            "code": "Map<String, Integer> m = new HashMap<>();\nm.put(\"A\", 10);\nInteger ant = m.put(\"A\", 25);\nSystem.out.println(m.size() + \" \" + ant + \" \" + m.get(\"A\"));",
            "options": [
                "1 10 25",
                "2 10 25",
                "1 null 25",
                "2 null 10",
                "1 25 10"
            ],
            "correct": 0,
            "explanations": [
                "Correta! A chave \"A\" é única (size=1); put retorna o valor anterior (10) e armazena o novo (25).",
                "Incorreta: Map não duplica chaves; size permanece 1.",
                "Incorreta: null só é retornado quando a chave não existia antes.",
                "Incorreta: size é 1 e o novo valor é 25.",
                "Incorreta: ant recebe o valor antigo (10) e m.get(\"A\") passa a valer 25."
            ]
        },
        {
            "id": "poo-s5-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Generics e segurança em compilação",
            "prompt": "<p>Qual é o principal objetivo de declarar <code>List&lt;Produto&gt; itens = new ArrayList&lt;&gt;();</code> em vez de usar o tipo cru <code>List itens = new ArrayList();</code>?</p>",
            "code": "",
            "options": [
                "Permitir armazenar simultaneamente Strings e Produtos na mesma lista sem aviso.",
                "Converter a ArrayList em TreeMap em tempo de execução.",
                "Garantir checagem de tipos em tempo de compilação (evitando ClassCastException em runtime) e dispensar casts manuais na leitura.",
                "Impedir que objetos Produto sejam coletados pelo Garbage Collector.",
                "Tornar a busca contains() O(1) automaticamente."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: o objetivo é justamente restringir a lista ao tipo Produto.",
                "Incorreta: Generics não mudam a estrutura de dados subjacente.",
                "Correta! Type safety em compilação + eliminação de casts explícitos.",
                "Incorreta: o GC funciona normalmente.",
                "Incorreta: contains() em ArrayList continua O(n)."
            ]
        },
        {
            "id": "poo-s5-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Lambdas e Streams: variáveis capturadas",
            "prompt": "<p>Sobre expressões lambda e pipelines de <code>Stream</code> em Java 8+, qual afirmação está correta?</p>",
            "code": "",
            "options": [
                "Operações como filter() e map() modificam diretamente os elementos dentro da List original.",
                "Uma mesma instância de Stream pode ser reaproveitada em vários collect() seguidos.",
                "Variáveis locais declaradas fora da lambda podem ser incrementadas livremente (ex.: soma++) dentro da lambda.",
                "Operações intermediárias executam imediatamente mesmo sem operação terminal.",
                "Operações intermediárias (filter, map) são preguiçosas e variáveis locais capturadas na lambda devem ser final ou efetivamente finais."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: Streams não alteram a fonte original.",
                "Incorreta: após a operação terminal, a Stream é fechada (reutilizar lança IllegalStateException).",
                "Incorreta: variáveis locais capturadas devem ser final ou efetivamente finais.",
                "Incorreta: são lazy (só executam na operação terminal).",
                "Correta! Resume corretamente avaliação lazy e captura de variáveis em lambdas."
            ]
        },
        {
            "id": "poo-s5-q11",
            "part": 2,
            "type": "trace",
            "points": 1.0,
            "title": "Teste de mesa: Fluxo try / catch / finally com return",
            "prompt": "<p>Execute manualmente o programa Java abaixo, informe a saída exata impressa no console e explique a ordem de execução dos blocos <code>try</code>, <code>catch</code> e <code>finally</code> quando há <code>return</code>.</p>",
            "code": (
                "public class TesteFluxo {\n"
                "    static int processar(String texto) {\n"
                "        StringBuilder sb = new StringBuilder();\n"
                "        try {\n"
                "            sb.append(\"T\");\n"
                "            int n = Integer.parseInt(texto);\n"
                "            sb.append(\"O\");\n"
                "            return n;\n"
                "        } catch (NumberFormatException e) {\n"
                "            sb.append(\"C\");\n"
                "            return -1;\n"
                "        } finally {\n"
                "            sb.append(\"F\");\n"
                "            System.out.print(sb.toString() + \" \");\n"
                "        }\n"
                "    }\n\n"
                "    public static void main(String[] args) {\n"
                "        int r = processar(\"abc\");\n"
                "        System.out.println(r);\n"
                "    }\n"
                "}"
            ),
            "partAPrompt": "Parte A (0,6 pt): Qual é a saída exata impressa em uma linha no console?",
            "partAPoints": 0.6,
            "expectedOutput": "TCF -1",
            "partBPrompt": "Parte B (0,4 pt): Explique por que 'O' não aparece, por que 'F' é impresso antes de '-1' e qual exceção foi capturada.",
            "partBPoints": 0.4,
            "partBKeywords": ["NumberFormatException", "finally", "return", "catch", "-1", "TCF"],
            "partBModel": "No try, sb recebe 'T', mas Integer.parseInt(\"abc\") lança NumberFormatException, pulando 'O' e 'return n'. O catch captura a exceção, concatena 'C' e prepara 'return -1'. Antes de o método retornar -1 para main, o bloco finally executa obrigatoriamente, concatena 'F' e imprime 'TCF '. Em seguida, main imprime o retorno -1, resultando em 'TCF -1'.",
            "traceSteps": [
                {"line": 5, "vars": {"sb": "\"T\"", "texto": "\"abc\""}, "note": "Entra no try e concatena 'T'."},
                {"line": 6, "vars": {"excecao": "NumberFormatException"}, "note": "parseInt(\"abc\") falha; pula linhas 7 e 8."},
                {"line": 10, "vars": {"sb": "\"TC\"", "retornoPendente": "-1"}, "note": "catch concatena 'C' e agenda return -1."},
                {"line": 13, "vars": {"sb": "\"TCF\"", "stdout": "\"TCF \""}, "note": "finally concatena 'F' e imprime 'TCF ' antes de devolver -1."},
                {"line": 20, "vars": {"r": "-1", "stdout": "\"TCF -1\""}, "note": "main recebe r=-1 e imprime '-1'."}
            ]
        },
        {
            "id": "poo-s5-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: Iterator, HashMap e Exceções",
            "prompt": "<p>O método abaixo deveria remover itens com quantidade <code>&lt;= 0</code> do <code>Map</code>, consultar com segurança o estoque de <code>\"Mouse\"</code>, validar quantidade negativa e tratar exceções. Encontre os <strong>4 bugs</strong> indicando as linhas e correções.</p>",
            "numberedCode": [
                "import java.util.*;",
                "",
                "public class EstoqueService {",
                "    public static void processar(Map<String, Integer> estoque) {",
                "        try {",
                "            for (String item : estoque.keySet()) {",
                "                if (estoque.get(item) <= 0) {",
                "                    estoque.remove(item);",
                "                }",
                "            }",
                "            int qtdMouse = estoque.get(\"Mouse\");",
                "            if (qtdMouse < 0) throws new IllegalStateException(\"Negativo\");",
                "        } catch (Exception e) {",
                "            System.out.println(\"Erro geral: \" + e.getMessage());",
                "        } catch (NullPointerException e) {",
                "            System.out.println(\"Chave ausente!\");",
                "        }",
                "    }",
                "}"
            ],
            "bugs": [
                {
                    "line": 8,
                    "altLines": [6],
                    "problem": "Remover diretamente do Map dentro de um laço for-each sobre estoque.keySet() lança ConcurrentModificationException.",
                    "fix": "Usar Iterator<Map.Entry<String, Integer>> it = estoque.entrySet().iterator(); e chamar it.remove(), ou usar estoque.entrySet().removeIf(e -> e.getValue() <= 0).",
                    "explanation": "Remover via estoque.remove(item) durante for-each gera ConcurrentModificationException; use Iterator.remove() ou removeIf().",
                    "keywords": ["ConcurrentModificationException", "Iterator", "it.remove", "removeIf", "for-each"]
                },
                {
                    "line": 11,
                    "altLines": [],
                    "problem": "Se \"Mouse\" não existir no HashMap, estoque.get(\"Mouse\") retorna null e o unboxing automático para int lança NullPointerException.",
                    "fix": "int qtdMouse = estoque.getOrDefault(\"Mouse\", 0);",
                    "explanation": "Unboxing de null retornado por get(\"Mouse\") causa NullPointerException; use estoque.getOrDefault(\"Mouse\", 0).",
                    "keywords": ["getOrDefault", "null", "unboxing", "Mouse"]
                },
                {
                    "line": 12,
                    "altLines": [],
                    "problem": "Usa a palavra-chave throws (própria da assinatura do método) dentro do corpo do método em vez de throw.",
                    "fix": "if (qtdMouse < 0) throw new IllegalStateException(\"Negativo\");",
                    "explanation": "No corpo do método deve-se usar throw (sem 's') para lançar a exceção, não throws.",
                    "keywords": ["throw", "throws"]
                },
                {
                    "line": 15,
                    "altLines": [13],
                    "problem": "catch (NullPointerException e) está após catch (Exception e), tornando-se código inalcançável e gerando erro de compilação.",
                    "fix": "Mover o bloco catch (NullPointerException e) para antes de catch (Exception e).",
                    "explanation": "NullPointerException é subclasse de Exception; blocos catch mais específicos devem vir antes dos mais genéricos.",
                    "keywords": ["ordem", "antes", "inalcancavel", "Exception", "NullPointerException"]
                }
            ]
        },
        {
            "id": "poo-s5-q13",
            "part": 2,
            "type": "step_code",
            "points": 1.0,
            "title": "Implementação Guiada: Interface Descontavel, ArrayList e try/catch",
            "prompt": "<p>Responda à Parte A conceitual e implemente a solução em Java na Parte B.</p>",
            "partAPrompt": "Parte A (0,4 pt): Qual a diferença entre Comparable<T> e Comparator<T>, e por que capturar uma exceção específica (ex.: NumberFormatException) é melhor que capturar Exception genericamente?",
            "partAPoints": 0.4,
            "partAKeywords": ["Comparable", "Comparator", "natural", "externo", "NumberFormatException", "especifica"],
            "partAModel": "Comparable<T> define a ordenação natural interna da classe (compareTo), enquanto Comparator<T> define critérios externos reutilizáveis (compare) sem alterar a classe. Capturar exceções específicas como NumberFormatException evita mascarar outros bugs graves (como NullPointerException) e permite recuperação direcionada.",
            "partBPrompt": "Parte B (0,6 pt): Defina uma interface `Descontavel` com `double aplicar(double valor);` e uma classe `CupomPercentual implements Descontavel` que aplica um percentual de desconto `p` (0 a 100). Leia `n`, depois `n` tokens de preços em String; converta cada um com `Double.parseDouble` dentro de `try/catch (NumberFormatException e)` armazenando os válidos em um `ArrayList<Double>` e imprimindo `Invalido: <token>` nos inválidos. Leia o percentual `p`, aplique o cupom a cada item válido e imprima `Total: <soma>` com 2 casas decimais (`Locale.US`).",
            "partBPoints": 0.6,
            "ioExample": "Entrada:\n3\n100.0\nabc\n50.0\n10\n\nSaída:\nInvalido: abc\nTotal: 135.00",
            "starter": (
                "import java.util.*;\n\n"
                "interface Descontavel {\n"
                "    double aplicar(double valor);\n"
                "}\n\n"
                "class CupomPercentual implements Descontavel {\n"
                "    private final double percentual;\n"
                "    public CupomPercentual(double percentual) { this.percentual = percentual; }\n"
                "    @Override\n"
                "    public double aplicar(double valor) {\n"
                "        // Retorne valor com desconto de percentual%\n"
                "        return valor;\n"
                "    }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        sc.useLocale(Locale.US);\n"
                "        // Leia n, n tokens com try/catch(NumberFormatException), depois p, e imprima o total\n"
                "    }\n"
                "}\n"
            ),
            "tests": [
                {"in": "3\n100.0\nabc\n50.0\n10\n", "out": "Invalido: abc\nTotal: 135.00\n"},
                {"in": "2\n200.0\n100.0\n25\n", "out": "Total: 225.00\n"},
                {"in": "2\nx\ny\n15\n", "out": "Invalido: x\nInvalido: y\nTotal: 0.00\n"}
            ],
            "modelCode": (
                "import java.util.*;\n\n"
                "interface Descontavel {\n"
                "    double aplicar(double valor);\n"
                "}\n\n"
                "class CupomPercentual implements Descontavel {\n"
                "    private final double percentual;\n"
                "    public CupomPercentual(double percentual) {\n"
                "        this.percentual = percentual;\n"
                "    }\n"
                "    @Override\n"
                "    public double aplicar(double valor) {\n"
                "        return valor * (1.0 - percentual / 100.0);\n"
                "    }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        sc.useLocale(Locale.US);\n"
                "        int n = sc.nextInt();\n"
                "        List<Double> precos = new ArrayList<>();\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            String token = sc.next();\n"
                "            try {\n"
                "                precos.add(Double.parseDouble(token));\n"
                "            } catch (NumberFormatException e) {\n"
                "                System.out.println(\"Invalido: \" + token);\n"
                "            }\n"
                "        }\n"
                "        double p = sc.nextDouble();\n"
                "        Descontavel cupom = new CupomPercentual(p);\n"
                "        double total = 0.0;\n"
                "        for (double v : precos) {\n"
                "            total += cupom.aplicar(v);\n"
                "        }\n"
                "        System.out.printf(Locale.US, \"Total: %.2f%n\", total);\n"
                "    }\n"
                "}\n"
            ),
            "solutionNote": "CupomPercentual implementa Descontavel; o laço isola falhas de parsing com try/catch(NumberFormatException) guardando os preços válidos em ArrayList<Double> e somando com Locale.US."
        },
        {
            "id": "poo-s5-q14",
            "part": 2,
            "type": "code",
            "points": 2.0,
            "title": "Problema Completo: Vendas com Interface, Exceção Própria e HashMap",
            "prompt": (
                "<p>Implemente um programa Java (classe <code>Main</code>) que consolide vendas por categoria usando contratos, exceção de domínio e coleções:</p>"
                "<ol>"
                "<li>Defina <code>interface Calculavel { double calcularTotal(); }</code> e uma exceção própria <code>class ValorInvalidoException extends Exception</code>.</li>"
                "<li>Implemente <code>class ItemVenda implements Calculavel</code> com atributos <code>categoria</code> (String), <code>qtd</code> (int) e <code>precoUnit</code> (double). No construtor, se <code>qtd &lt;= 0</code> ou <code>precoUnit &lt;= 0</code>, lance <code>ValorInvalidoException</code>. <code>calcularTotal()</code> retorna <code>qtd * precoUnit</code>.</li>"
                "<li>No <code>main</code>, leia um inteiro <code>n</code> e depois <code>n</code> registros no formato <code>categoria qtd precoUnit</code>.</li>"
                "<li>Dentro de <code>try/catch (ValorInvalidoException e)</code>, instancie <code>ItemVenda</code>, adicione em uma <code>ArrayList&lt;ItemVenda&gt;</code> e acumule o total por categoria em um <code>HashMap&lt;String, Double&gt;</code> (usando <code>getOrDefault</code>). Em caso de exceção, imprima <code>Ignorado: &lt;categoria&gt;</code>.</li>"
                "<li>Ao final, ordene as chaves do mapa em ordem alfabética (ex.: <code>Collections.sort</code> sobre <code>ArrayList&lt;String&gt;</code>) e imprima cada categoria no formato <code>&lt;categoria&gt;: &lt;total&gt;</code> (2 casas decimais em <code>Locale.US</code>), terminando com <code>Itens validos: &lt;tamanho_lista&gt;</code>.</li>"
                "</ol>"
            ),
            "ioExample": "Entrada:\n4\nLivro 2 45.0\nEletronico -1 100.0\nLivro 1 30.0\nPapelaria 3 10.0\n\nSaída:\nIgnorado: Eletronico\nLivro: 120.00\nPapelaria: 30.00\nItens validos: 3",
            "starter": (
                "import java.util.*;\n\n"
                "interface Calculavel {\n"
                "    double calcularTotal();\n"
                "}\n\n"
                "class ValorInvalidoException extends Exception {\n"
                "    public ValorInvalidoException(String msg) { super(msg); }\n"
                "}\n\n"
                "class ItemVenda implements Calculavel {\n"
                "    // Atributos, construtor com throws ValorInvalidoException e calcularTotal()\n"
                "    @Override\n"
                "    public double calcularTotal() { return 0.0; }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        sc.useLocale(Locale.US);\n"
                "        // Leia n itens, trate ValorInvalidoException, consolide em HashMap e imprima ordenado\n"
                "    }\n"
                "}\n"
            ),
            "tests": [
                {
                    "in": "4\nLivro 2 45.0\nEletronico -1 100.0\nLivro 1 30.0\nPapelaria 3 10.0\n",
                    "out": "Ignorado: Eletronico\nLivro: 120.00\nPapelaria: 30.00\nItens validos: 3\n"
                },
                {
                    "in": "3\nCafe 2 12.5\nAgua 4 3.0\nCafe 1 12.5\n",
                    "out": "Agua: 12.00\nCafe: 37.50\nItens validos: 3\n"
                },
                {
                    "in": "2\nHardware 0 250.0\nSoftware 1 0.0\n",
                    "out": "Ignorado: Hardware\nIgnorado: Software\nItens validos: 0\n"
                }
            ],
            "modelCode": (
                "import java.util.*;\n\n"
                "interface Calculavel {\n"
                "    double calcularTotal();\n"
                "}\n\n"
                "class ValorInvalidoException extends Exception {\n"
                "    public ValorInvalidoException(String msg) {\n"
                "        super(msg);\n"
                "    }\n"
                "}\n\n"
                "class ItemVenda implements Calculavel {\n"
                "    private final String categoria;\n"
                "    private final int qtd;\n"
                "    private final double precoUnit;\n\n"
                "    public ItemVenda(String categoria, int qtd, double precoUnit) throws ValorInvalidoException {\n"
                "        if (qtd <= 0 || precoUnit <= 0) {\n"
                "            throw new ValorInvalidoException(\"Quantidade ou preco invalido\");\n"
                "        }\n"
                "        this.categoria = categoria;\n"
                "        this.qtd = qtd;\n"
                "        this.precoUnit = precoUnit;\n"
                "    }\n\n"
                "    public String getCategoria() { return categoria; }\n\n"
                "    @Override\n"
                "    public double calcularTotal() {\n"
                "        return qtd * precoUnit;\n"
                "    }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        sc.useLocale(Locale.US);\n"
                "        int n = sc.nextInt();\n"
                "        List<ItemVenda> validos = new ArrayList<>();\n"
                "        Map<String, Double> porCategoria = new HashMap<>();\n\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            String cat = sc.next();\n"
                "            int qtd = sc.nextInt();\n"
                "            double preco = sc.nextDouble();\n"
                "            try {\n"
                "                ItemVenda item = new ItemVenda(cat, qtd, preco);\n"
                "                validos.add(item);\n"
                "                double atual = porCategoria.getOrDefault(cat, 0.0);\n"
                "                porCategoria.put(cat, atual + item.calcularTotal());\n"
                "            } catch (ValorInvalidoException e) {\n"
                "                System.out.println(\"Ignorado: \" + cat);\n"
                "            }\n"
                "        }\n\n"
                "        List<String> chaves = new ArrayList<>(porCategoria.keySet());\n"
                "        Collections.sort(chaves);\n"
                "        for (String cat : chaves) {\n"
                "            System.out.printf(Locale.US, \"%s: %.2f%n\", cat, porCategoria.get(cat));\n"
                "        }\n"
                "        System.out.println(\"Itens validos: \" + validos.size());\n"
                "    }\n"
                "}\n"
            ),
            "solutionNote": "ItemVenda valida o invariante no construtor lançando ValorInvalidoException (checked); main captura por item para isolar falhas, consolida em HashMap com getOrDefault e ordena as chaves com Collections.sort."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo poo-interfaces-colecoes."""
    return {
        "topics": TOPICS_POO5,
        "mcqs": MCQ_POO5,
        "certo_errado": CERTO_ERRADO_POO5,
        "classical": CLASSICAL_POO5,
        "simulado": SIMULADO_POO5,
    }
