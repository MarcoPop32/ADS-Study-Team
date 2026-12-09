"""Builder para Guia Interativo — Fundamentos da Computação v2.

Replica fielmente o site base de FC, adiciona:
- Nova aba "7–8. Software, Org. & Redes" (FC 2: Aulas 11 e 12 + 2 simuladores + 12 exercícios exclusivos)
- Nova aba "Resumo Geral" (8 módulos resumidos + filtros + busca + PDF)
- Banco de dados de 50 questões (questions-db.json + fallback embutido)
- Motor de Simulado rotativo com 10 questões novas a cada clique em "Refazer Simulado"
- Melhorias visuais/UX (barra de progresso de leitura, A−/A+, zero overflow em 700px, Dark Mode completo)
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FC_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FC_DIR))

import fc2_content
import fc_questions_db
import fc_summary

MODULE_NAME_TO_ID = {
    "1. Repercussões Sociais": "mod1",
    "2. Ética Baseada em Caráter": "mod2",
    "3. Bits e Armazenamentos": "mod3",
    "4. Portas Lógicas e Memória": "mod4",
    "5. Hardware, CPU e Placa-Mãe": "mod5",
    "6. Armazenamentos em Massa": "mod6",
    "7. Software & Org. Computadores": "mod7",
    "8. Redes e Internet": "mod8",
}


def extract_original_questions(base_html: str) -> list[dict]:
    """Extract and normalize the 30 original questions from base_original.html DATA.questions."""
    m = re.search(
        r'"questions":\s*(\[\s*\{.*?\}\s*\])\s*,\s*"reviewQa":',
        base_html,
        flags=re.DOTALL,
    )
    if not m:
        raise ValueError("Could not locate DATA.questions in base_original.html")
    raw_list = json.loads(m.group(1))
    if len(raw_list) != 30:
        raise ValueError(f"Expected 30 original questions, got {len(raw_list)}")

    normalized: list[dict] = []
    for idx, q in enumerate(raw_list, start=1):
        stem = re.sub(r"^\s*\d+\.\s*", "", q["stem"]).strip()
        mod_name = q["module"]
        normalized.append(
            {
                "id": f"db-{idx:02d}",
                "module": mod_name,
                "moduleId": MODULE_NAME_TO_ID[mod_name],
                "slideRef": q["slideRef"],
                "stem": stem,
                "options": q["options"],
                "correct": q["correct"],
                "explanations": q["explanations"],
            }
        )
    return normalized


def build_validated_questions_db(orig_questions: list[dict]) -> list[dict]:
    """Combine 30 original + 20 extra questions and strictly validate the 50-question DB."""
    db = list(orig_questions) + list(fc_questions_db.EXTRA_DB_QUESTIONS)
    if len(db) != 50:
        raise ValueError(f"Expected exactly 50 DB questions, got {len(db)}")

    seen_ids: set[str] = set()
    seen_stems: set[str] = set()
    fc2_stems = {q["stem"].strip().lower() for q in fc2_content.FC2_EXERCISES}
    mod_counts: dict[str, int] = {}

    for q in db:
        qid = q["id"]
        if qid in seen_ids:
            raise ValueError(f"Duplicate DB id: {qid}")
        seen_ids.add(qid)
        st_key = q["stem"].strip().lower()
        if st_key in seen_stems:
            raise ValueError(f"Duplicate DB stem in {qid}")
        if st_key in fc2_stems:
            raise ValueError(f"DB question {qid} duplicates FC2 exclusive exercise stem")
        seen_stems.add(st_key)
        if len(q["options"]) != 5 or len(q["explanations"]) != 5:
            raise ValueError(f"{qid} must have 5 options and 5 explanations")
        if not (0 <= q["correct"] <= 4):
            raise ValueError(f"{qid} invalid correct index {q['correct']}")
        mod_counts[q["moduleId"]] = mod_counts.get(q["moduleId"], 0) + 1

    for mid in [f"mod{i}" for i in range(1, 9)]:
        if mod_counts.get(mid, 0) == 0:
            raise ValueError(f"Missing questions for {mid} in 50-question DB")

    return db


def validate_fc2_exercises() -> None:
    """Validate the 12 exclusive FC 2 exercises."""
    exs = fc2_content.FC2_EXERCISES
    if len(exs) != 12:
        raise ValueError(f"Expected 12 exclusive FC2 exercises, got {len(exs)}")
    seen_ids: set[str] = set()
    for q in exs:
        if q["id"] in seen_ids:
            raise ValueError(f"Duplicate FC2 exercise id: {q['id']}")
        seen_ids.add(q["id"])
        if len(q["options"]) != 5 or len(q["explanations"]) != 5:
            raise ValueError(f"{q['id']} must have 5 options and 5 explanations")
        if not (0 <= q["correct"] <= 4):
            raise ValueError(f"{q['id']} invalid correct index")


EXTRA_CSS = """
:root {
    --fc2: #059669;
    --fc2-bg: #ecfdf5;
    --fc2-border: #a7f3d0;
    --resumo: #0284c7;
    --resumo-bg: #f0f9ff;
    --resumo-border: #bae6fd;
    --fc-font-scale: 1;
}

