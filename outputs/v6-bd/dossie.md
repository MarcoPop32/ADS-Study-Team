# Dossiê de Rastreabilidade — MPIBD (2º Período ADS–IFAM)

**Ementa oficial:** *Conceitos de BD e SGBDs; MER e MER Estendido; operações de atualização e tratamento de violações de integridade; Álgebra Relacional; Linguagem SQL.*

## Fontes Base Verificadas nos PDFs
- **ELMASRI:** `elmasri.pdf` (808 páginas) — *Sistemas de Banco de Dados*, Ramez Elmasri & Shamkant B. Navathe.
- **MACHADO:** `machado.pdf` (401 páginas) — *Banco de Dados: Projeto e Implementação*, Felipe Nery Rodrigues Machado.

---

## Tabela de Rastreabilidade (Ementa → Módulo → Tópicos → PDF Verificado)

### Frente BD I — Conceitos, MER e MER Estendido (`bd1.json`)

| Módulo | Item da Ementa | Tópicos (`15`) | Referências Verificadas nos PDFs |
|---|---|---|---|
| **01 · `bd-conceitos`** | Conceitos de BD e SGBDs | `1.1` Sistemas de arquivos vs. SGBD<br>`1.2` Abordagem de BD<br>`1.3` Atores (DBA/Projetista/Usuário)<br>`1.4` Quando não usar SGBD<br>`1.5` Modelos de dados<br>`1.6` Esquemas e instâncias<br>`1.7` Arquitetura 3 esquemas<br>`1.8` Independência lógica/física<br>`1.9` DDL, DML, DCL e TCL<br>`1.10` Módulos internos do SGBD<br>`1.11` Arquitetura cliente/servidor<br>`1.12` Classificação de SGBDs<br>`1.13` Ciclo de projeto de BD<br>`1.14` Disco, buffering e B+-tree<br>`1.15` Transações e ACID | • Elmasri Cap. 1 (1.1–1.8, pp. 21-37)<br>• Elmasri Cap. 2 (2.1–2.6, pp. 38-54)<br>• Elmasri Cap. 17 (17.2–17.4, pp. 411-419) & Cap. 18 (18.3, pp. 454-463)<br>• Machado Cap. 1 (pp. 14-27) & Cap. 14 (pp. 308-314) |
| **02 · `bd-mer`** | Modelo Entidade-Relacionamento (MER) | `2.1` Modelagem conceitual<br>`2.2` Entidades e conjuntos<br>`2.3` Tipos de atributos<br>`2.4` Atributos-chave e domínios<br>`2.5` Relacionamentos e papéis<br>`2.6` Grau (unário/binário/ternário)<br>`2.7` Cardinalidade (1:1, 1:N, N:M)<br>`2.8` Participação total/parcial<br>`2.9` Atributos em relacionamentos<br>`2.10` Resolução N:M (associativa)<br>`2.11` Entidade fraca<br>`2.12` Chen vs. Pé-de-Galinha<br>`2.13` UML para MER<br>`2.14` Estudo de caso EMPRESA<br>`2.15` Identificação prática ER | • Elmasri Cap. 7 (7.1–7.9, pp. 150-173)<br>• Elmasri Cap. 10 (10.3 UML, pp. 238-244)<br>• Machado Cap. 2 (pp. 35-37) & Cap. 4 (pp. 66-99) |
| **03 · `bd-eer-mapeamento`** | MER Estendido, Mapeamento e Normalização | `3.1` Subclasses e superclasses<br>`3.2` Especialização/Generalização<br>`3.3` Disjunta (d) vs. Sobreposta (o)<br>`3.4` Total vs. Parcial<br>`3.5` Categorias (união)<br>`3.6` Agregação EER<br>`3.7` Mapeamento Passos 1–3<br>`3.8` Mapeamento Passos 4–7<br>`3.9` Mapeamento EER → Relacional<br>`3.10` Anomalias e diretrizes<br>`3.11` Dependências funcionais<br>`3.12` 1FN (atomicidade)<br>`3.13` 2FN (parcial)<br>`3.14` 3FN (transitiva)<br>`3.15` BCNF e desnormalização | • Elmasri Cap. 8 (8.1–8.5, pp. 180-194)<br>• Elmasri Cap. 9 (9.1–9.2, pp. 208-217)<br>• Elmasri Cap. 15 (15.1–15.6, pp. 356-378) & Cap. 16 (16.1–16.2, pp. 383-392)<br>• Machado Cap. 5 (pp. 103-106), Cap. 6 (pp. 123-159), Cap. 8 (pp. 178-204), Cap. 12 (pp. 232-242) |

