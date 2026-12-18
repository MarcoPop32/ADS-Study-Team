"""Módulo 3 de Banco de Dados I — MER Estendido, Mapeamento e Normalização."""
from __future__ import annotations


TOPICS_BD3 = [
    {
        "id": "bd-3-1",
        "num": "3.1",
        "title": "Subclasses, Superclasses e Herança de Atributos",
        "pdfRef": "Elmasri Cap. 8 (8.1, p. 181); Machado Cap. 5 (pp. 103-106)",
        "summary": "Compreenda como o Modelo Entidade-Relacionamento Estendido (EER) organiza entidades em hierarquias É-UM (IS-A), permitindo que subclasses herdem atributos e relacionamentos da superclasse.",
        "conceptHtml": (
            "<p>No MER tradicional, todas as ocorrências de um tipo de entidade possuem exatamente o mesmo conjunto de atributos e participam dos mesmos relacionamentos. "
            "Entretanto, em domínios reais, frequentemente existem <strong>subgrupos significativos</strong> dentro de uma entidade. O <strong>MER Estendido (EER)</strong> introduz "
            "os conceitos de <strong>superclasse</strong> (tipo de entidade genérico, como <code>FUNCIONARIO</code>) e <strong>subclasse</strong> (subgrupo especializado, como <code>ENGENHEIRO</code>, "
            "<code>SECRETARIO</code> e <code>TECNICO</code>).</p>"
            "<p>Toda instância de uma subclasse representa exatamente a <em>mesma entidade do mundo real</em> presente na superclasse: dizemos que há um relacionamento de subtipo/supertipo "
            "<strong>É-UM (IS-A)</strong>. Pela <strong>herança de atributos e relacionamentos</strong>, uma subclasse herda automaticamente todos os atributos (inclusive a chave primária) "
            "e todos os tipos de relacionamento dos quais a superclasse participa, podendo ainda definir seus próprios <strong>atributos específicos (locais)</strong> e relacionamentos exclusivos.</p>"
            "<p><strong>Analogia:</strong> Pense em um crachá universitário de <code>PESSOA</code> com nome, CPF e endereço. Quando alguém é também <code>ALUNO</code>, não cria uma nova identidade civil: "
            "apenas acrescenta o campo matrícula e a ligação com um curso sobre os dados de pessoa que já possui.</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Em <strong>ATP (C)</strong>, você simulava hierarquias compondo uma <code>struct Pessoa</code> dentro de <code>struct Aluno</code> ou usando ponteiros; "
            "em <strong>POO (Java)</strong>, a relação <code>class Engenheiro extends Funcionario</code> implementa herança de atributos e métodos na RAM. No <strong>EER</strong>, o raciocínio é conceitual e de dados: "
            "a subclasse não é uma entidade separada ligada por cardinalidade 1:1 comum — ela <em>é</em> a própria entidade da superclasse vista sob um papel específico, e no banco relacional isso exigirá estratégias próprias de mapeamento por chaves compartilhadas.</p>"
        ),
        "language": "sql",
        "code": """-- Representacao conceitual EER (Superclasse -> Subclasses) traduzida em SQL
CREATE TABLE FUNCIONARIO (
    cpf        CHAR(11)     PRIMARY KEY,
    nome       VARCHAR(100) NOT NULL,
    salario    NUMERIC(10,2) NOT NULL
);

-- Subclasse herda a PK (cpf) e adiciona atributo especifico (crea)
CREATE TABLE ENGENHEIRO (
    cpf        CHAR(11)     PRIMARY KEY,
    crea       VARCHAR(20)  NOT NULL UNIQUE,
    especialidade VARCHAR(60),
    FOREIGN KEY (cpf) REFERENCES FUNCIONARIO(cpf)
        ON DELETE CASCADE ON UPDATE CASCADE
);

-- Subclasse com atributo local proprio (velocidade_digitacao)
CREATE TABLE SECRETARIO (
    cpf                  CHAR(11) PRIMARY KEY,
    velocidade_digitacao INT      NOT NULL,
    FOREIGN KEY (cpf) REFERENCES FUNCIONARIO(cpf)
        ON DELETE CASCADE ON UPDATE CASCADE
);""",
        "logicSteps": [
            "Identifique a superclasse com os atributos e relacionamentos comuns a todas as ocorrências (ex.: FUNCIONARIO com cpf, nome, salario).",
            "Crie subclasses apenas para subgrupos que possuam atributos específicos relevantes ou participem de relacionamentos exclusivos.",
            "Garanta a relação É-UM (IS-A): uma ocorrência em ENGENHEIRO deve corresponder obrigatoriamente à mesma entidade em FUNCIONARIO (mesma identidade/chave).",
            "Aplique herança transitiva em múltiplas camadas: se ENGENHEIRO_CHEFE é subclasse de ENGENHEIRO, herda tanto de ENGENHEIRO quanto de FUNCIONARIO."
        ],
        "pitfall": (
            "Confundir o relacionamento de subclasse/superclasse (<strong>É-UM / IS-A</strong>) com um relacionamento comum de associação (<strong>TEM-UM / HAS-A</strong>). "
            "Uma <code>CONTA</code> associada a um <code>CLIENTE</code> não é uma subclasse de Cliente; já um <code>CLIENTE_VIP</code> <strong>É-UM</strong> <code>CLIENTE</code>."
        ),
        "memoryDiagram": {
            "caption": "Herança no EER: a instância da subclasse compartilha a mesma identidade (CPF) e soma atributos específicos aos herdados.",
            "cells": [
                {"idx": 0, "addr": "SUPER", "val": "cpf=111, nome='Ana', sal=8500", "tag": "FUNCIONARIO (Superclasse)"},
                {"idx": 1, "addr": "IS-A", "val": "cpf=111 -> crea='CREA-SP-90'", "tag": "ENGENHEIRO (Subclasse)"},
                {"idx": 2, "addr": "VISAO", "val": "{cpf, nome, sal, crea}", "tag": "Atributos efetivos de Ana"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-1",
                "tabLabel": "Herança É-UM",
                "badge": "EER • Herança",
                "title": "Composição de atributos herdados e locais na subclasse",
                "desc": "Acompanhe como uma entidade da subclasse ENGENHEIRO agrega os campos da superclasse FUNCIONARIO.",
                "kind": "1d",
                "codeLines": [
                    "SUPERCLASSE FUNCIONARIO(cpf, nome, salario)",
                    "SUBCLASSE ENGENHEIRO : FUNCIONARIO (crea)",
                    "INSTANCIA e1 = {cpf:'111', nome:'Ana', crea:'SP-90'}"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"entidade": "e1", "nivel": "Superclasse", "cpf": "'111'"},
                        "note": "A superclasse FUNCIONARIO define a chave primária (cpf) e os atributos comuns (nome, salario).",
                        "cells": [
                            {"idx": 0, "addr": "PK", "label": "cpf", "val": "'111'", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "ATTR", "label": "nome", "val": "'Ana'", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "ATTR", "label": "salario", "val": "8500.00", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"entidade": "e1", "nivel": "Subclasse", "heranca": "IS-A"},
                        "note": "ENGENHEIRO estabelece relação É-UM com FUNCIONARIO, herdando cpf, nome e salario sem duplicá-los no modelo.",
                        "cells": [
                            {"idx": 0, "addr": "PK/FK", "label": "cpf (herdado)", "val": "'111'", "active": True, "ptrs": ["FUNCIONARIO"]},
                            {"idx": 1, "addr": "LOCAL", "label": "crea", "val": "'SP-90'", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "REL", "label": "lidera", "val": "Proj_X", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"entidade": "e1", "conjunto": "{cpf,nome,salario,crea}"},
                        "note": "Visão completa da instância e1: união dos atributos herdados com os atributos específicos da subclasse.",
                        "cells": [
                            {"idx": 0, "addr": "IDENT", "label": "cpf", "val": "'111'", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "HERD", "label": "nome/sal", "val": "'Ana'/8500", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "ESPEC", "label": "crea", "val": "'SP-90'", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-3-2",
        "num": "3.2",
        "title": "Especialização (Top-Down) e Generalização (Bottom-Up)",
        "pdfRef": "Elmasri Cap. 8 (8.2, pp. 182-184); Machado Cap. 2 (p. 30) & Cap. 5 (pp. 103-106)",
        "summary": "Distinga os dois processos mentais de construção de hierarquias EER: especialização (de cima para baixo, partindo do geral) e generalização (de baixo para cima, unificando semelhanças).",
        "conceptHtml": (
            "<p>Embora produzam a mesma estrutura gráfica no diagrama EER (uma superclasse ligada às subclasses), os processos de projeto são inversos:</p>"
            "<ul>"
            "<li><strong>Especialização (Top-Down — de cima para baixo):</strong> Parte de uma entidade já existente (ex.: <code>VEICULO</code>) e identifica subconjuntos distintos que "
            "exigem atributos ou relacionamentos próprios (ex.: <code>CARRO</code> tem <code>qtd_portas</code>; <code>CAMINHAO</code> tem <code>eixos</code>).</li>"
            "<li><strong>Generalização (Bottom-Up — de baixo para cima):</strong> Parte de entidades aparentemente separadas (ex.: <code>PESSOA_FISICA</code> e <code>PESSOA_JURIDICA</code>, "
            "ou <code>CARRO</code> e <code>CAMINHAO</code>), percebe atributos/relacionamentos comuns (<code>id</code>, <code>endereco</code>, <code>telefone</code>) e os abstrai em uma nova superclasse (<code>CLIENTE</code> ou <code>VEICULO</code>).</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Especializar é como pegar um mapa do Brasil e dividi-lo em regiões para detalhar o clima de cada uma; generalizar é olhar separadamente para gatos, cachorros e cavalos "
            "e perceber que todos compartilham características de <code>MAMIFERO</code>.</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Em <strong>POO</strong>, quando você desenha primeiro a classe base abstrata <code>Forma</code> e cria <code>Circulo</code> e <code>Retangulo</code>, faz <em>especialização</em>; "
            "quando refatora código duplicado em duas classes prontas extraindo uma superclasse comum (<em>Extract Superclass</em>), faz <em>generalização</em>. Em <strong>ATP</strong>, isso equivale a extrair um cabeçalho comum de várias <code>struct</code>s em um único registro base.</p>"
        ),
        "language": "sql",
        "code": """-- Exemplo de Generalizacao (Bottom-Up):
-- Antes: CARRO(placa, chassi, portas) e CAMINHAO(placa, chassi, eixos)
-- Depois: extraida a superclasse VEICULO com os atributos comuns

CREATE TABLE VEICULO (
    placa   CHAR(7)     PRIMARY KEY,
    chassi  VARCHAR(20) NOT NULL UNIQUE,
    marca   VARCHAR(40) NOT NULL
);

CREATE TABLE CARRO (
    placa      CHAR(7) PRIMARY KEY,
    qtd_portas INT     NOT NULL CHECK (qtd_portas BETWEEN 2 AND 5),
    FOREIGN KEY (placa) REFERENCES VEICULO(placa) ON DELETE CASCADE
);

CREATE TABLE CAMINHAO (
    placa      CHAR(7)       PRIMARY KEY,
    eixos      INT           NOT NULL CHECK (eixos >= 2),
    carga_max  NUMERIC(10,2) NOT NULL,
    FOREIGN KEY (placa) REFERENCES VEICULO(placa) ON DELETE CASCADE
);""",
        "logicSteps": [
            "Na especialização (Top-Down), comece pela entidade geral e pergunte: quais subgrupos têm atributos ou regras exclusivas?",
            "Na generalização (Bottom-Up), compare entidades distintas e pergunte: há atributos e relacionamentos repetidos que justificam uma superclasse comum?",
            "Lembre-se de que a generalização tende a produzir restrições totais (toda instância da superclasse vem de alguma das subclasses originais).",
            "No diagrama final (Elmasri), a notação resultante é idêntica, diferenciando-se apenas pela direção conceitual da modelagem."
        ],
        "pitfall": (
            "Achar que especialização e generalização geram diagramas incompatíveis ou tabelas SQL diferentes: a diferença principal é <strong>metodológica (Top-Down vs. Bottom-Up)</strong>. "
            "Outra pegadinha é criar subclasses vazias (sem atributos próprios e sem relacionamentos próprios) apenas para categorizar um atributo simples como <code>tipo</code>."
        ),
        "memoryDiagram": {
            "caption": "Fluxo Top-Down (Especialização) vs. Bottom-Up (Generalização) convergindo para a mesma hierarquia EER.",
            "cells": [
                {"idx": 0, "addr": "TOP-DOWN", "val": "FUNCIONARIO -> {ENG, SEC, TEC}", "tag": "Especialização (refinamento)"},
                {"idx": 1, "addr": "BOTTOM-UP", "val": "{CARRO, CAMINHAO} -> VEICULO", "tag": "Generalização (abstração)"},
                {"idx": 2, "addr": "CONVERG.", "val": "Superclasse + Subclasses", "tag": "Resultado estrutural EER"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-2",
                "tabLabel": "Refatoração EER",
                "badge": "EER • Bottom-Up",
                "title": "Processo de Generalização (Bottom-Up) de entidades redundantes",
                "desc": "Veja como atributos duplicados em entidades separadas são promovidos para uma superclasse.",
                "kind": "1d",
                "codeLines": [
                    "CARRO(placa, chassi, marca, portas)",
                    "CAMINHAO(placa, chassi, marca, eixos)",
                    "GENERALIZAR -> VEICULO(placa, chassi, marca)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"fase": "Inicial", "entidades": "2 isoladas"},
                        "note": "CARRO possui {placa, chassi, marca} misturados com o atributo específico portas.",
                        "cells": [
                            {"idx": 0, "addr": "E1", "label": "CARRO", "val": "placa,chassi,marca,portas", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "E2", "label": "CAMINHAO", "val": "placa,chassi,marca,eixos", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "SUPER", "label": "VEICULO", "val": "(inexistente)", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"fase": "Comparação", "comuns": "placa, chassi, marca"},
                        "note": "Detecta-se que CAMINHAO repete a mesma chave (placa) e atributos (chassi, marca) de CARRO.",
                        "cells": [
                            {"idx": 0, "addr": "E1", "label": "CARRO", "val": "comum + portas", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "E2", "label": "CAMINHAO", "val": "comum + eixos", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "DIFF", "label": "comum", "val": "{placa, chassi, marca}", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"fase": "Generalizado", "superclasse": "VEICULO"},
                        "note": "Os atributos comuns sobem para VEICULO; CARRO e CAMINHAO retêm apenas seus atributos específicos e herdam o restante.",
                        "cells": [
                            {"idx": 0, "addr": "SUPER", "label": "VEICULO", "val": "placa(PK),chassi,marca", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "SUB1", "label": "CARRO", "val": "portas", "active": False, "ptrs": ["VEICULO"]},
                            {"idx": 2, "addr": "SUB2", "label": "CAMINHAO", "val": "eixos", "active": False, "ptrs": ["VEICULO"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-3-3",
        "num": "3.3",
        "title": "Restrições de Especialização: Disjunta (d) vs. Sobreposta (o)",
        "pdfRef": "Elmasri Cap. 8 (8.3, pp. 184-187)",
        "summary": "Entenda a restrição de disjunção na notação de Elmasri: quando uma entidade da superclasse pertence a no máximo uma subclasse ('d') ou pode pertencer a várias simultaneamente ('o').",
        "conceptHtml": (
            "<p>Ao especializar uma superclasse em múltiplas subclasses, precisamos responder à pergunta de negócio: <em>uma mesma instância da superclasse pode pertencer a mais de uma subclasse ao mesmo tempo?</em></p>"
            "<ul>"
            "<li><strong>Disjunta — círculo com letra <code>d</code> (<em>disjoint</em>):</strong> Uma ocorrência da superclasse pode ser membro de <strong>no máximo uma</strong> subclasse da especialização. "
            "Exemplo: em uma especialização por tipo de pagamento, um <code>FUNCIONARIO</code> é <code>ASSALARIADO</code> <strong>ou</strong> <code>HORISTA</code>, nunca ambos simultaneamente.</li>"
            "<li><strong>Sobreposta — círculo com letra <code>o</code> (<em>overlapping</em>):</strong> Uma mesma ocorrência da superclasse pode pertencer a <strong>mais de uma</strong> subclasse simultaneamente. "
            "Exemplo: em uma fábrica, uma <code>PECA</code> pode ser ao mesmo tempo <code>FABRICADA_INTERNAMENTE</code> e <code>COMPRADA_FORNECEDOR</code>; ou na universidade, uma <code>PESSOA</code> pode ser simultaneamente <code>ALUNO</code> (pós-graduação) e <code>FUNCIONARIO</code>.</li>"
            "</ul>"
            "<p>Quando a pertinência às subclasses é determinada pelo valor de um atributo da superclasse (ex.: <code>tipo_contrato = 'HORISTA'</code>), chamamos de <strong>especialização definida por predicado</strong> (ou por atributo definidor, que costuma ser disjunta); quando é decidida manualmente na inserção, é <strong>definida pelo usuário</strong>.</p>"
            "<p><strong>Analogia:</strong> Na especialização <strong>disjunta (d)</strong>, o funcionário escolhe um único botão de rádio (<em>radio button</em>: Assalariado OU Horista). Na <strong>sobreposta (o)</strong>, "
            "ele marca caixas de seleção (<em>checkboxes</em>: Aluno E Funcionário).</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Em <strong>POO</strong>, herança simples de classes concretas impõe disjunção física (um objeto instanciado como <code>Horista</code> não é instância de <code>Assalariado</code>), "
            "enquanto múltiplas <code>interface</code>s em Java permitem acumular papéis como na restrição <strong>sobreposta (o)</strong>. Em <strong>ATP</strong>, <code>d</code> lembra uma <code>union</code> com tag discriminante, e <code>o</code> lembra uma bitmask de flags booleanas.</p>"
        ),
        "language": "sql",
        "code": """-- Como garantir Disjuncao (d) vs. Sobreposicao (o) na pratica SQL
-- Caso 1: Disjunta (d) usando atributo discriminador na estrategia de tabela unica
CREATE TABLE FUNCIONARIO_D (
    cpf        CHAR(11) PRIMARY KEY,
    nome       VARCHAR(100) NOT NULL,
    tipo_pgto  CHAR(1) NOT NULL CHECK (tipo_pgto IN ('A', 'H')), -- 'd': apenas um valor
    salario_fixo NUMERIC(10,2),
    valor_hora   NUMERIC(8,2),
    CHECK (
        (tipo_pgto = 'A' AND salario_fixo IS NOT NULL AND valor_hora IS NULL) OR
        (tipo_pgto = 'H' AND valor_hora IS NOT NULL AND salario_fixo IS NULL)
    )
);

-- Caso 2: Sobreposta (o) usando flags booleanas independentes
CREATE TABLE PESSOA_O (
    cpf            CHAR(11) PRIMARY KEY,
    nome           VARCHAR(100) NOT NULL,
    eh_aluno       BOOLEAN NOT NULL DEFAULT FALSE,
    eh_funcionario BOOLEAN NOT NULL DEFAULT FALSE,
    ra_aluno       VARCHAR(20),
    cargo_func     VARCHAR(40)
    -- Permite eh_aluno = TRUE e eh_funcionario = TRUE simultaneamente!
);""",
        "logicSteps": [
            "Verifique se o domínio permite acumular papéis (ex.: Aluno + Funcionário -> Sobreposta 'o') ou se os papéis são mutuamente exclusivos (ex.: PF vs. PJ -> Disjunta 'd').",
            "Observe o símbolo no diagrama de Elmasri: um círculo intermediário ligando a superclasse às subclasses exibe 'd' ou 'o'.",
            "Identifique se existe atributo definidor (ex.: TipoPeca): se cada subclasse corresponde a um valor distinto de um atributo escalar, a especialização é necessariamente disjunta (d).",
            "Lembre-se de que disjunção ('d' vs. 'o') é ortogonal à completude (Total vs. Parcial): existem todas as 4 combinações."
        ],
        "pitfall": (
            "Confundir a notação <strong><code>d</code></strong> com 'dependente' ou <strong><code>o</code></strong> com 'obrigatória'! "
            "Na notação de Elmasri, <code>d</code> = <strong>Disjoint (Disjunta)</strong> e <code>o</code> = <strong>Overlapping (Sobreposta)</strong>; "
            "quem indica obrigatoriedade/completude é a <strong>linha dupla (Total)</strong> versus <strong>linha simples (Parcial)</strong>."
        ),
        "memoryDiagram": {
            "caption": "Diferença entre Disjunta (d) e Sobreposta (o) para o conjunto de instâncias das subclasses.",
            "cells": [
                {"idx": 0, "addr": "DISJ (d)", "val": "Sub1 ∩ Sub2 = ∅", "tag": "Exclusão mútua (máx. 1)"},
                {"idx": 1, "addr": "OVER (o)", "val": "Sub1 ∩ Sub2 ≠ ∅ permitido", "tag": "Sobreposição (0, 1 ou +)"},
                {"idx": 2, "addr": "PREDIC.", "val": "tipo='A' -> Assalariado", "tag": "Atributo definidor -> (d)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-3",
                "tabLabel": "Disjunta vs Sobreposta",
                "badge": "EER • Conjuntos",
                "title": "Teste de pertinência em subclasses (d) vs (o)",
                "desc": "Veja como uma entidade se posiciona nos conjuntos das subclasses sob ambas as restrições.",
                "kind": "1d",
                "codeLines": [
                    "FUNCIONARIO(cpf='10') -> (d) {ASSALARIADO, HORISTA}",
                    "PESSOA(cpf='20') -> (o) {ALUNO, FUNCIONARIO}",
                    "PESSOA(cpf='20') acumula papeis -> VALIDO em (o)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"regra": "d (Disjunta)", "cpf10": "ASSALARIADO"},
                        "note": "Em (d), cpf='10' entra em ASSALARIADO; tentar inseri-lo também em HORISTA viola a disjunção.",
                        "cells": [
                            {"idx": 0, "addr": "SUB1", "label": "ASSALARIADO", "val": "{cpf:10}", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "SUB2", "label": "HORISTA", "val": "{ }", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "INTERSEC", "label": "S1 ∩ S2", "val": "PROIBIDA (∅)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"regra": "o (Sobreposta)", "cpf20": "ALUNO"},
                        "note": "Em (o), cpf='20' é inicialmente cadastrado como ALUNO da pós-graduação.",
                        "cells": [
                            {"idx": 0, "addr": "SUB1", "label": "ALUNO", "val": "{cpf:20}", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "SUB2", "label": "FUNCIONARIO", "val": "{ }", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "INTERSEC", "label": "S1 ∩ S2", "val": "PERMITIDA", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"regra": "o (Sobreposta)", "cpf20": "ALUNO + FUNC"},
                        "note": "cpf='20' também é contratado como professor/técnico: entra simultaneamente em FUNCIONARIO sem conflito.",
                        "cells": [
                            {"idx": 0, "addr": "SUB1", "label": "ALUNO", "val": "{cpf:20}", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "SUB2", "label": "FUNCIONARIO", "val": "{cpf:20}", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "INTERSEC", "label": "S1 ∩ S2", "val": "{cpf:20}", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-3-4",
        "num": "3.4",
        "title": "Restrições de Completude: Total (linha dupla) vs. Parcial (linha simples)",
        "pdfRef": "Elmasri Cap. 8 (8.3, pp. 187-189)",
        "summary": "Domine a restrição de completude no EER: toda ocorrência da superclasse precisa pertencer a pelo menos uma subclasse (Total) ou pode existir apenas na superclasse (Parcial)?",
        "conceptHtml": (
            "<p>Enquanto a disjunção responde a <em>quantas</em> subclasses no máximo uma entidade pode integrar, a <strong>restrição de completude (ou totalidade)</strong> responde ao mínimo: "
            "<em>toda instância da superclasse precisa pertencer a pelo menos uma subclasse?</em></p>"
            "<ul>"
            "<li><strong>Especialização Total (linha dupla entre superclasse e círculo):</strong> Toda entidade da superclasse <strong>deve</strong> ser membro de pelo menos uma das subclasses mostradas. "
            "Matematicamente, a união das subclasses é igual à superclasse (S = S₁ ∪ S₂ ∪ ... ∪ Sₙ). Exemplo: todo <code>VEICULO</code> no sistema é <code>CARRO</code> ou <code>MOTO</code>.</li>"
            "<li><strong>Especialização Parcial (linha simples entre superclasse e círculo):</strong> Uma entidade da superclasse <strong>pode não pertencer</strong> a nenhuma subclasse (S₁ ∪ S₂ ⊆ S). "
            "Exemplo: em uma empresa, alguns <code>FUNCIONARIO</code>s são <code>ENGENHEIRO</code> ou <code>GERENTE</code>, mas existem estagiários ou auxiliares que ficam apenas em <code>FUNCIONARIO</code>.</li>"
            "</ul>"
            "<p>Combinando disjunção e completude, obtemos <strong>quatro combinações clássicas</strong>: <strong>Total + Disjunta</strong> (partição exata: cada elemento em exatamente 1 subclasse), "
            "<strong>Total + Sobreposta</strong> (ao menos 1 subclasse, podendo mais), <strong>Parcial + Disjunta</strong> (0 ou 1 subclasse) e <strong>Parcial + Sobreposta</strong> (0, 1 ou várias subclasses).</p>"
            "<p><strong>Analogia:</strong> Em uma festa com ingressos, <strong>Total</strong> significa que ninguém entra sem escolher ao menos uma pulseira (Pista ou VIP); <strong>Parcial</strong> significa que existem convidados comuns "
            "que entram sem nenhuma pulseira especial.</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Em <strong>POO (Java)</strong>, uma superclasse <code>abstract class Funcionario</code> impede <code>new Funcionario()</code>, forçando todo objeto a ser de uma subclasse concreta — "
            "exatamente como uma especialização <strong>Total</strong>! Já uma classe concreta <code>class Funcionario</code> permite instâncias diretas da base, equivalendo a uma especialização <strong>Parcial</strong>.</p>"
        ),
        "language": "sql",
        "code": """-- Combinacao Total + Disjunta vs Parcial + Sobreposta em DDL SQL
-- Total + Disjunta: Todo VEICULO tem exatamente um tipo valido (C ou M)
CREATE TABLE VEICULO_TOTAL_DISJUNTO (
    placa     CHAR(7) PRIMARY KEY,
    modelo    VARCHAR(60) NOT NULL,
    tipo      CHAR(1) NOT NULL CHECK (tipo IN ('C', 'M')), -- NOT NULL garante Total!
    portas    INT,
    cilindradas INT,
    CHECK (
        (tipo = 'C' AND portas IS NOT NULL AND cilindradas IS NULL) OR
        (tipo = 'M' AND cilindradas IS NOT NULL AND portas IS NULL)
    )
);

-- Parcial + Disjunta: tipo pode ser NULL (entidade existe so na superclasse)
CREATE TABLE FUNCIONARIO_PARCIAL (
    cpf    CHAR(11) PRIMARY KEY,
    nome   VARCHAR(100) NOT NULL,
    papel  VARCHAR(15) NULL CHECK (papel IN ('ENGENHEIRO', 'GERENTE'))
);""",
        "logicSteps": [
            "Desenhe linha dupla entre a superclasse e o círculo (d/o) quando TODA ocorrência da superclasse precisar estar em ao menos uma subclasse (Total).",
            "Desenhe linha simples quando houver ocorrências da superclasse que não se encaixam em nenhuma das subclasses (Parcial).",
            "Combine as duas dimensões: Total+Disjunta = exatamente 1 subclasse; Total+Sobreposta = 1 ou mais; Parcial+Disjunta = 0 ou 1; Parcial+Sobreposta = 0, 1 ou mais.",
            "Lembre que em uma generalização (Bottom-Up), quase sempre a restrição é Total, pois a superclasse nasceu apenas da união das subclasses."
        ],
        "pitfall": (
            "Confundir <strong>Total</strong> com <strong>Sobreposta</strong>. Uma especialização pode ser <strong>Total e Disjunta</strong> ao mesmo tempo: "
            "por exemplo, toda <code>CONTA_BANCARIA</code> é obrigatoriamente <code>CORRENTE</code> ou <code>POUPANCA</code> (Total), mas nunca as duas simultaneamente (Disjunta)."
        ),
        "memoryDiagram": {
            "caption": "Matriz 2×2 das restrições EER combinando Completude (Total/Parcial) e Disjunção (d/o).",
            "cells": [
                {"idx": 0, "addr": "TOTAL + d", "val": "Exatamente 1 subclasse", "tag": "Linha dupla + d (Partição)"},
                {"idx": 1, "addr": "TOTAL + o", "val": "Pelo menos 1 subclasse", "tag": "Linha dupla + o"},
                {"idx": 2, "addr": "PARCIAL + d/o", "val": "0 ou 1 (d) | 0..N (o)", "tag": "Linha simples + d/o"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-4",
                "tabLabel": "Matriz 2×2 EER",
                "badge": "EER • Completude",
                "title": "Verificação da união S = ∪ Si (Total vs Parcial)",
                "desc": "Acompanhe quando uma entidade sem subclasse é aceita (Parcial) ou rejeitada (Total).",
                "kind": "1d",
                "codeLines": [
                    "SUPER S = {e1, e2, e3} | Subclasses S1, S2",
                    "PARCIAL: e3 nao esta em S1 nem S2 -> ACEITO",
                    "TOTAL:   e3 nao esta em S1 nem S2 -> VIOLACAO"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"S": "{e1,e2,e3}", "S1": "{e1}", "S2": "{e2}"},
                        "note": "Temos 3 entidades na superclasse: e1 está em S1, e2 está em S2, e3 está apenas na superclasse.",
                        "cells": [
                            {"idx": 0, "addr": "S", "label": "Superclasse", "val": "{e1, e2, e3}", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "S1∪S2", "label": "União Sub", "val": "{e1, e2}", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "SOBRA", "label": "S - (S1∪S2)", "val": "{e3}", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"linha": "Simples (Parcial)", "status": "OK"},
                        "note": "Com linha simples (Parcial), S1 ∪ S2 ⊆ S é válido: e3 existe legitimamente sem subclasse.",
                        "cells": [
                            {"idx": 0, "addr": "REGRA", "label": "Parcial", "val": "S1∪S2 ⊆ S", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "e3", "label": "Status e3", "val": "ACEITO", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "POO", "label": "Equiv.", "val": "Classe concreta", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"linha": "Dupla (Total)", "status": "ERRO"},
                        "note": "Com linha dupla (Total), exige-se S1 ∪ S2 = S: e3 sem subclasse viola a restrição de completude!",
                        "cells": [
                            {"idx": 0, "addr": "REGRA", "label": "Total", "val": "S1∪S2 = S", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "e3", "label": "Status e3", "val": "REJEITADO", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "POO", "label": "Equiv.", "val": "abstract class", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-3-5",
        "num": "3.5",
        "title": "Modelagem de Categorias (Tipos União) e Herança Múltipla",
        "pdfRef": "Elmasri Cap. 8 (8.4-8.5, pp. 189-194)",
        "summary": "Aprenda a modelar hierarquias onde uma subclasse tem múltiplas superclasses diferentes: herança múltipla (lattice) versus categoria/tipo união (código 'U').",
        "conceptHtml": (
            "<p>Nos tópicos anteriores, cada subclasse possuía uma única superclasse (árvore). Porém, existem dois cenários no EER em que uma subclasse aponta para <strong>múltiplas superclasses</strong>:</p>"
            "<ul>"
            "<li><strong>Subclasse Compartilhada (Herança Múltipla / Lattice):</strong> Uma subclasse herda atributos e relacionamentos de <strong>TODAS</strong> as suas superclasses simultaneamente (interseção <code>∩</code>). "
            "Ex.: <code>ASSISTENTE_ENGENHARIA</code> é ao mesmo tempo um <code>ALUNO</code> E um <code>FUNCIONARIO</code> (se todas as superclasses tiverem a mesma origem <code>PESSOA</code>, formam um reticulado/<em>lattice</em>).</li>"
            "<li><strong>Categoria ou Tipo União (círculo com letra <code>U</code>):</strong> Uma subclasse representa uma <strong>coleção de entidades provenientes de superclasses distintas</strong> (união <code>∪</code>), "
            "de modo que cada instância da categoria pertence a <strong>APENAS UMA</strong> das superclasses. Exemplo clássico de Elmasri: <code>PROPRIETARIO</code> de veículo pode ser uma <code>PESSOA</code>, um <code>BANCO</code> ou uma <code>EMPRESA</code> — "
            "o proprietário herda os atributos daquela superclasse específica à qual pertence (herança seletiva), e NÃO de todas ao mesmo tempo!</li>"
            "</ul>"
            "<p>Categorias também podem ser <strong>totais</strong> (linha dupla ligando a categoria à união, quando todo elemento de todas as superclasses é proprietário) ou <strong>parciais</strong> (linha simples, quando nem toda pessoa, banco ou empresa possui veículo).</p>"
            "<p><strong>Analogia:</strong> Na <strong>herança múltipla</strong>, um anfíbio é ao mesmo tempo <code>CARRO</code> <strong>E</strong> <code>BARCO</code>. Na <strong>categoria (U)</strong>, um <code>TITULAR_CONTA</code> é <code>PESSOA_FISICA</code> <strong>OU</strong> <code>EMPRESA</code> <strong>OU</strong> <code>ONG</code> — ele nunca é os três juntos.</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Em <strong>POO (Java)</strong>, classes não possuem herança múltipla de estado (apenas de <code>interface</code>s), evitando o problema do diamante; no EER, a herança múltipla (<em>lattice</em>) é aceita conceitualmente. "
            "Já a <strong>categoria (U)</strong> lembra uma <em>tagged union</em> (<code>struct</code> + <code>enum</code> + <code>union</code> em <strong>ATP/C</strong>) ou um tipo polimórfico onde a chave substituta (<em>surrogate key</em>) unifica chaves heterogêneas (CPF vs. CNPJ).</p>"
        ),
        "language": "sql",
        "code": """-- Categoria (Tipo Uniao 'U'): PROPRIETARIO = PESSOA U BANCO U EMPRESA
-- Como as PKs originais sao distintas (cpf vs cnpj vs cod_banco),
-- cria-se uma chave substituta (id_proprietario) na categoria!

CREATE TABLE PROPRIETARIO (
    id_proprietario SERIAL PRIMARY KEY,
    tipo_dono       CHAR(1) NOT NULL CHECK (tipo_dono IN ('P', 'B', 'E'))
);

CREATE TABLE PESSOA (
    cpf             CHAR(11) PRIMARY KEY,
    nome            VARCHAR(100) NOT NULL,
    id_proprietario INT UNIQUE REFERENCES PROPRIETARIO(id_proprietario)
);

CREATE TABLE EMPRESA (
    cnpj            CHAR(14) PRIMARY KEY,
    razao_social    VARCHAR(120) NOT NULL,
    id_proprietario INT UNIQUE REFERENCES PROPRIETARIO(id_proprietario)
);""",
        "logicSteps": [
            "Pergunte: uma mesma instância pertence a TODAS as superclasses (E -> Herança Múltipla / Lattice) ou a APENAS UMA delas (OU -> Categoria / Tipo União 'U')?",
            "Na Categoria ('U'), as superclasses geralmente representam conjuntos de entidades diferentes e com chaves distintas (ex.: CPF em Pessoa, CNPJ em Empresa).",
            "Verifique a completude da categoria: linha simples (Parcial — nem toda Empresa é Proprietária) vs. linha dupla (Total — toda instância das superclasses participa da categoria).",
            "No mapeamento relacional de Categoria com chaves distintas, utilize uma chave substituta (surrogate key) propagada como FK nas superclasses participantes."
        ],
        "pitfall": (
            "Confundir <strong>Herança Múltipla</strong> com <strong>Categoria (U)</strong>! Na herança múltipla, a subclasse representa a <strong>interseção (E)</strong> e herda atributos de todas as superclasses; "
            "na Categoria (U), a subclasse representa a <strong>união (OU)</strong> de tipos distintos e cada instância herda seletivamente apenas da superclasse à qual pertence."
        ),
        "memoryDiagram": {
            "caption": "Comparativo estrutural: Herança Múltipla (Interseção) vs. Categoria / Tipo União (União Seletiva).",
            "cells": [
                {"idx": 0, "addr": "LATTICE", "val": "S1 ∩ S2 (herda de TODAS)", "tag": "Herança Múltipla (E)"},
                {"idx": 1, "addr": "CATEG (U)", "val": "S1 ∪ S2 ∪ S3 (herda de 1)", "tag": "Tipo União (OU)"},
                {"idx": 2, "addr": "PK-CAT", "val": "id_proprietario (surrogate)", "tag": "Unifica CPF, CNPJ, etc."}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-5",
                "tabLabel": "União vs Interseção",
                "badge": "EER • Categoria U",
                "title": "Herança Seletiva na Categoria PROPRIETARIO (U)",
                "desc": "Observe como cada proprietário recebe um id_proprietario único apontando para exatamente uma superclasse.",
                "kind": "1d",
                "codeLines": [
                    "PROPRIETARIO = PESSOA ∪ BANCO ∪ EMPRESA",
                    "prop #101 -> PESSOA(cpf='111')",
                    "prop #102 -> EMPRESA(cnpj='990001')"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"operador": "União (U)", "superclasses": "3"},
                        "note": "As superclasses PESSOA (cpf), BANCO (cod) e EMPRESA (cnpj) possuem chaves incompatíveis entre si.",
                        "cells": [
                            {"idx": 0, "addr": "PESSOA", "label": "PK=cpf", "val": "'111'", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "BANCO", "label": "PK=cod", "val": "'001'", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "EMPRESA", "label": "PK=cnpj", "val": "'990001'", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"prop_101": "PESSOA", "heranca": "seletiva"},
                        "note": "O proprietário #101 vincula-se somente a PESSOA('111'), herdando apenas os atributos de PESSOA.",
                        "cells": [
                            {"idx": 0, "addr": "CAT", "label": "id_prop", "val": "101 ('P')", "active": True, "ptrs": ["PESSOA"]},
                            {"idx": 1, "addr": "PESSOA", "label": "cpf='111'", "val": "id_prop=101", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "EMPRESA", "label": "cnpj", "val": "(sem vínculo)", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"prop_102": "EMPRESA", "heranca": "seletiva"},
                        "note": "O proprietário #102 vincula-se somente a EMPRESA('990001'), permitindo que VEICULO aponte para um único FK id_proprietario.",
                        "cells": [
                            {"idx": 0, "addr": "CAT", "label": "id_prop", "val": "102 ('E')", "active": True, "ptrs": ["EMPRESA"]},
                            {"idx": 1, "addr": "EMPRESA", "label": "cnpj='99'", "val": "id_prop=102", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "VEICULO", "label": "FK_dono", "val": "102", "active": True, "ptrs": ["CAT"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-3-6",
        "num": "3.6",
        "title": "Agregação no Modelo ER/EER",
        "pdfRef": "Machado Cap. 2 (p. 30) & Cap. 6 (pp. 123-159)",
        "summary": "Entenda como a agregação (entidade associativa) resolve a limitação do MER tradicional de não permitir que um relacionamento participe diretamente de outro relacionamento.",
        "conceptHtml": (
            "<p>No Modelo ER básico, relacionamentos ligam apenas entidades — nunca outro relacionamento. Mas e quando o domínio exige registrar algo <strong>sobre um relacionamento inteiro</strong>? "
            "Exemplo clássico: um <code>MEDICO</code> realiza uma <code>CONSULTA</code> para um <code>PACIENTE</code>; em seguida, essa consulta gera uma ou mais <code>RECEITA</code>s ou demanda vários <code>EXAME</code>s.</p>"
            "<p>Se tentássemos ligar <code>EXAME</code> diretamente a <code>CONSULTA</code> como relacionamento comum, o MER puro proibiria ligar uma entidade a um losango. A solução é a <strong>Agregação</strong> "
            "(ou <strong>entidade associativa</strong> na notação de Machado/Heuser): envolvemos o relacionamento (e suas entidades participantes, ou o próprio losango como retângulo ao redor) em um bloco tratado como uma <strong>entidade de nível superior</strong>.</p>"
            "<p><strong>Diferença crítica para relacionamento ternário:</strong> Um relacionamento ternário <code>(Medico, Paciente, Exame)</code> exigiria que cada exame fosse ligado aos três juntos, sem representar que um exame pode ser opcional após a consulta ou que vários exames pertencem à mesma instância de consulta com número próprio.</p>"
            "<p><strong>Analogia:</strong> Um casamento é um relacionamento entre Pessoa A e Pessoa B; depois que existe, esse casamento (como entidade agregada) pode possuir uma <code>CERTIDAO</code> ou gerar um <code>IMOVEL_COMUM</code> — você não associa o imóvel a cada pessoa separadamente, mas ao vínculo em si.</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Em <strong>POO</strong>, quando uma associação N:M tem comportamento e estado próprios (e gera outras associações), promovemo-la a uma <em>classe associativa</em> (ex.: <code>Consulta</code> ou <code>Matricula</code>). "
            "Em <strong>ATP (C)</strong>, você cria uma <code>struct Consulta</code> com seu próprio <code>id_consulta</code> e passa o ponteiro dela para a lista de <code>Exame</code>s.</p>"
        ),
        "language": "sql",
        "code": """-- Agregacao: CONSULTA (Medico <-> Paciente) promovida a entidade associativa
-- para poder se relacionar com EXAME (1:N)

CREATE TABLE MEDICO (
    crm  VARCHAR(15) PRIMARY KEY,
    nome VARCHAR(100) NOT NULL
);

CREATE TABLE PACIENTE (
    cpf  CHAR(11) PRIMARY KEY,
    nome VARCHAR(100) NOT NULL
);

-- Tabela resultante da agregacao (tem PK propria ou composta + data)
CREATE TABLE CONSULTA (
    id_consulta SERIAL PRIMARY KEY,
    crm         VARCHAR(15) NOT NULL REFERENCES MEDICO(crm),
    cpf         CHAR(11)    NOT NULL REFERENCES PACIENTE(cpf),
    data_hora   TIMESTAMP   NOT NULL,
    UNIQUE (crm, cpf, data_hora)
);

-- Agora EXAME pode referenciar diretamente a agregacao CONSULTA!
CREATE TABLE SOLICITACAO_EXAME (
    id_consulta INT REFERENCES CONSULTA(id_consulta) ON DELETE CASCADE,
    cod_exame   INT,
    observacao  VARCHAR(200),
    PRIMARY KEY (id_consulta, cod_exame)
);""",
        "logicSteps": [
            "Identifique quando um relacionamento N:M (ou 1:N) precisa se relacionar com uma terceira entidade ou ser referenciado por outros relacionamentos.",
            "Envolva o relacionamento original com um retângulo (notação de entidade associativa / agregação), conferindo a ele identidade própria.",
            "Ligue a nova entidade (ex.: EXAME) ao retângulo agregado, em vez de criar um relacionamento ternário artificial que distorceria as cardinalidades.",
            "No esquema relacional, a agregação vira uma tabela com PK própria (ou chave composta das entidades internas) referenciada por FK pela tabela externa."
        ],
        "pitfall": (
            "Confundir <strong>Agregação</strong> com <strong>Generalização</strong>! Generalização é uma relação vertical <strong>É-UM (IS-A)</strong> (subclasse/superclasse); "
            "Agregação no EER trata um <strong>relacionamento como uma entidade composta</strong> para que ele possa participar de novos relacionamentos."
        ),
        "memoryDiagram": {
            "caption": "Agregação encapsula (MEDICO — Consulta — PACIENTE) como entidade composta para ligar a EXAME.",
            "cells": [
                {"idx": 0, "addr": "INTERNO", "val": "MEDICO <-> CONSULTA <-> PACIENTE", "tag": "Relacionamento encapsulado"},
                {"idx": 1, "addr": "AGREG.", "val": "[ CONSULTA ] (id_consulta)", "tag": "Entidade Associativa"},
                {"idx": 2, "addr": "EXTERNO", "val": "[ CONSULTA ] 1---N EXAME", "tag": "FK id_consulta em EXAME"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-6",
                "tabLabel": "Agregação ER",
                "badge": "EER • Associativa",
                "title": "De relacionamento N:M a Entidade Associativa",
                "desc": "Acompanhe como a agregação destrava o relacionamento entre CONSULTA e SOLICITACAO_EXAME.",
                "kind": "1d",
                "codeLines": [
                    "MEDICO (N) --- <atende> --- (M) PACIENTE",
                    "AGREGAR <atende> -> Entidade Associativa CONSULTA",
                    "CONSULTA (1) --- <gera> --- (N) EXAME"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"problema": "Losango nao liga a losango", "origem": "MEDICO x PACIENTE"},
                        "note": "No MER puro, o losango <atende> não pode ter uma linha saindo para outro losango <gera>.",
                        "cells": [
                            {"idx": 0, "addr": "ENT", "label": "MEDICO", "val": "crm='123'", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "REL", "label": "<atende>", "val": "N:M", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "ENT", "label": "PACIENTE", "val": "cpf='999'", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"acao": "Encapsular", "nova_entidade": "CONSULTA"},
                        "note": "Desenha-se o retângulo ao redor de <atende>, promovendo-o à entidade associativa CONSULTA com id_consulta.",
                        "cells": [
                            {"idx": 0, "addr": "AGREG", "label": "CONSULTA", "val": "id=501", "active": True, "ptrs": ["MEDICO", "PACIENTE"]},
                            {"idx": 1, "addr": "FK1", "label": "crm", "val": "'123'", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "FK2", "label": "cpf", "val": "'999'", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"ligacao": "1:N", "destino": "EXAME"},
                        "note": "Agora CONSULTA é uma entidade válida e recebe N solicitações de exame via FK id_consulta=501.",
                        "cells": [
                            {"idx": 0, "addr": "AGREG", "label": "CONSULTA", "val": "id=501", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "EXAM1", "label": "Exame #1", "val": "id_cons=501 (Hemog.)", "active": True, "ptrs": ["CONSULTA"]},
                            {"idx": 2, "addr": "EXAM2", "label": "Exame #2", "val": "id_cons=501 (Raio-X)", "active": True, "ptrs": ["CONSULTA"]}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-3-7",
        "num": "3.7",
        "title": "Algoritmo de Mapeamento ER → Relacional: Passos 1–3 (Forte, Fraca, 1:1)",
        "pdfRef": "Elmasri Cap. 9 (9.1, pp. 208-211); Machado Cap. 12 (pp. 233-236)",
        "summary": "Execute sistematicamente os três primeiros passos de Elmasri para converter entidades fortes, entidades fracas e relacionamentos binários 1:1 em tabelas relacionais.",
        "conceptHtml": (
            "<p>O <strong>algoritmo clássico de Elmasri &amp; Navathe (7 passos)</strong> transforma um diagrama conceitual ER em um esquema lógico relacional sem ambiguidades. Os três primeiros passos tratam das estruturas fundamentais:</p>"
            "<ol>"
            "<li><strong>Passo 1 — Entidades Fortes (Regulares):</strong> Crie uma relação <code>R</code> para cada entidade forte, incluindo todos os seus <em>atributos simples</em> e apenas os <em>componentes simples</em> de atributos compostos. Escolha uma chave primária (PK).</li>"
            "<li><strong>Passo 2 — Entidades Fracas:</strong> Crie uma relação <code>R</code> com os atributos simples da entidade fraca e inclua como <strong>chave estrangeira (FK)</strong> a PK da entidade forte proprietária. A <strong>PK da fraca</strong> será a combinação <code>(PK_proprietaria, chave_parcial)</code>.</li>"
            "<li><strong>Passo 3 — Relacionamentos Binários 1:1:</strong> Há três abordagens: "
            "(a) <strong>Chave Estrangeira (preferida):</strong> escolha uma entidade (de preferência a de <em>participação total</em>) para receber a PK da outra como FK + atributos do relacionamento; "
            "(b) <strong>Fusão de relações:</strong> se ambas têm participação total, funda-as em uma única tabela; "
            "(c) <strong>Tabela própria de referência cruzada</strong> (rara, cria tabela extra com duas FKs).</li>"
            "</ol>"
            "<p><strong>Analogia:</strong> Mapear uma entidade fraca é como numerar apartamentos de um prédio: o número <code>'302'</code> sozinho (chave parcial) não identifica nada na cidade; você precisa compor <code>(id_predio, num_apto)</code> para ter um endereço único.</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Em <strong>ATP</strong>, um atributo composto (<code>struct Endereco { rua, cep };</code>) dentro de <code>struct Funcionario</code> é achatado em colunas simples no registro gravado em arquivo binário (Passo 1). "
            "Em <strong>POO</strong>, uma associação bidirecional 1:1 entre objetos tem referências nos dois sentidos na RAM, mas no banco relacional (Passo 3) colocamos a FK em <em>apenas um</em> lado (de preferência o lado obrigatório/total) para evitar redundância e ciclos de atualização.</p>"
        ),
        "language": "sql",
        "code": """-- Passo 1: Entidade Forte (achata atributo composto endereco em rua, cidade, cep)
CREATE TABLE DEPARTAMENTO (
    num_depto INT PRIMARY KEY,
    nome      VARCHAR(60) NOT NULL UNIQUE
);

CREATE TABLE FUNCIONARIO (
    cpf       CHAR(11) PRIMARY KEY,
    nome      VARCHAR(100) NOT NULL,
    end_rua   VARCHAR(100), -- Componente simples do atributo composto
    end_cep   CHAR(8),
    -- Passo 3 (1:1): Gerencia (Departamento tem participacao TOTAL -> FK aqui!)
    -- Colocando em DEPARTAMENTO com UNIQUE garante 1:1 sem NULLs desnecessarios
    cpf_supervisor CHAR(11)
);

ALTER TABLE DEPARTAMENTO
    ADD COLUMN cpf_gerente CHAR(11) NOT NULL UNIQUE
    REFERENCES FUNCIONARIO(cpf);

-- Passo 2: Entidade Fraca DEPENDENTE (depende de FUNCIONARIO)
CREATE TABLE DEPENDENTE (
    cpf_func     CHAR(11)    NOT NULL,
    nome_dep     VARCHAR(80) NOT NULL, -- Chave parcial
    parentesco   VARCHAR(20) NOT NULL,
    PRIMARY KEY (cpf_func, nome_dep),  -- PK composta: FK do dono + chave parcial
    FOREIGN KEY (cpf_func) REFERENCES FUNCIONARIO(cpf) ON DELETE CASCADE
);""",
        "logicSteps": [
            "Passo 1: Para cada entidade forte, gere uma tabela com PK e atributos simples; achate atributos compostos em suas partes atômicas (ignore multivalorados por enquanto).",
            "Passo 2: Para cada entidade fraca, gere uma tabela, importe a PK do dono como FK (NOT NULL) e defina a PK composta = (PK_dono, chave_parcial).",
            "Passo 3 (1:1): Prefira colocar a FK (com restrição UNIQUE) no lado de participação TOTAL para evitar valores NULL; se ambos forem totais, avalie fundir em 1 tabela.",
            "Não esqueça de migrar também os atributos do relacionamento 1:1 junto com a FK escolhida."
        ],
        "pitfall": (
            "Duas armadilhas clássicas de prova: (1) definir apenas a <strong>chave parcial</strong> (<code>nome_dep</code>) como PK da entidade fraca — sem a FK do dono, ela não é única globalmente; "
            "(2) em relacionamento <strong>1:1</strong>, colocar a FK no lado <strong>parcial</strong> em vez do lado <strong>total</strong>, gerando grande quantidade de campos <code>NULL</code>, ou esquecer a restrição <code>UNIQUE</code> na FK (o que transformaria 1:1 em 1:N!)."
        ),
        "memoryDiagram": {
            "caption": "Passos 1–3: Achatamento de compostos, PK composta na fraca e FK+UNIQUE no lado total do 1:1.",
            "cells": [
                {"idx": 0, "addr": "PASSO 1", "val": "ENT_FORTE(PK, simples, comp_a, comp_b)", "tag": "Achata compostos"},
                {"idx": 1, "addr": "PASSO 2", "val": "FRACA(FK_dono, parc) -> PK=(FK,parc)", "tag": "PK composta obrigatória"},
                {"idx": 2, "addr": "PASSO 3", "val": "Lado TOTAL recebe FK UNIQUE", "tag": "1:1 evita NULLs"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-7",
                "tabLabel": "Passos 1-3 ER→Rel",
                "badge": "Mapeamento • 1–3",
                "title": "Conversão passo a passo: Forte, Fraca e 1:1",
                "desc": "Veja as colunas geradas em cada passo do algoritmo de Elmasri.",
                "kind": "1d",
                "codeLines": [
                    "P1: FUNCIONARIO(cpf, nome, {rua, cep}) -> achatar",
                    "P2: DEPENDENTE fraca de FUNC (parcial: nome_dep)",
                    "P3: FUNC (0,1) -- <gerencia> -- (1,1) DEPTO"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"passo": "1", "tabela": "FUNCIONARIO"},
                        "note": "Passo 1: o atributo composto endereco{rua,cep} é decomposto diretamente em colunas simples na tabela FUNCIONARIO.",
                        "cells": [
                            {"idx": 0, "addr": "PK", "label": "cpf", "val": "CHAR(11)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "COL", "label": "nome", "val": "VARCHAR", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "FLAT", "label": "rua, cep", "val": "2 colunas simples", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"passo": "2", "tabela": "DEPENDENTE", "pk": "(cpf_func, nome_dep)"},
                        "note": "Passo 2: DEPENDENTE importa cpf_func como FK e une-o à chave parcial nome_dep para formar sua PK.",
                        "cells": [
                            {"idx": 0, "addr": "PK/FK", "label": "cpf_func", "val": "REF FUNC(cpf)", "active": True, "ptrs": ["FUNCIONARIO"]},
                            {"idx": 1, "addr": "PK", "label": "nome_dep", "val": "chave parcial", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "REGRA", "label": "ON DELETE", "val": "CASCADE", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"passo": "3", "lado_total": "DEPTO", "unique": "Sim"},
                        "note": "Passo 3: Como todo DEPTO tem gerente (participação total 1,1), DEPARTAMENTO recebe cpf_gerente NOT NULL UNIQUE.",
                        "cells": [
                            {"idx": 0, "addr": "PK", "label": "num_depto", "val": "INT", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "FK+UQ", "label": "cpf_gerente", "val": "NOT NULL UNIQUE", "active": True, "ptrs": ["FUNCIONARIO"]},
                            {"idx": 2, "addr": "ATTR", "label": "data_inicio", "val": "DATE (do relac.)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-3-8",
        "num": "3.8",
        "title": "Mapeamento ER → Relacional: Passos 4–7 (1:N, N:M, Multivalorado e N-ário)",
        "pdfRef": "Elmasri Cap. 9 (9.1, pp. 211-214); Machado Cap. 12 (pp. 237-238)",
        "summary": "Complete o algoritmo de Elmasri convertendo relacionamentos 1:N, N:M (tabela associativa), atributos multivalorados e relacionamentos de grau n >= 3.",
        "conceptHtml": (
            "<p>Os passos 4 a 7 de Elmasri completam a tradução de qualquer diagrama ER tradicional para tabelas relacionais:</p>"
            "<ul>"
            "<li><strong>Passo 4 — Relacionamentos Binários 1:N:</strong> Identifique o lado <strong>N</strong> e inclua nele a <strong>PK do lado 1 como FK</strong> (junto com eventuais atributos do relacionamento). <em>Nunca</em> coloque a FK no lado 1, pois isso violaria a atomicidade (1FN) ao tentar guardar múltiplos valores.</li>"
            "<li><strong>Passo 5 — Relacionamentos Binários N:M:</strong> Crie obrigatoriamente uma <strong>nova relação S (tabela associativa / de junção)</strong> contendo as PKs de ambas as entidades participantes como FKs. A <strong>PK de S</strong> é a combinação <code>(FK1, FK2)</code>, somada aos atributos do relacionamento (ex.: <code>horas_trabalhadas</code>).</li>"
            "<li><strong>Passo 6 — Atributos Multivalorados:</strong> Crie uma <strong>nova relação R</strong> com uma coluna para o atributo multivalorado e uma FK para a PK da entidade dona. A <strong>PK de R</strong> é composta por <code>(FK_dono, valor_atributo)</code>.</li>"
            "<li><strong>Passo 7 — Relacionamentos N-ários (grau &gt;= 3):</strong> Crie uma <strong>nova relação S</strong> contendo as PKs de todas as entidades participantes como FKs e os atributos do relacionamento. A PK é normalmente a combinação das FKs participantes (ou subconjunto delas se houver lado com cardinalidade 1).</li>"
            "</ul>"
            "<p><strong>Analogia:</strong> Em 1:N (Departamento e Funcionário), cada funcionário carrega o crachá do seu único departamento (FK no lado N). Em N:M (Funcionário e Projeto), nenhum dos dois carrega uma lista de crachás no bolso; cria-se uma folha de ponto separada (tabela <code>TRABALHA_EM</code>) registrando cada par.</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Em <strong>POO</strong>, um relacionamento 1:N costuma aparecer como uma coleção <code>List&lt;Funcionario&gt;</code> dentro de <code>Departamento</code>, e um atributo multivalorado aparece como <code>List&lt;String&gt; telefones</code> dentro de <code>Cliente</code>. "
            "Na hora de persistir no banco relacional (Passos 4 e 6), essa seta <strong>inverte</strong>: não existem listas dentro de uma coluna — o lado <strong>N</strong> ou a nova tabela <code>CLIENTE_TELEFONE</code> é quem guarda a FK apontando para o dono!</p>"
        ),
        "language": "sql",
        "code": """-- Passo 4 (1:N): DEPARTAMENTO (1) --- (N) FUNCIONARIO -> FK vai para o lado N!
ALTER TABLE FUNCIONARIO
    ADD COLUMN num_depto INT REFERENCES DEPARTAMENTO(num_depto);

-- Passo 5 (N:M): FUNCIONARIO (N) --- <TRABALHA_EM> --- (M) PROJETO -> Nova tabela!
CREATE TABLE PROJETO (
    cod_proj INT PRIMARY KEY,
    titulo   VARCHAR(80) NOT NULL
);

CREATE TABLE TRABALHA_EM (
    cpf_func CHAR(11) NOT NULL REFERENCES FUNCIONARIO(cpf),
    cod_proj INT      NOT NULL REFERENCES PROJETO(cod_proj),
    horas    NUMERIC(5,1) NOT NULL CHECK (horas > 0),
    PRIMARY KEY (cpf_func, cod_proj) -- PK composta das duas FKs
);

-- Passo 6 (Multivalorado): LOCALIZACOES de DEPARTAMENTO -> Nova tabela!
CREATE TABLE DEPTO_LOCALIZACAO (
    num_depto INT         NOT NULL REFERENCES DEPARTAMENTO(num_depto) ON DELETE CASCADE,
    cidade    VARCHAR(60) NOT NULL,
    PRIMARY KEY (num_depto, cidade)
);

-- Passo 7 (Ternario): FORNECEDOR x PECA x PROJETO -> Nova tabela com 3 FKs!
CREATE TABLE FORNECIMENTO (
    id_forn  INT NOT NULL,
    id_peca  INT NOT NULL,
    cod_proj INT NOT NULL,
    qtd      INT NOT NULL CHECK (qtd > 0),
    PRIMARY KEY (id_forn, id_peca, cod_proj)
);""",
        "logicSteps": [
            "Passo 4 (1:N): Coloque a chave estrangeira SEMPRE na tabela do lado N (lado 'muitos'), nunca no lado 1.",
            "Passo 5 (N:M): Crie uma terceira tabela com as duas FKs compondo a PK + atributos do relacionamento.",
            "Passo 6 (Multivalorado): Crie uma tabela separada com (FK_entidade, valor_multivalorado) como PK composta; se o multivalorado for composto, seus subatributos viram colunas nessa nova tabela.",
            "Passo 7 (N-ário): Crie uma tabela de relacionamento com todas as n FKs participantes; atenção se alguma entidade tiver cardinalidade máxima 1 no N-ário (ela pode sair da PK mantendo a FK)."
        ],
        "pitfall": (
            "O erro mais frequente em provas de banco de dados: inverter o Passo 4 e colocar a FK no lado <strong>1</strong> (ex.: colocar <code>cpf_func</code> dentro de <code>DEPARTAMENTO</code>), "
            "ou tentar armazenar vários telefones separados por vírgula em uma única coluna <code>VARCHAR</code> em vez de criar a tabela do Passo 6 (o que viola diretamente a 1FN!)."
        ),
        "memoryDiagram": {
            "caption": "Passos 4–7: FK migra para o lado N; N:M, Multivalorado e N-ário exigem novas tabelas.",
            "cells": [
                {"idx": 0, "addr": "1:N (P4)", "val": "Lado_N(..., FK_Lado_1)", "tag": "Sem tabela extra"},
                {"idx": 1, "addr": "N:M (P5)", "val": "ASSOC(PK=(FK1,FK2), attrs)", "tag": "Nova tabela obrigatória"},
                {"idx": 2, "addr": "MULT (P6)", "val": "ENT_MULT(PK=(FK, val))", "tag": "Nova tabela (garante 1FN)"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-8",
                "tabLabel": "Passos 4-7 ER→Rel",
                "badge": "Mapeamento • 4–7",
                "title": "Regra de destino das FKs em 1:N, N:M e Multivalorado",
                "desc": "Observe exatamente quantas tabelas são criadas e onde ficam as chaves primárias e estrangeiras.",
                "kind": "1d",
                "codeLines": [
                    "P4: DEPTO (1) --- (N) FUNC -> FK num_depto em FUNC",
                    "P5: FUNC (N) --- (M) PROJ  -> TRABALHA_EM(cpf,cod)",
                    "P6: DEPTO.locais{} (mult.) -> DEPTO_LOC(num, local)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"regra": "Passo 4 (1:N)", "novas_tabelas": "0"},
                        "note": "No 1:N, não se cria tabela nova: o lado N (FUNCIONARIO) recebe num_depto como FK.",
                        "cells": [
                            {"idx": 0, "addr": "1", "label": "DEPTO", "val": "PK: num_depto", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "N", "label": "FUNCIONARIO", "val": "PK: cpf | FK: num_depto", "active": True, "ptrs": ["DEPTO"]},
                            {"idx": 2, "addr": "EXTRA", "label": "Tabelas extras", "val": "0", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"regra": "Passo 5 (N:M)", "novas_tabelas": "1"},
                        "note": "No N:M, cria-se a tabela associativa TRABALHA_EM com PK composta (cpf_func, cod_proj) e atributo horas.",
                        "cells": [
                            {"idx": 0, "addr": "ASSOC", "label": "TRABALHA_EM", "val": "PK(cpf_func, cod_proj)", "active": True, "ptrs": ["FUNC", "PROJ"]},
                            {"idx": 1, "addr": "ATTR", "label": "horas", "val": "NUMERIC(5,1)", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "EXTRA", "label": "Tabelas extras", "val": "+1", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"regra": "Passo 6 (Mult.)", "novas_tabelas": "1"},
                        "note": "O atributo multivalorado locais{} origina DEPTO_LOC com PK composta (num_depto, local).",
                        "cells": [
                            {"idx": 0, "addr": "MULT", "label": "DEPTO_LOC", "val": "PK(num_depto, local)", "active": True, "ptrs": ["DEPTO"]},
                            {"idx": 1, "addr": "1FN", "label": "Benefício", "val": "1 valor por linha", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "EXTRA", "label": "Tabelas extras", "val": "+1", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-3-9",
        "num": "3.9",
        "title": "Mapeamento EER → Relacional (4 Estratégias e Categorias)",
        "pdfRef": "Elmasri Cap. 9 (9.2, pp. 214-217); Machado Cap. 12 (Regra 8, pp. 239-240)",
        "summary": "Domine o Passo 8 de Elmasri (as 4 opções clássicas 8A, 8B, 8C e 8D para mapear especialização/generalização) e o Passo 9 para mapear categorias (tipos união).",
        "conceptHtml": (
            "<p>Como tabelas relacionais não possuem herança nativa como linguagens OO, o <strong>Passo 8 de Elmasri</strong> define <strong>4 estratégias alternativas</strong> para traduzir uma hierarquia superclasse/subclasses {S₁, S₂, ..., Sₘ} de superclasse C (com chave PK):</p>"
            "<ol>"
            "<li><strong>Opção 8A — Múltiplas relações (Superclasse + Subclasses):</strong> Cria 1 tabela para C(PK, comuns) e 1 tabela para cada Sᵢ(PK, específicos_i), onde PK de Sᵢ também é FK referenciando C. <em>Funciona para qualquer combinação</em> (Total/Parcial, Disjunta/Sobreposta), exigindo JOIN para reconstruir a entidade completa.</li>"
            "<li><strong>Opção 8B — Múltiplas relações apenas para as Subclasses:</strong> Elimina a tabela de C e replica os atributos da superclasse em cada tabela Sᵢ. Recomendada <strong>apenas</strong> quando a especialização é <strong>Total e Disjunta</strong> (pois se fosse Parcial perderia entidades que só existem em C, e se fosse Sobreposta duplicaria dados comuns).</li>"
            "<li><strong>Opção 8C — Relação única com um atributo tipo (discriminador):</strong> Cria uma única tabela gigante L(PK, comuns, específicos_1, ..., específicos_m, Tipo). Funciona apenas para especialização <strong>Disjunta</strong> (muitos NULLs se houver muitos atributos específicos).</li>"
            "<li><strong>Opção 8D — Relação única com múltiplos atributos booleanos (flags):</strong> Cria uma única tabela L com uma coluna booleana <code>eh_Sᵢ</code> para cada subclasse. Ideal para especialização <strong>Sobreposta</strong> com poucos atributos específicos.</li>"
            "</ol>"
            "<p>Já o <strong>Passo 9 (Categorias / União 'U')</strong> cria uma tabela para a categoria com uma <strong>chave substituta (surrogate key)</strong> quando as superclasses têm PKs diferentes, e propaga essa chave como FK nas superclasses.</p>"
            "<p><strong>Analogia:</strong> Na 8A, você guarda os dados gerais em uma pasta central e os papéis específicos em pastas anexas; na 8B, cada setor tem sua ficha completa independente; na 8C/8D, todo mundo preenche um único formulário enorme deixando em branco os quadros que não se aplicam.</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Frameworks ORM em <strong>POO (JPA/Hibernate)</strong> implementam exatamente essas opções: 8A = <code>JOINED</code>, 8B = <code>TABLE_PER_CLASS</code> e 8C = <code>SINGLE_TABLE</code>! Em <strong>ATP (C)</strong>, a opção 8C equivale a uma grande <code>struct</code> contendo uma <code>union</code> interna e um campo <code>int tipo</code> para interpretar quais campos são válidos.</p>"
        ),
        "language": "sql",
        "code": """-- Comparativo pratico das 4 Estrategias do Passo 8 de Elmasri
-- Cenario: CONTA(num, saldo) -> CORRENTE(limite), POUPANCA(rendimento)

-- 8A (JOINED - universal: funciona para Total/Parcial e d/o)
CREATE TABLE CONTA_8A (num INT PRIMARY KEY, saldo NUMERIC(12,2));
CREATE TABLE CORRENTE_8A (
    num INT PRIMARY KEY REFERENCES CONTA_8A(num) ON DELETE CASCADE,
    limite NUMERIC(10,2) NOT NULL
);

-- 8B (TABLE_PER_CLASS - exige Total + Disjunta!)
CREATE TABLE CORRENTE_8B (num INT PRIMARY KEY, saldo NUMERIC(12,2), limite NUMERIC(10,2));
CREATE TABLE POUPANCA_8B (num INT PRIMARY KEY, saldo NUMERIC(12,2), rendimento NUMERIC(5,2));

-- 8C (SINGLE_TABLE Disjunta - 1 coluna discriminadora 'tipo')
CREATE TABLE CONTA_8C (
    num INT PRIMARY KEY, saldo NUMERIC(12,2),
    tipo CHAR(1) NOT NULL CHECK (tipo IN ('C','P')),
    limite NUMERIC(10,2), rendimento NUMERIC(5,2)
);

-- 8D (SINGLE_TABLE Sobreposta - flags booleanas)
CREATE TABLE PESSOA_8D (
    cpf CHAR(11) PRIMARY KEY, nome VARCHAR(100),
    eh_aluno BOOLEAN DEFAULT FALSE, ra VARCHAR(20),
    eh_prof  BOOLEAN DEFAULT FALSE, titulacao VARCHAR(30)
);""",
        "logicSteps": [
            "Escolha 8A (m+1 tabelas) como opção segura e normalizada sempre que houver dúvida ou restrição Parcial/Sobreposta.",
            "Só escolha 8B (m tabelas sem superclasse) se a especialização for estritamente Total e Disjunta; caso contrário haverá perda de dados ou redundância.",
            "Escolha 8C (tabela única + discriminador) apenas para especializações Disjuntas quando quiser evitar JOINs e tolerar valores NULL.",
            "Escolha 8D (tabela única + flags booleanas) para especializações Sobrepostas com poucos atributos específicos."
        ],
        "pitfall": (
            "Marcar que a estratégia <strong>8B (tabelas apenas para subclasses)</strong> funciona para especialização <strong>Parcial</strong> ou <strong>Sobreposta</strong>! "
            "Se for Parcial, uma entidade que não pertence a nenhuma subclasse não tem onde ser gravada; se for Sobreposta, os atributos da superclasse ficam duplicados em duas tabelas gerando anomalia de atualização."
        ),
        "memoryDiagram": {
            "caption": "Resumo das 4 estratégias (Passo 8 de Elmasri): número de tabelas e restrições suportadas.",
            "cells": [
                {"idx": 0, "addr": "8A (m+1)", "val": "Super + m Subs (PK=FK)", "tag": "Universal (d/o, Total/Parcial)"},
                {"idx": 1, "addr": "8B (m)", "val": "Só m Subs (sem Super)", "tag": "Somente Total + Disjunta"},
                {"idx": 2, "addr": "8C/8D (1)", "val": "1 Tabela (tipo ou flags)", "tag": "8C: Disjunta | 8D: Sobreposta"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-9",
                "tabLabel": "8A vs 8B vs 8C/8D",
                "badge": "Mapeamento • EER",
                "title": "Seleção da estratégia ótima no Passo 8 de Elmasri",
                "desc": "Veja como a restrição do diagrama EER determina qual estratégia de tabelas SQL é válida.",
                "kind": "1d",
                "codeLines": [
                    "EER 1: Parcial + Disjunta  -> 8A ou 8C (8B falha!)",
                    "EER 2: Total   + Disjunta  -> 8A, 8B ou 8C validas",
                    "EER 3: Parcial + Sobreposta -> 8A ou 8D (8C falha!)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"cenario": "Parcial+d", "valida": "8A, 8C", "invalida": "8B"},
                        "note": "Como é Parcial, há ocorrências só na superclasse: 8B perderia essas linhas por não ter tabela da superclasse.",
                        "cells": [
                            {"idx": 0, "addr": "8A", "label": "m+1 tabs", "val": "VALIDA", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "8B", "label": "m tabs", "val": "INVALIDA", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "8C", "label": "1 tab+tipo", "val": "VALIDA (tipo NULL)", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"cenario": "Total+d", "valida": "8A, 8B, 8C"},
                        "note": "Em Total + Disjunta, toda entidade vai para exatamente 1 subclasse: até 8B funciona sem duplicação nem perda!",
                        "cells": [
                            {"idx": 0, "addr": "8A", "label": "m+1 tabs", "val": "VALIDA (+JOIN)", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "8B", "label": "m tabs", "val": "VALIDA (sem perda)", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "8C", "label": "1 tab+tipo", "val": "VALIDA (NOT NULL)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"cenario": "Parcial+o", "valida": "8A, 8D", "invalida": "8B, 8C"},
                        "note": "Em Sobreposta, um único discriminador escalar (8C) não consegue marcar dois papéis; usa-se 8A ou 8D (flags).",
                        "cells": [
                            {"idx": 0, "addr": "8A", "label": "m+1 tabs", "val": "VALIDA (ideal)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "8C", "label": "1 discrimin.", "val": "INVALIDA", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "8D", "label": "flags bool", "val": "VALIDA", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-3-10",
        "num": "3.10",
        "title": "Anomalias de Atualização e Diretrizes Informais de Projeto",
        "pdfRef": "Elmasri Cap. 15 (15.1, pp. 357-364); Machado Cap. 8 (pp. 178-180)",
        "summary": "Identifique os quatro problemas causados por tabelas mal projetadas (redundância, anomalias de inserção, exclusão e modificação) e as quatro diretrizes informais de qualidade.",
        "conceptHtml": (
            "<p>Um esquema relacional pode estar sintaticamente válido em SQL e ainda assim ser péssimo do ponto de vista lógico. Quando misturamos conceitos independentes na mesma tabela — por exemplo, "
            "<code>FUNC_DEPTO(cpf, nome_func, num_depto, nome_depto, cpf_gerente)</code> — surgem <strong>redundância de dados</strong> e três <strong>anomalias de atualização</strong>:</p>"
            "<ul>"
            "<li><strong>Anomalia de Inserção:</strong> Não conseguimos cadastrar um novo departamento sem inventar um funcionário fictício (ou deixar a PK <code>cpf</code> nula, o que é proibido pela integridade de entidade).</li>"
            "<li><strong>Anomalia de Exclusão (Remoção):</strong> Se demitirmos o único funcionário alocado no departamento <code>'Pesquisa'</code>, perdemos acidentalmente todos os dados do próprio departamento!</li>"
            "<li><strong>Anomalia de Modificação (Alteração):</strong> Se o departamento <code>5</code> trocar de nome ou de gerente, precisaremos atualizar <em>todas</em> as N linhas de funcionários daquele departamento; se falharmos em uma linha, o banco fica <strong>inconsistente</strong>.</li>"
            "</ul>"
            "<p>Elmasri resume quatro <strong>diretrizes informais</strong>: (1) cada tupla deve representar apenas <em>um</em> conceito (semântica clara); (2) evitar redundância e anomalias; "
            "(3) minimizar valores <code>NULL</code> nas tuplas; e (4) evitar geração de <strong>tuplas espúrias</strong> ao fazer <code>JOIN</code> (decomposição sem perda).</p>"
            "<p><strong>Analogia:</strong> Misturar dados do Departamento dentro da tabela Funcionário é como escrever o endereço completo da prefeitura em cada carnê de IPTU impresso à mão: se a prefeitura mudar de rua, você teria que rasurar milhares de folhas, e se ninguém pagar IPTU de um bairro novo, a rua nem existiria no cadastro.</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Em <strong>ATP (C)</strong>, você aprende que duplicar uma mesma string ou saldo em dois registros diferentes cria bugs difíceis de sincronizar; em <strong>POO</strong>, esse princípio chama-se <em>Single Responsibility Principle (SRP)</em> e <em>Don't Repeat Yourself (DRY)</em>. "
            "Na teoria relacional, o processo formal equivalente ao SRP para eliminar redundâncias e anomalias chama-se <strong>Normalização</strong>.</p>"
        ),
        "language": "sql",
        "code": """-- MAU PROJETO: mistura FUNCIONARIO e DEPARTAMENTO na mesma tabela!
CREATE TABLE FUNC_DEPTO_RUIM (
    cpf         CHAR(11) PRIMARY KEY,
    nome_func   VARCHAR(80) NOT NULL,
    num_depto   INT NOT NULL,
    nome_depto  VARCHAR(60) NOT NULL, -- Repetido em todo funcionario do depto!
    cpf_gerente CHAR(11) NOT NULL     -- Repetido em todo funcionario do depto!
);

-- Anomalia de Insercao: falha porque cpf (PK) nao pode ser NULL!
-- INSERT INTO FUNC_DEPTO_RUIM (cpf, nome_func, num_depto, nome_depto, cpf_gerente)
-- VALUES (NULL, NULL, 99, 'Inovacao', '12345678900'); -- ERRO PK!

-- BOM PROJETO: cada entidade em sua tabela (1 conceito por relacao)
CREATE TABLE DEPTO_BOM (
    num_depto   INT PRIMARY KEY,
    nome_depto  VARCHAR(60) NOT NULL,
    cpf_gerente CHAR(11) NOT NULL
);

CREATE TABLE FUNC_BOM (
    cpf       CHAR(11) PRIMARY KEY,
    nome_func VARCHAR(80) NOT NULL,
    num_depto INT NOT NULL REFERENCES DEPTO_BOM(num_depto)
);""",
        "logicSteps": [
            "Diretriz 1 (Semântica clara): Não misture atributos de entidades diferentes (ex.: Funcionário + Departamento) nem de relacionamentos distintos na mesma tabela.",
            "Verifique Anomalia de Inserção: consigo cadastrar a entidade secundária sem depender da primária?",
            "Verifique Anomalia de Exclusão: se eu apagar a última linha da entidade primária, os dados da secundária desaparecem?",
            "Verifique Anomalia de Modificação + NULLs + Junção sem Perda: atualizar um fato único exige tocar em quantas linhas? A tabela gera muitos NULLs?"
        ],
        "pitfall": (
            "Achar que decompor tabelas de qualquer jeito sempre resolve o problema: uma decomposição mal escolhida (que não preserva chave ou atributo determinante) "
            "pode criar <strong>tuplas espúrias</strong> (linhas falsas inventadas no <code>NATURAL JOIN</code>), violando a Diretriz 4!"
        ),
        "memoryDiagram": {
            "caption": "As 3 anomalias clássicas decorrentes de misturar dois conceitos na tabela FUNC_DEPTO.",
            "cells": [
                {"idx": 0, "addr": "INSERCAO", "val": "Depto novo sem func -> PK NULL!", "tag": "Bloqueado pela PK"},
                {"idx": 1, "addr": "EXCLUSAO", "val": "Demite último func -> perde Depto", "tag": "Perda acidental"},
                {"idx": 2, "addr": "ALTERACAO", "val": "Troca nome depto -> N updates", "tag": "Risco de inconsistência"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-10",
                "tabLabel": "Anomalias na Prática",
                "badge": "Normalização • Base",
                "title": "Simulando as 3 anomalias em FUNC_DEPTO_RUIM",
                "desc": "Veja como uma única tabela não normalizada quebra inserção, alteração e exclusão.",
                "kind": "1d",
                "codeLines": [
                    "INSERT (NULL, NULL, 4, 'TI', '888') -> FALHA PK",
                    "UPDATE nome_depto='Dados' WHERE num=1 -> 50 linhas!",
                    "DELETE FROM FUNC_DEPTO WHERE cpf='333' -> Depto 2 some"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"anomalia": "Inserção", "causa": "cpf PK NOT NULL"},
                        "note": "Não existe departamento 4 sem pelo menos 1 funcionário cadastrado, pois a PK da tabela é cpf.",
                        "cells": [
                            {"idx": 0, "addr": "PK", "label": "cpf", "val": "NULL (PROIBIDO)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "DEP", "label": "num_depto", "val": "4", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "RES", "label": "Status", "val": "ERRO INTEGRIDADE", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"anomalia": "Modificação", "custo": "O(N) linhas"},
                        "note": "O nome do departamento 1 está repetido em 50 funcionários: se apenas 49 atualizarem, há dois nomes para o mesmo código!",
                        "cells": [
                            {"idx": 0, "addr": "L1", "label": "depto 1", "val": "'Dados'", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "L2", "label": "depto 1", "val": "'Dados'", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "L50", "label": "depto 1", "val": "'TI' (INCONSIST.)", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"anomalia": "Exclusão", "efeito": "Perda de dados"},
                        "note": "Ao excluir o único funcionário do depto 2 (cpf='333'), o registro inteiro do departamento 2 evapora do banco.",
                        "cells": [
                            {"idx": 0, "addr": "ANTES", "label": "Depto 2", "val": "1 linha (cpf 333)", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "ACAO", "label": "DELETE", "val": "cpf = '333'", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "DEPOIS", "label": "Depto 2", "val": "APAGADO!", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-3-11",
        "num": "3.11",
        "title": "Dependências Funcionais (X → Y) e Axiomas de Armstrong",
        "pdfRef": "Elmasri Cap. 15 (15.2, pp. 365-366) & Cap. 16 (16.1, pp. 384-387)",
        "summary": "Formalize o conceito matemático de Dependência Funcional (X → Y), calcule o fecho de atributos X+ e aplique as regras de inferência de Armstrong para descobrir chaves candidatas.",
        "conceptHtml": (
            "<p>A <strong>Dependência Funcional (DF)</strong> é a ferramenta matemática central da normalização. Dizemos que um conjunto de atributos <code>X</code> <strong>determina funcionalmente</strong> <code>Y</code> "
            "(escrito <code>X → Y</code>) em uma relação <code>R</code> se, para quaisquer duas tuplas <code>t₁</code> e <code>t₂</code> válidas em <code>R</code>, sempre que <code>t₁[X] = t₂[X]</code>, "
            "tem-se obrigatoriamente <code>t₁[Y] = t₂[Y]</code>. Atenção: uma DF é uma restrição da <em>semântica do negócio</em> (intensão), nunca pode ser provada apenas olhando uma foto temporária de dados (extensão)!</p>"
            "<p>A partir de um conjunto de DFs <code>F</code>, todas as outras DFs implícitas podem ser deduzidas usando os <strong>3 Axiomas de Armstrong</strong> (corretos e completos):</p>"
            "<ul>"
            "<li><strong>IR1 — Reflexividade:</strong> Se <code>Y ⊆ X</code>, então <code>X → Y</code> (DF trivial).</li>"
            "<li><strong>IR2 — Aumentação (Acréscimo):</strong> Se <code>X → Y</code>, então <code>XZ → YZ</code>.</li>"
            "<li><strong>IR3 — Transitividade:</strong> Se <code>X → Y</code> e <code>Y → Z</code>, então <code>X → Z</code>.</li>"
            "</ul>"
            "<p>Deles derivam-se regras práticas: <strong>União</strong> (<code>X→Y, X→Z ⇒ X→YZ</code>), <strong>Decomposição</strong> (<code>X→YZ ⇒ X→Y, X→Z</code>) e <strong>Pseudotransitividade</strong>. "
            "Para achar chaves candidatas, calculamos o <strong>fecho de atributos X⁺</strong>: começamos com <code>X⁺ = X</code> e adicionamos repetidamente o lado direito de toda DF cujo lado esquerdo já esteja contido em <code>X⁺</code>. "
            "Se <code>X⁺</code> contiver todos os atributos de <code>R</code>, <code>X</code> é <strong>superchave</strong>; se nenhum subconjunto próprio de <code>X</code> for superchave, <code>X</code> é <strong>chave candidata</strong>.</p>"
            "<p><strong>Analogia:</strong> Uma DF funciona exatamente como uma função matemática determinística <code>y = f(x)</code>: dada uma mesma entrada (CPF), existe uma única saída possível (Nome). Se duas pessoas tiverem o mesmo CEP, o Bairro é o mesmo (<code>CEP → Bairro</code>), mas o inverso não vale (<code>Bairro ↛ CEP</code>).</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Em <strong>ATP/ED</strong>, uma dependência funcional <code>X → Y</code> se comporta como um dicionário ou tabela Hash <code>map[X] = Y</code>: para cada chave <code>X</code> só existe um valor associado <code>Y</code>. "
            "Calcular o fecho <code>X⁺</code> é exatamente um algoritmo de alcance (BFS/ponto fixo) sobre um grafo direcionado onde vértices são conjuntos de atributos e arestas são as DFs.</p>"
        ),
        "language": "sql",
        "code": """-- Em SQL, toda chave candidata X (X+ = todos atributos) vira PK ou UNIQUE,
-- e toda DF nao-chave X -> Y em tabela separada garante integridade!
-- Exemplo: R(A, B, C, D) com F = { A -> B, B -> C, A -> D }
-- Calculo do fecho A+:
--   Inicial: {A}
--   Usa A -> B: {A, B}
--   Usa B -> C: {A, B, C}
--   Usa A -> D: {A, B, C, D} = todos atributos! Logo A e chave candidata.

CREATE TABLE TABELA_R_DECOMPOSTA_BC (
    B INT PRIMARY KEY,       -- Determinante de B -> C
    C VARCHAR(50) NOT NULL
);

CREATE TABLE TABELA_R_PRINCIPAL (
    A INT PRIMARY KEY,       -- Determinante de A -> B, D (Chave Candidata)
    B INT NOT NULL REFERENCES TABELA_R_DECOMPOSTA_BC(B),
    D DATE NOT NULL
);""",
        "logicSteps": [
            "Leia as DFs como 'conhecendo X, descubro exatamente um único valor para Y' (X é o determinante, Y é o determinado).",
            "Nunca conclua que X → Y olhando apenas 3 linhas de exemplo; dados de teste podem coincidir por acaso (extensão não prova DF).",
            "Use o algoritmo do fecho X⁺ para testar superchaves: comece com X e vá acumulando lados direitos enquanto o lado esquerdo estiver em X⁺.",
            "Classifique atributos que NUNCA aparecem do lado direito de nenhuma DF não-trivial: eles pertencem obrigatoriamente a TODA chave candidata!"
        ],
        "pitfall": (
            "Aplicar decomposição no lado <strong>esquerdo</strong> da seta! De <code>AB → C</code> <strong>NÃO</strong> se pode deduzir <code>A → C</code> nem <code>B → C</code>! "
            "A decomposição só é válida no lado <strong>direito</strong> (<code>X → YZ ⇒ X → Y</code> e <code>X → Z</code>)."
        ),
        "memoryDiagram": {
            "caption": "Axiomas de Armstrong e algoritmo iterativo do Fecho X+ para descoberta de chaves.",
            "cells": [
                {"idx": 0, "addr": "IR1..IR3", "val": "Reflexiva | Aumentação | Transitiva", "tag": "Axiomas de Armstrong"},
                {"idx": 1, "addr": "DERIV.", "val": "União + Decomp. (só lado dir.!)", "tag": "Regras auxiliares"},
                {"idx": 2, "addr": "FECHO X+", "val": "X+ = R => X é Superchave", "tag": "Mínimo => Chave Candidata"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-11",
                "tabLabel": "Fecho X+ (Chaves)",
                "badge": "DFs • Armstrong",
                "title": "Cálculo passo a passo do fecho AB⁺",
                "desc": "Dado R(A,B,C,D,E) e F = {AB→C, C→D, D→E}, acompanhe como AB⁺ cresce até cobrir todo R.",
                "kind": "1d",
                "codeLines": [
                    "Inicio: X+ = {A, B}",
                    "Aplica AB -> C: X+ = {A, B, C}",
                    "Aplica C -> D e D -> E: X+ = {A, B, C, D, E}"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"X": "AB", "X+": "{A, B}", "alvo": "R={A,B,C,D,E}"},
                        "note": "Inicia o fecho com os próprios atributos candidatos A e B (Reflexividade).",
                        "cells": [
                            {"idx": 0, "addr": "FECHO", "label": "X+", "val": "{A, B}", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "DFs", "label": "Testando", "val": "AB -> C", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "STATUS", "label": "Superchave?", "val": "Ainda não", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"DF": "AB -> C", "X+": "{A, B, C}"},
                        "note": "Como {A,B} ⊆ X+, adicionamos C ao fecho: agora X+ = {A, B, C}.",
                        "cells": [
                            {"idx": 0, "addr": "FECHO", "label": "X+", "val": "{A, B, C}", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "DFs", "label": "Aplicada", "val": "AB -> C", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "STATUS", "label": "Superchave?", "val": "Falta D, E", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"DF": "C->D, D->E", "X+": "{A,B,C,D,E}"},
                        "note": "Por transitividade (C→D e D→E), D e E entram em X+. X+ = R e nem A+ nem B+ geram R: AB é Chave Candidata!",
                        "cells": [
                            {"idx": 0, "addr": "FECHO", "label": "X+", "val": "{A, B, C, D, E}", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "DFs", "label": "Aplicadas", "val": "C->D, D->E", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "STATUS", "label": "Resultado", "val": "AB = CHAVE CAND.", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-3-12",
        "num": "3.12",
        "title": "Primeira Forma Normal (1FN): Atomicidade e Grupos Repetitivos",
        "pdfRef": "Elmasri Cap. 15 (15.3, pp. 366-369); Machado Cap. 8 (pp. 180-185)",
        "summary": "Aplique a 1ª Forma Normal (1FN), eliminando atributos multivalorados, atributos compostos e tabelas aninhadas para garantir que cada célula guarde apenas um valor atômico.",
        "conceptHtml": (
            "<p>A <strong>Primeira Forma Normal (1FN)</strong> faz parte da própria definição formal do modelo relacional de Codd: "
            "uma relação está na <strong>1FN</strong> se e somente se o domínio de cada atributo contém apenas <strong>valores atômicos (indivisíveis)</strong> "
            "e o valor de cada atributo em uma tupla é <strong>único</strong> (não há conjuntos, listas, arrays, sub-tabelas ou grupos repetitivos dentro de uma célula).</p>"
            "<p>Na prática (especialmente em Machado e Elmasri), violam a 1FN três situações comuns:</p>"
            "<ol>"
            "<li><strong>Atributo multivalorado:</strong> ex. coluna <code>telefones = '11-9999, 11-8888'</code> ou colunas numeradas <code>tel1, tel2, tel3</code> (grupo repetitivo fixo).</li>"
            "<li><strong>Relação aninhada (tabela dentro de tabela):</strong> ex. um pedido contendo uma sub-lista de <code>itens(cod_prod, qtd)</code> dentro da mesma linha.</li>"
            "<li><strong>Atributo composto não decomposto</strong> quando o sistema precisa consultar suas partes separadamente (ex.: <code>endereco</code> completo vs. <code>rua, numero, cep</code>).</li>"
            "</ol>"
            "<p><strong>Como colocar na 1FN:</strong> Remova o grupo repetitivo/multivalorado para uma <strong>nova tabela</strong> (com a PK da tabela original como FK + a chave do item repetido formando uma PK composta) "
            "e achate os atributos compostos em colunas atômicas.</p>"
            "<p><strong>Analogia:</strong> Uma planilha na 1FN nunca tem células mescladas nem vários telefones empilhados dentro da mesma caixinha separados por vírgula; cada linha representa uma única ocorrência bem definida.</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Em <strong>ATP (C)</strong>, uma <code>struct Pedido { int id; Item itens[10]; }</code> armazena um vetor aninhado (grupo repetitivo) dentro da própria struct; "
            "em <strong>POO</strong>, uma classe tem um campo <code>List&lt;String&gt; telefones</code>. Para gravar isso em um banco relacional na <strong>1FN</strong>, é proibido colocar arrays/listas na linha — quebramos o vetor em uma tabela filha <code>ITEM_PEDIDO</code> ou <code>CLIENTE_TELEFONE</code>.</p>"
        ),
        "language": "sql",
        "code": """-- ANTES (0FN - NAO normalizada: grupo repetitivo / multivalorado)
-- PEDIDO_0FN(id_pedido, data, cpf_cli, itens[{cod_prod, nome_prod, qtd}])

-- DEPOIS (1FN): cada celula e atomica; grupo repetitivo vira tabela filha!
CREATE TABLE PEDIDO_1FN (
    id_pedido INT      PRIMARY KEY,
    data_ped  DATE     NOT NULL,
    cpf_cli   CHAR(11) NOT NULL
);

CREATE TABLE ITEM_PEDIDO_1FN (
    id_pedido INT          NOT NULL REFERENCES PEDIDO_1FN(id_pedido),
    cod_prod  INT          NOT NULL,
    nome_prod VARCHAR(80)  NOT NULL, -- Atencao: ainda ha dep. parcial aqui (2FN!)
    qtd       INT          NOT NULL CHECK (qtd > 0),
    PRIMARY KEY (id_pedido, cod_prod)
);""",
        "logicSteps": [
            "Inspecione cada coluna da relação: há listas separadas por vírgula, JSON/arrays relacionais, sub-tabelas ou colunas numeradas (tel1, tel2, tel3)?",
            "Separe o grupo repetitivo em uma nova tabela, levando a PK da tabela pai como FK.",
            "Defina a PK da nova tabela combinando a FK do pai com o identificador interno do item repetido (ex.: (id_pedido, cod_prod)).",
            "Achate atributos compostos (ex.: endereco -> logradouro, cidade, uf, cep) caso sejam manipulados individualmente."
        ],
        "pitfall": (
            "Achar que dividir um campo <code>telefones</code> em três colunas fixas (<code>tel1, tel2, tel3</code>) coloca a tabela bem normalizada na 1FN! "
            "Em provas (Machado Cap. 8), grupos repetitivos numerados são considerados má modelagem de 0FN/1FN porque limitam artificialmente a cardinalidade (e se houver 4 telefones?) e geram múltiplos NULLs. A solução padrão é criar a tabela filha."
        ),
        "memoryDiagram": {
            "caption": "Normalização 0FN → 1FN: remoção de grupos repetitivos aninhados para tabela filha com PK composta.",
            "cells": [
                {"idx": 0, "addr": "0FN", "val": "PEDIDO(id, data, [prod, qtd]*) ", "tag": "Grupo repetitivo aninhado"},
                {"idx": 1, "addr": "1FN (Pai)", "val": "PEDIDO(id PK, data, cpf_cli)", "tag": "1 linha por pedido"},
                {"idx": 2, "addr": "1FN (Filho)", "val": "ITEM(id FK, cod_prod, qtd) PK(id,cod)", "tag": "Valores 100% atômicos"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-12",
                "tabLabel": "0FN → 1FN",
                "badge": "Normalização • 1FN",
                "title": "Decomposição de grupo repetitivo para a 1FN",
                "desc": "Veja um pedido com 2 produtos sendo quebrado em linhas atômicas na 1FN.",
                "kind": "1d",
                "codeLines": [
                    "0FN: Ped #10 -> itens=[(P1,2), (P2,5)]",
                    "1FN: PEDIDO(#10) separado de ITEM_PEDIDO",
                    "PK de ITEM_PEDIDO = (id_pedido, cod_prod)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"forma": "0FN", "problema": "célula multivalorada"},
                        "note": "Na 0FN, a linha do pedido #10 contém uma sub-tabela interna com dois itens misturados.",
                        "cells": [
                            {"idx": 0, "addr": "LINHA 1", "label": "Ped #10", "val": "itens=[(P1,2),(P2,5)]", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "STATUS", "label": "Atomicidade", "val": "VIOLADA", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "SQL", "label": "Consulta", "val": "Difícil indexar", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"forma": "1FN", "tabelas": "2 (PEDIDO + ITEM)"},
                        "note": "Extraímos o grupo repetitivo para ITEM_PEDIDO: cada par (pedido, produto) ocupa exatamente uma linha.",
                        "cells": [
                            {"idx": 0, "addr": "PAI", "label": "PEDIDO", "val": "(#10, 2026-10-01)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "FILHO 1", "label": "ITEM #1", "val": "(#10, P1, qtd=2)", "active": True, "ptrs": ["PAI"]},
                            {"idx": 2, "addr": "FILHO 2", "label": "ITEM #2", "val": "(#10, P2, qtd=5)", "active": True, "ptrs": ["PAI"]}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"forma": "1FN", "pk_composta": "(id_pedido, cod_prod)"},
                        "note": "Agora todas as colunas têm valores atômicos e a PK composta identifica univocamente cada item.",
                        "cells": [
                            {"idx": 0, "addr": "PK", "label": "Chave Item", "val": "(10, P1) / (10, P2)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "1FN", "label": "Status", "val": "ATENDIDA", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "PROX", "label": "Checar 2FN", "val": "nome_prod -> ?", "active": False, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-3-13",
        "num": "3.13",
        "title": "Segunda Forma Normal (2FN): Eliminação de Dependência Parcial",
        "pdfRef": "Elmasri Cap. 15 (15.3-15.4, pp. 369-372); Machado Cap. 8 (pp. 185-188)",
        "summary": "Entenda a 2ª Forma Normal (2FN): todo atributo não-primo deve ser total e funcionalmente dependente de TODA a chave candidata — nunca apenas de uma parte dela.",
        "conceptHtml": (
            "<p>Uma relação <code>R</code> está na <strong>Segunda Forma Normal (2FN)</strong> se e somente se:</p>"
            "<ol>"
            "<li><code>R</code> já está na <strong>1FN</strong>; e</li>"
            "<li>Todo <strong>atributo não-primo</strong> (que não participa de nenhuma chave candidata) é <strong>totalmente (plenamente) dependente</strong> de todas as chaves candidatas de <code>R</code> — ou seja, <strong>não existe Dependência Funcional Parcial</strong>.</li>"
            "</ol>"
            "<p>O que é uma <strong>Dependência Parcial</strong>? Ocorre quando a chave é <strong>composta</strong> (por exemplo, <code>PK = (cpf, cod_proj)</code> em <code>TRABALHA_EM</code>) e um atributo não-primo depende de <em>apenas um pedaço</em> da chave: "
            "por exemplo, <code>cpf → nome_func</code> (basta saber o CPF para descobrir o nome, sem precisar de <code>cod_proj</code>!) ou <code>cod_proj → titulo_proj</code>. Isso repete o nome do funcionário em todo projeto em que ele atua!</p>"
            "<p><strong>Regra de ouro imediata:</strong> Se todas as chaves candidatas de uma tabela em 1FN forem <strong>simples (1 único atributo)</strong>, a tabela <strong>já está automaticamente na 2FN</strong> (pois não é possível depender parcialmente de um único atributo)!</p>"
            "<p><strong>Analogia:</strong> Para saber a <em>nota</em> de um aluno em uma disciplina, você precisa dos dois dados: <code>(matricula, cod_disc)</code> (dependência total). Já para saber o <em>nome do aluno</em>, só a <code>matricula</code> basta (dependência parcial) — logo o nome não deveria morar na tabela de notas!</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Em <strong>POO</strong>, ao modelar uma classe associativa <code>ItemPedido</code> identificada pelo par <code>(pedido, produto)</code>, colocar <code>precoTabelaProduto</code> ou <code>nomeProduto</code> como atributo armazenado direto em <code>ItemPedido</code> duplica dados do <code>Produto</code>. "
            "A 2FN formaliza a regra de deixar em <code>ItemPedido</code> apenas o que depende do par completo (<code>quantidade</code>, <code>preco_praticado</code>) e mover <code>nomeProduto</code> para <code>Produto</code>.</p>"
        ),
        "language": "sql",
        "code": """-- VIOLACAO DA 2FN: PK composta (cpf, cod_proj), mas:
--   cpf -> nome_func        (DEPENDENCIA PARCIAL!)
--   cod_proj -> nome_proj   (DEPENDENCIA PARCIAL!)
--   (cpf, cod_proj) -> horas (DEPENDENCIA TOTAL -> fica!)

-- SOLUCAO NA 2FN: extrair cada determinante parcial para sua propria tabela
CREATE TABLE FUNCIONARIO_2FN (
    cpf       CHAR(11) PRIMARY KEY,
    nome_func VARCHAR(80) NOT NULL
);

CREATE TABLE PROJETO_2FN (
    cod_proj  INT PRIMARY KEY,
    nome_proj VARCHAR(80) NOT NULL
);

CREATE TABLE ALOCACAO_2FN (
    cpf       CHAR(11) REFERENCES FUNCIONARIO_2FN(cpf),
    cod_proj  INT      REFERENCES PROJETO_2FN(cod_proj),
    horas     NUMERIC(5,1) NOT NULL,
    PRIMARY KEY (cpf, cod_proj) -- Agora horas depende da chave INTEIRA!
);""",
        "logicSteps": [
            "Confirme que a tabela está na 1FN e liste todas as chaves candidatas (observe se alguma chave candidata é composta).",
            "Se todas as chaves candidatas tiverem apenas 1 atributo, conclua imediatamente que já está na 2FN.",
            "Se houver chave composta (A, B), teste cada atributo não-primo Z: se A → Z ou B → Z vale isoladamente, há dependência parcial (viola 2FN!).",
            "Para normalizar para 2FN: crie uma nova tabela para cada subconjunto determinante (ex.: A → Z vira R1(A, Z)) e mantenha em R apenas os atributos dependentes de toda a chave (A, B)."
        ],
        "pitfall": (
            "Esquecer de checar dependências parciais sobre <strong>outras chaves candidatas</strong> além da PK principal, ou pensar que uma tabela com <strong>chave simples</strong> pode violar a 2FN! "
            "Se a única chave candidata é simples (ex.: <code>id_func</code>), não existe parte própria não-vazia da chave — portanto não pode haver dependência parcial (pode haver violação de 3FN, nunca de 2FN)."
        ),
        "memoryDiagram": {
            "caption": "2FN: Decomposição de dependências parciais em tabela com chave composta (cpf, cod_proj).",
            "cells": [
                {"idx": 0, "addr": "PARCIAL 1", "val": "cpf -> nome_func", "tag": "Vai para FUNCIONARIO"},
                {"idx": 1, "addr": "PARCIAL 2", "val": "cod_proj -> nome_proj", "tag": "Vai para PROJETO"},
                {"idx": 2, "addr": "TOTAL", "val": "(cpf, cod_proj) -> horas", "tag": "Permanece em ALOCACAO"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-13",
                "tabLabel": "Teste 2FN",
                "badge": "Normalização • 2FN",
                "title": "Eliminando dependências parciais de ITEM_PEDIDO",
                "desc": "Acompanhe a inspeção de cada coluna de ITEM_PEDIDO(id_ped, cod_prod, nome_prod, qtd).",
                "kind": "1d",
                "codeLines": [
                    "PK = (id_ped, cod_prod)",
                    "Testa nome_prod: cod_prod -> nome_prod (PARCIAL!)",
                    "Testa qtd: (id_ped, cod_prod) -> qtd (TOTAL -> 2FN)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"PK": "(id_ped, cod_prod)", "composta": "Sim"},
                        "note": "A chave primária tem 2 atributos, logo é necessário testar se algum atributo não-primo depende só de parte dela.",
                        "cells": [
                            {"idx": 0, "addr": "PK", "label": "Chave", "val": "(id_ped, cod_prod)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "COL1", "label": "nome_prod", "val": "A testar", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "COL2", "label": "qtd", "val": "A testar", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"atributo": "nome_prod", "dep": "cod_prod -> nome_prod"},
                        "note": "nome_prod depende só de cod_prod (sem precisar de id_ped): Dependência Parcial! Move-se para PRODUTO(cod_prod, nome_prod).",
                        "cells": [
                            {"idx": 0, "addr": "VIOLACAO", "label": "Parcial", "val": "cod_prod -> nome_prod", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "NOVA TAB", "label": "PRODUTO", "val": "(cod_prod PK, nome)", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "ORIGINAL", "label": "ITEM", "val": "Remove nome_prod", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"atributo": "qtd", "dep": "Total", "status": "2FN OK"},
                        "note": "qtd depende do par inteiro (id_ped, cod_prod). Agora ambas as tabelas estão na 2FN!",
                        "cells": [
                            {"idx": 0, "addr": "TAB 1", "label": "PRODUTO", "val": "cod_prod -> nome_prod", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "TAB 2", "label": "ITEM_PEDIDO", "val": "(id_ped,cod_prod) -> qtd", "active": True, "ptrs": ["TAB 1"]},
                            {"idx": 2, "addr": "2FN", "label": "Status", "val": "ATENDIDA", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-3-14",
        "num": "3.14",
        "title": "Terceira Forma Normal (3FN): Eliminação de Dependência Transitiva",
        "pdfRef": "Elmasri Cap. 15 (15.3-15.4, pp. 370-374); Machado Cap. 8 (pp. 188-195)",
        "summary": "Aplique a 3ª Forma Normal (3FN), eliminando dependências transitivas em que um atributo não-primo determina outro atributo não-primo (PK → X → Y).",
        "conceptHtml": (
            "<p>Uma relação <code>R</code> está na <strong>Terceira Forma Normal (3FN)</strong> se e somente se:</p>"
            "<ol>"
            "<li><code>R</code> está na <strong>2FN</strong>; e</li>"
            "<li><strong>Nenhum atributo não-primo</strong> depende <strong>transitivamente</strong> da chave primária (ou, na definição geral de Elmasri: para toda DF não-trivial <code>X → A</code>, ou <code>X</code> é <strong>superchave</strong> de <code>R</code>, ou <code>A</code> é um <strong>atributo primo</strong> — isto é, parte de alguma chave candidata).</li>"
            "</ol>"
            "<p>O caso clássico de violação da 3FN acontece quando temos uma tabela com chave simples (portanto já na 2FN!) onde um campo comum determina outro campo comum: por exemplo, "
            "<code>FUNCIONARIO(cpf, nome, num_depto, nome_depto)</code>. Temos <code>cpf → num_depto</code> e <code>num_depto → nome_depto</code>. Como <code>num_depto</code> <strong>não é superchave</strong> "
            "e <code>nome_depto</code> <strong>não é atributo primo</strong>, ocorre uma <strong>Dependência Transitiva</strong>! Outro caso clássico em Machado: <code>total_item = qtd * valor_unit</code> (atributo derivado calculado a partir de outros atributos não-chave).</p>"
            "<p><strong>Regra mnemônica famosa (Codd/Kent):</strong> Todos os atributos não-chave devem depender <em>da chave</em> (1FN), <em>de toda a chave</em> (2FN), <em>e nada mais que a chave</em> (3FN).</p>"
            "<p><strong>Analogia:</strong> Você tem o CPF de um cliente, o CEP dele e o nome do Estado. O CPF determina o CEP, e o CEP determina o Estado. Guardar o nome do Estado dentro da tabela de Clientes faz o Estado depender do CPF <em>por tabela</em> (transitivamente via CEP), repetindo 'São Paulo' milhões de vezes.</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Em <strong>POO</strong>, quando você guarda <code>cliente.nomeDepartamento</code> e <code>cliente.cnpjDepartamento</code> soltos dentro da classe <code>Funcionario</code> junto com <code>idDepartamento</code>, cria um acoplamento transitivo que viola o encapsulamento da entidade <code>Departamento</code>. "
            "A 3FN extrai a classe/tabela <code>Departamento</code> e mantém apenas a referência (<code>FK num_depto</code>) em <code>Funcionario</code>.</p>"
        ),
        "language": "sql",
        "code": """-- VIOLACAO DA 3FN: chave simples (cpf), portanto ja na 2FN,
-- porem: cpf -> cep -> cidade, uf  (DEPENDENCIA TRANSITIVA!)
-- e:     salario, gratificacao -> total_bruto (ATRIBUTO CALCULADO!)

-- SOLUCAO NA 3FN: extrai CEP -> (cidade, uf) para tabela propria
-- e remove atributos derivados armazenados
CREATE TABLE LOGRADOURO_CEP_3FN (
    cep    CHAR(8) PRIMARY KEY,
    cidade VARCHAR(60) NOT NULL,
    uf     CHAR(2)     NOT NULL
);

CREATE TABLE FUNCIONARIO_3FN (
    cpf          CHAR(11) PRIMARY KEY,
    nome         VARCHAR(80) NOT NULL,
    cep          CHAR(8)     NOT NULL REFERENCES LOGRADOURO_CEP_3FN(cep),
    salario      NUMERIC(10,2) NOT NULL,
    gratificacao NUMERIC(10,2) NOT NULL
    -- total_bruto nao e armazenado na tabela (calculado em VIEW ou SELECT)
);""",
        "logicSteps": [
            "Confirme que a relação já está na 2FN (sem dependências parciais).",
            "Procure DFs X → A não-triviais em que X NÃO é superchave e A NÃO é atributo primo (geralmente X e A são ambos atributos não-chave).",
            "Procure também atributos calculados/derivados (ex.: valor_total = qtd * preco), pois dependem funcionalmente de outros atributos não-chave.",
            "Decomponha criando uma tabela R1(X, A) com X como PK, e mantenha X como FK na tabela original (removendo A dela)."
        ],
        "pitfall": (
            "Aplicar a 3FN de maneira mecânica esquecendo a exceção do <strong>atributo primo</strong>: na definição formal de 3FN, se <code>X → A</code> tem <code>X</code> não-superchave, "
            "mas <code>A</code> faz parte de alguma <strong>chave candidata</strong> (atributo primo), a tabela <strong>AINDA ESTÁ na 3FN</strong>! Ela só violará a <strong>BCNF</strong> (próximo tópico)."
        ),
        "memoryDiagram": {
            "caption": "3FN: Remoção da cadeia transitiva cpf → cep → (cidade, uf) mantendo apenas cep como FK.",
            "cells": [
                {"idx": 0, "addr": "2FN (Ruim)", "val": "cpf -> cep -> cidade, uf", "tag": "Dependência transitiva"},
                {"idx": 1, "addr": "3FN (Tab1)", "val": "CEP(cep PK, cidade, uf)", "tag": "Determinante vira PK"},
                {"idx": 2, "addr": "3FN (Tab2)", "val": "FUNC(cpf PK, nome, cep FK)", "tag": "Somente dependência direta"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-14",
                "tabLabel": "Cadeia Transitiva",
                "badge": "Normalização • 3FN",
                "title": "Quebrando a transitividade cpf → num_depto → nome_depto",
                "desc": "Veja como um atributo não-primo determinante (num_depto) é promovido a PK de uma nova tabela.",
                "kind": "1d",
                "codeLines": [
                    "FUNC(cpf, nome, num_depto, nome_depto)",
                    "Detecta: cpf -> num_depto E num_depto -> nome_depto",
                    "Decompoe: DEPTO(num_depto, nome_depto) + FUNC(..., num_depto FK)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"PK": "cpf (simples)", "2FN": "Sim", "3FN": "?"},
                        "note": "Como cpf é chave simples, a tabela está automaticamente na 2FN.",
                        "cells": [
                            {"idx": 0, "addr": "PK", "label": "cpf", "val": "'111'", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "NAO-PK", "label": "num_depto", "val": "5", "active": False, "ptrs": []},
                            {"idx": 2, "addr": "NAO-PK", "label": "nome_depto", "val": "'TI'", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"DF_transitiva": "num_depto -> nome_depto", "3FN": "VIOLADA"},
                        "note": "num_depto não é superchave e nome_depto não é primo: há dependência transitiva via num_depto.",
                        "cells": [
                            {"idx": 0, "addr": "ELOS", "label": "Cadeia", "val": "cpf -> num_depto -> nome", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "PROBLEMA", "label": "Redundância", "val": "'TI' repetido N×", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "3FN", "label": "Status", "val": "VIOLADA", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"tabelas": "FUNC + DEPTO", "3FN": "ATENDIDA"},
                        "note": "Extrai-se DEPTO(num_depto PK, nome_depto) e mantém-se num_depto como FK em FUNC. Agora todo não-primo depende só da PK!",
                        "cells": [
                            {"idx": 0, "addr": "TAB 1", "label": "DEPTO", "val": "num_depto(PK) -> nome", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "TAB 2", "label": "FUNC", "val": "cpf(PK) -> nome, num_depto(FK)", "active": True, "ptrs": ["TAB 1"]},
                            {"idx": 2, "addr": "3FN", "label": "Status", "val": "ATENDIDA", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-3-15",
        "num": "3.15",
        "title": "Forma Normal de Boyce-Codd (BCNF), Decomposição Sem Perda e 4FN/Desnormalização",
        "pdfRef": "Elmasri Cap. 15 (15.5-15.6, pp. 374-378) & Cap. 16 (16.2, pp. 388-392); Machado Cap. 8 (pp. 196-204)",
        "summary": "Compreenda a BCNF (mais estrita que 3FN), as propriedades formais de decomposição (Junção Sem Perda e Preservação de Dependências), a 4FN (dependência multivalorada) e quando desnormalizar intencionalmente.",
        "conceptHtml": (
            "<p>A <strong>Forma Normal de Boyce-Codd (BCNF)</strong> é uma versão mais rigorosa da 3FN: uma relação <code>R</code> está na BCNF se, para <strong>toda</strong> DF não-trivial <code>X → A</code> em <code>R</code>, "
            "<strong><code>X</code> é obrigatoriamente superchave de <code>R</code></strong> (remove-se a exceção 'ou A é primo' da 3FN!). Isso só difere da 3FN quando há <em>chaves candidatas compostas e sobrepostas</em> "
            "(ex.: aluno pode fazer várias disciplinas, cada disciplina tem vários professores, cada professor ensina apenas uma disciplina: <code>(Aluno, Disc) → Prof</code> e <code>Prof → Disc</code> — está na 3FN porque <code>Disc</code> é primo, mas viola a BCNF porque <code>Prof</code> não é superchave!).</p>"
            "<p>Ao decompor tabelas, duas propriedades formais são fundamentais (Elmasri Cap. 16):</p>"
            "<ul>"
            "<li><strong>Junção Sem Perda (Lossless Join — obrigatória sempre!):</strong> Uma decomposição binária <code>R = R₁ ∪ R₂</code> é sem perda se e somente se a interseção <code>R₁ ∩ R₂</code> for superchave de <code>R₁</code> ou de <code>R₂</code> (garantindo zero tuplas espúrias no JOIN).</li>"
            "<li><strong>Preservação de Dependências (desejável):</strong> Toda relação pode ser decomposta em 3FN garantindo <em>ambas</em> (sem perda + preservação de DFs); já para BCNF, nem sempre é possível preservar todas as DFs simultaneamente (trade-off clássico!).</li>"
            "</ul>"
            "<p>Por fim, a <strong>4ª Forma Normal (4FN)</strong> trata de <strong>Dependências Multivaloradas (<code>X ↠ Y</code>)</strong> independentes (ex.: um funcionário tem múltiplos projetos E múltiplos dependentes independentes na mesma tabela), e a <strong>Desnormalização</strong> é a decisão consciente e controlada de introduzir redundância (ou visão materializada) em sistemas OLAP/alta leitura para reduzir JOINs custosos.</p>"
            "<p><strong>Analogia:</strong> Normalizar até BCNF/4FN é como organizar arquivos em pastas perfeitamente sem duplicatas; desnormalizar pontualmente é deixar uma cópia impressa do resumo na mesa da recepção para não precisar caminhar até três armários diferentes a cada consulta.</p>"
            "<p><strong>Ponte com ATP e POO:</strong> Em <strong>ATP/ED</strong>, normalizar reduz memória/espaço e evita inconsistência na escrita (custo de <code>JOIN</code> na leitura); desnormalizar equivale a manter um <em>cache</em> calculado dentro de uma <code>struct</code> ou objeto para leitura <code>O(1)</code>, aceitando o trabalho extra de invalidar ou atualizar o cache quando o dado original muda.</p>"
        ),
        "language": "sql",
        "code": """-- Exemplo classico: 3FN que NAO esta na BCNF!
-- R(aluno, disc, prof):
--   PK = (aluno, disc) | Outra chave candidata = (aluno, prof)
--   DF1: (aluno, disc) -> prof
--   DF2: prof -> disc  (prof NAO e superchave -> VIOLA BCNF, embora disc seja primo!)

-- Decomposicao BCNF (Sem Perda, pois R1 ∩ R2 = prof e PK de R1):
CREATE TABLE PROF_DISC_BCNF (
    prof VARCHAR(60) PRIMARY KEY, -- Agora o determinante prof E superchave!
    disc VARCHAR(60) NOT NULL
);

CREATE TABLE ALUNO_PROF_BCNF (
    aluno VARCHAR(60) NOT NULL,
    prof  VARCHAR(60) NOT NULL REFERENCES PROF_DISC_BCNF(prof),
    PRIMARY KEY (aluno, prof)
);
-- Note: R1 ∩ R2 = {prof}, que e superchave de PROF_DISC_BCNF -> Junção SEM PERDA!""",
        "logicSteps": [
            "Teste BCNF: verifique o lado esquerdo (X) de TODA DF não-trivial X → A. Se houver qualquer X que não seja superchave de R, a tabela viola BCNF (mesmo que esteja na 3FN).",
            "Teste Junção Sem Perda em uma decomposição R1, R2: calcule (R1 ∩ R2)+; se contiver todos os atributos de R1 ou de R2, a junção é garantidamente sem perda.",
            "Saiba o teorema clássico: sempre existe decomposição para 3FN com junção sem perda E preservação de DFs; para BCNF, sempre existe com junção sem perda, mas pode perder a preservação de alguma DF.",
            "Use 4FN quando uma tabela possuir >= 2 atributos multivalorados independentes (X ↠ Y | Z), separando-os em duas tabelas R1(X,Y) e R2(X,Z)."
        ],
        "pitfall": (
            "Acreditar em duas falácias de prova: (1) que 'toda tabela na 3FN já está na BCNF' — falso quando há chaves candidatas compostas sobrepostas e um não-superchave determina parte de uma chave; "
            "(2) que 'a BCNF sempre preserva todas as dependências funcionais' — falso! É justamente por isso que alguns projetos param na 3FN."
        ),
        "memoryDiagram": {
            "caption": "Hierarquia das Formas Normais (1FN ⊃ 2FN ⊃ 3FN ⊃ BCNF ⊃ 4FN) e teste de Junção Sem Perda.",
            "cells": [
                {"idx": 0, "addr": "BCNF", "val": "Todo determinante X é Superchave", "tag": "Mais estrita que 3FN"},
                {"idx": 1, "addr": "SEM PERDA", "val": "R1 ∩ R2 → R1  ou  R1 ∩ R2 → R2", "tag": "Zero tuplas espúrias"},
                {"idx": 2, "addr": "4FN / DESN.", "val": "4FN: sem X ↠ Y|Z | Desn.: cache", "tag": "Trade-off leitura × escrita"}
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-3-15",
                "tabLabel": "3FN vs BCNF & Perda",
                "badge": "BCNF • Decomposição",
                "title": "Diagnóstico 3FN vs BCNF e teste de Junção Sem Perda",
                "desc": "Veja como prof → disc passa na 3FN, falha na BCNF e é corrigido mantendo junção sem perda.",
                "kind": "1d",
                "codeLines": [
                    "R(aluno, disc, prof) | Ch={ (aluno,disc), (aluno,prof) }",
                    "Checa prof -> disc: disc é primo (3FN OK), prof!=SK (BCNF FALHA)",
                    "Decompoe R1(prof,disc) + R2(aluno,prof): R1∩R2=prof -> SEM PERDA"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {"chaves": "(al,disc) e (al,prof)", "primos": "{aluno,disc,prof}"},
                        "note": "Todos os 3 atributos pertencem a pelo menos uma chave candidata, logo todos são atributos primos!",
                        "cells": [
                            {"idx": 0, "addr": "CK1", "label": "Chave 1", "val": "(aluno, disc)", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "CK2", "label": "Chave 2", "val": "(aluno, prof)", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "PRIMOS", "label": "Primos", "val": "Todos os 3", "active": False, "ptrs": []}
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {"DF": "prof -> disc", "3FN": "PASSA", "BCNF": "FALHA"},
                        "note": "Como disc é primo, a 3FN tolera prof → disc. Mas como prof sozinho não é superchave, a BCNF é violada!",
                        "cells": [
                            {"idx": 0, "addr": "3FN", "label": "Teste 3FN", "val": "OK (disc é primo)", "active": False, "ptrs": []},
                            {"idx": 1, "addr": "BCNF", "label": "Teste BCNF", "val": "FALHA (prof != SK)", "active": True, "ptrs": []},
                            {"idx": 2, "addr": "ANOM.", "label": "Risco", "val": "Repete prof->disc", "active": True, "ptrs": []}
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {"R1∩R2": "{prof}", "sem_perda": "SIM", "BCNF": "OK"},
                        "note": "Decompondo em R1(prof PK, disc) e R2(aluno, prof), R1 ∩ R2 = {prof} é PK de R1: junção garantidamente sem perda e em BCNF!",
                        "cells": [
                            {"idx": 0, "addr": "R1", "label": "PROF_DISC", "val": "prof(PK) -> disc", "active": True, "ptrs": []},
                            {"idx": 1, "addr": "R2", "label": "ALUNO_PROF", "val": "(aluno, prof) PK", "active": True, "ptrs": ["R1"]},
                            {"idx": 2, "addr": "JOIN", "label": "R1 ∩ R2", "val": "prof -> R1 (SEM PERDA)", "active": True, "ptrs": []}
                        ]
                    }
                ]
            }
        ]
    }
]



MCQ_BD3 = [
    {
        "id": "bd-eer-q1",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.1 Subclasses e Herança",
        "level": "Básico",
        "title": "Relação É-UM (IS-A) e herança de chave primária",
        "stem": "No Modelo Entidade-Relacionamento Estendido (EER), uma subclasse <code>ENGENHEIRO</code> especializa a superclasse <code>FUNCIONARIO</code> (que possui chave primária <code>cpf</code> e atributos <code>nome</code>, <code>salario</code>). Sobre os atributos e relacionamentos de <code>ENGENHEIRO</code>, é correto afirmar que:",
        "options": [
            "A subclasse ENGENHEIRO precisa definir uma nova chave primária independente de cpf, pois é outra entidade desconectada.",
            "ENGENHEIRO herda automaticamente todos os atributos (inclusive cpf) e todos os relacionamentos de FUNCIONARIO, somando seus atributos próprios.",
            "A herança no EER transfere apenas métodos e comportamentos, nunca atributos de dados.",
            "Uma ocorrência de ENGENHEIRO pode existir no banco sem ter nenhuma ocorrência correspondente em FUNCIONARIO.",
            "Os atributos de FUNCIONARIO devem ser copiados manualmente dentro da caixa de ENGENHEIRO no diagrama conceitual."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: pela relação É-UM (IS-A), toda subclasse herda todos os atributos e relacionamentos da superclasse e adiciona apenas suas especificidades.",
        "steps": [
            "No EER (Elmasri 8.1), uma subclasse representa o mesmo objeto real da superclasse visto sob um papel especializado.",
            "Por isso, ela herda tanto os atributos (incluindo a chave primária) quanto os relacionamentos da superclasse, sem duplicá-los visualmente no diagrama."
        ],
        "optionExplanations": [
            "Incorreta: a identidade da subclasse é a mesma da superclasse (herda cpf).",
            "Correta: herança completa de atributos e relacionamentos no EER.",
            "Incorreta: o EER modela estrutura de dados e relacionamentos, não métodos de classe.",
            "Incorreta: toda instância da subclasse É obrigatoriamente uma instância da superclasse.",
            "Incorreta: repetir atributos da superclasse na subclasse no diagrama EER é erro de redundância conceitual."
        ]
    },
    {
        "id": "bd-eer-q2",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.1 Subclasses e Herança",
        "level": "Intermediário",
        "title": "Quando criar uma subclasse no EER?",
        "stem": "Um analista está modelando uma clínica e quer decidir se deve criar uma subclasse <code>PACIENTE_CONVENIO</code> abaixo de <code>PACIENTE</code>. Segundo as boas práticas de modelagem EER (Elmasri Cap. 8), a criação de uma subclasse só se justifica conceitualmente quando:",
        "options": [
            "O subgrupo possui atributos específicos próprios ou participa de relacionamentos exclusivos dos quais a superclasse inteira não participa.",
            "A tabela resultante tiver mais de 100.000 registros previstos em produção.",
            "Houver qualquer atributo booleano simples (como 'ativo: sim/não') na entidade principal.",
            "A superclasse possuir um atributo composto como endereço.",
            "O SGBD alvo for relacional com suporte nativo obrigatório a herança múltipla."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: subclasses no EER existem para capturar atributos locais específicos ou participações em relacionamentos exclusivos.",
        "steps": [
            "Se um subgrupo não tem atributos próprios nem relacionamentos específicos (ex.: apenas um status booleano), basta um atributo simples na entidade.",
            "Quando o subgrupo tem atributos próprios (ex.: numero_carteirinha) ou relacionamentos exclusivos (ex.: associado a OPERADORA), a subclasse evita campos NULL e expressa melhor a regra."
        ],
        "optionExplanations": [
            "Correta: critério exato de Elmasri Cap. 8.1 para justificar subclasses.",
            "Incorreta: volumetria é critério de projeto físico/particionamento, não de modelagem conceitual EER.",
            "Incorreta: um booleano simples não justifica criar subclasse vazia.",
            "Incorreta: atributos compostos são modelados na própria entidade ou como entidade separada se multivalorados.",
            "Incorreta: o modelo relacional padrão não implementa herança de tabelas nativamente."
        ]
    },
    {
        "id": "bd-eer-q3",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.2 Especialização e Generalização",
        "level": "Básico",
        "title": "Direção conceitual: Especialização vs. Generalização",
        "stem": "Em uma empresa de logística, o projetista analisou separadamente as entidades já levantadas <code>MOTOBOY</code> (cnh, nome, placa_moto), <code>MOTORISTA_VAN</code> (cnh, nome, capacidade_m3) e <code>CAMINHONEIRO</code> (cnh, nome, eixos). Ao notar que todas compartilham <code>cnh</code> e <code>nome</code>, ele criou a superclasse <code>CONDUTOR</code>. Esse processo é chamado de:",
        "options": [
            "Especialização Top-Down.",
            "Agregação associativa.",
            "Generalização Bottom-Up.",
            "Normalização para 3FN.",
            "Categorização União."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: partir de entidades específicas existentes e abstrair semelhanças em uma superclasse comum é Generalização (Bottom-Up).",
        "steps": [
            "Especialização (Top-Down) parte da superclasse para as subclasses.",
            "Generalização (Bottom-Up) parte de entidades distintas com características comuns e sintetiza uma superclasse acima delas."
        ],
        "optionExplanations": [
            "Incorreta: Top-Down começaria em CONDUTOR e dividiria em subgrupos.",
            "Incorreta: agregação encapsula um relacionamento como entidade.",
            "Correta: processo clássico Bottom-Up de abstração de superclasse.",
            "Incorreta: normalização atua sobre relações/tabelas e dependências funcionais.",
            "Incorreta: categoria une superclasses heterogêneas em uma subclasse comum."
        ]
    },
    {
        "id": "bd-eer-q4",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.2 Especialização e Generalização",
        "level": "Intermediário",
        "title": "Consequência estrutural da Generalização",
        "stem": "Ao construir uma hierarquia por <strong>generalização (Bottom-Up)</strong> a partir de dois conjuntos disjuntos de entidades preexistentes <code>CARRO</code> e <code>CAMINHAO</code> para formar <code>VEICULO</code>, qual restrição de completude surge naturalmente no modelo resultante?",
        "options": [
            "Parcial, porque a maioria dos veículos não é carro nem caminhão.",
            "Total, porque a superclasse VEICULO foi concebida apenas como a união das subclasses originais.",
            "Sobreposta obrigatória, porque todo carro também é caminhão.",
            "De chave fraca, pois CARRO perde sua chave primária.",
            "De categoria união 'U', porque VEICULO é subclasse de ambos."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: na generalização Bottom-Up, a superclasse é formada pela abstração das subclasses originais, resultando tipicamente em participação Total.",
        "steps": [
            "Segundo Elmasri (8.2), a generalização tende a gerar uma restrição Total, pois toda ocorrência da superclasse generalizada pertence a pelo menos uma das entidades que lhe deram origem.",
            "Já na especialização Top-Down, frequentemente restam instâncias na superclasse que não se encaixam em nenhuma subclasse (Parcial)."
        ],
        "optionExplanations": [
            "Incorreta: no exemplo, VEICULO nasceu exatamente da união de CARRO e CAMINHAO.",
            "Correta: generalização costuma gerar hierarquia Total.",
            "Incorreta: CARRO e CAMINHAO são disjuntos.",
            "Incorreta: subclasses herdam a PK da superclasse; não são entidades fracas.",
            "Incorreta: VEICULO é superclasse, não subclasse."
        ]
    },
    {
        "id": "bd-eer-q5",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.3 Restrição Disjunta (d) vs Sobreposta (o)",
        "level": "Básico",
        "title": "Interpretação dos símbolos (d) e (o) no EER",
        "stem": "Em um diagrama EER na notação de Elmasri, a superclasse <code>PESSOA</code> liga-se a um círculo contendo a letra <strong><code>o</code></strong>, do qual derivam as subclasses <code>ALUNO</code>, <code>PROFESSOR</code> e <code>FUNCIONARIO</code>. O símbolo <strong><code>o</code></strong> indica que:",
        "options": [
            "Uma pessoa pertence obrigatoriamente às três subclasses ao mesmo tempo.",
            "Uma pessoa pode pertencer a no máximo uma das três subclasses.",
            "A especialização é opcional (parcial), independentemente de haver sobreposição.",
            "Uma mesma ocorrência de PESSOA pode pertencer simultaneamente a mais de uma subclasse (ex.: Aluno e Funcionário).",
            "As subclasses não herdam os atributos de PESSOA."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: 'o' significa Overlapping (Sobreposta), permitindo que a mesma entidade pertença a múltiplas subclasses simultaneamente.",
        "steps": [
            "O círculo com 'd' significa Disjoint (no máximo 1 subclasse).",
            "O círculo com 'o' significa Overlapping (0, 1 ou mais subclasses se Parcial; 1 ou mais se Total)."
        ],
        "optionExplanations": [
            "Incorreta: pode pertencer a mais de uma, não obrigatoriamente às três.",
            "Incorreta: 'no máximo uma' é a definição de Disjunta ('d').",
            "Incorreta: opcionalidade/completude é indicada por linha simples vs. linha dupla, não pela letra 'o'.",
            "Correta: definição exata de especialização sobreposta ('o').",
            "Incorreta: a herança ocorre normalmente em ambas ('d' e 'o')."
        ]
    },
    {
        "id": "bd-eer-q6",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.3 Restrição Disjunta (d) vs Sobreposta (o)",
        "level": "Intermediário",
        "title": "Especialização definida por predicado (atributo definidor)",
        "stem": "Considere a superclasse <code>CONTA(num_conta, saldo, tipo_conta)</code>, em que uma instância pertence à subclasse <code>CONTA_CORRENTE</code> se e somente se <code>tipo_conta = 'C'</code>, e pertence a <code>CONTA_POUPANCA</code> se e somente se <code>tipo_conta = 'P'</code>. Essa especialização é:",
        "options": [
            "Definida por predicado (atributo definidor) e necessariamente disjunta (d).",
            "Definida pelo usuário e necessariamente sobreposta (o).",
            "Uma categoria união (U) sem superclasse comum.",
            "Uma agregação de cardinalidade N:M.",
            "Sempre parcial, mesmo se tipo_conta for NOT NULL."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: quando um único atributo escalar determina a subclasse via condição (predicado), cada valor seleciona no máximo uma subclasse (Disjunta).",
        "steps": [
            "Segundo Elmasri (8.3.1), se todas as subclasses têm sua condição de pertinência baseada nos valores distintos do mesmo atributo (atributo definidor), a especialização é definida por predicado/atributo.",
            "Como um atributo monovalorado só assume um valor por tupla ('C' ou 'P'), a especialização é necessariamente disjunta (d)."
        ],
        "optionExplanations": [
            "Correta: atributo definidor único implica especialização por predicado e disjunta.",
            "Incorreta: não é definida manualmente pelo usuário nem sobreposta.",
            "Incorreta: é uma especialização clássica de uma única superclasse.",
            "Incorreta: não há encapsulamento de relacionamento.",
            "Incorreta: se tipo_conta for obrigatório e só aceitar 'C' ou 'P', será Total."
        ]
    },
    {
        "id": "bd-eer-q7",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.4 Restrição Total vs Parcial",
        "level": "Básico",
        "title": "Leitura de linha dupla e linha simples no EER",
        "stem": "No diagrama EER de uma universidade, a superclasse <code>FUNCIONARIO</code> está conectada por uma <strong>linha simples</strong> a um círculo <code>d</code> que leva às subclasses <code>PROFESSOR</code> e <code>TECNICO_LAB</code>. Isso significa que:",
        "options": [
            "Todo funcionário é obrigatoriamente professor ou técnico de laboratório.",
            "Um funcionário pode atuar como professor e técnico de laboratório simultaneamente.",
            "Existe possibilidade de haver funcionários (ex.: secretários ou porteiros) que não pertencem nem a PROFESSOR nem a TECNICO_LAB, mas nenhum pertence a ambos.",
            "A tabela FUNCIONARIO não possui chave primária.",
            "PROFESSOR é uma entidade fraca de FUNCIONARIO."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: linha simples = Parcial (pode existir só na superclasse); círculo 'd' = Disjunta (no máximo 1 subclasse).",
        "steps": [
            "Linha simples indica especialização Parcial: nem toda instância da superclasse precisa estar em alguma subclasse (0 ou mais).",
            "Círculo 'd' indica Disjunta: no máximo 1 subclasse. Logo, cada funcionário pertence a 0 ou 1 subclasse."
        ],
        "optionExplanations": [
            "Incorreta: obrigatoriedade exigiria linha dupla (Total).",
            "Incorreta: o círculo tem 'd' (Disjunta), proibindo pertencer a ambas.",
            "Correta: combina perfeitamente Parcial (linha simples) + Disjunta ('d').",
            "Incorreta: toda entidade forte/superclasse tem PK.",
            "Incorreta: especialização não é entidade fraca."
        ]
    },
    {
        "id": "bd-eer-q8",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.4 Restrição Total vs Parcial",
        "level": "Avançado",
        "title": "Combinação Total + Sobreposta em domínio real",
        "stem": "Em uma indústria metalúrgica (exemplo clássico de Elmasri Cap. 8), toda <code>PECA</code> cadastrada no sistema ou é fabricada internamente, ou é comprada de fornecedores externos — podendo uma mesma peça padrão ser fabricada internamente e também comprada de terceiros em picos de demanda. No EER, a especialização de <code>PECA</code> em <code>PECA_FABRICADA</code> e <code>PECA_COMPRADA</code> deve ser modelada como:",
        "options": [
            "Parcial (linha simples) e Disjunta (d).",
            "Total (linha dupla) e Disjunta (d).",
            "Parcial (linha simples) e Sobreposta (o).",
            "Total (linha dupla) e Sobreposta (o).",
            "Entidade fraca com chave parcial."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: 'toda peça é fabricada ou comprada' exige Total (linha dupla); 'podendo ser ambas' exige Sobreposta (o).",
        "steps": [
            "Toda peça no sistema precisa ter ao menos uma origem (fabricada ou comprada) -> Total (linha dupla).",
            "A mesma peça pode ter ambas as origens simultaneamente -> Sobreposta ('o')."
        ],
        "optionExplanations": [
            "Incorreta: falharia ao não permitir peça apenas fabricada sem subclasse (Total) nem ambas (Sobreposta).",
            "Incorreta: Disjunta impediria que uma mesma peça fosse fabricada e comprada.",
            "Incorreta: Parcial permitiria peça sem origem alguma.",
            "Correta: exemplo clássico de Total + Sobreposta em Elmasri Cap. 8.3.",
            "Incorreta: não envolve dependência existencial de entidade fraca."
        ]
    },
    {
        "id": "bd-eer-q9",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.5 Categorias (Tipos União) e Herança Múltipla",
        "level": "Intermediário",
        "title": "Diferença fundamental entre Herança Múltipla e Categoria (U)",
        "stem": "Qual alternativa diferencia corretamente uma <strong>subclasse compartilhada por herança múltipla</strong> de uma <strong>categoria (tipo união <code>U</code>)</strong> no Modelo EER?",
        "options": [
            "Na herança múltipla, cada instância da subclasse pertence a TODAS as superclasses (interseção) e herda de todas; na categoria (U), cada instância pertence a APENAS UMA das superclasses (união) e herda seletivamente dela.",
            "Na categoria (U), a subclasse herda obrigatoriamente todos os atributos de todas as superclasses ao mesmo tempo.",
            "Na herança múltipla, as superclasses nunca podem ter uma ancestral em comum.",
            "Categorias não podem participar de relacionamentos próprios com outras entidades.",
            "Herança múltipla usa o símbolo 'U' e categoria usa o símbolo 'd'."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: Herança Múltipla = Interseção (pertence a todas as superclasses); Categoria 'U' = União (pertence a exatamente uma das superclasses).",
        "steps": [
            "Na herança múltipla (ex.: ASSISTENTE_PESQUISA é ALUNO E FUNCIONARIO), a instância está em todas as superclasses.",
            "Na categoria 'U' (ex.: PROPRIETARIO é PESSOA OU BANCO OU EMPRESA), cada instância pertence a somente uma das superclasses."
        ],
        "optionExplanations": [
            "Correta: distinção exata de Elmasri Cap. 8.4 e 8.5.",
            "Incorreta: na categoria ocorre herança seletiva (apenas da superclasse daquela instância).",
            "Incorreta: quando compartilham ancestral (ex.: PESSOA), formam um reticulado/lattice.",
            "Incorreta: categorias existem justamente para participar de relacionamentos unificados (ex.: PROPRIETARIO possui VEICULO).",
            "Incorreta: 'U' é o símbolo da Categoria (Union type)."
        ]
    },
    {
        "id": "bd-eer-q10",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.5 Categorias (Tipos União) e Herança Múltipla",
        "level": "Avançado",
        "title": "Mapeamento de Categoria com chaves distintas (Passo 9)",
        "stem": "No mapeamento relacional de uma categoria <code>PROPRIETARIO</code> formada pela união (<code>U</code>) de <code>PESSOA(cpf)</code>, <code>BANCO(cod_banco)</code> e <code>EMPRESA(cnpj)</code>, qual é a solução recomendada pelo Passo 9 de Elmasri para identificar a tabela <code>PROPRIETARIO</code>?",
        "options": [
            "Usar uma chave primária tripla (cpf, cod_banco, cnpj) todas NOT NULL na tabela PROPRIETARIO.",
            "Criar uma nova chave substituta (surrogate key, ex.: id_proprietario) como PK de PROPRIETARIO e adicioná-la como FK em PESSOA, BANCO e EMPRESA.",
            "Eliminar as tabelas PESSOA, BANCO e EMPRESA e colocar apenas PROPRIETARIO.",
            "Repetir os dados de veículo três vezes, uma em cada superclasse.",
            "Não criar chave primária em PROPRIETARIO, pois categorias no SQL não têm PK."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: quando as superclasses da categoria possuem chaves diferentes, o Passo 9 cria uma surrogate key em PROPRIETARIO e a propaga como FK nas superclasses.",
        "steps": [
            "Como cpf, cod_banco e cnpj têm domínios incompatíveis, nenhuma delas serve sozinha como FK unificada em VEICULO.",
            "Cria-se id_proprietario (surrogate key) como PK de PROPRIETARIO e inclui-se id_proprietario (FK UNIQUE, podendo ser NULL se a categoria for parcial) em PESSOA, BANCO e EMPRESA."
        ],
        "optionExplanations": [
            "Incorreta: um proprietário é só pessoa OU só banco OU só empresa; não pode ter as 3 NOT NULL simultaneamente.",
            "Correta: solução padrão do Passo 9 de Elmasri (9.2.2).",
            "Incorreta: destruiria a modelagem e os dados específicos de cada superclasse.",
            "Incorreta: geraria redundância e impediria chave estrangeira única.",
            "Incorreta: toda relação no modelo relacional exige chave primária."
        ]
    },
    {
        "id": "bd-eer-q11",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.6 Agregação no ER/EER",
        "level": "Intermediário",
        "title": "Propósito da Agregação (Entidade Associativa)",
        "stem": "Em um sistema hospitalar, um <code>MEDICO</code> atende um <code>PACIENTE</code> em uma <code>CONSULTA</code> (relacionamento N:M com data/hora), e cada consulta realizada pode gerar zero ou vários pedidos de <code>EXAME</code> (1:N). Por que utilizamos o recurso de <strong>Agregação</strong> nesse modelo?",
        "options": [
            "Porque o MER básico não permite conectar um relacionamento (losango) diretamente a outro relacionamento; a agregação promove o relacionamento CONSULTA à condição de entidade composta.",
            "Porque um médico nunca pode atender o mesmo paciente mais de uma vez sem agregação.",
            "Porque a agregação substitui a necessidade de chaves primárias nas tabelas.",
            "Porque agregação é sinônimo de especialização disjunta.",
            "Para transformar o relacionamento 1:N em um atributo multivalorado."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: a agregação encapsula um relacionamento como entidade de nível superior (entidade associativa) para que ele possa participar de outros relacionamentos.",
        "steps": [
            "No MER tradicional, relacionamentos ligam apenas entidades, nunca outro relacionamento.",
            "Envolver (MEDICO — Consulta — PACIENTE) em uma agregação permite ligá-la diretamente a EXAME via relacionamento 1:N."
        ],
        "optionExplanations": [
            "Correta: definição exata de agregação / entidade associativa (Machado Cap. 2 & 6).",
            "Incorreta: histórico múltiplo pode ser tratado por atributo chave no relacionamento (data_hora), não exige agregação por si só.",
            "Incorreta: a tabela resultante da agregação possui chave primária própria ou composta.",
            "Incorreta: especialização é relação É-UM; agregação encapsula relacionamento.",
            "Incorreta: relação 1:N já possui mapeamento direto."
        ]
    },
    {
        "id": "bd-eer-q12",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.6 Agregação no ER/EER",
        "level": "Avançado",
        "title": "Mapeamento relacional de Agregação",
        "stem": "Considere a agregação <code>MATRICULA</code> sobre o relacionamento N:M entre <code>ALUNO(ra)</code> e <code>TURMA(id_turma)</code>, e um relacionamento 1:N ligando <code>MATRICULA</code> a <code>BOLETO(num_boleto, valor)</code>. No esquema relacional mapeado:",
        "options": [
            "BOLETO deve receber obrigatoriamente apenas ra, ignorando id_turma.",
            "MATRICULA vira uma tabela (com PK composta (ra, id_turma) ou surrogate id_matricula) e BOLETO recebe essa PK de MATRICULA como chave estrangeira.",
            "A agregação desaparece no mapeamento e vira uma visão SQL sem chaves.",
            "ALUNO e TURMA são fundidas em uma única tabela gigante.",
            "BOLETO torna-se superclasse de ALUNO e TURMA."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: a entidade associativa vira tabela no esquema relacional e sua PK é referenciada como FK pela tabela conectada a ela (BOLETO).",
        "steps": [
            "O relacionamento N:M interno gera a tabela MATRICULA com PK (ra, id_turma) ou id_matricula.",
            "Como BOLETO está em 1:N com MATRICULA (lado N em BOLETO), BOLETO importa a PK de MATRICULA como FK."
        ],
        "optionExplanations": [
            "Incorreta: apenas ra não identifica qual turma/matrícula gerou o boleto.",
            "Correta: mapeamento fiel da agregação para tabelas com integridade referencial.",
            "Incorreta: agregação gera tabela física real para manter integridade.",
            "Incorreta: são entidades independentes em relação N:M.",
            "Incorreta: não há hierarquia É-UM envolvida."
        ]
    },
    {
        "id": "bd-eer-q13",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.7 Mapeamento ER→Rel Passos 1–3",
        "level": "Básico",
        "title": "Chave primária de entidade fraca (Passo 2)",
        "stem": "No diagrama ER, <code>HOTEL(cod_hotel, nome)</code> possui a entidade fraca <code>QUARTO(numero, andar)</code> ligada pelo relacionamento identificador 1:N <code>POSSUI</code>, onde <code>numero</code> é a chave parcial (discriminador). Pelo Passo 2 de Elmasri, a chave primária da tabela <code>QUARTO</code> será:",
        "options": [
            "Apenas numero.",
            "Apenas cod_hotel.",
            "A chave composta (cod_hotel, numero).",
            "A chave composta (numero, andar).",
            "Nenhum atributo, pois entidades fracas não têm PK no modelo relacional."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: no Passo 2 de Elmasri, a PK da entidade fraca é a combinação da PK da entidade forte proprietária (FK) com a chave parcial.",
        "steps": [
            "Vários hotéis diferentes podem ter o quarto número 101; logo, numero sozinho não identifica univocamente.",
            "Importa-se cod_hotel como FK e define-se PRIMARY KEY (cod_hotel, numero)."
        ],
        "optionExplanations": [
            "Incorreta: numero é apenas a chave parcial, repete-se entre hotéis distintos.",
            "Incorreta: cod_hotel sozinho permitiria apenas 1 quarto por hotel.",
            "Correta: combinação exata (FK_proprietaria, chave_parcial).",
            "Incorreta: vários hotéis também possuem quarto 101 no 1º andar.",
            "Incorreta: toda tabela relacional precisa de chave primária."
        ]
    },
    {
        "id": "bd-eer-q14",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.7 Mapeamento ER→Rel Passos 1–3",
        "level": "Intermediário",
        "title": "Melhor escolha de FK em relacionamento 1:1 (Passo 3)",
        "stem": "Considere o relacionamento binário 1:1 <code>GERENCIA(data_inicio)</code> entre <code>FUNCIONARIO</code> (participação parcial: nem todo funcionário é gerente) e <code>DEPARTAMENTO</code> (participação total: todo departamento tem exatamente um gerente). Pela abordagem de chave estrangeira do Passo 3 de Elmasri, qual é a melhor modelagem?",
        "options": [
            "Colocar cpf_gerente (NOT NULL UNIQUE) e data_inicio dentro de DEPARTAMENTO, referenciando FUNCIONARIO.",
            "Colocar num_depto_gerenciado dentro de FUNCIONARIO sem restrição UNIQUE.",
            "Criar obrigatoriamente uma tabela associativa separada GERENCIA com PK composta.",
            "Remover o atributo data_inicio por não caber em relacionamentos 1:1.",
            "Colocar a FK nos dois lados ao mesmo tempo sem restrições."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: em 1:1, a FK deve ir preferencialmente para a entidade de participação TOTAL (DEPARTAMENTO), com UNIQUE para preservar a cardinalidade 1:1 e evitar NULLs.",
        "steps": [
            "Se colocássemos num_depto em FUNCIONARIO, a maioria dos funcionários teria NULL (pois é parcial).",
            "Colocando cpf_gerente em DEPARTAMENTO (que tem participação total), o campo é NOT NULL e UNIQUE, garantindo 1:1 sem desperdício."
        ],
        "optionExplanations": [
            "Correta: evita NULLs, garante cardinalidade 1:1 via UNIQUE e preserva data_inicio.",
            "Incorreta: geraria muitos NULLs em FUNCIONARIO e, sem UNIQUE, viraria 1:N.",
            "Incorreta: tabela extra em 1:1 só é usada em casos raros (opção 3c).",
            "Incorreta: atributos do relacionamento 1:1 acompanham a FK escolhida.",
            "Incorreta: FKs redundantes em ambos os lados causam risco de inconsistência."
        ]
    },
    {
        "id": "bd-eer-q15",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.8 Mapeamento ER→Rel Passos 4–7",
        "level": "Básico",
        "title": "Mapeamento de 1:N, N:M e atributo multivalorado",
        "stem": "Um diagrama ER contém: (i) entidades fortes <code>AUTOR</code> e <code>LIVRO</code>; (ii) relacionamento <code>ESCREVE</code> com cardinalidade <strong>N:M</strong> entre AUTOR e LIVRO; (iii) entidade forte <code>EDITORA</code> em relacionamento <strong>1:N</strong> com LIVRO (1 editora publica N livros); e (iv) atributo multivalorado <code>telefones</code> em EDITORA. Quantas tabelas serão geradas ao aplicar rigorosamente os Passos 1–6 de Elmasri?",
        "options": [
            "3 tabelas.",
            "4 tabelas.",
            "5 tabelas.",
            "6 tabelas.",
            "7 tabelas."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: 3 entidades fortes (AUTOR, LIVRO, EDITORA) + 1 tabela N:M (ESCREVE) + 1 tabela para multivalorado (EDITORA_TELEFONE) = 5 tabelas (o 1:N apenas adiciona FK em LIVRO).",
        "steps": [
            "Passo 1 (Entidades fortes): AUTOR, LIVRO, EDITORA -> 3 tabelas.",
            "Passo 4 (1:N EDITORA-LIVRO): adiciona id_editora como FK em LIVRO -> +0 tabelas.",
            "Passo 5 (N:M ESCREVE): cria tabela associativa AUTOR_LIVRO -> +1 tabela.",
            "Passo 6 (Multivalorado telefones): cria tabela EDITORA_TELEFONE -> +1 tabela. Total = 5 tabelas."
        ],
        "optionExplanations": [
            "Incorreta: ignorou as tabelas de N:M e do multivalorado.",
            "Incorreta: esqueceu o atributo multivalorado ou a tabela N:M.",
            "Correta: 3 + 0 + 1 + 1 = 5 tabelas exatas.",
            "Incorreta: o relacionamento 1:N não gera nova tabela.",
            "Incorreta: contagem excessiva."
        ]
    },
    {
        "id": "bd-eer-q16",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.8 Mapeamento ER→Rel Passos 4–7",
        "level": "Intermediário",
        "title": "Mapeamento de relacionamento ternário (Passo 7)",
        "stem": "No Passo 7 de Elmasri, dado um relacionamento ternário <code>FORNECIMENTO(qtd)</code> ligando <code>FORNECEDOR(id_forn)</code>, <code>PECA(id_peca)</code> e <code>PROJETO(cod_proj)</code> — todos com cardinalidade máxima N — como o relacionamento deve ser mapeado no esquema relacional?",
        "options": [
            "Adiciona-se id_forn e id_peca como FKs diretamente na tabela PROJETO.",
            "Decompõe-se obrigatoriamente o ternário em três tabelas 1:1 separadas sem o atributo qtd.",
            "Coloca-se qtd dentro de FORNECEDOR sem criar tabela de relacionamento.",
            "Usa-se apenas uma coluna multivalorada em PECA listando os projetos.",
            "Cria-se uma nova tabela FORNECIMENTO contendo (id_forn, id_peca, cod_proj) como FKs compondo a PK (assumindo cardinalidades > 1), além da coluna qtd."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: o Passo 7 cria uma nova relação S com as PKs das n entidades participantes como FKs (compondo a PK se todas tiverem cardinalidade > 1) mais os atributos do relacionamento.",
        "steps": [
            "Relacionamentos de grau >= 3 (N-ários) nunca podem ser mapeados apenas migrando FKs entre as tabelas originais sem perder a semântica conjunta.",
            "Cria-se uma relação S contendo todas as n FKs e os atributos simples do relacionamento (qtd)."
        ],
        "optionExplanations": [
            "Incorreta: migraria apenas um lado e violaria a cardinalidade N em PROJETO.",
            "Incorreta: três relacionamentos binários não equivalem semanticamente a um ternário.",
            "Incorreta: qtd pertence à combinação (fornecedor, peça, projeto).",
            "Incorreta: violaria a 1FN.",
            "Correta: aplicação direta do Passo 7 de Elmasri (9.1.7)."
        ]
    },
    {
        "id": "bd-eer-q17",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.9 Mapeamento EER (Passos 8A–8D)",
        "level": "Básico",
        "title": "Quando a Opção 8B (apenas subclasses) é proibida?",
        "stem": "Na Opção <strong>8B</strong> de Elmasri para mapear uma especialização <code>FUNCIONARIO -> {ENGENHEIRO, TECNICO}</code>, cria-se uma tabela para cada subclasse (replicando os atributos herdados de FUNCIONARIO) e <strong>não</strong> se cria tabela para a superclasse. Em qual cenário essa opção é <strong>inadequada</strong>?",
        "options": [
            "Quando a especialização é Total e Disjunta.",
            "Quando há poucos atributos específicos nas subclasses.",
            "Quando as consultas sempre filtram por uma única subclasse por vez.",
            "Quando a especialização é Parcial (há funcionários que não são nem engenheiros nem técnicos) ou Sobreposta (há funcionários que são ambos).",
            "Quando todas as subclasses usam a mesma chave primária da superclasse."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: a Opção 8B exige especialização Total (senão entidades só da superclasse ficam sem tabela) e Disjunta (senão entidades sobrepostas duplicam dados da superclasse).",
        "steps": [
            "Se for Parcial, onde armazenar um funcionário que é apenas auxiliar administrativo? Não existe tabela FUNCIONARIO na 8B!",
            "Se for Sobreposta, um funcionário que é engenheiro e técnico teria nome e salário duplicados em duas tabelas."
        ],
        "optionExplanations": [
            "Incorreta: Total + Disjunta é justamente o caso onde 8B funciona bem.",
            "Incorreta: quantidade de atributos específicos afeta 8C/8D (NULLs), não invalida 8B.",
            "Incorreta: isso na verdade favorece 8B.",
            "Correta: restrição clássica da opção 8B (Elmasri Cap. 9.2.1).",
            "Incorreta: todas as subclasses sempre herdam a PK da superclasse."
        ]
    },
    {
        "id": "bd-eer-q18",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.9 Mapeamento EER (Passos 8A–8D)",
        "level": "Intermediário",
        "title": "Escolha da estratégia para especialização Sobreposta em tabela única",
        "stem": "Uma universidade possui uma especialização <strong>Sobreposta (o)</strong> de <code>PESSOA(cpf, nome)</code> em <code>ALUNO(ra)</code> e <code>INSTRUTOR(registro)</code>. Sabendo que o arquiteto quer evitar <code>JOIN</code>s mantendo tudo em <strong>uma única tabela</strong>, qual opção do Passo 8 de Elmasri deve ser aplicada?",
        "options": [
            "Opção 8A (Superclasse + Subclasses), pois gera uma única tabela.",
            "Opção 8B (apenas tabelas das subclasses), pois elimina a tabela PESSOA.",
            "Opção 8C (um único atributo discriminador escalar 'tipo'), pois suporta sobreposição.",
            "Opção 9 (Categoria União).",
            "Opção 8D (relação única com múltiplos atributos booleanos: eh_aluno e eh_instrutor), além das colunas específicas ra e registro."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: para mapear especialização Sobreposta em uma única tabela sem perder a capacidade de múltiplos papéis, usa-se a Opção 8D (flags booleanas por subclasse).",
        "steps": [
            "8A gera 3 tabelas e 8B gera 2 tabelas — nenhuma das duas gera uma única tabela.",
            "8C usa um único campo discriminador escalar ('A' ou 'I'), não permitindo marcar ambos simultaneamente.",
            "8D adiciona flags booleanas independentes (eh_aluno, eh_instrutor), permitindo TRUE em ambas."
        ],
        "optionExplanations": [
            "Incorreta: 8A gera m + 1 = 3 tabelas.",
            "Incorreta: 8B gera m = 2 tabelas e falha em sobreposição.",
            "Incorreta: 8C é exclusiva para especializações Disjuntas.",
            "Incorreta: Passo 9 é para Categorias (múltiplas superclasses).",
            "Correta: definição exata da Opção 8D de Elmasri."
        ]
    },
    {
        "id": "bd-eer-q19",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.10 Anomalias e Diretrizes",
        "level": "Básico",
        "title": "Identificando a Anomalia de Exclusão",
        "stem": "Considere a tabela mal projetada <code>MATRICULA_UNICA(ra_aluno, nome_aluno, cod_curso, nome_curso, coordenador)</code> com PK <code>ra_aluno</code>. Quando o último aluno matriculado no curso <code>'Redes'</code> tranca sua matrícula e sua linha é removida via <code>DELETE</code>, todos os dados do curso <code>'Redes'</code> e seu coordenador somem do banco. Esse defeito é classificado como:",
        "options": [
            "Anomalia de Inserção.",
            "Anomalia de Modificação.",
            "Tupla espúria de junção.",
            "Anomalia de Exclusão (Remoção).",
            "Dependência multivalorada."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: perder informações legítimas de uma entidade secundária (Curso) ao remover a última instância de outra entidade (Aluno) é Anomalia de Exclusão.",
        "steps": [
            "A tabela mistura dados de ALUNO e de CURSO.",
            "Ao apagar o último aluno de um curso, o efeito colateral indesejado é a exclusão dos atributos do curso."
        ],
        "optionExplanations": [
            "Incorreta: anomalia de inserção seria não conseguir cadastrar um curso novo sem aluno.",
            "Incorreta: anomalia de modificação seria alterar o coordenador em várias linhas.",
            "Incorreta: tuplas espúrias ocorrem em decomposições com perda durante o JOIN.",
            "Correta: definição exata de Anomalia de Exclusão (Elmasri 15.1.2).",
            "Incorreta: refere-se à 4FN."
        ]
    },
    {
        "id": "bd-eer-q20",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.10 Anomalias e Diretrizes",
        "level": "Intermediário",
        "title": "Tuplas espúrias e Diretriz 4 de projeto",
        "stem": "Um desenvolvedor dividiu <code>EMP_PROJ(cpf, num_proj, horas, nome_emp, local_proj)</code> arbitrariamente em <code>R1(nome_emp, local_proj)</code> e <code>R2(cpf, num_proj, horas, local_proj)</code>. Ao tentar recompor a tabela original com <code>R1 NATURAL JOIN R2</code> pelo atributo comum <code>local_proj</code>, apareceram linhas combinando funcionários com projetos onde nunca trabalharam! Esse fenômeno chama-se:",
        "options": [
            "Integridade referencial em cascata.",
            "Herança múltipla em lattice.",
            "Dependência transitiva reversa.",
            "Decomposição preservadora de dependências.",
            "Geração de tuplas espúrias devido a uma junção com perda (lossy join) sobre atributo não-chave."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: decompor usando como atributo comum um campo que não é superchave em nenhuma das partes (como local_proj) gera tuplas espúrias (falsas) no JOIN.",
        "steps": [
            "Múltiplos projetos diferentes podem ocorrer no mesmo local_proj (ex.: 'São Paulo').",
            "Ao fazer NATURAL JOIN por local_proj, cada linha de R1 em 'São Paulo' casa com todas as linhas de R2 em 'São Paulo', criando combinações espúrias."
        ],
        "optionExplanations": [
            "Incorreta: integridade referencial garante validade de FK, não causa linhas falsas.",
            "Incorreta: conceito do EER.",
            "Incorreta: não existe esse termo para junção com perda.",
            "Incorreta: essa decomposição perdeu informação, não preservou.",
            "Correta: violação direta da Diretriz Informal 4 (Elmasri 15.1.4)."
        ]
    },
    {
        "id": "bd-eer-q21",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.11 DFs e Axiomas de Armstrong",
        "level": "Intermediário",
        "title": "Cálculo de Fecho de Atributos (X⁺) e Chave Candidata",
        "stem": "Seja a relação <code>R(A, B, C, D, E)</code> sujeita ao conjunto de dependências funcionais <code>F = { A → B, BC → D, D → E }</code>. Qual dos conjuntos abaixo é uma <strong>chave candidata</strong> de <code>R</code>?",
        "options": [
            "A",
            "AB",
            "AC",
            "BCD",
            "ABC"
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: (AC)+ = {A, C} -> {A, C, B} (via A→B) -> {A, C, B, D} (via BC→D) -> {A, C, B, D, E} (via D→E). Como nem A+ nem C+ cobrem R, AC é chave candidata!",
        "steps": [
            "A e C nunca aparecem do lado direito de nenhuma DF em F, logo TODA chave candidata precisa conter {A, C}.",
            "Calculamos (AC)+: começa em {A, C}; por A→B entra B ({A,B,C}); por BC→D entra D ({A,B,C,D}); por D→E entra E ({A,B,C,D,E} = R).",
            "A+ = {A, B} e C+ = {C}: nenhum subconjunto próprio de AC é superchave. Logo AC é a única chave candidata."
        ],
        "optionExplanations": [
            "Incorreta: A+ = {A, B}, faltam C, D e E.",
            "Incorreta: (AB)+ = {A, B}, faltam C, D e E.",
            "Correta: (AC)+ = {A, B, C, D, E} e é minimal.",
            "Incorreta: (BCD)+ = {B, C, D, E}, falta A.",
            "Incorreta: ABC é superchave, mas não é chave candidata pois possui o subconjunto próprio AC que já é superchave."
        ]
    },
    {
        "id": "bd-eer-q22",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.11 DFs e Axiomas de Armstrong",
        "level": "Avançado",
        "title": "Validade das regras de Armstrong e derivadas",
        "stem": "Considere as afirmações sobre inferência de Dependências Funcionais (Axiomas de Armstrong):<br>I. Se <code>X → Y</code> e <code>Y → Z</code>, então <code>X → Z</code> (Transitividade).<br>II. Se <code>AB → C</code>, então <code>A → C</code> e <code>B → C</code> (Decomposição à esquerda).<br>III. Se <code>X → Y</code> e <code>X → Z</code>, então <code>X → YZ</code> (União).<br>IV. Se <code>X → YZ</code>, então <code>X → Y</code> e <code>X → Z</code> (Decomposição à direita).<br>Quais afirmações são <strong>sempre verdadeiras</strong>?",
        "options": [
            "Apenas I e II.",
            "Apenas II e III.",
            "Apenas I, II e IV.",
            "Apenas II, III e IV.",
            "Apenas I, III e IV."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: Transitividade (I), União (III) e Decomposição à direita (IV) são válidas; decompor o lado ESQUERDO (II) é uma falácia clássica.",
        "steps": [
            "I é o Axioma IR3 (Transitividade) -> Verdadeira.",
            "II tenta decompor o determinante (AB → C não implica A → C! Ex.: (aluno, disc) → nota não implica aluno → nota) -> Falsa.",
            "III (União) e IV (Decomposição à direita) são regras derivadas válidas dos axiomas de Armstrong -> Verdadeiras."
        ],
        "optionExplanations": [
            "Incorreta: II é falsa.",
            "Incorreta: II é falsa e faltaram I e IV.",
            "Incorreta: II é falsa.",
            "Incorreta: II é falsa.",
            "Correta: I, III e IV são teoremas válidos de inferência de DFs."
        ]
    },
    {
        "id": "bd-eer-q23",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.12 Primeira Forma Normal (1FN)",
        "level": "Básico",
        "title": "Violação direta da 1FN por atributo multivalorado",
        "stem": "Uma tabela <code>CLIENTE(id_cli, nome, emails)</code> armazena na coluna <code>emails</code> strings como <code>'ana@x.com; ana2@y.com'</code> na mesma célula. Segundo o modelo relacional e as regras de normalização, essa tabela viola a <strong>1ª Forma Normal (1FN)</strong> porque:",
        "options": [
            "Possui dependência transitiva entre nome e emails.",
            "Contém valores não-atômicos (multivalorados) dentro de um mesmo atributo/célula.",
            "Sua chave primária é simples em vez de composta.",
            "Não possui chave estrangeira apontando para outra tabela.",
            "Usa VARCHAR em vez de CHAR."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: a 1FN exige que todo atributo contenha apenas valores atômicos (indivisíveis) e sem grupos repetitivos ou listas dentro da célula.",
        "steps": [
            "Armazenar múltiplos e-mails concatenados por ponto-e-vírgula em uma única coluna viola a atomicidade exigida pela 1FN.",
            "A correção consiste em criar uma tabela filha CLIENTE_EMAIL(id_cli, email) com PK composta (id_cli, email)."
        ],
        "optionExplanations": [
            "Incorreta: dependência transitiva diz respeito à 3FN.",
            "Correta: definição exata de violação da 1FN.",
            "Incorreta: chave simples é perfeitamente válida na 1FN (e já garante a 2FN).",
            "Incorreta: tabelas independentes não precisam de FK.",
            "Incorreta: tipos de string não definem a 1FN."
        ]
    },
    {
        "id": "bd-eer-q24",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.12 Primeira Forma Normal (1FN)",
        "level": "Intermediário",
        "title": "Normalização de grupo repetitivo aninhado (0FN → 1FN)",
        "stem": "Considere o registro não-normalizado <code>NOTA_FISCAL(num_nf, data_emissao, cnpj_cli, itens(cod_prod, desc_prod, qtd, preco_unit))</code>, onde <code>itens</code> é um grupo repetitivo de 1 a N produtos por nota. Ao normalizá-lo para a <strong>1FN</strong>, qual será a chave primária da nova tabela extraída <code>ITEM_NF</code>?",
        "options": [
            "Apenas num_nf.",
            "Apenas cod_prod.",
            "Apenas desc_prod.",
            "Apenas (qtd, preco_unit).",
            "(num_nf, cod_prod), herdando num_nf da nota pai como FK."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: na passagem 0FN → 1FN, o grupo repetitivo vira tabela filha cuja PK combina a PK da tabela pai (num_nf) com a chave local do item (cod_prod).",
        "steps": [
            "Remove-se o grupo repetitivo itens para uma nova tabela ITEM_NF.",
            "ITEM_NF recebe num_nf (FK -> NOTA_FISCAL) + cod_prod formando PK (num_nf, cod_prod)."
        ],
        "optionExplanations": [
            "Incorreta: impediria mais de 1 produto na mesma nota.",
            "Incorreta: impediria o mesmo produto de aparecer em notas fiscais diferentes.",
            "Incorreta: descrição não é chave de item nem única entre notas.",
            "Incorreta: quantidade e preço não identificam o item.",
            "Correta: padrão clássico de Machado Cap. 8 para 0FN -> 1FN."
        ]
    },
    {
        "id": "bd-eer-q25",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.13 Segunda Forma Normal (2FN)",
        "level": "Intermediário",
        "title": "Diagnóstico de dependência parcial na 2FN",
        "stem": "Seja a tabela em 1FN <code>HISTORICO(ra_aluno, cod_disciplina, ano_semestre, nome_disciplina, nota_final)</code> cuja única chave candidata é <code>(ra_aluno, cod_disciplina, ano_semestre)</code>. Sabendo que vale <code>cod_disciplina → nome_disciplina</code> e <code>(ra_aluno, cod_disciplina, ano_semestre) → nota_final</code>, qual é a forma normal máxima atual e o motivo?",
        "options": [
            "Está na 3FN, pois nome_disciplina não depende de outro atributo não-chave.",
            "Está na 2FN, porque nota_final depende de toda a chave.",
            "Está apenas na 0FN, pois tem 3 atributos na chave.",
            "Está apenas na 1FN (viola a 2FN), pois o atributo não-primo nome_disciplina possui dependência funcional parcial de apenas parte da chave (cod_disciplina).",
            "Está na BCNF, pois todo determinante é primo."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: nome_disciplina depende só de cod_disciplina (subconjunto próprio da chave composta), caracterizando Dependência Parcial — logo viola 2FN e fica apenas na 1FN.",
        "steps": [
            "A tabela não possui grupos repetitivos, logo está na 1FN.",
            "A chave candidata é composta por 3 atributos: {ra_aluno, cod_disciplina, ano_semestre}.",
            "Como cod_disciplina → nome_disciplina usa apenas 1/3 da chave, há dependência parcial -> viola 2FN!"
        ],
        "optionExplanations": [
            "Incorreta: não pode estar na 3FN sem antes satisfazer a 2FN.",
            "Incorreta: TODOS os atributos não-primos precisam depender totalmente da chave; nome_disciplina falha.",
            "Incorreta: ter chave composta não viola a 1FN.",
            "Correta: identificação precisa da violação da 2FN.",
            "Incorreta: cod_disciplina não é superchave."
        ]
    },
    {
        "id": "bd-eer-q26",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.13 Segunda Forma Normal (2FN)",
        "level": "Avançado",
        "title": "Atributo primo vs. tabela com chave simples na 2FN",
        "stem": "Analise duas afirmações sobre a 2ª Forma Normal (2FN):<br>(I) Toda relação na 1FN cuja chave primária é composta por <strong>um único atributo</strong> (e sem outras chaves candidatas compostas) está automaticamente na 2FN.<br>(II) Se a relação <code>R(A, B, C)</code> tem chave candidata <code>(A, B)</code> e DF <code>A → C</code>, para normalizá-la para 2FN devemos dividir em <code>R1(A, C)</code> e <code>R2(A, B)</code>. Essa avaliação é:",
        "options": [
            "Apenas (I) está correta.",
            "Apenas (II) está correta.",
            "Ambas (I) e (II) estão corretas.",
            "Nenhuma das duas está correta.",
            "Falsa em (I) porque a 2FN também proíbe dependências transitivas."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: chave simples não permite dependência parcial (I correta), e R1(A, C) + R2(A, B) elimina A → C preservando junção sem perda via A (II correta).",
        "steps": [
            "Se toda chave candidata tem tamanho 1, qualquer subconjunto próprio não-vazio não existe -> nenhuma dependência parcial é possível -> já está na 2FN.",
            "Em R(A,B,C) com PK(A,B) e A→C, extrair R1(A PK, C) e R2(A FK, B) remove a dependência parcial e garante R1∩R2 = A -> R1 (sem perda)."
        ],
        "optionExplanations": [
            "Incorreta: (II) também aplica perfeitamente a decomposição para 2FN.",
            "Incorreta: (I) é um teorema clássico de Elmasri 15.3.2.",
            "Correta: ambas as afirmações estão rigorosamente corretas.",
            "Incorreta: ambas são verdadeiras.",
            "Incorreta: dependências transitivas são tratadas pela 3FN, não pela 2FN."
        ]
    },
    {
        "id": "bd-eer-q27",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.14 Terceira Forma Normal (3FN)",
        "level": "Básico",
        "title": "Identificando Dependência Transitiva e Violação da 3FN",
        "stem": "Considere a tabela <code>FUNCIONARIO(cpf, nome, cod_cargo, nome_cargo, piso_salarial)</code> com PK simples <code>cpf</code> e as DFs: <code>cpf → nome, cod_cargo</code> e <code>cod_cargo → nome_cargo, piso_salarial</code>. Em qual forma normal máxima encontra-se essa tabela e qual é o próximo passo?",
        "options": [
            "Está na 3FN, pois cpf é chave simples.",
            "Está apenas na 1FN, porque há repetição de nome_cargo.",
            "Está na BCNF, porque todos os atributos dependem de cpf.",
            "Não está nem na 1FN, pois possui cinco colunas.",
            "Está na 2FN (chave simples impede dep. parcial), mas viola a 3FN devido à dependência transitiva cpf → cod_cargo → (nome_cargo, piso_salarial)."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: como a PK é simples (cpf), já está na 2FN; porém cod_cargo (não-primo) determina nome_cargo e piso_salarial (não-primos), violando a 3FN.",
        "steps": [
            "1FN: atributos atômicos -> OK.",
            "2FN: PK simples (cpf) -> automaticamente OK (sem dep. parcial).",
            "3FN: cod_cargo não é superchave e determina nome_cargo e piso_salarial (não-primos) -> Dependência Transitiva! Deve-se extrair CARGO(cod_cargo PK, nome_cargo, piso_salarial)."
        ],
        "optionExplanations": [
            "Incorreta: chave simples garante 2FN, não garante 3FN.",
            "Incorreta: já está na 2FN por não haver chave composta nem dependência parcial.",
            "Incorreta: cod_cargo → nome_cargo tem determinante não-superchave, violando 3FN e BCNF.",
            "Incorreta: número de colunas não viola 1FN.",
            "Correta: diagnóstico completo (1FN e 2FN atendidas, 3FN violada por transitividade)."
        ]
    },
    {
        "id": "bd-eer-q28",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.14 Terceira Forma Normal (3FN)",
        "level": "Intermediário",
        "title": "Atributos derivados e 3FN (Machado Cap. 8)",
        "stem": "Em uma tabela <code>VENDA_ITEM(id_venda, cod_prod, qtd, preco_unitario, subtotal)</code> onde <code>PK = (id_venda, cod_prod)</code>, <code>preco_unitario</code> é o preço congelado no ato da venda (depende de toda a chave) e <code>subtotal = qtd * preco_unitario</code>. Segundo Machado (Cap. 8), manter a coluna <code>subtotal</code> armazenada fisicamente nessa tabela:",
        "options": [
            "É obrigatório para atingir a 3FN.",
            "Viola a 3FN, pois subtotal é um atributo derivado/calculado dependente funcionalmente de outros atributos não-chave (qtd, preco_unitario).",
            "Viola apenas a 1FN por ser numérico decimal.",
            "Torna a tabela automaticamente na BCNF.",
            "Cria uma dependência multivalorada de 4FN."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: na abordagem de Machado, atributos calculados a partir de outros atributos não-chave da mesma tabela representam dependência transitiva ({qtd, preco_unitario} → subtotal), violando a 3FN.",
        "steps": [
            "(id_venda, cod_prod) → (qtd, preco_unitario) e (qtd, preco_unitario) → subtotal.",
            "Como {qtd, preco_unitario} não é superchave e subtotal não é primo, há dependência funcional entre não-chaves -> viola 3FN (risco de inconsistência se qtd mudar e subtotal não)."
        ],
        "optionExplanations": [
            "Incorreta: justamente o oposto — deve ser removido ou calculado em VIEW.",
            "Correta: regra clássica de Machado Cap. 8 sobre atributos calculados/derivados na 3FN.",
            "Incorreta: valores numéricos escalares são atômicos (1FN OK).",
            "Incorreta: piora a normalização, não melhora.",
            "Incorreta: é dependência funcional determinística, não multivalorada."
        ]
    },
    {
        "id": "bd-eer-q29",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.15 BCNF, Sem Perda e 4FN",
        "level": "Avançado",
        "title": "Relação em 3FN que viola a BCNF",
        "stem": "Considere <code>ORIENTACAO(aluno, area, orientador)</code> onde: (1) cada aluno pode ter vários orientadores em áreas distintas, mas apenas um orientador por área -> <code>(aluno, area) → orientador</code>; (2) cada orientador atua exclusivamente em uma única área -> <code>orientador → area</code>; logo <code>(aluno, orientador)</code> também é chave candidata. Sobre essa relação, afirma-se corretamente que:",
        "options": [
            "Não está nem na 2FN, pois orientador → area é parcial em relação a (aluno, orientador).",
            "Está na BCNF, pois todos os determinantes são atributos primos.",
            "Está na 4FN, mas não na 3FN.",
            "Está na 3FN (pois area é atributo primo), mas NÃO está na BCNF (pois o determinante orientador não é superchave).",
            "Deve ser decomposta em R1(aluno, area) e R2(aluno, orientador), perdendo orientador → area sem prejuízo."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: como todas as chaves são (aluno,area) e (aluno,orientador), todos os 3 atributos são primos. Assim, orientador → area é aceito pela 3FN, mas viola a BCNF porque orientador não é superchave.",
        "steps": [
            "2FN: nenhum atributo não-primo existe (todos são primos) -> 2FN OK.",
            "3FN: na DF orientador → area, area é atributo primo -> 3FN OK!",
            "BCNF: exige que o lado esquerdo (orientador) seja superchave; orientador+ = {orientador, area} ≠ R -> VIOLA BCNF!",
            "Decomposição BCNF correta sem perda: R1(orientador, area) e R2(aluno, orientador)."
        ],
        "optionExplanations": [
            "Incorreta: 2FN exige que atributos NÃO-PRIMOS não tenham dep. parcial; aqui area É primo!",
            "Incorreta: BCNF exige que o determinante seja SUPERCHAVE (não basta ser primo).",
            "Incorreta: 4FN é estritamente mais forte que BCNF e 3FN.",
            "Correta: caso clássico de Elmasri 15.5 diferenciando 3FN de BCNF.",
            "Incorreta: R1(aluno, area) e R2(aluno, orientador) teria interseção {aluno}, que não é superchave de nenhuma delas (junção COM perda!)."
        ]
    },
    {
        "id": "bd-eer-q30",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.15 BCNF, Sem Perda e 4FN",
        "level": "Avançado",
        "title": "Condição matemática de Decomposição Sem Perda (Lossless Join)",
        "stem": "Seja <code>R(A, B, C, D)</code> com <code>F = { A → B, C → D }</code>. Um projetista propõe decompor <code>R</code> em <code>R1(A, B, C)</code> e <code>R2(C, D)</code>. Utilizando o critério formal de Junção Sem Perda (Elmasri Cap. 16.2), essa decomposição binária:",
        "options": [
            "É sem perda (lossless), porque a interseção R1 ∩ R2 = {C} determina todos os atributos de R2 (C → CD).",
            "É com perda (lossy), porque R1 ∩ R2 = {C} não determina A nem B.",
            "É com perda, porque sempre é preciso que R1 ∩ R2 seja superchave de R1 E de R2 simultaneamente.",
            "É inválida porque R1 e R2 compartilham uma coluna.",
            "Gera tuplas espúrias sempre que C for chave primária de R2."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: pela propriedade NJB (Lossless Join), R1 e R2 têm junção sem perda se (R1 ∩ R2) → R1 OU (R1 ∩ R2) → R2. Como C → D, C+ em R2 é {C, D} = R2!",
        "steps": [
            "Calculamos a interseção: R1 ∩ R2 = {A,B,C} ∩ {C,D} = {C}.",
            "Testamos se C é superchave de R1 ou de R2: usando C → D e C → C (reflexividade), temos C → {C, D} = R2.",
            "Como (R1 ∩ R2) é superchave de R2, a junção R1 ⋈ R2 é garantidamente SEM PERDA!"
        ],
        "optionExplanations": [
            "Correta: basta determinar uma das duas relações (R1 OU R2).",
            "Incorreta: não precisa determinar R1 se já determina R2.",
            "Incorreta: o conectivo lógico da condição é OU, não E.",
            "Incorreta: compartilhar ao menos uma coluna chave é exatamente o que permite o JOIN sem produto cartesiano.",
            "Incorreta: justamente por C ser PK de R2, não há tuplas espúrias."
        ]
    }
]


CERTO_ERRADO_BD3 = [
    {
        "id": "bd-eer-ce1",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.1 Subclasses e Herança",
        "statement": "No Modelo ER Estendido (EER), uma subclasse herda todos os atributos (inclusive a chave primária) e todos os relacionamentos dos quais sua superclasse participa, podendo ainda acrescentar atributos e relacionamentos próprios.",
        "answer": True,
        "steps": [
            "Pela relação É-UM (IS-A), cada instância da subclasse é a própria instância da superclasse vista em um papel especializado.",
            "Portanto, a herança no EER abrange tanto os atributos quanto os relacionamentos definidos na superclasse (e nas ancestrais, transitivamente)."
        ],
        "keyPoint": "Subclasse EER herda atributos, chave e relacionamentos da superclasse sem duplicá-los."
    },
    {
        "id": "bd-eer-ce2",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.3 / 3.4 Restrições EER",
        "statement": "Uma especialização marcada com o círculo 'd' (Disjunta) e linha dupla (Total) permite que uma ocorrência da superclasse não pertença a nenhuma das subclasses mostradas.",
        "answer": False,
        "steps": [
            "A linha dupla indica especialização TOTAL: toda ocorrência da superclasse deve pertencer a PELO MENOS uma subclasse.",
            "Combinando Total (linha dupla) com Disjunta ('d'), cada entidade da superclasse pertence a EXATAMENTE uma subclasse (nem zero, nem duas)."
        ],
        "keyPoint": "Linha dupla (Total) + 'd' (Disjunta) = partição exata (exatamente 1 subclasse por entidade)."
    },
    {
        "id": "bd-eer-ce3",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.5 Categorias (Tipo União)",
        "statement": "Em uma Categoria (círculo com 'U') formada pela união de três superclasses distintas (ex.: PESSOA, BANCO e EMPRESA formando PROPRIETARIO), cada ocorrência da categoria herda atributos apenas da superclasse específica à qual pertence (herança seletiva).",
        "answer": True,
        "steps": [
            "Diferentemente da herança múltipla (interseção, onde a instância pertence a todas as superclasses), na Categoria cada instância pertence a exatamente uma das superclasses unidas.",
            "Logo, ela recebe apenas os atributos da superclasse de origem — fenômeno chamado por Elmasri de herança seletiva."
        ],
        "keyPoint": "Categoria ('U') = união de tipos distintos com herança seletiva."
    },
    {
        "id": "bd-eer-ce4",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.6 Agregação ER/EER",
        "statement": "No MER tradicional, é permitido ligar diretamente um losango de relacionamento a outro losango de relacionamento sem utilizar o conceito de agregação (entidade associativa).",
        "answer": False,
        "steps": [
            "No MER puro, arestas de relacionamento conectam exclusivamente retângulos (entidades) a losangos (relacionamentos).",
            "Quando um relacionamento precisa se associar a outro relacionamento ou entidade, encapsulamo-lo via Agregação (entidade associativa)."
        ],
        "keyPoint": "Agregação existe justamente porque relacionamentos não podem se ligar diretamente a outros relacionamentos no MER básico."
    },
    {
        "id": "bd-eer-ce5",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.7 Mapeamento ER→Rel Passos 1–3",
        "statement": "Ao mapear uma entidade fraca (Passo 2 de Elmasri), sua chave primária na tabela relacional gerada deve ser composta pela chave primária da entidade forte proprietária (importada como FK) combinada com a chave parcial da entidade fraca.",
        "answer": True,
        "steps": [
            "A chave parcial (discriminador) identifica a entidade fraca apenas dentro do contexto de seu dono (ex.: nº do dependente ou quarto do hotel).",
            "Somente a combinação (PK_dono, chave_parcial) garante unicidade global na tabela relacional."
        ],
        "keyPoint": "PK de Entidade Fraca = (FK_entidade_forte, chave_parcial)."
    },
    {
        "id": "bd-eer-ce6",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.8 Mapeamento ER→Rel Passos 4–7",
        "statement": "Em um relacionamento binário com cardinalidade 1:N entre DEPARTAMENTO (lado 1) e FUNCIONARIO (lado N), a chave estrangeira deve ser adicionada na tabela DEPARTAMENTO apontando para FUNCIONARIO.",
        "answer": False,
        "steps": [
            "Se colocássemos cpf_func dentro de DEPARTAMENTO, um departamento com N funcionários precisaria de uma coluna multivalorada (violando a 1FN) ou repetiria linhas do departamento.",
            "Pelo Passo 4 de Elmasri, a FK do lado 1 vai SEMPRE para a tabela do lado N (num_depto entra em FUNCIONARIO)."
        ],
        "keyPoint": "No relacionamento 1:N, a chave estrangeira migra sempre para o lado N."
    },
    {
        "id": "bd-eer-ce7",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.9 Mapeamento EER (Passo 8)",
        "statement": "A estratégia 8A de Elmasri (criar uma tabela para a superclasse e uma tabela para cada subclasse com PK igual à FK da superclasse) funciona corretamente para qualquer combinação de restrições EER (Total ou Parcial, Disjunta ou Sobreposta).",
        "answer": True,
        "steps": [
            "Entidades que não pertencem a nenhuma subclasse (Parcial) existem normalmente na tabela da superclasse.",
            "Entidades que pertencem a múltiplas subclasses (Sobreposta) têm uma linha na superclasse e uma linha em cada subclasse aplicável, sem duplicar atributos comuns."
        ],
        "keyPoint": "Estratégia 8A (m+1 tabelas) é universal e preserva a normalização em todas as combinações EER."
    },
    {
        "id": "bd-eer-ce8",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.11 DFs e Armstrong",
        "statement": "Se a dependência funcional composta AB → C é válida em uma relação R, então podemos aplicar decomposição para concluir necessariamente que A → C e B → C também são válidas.",
        "answer": False,
        "steps": [
            "Pelos axiomas de Armstrong, a decomposição só é válida do lado DIREITO da seta (X → YZ implica X → Y e X → Z).",
            "Do lado ESQUERDO, remover um atributo do determinante quebra a dependência: por exemplo, (aluno, disciplina) → nota não implica aluno → nota."
        ],
        "keyPoint": "Decomposição vale apenas no lado direito (determinado), nunca no lado esquerdo (determinante)."
    },
    {
        "id": "bd-eer-ce9",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.13 / 3.14 2FN e 3FN",
        "statement": "Toda tabela que já está na 1FN e possui apenas uma chave candidata simples (formada por um único atributo) está automaticamente na 2FN, mas ainda pode violar a 3FN se houver dependência transitiva entre atributos não-primos.",
        "answer": True,
        "steps": [
            "Dependência parcial exige que um atributo não-primo dependa de um subconjunto próprio não-vazio da chave; chave de tamanho 1 não tem subconjuntos próprios não-vazios -> 2FN garantida.",
            "Porém, se PK → X → Y com X e Y não-primos (X não-superchave), a tabela viola a 3FN por dependência transitiva."
        ],
        "keyPoint": "Chave simples + 1FN => 2FN garantida, porém não garante 3FN."
    },
    {
        "id": "bd-eer-ce10",
        "category": "bd-eer-mapeamento",
        "subtopic": "3.15 BCNF vs 3FN",
        "statement": "Toda relação que satisfaz a Terceira Forma Normal (3FN) também satisfaz automaticamente a Forma Normal de Boyce-Codd (BCNF), pois ambas proíbem exatamente o mesmo conjunto de dependências funcionais.",
        "answer": False,
        "steps": [
            "A 3FN aceita uma DF não-trivial X → A quando X não é superchave DESDE QUE A seja um atributo primo (parte de alguma chave candidata).",
            "A BCNF remove essa tolerância e exige que X seja superchave em TODA DF não-trivial X → A. Logo, toda tabela BCNF está na 3FN, mas nem toda 3FN está na BCNF."
        ],
        "keyPoint": "BCNF ⊂ 3FN: BCNF é estritamente mais restritiva quando há chaves candidatas compostas sobrepostas."
    }
]


CLASSICAL_BD3 = [
    {
        "id": "bd-eer-cl1",
        "module": "bd-eer-mapeamento",
        "source": "Elmasri Cap. 8 & Cap. 9 (Passos 1–9) — Projeto Completo de Frota & Seguros (EER → SQL DDL)",
        "title": "Mapeamento Completo EER → Relacional: Especialização, Categoria (U), N:M e Multivalorado",
        "problem": (
            "Converta para DDL SQL normalizado um diagrama EER de locadora contendo: "
            "(1) Entidade forte `VEICULO(placa PK, modelo, ano)` com atributo multivalorado `cores`; "
            "(2) Especialização Disjunta e Total (`d`, linha dupla) de `VEICULO` em `CARRO(portas)` e `CAMINHAO(eixos, tara)`; "
            "(3) Categoria (`U`) `PROPRIETARIO` formada pela união parcial de `PESSOA(cpf PK, nome)` e `EMPRESA(cnpj PK, razao_social)`, onde cada `VEICULO` pertence a 1 `PROPRIETARIO` (`1:N`); "
            "(4) Relacionamento `N:M` `REVISAO(data_rev, custo)` entre `VEICULO` e `OFICINA(cnpj_ofic PK, nome_ofic)`."
        ),
        "idea": (
            "Aplicamos os passos de Elmasri na ordem exata: Passo 1 para entidades fortes (`VEICULO`, `PESSOA`, `EMPRESA`, `OFICINA`); Passo 6 para o multivalorado `cores` (`VEICULO_COR`); "
            "Passo 9 criando chave substituta `id_proprietario` para a categoria `PROPRIETARIO` (unificando `cpf` e `cnpj`) e ligando `VEICULO` via `1:N` (Passo 4); "
            "Passo 8A (ou 8B, já que é Total+Disjunta — adotamos 8A para manter `VEICULO` único como alvo das FKs de `VEICULO_COR` e `REVISAO`); e Passo 5 para `REVISAO`."
        ),
        "code": """-- 1. Passo 9 (Categoria U): Chave substituta para unificar PESSOA e EMPRESA
CREATE TABLE PROPRIETARIO (
    id_proprietario SERIAL PRIMARY KEY,
    tipo_dono       CHAR(1) NOT NULL CHECK (tipo_dono IN ('P', 'E'))
);

CREATE TABLE PESSOA (
    cpf             CHAR(11)     PRIMARY KEY,
    nome            VARCHAR(100) NOT NULL,
    id_proprietario INT          UNIQUE REFERENCES PROPRIETARIO(id_proprietario)
);

CREATE TABLE EMPRESA (
    cnpj            CHAR(14)     PRIMARY KEY,
    razao_social    VARCHAR(120) NOT NULL,
    id_proprietario INT          UNIQUE REFERENCES PROPRIETARIO(id_proprietario)
);

-- 2. Passo 1 + Passo 4 (1:N com PROPRIETARIO) + Passo 8A (Superclasse)
CREATE TABLE VEICULO (
    placa           CHAR(7)     PRIMARY KEY,
    modelo          VARCHAR(60) NOT NULL,
    ano             INT         NOT NULL CHECK (ano >= 1980),
    tipo_veic       CHAR(1)     NOT NULL CHECK (tipo_veic IN ('C', 'K')),
    id_proprietario INT         NOT NULL REFERENCES PROPRIETARIO(id_proprietario)
);

-- 3. Passo 8A (Subclasses Disjuntas e Totais herdando PK=FK de VEICULO)
CREATE TABLE CARRO (
    placa  CHAR(7) PRIMARY KEY REFERENCES VEICULO(placa) ON DELETE CASCADE,
    portas INT     NOT NULL CHECK (portas BETWEEN 2 AND 5)
);

CREATE TABLE CAMINHAO (
    placa CHAR(7)       PRIMARY KEY REFERENCES VEICULO(placa) ON DELETE CASCADE,
    eixos INT           NOT NULL CHECK (eixos >= 2),
    tara  NUMERIC(10,2) NOT NULL
);

-- 4. Passo 6 (Atributo multivalorado 'cores' de VEICULO)
CREATE TABLE VEICULO_COR (
    placa CHAR(7)     NOT NULL REFERENCES VEICULO(placa) ON DELETE CASCADE,
    cor   VARCHAR(30) NOT NULL,
    PRIMARY KEY (placa, cor)
);

-- 5. Passo 1 (OFICINA) + Passo 5 (Relacionamento N:M REVISAO)
CREATE TABLE OFICINA (
    cnpj_ofic CHAR(14)     PRIMARY KEY,
    nome_ofic VARCHAR(100) NOT NULL
);

CREATE TABLE REVISAO (
    placa     CHAR(7)       NOT NULL REFERENCES VEICULO(placa),
    cnpj_ofic CHAR(14)      NOT NULL REFERENCES OFICINA(cnpj_ofic),
    data_rev  DATE          NOT NULL,
    custo     NUMERIC(10,2) NOT NULL CHECK (custo >= 0),
    PRIMARY KEY (placa, cnpj_ofic, data_rev)
);""",
        "trace": (
            "Decisões de mapeamento passo a passo:\n"
            "• Por que 8A e não 8B mesmo sendo Total+Disjunta? Porque VEICULO participa de 1:N (PROPRIETARIO), N:M (REVISAO) e tem multivalorado (VEICULO_COR): manter VEICULO na 8A evita duplicar FKs para CARRO e CAMINHAO.\n"
            "• Categoria PROPRIETARIO: id_proprietario é UNIQUE e opcional (NULL permitido) em PESSOA e EMPRESA porque a categoria é parcial.\n"
            "• REVISAO N:M: inclui data_rev na PK composta para permitir que o mesmo veículo faça múltiplas revisões na mesma oficina em datas diferentes."
        )
    },
    {
        "id": "bd-eer-cl2",
        "module": "bd-eer-mapeamento",
        "source": "Machado Cap. 8 (pp. 180-198) & Elmasri Cap. 15 — Pipeline Completo de Normalização (0FN → 1FN → 2FN → 3FN)",
        "title": "Normalização Completa de Ordem de Serviço (0FN até 3FN sem Perda)",
        "problem": (
            "Normalize até a 3FN a ficha não-normalizada `ORDEM_SERVICO_0FN(num_os, data_abertura, cpf_cli, nome_cli, cep_cli, cidade_cli, uf_cli, itens[{cod_serv, desc_serv, valor_tabela, qtd, subtotal}])`, "
            "considerando as DFs: `num_os → data_abertura, cpf_cli`; `cpf_cli → nome_cli, cep_cli`; `cep_cli → cidade_cli, uf_cli`; `cod_serv → desc_serv, valor_tabela`; `(num_os, cod_serv) → qtd`; e `subtotal = qtd * valor_tabela`."
        ),
        "idea": (
            "1FN: extrair o grupo repetitivo `itens` para `ITEM_OS` com PK `(num_os, cod_serv)`.\n"
            "2FN: em `ITEM_OS`, `cod_serv → desc_serv, valor_tabela` é dependência parcial -> extrair `SERVICO(cod_serv PK, desc_serv, valor_tabela)`.\n"
            "3FN: em `ORDEM_SERVICO`, remover a cadeia transitiva `num_os → cpf_cli → nome_cli, cep_cli → cidade_cli, uf_cli` criando `CLIENTE` e `CEP_CIDADE`; em `ITEM_OS`, remover o atributo derivado `subtotal`."
        ),
        "code": """-- Resultado Final Normalizado na 3FN (Junção Sem Perda garantida):

CREATE TABLE CEP_CIDADE (
    cep    CHAR(8)     PRIMARY KEY,
    cidade VARCHAR(60) NOT NULL,
    uf     CHAR(2)     NOT NULL
);

CREATE TABLE CLIENTE (
    cpf_cli  CHAR(11)     PRIMARY KEY,
    nome_cli VARCHAR(100) NOT NULL,
    cep      CHAR(8)      NOT NULL REFERENCES CEP_CIDADE(cep)
);

CREATE TABLE ORDEM_SERVICO (
    num_os        INT      PRIMARY KEY,
    data_abertura DATE     NOT NULL,
    cpf_cli       CHAR(11) NOT NULL REFERENCES CLIENTE(cpf_cli)
);

CREATE TABLE SERVICO (
    cod_serv     INT           PRIMARY KEY,
    desc_serv    VARCHAR(100)  NOT NULL,
    valor_tabela NUMERIC(10,2) NOT NULL CHECK (valor_tabela >= 0)
);

CREATE TABLE ITEM_OS (
    num_os   INT NOT NULL REFERENCES ORDEM_SERVICO(num_os) ON DELETE CASCADE,
    cod_serv INT NOT NULL REFERENCES SERVICO(cod_serv),
    qtd      INT NOT NULL CHECK (qtd > 0),
    -- subtotal removido (3FN: derivado de qtd * valor_tabela; calculavel via VIEW!)
    PRIMARY KEY (num_os, cod_serv)
);""",
        "trace": (
            "Trilha de verificação das Formas Normais:\n"
            "• 0FN → 1FN: Removido grupo repetitivo `itens[]` para `ITEM_OS(num_os, cod_serv, ...)`.\n"
            "• 1FN → 2FN: Removida dep. parcial `cod_serv → desc_serv, valor_tabela` para `SERVICO`.\n"
            "• 2FN → 3FN: Quebradas transitividades `num_os → cpf_cli` (`CLIENTE`), `cpf_cli → cep` (`CEP_CIDADE`) e removido campo derivado `subtotal`.\n"
            "• Teste Sem Perda: Todas as decomposições compartilham a PK da nova tabela extraída (interseção é superchave), garantindo zero tuplas espúrias."
        )
    }
]


SIMULADO_BD3 = {
    "id": "bd-sim-3",
    "title": "Simulado Oficial MPIBD 03 — MER Estendido, Mapeamento e Normalização",
    "subtitle": "Avaliação integrada (10,0 pts): especialização/generalização (d/o, Total/Parcial), categorias (U), agregação, mapeamento ER/EER → Relacional, DFs, Armstrong e 1FN–BCNF.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "bd-s3-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Restrições Disjunta/Sobreposta e Total/Parcial no EER",
            "prompt": "<p>Em um diagrama EER de uma clínica médica, toda <code>PESSOA</code> cadastrada deve ser obrigatoriamente <code>PACIENTE</code>, <code>MEDICO</code> ou <code>ATENDENTE</code>, sabendo-se que um médico ou atendente também pode ser atendido como paciente na mesma clínica. Como essa especialização deve ser anotada?</p>",
            "code": "",
            "options": [
                "Linha simples (Parcial) e círculo 'd' (Disjunta).",
                "Linha dupla (Total) e círculo 'd' (Disjunta).",
                "Linha simples (Parcial) e círculo 'o' (Sobreposta).",
                "Linha dupla (Total) e círculo 'o' (Sobreposta).",
                "Círculo 'U' (Categoria) com entidade fraca."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: 'toda pessoa deve ser...' exige linha dupla (Total), e acumular papéis exige 'o'.",
                "Incorreta: 'd' proibiria um médico de ser também paciente.",
                "Incorreta: linha simples permitiria uma pessoa sem nenhum dos três papéis.",
                "Correta! Total (linha dupla: toda pessoa tem ao menos um papel) + Sobreposta ('o': pode acumular Médico e Paciente).",
                "Incorreta: PESSOA é uma única superclasse sendo especializada."
            ]
        },
        {
            "id": "bd-s3-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Generalização Bottom-Up vs. Especialização Top-Down",
            "prompt": "<p>Um projetista unificou duas entidades preexistentes — <code>CONTA_FISICA(id, saldo, cpf)</code> e <code>CONTA_JURIDICA(id, saldo, cnpj)</code> — criando uma superclasse comum <code>CONTA(id, saldo)</code> acima delas. Esse processo de modelagem é denominado:</p>",
            "code": "",
            "options": [
                "Generalização (Bottom-Up).",
                "Especialização (Top-Down).",
                "Agregação de relacionamento N:M.",
                "Desnormalização física.",
                "Decomposição em 4FN."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Partir de entidades específicas existentes e abstrair atributos comuns em uma superclasse é Generalização (Bottom-Up).",
                "Incorreta: Especialização (Top-Down) parte da superclasse para definir subclasses.",
                "Incorreta: agregação encapsula um relacionamento como entidade.",
                "Incorreta: não envolve redundância física intencional.",
                "Incorreta: refere-se a dependências multivaloradas."
            ]
        },
        {
            "id": "bd-s3-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Herança Múltipla vs. Categoria (Tipo União)",
            "prompt": "<p>No EER, qual é a principal diferença semântica entre uma <strong>Categoria (<code>U</code>)</strong> e uma <strong>Subclasse de Herança Múltipla</strong>?</p>",
            "code": "",
            "options": [
                "Na Categoria, a subclasse herda todos os atributos de todas as superclasses simultaneamente.",
                "Na Herança Múltipla, cada instância da subclasse pertence a todas as superclasses (interseção); na Categoria (U), pertence a apenas uma das superclasses (união com herança seletiva).",
                "Categorias nunca podem ter chave primária quando mapeadas para SQL.",
                "Herança Múltipla só existe quando as superclasses têm nomes idênticos.",
                "Não há diferença semântica; 'U' é apenas um sinônimo gráfico para 'o'."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: herdar de todas simultaneamente ocorre na Herança Múltipla, não na Categoria.",
                "Correta! Herança Múltipla = interseção (E); Categoria 'U' = união (OU) com herança seletiva.",
                "Incorreta: no Passo 9, categorias ganham chave substituta (surrogate key) ou herdam chave comum.",
                "Incorreta: superclasses têm nomes distintos (ex.: ALUNO e FUNCIONARIO).",
                "Incorreta: 'o' aplica-se a subclasses de uma única superclasse; 'U' une múltiplas superclasses."
            ]
        },
        {
            "id": "bd-s3-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Agregação no Modelo ER/EER",
            "prompt": "<p>Em um sistema acadêmico, <code>ALUNO</code> matricula-se em <code>DISCIPLINA</code> (N:M) gerando o vínculo <code>MATRICULA</code>, e cada matrícula pode originar múltiplos <code>REGISTRO_FALTA</code> (1:N). Qual recurso do MER/EER permite ligar <code>REGISTRO_FALTA</code> diretamente a <code>MATRICULA</code>?</p>",
            "code": "",
            "options": [
                "Especialização parcial.",
                "Atributo multivalorado simples.",
                "Agregação (entidade associativa).",
                "Axioma da transitividade.",
                "Forma Normal de Boyce-Codd."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: especialização trata de relação É-UM.",
                "Incorreta: não modela um relacionamento ligado a outra entidade com atributos próprios.",
                "Correta! A agregação encapsula o relacionamento N:M como entidade associativa para que ele possa participar de outros relacionamentos.",
                "Incorreta: axioma de dependências funcionais.",
                "Incorreta: critério de normalização."
            ]
        },
        {
            "id": "bd-s3-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Mapeamento ER → Relacional (Passos 1–7)",
            "prompt": "<p>Considere um relacionamento binário <strong>1:N</strong> entre <code>AUTOR(id_autor)</code> (lado 1) e <code>ARTIGO(id_artigo)</code> (lado N), além de um atributo multivalorado <code>palavras_chave</code> em <code>ARTIGO</code>. Aplicando o algoritmo de Elmasri, o esquema relacional correto contém:</p>",
            "code": "",
            "options": [
                "Uma FK id_artigo dentro de AUTOR e uma coluna string palavras_chave dentro de ARTIGO.",
                "Três tabelas (AUTOR, ARTIGO, ESCREVE) para o 1:N e nenhuma para palavras_chave.",
                "Apenas duas tabelas, guardando palavras_chave como lista separada por vírgulas em ARTIGO.",
                "Apenas uma tabela fundindo AUTOR e ARTIGO.",
                "FK id_autor dentro de ARTIGO (Passo 4) e uma nova tabela ARTIGO_PALAVRA_CHAVE(id_artigo, palavra) com PK composta (Passo 6)."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: inverte a FK do 1:N para o lado 1 e viola a 1FN com multivalorado na mesma tabela.",
                "Incorreta: 1:N não exige tabela associativa intermediária e multivalorado exige tabela própria.",
                "Incorreta: lista separada por vírgulas viola a atomicidade da 1FN.",
                "Incorreta: fusão em 1:N gera redundância massiva de dados do autor.",
                "Correta! Passo 4 põe FK no lado N (ARTIGO) e Passo 6 cria tabela filha com PK composta para o multivalorado."
            ]
        },
        {
            "id": "bd-s3-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Estratégias do Passo 8 (EER → Relacional)",
            "prompt": "<p>Em qual situação a estratégia <strong>8B</strong> de Elmasri (criar tabelas apenas para as subclasses, omitindo a tabela da superclasse) é válida <strong>sem causar perda de instâncias nem duplicação dos atributos da superclasse</strong>?</p>",
            "code": "",
            "options": [
                "Apenas quando a especialização é Total e Disjunta.",
                "Apenas quando a especialização é Parcial e Disjunta.",
                "Apenas quando a especialização é Total e Sobreposta.",
                "Apenas quando a especialização é Parcial e Sobreposta.",
                "Em qualquer especialização, desde que haja no mínimo 3 subclasses."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Total garante que nenhuma instância fique órfã sem tabela, e Disjunta garante que nenhuma instância seja replicada em múltiplas subclasses.",
                "Incorreta: sendo Parcial, instâncias exclusivas da superclasse não teriam onde ser inseridas.",
                "Incorreta: sendo Sobreposta, atributos da superclasse seriam duplicados em duas tabelas.",
                "Incorreta: sofre de ambos os problemas.",
                "Incorreta: o número de subclasses não resolve perda nem duplicação."
            ]
        },
        {
            "id": "bd-s3-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Anomalias de Atualização em Esquemas Não Normalizados",
            "prompt": "<p>Na tabela <code>ALUNO_CURSO(ra, nome_aluno, cod_curso, nome_curso)</code> (PK = <code>ra</code>), não é possível cadastrar um novo curso recém-aprovado pelo MEC enquanto nenhum aluno se matricular nele, porque <code>ra</code> não pode ser <code>NULL</code>. Esse problema é um exemplo clássico de:</p>",
            "code": "",
            "options": [
                "Anomalia de Modificação.",
                "Anomalia de Inserção.",
                "Anomalia de Exclusão.",
                "Tupla espúria de junção.",
                "Violação de chave estrangeira em cascata."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: anomalia de modificação ocorre ao atualizar um valor repetido em múltiplas linhas.",
                "Correta! A impossibilidade de inserir fatos sobre uma entidade (Curso) sem inventar dados de outra (Aluno) é Anomalia de Inserção.",
                "Incorreta: anomalia de exclusão ocorre ao perder dados do curso quando o último aluno é deletado.",
                "Incorreta: tuplas espúrias ocorrem em JOIN de decomposição com perda.",
                "Incorreta: não há tabela referenciada por FK causando erro aqui; é violação de PK NOT NULL."
            ]
        },
        {
            "id": "bd-s3-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Fecho de Atributos e Chaves Candidatas (Armstrong)",
            "prompt": "<p>Considere <code>R(A, B, C, D)</code> e o conjunto de dependências funcionais <code>F = { A → B, B → C, C → A }</code>. Quantas e quais são as <strong>chaves candidatas</strong> de <code>R</code>?</p>",
            "code": "",
            "options": [
                "Apenas uma: AD.",
                "Duas: AD e BD.",
                "Três: AD, BD e CD.",
                "Apenas uma: ABCD.",
                "Três: A, B e C."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: como B→C→A e C→A→B, BD+ e CD+ também geram todo R!",
                "Incorreta: esqueceu CD, pois C+ = {C, A, B}.",
                "Correta! D nunca aparece do lado direito (logo D está em toda chave). Como A+={A,B,C}, B+={A,B,C} e C+={A,B,C}, temos exatamente 3 chaves candidatas: AD, BD e CD.",
                "Incorreta: ABCD é superchave, não é minimal.",
                "Incorreta: A+, B+ e C+ não alcançam D."
            ]
        },
        {
            "id": "bd-s3-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Diagnóstico de 1FN, 2FN e 3FN",
            "prompt": "<p>A relação <code>EMP_DEP(cpf, nome_emp, salario, num_dep, nome_dep)</code> possui PK simples <code>cpf</code>, valores todos atômicos e as DFs <code>cpf → nome_emp, salario, num_dep</code> e <code>num_dep → nome_dep</code>. Qual a forma normal mais alta que <code>EMP_DEP</code> satisfaz?</p>",
            "code": "",
            "options": [
                "0FN (não normalizada).",
                "1FN (viola a 2FN).",
                "3FN (e BCNF).",
                "2FN (satisfaz 1FN e 2FN, mas viola a 3FN).",
                "4FN."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: não há grupos repetitivos nem atributos não-atômicos.",
                "Incorreta: como a única chave candidata é simples (cpf), não há dependência parcial; logo está na 2FN.",
                "Incorreta: num_dep não é superchave e nome_dep não é primo -> viola 3FN (dependência transitiva).",
                "Correta! Atende 1FN e 2FN (PK simples), mas falha na 3FN por cpf → num_dep → nome_dep.",
                "Incorreta: se falha na 3FN, também falha na BCNF e na 4FN."
            ]
        },
        {
            "id": "bd-s3-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "BCNF e Junção Sem Perda",
            "prompt": "<p>Sobre as propriedades formais da 3FN e da BCNF (Elmasri Cap. 15 e 16), assinale a afirmação <strong>CORRETA</strong>:</p>",
            "code": "",
            "options": [
                "Uma relação R está na BCNF se, para toda dependência funcional não-trivial X → A em R, X for uma superchave de R.",
                "Toda decomposição em BCNF garante simultaneamente junção sem perda e preservação de todas as dependências funcionais.",
                "Uma decomposição R = R1 ∪ R2 possui junção sem perda se R1 ∩ R2 = ∅.",
                "Na 3FN, nenhum atributo primo pode aparecer do lado direito de uma dependência funcional de não-superchave.",
                "A BCNF é mais fraca (menos restritiva) que a 2FN."
            ],
            "correct": 0,
            "explanations": [
                "Correta! Definição exata de BCNF (Elmasri 15.5).",
                "Incorreta: essa propriedade dupla (sem perda + preservação de DFs) vale sempre para 3FN, mas nem sempre é possível na BCNF.",
                "Incorreta: se R1 ∩ R2 = ∅, o NATURAL JOIN vira produto cartesiano (com perda massiva!).",
                "Incorreta: justamente a exceção que diferencia 3FN de BCNF é que a 3FN permite A primo do lado direito.",
                "Incorreta: BCNF é mais forte que 3FN, que é mais forte que 2FN."
            ]
        },
        {
            "id": "bd-s3-q11",
            "part": 2,
            "type": "model",
            "points": 1.0,
            "title": "Modelagem EER & Normalização: Chaves Candidatas e Forma Normal",
            "prompt": "<p>Considere a relação <code>PROJETO_ALOC(cpf, cod_proj, horas, nome_func, local_proj)</code> com valores atômicos e o conjunto de dependências funcionais:</p><pre>F = { (cpf, cod_proj) → horas,  cpf → nome_func,  cod_proj → local_proj }</pre><p>Identifique a chave candidata única e a forma normal máxima atual da relação, justificando sua resposta.</p>",
            "partAPrompt": "Parte A (0,6 pt): Informe a chave candidata e a forma normal máxima atual no formato exato `Chave: (cpf, cod_proj) | FN: 1FN`:",
            "partAPoints": 0.6,
            "expectedOutput": "Chave: (cpf, cod_proj) | FN: 1FN",
            "partBPrompt": "Parte B (0,4 pt): Explique por que a tabela não atinge a 2FN e indique as 3 tabelas resultantes da normalização sem perda para 2FN/3FN.",
            "partBPoints": 0.4,
            "partBKeywords": ["parcial", "cpf", "cod_proj", "2fn", "horas", "tabelas"],
            "partBModel": "Os atributos cpf e cod_proj não aparecem do lado direito de nenhuma DF, logo ambos pertencem à chave candidata (cpf, cod_proj)+ = todos os atributos. Como nome_func depende apenas de cpf e local_proj depende apenas de cod_proj (dependências parciais sobre parte da chave composta), a relação viola a 2FN e permanece apenas na 1FN. Normalizando: FUNC(cpf PK, nome_func), PROJ(cod_proj PK, local_proj) e ALOC(cpf FK, cod_proj FK, horas, PK=(cpf, cod_proj))."
        },
        {
            "id": "bd-s3-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: DDL de Mapeamento ER/EER → Relacional",
            "prompt": "<p>O script DDL abaixo tentou mapear: (i) entidade forte <code>EMPRESA</code> com 1:N para <code>FILIAL</code> (1 empresa tem N filiais); (ii) entidade fraca <code>SETOR</code> pertencente a <code>FILIAL</code> (chave parcial <code>sigla</code>); (iii) especialização 8A de <code>FILIAL</code> em <code>FILIAL_LOJA</code>; e (iv) relacionamento N:M <code>PARCERIA</code> entre <code>EMPRESA</code> e <code>FORNECEDOR</code>. Encontre os <strong>4 erros de mapeamento</strong> indicando linha e correção.</p>",
            "numberedCode": [
                "CREATE TABLE EMPRESA (",
                "    cnpj CHAR(14) PRIMARY KEY,",
                "    razao VARCHAR(100) NOT NULL,",
                "    id_filial INT REFERENCES FILIAL(id_filial)",
                ");",
                "CREATE TABLE FILIAL (",
                "    id_filial INT PRIMARY KEY,",
                "    cidade VARCHAR(60) NOT NULL",
                ");",
                "CREATE TABLE SETOR (",
                "    id_filial INT NOT NULL REFERENCES FILIAL(id_filial),",
                "    sigla VARCHAR(10) PRIMARY KEY,",
                "    andar INT NOT NULL",
                ");",
                "CREATE TABLE FILIAL_LOJA (",
                "    id_loja_auto INT PRIMARY KEY,",
                "    id_filial INT REFERENCES FILIAL(id_filial),",
                "    area_m2 NUMERIC(8,2) NOT NULL",
                ");",
                "CREATE TABLE FORNECEDOR (id_forn INT PRIMARY KEY, nome VARCHAR(80));",
                "CREATE TABLE PARCERIA (",
                "    cnpj CHAR(14) PRIMARY KEY REFERENCES EMPRESA(cnpj),",
                "    id_forn INT NOT NULL REFERENCES FORNECEDOR(id_forn),",
                "    data_inicio DATE NOT NULL",
                ");"
            ],
            "bugs": [
                {
                    "line": 4,
                    "altLines": [8],
                    "problem": "Passo 4 (1:N) invertido: colocou a FK id_filial no lado 1 (EMPRESA) em vez de colocar cnpj_empresa no lado N (FILIAL).",
                    "fix": "Remover id_filial de EMPRESA e adicionar cnpj_empresa CHAR(14) NOT NULL REFERENCES EMPRESA(cnpj) em FILIAL.",
                    "explanation": "Em 1:N (1 empresa -> N filiais), a FK migra para o lado N (FILIAL recebe cnpj_empresa), não para o lado 1 (EMPRESA).",
                    "keywords": ["1:n", "lado n", "filial", "cnpj", "invers", "empresa"]
                },
                {
                    "line": 12,
                    "altLines": [10, 11],
                    "problem": "Passo 2 (Entidade Fraca): definiu apenas a chave parcial sigla como PRIMARY KEY de SETOR, omitindo id_filial da PK.",
                    "fix": "Usar PRIMARY KEY (id_filial, sigla) para compor PK da entidade fraca com a PK da proprietária.",
                    "explanation": "No Passo 2, a PK da entidade fraca SETOR deve ser composta: PRIMARY KEY (id_filial, sigla), pois várias filiais podem ter a sigla 'TI'.",
                    "keywords": ["fraca", "composta", "id_filial", "sigla", "parcial"]
                },
                {
                    "line": 16,
                    "altLines": [17],
                    "problem": "Passo 8A (Subclasse): criou PK artificial id_loja_auto separada em vez de usar id_filial como PK e FK simultaneamente (e faltou UNIQUE/PK em id_filial).",
                    "fix": "Remover id_loja_auto e declarar id_filial INT PRIMARY KEY REFERENCES FILIAL(id_filial) ON DELETE CASCADE.",
                    "explanation": "Na estratégia 8A, a subclasse herda a PK da superclasse: id_filial deve ser simultaneamente PRIMARY KEY e FOREIGN KEY em FILIAL_LOJA.",
                    "keywords": ["8a", "subclasse", "id_loja_auto", "pk", "id_filial", "herda"]
                },
                {
                    "line": 22,
                    "altLines": [21, 23],
                    "problem": "Passo 5 (N:M): definiu apenas cnpj como PRIMARY KEY de PARCERIA, impedindo que uma empresa tenha mais de 1 fornecedor.",
                    "fix": "Remover PRIMARY KEY de cnpj e declarar PRIMARY KEY (cnpj, id_forn) na tabela PARCERIA.",
                    "explanation": "Em N:M (PARCERIA), a chave primária da tabela associativa deve ser composta por ambas as FKs: PRIMARY KEY (cnpj, id_forn).",
                    "keywords": ["n:m", "composta", "id_forn", "parceria", "cnpj"]
                }
            ]
        },
        {
            "id": "bd-s3-q13",
            "part": 2,
            "type": "sql",
            "points": 1.0,
            "title": "Consulta SQL sobre Especialização (8A) + Relacionamento N:M",
            "prompt": (
                "<p>Um diagrama EER foi mapeado pela estratégia <strong>8A</strong> (superclasse <code>FUNCIONARIO</code> e subclasse <code>ENGENHEIRO</code> com <code>cpf</code> como PK/FK) "
                "e pelo <strong>Passo 5</strong> (relacionamento N:M <code>TRABALHA_EM</code> ligando <code>ENGENHEIRO</code> e <code>PROJETO</code>).</p>"
                "<p>Escreva uma consulta <code>SELECT</code> em SQL que retorne o <code>nome</code> do engenheiro, seu <code>crea</code>, o <code>titulo</code> do projeto e a quantidade de <code>horas</code> alocadas "
                "apenas para alocações com <strong><code>horas &gt;= 20</code></strong>, ordenando o resultado por <code>horas DESC, nome ASC</code>.</p>"
            ),
            "schemaSql": (
                "CREATE TABLE FUNCIONARIO (\n"
                "    cpf TEXT PRIMARY KEY,\n"
                "    nome TEXT NOT NULL,\n"
                "    salario REAL NOT NULL\n"
                ");\n"
                "CREATE TABLE ENGENHEIRO (\n"
                "    cpf TEXT PRIMARY KEY REFERENCES FUNCIONARIO(cpf),\n"
                "    crea TEXT NOT NULL UNIQUE\n"
                ");\n"
                "CREATE TABLE PROJETO (\n"
                "    cod_proj INTEGER PRIMARY KEY,\n"
                "    titulo TEXT NOT NULL\n"
                ");\n"
                "CREATE TABLE TRABALHA_EM (\n"
                "    cpf_eng TEXT NOT NULL REFERENCES ENGENHEIRO(cpf),\n"
                "    cod_proj INTEGER NOT NULL REFERENCES PROJETO(cod_proj),\n"
                "    horas INTEGER NOT NULL,\n"
                "    PRIMARY KEY (cpf_eng, cod_proj)\n"
                ");"
            ),
            "seedSql": (
                "INSERT INTO FUNCIONARIO VALUES ('111', 'Carla', 9000.0), ('222', 'Bruno', 8500.0), ('333', 'Alice', 9500.0), ('444', 'Diego', 4000.0);\n"
                "INSERT INTO ENGENHEIRO VALUES ('111', 'CREA-01'), ('222', 'CREA-02'), ('333', 'CREA-03');\n"
                "INSERT INTO PROJETO VALUES (10, 'Ponte Norte'), (20, 'Metro Leste');\n"
                "INSERT INTO TRABALHA_EM VALUES ('111', 10, 30), ('222', 10, 15), ('333', 20, 30), ('111', 20, 20);"
            ),
            "starter": (
                "-- Tabelas: FUNCIONARIO(cpf, nome, salario), ENGENHEIRO(cpf, crea),\n"
                "-- PROJETO(cod_proj, titulo), TRABALHA_EM(cpf_eng, cod_proj, horas)\n"
                "SELECT f.nome, e.crea, p.titulo, t.horas\n"
                "FROM FUNCIONARIO f\n"
                "-- Complete os JOINs, o filtro WHERE t.horas >= 20 e ORDER BY\n"
            ),
            "modelCode": (
                "SELECT f.nome, e.crea, p.titulo, t.horas\n"
                "FROM FUNCIONARIO f\n"
                "JOIN ENGENHEIRO e ON e.cpf = f.cpf\n"
                "JOIN TRABALHA_EM t ON t.cpf_eng = e.cpf\n"
                "JOIN PROJETO p ON p.cod_proj = t.cod_proj\n"
                "WHERE t.horas >= 20\n"
                "ORDER BY t.horas DESC, f.nome ASC;"
            ),
            "expectedRows": [
                ["Alice", "CREA-03", "Metro Leste", 30],
                ["Carla", "CREA-01", "Ponte Norte", 30],
                ["Carla", "CREA-01", "Metro Leste", 20]
            ],
            "solutionNote": "Na estratégia 8A, reconstruir os dados do engenheiro exige JOIN entre FUNCIONARIO e ENGENHEIRO pela chave herdada (f.cpf = e.cpf), seguido dos JOINs sobre a tabela associativa N:M (TRABALHA_EM) e PROJETO."
        },
        {
            "id": "bd-s3-q14",
            "part": 2,
            "type": "sql",
            "points": 2.0,
            "title": "Consulta Agregada sobre Esquema Normalizado na 3FN",
            "prompt": (
                "<p>Após normalizar um sistema de pedidos até a <strong>3FN</strong> (eliminando grupos repetitivos na 1FN, dependências parciais na 2FN, transitividade <code>cep → cidade</code> e o campo derivado <code>subtotal</code> na 3FN), "
                "obtiveram-se as tabelas:</p>"
                "<ul>"
                "<li><code>CIDADE_CEP(cep PK, cidade, uf)</code></li>"
                "<li><code>CLIENTE(cpf PK, nome_cli, cep FK)</code></li>"
                "<li><code>PEDIDO(num_ped PK, data_ped, cpf_cli FK)</code></li>"
                "<li><code>PRODUTO(cod_prod PK, desc_prod, preco_unit)</code></li>"
                "<li><code>ITEM_PEDIDO(num_ped FK, cod_prod FK, qtd, PK(num_ped, cod_prod))</code></li>"
                "</ul>"
                "<p>Escreva uma consulta SQL que liste, para cada cliente cujo total gasto acumulado seja <strong>maior ou igual a 500</strong>, as colunas: "
                "<code>nome_cli</code>, <code>cidade</code> e <code>SUM(i.qtd * p.preco_unit) AS total_gasto</code>, ordenado por <code>total_gasto DESC, c.nome_cli ASC</code>.</p>"
            ),
            "schemaSql": (
                "CREATE TABLE CIDADE_CEP (\n"
                "    cep TEXT PRIMARY KEY,\n"
                "    cidade TEXT NOT NULL,\n"
                "    uf TEXT NOT NULL\n"
                ");\n"
                "CREATE TABLE CLIENTE (\n"
                "    cpf TEXT PRIMARY KEY,\n"
                "    nome_cli TEXT NOT NULL,\n"
                "    cep TEXT NOT NULL REFERENCES CIDADE_CEP(cep)\n"
                ");\n"
                "CREATE TABLE PEDIDO (\n"
                "    num_ped INTEGER PRIMARY KEY,\n"
                "    data_ped TEXT NOT NULL,\n"
                "    cpf_cli TEXT NOT NULL REFERENCES CLIENTE(cpf)\n"
                ");\n"
                "CREATE TABLE PRODUTO (\n"
                "    cod_prod INTEGER PRIMARY KEY,\n"
                "    desc_prod TEXT NOT NULL,\n"
                "    preco_unit REAL NOT NULL\n"
                ");\n"
                "CREATE TABLE ITEM_PEDIDO (\n"
                "    num_ped INTEGER NOT NULL REFERENCES PEDIDO(num_ped),\n"
                "    cod_prod INTEGER NOT NULL REFERENCES PRODUTO(cod_prod),\n"
                "    qtd INTEGER NOT NULL,\n"
                "    PRIMARY KEY (num_ped, cod_prod)\n"
                ");"
            ),
            "seedSql": (
                "INSERT INTO CIDADE_CEP VALUES ('01000', 'Sao Paulo', 'SP'), ('30000', 'Belo Horizonte', 'MG');\n"
                "INSERT INTO CLIENTE VALUES ('111', 'Beatriz', '01000'), ('222', 'Lucas', '30000'), ('333', 'Marina', '01000');\n"
                "INSERT INTO PEDIDO VALUES (1, '2026-10-01', '111'), (2, '2026-10-02', '111'), (3, '2026-10-03', '222'), (4, '2026-10-04', '333');\n"
                "INSERT INTO PRODUTO VALUES (10, 'Teclado', 200.0), (20, 'Monitor', 900.0), (30, 'Mouse', 100.0);\n"
                "INSERT INTO ITEM_PEDIDO VALUES (1, 10, 2), (2, 30, 1), (3, 10, 1), (3, 30, 2), (4, 20, 1);"
            ),
            "starter": (
                "SELECT c.nome_cli, cc.cidade, SUM(i.qtd * p.preco_unit) AS total_gasto\n"
                "FROM CLIENTE c\n"
                "-- Complete os JOINs das 5 tabelas 3FN, GROUP BY, HAVING e ORDER BY\n"
            ),
            "modelCode": (
                "SELECT c.nome_cli, cc.cidade, SUM(i.qtd * p.preco_unit) AS total_gasto\n"
                "FROM CLIENTE c\n"
                "JOIN CIDADE_CEP cc ON cc.cep = c.cep\n"
                "JOIN PEDIDO pe ON pe.cpf_cli = c.cpf\n"
                "JOIN ITEM_PEDIDO i ON i.num_ped = pe.num_ped\n"
                "JOIN PRODUTO p ON p.cod_prod = i.cod_prod\n"
                "GROUP BY c.cpf, c.nome_cli, cc.cidade\n"
                "HAVING SUM(i.qtd * p.preco_unit) >= 500\n"
                "ORDER BY total_gasto DESC, c.nome_cli ASC;"
            ),
            "expectedRows": [
                ["Marina", "Sao Paulo", 900.0],
                ["Beatriz", "Sao Paulo", 500.0]
            ],
            "solutionNote": "Na 3FN, atributos derivados (subtotal) não são gravados e dados de CEP/Produto ficam em suas próprias tabelas: o SQL reconstrói o faturamento via JOINs nas FKs, multiplicando i.qtd * p.preco_unit dinamicamente e filtrando com HAVING >= 500."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo bd-eer-mapeamento."""
    return {
        "topics": TOPICS_BD3,
        "mcqs": MCQ_BD3,
        "certo_errado": CERTO_ERRADO_BD3,
        "classical": CLASSICAL_BD3,
        "simulado": SIMULADO_BD3,
    }