/* Barra de Progresso de Leitura + A-/A+ + Overflow 0px em Grid (700px Google Sites) */
html, body { max-width: 100%; overflow-x: hidden; }
.read-progress-track {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 3px;
    background: transparent;
    pointer-events: none;
}
.read-progress-bar {
    height: 100%;
    width: 0%;
    background: linear-gradient(90deg, #2563eb, #059669, #0284c7);
    transition: width 0.12s linear;
}
.container {
    font-size: calc(15px * var(--fc-font-scale));
    width: 100%;
    max-width: 1280px;
}
.topbar, .container, .view-panel, .banner, .hero, .reorder-card, .sandbox-card, .topic-card, .sum-card, .q-card {
    max-width: 100%;
    min-width: 0;
}
.container > *,
.sum-card > *,
.flow-step > *,
.gate-grid > *,
.media-grid > *,
.tracer-nodes > *,
.home-gallery-strip > *,
.sum-grid > *,
.topic-card > *,
.sandbox-card > *,
.sandbox-card > div > * {
    min-width: 0;
    max-width: 100%;
}
.table-wrap { width: 100%; max-width: 100%; overflow-x: auto; }
.diagram-card { max-width: 100%; overflow-x: auto; }
.tech-svg { width: 100%; max-width: 100%; height: auto; }
@media (max-width: 760px) {
    .topbar-inner { padding: 10px 12px; gap: 8px; }
    .search-input { width: 100%; max-width: 240px; }
    .container { padding: 16px 12px 64px; }
    .sum-grid, .flow-steps, .gate-grid { grid-template-columns: 1fr !important; }
    .hero-stats { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; max-width: 100%; }
    .hero { padding: 20px 16px; }
    .topic-card, .sandbox-card, .banner, .reorder-card, .sum-card, .q-card { padding: 16px; }
}
.font-btn {
    padding: 5px 9px;
    border-radius: 8px;
    border: 1px solid var(--border-strong);
    background: var(--surface);
    color: var(--text);
    font-size: 12px;
    font-weight: 700;
    cursor: pointer;
    transition: all 0.15s;
}
.font-btn:hover { background: var(--surface-alt); }

.nav-tab.active[data-view="fc2"] { background: var(--fc2); color: #fff; box-shadow: 0 2px 6px rgba(5, 150, 105, 0.28); }
.nav-tab.active[data-view="resumo"] { background: var(--resumo); color: #fff; box-shadow: 0 2px 6px rgba(2, 132, 199, 0.28); }
.flow-step.s-fc2 { border-left: 4px solid var(--fc2); }
.flow-step.s-resumo { border-left: 4px solid var(--resumo); }

body.dark-mode {
    --fc2: #34d399;
    --fc2-bg: rgba(16, 185, 129, 0.16);
    --fc2-border: rgba(52, 211, 153, 0.4);
    --resumo: #38bdf8;
    --resumo-bg: rgba(14, 165, 233, 0.16);
    --resumo-border: rgba(56, 189, 248, 0.4);
}
body.dark-mode .nav-tab.active[data-view="fc2"] { background: #059669; color: #fff; }
body.dark-mode .nav-tab.active[data-view="resumo"] { background: #0284c7; color: #fff; }

/* Badges e Cartões de Resumo & Simulado Rotativo */
.sum-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 16px;
}
.sum-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 18px 20px;
    box-shadow: var(--shadow-sm);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 12px;
    transition: transform 0.16s ease, box-shadow 0.16s ease;
}
.sum-card:hover { transform: translateY(-2px); box-shadow: var(--shadow); }
.sum-bullets { padding-left: 18px; margin: 6px 0; font-size: 13.7px; color: var(--text-muted); }
.sum-bullets li { margin-bottom: 6px; }

.sim-status-bar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-top: 12px;
    padding: 11px 14px;
    background: var(--surface-alt);
    border: 1px solid var(--border);
    border-radius: 10px;
    font-size: 13px;
}
.sim-prog-track {
    width: 100%;
    height: 8px;
    background: var(--border);
    border-radius: 999px;
    overflow: hidden;
    margin-top: 10px;
}
.sim-prog-fill {
    height: 100%;
    width: 0%;
    background: linear-gradient(90deg, var(--quiz), #f59e0b, var(--ok));
    transition: width 0.25s ease;
}
.btn-refresh-sim {
    background: linear-gradient(135deg, #be123c, #e11d48);
    color: #fff;
    border: none;
    padding: 9px 16px;
    border-radius: 9px;
    font-weight: 700;
    font-size: 13.5px;
    cursor: pointer;
    box-shadow: 0 3px 10px rgba(190, 18, 60, 0.25);
    transition: transform 0.14s, filter 0.14s;
}
.btn-refresh-sim:hover { transform: translateY(-1px); filter: brightness(1.06); }

.osi-layer-btn {
    width: 100%;
    text-align: left;
    padding: 8px 12px;
    border: 1px solid var(--border-strong);
    border-radius: 8px;
    background: var(--surface);
    color: var(--text);
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    transition: all 0.14s;
}
.osi-layer-btn:hover { background: var(--surface-alt); }
.osi-layer-btn.active {
    background: var(--fc2-bg);
    border-color: var(--fc2);
    color: var(--fc2);
}

@keyframes packetPulse {
    0%, 100% { transform: translateX(0); opacity: 0.75; }
    50% { transform: translateX(8px); opacity: 1; }
}
.anim-flow { display: inline-block; animation: packetPulse 1.4s ease-in-out infinite; }

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
        scroll-behavior: auto !important;
    }
}
"""

SECTION_FC2_HTML = """
    <!-- VIEW: MÓDULOS 7 & 8 (FC 2: SOFTWARE, ORG. COMPUTADORES & REDES) -->
    <section id="view-fc2" class="view-panel">
        <div class="banner" style="border-left:5px solid var(--fc2);">
            <h2>Módulos 7 e 8 (FC 2) — Software, Organização de Computadores &amp; Redes</h2>
            <p>Conteúdo integral dos novos materiais da pasta <strong>FC 2</strong> (Aulas 11 e 12): classificação de software, Sistemas Operacionais (Time-sharing &amp; GUI), Linguagens &amp; Tradutores, Utilitários &amp; Aplicativos, Arquitetura de von Neumann (RISC/CISC, IPS/FLOPS), Modelos OSI (7 camadas) vs. TCP/IP, Topologias, LAN/MAN/WAN e Modos de Transmissão.</p>
            <div class="quick-jump">
                <button type="button" class="jump-chip" data-scroll-card="card-m7-1">7.1 Software, SO &amp; GUI</button>
                <button type="button" class="jump-chip" data-scroll-card="card-m7-2">7.2 Linguagens &amp; Tradutores</button>
                <button type="button" class="jump-chip" data-scroll-card="card-m7-3">7.3 Utilitários &amp; Aplicativos</button>
                <button type="button" class="jump-chip" data-scroll-card="card-m7-4">7.4 von Neumann, RISC/CISC</button>
                <button type="button" class="jump-chip" data-scroll-card="card-m8-1">8.1 Comunicação &amp; OSI (7)</button>
                <button type="button" class="jump-chip" data-scroll-card="card-m8-2">8.2 TCP/IP vs. OSI</button>
                <button type="button" class="jump-chip" data-scroll-card="card-m8-3">8.3 Topologias &amp; LAN/MAN/WAN</button>
                <button type="button" class="jump-chip" data-scroll-card="card-m8-4">8.4 Modos de Transmissão</button>
                <button type="button" class="jump-chip" data-scroll-card="fc2-exercises-anchor" style="border-color:var(--fc2); color:var(--fc2); font-weight:700;">Exercícios Exclusivos FC 2 (12)</button>
            </div>
        </div>

        <!-- Simulador 7: Tradutores, RISC/CISC & Escalas FLOPS/IPS -->
        <div class="sandbox-card" style="border-color:var(--fc2-border);">
            <h3 style="font-size:16.5px; margin-bottom:4px;">Simulador 7 — Tradutores (Slide 19), RISC vs. CISC &amp; Escala FLOPS</h3>
            <p style="font-size:13.2px; color:var(--text-muted);">Compare ao vivo os 3 tradutores da Aula 11, alterne entre filosofias de CPU (RISC vs. CISC) ou explore as potências FLOPS dos supercomputadores:</p>
            <div class="pill-row" id="fc2-sw-pills">
                <button type="button" class="pill-btn active" data-fc2-sw="interpretador">Tradutor: Interpretador</button>
                <button type="button" class="pill-btn" data-fc2-sw="compilador">Tradutor: Compilador</button>
                <button type="button" class="pill-btn" data-fc2-sw="montador">Tradutor: Montador</button>
                <button type="button" class="pill-btn" data-fc2-sw="risc">CPU: RISC (ARM / PowerPC)</button>
                <button type="button" class="pill-btn" data-fc2-sw="cisc">CPU: CISC (Intel / AMD)</button>
                <button type="button" class="pill-btn" data-fc2-sw="flops">Escala IPS &amp; FLOPS (10³..10¹⁵)</button>
            </div>
            <div id="fc2-sw-output" style="background:var(--surface); border:1px solid var(--border); border-radius:10px; padding:14px; font-size:13.6px;"></div>
        </div>

        <!-- Simulador 8: Pilha OSI <-> TCP/IP, Topologias & Modos de Transmissão -->
        <div class="sandbox-card" style="border-color:var(--fc2-border);">
            <h3 style="font-size:16.5px; margin-bottom:4px;">Simulador 8 — Inspetor Interativo OSI (7 Camadas) ↔ TCP/IP &amp; Modos de Transmissão</h3>
            <p style="font-size:13.2px; color:var(--text-muted);">Clique em qualquer camada OSI para ver o que ela faz e qual camada equivalente assume no TCP/IP, ou teste os 3 modos de transmissão:</p>
            <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:14px; margin-top:8px;">
                <div id="fc2-osi-stack" style="display:flex; flex-direction:column; gap:5px;"></div>
                <div style="display:flex; flex-direction:column; gap:10px;">
                    <div id="fc2-osi-detail" style="background:var(--surface); border:1px solid var(--border); border-radius:10px; padding:14px; font-size:13.5px;"></div>
                    <div style="background:var(--surface); border:1px solid var(--border); border-radius:10px; padding:14px;">
                        <div style="font-size:12.5px; font-weight:700; margin-bottom:6px; color:var(--text-soft);">MODO DE TRANSMISSÃO (SLIDES 13–15):</div>
                        <div class="pill-row" id="fc2-mode-pills" style="margin:0 0 8px 0;">
                            <button type="button" class="pill-btn active" data-fc2-mode="simplex">Simplex</button>
                            <button type="button" class="pill-btn" data-fc2-mode="half">Half-duplex</button>
                            <button type="button" class="pill-btn" data-fc2-mode="full">Full-duplex</button>
                        </div>
                        <div id="fc2-mode-output" style="font-size:13.4px;"></div>
                    </div>
                </div>
            </div>
        </div>

        <div id="content-mod7"></div>
        <div id="content-mod8"></div>

        <!-- Exercícios Exclusivos de FC 2 -->
        <div id="fc2-exercises-anchor" class="banner" style="margin-top:28px; border-left:5px solid var(--fc2);">
            <div style="display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:12px;">
                <div>
                    <h2>Exercícios Novos — Exclusivos dos Assuntos de FC 2 (12 Questões)</h2>
                    <p>Questões comentadas alternativa por alternativa cobrindo exclusivamente Software, SO, Tradutores, Organização de Computadores (von Neumann/RISC/CISC) e Redes/Internet.</p>
                </div>
                <div style="display:flex; flex-wrap:wrap; gap:8px; align-items:center;">
                    <span class="progress-pill" style="font-size:13px;"><strong id="fc2-ex-score">0 / 12 acertos</strong> (<span id="fc2-ex-count">0</span> respondidas)</span>
                    <button type="button" class="btn btn-outline" id="btn-fc2-reveal">Ver Gabaritos FC 2</button>
                    <button type="button" class="btn btn-outline" id="btn-fc2-reset">Reiniciar FC 2</button>
                </div>
            </div>
            <div class="pill-row" id="fc2-ex-filter-pills" style="margin-top:12px; margin-bottom:0;">
                <button type="button" class="pill-btn active" data-fc2-filter="Todos">Todas (12)</button>
                <button type="button" class="pill-btn" data-fc2-filter="Software & Tradutores">Software &amp; Tradutores (4)</button>
                <button type="button" class="pill-btn" data-fc2-filter="Org. Computadores & CPU">Org. Computadores &amp; CPU (4)</button>
                <button type="button" class="pill-btn" data-fc2-filter="Redes & Internet">Redes &amp; Internet (4)</button>
            </div>
        </div>
        <div id="fc2-ex-list"></div>
    </section>

    <!-- VIEW: RESUMO GERAL DE TODOS OS 8 MÓDULOS -->
    <section id="view-resumo" class="view-panel">
        <div class="banner" style="border-left:5px solid var(--resumo);">
            <div style="display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:12px;">
                <div>
                    <h2>Resumo Geral — Todos os 8 Módulos de Fundamentos da Computação</h2>
                    <p>Fichas de revisão expressa reunindo definições-chave, tabelas comparativas e a pegadinha nº 1 de prova de todo o curso (Módulos 1 a 6 originais + Módulos 7 e 8 de FC 2).</p>
                </div>
                <div style="display:flex; flex-wrap:wrap; gap:8px; align-items:center;">
                    <button type="button" class="btn btn-outline" id="btn-resumo-print">🖨️ Imprimir / Salvar PDF</button>
                </div>
            </div>
            <div style="display:flex; flex-wrap:wrap; gap:10px; align-items:center; margin-top:12px;">
                <input type="search" id="resumo-search" class="search-input" style="width:280px;" placeholder="Filtrar no resumo (ex: RISC, OSI, UEFI, Flash)...">
                <div class="pill-row" id="resumo-filter-pills" style="margin:0;">
                    <button type="button" class="pill-btn active" data-resumo-filter="all">Todos os 8 Módulos</button>
                    <button type="button" class="pill-btn" data-resumo-filter="etica">1–2. Ética</button>
                    <button type="button" class="pill-btn" data-resumo-filter="logica">3–4. Bits &amp; Portas</button>
                    <button type="button" class="pill-btn" data-resumo-filter="hardware">5. Hardware</button>
                    <button type="button" class="pill-btn" data-resumo-filter="massa">6. Massa</button>
                    <button type="button" class="pill-btn" data-resumo-filter="fc2">7–8. FC 2 (Software &amp; Redes)</button>
                </div>
            </div>
        </div>
        <div id="resumo-grid" class="sum-grid"></div>
    </section>
"""

SECTION_QUESTOES_HTML = """    <!-- VIEW: SIMULADO ROTATIVO COM BANCO DE 50 QUESTÕES (10 POR VEZ) -->
    <section id="view-questoes" class="view-panel">
        <div class="banner" style="border-left:5px solid var(--quiz);">
            <div style="display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:12px;">
                <div>
                    <h2>Simulado Geral Rotativo — 10 Questões Sorteadas do Banco de 50</h2>
                    <p>Cada rodada sorteia <strong>10 questões</strong> cobrindo todos os 8 módulos do site a partir do banco de <strong>50 questões</strong> (<code>questions-db.json</code>). Ao clicar em <strong>Refazer Simulado</strong>, novas 10 questões são carregadas sem repetição até percorrer o banco inteiro!</p>
                </div>
                <div style="display:flex; flex-wrap:wrap; gap:8px; align-items:center;">
                    <button type="button" class="btn-refresh-sim" id="btn-sim-new-10">🔄 Refazer Simulado (10 Novas Questões)</button>
                    <button type="button" class="btn btn-outline" id="btn-reveal-all-q">Ver Gabaritos desta Rodada</button>
                </div>
            </div>

            <div class="sim-status-bar">
                <div style="display:flex; flex-wrap:wrap; gap:12px; align-items:center;">
                    <span><strong id="fc-q-score">0 / 10 acertos (0%)</strong> • <span id="fc-q-count">0</span>/10 respondidas</span>
                    <span id="sim-cycle-badge" class="old-pos" style="font-weight:700; color:var(--quiz);">Banco: 50 questões • Rodada #1 • Vistas: 10/50</span>
                </div>
                <div style="display:flex; flex-wrap:wrap; gap:8px; align-items:center;">
                    <span id="sim-timer-display" class="mono" style="font-weight:700; font-size:13px;">⏱ 00:00</span>
                    <button type="button" class="btn btn-outline" id="btn-sim-timer" style="padding:5px 10px; font-size:12px;">Iniciar Timer</button>
                </div>
            </div>
            <div class="sim-prog-track"><div id="sim-prog-fill" class="sim-prog-fill"></div></div>

            <div class="pill-row" id="q-filter-pills" style="margin-top:12px; margin-bottom:0;">
                <button type="button" class="pill-btn active" data-q-mode="all">Todas da Rodada (10)</button>
                <button type="button" class="pill-btn" data-q-mode="wrong">Somente Erradas</button>
                <button type="button" class="pill-btn" data-q-mode="pending">Pendentes</button>
            </div>
        </div>

        <div id="fc-questions-list"></div>

        <div class="banner" style="margin-top:28px; border-left:5px solid var(--etica);">
            <h2>Bônus: As 16 Perguntas Discursivas dos Slides "Perguntas" da Pasta FC (Respondidas)</h2>
            <p>Clique em qualquer pergunta dos slides de revisão da aula para abrir a resposta modelo direta.</p>
        </div>
        <div id="fc-review-qa-list"></div>
    </section>"""

NEW_RUNTIME_JS = r"""
    /* === Controles A-/A+ e Barra de Leitura === */
    const FONT_KEY = "guia_fc_font_v1";
    let fontScale = 1;
    function applyFontScale(s) {
        fontScale = Math.max(0.88, Math.min(1.24, Math.round(s * 100) / 100));
        document.documentElement.style.setProperty("--fc-font-scale", String(fontScale));
    }
    try {
        const fsSaved = parseFloat(localStorage.getItem(FONT_KEY));
        if (!isNaN(fsSaved)) applyFontScale(fsSaved);
    } catch (e) {}

    window.addEventListener("scroll", function() {
        const bar = document.getElementById("read-progress-bar");
        if (!bar) return;
        const doc = document.documentElement;
        const max = doc.scrollHeight - window.innerHeight;
        const pct = max > 0 ? Math.min(100, Math.max(0, (window.scrollY / max) * 100)) : 0;
        bar.style.width = pct + "%";
    }, { passive: true });

    /* === Simuladores FC 2 (Módulos 7 e 8) === */
    let curFc2Sw = "interpretador";
    const fc2SwSpecs = {
        interpretador: {
            title: "Interpretador — Execução Linha a Linha (Slide 16 e 19/37)",
            badge: "Desempenho: Menor • Saída: Nenhuma",
            rows: [
                ["Nº de instruções", "1 instrução por vez (lê → traduz → executa na hora)"],
                ["Entrada → Saída", "Arquivo Fonte → Executa diretamente (não gera arquivo de saída)"],
                ["Erros de sintaxe/execução", "Apontados NA HORA durante a execução"],
                ["Exemplos dos slides", "Visual Basic, Python, PHP, JavaScript, algumas máquinas Java"]
            ]
        },
        compilador: {
            title: "Compilador — Tradução Completa para Objeto (Slide 17 e 19/37)",
            badge: "Desempenho: Melhor • Gera Objeto (.class)",
            rows: [
                ["Nº de instruções", "Lê TODAS as instruções do código-fonte antes de executar"],
                ["Entrada → Saída", "Arquivo Fonte (.java) → Arquivo Objeto (.class)"],
                ["Erros de sintaxe/execução", "Erro de sintaxe na saída; erro de execução ao executar"],
                ["Dependência (Slide 19)", "Relacionado ao Montador para produzir o executável final"]
            ]
        },
        montador: {
            title: "Montador — Anexo de Bibliotecas e Executável (Slide 18 e 19/37)",
            badge: "Desempenho: Melhor • Gera Executável (.jar)",
            rows: [
                ["Nº de instruções", "Processa todas as instruções já compiladas"],
                ["Entrada → Saída", "Arquivo Objeto → Anexa bibliotecas → Executável (.jar)"],
                ["Erros de execução", "Manifestam-se no executável final"],
                ["Dependência (Slide 19)", "Depende do Compilador que gerou o arquivo objeto"]
            ]
        },
        risc: {
            title: "RISC — Reduced Instruction Set Computer (Slide 33/37)",
            badge: "Ex.: IBM PowerPC e ARM",
            rows: [
                ["Conjunto de instruções", "Reduzido ao mínimo possível; cada instrução é muito otimizada"],
                ["Custo e velocidade", "CPUs historicamente mais caras, porém mais rápidas"],
                ["Tamanho dos programas", "Programas MAIS EXTENSOS (precisam de mais passos simples)"],
                ["Exemplos oficiais", "IBM PowerPC e ARM (smartphones, Apple Silicon, embarcados)"]
            ]
        },
        cisc: {
            title: "CISC — Complex Instruction Set Computer (Slide 34/37)",
            badge: "Ex.: Família Intel, Pentium, AMD",
            rows: [
                ["Conjunto de instruções", "Amplo conjunto com instruções complexas (redundância)"],
                ["Custo e eficiência", "CPUs mais baratas (nos slides: menos eficiente antes, hoje superado)"],
                ["Tamanho dos programas", "Programas MENORES (uma instrução faz mais trabalho)"],
                ["Exemplos oficiais", "Família Intel, Pentium, AMD"]
            ]
        },
        flops: {
            title: "Métricas IPS & FLOPS — Do Intel 8080 ao IBM Sequoia (Slides 35–36/37)",
            badge: "kilo 10³ → peta 10¹⁵",
            rows: [
                ["IPS (Instructions/s)", "Intel 8080 (1974): 0,333 MIPS → Intel Core i7 EE (2011): 177.730 MIPS"],
                ["FLOPS (Ponto-flutuante/s)", "Unidade mais moderna e significativa que IPS (MFLOPS, GFLOPS, TFLOPS)"],
                ["Tabela de Potências", "kilo 10³ | mega 10⁶ | giga 10⁹ | tera 10¹² | peta 10¹⁵"],
                ["Marcos históricos", "Calculadora (1976): 10 FLOPS → ASCI Red (1996): >1 tera → Sequoia (2012): >16 peta"]
            ]
        }
    };
    function renderFc2SwLab() {
        const el = document.getElementById("fc2-sw-output");
        if (!el) return;
        const spec = fc2SwSpecs[curFc2Sw];
        let trs = "";
        for (let i = 0; i < spec.rows.length; i++) {
            trs += "<tr><td style='width:32%;'><strong>" + esc(spec.rows[i][0]) + "</strong></td><td>" + esc(spec.rows[i][1]) + "</td></tr>";
        }
        el.innerHTML =
            '<div style="display:flex; flex-wrap:wrap; justify-content:space-between; gap:8px; margin-bottom:8px;">' +
                '<strong style="font-size:14.8px;">' + esc(spec.title) + '</strong>' +
                '<span class="old-pos" style="font-weight:700; color:var(--fc2);">' + esc(spec.badge) + '</span>' +
            '</div>' +
            '<div class="table-wrap" style="margin:0;"><table class="data-table"><tbody>' + trs + '</tbody></table></div>';
    }

    let curOsiIdx = 0;
    const osiLayers = [
        { num: 7, name: "Aplicação", osiDesc: "Aplicativo propriamente dito usado pelo usuário (ex.: browser, ERP).", tcpip: "Aplicação", ex: "HTTP, navegação Web, sistemas ERP" },
        { num: 6, name: "Apresentação", osiDesc: "Criptografia, compressão e tradução/codificação de caracteres.", tcpip: "Aplicação (absorvida)", ex: "Compressão de dados, cifragem, formatação" },
        { num: 5, name: "Sessão", osiDesc: "Gerencia conexão, autenticação e tipo de comunicação.", tcpip: "Aplicação (absorvida)", ex: "Abertura e manutenção de sessão autenticada" },
        { num: 4, name: "Transporte", osiDesc: "Qualidade de Serviço (QoS), sequenciamento e entrega ponta a ponta.", tcpip: "Transporte (TCP)", ex: "Host-a-host QoS de transporte (TCP)" },
        { num: 3, name: "Rede", osiDesc: "Roteamento entre múltiplas redes e endereçamento lógico (IP).", tcpip: "Internet (IP)", ex: "Inter-redes ou Internet (IP)" },
        { num: 2, name: "Enlace", osiDesc: "Controle de fluxo e correção de erros entre máquinas adjacentes.", tcpip: "Acesso à rede", ex: "Quadro local, detecção/correção de erros" },
        { num: 1, name: "Física", osiDesc: "Aspectos mecânicos e elétricos (Ethernet) sobre o meio físico.", tcpip: "Física (+ Meio Físico)", ex: "Par trançado, cabo coaxial, fibra óptica" }
    ];
    let curFc2Mode = "simplex";
    const modeInfo = {
        simplex: {
            flow: "Emissor <span class='anim-flow' style='color:var(--ok); font-weight:800;'>━━▶</span> Receptor",
            text: "<strong>Simplex:</strong> transmissão em <strong>uma única direção</strong>. Exemplos do Slide 13: <strong>rádio e TV</strong>."
        },
        half: {
            flow: "Estação A <span class='anim-flow' style='color:var(--massa); font-weight:800;'>◀━ (um de cada vez) ━▶</span> Estação B",
            text: "<strong>Half-duplex:</strong> transmissão ocorre <strong>nas duas direções, mas um de cada vez</strong>. Exemplo do Slide 14: <strong>rádio amador</strong>."
        },
        full: {
            flow: "Host A <span class='anim-flow' style='color:var(--fc2); font-weight:800;'>◀━━ simultâneo ━━▶</span> Host B",
            text: "<strong>Full-duplex:</strong> transmissão acontece <strong>nas duas direções ao mesmo tempo</strong>. Exemplo do Slide 15: <strong>telefone</strong>."
        }
    };
    function renderFc2NetLab() {
        const stackEl = document.getElementById("fc2-osi-stack");
        const detEl = document.getElementById("fc2-osi-detail");
        const modeEl = document.getElementById("fc2-mode-output");
        if (!stackEl || !detEl || !modeEl) return;

        let sHtml = "";
        for (let i = 0; i < osiLayers.length; i++) {
            const L = osiLayers[i];
            sHtml += '<button type="button" class="osi-layer-btn ' + (i === curOsiIdx ? 'active' : '') + '" data-osi-idx="' + i + '">' +
                '<span><strong>' + L.num + '. ' + esc(L.name) + '</strong></span>' +
                '<span class="mono" style="font-size:11.5px; opacity:0.85;">TCP/IP: ' + esc(L.tcpip) + '</span>' +
            '</button>';
        }
        stackEl.innerHTML = sHtml;

        const sel = osiLayers[curOsiIdx];
        detEl.innerHTML =
            '<div style="font-size:12px; font-weight:700; color:var(--fc2); margin-bottom:4px;">CAMADA OSI #' + sel.num + ' ↔ MODELO TCP/IP</div>' +
            '<h4 style="font-size:16px; margin-bottom:6px;">' + esc(sel.name) + ' → <span style="color:var(--logica);">' + esc(sel.tcpip) + '</span></h4>' +
            '<p style="margin-bottom:8px;">' + esc(sel.osiDesc) + '</p>' +
            '<div style="font-size:12.6px; color:var(--text-muted);"><strong>Nos slides:</strong> ' + esc(sel.ex) + ' • <em>Lembrete: TCP/IP é o padrão de fato; OSI (1977, ISO) veio depois da realidade.</em></div>';

        const md = modeInfo[curFc2Mode];
        modeEl.innerHTML =
            '<div class="mono" style="padding:8px 10px; background:var(--surface-alt); border-radius:8px; margin-bottom:7px; text-align:center;">' + md.flow + '</div>' +
            '<div>' + md.text + '</div>';
    }

    /* === Exercícios Exclusivos FC 2 (12 Questões) === */
    const FC2_EX_KEY = "guia_fc2_ex_v1";
    let fc2ExAnswers = {};
    let fc2ExFilter = "Todos";
    let fc2ExRevealed = false;
    try {
        const s2 = localStorage.getItem(FC2_EX_KEY);
        if (s2) { const p2 = JSON.parse(s2); if (p2 && typeof p2 === "object") fc2ExAnswers = p2; }
    } catch (e) {}
    function persistFc2Ex() { try { localStorage.setItem(FC2_EX_KEY, JSON.stringify(fc2ExAnswers)); } catch (e) {} }

    function renderFc2Exercises() {
        const listEl = document.getElementById("fc2-ex-list");
        if (!listEl || !DATA.fc2Exercises) return;
        let score = 0, answered = 0;
        for (let i = 0; i < DATA.fc2Exercises.length; i++) {
            if (fc2ExAnswers[i] !== undefined) {
                answered++;
                if (fc2ExAnswers[i] === DATA.fc2Exercises[i].correct) score++;
            }
        }
        document.getElementById("fc2-ex-score").textContent = score + " / " + DATA.fc2Exercises.length + " acertos";
        document.getElementById("fc2-ex-count").textContent = String(answered);

        let html = "";
        for (let i = 0; i < DATA.fc2Exercises.length; i++) {
            const q = DATA.fc2Exercises[i];
            if (fc2ExFilter !== "Todos" && q.category !== fc2ExFilter) continue;
            const chosen = fc2ExAnswers[i];
            const showExp = (chosen !== undefined) || fc2ExRevealed;

            let optsHtml = "";
            for (let o = 0; o < q.options.length; o++) {
                let cls = "q-opt-btn";
                if (showExp) {
                    if (o === q.correct) cls += " opt-correct";
                    else if (o === chosen) cls += " opt-wrong";
                }
                const letter = String.fromCharCode(65 + o);
                optsHtml += '<button type="button" class="' + cls + '" data-fc2q-idx="' + i + '" data-fc2o-idx="' + o + '" ' + (chosen !== undefined ? 'disabled' : '') + '>' +
                    '<strong>' + letter + ')</strong> ' + esc(q.options[o]) +
                '</button>';
            }

            let expHtml = "";
            for (let o = 0; o < q.explanations.length; o++) {
                const letter = String.fromCharCode(65 + o);
                const isOk = (o === q.correct);
                expHtml += '<div class="exp-item ' + (isOk ? 'exp-ok' : 'exp-err') + '">' +
                    '<strong>Alternativa ' + letter + ' —</strong> ' + esc(q.explanations[o]) +
                '</div>';
            }

            html += '<div class="q-card">' +
                '<div style="display:flex; flex-wrap:wrap; justify-content:space-between; gap:6px; margin-bottom:8px;">' +
                    '<span class="old-pos" style="font-weight:700; color:var(--fc2);">' + esc(q.category) + ' • #' + (i + 1) + '</span>' +
                    '<span style="font-size:12px; color:var(--text-soft);">' + esc(q.slideRef) + '</span>' +
                '</div>' +
                '<div style="font-weight:700; font-size:15px; margin-bottom:8px; white-space:pre-line;">' + esc(q.stem) + '</div>' +
                optsHtml +
                '<div class="q-breakdown ' + (showExp ? 'open' : '') + '">' +
                    '<div style="font-size:13px; font-weight:700; margin-bottom:8px; color:var(--text);">Análise Detalhada de Cada Alternativa:</div>' +
                    expHtml +
                '</div>' +
            '</div>';
        }
        listEl.innerHTML = html;
    }

    /* === Resumo Geral (8 Módulos) === */
    let resumoFilter = "all";
    let resumoQuery = "";
    function renderSummaryTab() {
        const grid = document.getElementById("resumo-grid");
        if (!grid || !DATA.summaryModules) return;
        const q = resumoQuery.trim().toLowerCase();
        let html = "";
        for (let i = 0; i < DATA.summaryModules.length; i++) {
            const s = DATA.summaryModules[i];
            if (resumoFilter !== "all" && s.group !== resumoFilter) continue;
            const hay = (s.title + " " + s.bullets.join(" ") + " " + s.examTrap + " " + s.tableRows.map(function(r){ return r.join(" "); }).join(" ")).toLowerCase();
            if (q && hay.indexOf(q) === -1) continue;

            let lis = "";
            for (let b = 0; b < s.bullets.length; b++) lis += "<li>" + esc(s.bullets[b]) + "</li>";
            let trs = "";
            for (let r = 0; r < s.tableRows.length; r++) {
                trs += "<tr><td><strong>" + esc(s.tableRows[r][0]) + "</strong></td><td>" + esc(s.tableRows[r][1]) + "</td></tr>";
            }
            html += '<article class="sum-card" style="border-top:4px solid ' + s.accent + ';">' +
                '<div>' +
                    '<span class="old-pos" style="font-weight:700; color:' + s.accent + ';">' + esc(s.badge) + '</span>' +
                    '<h3 style="font-size:16.5px; margin:8px 0 6px;">' + esc(s.title) + '</h3>' +
                    '<ul class="sum-bullets">' + lis + '</ul>' +
                    '<div class="table-wrap"><table class="data-table" style="font-size:12.6px;"><thead><tr><th>' + esc(s.tableHeaders[0]) + '</th><th>' + esc(s.tableHeaders[1]) + '</th></tr></thead><tbody>' + trs + '</tbody></table></div>' +
                    '<div class="callout callout-key" style="font-size:13px; margin-bottom:0;"><strong>🎯 Pegadinha de Prova:</strong> ' + esc(s.examTrap) + '</div>' +
                '</div>' +
                '<div style="display:flex; justify-content:flex-end;">' +
                    '<button type="button" class="btn btn-outline" data-goto-view="' + esc(s.view) + '" data-goto-card="' + esc(s.cardId) + '">Abrir Módulo Completo →</button>' +
                '</div>' +
            '</article>';
        }
        grid.innerHTML = html || '<div class="topic-card">Nenhuma ficha de resumo encontrada para "' + esc(resumoQuery) + '".</div>';
    }

    /* === Banco de 50 Questões + Simulado Rotativo de 10 Questões === */
    const SIM_KEY = "guia_fc_sim_v3";
    let QUESTIONS_DB = Array.isArray(window.__FC_QUESTIONS_DB__) ? window.__FC_QUESTIONS_DB__.slice() : [];
    let qModeFilter = "all";
    let revealedAll = false;
    let simTimerSec = 0;
    let simTimerInt = null;

    function shuffleIndices(n, avoidHead) {
        const arr = [];
        for (let i = 0; i < n; i++) arr.push(i);
        for (let i = arr.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            const tmp = arr[i]; arr[i] = arr[j]; arr[j] = tmp;
        }
        if (Array.isArray(avoidHead) && avoidHead.length && n >= 20) {
            const avoidSet = new Set(avoidHead);
            let k = 0;
            for (let i = 0; i < 10; i++) {
                if (avoidSet.has(arr[i])) {
                    while (10 + k < n && avoidSet.has(arr[10 + k])) k++;
                    if (10 + k < n) {
                        const tmp = arr[i]; arr[i] = arr[10 + k]; arr[10 + k] = tmp;
                    }
                }
            }
        }
        return arr;
    }

    let simState = {
        deck: [],
        cursor: 0,
        roundNum: 1,
        answers: {}
    };

    function ensureSimDeck(state) {
        if (!QUESTIONS_DB.length) return state;
        if (!Array.isArray(state.deck) || state.deck.length !== QUESTIONS_DB.length) {
            state.deck = shuffleIndices(QUESTIONS_DB.length, null);
            state.cursor = 0;
            state.roundNum = 1;
            state.answers = {};
        }
        if (state.cursor < 0 || state.cursor + 10 > state.deck.length) {
            state.cursor = 0;
        }
        return state;
    }

    try {
        const rawSim = localStorage.getItem(SIM_KEY);
        if (rawSim) {
            const parsed = JSON.parse(rawSim);
            if (parsed && typeof parsed === "object") simState = parsed;
        }
    } catch (e) {}
    simState = ensureSimDeck(simState);

    function persistSim() {
        try { localStorage.setItem(SIM_KEY, JSON.stringify(simState)); } catch (e) {}
    }

    function getCurrentRoundQuestions() {
        simState = ensureSimDeck(simState);
        const items = [];
        for (let k = 0; k < 10 && simState.cursor + k < simState.deck.length; k++) {
            const q = QUESTIONS_DB[simState.deck[simState.cursor + k]];
            if (q) items.push(q);
        }
        return items;
    }

    function refazerSimuladoNovas10(silent) {
        if (!QUESTIONS_DB.length) return;
        const prevSlice = simState.deck.slice(simState.cursor, simState.cursor + 10);
        const nextCursor = simState.cursor + 10;
        if (nextCursor + 10 <= simState.deck.length) {
            simState.cursor = nextCursor;
        } else {
            simState.deck = shuffleIndices(QUESTIONS_DB.length, prevSlice);
            simState.cursor = 0;
        }
        simState.roundNum = (simState.roundNum || 1) + 1;
        simState.answers = {};
        revealedAll = false;
        qModeFilter = "all";
        const rBtn = document.getElementById("btn-reveal-all-q");
        if (rBtn) rBtn.textContent = "Ver Gabaritos desta Rodada";
        const fPills = document.querySelectorAll("#q-filter-pills .pill-btn");
        for (let i = 0; i < fPills.length; i++) fPills[i].classList.toggle("active", fPills[i].getAttribute("data-q-mode") === "all");
        persistSim();
        renderQuestions();
        if (!silent) showToast("10 novas questões carregadas do banco de " + QUESTIONS_DB.length + "!");
    }

    function formatTimer(sec) {
        const m = Math.floor(sec / 60);
        const s = sec % 60;
        return (m < 10 ? "0" : "") + m + ":" + (s < 10 ? "0" : "") + s;
    }
    function toggleSimTimer() {
        const btn = document.getElementById("btn-sim-timer");
        if (simTimerInt) {
            clearInterval(simTimerInt); simTimerInt = null;
            if (btn) btn.textContent = "Retomar Timer";
        } else {
            simTimerInt = setInterval(function() {
                simTimerSec++;
                const d = document.getElementById("sim-timer-display");
                if (d) d.textContent = "⏱ " + formatTimer(simTimerSec);
            }, 1000);
            if (btn) btn.textContent = "Pausar Timer";
        }
    }

    function renderQuestions() {
        const roundQs = getCurrentRoundQuestions();
        let score = 0, answeredCount = 0;
        for (let i = 0; i < roundQs.length; i++) {
            const q = roundQs[i];
            if (simState.answers[q.id] !== undefined) {
                answeredCount++;
                if (simState.answers[q.id] === q.correct) score++;
            }
        }
        const pctScore = answeredCount ? Math.round((score / roundQs.length) * 100) : 0;
        const scoreEl = document.getElementById("fc-q-score");
        const countEl = document.getElementById("fc-q-count");
        const fillEl = document.getElementById("sim-prog-fill");
        const cycEl = document.getElementById("sim-cycle-badge");
        if (scoreEl) scoreEl.textContent = score + " / " + roundQs.length + " acertos (" + pctScore + "%)";
        if (countEl) countEl.textContent = String(answeredCount);
        if (fillEl) fillEl.style.width = (roundQs.length ? Math.round((answeredCount / roundQs.length) * 100) : 0) + "%";
        if (cycEl) cycEl.textContent = "Banco: " + QUESTIONS_DB.length + " questões • Rodada #" + simState.roundNum + " • Vistas no ciclo: " + Math.min(QUESTIONS_DB.length, simState.cursor + 10) + "/" + QUESTIONS_DB.length;

        let html = "";
        for (let i = 0; i < roundQs.length; i++) {
            const q = roundQs[i];
            const chosen = simState.answers[q.id];
            if (qModeFilter === "wrong" && (chosen === undefined || chosen === q.correct)) continue;
            if (qModeFilter === "pending" && chosen !== undefined) continue;

            const showExp = (chosen !== undefined) || revealedAll;
            let optsHtml = "";
            for (let o = 0; o < q.options.length; o++) {
                let cls = "q-opt-btn";
                if (showExp) {
                    if (o === q.correct) cls += " opt-correct";
                    else if (o === chosen) cls += " opt-wrong";
                }
                const letter = String.fromCharCode(65 + o);
                optsHtml += '<button type="button" class="' + cls + '" data-sim-qid="' + esc(q.id) + '" data-sim-oid="' + o + '" ' + (chosen !== undefined ? 'disabled' : '') + '>' +
                    '<strong>' + letter + ')</strong> ' + esc(q.options[o]) +
                '</button>';
            }

            let expHtml = "";
            for (let o = 0; o < q.explanations.length; o++) {
                const letter = String.fromCharCode(65 + o);
                const isOk = (o === q.correct);
                expHtml += '<div class="exp-item ' + (isOk ? 'exp-ok' : 'exp-err') + '">' +
                    '<strong>Alternativa ' + letter + ' —</strong> ' + esc(q.explanations[o]) +
                '</div>';
            }

            html += '<div class="q-card" data-sim-card-id="' + esc(q.id) + '">' +
                '<div style="display:flex; flex-wrap:wrap; justify-content:space-between; gap:6px; margin-bottom:8px;">' +
                    '<span class="old-pos" style="font-weight:700; color:var(--quiz);">Questão ' + (i + 1) + '/10 • ' + esc(q.module) + ' <span class="mono" style="opacity:0.7;">[' + esc(q.id.toUpperCase()) + ']</span></span>' +
                    '<span style="font-size:12px; color:var(--text-soft);">' + esc(q.slideRef) + '</span>' +
                '</div>' +
                '<div style="font-weight:700; font-size:15px; margin-bottom:8px; white-space:pre-line;">' + (i + 1) + '. ' + esc(q.stem) + '</div>' +
                optsHtml +
                '<div class="q-breakdown ' + (showExp ? 'open' : '') + '">' +
                    '<div style="font-size:13px; font-weight:700; margin-bottom:8px; color:var(--text);">Análise Detalhada de Cada Alternativa:</div>' +
                    expHtml +
                '</div>' +
            '</div>';
        }
        if (!html) {
            html = '<div class="topic-card">Nenhuma questão corresponde ao filtro selecionado nesta rodada.</div>';
        }
        document.getElementById("fc-questions-list").innerHTML = html;
    }

    // Sincroniza opcionalmente com o arquivo externo questions-db.json quando servido por HTTP(S)
    if (typeof fetch === "function" && location.protocol.indexOf("http") === 0) {
        fetch("questions-db.json", { cache: "no-cache" })
            .then(function(r) { return r.ok ? r.json() : null; })
            .then(function(arr) {
                if (Array.isArray(arr) && arr.length === 50) {
                    QUESTIONS_DB = arr;
                    simState = ensureSimDeck(simState);
                    renderQuestions();
                }
            })
            .catch(function() {});
    }

    /* === Delegação para Novos Botões & Eventos === */
    document.addEventListener("click", function(e) {
        const btn = e.target.closest("button");
        if (!btn) return;
        if (btn.id === "btn-font-dec") {
            applyFontScale(fontScale - 0.06);
            try { localStorage.setItem(FONT_KEY, String(fontScale)); } catch (er) {}
            showToast("Fonte: " + Math.round(fontScale * 100) + "%");
            return;
        }
        if (btn.id === "btn-font-inc") {
            applyFontScale(fontScale + 0.06);
            try { localStorage.setItem(FONT_KEY, String(fontScale)); } catch (er) {}
            showToast("Fonte: " + Math.round(fontScale * 100) + "%");
            return;
        }
        if (btn.hasAttribute("data-fc2-sw")) {
            curFc2Sw = btn.getAttribute("data-fc2-sw");
            const pills = document.querySelectorAll("#fc2-sw-pills .pill-btn");
            for (let i = 0; i < pills.length; i++) pills[i].classList.toggle("active", pills[i].getAttribute("data-fc2-sw") === curFc2Sw);
            renderFc2SwLab();
            return;
        }
        if (btn.hasAttribute("data-osi-idx")) {
            curOsiIdx = parseInt(btn.getAttribute("data-osi-idx"), 10);
            renderFc2NetLab();
            return;
        }
        if (btn.hasAttribute("data-fc2-mode")) {
            curFc2Mode = btn.getAttribute("data-fc2-mode");
            const pills = document.querySelectorAll("#fc2-mode-pills .pill-btn");
            for (let i = 0; i < pills.length; i++) pills[i].classList.toggle("active", pills[i].getAttribute("data-fc2-mode") === curFc2Mode);
            renderFc2NetLab();
            return;
        }
        if (btn.hasAttribute("data-fc2-filter")) {
            fc2ExFilter = btn.getAttribute("data-fc2-filter");
            const pills = document.querySelectorAll("#fc2-ex-filter-pills .pill-btn");
            for (let i = 0; i < pills.length; i++) pills[i].classList.toggle("active", pills[i].getAttribute("data-fc2-filter") === fc2ExFilter);
            renderFc2Exercises();
            return;
        }
        if (btn.hasAttribute("data-fc2q-idx")) {
            const qi = parseInt(btn.getAttribute("data-fc2q-idx"), 10);
            const oi = parseInt(btn.getAttribute("data-fc2o-idx"), 10);
            fc2ExAnswers[qi] = oi;
            persistFc2Ex();
            renderFc2Exercises();
            return;
        }
        if (btn.id === "btn-fc2-reveal") {
            fc2ExRevealed = !fc2ExRevealed;
            btn.textContent = fc2ExRevealed ? "Ocultar Gabaritos FC 2" : "Ver Gabaritos FC 2";
            renderFc2Exercises();
            return;
        }
        if (btn.id === "btn-fc2-reset") {
            fc2ExAnswers = {}; fc2ExRevealed = false;
            persistFc2Ex();
            document.getElementById("btn-fc2-reveal").textContent = "Ver Gabaritos FC 2";
            renderFc2Exercises();
            showToast("Exercícios de FC 2 reiniciados!");
            return;
        }
        if (btn.hasAttribute("data-resumo-filter")) {
            resumoFilter = btn.getAttribute("data-resumo-filter");
            const pills = document.querySelectorAll("#resumo-filter-pills .pill-btn");
            for (let i = 0; i < pills.length; i++) pills[i].classList.toggle("active", pills[i].getAttribute("data-resumo-filter") === resumoFilter);
            renderSummaryTab();
            return;
        }
        if (btn.id === "btn-resumo-print") {
            window.print();
            return;
        }
        if (btn.id === "btn-sim-new-10") {
            refazerSimuladoNovas10(false);
            return;
        }
        if (btn.id === "btn-sim-timer") {
            toggleSimTimer();
            return;
        }
        if (btn.hasAttribute("data-q-mode")) {
            qModeFilter = btn.getAttribute("data-q-mode");
            const pills = document.querySelectorAll("#q-filter-pills .pill-btn");
            for (let i = 0; i < pills.length; i++) pills[i].classList.toggle("active", pills[i].getAttribute("data-q-mode") === qModeFilter);
            renderQuestions();
            return;
        }
        if (btn.hasAttribute("data-sim-qid")) {
            const qid = btn.getAttribute("data-sim-qid");
            const oid = parseInt(btn.getAttribute("data-sim-oid"), 10);
            simState.answers[qid] = oid;
            persistSim();
            renderQuestions();
            return;
        }
    });

    const resSearchEl = document.getElementById("resumo-search");
    if (resSearchEl) {
        resSearchEl.addEventListener("input", function(ev) {
            resumoQuery = ev.target.value || "";
            renderSummaryTab();
        });
    }

    renderTopics(DATA.mod7, "content-mod7", "#059669");
    renderTopics(DATA.mod8, "content-mod8", "#059669");
    renderFc2SwLab();
    renderFc2NetLab();
    renderFc2Exercises();
    renderSummaryTab();
    renderQuestions();

    /* === Auto-teste End-to-End (?selftest=1) === */
    window.__fcSelfTest = function() {
        const fails = [];
        const nTopics = DATA.mod1.length + DATA.mod2.length + DATA.mod3.length + DATA.mod4.length + DATA.mod5.length + DATA.mod6.length + DATA.mod7.length + DATA.mod8.length;
        if (nTopics !== 24) fails.push("topics=" + nTopics + " != 24");
        if (!DATA.fc2Exercises || DATA.fc2Exercises.length !== 12) fails.push("fc2Exercises != 12");
        if (!DATA.summaryModules || DATA.summaryModules.length !== 8) fails.push("summaryModules != 8");
        if (!DATA.tracers || DATA.tracers.length !== 7) fails.push("tracers != 7");
        if (QUESTIONS_DB.length !== 50) fails.push("QUESTIONS_DB != 50");

        const modsSeen = new Set(QUESTIONS_DB.map(function(q) { return q.moduleId; }));
        if (modsSeen.size !== 8) fails.push("DB module coverage=" + modsSeen.size + " != 8");

        // Simula 5 rodadas seguidas de 10 questões e verifica 50/50 únicas (zero repetição no ciclo)
        const savedBackup = JSON.stringify(simState);
        simState = ensureSimDeck({ deck: shuffleIndices(QUESTIONS_DB.length, null), cursor: 0, roundNum: 1, answers: {} });
        const cycleSeen = new Set();
        for (let r = 0; r < 5; r++) {
            const rq = getCurrentRoundQuestions();
            if (rq.length !== 10) fails.push("round " + (r + 1) + " len=" + rq.length);
            for (let k = 0; k < rq.length; k++) cycleSeen.add(rq[k].id);
            if (r < 4) refazerSimuladoNovas10(true);
        }
        if (cycleSeen.size !== 50) fails.push("5-round unique coverage=" + cycleSeen.size + " != 50");
        try { simState = JSON.parse(savedBackup); persistSim(); renderQuestions(); } catch (er) {}

        return {
            ok: fails.length === 0,
            topics: nTopics,
            fc2Exercises: DATA.fc2Exercises.length,
            summaryCards: DATA.summaryModules.length,
            tracers: DATA.tracers.length,
            dbTotal: QUESTIONS_DB.length,
            cycleUnique: cycleSeen.size,
            fails: fails
        };
    };

    if (window.location.search.indexOf("selftest=1") !== -1) {
        const st = window.__fcSelfTest();
        const box = document.createElement("div");
        box.id = "selftest-report";
        box.style.cssText = "background:#0f172a;color:#e2e8f0;padding:10px 16px;font-family:monospace;font-size:12px;border-bottom:2px solid " + (st.ok ? "#22c55e" : "#ef4444") + ";white-space:pre-wrap;";
        box.textContent = "FC_SELFTEST: " + (st.ok ? "ALL PASS" : "FAIL") +
            " | TOPICS=" + st.topics + "/24 | FC2_EX=" + st.fc2Exercises +
            " | RESUMO=" + st.summaryCards + "/8 | TRACERS=" + st.tracers +
            " | DB=" + st.dbTotal + " | 5x10_CYCLE_UNIQUE=" + st.cycleUnique + "/50" +
            (st.fails.length ? ("\nFAILS: " + st.fails.join("; ")) : "\nALL 0 ERRORS!");
        document.body.insertBefore(box, document.body.firstChild);
    }
"""


def build_html(base_html: str, questions_db: list[dict]) -> str:
    """Transform base_original.html cleanly into the upgraded FC v2 standalone HTML."""
    out = base_html

    # 1. Title & topbar metadata + reading progress bar + A-/A+ buttons
    out = out.replace(
        "<title>Guia Interativo — Fundamentos da Computação (Edição Visual &amp; Interativa)</title>",
        "<title>Guia Interativo — Fundamentos da Computação (Edição Completa 8 Módulos + FC 2)</title>",
        1,
    )
    out = out.replace(
        "6 Módulos • Fotos Reais &amp; Diagramas • Simuladores • 30 Questões Comentadas",
        "8 Módulos (+FC 2) • Resumo Geral • 12 Exercícios FC 2 • Simulado 10/50",
        1,
    )
    out = out.replace(
        '<span id="progress-text">0 / 14 tópicos</span>',
        '<span id="progress-text">0 / 24 tópicos</span>',
        1,
    )
    out = out.replace(
        '<header class="topbar">',
        '<header class="topbar">\n    <div class="read-progress-track"><div id="read-progress-bar" class="read-progress-bar"></div></div>',
        1,
    )
    out = out.replace(
        '<button type="button" id="btn-theme-toggle"',
        '<button type="button" id="btn-font-dec" class="font-btn" title="Diminuir fonte">A−</button>\n'
        '            <button type="button" id="btn-font-inc" class="font-btn" title="Aumentar fonte">A+</button>\n'
        '            <button type="button" id="btn-theme-toggle"',
        1,
    )

    # 2. Extra CSS before </style>
    out = out.replace("</style>", EXTRA_CSS + "\n</style>", 1)

    # 3. Navigation tabs (add FC 2 and Resumo Geral, rename Simulado tab)
    old_nav = """            <button type="button" class="nav-tab" data-view="massa">6. Armazenamento em Massa</button>
            <button type="button" class="nav-tab" data-view="rastreio">Rastreio Passo a Passo</button>
            <button type="button" class="nav-tab" data-view="questoes">Simulado Pasta "FC" (30)</button>"""
    new_nav = """            <button type="button" class="nav-tab" data-view="massa">6. Armazenamento em Massa</button>
            <button type="button" class="nav-tab" data-view="fc2">7–8. Software, Org. &amp; Redes</button>
            <button type="button" class="nav-tab" data-view="resumo">Resumo Geral</button>
            <button type="button" class="nav-tab" data-view="rastreio">Rastreio Passo a Passo</button>
            <button type="button" class="nav-tab" data-view="questoes">Simulado (10 de 50)</button>"""
    assert old_nav in out, "Navigation anchor missing"
    out = out.replace(old_nav, new_nav, 1)

    # 4. Hero stats, CTAs, Drive FC 2 link, and Home flow-steps
    out = out.replace(
        "Material Baseado nos Slides da Pasta \"FC\" • Brookshear (11ª Ed.)",
        "Pasta \"FC\" + Novos Slides \"FC 2\" • Brookshear (11ª Ed.)",
        1,
    )
    out = out.replace(
        "trilha lógica progressiva de 6 módulos",
        "trilha lógica progressiva de 8 módulos",
        1,
    )
    out = out.replace(
        "<strong>30 questões comentadas alternativa por alternativa</strong>",
        "<strong>12 exercícios exclusivos de FC 2, aba Resumo Geral e Simulado rotativo com banco de 50 questões</strong>",
        1,
    )
    old_stats = """                <div class="hero-stat"><strong>6 Módulos</strong><span>14 tópicos encadeados</span></div>
                <div class="hero-stat"><strong>24 Imagens Reais</strong><span>Fotos &amp; diagramas com zoom</span></div>
                <div class="hero-stat"><strong>6 Simuladores</strong><span>Bits, Portas, Flip-Flop e CPU</span></div>
                <div class="hero-stat"><strong>30 + 16 Questões</strong><span>Objetivas A–E + Discursivas</span></div>"""
    new_stats = """                <div class="hero-stat"><strong>8 Módulos (+FC 2)</strong><span>24 tópicos encadeados</span></div>
                <div class="hero-stat"><strong>24 Fotos + 17 SVGs</strong><span>Zoom + diagramas interativos</span></div>
                <div class="hero-stat"><strong>8 Simuladores</strong><span>Bits, CPU, Tradutores &amp; OSI</span></div>
                <div class="hero-stat"><strong>50 DB + 12 FC 2</strong><span>10 por simulado + Resumo</span></div>"""
    assert old_stats in out, "Hero stats anchor missing"
    out = out.replace(old_stats, new_stats, 1)

    old_cta = """                <button type="button" class="btn btn-quiz" data-goto-view="questoes">Fazer o Simulado (30 Questões)</button>
                <button type="button" class="btn btn-ghost-light" data-goto-view="hardware">Explorar Fotos de Hardware</button>
                <button type="button" class="btn btn-ghost-light" data-goto-view="rastreio">Laboratório de Rastreio</button>"""
    new_cta = """                <button type="button" class="btn btn-primary" style="background:#059669;" data-goto-view="fc2">Novos Assuntos FC 2 (Mód. 7–8)</button>
                <button type="button" class="btn btn-ghost-light" data-goto-view="resumo">Resumo Geral (8 Módulos)</button>
                <button type="button" class="btn btn-quiz" data-goto-view="questoes">Simulado (10 de 50)</button>
                <button type="button" class="btn btn-ghost-light" data-goto-view="rastreio">Laboratório de Rastreio</button>"""
    assert old_cta in out, "Hero CTA anchor missing"
    out = out.replace(old_cta, new_cta, 1)

    out = out.replace(
        'Aula 10 — Massa e Flash</a>\n            </div>',
        'Aula 10 — Massa e Flash</a> •\n                '
        '<a href="https://drive.google.com/drive/folders/1Qf3AJgARAFuVFaUdaV9jv2Wx2Bu0BSWS" target="_blank" rel="noopener noreferrer" style="color:#6ee7b7; text-decoration:underline; font-weight:700;">Pasta FC 2 (Aulas 11–12: Software &amp; Redes)</a>\n            </div>',
        1,
    )

    out = out.replace(
        "Trilha de Estudos Reorganizada (Ordem Conexa dos 6 Módulos)",
        "Trilha de Estudos Completa (Ordem Conexa dos 8 Módulos + Resumo &amp; Banco 50)",
        1,
    )
    old_mod6_step = """                    <button type="button" class="btn btn-outline" data-goto-view="massa">Estudar Módulo 6 →</button>
                </div>
            </div>"""
    new_mod6_8_steps = """                    <button type="button" class="btn btn-outline" data-goto-view="massa">Estudar Módulo 6 →</button>
                </div>

                <div class="flow-step s-fc2">
                    <div>
                        <span class="old-pos">Módulo 7 • FC 2 (Aula 11)</span>
                        <h3 style="font-size:15.5px; margin:7px 0 4px;">Software, Linguagens &amp; Organização</h3>
                        <p style="font-size:13px; color:var(--text-muted);">SO (Time-sharing, GUI), Linguagens, Tradutores (Slide 19), Utilitários/Backup, von Neumann, RISC vs. CISC e IPS/FLOPS.</p>
                    </div>
                    <button type="button" class="btn btn-outline" data-goto-view="fc2">Estudar Módulo 7 →</button>
                </div>

                <div class="flow-step s-fc2">
                    <div>
                        <span class="old-pos">Módulo 8 • FC 2 (Aula 12)</span>
                        <h3 style="font-size:15.5px; margin:7px 0 4px;">Redes de Computadores &amp; Internet</h3>
                        <p style="font-size:13px; color:var(--text-muted);">Elementos da Comunicação, Modelo OSI (7 camadas) ↔ TCP/IP, Topologias, LAN/MAN/WAN e Simplex/Half/Full-duplex.</p>
                    </div>
                    <button type="button" class="btn btn-outline" data-goto-view="fc2" data-goto-card="card-m8-1">Estudar Módulo 8 →</button>
                </div>

                <div class="flow-step s-resumo">
                    <div>
                        <span class="old-pos">Revisão Expressa &amp; Simulado 10/50</span>
                        <h3 style="font-size:15.5px; margin:7px 0 4px;">Resumo Geral + Banco de 50 Questões</h3>
                        <p style="font-size:13px; color:var(--text-muted);">Resumo de todos os 8 módulos com PDF + 12 exercícios exclusivos FC 2 + simulados rotativos de 10 questões do banco de 50.</p>
                    </div>
                    <button type="button" class="btn btn-outline" data-goto-view="resumo">Abrir Resumo Geral →</button>
                </div>
            </div>"""
    assert old_mod6_step in out, "Home flow-steps anchor missing"
    out = out.replace(old_mod6_step, new_mod6_8_steps, 1)

    # 5. Insert new Views (fc2 and resumo) before #view-rastreio and update #view-questoes
    out = out.replace(
        "    <!-- VIEW: LABORATÓRIO DE RASTREIO PASSO A PASSO -->",
        SECTION_FC2_HTML + "\n    <!-- VIEW: LABORATÓRIO DE RASTREIO PASSO A PASSO -->",
        1,
    )
    out = out.replace(
        "5 Processos Clássicos dos Slides",
        "7 Processos Clássicos dos Slides (FC + FC 2)",
        1,
    )
    q_start = out.index('    <!-- VIEW: BANCO DE QUESTÕES DA PASTA "FC" -->')
    q_end = out.index("</main>")
    out = out[:q_start] + SECTION_QUESTOES_HTML + "\n" + out[q_end:]

    # 6. Inject DATA additions (mod7, mod8, fc2Exercises, summaryModules, extra tracers & diagrams) + QUESTIONS_DB fallback
    mod7_json = json.dumps(fc2_content.MOD7_TOPICS, ensure_ascii=False).replace("</", "<\\/")
    mod8_json = json.dumps(fc2_content.MOD8_TOPICS, ensure_ascii=False).replace("</", "<\\/")
    fc2_ex_json = json.dumps(fc2_content.FC2_EXERCISES, ensure_ascii=False).replace("</", "<\\/")
    summary_json = json.dumps(fc_summary.SUMMARY_MODULES, ensure_ascii=False).replace("</", "<\\/")
    fc2_tracers_json = json.dumps(fc2_content.FC2_TRACERS, ensure_ascii=False).replace("</", "<\\/")
    fc2_diagrams_json = json.dumps(fc2_content.FC2_DIAGRAMS, ensure_ascii=False).replace("</", "<\\/")
    db_json = json.dumps(questions_db, ensure_ascii=False).replace("</", "<\\/")

    data_anchor = "\n};\n\n(function() {"
    assert data_anchor in out, "DATA closing anchor missing"
    data_extension = f"""
}};
DATA.mod7 = {mod7_json};
DATA.mod8 = {mod8_json};
DATA.fc2Exercises = {fc2_ex_json};
DATA.summaryModules = {summary_json};
DATA.tracers = DATA.tracers.concat({fc2_tracers_json});
Object.assign(DATA.diagrams, {fc2_diagrams_json});
window.__FC_QUESTIONS_DB__ = {db_json};

