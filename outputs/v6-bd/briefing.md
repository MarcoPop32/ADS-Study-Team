# Briefing — Etapa 3: Modelagem, Projeto e Implementação de Banco de Dados (MPIBD)
- Matéria: **MPIBD** — 2º Período ADS/IFAM, Prof. Marcelo Chamy, CH 48h T / 32h P (sem pré-req).
- Ementa: Conceitos de BD e SGBDs; MER e MER Estendido; operações de atualização e violações de integridade; Álgebra Relacional; Linguagem SQL.
- Fontes PDF verificadas: Elmasri & Navathe (*Sistemas de Banco de Dados*, 808 pp.) e Felipe Nery R. Machado (*Banco de Dados: Projeto e Implementação*, 401 pp.).
- Estrutura: 2 frentes (`bd1`, `bd2`), 6 módulos x 15 tópicos = 90 tópicos, 180 MCQs A–E, 60 C/E, 12 clássicos, 6 simulados 2h (14q c/ `sql` executado no `sql.js`), 4 abas Cheat Sheet.
- UI específica: `sql.js` (SQLite WASM offline em `wasm/sql-wasm.wasm`), `SqlPlaygroundView` (Empresa Elmasri, Biblioteca, Loja), `BdLabSandboxesView` (ER->Relacional, Álgebra Relacional, Integridade Referencial, Cheat Sheet).
- Gate Verificador: nota >= 85/100, `schema.json` válido, 12/12 consultas SQL dos simulados passando no `sql.js` real, `tsc`/build limpos, 0 overflow em 700px, parar em HITL antes de publicar/comitar.
