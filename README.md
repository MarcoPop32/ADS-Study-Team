# ADS Study Team — Fábrica Multiagente de Materiais Interativos

Time real de 5 agentes de IA construído com **Google Antigravity Skills** e **Google ADK 2.15.0** (`gemini-4-neon`) em arquitetura de **grafo com execução paralela (fan-out + join), loop de qualidade (máx. 2 rodadas), aprovação humana (HITL) e revisão semanal**.

## O que este projeto resolve
Transforma qualquer assunto de aula de **Análise e Desenvolvimento de Sistemas (ADS)** em um pacote interativo de estudo direto ao ponto — sem enrolação — pronto para **GitHub Pages** e **Google Sites**:
- **Visualização e Simulação v4.0 (Guia Mestre em C):**
  - **53 Tópicos completos** (18 Ponteiros + 18 Structs + 17 Arquivos) com diagramas de memória, rastreio passo a passo embutido e 3 Micro-Sandboxes interativos (Stack/Heap, Padding/Union, Modos `fopen`/`fseek`).
  - **120+ Itens Práticos:** 90 questões A–E (30 por categoria com minimapa `1..30` e favoritos `★`), 30 afirmações Certo/Errado, 6 problemas clássicos resolvidos e **3 Simulados ATP cronometrados (2h, 14 questões)** com corretor automático C.
  - **Playground C Estendido:** executa `struct`, `.` / `->`, `&` / `*`, `malloc`/`calloc`/`realloc`/`free` e sistema de arquivos virtual (`FILE *` com `fopen`, `fprintf`, `fscanf`, `fwrite`, `fread`, `fseek`, `ftell`).
  - **UX de Estudo:** Modo Escuro, `A−`/`A+`, busca global (`/` ou `Ctrl+K`), Cheat Sheet pré-prova em 4 abas e Timer Pomodoro (`🍅 25:00`).
- **Fundamentos da Computação v2 (`docs/fundamentos-computacao/`):**
  - **8 Módulos completos (24 tópicos):** Ética, Bits/Portas/RAM, Hardware/CPU, Armazenamento em Massa + novos módulos **FC 2** (*Software, SO, Linguagens, Tradutores, von Neumann, RISC/CISC* e *Redes/OSI/TCP-IP/Topologias/Modos de Transmissão*) com **8 simuladores** e **12 exercícios exclusivos de FC 2**.
  - **Aba Resumo Geral + Simulado Rotativo 10/50:** fichas expressas de revisão dos 8 módulos com exportação PDF e banco JSON de **50 questões** (`questions-db.json`) sorteando 10 questões novas a cada clique em *Refazer Simulado*.
  - URL publicada (GitHub Pages): `https://marcopop32.github.io/ADS-Study-Team/fundamentos-computacao/`

---

## 2º Período (ADS Study Hub Multimatéria v6 — `docs/`)

A plataforma React/TypeScript (`web/`) publicada na raiz (`docs/`) unifica **5 matérias** do 1º e 2º períodos de TADS–IFAM com seletor lateral, rotas por hash (`#/<materia>/<secao>`), busca global (`Ctrl+K`), progresso unificado (XP, streak, meta diária) e design responsivo compatível com iframe do Google Sites (`~700px`):

| Código | Matéria | Período | Tópicos | MCQs A–E | C/E | Clássicos | Simulados (2h) | Playgrounds & Laboratórios |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **ATP** | Algoritmos e Técnicas de Programação (C) | 1º | 91 | 180 | 60 | 12 | 6 | Playground C (`cRunner`) · Lab Memória RAM |
| **ED** | Estrutura de Dados (C) | 2º | 93 | 180 | 60 | 12 | 6 | Playground C · Lab Listas, BST/AVL, Ordenação & Grafos |
| **MPIBD** | Modelagem, Projeto e Impl. de BD (SQL) | 2º | 90 | 180 | 60 | 12 | 6 | Playground SQL (`sql.js` WASM) · Lab ER, Álgebra & FK |
| **POO** | Programação Orientada a Objetos (Java) | 2º | 90 | 180 | 60 | 12 | 6 | Playground Java (`javaRunner`) · Lab Heap/GC, Dispatch & UML |
| **PE** | Probabilidade e Estatística | 2º | 90 | 180 | 60 | 12 | 6 | Calculadora Estatística (`statsEngine`) · Lab Distribuições, TCL, IC & Tabelas Z/t |