(function() {{"""
    out = out.replace(data_anchor, data_extension, 1)

    # 7. Update totalTopics & searchable to include mod7 and mod8 (24 topics)
    out = out.replace(
        "const totalTopics = DATA.mod1.length + DATA.mod2.length + DATA.mod3.length + DATA.mod4.length + DATA.mod5.length + DATA.mod6.length;",
        "const totalTopics = DATA.mod1.length + DATA.mod2.length + DATA.mod3.length + DATA.mod4.length + DATA.mod5.length + DATA.mod6.length + DATA.mod7.length + DATA.mod8.length;",
        1,
    )
    out = out.replace(
        '.concat(DATA.mod6.map(function(t) { return { view: "massa", label: "Mód. 6", t: t }; }));',
        '.concat(DATA.mod6.map(function(t) { return { view: "massa", label: "Mód. 6", t: t }; }))\n'
        '        .concat(DATA.mod7.map(function(t) { return { view: "fc2", label: "Mód. 7", t: t }; }))\n'
        '        .concat(DATA.mod8.map(function(t) { return { view: "fc2", label: "Mód. 8", t: t }; }));',
        1,
    )

    # 8. Replace old static 30-question renderer + handlers cleanly with NEW_RUNTIME_JS
    old_quiz_block_start = out.index('    /* Banco de 30 Questões Comentadas Alternativa por Alternativa */')
    old_quiz_block_end = out.index('    const openQa = new Set([0]);')
    out = out[:old_quiz_block_start] + out[old_quiz_block_end:]

    old_quiz_click_start = out.index('        if (btn.hasAttribute("data-q-filter")) {')
    old_quiz_click_end = out.index('        if (btn.hasAttribute("data-qa-idx")) {')
    reveal_only = """        if (btn.id === "btn-reveal-all-q") {
            revealedAll = !revealedAll;
            btn.textContent = revealedAll ? "Ocultar Gabaritos desta Rodada" : "Ver Gabaritos desta Rodada";
            renderQuestions();
            return;
        }
"""
    out = out[:old_quiz_click_start] + reveal_only + out[old_quiz_click_end:]

    out = out.replace(
        "    renderQuestions();\n    renderReviewQa();",
        "    renderReviewQa();",
        1,
    )
    init_anchor = "    renderReviewQa();\n})();"
    assert init_anchor in out, "Init closing anchor missing"
    out = out.replace(init_anchor, "    renderReviewQa();\n" + NEW_RUNTIME_JS + "\n})();", 1)

    return out


def main() -> int:
    base_html = (FC_DIR / "base_original.html").read_text(encoding="utf-8")
    validate_fc2_exercises()
    orig_questions = extract_original_questions(base_html)
    questions_db = build_validated_questions_db(orig_questions)
    final_html = build_html(base_html, questions_db)

    docs_fc_dir = ROOT / "docs" / "fundamentos-computacao"
    out_fc_dir = ROOT / "outputs" / "v5-fundamentos-computacao"
    docs_fc_dir.mkdir(parents=True, exist_ok=True)
    out_fc_dir.mkdir(parents=True, exist_ok=True)

    db_pretty = json.dumps(questions_db, ensure_ascii=False, indent=2)
    for d in (docs_fc_dir, out_fc_dir):
        (d / "questions-db.json").write_text(db_pretty, encoding="utf-8")
        (d / "index.html").write_text(final_html, encoding="utf-8")

    (docs_fc_dir / "embed-google-sites.html").write_text(final_html, encoding="utf-8")

    print(
        f"FC_BUILD_OK: html={len(final_html):,} chars | "
        f"mod7={len(fc2_content.MOD7_TOPICS)} mod8={len(fc2_content.MOD8_TOPICS)} | "
        f"fc2_ex={len(fc2_content.FC2_EXERCISES)} | summary={len(fc_summary.SUMMARY_MODULES)} | "
        f"db_questions={len(questions_db)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
