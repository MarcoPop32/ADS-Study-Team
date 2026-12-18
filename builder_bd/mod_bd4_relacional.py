"""Módulo 4 de Banco de Dados II — Modelo Relacional e Violações."""
from __future__ import annotations


TOPICS_BD4 = [
    {
        "id": "bd-4-1",
        "num": "4.1",
        "title": "Conceitos Formais: Domínio, Atributo, Tupla, Relação e Grau/Cardinalidade",
        "pdfRef": "Elmasri Cap. 3 (3.1, pp. 58-63); Machado Cap. 3 (pp. 40-46)",
        "summary": "Compreenda o modelo relacional de Codd a partir da teoria dos conjuntos: domínios atômicos, esquema R(A1, ..., An), tuplas ordenadas, grau (aridade) e cardinalidade.",
        "conceptHtml": (
            "<p>Proposto por Edgar F. Codd em 1970, o <strong>modelo relacional</strong> representa todo o banco de dados como uma coleção de "
            "<strong>relações</strong> (informalmente, tabelas). Cada linha é chamada de <strong>tupla</strong> e cada coluna recebe um nome único chamado <strong>atributo</strong>.</p>"
            "<p><strong>Definição matemática:</strong> Um <strong>domínio</strong> <em>D</em> é um conjunto de valores atômicos (indivisíveis). "
            "Um <strong>esquema de relação</strong> <em>R(A<sub>1</sub>, A<sub>2</sub>, ..., A<sub>n</sub>)</em> associa cada atributo <em>A<sub>i</sub></em> a um domínio <em>dom(A<sub>i</sub>)</em>. "
            "Uma instância (ou estado) <em>r(R)</em> é um subconjunto do produto cartesiano dos domínios: <code>r(R) ⊆ dom(A1) × dom(A2) × ... × dom(An)</code>.</p>"
            "<ul>"
            "<li><strong>Grau (ou aridade):</strong> número de atributos (colunas) do esquema da relação (<em>n</em>).</li>"
            "<li><strong>Cardinalidade:</strong> número atual de tuplas (linhas) presentes na instância <em>r(R)</em>.</li>"
            "</ul>"
        ),
        "language": "sql",
        "code": """-- Esquema formal: ALUNO(matricula: Int, nome: Texto, cra: Real)
-- Grau (aridade) = 3 atributos; Dominios atomicos
CREATE TABLE Aluno (
    matricula INTEGER PRIMARY KEY,
    nome      TEXT NOT NULL,
    cra       REAL NOT NULL CHECK (cra >= 0.0 AND cra <= 10.0)
);

-- Instancia r(Aluno) com Cardinalidade = 3 tuplas
INSERT INTO Aluno (matricula, nome, cra) VALUES
    (202501, 'Ana Souza', 8.7),
    (202502, 'Bruno Lima', 7.4),
    (202503, 'Carla Dias', 9.2);

-- Verificando cardinalidade (numero de tuplas)
SELECT COUNT(*) AS cardinalidade FROM Aluno;""",
        "logicSteps": [
            "Cada atributo A_i extrai seus valores de um domínio atômico dom(A_i), proibindo listas ou valores multivalorados dentro de uma célula.",
            "O grau (aridade) pertence ao esquema R (intensão, muda raramente); aqui é 3 (matricula, nome, cra).",
            "A cardinalidade pertence ao estado r(R) (extensão, varia a cada INSERT/DELETE); após os 3 inserts, a cardinalidade é 3."
        ],
        "pitfall": (
            "Inverter <strong>grau</strong> e <strong>cardinalidade</strong> em questões de prova: lembre que <strong>Grau = Colunas (atributos)</strong> "
            "e <strong>Cardinalidade = Linhas (tuplas)</strong>. Além disso, o esquema é a definição estática, enquanto a relação/instância varia no tempo."
        ),
        "memoryDiagram": {
            "caption": "Relação Aluno: Grau = 3 (colunas do esquema), Cardinalidade = 3 (tuplas da instância).",
            "cells": [
                {"idx": 0, "addr": "Esquema R", "val": "Aluno(matricula, nome, cra)", "tag": "Grau (Aridade) = 3"},
                {"idx": 1, "addr": "Tupla t1", "val": "(202501, 'Ana Souza', 8.7)", "tag": "r(R)[0] ∈ D1×D2×D3"},
                {"idx": 2, "addr": "Tupla t2", "val": "(202502, 'Bruno Lima', 7.4)", "tag": "r(R)[1] ∈ D1×D2×D3"},
                {"idx": 3, "addr": "Tupla t3", "val": "(202503, 'Carla Dias', 9.2)", "tag": "Cardinalidade = 3"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-1",
                "tabLabel": "Grau vs Cardinalidade",
                "badge": "Relação • Conjuntos",
                "title": "Construindo a instância r(Aluno) a partir de R",
                "desc": "Acompanhe a definição do esquema (grau fixo 3) e o crescimento da cardinalidade a cada tupla inserida.",
                "kind": "1d",
                "codeLines": [
                    "CREATE TABLE Aluno (matricula INT PK, nome TEXT, cra REAL);",
                    "INSERT INTO Aluno VALUES (202501, 'Ana Souza', 8.7);",
                    "INSERT INTO Aluno VALUES (202502, 'Bruno Lima', 7.4);",
                    "INSERT INTO Aluno VALUES (202503, 'Carla Dias', 9.2);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"grau": "3", "cardinalidade": "0", "estado": "r(Aluno) = ∅"},
                        "note": "DDL cria o esquema R(matricula, nome, cra) com grau 3 e instância inicialmente vazia.",
                        "cells": [
                            {"idx": 0, "addr": "Esquema", "label": "Grau", "val": "3", "active": True},
                            {"idx": 1, "addr": "Instância", "label": "Cardinalidade", "val": "0", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"grau": "3", "cardinalidade": "1", "t1": "(202501, 'Ana Souza', 8.7)"},
                        "note": "Primeira tupla respeita domínios atômicos (INT, TEXT, REAL). Cardinalidade sobe para 1.",
                        "cells": [
                            {"idx": 0, "addr": "Esquema", "label": "Grau", "val": "3", "active": False},
                            {"idx": 1, "addr": "Instância", "label": "Cardinalidade", "val": "1", "state": "modified"},
                            {"idx": 2, "addr": "Tupla t1", "label": "Aluno", "val": "(202501, Ana, 8.7)", "active": True}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"grau": "3", "cardinalidade": "2", "t2": "(202502, 'Bruno Lima', 7.4)"},
                        "note": "Segunda tupla inserida no conjunto r(Aluno). O grau permanece 3.",
                        "cells": [
                            {"idx": 0, "addr": "Esquema", "label": "Grau", "val": "3", "active": False},
                            {"idx": 1, "addr": "Instância", "label": "Cardinalidade", "val": "2", "state": "modified"},
                            {"idx": 2, "addr": "Tupla t1", "label": "Aluno", "val": "(202501, Ana, 8.7)", "active": False},
                            {"idx": 3, "addr": "Tupla t2", "label": "Aluno", "val": "(202502, Bruno, 7.4)", "active": True}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"grau": "3", "cardinalidade": "3", "t3": "(202503, 'Carla Dias', 9.2)"},
                        "note": "Terceira tupla completa r(Aluno) com cardinalidade 3 e grau 3.",
                        "cells": [
                            {"idx": 0, "addr": "Esquema", "label": "Grau", "val": "3", "active": False},
                            {"idx": 1, "addr": "Instância", "label": "Cardinalidade", "val": "3", "state": "modified"},
                            {"idx": 2, "addr": "Tupla t1", "label": "Aluno", "val": "(202501, Ana, 8.7)", "active": False},
                            {"idx": 3, "addr": "Tupla t2", "label": "Aluno", "val": "(202502, Bruno, 7.4)", "active": False},
                            {"idx": 4, "addr": "Tupla t3", "label": "Aluno", "val": "(202503, Carla, 9.2)", "active": True}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-4-2",
        "num": "4.2",
        "title": "Características das Relações e Significado de NULL",
        "pdfRef": "Elmasri Cap. 3 (3.1, pp. 60-63); Machado Cap. 3 (pp. 44-46, 52-53)",
        "summary": "Entenda as propriedades formais de uma relação (sem tuplas duplicadas, sem ordem de linhas ou colunas, atomicidade) e a semântica tripartida de NULL na lógica de 3 valores.",
        "conceptHtml": (
            "<p>Por ser um <strong>conjunto</strong> matemático de tuplas, uma relação formal possui quatro características fundamentais:</p>"
            "<ul>"
            "<li><strong>Não há tuplas duplicadas:</strong> duas linhas não podem ser idênticas em todos os atributos simultaneamente.</li>"
            "<li><strong>Ordenação das tuplas é irrelevante:</strong> permutar linhas gera exatamente a mesma relação lógica.</li>"
            "<li><strong>Ordenação dos atributos é irrelevante</strong> (desde que os valores acompanhem seus respectivos nomes de atributo na tupla como pares <em>&lt;atributo, valor&gt;</em>).</li>"
            "<li><strong>Atomicidade (1FN):</strong> todo valor em uma tupla é indivisível; atributos compostos ou multivalorados não pertencem diretamente a uma relação plana.</li>"
            "</ul>"
            "<p><strong>Significado de <code>NULL</code>:</strong> <code>NULL</code> não é zero nem string vazia <code>''</code>. Segundo Elmasri, ele representa três interpretações possíveis: "
            "(1) <em>valor desconhecido</em> (existe, mas não se sabe qual é), (2) <em>valor existente mas indisponível/oculto</em>, ou "
            "(3) <em>atributo não aplicável</em> àquela tupla (ex.: <code>ramal_corporativo</code> para um estagiário remoto). Por isso, em SQL, <code>NULL = NULL</code> avalia para <strong>UNKNOWN</strong> (lógica de 3 valores), exigindo <code>IS NULL</code> ou <code>IS NOT NULL</code>.</p>"
        ),
        "language": "sql",
        "code": """CREATE TABLE Funcionario (
    id_func INTEGER PRIMARY KEY,
    nome    TEXT NOT NULL,
    ramal   TEXT -- Pode ser NULL (nao aplicavel ou desconhecido)
);

INSERT INTO Funcionario VALUES (1, 'Alice', '4010');
INSERT INTO Funcionario VALUES (2, 'Beto', NULL);
INSERT INTO Funcionario VALUES (3, 'Caio', NULL);

-- ERRO LOGICO comum: ramal = NULL retorna 0 linhas (gera UNKNOWN)
SELECT id_func, nome FROM Funcionario WHERE ramal = NULL;

-- CORRETO: usar IS NULL (retorna Beto e Caio)
SELECT id_func, nome FROM Funcionario WHERE ramal IS NULL;""",
        "logicSteps": [
            "Em uma relação formal, trocar a ordem das linhas ou das colunas não altera a relação, mas cada célula deve armazenar um único valor atômico.",
            "NULL marca ausência de informação (desconhecido, indisponível ou não aplicável) e nunca equivale a 0 ou string vazia ''.",
            "Toda comparação com operador relacional (=, <>, <) envolvendo NULL produz UNKNOWN; use sempre IS NULL / IS NOT NULL."
        ],
        "pitfall": (
            "Achar que <code>NULL = NULL</code> é <code>TRUE</code> ou que <code>WHERE ramal &lt;&gt; '4010'</code> retorna linhas com <code>ramal</code> nulo. "
            "Na lógica trivalente do SQL (TRUE, FALSE, UNKNOWN), apenas linhas que avaliam estritamente para <code>TRUE</code> entram no resultado de <code>WHERE</code>."
        ),
        "memoryDiagram": {
            "caption": "Lógica de 3 valores (3VL) com NULL na tabela Funcionario.",
            "cells": [
                {"idx": 0, "addr": "Tupla 1", "val": "ramal='4010'", "tag": "ramal IS NULL -> FALSE"},
                {"idx": 1, "addr": "Tupla 2", "val": "ramal=NULL", "tag": "ramal = NULL -> UNKNOWN"},
                {"idx": 2, "addr": "Tupla 3", "val": "ramal=NULL", "tag": "ramal IS NULL -> TRUE"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-2",
                "tabLabel": "Lógica 3VL (NULL)",
                "badge": "3VL • IS NULL",
                "title": "Avaliação de predicados com NULL",
                "desc": "Veja por que WHERE ramal = NULL descarta todas as linhas enquanto WHERE ramal IS NULL seleciona as tuplas sem ramal.",
                "kind": "1d",
                "codeLines": [
                    "INSERT INTO Funcionario VALUES (1, 'Alice', '4010'), (2, 'Beto', NULL);",
                    "SELECT nome FROM Funcionario WHERE ramal = NULL;",
                    "SELECT nome FROM Funcionario WHERE ramal <> '4010';",
                    "SELECT nome FROM Funcionario WHERE ramal IS NULL;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"t1.ramal": "'4010'", "t2.ramal": "NULL"},
                        "note": "Estado inicial: Alice possui ramal '4010' e Beto possui NULL (não aplicável/desconhecido).",
                        "cells": [
                            {"idx": 0, "addr": "id=1", "label": "Alice", "val": "'4010'", "active": True},
                            {"idx": 1, "addr": "id=2", "label": "Beto", "val": "NULL", "active": True}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"t1_eval": "UNKNOWN", "t2_eval": "UNKNOWN", "resultado": "0 linhas"},
                        "note": "Comparar com '= NULL' produz UNKNOWN para ambas as tuplas; WHERE só aceita TRUE.",
                        "cells": [
                            {"idx": 0, "addr": "id=1", "label": "Alice", "val": "UNKNOWN (fora)", "state": "eof"},
                            {"idx": 1, "addr": "id=2", "label": "Beto", "val": "UNKNOWN (fora)", "state": "eof"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"t1_eval": "FALSE", "t2_eval": "UNKNOWN", "resultado": "0 linhas"},
                        "note": "Mesmo 'ramal <> 4010' resulta em UNKNOWN para Beto: NULL não é igual nem diferente de '4010'!",
                        "cells": [
                            {"idx": 0, "addr": "id=1", "label": "Alice", "val": "FALSE (fora)", "state": "eof"},
                            {"idx": 1, "addr": "id=2", "label": "Beto", "val": "UNKNOWN (fora)", "state": "eof"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"t1_eval": "FALSE", "t2_eval": "TRUE", "resultado": "['Beto']"},
                        "note": "IS NULL testa especificamente a marca de nulidade e devolve TRUE para Beto.",
                        "cells": [
                            {"idx": 0, "addr": "id=1", "label": "Alice", "val": "FALSE", "active": False},
                            {"idx": 1, "addr": "id=2", "label": "Beto", "val": "TRUE (selecionado)", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-4-3",
        "num": "4.3",
        "title": "Superchave, Chave Candidata, Chave Primária (PK) e Alternativa",
        "pdfRef": "Elmasri Cap. 3 (3.2, pp. 64-66); Machado Cap. 3 (pp. 47-51)",
        "summary": "Distinga a hierarquia das chaves no modelo relacional: toda chave é uma superchave, mas apenas superchaves minimais são chaves candidatas (uma eleita PK e as demais alternativas).",
        "conceptHtml": (
            "<p>Como uma relação não admite tuplas repetidas, sempre existe pelo menos uma combinação de atributos capaz de identificar unicamente cada linha:</p>"
            "<ul>"
            "<li><strong>Superchave (SK):</strong> qualquer subconjunto de atributos <em>K</em> tal que, em qualquer instância válida, não existam duas tuplas com o mesmo valor para <em>K</em> (<code>t1[K] ≠ t2[K]</code>). O conjunto de todos os atributos é sempre uma superchave trivial.</li>"
            "<li><strong>Chave Candidata (CK) / Chave:</strong> uma superchave <strong>minimal</strong> — isto é, se removermos qualquer atributo dela, ela perde a propriedade de unicidade.</li>"
            "<li><strong>Chave Primária (PK):</strong> a chave candidata escolhida pelo projetista para identificar as tuplas e ser referenciada por chaves estrangeiras.</li>"
            "<li><strong>Chave Alternativa (ou Secundária):</strong> qualquer outra chave candidata que não foi escolhida como PK (implementada com <code>UNIQUE NOT NULL</code> em SQL).</li>"
            "</ul>"
        ),
        "language": "sql",
        "code": """-- Esquema: VEICULO(placa, renavam, chassi, modelo, cor)
-- Chaves candidatas: {placa}, {renavam}, {chassi}
-- Superchaves (exemplos): {placa}, {placa, cor}, {renavam, modelo, cor}
CREATE TABLE Veiculo (
    renavam TEXT PRIMARY KEY,          -- Chave Primaria (PK)
    placa   TEXT NOT NULL UNIQUE,      -- Chave Alternativa 1
    chassi  TEXT NOT NULL UNIQUE,      -- Chave Alternativa 2
    modelo  TEXT NOT NULL,
    cor     TEXT NOT NULL
);

INSERT INTO Veiculo VALUES ('111222333', 'ABC1D23', '9BWZZZ377', 'Hatch', 'Prata');
-- {renavam} -> PK | {placa} e {chassi} -> Chaves Alternativas""",
        "logicSteps": [
            "Toda chave candidata é superchave, mas uma superchave com atributos supérfluos (ex.: {renavam, cor}) NÃO é chave candidata.",
            "Se a relação tem múltiplas chaves candidatas, exatamente uma vira Chave Primária (PK) e as restantes tornam-se Chaves Alternativas.",
            "A minimalidade é propriedade do esquema (semântica válida em todas as instâncias possíveis), não de uma tabela de exemplo com 2 linhas onde até 'cor' pareça única."
        ],
        "pitfall": (
            "Deduzir chave primária olhando apenas para os dados de uma pequena amostra: se duas linhas hoje têm nomes diferentes, <code>nome</code> "
            "não se torna chave candidata se no domínio real homônimos podem existir."
        ),
        "memoryDiagram": {
            "caption": "Hierarquia de chaves em Veiculo(renavam, placa, chassi, modelo, cor).",
            "cells": [
                {"idx": 0, "addr": "Superchave", "val": "{renavam, cor}", "tag": "Identifica, mas não minimal"},
                {"idx": 1, "addr": "PK", "val": "{renavam}", "tag": "Chave Candidata eleita"},
                {"idx": 2, "addr": "Alternativa 1", "val": "{placa}", "tag": "Candidata UNIQUE NOT NULL"},
                {"idx": 3, "addr": "Alternativa 2", "val": "{chassi}", "tag": "Candidata UNIQUE NOT NULL"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-3",
                "tabLabel": "Minimalidade",
                "badge": "SK vs CK vs PK",
                "title": "Filtrando Superchaves até eleger a PK",
                "desc": "Analise quais subconjuntos de atributos garantem unicidade e quais são minimais.",
                "kind": "1d",
                "codeLines": [
                    "-- Candidato 1: {renavam, cor}",
                    "-- Candidato 2: {renavam}",
                    "-- Candidato 3: {placa}",
                    "-- Candidato 4: {modelo, cor}"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"subconjunto": "{renavam, cor}", "unico": "Sim", "minimal": "Não"},
                        "note": "{renavam, cor} nunca se repete porque {renavam} já é único: é Superchave, mas NÃO é Chave Candidata.",
                        "cells": [
                            {"idx": 0, "addr": "Teste 1", "label": "{renavam, cor}", "val": "Superchave apenas", "active": True}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"subconjunto": "{renavam}", "unico": "Sim", "minimal": "Sim"},
                        "note": "Remover renavam deixa ∅ (não identifica). Logo {renavam} é Chave Candidata e é eleita PK.",
                        "cells": [
                            {"idx": 0, "addr": "Teste 1", "label": "{renavam, cor}", "val": "Superchave", "active": False},
                            {"idx": 1, "addr": "Teste 2", "label": "{renavam}", "val": "PK (Candidata)", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"subconjunto": "{placa}", "unico": "Sim", "minimal": "Sim"},
                        "note": "{placa} também é minimal e única, mas não foi eleita PK -> torna-se Chave Alternativa (UNIQUE).",
                        "cells": [
                            {"idx": 0, "addr": "Teste 2", "label": "{renavam}", "val": "PK", "active": False},
                            {"idx": 1, "addr": "Teste 3", "label": "{placa}", "val": "Chave Alternativa", "active": True}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"subconjunto": "{modelo, cor}", "unico": "Não", "minimal": "N/A"},
                        "note": "Dois carros podem ter mesmo modelo e mesma cor: não é nem superchave.",
                        "cells": [
                            {"idx": 0, "addr": "Teste 2", "label": "{renavam}", "val": "PK", "active": False},
                            {"idx": 1, "addr": "Teste 3", "label": "{placa}", "val": "Alternativa", "active": False},
                            {"idx": 2, "addr": "Teste 4", "label": "{modelo, cor}", "val": "Inválida (repete)", "state": "eof"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-4-4",
        "num": "4.4",
        "title": "Chave Estrangeira (FK) e Esquemas Relacionais",
        "pdfRef": "Elmasri Cap. 3 (3.2, pp. 66-69)",
        "summary": "Entenda como um esquema de banco de dados relacional conecta múltiplas relações via Chaves Estrangeiras (Foreign Keys), substituindo ponteiros físicos por referências baseadas em valores.",
        "conceptHtml": (
            "<p>No modelo relacional não existem ponteiros de memória ligando tabelas: o relacionamento entre duas relações <em>R<sub>1</sub></em> (referenciadora) "
            "e <em>R<sub>2</sub></em> (referenciada) é expresso por meio de valores compartilhados através de uma <strong>Chave Estrangeira (FK)</strong>.</p>"
            "<p>Um conjunto de atributos <code>FK</code> no esquema <em>R<sub>1</sub></em> é chave estrangeira referenciando <em>R<sub>2</sub></em> se:</p>"
            "<ol>"
            "<li>Os atributos de <code>FK</code> têm os <strong>mesmos domínios</strong> (tipos compatíveis) que os atributos da chave primária <code>PK</code> (ou candidata <code>UNIQUE</code>) de <em>R<sub>2</sub></em> (os nomes das colunas podem ser diferentes).</li>"
            "<li>Para toda tupla <em>t<sub>1</sub></em> em <em>R<sub>1</sub></em>, o valor <code>t1[FK]</code> deve ser <strong>igual a <code>t2[PK]</code></strong> de alguma tupla existente em <em>R<sub>2</sub></em>, <strong>ou ser totalmente <code>NULL</code></strong> (caso a coluna permita nulos).</li>"
            "</ol>"
            "<p>Um <strong>esquema de banco de dados relacional</strong> <em>S</em> é o conjunto de todos os esquemas de relações <code>{R1, R2, ..., Rm}</code> junto com o conjunto de restrições de integridade <code>IC</code>.</p>"
        ),
        "language": "sql",
        "code": """PRAGMA foreign_keys = ON;

CREATE TABLE Departamento (
    cod_dept INTEGER PRIMARY KEY,
    nome     TEXT NOT NULL UNIQUE
);

CREATE TABLE Empregado (
    cpf       TEXT PRIMARY KEY,
    nome      TEXT NOT NULL,
    dept_num  INTEGER, -- Nome diferente de cod_dept, mas mesmo dominio!
    FOREIGN KEY (dept_num) REFERENCES Departamento(cod_dept)
);

INSERT INTO Departamento VALUES (5, 'Pesquisa');
INSERT INTO Empregado VALUES ('123', 'Marina', 5);
INSERT INTO Empregado VALUES ('456', 'Lucas', NULL); -- FK NULL permitido""",
        "logicSteps": [
            "O nome do atributo FK na tabela filha (dept_num) não precisa ser idêntico ao da PK na tabela pai (cod_dept); o que é obrigatório é a compatibilidade de domínio e cardinalidade de colunas.",
            "Para FKs compostas (ex.: FK(a, b) REFERENCES Pai(x, y)), o número e a ordem dos atributos devem corresponder exatamente.",
            "Quando a FK permite NULL, uma tupla filha sem associação (ex.: Lucas ainda sem departamento) é perfeitamente válida no modelo relacional."
        ],
        "pitfall": (
            "Achar que uma FK tem obrigatoriamente o mesmo nome da PK referenciada ou que não pode aceitar <code>NULL</code>. "
            "Ela só proíbe <code>NULL</code> se receber <code>NOT NULL</code> explícito ou se fizer parte da chave primária da própria tabela filha."
        ),
        "memoryDiagram": {
            "caption": "Ligação lógica por valor: Empregado.dept_num referencia Departamento.cod_dept.",
            "cells": [
                {"idx": 0, "addr": "Pai (Dept)", "val": "cod_dept = 5 ('Pesquisa')", "tag": "PK referenciada"},
                {"idx": 1, "addr": "Filha (Emp 1)", "val": "dept_num = 5", "tag": "Aponta para Dept 5"},
                {"idx": 2, "addr": "Filha (Emp 2)", "val": "dept_num = NULL", "tag": "Sem vínculo (válido)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-4",
                "tabLabel": "Ligação FK -> PK",
                "badge": "Esquema • Referência",
                "title": "Resolução de referência entre Empregado e Departamento",
                "desc": "Veja como cada tupla de Empregado valida seu atributo dept_num contra a tabela Departamento.",
                "kind": "1d",
                "codeLines": [
                    "INSERT INTO Departamento VALUES (5, 'Pesquisa');",
                    "INSERT INTO Empregado VALUES ('123', 'Marina', 5);",
                    "INSERT INTO Empregado VALUES ('456', 'Lucas', NULL);",
                    "-- INSERT INTO Empregado VALUES ('789', 'Joao', 99);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"Dept.cod_dept": "[5]", "Emp": "0 tuplas"},
                        "note": "Departamento 5 ('Pesquisa') passa a existir no conjunto de chaves referenciáveis.",
                        "cells": [
                            {"idx": 0, "addr": "Departamento", "label": "PK cod_dept", "val": "5 ('Pesquisa')", "active": True}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"Emp('123').dept_num": "5", "match": "Dept(5)"},
                        "note": "dept_num = 5 existe em Departamento.cod_dept -> tupla de Marina aceita.",
                        "cells": [
                            {"idx": 0, "addr": "Departamento", "label": "PK=5", "val": "'Pesquisa'", "active": False, "ptrs": ["Marina.dept_num"]},
                            {"idx": 1, "addr": "Empregado", "label": "Marina", "val": "dept_num=5", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Emp('456').dept_num": "NULL", "match": "N/A (NULL)"},
                        "note": "dept_num é NULL e não possui NOT NULL -> Lucas inserido sem departamento.",
                        "cells": [
                            {"idx": 0, "addr": "Departamento", "label": "PK=5", "val": "'Pesquisa'", "active": False},
                            {"idx": 1, "addr": "Empregado", "label": "Marina", "val": "dept_num=5", "active": False},
                            {"idx": 2, "addr": "Empregado", "label": "Lucas", "val": "dept_num=NULL", "active": True}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"Emp('789').dept_num": "99", "match": "INEXISTENTE"},
                        "note": "Valor 99 não existe em Departamento.cod_dept -> violação referencial bloqueia o INSERT.",
                        "cells": [
                            {"idx": 0, "addr": "Departamento", "label": "PK=5", "val": "'Pesquisa'", "active": False},
                            {"idx": 1, "addr": "Empregado", "label": "Joao (99)", "val": "REJEITADO (FK)", "state": "eof"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-4-5",
        "num": "4.5",
        "title": "Restrição de Domínio e Restrição de Chave (UNIQUE / CHECK)",
        "pdfRef": "Elmasri Cap. 3 (3.2, pp. 63-66); Machado Cap. 3 (pp. 45-46)",
        "summary": "Domine as duas primeiras categorias de restrições baseadas em esquema: domínio (tipos, NOT NULL e CHECK) e unicidade de chave (PRIMARY KEY e UNIQUE).",
        "conceptHtml": (
            "<p>Elmasri classifica as restrições inerentes e explícitas do esquema relacional em grandes grupos. Os dois primeiros protegem cada relação isoladamente:</p>"
            "<ul>"
            "<li><strong>Restrição de Domínio:</strong> exige que o valor de cada atributo <em>A</em> seja um valor atômico pertencente a <code>dom(A)</code>. Em SQL, reforçamos o tipo com <code>NOT NULL</code> e regras de faixa/enumeração usando <code>CHECK (...)</code> (ex.: <code>salario &gt; 0</code>, <code>status IN ('A','I')</code>).</li>"
            "<li><strong>Restrição de Chave:</strong> garante que nenhuma instância possua duas tuplas com o mesmo valor para uma superchave/chave candidata. Em SQL, a PK é declarada com <code>PRIMARY KEY</code> e chaves alternativas com <code>UNIQUE</code>.</li>"
            "</ul>"
            "<p><strong>Detalhe importante do padrão SQL/SQLite sobre <code>UNIQUE</code>:</strong> Diferente da <code>PRIMARY KEY</code>, uma coluna <code>UNIQUE</code> sem <code>NOT NULL</code> aceita <strong>múltiplos valores <code>NULL</code></strong> (pois um <code>NULL</code> não é considerado igual a outro <code>NULL</code>).</p>"
        ),
        "language": "sql",
        "code": """CREATE TABLE Produto (
    sku        TEXT PRIMARY KEY,
    ean13      TEXT UNIQUE, -- Chave alternativa (permite varios NULL se nao houver NOT NULL)
    preco      REAL NOT NULL CHECK (preco > 0),
    categoria  TEXT NOT NULL CHECK (categoria IN ('LIVRO', 'ELETRONICO', 'PAPELARIA'))
);

INSERT INTO Produto VALUES ('SKU-01', '789000111', 59.90, 'LIVRO');
INSERT INTO Produto VALUES ('SKU-02', NULL, 12.00, 'PAPELARIA');
INSERT INTO Produto VALUES ('SKU-03', NULL, 19.50, 'PAPELARIA'); -- Valido: NULL != NULL em UNIQUE!
-- Violacao de dominio (CHECK): preco = -5.00 seria rejeitado
-- Violacao de chave (UNIQUE): ean13 = '789000111' duplicado seria rejeitado""",
        "logicSteps": [
            "Restrição de domínio valida tipo de dado, atomicidade, nulidade (NOT NULL) e faixa permitida (CHECK) em cada atributo.",
            "Restrição de chave impede duplicação de valores não nulos em PRIMARY KEY ou colunas UNIQUE.",
            "No SQL padrão e no SQLite, colunas UNIQUE sem NOT NULL permitem múltiplos NULLs; para equivaler a uma chave alternativa formal, combine UNIQUE NOT NULL."
        ],
        "pitfall": (
            "Confundir <code>UNIQUE</code> com <code>PRIMARY KEY</code> em questões de SQL: uma tabela só pode ter <strong>uma</strong> <code>PRIMARY KEY</code> (que implica unicidade + não-nulidade), "
            "mas pode ter <strong>várias</strong> restrições <code>UNIQUE</code>, as quais aceitam <code>NULL</code> salvo se acompanhadas de <code>NOT NULL</code>."
        ),
        "memoryDiagram": {
            "caption": "Validação em camadas na tabela Produto: Domínio (tipo + CHECK) e Chave (PK + UNIQUE).",
            "cells": [
                {"idx": 0, "addr": "SKU-01", "val": "ean='789...', preco=59.9", "tag": "PK + UNIQUE + CHECK OK"},
                {"idx": 1, "addr": "SKU-02", "val": "ean=NULL, preco=12.0", "tag": "UNIQUE aceita NULL"},
                {"idx": 2, "addr": "SKU-03", "val": "ean=NULL, preco=19.5", "tag": "2º NULL permitido em UNIQUE"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-5",
                "tabLabel": "Domínio e Chave",
                "badge": "CHECK • UNIQUE",
                "title": "Testando CHECK, UNIQUE e múltiplos NULLs",
                "desc": "Observe a diferença entre uma violação de domínio (CHECK) e uma violação de chave (UNIQUE).",
                "kind": "1d",
                "codeLines": [
                    "INSERT INTO Produto VALUES ('SKU-01', '789000111', 59.90, 'LIVRO');",
                    "INSERT INTO Produto VALUES ('SKU-02', NULL, 12.00, 'PAPELARIA');",
                    "-- INSERT INTO Produto VALUES ('SKU-04', '789000111', 30.00, 'LIVRO');",
                    "-- INSERT INTO Produto VALUES ('SKU-05', '789999999', -10.00, 'LIVRO');"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"sku": "'SKU-01'", "ean13": "'789000111'", "preco": "59.90"},
                        "note": "Todas as restrições de domínio (preco > 0, categoria IN ...) e chave (PK, UNIQUE) passam.",
                        "cells": [
                            {"idx": 0, "addr": "SKU-01", "label": "ean13", "val": "'789000111'", "active": True}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"sku": "'SKU-02'", "ean13": "NULL", "status": "OK"},
                        "note": "ean13 é NULL; UNIQUE permite ausência de código de barras.",
                        "cells": [
                            {"idx": 0, "addr": "SKU-01", "label": "ean13", "val": "'789000111'", "active": False},
                            {"idx": 1, "addr": "SKU-02", "label": "ean13", "val": "NULL (OK)", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"sku": "'SKU-04'", "ean13": "'789000111'", "erro": "UNIQUE constraint"},
                        "note": "ean13 '789000111' já pertence a SKU-01 -> violação de Restrição de Chave (UNIQUE).",
                        "cells": [
                            {"idx": 0, "addr": "SKU-01", "label": "ean13", "val": "'789000111'", "active": True},
                            {"idx": 1, "addr": "SKU-04", "label": "ean13", "val": "ERRO: UNIQUE", "state": "eof"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"sku": "'SKU-05'", "preco": "-10.00", "erro": "CHECK constraint"},
                        "note": "preco = -10.00 falha em CHECK (preco > 0) -> violação de Restrição de Domínio.",
                        "cells": [
                            {"idx": 0, "addr": "SKU-05", "label": "preco=-10", "val": "ERRO: CHECK", "state": "eof"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-4-6",
        "num": "4.6",
        "title": "Restrição de Integridade de Entidade (Regra de Identidade da PK)",
        "pdfRef": "Elmasri Cap. 3 (3.2, p. 66); Machado Cap. 3 (pp. 54-57)",
        "summary": "Entenda a regra fundamental de Codd/Elmasri: nenhum valor da chave primária pode ser NULL, nem mesmo parcialmente em chaves compostas.",
        "conceptHtml": (
            "<p>A <strong>Restrição de Integridade de Entidade</strong> estabelece que <strong>nenhum componente da chave primária (PK) pode assumir valor <code>NULL</code></strong>.</p>"
            "<p><strong>Por quê?</strong> A PK existe para identificar individualmente cada tupla da relação (cada entidade do mundo real representada). "
            "Se uma PK pudesse ser <code>NULL</code> (que significa desconhecido ou inaplicável), não seria possível identificar aquela tupla nem compará-la de forma determinística com outras tuplas ou referenciá-la por uma FK.</p>"
            "<p><strong>Caso das Chaves Primárias Compostas:</strong> Se a PK de uma tabela associativa é <code>(id_aluno, id_turma)</code>, "
            "então <strong>nem <code>id_aluno</code> nem <code>id_turma</code></strong> podem ser <code>NULL</code> — ou seja, <code>(10, NULL)</code> e <code>(NULL, 5)</code> também violam a integridade de entidade!</p>"
        ),
        "language": "sql",
        "code": """CREATE TABLE Matricula (
    id_aluno INTEGER NOT NULL,
    id_turma INTEGER NOT NULL,
    nota     REAL,
    PRIMARY KEY (id_aluno, id_turma)
);

INSERT INTO Matricula VALUES (10, 101, 8.5);
INSERT INTO Matricula VALUES (10, 102, NULL); -- Valido: 'nota' nao faz parte da PK!
-- Em SGBDs estritos (SQL padrao / PostgreSQL):
-- INSERT INTO Matricula VALUES (10, NULL, 7.0); -> ERRO de Integridade de Entidade!
-- Nota didatica: no SQLite historico, PKs nao-INTEGER sem NOT NULL aceitavam NULL;
-- por isso declarar NOT NULL explicito nos atributos da PK composta garante conformidade ANSI!""",
        "logicSteps": [
            "Integridade de Entidade aplica-se exclusivamente aos atributos que compõem a Chave Primária (PK).",
            "Em PK composta PK(A, B), tanto A quanto B devem ser não nulos (NOT NULL) em todas as tuplas.",
            "Atributos que NÃO pertencem à PK (como 'nota') podem receber NULL livremente sem violar a integridade de entidade."
        ],
        "pitfall": (
            "Pegadinha clássica de SQLite vs. Teoria Relacional: no SQLite, por compatibilidade histórica, uma tabela sem <code>WITHOUT ROWID</code> e sem <code>NOT NULL</code> "
            "em PK composta poderia deixar inserir <code>NULL</code> se você omitir <code>NOT NULL</code>. Sempre declare <code>NOT NULL</code> nas colunas de PK composta e lembre que, na teoria relacional, <strong>nunca</strong> se aceita <code>NULL</code> em parte da PK."
        ),
        "memoryDiagram": {
            "caption": "PK composta (id_aluno, id_turma): nenhuma parte pode ser NULL; nota é livre.",
            "cells": [
                {"idx": 0, "addr": "PK=(10,101)", "val": "nota = 8.5", "tag": "Entidade válida"},
                {"idx": 1, "addr": "PK=(10,102)", "val": "nota = NULL", "tag": "Válida (nota não é PK)"},
                {"idx": 2, "addr": "PK=(10,NULL)", "val": "REJEITADA", "tag": "Viola Integridade de Entidade"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-6",
                "tabLabel": "PK Composta",
                "badge": "Integridade • Entidade",
                "title": "Validando Integridade de Entidade em PK Composta",
                "desc": "Verifique quais inserções respeitam ou violam a integridade de entidade em Matricula(id_aluno, id_turma).",
                "kind": "1d",
                "codeLines": [
                    "PK = (id_aluno, id_turma) -- ambos NOT NULL",
                    "INSERT INTO Matricula VALUES (10, 101, 8.5);",
                    "INSERT INTO Matricula VALUES (10, 102, NULL);",
                    "-- INSERT INTO Matricula VALUES (10, NULL, 7.0);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"pk": "(id_aluno, id_turma)", "regra": "id_aluno != NULL AND id_turma != NULL"},
                        "note": "A integridade de entidade exige que todos os componentes da PK sejam não nulos.",
                        "cells": [
                            {"idx": 0, "addr": "Esquema", "label": "PK Composta", "val": "(id_aluno, id_turma)", "active": True}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"id_aluno": "10", "id_turma": "101", "nota": "8.5"},
                        "note": "Ambos os componentes da PK são não nulos e únicos -> tupla aceita.",
                        "cells": [
                            {"idx": 0, "addr": "Tupla 1", "label": "PK=(10,101)", "val": "nota=8.5 (OK)", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"id_aluno": "10", "id_turma": "102", "nota": "NULL"},
                        "note": "nota é NULL, mas não pertence à PK; (10, 102) é não nulo e distinto de (10, 101) -> aceita!",
                        "cells": [
                            {"idx": 0, "addr": "Tupla 1", "label": "PK=(10,101)", "val": "nota=8.5", "active": False},
                            {"idx": 1, "addr": "Tupla 2", "label": "PK=(10,102)", "val": "nota=NULL (OK)", "active": True}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"id_aluno": "10", "id_turma": "NULL", "erro": "NOT NULL / Entity Integrity"},
                        "note": "id_turma = NULL torna a PK parcialmente nula -> violação da Integridade de Entidade!",
                        "cells": [
                            {"idx": 0, "addr": "Tupla 3", "label": "PK=(10,NULL)", "val": "VIOLAÇÃO ENTIDADE", "state": "eof"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-4-7",
        "num": "4.7",
        "title": "Restrição de Integridade Referencial",
        "pdfRef": "Elmasri Cap. 3 (3.2, pp. 66-68); Machado Cap. 3 (pp. 58-62)",
        "summary": "Compreenda a restrição inter-relacional que mantém a consistência entre duas tabelas: toda FK não nula deve apontar para uma tupla existente na relação referenciada.",
        "conceptHtml": (
            "<p>Enquanto domínio, chave e entidade valem para uma tabela isolada, a <strong>Restrição de Integridade Referencial</strong> envolve <strong>duas relações</strong> "
            "(ou uma mesma relação no caso de autorreferência): ela garante que uma tupla em <em>R<sub>1</sub></em> que referencia outra tupla em <em>R<sub>2</sub></em> "
            "realmente aponte para uma tupla <strong>existente</strong>.</p>"
            "<p><strong>Condição formal:</strong> Para toda tupla <em>t<sub>1</sub> ∈ r(R<sub>1</sub>)</em>, vale uma de duas situações:</p>"
            "<ol>"
            "<li><code>t1[FK] = NULL</code> (permitido apenas se a FK aceitar nulos; em FK composta, basta que qualquer componente seja NULL no modo padrão SQL MATCH SIMPLE, ou todos NULL no modo estrito).</li>"
            "<li>Existe uma tupla <em>t<sub>2</sub> ∈ r(R<sub>2</sub>)</em> tal que <code>t1[FK] = t2[PK]</code> (ou chave candidata referenciada).</li>"
            "</ol>"
            "<p>Se o valor da FK não existir na tabela pai, dizemos que há um <strong>registro órfão</strong> — exatamente o que o SGBD impede.</p>"
        ),
        "language": "sql",
        "code": """PRAGMA foreign_keys = ON;

CREATE TABLE Cliente (
    id_cli INTEGER PRIMARY KEY,
    nome   TEXT NOT NULL
);

CREATE TABLE Pedido (
    id_ped INTEGER PRIMARY KEY,
    id_cli INTEGER NOT NULL, -- FK obrigatoria: nao aceita NULL
    total  REAL NOT NULL,
    FOREIGN KEY (id_cli) REFERENCES Cliente(id_cli)
);

INSERT INTO Cliente VALUES (1, 'Lojas Alpha');
INSERT INTO Pedido VALUES (500, 1, 250.00); -- OK: Cliente 1 existe
-- INSERT INTO Pedido VALUES (501, 99, 120.00); -> Viola Integridade Referencial (99 nao existe)""",
        "logicSteps": [
            "Integridade referencial atua na fronteira entre a tabela referenciadora (filha) e a tabela referenciada (pai).",
            "Se FK for NOT NULL, todo valor inserido ou atualizado na filha deve existir previamente na PK/UNIQUE do pai.",
            "Um registro órfão ocorre quando uma tupla filha aponta para uma chave que nunca existiu ou foi removida do pai."
        ],
        "pitfall": (
            "Confundir <strong>Integridade de Entidade</strong> (PK da própria tabela não pode ser <code>NULL</code>) com <strong>Integridade Referencial</strong> "
            "(FK não nula deve corresponder a uma PK/UNIQUE existente na tabela referenciada)."
        ),
        "memoryDiagram": {
            "caption": "Consistência entre Pedido.id_cli (FK) e Cliente.id_cli (PK).",
            "cells": [
                {"idx": 0, "addr": "Cliente", "val": "id_cli = 1 ('Lojas Alpha')", "tag": "Tupla Pai existente"},
                {"idx": 1, "addr": "Pedido 500", "val": "id_cli = 1", "tag": "Referência íntegra"},
                {"idx": 2, "addr": "Pedido 501", "val": "id_cli = 99 (ÓRFÃO)", "tag": "Bloqueado pelo SGBD"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-7",
                "tabLabel": "Pai vs Filha",
                "badge": "Integridade • Referencial",
                "title": "Verificando existência na tabela referenciada",
                "desc": "Acompanhe a checagem referencial ao inserir pedidos vinculados a clientes.",
                "kind": "1d",
                "codeLines": [
                    "INSERT INTO Cliente VALUES (1, 'Lojas Alpha');",
                    "INSERT INTO Pedido VALUES (500, 1, 250.00);",
                    "-- INSERT INTO Pedido VALUES (501, 99, 120.00);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"clientes": "{1}", "pedidos": "{}"},
                        "note": "Cliente id_cli=1 é inserido na tabela pai.",
                        "cells": [
                            {"idx": 0, "addr": "Cliente", "label": "PK=1", "val": "'Lojas Alpha'", "active": True}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"pedido": "500", "fk_id_cli": "1", "pai_existe": "Sim"},
                        "note": "SGBD busca id_cli=1 em Cliente -> encontrado! Pedido 500 inserido.",
                        "cells": [
                            {"idx": 0, "addr": "Cliente", "label": "PK=1", "val": "'Lojas Alpha'", "active": False, "ptrs": ["Pedido 500"]},
                            {"idx": 1, "addr": "Pedido 500", "label": "FK id_cli", "val": "1 (Íntegro)", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"pedido": "501", "fk_id_cli": "99", "pai_existe": "Não"},
                        "note": "id_cli=99 não existe em Cliente -> SGBD rejeita para evitar pedido órfão.",
                        "cells": [
                            {"idx": 0, "addr": "Cliente", "label": "PK=1", "val": "'Lojas Alpha'", "active": False},
                            {"idx": 1, "addr": "Pedido 501", "label": "FK id_cli=99", "val": "ERRO: ÓRFÃO", "state": "eof"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-4-8",
        "num": "4.8",
        "title": "Operação INSERT e Todas as Violações Possíveis",
        "pdfRef": "Elmasri Cap. 3 (3.3, pp. 69-70)",
        "summary": "Mapeie todas as quatro restrições que uma única operação INSERT pode violar: Domínio, Chave, Integridade de Entidade e Integridade Referencial.",
        "conceptHtml": (
            "<p>Segundo Elmasri (Seção 3.3), ao inserir uma nova tupla <em>t</em> em uma relação <em>R</em>, o SGBD deve verificar as <strong>quatro restrições</strong> abaixo — "
            "se qualquer uma falhar, o <code>INSERT</code> é rejeitado por padrão:</p>"
            "<ol>"
            "<li><strong>Violação de Domínio:</strong> algum valor de atributo não pertence ao seu tipo/domínio ou falha em <code>CHECK</code> / <code>NOT NULL</code>.</li>"
            "<li><strong>Violação de Chave:</strong> o valor da PK (ou de uma chave <code>UNIQUE</code>) já existe em outra tupla da relação <em>R</em>.</li>"
            "<li><strong>Violação de Integridade de Entidade:</strong> algum componente da chave primária da nova tupla é <code>NULL</code>.</li>"
            "<li><strong>Violação de Integridade Referencial:</strong> algum valor não nulo de chave estrangeira em <em>t</em> não existe na tabela referenciada.</li>"
            "</ol>"
            "<p><strong>Nota:</strong> O <code>INSERT</code> na tabela <em>pai</em> (referenciada) não viola integridade referencial de tabelas filhas, mas pode violar domínio, chave ou entidade.</p>"
        ),
        "language": "sql",
        "code": """PRAGMA foreign_keys = ON;

CREATE TABLE Curso (cod INTEGER PRIMARY KEY, titulo TEXT NOT NULL);
CREATE TABLE Turma (
    id_turma INTEGER PRIMARY KEY,
    cod_curso INTEGER NOT NULL,
    vagas INTEGER NOT NULL CHECK (vagas > 0),
    codigo_mec TEXT NOT NULL UNIQUE,
    FOREIGN KEY (cod_curso) REFERENCES Curso(cod)
);

INSERT INTO Curso VALUES (10, 'ADS');
INSERT INTO Turma VALUES (1, 10, 40, 'MEC-01'); -- OK!

-- 1) Dominio:      INSERT INTO Turma VALUES (2, 10, 0, 'MEC-02');    -> vagas=0 falha CHECK
-- 2) Chave:        INSERT INTO Turma VALUES (1, 10, 30, 'MEC-02');   -> id_turma=1 ja existe (PK)
-- 3) Entidade:     INSERT INTO Turma VALUES (NULL, 10, 30, 'MEC-03')-> PK nula (em SGBDs ANSI/PK composta)
-- 4) Referencial:  INSERT INTO Turma VALUES (2, 99, 30, 'MEC-02');   -> cod_curso=99 inexistente""",
        "logicSteps": [
            "INSERT é a única das três operações (INSERT, DELETE, UPDATE) que pode violar TODAS as 4 restrições básicas simultaneamente.",
            "Para identificar qual restrição foi violada em prova: cheque primeiro o tipo/CHECK (Domínio), depois NULL na PK (Entidade), duplicidade em PK/UNIQUE (Chave) e existência do valor na tabela pai (Referencial).",
            "A ação padrão do SGBD diante de qualquer violação no INSERT é simplesmente rejeitar a inserção (não há CASCADE para INSERT)."
        ],
        "pitfall": (
            "Confundir <strong>violação de chave</strong> (inserir PK/UNIQUE repetida) com <strong>violação de entidade</strong> (inserir PK nula) "
            "ou achar que <code>ON DELETE CASCADE</code> cria registros pais automaticamente durante um <code>INSERT</code> na tabela filha — isso nunca ocorre."
        ),
        "memoryDiagram": {
            "caption": "Checklist das 4 barreiras do INSERT na tabela Turma.",
            "cells": [
                {"idx": 0, "addr": "Barreira 1", "val": "Domínio (tipo/CHECK)", "tag": "vagas > 0"},
                {"idx": 1, "addr": "Barreira 2", "val": "Entidade (PK != NULL)", "tag": "id_turma não nulo"},
                {"idx": 2, "addr": "Barreira 3", "val": "Chave (PK/UNIQUE única)", "tag": "id_turma, codigo_mec"},
                {"idx": 3, "addr": "Barreira 4", "val": "Referencial (FK existe)", "tag": "cod_curso ∈ Curso"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-8",
                "tabLabel": "4 Violações INSERT",
                "badge": "DML • INSERT",
                "title": "Classificando cada falha de INSERT em Turma",
                "desc": "Passe pelos 4 cenários clássicos de prova e veja qual barreira bloqueia cada tupla.",
                "kind": "1d",
                "codeLines": [
                    "INSERT INTO Turma VALUES (2, 10, 0, 'MEC-02');",
                    "INSERT INTO Turma VALUES (1, 10, 30, 'MEC-02');",
                    "INSERT INTO Turma VALUES (NULL, 10, 30, 'MEC-03'); -- PK nao-nula",
                    "INSERT INTO Turma VALUES (2, 99, 30, 'MEC-02');"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"vagas": "0", "regra": "CHECK (vagas > 0)", "violacao": "Domínio"},
                        "note": "vagas=0 viola a restrição de domínio CHECK (vagas > 0).",
                        "cells": [
                            {"idx": 0, "addr": "Linha 1", "label": "vagas=0", "val": "VIOLA DOMÍNIO", "state": "eof"}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"id_turma": "1", "existente": "1", "violacao": "Chave"},
                        "note": "id_turma=1 já está ocupado na relação Turma -> Violação de Chave.",
                        "cells": [
                            {"idx": 0, "addr": "Linha 2", "label": "id_turma=1", "val": "VIOLA CHAVE (PK)", "state": "eof"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"id_turma": "NULL", "regra": "PK != NULL", "violacao": "Entidade"},
                        "note": "Tentar atribuir NULL à chave primária (ex.: em PK não-INTEGER/composta) viola a Integridade de Entidade.",
                        "cells": [
                            {"idx": 0, "addr": "Linha 3", "label": "id_turma=NULL", "val": "VIOLA ENTIDADE", "state": "eof"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"cod_curso": "99", "Curso": "{10}", "violacao": "Referencial"},
                        "note": "cod_curso=99 não existe em Curso(cod) -> Violação de Integridade Referencial.",
                        "cells": [
                            {"idx": 0, "addr": "Linha 4", "label": "cod_curso=99", "val": "VIOLA REFERENCIAL", "state": "eof"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-4-9",
        "num": "4.9",
        "title": "Operação DELETE e Violações de Integridade Referencial",
        "pdfRef": "Elmasri Cap. 3 (3.3, p. 70)",
        "summary": "Entenda por que DELETE nunca viola domínio, chave ou entidade, mas pode violar a integridade referencial quando apaga uma tupla referenciada por outra tabela.",
        "conceptHtml": (
            "<p>Ao contrário do <code>INSERT</code>, a operação <code>DELETE</code> <strong>só pode violar a Restrição de Integridade Referencial</strong>. "
            "Ela nunca viola domínio (não insere valores), nunca viola chave (remover tuplas não cria duplicatas) e nunca viola entidade (não cria PK nula).</p>"
            "<p><strong>Quando ocorre a violação?</strong> Quando tentamos excluir uma tupla <em>t<sub>pai</sub></em> na tabela referenciada cuja PK (ou chave candidata) "
            "está sendo referenciada por uma ou mais tuplas <em>t<sub>filha</sub></em> na tabela referenciadora.</p>"
            "<p><strong>Exclusão na tabela filha:</strong> Apagar uma tupla da tabela referenciadora (que apenas <em>possui</em> a FK e não é referenciada por ninguém) <strong>nunca</strong> viola integridade referencial!</p>"
            "<p>Diante de uma violação de <code>DELETE</code> no pai, o SGBD aplica uma de três opções (Elmasri 3.3): <strong>rejeitar</strong> (RESTRICT/NO ACTION), "
            "<strong>propagar em cascata</strong> (CASCADE) ou <strong>modificar os valores da FK</strong> (SET NULL / SET DEFAULT).</p>"
        ),
        "language": "sql",
        "code": """PRAGMA foreign_keys = ON;

CREATE TABLE Categoria (id_cat INTEGER PRIMARY KEY, nome TEXT NOT NULL);
CREATE TABLE Livro (
    id_liv INTEGER PRIMARY KEY,
    titulo TEXT NOT NULL,
    id_cat INTEGER NOT NULL,
    FOREIGN KEY (id_cat) REFERENCES Categoria(id_cat) ON DELETE RESTRICT
);

INSERT INTO Categoria VALUES (1, 'Banco de Dados'), (2, 'Redes');
INSERT INTO Livro VALUES (100, 'Elmasri SBD', 1);

-- 1) DELETE na filha: sempre seguro -> OK
-- DELETE FROM Livro WHERE id_liv = 100;

-- 2) DELETE no pai SEM filhos (id_cat=2): seguro -> OK
DELETE FROM Categoria WHERE id_cat = 2;

-- 3) DELETE no pai COM filhos (id_cat=1): viola FK -> bloqueado pelo RESTRICT!
-- DELETE FROM Categoria WHERE id_cat = 1;""",
        "logicSteps": [
            "DELETE só pode violar integridade referencial — nunca domínio, chave ou integridade de entidade.",
            "Apagar tupla filha ou apagar tupla pai sem filhos vinculados nunca gera violação.",
            "Apagar tupla pai que possui ao menos uma referência ativa na filha dispara a política ON DELETE configurada (RESTRICT por padrão)."
        ],
        "pitfall": (
            "Marcar em prova que <code>DELETE</code> pode violar 'integridade de entidade' ou 'restrição de chave', ou achar que apagar um registro na tabela filha "
            "bloqueia o comando por causa da FK. Só há risco de violação quando a tupla removida é <strong>referenciada</strong> por outra tupla."
        ),
        "memoryDiagram": {
            "caption": "Impacto do DELETE em Categoria(1 e 2) observado por Livro.",
            "cells": [
                {"idx": 0, "addr": "Categoria 2", "val": "0 livros apontando", "tag": "DELETE permitido"},
                {"idx": 1, "addr": "Categoria 1", "val": "Livro 100 aponta (id_cat=1)", "tag": "DELETE viola FK -> RESTRICT"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-9",
                "tabLabel": "DELETE Pai vs Filha",
                "badge": "DML • DELETE",
                "title": "Quando o DELETE viola integridade referencial",
                "desc": "Compare exclusão de tupla pai sem referências, pai com referências e tupla filha.",
                "kind": "1d",
                "codeLines": [
                    "-- Estado: Cat={1, 2}, Livro(100 -> Cat 1)",
                    "DELETE FROM Categoria WHERE id_cat = 2;",
                    "-- DELETE FROM Categoria WHERE id_cat = 1;",
                    "DELETE FROM Livro WHERE id_liv = 100;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"Cat": "[1, 2]", "Livro(100).id_cat": "1"},
                        "note": "Estado inicial: Categoria 1 tem filho (Livro 100); Categoria 2 está vazia.",
                        "cells": [
                            {"idx": 0, "addr": "Cat 1", "label": "Categoria", "val": "BD", "active": False, "ptrs": ["Livro 100"]},
                            {"idx": 1, "addr": "Cat 2", "label": "Categoria", "val": "Redes", "active": False},
                            {"idx": 2, "addr": "Livro 100", "label": "id_cat", "val": "1", "active": False}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"alvo": "Cat 2", "filhos": "0", "status": "OK"},
                        "note": "Nenhuma tupla de Livro aponta para id_cat=2 -> DELETE executado sem violação.",
                        "cells": [
                            {"idx": 0, "addr": "Cat 1", "label": "Categoria", "val": "BD", "active": False, "ptrs": ["Livro 100"]},
                            {"idx": 1, "addr": "Cat 2", "label": "Categoria", "val": "REMOVIDA", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"alvo": "Cat 1", "filhos": "1 (Livro 100)", "status": "ERRO FK"},
                        "note": "Livro 100 referencia Cat 1 -> DELETE violaria integridade referencial e é rejeitado.",
                        "cells": [
                            {"idx": 0, "addr": "Cat 1", "label": "Categoria", "val": "PROTEGIDA", "state": "eof", "ptrs": ["Livro 100"]},
                            {"idx": 1, "addr": "Livro 100", "label": "id_cat", "val": "1", "active": True}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"alvo": "Livro 100", "status": "OK"},
                        "note": "Remover a tupla filha (Livro 100) nunca viola FK; após isso, Cat 1 ficaria livre.",
                        "cells": [
                            {"idx": 0, "addr": "Cat 1", "label": "Categoria", "val": "BD (0 filhos)", "active": True},
                            {"idx": 1, "addr": "Livro 100", "label": "Livro", "val": "REMOVIDO", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-4-10",
        "num": "4.10",
        "title": "Operação UPDATE na Chave Primária vs. na Chave Estrangeira",
        "pdfRef": "Elmasri Cap. 3 (3.3, pp. 70-71)",
        "summary": "Analise o comportamento assimétrico do UPDATE: atualizar um atributo comum só testa domínio, atualizar PK equivale a DELETE+INSERT no pai, e atualizar FK valida o novo destino no pai.",
        "conceptHtml": (
            "<p>Para avaliar o impacto de um <code>UPDATE</code> sobre a integridade do banco, Elmasri divide o problema conforme <strong>qual tipo de atributo</strong> está sendo modificado:</p>"
            "<ul>"
            "<li><strong>1. Atributo não-chave (nem PK, nem UNIQUE, nem FK):</strong> só pode violar <em>restrição de domínio</em> (tipo, <code>NOT NULL</code>, <code>CHECK</code>).</li>"
            "<li><strong>2. Atributo da Chave Primária (PK) na tabela pai:</strong> assemelha-se conceitualmente a um <code>DELETE</code> do valor antigo seguido de um <code>INSERT</code> do valor novo — portanto pode violar <em>domínio, entidade (se virar NULL), chave (se colidir) e integridade referencial</em> (se houver filhos apontando para o valor antigo, disparando <code>ON UPDATE</code>).</li>"
            "<li><strong>3. Atributo da Chave Estrangeira (FK) na tabela filha:</strong> pode violar <em>domínio</em> e <em>integridade referencial</em> (se o novo valor não nulo não existir na PK do pai). Se o novo valor for <code>NULL</code> (quando permitido) ou existir no pai, é aceito sem afetar o pai.</li>"
            "</ul>"
        ),
        "language": "sql",
        "code": """PRAGMA foreign_keys = ON;

CREATE TABLE Dept (id INTEGER PRIMARY KEY, sigla TEXT NOT NULL);
CREATE TABLE Func (
    id INTEGER PRIMARY KEY,
    nome TEXT NOT NULL,
    dept_id INTEGER,
    FOREIGN KEY (dept_id) REFERENCES Dept(id) ON UPDATE CASCADE
);

INSERT INTO Dept VALUES (1, 'TI'), (2, 'RH');
INSERT INTO Func VALUES (10, 'Clara', 1);

-- 1) UPDATE na FK (filha) para valor valido (2): OK, nao altera Dept
UPDATE Func SET dept_id = 2 WHERE id = 10;

-- 2) UPDATE na PK (pai) de 2 para 20: dispara ON UPDATE CASCADE em Func!
UPDATE Dept SET id = 20 WHERE id = 2;

SELECT id, nome, dept_id FROM Func; -- Retorna (10, 'Clara', 20)""",
        "logicSteps": [
            "Atualizar atributo comum só verifica restrições de domínio (tipo, NOT NULL, CHECK).",
            "Atualizar PK do pai verifica domínio + entidade + chave e aciona a política ON UPDATE caso existam tuplas filhas apontando para a PK antiga.",
            "Atualizar FK da filha verifica se o novo valor existe na tabela pai (ou se é NULL permitido); nunca altera a tabela pai."
        ],
        "pitfall": (
            "Achar que atualizar a FK na tabela filha (ex.: mudar <code>Func.dept_id</code> de 1 para 2) dispara <code>ON UPDATE CASCADE</code> no pai! "
            "As cláusulas <code>ON UPDATE</code> e <code>ON DELETE</code> só disparam quando a alteração ocorre na <strong>tabela pai (referenciada)</strong>."
        ),
        "memoryDiagram": {
            "caption": "UPDATE na FK (muda ponteiro da filha) vs. UPDATE na PK do pai (dispara ON UPDATE CASCADE).",
            "cells": [
                {"idx": 0, "addr": "Passo 1", "val": "Func.dept_id: 1 -> 2", "tag": "UPDATE FK (valida Dept 2)"},
                {"idx": 1, "addr": "Passo 2", "val": "Dept.id: 2 -> 20", "tag": "UPDATE PK (pai)"},
                {"idx": 2, "addr": "Cascata", "val": "Func.dept_id: 2 -> 20", "tag": "ON UPDATE CASCADE"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-10",
                "tabLabel": "UPDATE PK vs FK",
                "badge": "DML • UPDATE",
                "title": "Rastreando UPDATE na FK e na PK",
                "desc": "Veja que atualizar a FK move a referência da filha, enquanto atualizar a PK propaga pela política ON UPDATE.",
                "kind": "1d",
                "codeLines": [
                    "-- Estado: Dept={(1,'TI'),(2,'RH')}, Func=(10,'Clara',dept_id=1)",
                    "UPDATE Func SET dept_id = 2 WHERE id = 10;",
                    "-- UPDATE Func SET dept_id = 99 WHERE id = 10;",
                    "UPDATE Dept SET id = 20 WHERE id = 2;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"Dept": "{1, 2}", "Clara.dept_id": "1"},
                        "note": "Clara está vinculada ao Dept 1 ('TI').",
                        "cells": [
                            {"idx": 0, "addr": "Dept 1", "label": "PK=1", "val": "TI", "active": False, "ptrs": ["Clara"]},
                            {"idx": 1, "addr": "Dept 2", "label": "PK=2", "val": "RH", "active": False},
                            {"idx": 2, "addr": "Func 10", "label": "Clara", "val": "dept_id=1", "active": True}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"Clara.dept_id": "2", "Dept(2)": "Existe"},
                        "note": "UPDATE na FK valida que 2 existe em Dept e atualiza apenas a linha de Clara.",
                        "cells": [
                            {"idx": 0, "addr": "Dept 1", "label": "PK=1", "val": "TI", "active": False},
                            {"idx": 1, "addr": "Dept 2", "label": "PK=2", "val": "RH", "active": False, "ptrs": ["Clara"]},
                            {"idx": 2, "addr": "Func 10", "label": "Clara", "val": "dept_id=2", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Clara.dept_id": "99", "Dept(99)": "Não existe"},
                        "note": "UPDATE na FK para 99 viola integridade referencial -> comando abortado, Clara segue com 2.",
                        "cells": [
                            {"idx": 0, "addr": "Dept 2", "label": "PK=2", "val": "RH", "active": False},
                            {"idx": 1, "addr": "Func 10", "label": "Clara (99)", "val": "REJEITADO (FK)", "state": "eof"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"Dept(2)->id": "20", "Clara.dept_id": "20 (CASCADE)"},
                        "note": "UPDATE na PK do pai (2 -> 20) aciona ON UPDATE CASCADE e atualiza Clara.dept_id para 20.",
                        "cells": [
                            {"idx": 0, "addr": "Dept 20", "label": "PK=20", "val": "RH", "state": "modified", "ptrs": ["Clara"]},
                            {"idx": 1, "addr": "Func 10", "label": "Clara", "val": "dept_id=20", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-4-11",
        "num": "4.11",
        "title": "Políticas de Tratamento de Violação: RESTRICT / NO ACTION",
        "pdfRef": "Elmasri Cap. 3 (3.3, pp. 69-71); Cap. 4 (4.2, pp. 80-82)",
        "summary": "Entenda a política padrão mais conservadora do SQL: impedir a exclusão ou alteração da chave pai enquanto houver dependentes, distinguindo verificação imediata (RESTRICT) de adiada (NO ACTION).",
        "conceptHtml": (
            "<p>Quando uma operação <code>DELETE</code> ou <code>UPDATE</code> na tabela pai tenta quebrar uma referência ativa na tabela filha, o comportamento padrão "
            "da maioria dos SGBDs relacionais (como SQLite, PostgreSQL e MySQL/InnoDB) é <strong>rejeitar a operação</strong> por meio de <code>RESTRICT</code> ou <code>NO ACTION</code>.</p>"
            "<ul>"
            "<li><strong><code>RESTRICT</code>:</strong> verifica a violação <strong>imediatamente</strong> antes/durante a instrução SQL; se houver qualquer tupla filha referenciando o registro, a instrução falha na hora (mesmo dentro de uma transação).</li>"
            "<li><strong><code>NO ACTION</code>:</strong> é o padrão implícito quando você escreve apenas <code>REFERENCES Pai(id)</code> sem cláusula <code>ON DELETE</code> / <code>ON UPDATE</code>. No padrão SQL (e em SGBDs com restrições <code>DEFERRABLE</code>, como PostgreSQL), a checagem de <code>NO ACTION</code> pode ser adiada até o fim da instrução ou da transação (<code>COMMIT</code>); no SQLite sem <code>DEFERRABLE</code>, ambas rejeitam imediatamente ao fim da instrução.</li>"
            "</ul>"
            "<p><strong>Quando usar?</strong> Sempre que a exclusão de um pai não deva apagar históricos críticos nem deixá-los sem dono (ex.: não apagar um <code>Cliente</code> que já possui <code>NotasFiscais</code> emitidas).</p>"
        ),
        "language": "sql",
        "code": """PRAGMA foreign_keys = ON;

CREATE TABLE Cliente (id INTEGER PRIMARY KEY, nome TEXT NOT NULL);
CREATE TABLE NotaFiscal (
    num_nf INTEGER PRIMARY KEY,
    id_cli INTEGER NOT NULL,
    -- Sem clausula explicita equivale a ON DELETE NO ACTION ON UPDATE NO ACTION
    FOREIGN KEY (id_cli) REFERENCES Cliente(id) ON DELETE RESTRICT ON UPDATE RESTRICT
);

INSERT INTO Cliente VALUES (1, 'Empresa X');
INSERT INTO NotaFiscal VALUES (9001, 1);

-- Tentativa direta de excluir Cliente 1 falha por RESTRICT:
-- DELETE FROM Cliente WHERE id = 1; -- Runtime error: FOREIGN KEY constraint failed

-- Ordem correta quando politica e RESTRICT: primeiro remove/reatribui os filhos, depois o pai.
SELECT num_nf, id_cli FROM NotaFiscal;""",
        "logicSteps": [
            "Se nenhuma cláusula ON DELETE / ON UPDATE for escrita na FK, o padrão SQL é NO ACTION (que rejeita a operação violadora).",
            "RESTRICT nunca pode ser adiado (DEFERRABLE): bloqueia imediatamente se houver filho apontando.",
            "NO ACTION pode ser adiado (DEFERRABLE INITIALLY DEFERRED) em SGBDs compatíveis até o COMMIT da transação, permitindo corrigir os filhos antes do encerramento."
        ],
        "pitfall": (
            "Achar que <code>NO ACTION</code> significa 'não fazer nada e deixar o filho órfão'. Pelo contrário! 'No action' significa "
            "'não tomar ação automática de cascata/nulificação na filha', resultando em <strong>erro/rejeição</strong> da operação caso a referência continue quebrada."
        ),
        "memoryDiagram": {
            "caption": "RESTRICT / NO ACTION protege registros históricos (NotaFiscal) bloqueando a remoção do Cliente.",
            "cells": [
                {"idx": 0, "addr": "Cliente 1", "val": "'Empresa X'", "tag": "Alvo do DELETE"},
                {"idx": 1, "addr": "NotaFiscal 9001", "val": "id_cli = 1", "tag": "Bloqueia remoção"},
                {"idx": 2, "addr": "Resultado", "val": "Operação ABORTADA", "tag": "RESTRICT / NO ACTION"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-11",
                "tabLabel": "RESTRICT vs NO ACTION",
                "badge": "Política • Bloqueio",
                "title": "Rejeição de DELETE com RESTRICT e ordem segura",
                "desc": "Veja o bloqueio imediato do RESTRICT e como o usuário precisa tratar os filhos antes se realmente quiser excluir o pai.",
                "kind": "1d",
                "codeLines": [
                    "INSERT INTO Cliente VALUES (1, 'Empresa X');",
                    "INSERT INTO NotaFiscal VALUES (9001, 1);",
                    "-- DELETE FROM Cliente WHERE id = 1; (RESTRICT)",
                    "DELETE FROM NotaFiscal WHERE num_nf = 9001; DELETE FROM Cliente WHERE id = 1;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"Cliente": "{1}", "NotaFiscal": "{}"},
                        "note": "Cliente 1 inserido.",
                        "cells": [
                            {"idx": 0, "addr": "Cliente", "label": "id=1", "val": "Empresa X", "active": True}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"NotaFiscal": "{9001 -> Cli 1}"},
                        "note": "NotaFiscal 9001 vinculada ao Cliente 1.",
                        "cells": [
                            {"idx": 0, "addr": "Cliente", "label": "id=1", "val": "Empresa X", "active": False, "ptrs": ["NF 9001"]},
                            {"idx": 1, "addr": "NotaFiscal", "label": "9001", "val": "id_cli=1", "active": True}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"acao": "DELETE Cliente 1", "politica": "RESTRICT", "resultado": "BLOQUEADO"},
                        "note": "RESTRICT detecta NF 9001 e aborta o DELETE. Cliente 1 e NF 9001 permanecem intactos.",
                        "cells": [
                            {"idx": 0, "addr": "Cliente", "label": "id=1", "val": "BLOQUEADO (RESTRICT)", "state": "eof"},
                            {"idx": 1, "addr": "NotaFiscal", "label": "9001", "val": "id_cli=1 (Intacto)", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"passo1": "DELETE NF 9001", "passo2": "DELETE Cliente 1", "resultado": "OK"},
                        "note": "Removendo os filhos manualmente primeiro, o pai fica sem dependentes e pode ser excluído.",
                        "cells": [
                            {"idx": 0, "addr": "NotaFiscal", "label": "9001", "val": "REMOVIDA", "state": "modified"},
                            {"idx": 1, "addr": "Cliente", "label": "id=1", "val": "REMOVIDO", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-4-12",
        "num": "4.12",
        "title": "Políticas ON DELETE CASCADE e ON UPDATE CASCADE",
        "pdfRef": "Elmasri Cap. 4 (4.2, pp. 80-82); Machado Cap. 14 (p. 322)",
        "summary": "Propague automaticamente exclusões e atualizações de chave do registro pai para todos os registros dependentes, inclusive em cadeias multinível (avô -> pai -> neto).",
        "conceptHtml": (
            "<p>A cláusula <code>CASCADE</code> instrui o SGBD a <strong>propagar automaticamente</strong> a operação realizada na tabela referenciada (pai) para todas as tuplas "
            "correspondentes na tabela referenciadora (filha):</p>"
            "<ul>"
            "<li><strong><code>ON DELETE CASCADE</code>:</strong> ao excluir uma tupla no pai, todas as tuplas filhas que a referenciam são <strong>automaticamente excluídas</strong>. Se os filhos forem pais de uma terceira tabela (netos) também com <code>ON DELETE CASCADE</code>, a remoção se propaga em cadeia!</li>"
            "<li><strong><code>ON UPDATE CASCADE</code>:</strong> ao alterar a chave primária (ou <code>UNIQUE</code>) do pai de <em>k<sub>1</sub></em> para <em>k<sub>2</sub></em>, todas as FKs filhas com valor <em>k<sub>1</sub></em> são <strong>automaticamente atualizadas</strong> para <em>k<sub>2</sub></em>.</li>"
            "</ul>"
            "<p><strong>Quando usar?</strong> <code>ON DELETE CASCADE</code> é ideal para <strong>entidades fracas</strong> ou relacionamentos de composição forte "
            "(ex.: apagar um <code>Pedido</code> apaga seus <code>ItensPedido</code>; apagar um <code>Empregado</code> apaga seus <code>Dependentes</code>).</p>"
        ),
        "language": "sql",
        "code": """PRAGMA foreign_keys = ON;

CREATE TABLE Pedido (id_ped INTEGER PRIMARY KEY, cliente TEXT NOT NULL);
CREATE TABLE ItemPedido (
    id_ped  INTEGER NOT NULL,
    num_seq INTEGER NOT NULL,
    produto TEXT NOT NULL,
    PRIMARY KEY (id_ped, num_seq),
    FOREIGN KEY (id_ped) REFERENCES Pedido(id_ped)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

INSERT INTO Pedido VALUES (10, 'Ana'), (20, 'Beto');
INSERT INTO ItemPedido VALUES (10, 1, 'Teclado'), (10, 2, 'Mouse'), (20, 1, 'Monitor');

-- 1) Atualiza PK do Pedido 20 para 200 -> ItemPedido(20,1) vira (200,1)
UPDATE Pedido SET id_ped = 200 WHERE id_ped = 20;

-- 2) Remove Pedido 10 -> seus 2 itens somem automaticamente
DELETE FROM Pedido WHERE id_ped = 10;

SELECT id_ped, num_seq, produto FROM ItemPedido ORDER BY id_ped, num_seq;""",
        "logicSteps": [
            "ON UPDATE CASCADE propaga a nova chave do pai para todas as FKs filhas correspondentes.",
            "ON DELETE CASCADE exclui em efeito dominó todas as tuplas filhas associadas à tupla pai removida.",
            "Em cadeias A -> B -> C, se A->B tem ON DELETE CASCADE e B->C tem ON DELETE RESTRICT, tentar apagar A que possui neto em C falha tudo (atomicidade)!"
        ],
        "pitfall": (
            "Aplicar <code>ON DELETE CASCADE</code> indiscriminadamente em tabelas de auditoria ou negócio importante: excluir um <code>Departamento</code> ou <code>Usuario</code> "
            "com <code>ON DELETE CASCADE</code> pode apagar silenciosamente milhares de faturas e históricos de vendas."
        ),
        "memoryDiagram": {
            "caption": "Propagação CASCADE em Pedido -> ItemPedido.",
            "cells": [
                {"idx": 0, "addr": "UPDATE PK", "val": "Pedido 20 -> 200", "tag": "ItemPedido(20,1) -> (200,1)"},
                {"idx": 1, "addr": "DELETE Pai", "val": "Pedido 10 removido", "tag": "ItemPedido(10,1) e (10,2) removidos"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-12",
                "tabLabel": "Cascata Dupla",
                "badge": "ON DELETE/UPDATE CASCADE",
                "title": "Execução de ON UPDATE CASCADE e ON DELETE CASCADE",
                "desc": "Veja como as linhas filhas acompanham automaticamente a atualização de chave e a remoção do pai.",
                "kind": "1d",
                "codeLines": [
                    "INSERT INTO Pedido VALUES (10,'Ana'), (20,'Beto');",
                    "INSERT INTO ItemPedido VALUES (10,1,'Teclado'), (10,2,'Mouse'), (20,1,'Monitor');",
                    "UPDATE Pedido SET id_ped = 200 WHERE id_ped = 20;",
                    "DELETE FROM Pedido WHERE id_ped = 10;"
                ],
                "steps": [
                    {
                        "line": 1,
                        "vars": {"Pedidos": "{10, 20}", "Itens": "3 linhas"},
                        "note": "Pedido 10 tem 2 itens (Teclado, Mouse) e Pedido 20 tem 1 item (Monitor).",
                        "cells": [
                            {"idx": 0, "addr": "Item(10,1)", "label": "Ped 10", "val": "Teclado", "active": False},
                            {"idx": 1, "addr": "Item(10,2)", "label": "Ped 10", "val": "Mouse", "active": False},
                            {"idx": 2, "addr": "Item(20,1)", "label": "Ped 20", "val": "Monitor", "active": False}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Pedido.id": "20 -> 200", "cascata": "Item(20,1).id_ped = 200"},
                        "note": "ON UPDATE CASCADE atualiza a PK de Pedido 20 para 200 e propaga para ItemPedido.",
                        "cells": [
                            {"idx": 0, "addr": "Item(10,1)", "label": "Ped 10", "val": "Teclado", "active": False},
                            {"idx": 1, "addr": "Item(10,2)", "label": "Ped 10", "val": "Mouse", "active": False},
                            {"idx": 2, "addr": "Item(200,1)", "label": "Ped 200", "val": "Monitor", "state": "modified"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"Pedido.del": "10", "cascata": "Remove (10,1) e (10,2)"},
                        "note": "ON DELETE CASCADE remove Pedido 10 e apaga em cascata Teclado e Mouse; sobra apenas (200,1).",
                        "cells": [
                            {"idx": 0, "addr": "Item(10,1)", "label": "REMOVIDO", "val": "Teclado", "state": "eof"},
                            {"idx": 1, "addr": "Item(10,2)", "label": "REMOVIDO", "val": "Mouse", "state": "eof"},
                            {"idx": 2, "addr": "Item(200,1)", "label": "Ped 200", "val": "Monitor (Resta)", "active": True}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-4-13",
        "num": "4.13",
        "title": "Políticas SET NULL e SET DEFAULT (Quando Usar Cada Uma)",
        "pdfRef": "Elmasri Cap. 4 (4.2, pp. 80-82); Machado Cap. 14 (p. 322)",
        "summary": "Saiba preservar registros filhos após exclusão ou alteração no pai atribuindo NULL (FK opcional) ou um valor padrão válido (como uma categoria genérica).",
        "conceptHtml": (
            "<p>Quando queremos manter as tuplas da tabela filha mesmo após apagar ou alterar a chave da tupla pai, usamos políticas de <strong>desvinculação ou redirecionamento</strong>:</p>"
            "<ul>"
            "<li><strong><code>ON DELETE SET NULL</code> / <code>ON UPDATE SET NULL</code>:</strong> preenche a FK das tuplas filhas afetadas com <code>NULL</code>. "
            "<strong>Pré-condição obrigatória:</strong> a coluna FK <em>não pode ter <code>NOT NULL</code></em> (e não pode compor a PK da filha)! "
            "<em>Uso típico:</em> apagar um <code>Gerente</code> ou <code>Departamento</code> temporário mantém os <code>Funcionarios</code> cadastrados com <code>id_dept = NULL</code> (sem departamento).</li>"
            "<li><strong><code>ON DELETE SET DEFAULT</code> / <code>ON UPDATE SET DEFAULT</code>:</strong> preenche a FK das tuplas filhas afetadas com o valor definido em <code>DEFAULT</code> na coluna. "
            "<strong>Pré-condição crítica:</strong> o valor <code>DEFAULT</code> <strong>precisa existir</strong> como PK/UNIQUE válida na tabela pai! Se o valor padrão não existir (ou se tentarem apagar o próprio registro padrão), ocorre erro de FK. "
            "<em>Uso típico:</em> apagar uma categoria de produto move os produtos para a categoria <code>0</code> ('Sem Categoria').</li>"
            "</ul>"
        ),
        "language": "sql",
        "code": """PRAGMA foreign_keys = ON;

CREATE TABLE Equipe (id_eq INTEGER PRIMARY KEY, nome TEXT NOT NULL);
CREATE TABLE Tarefa (
    id_tar    INTEGER PRIMARY KEY,
    titulo    TEXT NOT NULL,
    id_eq_opt INTEGER,                       -- Permite NULL -> SET NULL
    id_eq_def INTEGER NOT NULL DEFAULT 0,    -- DEFAULT 0 deve existir em Equipe!
    FOREIGN KEY (id_eq_opt) REFERENCES Equipe(id_eq) ON DELETE SET NULL,
    FOREIGN KEY (id_eq_def) REFERENCES Equipe(id_eq) ON DELETE SET DEFAULT
);

INSERT INTO Equipe VALUES (0, 'Backlog Geral'), (1, 'Mobile'), (2, 'Web');
INSERT INTO Tarefa VALUES (10, 'Ajustar Login', 1, 2);

-- Ao remover Equipe 1 e Equipe 2:
DELETE FROM Equipe WHERE id_eq IN (1, 2);

-- Resultado: id_eq_opt vira NULL; id_eq_def vira 0 ('Backlog Geral')
SELECT id_tar, titulo, id_eq_opt, id_eq_def FROM Tarefa;""",
        "logicSteps": [
            "SET NULL preserva o registro filho desconectando-o (FK = NULL), mas falha se a coluna FK possuir restrição NOT NULL.",
            "SET DEFAULT substitui a FK pelo valor DEFAULT da coluna, mantendo o vínculo obrigatório (mesmo com NOT NULL).",
            "Para SET DEFAULT funcionar em runtime, o registro correspondente ao DEFAULT (ex.: id_eq = 0) deve obrigatoriamente existir na tabela pai."
        ],
        "pitfall": (
            "Combinar <code>id_eq INTEGER NOT NULL ... ON DELETE SET NULL</code> — isso cria uma contradição lógica (em alguns SGBDs falha no DDL, em outros falha no <code>DELETE</code> ao tentar gravar <code>NULL</code> em coluna <code>NOT NULL</code>). "
            "E no <code>SET DEFAULT</code>, esquecer de inserir a tupla padrão (ex.: id <code>0</code>) na tabela pai."
        ),
        "memoryDiagram": {
            "caption": "Comparação prática na tabela Tarefa após DELETE das equipes 1 e 2.",
            "cells": [
                {"idx": 0, "addr": "Antes", "val": "opt=1, def=2", "tag": "Vinculada às equipes 1 e 2"},
                {"idx": 1, "addr": "SET NULL", "val": "opt=NULL", "tag": "Equipe 1 removida -> NULL"},
                {"idx": 2, "addr": "SET DEFAULT", "val": "def=0 ('Backlog')", "tag": "Equipe 2 removida -> DEFAULT 0"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-13",
                "tabLabel": "SET NULL vs DEFAULT",
                "badge": "Políticas • Preservação",
                "title": "Preservando Tarefa após remoção dos pais",
                "desc": "Observe os dois comportamentos em uma mesma tupla de Tarefa quando Equipe 1 e Equipe 2 são excluídas.",
                "kind": "1d",
                "codeLines": [
                    "INSERT INTO Equipe VALUES (0, 'Backlog'), (1, 'Mobile'), (2, 'Web');",
                    "INSERT INTO Tarefa VALUES (10, 'Ajustar Login', 1, 2);",
                    "DELETE FROM Equipe WHERE id_eq = 1;",
                    "DELETE FROM Equipe WHERE id_eq = 2;"
                ],
                "steps": [
                    {
                        "line": 1,
                        "vars": {"id_tar": "10", "id_eq_opt": "1", "id_eq_def": "2"},
                        "note": "Tarefa 10 aponta para Equipe 1 (opt) e Equipe 2 (def).",
                        "cells": [
                            {"idx": 0, "addr": "Tarefa 10", "label": "id_eq_opt", "val": "1 (Mobile)", "active": True},
                            {"idx": 1, "addr": "Tarefa 10", "label": "id_eq_def", "val": "2 (Web)", "active": True}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"del": "Equipe 1", "politica": "ON DELETE SET NULL", "id_eq_opt": "NULL"},
                        "note": "Equipe 1 removida -> ON DELETE SET NULL zera id_eq_opt para NULL sem apagar Tarefa 10.",
                        "cells": [
                            {"idx": 0, "addr": "Tarefa 10", "label": "id_eq_opt", "val": "NULL", "state": "modified"},
                            {"idx": 1, "addr": "Tarefa 10", "label": "id_eq_def", "val": "2 (Web)", "active": False}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"del": "Equipe 2", "politica": "ON DELETE SET DEFAULT", "id_eq_def": "0"},
                        "note": "Equipe 2 removida -> ON DELETE SET DEFAULT grava 0, que aponta para Equipe(0,'Backlog').",
                        "cells": [
                            {"idx": 0, "addr": "Tarefa 10", "label": "id_eq_opt", "val": "NULL", "active": False},
                            {"idx": 1, "addr": "Tarefa 10", "label": "id_eq_def", "val": "0 (Backlog)", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-4-14",
        "num": "4.14",
        "title": "Restrições Semânticas Gerais e Autorreferenciamento (FK na Mesma Tabela)",
        "pdfRef": "Elmasri Cap. 3 (3.2, pp. 67-68) & Cap. 5 (5.2, pp. 106-107)",
        "summary": "Aprenda a modelar hierarquias recursivas com FK apontando para a PK da própria tabela (ex.: supervisor_id) e conheça restrições semânticas gerais (ASSERTION e Triggers).",
        "conceptHtml": (
            "<p>Uma chave estrangeira não precisa apontar para uma tabela <em>diferente</em>: no <strong>autorreferenciamento</strong> (relacionamento recursivo 1:N ou 1:1), "
            "uma relação <em>R</em> possui uma FK que referencia a <strong>própria PK de <em>R</em></strong>.</p>"
            "<p><strong>Exemplo clássico (Elmasri Fig. 3.5):</strong> Em <code>EMPREGADO(Cpf, Nome, Super_cpf)</code>, o atributo <code>Super_cpf</code> aponta para <code>EMPREGADO(Cpf)</code>. "
            "Note que o presidente da empresa (topo da hierarquia) precisa ter <code>Super_cpf = NULL</code> (ou apontar para si mesmo), senão nunca conseguiríamos inserir o primeiro empregado!</p>"
            "<p><strong>Restrições Semânticas Gerais (ou de Estado / Transição):</strong> Regras de negócio que cruzam múltiplas tuplas ou tabelas (ex.: <em>'o salário de um empregado não pode superar o de seu supervisor'</em>, ou <em>'salário não pode diminuir'</em>) "
            "não cabem em um simples <code>CHECK</code> de linha. No SQL teórico, expressam-se com <code>CREATE ASSERTION</code>; na prática (SQLite, PostgreSQL, MySQL), implementam-se com <strong>Triggers</strong> (<code>BEFORE INSERT / UPDATE</code>).</p>"
        ),
        "language": "sql",
        "code": """PRAGMA foreign_keys = ON;

CREATE TABLE Empregado (
    id_emp        INTEGER PRIMARY KEY,
    nome          TEXT NOT NULL,
    salario       REAL NOT NULL,
    id_supervisor INTEGER, -- FK autorreferenciada! Deve permitir NULL para o topo
    FOREIGN KEY (id_supervisor) REFERENCES Empregado(id_emp) ON DELETE SET NULL
);

-- Trigger para restricao semantica: subordinado nao pode ganhar mais que seu supervisor
CREATE TRIGGER trg_salario_sup BEFORE INSERT ON Empregado
WHEN NEW.id_supervisor IS NOT NULL
BEGIN
    SELECT RAISE(ABORT, 'Salario excede o do supervisor')
    WHERE NEW.salario > (SELECT salario FROM Empregado WHERE id_emp = NEW.id_supervisor);
END;

INSERT INTO Empregado VALUES (1, 'Alice (CEO)', 15000.0, NULL);
INSERT INTO Empregado VALUES (2, 'Bruno (Dev)', 9000.0, 1);

-- Consulta hierarquica por autojunção (self-join)
SELECT e.nome AS empregado, COALESCE(s.nome, 'SEM SUPERVISOR') AS supervisor
FROM Empregado e
LEFT JOIN Empregado s ON e.id_supervisor = s.id_emp
ORDER BY e.id_emp;""",
        "logicSteps": [
            "No autorreferenciamento, a FK deve permitir NULL (ou auto-apontamento) para viabilizar a inserção da raiz da hierarquia.",
            "ON DELETE SET NULL é a escolha mais segura em hierarquias de chefia: se um gerente sair, seus subordinados ficam temporariamente com id_supervisor = NULL em vez de serem apagados em cascata.",
            "Regras entre linhas/tabelas (como salário <= salário do supervisor) exigem ASSERTION na teoria ou TRIGGER na prática (pois CHECK enxerga apenas a linha atual)."
        ],
        "pitfall": (
            "Colocar <code>NOT NULL</code> em uma FK autorreferenciada sem pensar na raiz da árvore — fica impossível inserir o primeiro registro se você não inserir a si mesmo primeiro —, "
            "ou usar <code>ON DELETE CASCADE</code> numa hierarquia de chefia (apagar o CEO apagaria a empresa inteira!)."
        ),
        "memoryDiagram": {
            "caption": "Autorreferenciamento em Empregado: Bruno(2) aponta para Alice(1), que possui NULL.",
            "cells": [
                {"idx": 0, "addr": "Tupla 1", "val": "id=1, Alice, sup=NULL", "tag": "Raiz da hierarquia"},
                {"idx": 1, "addr": "Tupla 2", "val": "id=2, Bruno, sup=1", "tag": "Aponta para id=1 na mesma tabela"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-14",
                "tabLabel": "Autorreferência + Trigger",
                "badge": "Recursivo • Semântica",
                "title": "Hierarquia na mesma tabela e regra salarial via Trigger",
                "desc": "Acompanhe a inserção do CEO (NULL), de Bruno (válido) e o bloqueio semântico de Carla (salário maior que o supervisor).",
                "kind": "1d",
                "codeLines": [
                    "INSERT INTO Empregado VALUES (1, 'Alice', 15000, NULL);",
                    "INSERT INTO Empregado VALUES (2, 'Bruno', 9000, 1);",
                    "-- INSERT INTO Empregado VALUES (3, 'Carla', 12000, 2);",
                    "DELETE FROM Empregado WHERE id_emp = 1;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"Alice.id": "1", "Alice.sup": "NULL", "Alice.sal": "15000"},
                        "note": "Alice entra como raiz sem supervisor (NULL).",
                        "cells": [
                            {"idx": 0, "addr": "id=1", "label": "Alice", "val": "sal=15000, sup=NULL", "active": True}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"Bruno.id": "2", "Bruno.sup": "1", "Bruno.sal": "9000 <= 15000"},
                        "note": "FK id_supervisor=1 existe (Alice) e Trigger aprova 9000 <= 15000.",
                        "cells": [
                            {"idx": 0, "addr": "id=1", "label": "Alice", "val": "sal=15000, sup=NULL", "active": False, "ptrs": ["Bruno"]},
                            {"idx": 1, "addr": "id=2", "label": "Bruno", "val": "sal=9000, sup=1", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Carla.sup": "2 (sal=9000)", "Carla.sal": "12000", "Trigger": "ABORT"},
                        "note": "FK 2 existe, mas a restrição semântica do Trigger bloqueia 12000 > 9000.",
                        "cells": [
                            {"idx": 0, "addr": "id=2", "label": "Bruno", "val": "sal=9000", "active": False},
                            {"idx": 1, "addr": "id=3", "label": "Carla", "val": "BLOQUEADA (Trigger)", "state": "eof"}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"del": "Alice (1)", "politica": "SET NULL", "Bruno.sup": "NULL"},
                        "note": "ON DELETE SET NULL desvincula Bruno (sup=NULL) em vez de apagá-lo.",
                        "cells": [
                            {"idx": 0, "addr": "id=1", "label": "Alice", "val": "REMOVIDA", "state": "eof"},
                            {"idx": 1, "addr": "id=2", "label": "Bruno", "val": "sal=9000, sup=NULL", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-4-15",
        "num": "4.15",
        "title": "Implementando Chaves e Integridade Referencial em SQLite/SQL Real",
        "pdfRef": "Elmasri Cap. 4 (4.1-4.2, pp. 77-82); Machado Cap. 14 (pp. 314-322)",
        "summary": "Domine as armadilhas reais de implementação em SQLite e SQL padrão: ativação de PRAGMA foreign_keys = ON, ordem de criação/drop, restrições nomeadas (CONSTRAINT) e diagnóstico com foreign_key_check.",
        "conceptHtml": (
            "<p>Conhecer a teoria não basta se o SGBD estiver configurado errado ou se o script DDL quebrar na execução. Em projetos reais com <strong>SQLite</strong> e SQL ANSI, atente para quatro regras práticas:</p>"
            "<ul>"
            "<li><strong>1. Ativar FKs no SQLite:</strong> Por compatibilidade legada, o SQLite inicia toda conexão com <code>PRAGMA foreign_keys = OFF</code>! Sem executar <code>PRAGMA foreign_keys = ON;</code> no início da conexão, nenhuma FK é fiscalizada.</li>"
            "<li><strong>2. Ordem de <code>CREATE</code> e <code>DROP</code>:</strong> Crie primeiro as tabelas <em>pai</em> (referenciadas) e depois as <em>filhas</em>; ao destruir, faça o inverso (<code>DROP TABLE</code> das filhas antes dos pais).</li>"
            "<li><strong>3. Restrições nomeadas e alvo válido:</strong> Use <code>CONSTRAINT fk_nome FOREIGN KEY (...) REFERENCES Pai(...)</code> para mensagens de erro legíveis. A coluna referenciada no pai <strong>precisa</strong> ser <code>PRIMARY KEY</code> ou possuir índice <code>UNIQUE</code> (senão ocorre <em>foreign key mismatch</em>!).</li>"
            "<li><strong>4. Auditoria de órfãos:</strong> Se dados foram importados com FKs desligadas, <code>PRAGMA foreign_key_check;</code> (ou um <code>LEFT JOIN ... WHERE pai.pk IS NULL</code>) localiza imediatamente as linhas corrompidas.</li>"
            "</ul>"
        ),
        "language": "sql",
        "code": """-- 1) OBRIGATORIO em toda sessao SQLite!
PRAGMA foreign_keys = ON;

CREATE TABLE Editor (
    id_ed INTEGER PRIMARY KEY,
    cnpj  TEXT NOT NULL UNIQUE
);

CREATE TABLE Artigo (
    id_art  INTEGER PRIMARY KEY,
    titulo  TEXT NOT NULL,
    cnpj_ed TEXT NOT NULL,
    CONSTRAINT fk_artigo_editor
        FOREIGN KEY (cnpj_ed) REFERENCES Editor(cnpj) -- Valido pois cnpj e UNIQUE!
        ON UPDATE CASCADE
        ON DELETE RESTRICT
);

INSERT INTO Editor VALUES (1, '12.345.678/0001-99');
INSERT INTO Artigo VALUES (10, 'Normalizacao', '12.345.678/0001-99');

-- Auditoria nativa de integridade no SQLite (retorna 0 linhas se tudo estiver integro)
PRAGMA foreign_key_check;""",
        "logicSteps": [
            "No SQLite, PRAGMA foreign_keys = ON deve ser executado por conexão antes de rodar DML; nunca confie que FKs já vêm ligadas.",
            "A coluna referenciada em REFERENCES Pai(col) deve ser PK ou UNIQUE (com mesmo número de colunas em FKs compostas); caso contrário ocorre 'foreign key mismatch'.",
            "Para auditar bancos já populados, use PRAGMA foreign_key_check ou uma consulta LEFT JOIN filtrando onde a chave do pai é NULL."
        ],
        "pitfall": (
            "Testar um script de violações no SQLite esquecendo <code>PRAGMA foreign_keys = ON;</code> e concluir que 'a FK não funcionou' ou "
            "referenciar uma coluna comum (sem <code>PRIMARY KEY</code> nem <code>UNIQUE</code>) na tabela pai, gerando erro de <em>foreign key mismatch</em>."
        ),
        "memoryDiagram": {
            "caption": "Checklist de produção em SQLite: PRAGMA ON + alvo PK/UNIQUE + ordem Pai->Filha.",
            "cells": [
                {"idx": 0, "addr": "Sessão", "val": "PRAGMA foreign_keys = ON", "tag": "Liga fiscalização"},
                {"idx": 1, "addr": "Alvo Pai", "val": "Editor(cnpj) UNIQUE", "tag": "Índice obrigatório no pai"},
                {"idx": 2, "addr": "Auditoria", "val": "PRAGMA foreign_key_check", "tag": "0 linhas = íntegro"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-4-15",
                "tabLabel": "SQLite na Prática",
                "badge": "SQLite • Produção",
                "title": "Ciclo completo de verificação FK no SQLite",
                "desc": "Acompanhe o comportamento com PRAGMA OFF vs ON e a auditoria final via foreign_key_check.",
                "kind": "1d",
                "codeLines": [
                    "PRAGMA foreign_keys = OFF; -- Padrao inicial perigoso",
                    "PRAGMA foreign_keys = ON;  -- Ativa fiscalizacao",
                    "INSERT INTO Artigo VALUES (10, 'Norm', '12.345.678/0001-99');",
                    "PRAGMA foreign_key_check;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"foreign_keys": "0 (OFF)", "risco": "Permite órfãos"},
                        "note": "Por padrão ao abrir conexão SQLite, foreign_keys vale 0 (OFF): FKs são ignoradas!",
                        "cells": [
                            {"idx": 0, "addr": "PRAGMA", "label": "foreign_keys", "val": "0 (OFF)", "state": "eof"}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"foreign_keys": "1 (ON)", "status": "Fiscalização ativa"},
                        "note": "PRAGMA foreign_keys = ON habilita a checagem imediata de INSERT, UPDATE e DELETE.",
                        "cells": [
                            {"idx": 0, "addr": "PRAGMA", "label": "foreign_keys", "val": "1 (ON)", "state": "modified"}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"Artigo.cnpj_ed": "'12.345.678/0001-99'", "Editor.UNIQUE": "Encontrado"},
                        "note": "Artigo referencia Editor(cnpj), que possui índice UNIQUE -> inserção validada com sucesso.",
                        "cells": [
                            {"idx": 0, "addr": "Editor", "label": "UNIQUE cnpj", "val": "12.345...", "active": False, "ptrs": ["Artigo 10"]},
                            {"idx": 1, "addr": "Artigo 10", "label": "FK cnpj_ed", "val": "12.345... (OK)", "active": True}
                        ]
                    },
                    {
                        "line": 3,
                        "vars": {"foreign_key_check": "0 violações"},
                        "note": "PRAGMA foreign_key_check varre todas as tabelas e confirma zero registros órfãos.",
                        "cells": [
                            {"idx": 0, "addr": "Auditoria", "label": "órfãos", "val": "0 (Íntegro)", "state": "modified"}
                        ]
                    }
                ]
            }
        ]
    }
]


MCQ_BD4 = [
    {
        "id": "bd-rel-q1",
        "category": "bd-relacional",
        "subtopic": "4.1 Conceitos Formais",
        "level": "Básico",
        "title": "Grau vs. Cardinalidade de uma relação",
        "stem": "Considere o esquema de relação <code>ALUNO(ra, nome, curso, periodo, email)</code> que, em determinado momento, armazena 120 estudantes cadastrados. De acordo com a terminologia formal do modelo relacional, o grau e a cardinalidade dessa relação valem, respectivamente:",
        "options": [
            "5 e 120",
            "120 e 5",
            "5 e 5",
            "120 e 120",
            "6 e 120"
        ],
        "correct": 0,
        "gabaritoResumo": "Grau (aridade) é a quantidade de atributos do esquema (5); cardinalidade é o número de tuplas da instância atual (120).",
        "steps": [
            "Conte os atributos no esquema ALUNO: ra, nome, curso, periodo, email -> 5 atributos (grau = 5).",
            "Conte as tuplas da instância atual: 120 estudantes -> cardinalidade = 120."
        ],
        "optionExplanations": [
            "Correta! Grau = 5 atributos (colunas) e cardinalidade = 120 tuplas (linhas).",
            "Incorreta: inverteu os conceitos de grau e cardinalidade.",
            "Incorreta: 5 é apenas o grau; a cardinalidade é 120.",
            "Incorreta: 120 é apenas a cardinalidade.",
            "Incorreta: o esquema possui 5 atributos declarados, não 6."
        ]
    },
    {
        "id": "bd-rel-q2",
        "category": "bd-relacional",
        "subtopic": "4.1 Conceitos Formais",
        "level": "Intermediário",
        "title": "Produto cartesiano e definição matemática de relação",
        "stem": "Sejam os domínios <code>D1 = {1, 2}</code> e <code>D2 = {'A', 'B', 'C'}</code> para o esquema <code>R(cod, letra)</code>. Matematicamente, uma instância válida <code>r(R)</code> é:",
        "options": [
            "Sempre igual à união D1 ∪ D2, contendo exatamente 5 elementos.",
            "Qualquer subconjunto do produto cartesiano D1 × D2 (que possui 6 pares ordenados possíveis).",
            "Obrigatoriamente igual ao produto cartesiano completo D1 × D2 com 6 tuplas.",
            "Uma sequência ordenada onde (1, 'A') e (1, 'A') podem aparecer duas vezes.",
            "Um conjunto de 2 tuplas de 3 atributos cada."
        ],
        "correct": 1,
        "gabaritoResumo": "Uma instância r(R) é qualquer subconjunto de D1 × D2 × ... × Dn, podendo ter de 0 até |D1|·|D2| tuplas.",
        "steps": [
            "Calcule |D1 × D2| = 2 × 3 = 6 pares possíveis.",
            "Uma relação r(R) é qualquer subconjunto ⊆ D1 × D2 (inclusive o conjunto vazio ou um subconjunto próprio)."
        ],
        "optionExplanations": [
            "Incorreta: relação é subconjunto do produto cartesiano, não da união.",
            "Correta! r(R) ⊆ D1 × D2 (6 pares possíveis; a instância seleciona os pares válidos).",
            "Incorreta: nem toda combinação do produto cartesiano precisa estar presente.",
            "Incorreta: relações são conjuntos e não admitem tuplas duplicadas.",
            "Incorreta: o grau é 2 (dois atributos), não 3."
        ]
    },
    {
        "id": "bd-rel-q3",
        "category": "bd-relacional",
        "subtopic": "4.2 Características e NULL",
        "level": "Básico",
        "title": "Propriedades formais de uma relação",
        "stem": "Sobre as características formais de uma relação segundo Elmasri & Navathe, assinale a alternativa CORRETA:",
        "options": [
            "A ordem das tuplas dentro de uma relação é significativa e altera o significado lógico dos dados.",
            "Uma mesma relação pode conter duas tuplas completamente idênticas se inseridas em momentos diferentes.",
            "Cada valor de atributo em uma tupla deve ser atômico, não sendo permitidos valores compostos ou multivalorados na mesma célula.",
            "A ordem dos atributos é imutável, mesmo quando os valores estão associados explicitamente ao nome do atributo.",
            "O valor NULL representa exclusivamente o número zero em atributos numéricos."
        ],
        "correct": 2,
        "gabaritoResumo": "A atomicidade de valores (1FN) é requisito do modelo relacional; tuplas não têm ordem nem duplicatas.",
        "steps": [
            "Relações são conjuntos de tuplas: não há duplicatas nem ordenação inerente de linhas.",
            "Cada atributo contém um valor atômico de seu domínio (modelo relacional plano)."
        ],
        "optionExplanations": [
            "Incorreta: a ordenação das tuplas é irrelevante no modelo relacional.",
            "Incorreta: conjuntos não admitem tuplas duplicadas.",
            "Correta! Valores atômicos (indivisíveis) são exigência básica do modelo relacional.",
            "Incorreta: quando tratados como pares <atributo, valor>, a ordem das colunas também é irrelevante.",
            "Incorreta: NULL indica valor desconhecido, indisponível ou não aplicável — nunca zero."
        ]
    },
    {
        "id": "bd-rel-q4",
        "category": "bd-relacional",
        "subtopic": "4.2 Características e NULL",
        "level": "Intermediário",
        "title": "Avaliação de predicados com NULL em SQL",
        "stem": "Dada a tabela <code>Pessoa(id, nome, telefone)</code> com as tuplas <code>(1, 'Ana', '9999')</code>, <code>(2, 'Bia', NULL)</code> e <code>(3, 'Caio', '')</code>, quantas linhas retorna a consulta abaixo?",
        "code": "SELECT id FROM Pessoa WHERE telefone <> '9999';",
        "options": [
            "0 linhas",
            "2 linhas (Ana e Bia)",
            "2 linhas (Bia e Caio)",
            "1 linha (apenas Caio)",
            "3 linhas"
        ],
        "correct": 3,
        "gabaritoResumo": "String vazia '' é diferente de '9999' (TRUE), mas NULL <> '9999' resulta em UNKNOWN e é descartado.",
        "steps": [
            "Para Ana ('9999'): '9999' <> '9999' -> FALSE.",
            "Para Bia (NULL): NULL <> '9999' -> UNKNOWN (descartada pelo WHERE).",
            "Para Caio (''): '' <> '9999' -> TRUE (selecionada)."
        ],
        "optionExplanations": [
            "Incorreta: Caio possui string vazia '', que é um valor conhecido diferente de '9999'.",
            "Incorreta: Ana tem exatamente '9999' (FALSE).",
            "Incorreta: Bia tem NULL, que nunca gera TRUE em comparações com <>.",
            "Correta! Apenas Caio (id=3) avalia para TRUE; Bia (NULL) produz UNKNOWN.",
            "Incorreta: Ana é FALSE e Bia é UNKNOWN."
        ]
    },
    {
        "id": "bd-rel-q5",
        "category": "bd-relacional",
        "subtopic": "4.3 Chaves (SK, CK, PK, Alt)",
        "level": "Básico",
        "title": "Distinção entre Superchave e Chave Candidata",
        "stem": "Em uma relação <code>FUNCIONARIO(cpf, rg, email, nome, setor)</code>, sabe-se que <code>{cpf}</code>, <code>{rg}</code> e <code>{email}</code> nunca se repetem no domínio da empresa. Considerando o conjunto de atributos <code>K = {cpf, nome}</code>, pode-se afirmar que <code>K</code> é:",
        "options": [
            "Chave candidata, pois identifica unicamente cada funcionário.",
            "Chave primária composta obrigatória.",
            "Chave estrangeira interna.",
            "Chave alternativa, pois não foi escolhida como chave primária.",
            "Superchave, mas NÃO chave candidata, pois contém o atributo redundante 'nome'."
        ],
        "correct": 4,
        "gabaritoResumo": "Toda chave candidata é superchave minimal; como {cpf} sozinho já identifica unicamente, {cpf, nome} é apenas superchave.",
        "steps": [
            "Verifique unicidade: como {cpf} já é único, {cpf, nome} também nunca se repete (é superchave).",
            "Verifique minimalidade: ao remover 'nome', resta {cpf}, que continua único -> logo {cpf, nome} NÃO é minimal."
        ],
        "optionExplanations": [
            "Incorreta: chave candidata exige unicidade E minimalidade.",
            "Incorreta: não há necessidade de incluir 'nome' na PK.",
            "Incorreta: não envolve referência a outra chave.",
            "Incorreta: chave alternativa precisa antes ser chave candidata.",
            "Correta! K é superchave por garantir unicidade, mas falha no critério de minimalidade."
        ]
    },
    {
        "id": "bd-rel-q6",
        "category": "bd-relacional",
        "subtopic": "4.3 Chaves (SK, CK, PK, Alt)",
        "level": "Intermediário",
        "title": "Chaves candidatas, primária e alternativas",
        "stem": "Uma relação possui exatamente três chaves candidatas: <code>K1 = {id}</code>, <code>K2 = {sigla}</code> e <code>K3 = {cod_inep, uf}</code>. Se o projetista escolher <code>K1</code> como chave primária, então <code>K2</code> e <code>K3</code> passam a ser classificadas como:",
        "options": [
            "Superchaves inválidas",
            "Chaves estrangeiras",
            "Chaves alternativas (ou secundárias)",
            "Chaves fracas",
            "Atributos multivalorados"
        ],
        "correct": 2,
        "gabaritoResumo": "As chaves candidatas não escolhidas como chave primária recebem o nome de chaves alternativas.",
        "steps": [
            "Entre todas as chaves candidatas da relação, uma é eleita Chave Primária (PK).",
            "Todas as demais chaves candidatas tornam-se Chaves Alternativas (implementadas com UNIQUE NOT NULL)."
        ],
        "optionExplanations": [
            "Incorreta: continuam sendo superchaves e chaves candidatas válidas.",
            "Incorreta: chave estrangeira é um atributo que referencia outra chave em outra tabela (ou na mesma).",
            "Correta! Chaves candidatas preteridas na escolha da PK são chaves alternativas.",
            "Incorreta: não existe conceito de 'chave fraca' (existe entidade fraca).",
            "Incorreta: atributos multivalorados nem sequer pertencem a relações na 1FN."
        ]
    },
    {
        "id": "bd-rel-q7",
        "category": "bd-relacional",
        "subtopic": "4.4 Chave Estrangeira e Esquemas",
        "level": "Básico",
        "title": "Regras de compatibilidade de Chave Estrangeira",
        "stem": "Considere as tabelas <code>AUTOR(id_autor, nome)</code> e <code>OBRA(isbn, titulo, cod_escritor)</code>, onde <code>cod_escritor</code> é chave estrangeira referenciando <code>AUTOR(id_autor)</code>. Qual afirmação está CORRETA?",
        "options": [
            "Os domínios de cod_escritor e id_autor devem ser compatíveis, mesmo que seus nomes sejam diferentes.",
            "O nome da coluna em OBRA deve obrigatoriamente ser 'id_autor', senão o SQL rejeita a FK.",
            "Toda chave estrangeira é automaticamente a chave primária da tabela onde é declarada.",
            "Uma tabela pode possuir no máximo uma chave estrangeira em seu esquema.",
            "Chaves estrangeiras só podem referenciar chaves primárias inteiras (INTEGER)."
        ],
        "correct": 0,
        "gabaritoResumo": "Os nomes dos atributos PK e FK podem diferir; o requisito formal é terem o mesmo domínio (tipo compatível).",
        "steps": [
            "Na definição de FK, exige-se compatibilidade de domínio entre t1[FK] e t2[PK] (ou UNIQUE).",
            "Os nomes das colunas (cod_escritor vs id_autor) não precisam coincidir."
        ],
        "optionExplanations": [
            "Correta! Compatibilidade de domínio é obrigatória; igualdade de nomes não.",
            "Incorreta: nomes distintos são totalmente permitidos e comuns (ex.: gerente_id -> id_func).",
            "Incorreta: uma FK só vira parte da PK se o modelo exigir (ex.: tabela associativa N:M ou entidade fraca).",
            "Incorreta: uma tabela pode ter diversas FKs para várias tabelas diferentes.",
            "Incorreta: FKs podem referenciar chaves de qualquer domínio (TEXT, CHAR, compostas, UNIQUE)."
        ]
    },
    {
        "id": "bd-rel-q8",
        "category": "bd-relacional",
        "subtopic": "4.4 Chave Estrangeira e Esquemas",
        "level": "Intermediário",
        "title": "Alvo válido de uma Foreign Key em SQL",
        "stem": "Ao declarar <code>FOREIGN KEY (col_filha) REFERENCES Pai(col_pai)</code> em um banco relacional (como SQLite ou PostgreSQL), qual requisito <code>Pai(col_pai)</code> deve atender para que a definição seja aceita?",
        "options": [
            "col_pai precisa ter restrição CHECK (col_pai > 0).",
            "col_pai precisa ser uma coluna TEXT.",
            "Pai precisa estar completamente vazia no momento do CREATE TABLE da filha.",
            "col_pai precisa se chamar exatamente col_filha.",
            "col_pai precisa ser a PRIMARY KEY de Pai ou possuir restrição UNIQUE."
        ],
        "correct": 4,
        "gabaritoResumo": "Uma FK deve referenciar um identificador único na tabela pai: a PRIMARY KEY ou uma restrição UNIQUE.",
        "steps": [
            "Para que a referência identifique uma tupla única no pai, col_pai não pode permitir duplicatas.",
            "Logo, col_pai deve ser PK ou UNIQUE (caso contrário ocorre 'foreign key mismatch' no SQLite)."
        ],
        "optionExplanations": [
            "Incorreta: CHECK não garante unicidade.",
            "Incorreta: qualquer tipo compatível serve.",
            "Incorreta: Pai pode já conter dados antes da criação da filha.",
            "Incorreta: nomes podem diferir.",
            "Correta! Somente PK ou UNIQUE garantem unicidade de destino para a FK."
        ]
    },
    {
        "id": "bd-rel-q9",
        "category": "bd-relacional",
        "subtopic": "4.5 Domínio e Chave (UNIQUE/CHECK)",
        "level": "Intermediário",
        "title": "Múltiplos valores NULL em coluna UNIQUE",
        "stem": "Considere a definição SQL abaixo no SQLite/SQL padrão. Quantos registros das 4 inserções seguintes serão aceitos com sucesso?",
        "code": "CREATE TABLE Usuario (\n    id INTEGER PRIMARY KEY,\n    passaporte TEXT UNIQUE,\n    idade INTEGER CHECK (idade >= 18)\n);\n-- 1) INSERT INTO Usuario VALUES (1, 'BR100', 22);\n-- 2) INSERT INTO Usuario VALUES (2, NULL, 25);\n-- 3) INSERT INTO Usuario VALUES (3, NULL, 30);\n-- 4) INSERT INTO Usuario VALUES (4, 'BR100', 19);",
        "options": [
            "1 registro",
            "3 registros",
            "2 registros",
            "4 registros",
            "0 registros"
        ],
        "correct": 1,
        "gabaritoResumo": "As inserções 1, 2 e 3 são aceitas (UNIQUE permite múltiplos NULLs); a 4 falha por duplicar 'BR100'.",
        "steps": [
            "Inserção 1: passaporte 'BR100' e idade 22 >= 18 -> aceita.",
            "Inserções 2 e 3: UNIQUE sem NOT NULL permite vários NULLs -> aceitas.",
            "Inserção 4: 'BR100' duplica passaporte já existente -> rejeitada."
        ],
        "optionExplanations": [
            "Incorreta: as linhas 2 e 3 com NULL também são aceitas.",
            "Correta! As três primeiras inserções passam; apenas a quarta viola UNIQUE.",
            "Incorreta: no SQL padrão/SQLite, dois NULLs não são considerados iguais em UNIQUE.",
            "Incorreta: a quarta linha repete 'BR100'.",
            "Incorreta: a primeira linha é totalmente válida."
        ]
    },
    {
        "id": "bd-rel-q10",
        "category": "bd-relacional",
        "subtopic": "4.5 Domínio e Chave (UNIQUE/CHECK)",
        "level": "Básico",
        "title": "Classificação de restrições CHECK",
        "stem": "Em uma tabela <code>CONTA(num_conta PK, tipo, saldo)</code>, a declaração <code>CHECK (tipo IN ('CORRENTE', 'POUPANCA') AND saldo >= 0)</code> implementa qual categoria de restrição do modelo relacional?",
        "options": [
            "Restrição de integridade referencial.",
            "Restrição de integridade de entidade.",
            "Restrição de chave alternativa.",
            "Restrição de domínio (e de tupla/esquema explícita).",
            "Política de cascata em atualização."
        ],
        "correct": 3,
        "gabaritoResumo": "CHECK restringe os valores admissíveis dos atributos de cada tupla, caracterizando restrição de domínio/baseada no esquema.",
        "steps": [
            "CHECK (tipo IN ...) restringe o domínio permitido do atributo tipo.",
            "Não envolve unicidade (chave), não envolve PK nula (entidade) nem outra tabela (referencial)."
        ],
        "optionExplanations": [
            "Incorreta: integridade referencial refere-se a FKs entre tabelas.",
            "Incorreta: entidade impede NULL na PK.",
            "Incorreta: chave alternativa garante unicidade (UNIQUE).",
            "Correta! Limitar faixas e conjuntos de valores admissíveis em atributos pertence à restrição de domínio/tupla.",
            "Incorreta: políticas de cascata pertencem a FKs."
        ]
    },
    {
        "id": "bd-rel-q11",
        "category": "bd-relacional",
        "subtopic": "4.6 Integridade de Entidade",
        "level": "Básico",
        "title": "Regra de Integridade de Entidade em PK composta",
        "stem": "Considere a relação <code>ITEM_NOTA(num_nota, num_item, id_prod, qtd)</code> com chave primária composta <code>PK = (num_nota, num_item)</code>. Segundo a restrição de integridade de entidade, qual das tuplas abaixo é INVÁLIDA?",
        "options": [
            "(105, 1, 50, 3)",
            "(105, 2, NULL, 1)",
            "(106, 1, 50, NULL)",
            "(107, NULL, 50, 2)",
            "(108, 1, 77, 10)"
        ],
        "correct": 3,
        "gabaritoResumo": "Nenhum atributo componente da PK pode ser NULL; em (107, NULL, 50, 2), num_item é NULL.",
        "steps": [
            "Identifique os atributos da PK: num_nota e num_item.",
            "Verifique as opções: na quarta tupla, num_item = NULL viola a integridade de entidade."
        ],
        "optionExplanations": [
            "Incorreta: todos os atributos são não nulos e válidos.",
            "Incorreta: id_prod não pertence à PK; sem NOT NULL explícito, não viola integridade de entidade.",
            "Incorreta: qtd não pertence à PK.",
            "Correta! num_item faz parte da PK composta e não pode receber NULL.",
            "Incorreta: tupla totalmente válida."
        ]
    },
    {
        "id": "bd-rel-q12",
        "category": "bd-relacional",
        "subtopic": "4.6 Integridade de Entidade",
        "level": "Intermediário",
        "title": "Justificativa conceitual da Integridade de Entidade",
        "stem": "Por que a restrição de integridade de entidade proíbe o valor <code>NULL</code> na chave primária de uma relação?",
        "options": [
            "Porque valores NULL ocupam mais espaço em disco que inteiros de 64 bits.",
            "Porque o SQLite não suporta armazenar NULL em nenhuma coluna de qualquer tabela.",
            "Porque a PK serve para identificar individualmente cada tupla; um valor NULL impediria distinguir e referenciar a tupla de modo inequívoco.",
            "Porque toda coluna de chave primária é automaticamente uma chave estrangeira.",
            "Porque NULL converte a tabela em um arquivo não estruturado."
        ],
        "correct": 2,
        "gabaritoResumo": "Sem valor definido na PK, uma tupla não pode ser identificada nem comparada de forma inequívoca (NULL != NULL).",
        "steps": [
            "A função primordial da PK é identificar unicamente cada instância da entidade.",
            "Se duas tuplas tivessem PK = NULL, não seria possível distingui-las nem apontar FKs para elas."
        ],
        "optionExplanations": [
            "Incorreta: o motivo é semântico/lógico, não tamanho em disco.",
            "Incorreta: colunas comuns aceitam NULL normalmente.",
            "Correta! A identificação inequívoca das entidades exige PK totalmente preenchida (NOT NULL).",
            "Incorreta: PK não precisa ser FK.",
            "Incorreta: a estrutura tabular independe disso."
        ]
    },
    {
        "id": "bd-rel-q13",
        "category": "bd-relacional",
        "subtopic": "4.7 Integridade Referencial",
        "level": "Básico",
        "title": "Definição de Integridade Referencial",
        "stem": "Em uma relação <code>R1</code> com chave estrangeira <code>FK</code> que referencia a chave primária <code>PK</code> de <code>R2</code>, a restrição de integridade referencial determina que, para cada tupla <code>t1</code> em <code>R1</code>:",
        "options": [
            "t1[FK] deve ser sempre diferente de qualquer valor em R2[PK].",
            "R1 e R2 devem possuir exatamente a mesma cardinalidade.",
            "t1[FK] nunca pode assumir valor NULL, em nenhuma hipótese.",
            "Toda tupla t2 em R2 precisa ser referenciada por pelo menos uma tupla t1 em R1.",
            "t1[FK] deve ser igual a t2[PK] de alguma tupla existente em R2, ou ser NULL (se permitido)."
        ],
        "correct": 4,
        "gabaritoResumo": "Integridade referencial exige que t1[FK] coincida com um valor existente em R2[PK] ou seja NULL (quando nulo é permitido).",
        "steps": [
            "Regra formal de Elmasri: t1[FK] = t2[PK] para alguma t2 ∈ r(R2), OU t1[FK] = NULL.",
            "R2 pode ter tuplas que ninguém referencia (ex.: departamento novo sem funcionários)."
        ],
        "optionExplanations": [
            "Incorreta: deve ser igual, não diferente.",
            "Incorreta: cardinalidades de pai e filha são independentes.",
            "Incorreta: FK pode ser NULL se o esquema permitir.",
            "Incorreta: uma tupla pai pode ter 0 filhos.",
            "Correta! Definição exata da integridade referencial segundo Elmasri."
        ]
    },
    {
        "id": "bd-rel-q14",
        "category": "bd-relacional",
        "subtopic": "4.7 Integridade Referencial",
        "level": "Intermediário",
        "title": "Identificando tuplas válidas entre Pai e Filha",
        "stem": "Suponha <code>PROJETO(id_proj PK)</code> com os valores <code>{10, 20}</code> e <code>TAREFA(id_tar PK, id_proj FK)</code> onde <code>id_proj</code> aceita <code>NULL</code>. Qual conjunto de inserções em <code>TAREFA</code> respeita integralmente todas as restrições?",
        "options": [
            "(1, 10), (2, NULL), (3, 20)",
            "(1, 10), (1, 20)",
            "(1, 10), (2, 30)",
            "(NULL, 10), (2, 20)",
            "(1, 20), (2, 0)"
        ],
        "correct": 0,
        "gabaritoResumo": "PKs 1, 2, 3 são distintas e não nulas; FKs 10, NULL e 20 são válidas pois 10 e 20 existem em PROJETO e NULL é permitido.",
        "steps": [
            "Teste PK (id_tar): deve ser única e não nula.",
            "Teste FK (id_proj): só pode ser 10, 20 ou NULL."
        ],
        "optionExplanations": [
            "Correta! PKs únicas/não nulas e FKs apontando para {10, 20} ou NULL.",
            "Incorreta: id_tar=1 repetido viola chave primária.",
            "Incorreta: id_proj=30 não existe em PROJETO.",
            "Incorreta: id_tar=NULL viola integridade de entidade.",
            "Incorreta: id_proj=0 não existe em PROJETO."
        ]
    },
    {
        "id": "bd-rel-q15",
        "category": "bd-relacional",
        "subtopic": "4.8 Operação INSERT",
        "level": "Intermediário",
        "title": "Violações possíveis no comando INSERT",
        "stem": "Considere <code>EMPREGADO(cpf PK, nome NOT NULL, salario CHECK(salario>=1412), depto FK->DEPTO(id))</code>. Já existe o empregado <code>('111', 'Eva', 3000, 1)</code> e <code>DEPTO</code> possui apenas <code>id=1</code>. A instrução <code>INSERT INTO EMPREGADO VALUES ('111', 'Leo', 2500, 1);</code> viola qual restrição?",
        "options": [
            "Restrição de Domínio",
            "Restrição de Chave",
            "Restrição de Integridade de Entidade",
            "Restrição de Integridade Referencial",
            "Nenhuma restrição"
        ],
        "correct": 1,
        "gabaritoResumo": "O CPF '111' já existe na tabela; repetir um valor de chave primária viola a Restrição de Chave.",
        "steps": [
            "Domínio: salario 2500 >= 1412 e nome não nulo -> OK.",
            "Entidade: cpf '111' não é NULL -> OK.",
            "Referencial: depto 1 existe em DEPTO -> OK.",
            "Chave: '111' já existe em EMPREGADO -> VIOLAÇÃO DE CHAVE."
        ],
        "optionExplanations": [
            "Incorreta: os tipos, NOT NULL e CHECK (>= 1412) estão satisfeitos.",
            "Correta! Duplicidade de valor em PK viola a restrição de chave.",
            "Incorreta: integridade de entidade refere-se a PK nula, não duplicada.",
            "Incorreta: depto=1 existe em DEPTO.",
            "Incorreta: viola a restrição de chave."
        ]
    },
    {
        "id": "bd-rel-q16",
        "category": "bd-relacional",
        "subtopic": "4.8 Operação INSERT",
        "level": "Avançado",
        "title": "Múltiplas violações em um único INSERT",
        "stem": "No mesmo esquema <code>EMPREGADO(cpf PK, nome NOT NULL, salario CHECK(salario>=1412), depto FK->DEPTO(id))</code> com <code>DEPTO = {1}</code>, qual dupla de restrições é violada simultaneamente por <code>INSERT INTO EMPREGADO VALUES (NULL, 'Ana', 900, 5);</code>?",
        "options": [
            "Apenas Restrição de Chave e Domínio.",
            "Nenhuma, pois NULL na PK anula as demais verificações.",
            "Apenas Integridade Referencial.",
            "Apenas Integridade de Entidade.",
            "Domínio, Integridade de Entidade e Integridade Referencial (três violações simultâneas)."
        ],
        "correct": 4,
        "gabaritoResumo": "cpf=NULL viola Entidade; salario=900 viola Domínio (CHECK); depto=5 viola Referencial.",
        "steps": [
            "cpf = NULL -> Viola Integridade de Entidade.",
            "salario = 900 (< 1412) -> Viola Restrição de Domínio.",
            "depto = 5 (não existe em DEPTO={1}) -> Viola Integridade Referencial."
        ],
        "optionExplanations": [
            "Incorreta: não há duplicidade de chave, mas há violações de entidade e referencial.",
            "Incorreta: o SGBD valida as restrições sem anular as demais.",
            "Incorreta: há também violações de domínio e entidade.",
            "Incorreta: faltaram domínio e referencial.",
            "Correta! Três violações ocorrem no mesmo INSERT: Entidade (cpf NULL), Domínio (900 < 1412) e Referencial (depto 5)."
        ]
    },
    {
        "id": "bd-rel-q17",
        "category": "bd-relacional",
        "subtopic": "4.9 Operação DELETE",
        "level": "Básico",
        "title": "Escopo de violações da operação DELETE",
        "stem": "De acordo com Elmasri & Navathe (Cap. 3), dentre as quatro restrições clássicas (Domínio, Chave, Entidade e Referencial), quais podem ser violadas por uma operação <code>DELETE</code>?",
        "options": [
            "Todas as quatro.",
            "Chave e Integridade de Entidade.",
            "Domínio e Integridade Referencial.",
            "Apenas Integridade Referencial.",
            "Nenhuma, pois DELETE apenas remove linhas."
        ],
        "correct": 3,
        "gabaritoResumo": "DELETE só pode violar a Integridade Referencial (ao apagar uma tupla pai ainda referenciada por uma tupla filha).",
        "steps": [
            "DELETE não grava valores novos -> não viola Domínio nem Entidade.",
            "DELETE não duplica chaves -> não viola Chave.",
            "DELETE pode deixar FKs órfãs -> viola Integridade Referencial."
        ],
        "optionExplanations": [
            "Incorreta: domínio, chave e entidade não podem ser violados por remoção.",
            "Incorreta: remover tuplas não cria duplicatas nem PK nula.",
            "Incorreta: não viola domínio.",
            "Correta! Somente a Integridade Referencial pode ser violada por DELETE.",
            "Incorreta: apagar um registro pai com dependentes viola FK."
        ]
    },
    {
        "id": "bd-rel-q18",
        "category": "bd-relacional",
        "subtopic": "4.9 Operação DELETE",
        "level": "Intermediário",
        "title": "DELETE na tabela filha vs. tabela pai",
        "stem": "Considere <code>MEDICO(crm PK)</code> e <code>CONSULTA(id PK, crm_med FK -> MEDICO(crm) ON DELETE RESTRICT)</code>. O médico <code>'CRM-10'</code> possui 3 consultas agendadas e o médico <code>'CRM-20'</code> não possui nenhuma. Assinale o único comando que será BLOQUEADO pelo SGBD:",
        "options": [
            "DELETE FROM CONSULTA WHERE crm_med = 'CRM-10';",
            "DELETE FROM MEDICO WHERE crm = 'CRM-10';",
            "DELETE FROM MEDICO WHERE crm = 'CRM-20';",
            "DELETE FROM CONSULTA WHERE id = 999;",
            "DELETE FROM MEDICO WHERE crm = 'CRM-99';"
        ],
        "correct": 1,
        "gabaritoResumo": "CRM-10 possui 3 consultas vinculadas em CONSULTA e a política é RESTRICT, bloqueando sua exclusão em MEDICO.",
        "steps": [
            "Excluir consultas em CONSULTA (tabela filha) nunca viola FK.",
            "Excluir CRM-20 ou CRM-99 em MEDICO não encontra filhos apontando -> permitido (0 ou 1 linha removida).",
            "Excluir CRM-10 em MEDICO viola FK pois há 3 filhos em CONSULTA."
        ],
        "optionExplanations": [
            "Incorreta: excluir registros na tabela filha não viola FK.",
            "Correta! CRM-10 é referenciado em CONSULTA e RESTRICT impede a exclusão.",
            "Incorreta: CRM-20 não tem consultas vinculadas.",
            "Incorreta: id=999 nem afeta a tabela pai.",
            "Incorreta: nenhuma linha com CRM-99 existe para gerar violação."
        ]
    },
    {
        "id": "bd-rel-q19",
        "category": "bd-relacional",
        "subtopic": "4.10 Operação UPDATE",
        "level": "Intermediário",
        "title": "Impacto de UPDATE na FK da tabela filha",
        "stem": "Temos <code>DEPTO(id PK) = {1, 2}</code> e <code>EMP(id PK, depto_id FK -> DEPTO(id) ON UPDATE CASCADE)</code> com a tupla <code>EMP(10, 1)</code>. Ao executar <code>UPDATE EMP SET depto_id = 2 WHERE id = 10;</code>, o que acontece?",
        "options": [
            "O SGBD altera DEPTO.id de 1 para 2 em cascata.",
            "O SGBD rejeita o comando porque EMP é tabela filha.",
            "Apenas a tupla EMP(10) muda de depto_id=1 para depto_id=2; DEPTO permanece inalterada.",
            "Todos os empregados do depto 1 viram depto 2.",
            "A tupla DEPTO(1) é excluída automaticamente."
        ],
        "correct": 2,
        "gabaritoResumo": "Atualizar a FK na filha apenas valida que 2 existe em DEPTO e muda o ponteiro da linha alvo; nunca altera o pai.",
        "steps": [
            "UPDATE ocorre na tabela filha (EMP), não na pai (DEPTO).",
            "O novo valor (2) existe em DEPTO(id), logo é válido e atualiza só a linha id=10."
        ],
        "optionExplanations": [
            "Incorreta: CASCADE só flui do pai para a filha, nunca da filha para o pai.",
            "Incorreta: atualizar FK para valor válido no pai é permitido.",
            "Correta! Muda apenas EMP(10).depto_id para 2, mantendo DEPTO intacta.",
            "Incorreta: WHERE id = 10 filtra somente o empregado 10.",
            "Incorreta: UPDATE na filha nunca apaga linhas do pai."
        ]
    },
    {
        "id": "bd-rel-q20",
        "category": "bd-relacional",
        "subtopic": "4.10 Operação UPDATE",
        "level": "Avançado",
        "title": "Análise completa de UPDATE na Chave Primária",
        "stem": "Por que Elmasri afirma que atualizar o valor da chave primária (PK) de uma tupla equivale conceitualmente a excluir a tupla antiga e inserir uma nova?",
        "options": [
            "Porque pode gerar simultaneamente violação referencial (pela saída do valor antigo) e violações de domínio/chave/entidade (pela entrada do valor novo).",
            "Porque o UPDATE sempre apaga toda a tabela antes de reinserir.",
            "Porque não é permitido usar WHERE em comandos UPDATE sobre PK.",
            "Porque chaves primárias são sempre imutáveis em qualquer SGBD.",
            "Porque UPDATE na PK só funciona se houver ON DELETE CASCADE."
        ],
        "correct": 0,
        "gabaritoResumo": "Trocar a PK de k1 para k2 remove k1 (podendo deixar FKs órfãs como DELETE) e introduz k2 (podendo colidir, ser NULL ou violar domínio como INSERT).",
        "steps": [
            "Saída do valor antigo k1: verifica se há FKs apontando para k1 (aciona ON UPDATE).",
            "Entrada do valor novo k2: verifica domínio, não-nulidade (entidade) e unicidade (chave)."
        ],
        "optionExplanations": [
            "Correta! Combina os riscos do DELETE sobre o valor antigo e do INSERT sobre o valor novo.",
            "Incorreta: é uma equivalência conceitual de verificação de restrições, não recriação da tabela.",
            "Incorreta: WHERE é normalmente usado em UPDATE sobre PK.",
            "Incorreta: SGBDs permitem atualizar PK respeitando as restrições e ON UPDATE.",
            "Incorreta: depende de ON UPDATE, não de ON DELETE."
        ]
    },
    {
        "id": "bd-rel-q21",
        "category": "bd-relacional",
        "subtopic": "4.11 RESTRICT / NO ACTION",
        "level": "Intermediário",
        "title": "Diferença entre RESTRICT e NO ACTION no padrão SQL",
        "stem": "Sobre as políticas referenciais <code>RESTRICT</code> e <code>NO ACTION</code> definidas no padrão SQL (e suportadas em SGBDs como PostgreSQL), assinale a alternativa CORRETA:",
        "options": [
            "NO ACTION ignora a chave estrangeira e permite registros órfãos sem erro.",
            "Ambas rejeitam a violação, mas NO ACTION pode ter sua verificação adiada (DEFERRABLE) até o final da transação, enquanto RESTRICT bloqueia imediatamente.",
            "RESTRICT exclui os filhos em cascata e NO ACTION coloca NULL nos filhos.",
            "RESTRICT é a opção padrão implícita quando nada é escrito após REFERENCES, e nunca gera erro.",
            "NO ACTION só existe para ON UPDATE e não existe para ON DELETE."
        ],
        "correct": 1,
        "gabaritoResumo": "Ambas impedem a violação, mas RESTRICT é sempre imediato e NO ACTION permite verificação adiada (DEFERRABLE) no padrão SQL.",
        "steps": [
            "Sem cláusula explícita, o padrão é NO ACTION (rejeita violação, nunca permite órfãos).",
            "A diferença técnica no padrão SQL é que NO ACTION suporta DEFERRABLE (checado no COMMIT), ao passo que RESTRICT falha de imediato."
        ],
        "optionExplanations": [
            "Incorreta: NO ACTION rejeita a violação; não permite órfãos.",
            "Correta! Essa é a distinção clássica entre RESTRICT (imediato) e NO ACTION (adiável se DEFERRABLE).",
            "Incorreta: nenhuma das duas faz CASCADE ou SET NULL.",
            "Incorreta: o padrão implícito é NO ACTION e ambos geram erro na violação.",
            "Incorreta: existem tanto ON DELETE NO ACTION quanto ON UPDATE NO ACTION."
        ]
    },
    {
        "id": "bd-rel-q22",
        "category": "bd-relacional",
        "subtopic": "4.11 RESTRICT / NO ACTION",
        "level": "Básico",
        "title": "Comportamento padrão sem cláusula ON DELETE",
        "stem": "Ao declarar <code>FOREIGN KEY (id_curso) REFERENCES Curso(id)</code> sem especificar <code>ON DELETE</code> nem <code>ON UPDATE</code>, qual comportamento o SGBD adota quando há alunos matriculados no curso e alguém tenta executar <code>DELETE FROM Curso WHERE id = 1;</code>?",
        "options": [
            "Apaga o curso e todos os alunos matriculados nele.",
            "Apaga o curso e altera id_curso dos alunos para NULL.",
            "Transfere os alunos para o próximo curso cadastrado.",
            "Apaga o curso e deixa id_curso = 1 como órfão nos alunos.",
            "Rejeita o DELETE com erro de restrição de chave estrangeira (política padrão NO ACTION)."
        ],
        "correct": 4,
        "gabaritoResumo": "A política padrão implícita no SQL é NO ACTION, que rejeita o DELETE enquanto houver filhos referenciando o registro.",
        "steps": [
            "Na ausência de ON DELETE explícito, assume-se ON DELETE NO ACTION.",
            "Como existem alunos apontando para id=1, o DELETE é rejeitado."
        ],
        "optionExplanations": [
            "Incorreta: isso só ocorreria com ON DELETE CASCADE.",
            "Incorreta: isso só ocorreria com ON DELETE SET NULL.",
            "Incorreta: o SGBD nunca inventa transferências.",
            "Incorreta: integridade referencial impede deixar órfãos (com FK ativa).",
            "Correta! O padrão implícito é NO ACTION (rejeição da operação)."
        ]
    },
    {
        "id": "bd-rel-q23",
        "category": "bd-relacional",
        "subtopic": "4.12 Políticas CASCADE",
        "level": "Intermediário",
        "title": "Propagação em cadeia multinível (Avô -> Pai -> Neto)",
        "stem": "Considere três tabelas: <code>EMPRESA(id PK)</code>, <code>FILIAL(id PK, emp_id FK -> EMPRESA ON DELETE CASCADE)</code> e <code>VENDA(id PK, fil_id FK -> FILIAL ON DELETE RESTRICT)</code>. A Empresa 1 possui a Filial 10, que possui a Venda 500. Ao executar <code>DELETE FROM EMPRESA WHERE id = 1;</code>, o que ocorre?",
        "options": [
            "A operação inteira falha e sofre rollback: nenhuma das três tuplas é apagada, pois VENDA impõe ON DELETE RESTRICT sobre FILIAL.",
            "Todas as três (Empresa 1, Filial 10 e Venda 500) são apagadas.",
            "Empresa 1 e Filial 10 são apagadas, mas Venda 500 fica órfã.",
            "Empresa 1 é apagada e fil_id em VENDA vira NULL.",
            "Apenas Filial 10 é apagada."
        ],
        "correct": 0,
        "gabaritoResumo": "A cascata de EMPRESA -> FILIAL tenta apagar Filial 10, mas esbarra no RESTRICT de VENDA; pela atomicidade, toda a operação falha.",
        "steps": [
            "DELETE em EMPRESA(1) propaga ON DELETE CASCADE para FILIAL(10).",
            "Ao tentar excluir FILIAL(10), o SGBD verifica VENDA(500) com ON DELETE RESTRICT -> erro de FK!",
            "O comando SQL é atômico: nada é removido."
        ],
        "optionExplanations": [
            "Correta! O RESTRICT entre FILIAL e VENDA aborta toda a cascata iniciada em EMPRESA.",
            "Incorreta: VENDA não tem ON DELETE CASCADE, tem RESTRICT.",
            "Incorreta: FKs ativas nunca permitem órfãos.",
            "Incorreta: não há SET NULL em nenhuma tabela.",
            "Incorreta: falha tudo atomicamente."
        ]
    },
    {
        "id": "bd-rel-q24",
        "category": "bd-relacional",
        "subtopic": "4.12 Políticas CASCADE",
        "level": "Básico",
        "title": "Caso de uso ideal para ON DELETE CASCADE",
        "stem": "Em qual dos cenários abaixo o uso de <code>ON DELETE CASCADE</code> na chave estrangeira é mais adequado conceitualmente?",
        "options": [
            "Entre NotaFiscal e Cliente (apagar um cliente deveria destruir seu histórico fiscal legal).",
            "Entre Emprestimo e Livro (ao excluir um livro do catálogo, apagar o histórico de empréstimos passados).",
            "Entre Funcionario e Cargo (ao excluir o cargo 'Analista', todos os funcionários desse cargo devem ser demitidos do banco).",
            "Entre ItemCarrinho e Carrinho (ao excluir um carrinho temporário, seus itens dependentes devem ser excluídos juntos).",
            "Entre Pedido e Vendedor (ao desligar um vendedor, apagar todas as vendas da empresa)."
        ],
        "correct": 3,
        "gabaritoResumo": "ON DELETE CASCADE ajusta-se a entidades fracas/composições onde o filho não tem existência própria sem o pai (ex.: ItemCarrinho).",
        "steps": [
            "Avalie se o registro filho tem valor histórico ou independente.",
            "Itens de um carrinho pertencem exclusivamente àquele carrinho (relação todo-parte forte)."
        ],
        "optionExplanations": [
            "Incorreta: histórico fiscal exige RESTRICT (não se apaga nota fiscal).",
            "Incorreta: histórico de empréstimos não deve sumir silenciosamente.",
            "Incorreta: melhor usar RESTRICT ou SET NULL / reatribuição de cargo.",
            "Correta! ItemCarrinho é dependente existencial do Carrinho.",
            "Incorreta: apagar vendas destruiria faturamento da empresa."
        ]
    },
    {
        "id": "bd-rel-q25",
        "category": "bd-relacional",
        "subtopic": "4.13 Políticas SET NULL / SET DEFAULT",
        "level": "Intermediário",
        "title": "Incompatibilidade entre NOT NULL e ON DELETE SET NULL",
        "stem": "Analise a declaração DDL abaixo. O que acontecerá ao tentar excluir um departamento referenciado por um funcionário?",
        "code": "CREATE TABLE Func (\n    id INTEGER PRIMARY KEY,\n    id_dept INTEGER NOT NULL,\n    FOREIGN KEY (id_dept) REFERENCES Dept(id) ON DELETE SET NULL\n);",
        "options": [
            "O SGBD ignora o NOT NULL e grava NULL em id_dept normalmente.",
            "O SGBD apaga o funcionário em cascata automaticamente.",
            "Ocorrerá erro de restrição (NOT NULL constraint failed / erro DDL), pois ON DELETE SET NULL exige que a coluna aceite NULL.",
            "O SGBD grava 0 em id_dept.",
            "A tabela Dept não pode ser criada."
        ],
        "correct": 2,
        "gabaritoResumo": "SET NULL precisa gravar NULL na FK filha; como id_dept é NOT NULL, há conflito de restrições e o DELETE falha (ou o DDL é rejeitado).",
        "steps": [
            "ON DELETE SET NULL tenta atribuir NULL a Func.id_dept quando o Dept pai é removido.",
            "A restrição NOT NULL em id_dept proíbe NULL -> erro de integridade."
        ],
        "optionExplanations": [
            "Incorreta: NOT NULL nunca é ignorado.",
            "Incorreta: SET NULL não executa CASCADE.",
            "Correta! Há contradição direta entre NOT NULL e ON DELETE SET NULL.",
            "Incorreta: gravar 0 exigiria SET DEFAULT com DEFAULT 0.",
            "Incorreta: Dept é independente."
        ]
    },
    {
        "id": "bd-rel-q26",
        "category": "bd-relacional",
        "subtopic": "4.13 Políticas SET NULL / SET DEFAULT",
        "level": "Avançado",
        "title": "Requisito crítico do ON DELETE SET DEFAULT",
        "stem": "Na tabela <code>Chamado(id PK, id_fila INTEGER NOT NULL DEFAULT 1, FOREIGN KEY (id_fila) REFERENCES Fila(id) ON DELETE SET DEFAULT)</code>, a tabela <code>Fila</code> contém atualmente apenas <code>(2, 'Urgente')</code> e <code>Chamado</code> possui <code>(100, 2)</code>. Se executarmos <code>DELETE FROM Fila WHERE id = 2;</code> com FKs ativas, qual será o resultado?",
        "options": [
            "O comando falhará com erro de FK, pois o valor padrão id=1 não existe na tabela Fila.",
            "Chamado 100 terá id_fila alterado para NULL.",
            "Chamado 100 terá id_fila alterado para 1 com sucesso.",
            "O SGBD inserirá automaticamente Fila(1) antes de atualizar Chamado.",
            "Chamado 100 será apagado."
        ],
        "correct": 0,
        "gabaritoResumo": "ON DELETE SET DEFAULT tenta gravar id_fila = 1, mas como 1 não existe em Fila(id), viola a FK e aborta o DELETE.",
        "steps": [
            "Ao remover Fila 2, SET DEFAULT tenta atualizar Chamado(100).id_fila = 1.",
            "O SGBD valida se 1 existe em Fila(id): como Fila só tinha (2), 1 não existe -> erro de FK!"
        ],
        "optionExplanations": [
            "Correta! Todo valor DEFAULT usado em SET DEFAULT precisa existir previamente na tabela pai.",
            "Incorreta: a política é SET DEFAULT (e a coluna é NOT NULL).",
            "Incorreta: 1 não existe na tabela referenciada Fila.",
            "Incorreta: o SGBD nunca cria registros pais automaticamente.",
            "Incorreta: não há CASCADE."
        ]
    },
    {
        "id": "bd-rel-q27",
        "category": "bd-relacional",
        "subtopic": "4.14 Autorreferenciamento e Semântica",
        "level": "Intermediário",
        "title": "Inserção e política em tabela autorreferenciada",
        "stem": "Em uma tabela autorreferenciada <code>FUNC(id_func PK, nome, id_gerente FK -> FUNC(id_func))</code> que representa a hierarquia de uma empresa (diretor -> gerentes -> analistas), qual combinação de DDL é a mais recomendada?",
        "options": [
            "id_gerente NOT NULL e ON DELETE CASCADE.",
            "Proibir NULL em id_gerente e exigir que todos apontem para id_func = 0 inexistente.",
            "id_gerente UNIQUE NOT NULL.",
            "CHECK (id_gerente > id_func) obrigatório para todos.",
            "id_gerente permitindo NULL e ON DELETE SET NULL (ou RESTRICT)."
        ],
        "correct": 4,
        "gabaritoResumo": "O topo da hierarquia não tem gerente (exige NULL em id_gerente) e ON DELETE SET NULL evita apagar subordinados em cascata se o chefe sair.",
        "steps": [
            "Sem permitir NULL, você não consegue inserir o primeiro funcionário (topo) sem criar um ciclo artificial.",
            "ON DELETE CASCADE apagaria todos os subordinados ao remover o diretor; SET NULL ou RESTRICT protegem a equipe."
        ],
        "optionExplanations": [
            "Incorreta: NOT NULL impede inserir o topo facilmente e CASCADE apagaria toda a árvore abaixo do gerente.",
            "Incorreta: apontar para id=0 inexistente violaria FK.",
            "Incorreta: UNIQUE impediria um gerente de ter mais de um subordinado!",
            "Incorreta: ordem numérica de IDs não define hierarquia.",
            "Correta! Permite inserir a raiz (NULL) e evita destruição em cascata da hierarquia."
        ]
    },
    {
        "id": "bd-rel-q28",
        "category": "bd-relacional",
        "subtopic": "4.14 Autorreferenciamento e Semântica",
        "level": "Avançado",
        "title": "Restrições semânticas gerais: CHECK vs. ASSERTION/TRIGGER",
        "stem": "Qual das regras de negócio abaixo NÃO pode ser expressa apenas por uma restrição de linha <code>CHECK</code> em SQL padrão, exigindo uma restrição semântica geral (<code>ASSERTION</code> na teoria ou <code>TRIGGER</code> na prática)?",
        "options": [
            "O salário de cada funcionário deve ser maior ou igual a R$ 1.500,00.",
            "O status do pedido deve pertencer ao conjunto {'ABERTO', 'PAGO', 'CANCELADO'}.",
            "A data de entrega deve ser maior ou igual à data de emissão na mesma linha de Pedido.",
            "A soma das horas alocadas de um funcionário em todos os seus projetos não pode ultrapassar 40 horas semanais.",
            "O desconto de um item deve estar entre 0% e 30%."
        ],
        "correct": 3,
        "gabaritoResumo": "CHECK enxerga apenas a tupla atual; regras agregadas sobre múltiplas tuplas (SUM <= 40h) exigem ASSERTION ou TRIGGER.",
        "steps": [
            "Verifique o escopo de cada regra: salário, status, datas da mesma linha e desconto são verificáveis linha a linha (CHECK).",
            "Somar horas de várias tuplas de alocação do mesmo funcionário exige consultar múltiplas linhas -> Trigger/Assertion."
        ],
        "optionExplanations": [
            "Incorreta: CHECK (salario >= 1500) resolve na mesma linha.",
            "Incorreta: CHECK (status IN (...)) resolve na mesma linha.",
            "Incorreta: CHECK (dt_entrega >= dt_emissao) compara duas colunas da mesma linha.",
            "Correta! Exige agregação entre múltiplas tuplas, além do alcance do CHECK de linha.",
            "Incorreta: CHECK (desconto BETWEEN 0 AND 30) resolve na mesma linha."
        ]
    },
    {
        "id": "bd-rel-q29",
        "category": "bd-relacional",
        "subtopic": "4.15 Implementação em SQLite/SQL",
        "level": "Básico",
        "title": "Comportamento padrão de FKs no SQLite",
        "stem": "Um estudante criou corretamente duas tabelas com <code>FOREIGN KEY ... REFERENCES ...</code> no SQLite, mas ao testar <code>INSERT</code> com um ID de pai inexistente, o SQLite aceitou o registro órfão sem erro. Qual é a causa mais provável?",
        "options": [
            "O SQLite não implementa chaves estrangeiras em nenhuma versão.",
            "Faltou executar PRAGMA foreign_keys = ON; na conexão antes dos comandos DML.",
            "Faltou declarar ON DELETE CASCADE na chave estrangeira.",
            "O comando INSERT só ativa chaves estrangeiras dentro de BEGIN TRANSACTION.",
            "Chaves estrangeiras no SQLite só funcionam em colunas TEXT."
        ],
        "correct": 1,
        "gabaritoResumo": "No SQLite, a verificação de FKs vem desativada por padrão em cada nova conexão até executar PRAGMA foreign_keys = ON;.",
        "steps": [
            "Por retrocompatibilidade histórica, o SQLite inicia sessões com foreign_keys = 0 (OFF).",
            "Executar PRAGMA foreign_keys = ON; ativa imediatamente a validação das FKs."
        ],
        "optionExplanations": [
            "Incorreta: o SQLite suporta FKs desde a versão 3.6.19 (2009).",
            "Correta! Sem PRAGMA foreign_keys = ON;, o SQLite apenas registra a DDL mas não fiscaliza o DML.",
            "Incorreta: ON DELETE CASCADE não habilita FKs.",
            "Incorreta: FKs funcionam fora e dentro de transações quando habilitadas.",
            "Incorreta: funcionam com qualquer tipo compatível."
        ]
    },
    {
        "id": "bd-rel-q30",
        "category": "bd-relacional",
        "subtopic": "4.15 Implementação em SQLite/SQL",
        "level": "Intermediário",
        "title": "Ordem de criação e exclusão de tabelas com FK",
        "stem": "Considere três tabelas com FKs ativas: <code>Curso</code> (independente), <code>Disciplina</code> (FK para <code>Curso</code>) e <code>Turma</code> (FK para <code>Disciplina</code>). Qual é a ordem válida para <strong>remover</strong> (<code>DROP TABLE</code>) todas elas sem erro de integridade referencial?",
        "options": [
            "Curso -> Disciplina -> Turma",
            "Disciplina -> Curso -> Turma",
            "Turma -> Disciplina -> Curso",
            "Curso -> Turma -> Disciplina",
            "Qualquer ordem funciona igual com PRAGMA foreign_keys = ON."
        ],
        "correct": 2,
        "gabaritoResumo": "Cria-se do pai para o neto (Curso -> Disciplina -> Turma) e remove-se na ordem inversa: do neto para o pai (Turma -> Disciplina -> Curso).",
        "steps": [
            "Para DROP TABLE sem erro com FKs ativas, nenhuma tabela restante pode depender da tabela excluída.",
            "Logo, remova primeiro a folha (Turma), depois o intermediário (Disciplina) e por fim a raiz (Curso)."
        ],
        "optionExplanations": [
            "Incorreta: essa é a ordem de CREATE TABLE, não de DROP TABLE.",
            "Incorreta: Turma ainda referencia Disciplina.",
            "Correta! Ordem inversa da criação: Turma (filha/neta) -> Disciplina -> Curso (pai/raiz).",
            "Incorreta: Disciplina e Turma dependem de Curso.",
            "Incorreta: com FKs ligadas, apagar tabela referenciada com dados falha."
        ]
    }
]


CERTO_ERRADO_BD4 = [
    {
        "id": "bd-rel-ce1",
        "category": "bd-relacional",
        "subtopic": "4.1 / 4.2 Características das Relações",
        "statement": "No modelo relacional formal, trocar a ordem de duas linhas em uma relação produz uma nova relação logicamente distinta.",
        "answer": False,
        "steps": [
            "Uma relação matemática é um conjunto de tuplas, não uma lista ordenada.",
            "Portanto, a ordenação física das tuplas é irrelevante e permutar linhas mantém exatamente a mesma relação."
        ],
        "keyPoint": "Conjuntos de tuplas não possuem ordem inerente (apenas ORDER BY na consulta ordena a saída)."
    },
    {
        "id": "bd-rel-ce2",
        "category": "bd-relacional",
        "subtopic": "4.2 Significado de NULL",
        "statement": "Em SQL, o valor NULL indica ausência de informação (desconhecido, indisponível ou não aplicável), de modo que a expressão `NULL = NULL` avalia para UNKNOWN e não para TRUE.",
        "answer": True,
        "steps": [
            "Dois valores desconhecidos não podem ser afirmados iguais.",
            "Por isso o SQL adota lógica de 3 valores (TRUE, FALSE, UNKNOWN) e exige `IS NULL` para testar nulidade."
        ],
        "keyPoint": "Nunca use `col = NULL` ou `col <> NULL` em WHERE; use sempre `IS NULL` / `IS NOT NULL`."
    },
    {
        "id": "bd-rel-ce3",
        "category": "bd-relacional",
        "subtopic": "4.3 Chaves",
        "statement": "Toda chave candidata é uma superchave, mas nem toda superchave é uma chave candidata.",
        "answer": True,
        "steps": [
            "Uma superchave apenas garante unicidade das tuplas.",
            "Uma chave candidata é uma superchave minimal (sem atributos supérfluos): logo toda CK é SK, mas uma SK com atributos extras não é CK."
        ],
        "keyPoint": "Chaves Candidatas ⊂ Superchaves (o critério diferenciador é a minimalidade)."
    },
    {
        "id": "bd-rel-ce4",
        "category": "bd-relacional",
        "subtopic": "4.6 Integridade de Entidade",
        "statement": "Em uma tabela cuja chave primária é composta por `(id_aluno, id_disciplina)`, é permitido inserir a tupla `(10, NULL)` desde que o primeiro atributo da chave esteja preenchido.",
        "answer": False,
        "steps": [
            "A restrição de integridade de entidade proíbe que QUALQUER componente da chave primária seja NULL.",
            "Em PK composta, todos os atributos da PK devem ser não nulos."
        ],
        "keyPoint": "Integridade de entidade vale para todos os atributos componentes da PK, sem exceção."
    },
    {
        "id": "bd-rel-ce5",
        "category": "bd-relacional",
        "subtopic": "4.4 / 4.7 Chave Estrangeira",
        "statement": "Se uma chave estrangeira `FK` não fizer parte da chave primária da tabela filha e não possuir restrição `NOT NULL`, ela pode legitimamente armazenar `NULL` sem violar a integridade referencial.",
        "answer": True,
        "steps": [
            "Pela definição formal de integridade referencial, t1[FK] deve corresponder a t2[PK] em R2 OU ser NULL.",
            "NULL em FK opcional indica que aquela tupla filha não está associada a nenhuma tupla pai no momento."
        ],
        "keyPoint": "FK pode ser NULL quando a participação na associação é opcional (0..1)."
    },
    {
        "id": "bd-rel-ce6",
        "category": "bd-relacional",
        "subtopic": "4.8 Operação INSERT",
        "statement": "A operação `INSERT` pode violar todas as quatro restrições de integridade do modelo relacional: domínio, chave, integridade de entidade e integridade referencial.",
        "answer": True,
        "steps": [
            "Elmasri (3.3) demonstra que cada nova tupla inserida é validada contra tipo/CHECK (domínio), unicidade (chave), PK não nula (entidade) e existência do pai (referencial).",
            "Já DELETE só pode violar integridade referencial."
        ],
        "keyPoint": "INSERT é a operação DML mais abrangente em potenciais violações (4 tipos)."
    },
    {
        "id": "bd-rel-ce7",
        "category": "bd-relacional",
        "subtopic": "4.9 Operação DELETE",
        "statement": "Excluir uma tupla da tabela referenciadora (tabela filha que apenas contém a chave estrangeira) pode violar a restrição de integridade referencial caso a tupla pai correspondente ainda exista.",
        "answer": False,
        "steps": [
            "A remoção de uma tupla filha apenas elimina uma referência; a tupla pai continua existindo intacta.",
            "A violação referencial no DELETE só acontece quando removemos uma tupla PAI que ainda é referenciada por tuplas filhas."
        ],
        "keyPoint": "DELETE na filha nunca viola FK; o risco está apenas no DELETE do pai referenciado."
    },
    {
        "id": "bd-rel-ce8",
        "category": "bd-relacional",
        "subtopic": "4.11 RESTRICT / NO ACTION",
        "statement": "Na declaração de uma chave estrangeira, a cláusula `ON DELETE NO ACTION` permite que o SGBD exclua o registro pai e mantenha os registros filhos órfãos sem disparar erro.",
        "answer": False,
        "steps": [
            "NO ACTION significa que nenhuma ação automática (como cascata ou SET NULL) será feita nos filhos, levando à rejeição da operação caso haja violação.",
            "É o comportamento conservador padrão do SQL para impedir órfãos."
        ],
        "keyPoint": "NO ACTION NÃO ignora a FK — ele bloqueia a operação violadora (assim como RESTRICT)."
    },
    {
        "id": "bd-rel-ce9",
        "category": "bd-relacional",
        "subtopic": "4.12 / 4.13 Políticas de Violação",
        "statement": "A política `ON DELETE SET DEFAULT` exige que o valor padrão configurado na coluna `FK` exista como chave válida na tabela referenciada no momento da exclusão do pai.",
        "answer": True,
        "steps": [
            "Ao apagar o pai, o SGBD tenta alterar a FK da filha para o valor DEFAULT.",
            "Esse valor DEFAULT continua sujeito à integridade referencial; se não existir no pai, ocorre erro de FK."
        ],
        "keyPoint": "Sempre insira o registro correspondente ao DEFAULT na tabela pai antes de depender de SET DEFAULT."
    },
    {
        "id": "bd-rel-ce10",
        "category": "bd-relacional",
        "subtopic": "4.14 / 4.15 Autorreferenciamento e SQLite",
        "statement": "Em SQLite, mesmo após declarar corretamente `FOREIGN KEY (...) REFERENCES ...`, a integridade referencial permanece inativa por padrão em novas conexões até que se execute `PRAGMA foreign_keys = ON;`.",
        "answer": True,
        "steps": [
            "Por compatibilidade legada, `PRAGMA foreign_keys` começa em 0 (OFF) a cada conexão SQLite.",
            "Sem ativá-lo, o SGBD aceita órfãos e ignora políticas como CASCADE, RESTRICT e SET NULL."
        ],
        "keyPoint": "Sempre comece scripts SQLite com `PRAGMA foreign_keys = ON;`."
    }
]


CLASSICAL_BD4 = [
    {
        "id": "bd-rel-cl1",
        "module": "bd-relacional",
        "source": "Elmasri & Navathe Cap. 3 (Fig. 3.5 / 3.7) & Cap. 4 (4.2) — Esquema Empresa com Autorreferenciamento e Políticas Mistas",
        "title": "Esquema Empresa com Hierarquia Recursiva e Políticas RESTRICT, CASCADE e SET NULL",
        "problem": (
            "Implemente em SQLite (com `PRAGMA foreign_keys = ON;`) o núcleo clássico do esquema Empresa de Elmasri contendo `Departamento`, "
            "`Empregado` (com FK para departamento e FK autorreferenciada `id_supervisor`), e `Dependente` (entidade fraca de `Empregado`). "
            "Configure políticas distintas adequadas ao negócio: impedir apagar um departamento com empregados (`RESTRICT`), propagar mudança de código de departamento (`ON UPDATE CASCADE`), "
            "desvincular subordinados caso um supervisor seja desligado (`ON DELETE SET NULL`) e remover dependentes se o empregado for excluído (`ON DELETE CASCADE`)."
        ),
        "idea": (
            "Crie `Departamento` antes de `Empregado` e `Empregado` antes de `Dependente`. Em `Empregado.id_supervisor`, permita `NULL` para o diretor-geral (raiz) e use `ON DELETE SET NULL` "
            "para não apagar a equipe em cascata. Em `Dependente`, a PK composta `(id_emp, nome_dep)` recebe `ON DELETE CASCADE` porque dependentes não existem sem o empregado titular."
        ),
        "code": """PRAGMA foreign_keys = ON;

CREATE TABLE Departamento (
    num_dept INTEGER PRIMARY KEY,
    nome     TEXT NOT NULL UNIQUE
);

CREATE TABLE Empregado (
    id_emp        INTEGER PRIMARY KEY,
    nome          TEXT NOT NULL,
    num_dept      INTEGER NOT NULL,
    id_supervisor INTEGER, -- NULL permitido para o topo da hierarquia
    CONSTRAINT fk_emp_dept
        FOREIGN KEY (num_dept) REFERENCES Departamento(num_dept)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    CONSTRAINT fk_emp_sup
        FOREIGN KEY (id_supervisor) REFERENCES Empregado(id_emp)
        ON DELETE SET NULL
        ON UPDATE CASCADE
);

CREATE TABLE Dependente (
    id_emp     INTEGER NOT NULL,
    nome_dep   TEXT NOT NULL,
    parentesco TEXT NOT NULL,
    PRIMARY KEY (id_emp, nome_dep),
    CONSTRAINT fk_dep_emp
        FOREIGN KEY (id_emp) REFERENCES Empregado(id_emp)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

INSERT INTO Departamento VALUES (1, 'Engenharia'), (2, 'Dados');
INSERT INTO Empregado VALUES
    (100, 'Alice', 1, NULL),
    (101, 'Bruno', 1, 100),
    (102, 'Carla', 2, 101);
INSERT INTO Dependente VALUES (101, 'Lucas', 'Filho'), (101, 'Sofia', 'Filha');

-- 1) Atualiza PK do Departamento 1 para 10 -> propaga para Alice e Bruno
UPDATE Departamento SET num_dept = 10 WHERE num_dept = 1;

-- 2) Remove Bruno (101): seus 2 dependentes somem (CASCADE) e Carla fica com id_supervisor = NULL (SET NULL)
DELETE FROM Empregado WHERE id_emp = 101;

SELECT e.id_emp, e.nome, e.num_dept, e.id_supervisor
FROM Empregado e
ORDER BY e.id_emp;""",
        "trace": (
            "1. Estado inicial: Dept={1, 2}, Emp={(100,Alice,1,NULL), (101,Bruno,1,100), (102,Carla,2,101)}, Dep={(101,'Lucas'), (101,'Sofia')}.\n"
            "2. UPDATE Dept 1 -> 10: ON UPDATE CASCADE atualiza Alice e Bruno para num_dept=10.\n"
            "3. DELETE Emp 101 (Bruno): Dependente(101,'Lucas') e (101,'Sofia') são apagados via ON DELETE CASCADE; Carla(102) passa a ter id_supervisor=NULL via ON DELETE SET NULL.\n"
            "4. Estado final de Empregado: (100,'Alice',10,NULL) e (102,'Carla',2,NULL); Dependente fica com 0 linhas."
        )
    },
    {
        "id": "bd-rel-cl2",
        "module": "bd-relacional",
        "source": "Elmasri Cap. 3 (3.3) & Machado Cap. 14 — Auditoria de Órfãos Referenciais e Migração Segura",
        "title": "Diagnóstico de Registros Órfãos após Importação e Limpeza Transacional",
        "problem": (
            "Durante uma carga legada executada com `PRAGMA foreign_keys = OFF;`, registros inválidos foram inseridos na tabela `Matricula` apontando para alunos inexistentes. "
            "Escreva uma rotina SQL em SQLite que: (1) identifique exatamente quais matrículas estão órfãs usando `LEFT JOIN ... WHERE a.id_aluno IS NULL`, "
            "(2) remova apenas os registros órfãos dentro de uma transação e (3) ative `PRAGMA foreign_keys = ON;` validando com `PRAGMA foreign_key_check;`."
        ),
        "idea": (
            "Quando FKs estiveram desligadas na carga, a tabela filha pode conter valores de FK sem correspondência na tabela pai. "
            "O padrão `Filha LEFT JOIN Pai ON Filha.fk = Pai.pk WHERE Filha.fk IS NOT NULL AND Pai.pk IS NULL` localiza todos os órfãos sem depender de extensões proprietárias."
        ),
        "code": """PRAGMA foreign_keys = OFF; -- Simula carga legada sem checagem

CREATE TABLE Aluno (
    id_aluno INTEGER PRIMARY KEY,
    nome     TEXT NOT NULL
);

CREATE TABLE Matricula (
    id_mat   INTEGER PRIMARY KEY,
    id_aluno INTEGER NOT NULL,
    curso    TEXT NOT NULL,
    FOREIGN KEY (id_aluno) REFERENCES Aluno(id_aluno) ON DELETE RESTRICT
);

INSERT INTO Aluno VALUES (1, 'Marina'), (2, 'Rafael');
INSERT INTO Matricula VALUES (10, 1, 'ADS'), (11, 99, 'SI'), (12, 2, 'ADS'), (13, 88, 'BD');

-- 1) Consulta padrao para detectar orfaos referenciais (id_mat 11 e 13)
SELECT m.id_mat, m.id_aluno AS fk_invalida, m.curso
FROM Matricula m
LEFT JOIN Aluno a ON m.id_aluno = a.id_aluno
WHERE m.id_aluno IS NOT NULL AND a.id_aluno IS NULL
ORDER BY m.id_mat;

-- 2) Limpeza atomica e reativacao segura da integridade referencial
BEGIN TRANSACTION;
DELETE FROM Matricula
WHERE id_aluno NOT IN (SELECT id_aluno FROM Aluno);
COMMIT;

PRAGMA foreign_keys = ON;
PRAGMA foreign_key_check; -- Retorna 0 linhas (banco saneado)

SELECT id_mat, id_aluno, curso FROM Matricula ORDER BY id_mat;""",
        "trace": (
            "1. Após a carga legada com FKs OFF: Matricula possui (10,1), (11,99), (12,2), (13,88).\n"
            "2. O LEFT JOIN encontra id_mat=11 (fk=99) e id_mat=13 (fk=88) com a.id_aluno IS NULL.\n"
            "3. O DELETE transacional remove os dois registros órfãos, preservando (10,1,'ADS') e (12,2,'ADS').\n"
            "4. Com PRAGMA foreign_keys = ON e PRAGMA foreign_key_check, o banco está 100% íntegro."
        )
    }
]


SIMULADO_BD4 = {
    "id": "bd-sim-4",
    "title": "Simulado Oficial MPIBD 04 — Modelo Relacional e Integridade Referencial",
    "subtitle": "Conceitos formais, significado de NULL, chaves (SK, CK, PK, alternativa), integridade de entidade e referencial, violações de INSERT/DELETE/UPDATE, políticas RESTRICT/NO ACTION/CASCADE/SET NULL/SET DEFAULT e autorreferenciamento.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "bd-s4-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Grau, cardinalidade e esquema relacional",
            "prompt": "<p>Seja o esquema <code>PEDIDO(num_ped, data, valor_total, id_cli)</code> contendo atualmente 850 linhas cadastradas. Qual alternativa indica corretamente o grau e a cardinalidade da relação?</p>",
            "code": "",
            "options": [
                "Grau = 4 e Cardinalidade = 850",
                "Grau = 850 e Cardinalidade = 4",
                "Grau = 3 e Cardinalidade = 850",
                "Grau = 4 e Cardinalidade = 4",
                "Grau = 854 e Cardinalidade = 850"
            ],
            "correct": 0,
            "explanations": [
                "Correta! O esquema possui 4 atributos (grau = 4) e a instância contém 850 tuplas (cardinalidade = 850).",
                "Incorreta: os conceitos estão invertidos.",
                "Incorreta: são 4 atributos no esquema, não 3.",
                "Incorreta: 4 é apenas o grau.",
                "Incorreta: grau não é soma de colunas e linhas."
            ]
        },
        {
            "id": "bd-s4-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Lógica de 3 valores com NULL",
            "prompt": "<p>Considere uma tabela <code>PRODUTO(id, nome, desconto)</code> com 4 linhas cujos valores de <code>desconto</code> são: <code>10</code>, <code>0</code>, <code>NULL</code> e <code>NULL</code>. Quantas linhas serão retornadas pela consulta abaixo?</p>",
            "code": "SELECT id FROM PRODUTO WHERE desconto <> 10;",
            "options": [
                "0 linhas",
                "1 linha (apenas desconto = 0)",
                "2 linhas",
                "3 linhas (0 e os dois NULLs)",
                "4 linhas"
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: desconto = 0 satisfaz 0 <> 10 (TRUE).",
                "Correta! 0 <> 10 é TRUE; 10 <> 10 é FALSE; NULL <> 10 é UNKNOWN (excluído pelo WHERE).",
                "Incorreta: apenas 1 linha é TRUE.",
                "Incorreta: valores NULL não avaliam como TRUE em comparações com <>.",
                "Incorreta: 10 é FALSE e os NULLs são UNKNOWN."
            ]
        },
        {
            "id": "bd-s4-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Superchave vs. Chave Candidata",
            "prompt": "<p>Em <code>LIVRO(isbn, cod_barras, titulo, ano)</code>, sabe-se que <code>{isbn}</code> e <code>{cod_barras}</code> são únicos no domínio. Analisando os subconjuntos <code>S1 = {isbn, titulo}</code> e <code>S2 = {cod_barras}</code>, conclui-se que:</p>",
            "code": "",
            "options": [
                "Ambos são chaves candidatas.",
                "Nenhum dos dois é superchave.",
                "S1 é apenas superchave (não minimal) e S2 é chave candidata.",
                "S1 é chave primária e S2 é chave estrangeira.",
                "S2 é superchave, mas não é chave candidata."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: S1 tem 'titulo' redundante, logo não é minimal.",
                "Incorreta: ambos garantem unicidade, então ambos são superchaves.",
                "Correta! S1 garante unicidade mas não é minimal (contém {isbn}); S2 é única e minimal (chave candidata).",
                "Incorreta: S1 não é minimal e S2 não aponta para outra tabela.",
                "Incorreta: S2 possui 1 atributo único, logo é minimal (chave candidata)."
            ]
        },
        {
            "id": "bd-s4-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Integridade de Entidade em PK Composta",
            "prompt": "<p>Na relação <code>ALOCACAO(id_proj, id_eng, horas)</code> com chave primária <code>PK = (id_proj, id_eng)</code>, qual regra traduz corretamente a Restrição de Integridade de Entidade?</p>",
            "code": "",
            "options": [
                "Apenas id_proj não pode ser NULL; id_eng pode ser NULL.",
                "Somente a combinação (NULL, NULL) é proibida; (1, NULL) é permitida.",
                "horas também não pode ser NULL por fazer parte da tabela.",
                "Nenhum atributo que compõe a PK (nem id_proj, nem id_eng) pode ser NULL em nenhuma tupla.",
                "id_proj e id_eng precisam apontar para chaves primárias de tabelas diferentes."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: toda parte da PK composta é obrigatória.",
                "Incorreta: nulidade parcial também viola integridade de entidade.",
                "Incorreta: 'horas' não pertence à PK.",
                "Correta! Elmasri define que nenhum componente da PK pode assumir NULL.",
                "Incorreta: integridade de entidade trata da não-nulidade da PK, não de FKs."
            ]
        },
        {
            "id": "bd-s4-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Classificação de violação no INSERT",
            "prompt": "<p>Dadas <code>CURSO(cod PK) = {10, 20}</code> e <code>ALUNO(ra PK, nome NOT NULL, nota CHECK(nota>=0), cod_curso FK->CURSO(cod))</code> com a tupla existente <code>(1, 'Eva', 8.0, 10)</code>, qual violação ocorre ao tentar inserir <code>(2, 'Rui', 7.5, 30)</code>?</p>",
            "code": "",
            "options": [
                "Violação de Domínio",
                "Violação de Chave",
                "Violação de Integridade de Entidade",
                "Nenhuma violação",
                "Violação de Integridade Referencial"
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: tipos, NOT NULL e nota>=0 são válidos.",
                "Incorreta: ra=2 é novo e único.",
                "Incorreta: ra=2 não é NULL.",
                "Incorreta: há registro órfão.",
                "Correta! cod_curso=30 não existe em CURSO(cod)={10, 20}, violando a integridade referencial."
            ]
        },
        {
            "id": "bd-s4-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Comportamento de DELETE na tabela referenciada",
            "prompt": "<p>Uma tabela <code>TURMA</code> possui FK para <code>PROFESSOR(id)</code> configurada com <code>ON DELETE NO ACTION</code>. Há 2 turmas alocadas para o professor <code>id = 5</code> e nenhuma turma para o professor <code>id = 8</code>. Sobre comandos <code>DELETE FROM PROFESSOR</code>, é CORRETO afirmar:</p>",
            "code": "",
            "options": [
                "DELETE para id=5 apaga o professor e suas 2 turmas.",
                "DELETE para id=5 é rejeitado com erro de FK, enquanto DELETE para id=8 é executado com sucesso.",
                "DELETE para id=8 é rejeitado por não possuir turmas vinculadas.",
                "DELETE para id=5 apaga o professor e deixa as 2 turmas com id_prof=5 órfãs.",
                "Ambos os comandos falham por causa de NO ACTION."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: apagar em cascata exigiria ON DELETE CASCADE.",
                "Correta! NO ACTION bloqueia a exclusão de id=5 (referenciado) e permite a exclusão de id=8 (sem dependentes).",
                "Incorreta: ausência de dependentes libera a exclusão no pai.",
                "Incorreta: NO ACTION não permite órfãos.",
                "Incorreta: id=8 não possui referências ativas."
            ]
        },
        {
            "id": "bd-s4-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "UPDATE na FK vs. UPDATE na PK",
            "prompt": "<p>Temos <code>SETOR(id PK) = {1, 2}</code> e <code>FUNC(id PK, id_setor FK -> SETOR(id) ON UPDATE CASCADE)</code> contendo <code>(50, 1)</code>. Se executarmos <code>UPDATE FUNC SET id_setor = 2 WHERE id = 50;</code>, o que ocorrerá?</p>",
            "code": "",
            "options": [
                "SETOR(1) terá sua PK alterada para 2.",
                "O comando falhará por duplicar PK em SETOR.",
                "Todos os funcionários do setor 1 passarão para o setor 2.",
                "SETOR(1) será excluída automaticamente.",
                "Apenas FUNC(50) passará a ter id_setor = 2, sem alterar a tabela SETOR."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: CASCADE só atua quando o UPDATE ocorre na PK da tabela pai (SETOR).",
                "Incorreta: não há alteração na PK de SETOR.",
                "Incorreta: WHERE id = 50 seleciona apenas o funcionário 50.",
                "Incorreta: UPDATE na filha nunca exclui tuplas no pai.",
                "Correta! Alterar uma FK na filha apenas valida se o destino (2) existe no pai e atualiza aquela linha."
            ]
        },
        {
            "id": "bd-s4-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Cascata multinível com políticas conflitantes",
            "prompt": "<p>Considere a cadeia <code>PAIS(id PK)</code> &lt;- <code>ESTADO(id PK, pais_id FK ON DELETE CASCADE)</code> &lt;- <code>CIDADE(id PK, est_id FK ON DELETE RESTRICT)</code>. Se o País 1 possui o Estado 10, que possui a Cidade 100, o que acontece ao executar <code>DELETE FROM PAIS WHERE id = 1;</code>?</p>",
            "code": "",
            "options": [
                "País 1 e Estado 10 são excluídos; Cidade 100 permanece com est_id=10.",
                "País 1, Estado 10 e Cidade 100 são todos excluídos.",
                "País 1 é excluído; Estado 10 e Cidade 100 permanecem intactos.",
                "A operação inteira falha e nada é excluído, pois CIDADE bloqueia a remoção de ESTADO 10 com RESTRICT.",
                "Cidade 100 recebe est_id = NULL."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: FKs ativas não deixam órfãos.",
                "Incorreta: CIDADE usa RESTRICT, não CASCADE.",
                "Incorreta: apagar País 1 acionaria CASCADE em Estado 10.",
                "Correta! A exclusão em cascata de Estado 10 é bloqueada pelo RESTRICT de Cidade 100, abortando toda a instrução.",
                "Incorreta: nenhuma tabela usa SET NULL."
            ]
        },
        {
            "id": "bd-s4-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Conflito entre SET NULL / SET DEFAULT e NOT NULL",
            "prompt": "<p>Qual das definições de chave estrangeira abaixo está semanticamente CONSISTENTE e livre de contradição em SQL?</p>",
            "code": "",
            "options": [
                "id_cat INTEGER NOT NULL DEFAULT 0 REFERENCES Cat(id) ON DELETE SET DEFAULT (com Cat(0) cadastrado)",
                "id_gerente INTEGER NOT NULL REFERENCES Func(id) ON DELETE SET NULL",
                "id_dept INTEGER PRIMARY KEY REFERENCES Dept(id) ON DELETE SET NULL",
                "id_cat INTEGER NOT NULL REFERENCES Cat(id) ON DELETE SET DEFAULT (sem DEFAULT nem Cat(0))",
                "id_pai INTEGER NOT NULL REFERENCES Pai(id) ON UPDATE SET NULL"
            ],
            "correct": 0,
            "explanations": [
                "Correta! NOT NULL é compatível com SET DEFAULT desde que o valor DEFAULT (0) exista na tabela pai Cat.",
                "Incorreta: NOT NULL conflita com SET NULL.",
                "Incorreta: PK não pode receber NULL (viola integridade de entidade e conflita com SET NULL).",
                "Incorreta: sem DEFAULT válido existente no pai, SET DEFAULT falha.",
                "Incorreta: NOT NULL conflita com ON UPDATE SET NULL."
            ]
        },
        {
            "id": "bd-s4-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Autorreferenciamento e Triggers semânticos",
            "prompt": "<p>Na tabela <code>COLABORADOR(id PK, nome, salario, id_chefe FK -> COLABORADOR(id))</code>, deseja-se garantir que: (i) o presidente da empresa possa ser inserido sem chefe e (ii) nenhum subordinado ganhe salário maior que o de seu chefe. Como implementar (i) e (ii)?</p>",
            "code": "",
            "options": [
                "id_chefe NOT NULL e CHECK (salario <= salario_chefe).",
                "id_chefe permitindo NULL e CHECK (salario <= (SELECT salario FROM COLABORADOR WHERE id = id_chefe)).",
                "id_chefe permitindo NULL e um TRIGGER (ou ASSERTION teórico) comparando NEW.salario com o salário do chefe.",
                "id_chefe UNIQUE NOT NULL e ON DELETE CASCADE.",
                "Transformar id_chefe em chave primária composta com salario."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: NOT NULL impede inserir o presidente naturalmente, e CHECK de coluna não enxerga outra coluna inexistente.",
                "Incorreta: subconsultas não são permitidas em cláusulas CHECK no SQLite/padrão SQL.",
                "Correta! Permitir NULL na FK resolve o topo da árvore, e TRIGGER/ASSERTION valida a restrição semântica entre duas tuplas.",
                "Incorreta: UNIQUE limitaria cada chefe a 1 subordinado e CASCADE apagaria equipes.",
                "Incorreta: isso violaria a modelagem da chave."
            ]
        },
        {
            "id": "bd-s4-q11",
            "part": 2,
            "type": "model",
            "points": 1.0,
            "title": "Análise de Violações em Operações DML (INSERT / DELETE / UPDATE)",
            "prompt": "<p>Considere o esquema e a instância inicial abaixo (com integridade referencial ativa e política padrão <code>RESTRICT/NO ACTION</code>):</p><p>Analise as 4 operações sequenciais (independentes, sempre partindo do estado inicial) e classifique cada uma como <code>OK</code>, <code>ERRO_DOMINIO</code>, <code>ERRO_CHAVE</code>, <code>ERRO_ENTIDADE</code> ou <code>ERRO_REFERENCIAL</code>.</p>",
            "code": "-- Esquema:\n-- DEPTO(cod PK, nome UNIQUE)\n-- PROJ(id PK, cod_depto FK -> DEPTO(cod) NOT NULL, orcamento CHECK (orcamento > 0))\n\n-- Instancia inicial:\n-- DEPTO = { (1, 'TI'), (2, 'RH') }\n-- PROJ  = { (10, 1, 5000.0) }\n\n-- OP1: INSERT INTO PROJ VALUES (11, 2, 3000.0);\n-- OP2: INSERT INTO PROJ VALUES (10, 1, 2000.0);\n-- OP3: DELETE FROM DEPTO WHERE cod = 1;\n-- OP4: UPDATE PROJ SET orcamento = -100.0 WHERE id = 10;",
            "partAPrompt": "Parte A (0,6 pt): Informe a classificação exata no formato `OP1: ...; OP2: ...; OP3: ...; OP4: ...`",
            "partAPoints": 0.6,
            "partAKeywords": [
                "OP1: OK",
                "OP2: ERRO_CHAVE",
                "OP3: ERRO_REFERENCIAL",
                "OP4: ERRO_DOMINIO"
            ],
            "expectedOutput": "OP1: OK; OP2: ERRO_CHAVE; OP3: ERRO_REFERENCIAL; OP4: ERRO_DOMINIO",
            "partBPrompt": "Parte B (0,4 pt): Justifique brevemente cada uma das 3 violações encontradas (OP2, OP3 e OP4) citando qual regra formal foi violada.",
            "partBPoints": 0.4,
            "partBKeywords": [
                "chave",
                "referencial",
                "dominio",
                "check",
                "pk",
                "fk"
            ],
            "partBModel": "OP1 é OK porque id=11 é novo, cod_depto=2 existe em DEPTO e orcamento=3000 > 0. OP2 gera ERRO_CHAVE pois tenta inserir id=10 duplicado na PK de PROJ. OP3 gera ERRO_REFERENCIAL pois tenta remover DEPTO(1) que ainda é referenciado por PROJ(10) sob política RESTRICT/NO ACTION. OP4 gera ERRO_DOMINIO pois atualiza orcamento para -100.0, violando CHECK (orcamento > 0).",
            "modelCode": "-- Classificacao: OP1: OK; OP2: ERRO_CHAVE; OP3: ERRO_REFERENCIAL; OP4: ERRO_DOMINIO\n-- OP1 aceita todas as restricoes.\n-- OP2 repete PK id=10 (Restricao de Chave).\n-- OP3 apaga pai referenciado (Integridade Referencial).\n-- OP4 viola CHECK (orcamento > 0) (Restricao de Dominio).",
            "solutionNote": "Lembre que INSERT testa 4 barreiras, DELETE só viola referencial, e UPDATE em atributo comum só viola domínio."
        },
        {
            "id": "bd-s4-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: DDL SQLite com Chaves Estrangeiras Quebradas",
            "prompt": "<p>O script SQL abaixo deveria criar um banco relacional íntegro em SQLite ligando <code>Cliente</code>, <code>Pedido</code> e <code>ItemPedido</code>, mas contém <strong>4 bugs</strong> graves de definição de chaves, tipos/políticas ou configuração. Indique o número de cada linha defeituosa e sua correção.</p>",
            "numberedCode": [
                "PRAGMA foreign_keys = OFF;",
                "CREATE TABLE Cliente (",
                "    id_cli INTEGER PRIMARY KEY,",
                "    email  TEXT NOT NULL",
                ");",
                "CREATE TABLE Pedido (",
                "    id_ped INTEGER PRIMARY KEY,",
                "    email_cli TEXT NOT NULL,",
                "    id_atendente INTEGER NOT NULL,",
                "    FOREIGN KEY (email_cli) REFERENCES Cliente(email),",
                "    FOREIGN KEY (id_atendente) REFERENCES Cliente(id_cli) ON DELETE SET NULL",
                ");",
                "CREATE TABLE ItemPedido (",
                "    id_ped INTEGER NOT NULL,",
                "    seq    INTEGER NOT NULL,",
                "    PRIMARY KEY (id_ped, seq),",
                "    FOREIGN KEY (id_ped) REFERENCES Pedido(id_ped, seq) ON DELETE CASCADE",
                ");"
            ],
            "bugs": [
                {
                    "line": 1,
                    "explanation": "PRAGMA foreign_keys = OFF desativa a verificação de chaves estrangeiras no SQLite.",
                    "fix": "PRAGMA foreign_keys = ON;",
                    "keywords": [
                        "pragma",
                        "on",
                        "foreign_keys"
                    ]
                },
                {
                    "line": 10,
                    "explanation": "FK aponta para Cliente(email), mas a coluna email na linha 4 não possui restrição UNIQUE (nem é PK), gerando foreign key mismatch.",
                    "fix": "Declarar `email TEXT NOT NULL UNIQUE` em Cliente (ou referenciar Cliente(id_cli)).",
                    "keywords": [
                        "unique",
                        "email",
                        "mismatch",
                        "linha 4"
                    ]
                },
                {
                    "line": 11,
                    "explanation": "Contradição entre `id_atendente INTEGER NOT NULL` (linha 9) e `ON DELETE SET NULL` (linha 11).",
                    "fix": "Remover `NOT NULL` de `id_atendente` ou trocar a política para `ON DELETE RESTRICT`/`CASCADE`.",
                    "keywords": [
                        "not null",
                        "set null",
                        "id_atendente",
                        "linha 9"
                    ]
                },
                {
                    "line": 17,
                    "explanation": "Incompatibilidade de aridade na FK: `FOREIGN KEY (id_ped)` (1 coluna) referencia `Pedido(id_ped, seq)` (2 colunas inexistentes em Pedido).",
                    "fix": "FOREIGN KEY (id_ped) REFERENCES Pedido(id_ped) ON DELETE CASCADE",
                    "keywords": [
                        "pedido(id_ped)",
                        "colunas",
                        "aridade",
                        "seq"
                    ]
                }
            ]
        },
        {
            "id": "bd-s4-q13",
            "part": 2,
            "type": "sql",
            "points": 1.0,
            "title": "DML com CASCADE / SET NULL e Consulta Final (SQLite)",
            "prompt": "<p>Considere o esquema e a carga inicial abaixo executados em SQLite com <code>PRAGMA foreign_keys = ON;</code>:</p><ul><li><code>Departamento(id_dept PK, nome)</code></li><li><code>Projeto(id_proj PK, titulo, id_dept FK -> Departamento(id_dept) ON DELETE SET NULL ON UPDATE CASCADE)</code></li><li><code>Alocacao(id_proj FK -> Projeto(id_proj) ON DELETE CASCADE, id_func, horas, PK(id_proj, id_func))</code></li></ul>",
            "schemaSql": "PRAGMA foreign_keys = ON;\nCREATE TABLE Departamento (\n    id_dept INTEGER PRIMARY KEY,\n    nome    TEXT NOT NULL\n);\nCREATE TABLE Projeto (\n    id_proj INTEGER PRIMARY KEY,\n    titulo  TEXT NOT NULL,\n    id_dept INTEGER,\n    FOREIGN KEY (id_dept) REFERENCES Departamento(id_dept)\n        ON DELETE SET NULL\n        ON UPDATE CASCADE\n);\nCREATE TABLE Alocacao (\n    id_proj INTEGER NOT NULL,\n    id_func INTEGER NOT NULL,\n    horas   INTEGER NOT NULL,\n    PRIMARY KEY (id_proj, id_func),\n    FOREIGN KEY (id_proj) REFERENCES Projeto(id_proj)\n        ON DELETE CASCADE\n);",
            "seedSql": "INSERT INTO Departamento VALUES (10, 'Dados'), (20, 'Redes'), (30, 'IA');\nINSERT INTO Projeto VALUES (101, 'Lakehouse', 10), (102, 'Firewall', 20), (103, 'Vision', 30);\nINSERT INTO Alocacao VALUES (101, 1, 20), (101, 2, 15), (102, 1, 10), (103, 3, 25);",
            "partAPrompt": "Parte A (0,4 pt): Explique por que excluir o Departamento 20 NÃO remove o Projeto 102, enquanto excluir o Projeto 103 remove automaticamente sua linha em Alocacao.",
            "partAPoints": 0.4,
            "partAKeywords": [
                "set null",
                "cascade",
                "id_dept",
                "alocacao",
                "projeto"
            ],
            "partAModel": "A FK de Projeto para Departamento usa ON DELETE SET NULL, preservando o Projeto 102 com id_dept = NULL. Já a FK de Alocacao para Projeto usa ON DELETE CASCADE, removendo automaticamente as alocações do Projeto 103.",
            "partBPrompt": "Parte B (0,6 pt): Escreva um script SQLite que: (1) atualize o `id_dept` do Departamento 10 para `110`, (2) exclua o Departamento `20`, (3) exclua o Projeto `103` e (4) execute uma consulta `SELECT` retornando `id_proj, titulo, id_dept, COALESCE(SUM(horas), 0) AS total_horas` dos projetos restantes (usando `LEFT JOIN` com `Alocacao`), ordenados por `id_proj ASC`.",
            "partBPoints": 0.6,
            "ioExample": "Saída esperada:\n101 | Lakehouse | 110 | 35\n102 | Firewall  | NULL | 10",
            "starter": "-- PRAGMA foreign_keys = ON; ja ativo no ambiente\n-- 1) Atualize Departamento 10 -> 110\n-- 2) Exclua Departamento 20\n-- 3) Exclua Projeto 103\n-- 4) Consulte id_proj, titulo, id_dept, total_horas ORDER BY id_proj ASC\n",
            "modelCode": "UPDATE Departamento SET id_dept = 110 WHERE id_dept = 10;\nDELETE FROM Departamento WHERE id_dept = 20;\nDELETE FROM Projeto WHERE id_proj = 103;\nSELECT p.id_proj, p.titulo, p.id_dept, COALESCE(SUM(a.horas), 0) AS total_horas\nFROM Projeto p\nLEFT JOIN Alocacao a ON a.id_proj = p.id_proj\nGROUP BY p.id_proj, p.titulo, p.id_dept\nORDER BY p.id_proj ASC;",
            "expectedRows": [
                [
                    101,
                    "Lakehouse",
                    110,
                    35
                ],
                [
                    102,
                    "Firewall",
                    None,
                    10
                ]
            ],
            "solutionNote": "ON UPDATE CASCADE atualiza Projeto 101 para id_dept=110; ON DELETE SET NULL mantém Projeto 102 com id_dept=NULL; ON DELETE CASCADE limpa Alocacao do Projeto 103."
        },
        {
            "id": "bd-s4-q14",
            "part": 2,
            "type": "sql",
            "points": 2.0,
            "title": "Consulta de Órfãos e Hierarquia Autorreferenciada (SQLite)",
            "prompt": "<p>Dado o esquema abaixo (com autorreferenciamento em <code>Colaborador.id_gerente</code> e referência opcional para <code>Setor</code>, além de uma exclusão prévia de setor/gerente com <code>ON DELETE SET NULL</code>):</p><ul><li><code>Setor(id_setor PK, nome)</code></li><li><code>Colaborador(id_colab PK, nome, cargo, id_setor FK -> Setor(id_setor) ON DELETE SET NULL, id_gerente FK -> Colaborador(id_colab) ON DELETE SET NULL)</code></li></ul><p>Escreva uma consulta <code>SELECT</code> que identifique todos os colaboradores que estão <strong>órfãos de setor ou órfãos de gerente</strong> (isto é, <code>c.id_setor IS NULL OR c.id_gerente IS NULL</code>), exibindo as colunas exatamente na ordem: <code>id_colab, nome, COALESCE(s.nome, 'SEM_SETOR') AS setor, COALESCE(g.nome, 'SEM_GERENTE') AS gerente</code>, usando <code>LEFT JOIN</code> para resolver tanto o setor quanto a autorreferência do gerente, ordenado por <code>c.id_colab ASC</code>.</p>",
            "schemaSql": "PRAGMA foreign_keys = ON;\nCREATE TABLE Setor (\n    id_setor INTEGER PRIMARY KEY,\n    nome     TEXT NOT NULL\n);\nCREATE TABLE Colaborador (\n    id_colab   INTEGER PRIMARY KEY,\n    nome       TEXT NOT NULL,\n    cargo      TEXT NOT NULL,\n    id_setor   INTEGER,\n    id_gerente INTEGER,\n    FOREIGN KEY (id_setor) REFERENCES Setor(id_setor) ON DELETE SET NULL,\n    FOREIGN KEY (id_gerente) REFERENCES Colaborador(id_colab) ON DELETE SET NULL\n);",
            "seedSql": "INSERT INTO Setor VALUES (1, 'Engenharia'), (2, 'Dados'), (3, 'Produto');\nINSERT INTO Colaborador VALUES\n    (1, 'Ana', 'Diretora', 1, NULL),\n    (2, 'Bruno', 'Tech Lead', 1, 1),\n    (3, 'Carla', 'Analista', 2, 2),\n    (4, 'Diego', 'Cientista', 3, 2),\n    (7, 'Gabi', 'Coordenadora', 2, 1),\n    (5, 'Eva', 'Estagiaria', 2, 7),\n    (6, 'Fabio', 'Engenheiro', 1, 1);\nDELETE FROM Setor WHERE id_setor = 3;\nDELETE FROM Colaborador WHERE id_colab = 7;",
            "ioExample": "Saída esperada:\n1 | Ana   | Engenharia | SEM_GERENTE\n4 | Diego | SEM_SETOR  | Bruno\n5 | Eva   | Dados      | SEM_GERENTE",
            "starter": "SELECT c.id_colab,\n       c.nome,\n       -- resolva setor e gerente via LEFT JOIN (autorreferencia)\nFROM Colaborador c\n-- complete os JOINs, WHERE e ORDER BY\n;",
            "modelCode": "SELECT\n    c.id_colab,\n    c.nome,\n    COALESCE(s.nome, 'SEM_SETOR') AS setor,\n    COALESCE(g.nome, 'SEM_GERENTE') AS gerente\nFROM Colaborador c\nLEFT JOIN Setor s ON c.id_setor = s.id_setor\nLEFT JOIN Colaborador g ON c.id_gerente = g.id_colab\nWHERE c.id_setor IS NULL OR c.id_gerente IS NULL OR g.id_colab IS NULL\nORDER BY c.id_colab ASC;",
            "expectedRows": [
                [
                    1,
                    "Ana",
                    "Engenharia",
                    "SEM_GERENTE"
                ],
                [
                    4,
                    "Diego",
                    "SEM_SETOR",
                    "Bruno"
                ],
                [
                    5,
                    "Eva",
                    "Dados",
                    "SEM_GERENTE"
                ]
            ],
            "solutionNote": "O uso de LEFT JOIN tanto em Setor quanto na autojunção Colaborador g captura vínculos nulos (Ana, Diego após ON DELETE SET NULL) e eventuais órfãos referenciais (g.id_colab IS NULL)."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo bd-relacional."""
    return {
        "topics": TOPICS_BD4,
        "mcqs": MCQ_BD4,
        "certo_errado": CERTO_ERRADO_BD4,
        "classical": CLASSICAL_BD4,
        "simulado": SIMULADO_BD4,
    }
