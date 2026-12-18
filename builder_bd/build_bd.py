"""Assembler and validator for MPIBD (Banco de Dados e SQL) datasets: bd1.json and bd2.json."""

from __future__ import annotations

import json
import pathlib
import sys
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "web" / "public" / "data"
SCHEMA_PATH = ROOT / "schema.json"

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import mod_bd1_conceitos  # noqa: E402
import mod_bd2_mer  # noqa: E402
import mod_bd3_eer_mapeamento  # noqa: E402
import mod_bd4_relacional  # noqa: E402
import mod_bd5_algebra  # noqa: E402
import mod_bd6_sql  # noqa: E402


def build_bd_cheatsheets() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Build 4 MPIBD Cheat Sheet panels (2 for bd1.json, 2 for bd2.json)."""
    cs_front1 = [
        {
            "id": "bd-cs-conceitos-mer",
            "tabLabel": "SGBD & MER",
            "title": "Referência Rápida: 3 Esquemas, ACID e Diagrama ER",
            "cards": [
                {
                    "badge": "Arquitetura & ACID",
                    "title": "Independência de Dados e Propriedades de Transação",
                    "summary": "A arquitetura ANSI/SPARC separa visões externas, esquema conceitual e armazenamento físico para isolar aplicações de mudanças internas.",
                    "items": [
                        "Esquema Externo (visões do usuário) | Conceitual (lógico global) | Interno (arquivos/índices B+).",
                        "Independência Lógica: altera conceitual sem quebrar visões externas; Física: troca índices sem mudar consultas.",
                        "DDL define estrutura (CREATE/ALTER); DML manipula tuplas (SELECT/INSERT/UPDATE/DELETE); TCL controla transações.",
                        "ACID: Atomicidade (tudo ou nada), Consistência (regras intactas), Isolamento (concorrência), Durabilidade (commit persiste).",
                    ],
                },
                {
                    "badge": "MER (Chen)",
                    "title": "Entidades, Atributos, Cardinalidade e Entidade Fraca",
                    "summary": "Modele primeiro o mundo real sem misturar chaves estrangeiras; mapeie cardinalidades e participação com precisão.",
                    "items": [
                        "Entidade Fraca (retângulo duplo): sem PK própria; depende de relacionamento identificador total com proprietária.",
                        "Atributo Composto (subdivide-se) vs. Multivalorado (elipse dupla -> vira tabela própria no relacional).",
                        "Participação Total (linha dupla) obriga min=1 (FK NOT NULL na transformação 1:N); Parcial (linha simples) permite min=0.",
                        "Relacionamento N:M vira tabela associativa com PK composta pelas duas FKs.",
                    ],
                    "code": (
                        "CREATE TABLE DEPENDENTE (\n"
                        "  fcpf TEXT NOT NULL REFERENCES FUNCIONARIO(cpf) ON DELETE CASCADE,\n"
                        "  nome_dep TEXT NOT NULL,\n"
                        "  parentesco TEXT,\n"
                        "  PRIMARY KEY (fcpf, nome_dep)\n"
                        ");"
                    ),
                },
            ],
        },
        {
            "id": "bd-cs-eer-norm",
            "tabLabel": "EER, Mapeamento & 1FN–BCNF",
            "title": "Referência Rápida: Especialização EER e Normalização",
            "cards": [
                {
                    "badge": "Mapeamento ER/EER",
                    "title": "Os Passos de Elmasri & Estratégias de Herança",
                    "summary": "Converta diagramas ER/EER para tabelas relacionais seguindo regras determinísticas de PK, FK e atributos.",
                    "items": [
                        "1:1 -> FK na entidade de participação total (ou fusão em uma única relação se ambas totais).",
                        "1:N -> PK do lado 1 migra como FK para o lado N (ex.: dno em FUNCIONARIO).",
                        "N:M -> nova tabela com FKs de ambos os lados formando PK composta + atributos do relacionamento.",
                        "EER (d/o, t/p): tabela por classe (8A), tabela por subclasse (8B se total+disjunta) ou tabela única com discriminador (8C/8D).",
                    ],
                },
                {
                    "badge": "Normalização",
                    "title": "1FN, 2FN, 3FN e BCNF sem Anomalias",
                    "summary": "Elimine anomalias de inserção, exclusão e atualização decompondo relações sem perda por meio de dependências funcionais.",
                    "items": [
                        "1FN: todo atributo é atômico; proíbe atributos multivalorados ou aninhados na mesma célula.",
                        "2FN: está em 1FN e nenhum atributo não-chave depende apenas de PARTE de uma PK composta (elimina DF parcial).",
                        "3FN: está em 2FN e nenhum atributo não-chave determina outro não-chave (elimina DF transitiva).",
                        "BCNF: para toda DF não trivial X -> Y, X é obrigatoriamente uma superchave.",
                    ],
                },
            ],
        },
    ]

    cs_front2 = [
        {
            "id": "bd-cs-relacional-algebra",
            "tabLabel": "Integridade & Álgebra",
            "title": "Referência Rápida: Restrições, Ações FK e Álgebra Relacional",
            "cards": [
                {
                    "badge": "Integridade & Violações",
                    "title": "Entidade, Referencial e Políticas de Atualização",
                    "summary": "Chave primária nunca aceita NULL; toda FK existente deve casar com uma PK válida (ou ser NULL quando permitido).",
                    "items": [
                        "INSERT pode violar domínio, PK duplicada/NULL e FK apontando para pai inexistente.",
                        "DELETE no pai pode violar FK no filho se existir tupla referenciando o registro apagado.",
                        "RESTRICT / NO ACTION bloqueia a exclusão; CASCADE propaga aos filhos; SET NULL anula a FK; SET DEFAULT aplica padrão.",
                        "No SQLite/sql.js ative sempre PRAGMA foreign_keys = ON; no início da sessão.",
                    ],
                },
                {
                    "badge": "Álgebra Relacional",
                    "title": "Operadores Unários, Binários e Tradução para SQL",
                    "summary": "Linguagem procedural fechada sobre relações: cada operador consome tabelas e devolve uma nova tabela.",
                    "items": [
                        "σ_condição(R) -> WHERE | π_attrs(R) -> SELECT DISTINCT | ρ_novo(R) -> AS.",
                        "R ∪ S, R ∩ S, R - S exigem compatibilidade de união (mesmo grau e domínios compatíveis).",
                        "R ⋈_cond S = σ_cond(R × S) -> INNER JOIN ON cond.",
                        "Divisão R ÷ S ('todos os X') -> em SQL traduz-se usando duplo NOT EXISTS.",
                    ],
                    "code": (
                        "-- Divisao R(fcpf, pnum) / S(pnum de dnum=5) em SQL:\n"
                        "SELECT f.nome FROM FUNCIONARIO f\n"
                        "WHERE NOT EXISTS (\n"
                        "  SELECT p.pnum FROM PROJETO p WHERE p.dnum = 5\n"
                        "  AND NOT EXISTS (SELECT 1 FROM TRABALHA_EM t WHERE t.fcpf = f.cpf AND t.pnum = p.pnum)\n"
                        ");"
                    ),
                },
            ],
        },
        {
            "id": "bd-cs-sql",
            "tabLabel": "SQL Completa",
            "title": "Referência Rápida: Ordem Lógica, JOINs, Agregações e DDL/DML",
            "cards": [
                {
                    "badge": "Ordem Lógica",
                    "title": "Como o SGBD Avalia uma Consulta SELECT",
                    "summary": "Entender a ordem lógica evita erros clássicos como usar agregações dentro de WHERE ou aliases de SELECT no HAVING.",
                    "items": [
                        "1. FROM / JOIN -> 2. WHERE (filtra linhas) -> 3. GROUP BY -> 4. HAVING (filtra grupos) -> 5. SELECT / DISTINCT -> 6. ORDER BY -> 7. LIMIT.",
                        "WHERE filtra antes de agrupar; HAVING filtra grupos após COUNT/SUM/AVG/MIN/MAX.",
                        "Comparações com NULL usam IS NULL / IS NOT NULL (nunca '= NULL', pois resulta UNKNOWN).",
                        "LEFT JOIN preserva todas as linhas da esquerda (útil com WHERE fk IS NULL para achar ausências).",
                    ],
                },
                {
                    "badge": "SQL Prática",
                    "title": "Padrão de Consulta Analítica com JOIN + GROUP BY + HAVING",
                    "summary": "Modelo enxuto cobrado em provas do IFAM para consolidar dados de múltiplas tabelas com segurança.",
                    "items": [
                        "Sempre qualifique colunas ambíguas usando aliases de tabela (f.nome, d.dnome).",
                        "Toda coluna no SELECT fora de função agregadora deve aparecer no GROUP BY.",
                        "Para remoção/atualização segura no DML, teste antes o filtro com SELECT + WHERE.",
                    ],
                    "code": (
                        "SELECT d.dnome, COUNT(*) AS qtd, ROUND(AVG(f.salario), 2) AS media\n"
                        "FROM DEPARTAMENTO d\n"
                        "INNER JOIN FUNCIONARIO f ON d.dnum = f.dno\n"
                        "GROUP BY d.dnum, d.dnome\n"
                        "HAVING COUNT(*) >= 2\n"
                        "ORDER BY media DESC;"
                    ),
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
        if sq.get("type") == "sql" and isinstance(sq.get("expectedRows"), list):
            sq["expectedRows"] = [
                list(row.values()) if isinstance(row, dict) else row
                for row in sq["expectedRows"]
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
    m1 = mod_bd1_conceitos.build_module()
    m2 = mod_bd2_mer.build_module()
    m3 = mod_bd3_eer_mapeamento.build_module()
    m4 = mod_bd4_relacional.build_module()
    m5 = mod_bd5_algebra.build_module()
    m6 = mod_bd6_sql.build_module()

    specs = [
        ("bd-conceitos", m1, 15),
        ("bd-mer", m2, 15),
        ("bd-eer-mapeamento", m3, 15),
        ("bd-relacional", m4, 15),
        ("bd-algebra", m5, 15),
        ("bd-sql", m6, 15),
    ]
    for k, d, n in specs:
        validate_module_counts(k, d, n)

    cs1, cs2 = build_bd_cheatsheets()

    bd1 = {
        "subject": "bd",
        "front": "bd1",
        "modules": {
            "bd-conceitos": m1["topics"],
            "bd-mer": m2["topics"],
            "bd-eer-mapeamento": m3["topics"],
        },
        "categoryExercises": {
            "bd-conceitos": m1["mcqs"],
            "bd-mer": m2["mcqs"],
            "bd-eer-mapeamento": m3["mcqs"],
        },
        "certoErrado": m1["certo_errado"] + m2["certo_errado"] + m3["certo_errado"],
        "classical": m1["classical"] + m2["classical"] + m3["classical"],
        "simulados": [m1["simulado"], m2["simulado"], m3["simulado"]],
        "cheatsheet": cs1,
    }

    bd2 = {
        "subject": "bd",
        "front": "bd2",
        "modules": {
            "bd-relacional": m4["topics"],
            "bd-algebra": m5["topics"],
            "bd-sql": m6["topics"],
        },
        "categoryExercises": {
            "bd-relacional": m4["mcqs"],
            "bd-algebra": m5["mcqs"],
            "bd-sql": m6["mcqs"],
        },
        "certoErrado": m4["certo_errado"] + m5["certo_errado"] + m6["certo_errado"],
        "classical": m4["classical"] + m5["classical"] + m6["classical"],
        "simulados": [m4["simulado"], m5["simulado"], m6["simulado"]],
        "cheatsheet": cs2,
    }

    validate_unique_ids(bd1)
    validate_unique_ids(bd2)

    try:
        import jsonschema  # type: ignore

        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        jsonschema.validate(instance=bd1, schema=schema)
        jsonschema.validate(instance=bd2, schema=schema)
        print("jsonschema validation: PASS for bd1 & bd2")
    except ImportError:
        print("jsonschema not installed; structural assertions passed")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "bd1.json").write_text(
        json.dumps(bd1, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (OUT_DIR / "bd2.json").write_text(
        json.dumps(bd2, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    total_topics = sum(len(v) for v in bd1["modules"].values()) + sum(
        len(v) for v in bd2["modules"].values()
    )
    total_mcqs = sum(len(v) for v in bd1["categoryExercises"].values()) + sum(
        len(v) for v in bd2["categoryExercises"].values()
    )
    print(
        f"Generated bd1.json & bd2.json -> topics={total_topics}, mcqs={total_mcqs}, "
        f"ce={len(bd1['certoErrado']) + len(bd2['certoErrado'])}, "
        f"classical={len(bd1['classical']) + len(bd2['classical'])}, "
        f"simulados={len(bd1['simulados']) + len(bd2['simulados'])}, "
        f"cheatsheet={len(bd1['cheatsheet']) + len(bd2['cheatsheet'])}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
