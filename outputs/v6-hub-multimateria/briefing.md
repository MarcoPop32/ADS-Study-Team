# Briefing — Etapa 1: Hub Multimatéria (v6-hub-multimateria)

- **Escopo:** Estender o ADS Study Hub (`web/`) de site exclusivo de ATP para arquitetura multimatéria (ATP + 4 disciplinas do 2º período IFAM TADS: ED, MPIBD, POO e PE).
- **Preservação crítica:** Manter 100% intactos as 91 aulas de ATP, 180 MCQs A–E, 30 Certo/Errado, 12 clássicos, 6 simulados, Playground C, progresso em `localStorage` (`ads_atp_platform_v2`) e subpastas `docs/fundamentos-computacao` e `docs/guia-c`.
- **Arquitetura entregue nesta etapa:** Registro central (`subjects.ts`), adaptador (`datasetAdapter.ts`), roteamento por hash (`useHashRoute.ts`), carregamento lazy, seletor de matéria na sidebar, busca global unificada, `SubjectComingSoon` com ementa/bibliografia literal e `schema.json` estendido.
- **Critério de aceite:** `tsc --noEmit` = 0 erros, `vite build` limpo, 0 erros de console/404 e 0px de overflow horizontal em `1280x800`, `700x800` e `390x844`.
