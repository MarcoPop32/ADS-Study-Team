"""Assembler and validator for ED (Estrutura de Dados) front datasets: ed1.json and ed2.json."""

from __future__ import annotations

import json
import pathlib
import sys
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "web" / "public" / "data"
SCHEMA_PATH = ROOT / "schema.json"

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import mod_ed1_tad  # noqa: E402
import mod_ed2_listas  # noqa: E402
import mod_ed3_pilhas_filas  # noqa: E402
import mod_ed4_hashing  # noqa: E402
import mod_ed5_arvores  # noqa: E402
import mod_ed6_ordenacao_grafos  # noqa: E402


def build_ed_cheatsheets() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Build 4 ED Cheat Sheet panels (2 for ed1.json, 2 for ed2.json)."""
    cs_linear = [
        {
            "id": "ed-cs-complexidade-tad",
            "tabLabel": "Big-O & TAD",
            "title": "Referência Rápida: Notação Assintótica, TAD e Recursão",
            "cards": [
                {
                    "badge": "Complexidade",
                    "title": "Hierarquia de Crescimento e Notações O / Ω / Θ",
                    "summary": "O(g(n)) limita superiormente (pior caso), Ω(g(n)) limita inferiormente e Θ(g(n)) dá limite assintótico justo.",
                    "items": [
                        "O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2^n)",
                        "Busca sequencial: O(n) | Busca binária (vetor ordenado): O(log n)",
                        "Laço simples 0..n: Θ(n) | Dois laços aninhados 0..n: Θ(n²)",
                        "Divisão pela metade a cada passo (n, n/2, n/4...): Θ(log n)",
                    ],
                    "code": (
                        "int busca_binaria(int v[], int n, int alvo) {\n"
                        "    int ini = 0, fim = n - 1;\n"
                        "    while (ini <= fim) {\n"
                        "        int meio = ini + (fim - ini) / 2;\n"
                        "        if (v[meio] == alvo) return meio;\n"
                        "        if (v[meio] < alvo) ini = meio + 1;\n"
                        "        else fim = meio - 1;\n"
                        "    }\n"
                        "    return -1;\n"
                        "}"
                    ),
                },
                {
                    "badge": "Arquitetura C",
                    "title": "Contrato TAD (.h vs .c) e Ponteiros Seguros",
                    "summary": "O .h expõe o tipo opaco e assinaturas públicas; o .c encapsula os detalhes internos e a alocação na Heap.",
                    "items": [
                        "Include guard (#ifndef X_H / #define X_H / #endif) evita redefinição.",
                        "Sempre testar ptr == NULL após malloc/calloc/realloc e fopen.",
                        "Usar free(ptr); ptr = NULL; para evitar dangling pointer.",
                        "Arquivos binários: fwrite/fread + fseek(fp, idx * sizeof(Reg), SEEK_SET).",
                    ],
                },
            ],
        },
        {
            "id": "ed-cs-listas-pilhas-filas",
            "tabLabel": "Listas, Pilhas & Filas",
            "title": "Referência Rápida: Estruturas Lineares Encadeadas e Circulares",
            "cards": [
                {
                    "badge": "Listas",
                    "title": "LSE, LDE, Circular e Sentinela",
                    "summary": "Vetores dão acesso O(1) por índice, mas inserção no início custa O(n). Listas encadeadas invertem esse compromisso.",
                    "items": [
                        "LSE sem cauda: inserir início O(1), inserir fim O(n), buscar O(n).",
                        "LDE com ant e prox: remoção de nó conhecido em O(1), custo de +1 ponteiro.",
                        "Nó cabeça/sentinela elimina if (head == NULL) na inserção/remoção.",
                        "Sempre guardar ant antes de dar free(atual) e religar ant->prox = atual->prox.",
                    ],
                    "code": (
                        "typedef struct No {\n"
                        "    int valor;\n"
                        "    struct No *prox;\n"
                        "} No;\n\n"
                        "No *inserir_inicio(No *head, int x) {\n"
                        "    No *novo = (No *) malloc(sizeof(No));\n"
                        "    if (novo == NULL) return head;\n"
                        "    novo->valor = x;\n"
                        "    novo->prox = head;\n"
                        "    return novo;\n"
                        "}"
                    ),
                },
                {
                    "badge": "LIFO & FIFO",
                    "title": "Pilha (Stack), Fila Circular e Deque",
                    "summary": "Pilha (LIFO): topo único para push/pop O(1). Fila (FIFO): frente remove e trás insere em O(1).",
                    "items": [
                        "Pilha estática: vazia se topo == -1; cheia se topo == CAP - 1.",
                        "Fila circular em vetor: prox = (idx + 1) % CAP evita deslocamento O(n).",
                        "Usos clássicos de Pilha: parênteses, RPN pós-fixa, call stack e DFS.",
                        "Usos clássicos de Fila: buffers IO, round-robin e busca em largura BFS.",
                    ],
                },
            ],
        },
    ]

    cs_nonlinear = [
        {
            "id": "ed-cs-hashing-arvores",
            "tabLabel": "Hash, ABB, AVL & Heap",
            "title": "Referência Rápida: Hashing e Árvores Binárias",
            "cards": [
                {
                    "badge": "Hashing",
                    "title": "Funções Hash, Colisões e Fator de Carga α = n / m",
                    "summary": "Busca esperada O(1) quando a função espalha uniformemente e α permanece controlado via rehash.",
                    "items": [
                        "Divisão: h(k) = k mod m (escolha m primo distante de potências de 2).",
                        "Encadeamento separado: α pode passar de 1; custo médio Θ(1 + α).",
                        "Sondagem linear h(k,i) = (h'(k) + i) mod m sofre clustering primário.",
                        "Remoção em endereçamento aberto exige tombstone (REMOVIDO), nunca VAZIO!",
                    ],
                },
                {
                    "badge": "Árvores & Heaps",
                    "title": "Percursos, ABB, Rotações AVL e Heap em Vetor",
                    "summary": "ABB mantém esq < raiz < dir; AVL garante |FB| <= 1 com altura Θ(log n); Heap implementa fila de prioridade.",
                    "items": [
                        "Pré-ordem (R-E-D) | Em-ordem (E-R-D -> ordenado na ABB) | Pós-ordem (E-D-R -> ideal para free).",
                        "Remoção ABB com 2 filhos: trocar pelo menor da subárvore direita (sucessor) ou maior da esquerda.",
                        "AVL: FB = h(E) - h(D). Mesmos sinais (++ / --) -> rotação simples (LL/RR). Sinais opostos -> dupla (LR/RL).",
                        "Heap em vetor base-0: pai=(i-1)/2, esq=2*i+1, dir=2*i+2; Build-Heap custa O(n).",
                    ],
                },
            ],
        },
        {
            "id": "ed-cs-ordenacao-grafos",
            "tabLabel": "Sort, Grafos & Compressão",
            "title": "Referência Rápida: Ordenação, Grafos e Compressão",
            "cards": [
                {
                    "badge": "Ordenação",
                    "title": "Comparativo de Estabilidade e Complexidade",
                    "summary": "Nenhum algoritmo baseado em comparações bate Ω(n log n) no caso geral; Counting/Radix fogem usando estrutura dos dígitos.",
                    "items": [
                        "Insertion Sort: O(n²) pior caso, O(n) quase ordenado, estável e in-place.",
                        "Merge Sort: Θ(n log n) sempre, estável, porém usa memória extra O(n).",
                        "Quicksort: O(n log n) médio, O(n²) pior caso (pivô extremo), in-place (pilha O(log n)).",
                        "Heapsort: O(n log n) pior caso, in-place O(1) auxiliar, não estável.",
                    ],
                },
                {
                    "badge": "Grafos & Huffman",
                    "title": "BFS, DFS, MST, Dijkstra e Codificação de Huffman",
                    "summary": "Matriz de adjacência usa Θ(V²) e testa aresta em O(1); Lista usa Θ(V + E) e brilha em grafos esparsos.",
                    "items": [
                        "BFS usa Fila e acha menor caminho em número de arestas (pesos unitários).",
                        "DFS usa Pilha/Recursão: detecta ciclos e gera ordenação topológica em DAG.",
                        "Dijkstra: caminho mínimo com pesos >= 0 | Prim & Kruskal: Árvore Geradora Mínima.",
                        "Huffman (guloso com Min-Heap): código de prefixo livre ótimo sem ambiguidade.",
                    ],
                },
            ],
        },
    ]
    return cs_linear, cs_nonlinear


def validate_module_counts(
    mod_key: str, data: dict[str, Any], expected_topics: int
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

    for q in sim["questions"]:
        assert 0 < q["points"] <= 10
        if q.get("type") in ("step_code", "code") and isinstance(q.get("tests"), list):
            q["tests"] = [
                {
                    "in": tc.get("in", tc.get("stdin", "")),
                    "out": tc.get("out", tc.get("stdout", "")),
                }
                for tc in q["tests"]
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
    m1 = mod_ed1_tad.build_module()
    m2 = mod_ed2_listas.build_module()
    m3 = mod_ed3_pilhas_filas.build_module()
    m4 = mod_ed4_hashing.build_module()
    m5 = mod_ed5_arvores.build_module()
    m6 = mod_ed6_ordenacao_grafos.build_module()

    specs = [
        ("ed-tad", m1, 15),
        ("ed-listas", m2, 16),
        ("ed-pilhas-filas", m3, 15),
        ("ed-hashing", m4, 15),
        ("ed-arvores", m5, 16),
        ("ed-ordenacao-grafos", m6, 16),
    ]
    for k, d, n in specs:
        validate_module_counts(k, d, n)

    cs1, cs2 = build_ed_cheatsheets()

    ed1 = {
        "subject": "ed",
        "front": "ed1",
        "modules": {
            "ed-tad": m1["topics"],
            "ed-listas": m2["topics"],
            "ed-pilhas-filas": m3["topics"],
        },
        "categoryExercises": {
            "ed-tad": m1["mcqs"],
            "ed-listas": m2["mcqs"],
            "ed-pilhas-filas": m3["mcqs"],
        },
        "certoErrado": m1["certo_errado"] + m2["certo_errado"] + m3["certo_errado"],
        "classical": m1["classical"] + m2["classical"] + m3["classical"],
        "simulados": [m1["simulado"], m2["simulado"], m3["simulado"]],
        "cheatsheet": cs1,
    }

    ed2 = {
        "subject": "ed",
        "front": "ed2",
        "modules": {
            "ed-hashing": m4["topics"],
            "ed-arvores": m5["topics"],
            "ed-ordenacao-grafos": m6["topics"],
        },
        "categoryExercises": {
            "ed-hashing": m4["mcqs"],
            "ed-arvores": m5["mcqs"],
            "ed-ordenacao-grafos": m6["mcqs"],
        },
        "certoErrado": m4["certo_errado"] + m5["certo_errado"] + m6["certo_errado"],
        "classical": m4["classical"] + m5["classical"] + m6["classical"],
        "simulados": [m4["simulado"], m5["simulado"], m6["simulado"]],
        "cheatsheet": cs2,
    }

    validate_unique_ids(ed1)
    validate_unique_ids(ed2)

    try:
        import jsonschema  # type: ignore

        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        jsonschema.validate(instance=ed1, schema=schema)
        jsonschema.validate(instance=ed2, schema=schema)
        print("jsonschema validation: PASS for ed1 & ed2")
    except ImportError:
        print("jsonschema not installed; structural assertions passed")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "ed1.json").write_text(
        json.dumps(ed1, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (OUT_DIR / "ed2.json").write_text(
        json.dumps(ed2, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    total_topics = sum(len(v) for v in ed1["modules"].values()) + sum(
        len(v) for v in ed2["modules"].values()
    )
    total_mcqs = sum(len(v) for v in ed1["categoryExercises"].values()) + sum(
        len(v) for v in ed2["categoryExercises"].values()
    )
    print(
        f"Generated ed1.json & ed2.json -> topics={total_topics}, mcqs={total_mcqs}, "
        f"ce={len(ed1['certoErrado']) + len(ed2['certoErrado'])}, "
        f"classical={len(ed1['classical']) + len(ed2['classical'])}, "
        f"simulados={len(ed1['simulados']) + len(ed2['simulados'])}, "
        f"cheatsheet={len(ed1['cheatsheet']) + len(ed2['cheatsheet'])}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
