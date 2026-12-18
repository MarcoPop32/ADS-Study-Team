"""Módulo 2 de Banco de Dados I — Modelo Entidade-Relacionamento (MER)."""
from __future__ import annotations

TOPICS_BD2 = [
    {
        "id": "bd-2-1",
        "num": "2.1",
        "title": "Introdução à Modelagem Conceitual de Alto Nível",
        "pdfRef": "Elmasri Cap. 7 (7.1-7.2, pp. 151-153); Machado Cap. 1 (p. 24) & Cap. 4 (pp. 66-68)",
        "summary": "Compreenda o papel do Modelo Entidade-Relacionamento (MER) como linguagem de projeto conceitual de alto nível, independente de SGBD, que traduz os requisitos do minimundo para estruturas compreensíveis por analistas e usuários.",
        "conceptHtml": (
            "<p>A <strong>modelagem conceitual</strong> é a etapa do projeto de banco de dados imediatamente posterior à coleta e análise de requisitos. "
            "Seu objetivo é produzir um <strong>esquema conceitual de alto nível</strong> que descreva quais informações serão armazenadas e como elas se conectam, "
            "<em>sem</em> ainda se preocupar com detalhes físicos de disco ou sintaxe específica de um SGBD relacional.</p>"
            "<p><strong>Analogia:</strong> Antes de construir um prédio, o arquiteto desenha a planta baixa (projeto conceitual) para validar os cômodos e fluxos com o cliente; "
            "somente depois o engenheiro calcula vigas, ferragens e tubulações (projeto lógico e físico). Alterar uma porta na planta custa segundos; quebrar uma parede pronta custa caro.</p>"
            "<p><strong>Por que o MER (Chen, 1976) domina essa fase?</strong> Porque utiliza poucos conceitos intuitivos — <strong>entidades</strong>, <strong>atributos</strong> e <strong>relacionamentos</strong> — "
            "em notação gráfica (Diagrama Entidade-Relacionamento — DER), servindo tanto como ponte de comunicação com usuários não técnicos quanto como especificação formal para o <strong>mapeamento lógico</strong> (tabelas, PKs e FKs).</p>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.1 TRANSICAO DO MINIMUNDO PARA O PROJETO CONCEITUAL E LOGICO
-- =====================================================================
-- Fase 1 (Requisitos / Minimundo):
--   "Uma empresa possui departamentos com nome unico e numero; cada
--    departamento controla varios projetos e emprega funcionarios."
--
-- Fase 2 (Projeto Conceitual - MER):
--   Entidades: DEPARTAMENTO, PROJETO, EMPREGADO
--   Relacionamentos: TRABALHA_PARA (N:1), CONTROLA (1:N)
--   * Independente de SGBD (PostgreSQL, MySQL, Oracle, SQLite)
--
-- Fase 3 (Traducao Logica / DDL SQL - esboco inicial):
CREATE TABLE departamento (
    numero_depto INTEGER PRIMARY KEY,
    nome_depto   TEXT NOT NULL UNIQUE
);

CREATE TABLE empregado (
    cpf          TEXT PRIMARY KEY,
    nome         TEXT NOT NULL,
    numero_depto INTEGER NOT NULL,
    FOREIGN KEY (numero_depto) REFERENCES departamento(numero_depto)
);""",
        "logicSteps": [
            "Levantar os requisitos funcionais e de dados do minimundo junto aos especialistas do domínio.",
            "Construir o esquema conceitual (MER/DER) descrevendo entidades, atributos, identificadores e restrições sem compromisso com tabelas ou índices.",
            "Validar o DER com o cliente e só então mapear o esquema conceitual para o modelo lógico relacional (DDL SQL) e físico."
        ],
        "pitfall": (
            "Começar criando tabelas, colunas <code>id</code> artificiais e chaves estrangeiras diretamente durante a entrevista com o usuário. "
            "Isso mistura decisões de implementação física/relacional com o entendimento conceitual e gera modelos rígidos ou incompletos."
        ),
        "memoryDiagram": {
            "caption": "Fluxo das Fases de Projeto de Banco de Dados (Elmasri Fig. 7.1): independência progressiva até o DDL físico.",
            "cells": [
                {"idx": 0, "addr": "FASE 1", "val": "Minimundo & Requisitos", "tag": "Coleta textual (regras de negócio)"},
                {"idx": 1, "addr": "FASE 2", "val": "Esquema Conceitual (MER)", "tag": "Alto nível · independente de SGBD"},
                {"idx": 2, "addr": "FASE 3", "val": "Esquema Lógico (Relacional)", "tag": "Tabelas, PKs e FKs (mapeamento)"},
                {"idx": 3, "addr": "FASE 4", "val": "Esquema Físico (SQLite/PG)", "tag": "CREATE TABLE, índices e páginas"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-1",
                "tabLabel": "Pipeline de Projeto",
                "badge": "MER · Ciclo de Vida",
                "title": "Do requisito textual ao DDL relacional",
                "desc": "Acompanhe como um enunciado do minimundo atravessa as camadas de abstração até virar tabela SQL.",
                "kind": "1d",
                "codeLines": [
                    "-- Requisito: 'Cada empregado trabalha para um departamento'",
                    "-- Conceitual MER: EMPREGADO (N) -- TRABALHA_PARA -- (1) DEPARTAMENTO",
                    "-- Logico: FK numero_depto migra para o lado N (EMPREGADO)",
                    "CREATE TABLE empregado (cpf TEXT PRIMARY KEY, numero_depto INTEGER NOT NULL);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"fase": "1 - Requisitos", "artefato": "Texto do Minimundo", "sgbd": "Nenhum"},
                        "note": "Capturamos a regra de negócio na linguagem natural do usuário.",
                        "cells": [
                            {"idx": 0, "addr": "F1", "label": "Minimundo", "val": "Regra textual", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "F2", "label": "MER", "val": "Pendente", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "F3", "label": "Lógico", "val": "Pendente", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "F4", "label": "SQL", "val": "Pendente", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"fase": "2 - Conceitual", "artefato": "DER (Chen)", "sgbd": "Independente"},
                        "note": "Identificamos os tipos de entidade EMPREGADO e DEPARTAMENTO e o relacionamento TRABALHA_PARA.",
                        "cells": [
                            {"idx": 0, "addr": "F1", "label": "Minimundo", "val": "Validado", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "F2", "label": "MER", "val": "E1 -[R]- E2", "active": True, "ptrs": ["DER"]},
                            {"idx": 2, "addr": "F3", "label": "Lógico", "val": "Pendente", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "F4", "label": "SQL", "val": "Pendente", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"fase": "3 - Lógico", "artefato": "Esquema Relacional", "sgbd": "Relacional"},
                        "note": "Aplicamos a regra de mapeamento 1:N: a chave do departamento migra como FK para EMPREGADO.",
                        "cells": [
                            {"idx": 0, "addr": "F1", "label": "Minimundo", "val": "Validado", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "F2", "label": "MER", "val": "Aprovado", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "F3", "label": "Lógico", "val": "FK -> EMPREGADO", "active": True, "ptrs": ["Mapeamento"]},
                            {"idx": 3, "addr": "F4", "label": "SQL", "val": "Pendente", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"fase": "4 - Físico", "artefato": "DDL SQL", "sgbd": "SQLite / PostgreSQL"},
                        "note": "Geramos o script DDL executável respeitando PK, NOT NULL e FOREIGN KEY.",
                        "cells": [
                            {"idx": 0, "addr": "F1", "label": "Minimundo", "val": "Validado", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "F2", "label": "MER", "val": "Aprovado", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "F3", "label": "Lógico", "val": "Mapeado", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "F4", "label": "SQL", "val": "CREATE TABLE", "active": True, "ptrs": ["DDL"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-2-2",
        "num": "2.2",
        "title": "Entidades, Tipos de Entidade e Conjuntos de Entidades",
        "pdfRef": "Elmasri Cap. 7 (7.3, pp. 153-159); Machado Cap. 4 (pp. 69-70)",
        "summary": "Diferencie com precisão entidade individual (objeto real ou abstrato), tipo de entidade (molde/intenção no esquema) e conjunto de entidades (extensão das instâncias em um instante).",
        "conceptHtml": (
            "<p>No modelo ER de Elmasri &amp; Navathe, uma <strong>entidade</strong> é uma 'coisa' no mundo real com existência independente — "
            "seja ela <strong>física</strong> (um funcionário específico, um carro, uma peça) ou <strong>conceitual/abstrata</strong> (um projeto, um curso universitário, um cargo).</p>"
            "<p>É fundamental não confundir três conceitos que costumam cair em prova:</p>"
            "<ul>"
            "<li><strong>Tipo de Entidade (Intenção / Esquema):</strong> Define a estrutura comum (nome e conjunto de atributos) compartilhada por entidades semelhantes — por exemplo, o tipo <code>EMPREGADO(CPF, Nome, Salario)</code>, desenhado como um <strong>retângulo</strong> no DER.</li>"
            "<li><strong>Entidade (Instância / Ocorrência):</strong> Um único objeto específico daquele tipo — por exemplo, o funcionário João Silva (<code>e₁</code>).</li>"
            "<li><strong>Conjunto de Entidades (Extensão):</strong> A coleção de todas as entidades de um mesmo tipo armazenadas no banco de dados em um dado instante — por exemplo, <code>{e₁, e₂, ..., eₙ}</code>.</li>"
            "</ul>"
            "<p><strong>Analogia com POO:</strong> O <em>tipo de entidade</em> equivale a uma <code>class</code>, cada <em>entidade</em> equivale a um objeto instanciado, e o <em>conjunto de entidades</em> equivale à coleção de instâncias vivas em memória naquele momento.</p>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.2 TIPO DE ENTIDADE (INTENCAO) vs. CONJUNTO DE ENTIDADES (EXTENSAO)
-- =====================================================================

-- 1) Tipo de Entidade (Esquema / Retangulo no DER):
--    EMPREGADO possui atributos (cpf, nome, salario).
CREATE TABLE empregado (
    cpf     TEXT PRIMARY KEY,
    nome    TEXT NOT NULL,
    salario REAL NOT NULL
);

-- 2) Entidades individuais e Conjunto de Entidades (Extensao no instante t1):
INSERT INTO empregado (cpf, nome, salario) VALUES
    ('111.111.111-11', 'Ana Costa',   6500.00), -- entidade e1
    ('222.222.222-22', 'Bruno Lima',  5200.00), -- entidade e2
    ('333.333.333-33', 'Carla Souza', 7800.00); -- entidade e3

-- O conjunto de entidades EMPREGADO em t1 e {e1, e2, e3}.
-- Ao inserir e4 ou remover e2, a EXTENSAO muda, mas a INTENCAO permanece!""",
        "logicSteps": [
            "Identifique objetos físicos ou conceituais do minimundo que possuem existência própria e relevância para o sistema.",
            "Agrupe objetos que compartilham os mesmos atributos em um único Tipo de Entidade (retângulo no DER).",
            "Lembre-se de que o Conjunto de Entidades varia dinamicamente a cada INSERT/DELETE, enquanto o Tipo de Entidade pertence ao esquema estável."
        ],
        "pitfall": (
            "Modelar uma entidade específica (como <code>Matriz</code> ou <code>Departamento de TI</code>) ou uma única organização isolada (<code>Empresa</code>, quando o sistema só gerencia uma empresa) como um Tipo de Entidade. "
            "Um tipo de entidade só faz sentido se representar uma coleção potencial de ocorrências distinguíveis."
        ),
        "memoryDiagram": {
            "caption": "Separação entre Intenção (Tipo de Entidade no Esquema) e Extensão (Conjunto de Entidades na Instância atual).",
            "cells": [
                {"idx": 0, "addr": "ESQUEMA", "val": "EMPREGADO(cpf, nome, salario)", "tag": "Tipo de Entidade (Intenção)"},
                {"idx": 1, "addr": "INST e1", "val": "('111...', 'Ana', 6500)", "tag": "Entidade 1 ∈ Conjunto"},
                {"idx": 2, "addr": "INST e2", "val": "('222...', 'Bruno', 5200)", "tag": "Entidade 2 ∈ Conjunto"},
                {"idx": 3, "addr": "EXTENSÃO", "val": "{e1, e2} (cardinalidade = 2)", "tag": "Conjunto de Entidades em t"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-2",
                "tabLabel": "Intenção vs Extensão",
                "badge": "MER · Entidades",
                "title": "Evolução do Conjunto de Entidades sem mudar o Tipo",
                "desc": "Observe como operações de inserção alteram a extensão mantendo o tipo de entidade intacto.",
                "kind": "1d",
                "codeLines": [
                    "CREATE TABLE projeto (num INTEGER PRIMARY KEY, nome TEXT);",
                    "INSERT INTO projeto VALUES (10, 'ProdutoX');",
                    "INSERT INTO projeto VALUES (20, 'Automacao');",
                    "DELETE FROM projeto WHERE num = 10;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"tipo_entidade": "PROJETO(num, nome)", "conjunto": "∅", "|conjunto|": "0"},
                        "note": "A definição do tipo de entidade PROJETO cria a intenção no esquema; a extensão começa vazia.",
                        "cells": [
                            {"idx": 0, "addr": "TIPO", "label": "PROJETO", "val": "(num, nome)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "e1", "label": "Slot 1", "val": "VAZIO", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "e2", "label": "Slot 2", "val": "VAZIO", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"tipo_entidade": "PROJETO(num, nome)", "conjunto": "{(10, ProdutoX)}", "|conjunto|": "1"},
                        "note": "A entidade (10, 'ProdutoX') passa a integrar o conjunto de entidades PROJETO.",
                        "cells": [
                            {"idx": 0, "addr": "TIPO", "label": "PROJETO", "val": "(num, nome)", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "e1", "label": "num=10", "val": "ProdutoX", "active": True, "ptrs": ["inserida"]},
                            {"idx": 2, "addr": "e2", "label": "Slot 2", "val": "VAZIO", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"tipo_entidade": "PROJETO(num, nome)", "conjunto": "{e1, e2}", "|conjunto|": "2"},
                        "note": "Uma segunda entidade entra no conjunto; ambas compartilham os atributos do mesmo tipo.",
                        "cells": [
                            {"idx": 0, "addr": "TIPO", "label": "PROJETO", "val": "(num, nome)", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "e1", "label": "num=10", "val": "ProdutoX", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "e2", "label": "num=20", "val": "Automacao", "active": True, "ptrs": ["inserida"]}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"tipo_entidade": "PROJETO(num, nome)", "conjunto": "{(20, Automacao)}", "|conjunto|": "1"},
                        "note": "Remover e1 altera a extensão para {e2}, mas o tipo de entidade PROJETO continua inalterado.",
                        "cells": [
                            {"idx": 0, "addr": "TIPO", "label": "PROJETO", "val": "(num, nome)", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "e1", "label": "num=10", "val": "REMOVIDA", "state": "eof", "ptrs": []},
                            {"idx": 2, "addr": "e2", "label": "num=20", "val": "Automacao", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-2-3",
        "num": "2.3",
        "title": "Atributos Simples, Compostos, Monovalorados, Multivalorados e Derivados",
        "pdfRef": "Elmasri Cap. 7 (7.3, pp. 153-158); Machado Cap. 4 (pp. 73-75)",
        "summary": "Classifique corretamente os atributos no MER (simples vs. composto, monovalorado vs. multivalorado, armazenado vs. derivado, complexo e valor NULL) e entenda sua notação gráfica no DER de Chen.",
        "conceptHtml": (
            "<p><strong>Atributos</strong> são propriedades particulares que descrevem uma entidade ou um relacionamento. Elmasri classifica-os segundo três eixos ortogonais:</p>"
            "<ul>"
            "<li><strong>Simples (Atômico) vs. Composto:</strong> Um atributo <em>simples</em> não é divisível (ex.: <code>CPF</code>, <code>Sexo</code>). Um atributo <em>composto</em> pode ser subdividido em componentes menores com significado independente — por exemplo, <code>Endereco</code> dividido em <code>Rua</code>, <code>Numero</code>, <code>Cidade</code>, <code>UF</code> e <code>CEP</code>, ou <code>Nome</code> em <code>PrimeiroNome</code>, <code>NomeMeio</code> e <code>UltimoNome</code>.</li>"
            "<li><strong>Monovalorado vs. Multivalorado:</strong> <em>Monovalorado</em> aceita no máximo um valor para cada instância (ex.: <code>DataNasc</code>). <em>Multivalorado</em> (elipse dupla no DER de Chen, denotado por <code>{Atributo}</code>) pode ter zero, um ou vários valores para a mesma entidade (ex.: <code>{Localizacoes}</code> de um departamento ou <code>{Telefones}</code> de um cliente).</li>"
            "<li><strong>Armazenado vs. Derivado:</strong> Um atributo <em>derivado</em> (elipse tracejada no DER) tem seu valor calculado a partir de outro(s) atributo(s) armazenado(s) ou da data atual — por exemplo, <code>Idade</code> derivada de <code>DataNasc</code>, ou <code>NumeroDeEmpregados</code> de um departamento contado pelas associações.</li>"
            "</ul>"
            "<p>Quando um atributo composto e um multivalorado se aninham arbitrariamente (ex.: <code>{EnderecoAnterior(Empresa, {Telefones})}</code>), temos um <strong>atributo complexo</strong>. Além disso, o marcador especial <strong>NULL</strong> ocorre quando o atributo é <em>não aplicável</em> (ex.: <code>NumApartamento</code> para quem mora em casa) ou <em>desconhecido</em> (ausente ou inexistente).</p>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.3 TAXONOMIA DE ATRIBUTOS NO MER E SUA PROJECAO EM SQL
-- =====================================================================
-- No DER de Chen:
--   Simples      -> Elipse simples: cpf, data_nasc
--   Composto     -> Elipse ligada a sub-elipses: nome(p_nome, m_inicial, u_nome)
--   Multivalorado-> Elipse dupla: {telefones} ou {localizacoes}
--   Derivado     -> Elipse tracejada: idade (calculada de data_nasc)

CREATE TABLE empregado (
    cpf        TEXT PRIMARY KEY,          -- Simples + Monovalorado + Chave
    p_nome     TEXT NOT NULL,             -- Sub-atributo de Nome (Composto)
    m_inicial  TEXT,                      -- Pode ser NULL (nao aplicavel/ausente)
    u_nome     TEXT NOT NULL,
    data_nasc  TEXT NOT NULL              -- Armazenado (base para Idade)
);

-- Atributo multivalorado {telefone} vira relacao separada no mapeamento:
CREATE TABLE empregado_telefone (
    cpf      TEXT NOT NULL,
    telefone TEXT NOT NULL,
    PRIMARY KEY (cpf, telefone),
    FOREIGN KEY (cpf) REFERENCES empregado(cpf)
);

-- Atributo derivado (Idade) nao precisa ser armazenado; usa-se VIEW:
CREATE VIEW v_empregado_idade AS
SELECT cpf, p_nome,
       CAST((julianday('now') - julianday(data_nasc)) / 365.25 AS INTEGER) AS idade
FROM empregado;""",
        "logicSteps": [
            "Decida se o componente precisa ser consultado separadamente (ex.: filtrar por Cidade ou CEP); se sim, modele como atributo composto.",
            "Verifique se uma única entidade pode possuir múltiplos valores simultâneos para o campo; se sim, marque como multivalorado (elipse dupla).",
            "Marque campos calculáveis a partir de outros dados como derivados (elipse tracejada) para evitar redundância e inconsistência de atualização."
        ],
        "pitfall": (
            "Modelar um atributo composto apenas quando os subcampos nunca são acessados isoladamente (exagerando na fragmentação) OU criar colunas numeradas fixas como <code>tel1, tel2, tel3</code> no MER em vez de usar um atributo multivalorado <code>{Telefones}</code>."
        ),
        "memoryDiagram": {
            "caption": "Classificação gráfica dos atributos no DER de Chen e seu destino no mapeamento relacional.",
            "cells": [
                {"idx": 0, "addr": "SIMPLES", "val": "Elipse simples (CPF)", "tag": "Coluna atômica direta"},
                {"idx": 1, "addr": "COMPOSTO", "val": "Árvore de elipses (Nome)", "tag": "Achatado em colunas folhas"},
                {"idx": 2, "addr": "MULTIVAL.", "val": "Elipse dupla ({Local})", "tag": "Nova tabela (PK + valor)"},
                {"idx": 3, "addr": "DERIVADO", "val": "Elipse tracejada (Idade)", "tag": "Calculado em consulta / VIEW"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-3",
                "tabLabel": "Tipos de Atributos",
                "badge": "MER · Atributos",
                "title": "Decomposição de Atributos na Entidade EMPREGADO",
                "desc": "Veja como cada categoria de atributo de EMPREGADO é representada conceitualmente e resolvida.",
                "kind": "1d",
                "codeLines": [
                    "Nome(p_nome, u_nome)     -- Composto",
                    "data_nasc = '1995-04-10' -- Simples armazenado",
                    "{telefones}              -- Multivalorado (0..N)",
                    "idade <- now - data_nasc -- Derivado (nao armazenado)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"categoria": "Composto", "elipse": "Ligada a sub-elipses", "atomicidade": "Divisível"},
                        "note": "Nome se ramifica em p_nome e u_nome para permitir ordenação e busca pelo sobrenome.",
                        "cells": [
                            {"idx": 0, "addr": "A1", "label": "Nome", "val": "(Ana, Silva)", "active": True, "ptrs": ["composto"]},
                            {"idx": 1, "addr": "A2", "label": "data_nasc", "val": "pendente", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "A3", "label": "{tel}", "val": "pendente", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "A4", "label": "idade", "val": "pendente", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"categoria": "Simples Armazenado", "elipse": "Contínua", "nulo": "NOT NULL"},
                        "note": "data_nasc é indivisível (no nível do MER) e gravada fisicamente no banco.",
                        "cells": [
                            {"idx": 0, "addr": "A1", "label": "Nome", "val": "(Ana, Silva)", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "A2", "label": "data_nasc", "val": "1995-04-10", "active": True, "ptrs": ["armazenado"]},
                            {"idx": 2, "addr": "A3", "label": "{tel}", "val": "pendente", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "A4", "label": "idade", "val": "pendente", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"categoria": "Multivalorado", "elipse": "Dupla", "cardinalidade": "2 valores"},
                        "note": "{telefones} armazena múltiplos números para a mesma entidade Ana Silva.",
                        "cells": [
                            {"idx": 0, "addr": "A1", "label": "Nome", "val": "(Ana, Silva)", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "A2", "label": "data_nasc", "val": "1995-04-10", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "A3", "label": "{tel}", "val": "{92-9911, 92-3322}", "active": True, "ptrs": ["multival"]},
                            {"idx": 3, "addr": "A4", "label": "idade", "val": "pendente", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"categoria": "Derivado", "elipse": "Tracejada", "origem": "data_nasc"},
                        "note": "idade é recalculada dinamicamente a partir de data_nasc, evitando desatualização.",
                        "cells": [
                            {"idx": 0, "addr": "A1", "label": "Nome", "val": "(Ana, Silva)", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "A2", "label": "data_nasc", "val": "1995-04-10", "active": False, "ptrs": ["fonte"]},
                            {"idx": 2, "addr": "A3", "label": "{tel}", "val": "{92-9911, 92-3322}", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "A4", "label": "idade", "val": "~31 (calc)", "state": "modified", "ptrs": ["derivado"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-2-4",
        "num": "2.4",
        "title": "Atributos-Chave (Identificadores) e Domínios de Valor",
        "pdfRef": "Elmasri Cap. 7 (7.3, pp. 158-159); Machado Cap. 4 (pp. 73-75)",
        "summary": "Entenda como os atributos-chave garantem a unicidade de cada entidade no conjunto, o conceito formal de domínio de valor e a diferença entre chave simples, composta e múltiplas chaves candidatas.",
        "conceptHtml": (
            "<p>Uma restrição fundamental nos tipos de entidade é a <strong>restrição de unicidade</strong>: um ou mais atributos formam um <strong>atributo-chave</strong> (ou identificador), "
            "cujos valores são distintos para cada entidade individual no conjunto de entidades. Em outras palavras, duas entidades distintas do mesmo tipo não podem ter o mesmo valor para o atributo-chave em nenhum instante.</p>"
            "<p><strong>Variações de Identificadores no DER (sublinhado contínuo):</strong></p>"
            "<ul>"
            "<li><strong>Chave Simples:</strong> Um único atributo identifica a entidade (ex.: <code>CPF</code> em <code>EMPREGADO</code>).</li>"
            "<li><strong>Chave Composta:</strong> Dois ou mais atributos precisam ser combinados para garantir unicidade — no DER de Chen, sublinham-se os atributos ou o atributo composto pai, como <code>Registro(Estado, NumeroPlaca)</code> em <code>VEICULO</code>.</li>"
            "<li><strong>Múltiplos Atributos-Chave (Chaves Candidatas):</strong> Um tipo de entidade pode ter mais de um identificador independente — ex.: em <code>DEPARTAMENTO</code>, tanto <code>Numero</code> quanto <code>Nome</code> são sublinhados separadamente (ambos são únicos).</li>"
            "</ul>"
            "<p>Formalmente, cada atributo simples <code>A</code> de um tipo de entidade <code>E</code> está associado a um <strong>domínio de valor</strong> (conjunto de valores <code>V</code>) "
            "e pode ser visto como uma função <code>A: E → P(V)</code> (conjunto potência de <code>V</code>), restringindo os valores aceitos (ex.: inteiros entre 18 e 65, ou cadeias de 11 dígitos).</p>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.4 ATRIBUTOS-CHAVE (UNICIDADE) E DOMINIOS DE VALOR
-- =====================================================================

-- 1) Multiplas chaves candidatas (Numero e Nome sao unicos isoladamente)
CREATE TABLE departamento (
    numero INTEGER PRIMARY KEY,
    nome   TEXT NOT NULL UNIQUE CHECK (length(nome) >= 3) -- Dominio de valor
);

-- 2) Chave composta (nem Estado nem Placa sao unicos sozinhos, mas o par e!)
CREATE TABLE veiculo (
    estado        TEXT NOT NULL CHECK (length(estado) = 2),
    numero_placa  TEXT NOT NULL,
    chassi        TEXT NOT NULL UNIQUE, -- Segunda chave candidata (simples)
    ano           INTEGER NOT NULL CHECK (ano BETWEEN 1900 AND 2100),
    PRIMARY KEY (estado, numero_placa)  -- Chave composta sublinhada no DER
);""",
        "logicSteps": [
            "Verifique qual atributo (ou combinação mínima de atributos) nunca se repete entre instâncias distintas do conjunto.",
            "Se um tipo de entidade possui duas chaves independentes (ex.: Numero e Nome), sublinhe ambas no DER (chaves candidatas); se uma chave é formada por dois atributos juntos, forme uma chave composta.",
            "Especifique os domínios de valor (tipo, faixa válida, formato) para impedir dados absurdos logo na entrada."
        ],
        "pitfall": (
            "Confundir <strong>duas chaves candidatas independentes</strong> (ex.: <code>CPF</code> único e <code>Matricula</code> única — duas chaves separadas) com uma <strong>chave composta</strong> <code>(CPF, Matricula)</code>. "
            "Em chave composta, os atributos só garantem unicidade em conjunto, nunca isoladamente."
        ),
        "memoryDiagram": {
            "caption": "Diferença entre Chave Composta (par único) e Chaves Candidatas múltiplas (cada uma única por si).",
            "cells": [
                {"idx": 0, "addr": "CANDIDATA 1", "val": "DEPARTAMENTO.numero = 5", "tag": "Único isoladamente"},
                {"idx": 1, "addr": "CANDIDATA 2", "val": "DEPARTAMENTO.nome = 'Pesquisa'", "tag": "Único isoladamente"},
                {"idx": 2, "addr": "COMPOSTA", "val": "VEICULO.(AM, ABC1D23)", "tag": "Só o par é único"},
                {"idx": 3, "addr": "DOMÍNIO", "val": "dom(ano) = [1900..2100]", "tag": "Restrição de conjunto de valores"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-4",
                "tabLabel": "Unicidade e Domínio",
                "badge": "MER · Chaves",
                "title": "Validação de chave composta e domínio em VEICULO",
                "desc": "Veja quais inserções são aceitas ou rejeitadas pela chave composta (estado, numero_placa) e pelo domínio.",
                "kind": "1d",
                "codeLines": [
                    "INSERT INTO veiculo VALUES ('AM', 'ABC1D23', 'CH01', 2022);",
                    "INSERT INTO veiculo VALUES ('SP', 'ABC1D23', 'CH02', 2023);",
                    "INSERT INTO veiculo VALUES ('AM', 'ABC1D23', 'CH03', 2024);",
                    "INSERT INTO veiculo VALUES ('RJ', 'XYZ9K99', 'CH04', 1850);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"chave": "('AM', 'ABC1D23')", "dom(ano)": "2022 ∈ [1900..2100]", "status": "ACEITA"},
                        "note": "Primeira tupla inserida com par composto inédito e ano dentro do domínio.",
                        "cells": [
                            {"idx": 0, "addr": "PK1", "label": "(AM, ABC1D23)", "val": "CH01 / 2022", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "PK2", "label": "(SP, ABC1D23)", "val": "LIVRE", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "ERRO", "label": "Rejeição", "val": "Nenhuma", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"chave": "('SP', 'ABC1D23')", "placa_repetida": "Sim, mas estado ≠", "status": "ACEITA"},
                        "note": "Mesma placa em outro estado gera par composto distinto: válido!",
                        "cells": [
                            {"idx": 0, "addr": "PK1", "label": "(AM, ABC1D23)", "val": "CH01 / 2022", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "PK2", "label": "(SP, ABC1D23)", "val": "CH02 / 2023", "active": True, "ptrs": ["nova PK"]},
                            {"idx": 2, "addr": "ERRO", "label": "Rejeição", "val": "Nenhuma", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"chave": "('AM', 'ABC1D23')", "conflito": "PK1 já existe", "status": "VIOLAÇÃO PK"},
                        "note": "O par ('AM', 'ABC1D23') viola a restrição de unicidade da chave composta.",
                        "cells": [
                            {"idx": 0, "addr": "PK1", "label": "(AM, ABC1D23)", "val": "COLISÃO!", "state": "eof", "ptrs": ["bloqueado"]},
                            {"idx": 1, "addr": "PK2", "label": "(SP, ABC1D23)", "val": "CH02 / 2023", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "ERRO", "label": "Rejeição", "val": "PK duplicada", "state": "modified", "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"chave": "('RJ', 'XYZ9K99')", "dom(ano)": "1850 ∉ [1900..2100]", "status": "VIOLAÇÃO DOMÍNIO"},
                        "note": "Embora a chave seja inédita, ano=1850 viola o domínio definido pela restrição CHECK.",
                        "cells": [
                            {"idx": 0, "addr": "PK1", "label": "(AM, ABC1D23)", "val": "CH01 / 2022", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "PK2", "label": "(SP, ABC1D23)", "val": "CH02 / 2023", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "ERRO", "label": "Rejeição", "val": "CHECK(ano) falhou", "state": "eof", "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-2-5",
        "num": "2.5",
        "title": "Tipos de Relacionamento, Conjuntos e Papéis (Roles)",
        "pdfRef": "Elmasri Cap. 7 (7.4, pp. 159-160); Machado Cap. 4 (pp. 71-72)",
        "summary": "Entenda a definição formal de tipo de relacionamento, conjunto de relacionamentos (instâncias associativas) e a função indispensável dos nomes de papéis (roles), especialmente em autorrelacionamentos.",
        "conceptHtml": (
            "<p>Sempre que um atributo de um tipo de entidade faz referência a outro tipo de entidade, o MER substitui essa referência por um <strong>relacionamento</strong>. "
            "Formalmente, um <strong>tipo de relacionamento</strong> <code>R</code> entre <code>n</code> tipos de entidade <code>E₁, E₂, ..., Eₙ</code> define um <strong>conjunto de relacionamentos</strong> "
            "<code>Rᵢ</code> formado por instâncias associativas <code>(e₁, e₂, ..., eₙ)</code> contidas no produto cartesiano <code>E₁ × E₂ × ... × Eₙ</code>.</p>"
            "<p><strong>Notação gráfica:</strong> No DER de Chen, o tipo de relacionamento é representado por um <strong>losango</strong> conectado por linhas aos tipos de entidade participantes.</p>"
            "<p><strong>Papéis (Roles):</strong> Cada tipo de entidade participante desempenha um papel específico no relacionamento. Embora muitas vezes o papel fique implícito entre entidades distintas "
            "(ex.: em <code>TRABALHA_PARA</code>, o empregado é <em>trabalhador</em> e o departamento é <em>empregador</em>), os nomes de papel tornam-se <strong>obrigatórios em relacionamentos recursivos</strong> "
            "(quando o mesmo tipo de entidade participa mais de uma vez do mesmo relacionamento, como <code>EMPREGADO</code> exercendo os papéis de <code>supervisor</code> e <code>supervisionado</code> em <code>SUPERVISIONA</code>).</p>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.5 TIPOS DE RELACIONAMENTO E PAPEIS (ROLES) RECURSIVOS
-- =====================================================================
-- No DER: EMPREGADO --(supervisionado)-- <SUPERVISIONA> --(supervisor)-- EMPREGADO
-- Sem os nomes de papel, nao saberiamos quem manda em quem!

CREATE TABLE empregado (
    cpf            TEXT PRIMARY KEY,
    nome           TEXT NOT NULL,
    supervisor_cpf TEXT, -- Papel 'supervisor' apontando para outro EMPREGADO
    FOREIGN KEY (supervisor_cpf) REFERENCES empregado(cpf)
);

INSERT INTO empregado (cpf, nome, supervisor_cpf) VALUES
    ('100', 'Carla (Diretora)', NULL),       -- Nao tem supervisor
    ('200', 'Marcos (Gerente)', '100'),      -- Instancia: (Carla, Marcos)
    ('300', 'Lucas (Analista)', '200');      -- Instancia: (Marcos, Lucas)

-- Consulta navegando pelos papeis no conjunto de relacionamentos SUPERVISIONA:
SELECT s.nome AS supervisionado, ch.nome AS supervisor
FROM empregado s
JOIN empregado ch ON s.supervisor_cpf = ch.cpf;""",
        "logicSteps": [
            "Sempre que detectar que uma entidade aponta para outra (ou para si mesma), remova o atributo de referência e crie um losango de relacionamento.",
            "Dê um nome verbal claro ao relacionamento (ex.: TRABALHA_PARA, GERENCIA, SUPERVISIONA).",
            "Rotule os papéis nas linhas de ligação sempre que houver ambiguidade semântica — obrigatoriamente em relacionamentos recursivos."
        ],
        "pitfall": (
            "Manter chaves estrangeiras (como <code>num_depto</code> ou <code>cpf_supervisor</code>) desenhadas como elipses de atributos dentro do DER conceitual de Chen em vez de modelá-las como losangos de relacionamento."
        ),
        "memoryDiagram": {
            "caption": "Conjunto de relacionamentos SUPERVISIONA como subconjunto de EMPREGADO × EMPREGADO com papéis distintos.",
            "cells": [
                {"idx": 0, "addr": "TIPO R", "val": "SUPERVISIONA(supervisor, supervisionado)", "tag": "Tipo de Relacionamento"},
                {"idx": 1, "addr": "INST r1", "val": "(e100=Carla, e200=Marcos)", "tag": "Instância r1 ∈ SUPERVISIONA"},
                {"idx": 2, "addr": "INST r2", "val": "(e200=Marcos, e300=Lucas)", "tag": "Instância r2 ∈ SUPERVISIONA"},
                {"idx": 3, "addr": "PAPÉIS", "val": "supervisor ≠ supervisionado", "tag": "Desambiguação obrigatória"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-5",
                "tabLabel": "Papéis Recursivos",
                "badge": "MER · Roles",
                "title": "Navegação nos papéis de SUPERVISIONA",
                "desc": "Veja como uma mesma tabela EMPREGADO participa com dois papéis distintos em cada instância de relacionamento.",
                "kind": "1d",
                "codeLines": [
                    "e100 = ('100', 'Carla',  NULL)  -- topo da hierarquia",
                    "e200 = ('200', 'Marcos', '100') -- r1: supervisor=Carla, supervisionado=Marcos",
                    "e300 = ('300', 'Lucas',  '200') -- r2: supervisor=Marcos, supervisionado=Lucas"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"entidade": "Carla (100)", "papel_supervisionado": "Ninguém", "supervisor_cpf": "NULL"},
                        "note": "Carla é inserida sem supervisor; ela ainda pode assumir o papel 'supervisor' para outros.",
                        "cells": [
                            {"idx": 0, "addr": "100", "label": "Carla", "val": "sup=NULL", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "200", "label": "Marcos", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "300", "label": "Lucas", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"instancia": "r1", "supervisor": "Carla (100)", "supervisionado": "Marcos (200)"},
                        "note": "Cria-se a instância r1=(Carla, Marcos): Carla atua como supervisor e Marcos como supervisionado.",
                        "cells": [
                            {"idx": 0, "addr": "100", "label": "Carla", "val": "sup=NULL", "active": False, "ptrs": ["supervisor"]},
                            {"idx": 1, "addr": "200", "label": "Marcos", "val": "sup=100", "active": True, "ptrs": ["supervisionado"]},
                            {"idx": 2, "addr": "300", "label": "Lucas", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"instancia": "r2", "supervisor": "Marcos (200)", "supervisionado": "Lucas (300)"},
                        "note": "Marcos agora assume simultaneamente os dois papéis: é supervisionado em r1 e supervisor em r2!",
                        "cells": [
                            {"idx": 0, "addr": "100", "label": "Carla", "val": "sup=NULL", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "200", "label": "Marcos", "val": "sup=100", "active": False, "ptrs": ["supervisor r2"]},
                            {"idx": 2, "addr": "300", "label": "Lucas", "val": "sup=200", "active": True, "ptrs": ["supervisionado r2"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-2-6",
        "num": "2.6",
        "title": "Grau de Relacionamento (Unário/Reflexivo, Binário, Ternário)",
        "pdfRef": "Elmasri Cap. 7 (7.4 & 7.9, pp. 159-161, 170-172); Machado Cap. 4 (pp. 76, 84-85)",
        "summary": "Aprenda o que é o grau de um relacionamento, distinga relacionamentos unários, binários e ternários, e entenda por que um relacionamento ternário não equivale semanticamente a três binários.",
        "conceptHtml": (
            "<p>O <strong>grau de um tipo de relacionamento</strong> é o número de tipos de entidade participantes (isto é, o número de papéis conectados ao losango):</p>"
            "<ul>"
            "<li><strong>Grau 1 — Unário ou Recursivo (Reflexivo):</strong> Conecta instâncias de um único tipo de entidade entre si (ex.: <code>SUPERVISIONA</code> em <code>EMPREGADO</code>, ou <code>PRE_REQUISITO</code> em <code>DISCIPLINA</code>).</li>"
            "<li><strong>Grau 2 — Binário:</strong> O caso mais comum, conectando dois tipos de entidade distintos (ex.: <code>TRABALHA_PARA</code> entre <code>EMPREGADO</code> e <code>DEPARTAMENTO</code>).</li>"
            "<li><strong>Grau 3 — Ternário (ou N-ário):</strong> Envolve três tipos de entidade simultaneamente, como <code>FORNECIMENTO(Fornecedor, Peca, Projeto)</code> registrando que o fornecedor <em>f</em> entrega a peça <em>p</em> para o projeto <em>j</em> em certa quantidade.</li>"
            "</ul>"
            "<p><strong>Teorema clássico de Elmasri (Seção 7.9):</strong> Um relacionamento ternário <strong>NÃO</strong> é equivalente a três relacionamentos binários <code>PODE_FORNECER(Fornecedor, Peca)</code>, <code>USA(Projeto, Peca)</code> e <code>FORNECE_PARA(Fornecedor, Projeto)</code>! "
            "Os três binários dizem apenas que <em>f</em> fornece <em>p</em>, <em>j</em> usa <em>p</em> e <em>f</em> atende <em>j</em> — eles não garantem que a peça <em>p</em> usada por <em>j</em> foi efetivamente entregue por <em>f</em> para aquele projeto específico. "
            "Para ferramentas que só aceitam relacionamentos binários (como UML/Pé-de-Galinha puros), converte-se o ternário em uma <strong>entidade fraca/associativa</strong> com três relacionamentos binários <code>1:N</code> identificadores.</p>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.6 GRAU DE RELACIONAMENTO: POR QUE TERNARIO != 3 BINARIOS
-- =====================================================================

-- Ternario genuino: a tripla (fornecedor, peca, projeto) tem semantica propria!
CREATE TABLE fornecimento (
    id_fornecedor INTEGER NOT NULL,
    id_peca       INTEGER NOT NULL,
    id_projeto    INTEGER NOT NULL,
    quantidade    INTEGER NOT NULL CHECK (quantidade > 0),
    PRIMARY KEY (id_fornecedor, id_peca, id_projeto)
);

INSERT INTO fornecimento VALUES
    (1, 10, 100, 50),  -- Fornecedor 1 entrega Peca 10 para Projeto 100
    (2, 10, 200, 80);  -- Fornecedor 2 entrega Peca 10 para Projeto 200

-- Se tivessemos apenas 3 tabelas binarias separadas:
--   Fornece(1, 10) e (2, 10) | Usa(100, 10) e (200, 10) | Atende(1, 100), (2, 200)
-- Se 1 tambem atendesse 200 com outra peca 20, os 3 binarios gerariam
-- o FALSO FATO de que 1 forneceu Peca 10 para Projeto 200 (perda semantica)!""",
        "logicSteps": [
            "Conte quantos papéis (linhas ligadas ao losango) existem para determinar o grau (1 = unário, 2 = binário, 3 = ternário).",
            "Teste se a associação depende da ocorrência simultânea de 3 entidades (ex.: Fornecedor + Peça + Projeto + Quantidade); se depender, modele como ternário.",
            "Se a ferramenta exigir apenas arestas binárias, promova o relacionamento ternário a uma entidade associativa ligada por três relações 1:N."
        ],
        "pitfall": (
            "Decompor um relacionamento ternário em três binários <code>N:M</code> achando que possuem a mesma informação. "
            "Essa decomposição perde o vínculo exato da tripla <code>(f, p, j)</code> e produz combinações espúrias no join (<em>connection trap</em>)."
        ),
        "memoryDiagram": {
            "caption": "Comparação entre os graus 1, 2 e 3 no MER de Elmasri.",
            "cells": [
                {"idx": 0, "addr": "GRAU 1", "val": "Unário / Reflexivo", "tag": "1 entidade, 2 papéis (SUPERVISIONA)"},
                {"idx": 1, "addr": "GRAU 2", "val": "Binário", "tag": "2 entidades (TRABALHA_PARA)"},
                {"idx": 2, "addr": "GRAU 3", "val": "Ternário", "tag": "Tripla indivisível (F, P, J)"},
                {"idx": 3, "addr": "ARMADILHA", "val": "Ternário ≠ 3 Binários", "tag": "Join de 3 binários gera falsas triplas"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-6",
                "tabLabel": "Ternário vs 3 Binários",
                "badge": "MER · Grau",
                "title": "Falha semântica ao tentar substituir um ternário por 3 binários",
                "desc": "Acompanhe como dados reais no ternário geram uma tripla falsa ao recompor 3 relacionamentos binários.",
                "kind": "1d",
                "codeLines": [
                    "-- Fatos reais: (F1, P1, J1) e (F1, P2, J2) e (F2, P1, J2)",
                    "-- Binarios: F_P={(F1,P1),(F1,P2),(F2,P1)} | J_P={(J1,P1),(J2,P2),(J2,P1)}",
                    "-- Binario F_J={(F1,J1),(F1,J2),(F2,J2)}",
                    "-- Join (F_P ⋈ J_P ⋈ F_J) produz tripla FALSA: (F1, P1, J2)!"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ternario_real": "(F1,P1,J1), (F1,P2,J2), (F2,P1,J2)", "qtd_triplas": "3"},
                        "note": "No relacionamento ternário real, F1 NUNCA entregou a peça P1 para o projeto J2.",
                        "cells": [
                            {"idx": 0, "addr": "T1", "label": "F1-P1-J1", "val": "REAL", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "T2", "label": "F1-P2-J2", "val": "REAL", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "T3", "label": "F2-P1-J2", "val": "REAL", "active": True, "ptrs": []},
                            {"idx": 3, "addr": "T4", "label": "F1-P1-J2", "val": "AUSENTE", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"F_P": "(F1,P1), (F1,P2), (F2,P1)", "J_P": "(J1,P1), (J2,P2), (J2,P1)"},
                        "note": "Projetamos os pares binários: F1 fornece P1 (por causa de J1) e J2 usa P1 (por causa de F2).",
                        "cells": [
                            {"idx": 0, "addr": "B1", "label": "F_P", "val": "(F1,P1)✓", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "B2", "label": "J_P", "val": "(J2,P1)✓", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "T3", "label": "F2-P1-J2", "val": "REAL", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "T4", "label": "F1-P1-J2", "val": "em risco", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"F_J": "(F1,J1), (F1,J2), (F2,J2)", "fato": "(F1,J2) existe por causa de P2"},
                        "note": "F1 também atende J2 (mas entregando P2, não P1!).",
                        "cells": [
                            {"idx": 0, "addr": "B1", "label": "F_P", "val": "(F1,P1)✓", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "B2", "label": "J_P", "val": "(J2,P1)✓", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "B3", "label": "F_J", "val": "(F1,J2)✓", "active": True, "ptrs": []},
                            {"idx": 3, "addr": "T4", "label": "F1-P1-J2", "val": "em risco", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"resultado_join": "4 triplas", "tupla_fantasma": "(F1, P1, J2)"},
                        "note": "Ao combinar os 3 binários, surge a tupla fantasma (F1, P1, J2), provando perda de semântica!",
                        "cells": [
                            {"idx": 0, "addr": "T1", "label": "F1-P1-J1", "val": "REAL", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "T2", "label": "F1-P2-J2", "val": "REAL", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "T3", "label": "F2-P1-J2", "val": "REAL", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "T4", "label": "F1-P1-J2", "val": "FANTASMA!", "state": "eof", "ptrs": ["erro"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-2-7",
        "num": "2.7",
        "title": "Razão de Cardinalidade (1:1, 1:N, N:M)",
        "pdfRef": "Elmasri Cap. 7 (7.4, pp. 161-162); Machado Cap. 2 (p. 37) & Cap. 4 (pp. 77-80)",
        "summary": "Determine a razão de cardinalidade máxima (1:1, 1:N ou N:M) para relacionamentos binários lendo corretamente nos dois sentidos e evitando a confusão de lados na notação Chen.",
        "conceptHtml": (
            "<p>A <strong>razão de cardinalidade</strong> para um relacionamento binário especifica o <strong>número máximo</strong> de instâncias de relacionamento das quais uma entidade pode participar:</p>"
            "<ul>"
            "<li><strong>1:1 (Um para Um):</strong> Cada entidade de <code>A</code> se associa no máximo a uma entidade de <code>B</code>, e vice-versa (ex.: <code>EMPREGADO — GERENCIA — DEPARTAMENTO</code>: um empregado gerencia no máximo 1 departamento e cada departamento é gerenciado por exatamente 1 empregado).</li>"
            "<li><strong>1:N ou N:1 (Um para Muitos):</strong> Uma entidade de <code>A</code> pode se associar a várias entidades de <code>B</code>, mas cada entidade de <code>B</code> se associa a no máximo uma de <code>A</code> (ex.: <code>DEPARTAMENTO (1) — TRABALHA_PARA — (N) EMPREGADO</code>).</li>"
            "<li><strong>N:M (Muitos para Muitos):</strong> Uma entidade de <code>A</code> pode se associar a várias de <code>B</code> e uma de <code>B</code> a várias de <code>A</code> (ex.: <code>EMPREGADO (N) — TRABALHA_EM — (M) PROJETO</code>).</li>"
            "</ul>"
            "<p><strong>Regra de leitura nos dois sentidos (Machado Cap. 4):</strong> Posicione-se sobre uma instância de <code>A</code> e pergunte: <em>'com quantas de B ela pode se relacionar no máximo?'</em> — escreva o resultado junto a <code>B</code> (lado oposto). Depois faça a pergunta inversa partindo de <code>B</code> até <code>A</code>.</p>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.7 RAZAO DE CARDINALIDADE (1:1, 1:N, N:M) NO MODELO RELACIONAL
-- =====================================================================

-- 1) Relacionamento 1:1 (EMPREGADO gerencia DEPARTAMENTO):
--    FK UNIQUE no lado com participacao total (DEPARTAMENTO)
CREATE TABLE departamento (
    num_depto   INTEGER PRIMARY KEY,
    gerente_cpf TEXT NOT NULL UNIQUE
);

-- 2) Relacionamento 1:N (DEPARTAMENTO 1 : N EMPREGADO):
--    A FK sempre fica no lado N (sem UNIQUE!)
CREATE TABLE empregado (
    cpf       TEXT PRIMARY KEY,
    num_depto INTEGER NOT NULL,
    FOREIGN KEY (num_depto) REFERENCES departamento(num_depto)
);

-- 3) Relacionamento N:M (EMPREGADO N : M PROJETO):
--    Exige tabela associativa propria com PK composta das duas FKs
CREATE TABLE trabalha_em (
    cpf_emp  TEXT NOT NULL,
    num_proj INTEGER NOT NULL,
    PRIMARY KEY (cpf_emp, num_proj)
);""",
        "logicSteps": [
            "Teste o sentido A → B: para UM elemento de A, qual o máximo de elementos de B? (1 ou N/M).",
            "Teste o sentido B → A: para UM elemento de B, qual o máximo de elementos de A? (1 ou N/M).",
            "Na notação Chen clássica (1:N), coloque o '1' e o 'N' nos lados OPOSTOS ao elemento de partida; no lógico, 1:1 usa FK+UNIQUE, 1:N usa FK no lado N e N:M cria tabela associativa."
        ],
        "pitfall": (
            "Responder apenas um sentido da pergunta ('um departamento tem vários empregados → 1:N') sem checar a volta ('e um empregado pode trabalhar em vários departamentos?'). "
            "Se a resposta da volta também for 'vários', a cardinalidade real é <code>N:M</code>, não <code>1:N</code>!"
        ),
        "memoryDiagram": {
            "caption": "Tradução das três razões de cardinalidade binárias para chaves no banco relacional.",
            "cells": [
                {"idx": 0, "addr": "1 : 1", "val": "GERENCIA(Emp, Depto)", "tag": "FK + UNIQUE (máximo 1 em ambos)"},
                {"idx": 1, "addr": "1 : N", "val": "TRABALHA_PARA(Depto, Emp)", "tag": "FK no lado N (permite repetição)"},
                {"idx": 2, "addr": "N : M", "val": "TRABALHA_EM(Emp, Proj)", "tag": "Nova relação com PK(FK1, FK2)"},
                {"idx": 3, "addr": "LEITURA", "val": "Sempre ida E volta", "tag": "A→B e B→A definem a razão"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-7",
                "tabLabel": "Leitura 1:1 / 1:N / N:M",
                "badge": "MER · Cardinalidade",
                "title": "Determinando a razão de cardinalidade ida e volta",
                "desc": "Veja como as duas perguntas direcionadas definem 1:1, 1:N e N:M sem erro.",
                "kind": "1d",
                "codeLines": [
                    "-- Caso A: GERENCIA (1 Emp -> max 1 Depto | 1 Depto -> max 1 Emp) => 1:1",
                    "-- Caso B: TRABALHA_PARA (1 Depto -> N Emps | 1 Emp -> max 1 Depto) => 1:N",
                    "-- Caso C: TRABALHA_EM (1 Emp -> M Projs | 1 Proj -> N Emps) => N:M"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"ida": "1 Emp -> max 1 Depto", "volta": "1 Depto -> max 1 Emp", "razao": "1:1"},
                        "note": "Máximo de 1 em ambas as direções caracteriza razão 1:1.",
                        "cells": [
                            {"idx": 0, "addr": "A", "label": "GERENCIA", "val": "1 : 1", "active": True, "ptrs": ["FK UNIQUE"]},
                            {"idx": 1, "addr": "B", "label": "TRABALHA_PARA", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "C", "label": "TRABALHA_EM", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"ida": "1 Depto -> N Emps", "volta": "1 Emp -> max 1 Depto", "razao": "1:N"},
                        "note": "Um lado tem máximo N e o outro máximo 1: razão 1:N (FK vai para EMPREGADO).",
                        "cells": [
                            {"idx": 0, "addr": "A", "label": "GERENCIA", "val": "1 : 1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "B", "label": "TRABALHA_PARA", "val": "1 : N", "active": True, "ptrs": ["FK em Emp"]},
                            {"idx": 2, "addr": "C", "label": "TRABALHA_EM", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ida": "1 Emp -> M Projs", "volta": "1 Proj -> N Emps", "razao": "N:M"},
                        "note": "Múltiplos nos dois sentidos exige tabela associativa (PK composta) no modelo lógico.",
                        "cells": [
                            {"idx": 0, "addr": "A", "label": "GERENCIA", "val": "1 : 1", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "B", "label": "TRABALHA_PARA", "val": "1 : N", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "C", "label": "TRABALHA_EM", "val": "N : M", "active": True, "ptrs": ["Associativa"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-2-8",
        "num": "2.8",
        "title": "Restrição de Participação (Total vs. Parcial) e Min-Max",
        "pdfRef": "Elmasri Cap. 7 (7.4, pp. 162-163); Machado Cap. 2 (pp. 35-37) & Cap. 4 (pp. 83-84)",
        "summary": "Domine a distinção entre participação total (dependência de existência, min ≥ 1) e parcial (min = 0), bem como a notação estrutural (min, max) e sua inversão posicional em relação à razão 1:N.",
        "conceptHtml": (
            "<p>Enquanto a razão de cardinalidade define a participação <strong>máxima</strong>, a <strong>restrição de participação</strong> define a participação <strong>mínima</strong> de uma entidade em um relacionamento:</p>"
            "<ul>"
            "<li><strong>Participação Total (Dependência de Existência):</strong> Toda entidade do conjunto <code>E</code> precisa participar de <em>pelo menos uma</em> instância do relacionamento (<code>min ≥ 1</code>). No DER de Chen, é desenhada com uma <strong>linha dupla</strong> (ex.: todo <code>EMPREGADO</code> deve trabalhar para um <code>DEPARTAMENTO</code>).</li>"
            "<li><strong>Participação Parcial:</strong> Uma entidade pode existir sem participar do relacionamento (<code>min = 0</code>). No DER de Chen, é desenhada com uma <strong>linha simples</strong> (ex.: nem todo <code>EMPREGADO</code> gerencia um departamento).</li>"
            "</ul>"
            "<p><strong>Notação Estrutural <code>(min, max)</code> (Elmasri Fig. 7.15):</strong> Substitui simultaneamente razão de cardinalidade e linha dupla/simples, especificando quantas vezes cada entidade individual participa de <code>R</code>. "
            "<strong>ATENÇÃO MÁXIMA PARA PROVA:</strong> A dupla <code>(min, max)</code> é escrita <strong>junto à própria entidade</strong> participante — ou seja, no lado <strong>OPOSTO</strong> ao da notação clássica <code>1:N</code>! "
            "Por exemplo, em <code>DEPARTAMENTO (4, N) — TRABALHA_PARA — (1, 1) EMPREGADO</code>: cada departamento tem de 4 a N empregados, e cada empregado trabalha para exatamente 1 departamento (mín 1, máx 1).</p>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.8 PARTICIPACAO TOTAL vs. PARCIAL E NOTACAO (min, max)
-- =====================================================================
-- Exemplo Elmasri:
--   EMPREGADO (1,1) --- TRABALHA_PARA --- (4,N) DEPARTAMENTO
--   EMPREGADO (0,1) --- GERENCIA      --- (1,1) DEPARTAMENTO
--
-- Traducao em SQL:
--   Participacao total no lado N/FK -> usa-se NOT NULL na FK.
--   Participacao parcial no lado N/FK -> permite-se NULL na FK.

CREATE TABLE departamento (
    num_depto   INTEGER PRIMARY KEY,
    nome        TEXT NOT NULL UNIQUE,
    gerente_cpf TEXT NOT NULL UNIQUE -- (1,1) em GERENCIA: todo depto tem 1 gerente
);

CREATE TABLE empregado (
    cpf       TEXT PRIMARY KEY,
    nome      TEXT NOT NULL,
    num_depto INTEGER NOT NULL,      -- (1,1) em TRABALHA_PARA: participacao TOTAL
    FOREIGN KEY (num_depto) REFERENCES departamento(num_depto)
);
-- Nota: min=4 no lado de DEPARTAMENTO (4,N) nao e garantido apenas por FK/NOT NULL;
-- exige TRIGGER ou ASSERTION em SQL!""",
        "logicSteps": [
            "Pergunte para cada lado: 'Esta entidade pode ser cadastrada sem participar desse relacionamento?' Não → Total (min ≥ 1, linha dupla); Sim → Parcial (min = 0, linha simples).",
            "Ao converter para (min, max) de Elmasri, anote junto à entidade E o mínimo e o máximo de instâncias do relacionamento em que UM objeto de E aparece.",
            "Nunca misture o lado de (min, max) com o lado de 1:N: em TRABALHA_PARA, 1:N tem N no empregado, enquanto (min, max) tem (1,1) no empregado e (1,N) no departamento."
        ],
        "pitfall": (
            "Inverter os rótulos ao passar da notação <code>1:N</code> de Chen para <code>(min, max)</code>: escrever <code>(1, N)</code> ao lado de <code>EMPREGADO</code> em <code>TRABALHA_PARA</code> "
            "significaria que <em>um empregado trabalha para até N departamentos</em>, o que contradiz a regra!"
        ),
        "memoryDiagram": {
            "caption": "Inversão de lados entre Razão de Cardinalidade (Chen 1:N) e Notação Estrutural (min, max).",
            "cells": [
                {"idx": 0, "addr": "RAZÃO 1:N", "val": "Depto [1] — <TRABALHA_PARA> — [N] Emp", "tag": "Símbolo N fica do lado oposto"},
                {"idx": 1, "addr": "(min, max)", "val": "Depto (1,N) — <TRABALHA_PARA> — (1,1) Emp", "tag": "Par (min,max) fica junto à própria entidade"},
                {"idx": 2, "addr": "TOTAL", "val": "min >= 1 (linha dupla / NOT NULL na FK)", "tag": "Dependência de existência"},
                {"idx": 3, "addr": "PARCIAL", "val": "min = 0 (linha simples / FK aceita NULL)", "tag": "Participação opcional"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-8",
                "tabLabel": "Chen vs (min, max)",
                "badge": "MER · Participação",
                "title": "Conversão segura entre Chen e (min, max)",
                "desc": "Compare passo a passo a leitura de GERENCIA e TRABALHA_PARA nas duas notações.",
                "kind": "1d",
                "codeLines": [
                    "-- TRABALHA_PARA: todo Emp tem 1 Depto; todo Depto tem >=1 Emp",
                    "-- GERENCIA: todo Depto tem 1 gerente; Emp pode gerenciar 0 ou 1 Depto",
                    "-- SQLite: FK NOT NULL garante min=1 no lado que guarda a FK"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"Emp_min_max": "(1,1) Total", "Depto_min_max": "(1,N) Total", "Chen": "Depto =1= <R> =N= Emp"},
                        "note": "Ambos participam totalmente (linha dupla). Cada Emp tem 1 Depto -> (1,1) junto a Emp.",
                        "cells": [
                            {"idx": 0, "addr": "EMP", "label": "TRABALHA_PARA", "val": "(1,1) · Total", "active": True, "ptrs": ["FK NOT NULL"]},
                            {"idx": 1, "addr": "DEPTO", "label": "TRABALHA_PARA", "val": "(1,N) · Total", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "GER", "label": "GERENCIA", "val": "pendente", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"Emp_min_max": "(0,1) Parcial", "Depto_min_max": "(1,1) Total", "Chen": "Emp -1- <G> =1= Depto"},
                        "note": "Nem todo Emp é gerente -> (0,1) linha simples em Emp; todo Depto tem 1 gerente -> (1,1) linha dupla em Depto.",
                        "cells": [
                            {"idx": 0, "addr": "EMP", "label": "TRABALHA_PARA", "val": "(1,1) · Total", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "DEPTO", "label": "TRABALHA_PARA", "val": "(1,N) · Total", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "GER", "label": "Emp vs Depto", "val": "(0,1) vs (1,1)", "active": True, "ptrs": ["FK em Depto"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"regra_sql": "FK NOT NULL no lado total", "excecao": "min>=1 no lado 1 exige trigger"},
                        "note": "Colocar gerente_cpf NOT NULL UNIQUE em DEPARTAMENTO garante (1,1) do lado do departamento e (0,1) no empregado.",
                        "cells": [
                            {"idx": 0, "addr": "EMP", "label": "FK num_depto", "val": "NOT NULL", "state": "modified", "ptrs": []},
                            {"idx": 1, "addr": "DEPTO", "label": "FK gerente_cpf", "val": "NOT NULL UNIQUE", "state": "modified", "ptrs": []},
                            {"idx": 2, "addr": "GER", "label": "Integridade", "val": "Garantida em DDL", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-2-9",
        "num": "2.9",
        "title": "Atributos em Relacionamentos",
        "pdfRef": "Elmasri Cap. 7 (7.4, p. 163); Machado Cap. 4 (pp. 81-82)",
        "summary": "Entenda quando um atributo pertence ao relacionamento (e não às entidades ligadas) e saiba exatamente para onde ele migra no mapeamento relacional conforme a cardinalidade (1:1, 1:N, N:M).",
        "conceptHtml": (
            "<p>Algumas propriedades não descrevem isoladamente nenhuma das entidades participantes, mas sim a <strong>associação</strong> entre elas. "
            "No DER de Chen, ligamos uma elipse diretamente ao losango do relacionamento.</p>"
            "<p><strong>Exemplos clássicos de Elmasri:</strong></p>"
            "<ul>"
            "<li><code>Horas</code> no relacionamento <code>N:M</code> <code>TRABALHA_EM(EMPREGADO, PROJETO)</code>: não é o total de horas do empregado nem a duração total do projeto, mas quantas horas <em>aquele</em> empregado dedica <em>àquele</em> projeto por semana.</li>"
            "<li><code>DataInicio</code> no relacionamento <code>1:1</code> <code>GERENCIA(EMPREGADO, DEPARTAMENTO)</code>: registra quando aquele funcionário começou a chefiar aquele departamento.</li>"
            "</ul>"
            "<p><strong>Regras de migração para o modelo relacional (Elmasri 7.4):</strong></p>"
            "<ul>"
            "<li><strong>Em N:M:</strong> O atributo permanece na tabela associativa criada para o relacionamento (único lugar válido!).</li>"
            "<li><strong>Em 1:N:</strong> O atributo migra obrigatoriamente para o tipo de entidade do <strong>lado N</strong> (pois cada ocorrência do lado N participa de no máximo uma instância do relacionamento).</li>"
            "<li><strong>Em 1:1:</strong> Pode migrar para qualquer uma das duas entidades participantes (dando preferência à de participação total).</li>"
            "</ul>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.9 ATRIBUTOS EM RELACIONAMENTOS E MIGRACAO POR CARDINALIDADE
-- =====================================================================

-- 1) Relacionamento 1:1 GERENCIA tem atributo 'data_inicio':
--    Migra para DEPARTAMENTO (participacao total) junto com gerente_cpf
CREATE TABLE departamento (
    num_depto   INTEGER PRIMARY KEY,
    nome        TEXT NOT NULL,
    gerente_cpf TEXT NOT NULL UNIQUE,
    data_inicio TEXT NOT NULL -- Atributo de GERENCIA!
);

-- 2) Relacionamento 1:N MATRICULA_SE (ALUNO N : 1 CURSO) tem 'data_ingresso':
--    Migra para o lado N (ALUNO), nunca para CURSO!
CREATE TABLE aluno (
    ra            INTEGER PRIMARY KEY,
    nome          TEXT NOT NULL,
    cod_curso     INTEGER NOT NULL,
    data_ingresso TEXT NOT NULL -- Atributo de MATRICULA_SE no lado N
);

-- 3) Relacionamento N:M TRABALHA_EM tem 'horas':
--    Fica obrigatoriamente na tabela do relacionamento
CREATE TABLE trabalha_em (
    cpf_emp  TEXT NOT NULL,
    num_proj INTEGER NOT NULL,
    horas    REAL NOT NULL CHECK (horas > 0),
    PRIMARY KEY (cpf_emp, num_proj)
);""",
        "logicSteps": [
            "Pergunte: 'Esse dado depende de UMA entidade só ou do PAR de entidades combinadas?' Se depender do par, é atributo do relacionamento.",
            "No DER, desenhe a elipse ligada ao losango, nunca às entidades.",
            "No mapeamento: N:M mantém o atributo na tabela associativa; 1:N move para o lado N; 1:1 move para o lado total (ou qualquer um)."
        ],
        "pitfall": (
            "Mover um atributo de relacionamento <code>1:N</code> (como <code>data_inicio</code> ou <code>data_contratacao</code>) para a tabela do lado <code>1</code> (ex.: <code>DEPARTAMENTO</code> em <code>TRABALHA_PARA</code>). "
            "Como um departamento tem N empregados, haveria N datas diferentes para um único registro de departamento!"
        ),
        "memoryDiagram": {
            "caption": "Regra de destino de atributos de relacionamento na conversão MER → Relacional.",
            "cells": [
                {"idx": 0, "addr": "1 : 1", "val": "DataInicio em GERENCIA", "tag": "Vai para o lado Total (ou qualquer lado)"},
                {"idx": 1, "addr": "1 : N", "val": "DataAdmissao em EMPREGA", "tag": "Migra obrigatoriamente para o lado N"},
                {"idx": 2, "addr": "N : M", "val": "Horas em TRABALHA_EM", "tag": "Fica na nova relação associativa"},
                {"idx": 3, "addr": "PROIBIDO", "val": "Mover attr N:M para 1 entidade", "tag": "Causa multivaloração/perda de vínculo"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-9",
                "tabLabel": "Migração de Atributo",
                "badge": "MER · Atributos em R",
                "title": "Por que 'horas' só cabe em TRABALHA_EM (N:M)",
                "desc": "Simule o armazenamento de horas de trabalho entre empregados e projetos.",
                "kind": "1d",
                "codeLines": [
                    "INSERT INTO trabalha_em VALUES ('111', 10, 20.0);",
                    "INSERT INTO trabalha_em VALUES ('111', 20, 12.5);",
                    "INSERT INTO trabalha_em VALUES ('222', 10, 30.0);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"emp": "111", "proj": "10", "horas": "20.0"},
                        "note": "Empregado 111 dedica 20h ao projeto 10.",
                        "cells": [
                            {"idx": 0, "addr": "R1", "label": "(111, 10)", "val": "20.0h", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "R2", "label": "(111, 20)", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "R3", "label": "(222, 10)", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"emp": "111", "proj": "20", "horas": "12.5"},
                        "note": "O mesmo empregado 111 dedica 12.5h ao projeto 20 — impossível guardar isso em EMPREGADO sem multivalorar!",
                        "cells": [
                            {"idx": 0, "addr": "R1", "label": "(111, 10)", "val": "20.0h", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "R2", "label": "(111, 20)", "val": "12.5h", "active": True, "ptrs": ["mesmo emp"]},
                            {"idx": 2, "addr": "R3", "label": "(222, 10)", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"emp": "222", "proj": "10", "horas": "30.0"},
                        "note": "O mesmo projeto 10 recebe 30h de outro empregado (222) — impossível guardar em PROJETO!",
                        "cells": [
                            {"idx": 0, "addr": "R1", "label": "(111, 10)", "val": "20.0h", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "R2", "label": "(111, 20)", "val": "12.5h", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "R3", "label": "(222, 10)", "val": "30.0h", "active": True, "ptrs": ["mesmo proj"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-2-10",
        "num": "2.10",
        "title": "Resolução de Relacionamentos Muitos-para-Muitos (Entidade Associativa)",
        "pdfRef": "Machado Cap. 4 (pp. 86-92) & Cap. 12 (Regra 7, p. 238)",
        "summary": "Aprenda a decompor relacionamentos N:M usando Entidade Associativa (losango envolvido por retângulo no padrão Machado), essencial quando o relacionamento precisa se conectar a outros elementos ou evitar duplicidade.",
        "conceptHtml": (
            "<p>No modelo conceitual de Chen, relacionamentos <code>N:M</code> são naturais e perfeitamente válidos. Contudo, em duas situações críticas precisamos promovê-los a uma <strong>Entidade Associativa</strong> (desenhada por Machado como um <strong>losango dentro de um retângulo</strong>):</p>"
            "<ol>"
            "<li><strong>Quando o relacionamento precisa se relacionar com outra entidade:</strong> No MER clássico, relacionamentos ligam apenas entidades, nunca outros relacionamentos! Por exemplo, se <code>MEDICO (N) — ATENDE — (M) PACIENTE</code> precisa gerar uma <code>RECEITA</code> ou solicitar <code>EXAMES</code>, promovemos <code>ATENDE</code> à entidade associativa <code>CONSULTA</code>.</li>"
            "<li><strong>Na transição para o Projeto Lógico/Relacional:</strong> O modelo relacional não implementa <code>N:M</code> diretamente entre duas tabelas sem criar redundância massiva; portanto, decompõe-se <code>A (N) — R — (M) B</code> em <code>A (1) — (N) R_ASSOC (N) — (1) B</code>.</li>"
            "</ol>"
            "<p><strong>Chave da Entidade Associativa:</strong> Pode ser a combinação das chaves das entidades de origem <code>(pk_A, pk_B)</code> — caso não haja repetição no tempo — ou incluir um atributo discriminador temporal/sequencial (ex.: <code>(crm, cpf_pac, data_hora)</code>) ou uma chave substituta (<code>id_consulta</code>).</p>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.10 ENTIDADE ASSOCIATIVA (RESOLUCAO DE N:M - MACHADO CAP. 4 & 12)
-- =====================================================================
-- Conceitual: MEDICO (N) --- CONSULTA (Associativa) --- (M) PACIENTE
--             e CONSULTA (1) --- GERA --- (N) EXAME_SOLICITADO

CREATE TABLE medico (
    crm  TEXT PRIMARY KEY,
    nome TEXT NOT NULL
);

CREATE TABLE paciente (
    cpf  TEXT PRIMARY KEY,
    nome TEXT NOT NULL
);

-- Entidade Associativa promovida de N:M para dois relacionamentos 1:N:
CREATE TABLE consulta (
    id_consulta INTEGER PRIMARY KEY,
    crm_medico  TEXT NOT NULL,
    cpf_pac     TEXT NOT NULL,
    data_hora   TEXT NOT NULL,
    valor       REAL NOT NULL,
    UNIQUE (crm_medico, cpf_pac, data_hora), -- Evita duplicidade no mesmo instante
    FOREIGN KEY (crm_medico) REFERENCES medico(crm),
    FOREIGN KEY (cpf_pac)    REFERENCES paciente(cpf)
);

-- Agora outra entidade pode se relacionar diretamente com CONSULTA!
CREATE TABLE exame_solicitado (
    id_exame    INTEGER PRIMARY KEY,
    id_consulta INTEGER NOT NULL,
    nome_exame  TEXT NOT NULL,
    FOREIGN KEY (id_consulta) REFERENCES consulta(id_consulta)
);""",
        "logicSteps": [
            "Identifique todo relacionamento N:M no modelo conceitual e verifique se ele possui atributos próprios ou se outra entidade se liga a ele.",
            "Se outro elemento precisa se conectar ao relacionamento N:M, represente-o como Entidade Associativa (losango dentro de retângulo).",
            "Decomponha N:M em dois relacionamentos 1:N apontando das entidades originais para a Entidade Associativa; se a mesma dupla puder se repetir no tempo, inclua data/sequência ou chave própria na PK."
        ],
        "pitfall": (
            "Esquecer que o mesmo médico pode atender o mesmo paciente em datas diferentes! "
            "Se a PK de <code>CONSULTA</code> for apenas <code>(crm_medico, cpf_pac)</code> sem <code>data_hora</code> (ou <code>id_consulta</code>), o paciente nunca poderá retornar ao mesmo médico."
        ),
        "memoryDiagram": {
            "caption": "Decomposição estrutural de A (N) — (M) B na Entidade Associativa R_ASSOC com cardinalidades 1:N.",
            "cells": [
                {"idx": 0, "addr": "ORIGEM A", "val": "MEDICO (1)", "tag": "Um médico realiza N consultas"},
                {"idx": 1, "addr": "ASSOC", "val": "CONSULTA (N, M → PK)", "tag": "Recebe FKs de Médico e Paciente"},
                {"idx": 2, "addr": "ORIGEM B", "val": "PACIENTE (1)", "tag": "Um paciente passa por N consultas"},
                {"idx": 3, "addr": "EXTENSÃO", "val": "CONSULTA (1) — (N) EXAME", "tag": "Agora permite novas ligações!"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-10",
                "tabLabel": "Decomposição N:M",
                "badge": "MER · Associativa",
                "title": "Decompondo N:M e permitindo múltiplas consultas",
                "desc": "Veja como CONSULTA resolve MEDICO×PACIENTE e viabiliza a ligação com EXAME_SOLICITADO.",
                "kind": "1d",
                "codeLines": [
                    "-- MEDICO(CRM1) + PACIENTE(CPF9) -> N:M decomposto em CONSULTA",
                    "INSERT INTO consulta VALUES (1, 'CRM1', 'CPF9', '2026-03-01', 250.0);",
                    "INSERT INTO consulta VALUES (2, 'CRM1', 'CPF9', '2026-04-01', 250.0);",
                    "INSERT INTO exame_solicitado VALUES (10, 2, 'Hemograma');"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"relacao": "N:M -> 1:N + 1:N", "chave": "id_consulta + UNIQUE(crm, cpf, data)"},
                        "note": "Promovemos ATENDE a Entidade Associativa CONSULTA.",
                        "cells": [
                            {"idx": 0, "addr": "C1", "label": "Consulta 1", "val": "Pendente", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "C2", "label": "Consulta 2", "val": "Pendente", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "EX", "label": "Exame 10", "val": "Pendente", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"id_consulta": "1", "crm": "CRM1", "cpf": "CPF9", "data": "2026-03-01"},
                        "note": "Primeira consulta registrada entre CRM1 e CPF9.",
                        "cells": [
                            {"idx": 0, "addr": "C1", "label": "Consulta 1", "val": "CRM1+CPF9 (Mar)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "C2", "label": "Consulta 2", "val": "Pendente", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "EX", "label": "Exame 10", "val": "Pendente", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"id_consulta": "2", "crm": "CRM1", "cpf": "CPF9", "data": "2026-04-01"},
                        "note": "Retorno no mês seguinte aceito sem colisão de chave graças à PK própria + data na UNIQUE.",
                        "cells": [
                            {"idx": 0, "addr": "C1", "label": "Consulta 1", "val": "CRM1+CPF9 (Mar)", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "C2", "label": "Consulta 2", "val": "CRM1+CPF9 (Abr)", "active": True, "ptrs": ["retorno OK"]},
                            {"idx": 2, "addr": "EX", "label": "Exame 10", "val": "Pendente", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"id_exame": "10", "fk_consulta": "2", "exame": "Hemograma"},
                        "note": "EXAME_SOLICITADO referencia diretamente a entidade associativa CONSULTA via FK=2.",
                        "cells": [
                            {"idx": 0, "addr": "C1", "label": "Consulta 1", "val": "CRM1+CPF9 (Mar)", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "C2", "label": "Consulta 2", "val": "CRM1+CPF9 (Abr)", "active": False, "ptrs": ["pai"]},
                            {"idx": 2, "addr": "EX", "label": "Exame 10", "val": "Hemograma -> C2", "state": "modified", "ptrs": ["FK=2"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-2-11",
        "num": "2.11",
        "title": "Tipos de Entidade Fraca (Identificação via Entidade Proprietária)",
        "pdfRef": "Elmasri Cap. 7 (7.5, pp. 163-164); Machado Cap. 4 (p. 93)",
        "summary": "Compreenda o conceito rigoroso de tipo de entidade fraca, entidade proprietária, relacionamento identificador, chave parcial (discriminador) e participação total obrigatória.",
        "conceptHtml": (
            "<p>Tipos de entidade que <strong>não possuem atributos-chave próprios</strong> suficientes para distinguir suas instâncias são chamados de <strong>tipos de entidade fraca</strong> (ou fracos). "
            "Para serem identificados, eles dependem de estarem relacionados a uma entidade específica de outro tipo — chamada de <strong>entidade proprietária</strong> (ou identificadora/forte).</p>"
            "<p><strong>Elementos obrigatórios de uma Entidade Fraca no DER de Chen:</strong></p>"
            "<ul>"
            "<li><strong>Retângulo duplo:</strong> Representa o tipo de entidade fraca (ex.: <code>DEPENDENTE</code>).</li>"
            "<li><strong>Losango duplo:</strong> Representa o <strong>relacionamento identificador</strong> (ex.: <code>DEPENDENTES_DE</code>).</li>"
            "<li><strong>Participação Total (linha dupla):</strong> Uma entidade fraca <em>sempre</em> possui participação total no seu relacionamento identificador, pois não existe sem sua proprietária.</li>"
            "<li><strong>Chave Parcial (Discriminador):</strong> Atributo(s) sublinhado(s) com <strong>linha tracejada</strong> (ex.: <code>Nome_dependente</code>) que distinguem apenas os dependentes de um <em>mesmo</em> empregado.</li>"
            "</ul>"
            "<p>A chave completa da entidade fraca é formada pela <strong>PK da entidade proprietária + Chave Parcial</strong> (ex.: <code>(ecpf, nome_dependente)</code>). "
            "<strong>Nota de Elmasri:</strong> O que diferencia uma entidade fraca de um atributo multivalorado composto é se ela possui relacionamentos próprios ou importância independente no modelo.</p>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.11 ENTIDADE FRACA E RELACIONAMENTO IDENTIFICADOR
-- =====================================================================
-- Entidade Forte (Proprietaria): EMPREGADO (PK: cpf)
-- Entidade Fraca: DEPENDENTE (Chave Parcial: nome_dependente)
-- Chave Primaria da Fraca = PK(EMPREGADO) + Chave Parcial!

CREATE TABLE empregado (
    cpf  TEXT PRIMARY KEY,
    nome TEXT NOT NULL
);

CREATE TABLE dependente (
    ecpf            TEXT NOT NULL,
    nome_dependente TEXT NOT NULL, -- Chave parcial (sublinhado tracejado)
    sexo            TEXT,
    data_nasc       TEXT,
    parentesco      TEXT NOT NULL,
    PRIMARY KEY (ecpf, nome_dependente),
    FOREIGN KEY (ecpf) REFERENCES empregado(cpf) ON DELETE CASCADE
);

-- Exemplo: Dois empregados distintos podem ter dependentes chamados 'Lucas'!
INSERT INTO empregado VALUES ('111', 'Ana'), ('222', 'Bruno');
INSERT INTO dependente VALUES
    ('111', 'Lucas', 'M', '2018-05-10', 'Filho'),
    ('222', 'Lucas', 'M', '2020-09-14', 'Filho');""",
        "logicSteps": [
            "Verifique se o candidato a entidade não possui identificador global próprio e só existe vinculado a uma entidade dona.",
            "Desenhe retângulo duplo para a entidade fraca, losango duplo para o relacionamento identificador e linha dupla (participação total) ligando a entidade fraca ao losango.",
            "Sublinhe a chave parcial com linha tracejada no DER e, no SQL, forme a PK composta (fk_proprietaria, chave_parcial) com ON DELETE CASCADE."
        ],
        "pitfall": (
            "Achar que toda entidade com <strong>chave composta</strong> é entidade fraca, ou que entidade fraca pode ter <strong>participação parcial</strong> (linha simples) no relacionamento identificador. "
            "Toda entidade fraca tem participação total obrigatória no seu relacionamento identificador, enquanto entidades fortes também podem ter chaves compostas (como <code>VEICULO(estado, placa)</code>)."
        ),
        "memoryDiagram": {
            "caption": "Anatomia da Entidade Fraca DEPENDENTE vinculada à proprietária EMPREGADO.",
            "cells": [
                {"idx": 0, "addr": "PROPRIET.", "val": "EMPREGADO [retângulo simples]", "tag": "Fornece PK (cpf)"},
                {"idx": 1, "addr": "REL. IDENT.", "val": "DEPENDENTES_DE [losango duplo]", "tag": "Liga forte à fraca"},
                {"idx": 2, "addr": "FRACA", "val": "DEPENDENTE [retângulo duplo]", "tag": "Participação TOTAL obrigatória"},
                {"idx": 3, "addr": "CHAVE", "val": "PK = (ecpf, nome_dependente)", "tag": "PK forte + Chave parcial tracejada"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-11",
                "tabLabel": "Entidade Fraca",
                "badge": "MER · Fraca",
                "title": "Identificação composta e cascata na entidade fraca DEPENDENTE",
                "desc": "Veja como duas instâncias com o mesmo nome parcial são distinguidas pela proprietária e removidas em cascata.",
                "kind": "1d",
                "codeLines": [
                    "INSERT INTO dependente VALUES ('111', 'Lucas', ...);",
                    "INSERT INTO dependente VALUES ('222', 'Lucas', ...);",
                    "DELETE FROM empregado WHERE cpf = '111';"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"proprietaria": "111 (Ana)", "parcial": "Lucas", "pk_completa": "('111', 'Lucas')"},
                        "note": "('111', 'Lucas') entra na tabela DEPENDENTE usando a PK da proprietária 111.",
                        "cells": [
                            {"idx": 0, "addr": "D1", "label": "('111','Lucas')", "val": "Filho de Ana", "active": True, "ptrs": ["ecpf=111"]},
                            {"idx": 1, "addr": "D2", "label": "('222','Lucas')", "val": "VAZIO", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"proprietaria": "222 (Bruno)", "parcial": "Lucas", "pk_completa": "('222', 'Lucas')"},
                        "note": "Chave parcial repetida ('Lucas') é perfeitamente válida porque a proprietária é outra ('222').",
                        "cells": [
                            {"idx": 0, "addr": "D1", "label": "('111','Lucas')", "val": "Filho de Ana", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "D2", "label": "('222','Lucas')", "val": "Filho de Bruno", "active": True, "ptrs": ["ecpf=222"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"acao": "DELETE empregado 111", "efeito": "ON DELETE CASCADE"},
                        "note": "Como DEPENDENTE tem dependência de existência de EMPREGADO, excluir '111' remove ('111', 'Lucas') em cascata!",
                        "cells": [
                            {"idx": 0, "addr": "D1", "label": "('111','Lucas')", "val": "REMOVIDO", "state": "eof", "ptrs": ["cascata"]},
                            {"idx": 1, "addr": "D2", "label": "('222','Lucas')", "val": "Filho de Bruno", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-2-12",
        "num": "2.12",
        "title": "Notações de Diagramas ER: Chen vs. Pé-de-Galinha vs. Min-Max",
        "pdfRef": "Elmasri Cap. 7 (7.7, pp. 165-167); Machado Cap. 4 (pp. 68-85)",
        "summary": "Compare as três principais notações de diagramas ER cobradas em provas e ferramentas CASE: Chen clássica, Estrutural (min, max) e Pé-de-Galinha (Crow's Foot / Engenharia da Informação).",
        "conceptHtml": (
            "<p>Embora os conceitos do MER sejam universais, diferentes livros e ferramentas CASE (como brModelo, MySQL Workbench, Astah) adotam notações visuais distintas:</p>"
            "<ul>"
            "<li><strong>1. Notação Chen Clássica (Elmasri Figs. 7.9–7.14):</strong> Entidades em retângulos, atributos em elipses (listados ao redor), relacionamentos em losangos, participação total com linha dupla e razão de cardinalidade (<code>1</code>, <code>N</code>, <code>M</code>) próxima às pontas da aresta.</li>"
            "<li><strong>2. Notação Estrutural <code>(min, max)</code> (Elmasri Fig. 7.15):</strong> Mantém os retângulos/losangos, mas substitui linhas duplas e <code>1:N</code> por pares <code>(min, max)</code> colocados <em>junto da entidade participante</em> (lado oposto ao da notação <code>1:N</code>!).</li>"
            "<li><strong>3. Notação Pé-de-Galinha / Crow's Foot (Engenharia da Informação / Martin):</strong> Não usa losangos nem elipses — entidades são caixas com atributos listados dentro (similar a tabelas), e cada extremidade da linha exibe <strong>dois símbolos</strong> de cardinalidade (leitura no mesmo lado da razão <code>1:N</code>, ou seja, quantos de B se ligam a 1 de A):</li>"
            "</ul>"
            "<p>No Pé-de-Galinha, o símbolo interno indica o mínimo (<code>O</code> = 0 opcional; <code>|</code> = 1 obrigatório) e o externo junto à caixa indica o máximo (<code>|</code> = um; <code>∈</code> pé-de-galinha = muitos). Assim temos os 4 padrões: <code>||</code> (exatamente um / 1..1), <code>O|</code> (zero ou um / 0..1), <code>|<</code> (um ou muitos / 1..N) e <code>O<</code> (zero ou muitos / 0..N).</p>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.12 EQUIVALENCIA ENTRE NOTACOES ER: CHEN vs (min, max) vs CROW'S FOOT
-- =====================================================================
-- Cenario: DEPARTAMENTO (1) --- emprega --- (N) EMPREGADO
--   Regra 1: Todo empregado trabalha em exatamente 1 departamento.
--   Regra 2: Um departamento pode ter 0 ou N empregados.
--
-- [1] Chen classica:
--     DEPARTAMENTO ----(1)---- <EMPREGA> ====(N)==== EMPREGADO
--     (linha dupla no lado de EMPREGADO = participacao total)
--
-- [2] Notacao (min, max) de Elmasri (colocada junto a propria entidade):
--     DEPARTAMENTO (0,N) ---- <EMPREGA> ---- (1,1) EMPREGADO
--
-- [3] Pe-de-Galinha / Crow's Foot (lado da entidade oposta a origem):
--     DEPARTAMENTO ||------------------O< EMPREGADO
--     ('||' junto a Depto = exatamente 1 Depto para cada Emp)
--     ('O<' junto a Emp   = zero ou muitos Emps para cada Depto)""",
        "logicSteps": [
            "Identifique qual notação a questão ou ferramenta utiliza antes de ler os números/símbolos na extremidade da linha.",
            "Lembre que Pé-de-Galinha e UML colocam a multiplicidade na extremidade oposta à entidade de origem (mesma posição da razão 1:N), enquanto o (min, max) de Elmasri coloca junto à entidade participante.",
            "No Pé-de-Galinha, decodifique sempre do centro para a borda: símbolo interno = mínimo (O ou |) e símbolo junto à caixa = máximo (| ou <)."
        ],
        "pitfall": (
            "Misturar a regra de posicionamento do <code>(min, max)</code> de Elmasri com a do Pé-de-Galinha: em <code>DEPARTAMENTO ||——O&lt; EMPREGADO</code>, o pé-de-galinha fica junto a <code>EMPREGADO</code> (onde também ficaria o <code>N</code> de Chen), jamais junto a <code>DEPARTAMENTO</code>!"
        ),
        "memoryDiagram": {
            "caption": "Tabela de tradução direta dos 4 padrões de Pé-de-Galinha (Crow's Foot).",
            "cells": [
                {"idx": 0, "addr": "||", "val": "Exatamente um (1..1)", "tag": "Mín=1 (|), Máx=1 (|)"},
                {"idx": 1, "addr": "O|", "val": "Zero ou um (0..1)", "tag": "Mín=0 (O), Máx=1 (|)"},
                {"idx": 2, "addr": "|<", "val": "Um ou muitos (1..N)", "tag": "Mín=1 (|), Máx=N (<)"},
                {"idx": 3, "addr": "O<", "val": "Zero ou muitos (0..N)", "tag": "Mín=0 (O), Máx=N (<)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-12",
                "tabLabel": "Tradução de Notações",
                "badge": "MER · Notações",
                "title": "Lendo o mesmo vínculo nas três notações ER",
                "desc": "Acompanhe como CLIENTE (0..N PEDIDOS) e PEDIDO (1..1 CLIENTE) mudam de posição visual.",
                "kind": "1d",
                "codeLines": [
                    "-- Regra: Cliente faz 0..N pedidos; Pedido pertence a 1..1 cliente",
                    "-- Chen:        CLIENTE -(1)- <FAZ> =(N)= PEDIDO",
                    "-- (min, max):  CLIENTE (0,N) - <FAZ> - (1,1) PEDIDO",
                    "-- Pe-Galinha:  CLIENTE ||----------O< PEDIDO"
                ],
                "steps": [
                    {
                        "line": 1,
                        "vars": {"notacao": "Chen Clássica", "lado_cliente": "1 (linha simples)", "lado_pedido": "N (linha dupla)"},
                        "note": "Chen mostra razão máxima (1:N) e participação total com linha dupla no lado de PEDIDO.",
                        "cells": [
                            {"idx": 0, "addr": "N1", "label": "Chen", "val": "1 — <FAZ> = N", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "N2", "label": "(min,max)", "val": "-", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "N3", "label": "Crow's Foot", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"notacao": "(min, max) Elmasri", "junto_cliente": "(0, N)", "junto_pedido": "(1, 1)"},
                        "note": "Em (min, max), (0, N) fica junto a CLIENTE porque UM cliente participa de 0 a N vezes.",
                        "cells": [
                            {"idx": 0, "addr": "N1", "label": "Chen", "val": "1 — <FAZ> = N", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "N2", "label": "(min,max)", "val": "(0,N) — (1,1)", "active": True, "ptrs": ["lado inverso"]},
                            {"idx": 2, "addr": "N3", "label": "Crow's Foot", "val": "-", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"notacao": "Pé-de-Galinha", "junto_cliente": "|| (1..1)", "junto_pedido": "O< (0..N)"},
                        "note": "No Pé-de-Galinha, 'O<' fica junto a PEDIDO (cada cliente tem 0..N pedidos) e '||' fica junto a CLIENTE.",
                        "cells": [
                            {"idx": 0, "addr": "N1", "label": "Chen", "val": "1 — <FAZ> = N", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "N2", "label": "(min,max)", "val": "(0,N) — (1,1)", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "N3", "label": "Crow's Foot", "val": "|| —— O<", "active": True, "ptrs": ["CASE / SQL"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-2-13",
        "num": "2.13",
        "title": "Diagramas de Classes UML como Alternativa Conceitual ao MER",
        "pdfRef": "Elmasri Cap. 7 (7.8, pp. 167-170) & Cap. 10 (10.3, pp. 238-244)",
        "summary": "Entenda a equivalência entre construtores do MER e Diagramas de Classes UML (classes, associações, multiplicidade, classes de associação, agregação e composição).",
        "conceptHtml": (
            "<p>A <strong>UML (Unified Modeling Language)</strong> oferece o <strong>Diagrama de Classes</strong>, amplamente usado em Engenharia de Software e também como notação alternativa de modelagem conceitual de dados (Elmasri Seção 7.8):</p>"
            "<ul>"
            "<li><strong>Tipo de Entidade → Classe:</strong> Caixa com três compartimentos: <em>nome</em>, <em>atributos</em> e <em>operações</em> (métodos — ausentes no MER puro).</li>"
            "<li><strong>Relacionamento → Associação:</strong> Linha entre classes com nomes de papel e <strong>multiplicidade <code>min..max</code></strong> (onde <code>*</code> representa <code>N</code> e <code>0..*</code> equivale a <code>*</code>).</li>"
            "<li><strong>Atenção à posição da multiplicidade UML:</strong> Diferentemente do <code>(min, max)</code> do livro de Elmasri, a multiplicidade UML é colocada na <strong>extremidade oposta</strong> (igual à razão <code>1:N</code> de Chen): na ponta junto a <code>EMPREGADO</code> escrevemos <code>1..*</code> (quantos empregados por departamento), e junto a <code>DEPARTAMENTO</code> escrevemos <code>1..1</code> (ou <code>1</code>).</li>"
            "<li><strong>Atributos de Relacionamento N:M → Classe de Associação:</strong> Conectada por linha tracejada à linha de associação (ex.: <code>TRABALHA_EM</code> com atributo <code>Horas</code>).</li>"
            "<li><strong>Entidade Fraca → Composição (losango preenchido ◆):</strong> Indica propriedade exclusiva e ciclo de vida dependente (ex.: <code>EMPREGADO ◆—— DEPENDENTE</code>), mais forte que a agregação compartilhada (losango vazio ◇).</li>"
            "</ul>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.13 CORRESPONDENCIA UML (DIAGRAMA DE CLASSES) <-> MER <-> SQL
-- =====================================================================
-- UML:
--   Departamento [1] --------<TrabalhaPara>-------- [1..*] Empregado
--   Empregado [0..*] --------<TrabalhaEm>---------- [0..*] Projeto
--                             : (Classe Associativa: horas)
--   Empregado [1] <>---(composicao preta)--- [0..*] Dependente

-- Traducao da Composicao UML (equivalente a Entidade Fraca):
CREATE TABLE departamento (
    numero INTEGER PRIMARY KEY,
    nome   TEXT NOT NULL
);

CREATE TABLE empregado (
    cpf       TEXT PRIMARY KEY,
    nome      TEXT NOT NULL,
    num_depto INTEGER NOT NULL, -- Multiplicidade '1' no lado Departamento
    FOREIGN KEY (num_depto) REFERENCES departamento(numero)
);

CREATE TABLE dependente (
    ecpf TEXT NOT NULL,
    nome TEXT NOT NULL,
    PRIMARY KEY (ecpf, nome),
    -- Composicao UML implica ON DELETE CASCADE:
    FOREIGN KEY (ecpf) REFERENCES empregado(cpf) ON DELETE CASCADE
);""",
        "logicSteps": [
            "Mapeie cada tipo de entidade do MER para uma Classe UML com seus atributos (e atributos compostos como tipos estruturados ou classes).",
            "Converta relacionamentos em Associações UML invertendo a posição do (min, max) de Elmasri para min..max no estilo multiplicidade UML.",
            "Represente atributos de relacionamentos N:M com Classe de Associação (linha tracejada) e Entidades Fracas com Composição (losango preto ◆)."
        ],
        "pitfall": (
            "Confundir <strong>Agregação</strong> (losango branco ◇: todo/parte sem dependência de vida, como Time ◇— Jogador) com <strong>Composição</strong> (losango preto ◆: dependência de vida estrita, equivalente à Entidade Fraca e <code>ON DELETE CASCADE</code>)."
        ),
        "memoryDiagram": {
            "caption": "Dicionário de tradução entre os construtores conceituais MER (Chen) e Diagrama de Classes UML.",
            "cells": [
                {"idx": 0, "addr": "ENTIDADE", "val": "Classe (3 compartimentos)", "tag": "Nome | Atributos | Operações"},
                {"idx": 1, "addr": "REL. N:M", "val": "Associação + Classe Associativa", "tag": "Linha tracejada p/ atributos (Horas)"},
                {"idx": 2, "addr": "FRACA", "val": "Composição ◆ (losango cheio)", "tag": "Ciclo de vida dependente (CASCADE)"},
                {"idx": 3, "addr": "MULTIP.", "val": "min..max no lado oposto", "tag": "Oposto ao (min,max) de Elmasri!"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-13",
                "tabLabel": "MER ↔ UML",
                "badge": "MER · UML",
                "title": "Conversão de construtores do MER para UML",
                "desc": "Observe a correspondência direta entre o esquema EMPRESA em MER e UML.",
                "kind": "1d",
                "codeLines": [
                    "MER: EMPREGADO (1,1) -- TRABALHA_PARA -- (1,N) DEPARTAMENTO",
                    "UML: Departamento [1] -- TrabalhaPara -- [1..*] Empregado",
                    "UML: Empregado [*] -- [*] Projeto  +  [ClasseAssoc: TrabalhaEm{horas}]",
                    "UML: Empregado [1] <>--(preto)-- [0..*] Dependente"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"notacao": "MER (min,max)", "junto_Emp": "(1,1)", "junto_Depto": "(1,N)"},
                        "note": "No MER de Elmasri, (1,1) fica junto a EMPREGADO.",
                        "cells": [
                            {"idx": 0, "addr": "M1", "label": "TrabalhaPara", "val": "(1,1) Emp | (1,N) Depto", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "M2", "label": "TrabalhaEm", "val": "Losango + Horas", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "M3", "label": "Dependente", "val": "Retângulo duplo", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"notacao": "UML", "junto_Depto": "1", "junto_Emp": "1..*"},
                        "note": "Na UML, as multiplicidades trocam de lado: '1' fica junto a Departamento e '1..*' junto a Empregado!",
                        "cells": [
                            {"idx": 0, "addr": "M1", "label": "TrabalhaPara", "val": "[1] Depto — [1..*] Emp", "state": "modified", "ptrs": ["trocou lado"]},
                            {"idx": 1, "addr": "M2", "label": "TrabalhaEm", "val": "Losango + Horas", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "M3", "label": "Dependente", "val": "Retângulo duplo", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"classe_assoc": "TrabalhaEm", "atributo": "horas", "ligacao": "Tracejada"},
                        "note": "O atributo de relacionamento 'horas' vira uma Classe de Associação ligada por linha tracejada.",
                        "cells": [
                            {"idx": 0, "addr": "M1", "label": "TrabalhaPara", "val": "[1] Depto — [1..*] Emp", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "M2", "label": "TrabalhaEm", "val": "Classe Associativa", "active": True, "ptrs": ["tracejada"]},
                            {"idx": 2, "addr": "M3", "label": "Dependente", "val": "Retângulo duplo", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"composicao": "Losango preenchido ◆", "semantica": "Existência dependente"},
                        "note": "A entidade fraca DEPENDENTE torna-se parte de uma Composição UML com Empregado.",
                        "cells": [
                            {"idx": 0, "addr": "M1", "label": "TrabalhaPara", "val": "[1] Depto — [1..*] Emp", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "M2", "label": "TrabalhaEm", "val": "Classe Associativa", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "M3", "label": "Dependente", "val": "Composição ◆", "active": True, "ptrs": ["fraca"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-2-14",
        "num": "2.14",
        "title": "Estudo de Caso Completo: Banco de Dados EMPRESA (Elmasri)",
        "pdfRef": "Elmasri Cap. 7 (7.6, pp. 164-165)",
        "summary": "Integre todos os conceitos do MER analisando o clássico estudo de caso EMPRESA de Elmasri & Navathe: 4 tipos de entidade, 5 relacionamentos, chaves candidatas, atributos compostos/multivalorados/derivados e entidade fraca.",
        "conceptHtml": (
            "<p>O estudo de caso <strong>EMPRESA</strong> (Elmasri Cap. 7, Seção 7.6, Fig. 7.2) é a referência principal de provas e trabalhos práticos em Banco de Dados. Ele reúne praticamente todos os construtores do MER clássico:</p>"
            "<ul>"
            "<li><strong>EMPREGADO (Forte):</strong> Chave <code>CPF</code>; atributo composto <code>Nome(PNome, InicialMeio, UNome)</code>; atributos simples <code>Endereco</code>, <code>Salario</code>, <code>Sexo</code>, <code>DataNasc</code>.</li>"
            "<li><strong>DEPARTAMENTO (Forte):</strong> Duas chaves candidatas independentes (<code>Nome</code> e <code>Numero</code>); atributo multivalorado <code>{Localizacoes}</code>; atributo derivado <code>NumeroEmpregados</code>.</li>"
            "<li><strong>PROJETO (Forte):</strong> Duas chaves candidatas (<code>Nome</code> e <code>Numero</code>); atributo simples <code>Localizacao</code>.</li>"
            "<li><strong>DEPENDENTE (Fraca):</strong> Chave parcial <code>NomeDependente</code>; ligada a <code>EMPREGADO</code> pelo relacionamento identificador <code>DEPENDENTES_DE</code> (1:N, participação total).</li>"
            "</ul>"
            "<p><strong>Os 5 Relacionamentos da EMPRESA:</strong> <code>TRABALHA_PARA</code> (N:1, ambos totais), <code>GERENCIA</code> (1:1, total de Depto, parcial de Emp, atributo <code>DataInicio</code>), <code>CONTROLA</code> (1:N, total de Projeto, parcial de Depto), <code>TRABALHA_EM</code> (N:M, ambos totais, atributo <code>Horas</code>) e <code>SUPERVISIONA</code> (1:N recursivo em <code>EMPREGADO</code> com papéis <code>supervisor</code>/<code>supervisionado</code>, ambos parciais).</p>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.14 ESTUDO DE CASO COMPLETO: BANCO DE DADOS EMPRESA (ELMASRI)
-- =====================================================================
PRAGMA foreign_keys = ON;

CREATE TABLE departamento (
    dnumero     INTEGER PRIMARY KEY,
    dnome       TEXT NOT NULL UNIQUE, -- Segunda chave candidata
    cpf_gerente TEXT UNIQUE,          -- GERENCIA (1:1)
    data_inicio TEXT                  -- Atributo de GERENCIA
);

CREATE TABLE depto_localizacoes (     -- Atributo multivalorado {Localizacoes}
    dnumero INTEGER NOT NULL,
    dlocal  TEXT NOT NULL,
    PRIMARY KEY (dnumero, dlocal),
    FOREIGN KEY (dnumero) REFERENCES departamento(dnumero)
);

CREATE TABLE empregado (
    cpf            TEXT PRIMARY KEY,
    pnome          TEXT NOT NULL,     -- Composto: Nome
    minicial       TEXT,
    unome          TEXT NOT NULL,
    datanasc       TEXT,
    endereco       TEXT,
    sexo           TEXT,
    salario        REAL NOT NULL,
    cpf_supervisor TEXT,              -- SUPERVISIONA (1:N recursivo)
    dnr            INTEGER NOT NULL,  -- TRABALHA_PARA (N:1, total)
    FOREIGN KEY (cpf_supervisor) REFERENCES empregado(cpf),
    FOREIGN KEY (dnr) REFERENCES departamento(dnumero)
);

CREATE TABLE projeto (
    pnumero INTEGER PRIMARY KEY,
    pnome   TEXT NOT NULL UNIQUE,
    plocal  TEXT NOT NULL,
    dnum    INTEGER NOT NULL,         -- CONTROLA (1:N, total de PROJETO)
    FOREIGN KEY (dnum) REFERENCES departamento(dnumero)
);

CREATE TABLE trabalha_em (            -- N:M com atributo 'horas'
    ecpf  TEXT NOT NULL,
    pno   INTEGER NOT NULL,
    horas REAL NOT NULL,
    PRIMARY KEY (ecpf, pno),
    FOREIGN KEY (ecpf) REFERENCES empregado(cpf),
    FOREIGN KEY (pno)  REFERENCES projeto(pnumero)
);

CREATE TABLE dependente (             -- Entidade Fraca (DEPENDENTES_DE)
    ecpf            TEXT NOT NULL,
    nome_dependente TEXT NOT NULL,
    sexo            TEXT,
    datanasc        TEXT,
    parentesco      TEXT NOT NULL,
    PRIMARY KEY (ecpf, nome_dependente),
    FOREIGN KEY (ecpf) REFERENCES empregado(cpf) ON DELETE CASCADE
);""",
        "logicSteps": [
            "Mapeie as 4 entidades distinguindo fortes (EMPREGADO, DEPARTAMENTO, PROJETO) da fraca (DEPENDENTE).",
            "Verifique cada um dos 5 relacionamentos: 2 estão entre EMPREGADO e DEPARTAMENTO (TRABALHA_PARA N:1 e GERENCIA 1:1), 1 recursivo (SUPERVISIONA), 1 com PROJETO (CONTROLA 1:N) e 1 N:M (TRABALHA_EM).",
            "Note que EMPREGADO e DEPARTAMENTO têm DOIS relacionamentos distintos entre si com semânticas e cardinalidades completamente diferentes (N:1 vs 1:1)!"
        ],
        "pitfall": (
            "Achar que não podem existir dois relacionamentos distintos entre os mesmos dois tipos de entidade (<code>EMPREGADO</code> e <code>DEPARTAMENTO</code>): "
            "<code>TRABALHA_PARA</code> (<code>N:1</code>, onde o empregado trabalha) é totalmente independente de <code>GERENCIA</code> (<code>1:1</code>, qual departamento ele chefia)."
        ),
        "memoryDiagram": {
            "caption": "Mapa completo dos 5 relacionamentos do esquema EMPRESA de Elmasri.",
            "cells": [
                {"idx": 0, "addr": "REL 1", "val": "TRABALHA_PARA (N:1, Total/Total)", "tag": "Emp (1,1) — Depto (1,N)"},
                {"idx": 1, "addr": "REL 2", "val": "GERENCIA (1:1, +DataInicio)", "tag": "Emp (0,1) — Depto (1,1)"},
                {"idx": 2, "addr": "REL 3", "val": "CONTROLA (1:N, Depto→Proj)", "tag": "Depto (0,N) — Proj (1,1)"},
                {"idx": 3, "addr": "REL 4", "val": "TRABALHA_EM (N:M, +Horas)", "tag": "Emp (1,N) — Proj (1,N)"},
                {"idx": 4, "addr": "REL 5", "val": "SUPERVISIONA (1:N recursivo)", "tag": "Supervisor (0,N) — Superv. (0,1)"},
                {"idx": 5, "addr": "FRACA", "val": "DEPENDENTES_DE (1:N ident.)", "tag": "Emp (0,N) — Dependente (1,1)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-14",
                "tabLabel": "Esquema EMPRESA",
                "badge": "MER · Caso EMPRESA",
                "title": "Rastreando as 6 tabelas derivadas do DER EMPRESA",
                "desc": "Veja como cada construtor do DER de Elmasri se materializa no esquema relacional EMPRESA.",
                "kind": "1d",
                "codeLines": [
                    "1. Entidades Fortes -> departamento, empregado, projeto",
                    "2. Multivalorado {Localizacoes} -> depto_localizacoes",
                    "3. Relacionamento N:M (+Horas) -> trabalha_em",
                    "4. Entidade Fraca -> dependente(ecpf, nome_dependente)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"fortes": "3 tabelas", "pks": "dnumero, cpf, pnumero"},
                        "note": "As três entidades fortes recebem tabelas próprias com suas chaves primárias simples e candidatas UNIQUE.",
                        "cells": [
                            {"idx": 0, "addr": "T1", "label": "departamento", "val": "PK dnumero", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "T2", "label": "empregado", "val": "PK cpf", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "T3", "label": "projeto", "val": "PK pnumero", "active": True, "ptrs": []},
                            {"idx": 3, "addr": "AUX", "label": "Derivadas", "val": "Pendentes", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"multivalorado": "depto_localizacoes", "pk": "(dnumero, dlocal)"},
                        "note": "O atributo multivalorado {Localizacoes} gera tabela própria para manter atomicidade.",
                        "cells": [
                            {"idx": 0, "addr": "T1", "label": "departamento", "val": "PK dnumero", "active": False, "ptrs": ["FK"]},
                            {"idx": 1, "addr": "T2", "label": "empregado", "val": "PK cpf", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "T3", "label": "projeto", "val": "PK pnumero", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "AUX", "label": "depto_localizacoes", "val": "(dnumero, dlocal)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"associativa": "trabalha_em", "pk": "(ecpf, pno)", "atributo": "horas"},
                        "note": "TRABALHA_EM resolve o N:M entre empregado e projeto carregando o atributo horas.",
                        "cells": [
                            {"idx": 0, "addr": "T1", "label": "departamento", "val": "PK dnumero", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "T2", "label": "empregado", "val": "PK cpf", "active": False, "ptrs": ["ecpf"]},
                            {"idx": 2, "addr": "T3", "label": "projeto", "val": "PK pnumero", "active": False, "ptrs": ["pno"]},
                            {"idx": 3, "addr": "AUX", "label": "trabalha_em", "val": "(ecpf,pno,horas)", "state": "modified", "ptrs": []}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"fraca": "dependente", "pk": "(ecpf, nome_dependente)", "regra": "CASCADE"},
                        "note": "DEPENDENTE forma sua PK combinando a FK da proprietária (ecpf) com sua chave parcial (nome_dependente).",
                        "cells": [
                            {"idx": 0, "addr": "T1", "label": "departamento", "val": "PK dnumero", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "T2", "label": "empregado", "val": "PK cpf", "active": False, "ptrs": ["dona"]},
                            {"idx": 2, "addr": "T3", "label": "projeto", "val": "PK pnumero", "active": False, "ptrs": []},
                            {"idx": 3, "addr": "AUX", "label": "dependente", "val": "(ecpf, nome_dep)", "active": True, "ptrs": ["fraca"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-2-15",
        "num": "2.15",
        "title": "Metodologia Prática: Como Identificar Entidades, Relacionamentos e Evitar Armadilhas",
        "pdfRef": "Machado Cap. 4 (pp. 93-99) & Cap. 5 (pp. 109-122)",
        "summary": "Aplique heurísticas práticas de engenharia de requisitos para extrair entidades, atributos e relacionamentos de textos reais e evite armadilhas clássicas (Fan Trap, Chasm Trap, ciclos redundantes e falsas entidades).",
        "conceptHtml": (
            "<p>Modelar um minimundo a partir de entrevistas e documentos exige critério metodológico (Machado Cap. 4 e 5) para não inflar o diagrama com tabelas inúteis nem perder restrições:</p>"
            "<ul>"
            "<li><strong>Heurística Gramatical:</strong> <em>Substantivos</em> concretos ou abstratos com atributos próprios e múltiplas ocorrências tendem a ser <strong>Entidades</strong>; <em>substantivos dependentes</em> que descrevem características atômicas viram <strong>Atributos</strong>; <em>verbos</em> transitivos indicam <strong>Relacionamentos</strong>.</li>"
            "<li><strong>Critério Entidade vs. Atributo:</strong> Promova um conceito a Entidade (em vez de atributo) se ele tiver <em>atributos próprios</em>, for <em>compartilhado/padronizado</em> com lista controlada (ex.: <code>CATEGORIA</code> ou <code>CIDADE</code>), ou precisar se relacionar com outras entidades.</li>"
            "<li><strong>Armadilha 1 — Fan Trap (Armadilha de Leque):</strong> Ocorre quando duas relações <code>1:N</code> partem da mesma entidade (ex.: <code>DIVISAO (1) — (N) DEPARTAMENTO</code> e <code>DIVISAO (1) — (N) EMPREGADO</code>): é impossível saber em qual departamento o empregado trabalha se o vínculo direto faltar!</li>"
            "<li><strong>Armadilha 2 — Chasm Trap (Armadilha de Abismo):</strong> Ocorre quando uma cadeia de relacionamentos tem participação <strong>parcial</strong> (<code>0..N</code>), desconectando ocorrências que deveriam ser rastreáveis no caminho.</li>"
            "<li><strong>Armadilha 3 — Relacionamento Transitivo Redundante:</strong> Criar um atalho <code>DIRETORIA — EMPREGADO</code> quando já existe <code>DIRETORIA (1) — (N) SETOR (1) — (N) EMPREGADO</code> sem semântica adicional.</li>"
            "</ul>"
        ),
        "language": "sql",
        "code": """-- =====================================================================
-- 2.15 ARMADILHAS DE MODELAGEM (FAN TRAP vs. ESQUEMA CORRIGIDO)
-- =====================================================================

-- [ERRADO - FAN TRAP]:
--   DIVISAO (1) --- (N) DEPARTAMENTO
--   DIVISAO (1) --- (N) EMPREGADO
-- Problema: dado um empregado, sabemos sua DIVISAO, mas nao sabemos seu DEPARTAMENTO!
/*
CREATE TABLE empregado_errado (
    cpf        TEXT PRIMARY KEY,
    id_divisao INTEGER NOT NULL -- Perdeu o vinculo com departamento!
);
*/

-- [CORRETO - CADEIA SEM FAN TRAP]:
--   DIVISAO (1) --- (N) DEPARTAMENTO (1) --- (N) EMPREGADO
CREATE TABLE divisao (
    id_divisao INTEGER PRIMARY KEY,
    nome       TEXT NOT NULL
);

CREATE TABLE departamento (
    id_depto   INTEGER PRIMARY KEY,
    nome       TEXT NOT NULL,
    id_divisao INTEGER NOT NULL,
    FOREIGN KEY (id_divisao) REFERENCES divisao(id_divisao)
);

CREATE TABLE empregado (
    cpf      TEXT PRIMARY KEY,
    nome     TEXT NOT NULL,
    id_depto INTEGER NOT NULL, -- Via departamento chegamos na divisao sem ambiguidade!
    FOREIGN KEY (id_depto) REFERENCES departamento(id_depto)
);""",
        "logicSteps": [
            "Liste os substantivos do texto e elimine sinônimos, métricas agregadas de relatório (faturamento total) e atores externos fora do escopo (ex.: o próprio sistema).",
            "Decida para cada item se é Entidade (tem identidade e atributos próprios) ou Atributo (descreve apenas um valor de outra entidade).",
            "Audite cada par de relações 1:N partindo de um mesmo nó para detectar Fan Traps e cada participação opcional em cadeias para detectar Chasm Traps."
        ],
        "pitfall": (
            "Transformar telas, relatórios ou botões do sistema (ex.: <code>TelaLogin</code>, <code>RelatorioMensal</code>) ou o nome único da organização contratante (<code>EmpresaXYZ</code>) em entidades no MER. "
            "Relatórios são <em>consultas (saídas)</em> geradas a partir das entidades reais do domínio."
        ),
        "memoryDiagram": {
            "caption": "Checklist de auditoria para validar a qualidade de um Diagrama Entidade-Relacionamento.",
            "cells": [
                {"idx": 0, "addr": "SUBSTANTIVO", "val": "Tem atributos/ocorrências?", "tag": "Sim → Entidade | Não → Atributo"},
                {"idx": 1, "addr": "FAN TRAP", "val": "1:N ← X → 1:N", "tag": "Risco de perder vínculo entre folhas"},
                {"idx": 2, "addr": "CHASM TRAP", "val": "Caminho com min=0", "tag": "Entidades ficam ilhadas sem rota"},
                {"idx": 3, "addr": "REDUNDÂNCIA", "val": "Atalho transitivo", "tag": "Remover se derivável por JOIN"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-2-15",
                "tabLabel": "Auditoria Fan Trap",
                "badge": "MER · Armadilhas",
                "title": "Resolvendo uma Fan Trap no modelo conceitual",
                "desc": "Veja como a reestruturação das arestas elimina a ambiguidade entre Divisão, Departamento e Empregado.",
                "kind": "1d",
                "codeLines": [
                    "-- Problema: Depto(D1,D2) ∈ Divisao(1); Emp(E1,E2) ∈ Divisao(1)",
                    "-- Pergunta: E1 trabalha em D1 ou D2? -> INDETERMINADO (Fan Trap!)",
                    "-- Correcao: Divisao(1) -> Depto(D1,D2) -> Emp(E1 ∈ D1, E2 ∈ D2)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"modelo": "Fan Trap", "divisao_1": "D1, D2 e E1, E2", "ambiguidade": "Alta"},
                        "note": "Ambos os conjuntos ligam-se apenas ao nó central Divisão.",
                        "cells": [
                            {"idx": 0, "addr": "DIV", "label": "Divisão 1", "val": "Liga D1,D2 & E1,E2", "state": "eof", "ptrs": ["leque"]},
                            {"idx": 1, "addr": "DEP", "label": "D1 / D2", "val": "Sem ligação c/ Emp", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "EMP", "label": "E1 / E2", "val": "Sem ligação c/ Depto", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"consulta": "Qual o departamento de E1?", "resposta": "D1 ou D2 (impossível decidir)"},
                        "note": "Um JOIN entre Departamento e Empregado via Divisão gera produto cartesiano falso (4 combinações)!",
                        "cells": [
                            {"idx": 0, "addr": "DIV", "label": "Divisão 1", "val": "Gargalo ambíguo", "state": "eof", "ptrs": []},
                            {"idx": 1, "addr": "DEP", "label": "D1 / D2", "val": "Produto cartesiano", "state": "modified", "ptrs": []},
                            {"idx": 2, "addr": "EMP", "label": "E1 / E2", "val": "E1×D1, E1×D2 (?)", "state": "modified", "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"modelo": "Hierarquia Corrigida", "caminho": "Emp → Depto → Divisão", "ambiguidade": "Zero"},
                        "note": "Ligando Empregado ao Departamento e Departamento à Divisão, toda consulta torna-se determinística!",
                        "cells": [
                            {"idx": 0, "addr": "DIV", "label": "Divisão 1", "val": "Contém D1, D2", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "DEP", "label": "D1 / D2", "val": "FK id_divisao", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "EMP", "label": "E1 ∈ D1", "val": "FK id_depto=D1", "active": True, "ptrs": ["determinístico"]}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQ_BD2 = [
    {
        "id": "bd-mer-q1",
        "category": "bd-mer",
        "subtopic": "2.1 Modelagem Conceitual",
        "level": "Básico",
        "title": "Objetivo principal da modelagem conceitual (MER)",
        "stem": "De acordo com Elmasri & Navathe (Cap. 7), qual é a principal característica de um esquema conceitual construído com o Modelo Entidade-Relacionamento (MER)?",
        "code": "",
        "options": [
            "Descrever em alto nível a estrutura de dados do minimundo, de forma independente de SGBD e detalhes físicos de armazenamento.",
            "Definir diretamente índices B+-tree, blocos de disco e parâmetros de memória do SGBD.",
            "Substituir a etapa de coleta de requisitos eliminando entrevistas com usuários finais.",
            "Escrever consultas SQL otimizadas antes de identificar as entidades do negócio.",
            "Especificar exclusivamente as telas de interface gráfica e relatórios em PDF do sistema."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: o MER é um modelo conceitual de alto nível que representa entidades, relacionamentos e restrições independentemente do SGBD.",
        "steps": [
            "O projeto conceitual ocorre após a coleta de requisitos e antes do projeto lógico/físico.",
            "Por ser independente de SGBD e hardware, facilita a comunicação entre projetistas e usuários não técnicos."
        ],
        "optionExplanations": [
            "Correta: define exatamente o propósito do MER no ciclo de projeto de BD.",
            "Incorreta: índices e blocos pertencem ao projeto físico.",
            "Incorreta: o esquema conceitual depende da coleta e análise de requisitos.",
            "Incorreta: consultas SQL pertencem à fase de implementação lógica/física.",
            "Incorreta: telas e relatórios são artefatos de interface, não o esquema conceitual de dados."
        ],
        "solutionCode": "-- MER (Conceitual) -> Modelo Relacional (Logico) -> DDL/Indices (Fisico)"
    },
    {
        "id": "bd-mer-q2",
        "category": "bd-mer",
        "subtopic": "2.1 Modelagem Conceitual",
        "level": "Intermediário",
        "title": "Fluxo das fases de projeto de banco de dados",
        "stem": "Na sequência metodológica clássica de Elmasri & Navathe, a etapa imediatamente anterior ao mapeamento do modelo conceitual para o modelo de dados do SGBD (projeto lógico) e a etapa imediatamente posterior a esse mapeamento são, respectivamente:",
        "code": "",
        "options": [
            "Projeto Físico e Coleta de Requisitos.",
            "Implementação de Transações e Análise de Minimundo.",
            "Projeto Conceitual (MER) e Projeto Físico.",
            "Normalização Física e Entrevista com DBA.",
            "Criação de Triggers e Diagrama de Casos de Uso."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: a ordem é Coleta de Requisitos → Projeto Conceitual → Projeto Lógico (mapeamento) → Projeto Físico.",
        "steps": [
            "O mapeamento do modelo de dados (projeto lógico) recebe o esquema conceitual MER como entrada.",
            "Após gerar o esquema lógico (relacional), realiza-se o projeto físico (armazenamento, índices e particionamento)."
        ],
        "optionExplanations": [
            "Incorreta: inverte completamente a ordem das etapas.",
            "Incorreta: transações e minimundo não ocupam essas posições.",
            "Correta: Projeto Conceitual antecede o Lógico, e Projeto Físico sucede o Lógico.",
            "Incorreta: não corresponde às etapas padronizadas de Elmasri.",
            "Incorreta: triggers são recursos SQL de implementação e casos de uso pertencem à engenharia de software."
        ],
        "solutionCode": "-- Requisitos -> Conceitual (MER) -> Logico (Relacional) -> Fisico (Indices/Disco)"
    },
    {
        "id": "bd-mer-q3",
        "category": "bd-mer",
        "subtopic": "2.2 Entidades e Conjuntos",
        "level": "Básico",
        "title": "Entidade física versus entidade conceitual",
        "stem": "No Modelo Entidade-Relacionamento, o conceito de 'entidade' engloba 'coisas' do mundo real com existência independente. Assinale a alternativa que apresenta APENAS exemplos válidos de entidades conceituais (não físicas):",
        "code": "",
        "options": [
            "Funcionário, Automóvel e Impressora.",
            "Aluno, Cadeira da Sala e Lousa.",
            "Casa, Livro Físico e Servidor de Rede.",
            "CPF, Salário e Data de Nascimento.",
            "Departamento, Projeto e Curso Universitário."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: Departamento, Projeto e Curso Universitário possuem existência conceitual/organizacional independente, sem serem objetos físicos tangíveis.",
        "steps": [
            "Entidades físicas são tangíveis (pessoa, carro, casa, equipamento).",
            "Entidades conceituais têm existência independente no domínio organizacional (empresa, cargo, projeto, curso)."
        ],
        "optionExplanations": [
            "Incorreta: todos os três são objetos físicos.",
            "Incorreta: Aluno, Cadeira e Lousa são físicos.",
            "Incorreta: todos são objetos físicos.",
            "Incorreta: CPF, Salário e Data de Nascimento são atributos, não entidades.",
            "Correta: todos os três são exemplos clássicos de entidades conceituais em Elmasri 7.3."
        ],
        "solutionCode": "-- Exemplos de Elmasri (Cap. 7.3): Fisicas (Pessoa, Carro) vs Conceituais (Empresa, Emprego, Curso)"
    },
    {
        "id": "bd-mer-q4",
        "category": "bd-mer",
        "subtopic": "2.2 Entidades e Conjuntos",
        "level": "Intermediário",
        "title": "Tipo de entidade (intenção) vs. Conjunto de entidades (extensão)",
        "stem": "Sobre a diferença entre 'tipo de entidade' e 'conjunto de entidades' no MER, é correto afirmar que:",
        "code": "",
        "options": [
            "O conjunto de entidades é imutável no esquema, enquanto o tipo de entidade muda a cada inserção.",
            "O tipo de entidade define a estrutura (intenção/atributos) no esquema; o conjunto de entidades é a coleção de ocorrências (extensão) em determinado instante.",
            "Conjunto de entidades só existe em relacionamentos ternários.",
            "Cada entidade individual corresponde a um novo retângulo diferente no diagrama ER.",
            "Tipo de entidade e conjunto de entidades são sinônimos absolutos tanto no esquema quanto na instância."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: o tipo de entidade é a intenção (esquema desenhado no retângulo); o conjunto de entidades é a extensão atual das instâncias.",
        "steps": [
            "No DER desenhamos tipos de entidade (retângulos), nunca instâncias isoladas.",
            "Inserções e remoções modificam continuamente o conjunto de entidades (extensão), mantendo o tipo de entidade (intenção) estável."
        ],
        "optionExplanations": [
            "Incorreta: os papéis estão invertidos.",
            "Correta: diferencia exatamente intenção (tipo) de extensão (conjunto).",
            "Incorreta: todo tipo de entidade possui seu conjunto de entidades.",
            "Incorreta: no DER o retângulo representa o tipo de entidade, não cada instância individual.",
            "Incorreta: Elmasri distingue claramente tipo (intenção) e conjunto (extensão)."
        ],
        "solutionCode": "-- Tipo (Intencao): EMPREGADO(cpf, nome) | Conjunto (Extensao): {e1, e2, e3}"
    },
    {
        "id": "bd-mer-q5",
        "category": "bd-mer",
        "subtopic": "2.3 Tipos de Atributos",
        "level": "Básico",
        "title": "Representação gráfica de atributos no DER de Chen",
        "stem": "Na notação clássica de Chen adotada por Elmasri & Navathe, um atributo **multivalorado** e um atributo **derivado** são representados, respectivamente, por:",
        "code": "",
        "options": [
            "Retângulo duplo e losango simples.",
            "Elipse simples sublinhada e retângulo tracejado.",
            "Elipse tracejada e elipse dupla.",
            "Elipse dupla e elipse com linha tracejada.",
            "Losango duplo e elipse com sublinhado tracejado."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: no DER de Chen, atributo multivalorado = elipse dupla; atributo derivado = elipse tracejada.",
        "steps": [
            "Elipse simples = atributo comum; sublinhado contínuo = chave; sublinhado tracejado = chave parcial.",
            "Elipse dupla = multivalorado; elipse tracejada = derivado."
        ],
        "optionExplanations": [
            "Incorreta: retângulo duplo é entidade fraca.",
            "Incorreta: elipse simples sublinhada é atributo-chave.",
            "Incorreta: os conceitos estão invertidos.",
            "Correta: elipse dupla (multivalorado) e elipse tracejada (derivado).",
            "Incorreta: losango duplo é relacionamento identificador e sublinhado tracejado é chave parcial."
        ],
        "solutionCode": "-- ((Localizacoes)) -> Multivalorado | (..Idade..) -> Derivado"
    },
    {
        "id": "bd-mer-q6",
        "category": "bd-mer",
        "subtopic": "2.3 Tipos de Atributos",
        "level": "Intermediário",
        "title": "Atributo complexo e significado do valor NULL",
        "stem": "Considere o atributo `{HistoricoResidencial(Endereco(Rua, Cidade, UF), {Telefones})}` de um cliente e o atributo `ComplementoApto` que fica em branco para clientes que moram em casa. Na terminologia de Elmasri (Cap. 7.3), `HistoricoResidencial` e a razão do `NULL` em `ComplementoApto` são classificados, respectivamente, como:",
        "code": "",
        "options": [
            "Atributo simples; valor desconhecido (ausente).",
            "Atributo derivado; violação de integridade de entidade.",
            "Atributo complexo (aninhamento de composto e multivalorado); valor não aplicável.",
            "Atributo-chave; valor inexistente temporariamente.",
            "Entidade fraca; erro de domínio."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: chaves {} indicam multivaloração aninhada com parênteses () compostos = atributo complexo; apartamento para quem mora em casa = não aplicável.",
        "steps": [
            "Atributos compostos e multivalorados podem ser aninhados arbitrariamente formando atributos complexos.",
            "O valor NULL tem duas interpretações principais em Elmasri: 'não aplicável' (ex.: número de apto para casa) ou 'desconhecido' (ausente ou não sabido)."
        ],
        "optionExplanations": [
            "Incorreta: não é simples e o apartamento não é 'desconhecido' para quem mora em casa — não se aplica.",
            "Incorreta: não é calculado a partir de outro campo.",
            "Correta: identifica exatamente o atributo complexo e a categoria 'não aplicável' de NULL.",
            "Incorreta: não garante unicidade.",
            "Incorreta: trata-se da classificação de atributo no MER."
        ],
        "solutionCode": "-- Atributo complexo: {Comp1(SubA, SubB), {Multi2}} | NULL = nao aplicavel ou desconhecido"
    },
    {
        "id": "bd-mer-q7",
        "category": "bd-mer",
        "subtopic": "2.4 Chaves e Domínios",
        "level": "Básico",
        "title": "Chave composta versus múltiplas chaves candidatas",
        "stem": "No esquema EMPRESA de Elmasri, `DEPARTAMENTO` possui `Numero` e `Nome` sublinhados separadamente no DER, enquanto `VEICULO` possui `Registro(Estado, Placa)` sublinhado em conjunto. Qual afirmação está CORRETA?",
        "code": "",
        "options": [
            "Em DEPARTAMENTO existem duas chaves candidatas independentes; em VEICULO há uma chave composta em que apenas o par (Estado, Placa) precisa ser único.",
            "Em DEPARTAMENTO, apenas a combinação (Numero, Nome) precisa ser única.",
            "VEICULO é necessariamente uma entidade fraca por possuir dois atributos na chave.",
            "Sublinhar dois atributos isoladamente no DER proíbe que ambos sejam usados em consultas.",
            "Chaves compostas não podem ser representadas por elipses compostas no DER de Chen."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: dois atributos sublinhados isoladamente indicam duas chaves candidatas distintas; uma elipse composta sublinhada (ou agrupamento) indica chave composta.",
        "steps": [
            "DEPARTAMENTO.Numero é único sozinho e DEPARTAMENTO.Nome também é único sozinho.",
            "Em VEICULO, dois carros podem ter a mesma Placa em Estados diferentes; somente a dupla (Estado, Placa) é única."
        ],
        "optionExplanations": [
            "Correta: distingue perfeitamente múltiplas chaves candidatas de uma chave composta.",
            "Incorreta: em DEPARTAMENTO, Numero e Nome são únicos individualmente.",
            "Incorreta: chave composta em entidade forte é perfeitamente válida (ex.: VEICULO).",
            "Incorreta: qualquer chave candidata pode ser indexada e consultada.",
            "Incorreta: a notação de Chen frequentemente agrupa chaves compostas sob um atributo composto sublinhado (ex.: Registro)."
        ],
        "solutionCode": "-- DEPARTAMENTO: PK(numero), UNIQUE(nome) | VEICULO: PK(estado, placa)"
    },
    {
        "id": "bd-mer-q8",
        "category": "bd-mer",
        "subtopic": "2.4 Chaves e Domínios",
        "level": "Avançado",
        "title": "Definição matemática de domínio e mapeamento de atributo",
        "stem": "Formalmente, Elmasri (Cap. 7.3.3) define cada atributo simples `A` de um tipo de entidade `E` com conjunto de valores (domínio) `V` como uma função:",
        "code": "",
        "options": [
            "A: V → E, associando cada valor possível a uma única entidade.",
            "A: P(E) → V, recebendo um subconjunto de entidades e devolvendo um escalar.",
            "A: E × E → V, exigindo sempre duas entidades como entrada.",
            "A: E → P(V), onde P(V) é o conjunto potência de V (subconjuntos de V).",
            "A: V → V, operando exclusivamente sobre valores numéricos."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: A: E → P(V) abrange monovalorados (subconjunto unitário), nulos (conjunto vazio ∅) e multivalorados (subconjunto com k elementos).",
        "steps": [
            "Um atributo atribui a cada entidade e ∈ E um subconjunto de valores do domínio V.",
            "Se o atributo é monovalorado e obrigatório, |A(e)| = 1; se é NULL, A(e) = ∅; se é multivalorado, |A(e)| >= 0."
        ],
        "optionExplanations": [
            "Incorreta: vários empregados podem compartilhar o mesmo valor de salário ou idade.",
            "Incorreta: o domínio da função é cada entidade individual e ∈ E.",
            "Incorreta: isso seria um relacionamento binário, não um atributo de E.",
            "Correta: definição matemática exata da Seção 7.3.3 de Elmasri.",
            "Incorreta: domínios incluem strings, datas, booleanos etc."
        ],
        "solutionCode": "-- A: E -> P(V) | A(e) = ∅ (NULL), {v} (monovalorado), {v1, v2} (multivalorado)"
    },
    {
        "id": "bd-mer-q9",
        "category": "bd-mer",
        "subtopic": "2.5 Relacionamentos e Papéis",
        "level": "Básico",
        "title": "Obrigatoriedade dos nomes de papéis (roles)",
        "stem": "Em qual situação do Modelo Entidade-Relacionamento a especificação explícita dos nomes de **papéis (roles)** nas linhas de conexão torna-se estritamente indispensável para evitar ambiguidade?",
        "code": "",
        "options": [
            "Em qualquer relacionamento binário 1:1 entre entidades distintas.",
            "Apenas em atributos multivalorados.",
            "Sempre que uma entidade possui um atributo derivado.",
            "Exclusivamente quando há entidades fracas com chave numérica.",
            "Em relacionamentos recursivos (unários), nos quais o mesmo tipo de entidade participa mais de uma vez com funções diferentes."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: em relacionamentos recursivos (ex.: EMPREGADO — SUPERVISIONA — EMPREGADO), os papéis (supervisor vs. supervisionado) desambiguam as duas pontas.",
        "steps": [
            "Quando duas entidades distintas participam (ex.: EMPREGADO e DEPARTAMENTO), o próprio nome da entidade sugere o papel.",
            "Quando a mesma entidade participa duas vezes (ex.: EMPREGADO e EMPREGADO, ou DISCIPLINA e DISCIPLINA em PRÉ-REQUISITO), sem papéis não sabemos quem é quem."
        ],
        "optionExplanations": [
            "Incorreta: entre entidades distintas os papéis muitas vezes ficam implícitos.",
            "Incorreta: papéis pertencem a relacionamentos, não a atributos.",
            "Incorreta: atributo derivado não exige nome de papel.",
            "Incorreta: entidade fraca usa chave parcial e relacionamento identificador.",
            "Correta: regra explícita de Elmasri (Cap. 7.4.2) e Machado."
        ],
        "solutionCode": "-- EMPREGADO --(supervisor)-- <SUPERVISIONA> --(supervisionado)-- EMPREGADO"
    },
    {
        "id": "bd-mer-q10",
        "category": "bd-mer",
        "subtopic": "2.5 Relacionamentos e Papéis",
        "level": "Intermediário",
        "title": "Substituição de atributos de referência por relacionamentos",
        "stem": "Durante a modelagem conceitual inicial, um estudante criou na entidade `EMPREGADO` o atributo `Departamento` (guardando o departamento onde trabalha) e na entidade `DEPARTAMENTO` o atributo `Gerente` (guardando o empregado que o chefia). Segundo Elmasri (Cap. 7.4), como isso deve ser corrigido no MER?",
        "code": "",
        "options": [
            "Manter os atributos como elipses tracejadas dentro de cada entidade.",
            "Converter ambas as referências em tipos de relacionamento (ex.: TRABALHA_PARA e GERENCIA) ligando EMPREGADO e DEPARTAMENTO.",
            "Transformar EMPREGADO em entidade fraca de DEPARTAMENTO.",
            "Unificar EMPREGADO e DEPARTAMENTO em um único retângulo.",
            "Converter os dois atributos em atributos multivalorados."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: sempre que um atributo referencia outro tipo de entidade, o MER representa essa ligação como um relacionamento (losango), e nunca como atributo FK.",
        "steps": [
            "No modelo conceitual (MER), não existem chaves estrangeiras desenhadas como atributos.",
            "As referências entre EMPREGADO e DEPARTAMENTO viram dois relacionamentos distintos: TRABALHA_PARA e GERENCIA."
        ],
        "optionExplanations": [
            "Incorreta: elipse tracejada indica atributo derivado.",
            "Correta: princípio básico da Seção 7.4 de Elmasri.",
            "Incorreta: EMPREGADO tem chave própria (CPF) e é entidade forte.",
            "Incorreta: destruiria a separação conceitual das entidades.",
            "Incorreta: não resolve o vínculo semântico entre as entidades."
        ],
        "solutionCode": "-- No MER: remova atributos FK -> crie losangos TRABALHA_PARA e GERENCIA"
    },
    {
        "id": "bd-mer-q11",
        "category": "bd-mer",
        "subtopic": "2.6 Grau de Relacionamento",
        "level": "Intermediário",
        "title": "Equivalência entre relacionamento ternário e três binários",
        "stem": "Considere o relacionamento ternário `FORNECIMENTO(FORNECEDOR, PECA, PROJETO)` com o atributo `Quantidade`. Sobre a tentativa de substituí-lo por três relacionamentos binários (`PODE_FORNECER(F, P)`, `USA(J, P)` e `FORNECE_PARA(F, J)`), assinale a afirmação correta:",
        "code": "",
        "options": [
            "É sempre equivalente sem perda de informação, pois o join natural dos três binários reconstrói exatamente o ternário.",
            "Equivale exatamente quando todas as três cardinalidades forem N:M.",
            "Só perde informação se o grau for 2; para grau 3 a decomposição é garantida pela 3FN.",
            "Não é equivalente ao ternário: os três binários podem gerar triplas espúrias (fatos falsos) e perdem onde armazenar a quantidade específica de cada entrega tripla.",
            "Um relacionamento ternário nunca pode ser convertido nem mesmo para uma entidade fraca com 3 ligações binárias."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: Elmasri (Seção 7.9) demonstra que 3 relacionamentos binários carregam menos restrição semântica que 1 ternário e geram combinações falsas.",
        "steps": [
            "Saber que F1 fornece P1, J2 usa P1 e F1 atende J2 não implica que F1 forneceu P1 para J2.",
            "Para representar um ternário usando apenas arestas binárias, deve-se convertê-lo em uma entidade fraca/associativa ligada por 3 relacionamentos binários identificadores (não por 3 ligações diretas entre as entidades originais)."
        ],
        "optionExplanations": [
            "Incorreta: gera tuplas fantasmas (espúrias) no join.",
            "Incorreta: justamente em N:M ocorrem as combinações espúrias.",
            "Incorreta: 3FN refere-se a dependências funcionais, e aqui trata-se de dependência de junção / semântica ternária.",
            "Correta: descreve exatamente a demonstração clássica de Elmasri 7.9.",
            "Incorreta: pode ser convertido em entidade associativa/fraca ligada a 3 relacionamentos 1:N."
        ],
        "solutionCode": "-- Ternario (F, P, J) != 3 Binarios (F-P, P-J, F-J); use Entidade Associativa se exigir binario!"
    },
    {
        "id": "bd-mer-q12",
        "category": "bd-mer",
        "subtopic": "2.6 Grau de Relacionamento",
        "level": "Básico",
        "title": "Identificação de grau de relacionamento",
        "stem": "Em uma universidade, 'uma `DISCIPLINA` pode ter várias outras `DISCIPLINA`s como pré-requisito, e uma `DISCIPLINA` pode ser pré-requisito de várias outras'. Qual é o grau e a cardinalidade desse relacionamento `PRE_REQUISITO`?",
        "code": "",
        "options": [
            "Grau 2 (binário) e cardinalidade 1:N.",
            "Grau 2 (binário) e cardinalidade N:M.",
            "Grau 1 (unário/recursivo) e cardinalidade 1:1.",
            "Grau 3 (ternário) e cardinalidade N:M.",
            "Grau 1 (unário/recursivo) e cardinalidade N:M."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: envolve apenas 1 tipo de entidade (DISCIPLINA) → Grau 1 (unário/recursivo), com múltiplos nos dois sentidos → N:M.",
        "steps": [
            "Grau = quantidade de tipos de entidade participantes (aqui apenas 1: DISCIPLINA).",
            "Uma disciplina exige várias outras (N) e pode destravar várias outras (M) → N:M."
        ],
        "optionExplanations": [
            "Incorreta: há apenas 1 tipo de entidade e multiplicidade nos dois sentidos.",
            "Incorreta: apesar de haver 2 linhas saindo do losango, ambas conectam ao mesmo tipo de entidade (grau 1).",
            "Incorreta: a cardinalidade permite múltiplos nos dois sentidos.",
            "Incorreta: não existem 3 tipos de entidade.",
            "Correta: grau 1 (unário/recursivo) e N:M."
        ],
        "solutionCode": "-- DISCIPLINA --(principal, N)-- <PRE_REQUISITO> --(requisito, M)-- DISCIPLINA"
    },
    {
        "id": "bd-mer-q13",
        "category": "bd-mer",
        "subtopic": "2.7 Razão de Cardinalidade",
        "level": "Básico",
        "title": "Leitura bidirecional de razão de cardinalidade",
        "stem": "Em uma biblioteca, 'um `AUTOR` pode escrever vários `LIVRO`s, e cada `LIVRO` pode ser escrito em coautoria por vários `AUTOR`es'. Qual a razão de cardinalidade do relacionamento `ESCREVE`?",
        "code": "",
        "options": [
            "N:M",
            "1:N (1 do lado de AUTOR)",
            "N:1 (1 do lado de LIVRO)",
            "1:1",
            "Unário"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: vários livros por autor (N) e vários autores por livro (M) caracterizam um relacionamento N:M.",
        "steps": [
            "Ida: 1 AUTOR → até N LIVROs.",
            "Volta: 1 LIVRO → até M AUTORes (coautoria) → N:M."
        ],
        "optionExplanations": [
            "Correta: máximo múltiplo nas duas direções = N:M.",
            "Incorreta: ignorou a regra de coautoria na volta.",
            "Incorreta: um autor também pode escrever vários livros.",
            "Incorreta: permite múltiplos em ambos os sentidos.",
            "Incorreta: há duas entidades distintas (grau binário)."
        ],
        "solutionCode": "-- AUTOR (N) --- <ESCREVE> --- (M) LIVRO => tabela associativa autoria(id_autor, isbn)"
    },
    {
        "id": "bd-mer-q14",
        "category": "bd-mer",
        "subtopic": "2.7 Razão de Cardinalidade",
        "level": "Intermediário",
        "title": "Posicionamento de chave estrangeira por cardinalidade",
        "stem": "Dado um relacionamento binário `1:N` entre `CLIENTE` (lado 1) e `PEDIDO` (lado N), onde todo `PEDIDO` pertence obrigatoriamente a um `CLIENTE`, qual estratégia relacional traduz corretamente essa restrição?",
        "code": "",
        "options": [
            "Inserir `id_pedido` como chave estrangeira na tabela `CLIENTE`.",
            "Criar obrigatoriamente uma tabela associativa `CLIENTE_PEDIDO` com `UNIQUE(id_cliente)` e `UNIQUE(id_pedido)`.",
            "Inserir `id_cliente` como chave estrangeira NOT NULL na tabela `PEDIDO`.",
            "Inserir `id_cliente` como `UNIQUE` dentro da tabela `PEDIDO`.",
            "Não utilizar nenhuma chave estrangeira, apenas repetir o nome do cliente em `PEDIDO`."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: em 1:N, a chave estrangeira migra para o lado N (`PEDIDO`), sem UNIQUE (para permitir vários pedidos do mesmo cliente) e com NOT NULL (participação total).",
        "steps": [
            "Em 1:N, a FK sempre vai para a tabela do lado N.",
            "Se colocássemos UNIQUE na FK em PEDIDO, transformaríamos o relacionamento em 1:1!"
        ],
        "optionExplanations": [
            "Incorreta: colocaria a FK no lado 1, impedindo múltiplos pedidos por cliente.",
            "Incorreta: UNIQUE em ambos tornaria 1:1 e tabela associativa é desnecessária em 1:N total.",
            "Correta: FK NOT NULL no lado N sem UNIQUE preserva 1:N e participação total.",
            "Incorreta: UNIQUE restringiria cada cliente a no máximo 1 pedido (1:1).",
            "Incorreta: viola integridade referencial e gera redundância."
        ],
        "solutionCode": "CREATE TABLE pedido (id_pedido INT PRIMARY KEY, id_cliente INT NOT NULL REFERENCES cliente(id_cliente));"
    },
    {
        "id": "bd-mer-q15",
        "category": "bd-mer",
        "subtopic": "2.8 Participação e Min-Max",
        "level": "Avançado",
        "title": "Conversão de Chen (1:N + linha dupla) para notação (min, max)",
        "stem": "Considere a regra: 'Cada `EMPREGADO` trabalha obrigatoriamente em exatamente 1 `DEPARTAMENTO`, e cada `DEPARTAMENTO` deve possuir no mínimo 1 e no máximo N `EMPREGADO`s'. Como essa regra é escrita na notação estrutural `(min, max)` de Elmasri?",
        "code": "",
        "options": [
            "DEPARTAMENTO (1, 1) — TRABALHA_PARA — (1, N) EMPREGADO",
            "DEPARTAMENTO (1, N) — TRABALHA_PARA — (1, 1) EMPREGADO",
            "DEPARTAMENTO (0, N) — TRABALHA_PARA — (0, 1) EMPREGADO",
            "DEPARTAMENTO (0, 1) — TRABALHA_PARA — (1, N) EMPREGADO",
            "DEPARTAMENTO (1, N) — TRABALHA_PARA — (0, 1) EMPREGADO"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: na notação (min, max) de Elmasri, o par fica junto da entidade participante: um Depto tem (1,N) empregados; um Empregado tem (1,1) departamento.",
        "steps": [
            "Pergunte para DEPARTAMENTO: quantas vezes UM departamento aparece em TRABALHA_PARA? Mínimo 1, máximo N → (1, N) junto a DEPARTAMENTO.",
            "Pergunte para EMPREGADO: quantas vezes UM empregado aparece em TRABALHA_PARA? Mínimo 1, máximo 1 → (1, 1) junto a EMPREGADO."
        ],
        "optionExplanations": [
            "Incorreta: colocou os pares nos lados trocados (erro clássico ao confundir com razão 1:N!).",
            "Correta: respeita perfeitamente a convenção posicional de Elmasri 7.7.",
            "Incorreta: indicaria participação parcial (min=0) em ambos os lados.",
            "Incorreta: inverte os lados e coloca participação parcial no departamento.",
            "Incorreta: min=0 em EMPREGADO permitiria empregado sem departamento."
        ],
        "solutionCode": "-- DEPARTAMENTO (1,N) --- <TRABALHA_PARA> --- (1,1) EMPREGADO"
    },
    {
        "id": "bd-mer-q16",
        "category": "bd-mer",
        "subtopic": "2.8 Participação e Min-Max",
        "level": "Intermediário",
        "title": "Restrições de participação representadas em DDL SQL",
        "stem": "No relacionamento `EMPREGADO (0, 1) — GERENCIA — (1, 1) DEPARTAMENTO`, ao migrar `cpf_gerente` como chave estrangeira na tabela `DEPARTAMENTO`, o que as cláusulas `NOT NULL` e `UNIQUE` sobre `cpf_gerente` garantem?",
        "code": "",
        "options": [
            "Garantem que todo empregado gerencie pelo menos um departamento.",
            "Criam uma tabela associativa intermediária automaticamente.",
            "Garantem que um departamento possa ficar temporariamente sem gerente.",
            "Permitem que o mesmo empregado gerencie vários departamentos.",
            "Garantem que todo departamento tenha exatamente 1 gerente (`1,1` em DEPARTAMENTO) e nenhum empregado gerencie mais de 1 departamento (`0,1` em EMPREGADO)."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: `NOT NULL` impõe min=1 para DEPARTAMENTO; `UNIQUE` garante que cada `cpf_gerente` apareça no máximo uma vez (max=1 para EMPREGADO).",
        "steps": [
            "Como cada linha de DEPARTAMENTO representa 1 departamento, `cpf_gerente NOT NULL` obriga 1 gerente por departamento (1,1).",
            "Como `cpf_gerente` é `UNIQUE`, o mesmo CPF não pode se repetir em duas linhas de DEPARTAMENTO (logo cada empregado gerencia 0 ou 1 departamento)."
        ],
        "optionExplanations": [
            "Incorreta: empregados não gerentes continuam fora da coluna `cpf_gerente` (participação parcial 0,1).",
            "Incorreta: DDL SQL não cria tabelas ocultas.",
            "Incorreta: NOT NULL proíbe departamento sem gerente.",
            "Incorreta: UNIQUE impede repetição do mesmo gerente.",
            "Correta: explica exatamente o efeito conjunto de NOT NULL e UNIQUE na FK."
        ],
        "solutionCode": "cpf_gerente TEXT NOT NULL UNIQUE REFERENCES empregado(cpf)"
    },
    {
        "id": "bd-mer-q17",
        "category": "bd-mer",
        "subtopic": "2.9 Atributos em Relacionamentos",
        "level": "Básico",
        "title": "Destino de atributo em relacionamento 1:N",
        "stem": "Considere o relacionamento `DEPARTAMENTO (1) — LOTACAO — (N) EMPREGADO` com o atributo de relacionamento `DataLotacao` (data em que o empregado entrou no departamento). Ao mapear para o modelo relacional, para onde `DataLotacao` deve ir?",
        "code": "",
        "options": [
            "Para a tabela `DEPARTAMENTO`.",
            "Para a tabela `EMPREGADO`, junto com a chave estrangeira `numero_depto`.",
            "Obrigatoriamente para uma nova tabela separada `LOTACAO` mesmo sendo 1:N.",
            "Deve ser descartado por não pertencer a nenhuma entidade isolada.",
            "Deve se tornar a chave primária de `DEPARTAMENTO`."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: atributos de relacionamentos 1:N migram para a tabela do lado N (`EMPREGADO`), juntamente com a FK.",
        "steps": [
            "Cada empregado está lotado em no máximo 1 departamento, logo possui no máximo 1 `DataLotacao`.",
            "Colocar `DataLotacao` em `DEPARTAMENTO` falharia porque um departamento tem N empregados e N datas distintas."
        ],
        "optionExplanations": [
            "Incorreta: lado 1 não comporta múltiplas datas dos vários empregados.",
            "Correta: regra padrão de Elmasri (Cap. 7.4 e Cap. 9) para atributos em 1:N.",
            "Incorreta: não é necessário criar tabela separada em 1:N (a menos que seja muito esparso e opte-se por isso, não sendo obrigatório).",
            "Incorreta: perderia um requisito do negócio.",
            "Incorreta: data não identifica um departamento."
        ],
        "solutionCode": "CREATE TABLE empregado (cpf TEXT PRIMARY KEY, num_depto INT NOT NULL, data_lotacao TEXT NOT NULL);"
    },
    {
        "id": "bd-mer-q18",
        "category": "bd-mer",
        "subtopic": "2.9 Atributos em Relacionamentos",
        "level": "Intermediário",
        "title": "Identificação de atributo próprio de relacionamento",
        "stem": "Em um sistema acadêmico com `ALUNO (N) — CURSA — (M) TURMA`, qual atributo pertence conceitualmente ao relacionamento `CURSA`, e NÃO isoladamente a `ALUNO` ou a `TURMA`?",
        "code": "",
        "options": [
            "CPF do aluno.",
            "Código da disciplina da turma.",
            "Nome completo do aluno.",
            "NotaFinal e Frequencia obtidas pelo aluno naquela turma.",
            "Semestre de abertura da turma."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: NotaFinal e Frequencia só existem para a combinação específica (Aluno, Turma), pertencendo ao relacionamento CURSA.",
        "steps": [
            "CPF e Nome dependem apenas de ALUNO.",
            "Código e Semestre dependem apenas de TURMA; NotaFinal e Frequencia dependem do par (ALUNO, TURMA)."
        ],
        "optionExplanations": [
            "Incorreta: atributo identificador de ALUNO.",
            "Incorreta: atributo de TURMA (ou DISCIPLINA).",
            "Incorreta: atributo de ALUNO.",
            "Correta: depende simultaneamente de ALUNO e TURMA.",
            "Incorreta: atributo de TURMA."
        ],
        "solutionCode": "-- CURSA(ra_aluno, id_turma, nota_final, frequencia)"
    },
    {
        "id": "bd-mer-q19",
        "category": "bd-mer",
        "subtopic": "2.10 Entidade Associativa",
        "level": "Intermediário",
        "title": "Quando promover um relacionamento a Entidade Associativa",
        "stem": "Segundo Machado (Cap. 4), qual é a justificativa conceitual no MER para transformar um relacionamento `N:M` (losango) em uma **Entidade Associativa** (losango dentro de retângulo)?",
        "code": "",
        "options": [
            "Quando o relacionamento precisa se associar a outra entidade do modelo (pois um relacionamento não pode se ligar diretamente a outro relacionamento no MER clássico).",
            "Sempre que o relacionamento tiver grau 1 e cardinalidade 1:1.",
            "Para eliminar todas as chaves primárias e estrangeiras do banco.",
            "Para transformar uma entidade forte em atributo multivalorado.",
            "Apenas quando o relacionamento não possui nenhum atributo nem ligações externas."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: no MER clássico, arestas ligam entidades a relacionamentos; se precisamos ligar algo a um relacionamento N:M (ex.: CONSULTA ligando a EXAME), promovemo-lo a Entidade Associativa.",
        "steps": [
            "Exemplo clássico: MEDICO (N) — (M) PACIENTE gera CONSULTA.",
            "Como CONSULTA precisa se relacionar com EXAME_SOLICITADO ou RECEITA, ela vira uma Entidade Associativa."
        ],
        "optionExplanations": [
            "Correta: exatamente a motivação conceitual descrita por Machado (Cap. 4, pp. 86-92).",
            "Incorreta: entidade associativa resolve relacionamentos N:M (ou N-ários), não 1:1 unários.",
            "Incorreta: pelo contrário, no lógico ela recebe duas FKs formando PK composta ou substituta.",
            "Incorreta: não transforma entidade em atributo.",
            "Incorreta: sem atributos nem ligações extras, no nível conceitual basta o losango N:M comum."
        ],
        "solutionCode": "-- MEDICO (1) --- (N) [CONSULTA] (N) --- (1) PACIENTE  |  [CONSULTA] (1) --- (N) EXAME"
    },
    {
        "id": "bd-mer-q20",
        "category": "bd-mer",
        "subtopic": "2.10 Entidade Associativa",
        "level": "Avançado",
        "title": "Chave primária de Entidade Associativa com recorrência temporal",
        "stem": "Em uma loja online, um mesmo `CLIENTE` pode comprar o mesmo `PRODUTO` em pedidos diferentes, ou em uma clínica o mesmo `MEDICO` pode atender o mesmo `PACIENTE` em várias datas. Se criarmos a entidade associativa `CONSULTA(crm, cpf_paciente, data_hora, valor)`, qual problema ocorre se definirmos `PRIMARY KEY (crm, cpf_paciente)`?",
        "code": "",
        "options": [
            "O banco aceitará datas nulas automaticamente.",
            "O relacionamento voltará a ser 1:1 entre médico e paciente.",
            "O SGBD impedirá que o paciente retorne ao mesmo médico em uma segunda data, pois a dupla (crm, cpf_paciente) já existirá na PK.",
            "Não será possível criar chave estrangeira para `MEDICO`.",
            "O campo `valor` passará a ser chave candidata."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: sem incluir `data_hora` (ou uma PK substituta `id_consulta`) na chave primária, o par `(crm, cpf_paciente)` permite apenas 1 atendimento na história.",
        "steps": [
            "A PK deve identificar cada ocorrência da entidade associativa unicamente.",
            "Quando o mesmo par pode ocorrer repetidamente ao longo do tempo, a PK precisa incorporar `data_hora` (ou usar `id_consulta` + `UNIQUE(crm, cpf_paciente, data_hora)`)."
        ],
        "optionExplanations": [
            "Incorreta: `data_hora` só seria NULL se não tivesse NOT NULL.",
            "Incorreta: outros pacientes ainda podem consultar o médico (não é 1:1), mas o mesmo par fica bloqueado a 1 ocorrência.",
            "Correta: erro clássico em modelagem de entidades associativas com histórico!",
            "Incorreta: a FK funciona normalmente.",
            "Incorreta: valores monetários não identificam tuplas."
        ],
        "solutionCode": "PRIMARY KEY (crm, cpf_paciente, data_hora) -- ou id_consulta PRIMARY KEY"
    },
    {
        "id": "bd-mer-q21",
        "category": "bd-mer",
        "subtopic": "2.11 Entidade Fraca",
        "level": "Básico",
        "title": "Características obrigatórias de uma Entidade Fraca",
        "stem": "Assinale a alternativa que reúne EXCLUSIVAMENTE características corretas de um tipo de **entidade fraca** segundo Elmasri & Navathe (Cap. 7.5):",
        "code": "",
        "options": [
            "Retângulo simples, participação parcial no relacionamento identificador e chave primária própria completa.",
            "Retângulo duplo, relacionamento identificador em losango duplo, participação total na proprietária e chave parcial sublinhada com linha tracejada.",
            "Elipse dupla, sem atributos próprios e relacionamento N:M com todas as tabelas do banco.",
            "Losango dentro de retângulo, participação opcional (0, N) e ausência de chave estrangeira.",
            "Chave simples numérica autogerada e independência de existência da entidade proprietária."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: entidade fraca = retângulo duplo + losango duplo identificador + participação total obrigatória + chave parcial tracejada.",
        "steps": [
            "A entidade fraca não possui chave própria global; sua chave vem da combinação PK(Proprietária) + Chave Parcial.",
            "Sua existência depende da entidade proprietária, tornando a participação total obrigatória."
        ],
        "optionExplanations": [
            "Incorreta: descreve o oposto (entidade forte).",
            "Correta: lista os quatro elementos definidores de Elmasri 7.5.",
            "Incorreta: elipse dupla é atributo multivalorado.",
            "Incorreta: losango dentro de retângulo é entidade associativa.",
            "Incorreta: entidade fraca tem dependência de existência."
        ],
        "solutionCode": "-- EMPREGADO (forte) === <<DEPENDENTES_DE>> === [[DEPENDENTE]] (chave parcial: _nome_)"
    },
    {
        "id": "bd-mer-q22",
        "category": "bd-mer",
        "subtopic": "2.11 Entidade Fraca",
        "level": "Avançado",
        "title": "Entidade fraca vs. atributo multivalorado composto",
        "stem": "Em alguns domínios, um conceito (como `DEPENDENTE` ou `PARCELA`) poderia parecer um atributo multivalorado composto. Segundo Elmasri (Cap. 7.5), qual critério decisivo indica que ele DEVE ser modelado como **entidade fraca** e não como atributo multivalorado?",
        "code": "",
        "options": [
            "Quando o dado é calculado a partir de uma data.",
            "Apenas quando o atributo tem nome em letra maiúscula.",
            "Sempre que houver no máximo 1 ocorrência por entidade pai.",
            "Quando o conceito possui muitos sub-atributos ou participa de relacionamentos próprios independentes com outras entidades.",
            "Sempre que for proibido usar chaves estrangeiras no SGBD."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: se o item participa de relacionamentos próprios (ex.: DEPENDENTE possui um PLANO_SAUDE) ou possui vários atributos relevantes, deve ser entidade fraca.",
        "steps": [
            "Atributos não podem participar de relacionamentos no MER.",
            "Portanto, se o elemento precisa se ligar a outra entidade ou acumular estrutura rica, modela-se como tipo de entidade fraca."
        ],
        "optionExplanations": [
            "Incorreta: isso é atributo derivado.",
            "Incorreta: convenção de nomenclatura não define semântica.",
            "Incorreta: se há no máximo 1 ocorrência, nem multivalorado seria.",
            "Correta: critério exato apresentado por Elmasri na Seção 7.5.",
            "Incorreta: entidade fraca justamente depende de FK da proprietária."
        ],
        "solutionCode": "-- Se precisa de relacionamentos proprios ou tem multiplos campos relevantes -> Entidade Fraca"
    },
    {
        "id": "bd-mer-q23",
        "category": "bd-mer",
        "subtopic": "2.12 Notações ER",
        "level": "Intermediário",
        "title": "Decodificação da notação Pé-de-Galinha (Crow's Foot)",
        "stem": "Em um diagrama na notação **Pé-de-Galinha (Crow's Foot)**, temos a ligação `AUTOR ||————|< LIVRO` (com `||` junto à caixa `AUTOR` e `|<` junto à caixa `LIVRO`). Qual é a leitura correta dessa regra de negócio?",
        "code": "",
        "options": [
            "Um autor escreve zero ou um livro; um livro tem zero ou muitos autores.",
            "Um autor escreve exatamente 1 livro; cada livro pertence a vários autores.",
            "Um autor escreve no mínimo 1 e no máximo muitos livros (`1..N`); cada livro pertence a exatamente 1 autor (`1..1`).",
            "Tanto autor quanto livro têm participação opcional (mínimo 0).",
            "Trata-se de um relacionamento N:M com participação parcial."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: `|<` junto a `LIVRO` indica 1 ou muitos livros por autor (`1..N`); `||` junto a `AUTOR` indica exatamente 1 autor por livro (`1..1`).",
        "steps": [
            "No Pé-de-Galinha, lemos o símbolo junto a LIVRO partindo de AUTOR: traço `|` (mín 1) + pé-de-galinha `<` (máx N) = 1..N livros por autor.",
            "Lendo no sentido oposto (de LIVRO para AUTOR): traço `|` (mín 1) + traço `|` (máx 1) = exatamente 1 autor por livro."
        ],
        "optionExplanations": [
            "Incorreta: zero seria representado por círculo `O`, não por traço `|`.",
            "Incorreta: inverteu os dois lados.",
            "Correta: leitura precisa dos dois pares de símbolos.",
            "Incorreta: ausência de círculo `O` significa obrigatoriedade (mínimo 1) nos dois lados.",
            "Incorreta: há pé-de-galinha apenas em uma ponta (`LIVRO`)."
        ],
        "solutionCode": "-- Crow's Foot: || = (1,1) | O| = (0,1) | |< = (1,N) | O< = (0,N)"
    },
    {
        "id": "bd-mer-q24",
        "category": "bd-mer",
        "subtopic": "2.12 Notações ER",
        "level": "Intermediário",
        "title": "Comparativo de posicionamento entre Chen, (min, max) e Crow's Foot",
        "stem": "Para a regra 'Todo `MEDICO` pode atender de `0` a `N` `PACIENTE`s, e cada `PACIENTE` pode ser atendido por `1` a `M` `MEDICO`s', como fica o rótulo junto à entidade `MEDICO` nas notações `(min, max)` de Elmasri e Pé-de-Galinha, respectivamente?",
        "code": "",
        "options": [
            "`(0, 1)` em Elmasri; `||` (1..1) no Pé-de-Galinha.",
            "`(1, M)` em Elmasri; `O<` (0..N) no Pé-de-Galinha.",
            "`(0, N)` em Elmasri; `O<` (0..N) no Pé-de-Galinha.",
            "`(1, M)` em Elmasri; `|<` (1..N) no Pé-de-Galinha.",
            "`(0, N)` em Elmasri; `|<` (1..N) no Pé-de-Galinha."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: em Elmasri `(min, max)` junto a MEDICO reflete quantos pacientes um médico atende `(0, N)`; no Pé-de-Galinha junto a MEDICO reflete quantos médicos atendem um paciente `|<` (`1..M`).",
        "steps": [
            "Notação (min, max) de Elmasri coloca junto a MEDICO a participação de UM médico: (0, N).",
            "Pé-de-Galinha coloca junto a MEDICO quantos médicos atendem UM paciente: mínimo 1, máximo M → `|<`."
        ],
        "optionExplanations": [
            "Incorreta: o relacionamento é N:M, não 1:1.",
            "Incorreta: trocou completamente as duas notações.",
            "Incorreta: repetiu (0,N) nas duas, ignorando a inversão do Pé-de-Galinha.",
            "Incorreta: aplicou o dado de paciente em Elmasri junto a médico.",
            "Correta: testa exatamente o entendimento da inversão de leitura entre (min, max) e Crow's Foot."
        ],
        "solutionCode": "-- Elmasri: MEDICO (0,N) -- (1,M) PACIENTE | Crow's Foot: MEDICO |<----O< PACIENTE"
    },
    {
        "id": "bd-mer-q25",
        "category": "bd-mer",
        "subtopic": "2.13 UML para MER",
        "level": "Intermediário",
        "title": "Multiplicidade e Classe de Associação na UML",
        "stem": "Ao converter um DER de Elmasri para um **Diagrama de Classes UML** (Elmasri 7.8), o relacionamento `TRABALHA_EM(N:M)` com atributo `Horas` e a entidade fraca `DEPENDENTE` são representados, respectivamente, como:",
        "code": "",
        "options": [
            "Associação com Classe de Associação (linha tracejada contendo `horas`) e Composição (losango preenchido ◆).",
            "Herança múltipla e agregação compartilhada (losango vazio ◇).",
            "Dois métodos estáticos na classe `EMPREGADO` e um atributo string.",
            "Generalização disjunta e atributo multivalorado.",
            "Dependência pontilhada simples sem multiplicidade."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: atributo de associação N:M vira Classe de Associação (linha tracejada); entidade fraca com existência dependente vira Composição (losango preto ◆).",
        "steps": [
            "Na UML, atributos ligados a uma associação são encapsulados em uma Classe de Associação.",
            "Composição (◆) impõe propriedade exclusiva e destruição em cascata quando o objeto todo é destruído, equivalente à entidade fraca."
        ],
        "optionExplanations": [
            "Correta: correspondência oficial de Elmasri Seção 7.8 / 10.3.",
            "Incorreta: agregação vazia não garante dependência estrita de existência nem herança modela N:M.",
            "Incorreta: métodos não substituem associações estruturais entre dados.",
            "Incorreta: generalização é herança (EER), não relacionamento de associação.",
            "Incorreta: dependência não modela persistência estrutural nem chaves."
        ],
        "solutionCode": "-- UML: ClasseAssociacao (linha tracejada) <-> Relacionamento N:M com atributos | Composicao ◆ <-> Entidade Fraca"
    },
    {
        "id": "bd-mer-q26",
        "category": "bd-mer",
        "subtopic": "2.13 UML para MER",
        "level": "Avançado",
        "title": "Posicionamento da multiplicidade na UML vs. (min, max) de Elmasri",
        "stem": "Sobre a leitura de `min..max` em um Diagrama de Classes UML comparado à notação `(min, max)` usada nos diagramas ER de Elmasri, é correto afirmar que:",
        "code": "",
        "options": [
            "Na UML, a multiplicidade `min..max` aparece na extremidade oposta à da notação `(min, max)` de Elmasri — ou seja, na UML segue o mesmo lado da razão de cardinalidade `1:N`.",
            "Ambas colocam os números exatamente no mesmo lado da linha de associação.",
            "A UML não permite especificar multiplicidade mínima igual a 0.",
            "A UML usa `*` para representar exatamente 1 e `1` para representar muitos.",
            "Em UML, toda classe deve obrigatoriamente ter zero atributos."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: Elmasri destaca explicitamente na Seção 7.8 que `min..max` na UML fica no lado oposto ao `(min, max)` do MER do livro.",
        "steps": [
            "Em Elmasri (min,max): `DEPTO (1,N) — (1,1) EMP`.",
            "Em UML: `DEPTO [1..1] — [1..*] EMP` (os multiplicadores ficam nos lados opostos!)."
        ],
        "optionExplanations": [
            "Correta: observação explícita de Elmasri & Navathe (Cap. 7.8).",
            "Incorreta: ficam em lados opostos — fonte frequente de erro!",
            "Incorreta: `0..1` e `0..*` são multiplicidades padrão da UML.",
            "Incorreta: `*` (ou `0..*`) significa muitos.",
            "Incorreta: classes de domínio listam seus atributos no segundo compartimento."
        ],
        "solutionCode": "-- Elmasri: Depto (1,N) -- (1,1) Emp  <==>  UML: Depto [1] -- [1..*] Emp"
    },
    {
        "id": "bd-mer-q27",
        "category": "bd-mer",
        "subtopic": "2.14 Estudo de Caso EMPRESA",
        "level": "Básico",
        "title": "Relacionamentos entre EMPREGADO e DEPARTAMENTO no esquema EMPRESA",
        "stem": "No esquema conceitual clássico `EMPRESA` de Elmasri (Cap. 7.6), quantos e quais relacionamentos existem ligando diretamente `EMPREGADO` e `DEPARTAMENTO`?",
        "code": "",
        "options": [
            "Apenas 1 relacionamento (`TRABALHA_PARA`, N:M).",
            "Nenhum relacionamento direto, pois ambos se ligam apenas através de `PROJETO`.",
            "3 relacionamentos: `TRABALHA_PARA`, `GERENCIA` e `CONTROLA`.",
            "Apenas 1 relacionamento (`GERENCIA`, 1:N).",
            "2 relacionamentos distintos: `TRABALHA_PARA` (N:1) e `GERENCIA` (1:1)."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: EMPREGADO e DEPARTAMENTO ligam-se por dois relacionamentos distintos: TRABALHA_PARA (N:1) e GERENCIA (1:1, com atributo DataInicio).",
        "steps": [
            "TRABALHA_PARA indica o departamento ao qual cada funcionário está alocado (N:1).",
            "GERENCIA indica qual funcionário chefia cada departamento (1:1), enquanto CONTROLA liga DEPARTAMENTO a PROJETO."
        ],
        "optionExplanations": [
            "Incorreta: TRABALHA_PARA é N:1 e há também GERENCIA.",
            "Incorreta: há ligação direta dupla.",
            "Incorreta: CONTROLA liga DEPARTAMENTO a PROJETO, não a EMPREGADO.",
            "Incorreta: GERENCIA é 1:1 e não substitui TRABALHA_PARA.",
            "Correta: descreve exatamente os dois relacionamentos do caso EMPRESA."
        ],
        "solutionCode": "-- EMPREGADO <--(TRABALHA_PARA N:1)-- DEPARTAMENTO  e  EMPREGADO <--(GERENCIA 1:1)-- DEPARTAMENTO"
    },
    {
        "id": "bd-mer-q28",
        "category": "bd-mer",
        "subtopic": "2.14 Estudo de Caso EMPRESA",
        "level": "Intermediário",
        "title": "Classificação de elementos no banco EMPRESA",
        "stem": "Ainda no estudo de caso `EMPRESA` (Elmasri 7.6), associe corretamente os elementos `{Localizacoes}`, `NumeroEmpregados`, `Nome(PNome, InicialMeio, UNome)` e `DEPENDENTE` às suas categorias no MER:",
        "code": "",
        "options": [
            "Entidade fraca, atributo composto, atributo derivado, atributo multivalorado.",
            "Atributo multivalorado, atributo derivado, atributo composto, entidade fraca.",
            "Atributo composto, atributo multivalorado, entidade forte, relacionamento.",
            "Atributo derivado, chave parcial, entidade associativa, atributo simples.",
            "Atributo multivalorado, chave candidata, atributo simples, entidade associativa."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: {Localizacoes} = multivalorado; NumeroEmpregados = derivado; Nome(...) = composto; DEPENDENTE = entidade fraca.",
        "steps": [
            "Um departamento pode ficar em várias cidades → {Localizacoes} é multivalorado.",
            "NumeroEmpregados é contado pelas ligações → derivado; Nome se divide em 3 partes → composto; DEPENDENTE depende de EMPREGADO → entidade fraca."
        ],
        "optionExplanations": [
            "Incorreta: a ordem está toda embaralhada.",
            "Correta: correspondência exata na ordem pedida.",
            "Incorreta: {Localizacoes} é multivalorado e DEPENDENTE é entidade fraca.",
            "Incorreta: {Localizacoes} não é derivado.",
            "Incorreta: NumeroEmpregados é derivado e DEPENDENTE é fraca."
        ],
        "solutionCode": "-- {Localizacoes}: multival | NumeroEmpregados: derivado | Nome: composto | DEPENDENTE: fraca"
    },
    {
        "id": "bd-mer-q29",
        "category": "bd-mer",
        "subtopic": "2.15 Metodologia e Armadilhas",
        "level": "Avançado",
        "title": "Identificação de Fan Trap (Armadilha de Leque)",
        "stem": "Considere um esquema ER onde `FACULDADE (1) — POSSUI — (N) DEPARTAMENTO` e `FACULDADE (1) — EMPREGA — (N) PROFESSOR`, sem nenhum relacionamento direto entre `DEPARTAMENTO` e `PROFESSOR`. Qual anomalia conceitual esse diagrama apresenta?",
        "code": "",
        "options": [
            "Chasm Trap (armadilha de abismo), causada por excesso de chaves estrangeiras.",
            "Violação de entidade fraca por uso de atributo composto.",
            "Fan Trap (armadilha de leque): embora saibamos a qual faculdade cada professor pertence, não é possível determinar em qual departamento daquela faculdade ele atua.",
            "Recursividade infinita sem nome de papel.",
            "Normalização excessiva para BCNF."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: duas arestas `1:N` divergindo de `FACULDADE` criam uma Fan Trap, impossibilitando rastrear o vínculo entre `DEPARTAMENTO` e `PROFESSOR`.",
        "steps": [
            "Em uma Fan Trap, A possui vários B e A possui vários C, mas a ligação real é A → B → C.",
            "A correção é reestruturar para FACULDADE (1) — (N) DEPARTAMENTO (1) — (N) PROFESSOR."
        ],
        "optionExplanations": [
            "Incorreta: Chasm Trap refere-se a participações parciais (0..N) quebrando o caminho de navegação.",
            "Incorreta: não envolve entidades fracas.",
            "Correta: definição clássica de Fan Trap.",
            "Incorreta: não há relacionamento unário.",
            "Incorreta: trata-se de erro estrutural de modelagem conceitual, não BCNF."
        ],
        "solutionCode": "-- Fan Trap: FACULDADE -> (DEPTO, PROF) | Corrigido: FACULDADE -> DEPTO -> PROF"
    },
    {
        "id": "bd-mer-q30",
        "category": "bd-mer",
        "subtopic": "2.15 Metodologia e Armadilhas",
        "level": "Intermediário",
        "title": "Critério prático: Entidade versus Atributo e falsas entidades",
        "stem": "Ao analisar a especificação textual de um sistema de vendas, um analista encontra os seguintes candidatos: (I) `SistemaVendas`, (II) `RelatorioFaturamentoMensal`, (III) `CategoriaProduto(cod, descricao, aliquota)`, (IV) `DataNascimento`. Segundo a metodologia prática de Machado (Cap. 4 & 5), quais devem virar **Entidades** no MER?",
        "code": "",
        "options": [
            "I, II, III e IV.",
            "Apenas II (`RelatorioFaturamentoMensal`) e IV (`DataNascimento`).",
            "Apenas I (`SistemaVendas`) e II (`RelatorioFaturamentoMensal`).",
            "Apenas III (`CategoriaProduto`), pois possui atributos próprios e múltiplas instâncias compartilháveis pelos produtos.",
            "Nenhum deles, pois todos devem ser atributos de `CLIENTE`."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: `SistemaVendas` é o próprio sistema (fora do escopo), `RelatorioFaturamentoMensal` é uma saída/consulta e `DataNascimento` é um atributo simples; apenas `CategoriaProduto` é entidade.",
        "steps": [
            "Elimine o nome do sistema/empresa única (I) e saídas calculadas/relatórios (II).",
            "Valores atômicos sem subestrutura (IV) são atributos; conceitos com atributos próprios (cod, descricao, aliquota) compartilhados por várias ocorrências são entidades (III)."
        ],
        "optionExplanations": [
            "Incorreta: inclui o sistema, um relatório e um atributo simples.",
            "Incorreta: relatório é consulta e DataNascimento é atributo.",
            "Incorreta: são justamente os dois casos clássicos de 'falsas entidades'.",
            "Correta: aplica perfeitamente os filtros metodológicos de Machado.",
            "Incorreta: CategoriaProduto tem identidade e atributos próprios."
        ],
        "solutionCode": "-- Regra pratica: elimine Sistema/Empresa unica e Relatorios; promova itens com atributos proprios!"
    }
]


CERTO_ERRADO_BD2 = [
    {
        "id": "bd-mer-ce1",
        "category": "bd-mer",
        "subtopic": "2.2 Entidades e Conjuntos",
        "statement": "No Modelo Entidade-Relacionamento, o 'tipo de entidade' representa a intenção (esquema desenhado como retângulo no DER), enquanto o 'conjunto de entidades' representa a extensão (coleção de instâncias existentes no banco em determinado instante).",
        "answer": True,
        "steps": [
            "O tipo de entidade define o nome e os atributos comuns das ocorrências e permanece estável no esquema.",
            "O conjunto de entidades muda dinamicamente conforme novas instâncias são inseridas ou removidas."
        ],
        "keyPoint": "Tipo de entidade = intenção (esquema); Conjunto de entidades = extensão (instâncias no tempo t)."
    },
    {
        "id": "bd-mer-ce2",
        "category": "bd-mer",
        "subtopic": "2.3 Atributos Derivados",
        "statement": "Um atributo derivado, como `Idade` (calculado a partir de `DataNasc`) ou `NumeroEmpregados`, nunca deve aparecer no Diagrama Entidade-Relacionamento (DER) conceitual.",
        "answer": False,
        "steps": [
            "Na modelagem conceitual (MER), atributos derivados relevantes para o negócio SÃO representados graficamente por meio de uma elipse com borda tracejada.",
            "Somente no projeto lógico/físico decide-se se o campo será calculado sob demanda (via VIEW/SELECT) ou materializado."
        ],
        "keyPoint": "Atributo derivado é desenhado no DER com elipse tracejada; não se omite da análise conceitual."
    },
    {
        "id": "bd-mer-ce3",
        "category": "bd-mer",
        "subtopic": "2.6 Grau Ternário",
        "statement": "Todo relacionamento ternário `R(E1, E2, E3)` pode sempre ser substituído, sem nenhuma perda de informação semântica, por três relacionamentos binários diretos entre os pares `(E1, E2)`, `(E2, E3)` e `(E1, E3)`.",
        "answer": False,
        "steps": [
            "Elmasri (Seção 7.9) prova que três relacionamentos binários impõem restrições mais fracas que um relacionamento ternário.",
            "Ao recompor os dados via junção dos três binários, surgem triplas espúrias (fatos falsos que nunca ocorreram juntos)."
        ],
        "keyPoint": "1 relacionamento ternário != 3 binários; use entidade associativa com 3 ligações 1:N se precisar binarizar."
    },
    {
        "id": "bd-mer-ce4",
        "category": "bd-mer",
        "subtopic": "2.9 Atributos em Relacionamentos",
        "statement": "No mapeamento de um relacionamento 1:1 com atributo próprio (como `DataInicio` em `GERENCIA`), o atributo do relacionamento pode migrar para qualquer uma das duas tabelas participantes, dando-se preferência à entidade com participação total.",
        "answer": True,
        "steps": [
            "Como cada instância participa no máximo uma vez em um relacionamento 1:1, o atributo é funcionalmente único em ambos os lados.",
            "Colocá-lo na entidade de participação total (ex.: DEPARTAMENTO) evita valores NULL desnecessários."
        ],
        "keyPoint": "Em 1:1, chave estrangeira e atributos do relacionamento vão preferencialmente para o lado de participação total."
    },
    {
        "id": "bd-mer-ce5",
        "category": "bd-mer",
        "subtopic": "2.11 Entidade Fraca",
        "statement": "Toda entidade que possui uma chave primária composta por dois ou mais atributos é obrigatoriamente uma entidade fraca.",
        "answer": False,
        "steps": [
            "Uma entidade forte pode possuir chave composta própria sem depender de nenhuma entidade proprietária (ex.: `VEICULO` identificado por `(Estado, NumeroPlaca)`).",
            "A entidade fraca é caracterizada pela ausência de chave própria suficiente e pela dependência de existência de uma entidade proprietária."
        ],
        "keyPoint": "Chave composta ≠ Entidade fraca; entidade fraca depende da PK de outra entidade proprietária."
    },
    {
        "id": "bd-mer-ce6",
        "category": "bd-mer",
        "subtopic": "2.8 Participação Total",
        "statement": "A restrição de participação total (desenhada com linha dupla no DER de Chen) indica que toda instância daquele tipo de entidade deve obrigatoriamente participar de pelo menos uma ocorrência do relacionamento (mínimo >= 1).",
        "answer": True,
        "steps": [
            "Participação total equivale à dependência de existência: nenhuma entidade do conjunto pode existir isolada sem vínculo.",
            "Na notação `(min, max)`, participação total corresponde sempre a `min >= 1` (enquanto `min = 0` indica participação parcial)."
        ],
        "keyPoint": "Participação total = linha dupla = min >= 1; Participação parcial = linha simples = min = 0."
    },
    {
        "id": "bd-mer-ce7",
        "category": "bd-mer",
        "subtopic": "2.12 Notações ER",
        "statement": "Na notação estrutural `(min, max)` de Elmasri, os valores ficam posicionados exatamente do mesmo lado em que ficam os símbolos `1` e `N` da notação clássica de razão de cardinalidade.",
        "answer": False,
        "steps": [
            "Na razão de cardinalidade `1:N`, o `N` fica junto ao lado que recebe múltiplos (ex.: `Depto 1 — N Emp`).",
            "Na notação `(min, max)` de Elmasri, o par fica junto à própria entidade que participa: `Depto (1, N) — (1, 1) Emp`, isto é, em lados OPOSTOS aos de `1:N`."
        ],
        "keyPoint": "Razão 1:N e (min, max) de Elmasri ficam em lados opostos!"
    },
    {
        "id": "bd-mer-ce8",
        "category": "bd-mer",
        "subtopic": "2.11 Entidade Fraca",
        "statement": "Uma entidade fraca pode atuar como entidade proprietária de outra entidade fraca, formando uma cadeia de identificação em múltiplos níveis.",
        "answer": True,
        "steps": [
            "Elmasri (Seção 7.5) ressalta que a entidade proprietária de uma entidade fraca pode, por sua vez, ser outra entidade fraca.",
            "Nesse caso, a chave primária da entidade mais interna herda a chave da avó + chave parcial da mãe + sua própria chave parcial (ex.: PREDIO → ANDAR → SALA)."
        ],
        "keyPoint": "Entidades fracas podem formar cadeias hierárquicas de identificação."
    },
    {
        "id": "bd-mer-ce9",
        "category": "bd-mer",
        "subtopic": "2.13 UML para MER",
        "statement": "Em um Diagrama de Classes UML, a multiplicidade `min..max` posicionada junto à classe `B` em uma associação entre `A` e `B` indica quantos objetos de `B` podem se relacionar com um único objeto de `A` — portanto, na extremidade oposta à da notação `(min, max)` de Elmasri.",
        "answer": True,
        "steps": [
            "Na UML, lemos da classe de origem até a multiplicidade na ponta de destino (mesma convenção do Pé-de-Galinha e da razão `1:N`).",
            "Logo, `Departamento [1] — [1..*] Empregado` em UML corresponde a `Departamento (1, N) — (1, 1) Empregado` em Elmasri."
        ],
        "keyPoint": "UML e Crow's Foot colocam a multiplicidade no destino; (min, max) de Elmasri coloca junto à origem."
    },
    {
        "id": "bd-mer-ce10",
        "category": "bd-mer",
        "subtopic": "2.14 Estudo de Caso EMPRESA",
        "statement": "No banco de dados EMPRESA de Elmasri, tanto `EMPREGADO` quanto `DEPENDENTE` possuem participação parcial no relacionamento identificador `DEPENDENTES_DE`.",
        "answer": False,
        "steps": [
            "Um empregado pode não ter nenhum dependente, logo `EMPREGADO` tem participação parcial `(0, N)` em `DEPENDENTES_DE`.",
            "Já `DEPENDENTE` é uma entidade fraca e possui participação TOTAL obrigatória `(1, 1)`, pois todo dependente precisa estar vinculado a exatamente 1 empregado."
        ],
        "keyPoint": "Entidade fraca SEMPRE possui participação total no relacionamento identificador; apenas a proprietária pode ser parcial."
    }
]


CLASSICAL_BD2 = [
    {
        "id": "bd-mer-cl1",
        "module": "bd-mer",
        "source": "Machado Cap. 4 (pp. 86-93) & Elmasri Cap. 7 (7.4-7.9) — Clínica Médica com Entidade Associativa, Fraca e Recursiva",
        "title": "Modelagem MER Completa: Clínica Médica (Associativa, Fraca, Recursiva e Ternária)",
        "problem": (
            "Modele o domínio de uma clínica médica contemplando: (1) Médicos (`CRM` único, nome, especialidade), onde um médico sênior pode supervisionar vários médicos residentes (e cada residente tem no máximo 1 supervisor); "
            "(2) Pacientes (`CPF`, nome, múltiplos telefones); (3) Consultas entre Médico e Paciente com `data_hora` e `valor`, sabendo que o mesmo médico pode atender o mesmo paciente em datas diferentes e que uma consulta pode gerar múltiplos `EXAMES` solicitados; "
            "(4) Prescrição vinculando simultaneamente Médico, Paciente e Medicamento em determinada dosagem (ternário vs. associativa)."
        ),
        "idea": (
            "Use relacionamento unário 1:N (`SUPERVISIONA`) com papéis `supervisor`/`supervisionado` em `MEDICO`. "
            "Para `MEDICO × PACIENTE`, como o relacionamento precisa gerar `EXAMES` (e aceitar retorno), promova-o à Entidade Associativa `CONSULTA` incluindo `data_hora` na unicidade. "
            "Modele `ITEM_RECEITA` (ou `EXAME`) como entidade fraca de `CONSULTA` com chave parcial `num_item` (sublinhado tracejado). "
            "Para a prescrição de medicamentos em consulta, evite decompor em 3 binários; ligue `MEDICAMENTO` à própria consulta/receita ou modele um ternário promovido a entidade associativa `PRESCRICAO`."
        ),
        "code": """-- =====================================================================
-- SOLUCAO CLASSICA 1: CLINICA MEDICA (MER -> DDL SQL)
-- =====================================================================
PRAGMA foreign_keys = ON;

CREATE TABLE medico (
    crm               TEXT PRIMARY KEY,
    nome              TEXT NOT NULL,
    especialidade     TEXT NOT NULL,
    crm_supervisor    TEXT, -- Recursivo 1:N (papeis: supervisor / supervisionado)
    FOREIGN KEY (crm_supervisor) REFERENCES medico(crm)
);

CREATE TABLE paciente (
    cpf  TEXT PRIMARY KEY,
    nome TEXT NOT NULL
);

CREATE TABLE paciente_telefone ( -- Atributo multivalorado {Telefones}
    cpf      TEXT NOT NULL,
    telefone TEXT NOT NULL,
    PRIMARY KEY (cpf, telefone),
    FOREIGN KEY (cpf) REFERENCES paciente(cpf) ON DELETE CASCADE
);

-- Entidade Associativa CONSULTA (resolve N:M + permite retorno + gera dependentes)
CREATE TABLE consulta (
    id_consulta  INTEGER PRIMARY KEY,
    crm_medico   TEXT NOT NULL,
    cpf_paciente TEXT NOT NULL,
    data_hora    TEXT NOT NULL,
    valor        REAL NOT NULL CHECK (valor >= 0),
    UNIQUE (crm_medico, cpf_paciente, data_hora),
    FOREIGN KEY (crm_medico)   REFERENCES medico(crm),
    FOREIGN KEY (cpf_paciente) REFERENCES paciente(cpf)
);

-- Entidade Fraca ligada a CONSULTA (participacao total, chave parcial num_item)
CREATE TABLE item_exame (
    id_consulta INTEGER NOT NULL,
    num_item    INTEGER NOT NULL, -- Chave parcial dentro da mesma consulta
    nome_exame  TEXT NOT NULL,
    urgente     INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (id_consulta, num_item),
    FOREIGN KEY (id_consulta) REFERENCES consulta(id_consulta) ON DELETE CASCADE
);""",
        "trace": (
            "Verificação dos invariantes do MER:\n"
            "• Recursividade: `medico.crm_supervisor` aceita NULL (médicos sêniores sem supervisor -> min=0) e aponta para `medico(crm)`.\n"
            "• Multivaloração: `{Telefones}` isolado em `paciente_telefone` com PK `(cpf, telefone)`.\n"
            "• Associativa temporal: `UNIQUE(crm_medico, cpf_paciente, data_hora)` permite múltiplas consultas ao longo do tempo e barra apenas colisão exata no mesmo horário.\n"
            "• Entidade fraca: `item_exame` não existe sem `consulta`, tem PK `(id_consulta, num_item)` e `ON DELETE CASCADE`."
        )
    },
    {
        "id": "bd-mer-cl2",
        "module": "bd-mer",
        "source": "Elmasri & Navathe Cap. 7 (Seção 7.6, pp. 164-165) — Análise Completa do Banco EMPRESA",
        "title": "Anatomia Integral do Banco EMPRESA (Elmasri): Cardinalidades, (min, max) e Restrições",
        "problem": (
            "Dado o enunciado completo do banco `EMPRESA` de Elmasri: cada departamento possui nome e número únicos, múltiplas localizações e um gerente (empregado) com data de início; "
            "cada departamento controla projetos (nome e número únicos, localização); cada empregado tem CPF único, nome completo composto, endereço, salário, sexo, data de nascimento, trabalha para um departamento, pode ter um supervisor e trabalha em vários projetos (registrando horas semanais); "
            "e cada empregado pode possuir dependentes identificados pelo primeiro nome junto ao empregado. Determine todas as restrições `(min, max)` e derive o DDL SQL completo com consultas de verificação."
        ),
        "idea": (
            "Mapeie sistematicamente cada par de participação: "
            "`TRABALHA_PARA` é `EMPREGADO (1,1) — (1,N) DEPARTAMENTO`; "
            "`GERENCIA` é `EMPREGADO (0,1) — (1,1) DEPARTAMENTO`; "
            "`CONTROLA` é `DEPARTAMENTO (0,N) — (1,1) PROJETO`; "
            "`TRABALHA_EM` é `EMPREGADO (1,N) — (1,N) PROJETO`; "
            "`SUPERVISIONA` é `EMPREGADO[supervisor] (0,N) — (0,1) EMPREGADO[supervisionado]`; "
            "`DEPENDENTES_DE` é `EMPREGADO (0,N) — (1,1) DEPENDENTE`."
        ),
        "code": """-- =====================================================================
-- SOLUCAO CLASSICA 2: BANCO EMPRESA COMPLETO (ELMASRI CAP. 7.6)
-- =====================================================================
PRAGMA foreign_keys = ON;

CREATE TABLE departamento (
    dnumero     INTEGER PRIMARY KEY,
    dnome       TEXT NOT NULL UNIQUE,
    cpf_gerente TEXT UNIQUE,      -- GERENCIA: (0,1) do lado de empregado
    data_inicio TEXT
);

CREATE TABLE depto_localizacoes (
    dnumero INTEGER NOT NULL,
    dlocal  TEXT NOT NULL,
    PRIMARY KEY (dnumero, dlocal),
    FOREIGN KEY (dnumero) REFERENCES departamento(dnumero) ON DELETE CASCADE
);

CREATE TABLE empregado (
    cpf            TEXT PRIMARY KEY,
    pnome          TEXT NOT NULL,
    minicial       TEXT,
    unome          TEXT NOT NULL,
    datanasc       TEXT,
    endereco       TEXT,
    sexo           TEXT CHECK (sexo IN ('M', 'F')),
    salario        REAL NOT NULL CHECK (salario > 0),
    cpf_supervisor TEXT,          -- SUPERVISIONA: (0,1) supervisionado
    dnr            INTEGER NOT NULL, -- TRABALHA_PARA: (1,1) total
    FOREIGN KEY (cpf_supervisor) REFERENCES empregado(cpf),
    FOREIGN KEY (dnr)            REFERENCES departamento(dnumero)
);

CREATE TABLE projeto (
    pnumero INTEGER PRIMARY KEY,
    pnome   TEXT NOT NULL UNIQUE,
    plocal  TEXT NOT NULL,
    dnum    INTEGER NOT NULL,     -- CONTROLA: (1,1) total do projeto
    FOREIGN KEY (dnum) REFERENCES departamento(dnumero)
);

CREATE TABLE trabalha_em (
    ecpf  TEXT NOT NULL,
    pno   INTEGER NOT NULL,
    horas REAL NOT NULL CHECK (horas > 0),
    PRIMARY KEY (ecpf, pno),
    FOREIGN KEY (ecpf) REFERENCES empregado(cpf),
    FOREIGN KEY (pno)  REFERENCES projeto(pnumero)
);

CREATE TABLE dependente (
    ecpf            TEXT NOT NULL,
    nome_dependente TEXT NOT NULL,
    sexo            TEXT CHECK (sexo IN ('M', 'F')),
    datanasc        TEXT,
    parentesco      TEXT NOT NULL,
    PRIMARY KEY (ecpf, nome_dependente),
    FOREIGN KEY (ecpf) REFERENCES empregado(cpf) ON DELETE CASCADE
);

-- Atributo derivado NumeroEmpregados via consulta agregada:
SELECT d.dnumero, d.dnome, COUNT(e.cpf) AS numero_empregados
FROM departamento d
LEFT JOIN empregado e ON e.dnr = d.dnumero
GROUP BY d.dnumero, d.dnome
ORDER BY d.dnumero;""",
        "trace": (
            "Conferência das 6 restrições estruturais (min, max):\n"
            "1) TRABALHA_PARA: EMP(1,1) — DEPTO(1,N) -> `empregado.dnr NOT NULL`.\n"
            "2) GERENCIA: EMP(0,1) — DEPTO(1,1) -> `departamento.cpf_gerente UNIQUE` (+ `NOT NULL` em produção após carga inicial).\n"
            "3) CONTROLA: DEPTO(0,N) — PROJ(1,1) -> `projeto.dnum NOT NULL`.\n"
            "4) TRABALHA_EM: EMP(1,N) — PROJ(1,N) -> PK `(ecpf, pno)` com atributo `horas`.\n"
            "5) SUPERVISIONA: EMP[sup](0,N) — EMP[sub](0,1) -> `cpf_supervisor` anulável.\n"
            "6) DEPENDENTES_DE: EMP(0,N) — DEP(1,1) -> PK `(ecpf, nome_dependente)` + `ON DELETE CASCADE`."
        )
    }
]


SIMULADO_BD2 = {
    "id": "bd-sim-2",
    "title": "Simulado Oficial MPIBD 02 — Modelo Entidade-Relacionamento (MER)",
    "subtitle": "Avaliação oficial (10,0 pts · 2h): 10 MCQs de MER + Modelagem (min, max) + Caça aos Bugs em DDL/MER + 2 Consultas SQLite (Entidade Fraca/Associativa e Esquema EMPRESA).",
    "durationSec": 7200,
    "questions": [
        {
            "id": "bd-s2-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Intenção vs. Extensão em Entidades",
            "prompt": "<p>No Modelo Entidade-Relacionamento (Elmasri Cap. 7), quando novas tuplas são inseridas no banco de dados sem alterar o esquema gráfico desenhado no DER, o que se modifica?</p>",
            "code": "",
            "options": [
                "O tipo de entidade (intenção), pois cada inserção cria um novo retângulo.",
                "O conjunto de entidades (extensão), mantendo inalterado o tipo de entidade.",
                "A chave parcial da entidade forte.",
                "O grau de todos os relacionamentos do diagrama.",
                "O domínio matemático de definição de todos os atributos."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: o retângulo (tipo de entidade) pertence ao esquema e permanece estável.",
                "Correta! Inserções e exclusões alteram o conjunto de entidades (extensão no tempo t), não o tipo de entidade (intenção).",
                "Incorreta: entidades fortes possuem chave própria, não chave parcial.",
                "Incorreta: o grau depende da definição do tipo de relacionamento no esquema.",
                "Incorreta: o domínio de valores é definido no tipo do atributo."
            ]
        },
        {
            "id": "bd-s2-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Classificação de Atributos no DER de Chen",
            "prompt": "<p>Um aluno possui <code>Endereco(Rua, Numero, Bairro, Cidade, CEP)</code>, múltiplos números de <code>{Telefone}</code> e uma <code>Idade</code> calculada a partir da <code>DataNasc</code>. No DER de Chen, esses três atributos são classificados, respectivamente, como:</p>",
            "code": "",
            "options": [
                "Multivalorado, composto e simples.",
                "Simples, chave candidata e multivalorado.",
                "Derivado, complexo e chave parcial.",
                "Composto, multivalorado (elipse dupla) e derivado (elipse tracejada).",
                "Complexo, derivado e chave composta."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: inverteu composto e multivalorado e omitiu derivado.",
                "Incorreta: Endereco está decomposto em 5 partes, logo não é simples.",
                "Incorreta: Idade não é chave parcial nem Endereco é derivado.",
                "Correta! Endereco divide-se em subcampos (composto); {Telefone} aceita múltiplos valores (elipse dupla); Idade é calculada (elipse tracejada).",
                "Incorreta: Idade não é chave composta."
            ]
        },
        {
            "id": "bd-s2-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Papéis em Relacionamento Recursivo",
            "prompt": "<p>Qual é a função dos <strong>nomes de papéis (roles)</strong> em um relacionamento do tipo <code>DISCIPLINA — PRE_REQUISITO — DISCIPLINA</code>?</p>",
            "code": "",
            "options": [
                "Distinguir as diferentes funções desempenhadas pelo mesmo tipo de entidade em cada extremidade da associação (ex.: disciplina-alvo vs. disciplina pré-requisito).",
                "Indicar qual SGBD executará a consulta SQL.",
                "Transformar automaticamente um relacionamento N:M em 1:1.",
                "Substituir o uso de chaves primárias na tabela resultante.",
                "Definir atributos derivados dentro do losango."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Em relacionamentos recursivos (grau 1), os nomes de papel são obrigatórios para eliminar ambiguidade de sentido.",
                "Incorreta: MER é independente de SGBD.",
                "Incorreta: papéis não alteram a cardinalidade.",
                "Incorreta: chaves primárias continuam obrigatórias.",
                "Incorreta: papéis rotulam as arestas participantes, não atributos."
            ]
        },
        {
            "id": "bd-s2-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Relacionamento Ternário vs. Três Binários",
            "prompt": "<p>Por que Elmasri (Seção 7.9) afirma que um relacionamento ternário <code>FORNECIMENTO(Fornecedor, Peça, Projeto)</code> <strong>não</strong> equivale a três relacionamentos binários separados?</p>",
            "code": "",
            "options": [
                "Porque três relacionamentos binários não permitem junção natural em SQL.",
                "Porque relacionamentos binários são proibidos no modelo relacional.",
                "Porque relacionamentos ternários sempre têm cardinalidade 1:1:1.",
                "Porque entidades participantes de ternários não possuem atributos-chave.",
                "Porque os três binários perdem o vínculo simultâneo da tripla (f, p, j), podendo gerar combinações espúrias (fatos falsos) ao serem recombinados."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: o join é sintaticamente possível, mas produz linhas falsas.",
                "Incorreta: relacionamentos binários são os mais comuns.",
                "Incorreta: ternários frequentemente são N:M:P.",
                "Incorreta: as entidades participantes mantêm suas chaves normalmente.",
                "Correta! Saber que F atende J, F fornece P e J usa P não prova que F entregou P para J."
            ]
        },
        {
            "id": "bd-s2-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Atributos em Relacionamentos por Cardinalidade",
            "prompt": "<p>No relacionamento <code>FUNCIONARIO (N) — ALOCADO_EM — (1) SETOR</code>, o atributo <code>DataAlocacao</code> pertence ao relacionamento. Ao mapear para tabelas relacionais, onde ele deve ser armazenado?</p>",
            "code": "",
            "options": [
                "Na tabela SETOR (lado 1).",
                "Exclusivamente em uma nova tabela associativa com chave tripla.",
                "Na tabela FUNCIONARIO (lado N), junto à chave estrangeira do setor.",
                "Em um atributo multivalorado de SETOR.",
                "Deve ser removido na conversão relacional."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: um setor possui vários funcionários com datas distintas.",
                "Incorreta: tabela associativa obrigatória aplica-se a relacionamentos N:M.",
                "Correta! Em 1:N, atributos do relacionamento migram obrigatoriamente para o lado N junto com a FK.",
                "Incorreta: modelo relacional não admite atributos multivalorados diretos (1FN).",
                "Incorreta: removeria um dado do domínio."
            ]
        },
        {
            "id": "bd-s2-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Entidade Fraca e Chave Parcial",
            "prompt": "<p>Sobre o tipo de entidade fraca <code>DEPENDENTE</code> ligado a <code>EMPREGADO</code> pelo relacionamento <code>DEPENDENTES_DE</code>, assinale a alternativa correta:</p>",
            "code": "",
            "options": [
                "DEPENDENTE possui participação total obrigatória em DEPENDENTES_DE, chave parcial sublinhada tracejada e sua PK completa é formada pela junção com a PK de EMPREGADO.",
                "DEPENDENTE possui participação parcial em DEPENDENTES_DE e chave primária própria global.",
                "DEPENDENTE é desenhado como losango simples e não pode possuir atributos próprios.",
                "Dois empregados distintos nunca podem cadastrar dependentes com o mesmo primeiro nome.",
                "Toda entidade com chave composta é obrigatoriamente uma entidade fraca."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Resume todos os requisitos estruturais de entidade fraca (Elmasri 7.5).",
                "Incorreta: entidade fraca tem participação total obrigatória e não possui chave global isolada.",
                "Incorreta: é desenhada como retângulo duplo e possui atributos próprios.",
                "Incorreta: a chave parcial distingue apenas dentro de uma mesma proprietária; nomes iguais em empregados diferentes são válidos.",
                "Incorreta: entidades fortes também podem ter chaves compostas (ex.: VEICULO(estado, placa))."
            ]
        },
        {
            "id": "bd-s2-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Leitura da Notação Pé-de-Galinha (Crow's Foot)",
            "prompt": "<p>No diagrama Pé-de-Galinha <code>EMPRESA |O————|&lt; FUNCIONARIO</code> (<code>|O</code> junto a <code>EMPRESA</code> e <code>|&lt;</code> junto a <code>FUNCIONARIO</code>), qual é a interpretação correta?</p>",
            "code": "",
            "options": [
                "Trata-se de um relacionamento N:M com participação obrigatória nos dois lados.",
                "Cada empresa possui 0 ou 1 funcionário; cada funcionário trabalha em 1 ou muitas empresas.",
                "Cada empresa possui exatamente 1 funcionário; cada funcionário trabalha em exatamente 1 empresa.",
                "Cada empresa possui 1 ou muitos funcionários (`1..N`); cada funcionário trabalha em 0 ou 1 empresa (`0..1`).",
                "Nenhum funcionário pode existir sem trabalhar para várias empresas."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: só há pé-de-galinha em uma ponta (`FUNCIONARIO`).",
                "Incorreta: inverteu os dois lados da leitura.",
                "Incorreta: `||` seria exatamente 1, não `|<` nem `O|`.",
                "Correta! Junto a FUNCIONARIO há `|<` (1..N funcionários por empresa); junto a EMPRESA há `O|` (0..1 empresa por funcionário).",
                "Incorreta: o funcionário liga-se no máximo a 1 empresa (`0..1`)."
            ]
        },
        {
            "id": "bd-s2-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "UML vs. MER de Elmasri",
            "prompt": "<p>Ao traduzir o esquema <code>EMPREGADO (1,1) — TRABALHA_PARA — (1,N) DEPARTAMENTO</code> (notação de Elmasri) para um Diagrama de Classes UML, como ficam as multiplicidades nas extremidades da associação?</p>",
            "code": "",
            "options": [
                "1..1 junto à classe Empregado e 1..* junto à classe Departamento.",
                "0..1 junto à classe Empregado e 0..* junto à classe Departamento.",
                "1..* junto à classe Empregado e 1 (ou 1..1) junto à classe Departamento.",
                "0..* em ambas as extremidades.",
                "A UML não representa multiplicidade em associações binárias."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: manteve a posição de Elmasri, esquecendo que na UML a multiplicidade fica na ponta oposta!",
                "Incorreta: alterou participação total (min=1) para parcial (min=0).",
                "Correta! Na UML, quantos empregados por departamento (`1..*`) fica junto a Empregado, e quantos departamentos por empregado (`1`) fica junto a Departamento.",
                "Incorreta: tornaria o relacionamento N:M parcial.",
                "Incorreta: multiplicidade é padrão essencial de associações UML."
            ]
        },
        {
            "id": "bd-s2-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Estudo de Caso EMPRESA (Elmasri)",
            "prompt": "<p>No esquema conceitual <code>EMPRESA</code> de Elmasri (Cap. 7.6), qual relacionamento liga <code>DEPARTAMENTO</code> a <code>PROJETO</code>, e qual é a participação de <code>PROJETO</code> nesse relacionamento?</p>",
            "code": "",
            "options": [
                "TRABALHA_EM (N:M), participação parcial de PROJETO.",
                "DEPENDENTES_DE (1:N), pois PROJETO é entidade fraca.",
                "GERENCIA (1:1), participação parcial de PROJETO.",
                "SUPERVISIONA (1:N), participação total de DEPARTAMENTO.",
                "CONTROLA (1:N), participação total obrigatória de PROJETO (todo projeto é controlado por exatamente 1 departamento)."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: TRABALHA_EM liga EMPREGADO a PROJETO.",
                "Incorreta: PROJETO possui chaves próprias (Nome e Numero), sendo entidade forte.",
                "Incorreta: GERENCIA liga EMPREGADO a DEPARTAMENTO.",
                "Incorreta: SUPERVISIONA é recursivo em EMPREGADO.",
                "Correta! DEPARTAMENTO (0,N) — CONTROLA — (1,1) PROJETO."
            ]
        },
        {
            "id": "bd-s2-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Armadilhas de Modelagem (Fan Trap)",
            "prompt": "<p>Um projetista conectou <code>HOSPITAL (1) — (N) ALA</code> e <code>HOSPITAL (1) — (N) LEITO</code>, omitindo qualquer conexão direta entre <code>ALA</code> e <code>LEITO</code>. Qual erro conceitual ocorreu?</p>",
            "code": "",
            "options": [
                "Criação indevida de entidade associativa ternária.",
                "Fan Trap (armadilha de leque): não é possível descobrir em qual ALA um determinado LEITO está instalado.",
                "Uso excessivo de atributos derivados.",
                "Chasm Trap provocada por chave composta.",
                "Violação da participação total da entidade fraca."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: não há relacionamento ternário.",
                "Correta! Duas ligações 1:N partindo de HOSPITAL sem ligação ALA→LEITO causam Fan Trap.",
                "Incorreta: não trata de atributos derivados.",
                "Incorreta: Chasm Trap envolve participações opcionais (min=0) em caminhos sequenciais.",
                "Incorreta: o erro é a ausência da aresta direta ALA—LEITO."
            ]
        },
        {
            "id": "bd-s2-q11",
            "part": 2,
            "type": "model",
            "points": 1.0,
            "title": "Modelagem Estrutural (min, max) e Razão de Cardinalidade",
            "prompt": (
                "<p>Analise a seguinte regra de negócio de uma Universidade:</p>"
                "<blockquote><em>\"Todo <code>PROFESSOR</code> deve estar lotado obrigatoriamente em exatamente um <code>COLEGIADO</code>. "
                "Um <code>COLEGIADO</code> só pode existir no sistema se possuir pelo menos 3 professores lotados, sem limite máximo.\"</em></blockquote>"
                "<p>Determine a notação estrutural <code>(min, max)</code> de Elmasri junto a cada entidade e a razão de cardinalidade do relacionamento <code>LOTADO_EM</code>.</p>"
            ),
            "partAPrompt": "Parte A (0,6 pt): Escreva exatamente no formato `(min,max) em PROFESSOR | (min,max) em COLEGIADO | Razão` (sem espaços dentro dos parênteses, ex.: `(X,Y) em PROFESSOR | (W,Z) em COLEGIADO | N:1`):",
            "partAPoints": 0.6,
            "expectedOutput": "(1,1) em PROFESSOR | (3,N) em COLEGIADO | N:1",
            "partBPrompt": "Parte B (0,4 pt): Justifique por que o par `(3,N)` fica junto a `COLEGIADO` na notação de Elmasri (e onde ficaria o `N` na razão de cardinalidade clássica de Chen) e explique por que `FOREIGN KEY NOT NULL` sozinho em SQL não garante o mínimo 3.",
            "partBPoints": 0.4,
            "partBKeywords": ["colegiado", "professor", "3", "oposto", "not null", "trigger"],
            "partBModel": "Na notação (min, max) de Elmasri, cada par é posicionado junto à própria entidade participante: como um COLEGIADO aparece de 3 a N vezes em LOTADO_EM, (3,N) fica junto a COLEGIADO; já um PROFESSOR aparece exatamente 1 vez, logo (1,1) fica junto a PROFESSOR. Na razão clássica de Chen (N:1), os símbolos ficam nos lados opostos (N em PROFESSOR e 1 em COLEGIADO). Em SQL, NOT NULL na FK em PROFESSOR garante apenas o (1,1) do professor, mas não impede um colegiado com 0, 1 ou 2 professores — impor min=3 exige TRIGGER ou ASSERTION.",
            "modelCode": "-- Elmasri: PROFESSOR (1,1) --- <LOTADO_EM> --- (3,N) COLEGIADO\n-- Chen:    PROFESSOR =(N)= <LOTADO_EM> =(1)= COLEGIADO\n-- SQL: FK NOT NULL garante (1,1) em PROFESSOR; min=3 em COLEGIADO exige TRIGGER."
        },
        {
            "id": "bd-s2-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: Tradução do MER EMPRESA para SQL DDL",
            "prompt": "<p>O script SQL abaixo deveria traduzir fielmente as regras do MER <code>EMPRESA</code> (Elmasri): <code>TRABALHA_PARA</code> (N:1, participação total de EMPREGADO), <code>TRABALHA_EM</code> (N:M com atributo <code>horas</code>), <code>DEPENDENTE</code> (entidade fraca de EMPREGADO) e <code>SUPERVISIONA</code> (1:N recursivo). Encontre os <strong>4 bugs</strong> de modelagem indicando a linha e a correção.</p>",
            "numberedCode": [
                "CREATE TABLE departamento (",
                "    dnumero INTEGER PRIMARY KEY,",
                "    dnome   TEXT NOT NULL UNIQUE",
                ");",
                "",
                "CREATE TABLE empregado (",
                "    cpf            TEXT PRIMARY KEY,",
                "    nome           TEXT NOT NULL,",
                "    dnr            INTEGER UNIQUE,",
                "    cpf_supervisor INTEGER,",
                "    FOREIGN KEY (dnr) REFERENCES departamento(dnumero)",
                ");",
                "",
                "CREATE TABLE projeto (",
                "    pnumero INTEGER PRIMARY KEY,",
                "    pnome   TEXT NOT NULL",
                ");",
                "",
                "CREATE TABLE trabalha_em (",
                "    ecpf  TEXT NOT NULL,",
                "    pno   INTEGER NOT NULL,",
                "    horas REAL NOT NULL,",
                "    PRIMARY KEY (ecpf)",
                ");",
                "",
                "CREATE TABLE dependente (",
                "    ecpf            TEXT,",
                "    nome_dependente TEXT NOT NULL,",
                "    parentesco      TEXT NOT NULL,",
                "    PRIMARY KEY (nome_dependente),",
                "    FOREIGN KEY (ecpf) REFERENCES empregado(cpf)",
                ");"
            ],
            "bugs": [
                {
                    "line": 9,
                    "altLines": [],
                    "problem": "Em `empregado.dnr`, `UNIQUE` transforma TRABALHA_PARA de N:1 em 1:1 (apenas 1 empregado por depto) e falta `NOT NULL` para garantir a participação total.",
                    "explanation": "Remover `UNIQUE` e declarar `dnr INTEGER NOT NULL` para preservar N:1 com participação total de EMPREGADO.",
                    "fix": "dnr INTEGER NOT NULL,",
                    "keywords": ["unique", "not null", "dnr", "1:1", "participacao"]
                },
                {
                    "line": 10,
                    "altLines": [],
                    "problem": "Tipo incompatível e falta da FK recursiva: `cpf_supervisor` está como `INTEGER` (enquanto `empregado.cpf` é `TEXT`) e não possui `FOREIGN KEY (cpf_supervisor) REFERENCES empregado(cpf)`.",
                    "explanation": "Alterar o tipo de `cpf_supervisor` para `TEXT` e adicionar `FOREIGN KEY (cpf_supervisor) REFERENCES empregado(cpf)` para modelar SUPERVISIONA.",
                    "fix": "cpf_supervisor TEXT REFERENCES empregado(cpf),",
                    "keywords": ["cpf_supervisor", "text", "foreign key", "recursiv", "references"]
                },
                {
                    "line": 23,
                    "altLines": [],
                    "problem": "Em `trabalha_em`, `PRIMARY KEY (ecpf)` impede que um empregado trabalhe em mais de um projeto (destruindo a cardinalidade N:M).",
                    "explanation": "Usar chave primária composta `PRIMARY KEY (ecpf, pno)` além das FKs para `empregado` e `projeto`.",
                    "fix": "PRIMARY KEY (ecpf, pno),",
                    "keywords": ["primary key", "ecpf, pno", "composta", "n:m", "23"]
                },
                {
                    "line": 30,
                    "altLines": [27],
                    "problem": "Em `dependente` (entidade fraca), `PRIMARY KEY (nome_dependente)` ignora a proprietária (e `ecpf` aceita NULL na linha 27), impedindo dois empregados de terem dependentes homônimos.",
                    "explanation": "Declarar `ecpf TEXT NOT NULL`, usar chave composta `PRIMARY KEY (ecpf, nome_dependente)` e `ON DELETE CASCADE` na FK.",
                    "fix": "ecpf TEXT NOT NULL ... PRIMARY KEY (ecpf, nome_dependente) ... ON DELETE CASCADE",
                    "keywords": ["ecpf, nome_dependente", "dependente", "fraca", "composta", "cascade", "not null"]
                }
            ]
        },
        {
            "id": "bd-s2-q13",
            "part": 2,
            "type": "sql",
            "points": 1.0,
            "title": "SQLite na Prática: Entidade Associativa + Entidade Fraca (Clínica)",
            "prompt": (
                "<p>Dado o esquema SQLite abaixo — onde <code>consulta</code> é a entidade associativa entre <code>medico</code> e <code>paciente</code>, e <code>item_receita</code> é a entidade fraca identificada por <code>(id_consulta, num_item)</code> — escreva uma consulta <code>SELECT</code> que retorne:</p>"
                "<ul>"
                "<li>As colunas: <code>m.nome AS medico</code>, <code>p.nome AS paciente</code>, <code>c.data_consulta</code>, <code>ir.num_item</code>, <code>ir.medicamento</code>.</li>"
                "<li>Apenas itens de receitas oriundos de consultas com <code>c.valor &gt;= 200.0</code>.</li>"
                "<li>Ordenação determinística por <code>c.data_consulta ASC</code>, <code>c.id_consulta ASC</code>, <code>ir.num_item ASC</code>.</li>"
                "</ul>"
            ),
            "schemaSql": (
                "CREATE TABLE medico (crm TEXT PRIMARY KEY, nome TEXT NOT NULL);\n"
                "CREATE TABLE paciente (cpf TEXT PRIMARY KEY, nome TEXT NOT NULL);\n"
                "CREATE TABLE consulta (\n"
                "    id_consulta INTEGER PRIMARY KEY,\n"
                "    crm_medico TEXT NOT NULL,\n"
                "    cpf_paciente TEXT NOT NULL,\n"
                "    data_consulta TEXT NOT NULL,\n"
                "    valor REAL NOT NULL,\n"
                "    FOREIGN KEY (crm_medico) REFERENCES medico(crm),\n"
                "    FOREIGN KEY (cpf_paciente) REFERENCES paciente(cpf)\n"
                ");\n"
                "CREATE TABLE item_receita (\n"
                "    id_consulta INTEGER NOT NULL,\n"
                "    num_item INTEGER NOT NULL,\n"
                "    medicamento TEXT NOT NULL,\n"
                "    PRIMARY KEY (id_consulta, num_item),\n"
                "    FOREIGN KEY (id_consulta) REFERENCES consulta(id_consulta) ON DELETE CASCADE\n"
                ");"
            ),
            "seedSql": (
                "INSERT INTO medico VALUES ('CRM1', 'Dra. Helena'), ('CRM2', 'Dr. Rafael');\n"
                "INSERT INTO paciente VALUES ('111', 'Lucas'), ('222', 'Mariana');\n"
                "INSERT INTO consulta VALUES\n"
                "    (1, 'CRM1', '111', '2026-05-10', 250.0),\n"
                "    (2, 'CRM2', '222', '2026-05-11', 150.0),\n"
                "    (3, 'CRM1', '222', '2026-05-12', 300.0);\n"
                "INSERT INTO item_receita VALUES\n"
                "    (1, 1, 'Amoxicilina'),\n"
                "    (1, 2, 'Dipirona'),\n"
                "    (2, 1, 'Ibuprofeno'),\n"
                "    (3, 1, 'Omeprazol');"
            ),
            "starter": (
                "SELECT m.nome AS medico, p.nome AS paciente, c.data_consulta, ir.num_item, ir.medicamento\n"
                "FROM item_receita ir\n"
                "-- Complete os JOINs, o filtro WHERE c.valor >= 200.0 e o ORDER BY\n"
            ),
            "modelCode": (
                "SELECT m.nome AS medico, p.nome AS paciente, c.data_consulta, ir.num_item, ir.medicamento\n"
                "FROM item_receita ir\n"
                "JOIN consulta c ON c.id_consulta = ir.id_consulta\n"
                "JOIN medico m   ON m.crm = c.crm_medico\n"
                "JOIN paciente p ON p.cpf = c.cpf_paciente\n"
                "WHERE c.valor >= 200.0\n"
                "ORDER BY c.data_consulta ASC, c.id_consulta ASC, ir.num_item ASC;"
            ),
            "expectedRows": [
                ["Dra. Helena", "Lucas", "2026-05-10", 1, "Amoxicilina"],
                ["Dra. Helena", "Lucas", "2026-05-10", 2, "Dipirona"],
                ["Dra. Helena", "Mariana", "2026-05-12", 1, "Omeprazol"]
            ],
            "solutionNote": "A consulta parte da entidade fraca `item_receita`, junta com a entidade associativa `consulta` via sua parte identificadora `id_consulta`, alcança `medico` e `paciente`, filtra `valor >= 200.0` (excluindo a consulta 2) e ordena deterministicamente."
        },
        {
            "id": "bd-s2-q14",
            "part": 2,
            "type": "sql",
            "points": 2.0,
            "title": "SQLite na Prática: Consulta Analítica no Esquema EMPRESA (Elmasri)",
            "prompt": (
                "<p>Considere o mini esquema <code>EMPRESA</code> (Elmasri) abaixo, contendo <code>departamento</code>, <code>empregado</code>, <code>projeto</code>, <code>trabalha_em</code> e <code>dependente</code>.</p>"
                "<p>Escreva uma consulta SQL que liste, para cada empregado que trabalhe pelo menos <strong>15 horas totais</strong> em projetos:</p>"
                "<ul>"
                "<li><code>e.nome AS empregado</code></li>"
                "<li><code>d.dnome AS departamento</code></li>"
                "<li><code>SUM(t.horas) AS total_horas</code></li>"
                "<li><code>(SELECT COUNT(*) FROM dependente dep WHERE dep.ecpf = e.cpf) AS qtd_dependentes</code></li>"
                "</ul>"
                "<p>Ordene o resultado por <code>total_horas DESC</code> e, em caso de empate, por <code>e.nome ASC</code>.</p>"
            ),
            "schemaSql": (
                "CREATE TABLE departamento (dnumero INTEGER PRIMARY KEY, dnome TEXT NOT NULL UNIQUE);\n"
                "CREATE TABLE empregado (\n"
                "    cpf TEXT PRIMARY KEY,\n"
                "    nome TEXT NOT NULL,\n"
                "    dnr INTEGER NOT NULL,\n"
                "    FOREIGN KEY (dnr) REFERENCES departamento(dnumero)\n"
                ");\n"
                "CREATE TABLE projeto (\n"
                "    pnumero INTEGER PRIMARY KEY,\n"
                "    pnome TEXT NOT NULL,\n"
                "    dnum INTEGER NOT NULL,\n"
                "    FOREIGN KEY (dnum) REFERENCES departamento(dnumero)\n"
                ");\n"
                "CREATE TABLE trabalha_em (\n"
                "    ecpf TEXT NOT NULL,\n"
                "    pno INTEGER NOT NULL,\n"
                "    horas REAL NOT NULL,\n"
                "    PRIMARY KEY (ecpf, pno),\n"
                "    FOREIGN KEY (ecpf) REFERENCES empregado(cpf),\n"
                "    FOREIGN KEY (pno) REFERENCES projeto(pnumero)\n"
                ");\n"
                "CREATE TABLE dependente (\n"
                "    ecpf TEXT NOT NULL,\n"
                "    nome_dependente TEXT NOT NULL,\n"
                "    parentesco TEXT NOT NULL,\n"
                "    PRIMARY KEY (ecpf, nome_dependente),\n"
                "    FOREIGN KEY (ecpf) REFERENCES empregado(cpf) ON DELETE CASCADE\n"
                ");"
            ),
            "seedSql": (
                "INSERT INTO departamento VALUES (5, 'Pesquisa'), (4, 'Administracao');\n"
                "INSERT INTO empregado VALUES\n"
                "    ('111', 'Ana', 5),\n"
                "    ('222', 'Bruno', 5),\n"
                "    ('333', 'Carla', 4),\n"
                "    ('444', 'Diego', 4);\n"
                "INSERT INTO projeto VALUES (1, 'ProdutoX', 5), (2, 'ProdutoY', 5), (10, 'Informatizacao', 4);\n"
                "INSERT INTO trabalha_em VALUES\n"
                "    ('111', 1, 20.0),\n"
                "    ('111', 2, 15.0),\n"
                "    ('222', 1, 10.0),\n"
                "    ('333', 10, 25.0),\n"
                "    ('444', 10, 15.0);\n"
                "INSERT INTO dependente VALUES\n"
                "    ('111', 'Joao', 'Filho'),\n"
                "    ('111', 'Maria', 'Filha'),\n"
                "    ('333', 'Pedro', 'Conjuge');"
            ),
            "starter": (
                "SELECT e.nome AS empregado,\n"
                "       d.dnome AS departamento,\n"
                "       SUM(t.horas) AS total_horas,\n"
                "       (SELECT COUNT(*) FROM dependente dep WHERE dep.ecpf = e.cpf) AS qtd_dependentes\n"
                "FROM empregado e\n"
                "-- Complete os JOINs, GROUP BY, HAVING e ORDER BY\n"
            ),
            "modelCode": (
                "SELECT e.nome AS empregado,\n"
                "       d.dnome AS departamento,\n"
                "       SUM(t.horas) AS total_horas,\n"
                "       (SELECT COUNT(*) FROM dependente dep WHERE dep.ecpf = e.cpf) AS qtd_dependentes\n"
                "FROM empregado e\n"
                "JOIN departamento d ON d.dnumero = e.dnr\n"
                "JOIN trabalha_em t  ON t.ecpf = e.cpf\n"
                "GROUP BY e.cpf, e.nome, d.dnome\n"
                "HAVING SUM(t.horas) >= 15.0\n"
                "ORDER BY total_horas DESC, e.nome ASC;"
            ),
            "expectedRows": [
                ["Ana", "Pesquisa", 35.0, 2],
                ["Carla", "Administracao", 25.0, 1],
                ["Diego", "Administracao", 15.0, 0]
            ],
            "solutionNote": "Usar subconsulta escalar para contar `dependente` evita a multiplicação cartesiana de linhas entre `trabalha_em` e `dependente` que distorceria `SUM(t.horas)`. Bruno (10h) é filtrado pelo HAVING, e Ana (35h, 2 dep), Carla (25h, 1 dep) e Diego (15h, 0 dep) vêm na ordem exata."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo bd-mer."""
    return {
        "topics": TOPICS_BD2,
        "mcqs": MCQ_BD2,
        "certo_errado": CERTO_ERRADO_BD2,
        "classical": CLASSICAL_BD2,
        "simulado": SIMULADO_BD2,
    }