### Frente BD II — Relacional, Álgebra Relacional e SQL (`bd2.json`)

| Módulo | Item da Ementa | Tópicos (`15`) | Referências Verificadas nos PDFs |
|---|---|---|---|
| **04 · `bd-relacional`** | Modelo relacional, atualizações e violações de integridade | `4.1` Domínio, tupla e relação<br>`4.2` Propriedades e `NULL`<br>`4.3` Superchave, candidata e PK<br>`4.4` Chave estrangeira (FK)<br>`4.5` Restrições de domínio/chave<br>`4.6` Integridade de entidade<br>`4.7` Integridade referencial<br>`4.8` `INSERT` e violações<br>`4.9` `DELETE` e violações<br>`4.10` `UPDATE` (PK vs. FK)<br>`4.11` `RESTRICT` / `NO ACTION`<br>`4.12` `CASCADE`<br>`4.13` `SET NULL` e `SET DEFAULT`<br>`4.14` Autorreferenciamento<br>`4.15` Restrições em SQLite/SQL | • Elmasri Cap. 3 (3.1–3.3, pp. 57-71)<br>• Elmasri Cap. 4 (4.1–4.2, pp. 77-82) & Cap. 5 (5.2, pp. 106-107)<br>• Machado Cap. 3 (pp. 40-62) & Cap. 14 (p. 322) |
| **05 · `bd-algebra`** | Álgebra Relacional | `5.1` Fechamento e álgebra procedural<br>`5.2` Seleção ($\sigma$)<br>`5.3` Projeção ($\pi$)<br>`5.4` Composição e Renomear ($\rho$)<br>`5.5` União ($\cup$) e Interseção ($\cap$)<br>`5.6` Diferença ($R - S$)<br>`5.7` Produto Cartesiano ($\times$)<br>`5.8` Junção Theta e Equijunção<br>`5.9` Junção Natural ($*$)<br>`5.10` Divisão ($\div$)<br>`5.11` Agregação/Agrupamento ($\mathcal{F}$)<br>`5.12` Junções externas e semijunção<br>`5.13` Consultas base EMPRESA<br>`5.14` Árvores e otimização heurística<br>`5.15` Álgebra $\leftrightarrow$ SQL | • Elmasri Cap. 6 (6.1–6.5, pp. 115-135)<br>• Elmasri Cap. 19 (19.1 & 19.7, pp. 478, 491-497)<br>• Machado Cap. 13 (pp. 243-302) |
| **06 · `bd-sql`** | Linguagem SQL | `6.1` DDL `CREATE TABLE` e constraints<br>`6.2` `ALTER` / `DROP TABLE`<br>`6.3` DML `INSERT`/`UPDATE`/`DELETE`<br>`6.4` `SELECT` + `WHERE`/`LIKE`/`IN`/`BETWEEN`<br>`6.5` `IS NULL` e `DISTINCT`<br>`6.6` `ORDER BY`, `LIMIT` e `AS`<br>`6.7` `INNER`/`LEFT`/`SELF JOIN`<br>`6.8` `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`<br>`6.9` `GROUP BY` e `HAVING`<br>`6.10` Subconsultas (`IN`, `ANY`, `ALL`)<br>`6.11` Correlacionadas e `EXISTS`<br>`6.12` `UNION`/`INTERSECT`/`EXCEPT`<br>`6.13` `VIEW`, `GRANT` e `REVOKE`<br>`6.14` Índices (`CREATE INDEX`)<br>`6.15` Transações e `TRIGGERS` | • Elmasri Cap. 4 (4.1–4.5, pp. 76-92)<br>• Elmasri Cap. 5 (5.1–5.4, pp. 95-111)<br>• Elmasri Cap. 13 (13.4, pp. 339-341) & Cap. 18 (18.1–18.3, pp. 443-463)<br>• Machado Cap. 11 (pp. 224-228) & Cap. 14 (pp. 307-379) |

---

## Inventário Quantitativo Esperado
- **Tópicos:** `6 × 15 = 90` (`bd-1-1`..`bd-6-15`)
- **MCQs (A–E, 5 explicações):** `6 × 30 = 180`
- **Certo / Errado:** `6 × 10 = 60`
- **Problemas Clássicos:** `6 × 2 = 12`
- **Simulados (2h, 14 questões c/ `sql` executado em `sql.js`):** `6` (`bd-sim-1`..`bd-sim-6`)
- **Cheat Sheet:** `4` painéis (2 em `bd1.json`, 2 em `bd2.json`)
