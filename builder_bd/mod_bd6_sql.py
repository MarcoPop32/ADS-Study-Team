# -*- coding: utf-8 -*-
"""Módulo BD 06 — Linguagem SQL Completa (Frente BD II)."""
from __future__ import annotations


TOPICS = [
    {
        "id": "bd-6-1",
        "num": "6.1",
        "title": "Visão Geral da SQL e DDL: CREATE TABLE, Tipos e Constraints",
        "pdfRef": "Elmasri Cap. 4 (4.1-4.2, pp. 77-82); Machado Cap. 14 (pp. 307-318)",
        "summary": (
            "Domine os subconjuntos da linguagem SQL (DDL, DML, DQL, DCL e TCL) e aprenda a definir "
            "esquemas relacionais robustos com CREATE TABLE, tipos de dados e restrições de integridade."
        ),
        "conceptHtml": (
            "<p>A <strong>SQL (Structured Query Language)</strong> é a linguagem declarativa padrão para SGBDs relacionais. "
            "Ao contrário de linguagens imperativas como C ou Java, na SQL você descreve <em>o que</em> deseja obter ou restringir, "
            "e o otimizador do SGBD decide <em>como</em> executar o plano de acesso.</p>"
            "<p><strong>Analogia:</strong> Criar uma tabela com DDL é como construir a planta estrutural e as regras de alvará de um prédio: "
            "antes de qualquer morador (tupla) entrar, o engenheiro define o tipo de cada cômodo (tipo de dado) e as travas de segurança "
            "(<code>PRIMARY KEY</code>, <code>FOREIGN KEY</code>, <code>CHECK</code>, <code>UNIQUE</code>, <code>NOT NULL</code>).</p>"
            "<ul>"
            "<li><strong>Subconjuntos da SQL:</strong> <strong>DDL</strong> (<code>CREATE</code>, <code>ALTER</code>, <code>DROP</code>), "
            "<strong>DML</strong> (<code>INSERT</code>, <code>UPDATE</code>, <code>DELETE</code>), "
            "<strong>DQL</strong> (<code>SELECT</code>), <strong>DCL</strong> (<code>GRANT</code>, <code>REVOKE</code>) e "
            "<strong>TCL</strong> (<code>BEGIN</code>, <code>COMMIT</code>, <code>ROLLBACK</code>).</li>"
            "<li><strong>Tipos principais:</strong> inteiros (<code>INT</code>, <code>BIGINT</code>), exatos decimais (<code>NUMERIC(p,s)</code>/<code>DECIMAL(p,s)</code> — essenciais para dinheiro), "
            "texto fixo/variável (<code>CHAR(n)</code> vs <code>VARCHAR(n)</code>), datas/horas (<code>DATE</code>, <code>TIMESTAMP</code>) e booleanos (<code>BOOLEAN</code>).</li>"
            "<li><strong>Constraints (Restrições):</strong> <code>PRIMARY KEY</code> (unicidade + não nulidade), <code>UNIQUE</code> (chave alternativa), "
            "<code>NOT NULL</code>, <code>DEFAULT</code>, <code>CHECK (cond)</code> (regra de domínio) e <code>FOREIGN KEY ... REFERENCES ... ON DELETE / ON UPDATE</code>.</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (Árvore B+ &harr; Índices):</strong> Em Java/JDBC, uma tabela definida via <code>CREATE TABLE</code> "
            "espelha uma classe de modelo (<code>Aluno</code>, <code>Matricula</code>), onde cada constraint no banco blinda invariantes que não deveriam depender só de validações na aplicação; "
            "além disso, declarar <code>PRIMARY KEY</code> ou <code>UNIQUE</code> faz o SGBD criar automaticamente um índice em <strong>Árvore B+</strong> para garantir busca e verificação de unicidade em <code>O(log n)</code> páginas de disco.</p>"
        ),
        "language": "sql",
        "code": """CREATE TABLE curso (
    id_curso   INT PRIMARY KEY,
    sigla      VARCHAR(10) NOT NULL UNIQUE,
    nome       VARCHAR(80) NOT NULL,
    carga_h    INT NOT NULL CHECK (carga_h > 0)
);

CREATE TABLE aluno (
    matricula  CHAR(10) PRIMARY KEY,
    nome       VARCHAR(100) NOT NULL,
    email      VARCHAR(120) UNIQUE,
    cr         NUMERIC(4,2) DEFAULT 0.00 CHECK (cr >= 0.00 AND cr <= 10.00),
    id_curso   INT NOT NULL,
    CONSTRAINT fk_aluno_curso
        FOREIGN KEY (id_curso) REFERENCES curso(id_curso)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
);""",
        "logicSteps": [
            "Crie primeiro as tabelas referenciadas (curso) antes das tabelas que possuem chave estrangeira (aluno) para evitar erro de dependência.",
            "Nomeie constraints explícitas (CONSTRAINT fk_aluno_curso ...) para facilitar futuras alterações via ALTER TABLE e leitura de logs de erro.",
            "Use NUMERIC(4,2) para notas ou valores monetários em vez de FLOAT/REAL, evitando erros de arredondamento binário.",
            "Defina ações referenciais ON DELETE RESTRICT (impede apagar curso com alunos) e ON UPDATE CASCADE (propaga alteração de id_curso).",
        ],
        "pitfall": (
            "Usar <code>FLOAT</code> para valores monetários ou esquecer que em SQL padrão a constraint <code>UNIQUE</code> "
            "permite múltiplos valores <code>NULL</code> (pois <code>NULL != NULL</code> na lógica trivalente), ao contrário da <code>PRIMARY KEY</code> "
            "que impõe implicitamente <code>NOT NULL</code> + <code>UNIQUE</code>."
        ),
        "memoryDiagram": {
            "caption": "Dicionário de Dados (Catálogo) validando tuplas antes da gravação na página de dados.",
            "cells": [
                {"idx": 0, "addr": "CAT:curso", "val": "PK(id_curso) | UQ(sigla) | CHK(carga_h>0)", "tag": "Metadados DDL", "state": "active"},
                {"idx": 1, "addr": "CAT:aluno", "val": "PK(matricula) | FK(id_curso)->curso", "tag": "Integridade Ref.", "state": "active"},
                {"idx": 2, "addr": "ROW#1", "val": "20260001 | Ana | cr=8.50 | id_curso=1", "tag": "ACEITA", "state": "modified"},
                {"idx": 3, "addr": "ROW#2", "val": "20260002 | Rui | cr=12.0 | id_curso=1", "tag": "REJEITADA (CHECK)", "state": "eof"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-1",
                "tabLabel": "Validação DDL",
                "badge": "Constraints • Catálogo",
                "title": "Ordem de verificação de constraints na criação e inserção",
                "desc": "Acompanhe como o SGBD valida domínio, CHECK, UNIQUE e FK passo a passo.",
                "kind": "1d",
                "codeLines": [
                    "CREATE TABLE curso (id_curso INT PK, carga_h INT CHECK(carga_h > 0));",
                    "CREATE TABLE aluno (mat CHAR(10) PK, cr NUMERIC(4,2) CHECK(cr<=10), id_curso INT FK);",
                    "INSERT INTO curso VALUES (1, 2400);",
                    "INSERT INTO aluno VALUES ('20260001', 9.20, 1); -- OK",
                    "INSERT INTO aluno VALUES ('20260002', 11.50, 99); -- Violação!",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"catalogo": "curso registrada", "indice_pk": "B+-tree(id_curso)"},
                        "note": "Tabela pai curso é criada no catálogo junto ao índice automático da chave primária.",
                        "cells": [
                            {"idx": 0, "label": "curso", "val": "vazia", "active": True},
                            {"idx": 1, "label": "aluno", "val": "não existe", "active": False},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"catalogo": "aluno registrada", "fk": "id_curso -> curso(id_curso)"},
                        "note": "Tabela filha aluno registra a FK apontando para a PK de curso.",
                        "cells": [
                            {"idx": 0, "label": "curso", "val": "0 tuplas", "active": False},
                            {"idx": 1, "label": "aluno", "val": "0 tuplas (FK ativa)", "active": True},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"carga_h": "2400 > 0", "status": "COMMIT"},
                        "note": "Tupla (1, 2400) passa no CHECK e é gravada em curso.",
                        "cells": [
                            {"idx": 0, "label": "curso", "val": "[(1, 2400)]", "state": "modified"},
                            {"idx": 1, "label": "aluno", "val": "0 tuplas", "active": False},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"mat": "20260001", "cr": "9.20 <= 10", "fk_1": "existe em curso"},
                        "note": "PK única, CHECK válido e FK=1 encontrada no índice B+ de curso: inserção aceita.",
                        "cells": [
                            {"idx": 0, "label": "curso", "val": "[(1, 2400)]", "active": False},
                            {"idx": 1, "label": "aluno", "val": "[('20260001', 9.20, 1)]", "state": "modified"},
                        ],
                    },
                    {
                        "line": 4,
                        "vars": {"cr": "11.50 (FALHA CHECK)", "fk_99": "ausente (FALHA FK)"},
                        "note": "Registro rejeitado e descartado: integridade de domínio (cr>10) e referencial (99 inexistente) preservadas.",
                        "cells": [
                            {"idx": 0, "label": "curso", "val": "[(1, 2400)]", "active": False},
                            {"idx": 1, "label": "aluno", "val": "inalterada (1 tupla)", "state": "eof"},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "bd-6-2",
        "num": "6.2",
        "title": "ALTER TABLE, DROP TABLE e Modificação de Esquemas",
        "pdfRef": "Elmasri Cap. 5 (5.4, pp. 110-111); Machado Cap. 14 (pp. 319-321)",
        "summary": (
            "Evolua tabelas em produção sem perder dados com ALTER TABLE (ADD, DROP, ALTER COLUMN, ADD CONSTRAINT) "
            "e remova estruturas com segurança usando DROP TABLE e TRUNCATE."
        ),
        "conceptHtml": (
            "<p>Esquemas reais evoluem ao longo do ciclo de vida do software. Os comandos <strong>ALTER TABLE</strong> e "
            "<strong>DROP TABLE</strong> permitem adaptar colunas, restrições e tabelas já existentes no catálogo do SGBD.</p>"
            "<p><strong>Analogia:</strong> Se <code>CREATE TABLE</code> constrói a prateleira de um arquivo, <code>ALTER TABLE</code> é a reforma "
            "com a loja aberta (adicionar uma divisória ou trava sem jogar os documentos fora), enquanto <code>DROP TABLE</code> demole a estante inteira (estrutura + dados).</p>"
            "<ul>"
            "<li><strong>Adicionar coluna:</strong> <code>ALTER TABLE t ADD COLUMN col tipo [DEFAULT v];</code>. Se a tabela já tiver linhas e a coluna for <code>NOT NULL</code>, um <code>DEFAULT</code> é obrigatório.</li>"
            "<li><strong>Adicionar/Remover constraint:</strong> <code>ALTER TABLE t ADD CONSTRAINT nome CHECK (...);</code> e <code>ALTER TABLE t DROP CONSTRAINT nome;</code>.</li>"
            "<li><strong>Remover ou renomear coluna:</strong> <code>DROP COLUMN</code> remove metadados e valores; <code>RENAME COLUMN a TO b</code> renomeia preservando dados.</li>"
            "<li><strong>DROP TABLE vs TRUNCATE TABLE vs DELETE:</strong> <code>DROP TABLE</code> apaga dados e definição do esquema; <code>TRUNCATE</code> esvazia todas as linhas (DDL rápida, geralmente não aciona triggers por linha); <code>DELETE</code> é DML linha a linha e aceita <code>WHERE</code>.</li>"
            "<li><strong>CASCADE vs RESTRICT no DROP:</strong> <code>DROP TABLE curso RESTRICT</code> falha se houver FKs ou Views dependentes; <code>CASCADE</code> remove a tabela e as dependências associadas (perigoso em produção!).</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (Árvore B+ &harr; Índices):</strong> Em projetos Java com JDBC ou ferramentas de migração (Flyway/Liquibase), "
            "cada mudança em uma classe de entidade exige um script versionado de <code>ALTER TABLE</code> para manter o esquema sincronizado; "
            "internamente, adicionar uma constraint <code>UNIQUE</code> ou remover uma coluna indexada dispara a criação ou reconstrução da <strong>Árvore B+</strong> correspondente no armazenamento.</p>"
        ),
        "language": "sql",
        "code": """-- 1. Evoluindo esquema existente sem perder registros
ALTER TABLE aluno
    ADD COLUMN ativo BOOLEAN NOT NULL DEFAULT TRUE;

ALTER TABLE aluno
    ADD CONSTRAINT chk_aluno_nome CHECK (LENGTH(TRIM(nome)) >= 3);

ALTER TABLE aluno
    RENAME COLUMN email TO email_institucional;

-- 2. Removendo restrição nomeada antes de alterar coluna
ALTER TABLE aluno
    DROP CONSTRAINT chk_aluno_nome;

-- 3. Remoção segura de tabela (falha se houver dependentes)
DROP TABLE IF EXISTS matricula_temp RESTRICT;""",
        "logicSteps": [
            "Ao incluir coluna NOT NULL em tabela povoada, forneça DEFAULT para preencher as tuplas antigas automaticamente.",
            "Dê nomes previsíveis às constraints para conseguir removê-las com DROP CONSTRAINT sem consultar códigos gerados pelo SGBD.",
            "Prefira DROP TABLE ... RESTRICT (padrão seguro) em vez de CASCADE para não destruir views ou FKs de outros módulos sem perceber.",
            "Lembre-se que DDL pode provocar commit implícito em alguns SGBDs (como MySQL/Oracle), encerrando transações pendentes.",
        ],
        "pitfall": (
            "Confundir <code>DELETE FROM tabela</code> (DML: remove linhas, pode usar <code>WHERE</code> e gera log reversível linha a linha), "
            "<code>TRUNCATE TABLE tabela</code> (esvazia a tabela inteira desalocando páginas, mas mantém a estrutura) e "
            "<code>DROP TABLE tabela</code> (destrói os dados <strong>e</strong> a definição da tabela no catálogo)."
        ),
        "memoryDiagram": {
            "caption": "Diferença estrutural entre DELETE, TRUNCATE e DROP TABLE no catálogo e nas páginas.",
            "cells": [
                {"idx": 0, "addr": "DELETE", "val": "Esquema: MANTIDO | Linhas: filtradas | Log: por tupla", "tag": "DML reversível", "state": "normal"},
                {"idx": 1, "addr": "TRUNCATE", "val": "Esquema: MANTIDO | Linhas: 0 | Páginas: desalocadas", "tag": "DDL reset", "state": "modified"},
                {"idx": 2, "addr": "DROP", "val": "Esquema: REMOVIDO | Linhas: REMOVIDAS | Índices: REMOVIDOS", "tag": "Demolição", "state": "eof"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-2",
                "tabLabel": "Evolução de Esquema",
                "badge": "ALTER & DROP • DDL",
                "title": "Mutação do esquema da tabela aluno com dados preservados",
                "desc": "Veja como as colunas e restrições no catálogo evoluem a cada comando DDL.",
                "kind": "1d",
                "codeLines": [
                    "-- Estado inicial: aluno(matricula, nome, email)",
                    "ALTER TABLE aluno ADD COLUMN ativo BOOLEAN NOT NULL DEFAULT TRUE;",
                    "ALTER TABLE aluno RENAME COLUMN email TO email_inst;",
                    "ALTER TABLE aluno DROP COLUMN email_inst;",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"colunas": "3 (matricula, nome, email)", "tuplas": "2"},
                        "note": "Tabela original possui 3 colunas e 2 alunos cadastrados.",
                        "cells": [
                            {"idx": 0, "label": "Colunas", "val": "matricula | nome | email", "active": True},
                            {"idx": 1, "label": "Tupla 1", "val": "202601 | Ana | ana@if.edu", "active": False},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"colunas": "4", "nova_col": "ativo=TRUE (DEFAULT)"},
                        "note": "A coluna ativo é anexada e todas as tuplas existentes recebem TRUE pelo DEFAULT.",
                        "cells": [
                            {"idx": 0, "label": "Colunas", "val": "matricula | nome | email | ativo", "state": "modified"},
                            {"idx": 1, "label": "Tupla 1", "val": "202601 | Ana | ana@if.edu | TRUE", "state": "modified"},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"colunas": "4", "rename": "email -> email_inst"},
                        "note": "Apenas o metadado no catálogo muda; nenhum dado físico precisa ser reescrito.",
                        "cells": [
                            {"idx": 0, "label": "Colunas", "val": "matricula | nome | email_inst | ativo", "active": True},
                            {"idx": 1, "label": "Tupla 1", "val": "202601 | Ana | ana@if.edu | TRUE", "active": False},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"colunas": "3", "removida": "email_inst"},
                        "note": "A coluna email_inst e seus valores deixam de fazer parte do esquema visível.",
                        "cells": [
                            {"idx": 0, "label": "Colunas", "val": "matricula | nome | ativo", "state": "eof"},
                            {"idx": 1, "label": "Tupla 1", "val": "202601 | Ana | TRUE", "state": "modified"},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "bd-6-3",
        "num": "6.3",
        "title": "DML Completa: INSERT, UPDATE e DELETE com Segurança",
        "pdfRef": "Elmasri Cap. 4 (4.4, pp. 89-91); Machado Cap. 14 (pp. 359-364)",
        "summary": (
            "Manipule registros com segurança usando INSERT explícito e multi-linha, UPDATE condicional "
            "e DELETE protegido contra atualizações em massa acidentais."
        ),
        "conceptHtml": (
            "<p>A <strong>DML (Data Manipulation Language)</strong> altera o estado dos dados armazenados nas tabelas mantendo "
            "todas as restrições de integridade definidas na DDL.</p>"
            "<p><strong>Analogia:</strong> Executar <code>UPDATE</code> ou <code>DELETE</code> sem cláusula <code>WHERE</code> é como "
            "emitir uma ordem de demolição ou reajuste salarial para todo o prédio em vez de especificar o apartamento exato — o SGBD executa literalmente o que foi pedido.</p>"
            "<ul>"
            "<li><strong>INSERT com lista de colunas:</strong> <code>INSERT INTO tab (c1, c2) VALUES (v1, v2);</code> é imune a futuras adições de colunas e aciona valores <code>DEFAULT</code> para colunas omitidas.</li>"
            "<li><strong>INSERT ... SELECT:</strong> copia ou transforma linhas de uma consulta diretamente para outra tabela em um único comando atômico.</li>"
            "<li><strong>UPDATE ... SET ... WHERE:</strong> modifica apenas as linhas que satisfazem o predicado <code>WHERE</code>; sem <code>WHERE</code>, atualiza 100% da tabela.</li>"
            "<li><strong>DELETE FROM ... WHERE:</strong> remove apenas as tuplas que passam no <code>WHERE</code>; se uma tupla for referenciada por FK com <code>RESTRICT</code>, o comando falha integralmente.</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (Árvore B+ &harr; Índices):</strong> No JDBC, operações DML usam <code>PreparedStatement.executeUpdate()</code> "
            "(retornando um <code>int</code> com a contagem de linhas afetadas) e parâmetros <code>?</code> para impedir <em>SQL Injection</em> (como <code>' OR '1'='1</code> em um <code>DELETE</code>); "
            "em Estruturas de Dados, cada <code>INSERT</code>, <code>DELETE</code> ou <code>UPDATE</code> em coluna indexada atualiza não apenas o arquivo de dados, mas também os nós folha da <strong>Árvore B+</strong>.</p>"
        ),
        "language": "sql",
        "code": """-- INSERT explícito (seguro contra mudanças de ordem de colunas)
INSERT INTO curso (id_curso, sigla, nome, carga_h)
VALUES
    (1, 'TADS', 'Tecnologia em Análise e Desenv. de Sistemas', 2400),
    (2, 'BCC',  'Bacharelado em Ciência da Computação', 3200);

-- INSERT ... SELECT para arquivar egressos
INSERT INTO aluno_historico (matricula, nome, cr)
SELECT matricula, nome, cr
FROM aluno
WHERE cr >= 9.00;

-- UPDATE seguro: teste antes com SELECT e filtre pela PK
UPDATE aluno
SET cr = ROUND(cr + 0.50, 2)
WHERE matricula = '20260001' AND cr <= 9.50;

-- DELETE seguro com WHERE específico
DELETE FROM aluno
WHERE matricula = '20260099';""",
        "logicSteps": [
            "Sempre liste explicitamente os nomes das colunas no INSERT INTO tabela (col1, col2) para evitar quebra se o esquema mudar.",
            "Antes de rodar UPDATE ou DELETE em produção, execute um SELECT com o mesmo WHERE para conferir quantas linhas serão afetadas.",
            "Envie comandos DML dentro de uma transação (BEGIN ... COMMIT) para poder acionar ROLLBACK se a contagem de linhas afetadas surpreender.",
            "Verifique políticas ON DELETE (RESTRICT, CASCADE, SET NULL) quando o DELETE atingir uma tabela pai.",
        ],
        "pitfall": (
            "Escrever <code>UPDATE funcionario SET salario = salario * 1.10;</code> ou <code>DELETE FROM pedido;</code> esquecendo o <code>WHERE</code>, "
            "ou usar <code>INSERT INTO tabela VALUES (...)</code> posicional sem listar colunas, quebrando o código quando uma coluna <code>DEFAULT</code> é adicionada."
        ),
        "memoryDiagram": {
            "caption": "Fluxo seguro de DML: validação prévia, atualização da tabela e manutenção dos índices B+.",
            "cells": [
                {"idx": 0, "addr": "STEP 1", "val": "SELECT * FROM aluno WHERE mat='20260001'", "tag": "Pré-checagem", "state": "active"},
                {"idx": 1, "addr": "STEP 2", "val": "BEGIN; UPDATE ... WHERE mat='20260001'", "tag": "1 linha afetada", "state": "modified"},
                {"idx": 2, "addr": "STEP 3", "val": "Atualiza tupla + Árvore B+ (se indexado)", "tag": "Consistência", "state": "normal"},
                {"idx": 3, "addr": "STEP 4", "val": "COMMIT (ou ROLLBACK se erro)", "tag": "Durabilidade", "state": "active"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-3",
                "tabLabel": "DML Passo a Passo",
                "badge": "INSERT / UPDATE / DELETE",
                "title": "Rastreamento de INSERT, UPDATE condicional e DELETE",
                "desc": "Observe o estado da tabela produto durante três comandos DML consecutivos.",
                "kind": "1d",
                "codeLines": [
                    "INSERT INTO prod (id, nome, preco) VALUES (1,'SSD',300), (2,'RAM',200);",
                    "UPDATE prod SET preco = preco * 1.10 WHERE id = 2;",
                    "DELETE FROM prod WHERE preco < 250;",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"afetadas": "2", "id=1": "SSD (300)", "id=2": "RAM (200)"},
                        "note": "INSERT multi-linha cria as duas tuplas na tabela prod.",
                        "cells": [
                            {"idx": 0, "label": "id=1", "val": "SSD | 300.00", "state": "modified"},
                            {"idx": 1, "label": "id=2", "val": "RAM | 200.00", "state": "modified"},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"where": "id = 2", "afetadas": "1", "novo_preco": "220.00"},
                        "note": "Apenas id=2 satisfaz WHERE id = 2; seu preço sobe 10% para 220.00.",
                        "cells": [
                            {"idx": 0, "label": "id=1", "val": "SSD | 300.00", "active": False},
                            {"idx": 1, "label": "id=2", "val": "RAM | 220.00", "state": "modified"},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"where": "preco < 250", "afetadas": "1 (id=2)"},
                        "note": "id=2 (220 < 250) é removido; id=1 (300) permanece intacto.",
                        "cells": [
                            {"idx": 0, "label": "id=1", "val": "SSD | 300.00", "active": True},
                            {"idx": 1, "label": "id=2", "val": "REMOVIDO", "state": "eof"},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "bd-6-4",
        "num": "6.4",
        "title": "Estrutura SELECT...FROM...WHERE e Predicados (LIKE, IN, BETWEEN)",
        "pdfRef": "Elmasri Cap. 4 (4.3 & 4.5, pp. 82-88, 91); Machado Cap. 14 (pp. 323-334)",
        "summary": (
            "Relacione SELECT/FROM/WHERE à Álgebra Relacional (projeção e seleção) e domine filtros "
            "expressivos com operadores lógicos, LIKE, IN e BETWEEN."
        ),
        "conceptHtml": (
            "<p>A consulta básica <code>SELECT lista_colunas FROM tabela WHERE condicao</code> implementa diretamente dois "
            "operadores da Álgebra Relacional: <code>FROM + WHERE</code> correspondem à <strong>seleção (σ)</strong> e a lista "
            "de atributos após <code>SELECT</code> corresponde à <strong>projeção (π)</strong> (com a diferença de SQL preservar duplicatas por padrão).</p>"
            "<p><strong>Analogia:</strong> Pense no <code>FROM</code> como abrir a pasta de fichas, no <code>WHERE</code> como um filtro de "
            "peneira que descarta fichas indesejadas e no <code>SELECT</code> como uma máscara de papel que só deixa visíveis certos campos de cada ficha aprovada.</p>"
            "<ul>"
            "<li><strong>Operadores lógicos e precedência:</strong> <code>NOT</code> tem maior precedência, seguido de <code>AND</code> e por último <code>OR</code>. Use parênteses sempre que misturar <code>AND</code> e <code>OR</code>!</li>"
            "<li><strong>BETWEEN a AND b:</strong> intervalo <strong>fechado (inclusivo)</strong> equivalente a <code>x >= a AND x <= b</code>.</li>"
            "<li><strong>IN (v1, v2, ...):</strong> testa pertinência a uma lista discreta, equivalente a <code>x = v1 OR x = v2 ...</code>.</li>"
            "<li><strong>LIKE 'padrao':</strong> casamento de strings usando curingas <code>%</code> (zero ou mais caracteres) e <code>_</code> (exatamente 1 caractere).</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (Árvore B+ &harr; Índices):</strong> No JDBC, <code>stmt.executeQuery()</code> retorna um <code>ResultSet</code> "
            "(cursor iterado com <code>while (rs.next())</code>, semelhante a um <code>Iterator</code> em Java) contendo apenas as colunas projetadas; "
            "em Estruturas de Dados, um predicado <code>WHERE col BETWEEN 10 AND 50</code> ou <code>LIKE 'Ana%'</code> (prefixo fixo) aproveita a busca por intervalo em uma <strong>Árvore B+</strong>, "
            "ao passo que <code>LIKE '%ana%'</code> (curinga inicial) impede o uso de índice B+ padrão.</p>"
        ),
        "language": "sql",
        "code": """SELECT matricula, nome, cr
FROM aluno
WHERE (id_curso = 1 OR id_curso = 2)
  AND cr BETWEEN 7.00 AND 9.50
  AND nome LIKE 'M%'
  AND matricula IN ('20260001', '20260004', '20260010');""",
        "logicSteps": [
            "O SGBD inicia pela cláusula FROM (carrega a relação aluno) e aplica o filtro WHERE linha a linha.",
            "Os parênteses em (id_curso = 1 OR id_curso = 2) evitam que o AND tenha precedência indevida sobre o OR.",
            "BETWEEN 7.00 AND 9.50 inclui exatamente os extremos 7.00 e 9.50.",
            "LIKE 'M%' aceita qualquer nome iniciado com 'M' (ex.: 'Maria', 'M'), enquanto '_a%' exigiria exatamente 1 caractere antes do 'a'.",
        ],
        "pitfall": (
            "Misturar <code>AND</code> e <code>OR</code> sem parênteses! Em <code>WHERE curso = 1 OR curso = 2 AND cr >= 8</code>, "
            "como <code>AND</code> liga mais forte que <code>OR</code>, o SGBD avalia <code>curso = 1 OR (curso = 2 AND cr >= 8)</code>, "
            "deixando passar alunos do curso 1 com qualquer CR!"
        ),
        "memoryDiagram": {
            "caption": "Pipeline lógico inicial: FROM (3 linhas) -> WHERE (filtragem) -> SELECT (projeção).",
            "cells": [
                {"idx": 0, "addr": "TUPLA 1", "val": "Maria | curso=1 | cr=8.4 | LIKE 'M%'=T", "tag": "APROVADA", "state": "modified"},
                {"idx": 1, "addr": "TUPLA 2", "val": "João  | curso=1 | cr=9.0 | LIKE 'M%'=F", "tag": "DESCARTADA", "state": "eof"},
                {"idx": 2, "addr": "TUPLA 3", "val": "Marta | curso=2 | cr=6.5 | BETWEEN=F", "tag": "DESCARTADA", "state": "eof"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-4",
                "tabLabel": "Avaliação WHERE",
                "badge": "DQL • σ e π",
                "title": "Filtragem com BETWEEN, LIKE e IN sobre 3 alunos",
                "desc": "Acompanhe cada predicado sendo testado nas tuplas da tabela aluno.",
                "kind": "1d",
                "codeLines": [
                    "FROM aluno -- 3 tuplas carregadas",
                    "WHERE cr BETWEEN 7.0 AND 9.5",
                    "  AND nome LIKE 'A_a%'",
                    "SELECT matricula, nome;",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"candidatas": "3", "t1": "Ana(8.5)", "t2": "Alice(9.0)", "t3": "Ada(6.0)"},
                        "note": "FROM disponibiliza as 3 tuplas de aluno para avaliação.",
                        "cells": [
                            {"idx": 0, "label": "T1", "val": "Ana | 8.5", "active": True},
                            {"idx": 1, "label": "T2", "val": "Alice | 9.0", "active": True},
                            {"idx": 2, "label": "T3", "val": "Ada | 6.0", "active": True},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"filtro": "cr BETWEEN 7.0 AND 9.5", "aprovadas": "T1, T2"},
                        "note": "Ada (6.0) é eliminada por estar abaixo de 7.0; Ana e Alice seguem.",
                        "cells": [
                            {"idx": 0, "label": "T1", "val": "Ana | 8.5", "state": "modified"},
                            {"idx": 1, "label": "T2", "val": "Alice | 9.0", "state": "modified"},
                            {"idx": 2, "label": "T3", "val": "Ada | 6.0 (OUT)", "state": "eof"},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"filtro": "nome LIKE 'A_a%'", "aprovadas": "T1 (Ana)"},
                        "note": "'A_a%' exige 'A', 1 caractere qualquer ('_') e 'a': 'Ana' casa ('A'+'n'+'a'), enquanto 'Alice' falha pois o 3º caractere é 'i'.",
                        "cells": [
                            {"idx": 0, "label": "T1", "val": "Ana (MATCH)", "state": "modified"},
                            {"idx": 1, "label": "T2", "val": "Alice (OUT)", "state": "eof"},
                            {"idx": 2, "label": "T3", "val": "descartada", "state": "eof"},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"projecao": "(matricula, nome)", "linhas_saida": "1"},
                        "note": "SELECT projeta apenas matricula e nome da tupla sobrevivente (removendo cr do resultado).",
                        "cells": [
                            {"idx": 0, "label": "OUT#1", "val": "(101, 'Ana')", "active": True},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "bd-6-5",
        "num": "6.5",
        "title": "Tratamento de NULL (IS NULL / IS NOT NULL), Lógica Trivalente e DISTINCT",
        "pdfRef": "Elmasri Cap. 4 (4.3, pp. 86-88) & Cap. 5 (5.1, pp. 96-97); Machado Cap. 14 (p. 340)",
        "summary": (
            "Evite armadilhas clássicas de prova compreendendo a lógica trivalente (TRUE, FALSE, UNKNOWN), "
            "os operadores IS NULL / COALESCE e a eliminação de duplicatas com DISTINCT."
        ),
        "conceptHtml": (
            "<p>Em SQL, <strong>NULL</strong> não significa zero nem string vazia: representa <em>valor desconhecido, inaplicável ou ausente</em>. "
            "Por isso, qualquer comparação aritmética ou relacional envolvendo <code>NULL</code> (como <code>col = NULL</code> ou <code>col &lt;&gt; NULL</code>) "
            "resulta no terceiro valor lógico: <strong>UNKNOWN</strong> (e não <code>TRUE</code> ou <code>FALSE</code>).</p>"
            "<p><strong>Analogia:</strong> Se dois envelopes estão fechados com valores secretos dentro (<code>NULL</code>), perguntar 'eles contêm o mesmo valor?' "
            "não é nem verdadeiro nem falso — é <em>desconhecido</em> (<code>UNKNOWN</code>). A única pergunta objetiva é 'o envelope está vazio?' (<code>IS NULL</code>).</p>"
            "<ul>"
            "<li><strong>Tabela-verdade trivalente (3VL):</strong> <code>TRUE AND UNKNOWN = UNKNOWN</code>; <code>FALSE AND UNKNOWN = FALSE</code>; "
            "<code>TRUE OR UNKNOWN = TRUE</code>; <code>FALSE OR UNKNOWN = UNKNOWN</code>; <code>NOT UNKNOWN = UNKNOWN</code>.</li>"
            "<li><strong>Regra do WHERE:</strong> o filtro <code>WHERE</code> mantém a tupla <strong>somente</strong> quando a condição avalia para <code>TRUE</code>; tanto <code>FALSE</code> quanto <code>UNKNOWN</code> são descartados!</li>"
            "<li><strong>IS NULL / IS NOT NULL / COALESCE:</strong> use sempre <code>IS NULL</code> para testar ausência e <code>COALESCE(a, b, 0)</code> para retornar o primeiro valor não nulo.</li>"
            "<li><strong>DISTINCT:</strong> <code>SELECT DISTINCT col</code> elimina tuplas duplicadas da saída (tratando múltiplos <code>NULL</code>s como iguais apenas para agrupamento/<code>DISTINCT</code>!).</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (Árvore B+ &harr; Índices):</strong> Em Java/JDBC, um <code>INT</code> nulo no banco chega como <code>0</code> em <code>rs.getInt()</code> "
            "se você não verificar <code>rs.wasNull()</code> (ou usar <code>rs.getObject(..., Integer.class)</code>); "
            "em Estruturas de Dados, remover duplicatas com <code>DISTINCT</code> exige ordenação externa ou tabela Hash na memória, e índices em <strong>Árvore B+</strong> precisam definir posição explícita para chaves <code>NULL</code> (ou ignorá-las em índices parciais).</p>"
        ),
        "language": "sql",
        "code": """-- Errado: nunca retorna linhas porque NULL = NULL avalia UNKNOWN
-- SELECT nome FROM funcionario WHERE id_supervisor = NULL;

-- Correto: usar IS NULL / IS NOT NULL e COALESCE
SELECT
    nome,
    COALESCE(telefone, 'Não informado') AS contato
FROM cliente
WHERE email IS NOT NULL;

-- DISTINCT elimina combinações repetidas de (cidade, uf)
SELECT DISTINCT cidade, uf
FROM cliente;""",
        "logicSteps": [
            "Sempre use IS NULL ou IS NOT NULL para testar nulidade; nunca use = NULL ou != NULL.",
            "Lembre que em expressões aritméticas, 100 + NULL resulta em NULL (propaga nulidade), exigindo COALESCE(bonus, 0).",
            "Na cláusula WHERE, apenas resultado TRUE aprova a linha; UNKNOWN é tratado como rejeição.",
            "SELECT DISTINCT aplica-se a toda a lista de colunas projetadas na linha, não apenas à primeira coluna.",
        ],
        "pitfall": (
            "Achar que <code>SELECT * FROM func WHERE salario &gt; 3000 OR salario &lt;= 3000;</code> retorna todos os funcionários! "
            "Se houver funcionários com <code>salario IS NULL</code>, ambos os lados dão <code>UNKNOWN</code>, e "
            "<code>UNKNOWN OR UNKNOWN = UNKNOWN</code> — essas linhas somem silenciosamente do resultado!"
        ),
        "memoryDiagram": {
            "caption": "Avaliação da Lógica Trivalente (3VL) no WHERE com atributo comissao possivelmente NULL.",
            "cells": [
                {"idx": 0, "addr": "T1 (500)", "val": "comissao=NULL | comissao = NULL -> UNKNOWN", "tag": "DESCARTADA", "state": "eof"},
                {"idx": 1, "addr": "T2 (NULL)", "val": "comissao=NULL | comissao IS NULL -> TRUE", "tag": "APROVADA", "state": "modified"},
                {"idx": 2, "addr": "T3 (0)", "val": "comissao=0    | comissao = 0 -> TRUE", "tag": "APROVADA", "state": "active"},
                {"idx": 3, "addr": "3VL: NOT", "val": "NOT(UNKNOWN) = UNKNOWN (continua rejeitada)", "tag": "Armadilha!", "state": "eof"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-5",
                "tabLabel": "Lógica Trivalente 3VL",
                "badge": "NULL • UNKNOWN",
                "title": "Por que WHERE x = NULL falha e WHERE x IS NULL funciona",
                "desc": "Compare passo a passo a avaliação trivalente de 3 registros.",
                "kind": "1d",
                "codeLines": [
                    "-- Dados: T1(bonus=500), T2(bonus=NULL), T3(bonus=NULL)",
                    "SELECT id FROM func WHERE bonus <> 500;",
                    "SELECT id FROM func WHERE bonus IS NULL;",
                    "SELECT DISTINCT bonus FROM func;",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"T1": "500", "T2": "NULL", "T3": "NULL"},
                        "note": "Tabela func possui 1 valor conhecido (500) e 2 valores desconhecidos (NULL).",
                        "cells": [
                            {"idx": 0, "label": "T1", "val": "500", "active": True},
                            {"idx": 1, "label": "T2", "val": "NULL", "active": True},
                            {"idx": 2, "label": "T3", "val": "NULL", "active": True},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"T1": "FALSE", "T2": "UNKNOWN", "T3": "UNKNOWN", "saida": "0 linhas!"},
                        "note": "NULL <> 500 retorna UNKNOWN, não TRUE! Logo WHERE bonus <> 500 retorna conjunto vazio.",
                        "cells": [
                            {"idx": 0, "label": "T1", "val": "FALSE (OUT)", "state": "eof"},
                            {"idx": 1, "label": "T2", "val": "UNKNOWN (OUT)", "state": "eof"},
                            {"idx": 2, "label": "T3", "val": "UNKNOWN (OUT)", "state": "eof"},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"T1": "FALSE", "T2": "TRUE", "T3": "TRUE", "saida": "T2, T3"},
                        "note": "IS NULL testa o marcador de nulidade e retorna booleano estrito TRUE para T2 e T3.",
                        "cells": [
                            {"idx": 0, "label": "T1", "val": "FALSE", "active": False},
                            {"idx": 1, "label": "T2", "val": "TRUE (IN)", "state": "modified"},
                            {"idx": 2, "label": "T3", "val": "TRUE (IN)", "state": "modified"},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"valores_distintos": "{500, NULL}", "total": "2 linhas"},
                        "note": "DISTINCT colapsa múltiplos NULLs em uma única linha NULL na saída.",
                        "cells": [
                            {"idx": 0, "label": "OUT#1", "val": "500", "active": True},
                            {"idx": 1, "label": "OUT#2", "val": "NULL", "active": True},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "bd-6-6",
        "num": "6.6",
        "title": "ORDER BY, Paginação (LIMIT/OFFSET) e Aliases (AS)",
        "pdfRef": "Elmasri Cap. 4 (4.3 & 4.5, pp. 87-88, 91); Machado Cap. 14 (pp. 335-338)",
        "summary": (
            "Controle a apresentação final de resultados com ordenação multi-critério (ORDER BY ASC/DESC), "
            "paginação determinística (LIMIT/OFFSET) e apelidos (AS) de colunas e tabelas."
        ),
        "conceptHtml": (
            "<p>No modelo relacional, uma relação é um conjunto <em>não ordenado</em> de tuplas. Sem a cláusula <strong>ORDER BY</strong>, "
            "o SGBD não garante nenhuma ordem de retorno. O <code>ORDER BY</code> é uma das últimas etapas executadas, logo antes de <code>LIMIT/OFFSET</code>.</p>"
            "<p><strong>Analogia:</strong> Imagine um catálogo de livros em uma biblioteca digital: <code>ORDER BY categoria ASC, nota DESC</code> "
            "organiza as prateleiras alfabeticamente por tema e, dentro de cada tema, coloca os mais bem avaliados no topo; "
            "<code>LIMIT 10 OFFSET 20</code> exibe exatamente a página 3 (10 itens após pular os 20 primeiros).</p>"
            "<ul>"
            "<li><strong>Ordenação múltipla:</strong> <code>ORDER BY c1 DESC, c2 ASC</code> ordena por <code>c1</code> decrescente e usa <code>c2</code> crescente como desempate.</li>"
            "<li><strong>Aliases (AS):</strong> <code>expr AS apelido</code> renomeia colunas na saída (visível no <code>ORDER BY</code>, mas <strong>não</strong> no <code>WHERE</code>!). Aliases de tabela (<code>FROM aluno AS a</code>) reduzem verbosidade em junções.</li>"
            "<li><strong>Paginação (LIMIT/OFFSET ou FETCH FIRST):</strong> sempre use <code>ORDER BY</code> com chave de desempate única (como <code>id</code>) antes de <code>LIMIT/OFFSET</code> para evitar resultados instáveis entre páginas.</li>"
            "<li><strong>Posição de NULL no ORDER BY:</strong> em SQLite/MySQL <code>NULL</code> vem primeiro em <code>ASC</code>; em PostgreSQL/Oracle vem por último (ou use <code>NULLS LAST</code> / <code>NULLS FIRST</code>).</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (Ordenação &amp; Árvore B+):</strong> Em aplicações Java/JDBC paginadas (como telas Web REST com <code>page</code> e <code>size</code>), "
            "<code>OFFSET = page * size</code> evita carregar milhares de objetos <code>DTO</code> na memória da JVM; "
            "em Estruturas de Dados, se a coluna do <code>ORDER BY</code> possuir um índice em <strong>Árvore B+</strong>, o SGBD já lê as folhas em sequência ordenada em <code>O(k)</code> em vez de executar um <em>External Merge Sort</em> de custo <code>O(n log n)</code>!</p>"
        ),
        "language": "sql",
        "code": """SELECT
    p.id_produto AS codigo,
    p.nome       AS produto,
    p.preco * 0.90 AS preco_avista
FROM produto AS p
WHERE p.estoque > 0
ORDER BY preco_avista DESC, p.id_produto ASC
LIMIT 5 OFFSET 5; -- Página 2 (itens 6 a 10)""",
        "logicSteps": [
            "O alias preco_avista definido no SELECT pode ser usado no ORDER BY porque ORDER BY executa após o SELECT.",
            "Não tente usar preco_avista no WHERE, pois WHERE executa antes do SELECT e ainda não conhece esse apelido.",
            "Adicione p.id_produto ASC como critério de desempate para tornar a paginação determinística.",
            "LIMIT 5 OFFSET 5 descarta os 5 primeiros registros ordenados e retorna os 5 seguintes.",
        ],
        "pitfall": (
            "Usar um alias criado no <code>SELECT</code> dentro do <code>WHERE</code> (ex.: <code>SELECT preco * 0.9 AS p_desc FROM prod WHERE p_desc &lt; 100</code>) "
            "causa erro de coluna inexistente em SQL padrão, pois <code>WHERE</code> é avaliado antes de <code>SELECT</code>!"
        ),
        "memoryDiagram": {
            "caption": "Ordem tardia de ORDER BY e recorte de janela por LIMIT 2 OFFSET 1.",
            "cells": [
                {"idx": 0, "addr": "POS 0", "val": "Mouse (90.00)", "tag": "OFFSET pula", "state": "eof"},
                {"idx": 1, "addr": "POS 1", "val": "Teclado (180.00)", "tag": "LIMIT pega #1", "state": "modified"},
                {"idx": 2, "addr": "POS 2", "val": "Monitor (900.00)", "tag": "LIMIT pega #2", "state": "modified"},
                {"idx": 3, "addr": "POS 3", "val": "Notebook (3500.00)", "tag": "Fora do LIMIT", "state": "normal"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-6",
                "tabLabel": "ORDER BY + LIMIT",
                "badge": "Ordenação & Paginação",
                "title": "Execução de Alias, ORDER BY composto e LIMIT/OFFSET",
                "desc": "Acompanhe a transformação da saída ordenada e paginada.",
                "kind": "1d",
                "codeLines": [
                    "FROM item -- [(1,'B',20), (2,'A',20), (3,'C',10)]",
                    "SELECT id, nome, preco * 2 AS dobro",
                    "ORDER BY dobro DESC, id ASC",
                    "LIMIT 2 OFFSET 1;",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"linhas": "3", "ordem": "arbitrária"},
                        "note": "FROM traz as 3 linhas sem garantia de ordem.",
                        "cells": [
                            {"idx": 0, "label": "R1", "val": "(1, 'B', 20)", "active": True},
                            {"idx": 1, "label": "R2", "val": "(2, 'A', 20)", "active": True},
                            {"idx": 2, "label": "R3", "val": "(3, 'C', 10)", "active": True},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"alias": "dobro = preco * 2"},
                        "note": "SELECT calcula a expressão e cria o alias dobro para cada linha.",
                        "cells": [
                            {"idx": 0, "label": "R1", "val": "(1, 'B', 40)", "state": "modified"},
                            {"idx": 1, "label": "R2", "val": "(2, 'A', 40)", "state": "modified"},
                            {"idx": 2, "label": "R3", "val": "(3, 'C', 20)", "state": "modified"},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"criterio1": "dobro DESC", "empate": "id 1 < id 2"},
                        "note": "dobro=40 empata entre id=1 e id=2; o desempate id ASC coloca id=1 antes de id=2.",
                        "cells": [
                            {"idx": 0, "label": "#0", "val": "(1, 'B', 40)", "active": True},
                            {"idx": 1, "label": "#1", "val": "(2, 'A', 40)", "active": True},
                            {"idx": 2, "label": "#2", "val": "(3, 'C', 20)", "active": False},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"offset": "1 (pula #0)", "limit": "2 (#1 e #2)"},
                        "note": "OFFSET 1 descarta (1, 'B', 40); LIMIT 2 entrega exatamente [(2,'A',40), (3,'C',20)].",
                        "cells": [
                            {"idx": 0, "label": "PULA", "val": "(1, 'B', 40)", "state": "eof"},
                            {"idx": 1, "label": "OUT#1", "val": "(2, 'A', 40)", "state": "modified"},
                            {"idx": 2, "label": "OUT#2", "val": "(3, 'C', 20)", "state": "modified"},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "bd-6-7",
        "num": "6.7",
        "title": "Junções em SQL: INNER JOIN, LEFT/RIGHT JOIN, SELF JOIN",
        "pdfRef": "Elmasri Cap. 5 (5.1, pp. 101-104); Machado Cap. 14 (pp. 343-354)",
        "summary": (
            "Combine dados normalizados de múltiplas tabelas com sintaxe explícita JOIN...ON, "
            "preservando linhas sem correspondência via OUTER JOIN e modelando hierarquias com SELF JOIN."
        ),
        "conceptHtml": (
            "<p>Como a normalização separa entidades em tabelas distintas para evitar redundância, as <strong>junções (JOINs)</strong> "
            "reconstroem os vínculos combinando tuplas que satisfazem uma condição de junção (geralmente <code>FK = PK</code>).</p>"
            "<p><strong>Analogia:</strong> Um <code>INNER JOIN</code> entre Clientes e Pedidos é uma lista de casais convidados onde só entra quem tem par; "
            "já o <code>LEFT JOIN</code> garante que <em>todos</em> os Clientes da lista da esquerda entrem na festa — os que não fizeram pedidos aparecem acompanhados de cadeiras vazias (<code>NULL</code>).</p>"
            "<ul>"
            "<li><strong>INNER JOIN:</strong> retorna apenas os pares que satisfazem a condição <code>ON</code>.</li>"
            "<li><strong>LEFT OUTER JOIN (LEFT JOIN):</strong> preserva todas as linhas da tabela à esquerda, preenchendo colunas da direita com <code>NULL</code> quando não há par.</li>"
            "<li><strong>RIGHT JOIN / FULL OUTER JOIN:</strong> preserva a tabela à direita (ou ambas); qualquer <code>RIGHT JOIN</code> pode ser reescrito invertendo a ordem e usando <code>LEFT JOIN</code>.</li>"
            "<li><strong>SELF JOIN:</strong> junção de uma tabela consigo mesma usando dois aliases distintos (ex.: <code>funcionario f LEFT JOIN funcionario sup ON f.id_sup = sup.id</code>).</li>"
            "<li><strong>CROSS JOIN:</strong> produto cartesiano puro (<code>m × n</code> linhas).</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (Hash / Árvore B+ &harr; Join):</strong> Em POO/JDBC, um <code>LEFT JOIN</code> entre <code>Departamento</code> e <code>Funcionario</code> "
            "hidrata objetos compostos sem perder departamentos vazios (evitando o anti-padrão de consulta <em>N+1</em> em laços Java); "
            "em Estruturas de Dados, o SGBD executa um <code>JOIN</code> usando <em>Nested Loop</em> (com busca em <strong>Árvore B+</strong> <code>O(log m)</code>), <em>Hash Join</em> (<code>O(n + m)</code>) ou <em>Sort-Merge Join</em>.</p>"
        ),
        "language": "sql",
        "code": """-- LEFT JOIN preserva departamentos sem funcionários
SELECT d.nome AS depto, f.nome AS funcionario
FROM departamento d
LEFT JOIN funcionario f
    ON f.id_depto = d.id_depto AND f.ativo = TRUE;

-- SELF JOIN para exibir funcionário e seu supervisor direto
SELECT f.nome AS colaborador,
       COALESCE(s.nome, 'Sem supervisor') AS supervisor
FROM funcionario f
LEFT JOIN funcionario s
    ON f.id_supervisor = s.id_func;""",
        "logicSteps": [
            "Prefira sempre a sintaxe ANSI explícita (FROM A JOIN B ON ...) em vez de vírgulas no FROM, separando condição de junção (ON) de filtro de resultado (WHERE).",
            "Em um LEFT JOIN, coloque condições sobre a tabela da direita dentro da cláusula ON se quiser manter as linhas da esquerda sem par.",
            "Se colocar f.ativo = TRUE no WHERE após LEFT JOIN, todas as linhas sem par (onde f.ativo é NULL) serão eliminadas, convertendo o LEFT JOIN em INNER JOIN!",
            "No SELF JOIN, qualifique toda coluna com seu alias (f.nome vs s.nome) para evitar erro de ambiguidade.",
        ],
        "pitfall": (
            "Filtrar colunas da tabela direita no <code>WHERE</code> após um <code>LEFT JOIN</code>! Por exemplo, "
            "<code>FROM dept d LEFT JOIN func f ON d.id = f.id_dept WHERE f.salario &gt; 2000</code> descarta os departamentos sem funcionários "
            "(pois <code>NULL &gt; 2000</code> é <code>UNKNOWN</code>), anulando silenciosamente o efeito do <code>LEFT JOIN</code>."
        ),
        "memoryDiagram": {
            "caption": "LEFT JOIN (Departamento -> Funcionário): depto RH sem par recebe NULL à direita.",
            "cells": [
                {"idx": 0, "addr": "D1 (TI)", "val": "casou com F1 (Ana) -> (TI, Ana)", "tag": "MATCH", "state": "active"},
                {"idx": 1, "addr": "D1 (TI)", "val": "casou com F2 (Ivo) -> (TI, Ivo)", "tag": "MATCH", "state": "active"},
                {"idx": 2, "addr": "D2 (RH)", "val": "sem par em func -> (RH, NULL)", "tag": "PRESERVADA", "state": "modified"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-7",
                "tabLabel": "LEFT JOIN vs WHERE",
                "badge": "Junção Externa",
                "title": "Comparando filtro no ON vs filtro no WHERE em um LEFT JOIN",
                "desc": "Veja como a posição do predicado f.ativo = 1 altera as tuplas preservadas.",
                "kind": "1d",
                "codeLines": [
                    "-- Deptos: D1(TI), D2(RH) | Funcs: F1(TI,ativo=1), F2(RH,ativo=0)",
                    "FROM depto d LEFT JOIN func f ON d.id = f.id_d AND f.ativo = 1",
                    "WHERE f.ativo = 1 -- (caso com armadilha!)",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"deptos": "2 (TI, RH)", "funcs": "2 (F1 ativo, F2 inativo)"},
                        "note": "RH possui apenas um funcionário inativo (F2); TI possui um ativo (F1).",
                        "cells": [
                            {"idx": 0, "label": "D1", "val": "TI", "active": True},
                            {"idx": 1, "label": "D2", "val": "RH", "active": True},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"par_D1": "(TI, F1)", "par_D2": "(RH, NULL)"},
                        "note": "Com f.ativo=1 dentro do ON, F2 não casa com RH, mas o LEFT JOIN preserva D2(RH) com NULL.",
                        "cells": [
                            {"idx": 0, "label": "OUT#1", "val": "TI | F1", "state": "modified"},
                            {"idx": 1, "label": "OUT#2", "val": "RH | NULL", "state": "modified"},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"filtro_where": "f.ativo = 1", "D2_eval": "NULL = 1 -> UNKNOWN"},
                        "note": "Se adicionarmos WHERE f.ativo = 1 depois, (RH, NULL) é descartado e o LEFT JOIN vira INNER JOIN!",
                        "cells": [
                            {"idx": 0, "label": "OUT#1", "val": "TI | F1", "active": True},
                            {"idx": 1, "label": "OUT#2", "val": "RH (DESCARTADA)", "state": "eof"},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "bd-6-8",
        "num": "6.8",
        "title": "Funções de Agregação (COUNT, SUM, AVG, MIN, MAX)",
        "pdfRef": "Elmasri Cap. 5 (5.1, pp. 104-105); Machado Cap. 14 (p. 339)",
        "summary": (
            "Resuma conjuntos de linhas em métricas escalares usando COUNT, SUM, AVG, MIN e MAX, "
            "dominando o impacto crítico de valores NULL sobre cada função."
        ),
        "conceptHtml": (
            "<p>As <strong>funções de agregação</strong> colapsam várias tuplas em um único valor sumarizado. "
            "Elas são a base de relatórios gerenciais, painéis analíticos e validações estatísticas em SQL.</p>"
            "<p><strong>Analogia:</strong> Enquanto <code>SELECT nome</code> lê ficha por ficha da pilha, uma agregação como <code>AVG(nota)</code> "
            "recolhe todas as fichas da pilha, soma os valores preenchidos e entrega um único cartão-resumo no balcão.</p>"
            "<ul>"
            "<li><strong>COUNT(*) vs COUNT(col) vs COUNT(DISTINCT col):</strong> <code>COUNT(*)</code> conta <em>todas as linhas</em> (inclusive linhas com colunas <code>NULL</code>); "
            "<code>COUNT(col)</code> conta apenas linhas onde <code>col IS NOT NULL</code>; <code>COUNT(DISTINCT col)</code> conta valores não nulos distintos.</li>"
            "<li><strong>SUM / AVG / MIN / MAX:</strong> todas ignoram valores <code>NULL</code>! Cuidado: <code>AVG(bonus)</code> divide pela quantidade de linhas com bônus não nulo, não pelo total de funcionários.</li>"
            "<li><strong>Tabela vazia:</strong> em uma tabela sem linhas (ou sem linhas após <code>WHERE</code>), <code>COUNT(*)</code> retorna <code>0</code>, mas <code>SUM</code>, <code>AVG</code>, <code>MIN</code> e <code>MAX</code> retornam <code>NULL</code>.</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (B+-tree &harr; Agregação):</strong> Em Java/JDBC, é muito mais rápido delegar <code>COUNT(*)</code> ou <code>SUM(total)</code> ao SGBD "
            "do que trazer 100.000 objetos para somar em um <code>for</code> na JVM (reduz tráfego de rede e memória); "
            "em Estruturas de Dados, consultas como <code>MIN(chave)</code> ou <code>MAX(chave)</code> em uma coluna indexada por <strong>Árvore B+</strong> descem direto à folha mais à esquerda ou mais à direita em <code>O(log n)</code> sem varrer a tabela!</p>"
        ),
        "language": "sql",
        "code": """SELECT
    COUNT(*)                  AS total_funcionarios,
    COUNT(bonus)              AS com_bonus,
    COUNT(DISTINCT id_depto)  AS deptos_ativos,
    COALESCE(SUM(bonus), 0)   AS soma_bonus,
    ROUND(AVG(COALESCE(bonus, 0)), 2) AS media_incluindo_zeros,
    MIN(salario)              AS menor_salario,
    MAX(salario)              AS maior_salario
FROM funcionario;""",
        "logicSteps": [
            "Use COUNT(*) quando quiser contar o número de registros/linhas da relação.",
            "Use COUNT(coluna) apenas quando quiser contar ocorrências não nulas dessa coluna específica.",
            "Se desejar que NULL conte como zero no cálculo da média (AVG), envolva a coluna com COALESCE(col, 0) antes de passar para AVG().",
            "Não misture colunas normais com funções de agregação no SELECT sem GROUP BY.",
        ],
        "pitfall": (
            "Assumir que <code>AVG(col)</code> é igual a <code>SUM(col) / COUNT(*)</code>! Se houver 4 linhas com valores "
            "<code>10, 20, NULL, NULL</code>, <code>AVG(col)</code> retorna <code>30 / 2 = 15</code> (ignora os 2 NULLs), "
            "enquanto <code>SUM(col) / COUNT(*)</code> resulta em <code>30 / 4 = 7.5</code>!"
        ),
        "memoryDiagram": {
            "caption": "Diferença entre COUNT(*), COUNT(bonus) e AVG(bonus) sobre valores [100, 200, NULL, NULL].",
            "cells": [
                {"idx": 0, "addr": "INPUT", "val": "[100, 200, NULL, NULL]", "tag": "4 linhas", "state": "normal"},
                {"idx": 1, "addr": "COUNT(*)", "val": "4 (conta todas as tuplas)", "tag": "Inclui NULL", "state": "active"},
                {"idx": 2, "addr": "COUNT(bonus)", "val": "2 (ignora NULLs)", "tag": "Só não nulos", "state": "modified"},
                {"idx": 3, "addr": "AVG(bonus)", "val": "(100+200)/2 = 150.0", "tag": "Divide por 2!", "state": "modified"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-8",
                "tabLabel": "Agregações & NULL",
                "badge": "COUNT / AVG / SUM",
                "title": "Cálculo passo a passo de COUNT(*), COUNT(col) e AVG(col)",
                "desc": "Observe os acumuladores internos do SGBD ao varrer linhas com NULL.",
                "kind": "1d",
                "codeLines": [
                    "-- Linhas de nota: [8.0, NULL, 10.0]",
                    "COUNT(*)       -- incrementa em toda tupla",
                    "COUNT(nota)    -- incrementa só se nota IS NOT NULL",
                    "AVG(nota)      -- soma / count_nao_nulo",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"tuplas": "3", "valores": "[8.0, NULL, 10.0]"},
                        "note": "Iniciando varredura com acumuladores zerados.",
                        "cells": [
                            {"idx": 0, "label": "T1", "val": "8.0", "active": True},
                            {"idx": 1, "label": "T2", "val": "NULL", "active": False},
                            {"idx": 2, "label": "T3", "val": "10.0", "active": False},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"count_star": "3"},
                        "note": "COUNT(*) conta T1, T2 e T3 indiscriminadamente = 3.",
                        "cells": [
                            {"idx": 0, "label": "COUNT(*)", "val": "3", "state": "modified"},
                            {"idx": 1, "label": "COUNT(nota)", "val": "?", "active": False},
                            {"idx": 2, "label": "AVG(nota)", "val": "?", "active": False},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"count_nota": "2 (T2 ignorada)"},
                        "note": "COUNT(nota) pula T2 (NULL) e registra apenas 2 valores válidos.",
                        "cells": [
                            {"idx": 0, "label": "COUNT(*)", "val": "3", "active": False},
                            {"idx": 1, "label": "COUNT(nota)", "val": "2", "state": "modified"},
                            {"idx": 2, "label": "AVG(nota)", "val": "?", "active": False},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"soma": "18.0", "divisor": "2", "avg": "9.0"},
                        "note": "AVG(nota) divide 18.0 por 2 = 9.0 (não divide por 3!).",
                        "cells": [
                            {"idx": 0, "label": "COUNT(*)", "val": "3", "active": False},
                            {"idx": 1, "label": "COUNT(nota)", "val": "2", "active": False},
                            {"idx": 2, "label": "AVG(nota)", "val": "9.0", "state": "modified"},
                        ],
                    },
                ],
            }
        ],
    },
]

TOPICS.extend([
    {
        "id": "bd-6-9",
        "num": "6.9",
        "title": "Agrupamento com GROUP BY e Filtro de Grupos com HAVING",
        "pdfRef": "Elmasri Cap. 5 (5.1, pp. 105-106); Machado Cap. 14 (pp. 341-342)",
        "summary": (
            "Particione tabelas em grupos homogêneos com GROUP BY, filtre grupos agregados com HAVING "
            "e entenda a ordem lógica exata de execução de uma consulta SQL."
        ),
        "conceptHtml": (
            "<p>A cláusula <strong>GROUP BY</strong> particiona as tuplas aprovadas pelo <code>WHERE</code> em subconjuntos disjuntos "
            "com base nos valores de uma ou mais colunas, permitindo aplicar funções de agregação (<code>COUNT</code>, <code>SUM</code>, <code>AVG</code>) "
            "sobre cada grupo separadamente.</p>"
            "<p><strong>Analogia:</strong> Imagine separar boletos por departamento em caixas rotuladas (<code>GROUP BY id_depto</code>): "
            "<code>WHERE</code> joga fora boletos cancelados <em>antes</em> de colocá-los nas caixas; <code>HAVING</code> descarta caixas inteiras "
            "cuja soma total ficou abaixo da meta <em>depois</em> de contar cada caixa.</p>"
            "<ul>"
            "<li><strong>Ordem lógica de execução SQL:</strong> <code>FROM / JOIN</code> &rarr; <code>WHERE</code> &rarr; <code>GROUP BY</code> &rarr; <code>HAVING</code> &rarr; <code>SELECT</code> &rarr; <code>DISTINCT</code> &rarr; <code>ORDER BY</code> &rarr; <code>LIMIT/OFFSET</code>.</li>"
            "<li><strong>Regra de projeção no GROUP BY:</strong> toda coluna no <code>SELECT</code> deve estar listada no <code>GROUP BY</code> ou envolvida em uma função de agregação (ou ser funcionalmente dependente da PK agrupada).</li>"
            "<li><strong>WHERE vs HAVING:</strong> <code>WHERE</code> filtra <strong>tuplas individuais</strong> antes do agrupamento (não aceita <code>SUM</code>/<code>COUNT</code>); <code>HAVING</code> filtra <strong>grupos</strong> após o agrupamento.</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (Hash / Ordenação &harr; GROUP BY):</strong> Em Java (Streams/POO), <code>GROUP BY</code> equivale a "
            "<code>Collectors.groupingBy(...)</code>, mas executá-lo no SGBD via JDBC evita trafegar milhões de linhas; "
            "em Estruturas de Dados, o SGBD implementa <code>GROUP BY</code> via <em>Hash Aggregation</em> (tabela Hash em memória <code>O(n)</code>) ou <em>Sort-Group</em> (usando ordenação ou leitura sequencial em <strong>Árvore B+</strong>).</p>"
        ),
        "language": "sql",
        "code": """SELECT
    d.id_depto,
    d.nome AS departamento,
    COUNT(f.id_func) AS qtd_ativos,
    ROUND(AVG(f.salario), 2) AS media_salarial
FROM departamento d
LEFT JOIN funcionario f
    ON f.id_depto = d.id_depto AND f.ativo = TRUE
GROUP BY d.id_depto, d.nome
HAVING COUNT(f.id_func) >= 3 AND AVG(f.salario) > 4000.00
ORDER BY media_salarial DESC;""",
        "logicSteps": [
            "FROM e LEFT JOIN combinam departamentos e seus funcionários ativos.",
            "GROUP BY d.id_depto, d.nome agrupa as tuplas por departamento (cada linha vira 1 grupo).",
            "HAVING mantém apenas os grupos com pelo menos 3 funcionários ativos e média salarial acima de 4000.",
            "SELECT calcula os resultados finais e ORDER BY ordena da maior média salarial para a menor.",
        ],
        "pitfall": (
            "Colocar função agregada no <code>WHERE</code> (ex.: <code>WHERE COUNT(*) &gt; 2</code>) gera erro de sintaxe porque o <code>WHERE</code> "
            "executa antes dos grupos existirem; além disso, em <code>LEFT JOIN + GROUP BY</code>, usar <code>COUNT(*)</code> conta até o departamento "
            "sem funcionário como <code>1</code> (devido à linha com <code>NULL</code>), sendo obrigatório usar <code>COUNT(f.id_func)</code> para obter <code>0</code>!"
        ),
        "memoryDiagram": {
            "caption": "Pipeline SQL completo: WHERE (linhas) -> GROUP BY (baldes) -> HAVING (grupos) -> SELECT -> ORDER BY.",
            "cells": [
                {"idx": 0, "addr": "1. FROM/WHERE", "val": "Filtra linhas individuais antes de agrupar", "tag": "Tuplas", "state": "normal"},
                {"idx": 1, "addr": "2. GROUP BY", "val": "Agrupa por chave: TI=[5k,7k], RH=[3k], MKT=[4k,4k]", "tag": "Grupos", "state": "active"},
                {"idx": 2, "addr": "3. HAVING", "val": "COUNT>=2 elimina RH; TI(2) e MKT(2) passam", "tag": "Filtro grupo", "state": "modified"},
                {"idx": 3, "addr": "4. SELECT/ORDER", "val": "Projeta AVG e ordena DESC: TI(6k), MKT(4k)", "tag": "Saída", "state": "active"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-9",
                "tabLabel": "Pipeline GROUP BY",
                "badge": "WHERE -> GROUP -> HAVING",
                "title": "Ordem lógica de execução com WHERE, GROUP BY e HAVING",
                "desc": "Acompanhe quantas linhas e grupos sobrevivem em cada fase do pipeline.",
                "kind": "1d",
                "codeLines": [
                    "FROM venda -- (TI,100), (TI,300), (TI,50-cancel), (RH,200)",
                    "WHERE status = 'PAGA'",
                    "GROUP BY depto",
                    "HAVING SUM(valor) >= 300",
                    "SELECT depto, SUM(valor) AS total ORDER BY total DESC;",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"linhas": "4 vendas"},
                        "note": "Tabela venda traz 4 registros (incluindo 1 venda cancelada de TI).",
                        "cells": [
                            {"idx": 0, "label": "V1", "val": "TI | 100 | PAGA", "active": True},
                            {"idx": 1, "label": "V2", "val": "TI | 300 | PAGA", "active": True},
                            {"idx": 2, "label": "V3", "val": "TI | 50 | CANC", "active": True},
                            {"idx": 3, "label": "V4", "val": "RH | 200 | PAGA", "active": True},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"aprovadas": "3 (V3 removida antes do agrupamento)"},
                        "note": "WHERE descarta V3 (status='CANC') antes de formar grupos.",
                        "cells": [
                            {"idx": 0, "label": "V1", "val": "TI | 100", "state": "modified"},
                            {"idx": 1, "label": "V2", "val": "TI | 300", "state": "modified"},
                            {"idx": 2, "label": "V3", "val": "DESCARTADA", "state": "eof"},
                            {"idx": 3, "label": "V4", "val": "RH | 200", "state": "modified"},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"grupos": "2 (TI e RH)", "TI_sum": "400", "RH_sum": "200"},
                        "note": "GROUP BY agrupa V1+V2 em TI (soma=400) e V4 em RH (soma=200).",
                        "cells": [
                            {"idx": 0, "label": "Grupo TI", "val": "[100, 300] -> SUM=400", "active": True},
                            {"idx": 1, "label": "Grupo RH", "val": "[200] -> SUM=200", "active": True},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"having": "SUM >= 300", "sobreviventes": "TI"},
                        "note": "HAVING elimina o grupo RH (200 < 300); apenas TI permanece.",
                        "cells": [
                            {"idx": 0, "label": "Grupo TI", "val": "SUM=400 (PASSA)", "state": "modified"},
                            {"idx": 1, "label": "Grupo RH", "val": "SUM=200 (OUT)", "state": "eof"},
                        ],
                    },
                    {
                        "line": 4,
                        "vars": {"resultado": "[('TI', 400)]"},
                        "note": "SELECT projeta ('TI', 400) e ORDER BY ordena a saída final.",
                        "cells": [
                            {"idx": 0, "label": "OUT#1", "val": "('TI', 400)", "active": True},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "bd-6-10",
        "num": "6.10",
        "title": "Subconsultas Não Correlacionadas (IN, ANY, ALL)",
        "pdfRef": "Elmasri Cap. 5 (5.1, pp. 97-99); Machado Cap. 14 (pp. 355-358)",
        "summary": (
            "Aninhe consultas independentes com operadores escalares (=, >) e de conjunto (IN, NOT IN, ANY/SOME, ALL) "
            "para resolver comparações contra agregados e listas dinâmicas."
        ),
        "conceptHtml": (
            "<p>Uma <strong>subconsulta não correlacionada</strong> é um <code>SELECT</code> aninhado que <em>não</em> referencia colunas "
            "da consulta externa. Por ser autossuficiente, o SGBD pode executá-la <strong>uma única vez</strong> antes de avaliar a consulta externa.</p>"
            "<p><strong>Analogia:</strong> Primeiro você liga para a tesouraria perguntando 'qual foi o maior salário pago na empresa?' (subconsulta retorna <code>15000</code>); "
            "com esse valor anotado no papel, você percorre a lista de funcionários verificando quem ganha igual ou perto dele.</p>"
            "<ul>"
            "<li><strong>Subconsulta escalar (1 linha, 1 coluna):</strong> usada com <code>=</code>, <code>&gt;</code>, <code>&lt;</code> (ex.: <code>WHERE salario &gt; (SELECT AVG(salario) FROM func)</code>). Se retornar mais de 1 linha, gera erro em tempo de execução!</li>"
            "<li><strong>IN / NOT IN (lista de valores):</strong> <code>x IN (sub)</code> equivale a <code>x = ANY (sub)</code>. Cuidado mortal: se a subconsulta de <code>NOT IN</code> retornar qualquer <code>NULL</code>, o resultado inteiro da consulta externa será <strong>vazio</strong>!</li>"
            "<li><strong>ANY / SOME e ALL:</strong> <code>x &gt; ANY (10, 20, 30)</code> significa maior que <em>pelo menos um</em> (equivale a <code>&gt; MIN</code>); <code>x &gt; ALL (10, 20, 30)</code> significa maior que <em>todos</em> (equivale a <code>&gt; MAX</code>). (Nota: SQLite não implementa sintaxe <code>ANY/ALL</code> diretamente, usando <code>MIN/MAX</code> ou <code>EXISTS</code>).</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (Hash / Árvore B+ &harr; Subconsultas):</strong> Em Java/JDBC, iniciantes fazem duas idas ao banco (primeiro buscam <code>AVG</code> no Java, depois mandam um segundo <code>SELECT</code>); "
            "usar subconsulta não correlacionada resolve tudo em 1 único round-trip JDBC atômico! Em Estruturas de Dados, o otimizador materializa a subconsulta do <code>IN</code> em uma <strong>Tabela Hash</strong> temporária ou usa busca na <strong>Árvore B+</strong> (Semi-Join).</p>"
        ),
        "language": "sql",
        "code": """-- 1. Subconsulta escalar: produtos acima da média de preço
SELECT nome, preco
FROM produto
WHERE preco > (SELECT AVG(preco) FROM produto);

-- 2. Subconsulta multi-linha com IN (clientes que já compraram)
SELECT id_cliente, nome
FROM cliente
WHERE id_cliente IN (SELECT DISTINCT id_cliente FROM pedido);

-- 3. NOT IN seguro (filtrando NULLs para evitar armadilha 3VL!)
SELECT id_cliente, nome
FROM cliente
WHERE id_cliente NOT IN (
    SELECT id_cliente FROM pedido WHERE id_cliente IS NOT NULL
);

-- 4. Padrão SQL-92 com ALL (maior que todos de TI)
-- SELECT nome FROM func WHERE salario > ALL (SELECT salario FROM func WHERE id_depto = 1);""",
        "logicSteps": [
            "Identifique se a consulta interna referencia alguma tabela externa; se não referencia, ela é não correlacionada.",
            "Execute mentalmente a consulta interna primeiro e substitua-a pelo valor escalar ou conjunto resultante.",
            "Com operadores escalares (=, >, <), garanta que a subconsulta devolva no máximo 1 linha (usando agregação ou PK).",
            "Ao usar NOT IN (SELECT ...), adicione sempre WHERE col IS NOT NULL dentro da subconsulta (ou prefira NOT EXISTS).",
        ],
        "pitfall": (
            "A armadilha do <code>NOT IN</code> com <code>NULL</code>! Pois <code>x NOT IN (1, 2, NULL)</code> expande para "
            "<code>x &lt;&gt; 1 AND x &lt;&gt; 2 AND x &lt;&gt; NULL</code>. Como <code>x &lt;&gt; NULL</code> é <code>UNKNOWN</code>, "
            "<code>TRUE AND UNKNOWN</code> resulta em <code>UNKNOWN</code> — e a consulta retorna <strong>zero linhas</strong>!"
        ),
        "memoryDiagram": {
            "caption": "Avaliação bottom-up de subconsulta não correlacionada e o perigo do NULL em NOT IN.",
            "cells": [
                {"idx": 0, "addr": "INNER", "val": "SELECT AVG(preco) -> 250.00 (roda 1x)", "tag": "Escalar", "state": "active"},
                {"idx": 1, "addr": "OUTER", "val": "WHERE preco > 250.00 (compara cada linha)", "tag": "Filtro", "state": "modified"},
                {"idx": 2, "addr": "NOT IN", "val": "3 NOT IN (1, 2, NULL) -> 3<>NULL = UNKNOWN", "tag": "0 linhas!", "state": "eof"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-10",
                "tabLabel": "Subconsulta Escalar & NOT IN",
                "badge": "IN / NOT IN / 3VL",
                "title": "Execução bottom-up e colapso do NOT IN diante de NULL",
                "desc": "Veja a subconsulta interna ser resolvida antes da consulta externa.",
                "kind": "1d",
                "codeLines": [
                    "-- sub: SELECT id_cli FROM pedido -> {10, NULL}",
                    "SELECT nome FROM cliente WHERE id_cli IN (10, NULL);",
                    "SELECT nome FROM cliente WHERE id_cli NOT IN (10, NULL);",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"clientes": "[(10,'Ana'), (20,'Bia')]", "sub_set": "{10, NULL}"},
                        "note": "A subconsulta não correlacionada executa primeiro e produz o conjunto {10, NULL}.",
                        "cells": [
                            {"idx": 0, "label": "Sub", "val": "{10, NULL}", "active": True},
                            {"idx": 1, "label": "Ana", "val": "id_cli=10", "active": False},
                            {"idx": 2, "label": "Bia", "val": "id_cli=20", "active": False},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"Ana": "10=10 OR 10=NULL -> TRUE", "Bia": "20=10 OR 20=NULL -> UNKNOWN"},
                        "note": "IN usa OR: Ana retorna TRUE (entra); Bia retorna FALSE OR UNKNOWN = UNKNOWN (sai).",
                        "cells": [
                            {"idx": 0, "label": "Ana (10)", "val": "TRUE (ENTRA)", "state": "modified"},
                            {"idx": 1, "label": "Bia (20)", "val": "UNKNOWN (SAI)", "state": "eof"},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"Ana": "10<>10 AND ... -> FALSE", "Bia": "20<>10 AND 20<>NULL -> UNKNOWN"},
                        "note": "NOT IN usa AND: Bia falha porque TRUE AND UNKNOWN = UNKNOWN! Resultado final: 0 linhas!",
                        "cells": [
                            {"idx": 0, "label": "Ana (10)", "val": "FALSE (SAI)", "state": "eof"},
                            {"idx": 1, "label": "Bia (20)", "val": "UNKNOWN (SAI)", "state": "eof"},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "bd-6-11",
        "num": "6.11",
        "title": "Subconsultas Correlacionadas, EXISTS e NOT EXISTS",
        "pdfRef": "Elmasri Cap. 5 (5.1, pp. 99-101)",
        "summary": (
            "Domine subconsultas correlacionadas ligadas à tupla externa e resolva problemas de anti-junção "
            "e quantificação universal (divisão relacional) com EXISTS e NOT EXISTS."
        ),
        "conceptHtml": (
            "<p>Uma <strong>subconsulta correlacionada</strong> referencia colunas da tabela da consulta externa. "
            "Conceitualmente, para <em>cada</em> tupla candidata externa, o SGBD injeta seus valores na consulta interna e a reavalia.</p>"
            "<p><strong>Analogia:</strong> Enquanto a subconsulta comum consulta uma tabela fixa na parede, a subconsulta correlacionada é "
            "um laço aninhado (<code>for (Aluno a : alunos)</code>) que abre uma ficha específica para verificar se existe ao menos um comprovante vinculado àquele aluno <code>a</code>.</p>"
            "<ul>"
            "<li><strong>EXISTS (subconsulta):</strong> retorna <code>TRUE</code> (booleano estrito, nunca <code>UNKNOWN</code>!) se a subconsulta retornar pelo menos 1 linha; para assim que encontra a primeira correspondência (<em>short-circuit</em>).</li>"
            "<li><strong>NOT EXISTS (subconsulta):</strong> retorna <code>TRUE</code> se a subconsulta retornar 0 linhas — é a forma mais segura e rápida de expressar <strong>anti-junção</strong> (ex.: clientes sem pedidos), pois é imune à armadilha do <code>NULL</code> do <code>NOT IN</code>!</li>"
            "<li><strong>Duplo NOT EXISTS (Quantificação Universal / Divisão Relacional):</strong> para responder 'quais alunos cursaram <em>todas</em> as disciplinas obrigatórias?', perguntamos 'para qual aluno <strong>não existe</strong> disciplina obrigatória que ele <strong>não tenha</strong> cursado'.</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (Árvore B+ &harr; Nested Loop):</strong> Na programação POO, uma subconsulta correlacionada corresponde exatamente a um <code>for</code> aninhado "
            "que faz busca por chave estrangeira; no SGBD, se a tabela interna possuir um índice em <strong>Árvore B+</strong> na coluna de correlação, cada verificação de <code>EXISTS</code> custa apenas <code>O(log m)</code> e interrompe na primeira folha encontrada!</p>"
        ),
        "language": "sql",
        "code": """-- 1. EXISTS: departamentos que possuem pelo menos 1 projeto ativo
SELECT d.id_depto, d.nome
FROM departamento d
WHERE EXISTS (
    SELECT 1
    FROM projeto p
    WHERE p.id_depto = d.id_depto AND p.status = 'ATIVO'
);

-- 2. NOT EXISTS: alunos sem nenhuma matrícula (seguro contra NULL)
SELECT a.matricula, a.nome
FROM aluno a
WHERE NOT EXISTS (
    SELECT 1 FROM matricula m WHERE m.matricula = a.matricula
);

-- 3. Divisão Relacional: alunos que cursaram TODAS as obrigatórias
SELECT a.matricula, a.nome
FROM aluno a
WHERE NOT EXISTS (
    SELECT 1 FROM disciplina d
    WHERE d.obrigatoria = TRUE
      AND NOT EXISTS (
          SELECT 1 FROM matricula m
          WHERE m.matricula = a.matricula AND m.cod_disc = d.cod_disc
      )
);""",
        "logicSteps": [
            "Sempre dê aliases explícitos às tabelas externa e interna (ex.: a e m) para tornar clara a correlação m.matricula = a.matricula.",
            "Dentro de EXISTS (SELECT 1 ...), o valor projetado (1, * ou coluna) não importa, pois EXISTS testa apenas se há >= 1 tupla.",
            "Prefira NOT EXISTS em vez de NOT IN sempre que a coluna de junção puder conter NULL ou quando a tabela interna for grande.",
            "Para 'para todo X', converta na equivalência lógica 'não existe X tal que não satisfaça'.",
        ],
        "pitfall": (
            "Esquecer a condição de correlação dentro do <code>EXISTS</code> (ex.: escrever <code>WHERE p.status = 'ATIVO'</code> sem "
            "<code>p.id_depto = d.id_depto</code>)! Sem correlação, <code>EXISTS</code> vira verdadeiro para <em>todos</em> os departamentos "
            "se existir ao menos um projeto ativo em qualquer lugar da empresa."
        ),
        "memoryDiagram": {
            "caption": "Execução por tupla externa (d) com parada antecipada (short-circuit) no EXISTS.",
            "cells": [
                {"idx": 0, "addr": "EXT d=TI", "val": "Busca p.id_depto=TI: achou P1 no 1º acesso -> PARA", "tag": "EXISTS=TRUE", "state": "modified"},
                {"idx": 1, "addr": "EXT d=RH", "val": "Busca p.id_depto=RH: 0 projetos encontrados", "tag": "EXISTS=FALSE", "state": "eof"},
                {"idx": 2, "addr": "NOT EXISTS", "val": "Retorna TRUE apenas para d=RH (sem projetos)", "tag": "Anti-Join", "state": "active"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-11",
                "tabLabel": "EXISTS & Correlação",
                "badge": "Correlacionada • O(n log m)",
                "title": "Avaliação linha a linha de NOT EXISTS para anti-junção",
                "desc": "Veja como cada aluno externo aciona a busca correlacionada na tabela matricula.",
                "kind": "1d",
                "codeLines": [
                    "-- Alunos: A1(Ana), A2(Beto) | Matrículas: (A1, BD)",
                    "SELECT a.nome FROM aluno a",
                    "WHERE NOT EXISTS (",
                    "    SELECT 1 FROM matricula m WHERE m.mat = a.mat",
                    ");",
                ],
                "steps": [
                    {
                        "line": 1,
                        "vars": {"tupla_externa": "a = (A1, 'Ana')"},
                        "note": "Iteração 1: seleciona A1 (Ana) na consulta externa.",
                        "cells": [
                            {"idx": 0, "label": "a atual", "val": "A1 | Ana", "active": True},
                            {"idx": 1, "label": "matricula", "val": "[(A1, BD)]", "active": False},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"m.mat = 'A1'": "1 linha encontrada (A1, BD)", "NOT EXISTS": "FALSE"},
                        "note": "Subconsulta acha (A1, BD): EXISTS é TRUE, logo NOT EXISTS é FALSE -> Ana é descartada.",
                        "cells": [
                            {"idx": 0, "label": "A1 (Ana)", "val": "EXISTS=TRUE -> SAI", "state": "eof"},
                            {"idx": 1, "label": "A2 (Beto)", "val": "aguardando", "active": False},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"tupla_externa": "a = (A2, 'Beto')"},
                        "note": "Iteração 2: seleciona A2 (Beto) na consulta externa.",
                        "cells": [
                            {"idx": 0, "label": "A1 (Ana)", "val": "descartada", "state": "eof"},
                            {"idx": 1, "label": "a atual", "val": "A2 | Beto", "active": True},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"m.mat = 'A2'": "0 linhas encontradas", "NOT EXISTS": "TRUE", "saida": "['Beto']"},
                        "note": "Nenhuma matrícula para A2: NOT EXISTS retorna TRUE -> Beto entra na saída!",
                        "cells": [
                            {"idx": 0, "label": "A1 (Ana)", "val": "descartada", "state": "eof"},
                            {"idx": 1, "label": "A2 (Beto)", "val": "NOT EXISTS=TRUE -> ENTRA", "state": "modified"},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "bd-6-12",
        "num": "6.12",
        "title": "Operações de Conjunto em SQL: UNION, INTERSECT, EXCEPT",
        "pdfRef": "Elmasri Cap. 5 (5.1, p. 96)",
        "summary": (
            "Combine resultados de múltiplas consultas compatíveis com UNION, UNION ALL, INTERSECT e EXCEPT (MINUS), "
            "aplicando a regra de compatibilidade de união e controle de duplicatas."
        ),
        "conceptHtml": (
            "<p>Inspiradas diretamente na Teoria de Conjuntos e na Álgebra Relacional (<code>∪</code>, <code>∩</code>, <code>−</code>), "
            "as operações de conjunto em SQL combinam verticalmente os conjuntos-resultado de duas ou mais instruções <code>SELECT</code>.</p>"
            "<p><strong>Analogia:</strong> Enquanto <code>JOIN</code> cola duas planilhas <em>lado a lado</em> (aumenta colunas), <code>UNION</code> empilha duas listas "
            "<em>uma embaixo da outra</em> (mesmas colunas, aumenta linhas). <code>INTERSECT</code> fica só com quem aparece nas duas listas e <code>EXCEPT</code> subtrai a segunda lista da primeira.</p>"
            "<ul>"
            "<li><strong>Compatibilidade de União (Union-Compatibility):</strong> ambos os <code>SELECT</code> devem possuir exatamente a <strong>mesma quantidade de colunas</strong> e tipos de dados compatíveis na mesma ordem; os nomes das colunas da saída vêm sempre do <strong>primeiro</strong> <code>SELECT</code>.</li>"
            "<li><strong>UNION vs UNION ALL:</strong> <code>UNION</code> (assim como <code>INTERSECT</code> e <code>EXCEPT</code>) elimina duplicatas automaticamente (exige ordenação/hashing extra); <code>UNION ALL</code> preserva todas as linhas sem deduplicação, sendo muito mais rápido quando não há sobreposição ou duplicatas são desejadas.</li>"
            "<li><strong>ORDER BY em operações de conjunto:</strong> só pode aparecer uma única vez no <strong>final</strong> da expressão inteira (referenciando os nomes/posições das colunas do primeiro <code>SELECT</code>).</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (Merge / Hash Sets &harr; Conjuntos):</strong> Em Java, isso equivale a operar <code>Set.addAll</code> (<code>UNION</code>), <code>List.addAll</code> (<code>UNION ALL</code>), "
            "<code>retainAll</code> (<code>INTERSECT</code>) e <code>removeAll</code> (<code>EXCEPT</code>); em Estruturas de Dados, o SGBD executa deduplicação de <code>UNION/INTERSECT/EXCEPT</code> usando <em>Sort-Merge</em> (<code>O(n log n)</code>) ou <em>Hash Set</em> (<code>O(n)</code>), enquanto <code>UNION ALL</code> apenas concatena fluxos em <code>O(n)</code>.</p>"
        ),
        "language": "sql",
        "code": """-- Nomes de contatos unificados sem duplicatas (UNION)
SELECT nome, email, 'Aluno' AS origem FROM aluno WHERE email IS NOT NULL
UNION
SELECT nome, email, 'Professor' AS origem FROM professor WHERE email IS NOT NULL
ORDER BY nome ASC;

-- Emails que aparecem tanto em alunos quanto em professores
SELECT email FROM aluno
INTERSECT
SELECT email FROM professor;

-- Produtos cadastrados que nunca foram vendidos (diferença de conjuntos)
SELECT id_produto FROM produto
EXCEPT
SELECT id_produto FROM item_pedido;""",
        "logicSteps": [
            "Verifique que ambos os SELECT possuem o mesmo número de expressões na lista de projeção e tipos compatíveis.",
            "Escolha UNION ALL quando souber que os conjuntos são disjuntos (ou quiser manter repetições) para economizar sort/hash.",
            "Note que INTERSECT e EXCEPT também deduplicam resultados por padrão (use INTERSECT ALL / EXCEPT ALL se o SGBD suportar e precisar de multiconjunto).",
            "Coloque ORDER BY apenas após o último SELECT participante da operação de conjunto.",
        ],
        "pitfall": (
            "Colocar <code>ORDER BY</code> dentro do primeiro <code>SELECT</code> antes do <code>UNION</code> (gera erro de sintaxe em SQL padrão) "
            "ou usar <code>UNION</code> quando as colunas têm quantidades diferentes (ex.: 2 colunas no 1º <code>SELECT</code> e 3 no 2º)!"
        ),
        "memoryDiagram": {
            "caption": "Conjuntos A={1, 2, 2, 3} e B={2, 4} sob UNION, UNION ALL, INTERSECT e EXCEPT.",
            "cells": [
                {"idx": 0, "addr": "UNION", "val": "{1, 2, 3, 4} (deduplicado)", "tag": "A ∪ B", "state": "active"},
                {"idx": 1, "addr": "UNION ALL", "val": "[1, 2, 2, 3, 2, 4] (6 itens)", "tag": "Concatena", "state": "modified"},
                {"idx": 2, "addr": "INTERSECT", "val": "{2} (comum a ambos)", "tag": "A ∩ B", "state": "active"},
                {"idx": 3, "addr": "EXCEPT", "val": "{1, 3} (em A, fora de B)", "tag": "A - B", "state": "eof"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-12",
                "tabLabel": "UNION vs EXCEPT",
                "badge": "Conjuntos SQL",
                "title": "Comparativo prático de UNION, UNION ALL, INTERSECT e EXCEPT",
                "desc": "Veja os conjuntos produzidos a partir de A = {1, 2, 3} e B = {2, 3, 4}.",
                "kind": "1d",
                "codeLines": [
                    "-- A = {1, 2, 3}, B = {2, 3, 4}",
                    "SELECT x FROM A UNION ALL SELECT x FROM B;",
                    "SELECT x FROM A UNION SELECT x FROM B;",
                    "SELECT x FROM A INTERSECT SELECT x FROM B;",
                    "SELECT x FROM A EXCEPT SELECT x FROM B;",
                ],
                "steps": [
                    {
                        "line": 1,
                        "vars": {"op": "UNION ALL", "qtd": "6 elementos"},
                        "note": "UNION ALL apenas concatena A e B mantendo 2 e 3 duplicados: [1, 2, 3, 2, 3, 4].",
                        "cells": [
                            {"idx": 0, "label": "OUT", "val": "[1, 2, 3, 2, 3, 4]", "state": "modified"},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"op": "UNION", "qtd": "4 elementos"},
                        "note": "UNION aplica DISTINCT após unir: {1, 2, 3, 4}.",
                        "cells": [
                            {"idx": 0, "label": "OUT", "val": "{1, 2, 3, 4}", "active": True},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"op": "INTERSECT", "qtd": "2 elementos"},
                        "note": "INTERSECT mantém apenas elementos presentes em A e em B simultaneamente: {2, 3}.",
                        "cells": [
                            {"idx": 0, "label": "OUT", "val": "{2, 3}", "state": "modified"},
                        ],
                    },
                    {
                        "line": 4,
                        "vars": {"op": "EXCEPT", "qtd": "1 elemento"},
                        "note": "EXCEPT (A - B) remove de A tudo que está em B: resta apenas {1}.",
                        "cells": [
                            {"idx": 0, "label": "OUT", "val": "{1}", "state": "eof"},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "bd-6-13",
        "num": "6.13",
        "title": "Visões (CREATE VIEW) e Segurança (GRANT / REVOKE)",
        "pdfRef": "Elmasri Cap. 5 (5.3, pp. 107-110); Machado Cap. 14 (pp. 365-372)",
        "summary": (
            "Implemente independência lógica de dados e controle de acesso granular combinando Views virtuais "
            "(CREATE VIEW / WITH CHECK OPTION) e DCL (GRANT / REVOKE)."
        ),
        "conceptHtml": (
            "<p>Uma <strong>Visão (View)</strong> é uma tabela <em>virtual</em> definida por uma consulta <code>SELECT</code> armazenada no catálogo. "
            "Ela não armazena dados fisicamente (salvo em <em>Materialized Views</em> específicas): sempre que consultada, sua definição é expandida sobre as tabelas-base.</p>"
            "<p><strong>Analogia:</strong> Uma View é como uma janela com persiana ajustada na fachada do cofre: o estagiário enxerga apenas nome e ramal dos funcionários, "
            "sem nunca tocar ou sequer ver a coluna <code>salario</code> da tabela original; já <code>GRANT</code> e <code>REVOKE</code> são as chaves eletrônicas entregues ou cassadas pela portaria (DCL).</p>"
            "<ul>"
            "<li><strong>Independência lógica e reuso:</strong> Views simplificam <code>JOIN</code>s complexos recorrentes e isolam relatórios de mudanças nas tabelas-base.</li>"
            "<li><strong>Visões atualizáveis:</strong> apenas Views simples sobre 1 tabela-base (sem <code>DISTINCT</code>, <code>GROUP BY</code>, agregações ou <code>UNION</code>) aceitam <code>INSERT/UPDATE/DELETE</code> diretamente; <code>WITH CHECK OPTION</code> impede inserções/edições pela View que violariam seu próprio <code>WHERE</code>.</li>"
            "<li><strong>DCL — GRANT e REVOKE:</strong> concedem e revogam privilégios (<code>SELECT</code>, <code>INSERT</code>, <code>UPDATE</code>, <code>DELETE</code>, <code>ALL</code>) sobre tabelas ou Views para usuários/papéis (<code>ROLE</code>), seguindo o princípio do menor privilégio.</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (Árvore Sintática / Catálogo &harr; Views):</strong> Em POO/JDBC, uma View atua como uma <em>Interface / Facade</em> de somente-leitura no banco, permitindo que o DAO execute <code>SELECT * FROM vw_resumo_curso</code> "
            "sem conhecer a complexidade interna das junções; internamente, o SGBD funde a árvore da View com a consulta do usuário (<em>Query Modification</em>) antes de escolher quais índices em <strong>Árvore B+</strong> usar!</p>"
        ),
        "language": "sql",
        "code": """-- 1. View segura ocultando dados sensíveis (salário/CPF)
CREATE VIEW vw_funcionario_publico AS
SELECT f.id_func, f.nome, d.nome AS departamento, f.email
FROM funcionario f
JOIN departamento d ON f.id_depto = d.id_depto
WHERE f.ativo = TRUE;

-- 2. View atualizável protegida por WITH CHECK OPTION
CREATE VIEW vw_alunos_tads AS
SELECT matricula, nome, id_curso, cr
FROM aluno
WHERE id_curso = 1
WITH CHECK OPTION;

-- 3. DCL: Privilégio mínimo via View (PostgreSQL/Oracle/MySQL)
GRANT SELECT ON vw_funcionario_publico TO papel_estagiario;
REVOKE DELETE ON aluno FROM papel_estagiario;""",
        "logicSteps": [
            "Crie Views para encapsular junções complexas e expor apenas colunas autorizadas (camada externa da arquitetura 3 esquemas).",
            "Consultas contra uma View sempre refletem em tempo real as alterações feitas nas tabelas-base.",
            "Conceda GRANT SELECT na View em vez de dar acesso direto à tabela-base que contém CPF ou salário.",
            "Use REVOKE para retirar permissões excessivas ou temporárias (e WITH GRANT OPTION somente quando o usuário puder repassar o privilégio).",
        ],
        "pitfall": (
            "Acreditar que <code>CREATE VIEW</code> cria uma cópia física estática dos dados (isso só ocorre em <code>CREATE MATERIALIZED VIEW</code>) "
            "ou tentar executar <code>UPDATE</code> em uma View que possui <code>GROUP BY</code>, <code>AVG()</code> ou <code>JOIN</code> de múltiplas tabelas sem trigger <code>INSTEAD OF</code>."
        ),
        "memoryDiagram": {
            "caption": "Query Modification: consulta à View é reescrita sobre as tabelas-base respeitando DCL.",
            "cells": [
                {"idx": 0, "addr": "USUÁRIO", "val": "SELECT nome FROM vw_funcionario_publico", "tag": "GRANT OK", "state": "active"},
                {"idx": 1, "addr": "REESCRITA", "val": "Expande JOIN(func, depto) + WHERE ativo=TRUE", "tag": "Sem cópia física", "state": "modified"},
                {"idx": 2, "addr": "ACESSO DIRETO", "val": "SELECT salario FROM funcionario -> NEGADO", "tag": "Sem GRANT", "state": "eof"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-13",
                "tabLabel": "View + DCL",
                "badge": "Segurança & Abstração",
                "title": "Expansão de View e bloqueio por WITH CHECK OPTION / REVOKE",
                "desc": "Observe a checagem de privilégios e a validação da View na inserção.",
                "kind": "1d",
                "codeLines": [
                    "CREATE VIEW vw_tads AS SELECT mat, id_curso FROM aluno WHERE id_curso=1 WITH CHECK OPTION;",
                    "GRANT SELECT, INSERT ON vw_tads TO role_sec;",
                    "INSERT INTO vw_tads VALUES ('202610', 1); -- curso=1 OK",
                    "INSERT INTO vw_tads VALUES ('202611', 2); -- curso=2 falha!",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"view": "vw_tads", "armazenamento": "0 bytes (apenas definição)"},
                        "note": "A View é registrada no catálogo sem duplicar linhas da tabela aluno.",
                        "cells": [
                            {"idx": 0, "label": "vw_tads", "val": "filtro: id_curso=1", "active": True},
                            {"idx": 1, "label": "role_sec", "val": "sem privilégios", "active": False},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"DCL": "GRANT SELECT, INSERT -> role_sec"},
                        "note": "role_sec passa a poder ler e inserir via vw_tads (sem precisar acessar outras colunas de aluno).",
                        "cells": [
                            {"idx": 0, "label": "vw_tads", "val": "CHECK OPTION ativa", "active": False},
                            {"idx": 1, "label": "role_sec", "val": "SELECT, INSERT em vw_tads", "state": "modified"},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"id_curso": "1", "check_option": "TRUE -> gravada em aluno"},
                        "note": "Tupla ('202610', 1) satisfaz WHERE id_curso=1 da View e é inserida na tabela-base aluno.",
                        "cells": [
                            {"idx": 0, "label": "aluno", "val": "[('202610', 1)]", "state": "modified"},
                            {"idx": 1, "label": "status", "val": "ACEITA", "active": True},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"id_curso": "2", "check_option": "FALSE -> BLOQUEADA"},
                        "note": "WITH CHECK OPTION rejeita ('202611', 2) porque ela ficaria invisível dentro da própria View!",
                        "cells": [
                            {"idx": 0, "label": "aluno", "val": "[('202610', 1)]", "active": False},
                            {"idx": 1, "label": "status", "val": "REJEITADA (CHECK OPTION)", "state": "eof"},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "bd-6-14",
        "num": "6.14",
        "title": "Índices (CREATE INDEX) e Desempenho de Consultas",
        "pdfRef": "Elmasri Cap. 18 (18.1-18.3, pp. 443-463); Machado Cap. 11 (pp. 224-228) & Cap. 14 (pp. 373-375)",
        "summary": (
            "Acelere consultas seletivas e junções criando índices B+-tree e compostos, compreendendo o trade-off "
            "entre velocidade de leitura (O(log n)) e custo de manutenção na escrita."
        ),
        "conceptHtml": (
            "<p>Sem índices, localizar uma linha por uma coluna não chave exige uma <strong>varredura sequencial completa (Full Table Scan)</strong> "
            "de custo <code>O(N)</code> páginas de disco. Um <strong>índice</strong> é uma estrutura auxiliar que mapeia chaves de busca para os endereços físicos (<em>RID / RowID</em>) das tuplas.</p>"
            "<p><strong>Analogia:</strong> Procurar um assunto em um livro de 1.000 páginas sem índice remissivo exige folhear página por página (<code>Full Scan</code>); "
            "com o índice remissivo ordenado ao final do livro (<code>Árvore B+</code>), você salta direto para a página certa em 3 ou 4 passos — mas toda vez que inserir um capítulo novo no livro, precisará atualizar o índice também!</p>"
            "<ul>"
            "<li><strong>Árvore B+ (padrão dos SGBDs):</strong> árvore balanceada multi-vias de fan-out alto (centenas de chaves por nó/página), altura típica de 3 a 4 níveis mesmo para milhões de linhas, com folhas encadeadas que aceleram tanto igualdade (<code>=</code>) quanto intervalos (<code>BETWEEN</code>, <code>&gt;</code>, <code>ORDER BY</code>, <code>LIKE 'prefixo%'</code>).</li>"
            "<li><strong>Índice Composto (col1, col2):</strong> segue a <strong>regra do prefixo à esquerda</strong> — um índice em <code>(id_depto, salario)</code> acelera filtros por <code>id_depto</code> sozinho ou <code>(id_depto, salario)</code> juntos, mas normalmente <em>não</em> acelera busca apenas por <code>salario</code>.</li>"
            "<li><strong>Trade-off Leitura vs Escrita:</strong> índices aceleram <code>SELECT</code>, <code>JOIN</code> e <code>WHERE</code> seletivos, porém consomem espaço em disco e tornam <code>INSERT</code>, <code>UPDATE</code> (na coluna indexada) e <code>DELETE</code> mais lentos.</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (Árvore B+ &harr; Índices):</strong> Ao inspecionar uma consulta lenta disparada via JDBC com <code>EXPLAIN QUERY PLAN</code>, o desenvolvedor identifica <code>SCAN TABLE</code> (<code>O(N)</code>) e cria um <code>CREATE INDEX</code> que converte o plano em <code>SEARCH TABLE USING INDEX</code> (<code>O(log N)</code> em <strong>Árvore B+</strong> — a generalização em disco da ABB/AVL vista em Estruturas de Dados!); evitar funções na coluna indexada (ex.: escrever <code>WHERE data >= '2026-01-01'</code> em vez de <code>YEAR(data) = 2026</code>) preserva o uso do índice (<em>SARGable</em>).</p>"
        ),
        "language": "sql",
        "code": """-- 1. Índice simples em chave estrangeira (acelera JOINs e WHERE)
CREATE INDEX idx_aluno_curso ON aluno (id_curso);

-- 2. Índice composto respeitando ordem de seletividade (prefixo esquerdo)
CREATE INDEX idx_pedido_cli_data ON pedido (id_cliente, data_pedido DESC);

-- 3. Análise do plano de execução no SQLite / PostgreSQL
EXPLAIN QUERY PLAN
SELECT id_pedido, total
FROM pedido
WHERE id_cliente = 42 AND data_pedido >= '2026-01-01';""",
        "logicSteps": [
            "Crie índices em chaves estrangeiras (FKs), colunas muito usadas em WHERE de alta seletividade e colunas de ORDER BY frequentes.",
            "Evite criar índices em colunas com baixíssima cardinalidade isolada (ex.: sexo M/F) quando a tabela é pequena, pois o otimizador preferirá Full Scan.",
            "Mantenha predicados SARGable (não aplique funções como LOWER(nome) ou YEAR(dt) sobre a coluna indexada no WHERE).",
            "Use EXPLAIN / EXPLAIN ANALYZE para confirmar se o otimizador realmente escolheu o índice criado.",
        ],
        "pitfall": (
            "Aplicar função sobre a coluna indexada no <code>WHERE</code> — ex.: <code>WHERE UPPER(email) = 'ANA@IF.EDU'</code> ou "
            "<code>WHERE salario * 1.1 &gt; 5000</code> — inutiliza o índice B+ padrão e força um <em>Full Table Scan</em> <code>O(N)</code>, "
            "a menos que exista um índice baseado em expressão!"
        ),
        "memoryDiagram": {
            "caption": "Busca em Árvore B+ (3 níveis -> 3 I/Os) vs Full Table Scan (10.000 páginas).",
            "cells": [
                {"idx": 0, "addr": "RAIZ B+", "val": "[100 | 500] -> segue ponteiro meio", "tag": "1º I/O", "state": "active"},
                {"idx": 1, "addr": "INTERNO", "val": "[200 | 350] -> desce para [200..350)", "tag": "2º I/O", "state": "active"},
                {"idx": 2, "addr": "FOLHA B+", "val": "chave=240 -> RID(pag=88, slot=4)", "tag": "3º I/O", "state": "modified"},
                {"idx": 3, "addr": "HEAP PAGE", "val": "Lê página 88 direto (vs 10.000 páginas!)", "tag": "O(log N)", "state": "modified"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-14",
                "tabLabel": "B+-tree vs Full Scan",
                "badge": "EXPLAIN • O(log N)",
                "title": "Comparação entre busca SARGable com B+-tree e Full Table Scan",
                "desc": "Acompanhe o plano de acesso quando criamos o índice e preservamos a coluna limpa no WHERE.",
                "kind": "1d",
                "codeLines": [
                    "-- Tabela pedido com 1.000.000 de linhas (10.000 páginas)",
                    "SELECT * FROM pedido WHERE id_cliente = 42; -- sem índice",
                    "CREATE INDEX idx_ped_cli ON pedido(id_cliente);",
                    "SELECT * FROM pedido WHERE id_cliente = 42; -- com índice B+",
                    "SELECT * FROM pedido WHERE id_cliente + 0 = 42; -- não SARGable!",
                ],
                "steps": [
                    {
                        "line": 1,
                        "vars": {"plano": "SCAN TABLE pedido", "paginas_lidas": "10.000"},
                        "note": "Sem índice, o SGBD lê todas as 10.000 páginas sequencialmente: O(N).",
                        "cells": [
                            {"idx": 0, "label": "Plano", "val": "FULL TABLE SCAN", "state": "eof"},
                            {"idx": 1, "label": "I/Os", "val": "10.000 páginas", "state": "eof"},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"estrutura": "Árvore B+ (altura 3)", "folhas": "ordenadas por id_cliente"},
                        "note": "CREATE INDEX constrói a Árvore B+ indexada por id_cliente apontando para os RowIDs.",
                        "cells": [
                            {"idx": 0, "label": "Índice", "val": "idx_ped_cli (B+-tree h=3)", "active": True},
                            {"idx": 1, "label": "Custo escrita", "val": "+1 B+ update por INSERT", "active": False},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"plano": "SEARCH USING INDEX idx_ped_cli", "paginas_lidas": "~4"},
                        "note": "Consulta limpa desce os 3 níveis da B+-tree e busca a página de dados em O(log N) (~4 I/Os).",
                        "cells": [
                            {"idx": 0, "label": "Plano", "val": "INDEX RANGE SCAN", "state": "modified"},
                            {"idx": 1, "label": "I/Os", "val": "4 páginas (2500x menor)", "state": "modified"},
                        ],
                    },
                    {
                        "line": 4,
                        "vars": {"plano": "SCAN TABLE pedido", "motivo": "expressão id_cliente + 0"},
                        "note": "Aplicar '+ 0' impede busca direta na chave da B+-tree e derruba o plano de volta para Full Scan!",
                        "cells": [
                            {"idx": 0, "label": "Plano", "val": "FULL TABLE SCAN", "state": "eof"},
                            {"idx": 1, "label": "I/Os", "val": "10.000 páginas", "state": "eof"},
                        ],
                    },
                ],
            }
        ],
    },
    {
        "id": "bd-6-15",
        "num": "6.15",
        "title": "Transações (BEGIN, COMMIT, ROLLBACK) e Triggers / Stored Procedures",
        "pdfRef": "Elmasri Cap. 5 (5.2, pp. 106-107) & Cap. 13 (13.4, pp. 339-341)",
        "summary": (
            "Garanta atomicidade ACID em operações críticas usando controle transacional (TCL) e automatize "
            "regras de negócio no servidor com Triggers (ECA) e Stored Procedures."
        ),
        "conceptHtml": (
            "<p>Uma <strong>transação</strong> é uma unidade lógica de trabalho que agrupa um ou mais comandos SQL de modo tudo-ou-nada "
            "(propriedades <strong>ACID</strong>: Atomicidade, Consistência, Isolamento e Durabilidade). Já <strong>Triggers</strong> e "
            "<strong>Stored Procedures</strong> permitem executar lógica procedural diretamente dentro do SGBD.</p>"
            "<p><strong>Analogia:</strong> Uma transferência bancária (debitar 500 reais da conta A e creditar 500 reais na conta B) é como passar por uma eclusa: "
            "se a segunda comporta falhar, <code>ROLLBACK</code> devolve a água ao nível inicial sem deixar ninguém no prejuízo; "
            "só quando ambas completam é que <code>COMMIT</code> abre a passagem em definitivo. Já um <em>Trigger</em> funciona como um alarme de incêndio automático (Evento &rarr; Condição &rarr; Ação).</p>"
            "<ul>"
            "<li><strong>TCL (Transaction Control Language):</strong> <code>BEGIN</code> (ou <code>START TRANSACTION</code>) inicia o bloco; <code>SAVEPOINT sp</code> marca um ponto intermediário; <code>ROLLBACK [TO sp]</code> desfaz mudanças pendentes; <code>COMMIT</code> grava de forma durável no log/disco.</li>"
            "<li><strong>Triggers (Gatilhos - Modelo ECA):</strong> disparam automaticamente em <code>BEFORE</code> ou <code>AFTER</code> de <code>INSERT</code>, <code>UPDATE</code> ou <code>DELETE</code> (<code>FOR EACH ROW</code> ou <code>FOR EACH STATEMENT</code>), acessando pseudo-registros <code>OLD</code> e <code>NEW</code>.</li>"
            "<li><strong>Stored Procedures &amp; Functions:</strong> rotinas compiladas/armazenadas no banco (ex.: PL/pgSQL, T-SQL) que reduzem tráfego de rede em rotinas intensivas de dados.</li>"
            "</ul>"
            "<p><strong>Ponte POO (JDBC &harr; SQL) &amp; ED (Log WAL / Pilha Undo &harr; Transações):</strong> No JDBC, por padrão <code>conn.getAutoCommit()</code> é <code>true</code> (cada comando faz commit isolado!); "
            "para garantir atomicidade entre vários comandos no Java, fazemos <code>conn.setAutoCommit(false)</code>, executamos os <code>PreparedStatement</code>s, chamamos <code>conn.commit()</code> no <code>try</code> e <code>conn.rollback()</code> no <code>catch</code>. "
            "Em Estruturas de Dados, o SGBD usa o <em>Write-Ahead Log (WAL)</em> (pilha sequencial de registros <em>Undo/Redo</em>) e atualiza as <strong>Árvores B+</strong> mantendo isolamento via bloqueios ou MVCC.</p>"
        ),
        "language": "sql",
        "code": """-- 1. Controle Transacional Atômico (Transferência bancária)
BEGIN TRANSACTION;
    UPDATE conta SET saldo = saldo - 500.00 WHERE id_conta = 1 AND saldo >= 500.00;
    SAVEPOINT apos_debito;
    UPDATE conta SET saldo = saldo + 500.00 WHERE id_conta = 2;
    -- Se ocorrer erro no crédito: ROLLBACK TO apos_debito; ou ROLLBACK;
COMMIT;

-- 2. Trigger de auditoria em SQLite / padrão ECA (AFTER UPDATE)
CREATE TRIGGER trg_audita_salario
AFTER UPDATE OF salario ON funcionario
FOR EACH ROW
WHEN OLD.salario <> NEW.salario
BEGIN
    INSERT INTO log_salario (id_func, sal_antigo, sal_novo, alterado_em)
    VALUES (NEW.id_func, OLD.salario, NEW.salario, CURRENT_TIMESTAMP);
END;""",
        "logicSteps": [
            "Desative o autocommit (ou inicie com BEGIN) sempre que duas ou mais operações DML precisarem suceder ou falhar juntas.",
            "Use SAVEPOINT quando quiser reverter apenas uma etapa parcial sem perder toda a transação.",
            "Em Triggers BEFORE, você pode validar ou ajustar NEW.coluna antes da gravação; em Triggers AFTER, use para auditoria ou atualização derivada.",
            "Evite colocar lógica pesada ou recursões infinitas em Triggers (Trigger A atualiza B que dispara Trigger B que atualiza A).",
        ],
        "pitfall": (
            "Confiar no <code>autocommit = ON</code> padrão de clientes SQL e drivers JDBC! Sem <code>BEGIN</code> (ou <code>conn.setAutoCommit(false)</code>), "
            "se o segundo <code>UPDATE</code> (crédito) falhar por queda de energia ou violação de constraint, o primeiro <code>UPDATE</code> (débito) já terá sido "
            "confirmado permanentemente no banco, violando a atomicidade."
        ),
        "memoryDiagram": {
            "caption": "Ciclo ACID com Write-Ahead Log (WAL): Undo em caso de ROLLBACK, persistência no COMMIT.",
            "cells": [
                {"idx": 0, "addr": "BEGIN", "val": "Conta1=1000, Conta2=200 | Inicia Tx#77", "tag": "Estado Inicial", "state": "normal"},
                {"idx": 1, "addr": "DML #1", "val": "Conta1=500 (WAL grava OLD=1000, NEW=500)", "tag": "Pendente", "state": "active"},
                {"idx": 2, "addr": "FALHA", "val": "Conta2 inexistente -> aciona ROLLBACK", "tag": "Desfaz WAL", "state": "eof"},
                {"idx": 3, "addr": "RESTAURADO", "val": "Conta1=1000, Conta2=200 (zero perda!)", "tag": "Atomicidade", "state": "modified"},
            ],
        },
        "tracers": [
            {
                "id": "tr-bd-6-15",
                "tabLabel": "Transação & ROLLBACK",
                "badge": "ACID • TCL",
                "title": "Execução de transferência com SAVEPOINT e ROLLBACK parcial",
                "desc": "Acompanhe os saldos das contas e os efeitos de SAVEPOINT, ROLLBACK e COMMIT.",
                "kind": "1d",
                "codeLines": [
                    "BEGIN; -- C1=1000, C2=200",
                    "UPDATE conta SET saldo = saldo - 300 WHERE id = 1;",
                    "SAVEPOINT sp1;",
                    "UPDATE conta SET saldo = saldo + 300 WHERE id = 999; -- falha lógica",
                    "ROLLBACK TO sp1; UPDATE conta SET saldo = saldo + 300 WHERE id = 2; COMMIT;",
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"tx": "aberta", "C1": "1000", "C2": "200"},
                        "note": "Transação iniciada; autocommit suspenso até COMMIT ou ROLLBACK.",
                        "cells": [
                            {"idx": 0, "label": "C1", "val": "1000", "active": True},
                            {"idx": 1, "label": "C2", "val": "200", "active": True},
                        ],
                    },
                    {
                        "line": 1,
                        "vars": {"C1": "700 (não confirmado)", "C2": "200"},
                        "note": "C1 é debitado em 300 na transação corrente (invisível a outras transações isoladas).",
                        "cells": [
                            {"idx": 0, "label": "C1", "val": "700 (dirty)", "state": "modified"},
                            {"idx": 1, "label": "C2", "val": "200", "active": False},
                        ],
                    },
                    {
                        "line": 2,
                        "vars": {"savepoint": "sp1 registrado com C1=700, C2=200"},
                        "note": "Marca ponto seguro sp1 no log da transação.",
                        "cells": [
                            {"idx": 0, "label": "C1", "val": "700 @sp1", "active": True},
                            {"idx": 1, "label": "C2", "val": "200 @sp1", "active": True},
                        ],
                    },
                    {
                        "line": 3,
                        "vars": {"afetadas": "0 linhas (id=999 não existe)"},
                        "note": "Crédito falhou porque id=999 não existe; se déssemos COMMIT agora, os 300 sumiriam!",
                        "cells": [
                            {"idx": 0, "label": "C1", "val": "700", "active": False},
                            {"idx": 1, "label": "id=999", "val": "0 linhas (ERRO)", "state": "eof"},
                        ],
                    },
                    {
                        "line": 4,
                        "vars": {"acao": "ROLLBACK TO sp1 -> credita C2 -> COMMIT", "C1": "700", "C2": "500"},
                        "note": "Corrige para C2 (id=2) e efetiva COMMIT: C1=700, C2=500 gravados de forma durável!",
                        "cells": [
                            {"idx": 0, "label": "C1", "val": "700 (COMMIT)", "state": "modified"},
                            {"idx": 1, "label": "C2", "val": "500 (COMMIT)", "state": "modified"},
                        ],
                    },
                ],
            }
        ],
    },
])

MCQS = [
    {
        "id": "bd-sql-q1",
        "category": "bd-sql",
        "subtopic": "6.1 DDL & Constraints",
        "level": "Básico",
        "title": "Diferença entre PRIMARY KEY e UNIQUE quanto a NULL",
        "stem": (
            "Ao modelar a tabela `usuario(id, cpf, email)` em SQL padrão, qual afirmação descreve corretamente "
            "a diferença entre as constraints `PRIMARY KEY` e `UNIQUE`?"
        ),
        "code": "",
        "options": [
            "Ambas proíbem valores NULL e podem aparecer várias vezes na mesma tabela.",
            "PRIMARY KEY impõe unicidade e NOT NULL (apenas 1 por tabela); UNIQUE garante unicidade entre valores não nulos, aceitando NULL em SQL padrão.",
            "UNIQUE cria um índice em Árvore B+, enquanto PRIMARY KEY nunca cria índice.",
            "PRIMARY KEY permite linhas duplicadas se uma coluna for NULL; UNIQUE nunca permite.",
            "Não existe diferença prática: ambas são apenas sinônimos de NOT NULL.",
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: PRIMARY KEY exige unicidade + NOT NULL (uma por tabela); UNIQUE aceita NULL em SQL padrão (e pode haver várias por tabela).",
        "steps": [
            "Uma tabela possui no máximo uma PRIMARY KEY (simples ou composta), cujos atributos nunca podem ser NULL.",
            "Restrições UNIQUE podem ser declaradas em múltiplas colunas e, pela lógica trivalente SQL, dois NULLs não são considerados iguais.",
        ],
        "optionExplanations": [
            "Incorreta: apenas uma PRIMARY KEY é permitida por tabela, e UNIQUE normalmente aceita NULL.",
            "Correta: define exatamente a semântica padrão ANSI SQL de PRIMARY KEY vs UNIQUE.",
            "Incorreta: tanto PRIMARY KEY quanto UNIQUE geram índices únicos automaticamente na maioria dos SGBDs.",
            "Incorreta: PRIMARY KEY jamais aceita NULL ou duplicatas.",
            "Incorreta: NOT NULL apenas proíbe ausência de valor, sem verificar unicidade.",
        ],
        "solutionCode": "CREATE TABLE usuario (id INT PRIMARY KEY, cpf CHAR(11) NOT NULL UNIQUE, email VARCHAR(120) UNIQUE);",
    },
    {
        "id": "bd-sql-q2",
        "category": "bd-sql",
        "subtopic": "6.1 DDL & Integridade Referencial",
        "level": "Intermediário",
        "title": "Ação referencial ON DELETE RESTRICT vs SET NULL",
        "stem": (
            "Considere `pedido(id_pedido, id_cliente)` com `FOREIGN KEY (id_cliente) REFERENCES cliente(id_cliente) ON DELETE SET NULL`. "
            "Se `id_cliente` também possuir a constraint `NOT NULL`, o que ocorre ao tentar executar `DELETE FROM cliente WHERE id_cliente = 5` "
            "enquanto existir um pedido do cliente 5?"
        ),
        "code": "",
        "options": [
            "O pedido do cliente 5 é apagado automaticamente em cascata.",
            "O SGBD ignora o NOT NULL e grava NULL em pedido.id_cliente.",
            "O cliente 5 é removido e o pedido passa a apontar para o cliente 0.",
            "A exclusão falha com violação de integridade, pois SET NULL conflita com NOT NULL.",
            "O comando apaga apenas os pedidos e mantém o cliente 5 na tabela.",
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: tentar aplicar ON DELETE SET NULL em uma coluna NOT NULL viola a restrição NOT NULL e aborta o DELETE.",
        "steps": [
            "A política ON DELETE SET NULL tenta gravar NULL em pedido.id_cliente quando cliente=5 é excluído.",
            "Como a coluna id_cliente possui NOT NULL, o SGBD rejeita a operação mantendo a consistência.",
        ],
        "optionExplanations": [
            "Incorreta: apagar pedidos em cascata exigiria ON DELETE CASCADE.",
            "Incorreta: nenhuma ação referencial pode burlar uma constraint NOT NULL.",
            "Incorreta: o SGBD nunca inventa o valor 0 sem regra explícita (SET DEFAULT).",
            "Correta: o conflito entre SET NULL e NOT NULL impede a exclusão do registro pai.",
            "Incorreta: DELETE FROM cliente atua sobre cliente, não sobre pedido.",
        ],
        "solutionCode": "-- Para permitir ON DELETE SET NULL, remova NOT NULL de id_cliente na tabela filha.",
    },
    {
        "id": "bd-sql-q3",
        "category": "bd-sql",
        "subtopic": "6.2 ALTER & DROP TABLE",
        "level": "Básico",
        "title": "Comparativo DELETE, TRUNCATE e DROP TABLE",
        "stem": (
            "Um administrador precisa esvaziar todos os registros da tabela `log_acesso`, porém mantendo a estrutura de colunas, "
            "constraints e índices intacta para uso imediato. Qual comando DDL realiza isso rapidamente sem apagar a definição da tabela?"
        ),
        "code": "",
        "options": [
            "TRUNCATE TABLE log_acesso;",
            "DROP TABLE log_acesso CASCADE;",
            "ALTER TABLE log_acesso DROP ALL;",
            "REMOVE FROM log_acesso;",
            "REVOKE ALL ON log_acesso;",
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: TRUNCATE TABLE remove todas as linhas mantendo o esquema da tabela intacto.",
        "steps": [
            "DROP TABLE apaga tanto os dados quanto a definição da tabela no catálogo.",
            "TRUNCATE TABLE desaloca as páginas de dados preservando colunas, constraints e índices.",
        ],
        "optionExplanations": [
            "Correta: TRUNCATE TABLE esvazia a tabela preservando sua estrutura.",
            "Incorreta: DROP TABLE destrói a própria tabela do catálogo.",
            "Incorreta: DROP ALL não é sintaxe SQL válida para limpar linhas.",
            "Incorreta: REMOVE não é comando DML/DDL em SQL (o comando seria DELETE).",
            "Incorreta: REVOKE altera permissões de acesso (DCL), não os dados.",
        ],
        "solutionCode": "TRUNCATE TABLE log_acesso;",
    },
    {
        "id": "bd-sql-q4",
        "category": "bd-sql",
        "subtopic": "6.2 ALTER TABLE",
        "level": "Intermediário",
        "title": "Adição de coluna NOT NULL em tabela já povoada",
        "stem": (
            "A tabela `produto` já contém 500 registros gravados. Ao executar `ALTER TABLE produto ADD COLUMN estoque INT NOT NULL;`, "
            "por que o SGBD rejeita o comando e como corrigi-lo em uma única instrução?"
        ),
        "code": "",
        "options": [
            "Porque ALTER TABLE não suporta colunas INT; deve-se recriar a tabela.",
            "Porque NOT NULL só pode ser usado no CREATE TABLE.",
            "Porque falta informar a chave primária novamente na cláusula ADD.",
            "Porque tabelas com dados precisam primeiro de TRUNCATE antes de qualquer ALTER TABLE.",
            "Porque as 500 linhas existentes ficariam com NULL na nova coluna; deve-se acrescentar DEFAULT 0.",
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: sem DEFAULT, as tuplas existentes receberiam NULL e violariam o NOT NULL imediatamente.",
        "steps": [
            "Ao adicionar uma coluna em tabela povoada, o SGBD preenche os registros antigos com o valor DEFAULT (ou NULL se omitido).",
            "Como NOT NULL proíbe NULL, fornecer DEFAULT 0 resolve a inconsistência para as 500 tuplas existentes.",
        ],
        "optionExplanations": [
            "Incorreta: ALTER TABLE aceita qualquer tipo de dado válido.",
            "Incorreta: NOT NULL funciona em ALTER TABLE se houver valor DEFAULT.",
            "Incorreta: não se redeclara a PK ao adicionar uma coluna comum.",
            "Incorreta: não é preciso apagar dados para evoluir esquema com ALTER TABLE.",
            "Correta: DEFAULT 0 garante valor não nulo às linhas já existentes.",
        ],
        "solutionCode": "ALTER TABLE produto ADD COLUMN estoque INT NOT NULL DEFAULT 0;",
    },
    {
        "id": "bd-sql-q5",
        "category": "bd-sql",
        "subtopic": "6.3 DML Completa",
        "level": "Básico",
        "title": "Efeito da omissão de WHERE em UPDATE",
        "stem": (
            "Uma tabela `conta` possui 4 registros com saldos `100, 200, 300, 400`. "
            "Um estagiário executa `UPDATE conta SET saldo = saldo + 50;` esquecendo a cláusula `WHERE`. O que acontece?"
        ),
        "code": "",
        "options": [
            "O SGBD recusa o comando por medida de segurança obrigatória do padrão SQL.",
            "Apenas o primeiro registro da tabela é atualizado para 150.",
            "Todos os 4 registros têm seus saldos acrescidos em 50 (150, 250, 350, 450).",
            "Apenas o registro de maior chave primária sofre atualização.",
            "A tabela é esvaziada antes de receber o novo valor 50.",
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: sem WHERE, UPDATE aplica SET em todas as tuplas da tabela.",
        "steps": [
            "A cláusula WHERE no UPDATE é opcional na sintaxe SQL padrão.",
            "Quando omitida, o predicado é considerado verdadeiro para todas as linhas da tabela.",
        ],
        "optionExplanations": [
            "Incorreta: o padrão SQL permite UPDATE sem WHERE (embora alguns IDEs exibam aviso opcional).",
            "Incorreta: SQL opera sobre conjuntos de tuplas, nunca apenas sobre a primeira.",
            "Correta: cada uma das 4 linhas recebe saldo = saldo + 50.",
            "Incorreta: a PK não restringe o escopo sem WHERE explícito.",
            "Incorreta: UPDATE preserva as linhas e altera os atributos especificados.",
        ],
        "solutionCode": "UPDATE conta SET saldo = saldo + 50 WHERE id_conta = 1;",
    },
    {
        "id": "bd-sql-q6",
        "category": "bd-sql",
        "subtopic": "6.3 DML INSERT...SELECT",
        "level": "Intermediário",
        "title": "Inserção em lote a partir de consulta (INSERT...SELECT)",
        "stem": (
            "Qual comando copia corretamente apenas os alunos com `cr >= 8.5` da tabela `aluno` para `quadro_honra(matricula, nome)`?"
        ),
        "code": "",
        "options": [
            "INSERT INTO quadro_honra (matricula, nome) VALUES (SELECT matricula, nome FROM aluno WHERE cr >= 8.5);",
            "COPY FROM aluno TO quadro_honra WHERE cr >= 8.5;",
            "INSERT INTO quadro_honra (matricula, nome) SELECT matricula, nome FROM aluno WHERE cr >= 8.5;",
            "SELECT matricula, nome INSERT INTO quadro_honra FROM aluno WHERE cr >= 8.5;",
            "UPDATE quadro_honra SET (matricula, nome) = (SELECT matricula, nome FROM aluno WHERE cr >= 8.5);",
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: a sintaxe padrão é INSERT INTO destino (cols) SELECT cols FROM origem WHERE ... (sem VALUES).",
        "steps": [
            "Quando a fonte dos dados é uma consulta, não se utiliza a palavra-chave VALUES.",
            "As colunas do SELECT devem corresponder em número e tipo às listadas no INSERT INTO.",
        ],
        "optionExplanations": [
            "Incorreta: VALUES não aceita um SELECT multi-linha diretamente no lugar da lista de tuplas.",
            "Incorreta: COPY não possui essa sintaxe entre tabelas no SQL padrão.",
            "Correta: sintaxe padrão ANSI SQL para inserção baseada em consulta.",
            "Incorreta: SELECT ... INTO cria tabela nova em alguns dialetos, não insere com 'SELECT ... INSERT INTO'.",
            "Incorreta: UPDATE apenas modifica linhas já existentes, não insere novas.",
        ],
        "solutionCode": "INSERT INTO quadro_honra (matricula, nome) SELECT matricula, nome FROM aluno WHERE cr >= 8.5;",
    },
    {
        "id": "bd-sql-q7",
        "category": "bd-sql",
        "subtopic": "6.4 SELECT & Precedência Lógica",
        "level": "Intermediário",
        "title": "Precedência entre AND e OR com LIKE e BETWEEN",
        "stem": (
            "Dada a consulta `SELECT nome FROM func WHERE depto = 'TI' OR depto = 'RH' AND salario BETWEEN 3000 AND 5000;`, "
            "um funcionário de `'TI'` com salário `12000` será retornado?"
        ),
        "code": "",
        "options": [
            "Sim, porque AND tem precedência maior que OR, avaliando depto = 'TI' OR (depto = 'RH' AND salario ...).",
            "Não, porque BETWEEN tem menor precedência e exige que ambos os departamentos atendam ao intervalo.",
            "Não, porque o padrão SQL avalia estritamente da esquerda para a direita sem precedência.",
            "Sim, mas somente se existir um índice composto em (depto, salario).",
            "O comando gera erro de sintaxe por misturar OR e AND sem parênteses.",
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: AND liga mais forte que OR; logo depto='TI' sozinho já torna a condição TRUE para o funcionário com salário 12000.",
        "steps": [
            "A precedência padrão em SQL é NOT > AND > OR.",
            "Sem parênteses em (depto = 'TI' OR depto = 'RH'), o predicado BETWEEN fica preso apenas ao ramo depto = 'RH'.",
        ],
        "optionExplanations": [
            "Correta: TRUE OR (FALSE AND FALSE) = TRUE, retornando o funcionário de TI fora da faixa.",
            "Incorreta: BETWEEN aplica-se apenas ao segundo ramo ligado pelo AND.",
            "Incorreta: SQL possui precedência formal bem definida (NOT > AND > OR).",
            "Incorreta: índices nunca alteram o resultado lógico de uma consulta SQL.",
            "Incorreta: a sintaxe é válida, embora semanticamente perigosa.",
        ],
        "solutionCode": "SELECT nome FROM func WHERE (depto = 'TI' OR depto = 'RH') AND salario BETWEEN 3000 AND 5000;",
    },
    {
        "id": "bd-sql-q8",
        "category": "bd-sql",
        "subtopic": "6.4 Predicado LIKE",
        "level": "Básico",
        "title": "Curingas % e _ no operador LIKE",
        "stem": (
            "Qual padrão `LIKE` casa exclusivamente com códigos de turma de exatamente 5 caracteres que começam com `'ADS'` "
            "seguidos por 2 caracteres quaisquer (ex.: `'ADS26'`, `'ADS01'`)?"
        ),
        "code": "",
        "options": [
            "LIKE 'ADS%'",
            "LIKE 'ADS*?'",
            "LIKE 'ADS_'",
            "LIKE '%ADS__'",
            "LIKE 'ADS__'",
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: cada sublinhado (_) representa exatamente 1 caractere, totalizando 'ADS' (3) + '__' (2) = 5 caracteres.",
        "steps": [
            "O curinga % casa com 0 ou mais caracteres (tamanho variável).",
            "O curinga _ casa com exatamente 1 caractere; logo dois sublinhados exigem exatamente 2 caracteres após 'ADS'.",
        ],
        "optionExplanations": [
            "Incorreta: 'ADS%' aceita 'ADS', 'ADS1' ou 'ADS202601' (qualquer comprimento >= 3).",
            "Incorreta: '*' e '?' são globs de shell/Windows, não curingas do LIKE padrão SQL.",
            "Incorreta: 'ADS_' possui apenas 1 sublinhado (4 caracteres no total).",
            "Incorreta: '%ADS__' aceita prefixos antes de 'ADS' (ex.: 'XADS26').",
            "Correta: 'ADS__' exige prefixo exato 'ADS' seguido de exatamente 2 caracteres.",
        ],
        "solutionCode": "SELECT codigo FROM turma WHERE codigo LIKE 'ADS__';",
    },
    {
        "id": "bd-sql-q9",
        "category": "bd-sql",
        "subtopic": "6.5 Lógica Trivalente & NULL",
        "level": "Intermediário",
        "title": "Avaliação de expressão trivalente com NULL",
        "stem": (
            "Em uma linha da tabela `pedido`, a coluna `cupom` é `NULL` e a coluna `total` é `200`. "
            "Qual é o valor lógico avaliado pela expressão `NOT (cupom = 'VIP' OR total > 500)` segundo a lógica trivalente (3VL)?"
        ),
        "code": "",
        "options": [
            "TRUE, pois nenhuma das condições é verdadeira.",
            "UNKNOWN, pois (UNKNOWN OR FALSE) = UNKNOWN e NOT UNKNOWN = UNKNOWN.",
            "FALSE, pois NULL equivale a string vazia diferente de 'VIP'.",
            "TRUE, pois o SGBD converte UNKNOWN para FALSE antes do NOT.",
            "Erro de execução por comparar texto com NULL.",
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: cupom='VIP' é UNKNOWN; total>500 é FALSE; UNKNOWN OR FALSE = UNKNOWN; NOT UNKNOWN = UNKNOWN.",
        "steps": [
            "Avalie cupom = 'VIP': como cupom é NULL, resulta em UNKNOWN.",
            "Avalie total > 500: 200 > 500 é FALSE.",
            "UNKNOWN OR FALSE resulta em UNKNOWN (pois o outro lado poderia ser TRUE), e NOT UNKNOWN permanece UNKNOWN.",
        ],
        "optionExplanations": [
            "Incorreta: cupom='VIP' não é FALSE, é UNKNOWN, contaminando o OR.",
            "Correta: pela tabela-verdade de Kleene (3VL), o resultado final é UNKNOWN e a linha é rejeitada pelo WHERE.",
            "Incorreta: NULL nunca equivale a string vazia '' em SQL padrão.",
            "Incorreta: NOT preserva UNKNOWN; o descarte para falso ocorre apenas na decisão final do WHERE.",
            "Incorreta: comparações com NULL são válidas em SQL e retornam UNKNOWN.",
        ],
        "solutionCode": "SELECT * FROM pedido WHERE COALESCE(cupom, '') <> 'VIP' AND total <= 500;",
    },
    {
        "id": "bd-sql-q10",
        "category": "bd-sql",
        "subtopic": "6.5 DISTINCT & NULL",
        "level": "Básico",
        "title": "Comportamento de DISTINCT diante de múltiplos NULLs",
        "stem": (
            "A tabela `aluno` possui 5 linhas cujos valores na coluna `orientador` são: `10, NULL, 10, NULL, 20`. "
            "Quantas linhas serão retornadas por `SELECT DISTINCT orientador FROM aluno;`?"
        ),
        "code": "",
        "options": [
            "2 linhas (10 e 20; DISTINCT remove todos os NULLs).",
            "4 linhas (10, 20 e os dois NULLs distintos entre si).",
            "5 linhas (DISTINCT não atua sobre chaves estrangeiras).",
            "3 linhas (10, 20 e um único NULL).",
            "0 linhas, pois NULL impede a ordenação do DISTINCT.",
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: embora NULL = NULL seja UNKNOWN em filtros, DISTINCT (e GROUP BY) tratam todos os NULLs como um único valor duplicado.",
        "steps": [
            "DISTINCT remove duplicatas da projeção.",
            "Os dois valores 10 viram um; os dois NULLs são colapsados em um único NULL; 20 permanece -> 3 linhas.",
        ],
        "optionExplanations": [
            "Incorreta: DISTINCT não filtra NULL (para remover NULL é preciso WHERE orientador IS NOT NULL).",
            "Incorreta: na deduplicação (DISTINCT/GROUP BY), todos os NULLs são agrupados em um só.",
            "Incorreta: DISTINCT atua independentemente de a coluna ser FK ou não.",
            "Correta: retorna exatamente os 3 representantes distintos: 10, 20 e NULL.",
            "Incorreta: SGBDs ordenam e deduplicam NULLs normalmente.",
        ],
        "solutionCode": "SELECT DISTINCT orientador FROM aluno;",
    },
    {
        "id": "bd-sql-q11",
        "category": "bd-sql",
        "subtopic": "6.6 ORDER BY & Aliases",
        "level": "Básico",
        "title": "Visibilidade de Alias (AS) nas cláusulas SQL",
        "stem": (
            "Analise a consulta abaixo. Por que ela falha na maioria dos SGBDs padrão (como PostgreSQL e SQL Server) e como corrigi-la?"
        ),
        "code": "SELECT nome, salario * 1.15 AS novo_sal\nFROM funcionario\nWHERE novo_sal > 5000\nORDER BY novo_sal DESC;",
        "options": [
            "Falha no ORDER BY porque não se pode ordenar por expressão calculada.",
            "Falha no SELECT porque faltou GROUP BY para multiplicar salário.",
            "Falha no WHERE porque AS não pode ser usado em colunas numéricas.",
            "Não falha: aliases definidos no SELECT são globais para toda a instrução.",
            "Falha no WHERE porque WHERE executa logicamente antes do SELECT, quando o alias novo_sal ainda não existe.",
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: WHERE é avaliado antes do SELECT na ordem lógica SQL; logo aliases do SELECT só são visíveis no ORDER BY, não no WHERE.",
        "steps": [
            "Ordem lógica: FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY.",
            "Quando o WHERE avalia novo_sal > 5000, o SELECT ainda não criou o apelido novo_sal.",
            "Solução: repetir salario * 1.15 > 5000 no WHERE (ou usar CTE/subconsulta); o ORDER BY pode manter novo_sal DESC.",
        ],
        "optionExplanations": [
            "Incorreta: ORDER BY executa após o SELECT e enxerga perfeitamente o alias novo_sal.",
            "Incorreta: expressões aritméticas por linha não precisam de GROUP BY.",
            "Incorreta: AS funciona para qualquer tipo de expressão no SELECT.",
            "Incorreta: aliases do SELECT não existem nas fases anteriores (FROM, WHERE, GROUP BY, HAVING).",
            "Correta: descreve exatamente a precedência lógica entre WHERE e SELECT.",
        ],
        "solutionCode": "SELECT nome, salario * 1.15 AS novo_sal FROM funcionario WHERE salario * 1.15 > 5000 ORDER BY novo_sal DESC;",
    },
    {
        "id": "bd-sql-q12",
        "category": "bd-sql",
        "subtopic": "6.6 Paginação LIMIT/OFFSET",
        "level": "Intermediário",
        "title": "Fórmula de paginação determinística com LIMIT e OFFSET",
        "stem": (
            "Uma API REST exibe 12 livros por página (páginas numeradas a partir de `1`). "
            "Qual cláusula traz corretamente a **página 4** ordenada pelo título sem ambiguidade em empates?"
        ),
        "code": "",
        "options": [
            "ORDER BY titulo ASC LIMIT 12 OFFSET 48",
            "ORDER BY titulo ASC, id_livro ASC LIMIT 12 OFFSET 36",
            "ORDER BY titulo ASC LIMIT 36 OFFSET 12",
            "ORDER BY id_livro ASC LIMIT 12 OFFSET 4",
            "LIMIT 12 OFFSET 36 ORDER BY titulo ASC",
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: OFFSET = (pagina - 1) * tamanho = (4 - 1) * 12 = 36, com desempate único por id_livro.",
        "steps": [
            "Página 1 pula 0; Página 2 pula 12; Página 3 pula 24; Página 4 pula 36 registros.",
            "Incluir id_livro (PK) no ORDER BY evita que livros de mesmo título troquem de posição entre páginas.",
        ],
        "optionExplanations": [
            "Incorreta: OFFSET 48 exibiria a página 5, além de não desempatar títulos iguais.",
            "Correta: pula 36 itens, pega 12 e garante ordenação determinística via PK.",
            "Incorreta: LIMIT 36 OFFSET 12 retornaria 36 itens a partir do 13º.",
            "Incorreta: OFFSET 4 pula apenas 4 linhas e ordena por id_livro em vez de título.",
            "Incorreta: LIMIT/OFFSET deve vir após ORDER BY na sintaxe SQL.",
        ],
        "solutionCode": "SELECT id_livro, titulo FROM livro ORDER BY titulo ASC, id_livro ASC LIMIT 12 OFFSET 36;",
    },
    {
        "id": "bd-sql-q13",
        "category": "bd-sql",
        "subtopic": "6.7 Junções LEFT JOIN vs WHERE",
        "level": "Avançado",
        "title": "Conversão acidental de LEFT JOIN em INNER JOIN",
        "stem": (
            "Temos 3 clientes (`C1, C2, C3`). Apenas `C1` fez um pedido em 2026 (`status='PAGO'`), `C2` fez um pedido `'CANCELADO'` "
            "e `C3` nunca fez pedidos. Quantos clientes retornam na consulta abaixo?"
        ),
        "code": "SELECT c.nome, p.id_pedido\nFROM cliente c\nLEFT JOIN pedido p ON p.id_cliente = c.id_cliente\nWHERE p.status = 'PAGO';",
        "options": [
            "3 linhas: C1 com seu pedido, C2 e C3 com NULL.",
            "2 linhas: C1 com pedido e C3 com NULL.",
            "0 linhas, pois LEFT JOIN não aceita WHERE.",
            "1 linha: apenas C1.",
            "2 linhas: C1 e C2.",
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: o filtro p.status = 'PAGO' no WHERE descarta C2 ('CANCELADO') e C3 (NULL = 'PAGO' é UNKNOWN), deixando só C1.",
        "steps": [
            "O LEFT JOIN gera inicialmente (C1, PAGO), (C2, CANCELADO) e (C3, NULL).",
            "Em seguida o WHERE testa p.status = 'PAGO': C2 falha ('CANCELADO' != 'PAGO') e C3 falha (NULL = 'PAGO' -> UNKNOWN).",
            "Se o objetivo era manter todos os clientes, p.status = 'PAGO' deveria estar dentro do ON.",
        ],
        "optionExplanations": [
            "Incorreta: só ocorreria se p.status = 'PAGO' estivesse no ON, não no WHERE.",
            "Incorreta: C3 também é eliminado pelo WHERE pois seu p.status é NULL.",
            "Incorreta: LEFT JOIN aceita WHERE normalmente, mas o filtro ocorre depois da junção.",
            "Correta: apenas C1 atende p.status = 'PAGO' após o LEFT JOIN.",
            "Incorreta: C2 tem status 'CANCELADO' e falha no WHERE.",
        ],
        "solutionCode": "SELECT c.nome, p.id_pedido FROM cliente c LEFT JOIN pedido p ON p.id_cliente = c.id_cliente AND p.status = 'PAGO';",
    },
    {
        "id": "bd-sql-q14",
        "category": "bd-sql",
        "subtopic": "6.7 SELF JOIN",
        "level": "Intermediário",
        "title": "Consulta hierárquica com SELF JOIN",
        "stem": (
            "Na tabela `empregado(id_emp, nome, id_gerente)`, o diretor-geral possui `id_gerente IS NULL`. "
            "Para listar **todos** os empregados acompanhados do nome de seu gerente (exibindo `NULL` para o diretor-geral), "
            "qual junção deve ser utilizada?"
        ),
        "code": "",
        "options": [
            "empregado e LEFT JOIN empregado g ON e.id_gerente = g.id_emp",
            "empregado e INNER JOIN empregado g ON e.id_gerente = g.id_emp",
            "empregado e CROSS JOIN empregado g",
            "empregado e LEFT JOIN empregado g ON e.id_emp = g.id_emp",
            "empregado e RIGHT JOIN empregado g ON e.id_gerente = g.id_emp",
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: LEFT JOIN preserva o diretor-geral (e.id_gerente IS NULL) ligando sua FK e.id_gerente à PK g.id_emp do gerente.",
        "steps": [
            "Como o diretor-geral tem id_gerente = NULL, um INNER JOIN o excluiria do resultado.",
            "LEFT JOIN preserva todo empregado 'e' à esquerda e busca o registro 'g' onde g.id_emp = e.id_gerente.",
        ],
        "optionExplanations": [
            "Correta: alias duplo + LEFT JOIN + condição FK do subordinado igual à PK do gerente.",
            "Incorreta: INNER JOIN descartaria o diretor-geral.",
            "Incorreta: CROSS JOIN combinaria todos com todos.",
            "Incorreta: e.id_emp = g.id_emp juntaria cada pessoa consigo mesma, não com seu gerente.",
            "Incorreta: RIGHT JOIN preservaria todos como gerentes (incluindo quem não gerencia ninguém), não garantindo o diretor-geral na coluna 'e'.",
        ],
        "solutionCode": "SELECT e.nome AS empregado, g.nome AS gerente FROM empregado e LEFT JOIN empregado g ON e.id_gerente = g.id_emp;",
    },
    {
        "id": "bd-sql-q15",
        "category": "bd-sql",
        "subtopic": "6.8 Funções de Agregação",
        "level": "Básico",
        "title": "Diferença entre COUNT(*), COUNT(col) e AVG(col) com NULL",
        "stem": (
            "Uma tabela `avaliacao` possui 4 linhas com valores de `nota`: `10.0`, `6.0`, `NULL`, `8.0`. "
            "Quais são os valores exatos retornados por `COUNT(*)`, `COUNT(nota)` e `AVG(nota)`?"
        ),
        "code": "",
        "options": [
            "4, 4 e 6.0",
            "3, 3 e 8.0",
            "4, 3 e 8.0",
            "4, 3 e 6.0",
            "4, 3 e NULL",
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: COUNT(*) = 4; COUNT(nota) ignora NULL = 3; AVG(nota) = (10 + 6 + 8) / 3 = 8.0.",
        "steps": [
            "COUNT(*) conta todas as 4 tuplas da tabela.",
            "COUNT(nota) e AVG(nota) ignoram tuplas com nota NULL: soma = 24.0 dividida por 3 = 8.0.",
        ],
        "optionExplanations": [
            "Incorreta: COUNT(nota) e AVG(nota) ignoram valores NULL (não tratam NULL como 0).",
            "Incorreta: COUNT(*) conta inclusive linhas com colunas nulas (4).",
            "Correta: 4 linhas totais, 3 notas não nulas e média 24/3 = 8.0.",
            "Incorreta: 6.0 resultaria de dividir 24 por 4, o que AVG() não faz.",
            "Incorreta: funções agregadas ignoram NULLs em vez de propagar NULL (a menos que todas as linhas sejam NULL).",
        ],
        "solutionCode": "SELECT COUNT(*), COUNT(nota), AVG(nota) FROM avaliacao;",
    },
    {
        "id": "bd-sql-q16",
        "category": "bd-sql",
        "subtopic": "6.8 Agregação em Tabela Vazia",
        "level": "Intermediário",
        "title": "Retorno de COUNT(*) e SUM() quando o WHERE não encontra linhas",
        "stem": (
            "Considere a consulta `SELECT COUNT(*) AS qtd, SUM(valor) AS total FROM venda WHERE ano = 1999;` "
            "sabendo que **não existem** vendas em 1999. O que o SGBD retorna?"
        ),
        "code": "",
        "options": [
            "Zero linhas (conjunto resultado vazio).",
            "Uma linha contendo qtd = 0 e total = NULL.",
            "Uma linha contendo qtd = 0 e total = 0.",
            "Uma linha contendo qtd = NULL e total = NULL.",
            "Erro de divisão por zero.",
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: agregações sem GROUP BY sempre retornam exatamente 1 linha; COUNT(*) dá 0 e SUM/AVG/MIN/MAX retornam NULL.",
        "steps": [
            "Sem GROUP BY, uma consulta agregada sempre devolve exatamente 1 linha resumo.",
            "Sobre conjunto vazio, COUNT(*) = 0, enquanto SUM(valor) = NULL (exigindo COALESCE(SUM(valor), 0) para virar 0).",
        ],
        "optionExplanations": [
            "Incorreta: conjunto vazio só retornaria 0 linhas se houvesse GROUP BY.",
            "Correta: comportamento padrão ANSI SQL para agregações sem GROUP BY sobre conjunto vazio.",
            "Incorreta: SUM() sobre 0 linhas retorna NULL, não 0.",
            "Incorreta: COUNT(*) nunca retorna NULL; retorna 0.",
            "Incorreta: não há divisão envolvida.",
        ],
        "solutionCode": "SELECT COUNT(*) AS qtd, COALESCE(SUM(valor), 0) AS total FROM venda WHERE ano = 1999;",
    },
    {
        "id": "bd-sql-q17",
        "category": "bd-sql",
        "subtopic": "6.9 GROUP BY & HAVING",
        "level": "Intermediário",
        "title": "Regra de colunas no SELECT com GROUP BY",
        "stem": (
            "Qual das consultas abaixo é **inválida** no SQL padrão (ANSI SQL) por violar a regra de agrupamento?"
        ),
        "code": "",
        "options": [
            "SELECT id_depto, COUNT(*) FROM func GROUP BY id_depto;",
            "SELECT id_depto, MAX(salario) FROM func GROUP BY id_depto HAVING COUNT(*) > 2;",
            "SELECT id_depto, nome, AVG(salario) FROM func GROUP BY id_depto;",
            "SELECT id_depto, cargo, SUM(salario) FROM func GROUP BY id_depto, cargo;",
            "SELECT COUNT(*), MIN(salario) FROM func;",
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: 'nome' está no SELECT sem função de agregação e sem constar no GROUP BY (não é determinado funcionalmente por id_depto).",
        "steps": [
            "Cada grupo gerado por GROUP BY id_depto reúne vários funcionários com nomes distintos.",
            "Logo o SGBD não sabe qual 'nome' exibir para o grupo, tornando a consulta inválida no SQL estrito.",
        ],
        "optionExplanations": [
            "Incorreta (consulta válida): id_depto está no GROUP BY e COUNT(*) é agregada.",
            "Incorreta (consulta válida): HAVING pode usar agregação mesmo que COUNT(*) não esteja no SELECT.",
            "Correta (consulta inválida): viola a regra de projeção do GROUP BY ao projetar 'nome' não agrupado nem agregado.",
            "Incorreta (consulta válida): ambas id_depto e cargo estão no GROUP BY.",
            "Incorreta (consulta válida): só há funções agregadas no SELECT.",
        ],
        "solutionCode": "SELECT id_depto, AVG(salario) FROM func GROUP BY id_depto;",
    },
    {
        "id": "bd-sql-q18",
        "category": "bd-sql",
        "subtopic": "6.9 WHERE vs HAVING",
        "level": "Intermediário",
        "title": "Eficiência e semântica entre WHERE e HAVING",
        "stem": (
            "Deseja-se calcular o total vendido por vendedor apenas para vendas com `status = 'CONCLUIDA'` "
            "e exibir somente os vendedores cuja soma final ultrapasse `10000`. Qual combinação é correta e ótima?"
        ),
        "code": "",
        "options": [
            "Colocar status = 'CONCLUIDA' e SUM(valor) > 10000 ambos no WHERE.",
            "Colocar status = 'CONCLUIDA' e SUM(valor) > 10000 ambos no HAVING (sem WHERE).",
            "Colocar SUM(valor) > 10000 no WHERE e status = 'CONCLUIDA' no HAVING.",
            "Não usar GROUP BY, apenas WHERE status = 'CONCLUIDA' AND SUM(valor) > 10000.",
            "Colocar status = 'CONCLUIDA' no WHERE (filtra linhas antes) e SUM(valor) > 10000 no HAVING (filtra grupos depois).",
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: filtros por linha vão no WHERE (inclusive aproveitando índices antes do agrupamento); filtros sobre agregações vão no HAVING.",
        "steps": [
            "status = 'CONCLUIDA' é atributo de cada venda individual, então deve ir no WHERE.",
            "SUM(valor) > 10000 depende do grupo formado por vendedor, então deve ir no HAVING.",
        ],
        "optionExplanations": [
            "Incorreta: WHERE não aceita funções agregadas como SUM(valor).",
            "Incorreta: 'status' não está no GROUP BY nem agregado, logo falha no HAVING e desperdiça trabalho agrupando vendas canceladas.",
            "Incorreta: inverte completamente os papéis de WHERE e HAVING.",
            "Incorreta: misturar id_vendedor e SUM sem GROUP BY e usar SUM no WHERE é inválido.",
            "Correta: separa filtro de tupla (WHERE) do filtro de grupo (HAVING).",
        ],
        "solutionCode": "SELECT id_vendedor, SUM(valor) AS total FROM venda WHERE status = 'CONCLUIDA' GROUP BY id_vendedor HAVING SUM(valor) > 10000;",
    },
    {
        "id": "bd-sql-q19",
        "category": "bd-sql",
        "subtopic": "6.10 Subconsultas (NOT IN + NULL)",
        "level": "Avançado",
        "title": "A armadilha do operador NOT IN com subconsulta contendo NULL",
        "stem": (
            "Considere `cliente(id_cli)` com valores `{1, 2, 3}` e `pedido(id_ped, id_cli)` onde as linhas possuem `id_cli` iguais a `{1, NULL}`. "
            "O que retorna `SELECT id_cli FROM cliente WHERE id_cli NOT IN (SELECT id_cli FROM pedido);`?"
        ),
        "code": "",
        "options": [
            "0 linhas (conjunto vazio), pois x <> NULL avalia UNKNOWN e invalida o AND do NOT IN.",
            "2 linhas: 2 e 3.",
            "3 linhas: 1, 2 e 3.",
            "1 linha: apenas 3.",
            "Erro de chave estrangeira.",
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: 2 NOT IN (1, NULL) equivale a 2<>1 AND 2<>NULL = TRUE AND UNKNOWN = UNKNOWN -> nenhuma linha passa!",
        "steps": [
            "A subconsulta devolve o conjunto {1, NULL}.",
            "Para id_cli=1: 1<>1 é FALSE -> rejeita. Para id_cli=2 ou 3: TRUE AND (2<>NULL) = UNKNOWN -> rejeita também!",
            "Correção: adicionar WHERE id_cli IS NOT NULL na subconsulta ou reescrever com NOT EXISTS.",
        ],
        "optionExplanations": [
            "Correta: é uma das pegadinhas mais famosas da linguagem SQL e de provas de BD.",
            "Incorreta: seria o esperado intuitivamente, mas o NULL na lista destrói toda a conjunção.",
            "Incorreta: 1 está explicitamente na lista.",
            "Incorreta: tanto 2 quanto 3 falham pelo mesmo motivo (UNKNOWN).",
            "Incorreta: é uma consulta SELECT válida, sem erro de FK.",
        ],
        "solutionCode": "SELECT id_cli FROM cliente c WHERE NOT EXISTS (SELECT 1 FROM pedido p WHERE p.id_cli = c.id_cli);",
    },
    {
        "id": "bd-sql-q20",
        "category": "bd-sql",
        "subtopic": "6.10 Subconsultas ANY vs ALL",
        "level": "Intermediário",
        "title": "Semântica dos quantificadores > ANY e > ALL",
        "stem": (
            "Se a subconsulta `S` retorna o conjunto de salários não nulos `{3000, 4500, 6000}`, quais condições são equivalentes "
            "a `x > ANY (S)` e `x > ALL (S)`, respectivamente?"
        ),
        "code": "",
        "options": [
            "x > 6000 e x > 3000",
            "x = 3000 e x = 6000",
            "x > 4500 e x > 6000",
            "x > 3000 (maior que o mínimo) e x > 6000 (maior que o máximo)",
            "x >= 3000 e x >= 6000",
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: > ANY significa maior que ao menos um (> MIN = 3000); > ALL significa maior que todos (> MAX = 6000).",
        "steps": [
            "Para ser maior que algum elemento de {3000, 4500, 6000}, basta superar o menor deles (3000).",
            "Para ser maior que todos os elementos, é preciso superar o maior deles (6000).",
        ],
        "optionExplanations": [
            "Incorreta: inverteu ANY com ALL.",
            "Incorreta: > não é igualdade.",
            "Incorreta: 3500 também satisfaz > ANY (pois 3500 > 3000).",
            "Correta: > ANY <=> > MIN e > ALL <=> > MAX.",
            "Incorreta: o operador estrito > não inclui igualdade (>=" + ").",
        ],
        "solutionCode": "-- Em SQLite (que não tem ANY/ALL): WHERE x > (SELECT MIN(s) ...) e WHERE x > (SELECT MAX(s) ...);",
    },
    {
        "id": "bd-sql-q21",
        "category": "bd-sql",
        "subtopic": "6.11 Subconsultas Correlacionadas",
        "level": "Intermediário",
        "title": "Identificando uma subconsulta correlacionada",
        "stem": (
            "Observe as duas consultas abaixo. Por que a consulta II depende da consulta externa e qual é seu significado?"
        ),
        "code": "-- I:  SELECT nome FROM func WHERE salario > (SELECT AVG(salario) FROM func);\n-- II: SELECT f.nome FROM func f WHERE f.salario > (SELECT AVG(g.salario) FROM func g WHERE g.id_depto = f.id_depto);",
        "options": [
            "Apenas I é correlacionada porque usa AVG sobre a mesma tabela.",
            "Ambas são não correlacionadas e retornam exatamente as mesmas linhas.",
            "II é inválida em SQL porque referencia a tabela func duas vezes.",
            "II é correlacionada porque referencia f.id_depto da consulta externa; retorna funcionários que ganham acima da média do seu próprio departamento.",
            "II executa a subconsulta uma única vez para toda a empresa.",
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: g.id_depto = f.id_depto vincula a subconsulta à linha atual 'f', calculando a média específica do departamento de cada funcionário.",
        "steps": [
            "Na consulta I, a subconsulta não menciona nenhuma tabela externa -> calcula a média global da empresa 1 vez.",
            "Na consulta II, f.id_depto vem da consulta externa -> é reavaliada logicamente por departamento/tupla de f.",
        ],
        "optionExplanations": [
            "Incorreta: I é autossuficiente e não referencia o escopo externo.",
            "Incorreta: ganhar acima da média global difere de ganhar acima da média do próprio departamento.",
            "Incorreta: usar aliases distintos (f e g) permite auto-referência perfeitamente.",
            "Correta: explica a dependência de escopo e a semântica exata.",
            "Incorreta: a média varia conforme f.id_depto.",
        ],
        "solutionCode": "SELECT f.nome FROM func f WHERE f.salario > (SELECT AVG(g.salario) FROM func g WHERE g.id_depto = f.id_depto);",
    },
    {
        "id": "bd-sql-q22",
        "category": "bd-sql",
        "subtopic": "6.11 EXISTS & Divisão Relacional",
        "level": "Avançado",
        "title": "Duplo NOT EXISTS para quantificação universal ('todos')",
        "stem": (
            "Como expressar em SQL padrão a consulta equivalente à **Divisão Relacional**: "
            "'Listar os nomes dos fornecedores (`forn`) que fornecem **todas** as peças vermelhas (`peca` onde `cor = 'Vermelha'`)'?"
        ),
        "code": "",
        "options": [
            "Selecionar forn f onde NOT EXISTS (peça p vermelha tal que NOT EXISTS (fornecimento fp ligando f e p)).",
            "Selecionar forn f onde EXISTS (peça p vermelha tal que EXISTS (fornecimento fp ligando f e p)).",
            "Selecionar forn f com LEFT JOIN em peca onde p.cor = 'Vermelha' IS NULL.",
            "Selecionar forn f usando UNION entre fornecimentos e peças.",
            "Selecionar forn f onde EXISTS (fornecimento fp onde fp.id_peca IS NULL).",
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: 'para toda peça vermelha p, f fornece p' equivale logicamente a 'não existe peça vermelha p que f não forneça'.",
        "steps": [
            "SQL não possui operador FOR ALL nativo para conjuntos relacionais.",
            "Aplicamos a equivalência lógica ∀x P(x) ≡ ¬∃x ¬P(x): duplo NOT EXISTS.",
        ],
        "optionExplanations": [
            "Correta: padrão clássico de divisão relacional em SQL (Elmasri Cap. 5).",
            "Incorreta: EXISTS simples encontra quem fornece PELO MENOS UMA peça vermelha, não todas.",
            "Incorreta: não verifica cobertura completa do conjunto de peças vermelhas.",
            "Incorreta: UNION apenas empilha resultados.",
            "Incorreta: apenas testa registros nulos de fornecimento.",
        ],
        "solutionCode": "SELECT f.nome FROM forn f WHERE NOT EXISTS (SELECT 1 FROM peca p WHERE p.cor='Vermelha' AND NOT EXISTS (SELECT 1 FROM fornecimento fp WHERE fp.id_forn=f.id_forn AND fp.id_peca=p.id_peca));",
    },
    {
        "id": "bd-sql-q23",
        "category": "bd-sql",
        "subtopic": "6.12 Operações de Conjunto",
        "level": "Básico",
        "title": "Regras de UNION vs UNION ALL",
        "stem": (
            "Sobre `SELECT A UNION SELECT B` versus `SELECT A UNION ALL SELECT B`, qual afirmação é verdadeira?"
        ),
        "code": "",
        "options": [
            "UNION ALL exige menos colunas do segundo SELECT que UNION.",
            "UNION elimina tuplas duplicadas (custando ordenação ou hashing extra), enquanto UNION ALL preserva todas as ocorrências de ambos os resultados.",
            "UNION preserva duplicatas e UNION ALL ordena alfabeticamente automaticamente.",
            "UNION permite colocar ORDER BY antes da palavra-chave UNION.",
            "UNION ALL é equivalente ao operador INTERSECT.",
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: UNION deduplica (DISTINCT implícito), enquanto UNION ALL concatena preservando duplicatas e evitando custo de ordenação/hash.",
        "steps": [
            "Por padrão, operações de conjunto da álgebra (UNION, INTERSECT, EXCEPT) operam sobre conjuntos sem duplicatas.",
            "UNION ALL opera sobre multiconjuntos (bags), sendo mais rápido quando duplicatas são aceitas ou impossíveis.",
        ],
        "optionExplanations": [
            "Incorreta: ambos exigem exatamente o mesmo número de colunas e tipos compatíveis.",
            "Correta: resume exatamente a diferença semântica e de desempenho.",
            "Incorreta: é exatamente o oposto quanto a duplicatas.",
            "Incorreta: ORDER BY só pode aparecer uma vez ao final de toda a expressão de conjunto.",
            "Incorreta: INTERSECT retorna apenas elementos comuns, não a concatenação.",
        ],
        "solutionCode": "SELECT email FROM aluno UNION ALL SELECT email FROM professor;",
    },
    {
        "id": "bd-sql-q24",
        "category": "bd-sql",
        "subtopic": "6.12 INTERSECT e EXCEPT",
        "level": "Intermediário",
        "title": "Resultado exato de EXCEPT (Diferença)",
        "stem": (
            "Considere que a consulta `Q1` retorna `{10, 20, 30, 40}` e a consulta `Q2` retorna `{30, 40, 50}`. "
            "O que retorna `(Q1 EXCEPT Q2)`?"
        ),
        "code": "",
        "options": [
            "{50}",
            "{30, 40}",
            "{10, 20}",
            "{10, 20, 50}",
            "{10, 20, 30, 40, 50}",
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: EXCEPT calcula Q1 - Q2, retornando os elementos presentes em Q1 que não pertencem a Q2: {10, 20}.",
        "steps": [
            "A diferença de conjuntos Q1 EXCEPT Q2 não é comutativa.",
            "Removem-se de {10, 20, 30, 40} os elementos de Q2 ({30, 40, 50}), restando {10, 20}.",
        ],
        "optionExplanations": [
            "Incorreta: {50} seria Q2 EXCEPT Q1.",
            "Incorreta: {30, 40} é Q1 INTERSECT Q2.",
            "Correta: {10, 20} são exatamente os itens exclusivos de Q1.",
            "Incorreta: {10, 20, 50} seria a diferença simétrica.",
            "Incorreta: {10, 20, 30, 40, 50} é Q1 UNION Q2.",
        ],
        "solutionCode": "SELECT id FROM t1 EXCEPT SELECT id FROM t2;",
    },
    {
        "id": "bd-sql-q25",
        "category": "bd-sql",
        "subtopic": "6.13 Visões (CREATE VIEW)",
        "level": "Intermediário",
        "title": "Restrições de atualização em Visões e WITH CHECK OPTION",
        "stem": (
            "Considere `CREATE VIEW vw_senior AS SELECT id, nome, salario FROM func WHERE salario >= 8000 WITH CHECK OPTION;`. "
            "O que ocorre ao executar `INSERT INTO vw_senior (id, nome, salario) VALUES (99, 'Lia', 4500);`?"
        ),
        "code": "",
        "options": [
            "A linha é inserida na tabela func e aparece normalmente em vw_senior.",
            "A linha é inserida apenas na View, sem alterar a tabela-base func.",
            "O comando falha sempre porque Views em SQL nunca aceitam INSERT.",
            "O SGBD ajusta automaticamente o salário para 8000.",
            "O INSERT é rejeitado porque WITH CHECK OPTION exige que a nova tupla satisfaça a condição WHERE salario >= 8000 da View.",
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: WITH CHECK OPTION impede inserções ou atualizações via View que fariam a linha desaparecer da própria View (4500 < 8000).",
        "steps": [
            "vw_senior é uma View simples sobre 1 tabela contendo sua PK (id), portanto aceita DML desde que respeite restrições.",
            "WITH CHECK OPTION valida se a nova linha atende ao WHERE salario >= 8000; como 4500 falha, o SGBD bloqueia o INSERT.",
        ],
        "optionExplanations": [
            "Incorreta: sem WITH CHECK OPTION ela iria para func sem aparecer na View; COM WITH CHECK OPTION, é bloqueada.",
            "Incorreta: Views comuns não armazenam dados próprios.",
            "Incorreta: Views simples sobre uma única tabela sem agregação/DISTINCT podem ser atualizáveis.",
            "Incorreta: o SGBD nunca altera valores de entrada para satisfazer CHECK OPTION.",
            "Correta: protege a visibilidade e a invariante definida pelo WHERE da View.",
        ],
        "solutionCode": "INSERT INTO vw_senior (id, nome, salario) VALUES (99, 'Lia', 8500); -- válido",
    },
    {
        "id": "bd-sql-q26",
        "category": "bd-sql",
        "subtopic": "6.13 Segurança DCL (GRANT/REVOKE)",
        "level": "Básico",
        "title": "Princípio do menor privilégio com DCL e Views",
        "stem": (
            "Um analista precisa consultar `nome` e `departamento` dos colaboradores, mas **não** pode ter acesso à coluna `salario` "
            "nem alterar registros. Qual estratégia DCL implementa corretamente esse requisito?"
        ),
        "code": "",
        "options": [
            "Conceder GRANT ALL ON funcionario TO analista e pedir que não consulte salario.",
            "Criar uma View projetando apenas (nome, departamento) e conceder somente GRANT SELECT ON vw_colab TO analista.",
            "Conceder GRANT UPDATE ON funcionario TO analista.",
            "Usar TRUNCATE TABLE para ocultar a coluna salario.",
            "Usar REVOKE SELECT ON salario FROM analista mantendo GRANT ALL na tabela.",
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Views encapsulam projeção vertical/horizontal e GRANT SELECT na View concede apenas leitura das colunas permitidas.",
        "steps": [
            "Crie a View expondo somente nome e departamento.",
            "Não dê GRANT na tabela-base funcionario; conceda apenas GRANT SELECT na View.",
        ],
        "optionExplanations": [
            "Incorreta: GRANT ALL permite ler salário e até apagar dados.",
            "Correta: combina abstração de View (nível externo) com menor privilégio via GRANT SELECT.",
            "Incorreta: GRANT UPDATE não permite SELECT e ainda autoriza modificações.",
            "Incorreta: TRUNCATE apaga todas as linhas da tabela.",
            "Incorreta: GRANT ALL inclui privilégios que não deveriam existir; deve-se conceder apenas o mínimo necessário.",
        ],
        "solutionCode": "CREATE VIEW vw_colab AS SELECT nome, id_depto FROM funcionario; GRANT SELECT ON vw_colab TO analista;",
    },
    {
        "id": "bd-sql-q27",
        "category": "bd-sql",
        "subtopic": "6.14 Índices B+-tree & Desempenho",
        "level": "Intermediário",
        "title": "Trade-off de criação indiscriminada de índices",
        "stem": (
            "Uma tabela de logs recebe 50.000 `INSERT`s por minuto e sofre poucas consultas analíticas diárias. "
            "Um desenvolvedor propõe criar 12 índices diferentes sobre quase todas as colunas. Qual é a consequência direta?"
        ),
        "code": "",
        "options": [
            "Os INSERTs ficam 12 vezes mais rápidos por usarem Árvore B+.",
            "O espaço em disco diminui porque índices comprimem a tabela.",
            "Apenas o comando SELECT fica mais lento; INSERT e DELETE não são afetados.",
            "O SGBD passa a proibir qualquer UPDATE na tabela.",
            "A taxa de escrita (INSERT/UPDATE/DELETE) degrada fortemente e o armazenamento cresce, pois toda mutação precisa atualizar as 12 Árvores B+.",
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: índices aceleram leituras seletivas, mas impõem overhead de atualização em disco/CPU a cada INSERT, DELETE ou UPDATE nas colunas indexadas.",
        "steps": [
            "Cada índice é uma estrutura física adicional (geralmente Árvore B+).",
            "Em cargas intensivas de escrita (OLTP/logs), manter 12 índices gera dezenas de I/Os extras por inserção.",
        ],
        "optionExplanations": [
            "Incorreta: INSERT precisa inserir a chave em cada uma das 12 Árvores B+, ficando mais lento.",
            "Incorreta: índices ocupam espaço extra além do arquivo de dados principal.",
            "Incorreta: SELECT é justamente o que índices buscam acelerar, enquanto escritas sofrem penalidade.",
            "Incorreta: UPDATE continua permitido, porém custoso.",
            "Correta: descreve o clássico trade-off leitura vs escrita em indexação.",
        ],
        "solutionCode": "-- Mantenha apenas índices realmente usados pelos filtros/JOINs críticos via EXPLAIN.",
    },
    {
        "id": "bd-sql-q28",
        "category": "bd-sql",
        "subtopic": "6.14 Predicados SARGable & Índice Composto",
        "level": "Avançado",
        "title": "Regra do prefixo à esquerda e uso de funções sobre colunas indexadas",
        "stem": (
            "Existe um índice B+ composto `CREATE INDEX idx_ped ON pedido(id_cliente, data_ped)`. "
            "Qual consulta aproveita **melhor** esse índice via busca em Árvore B+ (sem Full Table Scan)?"
        ),
        "code": "",
        "options": [
            "SELECT * FROM pedido WHERE data_ped = '2026-05-10';",
            "SELECT * FROM pedido WHERE id_cliente + 1 = 101;",
            "SELECT * FROM pedido WHERE id_cliente = 100 AND data_ped >= '2026-01-01';",
            "SELECT * FROM pedido WHERE CAST(id_cliente AS TEXT) LIKE '%00';",
            "SELECT * FROM pedido WHERE EXTRACT(YEAR FROM data_ped) = 2026;",
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: usa o prefixo esquerdo (id_cliente = 100) + intervalo em data_ped com colunas limpas (predicado SARGable).",
        "steps": [
            "Índice composto (id_cliente, data_ped) ordena primeiro por id_cliente e depois por data_ped.",
            "Filtrar id_cliente = 100 e faixa em data_ped permite descida direta na Árvore B+ e varredura contígua nas folhas.",
        ],
        "optionExplanations": [
            "Incorreta: pula a primeira coluna do índice (id_cliente), violando o prefixo à esquerda.",
            "Incorreta: aplicar aritmética (id_cliente + 1) torna o predicado não SARGable.",
            "Correta: respeita o prefixo à esquerda e mantém ambas as colunas sem transformações.",
            "Incorreta: CAST + LIKE com '%' inicial impede uso de índice B+.",
            "Incorreta: além de usar função sobre data_ped, ignora id_cliente.",
        ],
        "solutionCode": "SELECT * FROM pedido WHERE id_cliente = 100 AND data_ped >= '2026-01-01';",
    },
    {
        "id": "bd-sql-q29",
        "category": "bd-sql",
        "subtopic": "6.15 Transações ACID & TCL",
        "level": "Básico",
        "title": "Comportamento de SAVEPOINT e ROLLBACK",
        "stem": (
            "Uma tabela `conta` começa com `saldo = 1000` para `id = 1`. Analise a sequência de comandos TCL/DML abaixo. "
            "Qual é o saldo final persistido para `id = 1` após o `COMMIT`?"
        ),
        "code": "BEGIN;\nUPDATE conta SET saldo = saldo - 200 WHERE id = 1;\nSAVEPOINT p1;\nUPDATE conta SET saldo = saldo - 500 WHERE id = 1;\nROLLBACK TO p1;\nUPDATE conta SET saldo = saldo + 50 WHERE id = 1;\nCOMMIT;",
        "options": [
            "850",
            "1000",
            "350",
            "800",
            "300",
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: 1000 - 200 = 800 (no SAVEPOINT p1); -500 é desfeito por ROLLBACK TO p1 (volta a 800); +50 resulta em 850 no COMMIT.",
        "steps": [
            "Primeiro UPDATE reduz saldo de 1000 para 800 e registra SAVEPOINT p1.",
            "Segundo UPDATE reduz de 800 para 300, mas ROLLBACK TO p1 desfaz apenas até p1 (saldo volta a 800).",
            "Terceiro UPDATE soma 50 -> 850, confirmado pelo COMMIT.",
        ],
        "optionExplanations": [
            "Correta: 1000 - 200 = 800; desfaz o -500; + 50 = 850.",
            "Incorreta: seria 1000 apenas com ROLLBACK completo (sem TO p1).",
            "Incorreta: 350 ocorreria se o segundo UPDATE (-500) não tivesse sido desfeito.",
            "Incorreta: 800 ignora o terceiro UPDATE (+50).",
            "Incorreta: 300 era o valor temporário antes do ROLLBACK TO p1.",
        ],
        "solutionCode": "-- Saldo final confirmado = 850.",
    },
    {
        "id": "bd-sql-q30",
        "category": "bd-sql",
        "subtopic": "6.15 Triggers & JDBC",
        "level": "Intermediário",
        "title": "Integração JDBC com Transações e Papel dos Triggers (ECA)",
        "stem": (
            "Ao executar duas atualizações dependentes via Java JDBC (débito e crédito) com garantia de atomicidade, "
            "e registrar automaticamente uma auditoria no banco sempre que o saldo mudar, qual combinação está correta?"
        ),
        "code": "",
        "options": [
            "Manter conn.setAutoCommit(true) e usar Statement simples concatenando strings.",
            "Usar ResultSet.next() para efetivar COMMIT automático ao fechar o cursor.",
            "Substituir o banco por uma View com WITH CHECK OPTION para fazer rollback.",
            "Configurar conn.setAutoCommit(false) com commit()/rollback() no try/catch (PreparedStatement) + Trigger AFTER UPDATE no SGBD acessando OLD e NEW.",
            "Criar um Trigger BEFORE SELECT para cancelar a consulta caso o saldo seja negativo.",
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: JDBC exige setAutoCommit(false) + commit()/rollback() explícitos para atomicidade; Triggers AFTER UPDATE registram OLD/NEW no SGBD.",
        "steps": [
            "Por padrão, JDBC vem com autocommit=true, o que quebraria a atomicidade entre débito e crédito.",
            "Com setAutoCommit(false), PreparedStatement evita SQL Injection e try/catch garante commit ou rollback.",
            "Um Trigger AFTER UPDATE ... FOR EACH ROW lê OLD.saldo e NEW.saldo para gravar auditoria automaticamente.",
        ],
        "optionExplanations": [
            "Incorreta: autocommit=true commita o débito isoladamente e concatenação abre brecha para SQL Injection.",
            "Incorreta: ResultSet apenas itera tuplas de consultas.",
            "Incorreta: Views não gerenciam controle transacional.",
            "Correta: alinha exatamente boas práticas de JDBC e modelo ECA de Triggers.",
            "Incorreta: não existem Triggers disparados por SELECT em SQL padrão (apenas INSERT, UPDATE, DELETE).",
        ],
        "solutionCode": "// Java: conn.setAutoCommit(false); try { ... conn.commit(); } catch (SQLException e) { conn.rollback(); }",
    },
]

CERTO_ERRADO = [
    {
        "id": "bd-sql-ce1",
        "category": "bd-sql",
        "subtopic": "6.5 Lógica Trivalente",
        "statement": "Em SQL padrão, a expressão `NULL = NULL` avalia para `TRUE`, permitindo usar `WHERE coluna = NULL` para localizar campos vazios.",
        "answer": False,
        "steps": [
            "Na lógica trivalente (3VL) da SQL, NULL representa valor desconhecido.",
            "Qualquer comparação com operadores relacionais (=, <>, <, >) envolvendo NULL retorna UNKNOWN, que o WHERE rejeita; deve-se usar IS NULL.",
        ],
        "keyPoint": "Sempre teste ausência de valor com IS NULL ou IS NOT NULL, nunca com = NULL.",
    },
    {
        "id": "bd-sql-ce2",
        "category": "bd-sql",
        "subtopic": "6.8 Agregação e NULL",
        "statement": "Em uma tabela com 10 linhas onde 4 possuem `bonus IS NULL` e 6 possuem bônus positivos, `COUNT(*)` retorna `10` enquanto `COUNT(bonus)` e `AVG(bonus)` consideram apenas as `6` linhas não nulas.",
        "answer": True,
        "steps": [
            "COUNT(*) conta todas as tuplas do conjunto, independentemente de conterem NULL em alguma coluna.",
            "COUNT(coluna) e AVG(coluna) ignoram valores NULL, somando os 6 valores válidos e dividindo por 6.",
        ],
        "keyPoint": "COUNT(*) conta linhas; COUNT(col) e AVG(col) ignoram NULLs.",
    },
    {
        "id": "bd-sql-ce3",
        "category": "bd-sql",
        "subtopic": "6.9 Ordem Lógica SQL",
        "statement": "Na ordem lógica de execução de uma consulta SQL, a cláusula `WHERE` é processada antes de `GROUP BY` e `HAVING`, razão pela qual aliases definidos no `SELECT` não podem ser referenciados no `WHERE`.",
        "answer": True,
        "steps": [
            "A sequência lógica é FROM/JOIN -> WHERE -> GROUP BY -> HAVING -> SELECT -> DISTINCT -> ORDER BY -> LIMIT.",
            "Como SELECT ocorre após WHERE, GROUP BY e HAVING, apenas ORDER BY enxerga os aliases criados no SELECT.",
        ],
        "keyPoint": "WHERE filtra tuplas antes dos grupos e antes dos aliases do SELECT existirem.",
    },
    {
        "id": "bd-sql-ce4",
        "category": "bd-sql",
        "subtopic": "6.2 DDL vs DML",
        "statement": "Os comandos `DELETE FROM cliente;` e `DROP TABLE cliente;` produzem exatamente o mesmo efeito no banco de dados: esvaziam as tuplas preservando a definição das colunas e constraints no catálogo.",
        "answer": False,
        "steps": [
            "DELETE FROM cliente (sem WHERE) é DML que remove todas as linhas mantendo a estrutura da tabela no catálogo.",
            "DROP TABLE cliente é DDL que destrói os dados e também remove completamente a definição da tabela, índices e constraints.",
        ],
        "keyPoint": "DELETE limpa linhas; TRUNCATE desaloca dados mantendo estrutura; DROP remove tudo inclusive o esquema.",
    },
    {
        "id": "bd-sql-ce5",
        "category": "bd-sql",
        "subtopic": "6.12 Conjuntos SQL",
        "statement": "Por padrão, o operador `UNION` elimina tuplas duplicadas do resultado combinado, ao passo que `UNION ALL` preserva todas as repetições evitando o custo extra de ordenação ou hashing.",
        "answer": True,
        "steps": [
            "UNION implementa a união de conjuntos matemáticos (sem duplicatas).",
            "UNION ALL concatena os fluxos de saída mantendo multiconjunto, com complexidade O(n) sem deduplicação.",
        ],
        "keyPoint": "Prefira UNION ALL quando não houver duplicatas ou quando mantê-las for aceitável.",
    },
    {
        "id": "bd-sql-ce6",
        "category": "bd-sql",
        "subtopic": "6.7 LEFT JOIN e WHERE",
        "statement": "Em `FROM curso c LEFT JOIN aluno a ON c.id = a.id_curso WHERE a.cr >= 8.0`, cursos sem nenhum aluno matriculado continuam aparecendo no resultado com `a.cr` igual a `NULL`.",
        "answer": False,
        "steps": [
            "Embora o LEFT JOIN preserve o curso sem aluno gerando a tupla (curso, NULL), a cláusula WHERE executa depois da junção.",
            "Para essa tupla, NULL >= 8.0 avalia para UNKNOWN e o WHERE a descarta, transformando o LEFT JOIN em INNER JOIN.",
        ],
        "keyPoint": "Filtros sobre a tabela direita de um LEFT JOIN devem ir no ON (ou aceitar IS NULL) para não eliminar linhas sem par.",
    },
    {
        "id": "bd-sql-ce7",
        "category": "bd-sql",
        "subtopic": "6.10 NOT IN com NULL",
        "statement": "Se a subconsulta em `WHERE id NOT IN (SELECT id_ref FROM outra)` retornar ao menos um valor `NULL`, a consulta externa retornará conjunto vazio (zero linhas), mesmo existindo IDs em `cliente` ausentes em `outra`.",
        "answer": True,
        "steps": [
            "id NOT IN (v1, NULL) equivale a id <> v1 AND id <> NULL.",
            "Como id <> NULL é UNKNOWN, toda a expressão booleana nunca avalia para TRUE e o WHERE descarta todas as linhas.",
        ],
        "keyPoint": "Proteja NOT IN com WHERE col IS NOT NULL na subconsulta ou prefira NOT EXISTS.",
    },
    {
        "id": "bd-sql-ce8",
        "category": "bd-sql",
        "subtopic": "6.13 Visões (Views)",
        "statement": "Uma Visão padrão criada com `CREATE VIEW` duplica fisicamente todas as linhas da tabela-base no disco no momento da criação, deixando de refletir atualizações posteriores na tabela original.",
        "answer": False,
        "steps": [
            "Uma View padrão é virtual: armazena apenas a definição da consulta SELECT no catálogo.",
            "Toda consulta à View lê os dados atuais das tabelas-base (apenas Views Materializadas armazenam cópia física).",
        ],
        "keyPoint": "Views comuns são consultas nomeadas e dinâmicas, não cópias estáticas.",
    },
    {
        "id": "bd-sql-ce9",
        "category": "bd-sql",
        "subtopic": "6.14 Índices B+-tree",
        "statement": "Criar um índice em Árvore B+ reduz o custo de buscas seletivas por igualdade ou faixa de `O(N)` para `O(log N)` páginas, porém aumenta o custo das operações de escrita (`INSERT`, `UPDATE`, `DELETE`) que modificam a coluna indexada.",
        "answer": True,
        "steps": [
            "A Árvore B+ tem altura logarítmica com alto fator de ramificação e folhas encadeadas.",
            "Cada modificação na coluna indexada exige atualizar também a Árvore B+, gerando I/O adicional na escrita.",
        ],
        "keyPoint": "Índices aceleram leitura (SELECT/JOIN/ORDER BY) ao custo de espaço e escrita mais lenta.",
    },
    {
        "id": "bd-sql-ce10",
        "category": "bd-sql",
        "subtopic": "6.15 Transações & JDBC",
        "statement": "No driver JDBC padrão do Java, o modo `autoCommit` inicia desabilitado (`false`), garantindo que múltiplos comandos `executeUpdate()` consecutivos formem automaticamente uma única transação atômica até `conn.close()`.",
        "answer": False,
        "steps": [
            "Pela especificação JDBC, uma nova Connection abre com autoCommit = true por padrão.",
            "Se não chamarmos conn.setAutoCommit(false), cada comando DML sofre commit isolado imediatamente após executar.",
        ],
        "keyPoint": "Em transações JDBC multi-comando, sempre use conn.setAutoCommit(false) + commit()/rollback().",
    },
]


CLASSICAL = [
    {
        "id": "bd-sql-cl1",
        "module": "bd-sql",
        "source": "Problema Clássico de Relatório Analítico (Elmasri Cap. 5 & Machado Cap. 14)",
        "title": "Ranking de Departamentos com LEFT JOIN, COALESCE, GROUP BY, HAVING e Subconsulta",
        "problem": (
            "Dado o esquema `departamento(id_depto, nome, orcamento)` e `projeto(id_proj, titulo, custo, status, id_depto)`, "
            "liste todos os departamentos com a quantidade de projetos `'ATIVO'` e o custo total desses projetos ativos "
            "(exibindo `0` caso não haja projetos ativos), filtrando apenas os departamentos cujo custo total ativo seja "
            "estritamente menor que `50%` do orçamento do departamento OU igual a `0`, ordenados do maior custo total para o menor."
        ),
        "idea": (
            "Use `LEFT JOIN` com a condição `p.status = 'ATIVO'` **dentro do `ON`** (para nunca perder departamentos sem projetos ativos!). "
            "Use `COUNT(p.id_proj)` (nunca `COUNT(*)`) e `COALESCE(SUM(p.custo), 0)` no `SELECT` e no `HAVING` para tratar departamentos vazios com precisão."
        ),
        "code": """SELECT
    d.id_depto,
    d.nome AS departamento,
    d.orcamento,
    COUNT(p.id_proj) AS qtd_projetos_ativos,
    COALESCE(SUM(p.custo), 0.00) AS custo_ativo_total
FROM departamento d
LEFT JOIN projeto p
    ON p.id_depto = d.id_depto
   AND p.status = 'ATIVO'
GROUP BY d.id_depto, d.nome, d.orcamento
HAVING COALESCE(SUM(p.custo), 0.00) = 0.00
    OR COALESCE(SUM(p.custo), 0.00) < (d.orcamento * 0.50)
ORDER BY custo_ativo_total DESC, d.nome ASC;""",
        "trace": (
            "1) FROM/LEFT JOIN combina cada departamento com seus projetos ATIVO; departamentos sem projetos ativos ficam com p.* = NULL.\n"
            "2) GROUP BY agrupa por (id_depto, nome, orcamento).\n"
            "3) COUNT(p.id_proj) retorna 0 quando p.id_proj é NULL, e COALESCE(SUM(p.custo), 0) evita NULL no HAVING.\n"
            "4) HAVING mantém grupos com custo=0 ou custo < 50% do orçamento.\n"
            "5) ORDER BY ordena de forma determinística."
        ),
    },
    {
        "id": "bd-sql-cl2",
        "module": "bd-sql",
        "source": "Problema Clássico da Álgebra Relacional para SQL (Elmasri Cap. 5 & Cap. 8 — Divisão Relacional)",
        "title": "Divisão Relacional em SQL: Alunos que Cursaram Todas as Disciplinas Obrigatórias",
        "problem": (
            "Considere `aluno(matricula, nome)`, `disciplina(cod_disc, nome, obrigatoria)` e "
            "`historico(matricula, cod_disc, situacao)` (onde `situacao = 'APROVADO'` indica conclusão válida). "
            "Escreva duas consultas SQL equivalentes para encontrar os alunos aprovados em **todas** as disciplinas obrigatórias "
            "(`obrigatoria = TRUE`): (1) usando duplo `NOT EXISTS` e (2) usando `GROUP BY` + `HAVING COUNT(DISTINCT ...)`."
        ),
        "idea": (
            "Na abordagem lógica (duplo `NOT EXISTS`), um aluno satisfaz 'para toda obrigatória d, existe aprovação' se e somente se "
            "'não existe obrigatória d para a qual não exista aprovação do aluno'. Na abordagem por cardinalidade (`GROUP BY`), "
            "contamos quantas obrigatórias distintas o aluno concluiu e comparamos com o total de obrigatórias da tabela `disciplina`."
        ),
        "code": """-- Solução 1: Duplo NOT EXISTS (fiel à Divisão Relacional ∀x P(x) ≡ ¬∃x ¬P(x))
SELECT a.matricula, a.nome
FROM aluno a
WHERE EXISTS (SELECT 1 FROM disciplina d WHERE d.obrigatoria = TRUE)
  AND NOT EXISTS (
      SELECT 1
      FROM disciplina d
      WHERE d.obrigatoria = TRUE
        AND NOT EXISTS (
            SELECT 1
            FROM historico h
            WHERE h.matricula = a.matricula
              AND h.cod_disc = d.cod_disc
              AND h.situacao = 'APROVADO'
        )
  )
ORDER BY a.nome;

-- Solução 2: Agregação com COUNT(DISTINCT ...) + Subconsulta escalar
SELECT a.matricula, a.nome
FROM aluno a
JOIN historico h ON h.matricula = a.matricula
JOIN disciplina d ON d.cod_disc = h.cod_disc
WHERE d.obrigatoria = TRUE
  AND h.situacao = 'APROVADO'
GROUP BY a.matricula, a.nome
HAVING COUNT(DISTINCT d.cod_disc) = (
    SELECT COUNT(*) FROM disciplina WHERE obrigatoria = TRUE
)
ORDER BY a.nome;""",
        "trace": (
            "Suponha Obrigatórias = {BD, ED} (total = 2).\n"
            "- Aluno Ana aprovada em {BD, ED, POO}: Solução 1 não acha nenhuma obrigatória faltante -> ENTRA. Solução 2 conta 2 obrigatórias distintas = 2 -> ENTRA.\n"
            "- Aluno Beto aprovado em {BD, POO}: Solução 1 acha ED sem aprovação em historico -> SAI. Solução 2 conta 1 != 2 -> SAI.\n"
            "Vantagem do COUNT(DISTINCT): evita contar duas vezes caso o aluno tenha cursado a mesma disciplina duas vezes; "
            "Vantagem do NOT EXISTS: para imediatamente na primeira disciplina faltante (short-circuit)."
        ),
    },
]


SIMULADO = {
    "id": "bd-sim-6",
    "title": "Simulado Oficial MPIBD 06 — Linguagem SQL Completa",
    "subtitle": (
        "Avaliação estilo IFAM TADS (Frente BD II): DDL/DML, lógica trivalente com NULL, JOINs, "
        "GROUP BY/HAVING, subconsultas, conjuntos, Views/DCL, índices B+ e transações ACID."
    ),
    "durationSec": 7200,
    "questions": [
        {
            "id": "bd-s6-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "DDL: Constraints e integridade referencial",
            "prompt": (
                "<p>Ao criar a tabela <code>item_pedido(id_pedido, id_prod, qtd)</code> com "
                "<code>FOREIGN KEY (id_pedido) REFERENCES pedido(id_pedido) ON DELETE CASCADE</code>, o que ocorre quando o comando "
                "<code>DELETE FROM pedido WHERE id_pedido = 10;</code> é executado?</p>"
            ),
            "code": "",
            "options": [
                "O DELETE falha se houver itens vinculados ao pedido 10.",
                "Os itens em item_pedido com id_pedido = 10 são excluídos automaticamente junto com o pedido 10.",
                "A coluna id_pedido em item_pedido recebe NULL.",
                "A tabela pedido inteira é removida do catálogo.",
                "Apenas o pedido 10 é apagado e os itens ficam órfãos.",
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: impedir a exclusão corresponde a ON DELETE RESTRICT / NO ACTION.",
                "Correta! ON DELETE CASCADE propaga a exclusão do pai (pedido) para os filhos dependentes (item_pedido).",
                "Incorreta: preencher com NULL exige ON DELETE SET NULL.",
                "Incorreta: quem remove a definição da tabela é DROP TABLE.",
                "Incorreta: chaves estrangeiras garantem justamente que não existam filhos órfãos.",
            ],
        },
        {
            "id": "bd-s6-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "DML e alteração de esquema (ALTER TABLE)",
            "prompt": (
                "<p>Uma tabela <code>cliente</code> já contém 200 linhas. Qual afirmação sobre <code>ALTER TABLE</code> e <code>DML</code> é verdadeira?</p>"
            ),
            "code": "",
            "options": [
                "Adicionar uma coluna NOT NULL sem DEFAULT funciona normalmente preenchendo com string vazia.",
                "UPDATE sem cláusula WHERE modifica apenas a última linha inserida.",
                "INSERT INTO cliente (nome) VALUES ('Ana') falha sempre se houver outras colunas na tabela.",
                "Adicionar coluna NOT NULL exige cláusula DEFAULT quando a tabela já possui linhas, e INSERT com lista explícita de colunas aciona os valores DEFAULT das omitidas.",
                "DELETE FROM cliente apaga a definição das colunas do catálogo.",
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: sem DEFAULT, o SGBD tentaria atribuir NULL e violaria o NOT NULL.",
                "Incorreta: UPDATE sem WHERE altera todas as linhas da tabela.",
                "Incorreta: funciona perfeitamente se as colunas omitidas tiverem DEFAULT ou aceitarem NULL (ou forem autoincremento).",
                "Correta! DEFAULT supre o valor das 200 linhas existentes no ALTER TABLE e das colunas omitidas no INSERT explícito.",
                "Incorreta: DELETE remove apenas tuplas (DML); a definição continua no catálogo.",
            ],
        },
        {
            "id": "bd-s6-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Predicados LIKE, BETWEEN e precedência",
            "prompt": (
                "<p>Qual predicado seleciona corretamente produtos cujo preço esteja entre <code>50</code> e <code>100</code> (inclusive) "
                "<strong>e</strong> cujo código comece com <code>'ELE'</code> seguido de exatamente 2 caracteres?</p>"
            ),
            "code": "",
            "options": [
                "preco BETWEEN 50 AND 100 AND codigo LIKE 'ELE__'",
                "preco BETWEEN 50 AND 100 AND codigo LIKE 'ELE%'",
                "preco IN (50, 100) AND codigo LIKE '_ELE_'",
                "preco > 50 AND preco < 100 AND codigo = 'ELE??'",
                "preco BETWEEN 50 AND 100 OR codigo LIKE 'ELE__'",
            ],
            "correct": 0,
            "explanations": [
                "Correta! BETWEEN 50 AND 100 é inclusivo [50, 100] e 'ELE__' exige prefixo 'ELE' + exatamente 2 caracteres.",
                "Incorreta: 'ELE%' aceita qualquer comprimento >= 3 (ex.: 'ELE', 'ELE1234').",
                "Incorreta: IN (50, 100) testa apenas os dois valores extremos exatos.",
                "Incorreta: exclui 50 e 100 e usa '?' (que não é curinga LIKE).",
                "Incorreta: OR retorna produtos fora da faixa ou fora do padrão de código.",
            ],
        },
        {
            "id": "bd-s6-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Lógica trivalente (3VL) e tratamento de NULL",
            "prompt": (
                "<p>Considere a tabela <code>nota_fiscal(id, desconto)</code> com 3 linhas: <code>(1, 10)</code>, <code>(2, NULL)</code>, <code>(3, 0)</code>. "
                "Quantas linhas são retornadas por <code>SELECT id FROM nota_fiscal WHERE desconto &lt;&gt; 10;</code>?</p>"
            ),
            "code": "",
            "options": [
                "2 linhas: id 2 e id 3.",
                "0 linhas.",
                "3 linhas: id 1, id 2 e id 3.",
                "1 linha: apenas id 2.",
                "1 linha: apenas id 3.",
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: para id=2, NULL <> 10 avalia para UNKNOWN, sendo descartado pelo WHERE.",
                "Incorreta: para id=3, 0 <> 10 é TRUE.",
                "Incorreta: id=1 dá FALSE e id=2 dá UNKNOWN.",
                "Incorreta: id=2 é UNKNOWN e fica de fora; quem passa é id=3.",
                "Correta! Apenas id=3 (0 <> 10 -> TRUE) é aprovado; para incluir NULL seria necessário OR desconto IS NULL.",
            ],
        },
        {
            "id": "bd-s6-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "LEFT JOIN e contagem correta com COUNT",
            "prompt": (
                "<p>Queremos listar todos os cursos (<code>curso c</code>) com a quantidade de alunos matriculados (<code>aluno a</code>), "
                "exibindo <code>0</code> para cursos sem alunos. Qual consulta está correta?</p>"
            ),
            "code": "",
            "options": [
                "SELECT c.nome, COUNT(*) FROM curso c INNER JOIN aluno a ON c.id = a.id_curso GROUP BY c.id, c.nome;",
                "SELECT c.nome, COUNT(*) FROM curso c LEFT JOIN aluno a ON c.id = a.id_curso GROUP BY c.id, c.nome;",
                "SELECT c.nome, COUNT(a.matricula) FROM curso c LEFT JOIN aluno a ON c.id = a.id_curso GROUP BY c.id, c.nome;",
                "SELECT c.nome, COUNT(c.id) FROM curso c LEFT JOIN aluno a ON c.id = a.id_curso GROUP BY c.id, c.nome;",
                "SELECT c.nome, SUM(a.matricula) FROM curso c RIGHT JOIN aluno a ON c.id = a.id_curso GROUP BY c.id, c.nome;",
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: INNER JOIN elimina os cursos sem alunos.",
                "Incorreta: COUNT(*) conta a linha com NULL do LEFT JOIN e retorna 1 em vez de 0 para cursos vazios.",
                "Correta! LEFT JOIN preserva cursos vazios e COUNT(a.matricula) ignora o NULL à direita, devolvendo 0.",
                "Incorreta: c.id nunca é NULL, então COUNT(c.id) também retornaria 1 para cursos sem alunos.",
                "Incorreta: RIGHT JOIN não garante preservação de cursos vazios e SUM(matricula) soma identificadores.",
            ],
        },
        {
            "id": "bd-s6-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Subconsultas NOT IN vs NOT EXISTS",
            "prompt": (
                "<p>Por que <code>NOT EXISTS (SELECT 1 FROM pedido p WHERE p.id_cli = c.id_cli)</code> é geralmente preferido "
                "a <code>c.id_cli NOT IN (SELECT p.id_cli FROM pedido p)</code>?</p>"
            ),
            "code": "",
            "options": [
                "Porque NOT EXISTS é imune à presença de valores NULL na tabela interna e permite parada antecipada (short-circuit).",
                "Porque NOT IN não existe no padrão ANSI SQL.",
                "Porque NOT EXISTS não precisa de condição de correlação.",
                "Porque NOT IN só funciona com números inteiros.",
                "Porque NOT EXISTS sempre dispensa índices.",
            ],
            "correct": 0,
            "explanations": [
                "Correta! Se p.id_cli contiver qualquer NULL, NOT IN colapsa para 0 linhas (UNKNOWN), enquanto NOT EXISTS retorna TRUE/FALSE estrito.",
                "Incorreta: NOT IN faz parte do padrão ANSI SQL.",
                "Incorreta: NOT EXISTS normalmente requer a condição de correlação ligando tabela externa e interna.",
                "Incorreta: NOT IN funciona com textos, datas e inteiros.",
                "Incorreta: índices em p.id_cli aceleram muito o NOT EXISTS.",
            ],
        },
        {
            "id": "bd-s6-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Operações de Conjunto: compatibilidade e ordenação",
            "prompt": (
                "<p>Sobre o uso de <code>UNION</code>, <code>INTERSECT</code> e <code>EXCEPT</code> em SQL, qual regra é obrigatória?</p>"
            ),
            "code": "",
            "options": [
                "Cada SELECT pode ter quantidade diferente de colunas desde que o primeiro tenha mais.",
                "Os dois SELECTs devem retornar exatamente o mesmo número de colunas com tipos compatíveis, e um eventual ORDER BY final ordena o conjunto combinado usando os nomes do primeiro SELECT.",
                "INTERSECT mantém duplicatas por padrão, ao contrário de UNION.",
                "É obrigatório colocar ORDER BY dentro do primeiro SELECT antes do UNION.",
                "EXCEPT é comutativo: A EXCEPT B equivale sempre a B EXCEPT A.",
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: números diferentes de colunas geram erro imediato de sintaxe/esquema.",
                "Correta! Regra de compatibilidade de união e escopo único de ORDER BY ao final.",
                "Incorreta: UNION, INTERSECT e EXCEPT eliminam duplicatas por padrão.",
                "Incorreta: ORDER BY intermediário é inválido em SQL padrão (sem subconsulta).",
                "Incorreta: diferença de conjuntos não é comutativa (A - B != B - A).",
            ],
        },
        {
            "id": "bd-s6-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Visões (Views) e DCL (GRANT/REVOKE)",
            "prompt": (
                "<p>Qual alternativa descreve corretamente o papel de <code>CREATE VIEW</code> e dos comandos <code>GRANT</code> / <code>REVOKE</code>?</p>"
            ),
            "code": "",
            "options": [
                "CREATE VIEW cria uma cópia desconectada dos dados e GRANT cria índices primários.",
                "Views com GROUP BY são sempre atualizáveis via INSERT direto.",
                "GRANT e REVOKE fazem parte da DML e exigem cláusula WHERE.",
                "Views são tabelas virtuais que oferecem independência lógica e segurança por projeção/seleção, enquanto GRANT e REVOKE (DCL) controlam privilégios de usuários sobre tabelas e Views.",
                "REVOKE apaga os dados das linhas cujo acesso foi removido.",
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: View padrão não copia dados e GRANT é controle de acesso (DCL).",
                "Incorreta: Views com GROUP BY/agregações não são diretamente atualizáveis.",
                "Incorreta: GRANT/REVOKE pertencem à DCL (Data Control Language), não DML.",
                "Correta! Sintetiza exatamente Views (nível externo) e DCL (autorização).",
                "Incorreta: REVOKE retira permissões de acesso, sem apagar dados.",
            ],
        },
        {
            "id": "bd-s6-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Índices em Árvore B+ e desempenho",
            "prompt": (
                "<p>Dado o índice composto <code>CREATE INDEX idx_mat_nota ON matricula(id_disc, nota);</code>, "
                "qual consulta aproveita diretamente a estrutura ordenada dessa Árvore B+?</p>"
            ),
            "code": "",
            "options": [
                "SELECT * FROM matricula WHERE nota >= 9.0;",
                "SELECT * FROM matricula WHERE id_disc + 0 = 15;",
                "SELECT * FROM matricula WHERE id_disc = 15 AND nota >= 7.0;",
                "SELECT * FROM matricula WHERE CAST(id_disc AS TEXT) LIKE '%5';",
                "SELECT * FROM matricula ORDER BY nota DESC;",
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: ignora a primeira coluna (id_disc) do índice composto (quebra o prefixo à esquerda).",
                "Incorreta: aplicar operação aritmética em id_disc torna o predicado não SARGable.",
                "Correta! Usa o prefixo esquerdo id_disc = 15 seguido de busca por faixa em nota na Árvore B+.",
                "Incorreta: CAST + LIKE com '%' inicial impede busca na B+-tree.",
                "Incorreta: as chaves na B+-tree estão ordenadas primeiro por id_disc, não globalmente por nota.",
            ],
        },
        {
            "id": "bd-s6-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Transações ACID, Triggers e JDBC",
            "prompt": (
                "<p>Em uma aplicação Java/JDBC que executa dois <code>PreparedStatement</code>s dependentes dentro de uma transação "
                "disparando um <code>Trigger AFTER UPDATE</code> no SGBD, o que ocorre se a aplicação chamar <code>conn.rollback()</code> no bloco <code>catch</code>?</p>"
            ),
            "code": "",
            "options": [
                "Apenas o segundo comando Java é desfeito; o Trigger permanece gravado.",
                "A tabela auditada pelo Trigger sofre DROP automático.",
                "O rollback falha porque Triggers sempre executam em uma transação separada irreversível.",
                "O JDBC ignora rollback() quando autoCommit está false.",
                "Estando autoCommit = false, tanto as alterações dos dois PreparedStatements quanto as inserções geradas pelo Trigger na mesma transação são integralmente desfeitas (Atomicidade).",
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: o Trigger participa da mesma transação do comando DML que o disparou.",
                "Incorreta: ROLLBACK desfaz alterações DML da transação, nunca apaga tabelas.",
                "Incorreta: Triggers em SQL padrão rodam dentro da transação chamadora, garantindo atomicidade.",
                "Incorreta: autoCommit = false é justamente o requisito para rollback() funcionar.",
                "Correta! A transação engloba DMLs e efeitos dos Triggers associados, garantindo tudo-ou-nada (ACID).",
            ],
        },
        {
            "id": "bd-s6-q11",
            "part": 2,
            "type": "trace",
            "points": 1.0,
            "title": "Teste de mesa: Ordem lógica de execução (WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY)",
            "prompt": (
                "<p>Execute mentalmente a consulta SQL abaixo sobre as 5 tuplas da tabela <code>lancamento(id, cat, tipo, valor)</code>: "
                "<code>(1,'Cloud','D',200)</code>, <code>(2,'Cloud','D',350)</code>, <code>(3,'Cloud','C',900)</code>, "
                "<code>(4,'Redes','D',150)</code>, <code>(5,'IA','D',600)</code>. Determine exatamente as linhas retornadas e explique a ordem de execução.</p>"
            ),
            "code": (
                "SELECT cat, SUM(valor) AS total_despesa\n"
                "FROM lancamento\n"
                "WHERE tipo = 'D'\n"
                "GROUP BY cat\n"
                "HAVING SUM(valor) >= 500\n"
                "ORDER BY total_despesa DESC;"
            ),
            "partAPrompt": "Parte A (0,6 pt): Informe as tuplas exatas retornadas na ordem final (formato: (cat, total_despesa) separadas por vírgula).",
            "partAPoints": 0.6,
            "expectedOutput": "(IA, 600), (Cloud, 550)",
            "partBPrompt": "Parte B (0,4 pt): Explique o papel de cada cláusula (WHERE, GROUP BY, HAVING, SELECT, ORDER BY) sobre os 5 registros.",
            "partBPoints": 0.4,
            "partBKeywords": ["WHERE", "GROUP BY", "HAVING", "ORDER BY", "Redes", "900"],
            "partBModel": (
                "1) FROM carrega 5 linhas. 2) WHERE tipo = 'D' elimina a linha 3 ('Cloud','C',900), restando 4 despesas. "
                "3) GROUP BY cat forma 3 grupos: Cloud=[200,350]->550, Redes=[150]->150, IA=[600]->600. "
                "4) HAVING SUM(valor) >= 500 elimina Redes (150 < 500). 5) SELECT projeta (cat, total_despesa). "
                "6) ORDER BY total_despesa DESC ordena: (IA, 600) antes de (Cloud, 550)."
            ),
            "traceSteps": [
                {"line": 2, "vars": {"linhas": "5", "filtro": "tipo='D'"}, "note": "FROM traz 5 linhas; linha 3 ('C', 900) entra na fila do WHERE."},
                {"line": 3, "vars": {"aprovadas": "4 (id 1,2,4,5)", "removida": "id 3"}, "note": "WHERE elimina id=3 antes do agrupamento."},
                {"line": 4, "vars": {"grupos": "Cloud(550), Redes(150), IA(600)"}, "note": "GROUP BY agrupa por categoria e soma valores."},
                {"line": 5, "vars": {"having": "SUM >= 500", "eliminado": "Redes(150)"}, "note": "HAVING descarta o grupo Redes (150 < 500)."},
                {"line": 6, "vars": {"saida": "(IA, 600), (Cloud, 550)"}, "note": "SELECT cria total_despesa e ORDER BY ordena decrescente."},
            ],
        },
        {
            "id": "bd-s6-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: Consulta com LEFT JOIN, NULL, GROUP BY e HAVING",
            "prompt": (
                "<p>A consulta SQL abaixo deveria listar <strong>todos</strong> os departamentos (mesmo os sem funcionários sem bônus), "
                "exibir a quantidade de funcionários e a média salarial, apenas para grupos com média salarial &ge; 3000 (ou incluir a regra corretamente) "
                "onde o bônus do funcionário não seja nulo — porém possui <strong>4 bugs clássicos</strong> de SQL. "
                "Indique o número de cada linha com erro e explique a correção.</p>"
            ),
            "numberedCode": [
                "SELECT d.id_depto, d.nome, f.cargo,",
                "       COUNT(*) AS qtd_func,",
                "       AVG(f.salario) AS media_sal",
                "FROM departamento d",
                "LEFT JOIN funcionario f ON d.id_depto = f.id_depto",
                "WHERE f.bonus != NULL",
                "  AND AVG(f.salario) >= 3000",
                "GROUP BY d.id_depto, d.nome",
                "ORDER BY media_sal DESC;",
            ],
            "bugs": [
                {
                    "line": 1,
                    "desc": "Coluna f.cargo está no SELECT sem constar no GROUP BY nem estar agregada.",
                    "fix": "Remover f.cargo do SELECT (ou adicioná-la ao GROUP BY se o agrupamento for por cargo também).",
                    "keywords": ["cargo", "GROUP BY", "agregad"],
                    "explanation": "Toda coluna não agregada no SELECT deve pertencer ao GROUP BY; f.cargo viola essa regra.",
                },
                {
                    "line": 2,
                    "desc": "COUNT(*) em LEFT JOIN conta 1 para departamentos sem funcionários (pois a linha preservada traz NULL à direita).",
                    "fix": "Substituir por COUNT(f.id_func) para contar apenas funcionários existentes.",
                    "keywords": ["COUNT(*)", "COUNT(f", "NULL", "LEFT JOIN"],
                    "explanation": "COUNT(*) conta a tupla com NULLs gerada pelo LEFT JOIN; COUNT(f.id_func) devolve 0 corretamente.",
                },
                {
                    "line": 6,
                    "desc": "Usa comparação inválida '!= NULL' (avalia UNKNOWN e retorna 0 linhas) e coloca filtro da tabela direita no WHERE, anulando o LEFT JOIN.",
                    "fix": "Mover a condição para dentro do ON com IS NOT NULL: AND f.bonus IS NOT NULL.",
                    "keywords": ["IS NOT NULL", "!= NULL", "UNKNOWN", "ON"],
                    "explanation": "f.bonus != NULL sempre resulta em UNKNOWN; além disso, filtrar tabela direita no WHERE destrói o LEFT JOIN.",
                },
                {
                    "line": 7,
                    "desc": "Usa função agregada AVG(f.salario) dentro da cláusula WHERE.",
                    "fix": "Mover AVG(f.salario) >= 3000 para a cláusula HAVING após o GROUP BY.",
                    "keywords": ["HAVING", "AVG", "WHERE"],
                    "explanation": "WHERE filtra tuplas individuais antes do GROUP BY e não aceita funções de agregação; filtros sobre grupos pertencem ao HAVING.",
                },
            ],
        },
        {
            "id": "bd-s6-q13",
            "part": 2,
            "type": "sql",
            "points": 1.0,
            "title": "Consulta SQL em SQLite: INNER JOIN + WHERE + ORDER BY",
            "prompt": (
                "<p>Considere o esquema SQLite abaixo com as tabelas <code>curso</code> e <code>disciplina</code>. "
                "Escreva uma consulta <code>SELECT</code> que retorne as colunas <code>sigla</code>, <code>codigo</code> e <code>titulo</code> "
                "de todas as disciplinas pertencentes ao curso de sigla <code>'TADS'</code> cuja carga horária (<code>carga_h</code>) "
                "esteja entre <code>70</code> e <code>90</code> horas (inclusive), ordenadas alfabeticamente por <code>titulo</code> (ASC).</p>"
            ),
            "schemaSql": (
                "CREATE TABLE curso (\n"
                "    id_curso INTEGER PRIMARY KEY,\n"
                "    sigla TEXT NOT NULL UNIQUE,\n"
                "    nome TEXT NOT NULL\n"
                ");\n"
                "CREATE TABLE disciplina (\n"
                "    id_disc INTEGER PRIMARY KEY,\n"
                "    codigo TEXT NOT NULL UNIQUE,\n"
                "    titulo TEXT NOT NULL,\n"
                "    carga_h INTEGER NOT NULL,\n"
                "    id_curso INTEGER NOT NULL REFERENCES curso(id_curso)\n"
                ");"
            ),
            "seedSql": (
                "INSERT INTO curso (id_curso, sigla, nome) VALUES\n"
                "    (1, 'TADS', 'Tecnologia em Análise e Desenv. de Sistemas'),\n"
                "    (2, 'BCC',  'Bacharelado em Ciência da Computação');\n"
                "INSERT INTO disciplina (id_disc, codigo, titulo, carga_h, id_curso) VALUES\n"
                "    (10, 'MPIBD', 'Banco de Dados', 80, 1),\n"
                "    (11, 'ED2',   'Estruturas de Dados II', 80, 1),\n"
                "    (12, 'ATP1',  'Algoritmos I', 60, 1),\n"
                "    (13, 'POO',   'Programação OO', 80, 1),\n"
                "    (14, 'IA1',   'Inteligência Artificial', 80, 2),\n"
                "    (15, 'COMP',  'Compiladores', 60, 2);"
            ),
            "expectedRows": [
                {"sigla": "TADS", "codigo": "MPIBD", "titulo": "Banco de Dados"},
                {"sigla": "TADS", "codigo": "ED2", "titulo": "Estruturas de Dados II"},
                {"sigla": "TADS", "codigo": "POO", "titulo": "Programação OO"},
            ],
            "ioExample": (
                "sigla | codigo | titulo\n"
                "------+--------+-----------------------\n"
                "TADS  | MPIBD  | Banco de Dados\n"
                "TADS  | ED2    | Estruturas de Dados II\n"
                "TADS  | POO    | Programação OO"
            ),
            "starter": (
                "-- Retorne: sigla, codigo, titulo\n"
                "SELECT c.sigla, d.codigo, d.titulo\n"
                "FROM disciplina d\n"
                "-- Complete com INNER JOIN, WHERE e ORDER BY\n"
            ),
            "modelCode": (
                "SELECT c.sigla, d.codigo, d.titulo\n"
                "FROM disciplina d\n"
                "INNER JOIN curso c ON d.id_curso = c.id_curso\n"
                "WHERE c.sigla = 'TADS'\n"
                "  AND d.carga_h BETWEEN 70 AND 90\n"
                "ORDER BY d.titulo ASC;"
            ),
            "solutionNote": (
                "INNER JOIN liga disciplina.id_curso à PK curso.id_curso; WHERE filtra c.sigla = 'TADS' e o intervalo inclusivo "
                "BETWEEN 70 AND 90 (excluindo ATP1 com 60h e disciplinas de BCC); ORDER BY d.titulo ASC ordena o resultado final."
            ),
        },
        {
            "id": "bd-s6-q14",
            "part": 2,
            "type": "sql",
            "points": 2.0,
            "title": "Consulta Analítica em SQLite: GROUP BY + HAVING + Subconsulta",
            "prompt": (
                "<p>Considere as tabelas <code>vendedor</code> e <code>venda</code> no esquema SQLite abaixo. "
                "Escreva uma consulta <code>SELECT</code> que retorne <code>nome</code> (do vendedor), <code>qtd_pagas</code> "
                "(quantidade de vendas com <code>status = 'PAGA'</code>) e <code>total_pago</code> (soma dos valores das vendas pagas) "
                "apenas para os vendedores que atendam <strong>simultaneamente</strong> a dois critérios:</p>"
                "<ul>"
                "<li>Possuam pelo menos <strong>2 vendas</strong> com <code>status = 'PAGA'</code>;</li>"
                "<li>Sua média de valor nas vendas pagas (<code>AVG(vd.valor)</code>) seja <strong>estritamente maior</strong> "
                "que a média global do valor de todas as vendas com <code>status = 'PAGA'</code> (calculada via subconsulta).</li>"
                "</ul>"
                "<p>Ordene por <code>total_pago DESC, v.nome ASC</code>.</p>"
            ),
            "schemaSql": (
                "CREATE TABLE vendedor (\n"
                "    id_vend INTEGER PRIMARY KEY,\n"
                "    nome TEXT NOT NULL,\n"
                "    regiao TEXT NOT NULL\n"
                ");\n"
                "CREATE TABLE venda (\n"
                "    id_venda INTEGER PRIMARY KEY,\n"
                "    id_vend INTEGER NOT NULL REFERENCES vendedor(id_vend),\n"
                "    valor REAL NOT NULL,\n"
                "    status TEXT NOT NULL\n"
                ");"
            ),
            "seedSql": (
                "INSERT INTO vendedor (id_vend, nome, regiao) VALUES\n"
                "    (1, 'Alice', 'Norte'),\n"
                "    (2, 'Bruno', 'Norte'),\n"
                "    (3, 'Carla', 'Sul'),\n"
                "    (4, 'Diego', 'Sul'),\n"
                "    (5, 'Eva',   'Leste');\n"
                "INSERT INTO venda (id_venda, id_vend, valor, status) VALUES\n"
                "    (101, 1, 700.0, 'PAGA'),\n"
                "    (102, 1, 800.0, 'PAGA'),\n"
                "    (103, 1, 500.0, 'CANCELADA'),\n"
                "    (104, 2, 100.0, 'PAGA'),\n"
                "    (105, 2, 200.0, 'PAGA'),\n"
                "    (106, 3, 700.0, 'PAGA'),\n"
                "    (107, 3, 600.0, 'PAGA'),\n"
                "    (108, 4, 900.0, 'CANCELADA'),\n"
                "    (109, 5, 1100.0, 'PAGA');"
            ),
            "expectedRows": [
                {"nome": "Alice", "qtd_pagas": 2, "total_pago": 1500.0},
                {"nome": "Carla", "qtd_pagas": 2, "total_pago": 1300.0},
            ],
            "ioExample": (
                "nome  | qtd_pagas | total_pago\n"
                "------+-----------+-----------\n"
                "Alice | 2         | 1500.0\n"
                "Carla | 2         | 1300.0"
            ),
            "starter": (
                "-- Retorne: nome, qtd_pagas, total_pago\n"
                "SELECT v.nome, COUNT(vd.id_venda) AS qtd_pagas, SUM(vd.valor) AS total_pago\n"
                "FROM vendedor v\n"
                "-- Complete com JOIN, WHERE, GROUP BY, HAVING (com subconsulta) e ORDER BY\n"
            ),
            "modelCode": (
                "SELECT\n"
                "    v.nome,\n"
                "    COUNT(vd.id_venda) AS qtd_pagas,\n"
                "    SUM(vd.valor) AS total_pago\n"
                "FROM vendedor v\n"
                "INNER JOIN venda vd ON vd.id_vend = v.id_vend\n"
                "WHERE vd.status = 'PAGA'\n"
                "GROUP BY v.id_vend, v.nome\n"
                "HAVING COUNT(vd.id_venda) >= 2\n"
                "   AND AVG(vd.valor) > (\n"
                "       SELECT AVG(valor) FROM venda WHERE status = 'PAGA'\n"
                "   )\n"
                "ORDER BY total_pago DESC, v.nome ASC;"
            ),
            "solutionNote": (
                "WHERE vd.status = 'PAGA' filtra as 7 vendas pagas (excluindo Diego e a venda cancelada de Alice). "
                "A média global das 7 vendas pagas é 4200 / 7 = 600.0. "
                "GROUP BY agrupa por vendedor: Alice (2 pagas, média 750 > 600) e Carla (2 pagas, média 650 > 600) passam; "
                "Bruno (média 150) falha na comparação com a média global e Eva (1 venda) falha em COUNT >= 2."
            ),
        },
    ],
}


def build_module() -> dict:
    """Retorna o dicionário completo do módulo BD 06 (bd-sql)."""
    return {
        "topics": TOPICS,
        "mcqs": MCQS,
        "certo_errado": CERTO_ERRADO,
        "classical": CLASSICAL,
        "simulado": SIMULADO,
    }