- **Build e publicação multimatéria (`web/` → `docs/`):**
  ```powershell
  npm --prefix web run typecheck
  npm --prefix web run build:docs
  ```
- **Builders Python modulares (`builder_ed/`, `builder_bd/`, `builder_poo/`, `builder_pe/`):** geram `web/public/data/{ed1,ed2,bd1,bd2,poo1,poo2,pe1,pe2}.json` validados contra `schema.json`.

---

## Instalação em 3 passos

1. **Clone o repositório e crie o ambiente virtual:**
   ```powershell
   git clone https://github.com/MarcoPop32/ADS-Study-Team.git
   cd ADS-Study-Team
   python -m venv .venv
   ```

2. **Instale as dependências no `.venv`:**
   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

3. **Configure sua chave da API Gemini no ambiente (nunca no código):**
   ```powershell
   $env:GEMINI_API_KEY = "SUA_CHAVE_AQUI"
   ```
   *(Opcional no Antigravity: abra esta pasta como workspace para executar diretamente pelas 5 Skills em `.agents/skills/`.)*

---

## Como rodar (comando único)

- **Validar o grafo ADK 2.x:**
  ```powershell
  .\.venv\Scripts\python.exe run_team.py --validate-graph
  ```
- **Gerar um novo material pela API Gemini (`gemini-4-neon`):**
  ```powershell
  .\.venv\Scripts\python.exe run_team.py --topic "Alocação Dinâmica (malloc/free) em C"
  ```
- **Gerar/Recompilar o Guia Mestre v4.0:**
  ```powershell
  .\.venv\Scripts\python.exe builder\build_master_site.py
  ```
- **Validar o pacote v4:**
  ```powershell
  .\.venv\Scripts\python.exe builder\build_master_site.py
  ```

---

## Publicação no GitHub Pages e Google Sites

1. **GitHub Pages:** no repositório do GitHub, vá em **Settings → Pages → Build and deployment**, escolha **Deploy from a branch**, selecione `main` e a pasta `/docs`.
2. **Google Sites (2 opções):**
   - **Por URL (recomendado):** *Inserir → Incorporar → Por URL* e cole a URL publicada do seu GitHub Pages.
   - **Por código HTML único:** *Inserir → Incorporar → Incorporar código* e cole o conteúdo de `docs/embed-google-sites.html`.

---

## Arquitetura do Time (5 Agentes)

| Agente | Papel |
| :--- | :--- |
| **Lead** | Lê `memory.md`, fecha o briefing, coordena o grafo, registra `logs/runs.jsonl` e conduz a revisão semanal. |
| **Pesquisador** | Consulta fontes técnicas reais e gera `dossie.md` enxuto (mín. 3 referências). |
| **Conteudista** *(Paralelo A)* | Gera `content.json` aderente ao `schema.json` (resumo, Certo/Errado passo a passo e Simulado). |
| **Construtor** *(Paralelo B)* | Gera interface responsiva (`index.html`, `styles.css`, `app.js`) compatível com GitHub Pages e iframe do Google Sites. |
| **Verificador** | Audita precisão, schema e UI (nota 0–100; aprova ≥ 85 ou devolve ao agente responsável em até 2 rodadas). |

## Estrutura do Projeto
- `.agents/skills/` — As 5 Skills do time no Google Antigravity
- `src/ads_team/` — Grafo ADK 2.15.0 (`workflow.py`), prompts (`prompts.py`) e validadores (`tools.py`)
- `builder/` — Módulos geradores da v4.0 (`spec.py`, `mod_*.py`, `ex_*.py`, `simulados_atp.py`, `ui_template.py`, `build_master_site.py`)
- `builder_fc/` — Gerador do Guia de Fundamentos da Computação v2 (`build_fc_site.py`, `fc2_content.py`, `fc_summary.py`, `fc_questions_db.py`)
- `docs/` — Pacotes web publicados (`v4`: Guia Mestre em C na raiz, `guia-c/` e `fundamentos-computacao/` v2)
- `outputs/` — Histórico evolutivo auditado (`v1` → `v2` → `v3` → `v4-guia-mestre-ponteiros-structs-arquivos` → `v5-fundamentos-computacao`)
- `logs/runs.jsonl` — Métricas das execuções para o loop semanal
- `memory.md` & `schema.json` — Memória curta do time e contrato de dados
