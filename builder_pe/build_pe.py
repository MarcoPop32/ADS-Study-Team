"""Assembler and validator for PE (Probabilidade e Estatística) datasets: pe1.json and pe2.json."""

from __future__ import annotations

import json
import pathlib
import sys
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "web" / "public" / "data"
SCHEMA_PATH = ROOT / "schema.json"

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import mod_pe1_descritiva  # noqa: E402
import mod_pe2_probabilidade  # noqa: E402
import mod_pe3_discretas  # noqa: E402
import mod_pe4_continuas  # noqa: E402
import mod_pe5_amostragem_ic  # noqa: E402
import mod_pe6_testes_regressao  # noqa: E402


def build_pe_cheatsheets() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Build 4 PE Cheat Sheet panels (2 for pe1.json, 2 for pe2.json)."""
    cs_front1 = [
        {
            "id": "pe-cs-descritiva",
            "tabLabel": "Descritiva & Posição",
            "title": "Referência Rápida: Variáveis, Posição, Dispersão e Boxplot",
            "cards": [
                {
                    "badge": "Resumo Numérico",
                    "title": "Média, Mediana, Variância e Coeficiente de Variação",
                    "summary": "Combine posição central e dispersão antes de interpretar médias: outliers distorcem $\\bar{x}$ e $s$, mas preservam a mediana e o IQR.",
                    "items": [
                        "Média amostral: $\\bar{x} = \\frac{1}{n}\\sum x_i$; mediana ($Q_2$) divide o rol ao meio.",
                        "Variância amostral usa $n-1$ (correção de Bessel): $s^2 = \\frac{\\sum (x_i - \\bar{x})^2}{n-1}$.",
                        "Coeficiente de Variação: $CV = (s / \\bar{x}) \\times 100\\%$ permite comparar dispersões em unidades distintas.",
                        "Escore padronizado $z = (x - \\bar{x})/s$ mede distância em desvios-padrão.",
                    ],
                    "code": "42, 45, 48, 50, 44, 46, 51, 49, 43, 47, 138",
                },
                {
                    "badge": "Tukey & Boxplot",
                    "title": "Quartis, IQR e Regra de Outliers",
                    "summary": "O Boxplot resume 5 números (Mín, $Q_1$, $Q_2$, $Q_3$, Máx) e sinaliza pontos discrepantes sem depender de normalidade.",
                    "items": [
                        "Amplitude Interquartílica: $\\text{IQR} = Q_3 - Q_1$ (concentra os 50% centrais dos dados).",
                        "Cerca inferior: $Q_1 - 1{,}5 \\cdot \\text{IQR}$ | Cerca superior: $Q_3 + 1{,}5 \\cdot \\text{IQR}$.",
                        "Assimetria à direita (positiva): Média > Mediana > Moda (comum em latências e salários).",
                    ],
                },
            ],
        },
        {
            "id": "pe-cs-prob-discretas",
            "tabLabel": "Probabilidade & Discretas",
            "title": "Referência Rápida: Axiomas, Bayes, Binomial e Poisson",
            "cards": [
                {
                    "badge": "Probabilidade & Bayes",
                    "title": "Condicional, Independência e Inversão de Causas",
                    "summary": "Distinga eventos disjuntos ($P(A\\cap B)=0$) de eventos independentes ($P(A\\cap B)=P(A)P(B)$).",
                    "items": [
                        "Adição: $P(A \\cup B) = P(A) + P(B) - P(A \\cap B)$.",
                        "Condicional: $P(A \\mid B) = \\frac{P(A \\cap B)}{P(B)}$ para $P(B) > 0$.",
                        "Bayes: $P(H_i \\mid E) = \\frac{P(E \\mid H_i)P(H_i)}{\\sum_j P(E \\mid H_j)P(H_j)}$ (base de filtros anti-spam).",
                    ],
                },
                {
                    "badge": "Modelos Discretos",
                    "title": "Binomial, Geométrica, Hipergeométrica e Poisson",
                    "summary": "Identifique o mecanismo gerador: tentativas fixas com reposição (Binomial) × tempo até 1º sucesso (Geométrica) × taxa no intervalo (Poisson).",
                    "items": [
                        "Binomial($n, p$): $P(X=k)=\\binom{n}{k}p^k(1-p)^{n-k}$, com $E(X)=np$ e $\\text{Var}(X)=np(1-p)$.",
                        "Poisson($\\lambda$): $P(X=k)=\\frac{e^{-\\lambda}\\lambda^k}{k!}$, com $E(X)=\\text{Var}(X)=\\lambda$.",
                        "Transformação linear: $E(aX+b)=aE(X)+b$ e $\\text{Var}(aX+b)=a^2\\text{Var}(X)$.",
                    ],
                },
            ],
        },
    ]

    cs_front2 = [
        {
            "id": "pe-cs-continuas",
            "tabLabel": "Contínuas & Normal",
            "title": "Referência Rápida: Densidade, Exponencial, Normal Z e Student t",
            "cards": [
                {
                    "badge": "Modelos Contínuos",
                    "title": "FDP, Uniforme e Exponencial (Falta de Memória)",
                    "summary": "Em variáveis contínuas, probabilidades são integrais sob $f(x)$ e probabilidades pontuais são nulas ($P(X=c)=0$).",
                    "items": [
                        "Uniforme $U(a, b)$: $f(x) = \\frac{1}{b-a}$, $E(X)=\\frac{a+b}{2}$, $\\text{Var}(X)=\\frac{(b-a)^2}{12}$.",
                        "Exponencial($\\lambda$): $P(X \\le t) = 1 - e^{-\\lambda t}$, $E(X)=1/\\lambda$ (tempo entre chegadas Poisson).",
                        "Falta de memória: $P(X > s+t \\mid X > s) = P(X > t)$.",
                    ],
                },
                {
                    "badge": "Normal Padrão & Aproximações",
                    "title": "Padronização Z, Regra 68/95/99,7 e Correção de Continuidade",
                    "summary": "Qualquer $X \\sim N(\\mu, \\sigma^2)$ reduz-se à Normal Padrão $Z \\sim N(0,1)$ via $Z = (X-\\mu)/\\sigma$.",
                    "items": [
                        "Regra empírica: $\\pm 1\\sigma \\approx 68{,}27\\%$, $\\pm 2\\sigma \\approx 95{,}45\\%$, $\\pm 3\\sigma \\approx 99{,}73\\%$.",
                        "Pontos críticos bilaterais comuns: $90\\% \\to 1{,}645$; $95\\% \\to 1{,}96$; $99\\% \\to 2{,}576$.",
                        "Aproximação Binomial $\\to$ Normal: $np \\ge 5$ e $n(1-p) \\ge 5$ com correção $\\pm 0{,}5$.",
                    ],
                },
            ],
        },
        {
            "id": "pe-cs-inferencia-reg",
            "tabLabel": "IC, Testes & Regressão",
            "title": "Referência Rápida: TCL, Intervalos de Confiança, Testes e MQO",
            "cards": [
                {
                    "badge": "Estimação & Testes",
                    "title": "TCL, Intervalos de Confiança e Decisão via p-valor",
                    "summary": "O TCL garante que $\\bar{X} \\approx N(\\mu, \\sigma^2/n)$ para $n \\ge 30$; nos testes, rejeitamos $H_0$ quando $p\\text{-valor} \\le \\alpha$.",
                    "items": [
                        "IC média ($\\sigma$ conhecido): $\\bar{x} \\pm z_{\\alpha/2}\\frac{\\sigma}{\\sqrt{n}}$; desconhecido usa $t_{n-1;\\alpha/2}\\frac{s}{\\sqrt{n}}$.",
                        "IC proporção e tamanho amostral conservador ($p=0{,}5$): $n = \\lceil (z_{\\alpha/2}/E)^2 \\cdot 0{,}25 \\rceil$.",
                        "Erro Tipo I ($\\alpha$): rejeitar $H_0$ sendo ela verdadeira; Erro Tipo II ($\\beta$): não rejeitar $H_0$ falsa.",
                    ],
                    "code": "248, 255, 262, 241, 259, 253, 247, 266, 251, 258, 244, 260",
                },
                {
                    "badge": "Correlação & Regressão",
                    "title": "Pearson (r), Mínimos Quadrados e R²",
                    "summary": "Pearson mede força linear ($-1 \\le r \\le 1$), mas correlação não prova causalidade; MQO minimiza a soma dos quadrados dos resíduos.",
                    "items": [
                        "Inclinação MQO: $\\hat{\\beta} = \\frac{\\sum (x_i - \\bar{x})(y_i - \\bar{y})}{\\sum (x_i - \\bar{x})^2} = r \\frac{s_y}{s_x}$; intercepto $\\hat{\\alpha} = \\bar{y} - \\hat{\\beta}\\bar{x}$.",
                        "Coeficiente de determinação: $R^2 = r^2$ indica o % da variação de $Y$ explicado por $X$.",
                    ],
                },
            ],
        },
    ]
    return cs_front1, cs_front2


def extract_module(mod: Any) -> dict[str, Any]:
    if hasattr(mod, "build_module"):
        return mod.build_module()
    attrs = dir(mod)
    def find_attr(prefix: str) -> Any:
        matches = [a for a in attrs if a.startswith(prefix)]
        if not matches:
            raise AttributeError(f"{mod.__name__} missing {prefix}*")
        return getattr(mod, matches[0])

    return {
        "topics": find_attr("TOPICS_"),
        "mcqs": find_attr("MCQS_"),
        "certo_errado": find_attr("CE_"),
        "classical": find_attr("CLASSICAL_"),
        "simulado": find_attr("SIMULADO_"),
    }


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
    for t in data["topics"]:
        assert t.get("language") == "math", f"{t['id']}: language must be 'math'"
        assert t.get("pdfRef"), f"{t['id']}: missing pdfRef"
        assert len(t.get("logicSteps", [])) >= 3, f"{t['id']}: needs >= 3 logicSteps"
        assert t.get("memoryDiagram", {}).get("cells"), f"{t['id']}: missing memoryDiagram.cells"
        tracers = t.get("tracers", [])
        assert tracers and len(tracers[0].get("steps", [])) >= 3, f"{t['id']}: tracer needs >= 3 steps"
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
    m1 = extract_module(mod_pe1_descritiva)
    m2 = extract_module(mod_pe2_probabilidade)
    m3 = extract_module(mod_pe3_discretas)
    m4 = extract_module(mod_pe4_continuas)
    m5 = extract_module(mod_pe5_amostragem_ic)
    m6 = extract_module(mod_pe6_testes_regressao)

    specs = [
        ("pe-descritiva", m1, 15),
        ("pe-probabilidade", m2, 15),
        ("pe-discretas", m3, 15),
        ("pe-continuas", m4, 15),
        ("pe-amostragem-ic", m5, 15),
        ("pe-testes-regressao", m6, 15),
    ]
    for k, d, n in specs:
        validate_module_counts(k, d, n)

    cs1, cs2 = build_pe_cheatsheets()

    pe1 = {
        "subject": "pe",
        "front": "pe1",
        "modules": {
            "pe-descritiva": m1["topics"],
            "pe-probabilidade": m2["topics"],
            "pe-discretas": m3["topics"],
        },
        "categoryExercises": {
            "pe-descritiva": m1["mcqs"],
            "pe-probabilidade": m2["mcqs"],
            "pe-discretas": m3["mcqs"],
        },
        "certoErrado": m1["certo_errado"] + m2["certo_errado"] + m3["certo_errado"],
        "classical": m1["classical"] + m2["classical"] + m3["classical"],
        "simulados": [m1["simulado"], m2["simulado"], m3["simulado"]],
        "cheatsheet": cs1,
    }

    pe2 = {
        "subject": "pe",
        "front": "pe2",
        "modules": {
            "pe-continuas": m4["topics"],
            "pe-amostragem-ic": m5["topics"],
            "pe-testes-regressao": m6["topics"],
        },
        "categoryExercises": {
            "pe-continuas": m4["mcqs"],
            "pe-amostragem-ic": m5["mcqs"],
            "pe-testes-regressao": m6["mcqs"],
        },
        "certoErrado": m4["certo_errado"] + m5["certo_errado"] + m6["certo_errado"],
        "classical": m4["classical"] + m5["classical"] + m6["classical"],
        "simulados": [m4["simulado"], m5["simulado"], m6["simulado"]],
        "cheatsheet": cs2,
    }

    validate_unique_ids(pe1)
    validate_unique_ids(pe2)

    try:
        import jsonschema  # type: ignore

        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        jsonschema.validate(instance=pe1, schema=schema)
        jsonschema.validate(instance=pe2, schema=schema)
        print("jsonschema validation: PASS for pe1 & pe2")
    except ImportError:
        print("jsonschema not installed; structural assertions passed")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "pe1.json").write_text(
        json.dumps(pe1, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (OUT_DIR / "pe2.json").write_text(
        json.dumps(pe2, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    total_topics = sum(len(v) for v in pe1["modules"].values()) + sum(
        len(v) for v in pe2["modules"].values()
    )
    total_mcqs = sum(len(v) for v in pe1["categoryExercises"].values()) + sum(
        len(v) for v in pe2["categoryExercises"].values()
    )
    calc_count = sum(
        1
        for sim in pe1["simulados"] + pe2["simulados"]
        for q in sim["questions"]
        if q.get("type") == "calc" and isinstance(q.get("numericAnswer"), (int, float))
    )
    print(
        f"Generated pe1.json & pe2.json -> topics={total_topics}, mcqs={total_mcqs}, "
        f"ce={len(pe1['certoErrado']) + len(pe2['certoErrado'])}, "
        f"classical={len(pe1['classical']) + len(pe2['classical'])}, "
        f"simulados={len(pe1['simulados']) + len(pe2['simulados'])}, "
        f"calcQuestions={calc_count}, cheatsheet={len(pe1['cheatsheet']) + len(pe2['cheatsheet'])}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
