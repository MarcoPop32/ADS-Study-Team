"""Módulo 4 de Programação Orientada a Objetos (POO II) — Herança e Polimorfismo."""
from __future__ import annotations


TOPICS_POO4 = [
    {
        "id": "poo-4-1",
        "num": "4.1",
        "title": "Motivação da Herança (\"É-um\"): Reuso e Extensão com extends",
        "pdfRef": "Caelum Cap. 7 (7.1, pp. 84-87); Deitel Cap. 9 (9.1-9.2, pp. 319-321)",
        "summary": "Compreenda a relação de especialização 'é-um' (is-a) para reaproveitar atributos e comportamentos comuns em uma superclasse e estendê-los em subclasses usando extends.",
        "conceptHtml": (
            "<p>Em sistemas orientados a objetos, várias entidades compartilham características e comportamentos comuns, mas diferem em detalhes específicos. "
            "Em vez de copiar e colar atributos e métodos entre classes parecidas (o que duplica manutenção e bugs), a <strong>herança</strong> permite extrair o que é comum para uma <strong>superclasse</strong> (classe base) e especializar as diferenças em <strong>subclasses</strong> usando a palavra-chave <code>extends</code>.</p>"
            "<p><strong>Regra de ouro ('É-um'):</strong> Só aplique herança quando fizer sentido semântico dizer que <em>uma Subclasse É UM tipo de Superclasse</em> (ex.: <code>Gerente</code> <em>é um</em> <code>Funcionario</code>; <code>ContaPoupanca</code> <em>é uma</em> <code>Conta</code>). Se a relação for <em>'tem-um'</em> (ex.: <code>Carro</code> tem um <code>Motor</code>), use <strong>composição</strong>, nunca herança.</p>"
            "<p><strong>Ponte com ATP e POO I:</strong> Em C (ATP), simular extensões exigia duplicar campos de <code>struct</code> ou embutir uma struct no início da outra manualmente. Em Java, <code>class Gerente extends Funcionario</code> herda automaticamente os membros acessíveis da base e permite adicionar novos atributos (como <code>senha</code>) e novos métodos específicos.</p>"
        ),
        "language": "java",
        "code": """public class Funcionario {
    protected String nome;
    protected String cpf;
    protected double salario;

    public Funcionario(String nome, String cpf, double salario) {
        this.nome = nome;
        this.cpf = cpf;
        this.salario = salario;
    }

    public double getBonificacao() {
        return this.salario * 0.10;
    }

    public String getNome() {
        return this.nome;
    }
}

class Gerente extends Funcionario {
    private int senha;
    private int numSubordinados;

    public Gerente(String nome, String cpf, double salario, int senha, int numSubordinados) {
        super(nome, cpf, salario);
        this.senha = senha;
        this.numSubordinados = numSubordinados;
    }

    public boolean autenticar(int tentativa) {
        return this.senha == tentativa;
    }
}""",
        "logicSteps": [
            "Identifique atributos e métodos comuns a várias classes (ex.: nome, cpf, salario) e extraia-os para a superclasse Funcionario.",
            "Declare a subclasse com `class Gerente extends Funcionario`, estabelecendo a relação 'Gerente é um Funcionario'.",
            "Adicione na subclasse apenas o que é exclusivo dela (senha, numSubordinados e autenticar), evitando duplicação de código."
        ],
        "pitfall": (
            "Usar <code>extends</code> apenas para 'roubar' métodos de outra classe quando não existe relação <strong>'é-um'</strong> "
            "(ex.: <code>Pilha extends ArrayList</code> ou <code>Casa extends Endereco</code>). Isso expõe métodos inadequados da base e acopla as classes de forma frágil."
        ),
        "memoryDiagram": {
            "caption": "Objeto Gerente na Heap contém os campos herdados de Funcionario somados aos campos próprios de Gerente.",
            "cells": [
                {"idx": 0, "addr": "0x1000", "val": "0x7A00", "tag": "Gerente g (Stack)"},
                {"idx": 1, "addr": "0x7A00", "val": "nome=\"Ana\", cpf=\"111\", sal=5000", "tag": "Bloco herdado (Funcionario)"},
                {"idx": 2, "addr": "0x7A20", "val": "senha=1234, numSub=8", "tag": "Bloco estendido (Gerente)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-1",
                "tabLabel": "Extensão na Heap",
                "badge": "1D • Herança",
                "title": "Construção de Gerente estendendo Funcionario",
                "desc": "Veja a alocação conjunta dos campos herdados e específicos e o acesso a um método herdado.",
                "kind": "1d",
                "codeLines": [
                    "Gerente g = new Gerente(\"Ana\", \"111\", 5000.0, 1234, 8);",
                    "boolean ok = g.autenticar(1234);",
                    "double bonus = g.getBonificacao();"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"g": "0x7A00", "g.nome": "\"Ana\"", "g.salario": "5000.0", "g.senha": "1234"},
                        "note": "new Gerente(...) aloca espaço na Heap tanto para os campos de Funcionario quanto para os de Gerente.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "g", "val": "0x7A00", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x7A00", "label": "Funcionario", "val": "Ana | 5000", "active": True, "ptrs": ["g"]},
                            {"idx": 2, "addr": "0x7A20", "label": "Gerente", "val": "senha=1234 | sub=8", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"g": "0x7A00", "ok": "true"},
                        "note": "g.autenticar(1234) executa o método específico declarado em Gerente.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "g", "val": "0x7A00", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x7A00", "label": "Funcionario", "val": "Ana | 5000", "active": False, "ptrs": ["g"]},
                            {"idx": 2, "addr": "0x7A20", "label": "Gerente", "val": "senha=1234 -> true", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"g": "0x7A00", "ok": "true", "bonus": "500.0"},
                        "note": "g.getBonificacao() reutiliza o método herdado de Funcionario sem reescrevê-lo.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "g", "val": "0x7A00", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x7A00", "label": "Funcionario", "val": "5000 * 0.10 = 500", "active": True, "ptrs": ["g"]},
                            {"idx": 2, "addr": "0x7A20", "label": "Gerente", "val": "bonus=500.0", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-4-2",
        "num": "4.2",
        "title": "Superclasses, Subclasses e Hierarquia Única (Raiz Object)",
        "pdfRef": "Javanotes Cap. 5 (5.5.1-5.5.2, pp. 236-238); Caelum Cap. 14 (14.3, p. 183)",
        "summary": "Entenda a herança simples em Java (uma única superclasse direta por classe) e como toda classe sem extends explícito herda automaticamente de java.lang.Object.",
        "conceptHtml": (
            "<p>Diferentemente de C++, Java adota <strong>herança simples de classes</strong>: cada classe pode estender no máximo <strong>uma única superclasse direta</strong> (<code>class B extends A</code>). "
            "Essa decisão evita a ambiguidade conhecida como <em>problema do diamante</em> (quando duas superclasses definem o mesmo método ou estado).</p>"
            "<p><strong>A raiz universal <code>java.lang.Object</code>:</strong> Quando você escreve <code>class Produto { ... }</code> sem cláusula <code>extends</code>, o compilador insere implicitamente <code>extends Object</code>. "
            "Assim, toda a hierarquia de classes Java forma uma única árvore cuja raiz é <code>Object</code> — motivo pelo qual toda instância em Java herda métodos fundamentais como <code>toString()</code>, <code>equals(Object)</code>, <code>hashCode()</code> e <code>getClass()</code>.</p>"
            "<p><strong>Transitividade da herança:</strong> Se <code>Diretor extends Gerente</code> e <code>Gerente extends Funcionario</code>, então <code>Diretor</code> é subclasse direta de <code>Gerente</code> e subclasse indireta de <code>Funcionario</code> e de <code>Object</code>.</p>"
        ),
        "language": "java",
        "code": """class SerVivo {
    public String respirar() {
        return "Respirando";
    }
}

class Mamifero extends SerVivo {
    public String amamentar() {
        return "Amamentando";
    }
}

public class Cachorro extends Mamifero {
    @Override
    public String toString() {
        // Herdado de java.lang.Object no topo da hierarquia
        return "Cachorro [classe=" + getClass().getSimpleName() + "]";
    }

    public static void main(String[] args) {
        Cachorro dog = new Cachorro();
        Object obj = dog; // Todo objeto É UM Object
        System.out.println(dog.respirar());
        System.out.println(obj.toString());
    }
}""",
        "logicSteps": [
            "Java permite apenas uma superclasse direta após `extends`, formando uma árvore única de classes.",
            "Toda classe que não declara `extends` herda implicitamente de `java.lang.Object`.",
            "Métodos definidos no topo (como `toString()` e `getClass()` em `Object`, ou `respirar()` em `SerVivo`) propagam-se por toda a subárvore."
        ],
        "pitfall": (
            "Tentar herança múltipla de implementação escrevendo <code>class Anfíbio extends Terrestre, Aquatico</code> — isso gera erro de compilação em Java. "
            "Para múltiplos contratos comportamentais, Java utiliza <strong>interfaces</strong> (<code>implements</code>), tema do módulo seguinte."
        ),
        "memoryDiagram": {
            "caption": "Cadeia de tipos na árvore única: Cachorro -> Mamifero -> SerVivo -> Object.",
            "cells": [
                {"idx": 0, "addr": "Meta-0", "val": "java.lang.Object", "tag": "Raiz (toString, equals, getClass)"},
                {"idx": 1, "addr": "Meta-1", "val": "SerVivo extends Object", "tag": "Superclasse indireta (respirar)"},
                {"idx": 2, "addr": "Meta-2", "val": "Mamifero extends SerVivo", "tag": "Superclasse direta (amamentar)"},
                {"idx": 3, "addr": "0x8100", "val": "new Cachorro()", "tag": "Instância concreta na Heap"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-2",
                "tabLabel": "Raiz Object",
                "badge": "1D • Hierarquia",
                "title": "Compatibilidade com Object e métodos herdados",
                "desc": "Acompanhe o objeto Cachorro sendo referenciado por Object e executando toString() sobrescrito.",
                "kind": "1d",
                "codeLines": [
                    "Cachorro dog = new Cachorro();",
                    "Object obj = dog;",
                    "String s = obj.toString();"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"dog": "0x8100", "classeReal": "Cachorro"},
                        "note": "Instancia Cachorro na Heap; sua cadeia de tipos inclui Mamifero, SerVivo e Object.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "dog", "val": "0x8100", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x8100", "label": "Heap", "val": "Cachorro", "active": True, "ptrs": ["dog"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"dog": "0x8100", "obj": "0x8100"},
                        "note": "Como toda classe estende Object direta ou indiretamente, Object obj = dog é sempre válido.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "dog", "val": "0x8100", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x1008", "label": "obj", "val": "0x8100", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x8100", "label": "Heap", "val": "Cachorro", "active": False, "ptrs": ["dog", "obj"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"s": "\"Cachorro [classe=Cachorro]\""},
                        "note": "obj.toString() aciona a versão reescrita em Cachorro em tempo de execução.",
                        "cells": [
                            {"idx": 0, "addr": "0x1008", "label": "obj", "val": "0x8100", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x8100", "label": "toString()", "val": "Cachorro [...]", "active": True, "ptrs": ["obj"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-4-3",
        "num": "4.3",
        "title": "Construtores em Hierarquias e Chamada super(...)",
        "pdfRef": "Deitel Cap. 9 (9.4.3-9.4.5, pp. 330-338); Javanotes Cap. 5 (5.6.2-5.6.3, pp. 248-250)",
        "summary": "Compreenda o encadeamento obrigatório de construtores (constructor chaining): construtores não são herdados, e super(...) deve inicializar a parte da superclasse antes da subclasse.",
        "conceptHtml": (
            "<p><strong>Regra fundamental:</strong> Subclasses <strong>não herdam construtores</strong> da superclasse. Contudo, ao instanciar uma subclasse, toda a parte herdada da superclasse precisa ser construída e inicializada primeiro para manter seus invariantes válidos.</p>"
            "<p><strong>Encadeamento (Constructor Chaining):</strong> A <strong>primeira instrução</strong> de qualquer construtor de subclasse deve ser uma chamada a <code>super(...)</code> (construtor da superclasse) ou <code>this(...)</code> (outro construtor da mesma classe). "
            "Se você omitir ambos, o compilador insere automaticamente <code>super();</code> sem argumentos. A execução sobe até <code>Object()</code> e depois executa os corpos de cima para baixo (superclasse → subclasse).</p>"
            "<p><strong>Atenção ao construtor parametrizado:</strong> Se a superclasse definir um construtor com parâmetros (ex.: <code>Conta(String titular)</code>) e não declarar um construtor vazio <code>Conta()</code>, a subclasse é <strong>obrigada</strong> a chamar explicitamente <code>super(titular)</code> na 1ª linha de seu construtor, caso contrário ocorre erro de compilação.</p>"
        ),
        "language": "java",
        "code": """class Pessoa {
    protected String nome;

    public Pessoa(String nome) {
        this.nome = nome;
        System.out.println("1. Construtor Pessoa");
    }
}

class Aluno extends Pessoa {
    private String matricula;

    public Aluno(String nome, String matricula) {
        super(nome); // Obrigatorio: 1a linha, pois Pessoa nao tem Pessoa()
        this.matricula = matricula;
        System.out.println("2. Construtor Aluno");
    }

    public Aluno(String nome) {
        this(nome, "PENDENTE"); // Delega ao outro construtor de Aluno
    }
}

public class TesteConstrutor {
    public static void main(String[] args) {
        Aluno a = new Aluno("Lucas", "2026001");
    }
}""",
        "logicSteps": [
            "Ao executar `new Aluno(\"Lucas\", \"2026001\")`, a JVM aloca a memória zerada na Heap e entra no construtor de Aluno.",
            "A primeira instrução `super(nome)` transfere a execução para `Pessoa(String)`, que chama `Object()` e inicializa `this.nome`.",
            "Somente após o retorno de `super(nome)`, o construtor de `Aluno` inicializa `this.matricula`."
        ],
        "pitfall": (
            "Colocar qualquer comando antes de <code>super(...)</code> (ex.: <code>this.matricula = matricula; super(nome);</code>) ou omitir <code>super(args)</code> quando a superclasse não tem construtor sem parâmetros. "
            "Ambos os erros impedem a compilação."
        ),
        "memoryDiagram": {
            "caption": "Ordem de inicialização de cima para baixo: Object() -> Pessoa(nome) -> Aluno(nome, matricula).",
            "cells": [
                {"idx": 0, "addr": "Stack-2", "val": "Pessoa(nome)", "tag": "1º corpo a concluir (nome=\"Lucas\")"},
                {"idx": 1, "addr": "Stack-1", "val": "Aluno(nome, mat)", "tag": "2º corpo a concluir (mat=\"2026001\")"},
                {"idx": 2, "addr": "Heap 0x4200", "val": "nome=\"Lucas\", matricula=\"2026001\"", "tag": "Objeto íntegro"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-3",
                "tabLabel": "Constructor Chain",
                "badge": "1D • Construtores",
                "title": "Ordem de execução com super(...) na cadeia",
                "desc": "Observe a subida até Pessoa e a inicialização dos atributos de cima para baixo.",
                "kind": "1d",
                "codeLines": [
                    "Aluno a = new Aluno(\"Lucas\", \"2026001\");",
                    "super(nome); // em Pessoa: this.nome = nome;",
                    "this.matricula = matricula;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"nome": "null", "matricula": "null"},
                        "note": "Aloca o objeto Aluno na Heap com campos zerados (null) e inicia Aluno(String, String).",
                        "cells": [
                            {"idx": 0, "addr": "0x4200", "label": "nome", "val": "null", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x4208", "label": "matricula", "val": "null", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"nome": "\"Lucas\"", "matricula": "null"},
                        "note": "super(nome) executa o construtor de Pessoa antes de qualquer linha de Aluno.",
                        "cells": [
                            {"idx": 0, "addr": "0x4200", "label": "nome", "val": "\"Lucas\"", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x4208", "label": "matricula", "val": "null", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"nome": "\"Lucas\"", "matricula": "\"2026001\""},
                        "note": "Com a superclasse inicializada, Aluno atribui this.matricula e devolve a referência.",
                        "cells": [
                            {"idx": 0, "addr": "0x4200", "label": "nome", "val": "\"Lucas\"", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x4208", "label": "matricula", "val": "\"2026001\"", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-4-4",
        "num": "4.4",
        "title": "Modificador protected: Quando Usar e Alternativas Mais Seguras",
        "pdfRef": "Caelum Cap. 7 (7.8, p. 99); Deitel Cap. 9 (9.3 & 9.4.4, pp. 321, 332)",
        "summary": "Compreenda o alcance real de protected (subclasses em qualquer pacote + classes do mesmo pacote) e por que manter atributos private com métodos protegidos ou getters é mais seguro.",
        "conceptHtml": (
            "<p>Atributos <code>private</code> de uma superclasse <strong>não podem ser acessados diretamente</strong> por suas subclasses (embora existam dentro do objeto na Heap, seu acesso exige getters/setters da superclasse). Para permitir acesso direto aos filhos, Java oferece o modificador <code>protected</code>.</p>"
            "<p><strong>Alcance exato de <code>protected</code> em Java:</strong> Um membro <code>protected</code> fica visível para: (1) a própria classe, (2) <strong>todas as subclasses</strong> (mesmo em outros pacotes) e (3) <strong>todas as outras classes do mesmo pacote</strong> (atenção: em Java, <code>protected</code> é mais aberto que o modificador padrão de pacote!).</p>"
            "<p><strong>Alternativa mais segura:</strong> Expor campos como <code>protected double saldo</code> quebra o encapsulamento — qualquer subclasse (ou classe vizinha no pacote) pode colocar <code>saldo = -500</code> ignorando validações. Na maioria dos projetos, prefira manter os atributos <code>private</code> na superclasse e oferecer métodos <code>protected</code> controlados (ou <code>public</code> getters/setters com invariantes).</p>"
        ),
        "language": "java",
        "code": """package banco;

public class ContaBase {
    private double saldo; // Invariante protegido: saldo >= 0

    public ContaBase(double saldoInicial) {
        this.saldo = Math.max(0.0, saldoInicial);
    }

    public double getSaldo() {
        return this.saldo;
    }

    // Subclasses podem ajustar o saldo apenas por regra controlada
    protected boolean creditarInterno(double valor) {
        if (valor <= 0.0) return false;
        this.saldo += valor;
        return true;
    }
}

class ContaEspecial extends ContaBase {
    public ContaEspecial(double inicial) {
        super(inicial);
    }

    public void aplicarBonus() {
        // this.saldo += 50; // Erro de compilacao: saldo e private!
        creditarInterno(getSaldo() * 0.02); // Seguro: preserva invariantes
    }
}""",
        "logicSteps": [
            "Atributos `private` permanecem isolados dentro da superclasse, impedindo que subclasses quebrem invariantes diretamente.",
            "O modificador `protected` abre visibilidade tanto para subclasses (em qualquer pacote) quanto para classes do mesmo pacote.",
            "Como boa prática, prefira atributos `private` combinados com métodos `protected` ou `public` que validem pré-condições."
        ],
        "pitfall": (
            "Acreditar que <code>protected</code> libera acesso <em>apenas</em> para subclasses. Em Java, qualquer classe não relacionada que esteja no <strong>mesmo pacote</strong> também enxerga membros <code>protected</code>!"
        ),
        "memoryDiagram": {
            "caption": "Visibilidade dos modificadores em relação à classe, mesmo pacote, subclasse externa e mundo externo.",
            "cells": [
                {"idx": 0, "addr": "private", "val": "Só na própria classe", "tag": "Subclasse precisa de método"},
                {"idx": 1, "addr": "(package)", "val": "Classe + mesmo pacote", "tag": "Subclasse em outro pkg não vê"},
                {"idx": 2, "addr": "protected", "val": "Classe + mesmo pkg + subclasses", "tag": "Mais amplo que package"},
                {"idx": 3, "addr": "public", "val": "Qualquer classe", "tag": "Contrato público"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-4",
                "tabLabel": "Acesso Encapsulado",
                "badge": "1D • protected",
                "title": "Subclasse operando via método protected sem violar private",
                "desc": "Acompanhe ContaEspecial chamando creditarInterno() para atualizar saldo private.",
                "kind": "1d",
                "codeLines": [
                    "ContaEspecial ce = new ContaEspecial(1000.0);",
                    "double bonus = ce.getSaldo() * 0.02;",
                    "ce.creditarInterno(bonus);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ce.saldo (private)": "1000.0"},
                        "note": "Construtor de ContaBase valida e armazena saldo=1000.0 no campo privado.",
                        "cells": [
                            {"idx": 0, "addr": "0x3100", "label": "saldo (private)", "val": "1000.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ce.saldo (private)": "1000.0", "bonus": "20.0"},
                        "note": "Subclasse lê o valor via getter público getSaldo() = 1000.0 e calcula bonus = 20.0.",
                        "cells": [
                            {"idx": 0, "addr": "0x3100", "label": "saldo (private)", "val": "1000.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "bonus", "val": "20.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ce.saldo (private)": "1020.0", "retorno": "true"},
                        "note": "creditarInterno(20.0) valida valor > 0 e soma com segurança dentro de ContaBase.",
                        "cells": [
                            {"idx": 0, "addr": "0x3100", "label": "saldo (private)", "val": "1020.0", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-4-5",
        "num": "4.5",
        "title": "Reescrita de Métodos (@Override) vs. Sobrecarga (Overload)",
        "pdfRef": "Caelum Cap. 7 (7.2-7.3, pp. 88-89); Deitel Cap. 9 (9.4.3, p. 330)",
        "summary": "Distinga com precisão reescrita (@Override, mesma assinatura e tipo de retorno compatível na subclasse) de sobrecarga (mesmo nome, parâmetros diferentes).",
        "conceptHtml": (
            "<p>A <strong>reescrita (Overriding)</strong> ocorre quando uma subclasse fornece uma nova implementação para um método herdado da superclasse mantendo <strong>exatamente o mesmo nome e a mesma lista de parâmetros</strong> (e tipo de retorno idêntico ou subtipo covariante, com visibilidade igual ou maior).</p>"
            "<p><strong>Importância da anotação <code>@Override</code>:</strong> Embora opcional sintaticamente, usar <code>@Override</code> faz o compilador verificar em tempo de compilação se o método realmente reescreve algum método da superclasse. Se você errar um parâmetro ou o nome do método, o compilador acusa erro imediatamente em vez de criar silenciosamente um método novo!</p>"
            "<p><strong>Sobrecarga (Overloading) vs. Reescrita:</strong> Na <em>sobrecarga</em>, criamos vários métodos com o mesmo nome mas <strong>listas de parâmetros diferentes</strong> (quantidade ou tipos). A escolha da sobrecarga é estática (compilação), enquanto a escolha da reescrita é dinâmica (execução).</p>"
        ),
        "language": "java",
        "code": """class Impressora {
    public void imprimir(String texto) {
        System.out.println("[Padrão] " + texto);
    }

    // Sobrecarga (Overload): lista de parametros diferente na mesma classe
    public void imprimir(String texto, int copias) {
        for (int i = 0; i < copias; i++) {
            imprimir(texto);
        }
    }
}

class ImpressoraLaser extends Impressora {
    // Reescrita (Override): mesma assinatura imprimir(String)
    @Override
    public void imprimir(String texto) {
        System.out.println("[Laser HD] " + texto);
    }
}""",
        "logicSteps": [
            "Reescrita (@Override) exige mesmo nome, mesma lista de parâmetros, retorno igual ou covariante e visibilidade não mais restritiva.",
            "Sobrecarga (Overload) altera a lista de parâmetros (número ou tipos) mantendo o mesmo nome do método.",
            "Sempre anote reescritas com `@Override` para transformar erros acidentais de assinatura em erros de compilação."
        ],
        "pitfall": (
            "Achar que mudar apenas o <strong>tipo de retorno</strong> faz sobrecarga, ou mudar um parâmetro pensando estar reescrevendo sem colocar <code>@Override</code>. "
            "Também é proibido reduzir a visibilidade na reescrita (ex.: tentar mudar <code>public</code> na superclasse para <code>protected</code> ou <code>private</code> na subclasse)."
        ),
        "memoryDiagram": {
            "caption": "Tabela de métodos (vtable conceitual): Override substitui a entrada herdada; Overload adiciona nova assinatura.",
            "cells": [
                {"idx": 0, "addr": "VTable[0]", "val": "imprimir(String) -> ImpressoraLaser", "tag": "Override (substituiu)"},
                {"idx": 1, "addr": "VTable[1]", "val": "imprimir(String, int) -> Impressora", "tag": "Overload (assinatura distinta)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-5",
                "tabLabel": "Override vs Overload",
                "badge": "1D • Assinaturas",
                "title": "Resolução de chamada sobrecarregada e reescrita",
                "desc": "Veja a sobrecarga imprimir(String, int) na base invocando a versão reescrita imprimir(String) da subclasse.",
                "kind": "1d",
                "codeLines": [
                    "Impressora imp = new ImpressoraLaser();",
                    "imp.imprimir(\"Relatorio\", 2);",
                    "  -> dentro do loop: imprimir(\"Relatorio\");"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"tipoEstatico": "Impressora", "tipoReal": "ImpressoraLaser"},
                        "note": "imp aponta para um objeto ImpressoraLaser na Heap.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "imp", "val": "0x6000 (Laser)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"assinatura": "imprimir(String, int)", "copias": "2"},
                        "note": "Compilador resolve a sobrecarga imprimir(String, int), herdada de Impressora.",
                        "cells": [
                            {"idx": 0, "addr": "0x6000", "label": "metodo", "val": "Impressora.imprimir(Str, int)", "active": True, "ptrs": ["imp"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"i": "0..1", "saida": "[Laser HD] Relatorio"},
                        "note": "Cada chamada interna imprimir(texto) sofre despacho dinâmico e executa ImpressoraLaser.imprimir(String)!",
                        "cells": [
                            {"idx": 0, "addr": "0x6000", "label": "despacho", "val": "ImpressoraLaser.imprimir(Str)", "active": True, "ptrs": ["imp"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-4-6",
        "num": "4.6",
        "title": "Invocando super.metodo() e Impedindo Reescrita com final",
        "pdfRef": "Caelum Cap. 7 (7.3, p. 89); Javanotes Cap. 5 (5.6.2, p. 248)",
        "summary": "Reutilize a lógica da superclasse dentro de um método reescrito usando super.metodo() e saiba quando selar métodos ou classes com final.",
        "conceptHtml": (
            "<p>Muitas vezes, ao reescrever um método na subclasse, você não quer descartar completamente o comportamento da superclasse, mas sim <strong>estendê-lo</strong> (somar um bônus, adicionar um log ou aplicar uma taxa extra). "
            "Para chamar a versão original definida na superclasse sem entrar em recursão infinita, usa-se <code>super.nomeDoMetodo(...)</code>.</p>"
            "<p><strong>Palavra-chave <code>final</code> em herança:</strong></p>"
            "<ul>"
            "<li><strong>Método <code>final</code>:</strong> Pode ser herdado e chamado normalmente pelas subclasses, mas <strong>não pode ser reescrito</strong> (<code>@Override</code> proibido). Útil para garantir regras de segurança ou invariantes críticos.</li>"
            "<li><strong>Classe <code>final</code>:</strong> <strong>Não pode ter subclasses</strong> (<code>extends</code> proibido). Exemplos clássicos na biblioteca padrão Java são <code>String</code>, <code>Integer</code> e <code>Math</code>, garantindo imutabilidade e segurança.</li>"
            "</ul>"
        ),
        "language": "java",
        "code": """class Empregado {
    protected double salario;

    public Empregado(double salario) {
        this.salario = salario;
    }

    public double calcularBonus() {
        return this.salario * 0.10;
    }

    // Subclasses nao podem alterar a regra de calculo do INSS
    public final double descontoFixo() {
        return this.salario * 0.08;
    }
}

class Diretor extends Empregado {
    public Diretor(double salario) {
        super(salario);
    }

    @Override
    public double calcularBonus() {
        // Reaproveita os 10% da base e soma R$ 1000 fixos
        return super.calcularBonus() + 1000.0;
    }
}

final class ConfigSistema {
    public static final String VERSAO = "2.0";
}""",
        "logicSteps": [
            "Dentro de um método reescrito, `super.metodo()` invoca diretamente a implementação da superclasse imediata, evitando recursão infinita.",
            "Marcar um método como `final` impede que qualquer subclasse o reescreva com `@Override`.",
            "Marcar uma classe como `final` (como `String`) bloqueia totalmente a herança dessa classe."
        ],
        "pitfall": (
            "Escrever <code>return calcularBonus() + 1000.0;</code> dentro de <code>Diretor.calcularBonus()</code> esquecendo o prefixo <code>super.</code>! "
            "Sem <code>super.</code>, o método chama a si mesmo indefinidamente até causar <code>StackOverflowError</code>."
        ),
        "memoryDiagram": {
            "caption": "Diferença entre chamar calcularBonus() (recursão na subclasse) e super.calcularBonus() (sobe na tabela da superclasse).",
            "cells": [
                {"idx": 0, "addr": "Frame-1", "val": "Diretor.calcularBonus()", "tag": "Chama super.calcularBonus()"},
                {"idx": 1, "addr": "Frame-2", "val": "Empregado.calcularBonus()", "tag": "Retorna 5000 * 0.10 = 500.0"},
                {"idx": 2, "addr": "Retorno", "val": "500.0 + 1000.0 = 1500.0", "tag": "Resultado final sem recursão"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-6",
                "tabLabel": "super.metodo()",
                "badge": "1D • Reuso",
                "title": "Execução de super.calcularBonus() em Diretor",
                "desc": "Acompanhe a pilha de chamadas ao estender o cálculo da superclasse.",
                "kind": "1d",
                "codeLines": [
                    "Diretor d = new Diretor(5000.0);",
                    "double b = d.calcularBonus();",
                    "  -> super.calcularBonus() + 1000.0"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"d.salario": "5000.0"},
                        "note": "Instancia Diretor com salário base 5000.0 via super(salario).",
                        "cells": [
                            {"idx": 0, "addr": "0x5000", "label": "d.salario", "val": "5000.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"frameAtual": "Diretor.calcularBonus"},
                        "note": "Inicia execução em Diretor.calcularBonus().",
                        "cells": [
                            {"idx": 0, "addr": "Stack-1", "label": "Diretor", "val": "aguardando super", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"superRet": "500.0", "b": "1500.0"},
                        "note": "super.calcularBonus() executa Empregado (500.0); Diretor soma +1000.0 e retorna 1500.0.",
                        "cells": [
                            {"idx": 0, "addr": "Stack-2", "label": "Empregado", "val": "500.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack-1", "label": "Diretor", "val": "1500.0", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-4-7",
        "num": "4.7",
        "title": "Polimorfismo: Referência de Superclasse para Subclasse (Upcasting)",
        "pdfRef": "Caelum Cap. 7 (7.4-7.5, pp. 90-93); Deitel Cap. 10 (10.1-10.2, pp. 347-349)",
        "summary": "Entenda como uma variável do tipo da superclasse pode referenciar objetos de qualquer subclasse (upcasting implícito) e o que é permitido acessar através dessa referência.",
        "conceptHtml": (
            "<p><strong>Polimorfismo</strong> ('muitas formas') é a capacidade de tratar objetos de diferentes subclasses de maneira uniforme através de uma referência da superclasse comum. "
            "Se <code>Gerente extends Funcionario</code>, então todo gerente <em>é um</em> funcionário, logo <code>Funcionario f = new Gerente(...);</code> é perfeitamente válido e automático (<strong>upcasting implícito</strong>).</p>"
            "<p><strong>Tipo estático vs. tipo dinâmico:</strong></p>"
            "<ul>"
            "<li><strong>Tipo da variável (compilação):</strong> Define <em>quais métodos podem ser chamados</em> no código-fonte. Através de <code>Funcionario f</code>, o compilador só permite chamar métodos declarados em <code>Funcionario</code> (ou <code>Object</code>) — tentar chamar <code>f.autenticar(123)</code> (exclusivo de <code>Gerente</code>) dá erro de compilação!</li>"
            "<li><strong>Tipo do objeto na Heap (execução):</strong> Define <em>qual implementação</em> será executada quando um método reescrito for chamado.</li>"
            "</ul>"
        ),
        "language": "java",
        "code": """class Animal {
    public String emitirSom() {
        return "Som genérico";
    }
}

class Gato extends Animal {
    @Override
    public String emitirSom() {
        return "Miau";
    }

    public void arranharSofa() {
        System.out.println("Arranhando!");
    }
}

public class TesteUpcasting {
    public static void main(String[] args) {
        Animal a = new Gato(); // Upcasting implicito: Gato E UM Animal
        System.out.println(a.emitirSom()); // Valido: Animal possui emitirSom()
        // a.arranharSofa(); // ERRO de compilacao: Animal nao possui arranharSofa()
    }
}""",
        "logicSteps": [
            "Upcasting (`Superclasse ref = new Subclasse()`) é sempre seguro e implícito, pois toda subclasse satisfaz o contrato da superclasse.",
            "O compilador valida as chamadas de método olhando exclusivamente para o tipo declarado da variável (`Animal a`).",
            "Métodos exclusivos da subclasse (`arranharSofa()`) ficam ocultos através da referência da superclasse."
        ],
        "pitfall": (
            "Confundir o que a variável <em>pode chamar em compilação</em> com o objeto que ela <em>aponta na Heap</em>. "
            "Mesmo sabendo que <code>a</code> guarda um <code>Gato</code> na memória, o compilador recusa <code>a.arranharSofa()</code> porque o tipo estático de <code>a</code> é <code>Animal</code>."
        ),
        "memoryDiagram": {
            "caption": "Visão restrita da referência Animal (Stack) apontando para um objeto completo Gato (Heap).",
            "cells": [
                {"idx": 0, "addr": "0x1000", "val": "0x9000", "tag": "Animal a (enxerga contrato Animal)"},
                {"idx": 1, "addr": "0x9000", "val": "Objeto Gato real", "tag": "Tem emitirSom() [Miau] e arranharSofa()"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-7",
                "tabLabel": "Upcasting",
                "badge": "1D • Polimorfismo",
                "title": "Tipo estático (compilador) vs. tipo real (Heap)",
                "desc": "Observe a referência Animal recebendo Gato e resolvendo emitirSom().",
                "kind": "1d",
                "codeLines": [
                    "Gato g = new Gato();",
                    "Animal a = g;",
                    "String som = a.emitirSom();"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"g": "0x9000", "g.tipoReal": "Gato"},
                        "note": "Objeto Gato é criado na Heap em 0x9000.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "g (Gato)", "val": "0x9000", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0x9000", "label": "Heap", "val": "Gato", "active": True, "ptrs": ["g"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"g": "0x9000", "a": "0x9000", "a.tipoEstatico": "Animal"},
                        "note": "Upcasting: a copia o endereço 0x9000 (aliasing). Nenhum objeto novo é criado!",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "g (Gato)", "val": "0x9000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x1008", "label": "a (Animal)", "val": "0x9000", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "0x9000", "label": "Heap", "val": "Gato", "active": False, "ptrs": ["g", "a"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"som": "\"Miau\""},
                        "note": "Compilador autoriza emitirSom() pois existe em Animal; JVM executa a versão de Gato -> \"Miau\".",
                        "cells": [
                            {"idx": 0, "addr": "0x1008", "label": "a (Animal)", "val": "0x9000", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x9000", "label": "Gato.emitirSom()", "val": "\"Miau\"", "active": True, "ptrs": ["a"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-4-8",
        "num": "4.8",
        "title": "Ligação Dinâmica (Dynamic Dispatch): Compilação vs. Heap em Execução",
        "pdfRef": "Javanotes Cap. 5 (5.5.4, pp. 242-243); Deitel Cap. 10 (10.2, pp. 348-350)",
        "summary": "Entenda como a JVM decide em tempo de execução qual versão de um método reescrito executar consultando a classe real do objeto na Heap, inclusive quando chamado via this dentro da superclasse.",
        "conceptHtml": (
            "<p>Em Java, <strong>todos os métodos de instância não-private e não-final/static usam ligação dinâmica (dynamic binding / late binding)</strong> por padrão (diferente de C++, onde é preciso declarar <code>virtual</code>).</p>"
            "<p><strong>Como funciona passo a passo:</strong> Quando o código chama <code>ref.metodo()</code>, o compilador apenas verifica se a assinatura existe no tipo estático de <code>ref</code>. Durante a execução, a JVM segue o ponteiro <code>ref</code> até a Heap, descobre a <strong>classe concreta real</strong> do objeto e sobe na hierarquia até encontrar a implementação mais específica de <code>metodo()</code>.</p>"
            "<p><strong>Consequência poderosa (chamada polimórfica interna):</strong> Se um método da superclasse (ex.: <code>resumo()</code>) chamar <code>this.calcularSalario()</code>, e o objeto na Heap for uma subclasse que reescreveu <code>calcularSalario()</code>, o despacho dinâmico chamará a versão da <strong>subclasse</strong>! Contudo, métodos <code>static</code> e atributos usam ligação <em>estática</em> (compilação).</p>"
        ),
        "language": "java",
        "code": """class Forma {
    public double area() {
        return 0.0;
    }

    public void imprimirFicha() {
        // 'this' em execucao pode ser Circulo ou Retangulo!
        System.out.printf("Tipo=%s | Area=%.1f%n",
            this.getClass().getSimpleName(), this.area());
    }
}

class Retangulo extends Forma {
    private double l, a;
    public Retangulo(double l, double a) { this.l = l; this.a = a; }

    @Override
    public double area() {
        return l * a;
    }
}

public class DemoDispatch {
    public static void main(String[] args) {
        Forma f = new Retangulo(4.0, 5.0);
        f.imprimirFicha(); // Saida: Tipo=Retangulo | Area=20.0
    }
}""",
        "logicSteps": [
            "O compilador verifica em tempo de compilação apenas se `imprimirFicha()` existe no tipo estático `Forma`.",
            "Em execução, `f` aponta para um `Retangulo` na Heap; `imprimirFicha()` é herdado de `Forma` e começa a executar.",
            "Dentro de `imprimirFicha()`, `this.area()` usa ligação dinâmica sobre `this` (`Retangulo`), executando `Retangulo.area()` = `20.0`."
        ],
        "pitfall": (
            "Chamar um método reescrito <strong>dentro do construtor da superclasse</strong>! Nesse momento, a subclasse ainda não executou seu construtor e seus atributos estão zerados (<code>0</code> ou <code>null</code>), gerando bugs sutis."
        ),
        "memoryDiagram": {
            "caption": "Resolução dinâmica: f -> Heap (Retangulo) -> Ponteiro de classe (vtable de Retangulo) -> area() = 20.0.",
            "cells": [
                {"idx": 0, "addr": "0x1000", "val": "0xA100", "tag": "Forma f (Stack)"},
                {"idx": 1, "addr": "0xA100", "val": "klass=Retangulo, l=4.0, a=5.0", "tag": "Objeto na Heap"},
                {"idx": 2, "addr": "VTable", "val": "imprimirFicha->Forma | area->Retangulo", "tag": "Despacho dinâmico"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-8",
                "tabLabel": "Dynamic Dispatch",
                "badge": "1D • Execução",
                "title": "Despacho dinâmico de this.area() dentro da superclasse",
                "desc": "Acompanhe f.imprimirFicha() chamando area() polimorficamente na Heap.",
                "kind": "1d",
                "codeLines": [
                    "Forma f = new Retangulo(4.0, 5.0);",
                    "f.imprimirFicha();",
                    "  -> this.area() resolve para Retangulo.area()"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"f": "0xA100", "classeReal": "Retangulo", "l": "4.0", "a": "5.0"},
                        "note": "Objeto Retangulo (4x5) alocado em 0xA100; referência f tem tipo estático Forma.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "f (Forma)", "val": "0xA100", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0xA100", "label": "Heap", "val": "Retangulo(4,5)", "active": True, "ptrs": ["f"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"metodo": "Forma.imprimirFicha", "this": "0xA100"},
                        "note": "Retangulo não reescreveu imprimirFicha(), logo executa o método herdado de Forma com this=0xA100.",
                        "cells": [
                            {"idx": 0, "addr": "Stack-1", "label": "this", "val": "0xA100 (Retangulo)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"this.area()": "20.0", "stdout": "Tipo=Retangulo | Area=20.0"},
                        "note": "A chamada this.area() consulta a vtable de 0xA100 (Retangulo) e retorna 20.0 em vez de 0.0.",
                        "cells": [
                            {"idx": 0, "addr": "VTable", "label": "Retangulo.area", "val": "4.0 * 5.0 = 20.0", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-4-9",
        "num": "4.9",
        "title": "Coleções Polimórficas e Folha de Pagamento",
        "pdfRef": "Deitel Cap. 10 (10.5, pp. 353-365); Caelum Cap. 7 (7.4, pp. 90-92)",
        "summary": "Aplique o polimorfismo na prática criando coleções heterogêneas (arrays ou ArrayList<Superclasse>) capazes de processar novos subtipos sem alterar o laço controlador.",
        "conceptHtml": (
            "<p>O verdadeiro ganho arquitetural do polimorfismo aparece quando combinamos <strong>coleções tipadas pela superclasse</strong> (como <code>Funcionario[]</code> ou <code>ArrayList&lt;Funcionario&gt;</code>) com laços genéricos.</p>"
            "<p><strong>Exemplo clássico — Folha de Pagamento / Controle de Bonificações (Deitel Cap. 10 / Caelum Cap. 7):</strong> Em vez de escrever um bloco <code>if/else</code> gigante perguntando o cargo de cada funcionário para calcular o pagamento, você percorre a lista com um único <code>for (Funcionario f : equipe)</code> e soma <code>f.calcularPagamento()</code>.</p>"
            "<p><strong>Extensibilidade (Princípio Aberto/Fechado):</strong> Se amanhã a empresa criar um novo tipo <code>VendedorComissionado extends Funcionario</code>, o código do controlador da folha de pagamento <strong>não precisa de nenhuma alteração</strong> — basta adicionar a nova instância na lista!</p>"
        ),
        "language": "java",
        "code": """import java.util.ArrayList;

class Funcionario {
    protected String nome;
    protected double salarioBase;

    public Funcionario(String nome, double salarioBase) {
        this.nome = nome;
        this.salarioBase = salarioBase;
    }

    public double calcularPagamento() {
        return salarioBase;
    }
}

class Comissionado extends Funcionario {
    private double vendas, taxa;
    public Comissionado(String nome, double base, double vendas, double taxa) {
        super(nome, base);
        this.vendas = vendas;
        this.taxa = taxa;
    }
    @Override
    public double calcularPagamento() {
        return super.calcularPagamento() + vendas * taxa;
    }
}

public class FolhaPagamento {
    public static double totalizar(ArrayList<Funcionario> lista) {
        double total = 0.0;
        for (Funcionario f : lista) {
            total += f.calcularPagamento(); // Polimorfismo puro: sem if/else de tipos!
        }
        return total;
    }
}""",
        "logicSteps": [
            "Armazene instâncias de diferentes subclasses dentro de uma única coleção da superclasse (`ArrayList<Funcionario>`).",
            "No laço `for-each`, cada elemento é acessado pelo contrato comum (`Funcionario f`).",
            "Cada chamada `f.calcularPagamento()` executa a fórmula específica da subclasse real na Heap, mantendo o totalizador fechado para modificação e aberto para novos cargos."
        ],
        "pitfall": (
            "Substituir o polimorfismo por uma cadeia de <code>if (f instanceof Gerente) ... else if (f instanceof Comissionado) ...</code> para fazer um cálculo que deveria ser um método sobrescrito. "
            "Isso destrói o polimorfismo e força editar o laço sempre que surgir uma nova subclasse."
        ),
        "memoryDiagram": {
            "caption": "ArrayList<Funcionario> contém ponteiros homogêneos (Funcionario) apontando para instâncias heterogêneas na Heap.",
            "cells": [
                {"idx": 0, "addr": "lista[0]", "val": "0x2000", "tag": "-> Funcionario(\"Ana\", 3000)"},
                {"idx": 1, "addr": "lista[1]", "val": "0x2100", "tag": "-> Comissionado(\"Beto\", 2000, 10000*0.1)"},
                {"idx": 2, "addr": "total", "val": "6000.0", "tag": "3000.0 + 3000.0 via despacho dinâmico"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-9",
                "tabLabel": "Folha Polimórfica",
                "badge": "1D • Coleção",
                "title": "Iteração polimórfica em ArrayList<Funcionario>",
                "desc": "Veja totalizar() somando pagamentos de tipos concretos distintos sem nenhum if/else.",
                "kind": "1d",
                "codeLines": [
                    "lista = [Funcionario(\"Ana\", 3000), Comissionado(\"Beto\", 2000, 10000, 0.1)];",
                    "iter 0: total += f.calcularPagamento(); // Funcionario",
                    "iter 1: total += f.calcularPagamento(); // Comissionado"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"total": "0.0", "lista.size": "2"},
                        "note": "Lista polimórfica inicializada com 1 Funcionario padrão e 1 Comissionado.",
                        "cells": [
                            {"idx": 0, "addr": "lista[0]", "label": "Ana", "val": "Funcionario", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "lista[1]", "label": "Beto", "val": "Comissionado", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"f": "Ana (Funcionario)", "pag": "3000.0", "total": "3000.0"},
                        "note": "1ª iteração: objeto na Heap é Funcionario -> retorna 3000.0; total = 3000.0.",
                        "cells": [
                            {"idx": 0, "addr": "lista[0]", "label": "Ana", "val": "3000.0", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "lista[1]", "label": "Beto", "val": "Comissionado", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"f": "Beto (Comissionado)", "pag": "3000.0", "total": "6000.0"},
                        "note": "2ª iteração: objeto na Heap é Comissionado -> 2000 + 10000*0.1 = 3000.0; total = 6000.0.",
                        "cells": [
                            {"idx": 0, "addr": "lista[0]", "label": "Ana", "val": "3000.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "lista[1]", "label": "Beto", "val": "3000.0", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-4-10",
        "num": "4.10",
        "title": "Downcasting, instanceof e ClassCastException",
        "pdfRef": "Caelum Cap. 14 (14.4, pp. 183-185); Deitel Cap. 10 (10.5, pp. 353-365)",
        "summary": "Converta referências de superclasse de volta para subclasse (downcasting) com segurança usando instanceof para evitar ClassCastException em tempo de execução.",
        "conceptHtml": (
            "<p>Quando você recebe uma referência genérica (como <code>Funcionario f</code>) e precisa invocar um método <strong>exclusivo</strong> de uma subclasse específica (como <code>aumentarMeta()</code> de <code>Vendedor</code>), é necessário realizar um <strong>downcasting explícito</strong>: <code>Vendedor v = (Vendedor) f;</code>.</p>"
            "<p><strong>O perigo do cast cego:</strong> O compilador confia no programador desde que <code>Vendedor</code> seja subclasse de <code>Funcionario</code>. Porém, se na Heap o objeto apontado por <code>f</code> for na verdade um <code>Estagiario</code> (ou um <code>Funcionario</code> puro), a JVM lança imediatamente <strong><code>ClassCastException</code></strong> em tempo de execução!</p>"
            "<p><strong>Proteção com <code>instanceof</code>:</strong> Antes de converter, teste <code>if (f instanceof Vendedor)</code>. O operador retorna <code>true</code> apenas se o objeto real na Heap for instância de <code>Vendedor</code> (ou de alguma subclasse de <code>Vendedor</code>), e retorna <code>false</code> de forma segura inclusive quando <code>f == null</code>. (A partir do Java 16, também existe <em>pattern matching</em>: <code>if (f instanceof Vendedor v)</code>).</p>"
        ),
        "language": "java",
        "code": """class Empregado {
    protected String nome;
    public Empregado(String nome) { this.nome = nome; }
}

class Desenvolvedor extends Empregado {
    public Desenvolvedor(String nome) { super(nome); }
    public String deploy() { return nome + " fez deploy!"; }
}

class Designer extends Empregado {
    public Designer(String nome) { super(nome); }
}

public class TesteDowncast {
    public static void processar(Empregado e) {
        if (e instanceof Desenvolvedor) {
            Desenvolvedor dev = (Desenvolvedor) e; // Cast seguro apos instanceof
            System.out.println(dev.deploy());
        } else {
            System.out.println(e.nome + " nao realiza deploy.");
        }
    }
}""",
        "logicSteps": [
            "Downcasting (`(Subclasse) refSuper`) exige sintaxe explícita de cast porque nem toda superclasse é aquela subclasse.",
            "Se o objeto na Heap não for compatível com o tipo alvo, a JVM lança `ClassCastException` em tempo de execução.",
            "Proteja todo downcast com `if (ref instanceof Subclasse)`; se `ref` for `null`, `instanceof` retorna `false` sem lançar `NullPointerException`."
        ],
        "pitfall": (
            "Fazer cast entre classes irmãs (ex.: <code>(Desenvolvedor) designer</code>) ou assumir que o cast funcionará porque compilou. "
            "Lembre também: excesso de <code>instanceof</code> no código costuma ser sinal de que faltou um método polimórfico na superclasse."
        ),
        "memoryDiagram": {
            "caption": "Verificação em runtime: instanceof consulta a classe real do objeto na Heap antes do cast.",
            "cells": [
                {"idx": 0, "addr": "0x1000", "val": "e1 -> Desenvolvedor", "tag": "e1 instanceof Desenvolvedor == true (OK)"},
                {"idx": 1, "addr": "0x1008", "val": "e2 -> Designer", "tag": "e2 instanceof Desenvolvedor == false (evita CCE)"},
                {"idx": 2, "addr": "0x1010", "val": "e3 -> null", "tag": "null instanceof Desenvolvedor == false"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-10",
                "tabLabel": "Guard instanceof",
                "badge": "1D • Downcast",
                "title": "Downcasting seguro vs. ClassCastException evitada",
                "desc": "Veja processar() testando um Desenvolvedor e um Designer com instanceof.",
                "kind": "1d",
                "codeLines": [
                    "processar(new Desenvolvedor(\"Caio\"));",
                    "processar(new Designer(\"Lia\"));",
                    "processar(null);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"e": "Desenvolvedor(\"Caio\")", "instanceof": "true"},
                        "note": "e é Desenvolvedor na Heap: cast (Desenvolvedor) e sucede e chama deploy().",
                        "cells": [
                            {"idx": 0, "addr": "0x4000", "label": "e", "val": "Desenvolvedor", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"e": "Designer(\"Lia\")", "instanceof": "false"},
                        "note": "e é Designer: instanceof retorna false e desvia para o else, evitando ClassCastException!",
                        "cells": [
                            {"idx": 0, "addr": "0x4080", "label": "e", "val": "Designer", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"e": "null", "instanceof": "false"},
                        "note": "null instanceof Desenvolvedor avalia para false sem lançar exceção.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "e", "val": "null", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-4-11",
        "num": "4.11",
        "title": "Classes Abstratas (abstract class)",
        "pdfRef": "Caelum Cap. 9 (9.1-9.2, pp. 115-117); Javanotes Cap. 5 (5.5.5, pp. 244-246)",
        "summary": "Modele conceitos genéricos que não devem ser instanciados diretamente usando abstract class, mantendo construtores, atributos e métodos concretos compartilhados.",
        "conceptHtml": (
            "<p>Em muitas hierarquias, a superclasse representa um <strong>conceito genérico</strong> que não faz sentido existir isoladamente no mundo real. "
            "Por exemplo: em um banco com <code>ContaCorrente</code> e <code>ContaPoupanca</code>, ninguém abre uma 'Conta genérica indefinida'; em uma folha, todo colaborador tem um cargo concreto (<code>Gerente</code>, <code>Analista</code>).</p>"
            "<p><strong>O papel de <code>abstract class</code>:</strong> Declarar <code>public abstract class Conta</code> <strong>proíbe o operador <code>new Conta(...)</code></strong> (erro de compilação se alguém tentar instanciar diretamente), mas permite que <code>Conta</code> continue tendo:</p>"
            "<ul>"
            "<li>Variáveis de referência do seu tipo (<code>Conta c = new ContaCorrente(...);</code> — polimorfismo!).</li>"
            "<li>Atributos de instância, métodos concretos reutilizáveis e <strong>construtores</strong> (invocados via <code>super(...)</code> pelas subclasses concretas).</li>"
            "</ul>"
        ),
        "language": "java",
        "code": """public abstract class Conta {
    protected int numero;
    protected double saldo;

    public Conta(int numero, double saldoInicial) {
        this.numero = numero;
        this.saldo = Math.max(0.0, saldoInicial);
    }

    public void depositar(double valor) {
        if (valor > 0) this.saldo += valor;
    }

    public double getSaldo() {
        return this.saldo;
    }
}

class ContaPoupanca extends Conta {
    public ContaPoupanca(int numero, double saldoInicial) {
        super(numero, saldoInicial); // Construtor da abstract class executado normalmente!
    }
}

// Conta c = new Conta(1, 100); // ERRO DE COMPILACAO: Conta e abstrata!
// Conta c = new ContaPoupanca(1, 100); // VALIDO: referencia abstrata -> objeto concreto""",
        "logicSteps": [
            "Marque uma superclasse conceitual com `abstract class` para impedir `new Superclasse()` diretamente.",
            "Classes abstratas podem ter atributos, métodos concretos e construtores normalmente.",
            "As subclasses concretas usam `super(...)` para inicializar os atributos da classe abstrata e podem ser referenciadas pelo tipo abstrato."
        ],
        "pitfall": (
            "Achar que uma classe abstrata <em>não pode ter construtor</em> ou <em>precisa obrigatoriamente ter métodos abstratos</em>. "
            "Ambas as ideias são falsas: uma <code>abstract class</code> pode ter construtor (chamado via <code>super</code>) e pode até ter zero métodos abstratos."
        ),
        "memoryDiagram": {
            "caption": "Proibição de new Conta(), mas Conta c pode apontar para new ContaPoupanca() na Heap.",
            "cells": [
                {"idx": 0, "addr": "Compilador", "val": "new Conta(...) -> BLOQUEADO", "tag": "abstract impede instância direta"},
                {"idx": 1, "addr": "0x1000", "val": "0xB200", "tag": "Conta c (referência de tipo abstrato)"},
                {"idx": 2, "addr": "0xB200", "val": "numero=1, saldo=100.0", "tag": "new ContaPoupanca(...) na Heap"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-11",
                "tabLabel": "Classe Abstrata",
                "badge": "1D • abstract",
                "title": "Construção de subclasse concreta a partir de abstract class",
                "desc": "Veja super() executando o construtor da classe abstrata Conta para inicializar ContaPoupanca.",
                "kind": "1d",
                "codeLines": [
                    "Conta c = new ContaPoupanca(1, 100.0);",
                    "  -> super(1, 100.0) em Conta",
                    "c.depositar(50.0);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"c": "0xB200", "tipoEstatico": "Conta", "tipoReal": "ContaPoupanca"},
                        "note": "ContaPoupanca é concreta e pode ser instanciada; a variável c tem tipo abstrato Conta.",
                        "cells": [
                            {"idx": 0, "addr": "0x1000", "label": "c (Conta)", "val": "0xB200", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "0xB200", "label": "Heap", "val": "ContaPoupanca", "active": True, "ptrs": ["c"]}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"c.numero": "1", "c.saldo": "100.0"},
                        "note": "Construtor de Conta (abstrata) inicializa numero=1 e saldo=100.0.",
                        "cells": [
                            {"idx": 0, "addr": "0xB200", "label": "numero", "val": "1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0xB208", "label": "saldo", "val": "100.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"c.saldo": "150.0"},
                        "note": "Método concreto depositar() herdado da classe abstrata atualiza saldo para 150.0.",
                        "cells": [
                            {"idx": 0, "addr": "0xB208", "label": "saldo", "val": "150.0", "active": True, "ptrs": ["c"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-4-12",
        "num": "4.12",
        "title": "Métodos Abstratos e o Padrão Template Method",
        "pdfRef": "Caelum Cap. 9 (9.3-9.4, pp. 118-120) & Cap. 15 (15.9, p. 209); Deitel Cap. 10 (10.5, p. 353)",
        "summary": "Obrigue subclasses a implementarem operações essenciais com métodos abstract e use o padrão Template Method para fixar o esqueleto de um algoritmo na superclasse.",
        "conceptHtml": (
            "<p>Um <strong>método abstrato</strong> possui apenas assinatura e ponto e vírgula, sem corpo (<code>public abstract double calcularTaxa();</code>). "
            "Se uma classe possui pelo menos um método abstrato, ela <strong>deve obrigatoriamente ser declarada como <code>abstract class</code></strong>. Toda subclasse <em>concreta</em> é forçada pelo compilador a implementar todos os métodos abstratos herdados (ou também se declarar <code>abstract</code>).</p>"
            "<p><strong>Padrão Template Method (Caelum 15.9):</strong> Um método concreto (frequentemente <code>final</code>) na superclasse abstrata define o <em>esqueleto fixo</em> de um algoritmo (etapas comuns) e delega passos variáveis para métodos abstratos (ou ganchos <code>protected</code>) que cada subclasse implementa.</p>"
            "<p>Por exemplo, <code>Relatorio.gerar()</code> fixa a ordem: <code>cabecalho()</code> → <code>corpo()</code> (abstrato!) → <code>rodape()</code>. A superclasse controla a estrutura e o fluxo; as subclasses fornecem apenas os detalhes específicos.</p>"
        ),
        "language": "java",
        "code": """abstract class Pedido {
    protected double valorBruto;

    public Pedido(double valorBruto) {
        this.valorBruto = valorBruto;
    }

    // Template Method: fixa a sequencia do calculo total
    public final double calcularTotal() {
        double frete = calcularFrete();        // passo abstrato (subclasse define)
        double desconto = calcularDesconto();  // gancho padrao (pode ser sobrescrito)
        return this.valorBruto + frete - desconto;
    }

    protected abstract double calcularFrete();

    protected double calcularDesconto() {
        return 0.0;
    }
}

class PedidoExpresso extends Pedido {
    public PedidoExpresso(double valorBruto) { super(valorBruto); }

    @Override
    protected double calcularFrete() { return 35.0; }

    @Override
    protected double calcularDesconto() { return this.valorBruto * 0.05; }
}""",
        "logicSteps": [
            "Declare `abstract` no método sem corpo para transformar a implementação em obrigação contratual das subclasses concretas.",
            "No padrão Template Method, o método concreto na superclasse (`final calcularTotal()`) orquestra os passos fixos.",
            "Cada subclasse implementa apenas o passo variável (`calcularFrete()`), sem duplicar o algoritmo completo."
        ],
        "pitfall": (
            "Esquecer que qualquer classe com um método <code>abstract</code> precisa ser marcada como <code>abstract class</code>, ou criar uma subclasse concreta sem implementar todos os métodos abstratos da cadeia."
        ),
        "memoryDiagram": {
            "caption": "Template Method: superclasse dita o roteiro; subclasse preenche os passos abstratos via ligação dinâmica.",
            "cells": [
                {"idx": 0, "addr": "Passo 1", "val": "Pedido.calcularTotal() [final]", "tag": "Esqueleto fixo na superclasse"},
                {"idx": 1, "addr": "Passo 2", "val": "-> PedidoExpresso.calcularFrete()", "tag": "Passo abstrato obrigatório (35.0)"},
                {"idx": 2, "addr": "Passo 3", "val": "-> PedidoExpresso.calcularDesconto()", "tag": "Gancho reescrito (5% bruto)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-12",
                "tabLabel": "Template Method",
                "badge": "1D • Padrão",
                "title": "Fluxo de execução do Template Method calcularTotal()",
                "desc": "Acompanhe Pedido.calcularTotal() invocando os passos especializados de PedidoExpresso.",
                "kind": "1d",
                "codeLines": [
                    "Pedido p = new PedidoExpresso(200.0);",
                    "double frete = p.calcularFrete(); // 35.0",
                    "double desc = p.calcularDesconto(); // 10.0 -> total 225.0"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"p.valorBruto": "200.0", "metodo": "Pedido.calcularTotal"},
                        "note": "Inicia o Template Method final definido em Pedido para valorBruto=200.0.",
                        "cells": [
                            {"idx": 0, "addr": "0x7100", "label": "valorBruto", "val": "200.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"frete": "35.0"},
                        "note": "Ligação dinâmica executa PedidoExpresso.calcularFrete() = 35.0.",
                        "cells": [
                            {"idx": 0, "addr": "0x7100", "label": "frete", "val": "35.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"desconto": "10.0", "total": "225.0"},
                        "note": "PedidoExpresso.calcularDesconto() retorna 10.0; Template Method calcula 200 + 35 - 10 = 225.0.",
                        "cells": [
                            {"idx": 0, "addr": "0x7100", "label": "desconto", "val": "10.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "Stack", "label": "total", "val": "225.0", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-4-13",
        "num": "4.13",
        "title": "Princípio da Substituição de Liskov (LSP) na Prática",
        "pdfRef": "Caelum Cap. 7 (7.4, pp. 90-92); Deitel Cap. 10 (10.2, p. 348)",
        "summary": "Garanta que toda subclasse possa substituir sua superclasse em qualquer código cliente sem surpreender com exceções inesperadas ou quebra de invariantes (Quadrado vs. Retângulo).",
        "conceptHtml": (
            "<p>O <strong>Princípio da Substituição de Liskov (LSP)</strong>, formulado por Barbara Liskov, afirma que: <em>se <code>S</code> é subtipo de <code>T</code>, então objetos do tipo <code>T</code> podem ser substituídos por objetos do tipo <code>S</code> sem quebrar as propriedades esperadas do programa</em>.</p>"
            "<p><strong>Dilema clássico — Quadrado vs. Retângulo:</strong> Na matemática, um quadrado é um retângulo. Mas em OO mutável, se <code>Retangulo</code> promete que <code>setLargura(5)</code> e <code>setAltura(4)</code> deixam <code>area() == 20</code> independentes, fazer <code>Quadrado extends Retangulo</code> onde <code>setAltura(4)</code> altera também a largura para 4 faz o teste de <code>Retangulo</code> falhar (<code>area() == 16 != 20</code>)!</p>"
            "<p><strong>Outro violador comum do LSP:</strong> Subclasse que reescreve um método da base lançando <code>UnsupportedOperationException</code> (ex.: <code>ContaSalario extends Conta</code> bloqueando <code>sacar()</code> ou <code>depositar()</code>). Se a subclasse não suporta o contrato da superclasse, não deve estendê-la — use uma abstração comum mais enxuta.</p>"
        ),
        "language": "java",
        "code": """// Violacao de LSP (antipadrao):
// class Quadrado extends Retangulo { setAltura(h) { super.setAltura(h); super.setLargura(h); } }

// Modelagem compativel com LSP: abstracao comum imutavel ou sem setters acoplados
abstract class FormaPlana {
    public abstract double area();
}

class Retangulo extends FormaPlana {
    private final double largura;
    private final double altura;

    public Retangulo(double largura, double altura) {
        this.largura = largura;
        this.altura = altura;
    }

    @Override
    public double area() { return largura * altura; }
}

class Quadrado extends FormaPlana {
    private final double lado;

    public Quadrado(double lado) {
        this.lado = lado;
    }

    @Override
    public double area() { return lado * lado; }
}""",
        "logicSteps": [
            "LSP exige compatibilidade comportamental (contrato e pós-condições), não apenas compatibilidade de nomes ou sintaxe.",
            "Uma subclasse nunca deve enfraquecer pós-condições, fortalecer pré-condições ou lançar exceções não previstas pelo contrato da superclasse.",
            "Quando uma subclasse precisa 'desligar' ou acoplar métodos da superclasse (Quadrado vs. Retângulo mutável), extraia uma superclasse abstrata comum (`FormaPlana`)."
        ],
        "pitfall": (
            "Modelar herança guiando-se apenas por substantivos do mundo real ('todo quadrado é um retângulo', 'pinguim é uma ave que voa') sem verificar se os <strong>métodos e pós-condições mutáveis</strong> continuam válidos para o código cliente."
        ),
        "memoryDiagram": {
            "caption": "Separação em FormaPlana preserva LSP: nem Retangulo nem Quadrado quebram contratos alheios.",
            "cells": [
                {"idx": 0, "addr": "Contrato", "val": "FormaPlana.area() >= 0", "tag": "Pós-condição única respeitada"},
                {"idx": 1, "addr": "Subtipo A", "val": "Retangulo(5, 4) -> 20.0", "tag": "Substitui FormaPlana sem surpresa"},
                {"idx": 2, "addr": "Subtipo B", "val": "Quadrado(4) -> 16.0", "tag": "Substitui FormaPlana sem surpresa"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-13",
                "tabLabel": "Contrato LSP",
                "badge": "1D • LSP",
                "title": "Comparando violação de LSP vs. modelagem segura",
                "desc": "Veja como FormaPlana garante substituições válidas para Retangulo e Quadrado.",
                "kind": "1d",
                "codeLines": [
                    "FormaPlana f1 = new Retangulo(5.0, 4.0);",
                    "FormaPlana f2 = new Quadrado(4.0);",
                    "double soma = f1.area() + f2.area();"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"f1": "Retangulo(5,4)", "f1.area()": "20.0"},
                        "note": "Retangulo cumpre integralmente o contrato de FormaPlana sem efeitos colaterais ocultos.",
                        "cells": [
                            {"idx": 0, "addr": "0x2000", "label": "f1", "val": "Retangulo -> 20.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"f2": "Quadrado(4)", "f2.area()": "16.0"},
                        "note": "Quadrado também cumpre FormaPlana sem herdar setters incompatíveis de Retangulo.",
                        "cells": [
                            {"idx": 0, "addr": "0x2000", "label": "f1", "val": "20.0", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x2040", "label": "f2", "val": "Quadrado -> 16.0", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"soma": "36.0"},
                        "note": "Qualquer cliente que dependa apenas de FormaPlana funciona perfeitamente para ambos.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "soma", "val": "36.0", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-4-14",
        "num": "4.14",
        "title": "equals(Object) com instanceof / getClass() em Hierarquias",
        "pdfRef": "Caelum Cap. 14 (14.5, pp. 185-187) & Cap. 16 (16.13, p. 232)",
        "summary": "Implemente equals(Object) corretamente respeitando a assinatura de Object, protegendo contra null/tipo incompatível e preservando a simetria em hierarquias com getClass() ou instanceof.",
        "conceptHtml": (
            "<p>Por padrão em <code>Object</code>, <code>equals(Object obj)</code> compara apenas referências (<code>this == obj</code>). Para comparar objetos pelo conteúdo (ex.: mesmo código ou CPF), reescrevemos <code>equals</code> mantendo <strong>exatamente</strong> o parâmetro <code>Object</code> (se você escrever <code>equals(Conta outra)</code>, estará <em>sobrecarregando</em> em vez de reescrever!).</p>"
            "<p><strong>O desafio de <code>equals</code> em hierarquias (simetria):</strong></p>"
            "<ul>"
            "<li><strong><code>getClass() == obj.getClass()</code>:</strong> Exige exatamente a mesma classe concreta. Garante simetria estrita (<code>a.equals(b) == b.equals(a)</code>) mesmo quando subclasses adicionam novos atributos relevantes para igualdade (ex.: <code>Ponto</code> vs. <code>PontoColorido</code>).</li>"
            "<li><strong><code>obj instanceof Superclasse</code>:</strong> Aceita subclasses como equivalentes à superclasse (útil quando a identidade depende apenas de um ID da base, como <code>Conta.numero</code>, e subclasses não mudam o critério de igualdade — nesse caso costuma-se marcar <code>equals</code> como <code>final</code> para evitar quebra de simetria).</li>"
            "</ul>"
            "<p>Sempre que reescrever <code>equals</code>, reescreva também <code>hashCode()</code> com os mesmos atributos!</p>"
        ),
        "language": "java",
        "code": """import java.util.Objects;

class Produto {
    private final int codigo;
    private final String nome;

    public Produto(int codigo, String nome) {
        this.codigo = codigo;
        this.nome = nome;
    }

    @Override
    public boolean equals(Object obj) {
        if (this == obj) return true;
        if (obj == null || getClass() != obj.getClass()) return false;
        Produto outro = (Produto) obj;
        return this.codigo == outro.codigo;
    }

    @Override
    public int hashCode() {
        return Objects.hash(codigo);
    }
}""",
        "logicSteps": [
            "Mantenha a assinatura exata `public boolean equals(Object obj)` anotada com `@Override` (nunca `equals(Produto)`).",
            "Teste `if (this == obj) return true;` (atalho de identidade) e `if (obj == null || getClass() != obj.getClass()) return false;` (ou `instanceof` se subclasses compartilham a mesma identidade).",
            "Faça o downcast seguro para `Produto` e compare os campos-chave, mantendo `hashCode()` consistente com os mesmos campos."
        ],
        "pitfall": (
            "Escrever <code>public boolean equals(Produto p)</code> sem <code>@Override</code>! Coleções como <code>ArrayList.contains()</code> e <code>HashSet</code> chamam <code>equals(Object)</code>, portanto sua sobrecarga será ignorada."
        ),
        "memoryDiagram": {
            "caption": "Simetria do equals: getClass() evita que a.equals(b) seja true e b.equals(a) seja false em subclasses com estado extra.",
            "cells": [
                {"idx": 0, "addr": "0x3000", "val": "Produto(10, \"Teclado\")", "tag": "getClass() == Produto"},
                {"idx": 1, "addr": "0x3040", "val": "ProdutoImportado(10, \"Teclado\", 0.2)", "tag": "getClass() == ProdutoImportado"},
                {"idx": 2, "addr": "Comparação", "val": "getClass() != -> false nos 2 sentidos", "tag": "Simetria preservada"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-14",
                "tabLabel": "equals(Object)",
                "badge": "1D • Contrato",
                "title": "Passo a passo de equals(Object) com getClass()",
                "desc": "Acompanhe as guardas de identidade, null e classe exata antes do downcast.",
                "kind": "1d",
                "codeLines": [
                    "p1.equals(p1); // this == obj",
                    "p1.equals(null); // obj == null",
                    "p1.equals(new Produto(10, \"Outro\")); // codigo == 10"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"this": "0x3000", "obj": "0x3000", "retorno": "true"},
                        "note": "Mesma referência na memória: retorna true imediatamente em O(1).",
                        "cells": [
                            {"idx": 0, "addr": "0x3000", "label": "p1 / obj", "val": "codigo=10", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"obj": "null", "retorno": "false"},
                        "note": "Guarda obj == null protege contra NullPointerException e retorna false.",
                        "cells": [
                            {"idx": 0, "addr": "Stack", "label": "obj", "val": "null -> false", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"getClass match": "true", "p1.codigo": "10", "outro.codigo": "10", "retorno": "true"},
                        "note": "Mesma classe Produto -> faz downcast seguro e compara codigo == 10 -> true.",
                        "cells": [
                            {"idx": 0, "addr": "0x3000", "label": "p1", "val": "codigo=10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0x3080", "label": "outro", "val": "codigo=10", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-4-15",
        "num": "4.15",
        "title": "Armadilhas de Herança, Shadowing e Casts Inválidos",
        "pdfRef": "Deitel Cap. 9-10 (pp. 330-355); Caelum Cap. 7 & 14 (pp. 88-93, 183-186)",
        "summary": "Reconheça e evite as armadilhas clássicas de provas e projetos: ocultamento (shadowing) de atributos e métodos static, sobrecarga acidental em vez de @Override e casts inválidos.",
        "conceptHtml": (
            "<p>Mesmo programadores experientes caem em pegadinhas sutis quando misturam herança com atributos homônimos, métodos <code>static</code> ou casts:</p>"
            "<ol>"
            "<li><strong>Shadowing (ocultamento) de atributos:</strong> Em Java, <strong>atributos NÃO são polimórficos</strong>! Se uma subclasse declara um campo com o mesmo nome de um campo da superclasse, o objeto passa a ter <em>dois</em> campos na Heap, e a leitura depende do <strong>tipo estático da variável</strong> (<code>superRef.x</code> lê o da superclasse; <code>subRef.x</code> lê o da subclasse).</li>"
            "<li><strong>Hiding de métodos <code>static</code>:</strong> Métodos estáticos não sofrem despacho dinâmico; se uma subclasse declara um método <code>static</code> de mesma assinatura, ele apenas <em>oculta</em> o da base (e não aceita <code>@Override</code>).</li>"
            "<li><strong>Herança profunda e frágil:</strong> Árvores com 5+ níveis aumentam o acoplamento; prefira composição quando precisar apenas delegar comportamento.</li>"
            "</ol>"
        ),
        "language": "java",
        "code": """class Pai {
    public int x = 10;
    public static String quem() { return "Pai (static)"; }
    public String fala() { return "Pai (instancia)"; }
}

class Filho extends Pai {
    public int x = 20; // Shadowing: NAO sobrescreve Pai.x, cria 2o campo!
    public static String quem() { return "Filho (static)"; }

    @Override
    public String fala() { return "Filho (instancia)"; }
}

public class Armadilhas {
    public static void main(String[] args) {
        Pai ref = new Filho();
        System.out.println(ref.x);       // 10 (ligacao ESTATICA de atributo!)
        System.out.println(ref.quem());  // Pai (static) (ligacao ESTATICA de static!)
        System.out.println(ref.fala());  // Filho (instancia) (despacho DINAMICO!)
    }
}""",
        "logicSteps": [
            "Atributos e métodos `static` são resolvidos pelo **tipo estático** da referência em compilação (sem polimorfismo).",
            "Apenas métodos de instância não-private/não-final são resolvidos dinamicamente pelo tipo do objeto na Heap.",
            "Nunca duplique nomes de campos da superclasse na subclasse (shadowing) — reutilize os campos existentes via `protected` ou getters."
        ],
        "pitfall": (
            "Aplicar o raciocínio de ligação dinâmica para atributos (<code>ref.x</code>) ou métodos <code>static</code> (<code>ref.quem()</code>). "
            "Com <code>Pai ref = new Filho()</code>, apenas <code>ref.fala()</code> chama <code>Filho</code>; <code>ref.x</code> vale <code>10</code> e <code>ref.quem()</code> retorna <code>\"Pai (static)\"</code>!"
        ),
        "memoryDiagram": {
            "caption": "Objeto Filho na Heap carrega dois campos x distintos (Pai.x=10 e Filho.x=20); ref (tipo Pai) lê Pai.x.",
            "cells": [
                {"idx": 0, "addr": "0x1000", "val": "0xC000", "tag": "Pai ref (tipo estático Pai)"},
                {"idx": 1, "addr": "0xC000", "val": "Pai.x = 10", "tag": "Lido por ref.x (Shadowing)"},
                {"idx": 2, "addr": "0xC004", "val": "Filho.x = 20", "tag": "Lido só por ((Filho) ref).x"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-4-15",
                "tabLabel": "Shadowing",
                "badge": "1D • Pegadinha",
                "title": "Atributo (estático) vs. static (estático) vs. método (dinâmico)",
                "desc": "Compare as três chamadas na mesma referência Pai ref = new Filho().",
                "kind": "1d",
                "codeLines": [
                    "Pai ref = new Filho();",
                    "int v = ref.x;           // atributo",
                    "String s1 = ref.quem();  // static",
                    "String s2 = ref.fala();  // instancia @Override"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ref": "0xC000", "Pai.x": "10", "Filho.x": "20"},
                        "note": "Objeto Filho na Heap armazena ambos os campos x separadamente.",
                        "cells": [
                            {"idx": 0, "addr": "0xC000", "label": "Pai.x", "val": "10", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "0xC004", "label": "Filho.x", "val": "20", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"v": "10"},
                        "note": "Atributos não têm polimorfismo: como ref tem tipo Pai, lê Pai.x = 10!",
                        "cells": [
                            {"idx": 0, "addr": "0xC000", "label": "Pai.x", "val": "10", "active": True, "ptrs": ["ref"]},
                            {"idx": 1, "addr": "0xC004", "label": "Filho.x", "val": "20", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"s1": "\"Pai (static)\""},
                        "note": "Método static é ligado em compilação pelo tipo Pai -> \"Pai (static)\".",
                        "cells": [
                            {"idx": 0, "addr": "Meta", "label": "Pai.quem()", "val": "\"Pai (static)\"", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"s2": "\"Filho (instancia)\""},
                        "note": "Método de instância reescrito sofre despacho dinâmico -> \"Filho (instancia)\".",
                        "cells": [
                            {"idx": 0, "addr": "0xC000", "label": "Filho.fala()", "val": "\"Filho (instancia)\"", "active": True, "ptrs": ["ref"]}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQ_POO4 = [
    {
        "id": "poo-her-q1",
        "category": "poo-heranca",
        "subtopic": "4.1 Motivação da Herança",
        "level": "Básico",
        "title": "Relação 'É-um' vs. 'Tem-um'",
        "stem": "Ao modelar um sistema acadêmico em Java, qual par de classes justifica semanticamente o uso de herança (`extends`) por expressar uma relação 'É-um' (is-a)?",
        "options": [
            "Turma extends Professor",
            "Disciplina extends Nota",
            "Aluno extends Pessoa",
            "Biblioteca extends Livro",
            "Endereco extends Aluno"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: Aluno É UMA Pessoa (especialização), enquanto os demais casos representam associação/agregação ('tem-um').",
        "steps": [
            "Teste a frase 'Subclasse É UM(A) Superclasse': 'Aluno é uma Pessoa' faz sentido completo.",
            "Turma tem um Professor, Biblioteca tem Livros, Aluno tem Endereco ('tem-um' -> composição/agregação)."
        ],
        "optionExplanations": [
            "Incorreta: Turma não é um Professor; Turma tem um Professor.",
            "Incorreta: Disciplina não é uma Nota.",
            "Correta! Todo Aluno é uma Pessoa com atributos adicionais como matrícula.",
            "Incorreta: Biblioteca contém Livros (agregação), não é um Livro.",
            "Incorreta: Endereco é um componente de Aluno, não uma especialização."
        ]
    },
    {
        "id": "poo-her-q2",
        "category": "poo-heranca",
        "subtopic": "4.1 Motivação da Herança",
        "level": "Básico",
        "title": "Sintaxe e efeito de extends",
        "stem": "Considerando `class Gerente extends Funcionario`, o que a subclasse `Gerente` herda diretamente da superclasse `Funcionario`?",
        "options": [
            "Os atributos e métodos acessíveis (não-private) definidos em Funcionario, podendo ainda adicionar novos membros ou reescrever métodos.",
            "Exclusivamente os construtores públicos de Funcionario.",
            "Apenas os métodos static, ignorando atributos de instância.",
            "Somente as variáveis locais declaradas dentro dos métodos de Funcionario.",
            "Uma cópia separada apenas dos atributos private, com acesso direto liberado."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: extends herda a estrutura e os métodos da superclasse; construtores não são herdados e private existe no objeto mas não é acessível diretamente.",
        "steps": [
            "Subclasses herdam campos e métodos da superclasse (com acesso direto aos public/protected/pacote).",
            "Construtores nunca são herdados e variáveis locais pertencem apenas à Stack da chamada."
        ],
        "optionExplanations": [
            "Correta! Gerente reaproveita os membros da base e pode estender ou reescrever comportamentos.",
            "Incorreta: construtores NÃO são herdados em Java.",
            "Incorreta: atributos de instância compõem o objeto na Heap.",
            "Incorreta: variáveis locais existem apenas durante a execução de um método.",
            "Incorreta: campos private existem na memória do objeto, mas continuam inacessíveis diretamente na subclasse."
        ]
    },
    {
        "id": "poo-her-q3",
        "category": "poo-heranca",
        "subtopic": "4.2 Superclasses e Raiz Object",
        "level": "Básico",
        "title": "Herança simples e raiz java.lang.Object",
        "stem": "Em Java, quando declaramos `public class Pedido { ... }` sem utilizar a palavra-chave `extends`, qual afirmação está correta?",
        "options": [
            "A classe não possui nenhuma superclasse e não herda método algum.",
            "O compilador faz Pedido estender implicitamente java.lang.Object, herdando métodos como toString() e equals(Object).",
            "A classe herda automaticamente de ClassLoader.",
            "A classe passa a suportar herança múltipla se precisar no futuro.",
            "A classe torna-se abstrata por padrão."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Toda classe sem extends explícito estende java.lang.Object automaticamente.",
        "steps": [
            "Java possui uma única árvore de classes com raiz em java.lang.Object.",
            "Por isso todo objeto responde a toString(), equals(), hashCode() e getClass()."
        ],
        "optionExplanations": [
            "Incorreta: toda classe (exceto Object) tem exatamente uma superclasse direta.",
            "Correta! Object é a raiz universal da hierarquia Java.",
            "Incorreta: ClassLoader é uma classe utilitária, não a raiz das classes.",
            "Incorreta: Java não permite herança múltipla de implementação de classes.",
            "Incorreta: classes são concretas por padrão, salvo se marcadas com abstract."
        ]
    },
    {
        "id": "poo-her-q4",
        "category": "poo-heranca",
        "subtopic": "4.2 Superclasses e Raiz Object",
        "level": "Intermediário",
        "title": "Herança múltipla de classes em Java",
        "stem": "O que acontece ao tentar compilar `class CarroAnfibio extends Terrestre, Aquatico { }` em Java?",
        "options": [
            "Compila normalmente se Terrestre e Aquatico não tiverem métodos com o mesmo nome.",
            "Compila e escolhe automaticamente os métodos da primeira classe listada (Terrestre).",
            "Compila apenas se ambas as superclasses forem abstract.",
            "Lança ClassCastException em tempo de execução.",
            "Gera erro de compilação, pois Java permite no máximo uma única superclasse direta por classe."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: Java proíbe herança múltipla de classes (aceita apenas uma classe após extends), evitando o problema do diamante.",
        "steps": [
            "A sintaxe `extends A, B` é inválida para classes em Java.",
            "Para múltiplos contratos, usam-se interfaces (`implements A, B`)."
        ],
        "optionExplanations": [
            "Incorreta: é erro de sintaxe/linguagem independentemente de conflito de nomes.",
            "Incorreta: Java não possui resolução de herança múltipla de classes.",
            "Incorreta: mesmo classes abstratas só podem ser estendidas uma por vez.",
            "Incorreta: o código nem sequer compila.",
            "Correta! Java adota herança simples de classes."
        ]
    },
    {
        "id": "poo-her-q5",
        "category": "poo-heranca",
        "subtopic": "4.3 Construtores e super(...)",
        "level": "Intermediário",
        "title": "Superclasse sem construtor padrão",
        "stem": "Analise o código Java abaixo. Por que ele NÃO compila?",
        "code": "class Conta {\n    protected int numero;\n    public Conta(int numero) {\n        this.numero = numero;\n    }\n}\nclass ContaVip extends Conta {\n    private double limite;\n    public ContaVip(int numero, double limite) {\n        this.limite = limite;\n    }\n}",
        "options": [
            "Porque numero é protected e não pode ser inicializado em Conta.",
            "Porque ContaVip não reescreveu toString().",
            "Porque ContaVip precisa declarar um atributo numero também.",
            "Porque o compilador tenta inserir super(); na 1ª linha de ContaVip, mas Conta só possui Conta(int) e não tem construtor sem parâmetros.",
            "Porque this.limite = limite; deveria estar antes da declaração da classe."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: Ao definir Conta(int), o compilador deixa de gerar Conta(); logo ContaVip precisa chamar explicitamente super(numero); na 1ª linha.",
        "steps": [
            "Quando uma classe declara qualquer construtor parametrizado, o construtor padrão sem argumentos não é gerado.",
            "Sem chamada explícita a super(...) ou this(...), Java insere super();, que não existe em Conta."
        ],
        "optionExplanations": [
            "Incorreta: protected permite inicialização normalmente dentro da própria classe.",
            "Incorreta: reescrever toString() é opcional.",
            "Incorreta: duplicar numero causaria shadowing indesejado.",
            "Correta! Basta adicionar `super(numero);` na primeira linha de ContaVip(int, double).",
            "Incorreta: código executável fica dentro do construtor, após super(...)."
        ]
    },
    {
        "id": "poo-her-q6",
        "category": "poo-heranca",
        "subtopic": "4.3 Construtores e super(...)",
        "level": "Básico",
        "title": "Ordem de execução no encadeamento de construtores",
        "stem": "Considere `class A { A() { System.out.print(\"A\"); } }`, `class B extends A { B() { System.out.print(\"B\"); } }` e `class C extends B { C() { System.out.print(\"C\"); } }`. Ao executar `new C()`, o que é impresso?",
        "options": [
            "ABC",
            "CBA",
            "C",
            "ACB",
            "Erro de compilação por falta de super() explícito."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: Cada construtor chama super() implicitamente na 1ª linha; logo A() conclui antes de B(), que conclui antes de C(), imprimindo ABC.",
        "steps": [
            "C() chama B() que chama A() que chama Object().",
            "Os corpos executam após super() retornar: primeiro A, depois B, por último C."
        ],
        "optionExplanations": [
            "Correta! Inicialização ocorre da raiz (superclasse) para as folhas (subclasse): ABC.",
            "Incorreta: ordem invertida ignoraria a chamada super() implícita na 1ª linha.",
            "Incorreta: todos os construtores da cadeia são executados.",
            "Incorreta: B() precisa rodar antes do corpo de C().",
            "Incorreta: como todas têm construtor sem parâmetros, super() implícito compila normalmente."
        ]
    },
    {
        "id": "poo-her-q7",
        "category": "poo-heranca",
        "subtopic": "4.4 Modificador protected",
        "level": "Intermediário",
        "title": "Visibilidade real de protected em Java",
        "stem": "Em Java, se um atributo `x` da classe `pacoteA.Base` é declarado como `protected`, quais classes conseguem acessá-lo diretamente?",
        "options": [
            "Apenas a própria classe Base e suas subclasses no mesmo pacote.",
            "Qualquer classe de qualquer pacote do projeto.",
            "A própria classe Base, todas as subclasses de Base (mesmo em outros pacotes) e todas as classes declaradas dentro de pacoteA.",
            "Apenas subclasses diretas que sobrescrevam getX().",
            "Somente a própria classe Base (equivalente a private)."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: Em Java, protected libera acesso tanto para subclasses (qualquer pacote) quanto para qualquer classe do mesmo pacote.",
        "steps": [
            "package-private (sem modificador) = mesma classe + mesmo pacote.",
            "protected = mesma classe + mesmo pacote + subclasses em qualquer pacote."
        ],
        "optionExplanations": [
            "Incorreta: subclasses em outros pacotes também acessam protected (via herança).",
            "Incorreta: isso seria public.",
            "Correta! Essa regra dupla (subclasses + mesmo pacote) é uma característica clássica do Java.",
            "Incorreta: não depende de sobrescrever nenhum método.",
            "Incorreta: private é que restringe apenas à própria classe."
        ]
    },
    {
        "id": "poo-her-q8",
        "category": "poo-heranca",
        "subtopic": "4.4 Modificador protected",
        "level": "Básico",
        "title": "Encapsulamento com campos private na superclasse",
        "stem": "Por que muitos autores recomendam manter atributos como `private` mesmo em superclasses que serão estendidas, oferecendo métodos `protected` ou `public` em vez de atributos `protected`?",
        "options": [
            "Porque atributos private ocupam menos bytes na Heap.",
            "Para preservar os invariantes e validações da superclasse, impedindo que subclasses (ou classes do mesmo pacote) alterem o estado bruto sem controle.",
            "Porque atributos protected não são herdados por subclasses.",
            "Porque métodos protected são executados em tempo de compilação.",
            "Porque campos private habilitam herança múltipla."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Atributos private garantem que toda mutação passe por métodos que validam invariantes, evitando acoplamento frágil à representação interna.",
        "steps": [
            "Se `saldo` for protected, qualquer subclasse pode fazer `saldo = -1000` sem passar pelo `sacar()`.",
            "Manter o campo `private` e expor métodos `protected` validados preserva a integridade da superclasse."
        ],
        "optionExplanations": [
            "Incorreta: modificadores de acesso não alteram o tamanho em bytes na memória.",
            "Correta! Encapsulamento forte protege invariantes e facilita mudar a representação interna.",
            "Incorreta: atributos protected são herdados normalmente.",
            "Incorreta: visibilidade não transforma chamadas em tempo de compilação.",
            "Incorreta: não há relação com herança múltipla."
        ]
    },
    {
        "id": "poo-her-q9",
        "category": "poo-heranca",
        "subtopic": "4.5 Reescrita vs. Sobrecarga",
        "level": "Intermediário",
        "title": "Detectando erro com @Override",
        "stem": "Observe o código abaixo. O que ocorrerá ao compilá-lo?",
        "code": "class Pagamento {\n    public double taxa(double valor) { return valor * 0.02; }\n}\nclass Pix extends Pagamento {\n    @Override\n    public double taxa(int valor) { return 0.0; }\n}",
        "options": [
            "Compila e substitui taxa(double) por taxa(int) em tempo de execução.",
            "Compila como sobrecarga válida, ignorando @Override.",
            "Lança ClassCastException ao instanciar Pix.",
            "Executa normalmente retornando 0.0 para qualquer double.",
            "Erro de compilação: @Override acusa que Pix.taxa(int) não reescreve nenhum método de Pagamento."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: Como o parâmetro mudou de double para int, trata-se de sobrecarga, e o @Override força o compilador a rejeitar o erro!",
        "steps": [
            "Reescrita exige exatamente a mesma lista de parâmetros (`double valor`).",
            "`@Override` verifica essa correspondência em compilação e barra o código ao notar `(int)` vs `(double)`."
        ],
        "optionExplanations": [
            "Incorreta: assinaturas com parâmetros diferentes não se substituem.",
            "Incorreta: @Override não é ignorado; ele valida o contrato de reescrita.",
            "Incorreta: falha já na compilação.",
            "Incorreta: não compila devido à anotação @Override.",
            "Correta! Esse é exatamente o motivo pelo qual se deve sempre usar @Override."
        ]
    },
    {
        "id": "poo-her-q10",
        "category": "poo-heranca",
        "subtopic": "4.5 Reescrita vs. Sobrecarga",
        "level": "Intermediário",
        "title": "Regras de visibilidade e retorno na reescrita",
        "stem": "Dada a assinatura `protected Number calcular(int x)` na superclasse `Base`, qual assinatura na subclasse `Filha` configura uma **reescrita válida**?",
        "options": [
            "private Number calcular(int x)",
            "protected Number calcular(double x)",
            "void calcular(int x)",
            "public Integer calcular(int x)",
            "protected String calcular(int x)"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: Na reescrita, a visibilidade pode ser ampliada (protected -> public) e o tipo de retorno pode ser covariante (Integer é subtipo de Number), mantendo os mesmos parâmetros (int x).",
        "steps": [
            "Mesma assinatura de parâmetros: `(int x)`.",
            "Visibilidade >= protected (public é válido; private ou package-private reduzem e falham).",
            "Retorno covariante: `Integer` estende `Number`, logo é compatível."
        ],
        "optionExplanations": [
            "Incorreta: private reduz a visibilidade de protected (proibido na reescrita).",
            "Incorreta: mudou parâmetro para double (sobrecarga, não reescrita).",
            "Incorreta: reduziu visibilidade para package-private e mudou retorno para void incompatível.",
            "Correta! Visibilidade ampliada (public) e retorno covariante (Integer extends Number).",
            "Incorreta: String não é subtipo de Number."
        ]
    },
    {
        "id": "poo-her-q11",
        "category": "poo-heranca",
        "subtopic": "4.6 super.metodo() e final",
        "level": "Básico",
        "title": "Evitando recursão infinita com super",
        "stem": "Na classe `Vendedor extends Funcionario`, queremos reescrever `getComissao()` para retornar o cálculo da superclasse somado a R$ 200. Qual implementação está correta?",
        "options": [
            "return super.getComissao() + 200.0;",
            "return this.getComissao() + 200.0;",
            "return Funcionario.getComissao() + 200.0;",
            "return super() + 200.0;",
            "return new Funcionario().getComissao() + 200.0;"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: super.getComissao() invoca a versão da superclasse sobre a própria instância atual sem causar recursão.",
        "steps": [
            "`this.getComissao()` (ou `getComissao()`) chamaria o próprio método reescrito em loop até `StackOverflowError`.",
            "`super.getComissao()` resolve estaticamente para a implementação da superclasse imediata."
        ],
        "optionExplanations": [
            "Correta! super.metodo() reutiliza a lógica da superclasse com segurança.",
            "Incorreta: causaria recursão infinita e StackOverflowError.",
            "Incorreta: sintaxe de chamada estática, inválida para método de instância.",
            "Incorreta: super() só existe como chamada de construtor na 1ª linha de outro construtor.",
            "Incorreta: criaria outro objeto vazio sem o estado da instância atual."
        ]
    },
    {
        "id": "poo-her-q12",
        "category": "poo-heranca",
        "subtopic": "4.6 super.metodo() e final",
        "level": "Básico",
        "title": "Efeito de final em classes e métodos",
        "stem": "Sobre o uso do modificador `final` em hierarquias Java, assinale a alternativa CORRETA:",
        "options": [
            "Uma classe final não pode ser instanciada com new.",
            "Um método final não pode ser chamado por nenhuma subclasse.",
            "Uma classe final não pode ser estendida (extends), e um método final pode ser herdado e chamado, mas não pode ser reescrito (@Override).",
            "Uma classe final exige que todos os seus atributos sejam static.",
            "Métodos final tornam a classe automaticamente abstract."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: classe final sela a herança (ninguém pode estender, como String); método final proíbe @Override nas subclasses.",
        "steps": [
            "`final class X` impede `class Y extends X` (mas `new X()` funciona normalmente).",
            "`final void m()` permite que subclasses chamem `m()`, mas proíbe `@Override void m()`."
        ],
        "optionExplanations": [
            "Incorreta: classes final como String são instanciadas normalmente.",
            "Incorreta: métodos final são herdados e chamados normalmente; só não podem ser reescritos.",
            "Correta! Definição exata de final em classes e métodos.",
            "Incorreta: atributos podem ser de instância normalmente.",
            "Incorreta: final e abstract são opostos e incompatíveis na mesma classe ou método."
        ]
    },
    {
        "id": "poo-her-q13",
        "category": "poo-heranca",
        "subtopic": "4.7 Polimorfismo e Upcasting",
        "level": "Intermediário",
        "title": "Compilação com referência de superclasse",
        "stem": "Considere `class Veiculo { void ligar() {} }` e `class Aviao extends Veiculo { void decolar() {} }`. Dado `Veiculo v = new Aviao();`, o que ocorre com as chamadas `v.ligar();` e `v.decolar();`?",
        "options": [
            "Ambas compilam e executam normalmente, pois o objeto na Heap é Aviao.",
            "v.ligar(); compila e executa; v.decolar(); gera erro de compilação, pois o tipo estático Veiculo não declara decolar().",
            "v.ligar(); falha em compilação porque Veiculo não foi instanciado.",
            "v.decolar(); compila e lança ClassCastException em runtime.",
            "A linha Veiculo v = new Aviao(); já gera erro de compilação sem cast explícito."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: O tipo estático da variável (Veiculo) determina o que o compilador permite chamar; decolar() só existe em Aviao.",
        "steps": [
            "Upcasting `Veiculo v = new Aviao()` é implícito e válido.",
            "Na compilação, o compilador olha apenas para `Veiculo`: `ligar()` existe, `decolar()` não."
        ],
        "optionExplanations": [
            "Incorreta: o compilador verifica os métodos pelo tipo da referência (Veiculo), não pelo objeto na Heap.",
            "Correta! Para chamar decolar(), seria necessário um downcasting seguro para Aviao.",
            "Incorreta: ligar() está declarado em Veiculo.",
            "Incorreta: erro ocorre antes da execução, já na compilação.",
            "Incorreta: upcasting não precisa de cast explícito."
        ]
    },
    {
        "id": "poo-her-q14",
        "category": "poo-heranca",
        "subtopic": "4.7 Polimorfismo e Upcasting",
        "level": "Básico",
        "title": "Alocação na memória durante upcasting",
        "stem": "Ao executar `Gerente g = new Gerente(\"Ana\"); Funcionario f = g;`, quantos objetos `Gerente` existem na Heap?",
        "options": [
            "Dois: um Gerente completo e uma cópia reduzida para Funcionario.",
            "Zero: f converte o objeto em Funcionario destruindo os campos de Gerente.",
            "Dois: um apontado por g e outro clonado para f.",
            "Apenas um objeto Gerente na Heap, referenciado simultaneamente por g e por f (aliasing com visão polimórfica).",
            "Nenhum, pois variáveis de superclasse ficam na Stack por valor."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: Upcasting copia apenas a referência (endereço) na Stack; o objeto único na Heap continua sendo Gerente.",
        "steps": [
            "Houve apenas um `new Gerente(...)`, logo há apenas 1 objeto na Heap.",
            "`Funcionario f = g` copia o endereço de memória (aliasing), mantendo o tipo real do objeto intacto."
        ],
        "optionExplanations": [
            "Incorreta: Java não faz 'object slicing' como atribuição por valor em C++.",
            "Incorreta: nenhum campo da Heap é removido ao atribuir para uma variável de superclasse.",
            "Incorreta: atribuição de referência nunca clona objetos.",
            "Correta! Aliasing polimórfico: duas referências apontando para o mesmo Gerente na Heap.",
            "Incorreta: objetos em Java sempre residem na Heap."
        ]
    },
    {
        "id": "poo-her-q15",
        "category": "poo-heranca",
        "subtopic": "4.8 Ligação Dinâmica",
        "level": "Avançado",
        "title": "Despacho dinâmico em chamadas internas com this",
        "stem": "Qual será a saída exata do trecho abaixo?",
        "code": "class A {\n    public int f() { return 10; }\n    public int g() { return this.f() * 2; }\n}\nclass B extends A {\n    @Override\n    public int f() { return 25; }\n}\n// main:\nA obj = new B();\nSystem.out.println(obj.g());",
        "options": [
            "10",
            "20",
            "25",
            "Erro de compilação",
            "50"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: B herda g() de A, mas dentro de g() a chamada this.f() sofre despacho dinâmico para B.f() (= 25), retornando 25 * 2 = 50.",
        "steps": [
            "obj tem tipo estático A e tipo real B na Heap.",
            "obj.g() executa A.g() porque B não reescreveu g().",
            "Dentro de A.g(), `this` ainda é a instância de B, logo `this.f()` chama `B.f()` = 25 -> `25 * 2 = 50`."
        ],
        "optionExplanations": [
            "Incorreta: ignorou o * 2 e a reescrita em B.",
            "Incorreta: 10 * 2 = 20 ocorreria apenas se f() fosse static ou private, ou se obj fosse new A().",
            "Incorreta: 25 é apenas o retorno de f(), sem multiplicar por 2.",
            "Incorreta: código perfeitamente válido.",
            "Correta! Ligação dinâmica de this.f() resolve para B.f() em tempo de execução."
        ]
    },
    {
        "id": "poo-her-q16",
        "category": "poo-heranca",
        "subtopic": "4.8 Ligação Dinâmica",
        "level": "Intermediário",
        "title": "Quando NÃO ocorre ligação dinâmica",
        "stem": "Qual categoria de membros em Java **NÃO** participa da ligação dinâmica (dynamic dispatch), sendo resolvida já em tempo de compilação?",
        "options": [
            "Métodos public de instância reescritos em subclasses.",
            "Métodos protected de instância implementados a partir de uma abstract class.",
            "Métodos static, métodos private e atributos de instância.",
            "Métodos herdáveis de Object como toString() e equals(Object).",
            "Métodos chamados dentro de um laço for-each sobre ArrayList<Superclasse>."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: Métodos static, private (e final) bem como atributos são resolvidos estaticamente pelo compilador, sem despacho dinâmico.",
        "steps": [
            "Ligação dinâmica existe apenas para métodos de instância que podem ser reescritos (polimórficos).",
            "Atributos, métodos `static` e `private` são resolvidos pelo tipo estático ou escopo lexical."
        ],
        "optionExplanations": [
            "Incorreta: esses são o caso clássico de ligação dinâmica.",
            "Incorreta: métodos abstratos implementados em subclasses usam ligação dinâmica.",
            "Correta! static, private e campos são ligados estaticamente.",
            "Incorreta: toString() e equals() são métodos de instância não-final de Object e usam ligação dinâmica.",
            "Incorreta: iteração polimórfica depende justamente de ligação dinâmica."
        ]
    },
    {
        "id": "poo-her-q17",
        "category": "poo-heranca",
        "subtopic": "4.9 Coleções Polimórficas",
        "level": "Intermediário",
        "title": "Vantagem de ArrayList<Superclasse> na Folha",
        "stem": "Em uma folha de pagamento com `ArrayList<Funcionario> equipe`, onde `Gerente` e `Estagiario` estendem `Funcionario` e reescrevem `calcularSalario()`, qual é o principal benefício de iterar com `for (Funcionario f : equipe) total += f.calcularSalario();`?",
        "options": [
            "Permite adicionar novas subclasses de Funcionario no futuro sem alterar o código do laço totalizador (extensibilidade sem if/else).",
            "Elimina a necessidade de alocar os objetos na Heap.",
            "Garante que o compilador execute calcularSalario() antes de rodar o programa.",
            "Permite chamar métodos exclusivos de Gerente diretamente em f sem cast.",
            "Impede que Estagiario reescreva calcularSalario()."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: A coleção polimórfica desacopla o laço controlador dos tipos concretos, facilitando a evolução do sistema.",
        "steps": [
            "O código cliente depende apenas da abstração `Funcionario`.",
            "Novas subclasses entram na lista e respondem a `calcularSalario()` sem tocar no método totalizador."
        ],
        "optionExplanations": [
            "Correta! Desacoplamento e extensibilidade (Princípio Aberto/Fechado).",
            "Incorreta: os objetos continuam sendo alocados na Heap com new.",
            "Incorreta: despacho ocorre em tempo de execução.",
            "Incorreta: métodos exclusivos da subclasse continuam invisíveis na referência Funcionario.",
            "Incorreta: pelo contrário, depende de cada subclasse poder reescrever o método."
        ]
    },
    {
        "id": "poo-her-q18",
        "category": "poo-heranca",
        "subtopic": "4.9 Coleções Polimórficas",
        "level": "Básico",
        "title": "Array heterogêneo de referências",
        "stem": "Dado `Animal[] zoo = new Animal[3];` (onde `Cao` e `Pato` estendem `Animal`), qual trecho preenche o vetor sem erros de compilação ou execução?",
        "options": [
            "zoo[0] = new String(\"Rex\");",
            "zoo[0] = new Cao(); zoo[1] = new Pato();",
            "Cao[] c = zoo;",
            "zoo = new String[3];",
            "zoo[0] = new Cao(); Pato p = zoo[0];"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Um array Animal[] armazena referências a qualquer subtipo de Animal (Cao, Pato) graças ao upcasting.",
        "steps": [
            "Cada posição `zoo[i]` é uma referência do tipo `Animal`.",
            "Logo aceita `new Cao()` e `new Pato()` diretamente."
        ],
        "optionExplanations": [
            "Incorreta: String não estende Animal.",
            "Correta! Array polimórfico aceita qualquer subclasse de Animal.",
            "Incorreta: Animal[] não é subtipo de Cao[] (downcast inválido sem cast e falharia na Heap).",
            "Incorreta: String[] é incompatível com Animal[].",
            "Incorreta: Pato p = zoo[0] falha em compilação sem cast (e em runtime lançaria ClassCastException por ser um Cao)."
        ]
    },
    {
        "id": "poo-her-q19",
        "category": "poo-heranca",
        "subtopic": "4.10 Downcasting e instanceof",
        "level": "Intermediário",
        "title": "Causas de ClassCastException",
        "stem": "Considere `class Pessoa {}`, `class Aluno extends Pessoa {}` e `class Professor extends Pessoa {}`. Qual sequência compila normalmente, mas lança `ClassCastException` em tempo de execução?",
        "options": [
            "Pessoa p = new Aluno(); Aluno a = (Aluno) p;",
            "Aluno a = new Professor();",
            "Pessoa p = new Pessoa(); String s = (String) p;",
            "Pessoa p = new Professor(); Aluno a = (Aluno) p;",
            "Pessoa p = null; if (p instanceof Aluno) { Aluno a = (Aluno) p; }"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: O compilador aceita (Aluno) p porque Aluno estende Pessoa, mas na Heap p é Professor -> ClassCastException em runtime!",
        "steps": [
            "Em D, `Pessoa` é superclasse de `Aluno`, então o cast compila.",
            "Na execução, o objeto real é `Professor` (irmão de `Aluno`), disparando `ClassCastException`."
        ],
        "optionExplanations": [
            "Incorreta: na Heap o objeto é realmente Aluno, então o downcast tem sucesso.",
            "Incorreta: nem sequer compila (Professor não é Aluno).",
            "Incorreta: nem sequer compila (String não tem relação de herança com Pessoa).",
            "Correta! Compila pela relação Pessoa-Aluno, mas falha em execução por ser Professor na Heap.",
            "Incorreta: null instanceof Aluno retorna false e o bloco if nem executa."
        ]
    },
    {
        "id": "poo-her-q20",
        "category": "poo-heranca",
        "subtopic": "4.10 Downcasting e instanceof",
        "level": "Básico",
        "title": "Comportamento de instanceof com null e hierarquias",
        "stem": "Se `Gerente extends Funcionario`, e executarmos `Funcionario f1 = new Gerente(); Funcionario f2 = null;`, quais são os valores booleanos de `(f1 instanceof Funcionario)`, `(f1 instanceof Gerente)` e `(f2 instanceof Gerente)` respectivamente?",
        "options": [
            "false, true, false",
            "true, false, NullPointerException",
            "true, true, NullPointerException",
            "false, true, true",
            "true, true, false"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: Gerente é instância de Gerente e de sua superclasse Funcionario (true, true); null instanceof QualquerClasse é sempre false sem exceção.",
        "steps": [
            "f1 aponta para Gerente, que também é um Funcionario -> ambos true.",
            "Por definição da linguagem Java, `null instanceof T` sempre retorna `false`."
        ],
        "optionExplanations": [
            "Incorreta: todo Gerente também é um Funcionario, logo f1 instanceof Funcionario é true.",
            "Incorreta: instanceof nunca lança NullPointerException em null.",
            "Incorreta: f2 == null resulta em false.",
            "Incorreta: null não é instância de nenhuma classe.",
            "Correta! true, true, false."
        ]
    },
    {
        "id": "poo-her-q21",
        "category": "poo-heranca",
        "subtopic": "4.11 Classes Abstratas",
        "level": "Básico",
        "title": "Características válidas de uma abstract class",
        "stem": "Sobre classes declaradas com `abstract class` em Java, qual afirmação é VERDADEIRA?",
        "options": [
            "Uma classe abstrata não pode possuir construtores, pois nunca é instanciada com new.",
            "Todos os métodos de uma classe abstrata devem ser obrigatoriamente abstratos.",
            "Uma classe abstrata não pode ser instanciada diretamente com new, mas pode conter atributos, construtores (chamados via super) e métodos concretos.",
            "Não é permitido declarar variáveis cujo tipo seja uma classe abstrata.",
            "Subclasses de uma classe abstrata também são obrigadas a permanecer abstratas."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: abstract class proíbe `new Abstrata()`, mas mantém construtores, estado, métodos concretos e serve como tipo de referência polimórfica.",
        "steps": [
            "Construtores em abstract class inicializam seus próprios atributos quando a subclasse chama `super(...)`.",
            "Subclasses concretas devem implementar os métodos abstratos herdados."
        ],
        "optionExplanations": [
            "Incorreta: pode e costuma ter construtores, chamados via super(...) pelas subclasses.",
            "Incorreta: pode misturar métodos concretos e abstratos (ou até ter só concretos).",
            "Correta! Esse é o papel central da abstract class no polimorfismo.",
            "Incorreta: `Conta c = new ContaCorrente();` com Conta abstrata é prática padrão.",
            "Incorreta: uma subclasse torna-se concreta ao implementar todos os métodos abstratos herdados."
        ]
    },
    {
        "id": "poo-her-q22",
        "category": "poo-heranca",
        "subtopic": "4.11 Classes Abstratas",
        "level": "Intermediário",
        "title": "Subclasse que não implementa método abstrato",
        "stem": "Dado `abstract class Forma { public abstract double area(); }`, o que acontece se declararmos `class Poligono extends Forma { }` sem implementar `area()` e sem marcar `Poligono` como `abstract`?",
        "options": [
            "Erro de compilação: Poligono deve implementar area() ou ser declarada também como abstract.",
            "Compila e area() retorna 0.0 por padrão.",
            "Compila, mas lança AbstractMethodError ao compilar.",
            "Poligono torna-se abstract implicitamente sem precisar da palavra-chave.",
            "Compila se Poligono tiver um construtor vazio."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: Toda classe concreta que estende uma classe abstrata é obrigada pelo compilador a implementar todos os métodos abstratos herdados.",
        "steps": [
            "`Poligono` herdou o método abstrato `area()` sem corpo.",
            "Como `Poligono` não foi marcada com `abstract`, não pode conter métodos sem implementação."
        ],
        "optionExplanations": [
            "Correta! Regra rigorosa verificada em tempo de compilação.",
            "Incorreta: métodos abstratos não possuem implementação padrão.",
            "Incorreta: falha já na compilação.",
            "Incorreta: Java exige a palavra-chave `abstract` explícita na declaração da classe.",
            "Incorreta: construtores não satisfazem métodos abstratos pendentes."
        ]
    },
    {
        "id": "poo-her-q23",
        "category": "poo-heranca",
        "subtopic": "4.12 Métodos Abstratos e Template Method",
        "level": "Intermediário",
        "title": "Estrutura do padrão Template Method",
        "stem": "No padrão **Template Method** aplicado em uma `abstract class Relatorio`, como a superclasse e as subclasses dividem responsabilidades?",
        "options": [
            "A superclasse declara todos os métodos como static e as subclasses os copiam.",
            "A superclasse define um método concreto (muitas vezes final) com o algoritmo fixo que invoca passos abstratos/ganchos, e as subclasses implementam esses passos específicos.",
            "A subclasse define o algoritmo completo e a superclasse fica completamente vazia.",
            "Cada subclasse reescreve o método final da superclasse usando super().",
            "O padrão elimina a necessidade de métodos abstratos usando instanceof."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Template Method fixa o esqueleto da operação na superclasse e delega etapas variáveis para métodos abstratos/ganchos implementados nas subclasses.",
        "steps": [
            "A superclasse controla a ordem das etapas (ex.: abrir -> extrairDados() -> formatar() -> fechar).",
            "As subclasses especializam apenas `extrairDados()` / `formatar()`, sem duplicar o fluxo."
        ],
        "optionExplanations": [
            "Incorreta: static não participa de polimorfismo.",
            "Correta! 'Inversão de controle' clássica da herança com Template Method.",
            "Incorreta: isso duplicaria a lógica estrutural em toda subclasse.",
            "Incorreta: métodos final não podem ser reescritos.",
            "Incorreta: Template Method substitui instanceof por despacho dinâmico."
        ]
    },
    {
        "id": "poo-her-q24",
        "category": "poo-heranca",
        "subtopic": "4.12 Métodos Abstratos e Template Method",
        "level": "Avançado",
        "title": "Execução de Template Method com gancho reescrito",
        "stem": "Analise o Template Method abaixo. Qual valor é retornado por `new ImpostoEspecial().total(1000.0)`?",
        "code": "abstract class Imposto {\n    public final double total(double base) {\n        return base * aliquota() + taxaFixa();\n    }\n    protected abstract double aliquota();\n    protected double taxaFixa() { return 10.0; }\n}\nclass ImpostoEspecial extends Imposto {\n    @Override protected double aliquota() { return 0.15; }\n    @Override protected double taxaFixa() { return 25.0; }\n}",
        "options": [
            "150.0",
            "160.0",
            "1025.0",
            "175.0",
            "Erro de compilação porque total() é final."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: total(1000.0) chama aliquota() (0.15) e taxaFixa() (25.0) dinamicamente sobre ImpostoEspecial: 1000 * 0.15 + 25 = 175.0.",
        "steps": [
            "total(1000.0) está definido em Imposto e marcado final (não precisa ser reescrito).",
            "1000.0 * 0.15 = 150.0; + taxaFixa() sobrescrita (25.0) = 175.0."
        ],
        "optionExplanations": [
            "Incorreta: esqueceu de somar taxaFixa().",
            "Incorreta: usou a taxaFixa() padrão (10.0) em vez da reescrita (25.0).",
            "Incorreta: somou base inteira em vez de base * 0.15.",
            "Correta! 150.0 + 25.0 = 175.0.",
            "Incorreta: final em total() impede reescrita de total(), o que não foi tentado."
        ]
    },
    {
        "id": "poo-her-q25",
        "category": "poo-heranca",
        "subtopic": "4.13 Princípio da Substituição de Liskov",
        "level": "Intermediário",
        "title": "Violação prática do LSP",
        "stem": "Qual cenário representa uma **violação** do Princípio da Substituição de Liskov (LSP)?",
        "options": [
            "Circulo e Triangulo estendem Forma e implementam calcularArea() retornando valores >= 0.",
            "Gerente estende Funcionario e retorna um bônus maior que o da superclasse em getBonificacao().",
            "ContaPoupanca estende Conta e reescreve atualizarSaldo() aplicando rendimento mensal.",
            "ArrayList<Forma> armazena instâncias de Retangulo e Circulo.",
            "ContaSalario estende ContaBancaria, mas reescreve depositar() lançando UnsupportedOperationException(\"Conta salário não aceita depósito direto\")."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: Se um cliente recebe uma ContaBancaria esperando poder depositar, substituir por ContaSalario quebra o contrato com exceção inesperada (violação do LSP).",
        "steps": [
            "LSP exige que qualquer subtipo honre as garantias do supertipo.",
            "Lançar UnsupportedOperationException em um método herdado quebra código cliente que confia no contrato de ContaBancaria."
        ],
        "optionExplanations": [
            "Incorreta: respeita o contrato de Forma.",
            "Incorreta: cumpre o contrato de bonificação normalmente.",
            "Incorreta: especialização válida do comportamento de atualização.",
            "Incorreta: uso padrão de coleção polimórfica.",
            "Correta! Subclasse que recusa operação prometida pela base viola claramente o LSP."
        ]
    },
    {
        "id": "poo-her-q26",
        "category": "poo-heranca",
        "subtopic": "4.13 Princípio da Substituição de Liskov",
        "level": "Avançado",
        "title": "Problema clássico Quadrado vs. Retângulo",
        "stem": "Por que `class Quadrado extends Retangulo` (com `setLargura` e `setAltura` mutáveis e independentes em `Retangulo`) costuma violar o LSP?",
        "options": [
            "Porque Quadrado possui 4 lados e Retangulo possui 2.",
            "Porque Java não permite herança entre figuras geométricas.",
            "Porque ao manter a invariante de lados iguais, setAltura() em Quadrado precisa alterar também a largura, quebrando a expectativa do cliente de Retangulo de que setLargura(5) e setAltura(4) resultem em área 20.",
            "Porque o cálculo de área de um quadrado não é base * altura.",
            "Porque subclasses não podem ter setters em Java."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: A pós-condição de Retangulo garante largura e altura independentes; acoplá-las em Quadrado quebra testes escritos para Retangulo.",
        "steps": [
            "Código cliente de `Retangulo r`: `r.setLargura(5); r.setAltura(4); assert r.area() == 20;`.",
            "Se `r` for `new Quadrado()`, `setAltura(4)` muda também largura para 4 -> `area() == 16`, quebrando a invariante esperada!"
        ],
        "optionExplanations": [
            "Incorreta: ambos são quadriláteros na geometria.",
            "Incorreta: sintaticamente Java permite, mas semanticamente viola LSP.",
            "Correta! A relação geométrica não garante compatibilidade de contratos mutáveis.",
            "Incorreta: a fórmula base * altura vale matematicamente, o problema é a mutação acoplada dos setters.",
            "Incorreta: subclasses podem ter setters normalmente."
        ]
    },
    {
        "id": "poo-her-q27",
        "category": "poo-heranca",
        "subtopic": "4.14 equals(Object) em Hierarquias",
        "level": "Intermediário",
        "title": "Sobrecarga acidental de equals",
        "stem": "Um estudante escreveu `public boolean equals(Cliente outro) { return this.id == outro.id; }` (sem `@Override`). Ao chamar `lista.contains(new Cliente(10))` em um `ArrayList<Cliente>`, a busca falha e retorna `false`. Por quê?",
        "options": [
            "Porque equals(Cliente) criou uma sobrecarga e NÃO reescreveu equals(Object); ArrayList.contains() chama equals(Object), caindo na implementação padrão (==) de Object.",
            "Porque ArrayList não utiliza equals() em nenhum método.",
            "Porque int não pode ser comparado com == dentro de equals.",
            "Porque faltou declarar a classe Cliente como abstract.",
            "Porque contains() compara apenas endereços String."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: ArrayList.contains() recebe Object e chama equals(Object); sem essa assinatura exata, o equals(Cliente) nunca é chamado.",
        "steps": [
            "A assinatura em `java.lang.Object` é `public boolean equals(Object obj)`.",
            "Escrever `equals(Cliente)` cria um segundo método sobrecarregado, deixando `Object.equals(Object)` intacto."
        ],
        "optionExplanations": [
            "Correta! Sempre use `@Override public boolean equals(Object obj)` para evitar esse bug clássico.",
            "Incorreta: ArrayList.contains() e indexOf() dependem diretamente de equals(Object).",
            "Incorreta: primitivos como int são comparados com == normalmente.",
            "Incorreta: não tem relação com classe abstrata.",
            "Incorreta: contains() usa equals(Object) do elemento."
        ]
    },
    {
        "id": "poo-her-q28",
        "category": "poo-heranca",
        "subtopic": "4.14 equals(Object) em Hierarquias",
        "level": "Avançado",
        "title": "Simetria em equals com getClass() vs. instanceof",
        "stem": "Quando uma subclasse `Ponto3D extends Ponto2D` adiciona uma nova coordenada `z` que faz parte da igualdade, por que usar `getClass() != obj.getClass()` dentro de `equals(Object)` é preferível a `!(obj instanceof Ponto2D)`?",
        "options": [
            "Porque getClass() funciona mesmo quando obj é null sem testar null antes.",
            "Para preservar a propriedade de simetria (a.equals(b) == b.equals(a)), evitando que Ponto2D(1,2).equals(Ponto3D(1,2,9)) dê true enquanto o inverso dá false.",
            "Porque instanceof lança exceção em hierarquias de 2 níveis.",
            "Porque getClass() compara automaticamente todos os atributos via reflexão.",
            "Porque hashCode() só funciona com getClass()."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Misturar instanceof em classes com estado extra quebra a simetria; getClass() exige exatamente o mesmo tipo concreto.",
        "steps": [
            "Com `instanceof`, `p2d.equals(p3d)` ignoraria `z` (dando `true`), enquanto `p3d.equals(p2d)` falharia em `instanceof Ponto3D` (dando `false`).",
            "Com `getClass() != obj.getClass()`, ambos retornam `false`, preservando simetria e transitividade."
        ],
        "optionExplanations": [
            "Incorreta: chamar obj.getClass() em null lança NullPointerException se não testar `obj == null` antes.",
            "Correta! Simetria e transitividade são contratos obrigatórios de Object.equals().",
            "Incorreta: instanceof nunca lança exceção por níveis de herança.",
            "Incorreta: getClass() retorna apenas o descritor Class<?> da instância.",
            "Incorreta: hashCode() é implementado manualmente (ou via Objects.hash)."
        ]
    },
    {
        "id": "poo-her-q29",
        "category": "poo-heranca",
        "subtopic": "4.15 Armadilhas e Shadowing",
        "level": "Avançado",
        "title": "Shadowing de atributos e métodos static",
        "stem": "Qual será a saída exata impressa no console pelo código Java abaixo?",
        "code": "class Base {\n    int v = 10;\n    static String tag() { return \"B\"; }\n    String falar() { return \"Base\"; }\n}\nclass Sub extends Base {\n    int v = 99;\n    static String tag() { return \"S\"; }\n    @Override String falar() { return \"Sub\"; }\n}\n// main:\nBase ref = new Sub();\nSystem.out.println(ref.v + \" \" + ref.tag() + \" \" + ref.falar());",
        "options": [
            "99 S Sub",
            "99 B Sub",
            "10 S Sub",
            "10 B Sub",
            "10 B Base"
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: Atributo v (10) e método static tag() (\"B\") usam o tipo estático Base; apenas o método de instância falar() (\"Sub\") usa ligação dinâmica!",
        "steps": [
            "`ref` tem tipo estático `Base` e aponta para um `Sub` na Heap.",
            "`ref.v` lê o campo da classe do tipo estático (`Base.v = 10`).",
            "`ref.tag()` chama o método estático do tipo estático (`Base.tag() = \"B\"`).",
            "`ref.falar()` sofre despacho dinâmico para `Sub.falar() = \"Sub\"`."
        ],
        "optionExplanations": [
            "Incorreta: atributos e métodos static não são polimórficos em Java.",
            "Incorreta: ref.v lê Base.v (10), não Sub.v (99).",
            "Incorreta: ref.tag() chama Base.tag() (\"B\"), não Sub.tag() (\"S\").",
            "Correta! 10 (estático), B (estático), Sub (dinâmico).",
            "Incorreta: falar() é de instância e foi reescrito, logo imprime \"Sub\"."
        ]
    },
    {
        "id": "poo-her-q30",
        "category": "poo-heranca",
        "subtopic": "4.15 Armadilhas e Shadowing",
        "level": "Intermediário",
        "title": "Composição vs. Herança (Armadilha do reuso cego)",
        "stem": "Você precisa criar uma classe `PilhaDeInteiros` que armazene elementos internamente usando um `ArrayList<Integer>`, expondo apenas `empilhar()`, `desempilhar()` e `topo()`. Por que `class PilhaDeInteiros extends ArrayList<Integer>` é considerada uma má prática?",
        "options": [
            "Porque ArrayList é uma classe final e não pode ser estendida.",
            "Porque ArrayList não aceita tipos genéricos.",
            "Porque herdar de ArrayList impede o uso de polimorfismo.",
            "Porque a JVM bloqueia extends em classes do pacote java.util.",
            "Porque expõe ao cliente todos os métodos de ArrayList (como add(0, x) e remove(2)), quebrando o encapsulamento e os invariantes LIFO da pilha (não há relação 'É-um')."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: Uma Pilha TEM UM ArrayList internamente (composição privada), mas NÃO É UM ArrayList; herdar vazaria operações que violam a disciplina LIFO.",
        "steps": [
            "Relação real: Pilha TEM UM ArrayList (composição).",
            "Com `extends ArrayList`, qualquer usuário poderia inserir ou remover no meio da pilha via métodos herdados."
        ],
        "optionExplanations": [
            "Incorreta: ArrayList não é final.",
            "Incorreta: ArrayList é genérico.",
            "Incorreta: sintaticamente compila, mas viola encapsulamento e design.",
            "Incorreta: java.util classes não-final podem ser estendidas, mas raramente devem.",
            "Correta! Prefira composição sobre herança quando quiser apenas reutilizar implementação."
        ]
    }
]


CERTO_ERRADO_POO4 = [
    {
        "id": "poo-her-ce1",
        "category": "poo-heranca",
        "subtopic": "4.1 / 4.2 Herança e Raiz Object",
        "statement": "Em Java, uma classe pode declarar múltiplas superclasses diretas separadas por vírgula após `extends` (por exemplo, `class D extends A, B`), desde que não haja métodos com o mesmo nome em `A` e `B`.",
        "answer": False,
        "steps": [
            "Java adota estritamente herança simples de classes: toda classe pode estender no máximo uma única superclasse direta.",
            "Se a cláusula `extends` for omitida, a classe herda implicitamente de `java.lang.Object`."
        ],
        "keyPoint": "Herança simples para classes (`extends X`); múltiplos contratos usam interfaces (`implements`)."
    },
    {
        "id": "poo-her-ce2",
        "category": "poo-heranca",
        "subtopic": "4.3 Construtores e super(...)",
        "statement": "Construtores não são herdados pelas subclasses; se uma superclasse definir apenas um construtor com parâmetros e não tiver construtor vazio, toda subclasse é obrigada a invocar `super(args)` na primeira linha de seus construtores (ou delegar via `this(...)`).",
        "answer": True,
        "steps": [
            "Quando uma classe declara ao menos um construtor parametrizado, o compilador não gera o construtor padrão sem argumentos.",
            "Sem `super(args)` explícito (ou `this(...)`), o compilador injeta `super();` na 1ª linha e a compilação falha."
        ],
        "keyPoint": "`super(...)` ou `this(...)` deve ser obrigatoriamente a primeira instrução do construtor."
    },
    {
        "id": "poo-her-ce3",
        "category": "poo-heranca",
        "subtopic": "4.4 Modificador protected",
        "statement": "Um atributo ou método declarado como `protected` em uma classe Java é acessível exclusivamente à própria classe e às suas subclasses, sendo totalmente invisível para outras classes não relacionadas do mesmo pacote.",
        "answer": False,
        "steps": [
            "Em Java, a visibilidade `protected` inclui tanto todas as subclasses (mesmo em outros pacotes) quanto todas as classes do mesmo pacote.",
            "Para restringir mesmo dentro do pacote, deve-se usar `private` com getters/métodos controlados."
        ],
        "keyPoint": "`protected` em Java = mesma classe + mesmo pacote + subclasses em qualquer pacote."
    },
    {
        "id": "poo-her-ce4",
        "category": "poo-heranca",
        "subtopic": "4.5 Reescrita vs. Sobrecarga",
        "statement": "A anotação `@Override` orienta o compilador a verificar se o método na subclasse realmente corresponde à assinatura de um método herdável da superclasse; se o programador alterar os tipos dos parâmetros, ocorrerá erro de compilação.",
        "answer": True,
        "steps": [
            "Alterar os parâmetros cria uma sobrecarga (overload) e não uma reescrita (override).",
            "`@Override` captura esse erro imediatamente durante a compilação, evitando bugs silenciosos."
        ],
        "keyPoint": "Sempre use `@Override` ao reescrever métodos para garantir validação do compilador."
    },
    {
        "id": "poo-her-ce5",
        "category": "poo-heranca",
        "subtopic": "4.6 super.metodo() e final",
        "statement": "Um método declarado com o modificador `final` em uma superclasse não pode ser herdado nem chamado pelas subclasses.",
        "answer": False,
        "steps": [
            "Métodos `final` (quando públicos ou protegidos) SÃO herdados e podem ser chamados normalmente pelas subclasses.",
            "O modificador `final` apenas impede que as subclasses reescrevam (`@Override`) esse método."
        ],
        "keyPoint": "`final` em método proíbe reescrita (`@Override`), não proíbe herança nem invocação."
    },
    {
        "id": "poo-her-ce6",
        "category": "poo-heranca",
        "subtopic": "4.7 / 4.8 Polimorfismo e Ligação Dinâmica",
        "statement": "Dada a atribuição polimórfica `Funcionario f = new Gerente();`, o compilador permite chamar apenas os métodos declarados no tipo estático `Funcionario`, mas em tempo de execução a JVM executará a versão reescrita em `Gerente` graças à ligação dinâmica.",
        "answer": True,
        "steps": [
            "Tipo estático (compilação) define a interface acessível pela variável `f`.",
            "Tipo dinâmico na Heap (`Gerente`) determina qual implementação de método de instância é despachada."
        ],
        "keyPoint": "Compilação olha o tipo da variável; execução (dynamic dispatch) olha o objeto real na Heap."
    },
    {
        "id": "poo-her-ce7",
        "category": "poo-heranca",
        "subtopic": "4.10 Downcasting e instanceof",
        "statement": "Se a variável `Animal a` possui valor `null`, avaliar a expressão `a instanceof Cachorro` lança `NullPointerException` em tempo de execução.",
        "answer": False,
        "steps": [
            "Pela especificação da linguagem Java, `null instanceof QualquerTipo` sempre avalia para `false`.",
            "Não ocorre `NullPointerException` nem `ClassCastException` ao testar `instanceof` sobre `null`."
        ],
        "keyPoint": "`null instanceof Tipo` retorna `false` de modo seguro."
    },
    {
        "id": "poo-her-ce8",
        "category": "poo-heranca",
        "subtopic": "4.11 / 4.12 Classes e Métodos Abstratos",
        "statement": "Embora uma classe marcada como `abstract` não possa ser instanciada diretamente com `new`, ela pode possuir atributos, métodos concretos e construtores que serão executados via `super(...)` pelas subclasses concretas.",
        "answer": True,
        "steps": [
            "A palavra-chave `abstract` na classe proíbe apenas `new ClasseAbstrata(...)`.",
            "Construtores continuam essenciais na `abstract class` para inicializar o estado compartilhado herdado."
        ],
        "keyPoint": "Classe abstrata tem construtor (para `super`), mas não aceita `new` direto."
    },
    {
        "id": "poo-her-ce9",
        "category": "poo-heranca",
        "subtopic": "4.13 / 4.14 LSP e equals(Object)",
        "statement": "Para comparar dois objetos `Produto` pelo campo `id` dentro de um `ArrayList.contains()`, basta declarar `public boolean equals(Produto outro)` sem `@Override`, pois o Java escolhe automaticamente a assinatura mais específica em tempo de execução.",
        "answer": False,
        "steps": [
            "`ArrayList.contains()` recebe `Object` e invoca `equals(Object)`, nunca `equals(Produto)`.",
            "Declarar `equals(Produto)` cria uma sobrecarga ignorada pelas coleções padrão; é indispensável reescrever `@Override public boolean equals(Object obj)`."
        ],
        "keyPoint": "`equals` deve receber `Object` (`@Override public boolean equals(Object obj)`), jamais o tipo da própria classe."
    },
    {
        "id": "poo-her-ce10",
        "category": "poo-heranca",
        "subtopic": "4.15 Shadowing e Ligação Estática",
        "statement": "Em Java, atributos de instância e métodos `static` não participam de ligação dinâmica: através de `Pai ref = new Filho()`, o acesso `ref.campo` lê o atributo declarado em `Pai` mesmo que `Filho` declare outro campo com o mesmo nome.",
        "answer": True,
        "steps": [
            "Declarar na subclasse um campo com o mesmo nome da superclasse provoca ocultamento (shadowing), gerando dois campos distintos na Heap.",
            "Tanto campos quanto métodos `static` são resolvidos em tempo de compilação pelo tipo estático da referência."
        ],
        "keyPoint": "Apenas métodos de instância não-private/não-final usam despacho dinâmico; campos e `static` são ligados estaticamente."
    }
]


CLASSICAL_POO4 = [
    {
        "id": "poo-her-cl1",
        "module": "poo-heranca",
        "source": "Deitel Cap. 10 (10.5, pp. 353-365) & Caelum Cap. 7 / 9 — Folha de Pagamento Polimórfica com Template Method",
        "title": "Folha de Pagamento Polimórfica com Classe Abstrata e Template Method",
        "problem": (
            "Modele uma hierarquia de colaboradores em um sistema corporativo onde todo colaborador tem `nome` e `matricula`, "
            "mas cada categoria calcula seus vencimentos de forma própria: `Assalariado` (salário fixo mensal), "
            "`Comissionado` (percentual sobre vendas brutas) e `AssalariadoComissionado` (estende `Comissionado` somando um salário base fixo). "
            "Crie uma classe abstrata `Colaborador` com um Template Method `final String gerarContracheque()` e processe toda a equipe em um único `ArrayList<Colaborador>`, "
            "aplicando ainda um reajuste exclusivo para instâncias de `AssalariadoComissionado` com `instanceof` seguro."
        ),
        "idea": (
            "Use `abstract class Colaborador` para impedir instâncias genéricas e exigir o método `public abstract double calcularVencimentos()`. "
            "Implemente `public final String gerarContracheque()` na superclasse (Template Method) chamando `this.calcularVencimentos()` por ligação dinâmica. "
            "Na folha, percorra `ArrayList<Colaborador>` somando polimorficamente e utilize `if (c instanceof AssalariadoComissionado)` antes do downcasting para aplicar um bônus de 10% sobre o salário base."
        ),
        "code": """import java.util.ArrayList;
import java.util.Locale;

abstract class Colaborador {
    private final String nome;
    private final String matricula;

    public Colaborador(String nome, String matricula) {
        this.nome = nome;
        this.matricula = matricula;
    }

    public String getNome() { return nome; }
    public String getMatricula() { return matricula; }

    public abstract double calcularVencimentos();

    // Template Method: estrutura fixa, calculo delegado por ligacao dinamica
    public final String gerarContracheque() {
        return String.format(Locale.US, "[%s] %s -> R$ %.2f",
                matricula, nome, calcularVencimentos());
    }
}

class Assalariado extends Colaborador {
    private double salarioSemanal;

    public Assalariado(String nome, String matricula, double salarioSemanal) {
        super(nome, matricula);
        this.salarioSemanal = salarioSemanal;
    }

    @Override
    public double calcularVencimentos() {
        return salarioSemanal;
    }
}

class Comissionado extends Colaborador {
    private double vendasBrutas;
    private double taxaComissao;

    public Comissionado(String nome, String matricula, double vendasBrutas, double taxaComissao) {
        super(nome, matricula);
        this.vendasBrutas = vendasBrutas;
        this.taxaComissao = taxaComissao;
    }

    @Override
    public double calcularVencimentos() {
        return vendasBrutas * taxaComissao;
    }
}

class AssalariadoComissionado extends Comissionado {
    private double salarioBase;

    public AssalariadoComissionado(String nome, String matricula, double vendas, double taxa, double salarioBase) {
        super(nome, matricula, vendas, taxa);
        this.salarioBase = salarioBase;
    }

    public void reajustarBase(double percentual) {
        this.salarioBase *= (1.0 + percentual);
    }

    @Override
    public double calcularVencimentos() {
        return salarioBase + super.calcularVencimentos();
    }
}

public class FolhaDeitel {
    public static void main(String[] args) {
        ArrayList<Colaborador> equipe = new ArrayList<>();
        equipe.add(new Assalariado("Ana", "M01", 1200.0));
        equipe.add(new Comissionado("Beto", "M02", 10000.0, 0.08));
        equipe.add(new AssalariadoComissionado("Clara", "M03", 5000.0, 0.05, 800.0));

        double total = 0.0;
        for (Colaborador c : equipe) {
            if (c instanceof AssalariadoComissionado) {
                AssalariadoComissionado ac = (AssalariadoComissionado) c;
                ac.reajustarBase(0.10); // +10% no salarioBase: 800 -> 880
            }
            System.out.println(c.gerarContracheque());
            total += c.calcularVencimentos();
        }
        System.out.printf(Locale.US, "Total Folha: R$ %.2f%n", total);
    }
}""",
        "trace": (
            "1. Ana (Assalariado): não entra no instanceof -> calcularVencimentos() = 1200.00.\n"
            "2. Beto (Comissionado): não entra no instanceof -> 10000 * 0.08 = 800.00.\n"
            "3. Clara (AssalariadoComissionado): instanceof true -> reajustarBase(0.10) eleva base de 800.0 para 880.0; "
            "super.calcularVencimentos() = 5000 * 0.05 = 250.0 -> total Clara = 880 + 250 = 1130.00.\n"
            "4. Total Folha = 1200.00 + 800.00 + 1130.00 = 3130.00."
        )
    },
    {
        "id": "poo-her-cl2",
        "module": "poo-heranca",
        "source": "Caelum Cap. 7, 9 & 14 (pp. 88-93, 118-120, 185-187) — Sistema Bancário com equals e Regras Polimórficas",
        "title": "Hierarquia de Contas Bancárias com @Override, super, abstract e equals(Object)",
        "problem": (
            "Projete um sistema bancário com uma classe abstrata `Conta` (atributos encapsulados `numero`, `titular` e `saldo`), "
            "implementando `equals(Object)` por `numero` da conta (usando `instanceof` + método `final` para preservar a simetria na hierarquia), "
            "um método concreto `depositar(double)`, e um método abstrato `atualizar(double taxa)` com regras diferentes em `ContaCorrente` (aplica 2x a taxa e cobra tarifa fixa de R$ 15,00 se houver saldo) "
            "e `ContaPoupanca` (aplica 3x a taxa). Demonstre um `AtualizadorDeContas` polimórfico."
        ),
        "idea": (
            "Encapsule `saldo` como `private` em `Conta` e exponha `protected void ajustarSaldo(double delta)` para que as subclasses atualizem o saldo sem quebrar o controle da base. "
            "Marque `equals(Object)` como `final` usando `obj instanceof Conta` quando todas as subclasses compartilham o mesmo critério de identidade (`numero`), preservando simetria e transitividade."
        ),
        "code": """import java.util.ArrayList;
import java.util.Locale;
import java.util.Objects;

abstract class Conta {
    private final int numero;
    private final String titular;
    private double saldo;

    public Conta(int numero, String titular, double saldoInicial) {
        this.numero = numero;
        this.titular = titular;
        this.saldo = Math.max(0.0, saldoInicial);
    }

    public int getNumero() { return numero; }
    public String getTitular() { return titular; }
    public double getSaldo() { return saldo; }

    public void depositar(double valor) {
        if (valor > 0) this.saldo += valor;
    }

    protected void ajustarSaldo(double delta) {
        this.saldo += delta;
    }

    public abstract void atualizar(double taxa);

    @Override
    public final boolean equals(Object obj) {
        if (this == obj) return true;
        if (!(obj instanceof Conta)) return false;
        Conta outra = (Conta) obj;
        return this.numero == outra.numero;
    }

    @Override
    public final int hashCode() {
        return Objects.hash(numero);
    }
}

class ContaCorrente extends Conta {
    public ContaCorrente(int numero, String titular, double saldoInicial) {
        super(numero, titular, saldoInicial);
    }

    @Override
    public void atualizar(double taxa) {
        ajustarSaldo(getSaldo() * taxa * 2.0);
        if (getSaldo() >= 15.0) {
            ajustarSaldo(-15.0);
        }
    }
}

class ContaPoupanca extends Conta {
    public ContaPoupanca(int numero, String titular, double saldoInicial) {
        super(numero, titular, saldoInicial);
    }

    @Override
    public void atualizar(double taxa) {
        ajustarSaldo(getSaldo() * taxa * 3.0);
    }
}

public class BancoPolimorfico {
    public static void main(String[] args) {
        ArrayList<Conta> contas = new ArrayList<>();
        contas.add(new ContaCorrente(101, "Lucas", 1000.0));
        contas.add(new ContaPoupanca(102, "Maria", 1000.0));

        double saldoTotal = 0.0;
        for (Conta c : contas) {
            c.atualizar(0.01); // 1%
            saldoTotal += c.getSaldo();
            System.out.printf(Locale.US, "Conta %d (%s): R$ %.2f%n",
                    c.getNumero(), c.getTitular(), c.getSaldo());
        }
        System.out.printf(Locale.US, "Total Banco: R$ %.2f | Iguais(101): %b%n",
                saldoTotal, contas.get(0).equals(new ContaPoupanca(101, "Dup", 0.0)));
    }
}""",
        "trace": (
            "1. ContaCorrente 101 (1000.0): +1000*0.01*2 = +20.0 -> 1020.0; -15.0 tarifa = 1005.00.\n"
            "2. ContaPoupanca 102 (1000.0): +1000*0.01*3 = +30.0 -> 1030.00.\n"
            "3. Total Banco = 1005.00 + 1030.00 = 2035.00.\n"
            "4. equals(Object) marcado final compara numero == 101 via instanceof Conta -> true de forma simétrica."
        )
    }
]


SIMULADO_POO4 = {
    "id": "poo-sim-4",
    "title": "Simulado Oficial POO 04 — Herança, Classes Abstratas e Polimorfismo",
    "subtitle": "extends, super(...), protected, @Override vs. sobrecarga, final, upcasting, ligação dinâmica, coleções polimórficas, downcasting/instanceof, abstract class, Template Method, LSP, equals(Object) e shadowing.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "poo-s4-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Hierarquia única e classe raiz Object",
            "prompt": "<p>Em Java, qual afirmação descreve corretamente a herança de classes e a raiz <code>java.lang.Object</code>?</p>",
            "code": "",
            "options": [
                "Uma classe pode estender duas superclasses com `extends A, B`, desde que ambas sejam abstratas.",
                "Cada classe possui no máximo uma superclasse direta; quando `extends` é omitido, a classe estende implicitamente `java.lang.Object`.",
                "Classes declaradas com `abstract` não herdam de `Object`.",
                "Construtores da superclasse são copiados automaticamente como construtores da subclasse.",
                "Apenas classes do pacote `java.lang` herdam `toString()` e `equals(Object)`."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: Java não permite herança múltipla de classes em hipótese alguma.",
                "Correta! Herança simples com raiz única em Object.",
                "Incorreta: até classes abstratas herdam de Object.",
                "Incorreta: construtores não são herdados.",
                "Incorreta: toda classe Java herda de Object."
            ]
        },
        {
            "id": "poo-s4-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Chamada super(...) em construtores",
            "prompt": "<p>A classe <code>Veiculo</code> define apenas o construtor <code>public Veiculo(String placa)</code>. Na subclasse <code>Moto extends Veiculo</code>, qual construtor compila <strong>CORRETAMENTE</strong>?</p>",
            "code": "",
            "options": [
                "public Moto(String placa, int cc) { this.cc = cc; }",
                "public Moto(String placa, int cc) { this.cc = cc; super(placa); }",
                "public Moto(String placa, int cc) { Veiculo(placa); this.cc = cc; }",
                "public Moto(String placa, int cc) { super(placa); this.cc = cc; }",
                "public Moto(String placa, int cc) { super.placa = placa; this.cc = cc; }"
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: o compilador inserirá super(), que não existe em Veiculo.",
                "Incorreta: super(placa) precisa ser a primeira instrução do construtor.",
                "Incorreta: não se chama construtor da superclasse pelo nome da classe.",
                "Correta! super(placa) na 1ª linha satisfaz o construtor parametrizado da superclasse.",
                "Incorreta: sem super(placa) explícito na 1ª linha, a compilação falha."
            ]
        },
        {
            "id": "poo-s4-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Alcance do modificador protected",
            "prompt": "<p>Na linguagem Java, um método declarado como <code>protected</code> na classe <code>pkg1.Base</code> pode ser acessado diretamente por:</p>",
            "code": "",
            "options": [
                "A própria classe Base, todas as classes do pacote pkg1 e todas as subclasses de Base (mesmo em outros pacotes).",
                "Exclusivamente a própria classe Base e subclasses declaradas dentro de pkg1.",
                "Qualquer classe do projeto, equivalente a public.",
                "Somente subclasses diretas, nunca por classes não relacionadas de pkg1.",
                "Apenas métodos static da subclasse."
            ],
            "correct": 0,
            "explanations": [
                "Correta! protected em Java libera acesso para subclasses (qualquer pacote) e para o mesmo pacote.",
                "Incorreta: subclasses em outros pacotes também enxergam membros protected.",
                "Incorreta: classes externas em outro pacote que não estendem Base não acessam.",
                "Incorreta: classes no mesmo pacote pkg1 têm acesso ao protected.",
                "Incorreta: métodos static não acessam membros de instância sem objeto."
            ]
        },
        {
            "id": "poo-s4-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "@Override vs. Sobrecarga",
            "prompt": "<p>Na superclasse <code>Notificador</code> existe <code>public void enviar(String msg)</code>. Na subclasse <code>EmailNotificador</code>, qual declaração configura uma <strong>sobrecarga</strong> (e falharia na compilação se recebesse <code>@Override</code>)?</p>",
            "code": "",
            "options": [
                "@Override public void enviar(String msg) { ... }",
                "@Override protected void enviar(String msg) { ... }",
                "public void enviar(String msg, int prioridade) { ... }",
                "public final void enviar(String msg) { ... }",
                "void enviar(String msg) { ... }"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: mesma assinatura e visibilidade -> é reescrita válida.",
                "Incorreta: reduz visibilidade (public -> protected), erro de reescrita, mas mesma assinatura.",
                "Correta! Alterou a lista de parâmetros (adicionou int prioridade), portanto é sobrecarga e não reescrita.",
                "Incorreta: mantém a mesma assinatura (é reescrita válida que sela futuras reescritas).",
                "Incorreta: mantém mesma lista de parâmetros (erro de visibilidade reduzida, não sobrecarga)."
            ]
        },
        {
            "id": "poo-s4-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Uso de super.metodo() e final",
            "prompt": "<p>Qual alternativa descreve corretamente o efeito combinado de <code>super.metodo()</code> e do modificador <code>final</code> em Java?</p>",
            "code": "",
            "options": [
                "super.metodo() só funciona se o método da superclasse for static.",
                "final em uma classe permite estendê-la apenas uma vez.",
                "super.metodo() chama o construtor da superclasse em qualquer linha.",
                "Um método final não pode ser chamado pelas subclasses.",
                "super.metodo() executa a implementação da superclasse imediata dentro de uma reescrita; já final em um método proíbe que subclasses o reescrevam."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: super.metodo() atua em métodos de instância, não static.",
                "Incorreta: classe final não pode ser estendida nenhuma vez.",
                "Incorreta: super(...) é para construtores; super.metodo() chama um método comum.",
                "Incorreta: métodos final podem ser chamados normalmente pelas subclasses.",
                "Correta! Exatamente o papel de super.metodo() e de final."
            ]
        },
        {
            "id": "poo-s4-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Upcasting e checagem estática do compilador",
            "prompt": "<p>Dados <code>class Instrumento { void afinar() {} }</code> e <code>class Violao extends Instrumento { void trocarCorda() {} }</code>, considerando <code>Instrumento inst = new Violao();</code>, o que é válido?</p>",
            "code": "",
            "options": [
                "Apenas inst.trocarCorda() compila, porque o objeto na Heap é Violao.",
                "inst.afinar() compila normalmente, enquanto inst.trocarCorda() gera erro de compilação porque o tipo estático de inst é Instrumento.",
                "Nenhuma chamada compila sem downcasting prévio.",
                "Instrumento inst = new Violao(); falha em tempo de execução.",
                "inst.trocarCorda() compila e lança ClassCastException."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: o compilador olha apenas para o tipo declarado (Instrumento).",
                "Correta! Upcasting restringe a visão de compilação ao contrato da superclasse.",
                "Incorreta: afinar() pertence ao contrato de Instrumento e compila.",
                "Incorreta: upcasting é seguro e implícito.",
                "Incorreta: falha já na fase de compilação."
            ]
        },
        {
            "id": "poo-s4-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Downcasting seguro e ClassCastException",
            "prompt": "<p>Considere uma lista <code>ArrayList&lt;Pessoa&gt;</code> contendo objetos <code>Aluno</code> e <code>Professor</code>. Qual código evita <code>ClassCastException</code> ao acessar o método exclusivo <code>getSiape()</code> de <code>Professor</code>?</p>",
            "code": "",
            "options": [
                "if (p instanceof Professor) { Professor prof = (Professor) p; prof.getSiape(); }",
                "Professor prof = (Professor) p; if (prof != null) prof.getSiape();",
                "if (p instanceof Pessoa) { Professor prof = (Professor) p; prof.getSiape(); }",
                "Professor prof = p.getClass();",
                "try { p.getSiape(); } catch (Exception e) {}"
            ],
            "correct": 0,
            "explanations": [
                "Correta! instanceof verifica o tipo real na Heap antes de executar o downcast.",
                "Incorreta: o cast (Professor) p já lança ClassCastException antes do if quando p for Aluno.",
                "Incorreta: todo Aluno também é instanceof Pessoa, logo o cast falharia para Aluno.",
                "Incorreta: getClass() retorna Class<?>, não Professor.",
                "Incorreta: p.getSiape() sequer compila porque Pessoa não tem getSiape()."
            ]
        },
        {
            "id": "poo-s4-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Classes abstratas e Template Method",
            "prompt": "<p>Sobre <code>abstract class</code> e o padrão <strong>Template Method</strong>, assinale a alternativa CORRETA:</p>",
            "code": "",
            "options": [
                "Uma classe abstrata não pode possuir construtores nem métodos concretos.",
                "Se uma classe possui um método abstrato, suas subclasses concretas podem optar por não implementá-lo.",
                "O Template Method deve ser marcado como abstract na superclasse e final na subclasse.",
                "Classes abstratas impedem o uso de referências polimórficas como `Forma f = new Circulo();`.",
                "Na superclasse abstrata, o Template Method é um método concreto (geralmente final) que define a sequência fixa de passos e invoca métodos abstratos ou ganchos implementados nas subclasses."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: classes abstratas podem ter ambos (construtores chamados via super e métodos concretos).",
                "Incorreta: subclasses concretas são obrigadas pelo compilador a implementar todos os métodos abstratos.",
                "Incorreta: o método template em si é concreto (e geralmente final) na superclasse; os passos variáveis é que são abstratos.",
                "Incorreta: o principal uso de abstract class é justamente tipar referências polimórficas.",
                "Correta! Definição precisa de Template Method sobre abstract class."
            ]
        },
        {
            "id": "poo-s4-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Princípio de Liskov (LSP) e equals(Object)",
            "prompt": "<p>Qual prática <strong>respeita</strong> simultaneamente o Princípio da Substituição de Liskov (LSP) e o contrato de <code>equals(Object)</code> em Java?</p>",
            "code": "",
            "options": [
                "Fazer `Quadrado extends Retangulo` acoplando `setLargura` dentro de `setAltura`.",
                "Sobrescrever `sacar()` na subclasse lançando `UnsupportedOperationException`.",
                "Garantir que toda subclasse cumpra as pós-condições da superclasse sem exceções surpresa, e reescrever `@Override public boolean equals(Object obj)` testando `null` e compatibilidade de classe (`getClass()` ou `instanceof` simétrico).",
                "Declarar `public boolean equals(MinhaClasse outra)` para evitar cast de `Object`.",
                "Usar `==` dentro de `equals` para comparar `String`."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: acoplamento mutável em Quadrado/Retangulo é a violação clássica de LSP.",
                "Incorreta: quebrar contrato herdado com UnsupportedOperationException viola LSP.",
                "Correta! Mantém substituibilidade e assinatura/simetria de equals(Object).",
                "Incorreta: cria sobrecarga que ignora Object.equals(Object).",
                "Incorreta: String deve ser comparada com .equals(), não ==."
            ]
        },
        {
            "id": "poo-s4-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Shadowing de atributos e métodos static",
            "prompt": "<p>Observe o código abaixo. Qual será a saída impressa?</p>",
            "code": "class Pai {\n    int n = 5;\n    static int k() { return 1; }\n    int m() { return 10; }\n}\nclass Filho extends Pai {\n    int n = 50;\n    static int k() { return 2; }\n    @Override int m() { return 20; }\n}\n// main:\nPai p = new Filho();\nSystem.out.println(p.n + \" \" + p.k() + \" \" + p.m());",
            "options": [
                "50 2 20",
                "50 1 20",
                "5 2 20",
                "5 1 20",
                "5 1 10"
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: p.n e p.k() são resolvidos pelo tipo estático Pai.",
                "Incorreta: p.n lê Pai.n = 5, não 50.",
                "Incorreta: p.k() chama Pai.k() = 1, não Filho.k().",
                "Correta! Atributo (5) e static (1) são estáticos (Pai); método de instância m() (20) é dinâmico (Filho).",
                "Incorreta: m() sofre despacho dinâmico e retorna 20."
            ]
        },
        {
            "id": "poo-s4-q11",
            "part": 2,
            "type": "trace",
            "points": 1.0,
            "title": "Teste de mesa: Ligação dinâmica com super e @Override",
            "prompt": "<p>Analise o programa Java abaixo com atenção ao upcasting, ao método herdado <code>etiqueta()</code> e à chamada <code>super.calcularSalario()</code>. Informe a saída exata impressa no console e explique o processo de ligação dinâmica.</p>",
            "code": (
                "class Funcionario {\n"
                "    protected String nome;\n"
                "    protected double base;\n\n"
                "    public Funcionario(String nome, double base) {\n"
                "        this.nome = nome;\n"
                "        this.base = base;\n"
                "    }\n\n"
                "    public double calcularSalario() {\n"
                "        return base;\n"
                "    }\n\n"
                "    public String etiqueta() {\n"
                "        return nome + \":\" + (int) calcularSalario();\n"
                "    }\n"
                "}\n\n"
                "class Gerente extends Funcionario {\n"
                "    private double bonus;\n\n"
                "    public Gerente(String nome, double base, double bonus) {\n"
                "        super(nome, base);\n"
                "        this.bonus = bonus;\n"
                "    }\n\n"
                "    @Override\n"
                "    public double calcularSalario() {\n"
                "        return super.calcularSalario() + bonus;\n"
                "    }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Funcionario f1 = new Funcionario(\"Ana\", 3000.0);\n"
                "        Funcionario f2 = new Gerente(\"Beto\", 4000.0, 1500.0);\n"
                "        System.out.println(f1.etiqueta());\n"
                "        System.out.println(f2.etiqueta());\n"
                "    }\n"
                "}"
            ),
            "partAPrompt": "Parte A (0,6 pt): Quais são as duas linhas exatas impressas no console (stdout)?",
            "partAPoints": 0.6,
            "expectedOutput": "Ana:3000\nBeto:5500\n",
            "partBPrompt": "Parte B (0,4 pt): Explique por que f2.etiqueta() (definido apenas em Funcionario) acaba executando Gerente.calcularSalario() e como super.calcularSalario() atua nesse cálculo.",
            "partBPoints": 0.4,
            "partBKeywords": ["dinamica", "heap", "this", "gerente", "super", "5500", "override", "polimorfismo"],
            "partBModel": "Em f1.etiqueta(), o objeto na Heap é Funcionario, logo calcularSalario() retorna 3000.0 (Ana:3000). Em f2.etiqueta(), embora etiqueta() seja herdado de Funcionario e f2 tenha tipo estático Funcionario, o objeto real na Heap é Gerente. Pela ligação dinâmica, a chamada interna calcularSalario() (sobre this) despacha para Gerente.calcularSalario(), que soma super.calcularSalario() (4000.0 da base) com bonus (1500.0), resultando em 5500.0 e imprimindo Beto:5500.",
            "traceSteps": [
                {"line": 34, "vars": {"f1": "Funcionario(Ana, 3000.0)"}, "note": "Aloca f1 como Funcionario na Heap."},
                {"line": 35, "vars": {"f2": "Gerente(Beto, 4000.0, 1500.0)"}, "note": "Upcasting: referência Funcionario f2 aponta para Gerente na Heap."},
                {"line": 36, "vars": {"stdout[0]": "Ana:3000"}, "note": "f1.etiqueta() chama Funcionario.calcularSalario() = 3000.0 -> imprime Ana:3000."},
                {"line": 37, "vars": {"this": "Gerente(Beto)", "super.calcularSalario()": "4000.0", "bonus": "1500.0"}, "note": "Dentro de Funcionario.etiqueta(), calcularSalario() usa ligação dinâmica -> entra em Gerente.calcularSalario()."},
                {"line": 28, "vars": {"retorno": "5500.0", "stdout[1]": "Beto:5500"}, "note": "super.calcularSalario() + bonus = 4000 + 1500 = 5500 -> imprime Beto:5500."}
            ]
        },
        {
            "id": "poo-s4-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: Construtor super, @Override, private e Downcast",
            "prompt": "<p>O código Java abaixo tenta modelar <code>Veiculo</code> e <code>Caminhao</code>, mas possui <strong>4 bugs</strong> clássicos de herança e polimorfismo (erros de compilação e execução). Identifique cada linha defeituosa e explique como corrigi-la.</p>",
            "numberedCode": [
                "class Veiculo {",
                "    private String placa;",
                "    public Veiculo(String placa) {",
                "        this.placa = placa;",
                "    }",
                "    public double calcularPedagio() {",
                "        return 10.0;",
                "    }",
                "}",
                "class Caminhao extends Veiculo {",
                "    private int eixos;",
                "    public Caminhao(String placa, int eixos) {",
                "        this.eixos = eixos;",
                "    }",
                "    @Override",
                "    public double calcularPedagio(int desconto) {",
                "        return super.calcularPedagio() + this.eixos * 5.0;",
                "    }",
                "    public String resumo() {",
                "        return this.placa + \" - eixos: \" + this.eixos;",
                "    }",
                "}",
                "public class Main {",
                "    public static void main(String[] args) {",
                "        Veiculo v = new Veiculo(\"ABC-1234\");",
                "        Caminhao c = (Caminhao) v;",
                "        System.out.println(c.resumo());",
                "    }",
                "}"
            ],
            "bugs": [
                {
                    "line": 13,
                    "altLines": [12],
                    "problem": "O construtor de Caminhao não chama super(placa); na 1ª linha, e Veiculo não possui construtor vazio.",
                    "desc": "Falta super(placa); na primeira linha do construtor Caminhao(String, int).",
                    "explanation": "Como Veiculo define apenas Veiculo(String), o compilador não gera Veiculo(); é obrigatório chamar super(placa); na 1ª linha de Caminhao.",
                    "fix": "Adicionar super(placa); antes de this.eixos = eixos;.",
                    "keywords": ["super", "construtor", "placa", "13", "12"]
                },
                {
                    "line": 16,
                    "altLines": [15],
                    "problem": "Assinatura calcularPedagio(int desconto) com @Override não reescreve calcularPedagio() da superclasse (sobrecarga inválida para @Override).",
                    "desc": "@Override aplicado em sobrecarga calcularPedagio(int desconto) em vez de calcularPedagio().",
                    "explanation": "A superclasse declara calcularPedagio() sem parâmetros; adicionar (int desconto) quebra @Override em compilação.",
                    "fix": "Remover o parâmetro int desconto para manter public double calcularPedagio().",
                    "keywords": ["override", "parametro", "desconto", "sobrecarga", "16", "15"]
                },
                {
                    "line": 20,
                    "altLines": [2],
                    "problem": "Acesso direto a this.placa em Caminhao, porém placa é private em Veiculo.",
                    "desc": "this.placa é inacessível na subclasse porque placa foi declarada como private na linha 2.",
                    "explanation": "Membros private não são visíveis diretamente em subclasses; use protected ou um getter público getPlaca().",
                    "fix": "Alterar placa para protected em Veiculo ou criar public String getPlaca() e usar getPlaca() na linha 20.",
                    "keywords": ["private", "placa", "protected", "getter", "20", "2"]
                },
                {
                    "line": 26,
                    "altLines": [25],
                    "problem": "Downcasting inseguro (Caminhao) v quando v aponta para new Veiculo(...) na Heap, gerando ClassCastException.",
                    "desc": "Downcast inválido (Caminhao) v sem instanceof sobre objeto que na Heap é Veiculo, causando ClassCastException.",
                    "explanation": "Um Veiculo puro não é um Caminhao; o cast compila mas lança ClassCastException em tempo de execução.",
                    "fix": "Instanciar Veiculo v = new Caminhao(\"ABC-1234\", 4); ou verificar com if (v instanceof Caminhao) antes do cast.",
                    "keywords": ["classcastexception", "downcast", "cast", "instanceof", "26"]
                }
            ]
        },
        {
            "id": "poo-s4-q13",
            "part": 2,
            "type": "step_code",
            "points": 1.0,
            "title": "Implementação Guiada: Locadora Polimórfica com Classe Abstrata",
            "prompt": "<p>Responda à pergunta conceitual da Parte A e complete o programa Java na Parte B utilizando <code>abstract class</code>, <code>extends</code>, <code>@Override</code> e <code>ArrayList</code>.</p>",
            "partAPrompt": "Parte A (0,4 pt): Explique a diferença entre upcasting, ligação dinâmica (@Override) e a função do operador `instanceof` antes de um downcasting.",
            "partAPoints": 0.4,
            "partAKeywords": ["upcasting", "dinamica", "override", "instanceof", "classcastexception", "heap", "subclasse"],
            "partAModel": "Upcasting armazena uma subclasse em uma referência de superclasse de forma implícita e segura. A ligação dinâmica garante que, ao chamar um método reescrito (@Override) por essa referência, a JVM execute a versão da classe real do objeto na Heap. Já o operador instanceof verifica em tempo de execução o tipo real do objeto antes de um downcasting explícito, evitando ClassCastException.",
            "partBPrompt": "Parte B (0,6 pt): Leia um inteiro `n`, depois `n` registros no formato `TIPO modelo diaria` (`TIPO` é `CARRO` ou `MOTO`, `modelo` sem espaços, `diaria` double) e, ao final, um inteiro `dias`. Crie a classe abstrata `Veiculo` com método abstrato `double calcularAluguel(int dias)` e as subclasses `Carro` (`diaria * dias + 50.0`) e `Moto` (`diaria * dias * 0.9`). Armazene em `ArrayList<Veiculo>`, some o faturamento total polimorficamente, conte quantos são `instanceof Carro` e imprima exatamente `Total: <total:.2f> | Carros: <qtd>` (usando `Locale.US`).",
            "partBPoints": 0.6,
            "ioExample": "Entrada:\n3\nCARRO Sedan 100.0\nMOTO CG 50.0\nCARRO SUV 150.0\n2\n\nSaída:\nTotal: 690.00 | Carros: 2",
            "starter": (
                "import java.util.ArrayList;\n"
                "import java.util.Locale;\n"
                "import java.util.Scanner;\n\n"
                "abstract class Veiculo {\n"
                "    protected String modelo;\n"
                "    protected double diaria;\n\n"
                "    public Veiculo(String modelo, double diaria) {\n"
                "        this.modelo = modelo;\n"
                "        this.diaria = diaria;\n"
                "    }\n\n"
                "    public abstract double calcularAluguel(int dias);\n"
                "}\n\n"
                "// Implemente class Carro extends Veiculo e class Moto extends Veiculo\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in).useLocale(Locale.US);\n"
                "        int n = sc.nextInt();\n"
                "        ArrayList<Veiculo> frota = new ArrayList<>();\n"
                "        // Leia os n veiculos, depois leia int dias, calcule total e qtd de Carros\n"
                "        sc.close();\n"
                "    }\n"
                "}\n"
            ),
            "tests": [
                {"in": "3\nCARRO Sedan 100.0\nMOTO CG 50.0\nCARRO SUV 150.0\n2\n", "out": "Total: 690.00 | Carros: 2\n"},
                {"in": "2\nMOTO Biz 40.0\nMOTO Fazer 60.0\n3\n", "out": "Total: 270.00 | Carros: 0\n"},
                {"in": "1\nCARRO Hatch 80.0\n5\n", "out": "Total: 450.00 | Carros: 1\n"}
            ],
            "modelCode": (
                "import java.util.ArrayList;\n"
                "import java.util.Locale;\n"
                "import java.util.Scanner;\n\n"
                "abstract class Veiculo {\n"
                "    protected String modelo;\n"
                "    protected double diaria;\n\n"
                "    public Veiculo(String modelo, double diaria) {\n"
                "        this.modelo = modelo;\n"
                "        this.diaria = diaria;\n"
                "    }\n\n"
                "    public abstract double calcularAluguel(int dias);\n"
                "}\n\n"
                "class Carro extends Veiculo {\n"
                "    public Carro(String modelo, double diaria) {\n"
                "        super(modelo, diaria);\n"
                "    }\n\n"
                "    @Override\n"
                "    public double calcularAluguel(int dias) {\n"
                "        return diaria * dias + 50.0;\n"
                "    }\n"
                "}\n\n"
                "class Moto extends Veiculo {\n"
                "    public Moto(String modelo, double diaria) {\n"
                "        super(modelo, diaria);\n"
                "    }\n\n"
                "    @Override\n"
                "    public double calcularAluguel(int dias) {\n"
                "        return diaria * dias * 0.9;\n"
                "    }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in).useLocale(Locale.US);\n"
                "        int n = sc.nextInt();\n"
                "        ArrayList<Veiculo> frota = new ArrayList<>();\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            String tipo = sc.next();\n"
                "            String modelo = sc.next();\n"
                "            double diaria = sc.nextDouble();\n"
                "            if (tipo.equals(\"CARRO\")) {\n"
                "                frota.add(new Carro(modelo, diaria));\n"
                "            } else {\n"
                "                frota.add(new Moto(modelo, diaria));\n"
                "            }\n"
                "        }\n"
                "        int dias = sc.nextInt();\n"
                "        double total = 0.0;\n"
                "        int carros = 0;\n"
                "        for (Veiculo v : frota) {\n"
                "            total += v.calcularAluguel(dias);\n"
                "            if (v instanceof Carro) {\n"
                "                carros++;\n"
                "            }\n"
                "        }\n"
                "        System.out.printf(Locale.US, \"Total: %.2f | Carros: %d%n\", total, carros);\n"
                "        sc.close();\n"
                "    }\n"
                "}\n"
            ),
            "solutionNote": "Carro e Moto herdam de Veiculo (abstract class) via extends, chamam super(modelo, diaria) e reescrevem calcularAluguel(int) com @Override; o laço em ArrayList<Veiculo> soma polimorficamente e conta Carro com instanceof."
        },
        {
            "id": "poo-s4-q14",
            "part": 2,
            "type": "code",
            "points": 2.0,
            "title": "Problema Completo: Folha de Pagamento Polimórfica em Java",
            "prompt": (
                "<p>Implemente um sistema completo de Folha de Pagamento em Java usando herança, classe abstrata e polimorfismo:</p>"
                "<ol>"
                "<li>Defina uma <code>abstract class Funcionario</code> com <code>protected String nome</code>, construtor, getter <code>getNome()</code> e método abstrato <code>public abstract double calcularPagamento()</code>.</li>"
                "<li>Crie três subclasses com <code>extends</code> e <code>@Override</code>:"
                "<ul>"
                "<li><code>CLT(nome, base, bonus)</code>: pagamento = <code>base + bonus</code>;</li>"
                "<li><code>Horista(nome, horas, valorHora)</code>: pagamento = <code>horas * valorHora</code>;</li>"
                "<li><code>Estagiario(nome, bolsa, auxilio)</code>: pagamento = <code>bolsa + auxilio</code>.</li>"
                "</ul>"
                "</li>"
                "<li>Leia um inteiro <code>n</code> (&gt;= 1) e <code>n</code> linhas no formato: <code>CLT nome base bonus</code>, <code>HORISTA nome horas valorHora</code> ou <code>ESTAGIARIO nome bolsa auxilio</code> (<code>nome</code> sem espaços).</li>"
                "<li>Armazene todos em um <code>ArrayList&lt;Funcionario&gt;</code>, calcule o total da folha, encontre o funcionário com o maior pagamento (em caso de empate, mantenha o primeiro encontrado usando <code>&gt;</code> estrito), conte quantos são <code>instanceof Horista</code> e imprima com <code>Locale.US</code> exatamente:<br>"
                "<code>Folha: &lt;total:.2f&gt; | Maior: &lt;nome&gt; (&lt;valor:.2f&gt;) | Horistas: &lt;qtd&gt;</code></li>"
                "</ol>"
            ),
            "ioExample": "Entrada:\n3\nCLT Ana 3000.0 500.0\nHORISTA Beto 160 25.0\nESTAGIARIO Clara 1200.0 300.0\n\nSaída:\nFolha: 9000.00 | Maior: Beto (4000.00) | Horistas: 1",
            "starter": (
                "import java.util.ArrayList;\n"
                "import java.util.Locale;\n"
                "import java.util.Scanner;\n\n"
                "abstract class Funcionario {\n"
                "    protected String nome;\n\n"
                "    public Funcionario(String nome) {\n"
                "        this.nome = nome;\n"
                "    }\n\n"
                "    public String getNome() {\n"
                "        return nome;\n"
                "    }\n\n"
                "    public abstract double calcularPagamento();\n"
                "}\n\n"
                "// Implemente CLT, Horista e Estagiario estendendo Funcionario\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in).useLocale(Locale.US);\n"
                "        int n = sc.nextInt();\n"
                "        ArrayList<Funcionario> folha = new ArrayList<>();\n"
                "        // Leia os n colaboradores, processe a folha polimorficamente e imprima no formato pedido\n"
                "        sc.close();\n"
                "    }\n"
                "}\n"
            ),
            "tests": [
                {"in": "3\nCLT Ana 3000.0 500.0\nHORISTA Beto 160 25.0\nESTAGIARIO Clara 1200.0 300.0\n", "out": "Folha: 9000.00 | Maior: Beto (4000.00) | Horistas: 1\n"},
                {"in": "2\nCLT Joao 2500.0 0.0\nESTAGIARIO Lia 2000.0 500.0\n", "out": "Folha: 5000.00 | Maior: Joao (2500.00) | Horistas: 0\n"},
                {"in": "2\nHORISTA Pedro 100 30.0\nHORISTA Sofia 120 35.0\n", "out": "Folha: 7200.00 | Maior: Sofia (4200.00) | Horistas: 2\n"}
            ],
            "modelCode": (
                "import java.util.ArrayList;\n"
                "import java.util.Locale;\n"
                "import java.util.Scanner;\n\n"
                "abstract class Funcionario {\n"
                "    protected String nome;\n\n"
                "    public Funcionario(String nome) {\n"
                "        this.nome = nome;\n"
                "    }\n\n"
                "    public String getNome() {\n"
                "        return nome;\n"
                "    }\n\n"
                "    public abstract double calcularPagamento();\n"
                "}\n\n"
                "class CLT extends Funcionario {\n"
                "    private double base;\n"
                "    private double bonus;\n\n"
                "    public CLT(String nome, double base, double bonus) {\n"
                "        super(nome);\n"
                "        this.base = base;\n"
                "        this.bonus = bonus;\n"
                "    }\n\n"
                "    @Override\n"
                "    public double calcularPagamento() {\n"
                "        return base + bonus;\n"
                "    }\n"
                "}\n\n"
                "class Horista extends Funcionario {\n"
                "    private int horas;\n"
                "    private double valorHora;\n\n"
                "    public Horista(String nome, int horas, double valorHora) {\n"
                "        super(nome);\n"
                "        this.horas = horas;\n"
                "        this.valorHora = valorHora;\n"
                "    }\n\n"
                "    @Override\n"
                "    public double calcularPagamento() {\n"
                "        return horas * valorHora;\n"
                "    }\n"
                "}\n\n"
                "class Estagiario extends Funcionario {\n"
                "    private double bolsa;\n"
                "    private double auxilio;\n\n"
                "    public Estagiario(String nome, double bolsa, double auxilio) {\n"
                "        super(nome);\n"
                "        this.bolsa = bolsa;\n"
                "        this.auxilio = auxilio;\n"
                "    }\n\n"
                "    @Override\n"
                "    public double calcularPagamento() {\n"
                "        return bolsa + auxilio;\n"
                "    }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in).useLocale(Locale.US);\n"
                "        int n = sc.nextInt();\n"
                "        ArrayList<Funcionario> folha = new ArrayList<>();\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            String tipo = sc.next();\n"
                "            String nome = sc.next();\n"
                "            if (tipo.equals(\"CLT\")) {\n"
                "                double base = sc.nextDouble();\n"
                "                double bonus = sc.nextDouble();\n"
                "                folha.add(new CLT(nome, base, bonus));\n"
                "            } else if (tipo.equals(\"HORISTA\")) {\n"
                "                int horas = sc.nextInt();\n"
                "                double valorHora = sc.nextDouble();\n"
                "                folha.add(new Horista(nome, horas, valorHora));\n"
                "            } else {\n"
                "                double bolsa = sc.nextDouble();\n"
                "                double auxilio = sc.nextDouble();\n"
                "                folha.add(new Estagiario(nome, bolsa, auxilio));\n"
                "            }\n"
                "        }\n\n"
                "        double total = 0.0;\n"
                "        Funcionario maior = folha.get(0);\n"
                "        double maiorPag = maior.calcularPagamento();\n"
                "        int horistas = 0;\n\n"
                "        for (Funcionario f : folha) {\n"
                "            double pag = f.calcularPagamento();\n"
                "            total += pag;\n"
                "            if (pag > maiorPag) {\n"
                "                maiorPag = pag;\n"
                "                maior = f;\n"
                "            }\n"
                "            if (f instanceof Horista) {\n"
                "                horistas++;\n"
                "            }\n"
                "        }\n\n"
                "        System.out.printf(Locale.US, \"Folha: %.2f | Maior: %s (%.2f) | Horistas: %d%n\",\n"
                "                total, maior.getNome(), maiorPag, horistas);\n"
                "        sc.close();\n"
                "    }\n"
                "}\n"
            ),
            "solutionNote": "CLT, Horista e Estagiario estendem a abstract class Funcionario, invocam super(nome) e reescrevem calcularPagamento() com @Override; o processamento percorre ArrayList<Funcionario> por ligação dinâmica e identifica Horistas com instanceof."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo poo-heranca."""
    return {
        "topics": TOPICS_POO4,
        "mcqs": MCQ_POO4,
        "certo_errado": CERTO_ERRADO_POO4,
        "classical": CLASSICAL_POO4,
        "simulado": SIMULADO_POO4,
    }
