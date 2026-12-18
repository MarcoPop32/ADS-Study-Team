"""Assembler and validator for POO (Programação Orientada a Objetos em Java) datasets: poo1.json and poo2.json."""

from __future__ import annotations

import json
import pathlib
import sys
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "web" / "public" / "data"
SCHEMA_PATH = ROOT / "schema.json"

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import mod_poo1_paradigma  # noqa: E402
import mod_poo2_classes  # noqa: E402
import mod_poo3_encapsulamento  # noqa: E402
import mod_poo4_heranca  # noqa: E402
import mod_poo5_interfaces_colecoes  # noqa: E402
import mod_poo6_projeto  # noqa: E402


def build_poo_cheatsheets() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Build 4 POO Cheat Sheet panels (2 for poo1.json, 2 for poo2.json)."""
    cs_front1 = [
        {
            "id": "poo-cs-fundamentos-heap",
            "tabLabel": "Java & Heap",
            "title": "Referência Rápida: JVM, Primitivos vs. Referências e Heap",
            "cards": [
                {
                    "badge": "JVM & Sintaxe",
                    "title": "Estrutura Mínima, Primitivos e String Imutável",
                    "summary": "Código Java compila via javac para bytecode (.class) executado pela JVM com coleta automática de lixo.",
                    "items": [
                        "Primitivos (int, double, boolean, char) guardam valor direto na variável (Stack).",
                        "Objetos criados com new ficam sempre na Heap; variáveis de classe guardam apenas a referência.",
                        "Compare Strings com .equals(), nunca com == (que compara endereços na Heap).",
                        "Scanner: após nextInt()/nextDouble(), consuma a quebra de linha antes de usar nextLine().",
                    ],
                },
                {
                    "badge": "Classes & Referências",
                    "title": "Construtores, this, static e Aliasing",
                    "summary": "Atribuir c2 = c1 cria aliasing (duas setas para o mesmo objeto); static pertence à classe, não a cada instância.",
                    "items": [
                        "Construtores têm o mesmo nome da classe, sem retorno; this.campo resolve sombreamento.",
                        "static: compartilhado por todas as instâncias (ex.: contador de contas ou utilitários Math).",
                        "Objetos sem nenhuma referência alcançável tornam-se elegíveis ao Garbage Collector.",
                        "Sobrescreva toString(), equals(Object) e hashCode() em entidades de domínio.",
                    ],
                    "code": (
                        "class Conta {\n"
                        "    private String titular;\n"
                        "    private double saldo;\n"
                        "    public Conta(String titular, double saldo) {\n"
                        "        this.titular = titular;\n"
                        "        this.saldo = saldo;\n"
                        "    }\n"
                        "}"
                    ),
                },
            ],
        },
        {
            "id": "poo-cs-encapsulamento-uml",
            "tabLabel": "Encapsulamento & UML",
            "title": "Referência Rápida: Modificadores, Invariantes e Relacionamentos",
            "cards": [
                {
                    "badge": "Contratos & Acesso",
                    "title": "private, package, protected, public e Invariantes",
                    "summary": "Oculte o estado interno (private) e exponha operações de negócio que validem invariantes antes de alterar campos.",
                    "items": [
                        "- private (só a própria classe) | ~ pacote | # protected (pacote + subclasses) | + public.",
                        "Proteja coleções internas retornando cópia defensiva ou lista imutável.",
                        "Prefira métodos de domínio ricos (sacar/depositar) a setters cegos que permitem saldo negativo.",
                    ],
                },
                {
                    "badge": "Diagrama de Classes UML",
                    "title": "Associação, Agregação (◇) vs. Composição (◆)",
                    "summary": "Relacionamentos expressam quem usa, quem referencia independentemente e quem é dono exclusivo do ciclo de vida.",
                    "items": [
                        "Dependência (- - >): usa temporariamente como parâmetro ou variável local.",
                        "Agregação (◇───): 'tem-um' independente (Departamento e Professor existem separados).",
                        "Composição (◆───): 'parte-de' dependente (ItemPedido nasce e morre com Pedido).",
                        "Favoreça composição em relação à herança para ganhar flexibilidade sem acoplamento rígido.",
                    ],
                },
            ],
        },
    ]

    cs_front2 = [
        {
            "id": "poo-cs-heranca-poli",
            "tabLabel": "Herança & Polimorfismo",
            "title": "Referência Rápida: extends, super, @Override e Classes Abstratas",
            "cards": [
                {
                    "badge": "Polimorfismo & Ligação Dinâmica",
                    "title": "Upcasting, @Override e super(...)",
                    "summary": "Referências da superclasse apontam para subclasses; a JVM decide em execução qual método rodar pelo tipo REAL na Heap.",
                    "items": [
                        "Subclasse herda estado/comportamento com extends e inicializa o pai usando super(...).",
                        "@Override sobrescreve método herdado mantendo a assinatura; use super.metodo() para complementar.",
                        "Downcasting seguro sempre verifica com instanceof antes de converter.",
                        "Princípio de Liskov (LSP): qualquer subtipo deve poder substituir o tipo base sem quebrar contratos.",
                    ],
                    "code": (
                        "abstract class Funcionario {\n"
                        "    protected double base;\n"
                        "    public abstract double bonus();\n"
                        "}\n"
                        "class Gerente extends Funcionario {\n"
                        "    @Override public double bonus() { return base * 0.25; }\n"
                        "}"
                    ),
                },
                {
                    "badge": "Interfaces vs. Abstract",
                    "title": "Quando Usar abstract class vs. interface",
                    "summary": "Herança de classe em Java é única ('é-um' + código/estado comum); interfaces permitem múltiplos contratos.",
                    "items": [
                        "abstract class: não pode ser instanciada com new; pode ter atributos e construtor para filhos.",
                        "interface: contrato puro de capacidades ('capaz-de': Tributavel, Comparable, AutoCloseable).",
                        "Uma classe pode fazer extends de 1 superclasse e implements de várias interfaces.",
                    ],
                },
            ],
        },
        {
            "id": "poo-cs-colecoes-projeto",
            "tabLabel": "Exceções, Coleções & SOLID",
            "title": "Referência Rápida: Exceções, Collections Framework e Arquitetura",
            "cards": [
                {
                    "badge": "Exceções & Coleções",
                    "title": "try/catch/finally, ArrayList, HashSet e HashMap",
                    "summary": "Sinalize violações com exceções sem sujar códigos de retorno; escolha a coleção certa conforme custo em ED.",
                    "items": [
                        "Checked (Exception) exigem throws ou try/catch; Unchecked (RuntimeException) indicam erro lógico/domínio.",
                        "ArrayList: acesso O(1) por índice | LinkedList: inserção O(1) nas pontas | HashSet: unicidade O(1) esperado.",
                        "HashMap<K,V>: dicionário chave->valor em O(1) esperado (ponte com Tabelas Hash de ED).",
                        "Regra de ouro: se sobrescrever equals(), sobrescreva hashCode() consistentemente!",
                    ],
                },
                {
                    "badge": "SOLID, MVC & JDBC",
                    "title": "Desacoplamento e Persistência em Banco Relacional",
                    "summary": "Separe regras de negócio (Model/Service) de interface (View/Controller) e acesso a dados (DAO/JDBC).",
                    "items": [
                        "SRP: uma classe = uma responsabilidade coesa | OCP: aberto a extensão, fechado a modificação.",
                        "Strategy injeta interface intercambiável em tempo de execução sem ifs gigantes.",
                        "JDBC (ponte com MPIBD): use PreparedStatement com parâmetros (?) para evitar SQL Injection e feche com try-with-resources.",
                    ],
                },
            ],
        },
    ]
    return cs_front1, cs_front2


def validate_module_counts(
    mod_key: str, data: dict[str, Any], expected_topics: int = 15
) -> None:
    assert len(data["topics"]) == expected_topics, (
        f"{mod_key}: expected {expected_topics} topics, got {len(data['topics'])}"
    )
    assert len(data["mcqs"]) == 30, (
        f"{mod_key}: expected 30 mcqs, got {len(data['mcqs'])}"
    )
    assert len(data["certo_errado"]) == 10, (
        f"{mod_key}: expected 10 certo_errado, got {len(data['certo_errado'])}"
    )
    assert len(data["classical"]) == 2, (
        f"{mod_key}: expected 2 classical, got {len(data['classical'])}"
    )
    sim = data["simulado"]
    assert sim["durationSec"] == 7200, f"{mod_key}: durationSec must be 7200"
    assert len(sim["questions"]) == 14, (
        f"{mod_key}: expected 14 simulado questions, got {len(sim['questions'])}"
    )
    for sq in sim["questions"]:
        if sq.get("type") in ("step_code", "code") and isinstance(sq.get("tests"), list):
            sq["tests"] = [
                {
                    "in": tc.get("in", tc.get("stdin", "")),
                    "out": tc.get("out", tc.get("stdout", "")),
                }
                for tc in sq["tests"]
            ]
    for q in data["mcqs"]:
        assert len(q["options"]) == 5, f"{q['id']}: needs 5 options"
        assert len(q["optionExplanations"]) == 5, f"{q['id']}: needs 5 optionExplanations"
        assert 0 <= q["correct"] <= 4, f"{q['id']}: invalid correct index"


def validate_unique_ids(dataset: dict[str, Any]) -> None:
    seen: set[str] = set()
    for mod_key, topics in dataset["modules"].items():
        for t in topics:
            assert t["id"] not in seen, f"Duplicate topic id: {t['id']} in {mod_key}"
            seen.add(t["id"])
    for mod_key, qs in dataset["categoryExercises"].items():
        for q in qs:
            assert q["id"] not in seen, f"Duplicate mcq id: {q['id']} in {mod_key}"
            seen.add(q["id"])
    for ce in dataset["certoErrado"]:
        assert ce["id"] not in seen, f"Duplicate CE id: {ce['id']}"
        seen.add(ce["id"])
    for cl in dataset["classical"]:
        assert cl["id"] not in seen, f"Duplicate classical id: {cl['id']}"
        seen.add(cl["id"])
    for sim in dataset["simulados"]:
        assert sim["id"] not in seen, f"Duplicate sim id: {sim['id']}"
        seen.add(sim["id"])
        for sq in sim["questions"]:
            assert sq["id"] not in seen, f"Duplicate sim question id: {sq['id']}"
            seen.add(sq["id"])


def main() -> int:
    m1 = mod_poo1_paradigma.build_module()
    m2 = mod_poo2_classes.build_module()
    m3 = mod_poo3_encapsulamento.build_module()
    m4 = mod_poo4_heranca.build_module()
    m5 = mod_poo5_interfaces_colecoes.build_module()
    m6 = mod_poo6_projeto.build_module()

    specs = [
        ("poo-paradigma", m1, 15),
        ("poo-classes", m2, 15),
        ("poo-encapsulamento", m3, 15),
        ("poo-heranca", m4, 15),
        ("poo-interfaces-colecoes", m5, 15),
        ("poo-projeto", m6, 15),
    ]
    for k, d, n in specs:
        validate_module_counts(k, d, n)

    cs1, cs2 = build_poo_cheatsheets()

    poo1 = {
        "subject": "poo",
        "front": "poo1",
        "modules": {
            "poo-paradigma": m1["topics"],
            "poo-classes": m2["topics"],
            "poo-encapsulamento": m3["topics"],
        },
        "categoryExercises": {
            "poo-paradigma": m1["mcqs"],
            "poo-classes": m2["mcqs"],
            "poo-encapsulamento": m3["mcqs"],
        },
        "certoErrado": m1["certo_errado"] + m2["certo_errado"] + m3["certo_errado"],
        "classical": m1["classical"] + m2["classical"] + m3["classical"],
        "simulados": [m1["simulado"], m2["simulado"], m3["simulado"]],
        "cheatsheet": cs1,
    }

    poo2 = {
        "subject": "poo",
        "front": "poo2",
        "modules": {
            "poo-heranca": m4["topics"],
            "poo-interfaces-colecoes": m5["topics"],
            "poo-projeto": m6["topics"],
        },
        "categoryExercises": {
            "poo-heranca": m4["mcqs"],
            "poo-interfaces-colecoes": m5["mcqs"],
            "poo-projeto": m6["mcqs"],
        },
        "certoErrado": m4["certo_errado"] + m5["certo_errado"] + m6["certo_errado"],
        "classical": m4["classical"] + m5["classical"] + m6["classical"],
        "simulados": [m4["simulado"], m5["simulado"], m6["simulado"]],
        "cheatsheet": cs2,
    }

    validate_unique_ids(poo1)
    validate_unique_ids(poo2)

    try:
        import jsonschema  # type: ignore

        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        jsonschema.validate(instance=poo1, schema=schema)
        jsonschema.validate(instance=poo2, schema=schema)
        print("jsonschema validation: PASS for poo1 & poo2")
    except ImportError:
        print("jsonschema not installed; structural assertions passed")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "poo1.json").write_text(
        json.dumps(poo1, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (OUT_DIR / "poo2.json").write_text(
        json.dumps(poo2, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    total_topics = sum(len(v) for v in poo1["modules"].values()) + sum(
        len(v) for v in poo2["modules"].values()
    )
    total_mcqs = sum(len(v) for v in poo1["categoryExercises"].values()) + sum(
        len(v) for v in poo2["categoryExercises"].values()
    )
    print(
        f"Generated poo1.json & poo2.json -> topics={total_topics}, mcqs={total_mcqs}, "
        f"ce={len(poo1['certoErrado']) + len(poo2['certoErrado'])}, "
        f"classical={len(poo1['classical']) + len(poo2['classical'])}, "
        f"simulados={len(poo1['simulados']) + len(poo2['simulados'])}, "
        f"cheatsheet={len(poo1['cheatsheet']) + len(poo2['cheatsheet'])}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
