# -*- coding: utf-8 -*-
"""Módulo 06 — Projeto OO, SOLID, Arquivos e JDBC (Frente POO II) para o ADS Study Team."""
from __future__ import annotations

TOPICS_POO6 = [
    {
        "id": "poo-6-1",
        "num": "6.1",
        "title": "Princípio da Responsabilidade Única (SRP) e Camadas",
        "pdfRef": "Caelum Cap. 10 (10.8, p. 139); Deitel Cap. 8 & 10 (pp. 283, 353)",
        "summary": "Cada classe deve ter um único motivo para mudar (alta coesão), separando regras de negócio (Domínio/Service), entrada/saída (UI) e persistência (DAO/Repository).",
        "conceptHtml": (
            "<p>O <strong>Princípio da Responsabilidade Única (SRP — Single Responsibility Principle)</strong>, primeiro pilar do acrônimo <strong>SOLID</strong>, estabelece que <em>uma classe deve ter apenas um único motivo para mudar</em>. "
            "Na prática, isso significa separar responsabilidades que evoluem por razões diferentes: regra de negócio não deve ficar misturada com formatação de console (<code>System.out</code>), leitura de teclado (<code>Scanner</code>) ou comandos SQL.</p>"
            "<p>Organizar o projeto em <strong>camadas</strong> (<code>model</code> / <code>service</code> / <code>repository</code> / <code>ui</code>) traz alta <strong>coesão</strong> (cada classe faz bem uma coisa) e baixo <strong>acoplamento</strong> (mudanças visuais ou de banco não quebram o cálculo de domínio).</p>"
            "<p><strong>Ponte com ATP / ED / MPIBD:</strong> Em <strong>ATP (C)</strong>, você já dividia código entre lógica em funções puras e <code>printf/scanf</code> na <code>main</code>; em <strong>ED</strong>, separava o TAD (<code>.h/.c</code>) da interface de testes; em <strong>MPIBD</strong>, separava o esquema SQL da aplicação. Em POO Java, essa disciplina vira arquitetura em camadas.</p>"
        ),
        "language": "java",
        "code": """// Camada Model (regra de dominio pura, sem Scanner nem SQL)
class Pedido {
    private final String cliente;
    private final double valorBruto;

    public Pedido(String cliente, double valorBruto) {
        if (valorBruto < 0) throw new IllegalArgumentException("Valor invalido");
        this.cliente = cliente;
        this.valorBruto = valorBruto;
    }

    public double calcularTotalComFrete(double frete) {
        return valorBruto + frete;
    }

    public String getCliente() { return cliente; }
}

// Camada Service (orquestracao de caso de uso)
class PedidoService {
    public double fecharPedido(Pedido p) {
        double frete = (p.calcularTotalComFrete(0) >= 200.0) ? 0.0 : 25.0;
        return p.calcularTotalComFrete(frete);
    }
}

// Camada UI / Main (apenas interacao com usuario)
public class Main {
    public static void main(String[] args) {
        Pedido p = new Pedido("Ana", 180.0);
        PedidoService service = new PedidoService();
        System.out.println("Cliente: " + p.getCliente() + " | Total: " + service.fecharPedido(p));
    }
}""",
        "logicSteps": [
            "A classe Pedido concentra apenas estado e invariantes do domínio (sem System.out, sem Scanner e sem JDBC).",
            "PedidoService coordena a regra de aplicação (isenção de frete acima de 200.0), isolando regras de caso de uso da interface com o usuário.",
            "Main atua exclusivamente como camada de apresentação/entrada, invocando PedidoService e exibindo o resultado."
        ],
        "pitfall": (
            "Criar uma <strong>God Class</strong> (Classe Deus) que lê dados do <code>Scanner</code>, valida regras fiscais, gera texto HTML/console e grava em arquivo ou banco no mesmo método. "
            "Qualquer alteração de layout ou banco obriga a editar e retestar toda a regra de negócio."
        ),
        "memoryDiagram": {
            "caption": "Separação em camadas na JVM: UI chama Service, que opera sobre entidades de Model sem dependências inversas.",
            "cells": [
                {"idx": 0, "addr": "UI (Main)", "val": "Lê entrada / imprime", "tag": "Camada Apresentação"},
                {"idx": 1, "addr": "Service", "val": "PedidoService.fecharPedido()", "tag": "Camada Aplicação"},
                {"idx": 2, "addr": "Model", "val": "Pedido(Ana, 180.0)", "tag": "Heap: Domínio"},
                {"idx": 3, "addr": "Repository", "val": "PedidoDAO (persistência)", "tag": "Camada Dados"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-1",
                "tabLabel": "Fluxo em Camadas (SRP)",
                "badge": "1D • Arquitetura",
                "title": "Execução desacoplada entre Main, PedidoService e Pedido",
                "desc": "Acompanhe como cada camada assume apenas sua responsabilidade durante o fechamento do pedido.",
                "kind": "1d",
                "codeLines": [
                    "Pedido p = new Pedido(\"Ana\", 180.0);",
                    "PedidoService service = new PedidoService();",
                    "double total = service.fecharPedido(p);",
                    "System.out.println(\"Total: \" + total);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"camada": "Model", "p": "Pedido(Ana, 180.0)"},
                        "note": "Instancia o objeto de domínio validando valorBruto >= 0.",
                        "cells": [
                            {"idx": 0, "label": "UI", "val": "Main", "active": True},
                            {"idx": 1, "label": "Service", "val": "null", "active": False},
                            {"idx": 2, "label": "Model", "val": "Pedido(180.0)", "state": "modified"}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"camada": "Service", "service": "PedidoService@1a"},
                        "note": "Cria o serviço responsável exclusivamente pela regra de frete.",
                        "cells": [
                            {"idx": 0, "label": "UI", "val": "Main", "active": False},
                            {"idx": 1, "label": "Service", "val": "PedidoService@1a", "state": "modified"},
                            {"idx": 2, "label": "Model", "val": "Pedido(180.0)", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"frete": "25.0", "total": "205.0"},
                        "note": "Service consulta o Pedido (180 < 200 -> frete 25.0) e calcula 205.0.",
                        "cells": [
                            {"idx": 0, "label": "UI", "val": "Main", "active": False},
                            {"idx": 1, "label": "Service", "val": "frete=25.0", "active": True},
                            {"idx": 2, "label": "Model", "val": "205.0", "state": "modified"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"stdout": "Total: 205.0"},
                        "note": "Apenas a camada UI imprime no console; Model e Service permanecem reutilizáveis em Swing, Web ou testes.",
                        "cells": [
                            {"idx": 0, "label": "UI", "val": "Imprime 205.0", "state": "modified"},
                            {"idx": 1, "label": "Service", "val": "concluido", "active": False},
                            {"idx": 2, "label": "Model", "val": "Pedido(180.0)", "active": False}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-6-2",
        "num": "6.2",
        "title": "Princípio Aberto/Fechado (OCP) e Substituição de Liskov (LSP)",
        "pdfRef": "Caelum Cap. 9 & 10 (pp. 120-139); Deitel Cap. 10 (10.2 & 10.9, pp. 348, 366)",
        "summary": "Entidades de software devem ser abertas para extensão, mas fechadas para modificação (OCP), e subtipos devem honrar o contrato esperado do supertipo sem surpresas (LSP).",
        "conceptHtml": (
            "<p>O <strong>Princípio Aberto/Fechado (OCP — Open/Closed Principle)</strong> afirma que módulos e classes devem estar <em>abertos para extensão</em>, porém <em>fechados para modificação</em>. "
            "Em vez de acumular cadeias <code>if/else</code> ou <code>switch</code> por tipo dentro de um calculador, definimos uma <strong>interface</strong> ou classe abstrata estável e adicionamos novos comportamentos criando novas implementações.</p>"
            "<p>Já o <strong>Princípio da Substituição de Liskov (LSP — Liskov Substitution Principle)</strong> determina que, se <code>S</code> é subtipo de <code>T</code>, qualquer objeto de <code>T</code> deve poder ser substituído por um objeto de <code>S</code> sem quebrar invariantes, lançar exceções inesperadas ou alterar resultados prometidos pelo contrato.</p>"
            "<p><strong>Ponte com ED & ATP:</strong> Em <strong>ATP/ED</strong> (C), polimorfismo manual exigia <code>enum tipo</code> + <code>switch</code> ou ponteiros para função (como o comparador de <code>qsort</code>). Em Java, OCP + LSP substituem o <code>switch</code> por despacho dinâmico seguro sobre contratos de interface.</p>"
        ),
        "language": "java",
        "code": """interface RegraDesconto {
    double aplicar(double valor);
}

class DescontoEstudante implements RegraDesconto {
    public double aplicar(double valor) {
        return valor * 0.85; // 15% de desconto (honra contrato >= 0)
    }
}

class DescontoCupomFixo implements RegraDesconto {
    private final double abatimento;
    public DescontoCupomFixo(double abatimento) { this.abatimento = abatimento; }
    public double aplicar(double valor) {
        return Math.max(0.0, valor - abatimento); // Nunca viola nao-negatividade (LSP)
    }
}

// Fechada para modificacao, aberta para novas regras via RegraDesconto (OCP)
class Caixa {
    public double finalizar(double valor, RegraDesconto regra) {
        return regra.aplicar(valor);
    }
}

public class Main {
    public static void main(String[] args) {
        Caixa cx = new Caixa();
        System.out.println(cx.finalizar(100.0, new DescontoEstudante()));
        System.out.println(cx.finalizar(100.0, new DescontoCupomFixo(30.0)));
    }
}""",
        "logicSteps": [
            "Caixa depende apenas da abstração RegraDesconto: novos descontos (ex.: BlackFriday) são adicionados sem editar Caixa.java (OCP).",
            "DescontoCupomFixo usa Math.max(0.0, valor - abatimento) para manter a pós-condição de valor não negativo esperada por qualquer RegraDesconto (LSP).",
            "O polimorfismo via interface permite substituir qualquer implementação em tempo de execução mantendo o comportamento correto do cliente."
        ],
        "pitfall": (
            "Violar o <strong>LSP</strong> fazendo uma subclasse lançar <code>UnsupportedOperationException</code> em um método herdado (ex.: <code>Quadrado extends Retangulo</code> quebrando <code>setLargura/setAltura</code> independentes) ou retornar valores negativos onde o contrato exige <code>>= 0</code>."
        ),
        "memoryDiagram": {
            "caption": "OCP + LSP: Caixa recebe referência polimórfica RegraDesconto apontando para instâncias concretas intercambiáveis.",
            "cells": [
                {"idx": 0, "addr": "Caixa.finalizar", "val": "regra -> RegraDesconto", "tag": "Contrato estável (OCP)"},
                {"idx": 1, "addr": "Heap #1", "val": "DescontoEstudante (0.85x)", "tag": "Subtipo compatível (LSP)"},
                {"idx": 2, "addr": "Heap #2", "val": "DescontoCupomFixo(-30)", "tag": "Subtipo compatível (LSP)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-2",
                "tabLabel": "Despacho OCP/LSP",
                "badge": "1D • Polimorfismo",
                "title": "Substituição segura de subtipos em Caixa.finalizar",
                "desc": "Veja Caixa executando duas regras distintas sem um único if/switch.",
                "kind": "1d",
                "codeLines": [
                    "Caixa cx = new Caixa();",
                    "double r1 = cx.finalizar(100.0, new DescontoEstudante());",
                    "double r2 = cx.finalizar(100.0, new DescontoCupomFixo(30.0));",
                    "double r3 = cx.finalizar(20.0, new DescontoCupomFixo(30.0));"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"cx": "Caixa@10"},
                        "note": "Instancia Caixa sem nenhuma regra hardcoded.",
                        "cells": [
                            {"idx": 0, "label": "Caixa", "val": "pronto", "active": True},
                            {"idx": 1, "label": "regra", "val": "-", "active": False},
                            {"idx": 2, "label": "retorno", "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"regra": "DescontoEstudante", "r1": "85.0"},
                        "note": "Ligação dinâmica invoca DescontoEstudante.aplicar(100.0) -> 85.0.",
                        "cells": [
                            {"idx": 0, "label": "Caixa", "val": "finalizar(100)", "active": False},
                            {"idx": 1, "label": "regra", "val": "Estudante", "active": True},
                            {"idx": 2, "label": "retorno", "val": "85.0", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"regra": "DescontoCupomFixo(30)", "r2": "70.0"},
                        "note": "Substitui a implementação por DescontoCupomFixo sem tocar na classe Caixa.",
                        "cells": [
                            {"idx": 0, "label": "Caixa", "val": "finalizar(100)", "active": False},
                            {"idx": 1, "label": "regra", "val": "Cupom(30)", "active": True},
                            {"idx": 2, "label": "retorno", "val": "70.0", "state": "modified"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"regra": "DescontoCupomFixo(30)", "r3": "0.0"},
                        "note": "Math.max garante retorno >= 0.0, preservando a invariante do contrato (LSP).",
                        "cells": [
                            {"idx": 0, "label": "Caixa", "val": "finalizar(20)", "active": False},
                            {"idx": 1, "label": "regra", "val": "Cupom(30)", "active": True},
                            {"idx": 2, "label": "retorno", "val": "0.0 (LSP OK)", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-6-3",
        "num": "6.3",
        "title": "Segregação de Interfaces (ISP) e Inversão de Dependência (DIP)",
        "pdfRef": "Caelum Cap. 10 (10.4, p. 133 & 10.8, p. 139)",
        "summary": "Clientes não devem depender de métodos que não usam (ISP), e módulos de alto nível devem depender de abstrações (interfaces), nunca de detalhes concretos (DIP).",
        "conceptHtml": (
            "<p>O <strong>Princípio da Segregação de Interfaces (ISP — Interface Segregation Principle)</strong> recomenda dividir interfaces gordas e genéricas em interfaces menores e coesas, para que nenhuma classe seja forçada a implementar métodos inúteis.</p>"
            "<p>O <strong>Princípio da Inversão de Dependência (DIP — Dependency Inversion Principle)</strong> completa o SOLID: <em>módulos de alto nível (regras de negócio) não devem depender de módulos de baixo nível (MySQL, SMTP, disco); ambos devem depender de abstrações (interfaces)</em>. A injeção da dependência pelo construtor materializa o DIP.</p>"
            "<p><strong>Ponte com ED & MPIBD:</strong> Em <strong>ED</strong>, uma interface de <code>Fila</code> não obriga quem só quer enfileirar a implementar ordenação; em <strong>MPIBD</strong>, trocar SQLite por PostgreSQL fica indolor quando o serviço depende de uma interface <code>Repositorio</code> e não da classe concreta do driver.</p>"
        ),
        "language": "java",
        "code": """// ISP: interfaces pequenas e especificas em vez de uma interface gigante
interface Notificador {
    void enviar(String destino, String msg);
}

interface Auditor {
    void registrar(String evento);
}

// Implementacao de baixo nivel
class EmailNotificador implements Notificador {
    public void enviar(String destino, String msg) {
        System.out.println("[EMAIL -> " + destino + "] " + msg);
    }
}

// Alto nivel depende da abstracao Notificador (DIP), injetada no construtor
class CadastroService {
    private final Notificador notificador;

    public CadastroService(Notificador notificador) {
        this.notificador = notificador;
    }

    public void cadastrar(String email) {
        notificador.enviar(email, "Bem-vindo ao sistema!");
    }
}

public class Main {
    public static void main(String[] args) {
        CadastroService srv = new CadastroService(new EmailNotificador());
        srv.cadastrar("aluno@ifam.edu.br");
    }
}""",
        "logicSteps": [
            "Notificador e Auditor são interfaces enxutas (ISP): quem só envia mensagens não precisa implementar métodos de auditoria.",
            "CadastroService declara um campo do tipo interface Notificador e o recebe no construtor (Injeção de Dependência + DIP).",
            "Nos testes automatizados, podemos passar um Notificador falso (mock/stub) em memória sem enviar e-mails reais."
        ],
        "pitfall": (
            "Instanciar dependências concretas com <code>new MySQLConnection()</code> ou <code>new EmailNotificador()</code> diretamente dentro do construtor ou método do serviço de negócio — isso cria acoplamento rígido e viola o DIP."
        ),
        "memoryDiagram": {
            "caption": "DIP + Injeção via Construtor: CadastroService conhece apenas a interface Notificador.",
            "cells": [
                {"idx": 0, "addr": "CadastroService", "val": "campo: Notificador", "tag": "Alto Nível (Regra)"},
                {"idx": 1, "addr": "«interface»", "val": "Notificador.enviar()", "tag": "Abstração (DIP)"},
                {"idx": 2, "addr": "EmailNotificador", "val": "implements Notificador", "tag": "Baixo Nível (Detalhe)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-3",
                "tabLabel": "Injeção DIP",
                "badge": "1D • DIP",
                "title": "Troca de implementação concreta sem alterar CadastroService",
                "desc": "Observe a injeção de EmailNotificador e de um Stub em memória na mesma classe de serviço.",
                "kind": "1d",
                "codeLines": [
                    "Notificador n1 = new EmailNotificador();",
                    "CadastroService s1 = new CadastroService(n1);",
                    "s1.cadastrar(\"ana@ifam.edu.br\");",
                    "// Em teste: new CadastroService((d, m) -> log.add(d));"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"n1": "EmailNotificador@2b"},
                        "note": "Cria o detalhe concreto de baixo nível fora da camada de serviço.",
                        "cells": [
                            {"idx": 0, "label": "n1", "val": "EmailNotificador", "state": "modified"},
                            {"idx": 1, "label": "CadastroService", "val": "não criado", "active": False},
                            {"idx": 2, "label": "acoplamento", "val": "baixo", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"s1.notificador": "n1"},
                        "note": "Injeta a dependência pelo construtor: CadastroService enxerga só Notificador.",
                        "cells": [
                            {"idx": 0, "label": "n1", "val": "EmailNotificador", "active": True},
                            {"idx": 1, "label": "CadastroService", "val": "ref -> n1", "state": "modified"},
                            {"idx": 2, "label": "acoplamento", "val": "via interface", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"saida": "[EMAIL -> ana@ifam.edu.br]"},
                        "note": "Chamada polimórfica executa EmailNotificador.enviar().",
                        "cells": [
                            {"idx": 0, "label": "n1", "val": "enviar()", "active": True},
                            {"idx": 1, "label": "CadastroService", "val": "cadastrar()", "active": True},
                            {"idx": 2, "label": "acoplamento", "val": "desacoplado", "state": "modified"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"teste": "Mock/Lambda"},
                        "note": "Para testes unitários, basta injetar outro Notificador sem alterar uma linha de CadastroService.",
                        "cells": [
                            {"idx": 0, "label": "n1", "val": "Stub/Lambda", "state": "modified"},
                            {"idx": 1, "label": "CadastroService", "val": "mesmo código", "active": True},
                            {"idx": 2, "label": "acoplamento", "val": "100% testável", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-6-4",
        "num": "6.4",
        "title": "Padrão Singleton e Factory Method",
        "pdfRef": "Caelum Cap. 10 (10.4, p. 133); Javanotes Cap. 5 (5.3, p. 223)",
        "summary": "Singleton garante uma única instância global controlada com construtor privado; Factory Method encapsula a criação de objetos desacoplando o cliente da classe concreta.",
        "conceptHtml": (
            "<p>Padrões criacionais controlam <strong>como</strong> objetos são instanciados:</p>"
            "<ul>"
            "<li><strong>Singleton:</strong> assegura que uma classe tenha <em>apenas uma instância</em> na JVM e fornece um ponto global de acesso (<code>getInstance()</code>). Requer construtor <code>private</code> e campo <code>private static</code>. Útil para configurações globais ou registros centralizados, mas deve ser usado com parcimônia para não dificultar testes.</li>"
            "<li><strong>Factory Method (e Simple Factory):</strong> encapsula o <code>new</code> em um método fábrica que retorna um supertipo (interface ou classe abstrata). Assim, o código cliente pede um produto sem saber qual subclasse exata será criada.</li>"
            "</ul>"
            "<p><strong>Ponte com ATP & MPIBD:</strong> Em <strong>MPIBD</strong>, um <code>ConnectionFactory</code> centraliza a URL, usuário e criação da conexão JDBC, evitando repetir credenciais por todo o sistema.</p>"
        ),
        "language": "java",
        "code": """// Singleton: configuracao unica do sistema
class ConfigSistema {
    private static ConfigSistema instancia;
    private String ambiente = "PRODUCAO";

    private ConfigSistema() {} // Impede new externo

    public static ConfigSistema getInstance() {
        if (instancia == null) {
            instancia = new ConfigSistema();
        }
        return instancia;
    }

    public String getAmbiente() { return ambiente; }
}

// Factory: encapsula escolha da implementacao concreta
interface Transporte { String entregar(); }
class Caminhao implements Transporte { public String entregar() { return "Entrega rodoviaria"; } }
class Navio implements Transporte { public String entregar() { return "Entrega fluvial"; } }

class TransporteFactory {
    public static Transporte criar(String tipo) {
        if ("FLUVIAL".equalsIgnoreCase(tipo)) return new Navio();
        return new Caminhao();
    }
}

public class Main {
    public static void main(String[] args) {
        ConfigSistema c1 = ConfigSistema.getInstance();
        ConfigSistema c2 = ConfigSistema.getInstance();
        System.out.println((c1 == c2) + " | " + c1.getAmbiente());
        Transporte t = TransporteFactory.criar("FLUVIAL");
        System.out.println(t.entregar());
    }
}""",
        "logicSteps": [
            "O construtor private ConfigSistema() impede chamadas diretas a new ConfigSistema() fora da própria classe.",
            "getInstance() faz inicialização preguiçosa (lazy) na primeira chamada e devolve sempre a mesma referência na Heap (c1 == c2 é true).",
            "TransporteFactory.criar(tipo) devolve a interface Transporte, escondendo do chamador se foi instanciado Navio ou Caminhao."
        ],
        "pitfall": (
            "Deixar o construtor do Singleton como <code>public</code> (qualquer classe continua podendo dar <code>new</code> e quebrar a unicidade) ou abusar de Singleton para compartilhar estado mutável global (o equivalente OO a variáveis globais em C)."
        ),
        "memoryDiagram": {
            "caption": "Singleton: c1 e c2 na Stack apontam para o mesmo único objeto ConfigSistema@90 na Heap.",
            "cells": [
                {"idx": 0, "addr": "Stack: c1", "val": "ref -> @90", "ptr": True},
                {"idx": 1, "addr": "Stack: c2", "val": "ref -> @90", "ptr": True},
                {"idx": 2, "addr": "Heap @90", "val": "ConfigSistema(PRODUCAO)", "tag": "Instância única"},
                {"idx": 3, "addr": "Factory", "val": "criar(\"FLUVIAL\") -> Navio", "tag": "Retorna interface Transporte"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-4",
                "tabLabel": "Singleton + Factory",
                "badge": "1D • Criacional",
                "title": "Unicidade do Singleton e retorno polimórfico da Factory",
                "desc": "Acompanhe c1, c2 e a criação de Transporte via fábrica.",
                "kind": "1d",
                "codeLines": [
                    "ConfigSistema c1 = ConfigSistema.getInstance();",
                    "ConfigSistema c2 = ConfigSistema.getInstance();",
                    "boolean mesmos = (c1 == c2);",
                    "Transporte t = TransporteFactory.criar(\"FLUVIAL\");"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"instancia": "ConfigSistema@90", "c1": "@90"},
                        "note": "instancia era null; getInstance() aloca ConfigSistema@90 e guarda na variável static.",
                        "cells": [
                            {"idx": 0, "label": "static instancia", "val": "@90", "state": "modified"},
                            {"idx": 1, "label": "c1", "val": "@90", "state": "modified"},
                            {"idx": 2, "label": "c2", "val": "null", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"instancia": "@90", "c2": "@90"},
                        "note": "instancia != null; retorna o mesmo endereço @90 sem criar novo objeto.",
                        "cells": [
                            {"idx": 0, "label": "static instancia", "val": "@90", "active": True},
                            {"idx": 1, "label": "c1", "val": "@90", "active": False},
                            {"idx": 2, "label": "c2", "val": "@90", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"mesmos": "true"},
                        "note": "c1 == c2 compara endereços na Heap: ambos apontam para @90 (true).",
                        "cells": [
                            {"idx": 0, "label": "c1 == c2", "val": "true", "state": "modified"},
                            {"idx": 1, "label": "c1", "val": "@90", "active": True},
                            {"idx": 2, "label": "c2", "val": "@90", "active": True}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"t": "Navio@a2", "t.entregar()": "Entrega fluvial"},
                        "note": "Factory decide instanciar Navio, mas Main conhece apenas a interface Transporte.",
                        "cells": [
                            {"idx": 0, "label": "Factory", "val": "tipo=FLUVIAL", "active": True},
                            {"idx": 1, "label": "t (ref)", "val": "Transporte", "active": False},
                            {"idx": 2, "label": "Heap", "val": "Navio@a2", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-6-5",
        "num": "6.5",
        "title": "Padrão Strategy (Comportamento Intercambiável via Interface)",
        "pdfRef": "Caelum Cap. 10 (10.2-10.8, pp. 128-139)",
        "summary": "Strategy encapsula uma família de algoritmos em classes separadas que implementam a mesma interface, permitindo trocar o algoritmo em tempo de execução por composição.",
        "conceptHtml": (
            "<p>O padrão <strong>Strategy</strong> define uma família de algoritmos, encapsula cada um em sua própria classe e os torna intercambiáveis por meio de uma interface comum. "
            "Em vez de herdar dezenas de variações de comportamento (explosão de subclasses) ou escrever grandes blocos <code>if/else</code>, o objeto <em>Contexto</em> mantém uma referência (<strong>composição</strong>) para uma <code>Estrategia</code> e delega a execução a ela.</p>"
            "<p>Diferente da herança estática (definida em tempo de compilação), o Strategy permite trocar a política em tempo de execução (ex.: <code>setEstrategia(...)</code>) — por exemplo, cálculo de frete (PAC, SEDEX, Retirada), política de multa ou ordenação.</p>"
            "<p><strong>Ponte com ED & C:</strong> Em <strong>ED</strong>, a função <code>qsort</code> da <code>stdlib.h</code> recebe um ponteiro para função comparadora (um Strategy procedural!); em Java, isso equivale a passar uma interface funcional como <code>Comparator&lt;T&gt;</code> ou uma interface de domínio.</p>"
        ),
        "language": "java",
        "code": """interface EstrategiaFrete {
    double calcular(double pesoKg);
}

class FreteEconomico implements EstrategiaFrete {
    public double calcular(double pesoKg) { return 10.0 + pesoKg * 2.0; }
}

class FreteExpresso implements EstrategiaFrete {
    public double calcular(double pesoKg) { return 25.0 + pesoKg * 5.0; }
}

class Carrinho {
    private EstrategiaFrete frete;

    public Carrinho(EstrategiaFrete frete) {
        this.frete = frete;
    }

    public void setFrete(EstrategiaFrete frete) {
        this.frete = frete; // Troca dinamica em runtime
    }

    public double totalFrete(double pesoKg) {
        return frete.calcular(pesoKg);
    }
}

public class Main {
    public static void main(String[] args) {
        Carrinho c = new Carrinho(new FreteEconomico());
        System.out.println("Eco: " + c.totalFrete(3.0));
        c.setFrete(new FreteExpresso());
        System.out.println("Exp: " + c.totalFrete(3.0));
    }
}""",
        "logicSteps": [
            "EstrategiaFrete define o contrato único calcular(double pesoKg) compartilhado por todas as políticas de entrega.",
            "Carrinho (Contexto) compõe uma EstrategiaFrete via atributo privado e delega c.totalFrete() para frete.calcular().",
            "Chamar c.setFrete(new FreteExpresso()) troca o comportamento do mesmo objeto Carrinho em tempo de execução."
        ],
        "pitfall": (
            "Usar <strong>herança</strong> (<code>CarrinhoEconomico extends Carrinho</code>, <code>CarrinhoExpresso extends Carrinho</code>) para variar um algoritmo: se o usuário muda a opção de frete na tela de checkout, você não consegue mudar a classe de um objeto já instanciado!"
        ),
        "memoryDiagram": {
            "caption": "Strategy via Composição: o campo frete de Carrinho aponta primeiro para FreteEconomico e depois é trocado para FreteExpresso.",
            "cells": [
                {"idx": 0, "addr": "Carrinho@c1", "val": "frete -> EstrategiaFrete", "tag": "Contexto"},
                {"idx": 1, "addr": "Passo 1", "val": "FreteEconomico (10+3*2=16)", "tag": "Estratégia A"},
                {"idx": 2, "addr": "Passo 2", "val": "FreteExpresso (25+3*5=40)", "tag": "Estratégia B (trocada)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-5",
                "tabLabel": "Troca de Strategy",
                "badge": "1D • Comportamental",
                "title": "Delegação dinâmica no padrão Strategy",
                "desc": "Veja o mesmo objeto Carrinho produzindo 16.0 e depois 40.0 ao trocar a estratégia.",
                "kind": "1d",
                "codeLines": [
                    "Carrinho c = new Carrinho(new FreteEconomico());",
                    "double v1 = c.totalFrete(3.0);",
                    "c.setFrete(new FreteExpresso());",
                    "double v2 = c.totalFrete(3.0);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"c.frete": "FreteEconomico"},
                        "note": "Carrinho nasce composto com a estratégia FreteEconomico.",
                        "cells": [
                            {"idx": 0, "label": "c.frete", "val": "FreteEconomico", "state": "modified"},
                            {"idx": 1, "label": "pesoKg", "val": "-", "active": False},
                            {"idx": 2, "label": "resultado", "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"pesoKg": "3.0", "v1": "16.0"},
                        "note": "Delega para FreteEconomico.calcular(3.0) = 10 + 6 = 16.0.",
                        "cells": [
                            {"idx": 0, "label": "c.frete", "val": "FreteEconomico", "active": True},
                            {"idx": 1, "label": "pesoKg", "val": "3.0", "active": True},
                            {"idx": 2, "label": "resultado", "val": "16.0", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"c.frete": "FreteExpresso"},
                        "note": "setFrete substitui a referência interna para FreteExpresso em tempo de execução.",
                        "cells": [
                            {"idx": 0, "label": "c.frete", "val": "FreteExpresso", "state": "modified"},
                            {"idx": 1, "label": "pesoKg", "val": "-", "active": False},
                            {"idx": 2, "label": "resultado", "val": "16.0", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"pesoKg": "3.0", "v2": "40.0"},
                        "note": "Mesma chamada c.totalFrete(3.0) agora executa FreteExpresso -> 25 + 15 = 40.0.",
                        "cells": [
                            {"idx": 0, "label": "c.frete", "val": "FreteExpresso", "active": True},
                            {"idx": 1, "label": "pesoKg", "val": "3.0", "active": True},
                            {"idx": 2, "label": "resultado", "val": "40.0", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-6-6",
        "num": "6.6",
        "title": "Padrão Observer e Tratamento de Eventos",
        "pdfRef": "Javanotes Cap. 6 (6.3, pp. 283-294); Deitel Cap. 12 (12.7, p. 423)",
        "summary": "Observer define uma dependência um-para-muitos onde um Subject (Emissor) mantém uma lista de Observers (Listeners) e os notifica automaticamente quando seu estado muda.",
        "conceptHtml": (
            "<p>Em aplicações interativas e reativas, um evento (ex.: atualização de estoque, clique de botão, alteração de cotação) precisa avisar vários interessados sem que o emissor conheça os detalhes concretos de cada receptor. "
            "Esse é o padrão <strong>Observer</strong> (base de todo o sistema de eventos do Java Swing/JavaFX via interfaces <code>*Listener</code>).</p>"
            "<p>A estrutura possui dois papéis:</p>"
            "<ul>"
            "<li><strong>Subject (Observável):</strong> mantém uma coleção <code>List&lt;Observador&gt;</code>, com métodos para registrar (<code>adicionar</code>/<code>addListener</code>), remover e notificar todos os inscritos.</li>"
            "<li><strong>Observer (Observador/Listener):</strong> interface com um método de callback (ex.: <code>atualizar(evento)</code> ou <code>actionPerformed(ActionEvent e)</code>).</li>"
            "</ul>"
            "<p><strong>Ponte com ED:</strong> O Subject armazena seus ouvintes em uma <code>ArrayList</code> ou <code>CopyOnWriteArrayList</code>; a notificação é um percurso linear <code>O(k)</code> nos <code>k</code> observadores inscritos.</p>"
        ),
        "language": "java",
        "code": """import java.util.*;

interface EstoqueObserver {
    void aoAlterar(String produto, int novaQtd);
}

class ProdutoEstoque {
    private final String nome;
    private int qtd;
    private final List<EstoqueObserver> ouvintes = new ArrayList<>();

    public ProdutoEstoque(String nome, int qtd) {
        this.nome = nome;
        this.qtd = qtd;
    }

    public void registrar(EstoqueObserver obs) { ouvintes.add(obs); }

    public void baixar(int unidades) {
        this.qtd -= unidades;
        for (EstoqueObserver obs : ouvintes) {
            obs.aoAlterar(nome, qtd); // Notificacao automatica 1..N
        }
    }
}

public class Main {
    public static void main(String[] args) {
        ProdutoEstoque p = new ProdutoEstoque("Teclado", 5);
        p.registrar((prod, q) -> System.out.println("Painel: " + prod + "=" + q));
        p.registrar((prod, q) -> { if (q <= 2) System.out.println("ALERTA compra: " + prod); });
        p.baixar(3);
    }
}""",
        "logicSteps": [
            "ProdutoEstoque (Subject) armazena uma lista polimórfica List<EstoqueObserver> sem conhecer quem são os interessados.",
            "registrar(...) inscreve dois observadores distintos (um painel de UI e um alerta de reposição) via expressões lambda.",
            "Ao chamar p.baixar(3), o estado muda para 2 e o laço for-each dispara aoAlterar(\"Teclado\", 2) em todos os inscritos."
        ],
        "pitfall": (
            "Fazer o Subject chamar classes concretas diretamente (<code>painel.atualizar(); email.enviar();</code>) em vez de uma lista de interfaces <code>Observer</code> — ou tentar remover um observador da lista dentro do próprio <code>for-each</code> de notificação, causando <code>ConcurrentModificationException</code>."
        ),
        "memoryDiagram": {
            "caption": "Observer 1:N: ProdutoEstoque mantém ArrayList de referências para todos os EstoqueObserver registrados.",
            "cells": [
                {"idx": 0, "addr": "Subject", "val": "ProdutoEstoque(Teclado, 2)", "tag": "Emissor"},
                {"idx": 1, "addr": "ouvintes[0]", "val": "PainelListener", "tag": "Notificado #1"},
                {"idx": 2, "addr": "ouvintes[1]", "val": "AlertaCompraListener", "tag": "Notificado #2"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-6",
                "tabLabel": "Ciclo Observer",
                "badge": "1D • Eventos",
                "title": "Inscrição e disparo em cadeia no padrão Observer",
                "desc": "Veja a lista ouvintes crescer e disparar para os dois inscritos após baixar(3).",
                "kind": "1d",
                "codeLines": [
                    "ProdutoEstoque p = new ProdutoEstoque(\"Teclado\", 5);",
                    "p.registrar(painelListener);",
                    "p.registrar(alertaListener);",
                    "p.baixar(3);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"qtd": "5", "ouvintes.size()": "0"},
                        "note": "Subject criado com estoque 5 e lista de observadores vazia.",
                        "cells": [
                            {"idx": 0, "label": "qtd", "val": "5", "state": "modified"},
                            {"idx": 1, "label": "ouvinte[0]", "val": "-", "active": False},
                            {"idx": 2, "label": "ouvinte[1]", "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ouvintes.size()": "1"},
                        "note": "Primeiro observador (Painel) inscrito.",
                        "cells": [
                            {"idx": 0, "label": "qtd", "val": "5", "active": False},
                            {"idx": 1, "label": "ouvinte[0]", "val": "Painel", "state": "modified"},
                            {"idx": 2, "label": "ouvinte[1]", "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ouvintes.size()": "2"},
                        "note": "Segundo observador (Alerta) inscrito.",
                        "cells": [
                            {"idx": 0, "label": "qtd", "val": "5", "active": False},
                            {"idx": 1, "label": "ouvinte[0]", "val": "Painel", "active": False},
                            {"idx": 2, "label": "ouvinte[1]", "val": "Alerta", "state": "modified"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"qtd": "2", "notificados": "2"},
                        "note": "qtd cai para 2; ambos os listeners reagem em sequência (Painel imprime 2; Alerta dispara pois 2 <= 2).",
                        "cells": [
                            {"idx": 0, "label": "qtd", "val": "2", "state": "modified"},
                            {"idx": 1, "label": "ouvinte[0]", "val": "Painel: 2", "active": True},
                            {"idx": 2, "label": "ouvinte[1]", "val": "ALERTA!", "active": True}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-6-7",
        "num": "6.7",
        "title": "Arquitetura MVC (Model-View-Controller) em Java",
        "pdfRef": "Javanotes Cap. 6 (6.1 & 6.5-6.6, pp. 266, 305-320); Deitel Cap. 12 (12.4, p. 413)",
        "summary": "MVC organiza aplicações interativas em três papéis: Model (dados e regras), View (apresentação) e Controller (mediação de eventos e comandos entre View e Model).",
        "conceptHtml": (
            "<p>A arquitetura <strong>MVC (Model-View-Controller)</strong> aplica diretamente o SRP e o Observer em sistemas com interface de usuário (desktop Swing, console ou Web):</p>"
            "<ul>"
            "<li><strong>Model:</strong> encapsula o estado da aplicação e as regras de negócio (ex.: <code>Conta</code>, <code>Biblioteca</code>), sem saber se a interface é Swing, Web ou terminal.</li>"
            "<li><strong>View:</strong> exibe os dados ao usuário e captura interações brutas (cliques, campos de texto), sem conter lógica de negócio.</li>"
            "<li><strong>Controller:</strong> recebe a ação vinda da View, valida/converte entradas, aciona o Model e solicita a atualização da View.</li>"
            "</ul>"
            "<p><strong>Ponte com ATP & MPIBD:</strong> Enquanto em <strong>ATP</strong> um menu em C misturava <code>scanf</code>, cálculos e <code>printf</code> no mesmo <code>while</code>, o MVC permite trocar uma View de console por uma View Swing reaproveitando 100% do Model.</p>"
        ),
        "language": "java",
        "code": """// MODEL: dados e regra pura
class ContadorModel {
    private int valor = 0;
    public void incrementar() { valor++; }
    public int getValor() { return valor; }
}

// VIEW: apenas exibicao (sem logica de negocio)
class ContadorView {
    public void mostrar(int valor) {
        System.out.println("[VIEW] Valor atual = " + valor);
    }
}

// CONTROLLER: coordena View <-> Model
class ContadorController {
    private final ContadorModel model;
    private final ContadorView view;

    public ContadorController(ContadorModel model, ContadorView view) {
        this.model = model;
        this.view = view;
    }

    public void aoClicarMaisUm() {
        model.incrementar();
        view.mostrar(model.getValor());
    }
}

public class Main {
    public static void main(String[] args) {
        ContadorController ctrl = new ContadorController(new ContadorModel(), new ContadorView());
        ctrl.aoClicarMaisUm();
        ctrl.aoClicarMaisUm();
    }
}""",
        "logicSteps": [
            "ContadorModel guarda valor e a regra incrementar() sem importar Swing, System.out ou Scanner.",
            "ContadorView sabe apenas renderizar o inteiro recebido via mostrar(int).",
            "ContadorController conecta os dois mundos: ao receber o evento aoClicarMaisUm(), altera o Model e atualiza a View."
        ],
        "pitfall": (
            "Colocar regras de negócio dentro de um <code>ActionListener</code> na classe de tela (View) ou fazer o <code>Model</code> chamar <code>JOptionPane.showMessageDialog(...)</code> diretamente — isso acopla o domínio à interface gráfica."
        ),
        "memoryDiagram": {
            "caption": "Tríade MVC: Controller recebe evento da View, atualiza Model e devolve novo estado para a View.",
            "cells": [
                {"idx": 0, "addr": "View", "val": "exibe valor / dispara evento", "tag": "Apresentação"},
                {"idx": 1, "addr": "Controller", "val": "aoClicarMaisUm()", "tag": "Mediador"},
                {"idx": 2, "addr": "Model", "val": "valor: 0 -> 1 -> 2", "tag": "Estado + Regras"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-7",
                "tabLabel": "Fluxo MVC",
                "badge": "1D • MVC",
                "title": "Ciclo completo View -> Controller -> Model -> View",
                "desc": "Acompanhe duas ações de usuário trafegando pela arquitetura MVC.",
                "kind": "1d",
                "codeLines": [
                    "ContadorController ctrl = new ContadorController(model, view);",
                    "ctrl.aoClicarMaisUm();",
                    "ctrl.aoClicarMaisUm();"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"model.valor": "0"},
                        "note": "Controller conecta Model (valor=0) e View.",
                        "cells": [
                            {"idx": 0, "label": "View", "val": "aguardando", "active": False},
                            {"idx": 1, "label": "Controller", "val": "conectado", "state": "modified"},
                            {"idx": 2, "label": "Model", "val": "valor = 0", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"model.valor": "1", "view": "[VIEW] Valor atual = 1"},
                        "note": "1º clique: Controller chama model.incrementar() (1) e envia 1 para view.mostrar().",
                        "cells": [
                            {"idx": 0, "label": "View", "val": "mostra 1", "state": "modified"},
                            {"idx": 1, "label": "Controller", "val": "aoClicarMaisUm()", "active": True},
                            {"idx": 2, "label": "Model", "val": "valor = 1", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"model.valor": "2", "view": "[VIEW] Valor atual = 2"},
                        "note": "2º clique: Model avança para 2 e View é atualizada com 2.",
                        "cells": [
                            {"idx": 0, "label": "View", "val": "mostra 2", "state": "modified"},
                            {"idx": 1, "label": "Controller", "val": "aoClicarMaisUm()", "active": True},
                            {"idx": 2, "label": "Model", "val": "valor = 2", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-6-8",
        "num": "6.8",
        "title": "Interface Gráfica Swing: JFrame, JPanel e ActionListener",
        "pdfRef": "Deitel Cap. 12 (12.4 & 12.7, pp. 413-435); Javanotes Cap. 6 (6.1 & 6.5-6.6, pp. 266-326)",
        "summary": "Swing constrói GUIs desktop com hierarquia de contêineres (JFrame, JPanel), gerenciadores de layout e tratamento de eventos na Event Dispatch Thread (EDT) via ActionListener.",
        "conceptHtml": (
            "<p>No pacote <code>javax.swing</code>, a janela principal é um <code>JFrame</code>, dentro do qual adicionamos painéis (<code>JPanel</code>) e componentes (<code>JLabel</code>, <code>JTextField</code>, <code>JButton</code>) organizados por um <strong>LayoutManager</strong> (como <code>FlowLayout</code>, <code>BorderLayout</code> ou <code>GridLayout</code>).</p>"
            "<p>A interação do usuário funciona pelo padrão <strong>Observer</strong>: ao registrar <code>botao.addActionListener(e -> ...)</code>, o botão notifica o listener quando clicado. Toda criação e atualização de componentes Swing deve rodar na <strong>EDT (Event Dispatch Thread)</strong> usando <code>SwingUtilities.invokeLater(...)</code>.</p>"
            "<p><strong>Ponte com POO & Projetos:</strong> Em projetos Java desktop, a tela Swing (<code>JFrame</code>/<code>JPanel</code>) é apenas a <em>View</em> do MVC; o <code>ActionListener</code> aciona o <em>Controller</em> ou <em>Service</em> sem colocar SQL dentro do botão.</p>"
        ),
        "language": "java",
        "code": """import javax.swing.*;
import java.awt.*;

public class TelaSaudacao extends JFrame {
    private final JTextField campoNome = new JTextField(12);
    private final JLabel rotulo = new JLabel("Digite seu nome");
    private final JButton botao = new JButton("Saudar");

    public TelaSaudacao() {
        super("Exemplo Swing");
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        JPanel painel = new JPanel(new FlowLayout());
        painel.add(campoNome);
        painel.add(botao);
        painel.add(rotulo);
        // Observer: ActionListener responde ao clique na EDT
        botao.addActionListener(e -> rotulo.setText("Ola, " + campoNome.getText() + "!"));
        setContentPane(painel);
        pack();
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> new TelaSaudacao().setVisible(true));
    }
}""",
        "logicSteps": [
            "JFrame define a janela principal com setDefaultCloseOperation(EXIT_ON_CLOSE) para encerrar a JVM ao fechar.",
            "JPanel organiza JTextField, JButton e JLabel usando FlowLayout e é definido como contentPane da janela.",
            "botao.addActionListener(...) registra um listener (Observer) que lê campoNome.getText() e atualiza rotulo.setText() na EDT iniciada por SwingUtilities.invokeLater."
        ],
        "pitfall": (
            "Executar consultas lentas ao banco (JDBC) ou laços pesados diretamente dentro do <code>actionPerformed</code> na EDT: isso congela toda a interface gráfica (janela não redesenha nem responde a cliques). Outra armadilha clássica é esquecer <code>setDefaultCloseOperation</code> ou <code>setVisible(true)</code>."
        ),
        "memoryDiagram": {
            "caption": "Árvore de componentes Swing + Loop de eventos na Event Dispatch Thread (EDT).",
            "cells": [
                {"idx": 0, "addr": "JFrame", "val": "TelaSaudacao (pack/visible)", "tag": "Janela Top-Level"},
                {"idx": 1, "addr": "JPanel", "val": "FlowLayout [campo, btn, lbl]", "tag": "ContentPane"},
                {"idx": 2, "addr": "ActionListener", "val": "e -> rotulo.setText(...)", "tag": "Executado na EDT"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-8",
                "tabLabel": "Eventos Swing EDT",
                "badge": "1D • Swing GUI",
                "title": "Ciclo de inicialização e clique em botão no Swing",
                "desc": "Acompanhe a montagem da árvore de componentes e o disparo do ActionListener.",
                "kind": "1d",
                "codeLines": [
                    "SwingUtilities.invokeLater(() -> new TelaSaudacao().setVisible(true));",
                    "painel.add(campoNome); painel.add(botao); painel.add(rotulo);",
                    "botao.addActionListener(e -> rotulo.setText(\"Ola, \" + campoNome.getText()));",
                    "// Usuario digita \"Ada\" e clica em Saudar"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"thread": "EDT (Event Dispatch Thread)", "visivel": "false"},
                        "note": "Agenda a criação da GUI na thread segura de eventos do Swing (EDT).",
                        "cells": [
                            {"idx": 0, "label": "EDT", "val": "invokeLater()", "active": True},
                            {"idx": 1, "label": "JPanel", "val": "vazio", "active": False},
                            {"idx": 2, "label": "rotulo", "val": "\"Digite seu nome\"", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"layout": "FlowLayout", "filhos": "3"},
                        "note": "Adiciona campoNome, botao e rotulo ao JPanel e chama pack() + setVisible(true).",
                        "cells": [
                            {"idx": 0, "label": "EDT", "val": "janela visível", "state": "modified"},
                            {"idx": 1, "label": "JPanel", "val": "[Text, Btn, Lbl]", "state": "modified"},
                            {"idx": 2, "label": "rotulo", "val": "\"Digite seu nome\"", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"listener": "registrado no JButton"},
                        "note": "Conecta o ActionListener (padrão Observer) à lista de ouvintes de botao.",
                        "cells": [
                            {"idx": 0, "label": "EDT", "val": "escutando", "active": False},
                            {"idx": 1, "label": "JButton", "val": "1 ActionListener", "state": "modified"},
                            {"idx": 2, "label": "rotulo", "val": "\"Digite seu nome\"", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"campoNome": "\"Ada\"", "rotulo": "\"Ola, Ada!\""},
                        "note": "Clique dispara ActionEvent na EDT; lambda lê \"Ada\" e atualiza o JLabel.",
                        "cells": [
                            {"idx": 0, "label": "EDT", "val": "ActionEvent!", "active": True},
                            {"idx": 1, "label": "JButton", "val": "clicado", "active": True},
                            {"idx": 2, "label": "rotulo", "val": "\"Ola, Ada!\"", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-6-9",
        "num": "6.9",
        "title": "Fluxos de I/O (java.io) e Arquivos Texto (BufferedReader / PrintWriter)",
        "pdfRef": "Caelum Cap. 15 (15.1-15.6, pp. 198-205); Deitel Cap. 15 (15.2-15.4, pp. 543-554); Javanotes Cap. 11 (pp. 545-565)",
        "summary": "O pacote java.io adota o padrão Decorator encadeando fluxos de bytes (FileInputStream), caracteres (InputStreamReader com UTF-8) e buffers (BufferedReader / PrintWriter) com try-with-resources.",
        "conceptHtml": (
            "<p>A biblioteca clássica <code>java.io</code> separa fluxos orientados a <strong>bytes</strong> (<code>InputStream</code> / <code>OutputStream</code>) de fluxos orientados a <strong>caracteres Unicode</strong> (<code>Reader</code> / <code>Writer</code>). "
            "Para ler e gravar arquivos texto com eficiência e codificação explícita (<code>UTF-8</code>), encadeamos decoradores (padrão <em>Decorator</em>):</p>"
            "<ul>"
            "<li><strong>Leitura:</strong> <code>FileInputStream</code> (bytes do disco) &rarr; <code>InputStreamReader(..., UTF_8)</code> (decodifica caracteres) &rarr; <code>BufferedReader</code> (bufferiza e fornece <code>readLine()</code>).</li>"
            "<li><strong>Escrita:</strong> <code>FileOutputStream</code> &rarr; <code>OutputStreamWriter(..., UTF_8)</code> &rarr; <code>PrintWriter</code> (ou <code>BufferedWriter</code>).</li>"
            "</ul>"
            "<p><strong>Ponte com ATP (Arquivos em C):</strong> Em <strong>ATP</strong>, você fazia <code>FILE *fp = fopen(...); fgets(...); fclose(fp);</code> e corria risco de esquecer <code>fclose</code> em retornos antecipados. Em Java 7+, o bloco <code>try (BufferedReader br = ...)</code> fecha o recurso automaticamente via <code>AutoCloseable</code>, mesmo se ocorrer <code>IOException</code>!</p>"
        ),
        "language": "java",
        "code": """import java.io.*;
import java.nio.charset.StandardCharsets;

public class Main {
    public static void main(String[] args) {
        String caminho = "notas.txt";

        // Escrita segura com try-with-resources e UTF-8 explicito
        try (PrintWriter pw = new PrintWriter(
                new OutputStreamWriter(new FileOutputStream(caminho), StandardCharsets.UTF_8))) {
            pw.println("Ana;9.5");
            pw.println("Bruno;8.0");
        } catch (IOException e) {
            System.err.println("Erro ao gravar: " + e.getMessage());
        }

        // Leitura linha a linha ate readLine() == null (EOF)
        try (BufferedReader br = new BufferedReader(
                new InputStreamReader(new FileInputStream(caminho), StandardCharsets.UTF_8))) {
            String linha;
            while ((linha = br.readLine()) != null) {
                String[] partes = linha.split(";");
                System.out.println("Aluno=" + partes[0] + " Nota=" + partes[1]);
            }
        } catch (IOException e) {
            System.err.println("Erro ao ler: " + e.getMessage());
        }
    }
}""",
        "logicSteps": [
            "OutputStreamWriter e InputStreamReader fazem a ponte byte <-> caractere com StandardCharsets.UTF_8, evitando acentos corrompidos entre Windows e Linux.",
            "BufferedReader acumula blocos em RAM (buffer) reduzindo chamadas ao sistema operacional e oferece readLine(), que devolve null ao atingir o fim do arquivo (EOF).",
            "O bloco try-with-resources fecha automaticamente PrintWriter e BufferedReader ao sair do bloco try, substituindo o fclose() manual de C/ATP."
        ],
        "pitfall": (
            "Usar <code>FileReader</code> ou <code>FileWriter</code> sem especificar charset (em versões antigas usava o encoding padrão do SO, gerando bugs de acentuação) ou abrir <code>BufferedReader</code> sem <code>try-with-resources</code>, vazando descritores de arquivo no sistema operacional."
        ),
        "memoryDiagram": {
            "caption": "Cadeia Decorator em java.io: bytes no disco são convertidos para chars UTF-8 e agrupados em linhas pelo BufferedReader.",
            "cells": [
                {"idx": 0, "addr": "Disco", "val": "FileInputStream (bytes)", "tag": "Camada Física"},
                {"idx": 1, "addr": "Adapter", "val": "InputStreamReader(UTF_8)", "tag": "Bytes -> Chars"},
                {"idx": 2, "addr": "Buffer", "val": "BufferedReader.readLine()", "tag": "RAM: String ou null (EOF)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-9",
                "tabLabel": "Leitura EOF em java.io",
                "badge": "1D • java.io",
                "title": "Ciclo readLine() até EOF com try-with-resources",
                "desc": "Acompanhe a leitura de 2 linhas e o fechamento automático ao atingir null.",
                "kind": "1d",
                "codeLines": [
                    "try (BufferedReader br = new BufferedReader(...)) {",
                    "    while ((linha = br.readLine()) != null) {",
                    "        String[] partes = linha.split(\";\");",
                    "    } // br.close() automatico!"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"br": "aberto (UTF-8)", "linha": "null"},
                        "note": "Recurso aberto no cabeçalho do try-with-resources.",
                        "cells": [
                            {"idx": 0, "label": "Stream", "val": "ABERTO", "state": "modified"},
                            {"idx": 1, "label": "linha", "val": "null", "active": False},
                            {"idx": 2, "label": "partes", "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"linha": "\"Ana;9.5\""},
                        "note": "1ª chamada readLine() lê a linha 1 do buffer (!= null).",
                        "cells": [
                            {"idx": 0, "label": "Stream", "val": "pos=1", "active": True},
                            {"idx": 1, "label": "linha", "val": "Ana;9.5", "state": "modified"},
                            {"idx": 2, "label": "partes", "val": "[Ana, 9.5]", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"linha": "\"Bruno;8.0\""},
                        "note": "2ª chamada readLine() lê \"Bruno;8.0\" e faz split(\";\").",
                        "cells": [
                            {"idx": 0, "label": "Stream", "val": "pos=2", "active": True},
                            {"idx": 1, "label": "linha", "val": "Bruno;8.0", "state": "modified"},
                            {"idx": 2, "label": "partes", "val": "[Bruno, 8.0]", "state": "modified"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"linha": "null (EOF)", "br": "FECHADO"},
                        "note": "3ª chamada readLine() retorna null (EOF); sai do while e invoca br.close() automaticamente.",
                        "cells": [
                            {"idx": 0, "label": "Stream", "val": "FECHADO", "state": "eof"},
                            {"idx": 1, "label": "linha", "val": "null", "active": False},
                            {"idx": 2, "label": "partes", "val": "fim", "active": False}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-6-10",
        "num": "6.10",
        "title": "Java NIO (Path, Files) e Serialização Básica",
        "pdfRef": "Deitel Cap. 15 (15.3 & 15.5, pp. 544-560); Javanotes Cap. 11 (pp. 545-580)",
        "summary": "java.nio.file (Path e Files) simplifica manipulação de arquivos texto/binários com UTF-8 padrão, enquanto Serializable permite gravar e restaurar grafos de objetos em bytes.",
        "conceptHtml": (
            "<p>Introduzida no Java 7, a API <strong>NIO.2 (<code>java.nio.file</code>)</strong> modernizou a manipulação de caminhos e arquivos:</p>"
            "<ul>"
            "<li><code>Path</code> (criado por <code>Path.of(\"pasta\", \"arquivo.csv\")</code> ou <code>Paths.get(...)</code>) representa o caminho de forma independente do sistema operacional (<code>/</code> vs <code>\\</code>).</li>"
            "<li><code>Files</code> oferece métodos estáticos de alto nível que já usam <code>UTF-8</code> por padrão: <code>Files.writeString(...)</code>, <code>Files.readAllLines(path)</code>, <code>Files.lines(path)</code> (Stream preguiçosa) e <code>Files.exists(path)</code>.</li>"
            "</ul>"
            "<p>Já a <strong>Serialização Java</strong> converte um objeto em sequência de bytes via <code>ObjectOutputStream</code> e o reconstrói via <code>ObjectInputStream</code>, exigindo que a classe implemente a interface marcadora <code>Serializable</code> e declare <code>serialVersionUID</code> (atributos marcados como <code>transient</code> são ignorados).</p>"
            "<p><strong>Ponte com ATP & ED:</strong> Em <strong>ATP</strong>, gravar <code>struct</code> em binário com <code>fwrite</code> falhava se a struct contivesse ponteiros (endereços de memória não sobrevivem entre execuções!). A serialização Java resolve esse problema percorrendo o grafo de referências de objetos, mas exige atenção com versão de classe e segurança.</p>"
        ),
        "language": "java",
        "code": """import java.io.*;
import java.nio.file.*;
import java.util.*;

class LivroRegistro implements Serializable {
    private static final long serialVersionUID = 1L;
    private final String titulo;
    private transient String cacheTemporario = "nao-gravado";

    public LivroRegistro(String titulo) { this.titulo = titulo; }
    public String getTitulo() { return titulo; }
    public String getCache() { return cacheTemporario; }
}

public class Main {
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        // 1) Java NIO: escrita e leitura enxutas em UTF-8
        Path csv = Path.of("catalogo.csv");
        Files.write(csv, List.of("1;Clean Code", "2;Effective Java"));
        List<String> linhas = Files.readAllLines(csv);
        System.out.println("NIO linhas: " + linhas.size());

        // 2) Serializacao binaria de objeto
        Path bin = Path.of("livro.ser");
        try (ObjectOutputStream out = new ObjectOutputStream(Files.newOutputStream(bin))) {
            out.writeObject(new LivroRegistro("Java Como Programar"));
        }
        try (ObjectInputStream in = new ObjectInputStream(Files.newInputStream(bin))) {
            LivroRegistro r = (LivroRegistro) in.readObject();
            System.out.println(r.getTitulo() + " | transient=" + r.getCache());
        }
    }
}""",
        "logicSteps": [
            "Path.of(\"catalogo.csv\") e Files.write/readAllLines eliminam o encadeamento verboso de streams para arquivos texto pequenos/médios.",
            "LivroRegistro implementa Serializable com serialVersionUID = 1L para garantir compatibilidade de versão na desserialização.",
            "O modificador transient impede que cacheTemporario seja gravado em disco; ao desserializar, esse campo volta como null."
        ],
        "pitfall": (
            "Tentar serializar uma classe que possui um atributo cuja classe não implementa <code>Serializable</code> (causa <code>NotSerializableException</code> em runtime), ou usar <code>Files.readAllLines</code> em arquivos de vários gigabytes (carrega tudo na RAM — para arquivos grandes use <code>Files.lines(path)</code> ou <code>BufferedReader</code>)."
        ),
        "memoryDiagram": {
            "caption": "Serialização Java: atributos normais vão para o fluxo de bytes; campos transient não são persistidos e retornam null/0.",
            "cells": [
                {"idx": 0, "addr": "Objeto Original", "val": "titulo=\"Java...\", cache=\"nao-gravado\"", "tag": "Heap antes"},
                {"idx": 1, "addr": "livro.ser (bytes)", "val": "serialVersionUID=1L | titulo", "tag": "Disco (sem transient)"},
                {"idx": 2, "addr": "Objeto Restaurado", "val": "titulo=\"Java...\", cache=null", "tag": "Heap depois"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-10",
                "tabLabel": "NIO & Serialização",
                "badge": "1D • NIO / Binário",
                "title": "Persistência com Files e efeito do modificador transient",
                "desc": "Observe a diferença entre campos serializáveis e o campo transient após readObject().",
                "kind": "1d",
                "codeLines": [
                    "LivroRegistro orig = new LivroRegistro(\"Java Como Programar\");",
                    "out.writeObject(orig);",
                    "LivroRegistro rest = (LivroRegistro) in.readObject();",
                    "// rest.getTitulo() vs rest.getCache()"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"orig.titulo": "Java Como Programar", "orig.cache": "nao-gravado"},
                        "note": "Objeto criado na Heap com ambos os atributos preenchidos.",
                        "cells": [
                            {"idx": 0, "label": "titulo", "val": "Java Como Programar", "state": "modified"},
                            {"idx": 1, "label": "cache (transient)", "val": "nao-gravado", "state": "modified"},
                            {"idx": 2, "label": "disco", "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"serialVersionUID": "1L", "gravado": "titulo"},
                        "note": "ObjectOutputStream grava metadados + titulo, ignorando o campo transient.",
                        "cells": [
                            {"idx": 0, "label": "titulo", "val": "serializado", "active": True},
                            {"idx": 1, "label": "cache (transient)", "val": "ignorado", "active": False},
                            {"idx": 2, "label": "livro.ser", "val": "bytes(uid=1L, titulo)", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"rest.titulo": "Java Como Programar", "rest.cache": "null"},
                        "note": "ObjectInputStream reconstrói nova instância na Heap sem executar o construtor; transient assume valor padrão (null).",
                        "cells": [
                            {"idx": 0, "label": "rest.titulo", "val": "Java Como Programar", "state": "modified"},
                            {"idx": 1, "label": "rest.cache", "val": "null", "state": "eof"},
                            {"idx": 2, "label": "orig == rest", "val": "false (cópia)", "active": False}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-6-11",
        "num": "6.11",
        "title": "Persistência Relacional com JDBC (Ponte POO <-> MPIBD SQL)",
        "pdfRef": "Deitel Cap. 24 (24.1-24.6, pp. 848-875); Caelum Cap. 10 (10.4, p. 133)",
        "summary": "JDBC (Java Database Connectivity) é a API padrão de interfaces em java.sql que conecta o modelo orientado a objetos do Java a bancos relacionais (SQLite, PostgreSQL, MySQL) via Drivers.",
        "conceptHtml": (
            "<p>Arquivos texto ou serializados atendem bem cargas simples, mas não oferecem consultas indexadas concorrentes, integridade referencial ou transações ACID. Para isso usamos bancos relacionais através do <strong>JDBC (<code>java.sql.*</code>)</strong>.</p>"
            "<p>O JDBC aplica perfeitamente o princípio <strong>DIP</strong>: o código Java programa contra interfaces padrão (<code>Connection</code>, <code>PreparedStatement</code>, <code>ResultSet</code>), enquanto o fabricante do SGBD fornece o <strong>Driver JDBC</strong> concreto em um arquivo <code>.jar</code> (ex.: PostgreSQL, MySQL, SQLite) registrado pelo <code>DriverManager</code> usando uma <strong>URL JDBC</strong> (<code>jdbc:sqlite:biblioteca.db</code> ou <code>jdbc:postgresql://localhost:5432/ads</code>).</p>"
            "<p><strong>Ponte com MPIBD (SQL):</strong> Em <strong>MPIBD</strong>, você modelou tabelas com chaves primárias (<code>PK</code>), estrangeiras (<code>FK</code>) e comandos <code>SELECT/INSERT/UPDATE/DELETE</code>. Na ponte POO &harr; Relacional (mapeamento objeto-relacional manual), cada <strong>tabela</strong> corresponde a uma <strong>classe de domínio</strong>, cada <strong>linha</strong> a uma <strong>instância (objeto)</strong> e cada <strong>coluna</strong> a um <strong>atributo</strong>.</p>"
        ),
        "language": "java",
        "code": """import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;

// ConnectionFactory centraliza criacao de conexao JDBC (Factory + DIP)
class ConnectionFactory {
    private static final String URL = "jdbc:sqlite:biblioteca.db";

    public static Connection getConnection() throws SQLException {
        // DriverManager localiza o driver JDBC registrado para jdbc:sqlite:...
        return DriverManager.getConnection(URL);
    }
}

public class Main {
    public static void main(String[] args) {
        try (Connection conn = ConnectionFactory.getConnection()) {
            System.out.println("Conectado! AutoCommit=" + conn.getAutoCommit());
        } catch (SQLException e) {
            System.err.println("Falha JDBC: " + e.getMessage());
        }
    }
}""",
        "logicSteps": [
            "O código importa apenas interfaces de java.sql (Connection, SQLException), mantendo-se independente de classes proprietárias do SGBD.",
            "DriverManager.getConnection(URL) inspeciona o prefixo jdbc:sqlite: e delega a criação da Connection ao Driver JDBC presente no classpath.",
            "try (Connection conn = ...) garante o fechamento físico da conexão TCP/arquivo com o banco ao término do bloco."
        ],
        "pitfall": (
            "Esquecer de adicionar o <code>.jar</code> do Driver JDBC ao classpath (gera <code>SQLException: No suitable driver found</code>), ou deixar senhas e URLs repetidas em dezenas de classes em vez de isolá-las numa <code>ConnectionFactory</code>."
        ),
        "memoryDiagram": {
            "caption": "Ponte JDBC (DIP): Aplicação depende de java.sql.Connection; o Driver .jar implementa o protocolo real do SGBD.",
            "cells": [
                {"idx": 0, "addr": "Aplicação Java", "val": "usa java.sql.Connection", "tag": "Objeto POO"},
                {"idx": 1, "addr": "DriverManager", "val": "URL jdbc:<sgbd>:...", "tag": "Roteador JDBC"},
                {"idx": 2, "addr": "Driver .jar", "val": "SQLite / Postgres / MySQL", "tag": "Tabelas MPIBD (SQL)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-11",
                "tabLabel": "Conexão JDBC",
                "badge": "1D • JDBC",
                "title": "Ciclo de vida de uma Connection via ConnectionFactory",
                "desc": "Acompanhe a resolução do driver pelo DriverManager e o fechamento automático via try-with-resources.",
                "kind": "1d",
                "codeLines": [
                    "try (Connection conn = ConnectionFactory.getConnection()) {",
                    "    boolean ok = !conn.isClosed();",
                    "    // executa operacoes SQL",
                    "} // conn.close() automatico"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"url": "jdbc:sqlite:biblioteca.db", "conn": "abrindo"},
                        "note": "DriverManager seleciona o Driver compatível com jdbc:sqlite e abre a conexão.",
                        "cells": [
                            {"idx": 0, "label": "Interface", "val": "Connection", "active": True},
                            {"idx": 1, "label": "Driver", "val": "SQLiteJDBC", "state": "modified"},
                            {"idx": 2, "label": "Estado", "val": "ABERTA", "state": "modified"}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ok": "true", "autoCommit": "true"},
                        "note": "Conexão ativa pronta para receber PreparedStatement e transações.",
                        "cells": [
                            {"idx": 0, "label": "Interface", "val": "Connection", "active": False},
                            {"idx": 1, "label": "Driver", "val": "SQLiteJDBC", "active": True},
                            {"idx": 2, "label": "Estado", "val": "ATIVA", "active": True}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"conn": "FECHADA"},
                        "note": "Fim do try-with-resources invoca conn.close() automaticamente, liberando socket/arquivo.",
                        "cells": [
                            {"idx": 0, "label": "Interface", "val": "Connection", "active": False},
                            {"idx": 1, "label": "Driver", "val": "SQLiteJDBC", "active": False},
                            {"idx": 2, "label": "Estado", "val": "FECHADA", "state": "eof"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-6-12",
        "num": "6.12",
        "title": "JDBC na Prática: Connection, PreparedStatement e ResultSet",
        "pdfRef": "Deitel Cap. 24 (24.6, pp. 863-875)",
        "summary": "PreparedStatement parametriza consultas SQL com placeholders (?) prevenindo SQL Injection, enquanto ResultSet navega linha a linha pelas tuplas retornadas usando next().",
        "conceptHtml": (
            "<p>Para executar comandos SQL com segurança e desempenho, o JDBC oferece três objetos principais:</p>"
            "<ul>"
            "<li><code>PreparedStatement</code>: pré-compila o SQL com marcadores <code>?</code> (ex.: <code>INSERT INTO livro(titulo, ano) VALUES (?, ?)</code>) e injeta valores tipados via <code>setString(1, ...)</code>, <code>setInt(2, ...)</code> — os índices começam em <strong>1</strong>! Isso elimina <strong>SQL Injection</strong> porque os parâmetros são tratados como dados literais, nunca como código SQL.</li>"
            "<li><code>executeUpdate()</code>: usado para <code>INSERT</code>, <code>UPDATE</code>, <code>DELETE</code> e DDL, retornando o número de linhas afetadas.</li>"
            "<li><code>executeQuery()</code> e <code>ResultSet</code>: usados para <code>SELECT</code>. O cursor do <code>ResultSet</code> inicia <strong>antes da primeira linha</strong>; por isso é obrigatório chamar <code>rs.next()</code> em um <code>while</code> (ou <code>if</code> para busca por PK) antes de ler colunas com <code>rs.getInt(\"id\")</code> ou <code>rs.getString(\"titulo\")</code>.</li>"
            "</ul>"
            "<p><strong>Ponte com MPIBD (SQL):</strong> Controle transacional explícito usa <code>conn.setAutoCommit(false)</code>, <code>conn.commit()</code> em caso de sucesso e <code>conn.rollback()</code> no <code>catch</code> para garantir atomicidade entre múltiplos <code>INSERT/UPDATE</code>.</p>"
        ),
        "language": "java",
        "code": """import java.sql.*;
import java.util.*;

class LivroConsulta {
    public static void inserir(Connection conn, String titulo, int ano) throws SQLException {
        String sql = "INSERT INTO livro (titulo, ano) VALUES (?, ?)";
        try (PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setString(1, titulo); // indice 1-based
            ps.setInt(2, ano);
            ps.executeUpdate();
        }
    }

    public static List<String> buscarPorAnoMinimo(Connection conn, int anoMin) throws SQLException {
        List<String> lista = new ArrayList<>();
        String sql = "SELECT id, titulo FROM livro WHERE ano >= ? ORDER BY titulo";
        try (PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, anoMin);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) { // Move cursor da posicao -1 para cada tupla
                    lista.add(rs.getInt("id") + ":" + rs.getString("titulo"));
                }
            }
        }
        return lista;
    }
}""",
        "logicSteps": [
            "O SQL usa placeholders '?' em vez de concatenar Strings do usuário ('... ' + titulo + '...'), bloqueando SQL Injection.",
            "Os métodos setString(1, ...) e setInt(2, ...) usam numeração iniciada em 1 (diferente de arrays Java que iniciam em 0).",
            "ResultSet é aninhado em try-with-resources próprio e percorrido com while (rs.next()), lendo os campos da linha corrente."
        ],
        "pitfall": (
            "Usar <code>Statement</code> concatenando strings (vulnerável a <strong>SQL Injection</strong> como <code>' OR '1'='1</code>), tentar ler <code>rs.getString(...)</code> sem chamar <code>rs.next()</code> antes (lança <code>SQLException</code> de cursor inválido) ou passar índice <code>0</code> em <code>ps.setString(0, ...)</code>."
        ),
        "memoryDiagram": {
            "caption": "Cursor do ResultSet: começa antes da linha 1; cada rs.next() avança para a próxima tupla retornada pelo SGBD.",
            "cells": [
                {"idx": 0, "addr": "Antes do 1º", "val": "cursor inicial (inválido p/ get)", "tag": "Antes de rs.next()"},
                {"idx": 1, "addr": "Tupla #1", "val": "id=1, titulo=\"Clean Code\"", "tag": "1º rs.next() -> true"},
                {"idx": 2, "addr": "Tupla #2", "val": "id=2, titulo=\"Effective Java\"", "tag": "2º rs.next() -> true"},
                {"idx": 3, "addr": "Fim", "val": "cursor após última", "tag": "3º rs.next() -> false"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-12",
                "tabLabel": "Cursor ResultSet",
                "badge": "1D • JDBC Query",
                "title": "Bind 1-based no PreparedStatement e avanço do cursor ResultSet",
                "desc": "Acompanhe a substituição do '?' e o cursor de rs.next() em duas tuplas.",
                "kind": "1d",
                "codeLines": [
                    "ps.setInt(1, 2015);",
                    "ResultSet rs = ps.executeQuery();",
                    "while (rs.next()) { lista.add(rs.getString(\"titulo\")); }",
                    "// ultimo rs.next() retorna false e fecha rs"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"param[1]": "2015"},
                        "note": "Vincula 2015 ao primeiro '?' da query com segurança contra SQL Injection.",
                        "cells": [
                            {"idx": 0, "label": "PreparedStatement", "val": "ano >= 2015", "state": "modified"},
                            {"idx": 1, "label": "Cursor RS", "val": "não aberto", "active": False},
                            {"idx": 2, "label": "lista", "val": "[]", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"cursor": "pos = -1 (antes da 1ª)"},
                        "note": "executeQuery() executa o SELECT no SGBD e posiciona o cursor antes da primeira linha.",
                        "cells": [
                            {"idx": 0, "label": "PreparedStatement", "val": "executado", "active": False},
                            {"idx": 1, "label": "Cursor RS", "val": "pos -1", "state": "modified"},
                            {"idx": 2, "label": "lista", "val": "[]", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"rs.next()": "true (linha 1)", "titulo": "Clean Code"},
                        "note": "1ª iteração: rs.next() move para linha 1 e lê \"Clean Code\"; na 2ª lê \"Effective Java\".",
                        "cells": [
                            {"idx": 0, "label": "PreparedStatement", "val": "ativo", "active": False},
                            {"idx": 1, "label": "Cursor RS", "val": "linha 1 -> 2", "active": True},
                            {"idx": 2, "label": "lista", "val": "[\"Clean Code\", \"Effective Java\"]", "state": "modified"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"rs.next()": "false"},
                        "note": "Não há mais tuplas; rs.next() devolve false e try-with-resources fecha rs e ps.",
                        "cells": [
                            {"idx": 0, "label": "PreparedStatement", "val": "FECHADO", "state": "eof"},
                            {"idx": 1, "label": "Cursor RS", "val": "FECHADO", "state": "eof"},
                            {"idx": 2, "label": "lista", "val": "2 itens", "active": False}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-6-13",
        "num": "6.13",
        "title": "Padrão DAO / Repository: Isolando SQL do Domínio",
        "pdfRef": "Caelum Cap. 10 (10.4, p. 133); Deitel Cap. 24 (24.6, pp. 863-875)",
        "summary": "O padrão DAO/Repository encapsula toda a lógica de acesso a dados (SQL, arquivos ou memória) atrás de uma interface orientada a objetos, mantendo o domínio livre de detalhes de persistência.",
        "conceptHtml": (
            "<p>Espalhar comandos <code>SELECT</code> e <code>INSERT</code> pelas telas Swing ou serviços de negócio viola SRP e DIP. O padrão <strong>DAO (Data Access Object)</strong> ou <strong>Repository</strong> resolve isso criando um contrato orientado a objetos para persistir e recuperar entidades (CRUD: <em>Create, Read, Update, Delete</em>).</p>"
            "<p>Ao definir uma <strong>interface</strong> como <code>LivroRepository</code> com métodos <code>salvar(Livro)</code>, <code>buscarPorId(int)</code> e <code>listarTodos()</code>, conseguimos ter múltiplas implementações intercambiáveis:</p>"
            "<ul>"
            "<li><code>LivroJdbcDao</code> (produção com banco relacional SQL via JDBC);</li>"
            "<li><code>LivroArquivoDao</code> (persistência em CSV/NIO);</li>"
            "<li><code>LivroMemoriaRepository</code> (usada em testes unitários rápidos com <code>HashMap</code>/<code>ArrayList</code> sem precisar de banco!).</li>"
            "</ul>"
            "<p><strong>Ponte com ED & MPIBD:</strong> A implementação em memória usa estruturas de <strong>ED</strong> (<code>HashMap&lt;Integer, Livro&gt;</code> para busca <code>O(1)</code> por chave), enquanto a implementação JDBC traduz os mesmos objetos para tabelas de <strong>MPIBD</strong>.</p>"
        ),
        "language": "java",
        "code": """import java.util.*;

class Livro {
    private final int id;
    private final String titulo;
    public Livro(int id, String titulo) { this.id = id; this.titulo = titulo; }
    public int getId() { return id; }
    public String getTitulo() { return titulo; }
}

// Contrato Repository (camada de dominio desconhece SQL)
interface LivroRepository {
    void salvar(Livro livro);
    Livro buscarPorId(int id);
    List<Livro> listarTodos();
}

// Implementacao em memoria (ideal para testes e prototipos sem SGBD)
class LivroMemoriaRepository implements LivroRepository {
    private final Map<Integer, Livro> banco = new LinkedHashMap<>();

    public void salvar(Livro livro) { banco.put(livro.getId(), livro); }
    public Livro buscarPorId(int id) { return banco.get(id); }
    public List<Livro> listarTodos() { return new ArrayList<>(banco.values()); }
}

public class Main {
    public static void main(String[] args) {
        LivroRepository repo = new LivroMemoriaRepository();
        repo.salvar(new Livro(1, "Arquitetura Limpa"));
        repo.salvar(new Livro(2, "Padroes de Projeto"));
        System.out.println(repo.buscarPorId(2).getTitulo() + " | total=" + repo.listarTodos().size());
    }
}""",
        "logicSteps": [
            "LivroRepository expõe operações em termos de objetos Livro, sem expor Connection, ResultSet ou nomes de colunas SQL.",
            "LivroMemoriaRepository usa LinkedHashMap<Integer, Livro> para manter ordem de inserção e busca O(1) por id.",
            "Qualquer Service que receba LivroRepository no construtor funciona igualmente bem com LivroMemoriaRepository ou LivroJdbcDao."
        ],
        "pitfall": (
            "Fazer métodos do DAO retornarem <code>ResultSet</code> diretamente para o Service ou View! Isso vaza detalhes do JDBC para fora da camada de persistência e impede fechar a conexão dentro do DAO."
        ),
        "memoryDiagram": {
            "caption": "Repository/DAO: Service fala com LivroRepository; por trás, pode haver HashMap em memória ou JdbcDao no SQL.",
            "cells": [
                {"idx": 0, "addr": "Service", "val": "repo -> LivroRepository", "tag": "Regra de Negócio"},
                {"idx": 1, "addr": "MemoriaRepo", "val": "LinkedHashMap{1:L1, 2:L2}", "tag": "Implementação A (ED)"},
                {"idx": 2, "addr": "JdbcDao", "val": "PreparedStatement -> SQL", "tag": "Implementação B (MPIBD)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-13",
                "tabLabel": "CRUD no Repository",
                "badge": "1D • DAO/Repository",
                "title": "Persistência e consulta desacopladas via LivroRepository",
                "desc": "Acompanhe o LinkedHashMap interno durante salvar(), buscarPorId() e listarTodos().",
                "kind": "1d",
                "codeLines": [
                    "LivroRepository repo = new LivroMemoriaRepository();",
                    "repo.salvar(new Livro(1, \"Arquitetura Limpa\"));",
                    "repo.salvar(new Livro(2, \"Padroes de Projeto\"));",
                    "Livro achado = repo.buscarPorId(2);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"repo": "LivroMemoriaRepository", "size": "0"},
                        "note": "Instancia o repositório com mapa vazio, tipado pela interface LivroRepository.",
                        "cells": [
                            {"idx": 0, "label": "id=1", "val": "vazio", "active": False},
                            {"idx": 1, "label": "id=2", "val": "vazio", "active": False},
                            {"idx": 2, "label": "achado", "val": "null", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"banco[1]": "Arquitetura Limpa", "size": "1"},
                        "note": "salvar() insere chave 1 no LinkedHashMap.",
                        "cells": [
                            {"idx": 0, "label": "id=1", "val": "Arquitetura Limpa", "state": "modified"},
                            {"idx": 1, "label": "id=2", "val": "vazio", "active": False},
                            {"idx": 2, "label": "achado", "val": "null", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"banco[2]": "Padroes de Projeto", "size": "2"},
                        "note": "salvar() insere chave 2 preservando ordem.",
                        "cells": [
                            {"idx": 0, "label": "id=1", "val": "Arquitetura Limpa", "active": False},
                            {"idx": 1, "label": "id=2", "val": "Padroes de Projeto", "state": "modified"},
                            {"idx": 2, "label": "achado", "val": "null", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"achado": "Livro(2, Padroes de Projeto)"},
                        "note": "buscarPorId(2) recupera o objeto em O(1) sem que o chamador saiba se veio de HashMap ou SQL.",
                        "cells": [
                            {"idx": 0, "label": "id=1", "val": "Arquitetura Limpa", "active": False},
                            {"idx": 1, "label": "id=2", "val": "Padroes de Projeto", "active": True},
                            {"idx": 2, "label": "achado", "val": "Livro(2)", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-6-14",
        "num": "6.14",
        "title": "Empacotamento (.jar), Javadoc e Multi-Pacotes",
        "pdfRef": "Caelum Cap. 12-13 (pp. 161-179); Javanotes Cap. 4 (4.5.4, p. 179) & Cap. 6 (6.7.4, p. 334)",
        "summary": "Pacotes organizam o namespace em árvore de diretórios, Javadoc gera documentação HTML a partir de comentários /** ... */, e arquivos .jar distribuem bytecode executável com MANIFEST.MF.",
        "conceptHtml": (
            "<p>Projetos reais não ficam em um único arquivo: eles são divididos em <strong>pacotes</strong> hierárquicos (ex.: <code>br.edu.ifam.biblioteca.model</code>, <code>...dao</code>, <code>...service</code>) espelhados diretamente nas pastas do disco. "
            "Para compilar projetos multi-pacote via CLI usamos <code>javac -d out src/br/edu/ifam/.../*.java</code> (o <code>-d</code> cria a árvore de pastas dos <code>.class</code>).</p>"
            "<p>Para documentar APIs públicas, Java fornece o <strong>Javadoc</strong>: comentários especiais <code>/** ... */</code> com tags como <code>@author</code>, <code>@param</code>, <code>@return</code> e <code>@throws</code> geram sites HTML completos via comando <code>javadoc -d docs ...</code>.</p>"
            "<p>Para distribuir o sistema ou bibliotecas (como drivers JDBC), empacotamos os <code>.class</code> em um arquivo <strong>JAR (Java Archive, formato ZIP)</strong>. Um JAR executável inclui <code>META-INF/MANIFEST.MF</code> com <code>Main-Class: ...</code> e roda com <code>java -jar app.jar</code>.</p>"
            "<p><strong>Ponte com ATP & ED:</strong> Se em <strong>C</strong> compilávamos múltiplos <code>.c/.h</code> em um binário nativo específico de Windows/Linux, o <code>.jar</code> empacota <em>bytecode</em> multiplataforma pronto para rodar em qualquer JVM.</p>"
        ),
        "language": "java",
        "code": """package br.edu.ifam.biblioteca.model;

/**
 * Representa um exemplar catalogado na biblioteca academica.
 * @author Equipe ADS-IFAM
 */
public class Exemplar {
    private final String codigo;
    private boolean emprestado;

    public Exemplar(String codigo) {
        this.codigo = codigo;
    }

    /**
     * Registra o emprestimo do exemplar se estiver disponivel.
     * @return true se o emprestimo foi efetuado; false se ja emprestado.
     */
    public boolean emprestar() {
        if (emprestado) return false;
        emprestado = true;
        return true;
    }

    public String getCodigo() { return codigo; }
}
// Build CLI:
// javac -d out src/br/edu/ifam/biblioteca/model/Exemplar.java
// jar cfe biblioteca.jar br.edu.ifam.biblioteca.Main -C out .
// java -jar biblioteca.jar""",
        "logicSteps": [
            "A declaração package br.edu.ifam.biblioteca.model; exige que o arquivo esteja exatamente na pasta br/edu/ifam/biblioteca/model/.",
            "Comentários /** ... */ antes de classes e métodos públicos alimentam o gerador javadoc com @param e @return.",
            "O comando jar cfe define a classe de entrada (Main-Class) no MANIFEST.MF, permitindo execução direta com java -jar."
        ],
        "pitfall": (
            "Executar <code>java MinhaClasse</code> dentro da subpasta do pacote em vez de rodar a partir da raiz do classpath usando o nome totalmente qualificado (<code>java -cp out br.edu.ifam.biblioteca.Main</code>), causando <code>NoClassDefFoundError</code>."
        ),
        "memoryDiagram": {
            "caption": "Estrutura de distribuição .jar: árvore de pacotes espelhada + META-INF/MANIFEST.MF apontando Main-Class.",
            "cells": [
                {"idx": 0, "addr": "src/", "val": "br/edu/ifam/.../*.java", "tag": "Código-fonte"},
                {"idx": 1, "addr": "out/", "val": "br/edu/ifam/.../*.class", "tag": "javac -d out"},
                {"idx": 2, "addr": "app.jar", "val": "MANIFEST.MF + .class", "tag": "java -jar app.jar"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-14",
                "tabLabel": "Pipeline Build & JAR",
                "badge": "1D • Empacotamento",
                "title": "Do código em pacotes até a execução via java -jar",
                "desc": "Acompanhe as etapas javac, javadoc e jar até a carga pela JVM.",
                "kind": "1d",
                "codeLines": [
                    "javac -d out src/br/edu/ifam/biblioteca/*.java",
                    "javadoc -d docs -sourcepath src -subpackages br.edu.ifam",
                    "jar cfe biblioteca.jar br.edu.ifam.biblioteca.Main -C out .",
                    "java -jar biblioteca.jar"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"etapa": "Compilação", "destino": "out/"},
                        "note": "javac gera os arquivos .class na árvore de diretórios correspondente aos pacotes.",
                        "cells": [
                            {"idx": 0, "label": "src/*.java", "val": "código fonte", "active": True},
                            {"idx": 1, "label": "out/*.class", "val": "bytecode gerado", "state": "modified"},
                            {"idx": 2, "label": "biblioteca.jar", "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"etapa": "Documentação", "destino": "docs/index.html"},
                        "note": "javadoc extrai comentários /** ... */ com @param/@return para páginas HTML navegáveis.",
                        "cells": [
                            {"idx": 0, "label": "src/*.java", "val": "/** @param */", "active": True},
                            {"idx": 1, "label": "docs/", "val": "HTML API", "state": "modified"},
                            {"idx": 2, "label": "biblioteca.jar", "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"etapa": "Empacotamento", "Main-Class": "br.edu.ifam.biblioteca.Main"},
                        "note": "jar cfe cria o arquivo compactado com META-INF/MANIFEST.MF indicando o ponto de entrada.",
                        "cells": [
                            {"idx": 0, "label": "out/*.class", "val": "compactado", "active": False},
                            {"idx": 1, "label": "MANIFEST.MF", "val": "Main-Class", "state": "modified"},
                            {"idx": 2, "label": "biblioteca.jar", "val": "pronto", "state": "modified"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"etapa": "Execução JVM"},
                        "note": "JVM lê Main-Class do manifesto e invoca public static void main(String[] args).",
                        "cells": [
                            {"idx": 0, "label": "ClassLoader", "val": "carrega .jar", "active": True},
                            {"idx": 1, "label": "Main.main()", "val": "executando", "state": "modified"},
                            {"idx": 2, "label": "biblioteca.jar", "val": "em execução", "active": True}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "poo-6-15",
        "num": "6.15",
        "title": "Projeto Integrador OO: Sistema de Biblioteca (Domínio + Coleções + DAO)",
        "pdfRef": "Caelum Cap. 15-16 (pp. 198-235); Deitel Cap. 10, 15, 16 e 24",
        "summary": "Síntese de POO II integrando Entidades com invariantes, Exceções de domínio, Strategy para multas, Coleções (HashMap/ArrayList) e padrão Repository/DAO desacoplado por DIP.",
        "conceptHtml": (
            "<p>Um projeto OO bem estruturado une todos os pilares vistos ao longo de POO I e POO II em uma arquitetura coesa, extensível e testável. No caso clássico do <strong>Sistema de Biblioteca</strong>:</p>"
            "<ul>"
            "<li><strong>Domínio (SRP + Encapsulamento):</strong> <code>Livro</code> protege seu estoque/status (<code>disponivel</code>) e valida regras no próprio objeto; falhas de negócio disparam exceção própria (<code>RegraNegocioException</code>).</li>"
            "<li><strong>Polimorfismo & Strategy (OCP):</strong> <code>PoliticaMulta</code> calcula multa de atraso de forma intercambiável (<code>MultaPadrao</code> vs <code>MultaPosGraduacao</code>).</li>"
            "<li><strong>Persistência (DIP + Repository + ED):</strong> <code>BibliotecaService</code> depende apenas da interface <code>LivroRepo</code>, podendo usar <code>Map&lt;String, Livro&gt;</code> em memória, arquivo NIO ou DAO JDBC em produção.</li>"
            "</ul>"
            "<p><strong>Ponte Geral (ATP &rarr; ED &rarr; MPIBD &rarr; POO):</strong> Do <code>struct</code> + arquivo binário de ATP, passando pelas tabelas hash e listas de ED e pelo modelo relacional de MPIBD, você agora domina o ciclo completo de software orientado a objetos em Java.</p>"
        ),
        "language": "java",
        "code": """import java.util.*;

class RegraBibliotecaException extends RuntimeException {
    public RegraBibliotecaException(String msg) { super(msg); }
}

interface PoliticaMulta {
    double calcular(int diasAtraso);
}

class MultaPadrao implements PoliticaMulta {
    public double calcular(int diasAtraso) { return diasAtraso <= 0 ? 0.0 : diasAtraso * 2.0; }
}

class LivroDom {
    private final String isbn;
    private final String titulo;
    private boolean emprestado = false;

    public LivroDom(String isbn, String titulo) {
        this.isbn = isbn;
        this.titulo = titulo;
    }

    public void emprestar() {
        if (emprestado) throw new RegraBibliotecaException("Livro ja emprestado: " + isbn);
        emprestado = true;
    }

    public void devolver() { emprestado = false; }
    public String getIsbn() { return isbn; }
    public String getTitulo() { return titulo; }
    public boolean isEmprestado() { return emprestado; }
}

interface LivroRepo {
    void salvar(LivroDom l);
    LivroDom buscar(String isbn);
}

class LivroMapRepo implements LivroRepo {
    private final Map<String, LivroDom> dados = new HashMap<>();
    public void salvar(LivroDom l) { dados.put(l.getIsbn(), l); }
    public LivroDom buscar(String isbn) { return dados.get(isbn); }
}

class BibliotecaService {
    private final LivroRepo repo;
    private PoliticaMulta multa;

    public BibliotecaService(LivroRepo repo, PoliticaMulta multa) {
        this.repo = repo;
        this.multa = multa;
    }

    public void emprestarLivro(String isbn) {
        LivroDom l = repo.buscar(isbn);
        if (l == null) throw new RegraBibliotecaException("ISBN inexistente: " + isbn);
        l.emprestar();
    }

    public double devolverLivro(String isbn, int diasAtraso) {
        LivroDom l = repo.buscar(isbn);
        if (l == null) throw new RegraBibliotecaException("ISBN inexistente: " + isbn);
        l.devolver();
        return multa.calcular(diasAtraso);
    }
}

public class Main {
    public static void main(String[] args) {
        LivroRepo repo = new LivroMapRepo();
        repo.salvar(new LivroDom("978-01", "Java Efetivo"));
        BibliotecaService srv = new BibliotecaService(repo, new MultaPadrao());
        srv.emprestarLivro("978-01");
        System.out.println("Multa dev: " + srv.devolverLivro("978-01", 3));
    }
}""",
        "logicSteps": [
            "LivroDom encapsula a invariante de disponibilidade e lança RegraBibliotecaException se tentarem emprestar um livro já emprestado.",
            "BibliotecaService recebe LivroRepo (DIP/Repository) e PoliticaMulta (OCP/Strategy) via construtor, zero acoplamento com Swing ou SQL.",
            "Em devolverLivro(\"978-01\", 3), o estado do livro volta a disponível e a estratégia MultaPadrao calcula 3 * 2.0 = 6.0."
        ],
        "pitfall": (
            "Modelar um sistema OO inteiro com classes de domínio anêmicas (apenas getters/setters) e toda a validação de estado espalhada por telas Swing e DAOs, perdendo encapsulamento, reuso e testabilidade."
        ),
        "memoryDiagram": {
            "caption": "Arquitetura Integradora: BibliotecaService conecta Contrato Repository (HashMap/JDBC) + Strategy (Multa) + Domínio (LivroDom).",
            "cells": [
                {"idx": 0, "addr": "Service", "val": "BibliotecaService", "tag": "Orquestrador"},
                {"idx": 1, "addr": "repo (DIP)", "val": "LivroMapRepo{\"978-01\": Livro}", "tag": "Persistência"},
                {"idx": 2, "addr": "multa (Strategy)", "val": "MultaPadrao (2.0/dia)", "tag": "Política intercambiável"},
                {"idx": 3, "addr": "LivroDom", "val": "emprestado: false->true->false", "tag": "Invariante encapsulada"}
            ]
        },
        "tracers": [
            {
                "id": "tr-poo-6-15",
                "tabLabel": "Fluxo Integrador",
                "badge": "1D • Projeto OO",
                "title": "Ciclo completo Empréstimo -> Tentativa Duplicada -> Devolução com Multa",
                "desc": "Acompanhe estado do repositório, invariante do domínio e cálculo via Strategy.",
                "kind": "1d",
                "codeLines": [
                    "repo.salvar(new LivroDom(\"978-01\", \"Java Efetivo\"));",
                    "srv.emprestarLivro(\"978-01\");",
                    "// Se chamar emprestarLivro(\"978-01\") de novo -> RegraBibliotecaException!",
                    "double m = srv.devolverLivro(\"978-01\", 3);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"repo[\"978-01\"]": "Java Efetivo", "emprestado": "false"},
                        "note": "Livro cadastrado no repositório com status inicial disponível (false).",
                        "cells": [
                            {"idx": 0, "label": "Repo", "val": "1 livro", "state": "modified"},
                            {"idx": 1, "label": "emprestado", "val": "false", "active": False},
                            {"idx": 2, "label": "multa", "val": "0.0", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"emprestado": "true"},
                        "note": "Service busca no Repo e aciona l.emprestar(), mudando estado para true.",
                        "cells": [
                            {"idx": 0, "label": "Repo", "val": "busca O(1)", "active": True},
                            {"idx": 1, "label": "emprestado", "val": "true", "state": "modified"},
                            {"idx": 2, "label": "multa", "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"invariante": "protegida"},
                        "note": "Qualquer segundo empréstimo antes da devolução é barrado pela invariante dentro de LivroDom.",
                        "cells": [
                            {"idx": 0, "label": "Repo", "val": "1 livro", "active": False},
                            {"idx": 1, "label": "emprestado", "val": "true (bloqueado)", "state": "eof"},
                            {"idx": 2, "label": "multa", "val": "-", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"emprestado": "false", "m": "6.0"},
                        "note": "devolverLivro() libera o exemplar e delega o cálculo de 3 dias à Strategy MultaPadrao (6.0).",
                        "cells": [
                            {"idx": 0, "label": "Repo", "val": "atualizado", "active": False},
                            {"idx": 1, "label": "emprestado", "val": "false", "state": "modified"},
                            {"idx": 2, "label": "multa", "val": "6.0", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
]

MCQS_POO6 = [
    {
        "id": "poo-prj-q1",
        "category": "poo-projeto",
        "subtopic": "6.1 SRP e Camadas",
        "level": "Básico",
        "title": "Violação do Princípio da Responsabilidade Única",
        "stem": "Uma classe `Fatura` em Java possui os atributos `valor` e `cliente`, calcula o imposto municipal, imprime um recibo formatado com `System.out.printf` e ainda executa um `INSERT INTO fatura` via JDBC. Segundo o SRP (Single Responsibility Principle), qual é o principal problema desse projeto?",
        "options": [
            "A classe mistura múltiplos motivos para mudar (regra fiscal, apresentação e persistência), reduzindo a coesão e dificultando manutenção e testes.",
            "Classes de domínio em Java não podem possuir métodos públicos com retorno double.",
            "O uso de JDBC é proibido em classes que possuem construtores parametrizados.",
            "A classe viola o encapsulamento exclusivamente por usar System.out.printf.",
            "O compilador javac rejeita classes que acessam mais de um pacote."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: SRP preconiza um único motivo para mudar; misturar domínio, UI e JDBC gera acoplamento e baixa coesão.",
        "steps": [
            "Mudanças no layout do recibo, na alíquota de imposto ou no banco de dados obrigam a alterar a mesma classe Fatura.",
            "Separar em Fatura (domínio), FaturaPrinter/View (apresentação) e FaturaDAO (persistência) garante alta coesão."
        ],
        "optionExplanations": [
            "Correta: cada responsabilidade (domínio, saída e banco) evolui por razões diferentes e deve ficar em sua respectiva camada.",
            "Incorreta: métodos públicos retornando double são perfeitamente válidos em classes de domínio.",
            "Incorreta: não existe restrição sintática desse tipo.",
            "Incorreta: o problema é arquitetural (responsabilidades misturadas), não sintático.",
            "Incorreta: Java permite importar quantos pacotes forem necessários."
        ]
    },
    {
        "id": "poo-prj-q2",
        "category": "poo-projeto",
        "subtopic": "6.1 SRP e Camadas",
        "level": "Intermediário",
        "title": "Fluxo de dependências entre camadas",
        "stem": "Em uma arquitetura em camadas bem estruturada (UI -> Service -> Repository -> Model), qual prática preserva corretamente o desacoplamento e a testabilidade das regras de negócio?",
        "options": [
            "Fazer a classe de Model importar javax.swing.JOptionPane para exibir mensagens de erro de validação.",
            "Concentrar a leitura de Scanner dentro dos métodos do Repository.",
            "Manter as classes de Model e Service livres de chamadas de UI (Scanner/Swing) e de detalhes diretos de banco, lançando exceções de domínio quando uma regra falhar.",
            "Permitir que o Controller execute comandos SQL diretamente, pulando Model e Repository.",
            "Declarar todos os métodos das camadas como static para evitar instanciar objetos."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: Model e Service comunicam falhas via exceções e valores de retorno, sem depender da UI.",
        "steps": [
            "Se o Model exibir JOptionPane ou ler Scanner, ele não poderá ser reutilizado em uma API Web ou teste automatizado.",
            "Lançar exceções de domínio deixa a camada de UI decidir como apresentar o erro ao usuário."
        ],
        "optionExplanations": [
            "Incorreta: acopla o domínio ao Swing.",
            "Incorreta: Repository cuida apenas de persistência, nunca de leitura de entrada do usuário.",
            "Correta: isola regras de negócio de interface e infraestrutura.",
            "Incorreta: pular camadas espalha SQL na camada de controle e viola SRP.",
            "Incorreta: métodos static dificultam polimorfismo, injeção de dependência e testes."
        ]
    },
    {
        "id": "poo-prj-q3",
        "category": "poo-projeto",
        "subtopic": "6.2 OCP e LSP",
        "level": "Intermediário",
        "title": "Aplicando o Princípio Aberto/Fechado (OCP)",
        "stem": "Um módulo de cobrança calcula tarifas usando `if (tipo.equals(\"PIX\")) ... else if (tipo.equals(\"BOLETO\")) ...`. Para atender ao OCP (Open/Closed Principle) antes de adicionar `CARTAO` e `CRIPTOMOEDA`, a refatoração ideal é:",
        "options": [
            "Substituir o if/else por um switch/case dentro do mesmo método da classe Cobranca.",
            "Extrair uma interface `MeioPagamento` (com método `processar`) e injetar implementações separadas (`Pix`, `Boleto`, `Cartao`), mantendo `Cobranca` fechada para modificação.",
            "Copiar a classe Cobranca criando CobrancaV2 e CobrancaV3 para cada novo meio de pagamento.",
            "Transformar todos os atributos de Cobranca em public para que outras classes alterem o cálculo externamente.",
            "Usar herança múltipla de classes concretas em Java (class Cobranca extends Pix, Boleto)."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: programar para uma interface permite estender o sistema com novas classes sem modificar Cobranca.",
        "steps": [
            "Switch/case ainda exige abrir e editar Cobranca a cada novo meio de pagamento.",
            "Com uma interface MeioPagamento, adicionar Cartao requer apenas criar uma nova classe que a implemente."
        ],
        "optionExplanations": [
            "Incorreta: switch continua violando o OCP por exigir alteração na classe existente a cada novo caso.",
            "Correta: aberto para extensão (novas classes) e fechado para modificação (Cobranca intacta).",
            "Incorreta: duplicação de código gera manutenção insustentável.",
            "Incorreta: quebra encapsulamento e não resolve o problema de extensibilidade.",
            "Incorreta: Java não suporta herança múltipla de classes."
        ]
    },
    {
        "id": "poo-prj-q4",
        "category": "poo-projeto",
        "subtopic": "6.2 OCP e LSP",
        "level": "Avançado",
        "title": "Identificando violação de Liskov (LSP)",
        "stem": "Considere o código abaixo. Por que a subclasse `ContaSemSaque` viola o Princípio da Substituição de Liskov (LSP)?",
        "code": """class Conta {
    protected double saldo = 100.0;
    public void sacar(double valor) { saldo -= valor; }
}
class ContaSemSaque extends Conta {
    @Override
    public void sacar(double valor) {
        throw new UnsupportedOperationException("Nao permite saque");
    }
}""",
        "options": [
            "Porque o atributo saldo foi declarado como protected em vez de private.",
            "Porque ContaSemSaque não possui um construtor explícito chamando super().",
            "Porque clientes que esperam uma Conta válida quebram inesperadamente com UnsupportedOperationException ao chamar sacar(), enfraquecendo o contrato do supertipo.",
            "Porque em Java não é permitido sobrescrever métodos void.",
            "Porque UnsupportedOperationException é uma exceção checked que exige throws na assinatura."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: subtipos devem poder substituir o supertipo sem quebrar as expectativas/pós-condições do contrato.",
        "steps": [
            "Qualquer função processar(Conta c) assume que c.sacar(10) funciona segundo o contrato de Conta.",
            "Ao receber ContaSemSaque, o programa lança exceção não esperada pelo contrato base, violando o LSP."
        ],
        "optionExplanations": [
            "Incorreta: visibilidade protected não define violação de LSP.",
            "Incorreta: o compilador gera o construtor padrão chamando super() automaticamente.",
            "Correta: quebrar um comportamento prometido pelo supertipo com UnsupportedOperationException é o exemplo clássico de violação de LSP.",
            "Incorreta: métodos void podem ser sobrescritos normalmente.",
            "Incorreta: UnsupportedOperationException estende RuntimeException (unchecked)."
        ]
    },
    {
        "id": "poo-prj-q5",
        "category": "poo-projeto",
        "subtopic": "6.3 ISP e DIP",
        "level": "Intermediário",
        "title": "Benefício da Segregação de Interfaces (ISP)",
        "stem": "Uma interface `DispositivoMultifuncional` define `imprimir()`, `escanear()` e `enviarFax()`. Uma impressora simples de mesa precisa implementar apenas `imprimir()`, sendo forçada a deixar os outros dois métodos vazios ou lançando exceção. Qual princípio SOLID resolve esse problema e como?",
        "options": [
            "SRP, movendo imprimir() para a classe Main.",
            "Singleton, garantindo apenas uma impressora na memória.",
            "LSP, usando herança de Thread.",
            "ISP (Interface Segregation Principle), quebrando a interface gorda em interfaces menores e específicas como Imprimivel, Escaneavel e Faxeavel.",
            "Serialização, marcando escanear() como transient."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: ISP evita que classes dependam de métodos que não utilizam, dividindo contratos amplos em interfaces coesas.",
        "steps": [
            "Interfaces menores permitem que a impressora simples implemente apenas Imprimivel.",
            "Equipamentos multifuncionais podem implementar múltiplas interfaces (implements Imprimivel, Escaneavel)."
        ],
        "optionExplanations": [
            "Incorreta: Main não deve concentrar lógica de impressão.",
            "Incorreta: Singleton trata de unicidade de instância.",
            "Incorreta: não envolve herança de Thread.",
            "Correta: segregar contratos elimina métodos-fantasma e acoplamento desnecessário.",
            "Incorreta: transient aplica-se apenas a atributos durante serialização."
        ]
    },
    {
        "id": "poo-prj-q6",
        "category": "poo-projeto",
        "subtopic": "6.3 ISP e DIP",
        "level": "Intermediário",
        "title": "Inversão de Dependência (DIP) via construtor",
        "stem": "Qual trecho demonstra corretamente o Princípio da Inversão de Dependência (DIP) entre uma classe de serviço de alto nível (`MatriculaService`) e a persistência?",
        "options": [
            "class MatriculaService { private MySqlAlunoDao dao = new MySqlAlunoDao(); }",
            "class MatriculaService { void matricular(String nome) { DriverManager.getConnection(\"...\"); } }",
            "interface AlunoRepository { void salvar(Aluno a); } e class MatriculaService { private final AlunoRepository repo; public MatriculaService(AlunoRepository repo) { this.repo = repo; } }",
            "class MatriculaService extends MySqlAlunoDao { }",
            "class MySqlAlunoDao { public static MatriculaService service; }"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: alto nível (MatriculaService) depende da abstração (AlunoRepository), recebida via injeção no construtor.",
        "steps": [
            "Em A e B, MatriculaService depende diretamente de detalhes concretos (MySqlAlunoDao / DriverManager).",
            "Em C, a dependência é invertida para a interface AlunoRepository, permitindo trocar MySQL por memória ou PostgreSQL."
        ],
        "optionExplanations": [
            "Incorreta: acopla fortemente ao MySqlAlunoDao via new interno.",
            "Incorreta: mistura regra de negócio com DriverManager JDBC.",
            "Correta: alto nível e baixo nível dependem da abstração AlunoRepository.",
            "Incorreta: herdar de DAO viola composição, SRP e DIP.",
            "Incorreta: referência estática acopla o DAO ao serviço."
        ]
    },
    {
        "id": "poo-prj-q7",
        "category": "poo-projeto",
        "subtopic": "6.4 Singleton e Factory Method",
        "level": "Básico",
        "title": "Estrutura mínima do padrão Singleton",
        "stem": "Ao implementar o padrão **Singleton** clássico em Java para garantir que exista no máximo uma instância de `LoggerSistema` na JVM, qual requisito é **indispensável**?",
        "options": [
            "Declarar a classe como abstract para impedir instanciação.",
            "Declarar o construtor como private e expor um método public static getInstance().",
            "Implementar a interface Serializable com serialVersionUID = 0L.",
            "Criar um método finalize() que zere todos os atributos.",
            "Declarar todos os atributos da instância como final e públicos."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: construtor private bloqueia new externo e getInstance() estático controla a única instância.",
        "steps": [
            "Se o construtor for público, qualquer classe pode instanciar múltiplos objetos com new.",
            "O método static getInstance() é chamado na própria classe e retorna a instância única guardada em atributo private static."
        ],
        "optionExplanations": [
            "Incorreta: classes abstratas não podem ser instanciadas nem mesmo pelo getInstance() (a menos que haja subclasse).",
            "Correta: private constructor + static getInstance() é a base do Singleton.",
            "Incorreta: Serializable não garante unicidade (aliás, desserialização pode até criar segunda instância se não tratada).",
            "Incorreta: finalize() é obsoleto e não controla criação de instâncias.",
            "Incorreta: atributos públicos finais não impedem múltiplas instâncias."
        ]
    },
    {
        "id": "poo-prj-q8",
        "category": "poo-projeto",
        "subtopic": "6.4 Singleton e Factory Method",
        "level": "Intermediário",
        "title": "Objetivo do padrão Factory Method",
        "stem": "Por que sistemas bem projetados utilizam uma Fábrica (Factory) retornando uma interface (ex.: `Relatorio r = RelatorioFactory.criar(\"PDF\");`) em vez de o cliente chamar `new RelatorioPdf()` diretamente em vários pontos do código?",
        "options": [
            "Porque o operador new em Java não aceita argumentos no construtor.",
            "Porque métodos static executam em O(0) sem alocar memória na Heap.",
            "Porque a Factory consome menos bytes na Stack ao substituir variáveis locais.",
            "Porque centraliza e encapsula a lógica de criação, desacoplando o código cliente das classes concretas.",
            "Porque classes concretas em Java só podem ser instanciadas dentro do pacote java.lang."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: Factory isola o new e permite mudar ou adicionar implementações concretas sem impactar os clientes.",
        "steps": [
            "O cliente conhece apenas o contrato Relatorio e o parâmetro de escolha.",
            "Se amanhã surgir RelatorioPdfV2, basta alterar a Factory sem editar todos os chamadores."
        ],
        "optionExplanations": [
            "Incorreta: new aceita quantos argumentos forem definidos no construtor.",
            "Incorreta: a Factory ainda aloca o objeto na Heap usando new internamente.",
            "Incorreta: a referência na Stack tem o mesmo tamanho.",
            "Correta: encapsular a criação reduz acoplamento a classes concretas.",
            "Incorreta: qualquer pacote público pode ser instanciado respeitando modificadores de acesso."
        ]
    },
    {
        "id": "poo-prj-q9",
        "category": "poo-projeto",
        "subtopic": "6.5 Padrão Strategy",
        "level": "Intermediário",
        "title": "Composição dinâmica no padrão Strategy",
        "stem": "Analise o código Java abaixo usando o padrão **Strategy**. Qual será a saída exata impressa no console?",
        "code": """interface Imposto { double calc(double v); }
class Iss implements Imposto { public double calc(double v) { return v * 0.05; } }
class Icms implements Imposto { public double calc(double v) { return v * 0.18; } }
class Orcamento {
    private Imposto imp;
    Orcamento(Imposto imp) { this.imp = imp; }
    void setImposto(Imposto imp) { this.imp = imp; }
    double valorImposto(double v) { return imp.calc(v); }
}
public class Main {
    public static void main(String[] args) {
        Orcamento o = new Orcamento(new Iss());
        double a = o.valorImposto(200.0);
        o.setImposto(new Icms());
        double b = o.valorImposto(200.0);
        System.out.println((int) a + "-" + (int) b);
    }
}""",
        "options": [
            "10-36",
            "36-10",
            "10-10",
            "36-36",
            "Erro de compilação porque Orcamento não estende Imposto."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: 200 * 0.05 = 10 na primeira chamada; após setImposto(new Icms()), 200 * 0.18 = 36.",
        "steps": [
            "Na 1ª chamada, o campo imp aponta para Iss -> 200.0 * 0.05 = 10.0.",
            "setImposto troca a estratégia em runtime para Icms -> 200.0 * 0.18 = 36.0.",
            "Saída: 10-36."
        ],
        "optionExplanations": [
            "Correta: demonstra a troca dinâmica de algoritmo por composição.",
            "Incorreta: inverteu a ordem das estratégias.",
            "Incorreta: ignorou o efeito de setImposto(new Icms()).",
            "Incorreta: a estratégia inicial era Iss (5%).",
            "Incorreta: Strategy usa composição (tem-um), não herança."
        ]
    },
    {
        "id": "poo-prj-q10",
        "category": "poo-projeto",
        "subtopic": "6.5 Padrão Strategy",
        "level": "Básico",
        "title": "Strategy vs Herança para variar algoritmos",
        "stem": "Por que o padrão **Strategy** prefere **composição** (manter um atributo do tipo da interface de estratégia) em vez de **herança** para variar o comportamento de uma classe?",
        "options": [
            "Porque interfaces em Java não permitem mais de uma classe implementadora.",
            "Porque composição permite trocar a estratégia em tempo de execução e evita explosão combinatória de subclasses.",
            "Porque herança em Java consome o dobro de memória RAM para tipos primitivos.",
            "Porque métodos de interfaces são sempre executados em paralelo.",
            "Porque classes que usam herança não podem possuir método main."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: composição evita explosão de subclasses e permite trocar políticas em runtime via setter/injeção.",
        "steps": [
            "Com herança, 3 tipos de frete x 4 tipos de desconto exigiriam 12 subclasses combinadas.",
            "Com Strategy, basta compor 1 interface de frete e 1 de desconto, trocando qualquer uma em runtime."
        ],
        "optionExplanations": [
            "Incorreta: várias classes podem implementar a mesma interface.",
            "Correta: flexibilidade em tempo de execução e redução de acoplamento hierárquico.",
            "Incorreta: falso.",
            "Incorreta: interfaces não implicam paralelismo.",
            "Incorreta: falso."
        ]
    },
    {
        "id": "poo-prj-q11",
        "category": "poo-projeto",
        "subtopic": "6.6 Observer e Eventos",
        "level": "Intermediário",
        "title": "Papéis no padrão Observer",
        "stem": "No padrão **Observer**, quando um objeto monitorado sofre alteração de estado e precisa avisar automaticamente múltiplos módulos interessados (ex.: log, gráfico, alerta) sem conhecê-los diretamente, a solução OO padrão consiste em:",
        "options": [
            "Criar um laço while(true) em cada interessado consultando o objeto a cada milissegundo (polling contínuo).",
            "Declarar variáveis globais static public boolean mudou.",
            "O Subject manter uma coleção (List) de referências à interface Observer e percorrê-la notificando cada inscrito quando o estado mudar.",
            "Usar reflexão (Class.forName) para descobrir todas as classes do projeto e instanciá-las.",
            "Fazer o Subject herdar de todas as classes observadoras ao mesmo tempo."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: Subject mantém List<Observer> e invoca o método de callback em todos os registrados.",
        "steps": [
            "Polling contínuo desperdiça CPU e acopla os observadores.",
            "Com List<Observer>, novos ouvintes podem ser registrados/removidos dinamicamente sem alterar o Subject."
        ],
        "optionExplanations": [
            "Incorreta: busy-waiting/polling consome CPU desnecessariamente.",
            "Incorreta: estado global quebra encapsulamento e não notifica eventos.",
            "Correta: modelo push/event-driven padrão do Observer.",
            "Incorreta: reflexão indiscriminada é lenta e frágil.",
            "Incorreta: Java não tem herança múltipla de classes e inverteria a dependência."
        ]
    },
    {
        "id": "poo-prj-q12",
        "category": "poo-projeto",
        "subtopic": "6.6 Observer e Eventos",
        "level": "Básico",
        "title": "Observer na prática em APIs Java",
        "stem": "No tratamento de eventos em Java Swing (ex.: `botao.addActionListener(...)`), qual objeto desempenha o papel de **Subject (Observável)** e qual interface representa o **Observer**?",
        "options": [
            "Subject: JButton | Observer: ActionListener",
            "Subject: ActionEvent | Observer: JFrame",
            "Subject: FlowLayout | Observer: SwingUtilities",
            "Subject: String | Observer: JLabel",
            "Subject: ActionListener | Observer: JButton"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: JButton mantém a lista de ouvintes registrados via addActionListener e notifica cada ActionListener no clique.",
        "steps": [
            "addActionListener(listener) registra o observador no componente emissor (JButton).",
            "Ao clicar, o JButton dispara actionPerformed(ActionEvent) em todos os ActionListeners inscritos."
        ],
        "optionExplanations": [
            "Correta: o botão é a fonte de eventos (Subject) e ActionListener é o contrato do ouvinte (Observer).",
            "Incorreta: ActionEvent é apenas o objeto de dados do evento.",
            "Incorreta: FlowLayout posiciona componentes; SwingUtilities agenda na EDT.",
            "Incorreta: papéis inexistentes para eventos.",
            "Incorreta: os papéis estão invertidos."
        ]
    },
    {
        "id": "poo-prj-q13",
        "category": "poo-projeto",
        "subtopic": "6.7 Arquitetura MVC",
        "level": "Intermediário",
        "title": "Separação de responsabilidades no MVC",
        "stem": "Em uma aplicação desktop seguindo rigorosamente o padrão **MVC (Model-View-Controller)**, onde devem residir as regras de cálculo de juros de um empréstimo e a validação de saldo suficiente?",
        "options": [
            "Dentro do ActionListener anônimo do JButton na tela Swing.",
            "Dentro da classe View, logo após ler o JTextField.",
            "Na camada Model (entidades/serviços de domínio), permitindo reuso caso a interface mude de Swing para Web ou CLI.",
            "Exclusivamente no método main() que abre o JFrame.",
            "Em comentários Javadoc dentro do arquivo MANIFEST.MF."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: regras de negócio pertencem ao Model; View apenas exibe/captura dados e Controller medeia o fluxo.",
        "steps": [
            "Colocar cálculo de juros dentro da View ou ActionListener impede reutilizar a regra fora da tela.",
            "O Controller recebe o evento da View, aciona o Model e repassa o resultado de volta para a View."
        ],
        "optionExplanations": [
            "Incorreta: mistura apresentação com regra de negócio.",
            "Incorreta: View não deve conter regras de domínio.",
            "Correta: isola estado e regras no Model.",
            "Incorreta: main apenas inicializa a aplicação.",
            "Incorreta: MANIFEST.MF é metadado de empacotamento JAR."
        ]
    },
    {
        "id": "poo-prj-q14",
        "category": "poo-projeto",
        "subtopic": "6.7 Arquitetura MVC",
        "level": "Básico",
        "title": "Papel do Controller no MVC",
        "stem": "Qual alternativa descreve com precisão a responsabilidade do **Controller** na arquitetura MVC?",
        "options": [
            "Armazenar tabelas SQL no disco rígido em formato binário.",
            "Desenhar pixels diretamente na placa de vídeo sem usar JPanel.",
            "Substituir o coletor de lixo (Garbage Collector) da JVM.",
            "Intermediar a comunicação: receber ações do usuário vindas da View, acionar operações no Model e atualizar a View com os novos dados.",
            "Garantir que toda classe do projeto tenha exatamente um atributo static."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: o Controller traduz eventos da View em comandos para o Model e atualiza a apresentação.",
        "steps": [
            "View captura o clique -> Controller lê os campos, chama Model -> View exibe o resultado."
        ],
        "optionExplanations": [
            "Incorreta: persistência é responsabilidade de DAO/Banco, não Controller.",
            "Incorreta: renderização pertence à View/toolkit gráfico.",
            "Incorreta: sem relação com GC.",
            "Correta: mediação de entrada/fluxo entre View e Model.",
            "Incorreta: falso."
        ]
    },
    {
        "id": "poo-prj-q15",
        "category": "poo-projeto",
        "subtopic": "6.8 Swing GUI",
        "level": "Intermediário",
        "title": "Event Dispatch Thread (EDT) no Swing",
        "stem": "Por que os manuais de Java Swing (Deitel Cap. 12 e Javanotes Cap. 6) recomendam iniciar a janela com `SwingUtilities.invokeLater(() -> new MinhaJanela().setVisible(true));` e evitar chamadas lentas de rede/banco dentro de um `ActionListener`?",
        "options": [
            "Porque Swing não é thread-safe: toda criação e atualização de componentes deve ocorrer na Event Dispatch Thread (EDT), e tarefas longas na EDT travam o redesenho e os cliques da janela.",
            "Porque invokeLater compila automaticamente o arquivo .java em .jar.",
            "Porque JFrame só aceita LayoutManager se for criado em uma thread separada por botão.",
            "Porque ActionListener bloqueia o Garbage Collector enquanto a janela estiver visível.",
            "Porque sem invokeLater o compilador javac emite erro de sintaxe obrigatório."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: componentes Swing operam na EDT (single-thread model); bloquear a EDT congela toda a interface.",
        "steps": [
            "invokeLater agenda a criação da GUI na fila de eventos da EDT.",
            "Consultas JDBC demoradas devem rodar em worker threads (ex.: SwingWorker) e atualizar a View via EDT."
        ],
        "optionExplanations": [
            "Correta: evita condições de corrida na criação da GUI e explica o congelamento por bloqueio da EDT.",
            "Incorreta: invokeLater é método de execução, não de build.",
            "Incorreta: não se cria uma thread por botão.",
            "Incorreta: não bloqueia o GC.",
            "Incorreta: compila normalmente sem invokeLater, embora seja má prática."
        ]
    },
    {
        "id": "poo-prj-q16",
        "category": "poo-projeto",
        "subtopic": "6.8 Swing GUI",
        "level": "Básico",
        "title": "Contêineres e encerramento de janela Swing",
        "stem": "Ao construir uma janela desktop com `JFrame`, qual instrução garante que a JVM finalize o processo ao clicar no botão de fechar ('X') da janela, e qual componente serve como painel intermediário para organizar widgets com um `LayoutManager`?",
        "options": [
            "setVisible(false) e DriverManager",
            "pack() e ResultSet",
            "disposeAll() e PrintWriter",
            "addActionListener(null) e BufferedReader",
            "setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE) e JPanel"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: EXIT_ON_CLOSE encerra a aplicação ao fechar o JFrame e JPanel organiza componentes com LayoutManager.",
        "steps": [
            "Sem EXIT_ON_CLOSE, o padrão HIDE_ON_CLOSE apenas esconde a janela deixando a EDT viva.",
            "JPanel agrupa JButton, JTextField e JLabel sob um LayoutManager (FlowLayout, BorderLayout, GridLayout)."
        ],
        "optionExplanations": [
            "Incorreta: DriverManager é da API JDBC.",
            "Incorreta: ResultSet é da API JDBC.",
            "Incorreta: PrintWriter é de I/O.",
            "Incorreta: BufferedReader é de I/O.",
            "Correta: EXIT_ON_CLOSE encerra a JVM e JPanel é o contêiner leve padrão."
        ]
    },
    {
        "id": "poo-prj-q17",
        "category": "poo-projeto",
        "subtopic": "6.9 java.io e Arquivos Texto",
        "level": "Intermediário",
        "title": "Decorator e EOF em BufferedReader",
        "stem": "Ao ler um arquivo texto linha a linha utilizando `BufferedReader`, como o laço `while` detecta que atingiu o fim do arquivo (EOF) e por que usamos `try-with-resources`?",
        "options": [
            "readLine() retorna a string \"EOF\" e try-with-resources apenas converte bytes em UTF-16.",
            "readLine() retorna -1 (int) e try-with-resources substitui o bloco catch.",
            "readLine() lança IOException ao chegar no fim e try-with-resources ignora exceções.",
            "readLine() retorna null ao atingir o fim do arquivo, e try-with-resources invoca close() automaticamente ao sair do bloco (via AutoCloseable).",
            "readLine() retorna string vazia \"\" no EOF e exige chamada explícita a System.gc()."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: BufferedReader.readLine() devolve null no EOF e try-with-resources garante close() mesmo com exceções.",
        "steps": [
            "Em uma linha em branco no meio do arquivo, readLine() devolve \"\" (string vazia), NÃO null.",
            "Somente no EOF readLine() retorna null; try-with-resources fecha o fluxo com segurança."
        ],
        "optionExplanations": [
            "Incorreta: EOF é sinalizado por null, não pela palavra \"EOF\".",
            "Incorreta: quem retorna -1 é InputStream.read() / Reader.read(), não readLine().",
            "Incorreta: EOF normal não lança exceção.",
            "Correta: condição idiomática é while ((linha = br.readLine()) != null).",
            "Incorreta: linha em branco retorna \"\", distinto de EOF."
        ]
    },
    {
        "id": "poo-prj-q18",
        "category": "poo-projeto",
        "subtopic": "6.9 java.io e Arquivos Texto",
        "level": "Básico",
        "title": "Codificação explícita em fluxos de texto",
        "stem": "Para evitar que acentos gravados em Windows apareçam corrompidos ao serem lidos em Linux, qual combinação de `java.io` garante codificação `UTF-8` explícita na leitura de um arquivo texto?",
        "options": [
            "new FileReader(caminho) sem parâmetros extras.",
            "new DataInputStream(new FileInputStream(caminho))",
            "new PrintWriter(caminho) apenas para leitura.",
            "new ObjectInputStream(new FileInputStream(caminho))",
            "new BufferedReader(new InputStreamReader(new FileInputStream(caminho), StandardCharsets.UTF_8))"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: InputStreamReader aceita StandardCharsets.UTF_8 na ponte de bytes para caracteres, decorado por BufferedReader.",
        "steps": [
            "FileInputStream lê bytes crus do arquivo.",
            "InputStreamReader(..., StandardCharsets.UTF_8) decodifica em UTF-8 e BufferedReader oferece buffer + readLine()."
        ],
        "optionExplanations": [
            "Incorreta: FileReader(String) sem charset depende do charset padrão da JVM em versões mais antigas.",
            "Incorreta: DataInputStream é para primitivos binários.",
            "Incorreta: PrintWriter é fluxo de saída (escrita), não leitura.",
            "Incorreta: ObjectInputStream desserializa objetos binários.",
            "Correta: cadeia Decorator padrão com charset explícito UTF-8."
        ]
    },
    {
        "id": "poo-prj-q19",
        "category": "poo-projeto",
        "subtopic": "6.10 Java NIO e Serialização",
        "level": "Intermediário",
        "title": "Modificador transient na Serialização",
        "stem": "Uma classe `SessaoUsuario` implementa `Serializable` e possui `private String login;` e `private transient String tokenTemporario = \"abc\";`. Após gravar a instância com `ObjectOutputStream` e reconstruí-la com `ObjectInputStream`, quais valores terão `login` e `tokenTemporario` no objeto restaurado?",
        "options": [
            "login = null e tokenTemporario = \"abc\"",
            "login mantém o valor original e tokenTemporario = null (valor padrão de referência, pois transient não é serializado)",
            "Ambos mantêm seus valores originais porque String é imutável",
            "Lança NotSerializableException por haver um campo transient",
            "tokenTemporario passa a valer \"transient\""
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: campos transient são ignorados na serialização e retornam com valor default (null/0/false) na leitura.",
        "steps": [
            "ObjectOutputStream omite atributos marcados como transient.",
            "ObjectInputStream aloca o objeto sem executar seu construtor; logo tokenTemporario assume o valor padrão null."
        ],
        "optionExplanations": [
            "Incorreta: inverteu os campos.",
            "Correta: exatamente o comportamento de transient na serialização Java.",
            "Incorreta: imutabilidade de String não impede que transient seja ignorado.",
            "Incorreta: transient justamente evita erro quando um campo não deve/não pode ser serializado.",
            "Incorreta: falso."
        ]
    },
    {
        "id": "poo-prj-q20",
        "category": "poo-projeto",
        "subtopic": "6.10 Java NIO e Serialização",
        "level": "Avançado",
        "title": "Java NIO (Path e Files) em arquivos grandes",
        "stem": "Sobre a API `java.nio.file` (`Path` e `Files`), qual afirmação está **CORRETA**?",
        "options": [
            "Files.readAllLines(path) é a melhor escolha para ler arquivos de log de 8 GB sem estourar memória.",
            "Path.of(\"dados\", \"alunos.csv\") concatena strings com barra invertida fixa, funcionando apenas no Windows.",
            "Files.writeString usa ISO-8859-1 como codificação padrão.",
            "A interface Path substitui completamente o JDBC para consultas SQL relacionais.",
            "Files.lines(path) retorna um Stream<String> preguiçoso (lazy) ideal para processar arquivos grandes linha a linha sem carregar tudo na RAM, devendo ser fechado com try-with-resources."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: Files.lines(path) processa sob demanda e mantém o arquivo aberto até o try-with-resources fechar o Stream.",
        "steps": [
            "readAllLines carrega toda a List<String> na Heap de uma vez (risco de OutOfMemoryError em arquivos gigantes).",
            "Files.lines(path) usa UTF-8 por padrão e lê sob demanda, devendo ficar dentro de try (Stream<String> s = Files.lines(p))."
        ],
        "optionExplanations": [
            "Incorreta: readAllLines carrega todas as linhas em memória de uma vez.",
            "Incorreta: Path.of adapta o separador ao sistema operacional (/ no Linux/Mac, \\ no Windows).",
            "Incorreta: os métodos de texto em Files usam UTF-8 por padrão.",
            "Incorreta: NIO manipula sistema de arquivos, não substitui SGBD/JDBC.",
            "Correta: streaming lazy com fechamento determinístico via AutoCloseable."
        ]
    },
    {
        "id": "poo-prj-q21",
        "category": "poo-projeto",
        "subtopic": "6.11 JDBC e Ponte SQL",
        "level": "Básico",
        "title": "Arquitetura Driver-Interface no JDBC",
        "stem": "Qual componente do JDBC permite que o código Java de uma aplicação compile e converse com diferentes bancos (PostgreSQL, SQLite, MySQL) usando as mesmas interfaces de `java.sql`?",
        "options": [
            "O Driver JDBC específico do SGBD (distribuído em .jar), localizado pelo DriverManager a partir da URL jdbc:<sgbd>:...",
            "A classe PrintWriter do pacote java.io.",
            "O gerenciador de layout BorderLayout do Swing.",
            "O comando javadoc -d docs.",
            "A anotação @Override no método main."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: DriverManager roteia a URL JDBC para o Driver concreto do banco presente no classpath.",
        "steps": [
            "A aplicação depende apenas das abstrações de java.sql (Connection, PreparedStatement, ResultSet).",
            "O .jar do driver implementa essas interfaces falando o protocolo específico do SGBD."
        ],
        "optionExplanations": [
            "Correta: Driver JDBC + DriverManager concretizam o DIP no acesso a bancos relacionais.",
            "Incorreta: PrintWriter grava em fluxos/arquivos.",
            "Incorreta: BorderLayout é de Swing.",
            "Incorreta: javadoc gera documentação.",
            "Incorreta: @Override indica sobrescrita de método."
        ]
    },
    {
        "id": "poo-prj-q22",
        "category": "poo-projeto",
        "subtopic": "6.11 JDBC e Ponte SQL",
        "level": "Intermediário",
        "title": "Mapeamento Objeto-Relacional manual (POO <-> MPIBD)",
        "stem": "Ao integrar uma aplicação OO em Java com um banco de dados relacional projetado em MPIBD, qual correspondência descreve corretamente a ponte entre os dois paradigmas?",
        "options": [
            "Cada banco de dados equivale a uma variável int primitiva e cada coluna a um pacote.",
            "Cada linha da tabela equivale a uma interface e cada chave primária a um LayoutManager.",
            "Métodos Java são gravados automaticamente como gatilhos (triggers) dentro do ResultSet.",
            "Em JDBC não é possível usar chaves estrangeiras nem comandos JOIN de SQL.",
            "Uma tabela corresponde a uma classe de entidade, cada tupla (linha) retornada no ResultSet origina um objeto na Heap e cada coluna mapeia para um atributo."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: Tabela <-> Classe, Linha/Tupla <-> Objeto (instância), Coluna <-> Atributo.",
        "steps": [
            "No DAO, percorremos cada linha do ResultSet (while (rs.next())) instanciando um novo objeto Java com os valores das colunas."
        ],
        "optionExplanations": [
            "Incorreta: relação absurda.",
            "Incorreta: linha vira objeto/instância, não interface.",
            "Incorreta: métodos não viram triggers.",
            "Incorreta: JDBC executa SQL completo, incluindo JOINs e FKs.",
            "Correta: base do mapeamento objeto-relacional em JDBC."
        ]
    },
    {
        "id": "poo-prj-q23",
        "category": "poo-projeto",
        "subtopic": "6.12 PreparedStatement e ResultSet",
        "level": "Avançado",
        "title": "Ordem dos parâmetros e SQL Injection no JDBC",
        "stem": "Considere o trecho JDBC: `PreparedStatement ps = conn.prepareStatement(\"SELECT nome FROM aluno WHERE curso = ? AND periodo = ?\");`. Qual afirmação está **CORRETA**?",
        "options": [
            "Os índices dos parâmetros começam em 0: ps.setString(0, \"ADS\") e ps.setInt(1, 2).",
            "Os índices dos placeholders '?' começam em 1 (ps.setString(1, \"ADS\"); ps.setInt(2, 2);), protegendo contra SQL Injection.",
            "Deve-se chamar ps.executeUpdate() para executar esse SELECT e obter o ResultSet.",
            "Após ps.executeQuery(), pode-se ler rs.getString(\"nome\") imediatamente sem chamar rs.next().",
            "PreparedStatement só funciona se os valores forem concatenados com '+' na string SQL."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: parâmetros em PreparedStatement são 1-based, usam executeQuery() para SELECT e exigem rs.next() antes da leitura.",
        "steps": [
            "1º '?' -> índice 1; 2º '?' -> índice 2.",
            "SELECT retorna ResultSet via executeQuery(); o cursor começa antes da 1ª linha, exigindo rs.next()."
        ],
        "optionExplanations": [
            "Incorreta: passar índice 0 lança SQLException (parâmetros JDBC são 1-based).",
            "Correta: indexação 1-based e parametrização segura contra SQL Injection.",
            "Incorreta: executeUpdate() é para INSERT/UPDATE/DELETE e retorna int.",
            "Incorreta: sem rs.next(), o cursor está antes da primeira linha e lança SQLException.",
            "Incorreta: concatenar com '+' reintroduz SQL Injection."
        ]
    },
    {
        "id": "poo-prj-q24",
        "category": "poo-projeto",
        "subtopic": "6.12 PreparedStatement e ResultSet",
        "level": "Intermediário",
        "title": "Transações atômicas em JDBC",
        "stem": "Em uma transferência bancária via JDBC que executa dois `UPDATE`s (debitar conta A e creditar conta B), como garantir atomicidade (tudo ou nada) caso ocorra uma falha após o primeiro `UPDATE`?",
        "options": [
            "Deixar autoCommit = true e fechar o ResultSet após o primeiro UPDATE.",
            "Chamar DriverManager.getConnection duas vezes para abrir conexões paralelas.",
            "Substituir PreparedStatement por Statement simples.",
            "Definir conn.setAutoCommit(false), executar os dois UPDATEs, chamar conn.commit() ao final do try e conn.rollback() dentro do catch (SQLException).",
            "Usar System.exit(0) no bloco finally."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: desabilitar autoCommit e usar commit()/rollback() garante atomicidade transacional na mesma Connection.",
        "steps": [
            "Por padrão, cada comando JDBC faz auto-commit imediato.",
            "Com setAutoCommit(false), ambos os UPDATEs só se tornam definitivos no commit(); se o 2º falhar, rollback() desfaz o 1º."
        ],
        "optionExplanations": [
            "Incorreta: com autoCommit=true, o débito já teria sido confirmado isoladamente.",
            "Incorreta: conexões diferentes possuem transações separadas.",
            "Incorreta: não cria transação atômica e piora segurança.",
            "Correta: padrão ACID clássico em JDBC.",
            "Incorreta: encerrar o processo abruptamente não é tratamento transacional."
        ]
    },
    {
        "id": "poo-prj-q25",
        "category": "poo-projeto",
        "subtopic": "6.13 Padrão DAO / Repository",
        "level": "Intermediário",
        "title": "Contrato do padrão DAO / Repository",
        "stem": "Qual assinatura de método viola o propósito do padrão **DAO / Repository** ao vazar detalhes de infraestrutura SQL para a camada de negócio?",
        "options": [
            "void salvar(Produto p);",
            "Optional<Produto> buscarPorCodigo(String codigo);",
            "List<Produto> listarPorCategoria(String categoria);",
            "void removerPorId(int id);",
            "ResultSet buscarTodosComoResultSet();"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: retornar ResultSet expõe JDBC para fora do DAO e impede fechar Statement/ResultSet/Connection com segurança.",
        "steps": [
            "O DAO deve converter as tuplas do ResultSet em objetos de domínio (Produto, List<Produto>) e fechar os recursos JDBC no próprio DAO."
        ],
        "optionExplanations": [
            "Incorreta: assinatura limpa usando objeto de domínio.",
            "Incorreta: assinatura limpa usando Optional<Produto>.",
            "Incorreta: retorna coleção de domínio List<Produto>.",
            "Incorreta: contrato simples por identificador.",
            "Correta: vaza java.sql.ResultSet para quem chama o DAO."
        ]
    },
    {
        "id": "poo-prj-q26",
        "category": "poo-projeto",
        "subtopic": "6.13 Padrão DAO / Repository",
        "level": "Básico",
        "title": "Testabilidade com Repository em memória",
        "stem": "Por que definir uma interface `ClienteRepository` com duas implementações (`ClienteJdbcDao` e `ClienteMemoriaRepository` baseada em `HashMap`) acelera o desenvolvimento e os testes do sistema?",
        "options": [
            "Porque o HashMap converte automaticamente código Java em tabelas PostgreSQL.",
            "Porque os testes da camada de serviço podem rodar em milissegundos usando ClienteMemoriaRepository, sem depender de servidor de banco instalado.",
            "Porque interfaces Java impedem o uso de try/catch.",
            "Porque JDBC não aceita consultas em tabelas com mais de 10 linhas.",
            "Porque HashMap ocupa exatamente 0 bytes na Heap."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: injetar o repositório em memória permite testar regras de negócio isoladas, rápidas e determinísticas.",
        "steps": [
            "Pelo DIP, o Service depende apenas de ClienteRepository.",
            "Em testes unitários injetamos ClienteMemoriaRepository; em produção injetamos ClienteJdbcDao."
        ],
        "optionExplanations": [
            "Incorreta: HashMap vive apenas na RAM.",
            "Correta: desacoplamento viabiliza testes unitários rápidos sem SGBD externo.",
            "Incorreta: falso.",
            "Incorreta: falso.",
            "Incorreta: falso."
        ]
    },
    {
        "id": "poo-prj-q27",
        "category": "poo-projeto",
        "subtopic": "6.14 Empacotamento (.jar), Javadoc e Pacotes",
        "level": "Intermediário",
        "title": "Execução de JAR executável e MANIFEST.MF",
        "stem": "Você compilou um projeto organizado no pacote `br.edu.ifam.app` com classe principal `Main` e gerou `sistema.jar`. Ao executar `java -jar sistema.jar`, ocorre o erro `no main manifest attribute, in sistema.jar`. O que faltou incluir no empacotamento?",
        "options": [
            "O modificador transient na classe Main.",
            "A interface Serializable na classe Main.",
            "A entrada Main-Class: br.edu.ifam.app.Main no arquivo META-INF/MANIFEST.MF (ou opção e / cfe no comando jar).",
            "Um comentário Javadoc /** @author */ antes do método main.",
            "A importação import java.nio.file.*; dentro do arquivo .jar."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: java -jar exige o cabeçalho Main-Class no MANIFEST.MF indicando o nome totalmente qualificado da classe de entrada.",
        "steps": [
            "Sem Main-Class no manifesto, a JVM não sabe qual classe dentro do ZIP contém o método main().",
            "Usar `jar cfe sistema.jar br.edu.ifam.app.Main -C out .` grava o MANIFEST.MF automaticamente."
        ],
        "optionExplanations": [
            "Incorreta: transient é de serialização.",
            "Incorreta: Main não precisa ser Serializable.",
            "Correta: Main-Class no MANIFEST.MF define o ponto de entrada de java -jar.",
            "Incorreta: Javadoc é documentação, não afeta execução do JAR.",
            "Incorreta: imports são resolvidos em tempo de compilação."
        ]
    },
    {
        "id": "poo-prj-q28",
        "category": "poo-projeto",
        "subtopic": "6.14 Empacotamento (.jar), Javadoc e Pacotes",
        "level": "Básico",
        "title": "Tags e sintaxe do Javadoc",
        "stem": "Qual formato de comentário e quais tags padrão são reconhecidos pela ferramenta `javadoc` para documentar parâmetros e valor de retorno de um método público em Java?",
        "options": [
            "// @input e @output",
            "/* #param e #return */",
            "<!-- @arg e @ret -->",
            "### @doc e @result",
            "/** ... */ com @param e @return"
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: comentários Javadoc iniciam com /** e usam tags @param, @return e @throws.",
        "steps": [
            "Comentários // e /* ... */ comuns são ignorados pelo gerador javadoc.",
            "Somente blocos /** ... */ posicionados imediatamente antes de classes, campos ou métodos geram documentação HTML."
        ],
        "optionExplanations": [
            "Incorreta: comentário de linha simples é ignorado pelo javadoc.",
            "Incorreta: falta o segundo asterisco /** e as tags válidas são @param/@return.",
            "Incorreta: sintaxe HTML, não comentário Java.",
            "Incorreta: sintaxe inexistente em Java.",
            "Correta: formato oficial /** ... */ com @param e @return."
        ]
    },
    {
        "id": "poo-prj-q29",
        "category": "poo-projeto",
        "subtopic": "6.15 Projeto Integrador OO",
        "level": "Avançado",
        "title": "Integração SOLID + Coleções + Repository na Biblioteca",
        "stem": "No projeto integrador de Biblioteca, `EmprestimoService` recebe `LivroRepository` e `PoliticaMulta` pelo construtor. Durante a devolução de um livro com 4 dias de atraso usando `MultaDiaria(2.50)`, o serviço valida se o livro existe, marca como devolvido e retorna a multa. Quais padrões e princípios atuam juntos nessa estrutura?",
        "options": [
            "Apenas herança múltipla e variáveis globais.",
            "Singleton obrigatório em Livro e SQL concatenado dentro de Swing.",
            "God Class e acoplamento forte com MySQL.",
            "DIP (injeção das interfaces LivroRepository e PoliticaMulta), Strategy (cálculo de multa intercambiável), Repository (abstração de persistência) e SRP (separação entre serviço e domínio).",
            "Serialização binária substituindo o método equals()."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: a arquitetura combina SRP, DIP, Strategy e Repository para manter domínio desacoplado e extensível.",
        "steps": [
            "LivroRepository abstrai onde os livros estão guardados (HashMap, arquivo ou JDBC).",
            "PoliticaMulta permite variar a fórmula de multa (Strategy/OCP) sem alterar EmprestimoService."
        ],
        "optionExplanations": [
            "Incorreta: Java não tem herança múltipla de classes e evita estado global.",
            "Incorreta: exatamente os antipadrões que queremos evitar.",
            "Incorreta: o design proposto evita God Class e acoplamento direto.",
            "Correta: sintetiza os pilares de projeto OO moderno do módulo.",
            "Incorreta: sem relação."
        ]
    },
    {
        "id": "poo-prj-q30",
        "category": "poo-projeto",
        "subtopic": "6.15 Projeto Integrador OO",
        "level": "Intermediário",
        "title": "Protegendo invariantes no domínio vs modelo anêmico",
        "stem": "Em um projeto OO da Biblioteca, por que `livro.emprestar()` deve verificar `if (this.emprestado) throw new RegraBibliotecaException(...)` dentro da própria classe `Livro` em vez de deixar apenas `livro.setEmprestado(true)` público?",
        "options": [
            "Para evitar um modelo anêmico, garantindo que a invariante 'um livro já emprestado não pode ser emprestado novamente' seja protegida pelo próprio objeto independentemente de quem o chame.",
            "Porque getters e setters booleanos não compilam em interfaces Java.",
            "Porque lançar RuntimeException fecha automaticamente a conexão JDBC.",
            "Porque métodos void sem parâmetros ocupam menos espaço no arquivo .jar.",
            "Porque o JDBC só aceita objetos que tenham no máximo um método."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: encapsular comportamento e invariantes na entidade evita estados inválidos em qualquer camada chamadora.",
        "steps": [
            "Com setEmprestado(true) irrestrito, qualquer tela ou script pode reemprestar um livro já ocupado.",
            "Com emprestar() encapsulando a regra, a invariante é garantida em um único lugar (coesão e domínio rico)."
        ],
        "optionExplanations": [
            "Correta: domínio rico garante invariantes dentro da própria entidade.",
            "Incorreta: getters/setters booleanos compilam normalmente.",
            "Incorreta: o fechamento de JDBC vem do try-with-resources.",
            "Incorreta: irrelevante.",
            "Incorreta: falso."
        ]
    }
]

CERTO_ERRADO_POO6 = [
    {
        "id": "poo-prj-ce1",
        "category": "poo-projeto",
        "subtopic": "6.1 SRP e Camadas",
        "statement": "De acordo com o Princípio da Responsabilidade Única (SRP), uma classe de entidade de domínio (Model) deve conter apenas os dados e regras de negócio referentes àquele conceito, evitando misturar comandos de console (Scanner/System.out) ou instruções SQL de persistência.",
        "answer": True,
        "steps": [
            "O SRP estabelece que uma classe deve ter um único motivo para mudar.",
            "Separar Domínio, UI e DAO/Repository aumenta a coesão e permite testar regras de negócio sem interface gráfica nem banco real."
        ],
        "keyPoint": "SRP = um único motivo para mudar: separe Model, Service, UI e DAO."
    },
    {
        "id": "poo-prj-ce2",
        "category": "poo-projeto",
        "subtopic": "6.2 OCP e LSP",
        "statement": "Se uma subclasse sobrescreve um método herdado apenas para lançar UnsupportedOperationException porque 'esse subtipo não suporta a operação', ela está aplicando corretamente o Princípio da Substituição de Liskov (LSP).",
        "answer": False,
        "steps": [
            "O LSP exige que qualquer subtipo possa substituir seu supertipo sem quebrar as garantias esperadas pelo código cliente.",
            "Lançar UnsupportedOperationException em um método prometido pelo supertipo surpreende e quebra os clientes polimórficos, violando o LSP."
        ],
        "keyPoint": "Viola o LSP qualquer subtipo que recuse operações garantidas pelo contrato do supertipo."
    },
    {
        "id": "poo-prj-ce3",
        "category": "poo-projeto",
        "subtopic": "6.3 ISP e DIP",
        "statement": "Pelo Princípio da Inversão de Dependência (DIP), uma classe de serviço de alto nível deve instanciar diretamente suas dependências de banco de dados usando 'new' dentro dos próprios métodos, evitando receber interfaces no construtor.",
        "answer": False,
        "steps": [
            "O DIP determina o oposto: módulos de alto nível e detalhes de baixo nível devem ambos depender de abstrações (interfaces).",
            "Instanciar classes concretas com 'new' dentro do serviço cria acoplamento rígido; o correto é injetar a interface pelo construtor."
        ],
        "keyPoint": "DIP exige depender de interfaces/abstrações injetadas (ex.: via construtor), nunca de 'new DetalheConcreto()' acoplado."
    },
    {
        "id": "poo-prj-ce4",
        "category": "poo-projeto",
        "subtopic": "6.4 Singleton e Factory",
        "statement": "No padrão Singleton clássico, tornar o construtor privado impede que classes externas instanciem novos objetos diretamente com 'new', centralizando o acesso à instância única em um método estático como getInstance().",
        "answer": True,
        "steps": [
            "Com construtor private, somente a própria classe pode invocar new.",
            "O método public static getInstance() cria ou reutiliza a mesma referência estática armazenada na classe."
        ],
        "keyPoint": "Singleton combina construtor private + atributo static + método static getInstance()."
    },
    {
        "id": "poo-prj-ce5",
        "category": "poo-projeto",
        "subtopic": "6.5 Strategy",
        "statement": "O padrão Strategy utiliza composição para delegar um algoritmo a uma interface, permitindo trocar o comportamento de um objeto em tempo de execução sem criar novas subclasses do contexto.",
        "answer": True,
        "steps": [
            "O contexto mantém um atributo do tipo da interface de estratégia (ex.: PoliticaFrete).",
            "Um setter ou injeção permite trocar a implementação concreta dinamicamente, respeitando também o OCP."
        ],
        "keyPoint": "Strategy troca algoritmos em runtime via composição + polimorfismo de interface."
    },
    {
        "id": "poo-prj-ce6",
        "category": "poo-projeto",
        "subtopic": "6.7 / 6.8 MVC e Swing",
        "statement": "Na arquitetura MVC aplicada ao Java Swing, toda lógica pesada de consulta SQL ao banco de dados deve ser executada diretamente dentro do ActionListener na Event Dispatch Thread (EDT) para garantir que a interface gráfica fique mais rápida.",
        "answer": False,
        "steps": [
            "A EDT é a única thread responsável por desenhar e responder eventos da interface Swing.",
            "Executar I/O lento ou JDBC na EDT trava toda a janela; além disso, SQL dentro do ActionListener da View viola MVC e SRP."
        ],
        "keyPoint": "View/ActionListener não deve conter SQL nem bloquear a EDT com operações demoradas."
    },
    {
        "id": "poo-prj-ce7",
        "category": "poo-projeto",
        "subtopic": "6.9 java.io",
        "statement": "O bloco try-with-resources em Java fecha automaticamente fluxos como BufferedReader e PrintWriter ao sair do bloco try (mesmo em caso de exceção), desde que esses recursos implementem a interface AutoCloseable.",
        "answer": True,
        "steps": [
            "Reader, Writer, InputStream, OutputStream, Connection, PreparedStatement e ResultSet implementam AutoCloseable.",
            "Isso elimina vazamento de descritores de arquivo e substitui blocos finally verbosos."
        ],
        "keyPoint": "try-with-resources garante close() determinístico para qualquer AutoCloseable."
    },
    {
        "id": "poo-prj-ce8",
        "category": "poo-projeto",
        "subtopic": "6.10 NIO e Serialização",
        "statement": "Ao serializar um objeto Java com ObjectOutputStream, atributos marcados com a palavra-chave transient têm seus valores gravados normalmente no arquivo binário, garantindo criptografia automática.",
        "answer": False,
        "steps": [
            "O modificador transient indica justamente o contrário: o atributo NÃO deve ser serializado.",
            "Na desserialização com ObjectInputStream, campos transient voltam com valor padrão (null, 0 ou false) e não recebem criptografia automática."
        ],
        "keyPoint": "transient exclui o atributo da serialização binária (volta null/0/false ao ler)."
    },
    {
        "id": "poo-prj-ce9",
        "category": "poo-projeto",
        "subtopic": "6.12 PreparedStatement e ResultSet",
        "statement": "No JDBC, o uso de PreparedStatement com marcadores '?' (ex.: setString(1, nome)) previne ataques de SQL Injection e inicia a numeração dos parâmetros no índice 1.",
        "answer": True,
        "steps": [
            "O driver trata os valores vinculados por setString/setInt como dados literais parametrizados, nunca como sintaxe SQL.",
            "Diferente de arrays Java (0-based), os índices de parâmetros e colunas por posição em JDBC começam em 1."
        ],
        "keyPoint": "PreparedStatement usa índices 1-based e neutraliza SQL Injection."
    },
    {
        "id": "poo-prj-ce10",
        "category": "poo-projeto",
        "subtopic": "6.12 / 6.13 JDBC ResultSet",
        "statement": "Logo após chamar PreparedStatement.executeQuery(), o cursor do ResultSet já aponta diretamente para a primeira linha da tabela retornada, dispensando a chamada inicial de rs.next().",
        "answer": False,
        "steps": [
            "O cursor do ResultSet inicia posicionado ANTES da primeira linha.",
            "Chamar rs.getString(...) ou rs.getInt(...) antes de chamar rs.next() lança SQLException (cursor inválido)."
        ],
        "keyPoint": "Sempre chame rs.next() antes de ler qualquer coluna do ResultSet."
    }
]

CLASSICAL_POO6 = [
    {
        "id": "poo-prj-cl1",
        "module": "poo-projeto",
        "source": "Arquitetura OO & SOLID (Caelum Cap. 10 / Deitel Cap. 10)",
        "title": "Motor de Checkout Extensível (OCP + DIP + Strategy + Observer)",
        "problem": (
            "Projete um módulo de checkout em Java onde o cálculo de frete possa variar dinamicamente (Strategy), "
            "novos meios de pagamento possam ser adicionados sem editar o núcleo do pedido (OCP), "
            "a persistência seja abstraída por interface (DIP/Repository) e múltiplos ouvintes sejam notificados ao confirmar a compra (Observer)."
        ),
        "idea": (
            "Definimos interfaces pequenas e coesas (ISP): EstrategiaFrete, PedidoRepository e CompraObserver. "
            "CheckoutService recebe o repositório via construtor (DIP), aceita qualquer EstrategiaFrete no fechamento (OCP/Strategy) "
            "e percorre a lista de CompraObserver registrados após salvar o pedido."
        ),
        "code": """import java.util.*;

interface EstrategiaFrete {
    double calcular(double valorPedido);
}

class FreteNormal implements EstrategiaFrete {
    public double calcular(double valorPedido) { return 20.0; }
}

class FreteGratisAcima200 implements EstrategiaFrete {
    public double calcular(double valorPedido) {
        return valorPedido >= 200.0 ? 0.0 : 20.0;
    }
}

class Pedido {
    private final int id;
    private final double total;
    public Pedido(int id, double total) { this.id = id; this.total = total; }
    public int getId() { return id; }
    public double getTotal() { return total; }
}

interface PedidoRepository {
    void salvar(Pedido p);
    Pedido buscar(int id);
}

class PedidoMemoriaRepo implements PedidoRepository {
    private final Map<Integer, Pedido> mapa = new HashMap<>();
    public void salvar(Pedido p) { mapa.put(p.getId(), p); }
    public Pedido buscar(int id) { return mapa.get(id); }
}

interface CompraObserver {
    void aoFinalizar(Pedido p);
}

class CheckoutService {
    private final PedidoRepository repo;
    private final List<CompraObserver> observers = new ArrayList<>();

    public CheckoutService(PedidoRepository repo) { this.repo = repo; }
    public void adicionarObserver(CompraObserver obs) { observers.add(obs); }

    public Pedido finalizar(int id, double subtotal, EstrategiaFrete frete) {
        double total = subtotal + frete.calcular(subtotal);
        Pedido p = new Pedido(id, total);
        repo.salvar(p);
        for (CompraObserver obs : observers) {
            obs.aoFinalizar(p);
        }
        return p;
    }
}

public class Main {
    public static void main(String[] args) {
        CheckoutService svc = new CheckoutService(new PedidoMemoriaRepo());
        svc.adicionarObserver(p -> System.out.println("Log pedido #" + p.getId() + " = " + p.getTotal()));
        svc.finalizar(101, 250.0, new FreteGratisAcima200());
    }
}""",
        "trace": (
            "1) CheckoutService recebe PedidoMemoriaRepo via construtor (DIP — zero dependência de SQL ou arquivo).\n"
            "2) Registra um CompraObserver lambda para logar pedidos finalizados.\n"
            "3) Em finalizar(101, 250.0, FreteGratisAcima200): frete.calcular(250.0) retorna 0.0 -> total = 250.0.\n"
            "4) Pedido(101, 250.0) é salvo no HashMap e todos os observers recebem aoFinalizar(p), imprimindo: Log pedido #101 = 250.0."
        )
    },
    {
        "id": "poo-prj-cl2",
        "module": "poo-projeto",
        "source": "Persistência Java: Arquivos Texto/NIO & JDBC DAO (Deitel Cap. 15 & 24)",
        "title": "DAO Relacional Seguro (JDBC + PreparedStatement + Transação) com Exportação NIO",
        "problem": (
            "Implemente uma classe `AlunoJdbcDao` capaz de inserir um aluno usando `PreparedStatement` (sem SQL Injection), "
            "listar registros via `ResultSet` com `try-with-resources`, executar uma transferência de matrícula em transação atômica "
            "e exportar o relatório em arquivo texto UTF-8 usando Java NIO (`Path` / `Files`)."
        ),
        "idea": (
            "A classe ConnectionFactory fornece a conexão; AlunoJdbcDao isola todo SQL com placeholders '?' (1-based) e fecha ResultSet, "
            "PreparedStatement e Connection automaticamente via try-with-resources. Para exportação, convertendo os objetos em linhas CSV "
            "e gravando com Files.write(Path.of(...), linhas, StandardCharsets.UTF_8), evitamos vazamento de recursos."
        ),
        "code": """import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.sql.*;
import java.util.*;

class AlunoDto {
    final int id;
    final String nome;
    AlunoDto(int id, String nome) { this.id = id; this.nome = nome; }
    public String toCsv() { return id + ";" + nome; }
}

class AlunoJdbcDao {
    private final String url;
    public AlunoJdbcDao(String url) { this.url = url; }

    public void inserir(String nome) throws SQLException {
        String sql = "INSERT INTO aluno (nome) VALUES (?)";
        try (Connection conn = DriverManager.getConnection(url);
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setString(1, nome);
            ps.executeUpdate();
        }
    }

    public List<AlunoDto> listarTodos() throws SQLException {
        List<AlunoDto> lista = new ArrayList<>();
        String sql = "SELECT id, nome FROM aluno ORDER BY id";
        try (Connection conn = DriverManager.getConnection(url);
             PreparedStatement ps = conn.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {
            while (rs.next()) {
                lista.add(new AlunoDto(rs.getInt("id"), rs.getString("nome")));
            }
        }
        return lista;
    }

    public void exportarCsv(Path destino) throws SQLException, IOException {
        List<String> linhas = new ArrayList<>();
        linhas.add("id;nome");
        for (AlunoDto a : listarTodos()) {
            linhas.add(a.toCsv());
        }
        Files.write(destino, linhas, StandardCharsets.UTF_8);
    }
}""",
        "trace": (
            "1) inserir(\"Maria\") abre Connection e PreparedStatement no try-with-resources, vincula 'Maria' ao índice 1 (prevenindo SQL Injection) e executa executeUpdate().\n"
            "2) listarTodos() abre ResultSet, avança com while (rs.next()) mapeando cada tupla relacional para um objeto AlunoDto (ponte MPIBD <-> POO) e fecha tudo na ordem inversa (rs -> ps -> conn).\n"
            "3) exportarCsv(Path.of(\"alunos.csv\")) grava todas as linhas em UTF-8 via Files.write sem depender de String concatenada ou fclose manual."
        )
    }
]

SIMULADO_POO6 = {
    "id": "poo-sim-6",
    "title": "Simulado Oficial POO 06 — Projeto OO, Padrões, Arquivos e JDBC",
    "subtitle": "Avaliação cronometrada (2h) estilo POO II: princípios SOLID, padrões de projeto (Singleton, Factory, Strategy, Observer, MVC, DAO), Swing, Java I/O/NIO e persistência JDBC.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "poo-s6-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Princípio da Responsabilidade Única (SRP)",
            "prompt": "<p>Segundo o <strong>SRP</strong>, qual refatoração melhora a coesão de uma classe <code>RelatorioVenda</code> que atualmente calcula totais, lê filtros via <code>Scanner</code> e executa <code>SELECT</code> no PostgreSQL?</p>",
            "code": "",
            "options": [
                "Separar em entidades/serviço de domínio (cálculo), camada de entrada/saída (UI) e camada DAO/Repository (SQL).",
                "Transformar todos os métodos de RelatorioVenda em static dentro da classe Main.",
                "Mover o Scanner para dentro do construtor do ResultSet.",
                "Substituir todos os atributos privados por public para reduzir linhas de código.",
                "Serializar a classe em um arquivo .jar executável antes de rodar o SELECT."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Cada responsabilidade (regra de negócio, UI e persistência) passa a ter um único motivo para mudar.",
                "Incorreta: métodos static em Main concentram ainda mais responsabilidades.",
                "Incorreta: ResultSet é uma interface JDBC, não deve receber Scanner.",
                "Incorreta: quebra encapsulamento e não resolve a mistura de responsabilidades.",
                "Incorreta: empacotamento JAR não altera o acoplamento interno das classes."
            ]
        },
        {
            "id": "poo-s6-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "OCP e LSP em hierarquias e interfaces",
            "prompt": "<p>Qual cenário representa simultaneamente uma violação ao <strong>OCP</strong> (Open/Closed) e um risco direto ao <strong>LSP</strong> (Liskov Substitution)?</p>",
            "code": "",
            "options": [
                "Usar uma interface Pagamento com implementações Pix e Cartao injetadas no construtor.",
                "Manter uma cadeia crescente de if (obj instanceof TipoA) ... else if (obj instanceof TipoB) ... e uma subclasse que lança UnsupportedOperationException em método do supertipo.",
                "Utilizar try-with-resources ao abrir arquivos texto com BufferedReader.",
                "Documentar métodos públicos com Javadoc usando @param e @return.",
                "Injetar um repositório em memória baseado em HashMap durante testes unitários."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: programar para interfaces com injeção é boa prática OCP/DIP.",
                "Correta! Checagens instanceof obrigam a editar o cliente a cada novo tipo (viola OCP) e UnsupportedOperationException quebra o contrato do supertipo (viola LSP).",
                "Incorreta: prática recomendada para java.io.",
                "Incorreta: boa prática de documentação.",
                "Incorreta: boa prática de DIP e testabilidade."
            ]
        },
        {
            "id": "poo-s6-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Segregação de Interfaces (ISP) e Inversão de Dependência (DIP)",
            "prompt": "<p>Um serviço <code>FolhaService</code> precisa apenas gravar o resumo da folha em um repositório. Em vez de depender de uma interface gigante com 15 métodos de RH e instanciar <code>new FolhaPostgresDao()</code> internamente, como aplicar <strong>ISP + DIP</strong>?</p>",
            "code": "",
            "options": [
                "Herdar FolhaService de FolhaPostgresDao usando extends.",
                "Criar variáveis globais static public Connection conn.",
                "Definir uma interface enxuta FolhaWriter com apenas salvarResumo(...) e recebê-la no construtor de FolhaService.",
                "Copiar o código JDBC de FolhaPostgresDao para dentro de FolhaService.",
                "Marcar os atributos SQL como transient."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: herança acopla serviço à implementação concreta de banco.",
                "Incorreta: conexão global estática não é thread-safe nem aplica DIP.",
                "Correta! Interface focada (ISP) + dependência de abstração injetada no construtor (DIP).",
                "Incorreta: mistura camadas e viola SRP e DIP.",
                "Incorreta: transient pertence à serialização."
            ]
        },
        {
            "id": "poo-s6-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Singleton e Factory Method",
            "prompt": "<p>Qual alternativa diferencia corretamente os padrões <strong>Singleton</strong> e <strong>Factory Method</strong>?</p>",
            "code": "",
            "options": [
                "Singleton permite criar infinitas instâncias distintas; Factory sempre retorna null.",
                "Singleton só funciona com JDBC; Factory só funciona com Swing.",
                "Ambos exigem construtor public obrigatório e herança de Thread.",
                "Singleton restringe uma classe a uma única instância global (construtor private + getInstance()); Factory encapsula a criação de objetos devolvendo um supertipo/interface sem expor o new concreto.",
                "Factory Method impede o uso de polimorfismo em Java."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: definições invertidas/falsas.",
                "Incorreta: padrões criacionais são independentes de framework.",
                "Incorreta: Singleton exige construtor private.",
                "Correta! Descreve exatamente o propósito e mecanismo de cada padrão criacional.",
                "Incorreta: Factory Method promove justamente o polimorfismo."
            ]
        },
        {
            "id": "poo-s6-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Padrão Strategy",
            "prompt": "<p>Em um jogo ou sistema de entregas, precisamos alterar a rota ou o cálculo de frete de um mesmo objeto em <strong>tempo de execução</strong> sem recriá-lo. Qual padrão resolve esse requisito por meio de composição?</p>",
            "code": "",
            "options": [
                "Serialização binária com transient.",
                "Empacotamento em arquivo .jar sem MANIFEST.MF.",
                "Acesso direto a DriverManager dentro da View.",
                "Herança múltipla de classes concretas.",
                "Strategy, mantendo uma referência à interface da estratégia e delegando a execução para ela."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: trata de persistência em bytes.",
                "Incorreta: trata de distribuição de bytecode.",
                "Incorreta: antipadrão de acoplamento.",
                "Incorreta: Java não tem herança múltipla de classes e herança é estática em compilação.",
                "Correta! Strategy usa composição para trocar algoritmos dinamicamente."
            ]
        },
        {
            "id": "poo-s6-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Observer, MVC e Swing EDT",
            "prompt": "<p>Em uma tela desktop Swing construída com <strong>MVC</strong>, o usuário clica em um <code>JButton</code> para salvar um livro. Qual afirmação está <strong>CORRETA</strong>?</p>",
            "code": "",
            "options": [
                "O JButton atua como Subject notificando o ActionListener (Observer) na Event Dispatch Thread (EDT), que aciona o Controller sem misturar SQL dentro do código de layout.",
                "O Model deve importar JButton e chamar repaint() diretamente.",
                "O ActionListener roda em uma thread separada por clique, dispensando SwingUtilities.invokeLater.",
                "É obrigatório estender ResultSet para criar um JPanel.",
                "O JFrame encerra a JVM automaticamente mesmo sem setDefaultCloseOperation."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Integra Observer (ActionListener), EDT e separação de camadas MVC.",
                "Incorreta: o Model não deve depender de Swing.",
                "Incorreta: eventos Swing disparam na EDT (single-thread).",
                "Incorreta: ResultSet é JDBC.",
                "Incorreta: o padrão de JFrame é HIDE_ON_CLOSE, não EXIT_ON_CLOSE."
            ]
        },
        {
            "id": "poo-s6-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "java.io vs Java NIO (Path / Files)",
            "prompt": "<p>Qual afirmação compara corretamente <code>java.io</code> (<code>BufferedReader</code>/<code>PrintWriter</code>) e <code>java.nio.file</code> (<code>Path</code>/<code>Files</code>)?</p>",
            "code": "",
            "options": [
                "BufferedReader.readLine() retorna -1 ao atingir o fim do arquivo.",
                "Files.readAllLines(path) retorna um Stream preguiçoso ideal para arquivos de 20 GB.",
                "BufferedReader.readLine() retorna null no EOF; já Path.of(...) e Files.lines(path) oferecem manipulação multiplataforma com UTF-8 padrão e leitura em streaming quando fechados em try-with-resources.",
                "PrintWriter não implementa AutoCloseable e nunca pode ser usado em try-with-resources.",
                "Java NIO impede a escrita de arquivos texto em formato CSV."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: readLine() retorna null no EOF (quem retorna -1 é read()).",
                "Incorreta: readAllLines carrega tudo na RAM; quem retorna Stream lazy é Files.lines(path).",
                "Correta! Descreve exatamente o comportamento de EOF em BufferedReader e da API NIO.2.",
                "Incorreta: PrintWriter implementa Closeable/AutoCloseable.",
                "Incorreta: CSV é texto puro perfeitamente suportado por Files.write."
            ]
        },
        {
            "id": "poo-s6-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "JDBC: PreparedStatement e prevenção de SQL Injection",
            "prompt": "<p>Por que <code>PreparedStatement</code> com marcadores <code>?</code> deve sempre substituir a concatenação de strings com <code>Statement</code> em consultas JDBC?</p>",
            "code": "",
            "options": [
                "Porque Statement não suporta comandos SELECT.",
                "Porque PreparedStatement converte tabelas SQL em arquivos .ser automaticamente.",
                "Porque PreparedStatement ignora erros de sintaxe SQL.",
                "Porque parâmetros vinculados via setString/setInt (índices 1-based) são tratados como dados literais pelo driver/SGBD, neutralizando SQL Injection.",
                "Porque PreparedStatement dispensa o uso de Connection."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: Statement suporta SELECT, mas é vulnerável a SQL Injection.",
                "Incorreta: sem relação com serialização.",
                "Incorreta: SQL inválido ainda gera SQLException.",
                "Correta! Parametrização separa código SQL de dados fornecidos pelo usuário.",
                "Incorreta: PreparedStatement é criado por conn.prepareStatement(sql)."
            ]
        },
        {
            "id": "poo-s6-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Padrão DAO / Repository",
            "prompt": "<p>Em um projeto Java conectado a um banco relacional, qual é a principal vantagem de isolar todas as queries JDBC dentro de classes <code>*Dao</code> que implementam interfaces <code>*Repository</code>?</p>",
            "code": "",
            "options": [
                "Impedir que qualquer classe use coleções como ArrayList ou HashMap.",
                "Eliminar a necessidade de driver JDBC no classpath em produção.",
                "Permitir que o banco execute código Swing no servidor.",
                "Desacoplar regras de negócio dos detalhes de SQL/tabela, facilitando manutenção do esquema e testes com repositórios em memória.",
                "Garantir que todas as transações tenham autoCommit = false automaticamente sem código."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: DAOs normalmente retornam List<Entidade> usando ArrayList.",
                "Incorreta: em produção com SGBD real o driver JDBC continua necessário.",
                "Incorreta: Swing roda no cliente.",
                "Correta! DAO/Repository aplica SRP e DIP na camada de persistência.",
                "Incorreta: o controle transacional continua explícito na Connection."
            ]
        },
        {
            "id": "poo-s6-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Empacotamento JAR, Javadoc e Pacotes",
            "prompt": "<p>Ao distribuir uma aplicação Java organizada em múltiplos pacotes dentro de <code>biblioteca.jar</code>, qual comando gera o JAR executável definindo a classe de entrada no <code>MANIFEST.MF</code>?</p>",
            "code": "",
            "options": [
                "javadoc -jar biblioteca.jar Main.java",
                "jar cfe biblioteca.jar br.edu.ifam.Main -C out .",
                "javac -jar biblioteca.jar out/*.class",
                "java -d docs br.edu.ifam.Main",
                "zip -manifest Main biblioteca.jar"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: javadoc gera documentação HTML, não arquivos .jar.",
                "Correta! As flags c (create), f (file) e e (entry-point/Main-Class) geram o JAR executável a partir de out/.",
                "Incorreta: javac compila .java em .class, não possui -jar.",
                "Incorreta: comando inválido.",
                "Incorreta: zip comum não gera cabeçalho Main-Class do Java."
            ]
        },
        {
            "id": "poo-s6-q11",
            "part": 2,
            "type": "trace",
            "points": 1.0,
            "title": "Teste de mesa: Strategy + Observer em execução",
            "prompt": "<p>Rastreie manualmente o programa Java abaixo, que combina os padrões <strong>Strategy</strong> (<code>TarifaStrategy</code>) e <strong>Observer</strong> (<code>FaturaListener</code>).</p>",
            "code": (
                "import java.util.*;\n\n"
                "interface TarifaStrategy {\n"
                "    int calcular(int valor);\n"
                "}\n"
                "class TarifaPadrao implements TarifaStrategy {\n"
                "    public int calcular(int valor) { return valor + 10; }\n"
                "}\n"
                "class TarifaVip implements TarifaStrategy {\n"
                "    public int calcular(int valor) { return valor / 2; }\n"
                "}\n"
                "interface FaturaListener {\n"
                "    void aoGerar(String cliente, int total);\n"
                "}\n"
                "class MotorFatura {\n"
                "    private TarifaStrategy estrategia;\n"
                "    private List<FaturaListener> ouvintes = new ArrayList<>();\n"
                "    public MotorFatura(TarifaStrategy e) { this.estrategia = e; }\n"
                "    public void setEstrategia(TarifaStrategy e) { this.estrategia = e; }\n"
                "    public void registrar(FaturaListener l) { ouvintes.add(l); }\n"
                "    public void emitir(String cliente, int base) {\n"
                "        int total = estrategia.calcular(base);\n"
                "        for (FaturaListener l : ouvintes) {\n"
                "            l.aoGerar(cliente, total);\n"
                "        }\n"
                "    }\n"
                "}\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        MotorFatura mf = new MotorFatura(new TarifaPadrao());\n"
                "        mf.registrar((c, t) -> System.out.println(\"LOG:\" + c + \"=\" + t));\n"
                "        mf.registrar((c, t) -> { if (t >= 50) System.out.println(\"ALTO:\" + c); });\n"
                "        mf.emitir(\"Ana\", 40);\n"
                "        mf.setEstrategia(new TarifaVip());\n"
                "        mf.emitir(\"Bia\", 80);\n"
                "    }\n"
                "}"
            ),
            "partAPrompt": "Parte A (0,6 pt): Qual é a saída exata impressa no console (stdout), linha por linha?",
            "partAPoints": 0.6,
            "expectedOutput": "LOG:Ana=50\nALTO:Ana\nLOG:Bia=40",
            "partBPrompt": "Parte B (0,4 pt): Explique qual papel desempenha setEstrategia(...) (Strategy) e por que o segundo ouvinte imprimiu apenas para \"Ana\" e não para \"Bia\" (Observer).",
            "partBPoints": 0.4,
            "partBKeywords": ["composi", "runtime", "ouvinte", "notific", "50", "40"],
            "partBModel": "setEstrategia troca dinamicamente em tempo de execução (via composição) a implementação de TarifaStrategy usada por MotorFatura (de TarifaPadrao para TarifaVip). Ao emitir para Ana (base=40 -> total=50), os dois ouvintes são notificados e t >= 50 dispara 'ALTO:Ana'; após trocar para TarifaVip, emitir para Bia (base=80 -> total=40) notifica ambos os ouvintes, mas o segundo ouvinte falha na condição t >= 50.",
            "traceSteps": [
                "MotorFatura inicia com estrategia = TarifaPadrao e registra 2 FaturaListeners na lista ouvintes.",
                "mf.emitir(\"Ana\", 40): TarifaPadrao.calcular(40) retorna 40 + 10 = 50.",
                "Loop nos ouvintes para (\"Ana\", 50): 1º ouvinte imprime LOG:Ana=50; 2º ouvinte verifica 50 >= 50 (true) e imprime ALTO:Ana.",
                "mf.setEstrategia(new TarifaVip()): substitui a estratégia do mesmo objeto mf em runtime.",
                "mf.emitir(\"Bia\", 80): TarifaVip.calcular(80) retorna 80 / 2 = 40.",
                "Loop nos ouvintes para (\"Bia\", 40): 1º ouvinte imprime LOG:Bia=40; 2º ouvinte verifica 40 >= 50 (false) e nada imprime."
            ]
        },
        {
            "id": "poo-s6-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: DAO JDBC com SQL Injection e Vazamento de Conexão",
            "prompt": "<p>O método DAO abaixo deveria buscar com segurança os nomes de alunos de um determinado curso via JDBC, mas contém <strong>4 bugs graves</strong> (vazamento de conexão, SQL Injection, índice de parâmetro e navegação do <code>ResultSet</code>). Identifique as linhas problemáticas e suas correções.</p>",
            "numberedCode": [
                "public List<String> buscarPorCurso(String url, String curso) throws SQLException {",
                "    List<String> nomes = new ArrayList<>();",
                "    Connection conn = DriverManager.getConnection(url);",
                "    String sql = \"SELECT nome FROM aluno WHERE curso = '\" + curso + \"'\";",
                "    PreparedStatement ps = conn.prepareStatement(sql);",
                "    ps.setString(0, curso);",
                "    ResultSet rs = ps.executeQuery();",
                "    nomes.add(rs.getString(\"nome\"));",
                "    return nomes;",
                "}"
            ],
            "bugs": [
                {
                    "line": 3,
                    "altLines": [5, 7],
                    "problem": "Vazamento de conexão e recursos JDBC: Connection, PreparedStatement e ResultSet não são fechados com try-with-resources (nem em finally).",
                    "explanation": "Envolver Connection, PreparedStatement e ResultSet em blocos try-with-resources para garantir fechamento automático.",
                    "fix": "try (Connection conn = DriverManager.getConnection(url); PreparedStatement ps = conn.prepareStatement(sql)) { ... }",
                    "keywords": ["try", "close", "vazamento", "recurso"]
                },
                {
                    "line": 4,
                    "altLines": [],
                    "problem": "Vulnerabilidade de SQL Injection: o parâmetro curso foi concatenado diretamente na string SQL em vez de usar placeholder '?'.",
                    "explanation": "Substituir a concatenação por placeholder parametrizado '?'.",
                    "fix": "String sql = \"SELECT nome FROM aluno WHERE curso = ?\";",
                    "keywords": ["injection", "?", "concaten"]
                },
                {
                    "line": 6,
                    "altLines": [],
                    "problem": "Índice 0 inválido em PreparedStatement: parâmetros JDBC são numerados a partir de 1 (1-based), não 0.",
                    "explanation": "Alterar o índice do primeiro parâmetro de 0 para 1.",
                    "fix": "ps.setString(1, curso);",
                    "keywords": ["1", "0", "indice"]
                },
                {
                    "line": 8,
                    "altLines": [7],
                    "problem": "Leitura do ResultSet sem chamar rs.next(): o cursor inicia antes da primeira linha, lançando SQLException e deixando de percorrer todas as tuplas.",
                    "explanation": "Envolver a leitura em um laço while (rs.next()) dentro de try-with-resources.",
                    "fix": "try (ResultSet rs = ps.executeQuery()) { while (rs.next()) { nomes.add(rs.getString(\"nome\")); } }",
                    "keywords": ["next", "while", "cursor"]
                }
            ]
        },
        {
            "id": "poo-s6-q13",
            "part": 2,
            "type": "step_code",
            "points": 1.0,
            "title": "Implementação Guiada: Motor de Descontos com Padrão Strategy",
            "prompt": "<p>Responda à Parte A conceitual e implemente em Java na Parte B um programa auto-contido usando o padrão <strong>Strategy</strong> (<code>interface</code> + classes concretas + <code>Scanner</code> em <code>Main</code>).</p>",
            "partAPrompt": "Parte A (0,4 pt): Explique como o padrão Strategy substitui cadeias de if/else usando composição com interface e por que isso respeita o Princípio Aberto/Fechado (OCP).",
            "partAPoints": 0.4,
            "partAKeywords": ["interface", "composi", "ocp", "extens", "modific", "runtime"],
            "partAModel": "O padrão Strategy define uma interface comum para a família de algoritmos e faz o contexto compor uma referência a essa interface. Assim, cada nova regra vira uma nova classe implementadora sem modificar o código do contexto (OCP: aberto para extensão, fechado para modificação), permitindo trocar a estratégia em tempo de execução.",
            "partBPrompt": "Parte B (0,6 pt): Defina a interface PoliticaDesconto com o método int calcularTotal(int valorCentavos), três implementações (SemDesconto -> retorna valorCentavos; DescontoDezPorCento -> retorna valorCentavos * 90 / 100; DescontoFixo200 -> retorna Math.max(0, valorCentavos - 200)) e a classe PedidoCaixa com setPolitica(PoliticaDesconto) e fechar(int valor). No main, leia um inteiro n e depois n pares <TIPO> <VALOR> (TIPO sendo PADRAO, VIP10 ou CUPOM200), troque a estratégia em PedidoCaixa e imprima o valor final de cada linha.",
            "partBPoints": 0.6,
            "ioExample": "Entrada:\n3\nPADRAO 1000\nVIP10 1000\nCUPOM200 150\n\nSaída:\n1000\n900\n0",
            "starter": (
                "import java.util.*;\n\n"
                "interface PoliticaDesconto {\n"
                "    int calcularTotal(int valorCentavos);\n"
                "}\n\n"
                "// Implemente SemDesconto, DescontoDezPorCento, DescontoFixo200 e PedidoCaixa\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        // Leia n pares <TIPO> <VALOR>, aplique Strategy e imprima cada total\n"
                "    }\n"
                "}\n"
            ),
            "tests": [
                {
                    "in": "3\nPADRAO 1000\nVIP10 1000\nCUPOM200 150\n",
                    "out": "1000\n900\n0\n"
                },
                {
                    "in": "2\nVIP10 550\nCUPOM200 550\n",
                    "out": "495\n350\n"
                },
                {
                    "in": "2\nPADRAO 2500\nVIP10 2000\n",
                    "out": "2500\n1800\n"
                }
            ],
            "modelCode": (
                "import java.util.*;\n\n"
                "interface PoliticaDesconto {\n"
                "    int calcularTotal(int valorCentavos);\n"
                "}\n\n"
                "class SemDesconto implements PoliticaDesconto {\n"
                "    public int calcularTotal(int valorCentavos) {\n"
                "        return valorCentavos;\n"
                "    }\n"
                "}\n\n"
                "class DescontoDezPorCento implements PoliticaDesconto {\n"
                "    public int calcularTotal(int valorCentavos) {\n"
                "        return (valorCentavos * 90) / 100;\n"
                "    }\n"
                "}\n\n"
                "class DescontoFixo200 implements PoliticaDesconto {\n"
                "    public int calcularTotal(int valorCentavos) {\n"
                "        return Math.max(0, valorCentavos - 200);\n"
                "    }\n"
                "}\n\n"
                "class PedidoCaixa {\n"
                "    private PoliticaDesconto politica;\n\n"
                "    public PedidoCaixa(PoliticaDesconto politica) {\n"
                "        this.politica = politica;\n"
                "    }\n\n"
                "    public void setPolitica(PoliticaDesconto politica) {\n"
                "        this.politica = politica;\n"
                "    }\n\n"
                "    public int fechar(int valor) {\n"
                "        return politica.calcularTotal(valor);\n"
                "    }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        PedidoCaixa caixa = new PedidoCaixa(new SemDesconto());\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            String tipo = sc.next();\n"
                "            int valor = sc.nextInt();\n"
                "            if (\"VIP10\".equals(tipo)) {\n"
                "                caixa.setPolitica(new DescontoDezPorCento());\n"
                "            } else if (\"CUPOM200\".equals(tipo)) {\n"
                "                caixa.setPolitica(new DescontoFixo200());\n"
                "            } else {\n"
                "                caixa.setPolitica(new SemDesconto());\n"
                "            }\n"
                "            System.out.println(caixa.fechar(valor));\n"
                "        }\n"
                "    }\n"
                "}\n"
            ),
            "solutionNote": "PedidoCaixa delega o cálculo para a interface PoliticaDesconto injetada/trocada em runtime via setPolitica(), mantendo o contexto fechado para modificações (OCP)."
        },
        {
            "id": "poo-s6-q14",
            "part": 2,
            "type": "code",
            "points": 2.0,
            "title": "Implementação Completa: Biblioteca OO com Repository em Memória (Interface + HashMap + ArrayList)",
            "prompt": (
                "<p>Implemente um mini-sistema de Biblioteca em Java seguindo o padrão <strong>Repository / DAO</strong> desacoplado por interface:</p>"
                "<ol>"
                "<li>Crie a entidade <code>Livro</code> (<code>id</code> inteiro, <code>titulo</code> String sem espaços e status <code>emprestado</code> booleano iniciando <code>false</code>) com métodos <code>emprestar()</code> e <code>devolver()</code>.</li>"
                "<li>Crie a interface <code>LivroRepository</code> com <code>void salvar(Livro livro)</code>, <code>Livro buscarPorId(int id)</code> e <code>List&lt;Livro&gt; listarTodos()</code>, e a classe <code>LivroMemoriaRepository</code> usando <code>HashMap&lt;Integer, Livro&gt;</code> (busca O(1)) e <code>ArrayList&lt;Livro&gt;</code> (ordem de cadastro).</li>"
                "<li>No <code>main</code>, leia via <code>Scanner</code> um inteiro <code>q</code> e execute <code>q</code> comandos:<ul>"
                "<li><code>ADD &lt;id&gt; &lt;titulo&gt;</code>: salva o livro no repositório (sem saída).</li>"
                "<li><code>EMPRESTAR &lt;id&gt;</code>: imprime <code>NAO_ENCONTRADO</code> se inexistente, <code>JA_EMPRESTADO</code> se já emprestado, ou marca emprestado e imprime <code>OK</code>.</li>"
                "<li><code>DEVOLVER &lt;id&gt;</code>: imprime <code>NAO_ENCONTRADO</code> se inexistente, ou devolve e imprime <code>DEVOLVIDO</code>.</li>"
                "<li><code>LISTAR</code>: se vazio imprime <code>VAZIO</code>; senão imprime cada livro na ordem de cadastro como <code>&lt;id&gt;:&lt;titulo&gt;:&lt;EMP|DISP&gt;</code>.</li>"
                "</ul></li>"
                "</ol>"
            ),
            "ioExample": "Entrada:\n6\nADD 10 CleanCode\nADD 20 EffectiveJava\nEMPRESTAR 10\nEMPRESTAR 10\nDEVOLVER 10\nLISTAR\n\nSaída:\nOK\nJA_EMPRESTADO\nDEVOLVIDO\n10:CleanCode:DISP\n20:EffectiveJava:DISP",
            "starter": (
                "import java.util.*;\n\n"
                "interface LivroRepository {\n"
                "    void salvar(Livro livro);\n"
                "    Livro buscarPorId(int id);\n"
                "    List<Livro> listarTodos();\n"
                "}\n\n"
                "// Implemente Livro, LivroMemoriaRepository (HashMap + ArrayList) e Main com Scanner\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int q = sc.nextInt();\n"
                "        LivroRepository repo = new LivroMemoriaRepository();\n"
                "        // Processe os q comandos ADD, EMPRESTAR, DEVOLVER e LISTAR\n"
                "    }\n"
                "}\n"
            ),
            "tests": [
                {
                    "in": "6\nADD 10 CleanCode\nADD 20 EffectiveJava\nEMPRESTAR 10\nEMPRESTAR 10\nDEVOLVER 10\nLISTAR\n",
                    "out": "OK\nJA_EMPRESTADO\nDEVOLVIDO\n10:CleanCode:DISP\n20:EffectiveJava:DISP\n"
                },
                {
                    "in": "5\nLISTAR\nEMPRESTAR 99\nADD 5 Refactoring\nEMPRESTAR 5\nLISTAR\n",
                    "out": "VAZIO\nNAO_ENCONTRADO\nOK\n5:Refactoring:EMP\n"
                },
                {
                    "in": "5\nADD 1 Algorithms\nADD 2 DesignPatterns\nEMPRESTAR 2\nDEVOLVER 99\nLISTAR\n",
                    "out": "OK\nNAO_ENCONTRADO\n1:Algorithms:DISP\n2:DesignPatterns:EMP\n"
                }
            ],
            "modelCode": (
                "import java.util.*;\n\n"
                "class Livro {\n"
                "    private final int id;\n"
                "    private final String titulo;\n"
                "    private boolean emprestado;\n\n"
                "    public Livro(int id, String titulo) {\n"
                "        this.id = id;\n"
                "        this.titulo = titulo;\n"
                "        this.emprestado = false;\n"
                "    }\n\n"
                "    public int getId() { return id; }\n"
                "    public String getTitulo() { return titulo; }\n"
                "    public boolean isEmprestado() { return emprestado; }\n"
                "    public void emprestar() { this.emprestado = true; }\n"
                "    public void devolver() { this.emprestado = false; }\n"
                "}\n\n"
                "interface LivroRepository {\n"
                "    void salvar(Livro livro);\n"
                "    Livro buscarPorId(int id);\n"
                "    List<Livro> listarTodos();\n"
                "}\n\n"
                "class LivroMemoriaRepository implements LivroRepository {\n"
                "    private final Map<Integer, Livro> indice = new HashMap<>();\n"
                "    private final List<Livro> ordem = new ArrayList<>();\n\n"
                "    public void salvar(Livro livro) {\n"
                "        if (!indice.containsKey(livro.getId())) {\n"
                "            ordem.add(livro);\n"
                "        }\n"
                "        indice.put(livro.getId(), livro);\n"
                "    }\n\n"
                "    public Livro buscarPorId(int id) {\n"
                "        return indice.get(id);\n"
                "    }\n\n"
                "    public List<Livro> listarTodos() {\n"
                "        return new ArrayList<>(ordem);\n"
                "    }\n"
                "}\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int q = sc.nextInt();\n"
                "        LivroRepository repo = new LivroMemoriaRepository();\n"
                "        for (int i = 0; i < q; i++) {\n"
                "            String cmd = sc.next();\n"
                "            if (\"ADD\".equals(cmd)) {\n"
                "                int id = sc.nextInt();\n"
                "                String titulo = sc.next();\n"
                "                repo.salvar(new Livro(id, titulo));\n"
                "            } else if (\"EMPRESTAR\".equals(cmd)) {\n"
                "                int id = sc.nextInt();\n"
                "                Livro l = repo.buscarPorId(id);\n"
                "                if (l == null) {\n"
                "                    System.out.println(\"NAO_ENCONTRADO\");\n"
                "                } else if (l.isEmprestado()) {\n"
                "                    System.out.println(\"JA_EMPRESTADO\");\n"
                "                } else {\n"
                "                    l.emprestar();\n"
                "                    System.out.println(\"OK\");\n"
                "                }\n"
                "            } else if (\"DEVOLVER\".equals(cmd)) {\n"
                "                int id = sc.nextInt();\n"
                "                Livro l = repo.buscarPorId(id);\n"
                "                if (l == null) {\n"
                "                    System.out.println(\"NAO_ENCONTRADO\");\n"
                "                } else {\n"
                "                    l.devolver();\n"
                "                    System.out.println(\"DEVOLVIDO\");\n"
                "                }\n"
                "            } else if (\"LISTAR\".equals(cmd)) {\n"
                "                List<Livro> todos = repo.listarTodos();\n"
                "                if (todos.isEmpty()) {\n"
                "                    System.out.println(\"VAZIO\");\n"
                "                } else {\n"
                "                    for (Livro l : todos) {\n"
                "                        String status = \"DISP\";\n"
                "                        if (l.isEmprestado()) {\n"
                "                            status = \"EMP\";\n"
                "                        }\n"
                "                        System.out.println(l.getId() + \":\" + l.getTitulo() + \":\" + status);\n"
                "                    }\n"
                "                }\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "}\n"
            ),
            "solutionNote": "Combina a interface LivroRepository (DIP/DAO) com HashMap para acesso O(1) por id e ArrayList para preservar a ordem de inserção na listagem."
        }
    ]
}


def build_module() -> dict:
    """Retorna o dicionário completo do módulo 'poo-projeto' conforme schema.json."""
    return {
        "topics": TOPICS_POO6,
        "mcqs": MCQS_POO6,
        "certo_errado": CERTO_ERRADO_POO6,
        "classical": CLASSICAL_POO6,
        "simulado": SIMULADO_POO6,
    }
