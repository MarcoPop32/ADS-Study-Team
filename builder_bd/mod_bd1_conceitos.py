"""Módulo 1 de Banco de Dados I — Conceitos de BD, Arquitetura de 3 Esquemas, Modelos e Transações ACID."""
from __future__ import annotations


TOPICS_BD1 = [
    {
        "id": "bd-1-1",
        "num": "1.1",
        "title": "Dado, Informação e Sistemas de Arquivos vs. SGBD",
        "pdfRef": "Elmasri Cap. 1 (1.1-1.3 & 1.6, pp. 21-27, 30-33); Machado Cap. 1 (pp. 14-16)",
        "summary": "Entenda a diferença entre dado bruto e informação processada, e por que o SGBD supera os arquivos isolados em redundância, inconsistência e concorrência.",
        "conceptHtml": "<p><strong>Dado</strong> é um fato bruto registrado sem contexto (como <code>42</code> ou <code>'Ana'</code>), enquanto <strong>informação</strong> surge quando dados são organizados, relacionados e interpretados para apoiar decisões (ex.: <em>'A aluna Ana obteve nota 8,5 e foi aprovada'</em>). Um <strong>Banco de Dados (BD)</strong> é uma coleção coerente e persistente de dados inter-relacionados que representa um <strong>minimundo</strong>; o <strong>SGBD</strong> (Sistema Gerenciador de Banco de Dados) é o software que cria, protege, consulta e mantém esse BD.</p><p><strong>Analogia:</strong> Em um sistema de arquivos tradicional, cada setor da empresa guarda sua própria planilha de clientes em pastas separadas; quando alguém muda de endereço no Financeiro, a pasta da Entrega continua desatualizada. O SGBD funciona como um cartório central único e indexado, onde todos consultam a mesma fonte verdadeira.</p><p><strong>Ponte com ATP:</strong> Em ATP você gravava registros diretamente com <code>fopen</code>, <code>fwrite</code> e <code>fread</code> em arquivos binários isolados. Se um campo da <code>struct</code> mudasse de tamanho, todo programa C quebrava, e dois processos escrevendo juntos podiam corromper o arquivo. O SGBD resolve exatamente essa fragilidade controlando redundância, integridade, concorrência e recuperação contra falhas.</p>",
        "language": "sql",
        "code": "-- Em vez de varios arquivos binarios isolados (alunos.dat, notas.dat),\n-- o SGBD centraliza dados relacionados com integridade referencial:\nCREATE TABLE aluno (\n    ra       INTEGER PRIMARY KEY,\n    nome     TEXT NOT NULL,\n    curso    TEXT NOT NULL\n);\n\nCREATE TABLE matricula (\n    ra         INTEGER NOT NULL,\n    disciplina TEXT NOT NULL,\n    media      REAL CHECK (media >= 0.0 AND media <= 10.0),\n    PRIMARY KEY (ra, disciplina),\n    FOREIGN KEY (ra) REFERENCES aluno(ra)\n);\n\n-- Informacao produzida a partir dos dados brutos:\nSELECT a.nome, m.disciplina, m.media\nFROM aluno a\nJOIN matricula m ON m.ra = a.ra\nWHERE m.media >= 6.0;",
        "logicSteps": [
            "Dados brutos isolados nao respondem perguntas de negocio ate serem estruturados e relacionados.",
            "Sistemas de arquivos acoplam a estrutura do registro ao codigo da aplicacao e duplicam dados entre setores.",
            "O SGBD centraliza armazenamento, impoe restricoes (PK, FK, CHECK) e garante compartilhamento seguro."
        ],
        "pitfall": "Confundir <strong>Banco de Dados</strong> (o conjunto de dados armazenados) com <strong>SGBD</strong> (o software gerenciador, como PostgreSQL, MySQL ou SQLite). O conjunto BD + SGBD + aplicacoes + usuarios forma o <strong>Sistema de Banco de Dados</strong>.",
        "memoryDiagram": {
            "caption": "Arquivos tradicionais duplicam registros por aplicacao; o SGBD unifica dados e metadados sob uma camada unica.",
            "cells": [
                {
                    "idx": 0,
                    "addr": "FS-01",
                    "val": "RA=10 | Ana (Vendas)",
                    "tag": "Arquivo A (redundante)"
                },
                {
                    "idx": 1,
                    "addr": "FS-02",
                    "val": "RA=10 | Ana (Antigo)",
                    "tag": "Arquivo B (inconsistente)"
                },
                {
                    "idx": 2,
                    "addr": "SGBD",
                    "val": "aluno(10,'Ana') <- FK",
                    "tag": "Fonte unica controlada"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-1",
                "tabLabel": "Arquivos vs SGBD",
                "badge": "1D • Integracao",
                "title": "Eliminando redundancia e anomalia de atualizacao",
                "desc": "Acompanhe a transformacao de dado bruto em informacao consistente via SGBD.",
                "kind": "1d",
                "codeLines": [
                    "INSERT INTO aluno VALUES (10, 'Ana', 'ADS');",
                    "INSERT INTO matricula VALUES (10, 'BD1', 8.5);",
                    "SELECT a.nome, m.media FROM aluno a JOIN matricula m ON m.ra = a.ra;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "tabela": "aluno",
                            "ra": "10",
                            "nome": "Ana"
                        },
                        "note": "Registro unico do aluno e inserido com chave primaria ra=10.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "aluno[0]",
                                "label": "PK=10",
                                "val": "Ana / ADS",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "mat[0]",
                                "label": "FK",
                                "val": "(vazio)",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "tabela": "matricula",
                            "ra": "10",
                            "media": "8.5"
                        },
                        "note": "SGBD valida que ra=10 existe em aluno antes de aceitar a matricula.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "aluno[0]",
                                "label": "PK=10",
                                "val": "Ana / ADS",
                                "active": False,
                                "ptrs": ["FK"]
                            },
                            {
                                "idx": 1,
                                "addr": "mat[0]",
                                "label": "10,BD1",
                                "val": "8.5",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "resultado": "('Ana', 8.5)",
                            "status": "Informacao"
                        },
                        "note": "JOIN combina os registros e entrega informacao sem duplicar o nome 'Ana'.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "aluno[0]",
                                "label": "PK=10",
                                "val": "Ana / ADS",
                                "active": True,
                                "ptrs": ["JOIN"]
                            },
                            {
                                "idx": 1,
                                "addr": "mat[0]",
                                "label": "10,BD1",
                                "val": "8.5",
                                "active": True,
                                "ptrs": ["JOIN"]
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-1-2",
        "num": "1.2",
        "title": "Características da Abordagem de Banco de Dados (Autodescrição, Isolamento, Visões)",
        "pdfRef": "Elmasri Cap. 1 (1.3, pp. 25-27)",
        "summary": "Explore as propriedades essenciais que distinguem um SGBD: catalogo autodescritivo, isolamento programa-dados, multiplas visoes e controle multiusuario.",
        "conceptHtml": "<p>A abordagem de banco de dados se apoia em quatro pilares descritos por Elmasri: <strong>(1) Natureza autodescritiva</strong>, pois o BD armazena nao apenas os dados, mas tambem o <strong>catalogo do sistema (metadados)</strong> descrevendo tabelas, colunas, tipos e restricoes; <strong>(2) Isolamento entre programas e dados</strong> (abstracao de dados), permitindo alterar estruturas fisicas sem reescrever aplicacoes; <strong>(3) Suporte a multiplas visoes</strong> (<em>views</em>), oferecendo recortes personalizados ou derivados para diferentes perfis de usuario; e <strong>(4) Compartilhamento e controle de concorrência</strong>.</p><p><strong>Analogia:</strong> Um catalogo de biblioteca nao guarda so os livros; ele mantem fichas catalograficas indicando onde cada livro esta e qual seu assunto. Alem disso, o leitor comum ve apenas a estante publica, enquanto o bibliotecario enxerga o registro completo de aquisicao.</p><p><strong>Ponte com ATP:</strong> Em ATP, o layout dos dados ficava hardcoded dentro do codigo C (<code>sizeof(struct Aluno)</code>). Se voce abrisse o arquivo binario sem o codigo-fonte C, nao saberia quais bytes eram <code>int</code> ou <code>char[]</code>. No SGBD, o catalogo interno torna o banco legivel por si mesmo.</p>",
        "language": "sql",
        "code": "-- 1) Autodescricao: o SGBD guarda o proprio esquema no catalogo\nCREATE TABLE funcionario (\n    id      INTEGER PRIMARY KEY,\n    nome    TEXT NOT NULL,\n    salario REAL NOT NULL,\n    setor   TEXT NOT NULL\n);\n\n-- 2) Multiplas visoes: oculta salario para o perfil de recepcao\nCREATE VIEW vw_ramal_funcionario AS\nSELECT id, nome, setor\nFROM funcionario;\n\n-- Consulta ao catalogo em SQLite (autodescricao em acao):\nPRAGMA table_info(funcionario);",
        "logicSteps": [
            "O catalogo armazena metadados (nomes de tabelas, tipos de colunas, indices e constraints) consultaveis pelo SGBD.",
            "O isolamento programa-dados permite modificar armazenamento ou adicionar colunas sem quebrar consultas existentes.",
            "Views criam tabelas virtuais que simplificam consultas e restringem colunas sensiveis por perfil."
        ],
        "pitfall": "Achar que uma <code>VIEW</code> comum duplica fisicamente os dados em disco. Na pratica, uma visao padrao armazena apenas a definicao da consulta no catalogo e e avaliada dinamicamente sobre as tabelas-base (exceto <em>materialized views</em>).",
        "memoryDiagram": {
            "caption": "O SGBD consulta o Catalogo (metadados) antes de acessar os blocos de dados ou montar uma VIEW.",
            "cells": [
                {
                    "idx": 0,
                    "addr": "CAT-01",
                    "val": "funcionario(id,nome,sal)",
                    "tag": "Catalogo / Metadados"
                },
                {
                    "idx": 1,
                    "addr": "CAT-02",
                    "val": "vw_ramal -> SELECT id,nome",
                    "tag": "Definicao da Visao"
                },
                {
                    "idx": 2,
                    "addr": "DATA-01",
                    "val": "(1,'Lucas',4500,'TI')",
                    "tag": "Tupla armazenada"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-2",
                "tabLabel": "Catalogo e Visao",
                "badge": "1D • Metadados",
                "title": "Resolucao de consulta via catalogo e view",
                "desc": "Veja como o SGBD consulta os metadados para expandir uma view e filtrar colunas.",
                "kind": "1d",
                "codeLines": [
                    "SELECT * FROM vw_ramal_funcionario WHERE id = 1;",
                    "-- SGBD le definicao de vw_ramal no catalogo",
                    "-- Executa sobre tabela base sem expor salario"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "alvo": "vw_ramal_funcionario",
                            "filtro": "id=1"
                        },
                        "note": "Usuario submete consulta usando apenas o nome da visao.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "REQ",
                                "label": "Query",
                                "val": "vw_ramal",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "CAT",
                                "label": "Meta",
                                "val": "SELECT id,nome,setor",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "BASE",
                                "label": "Tupla",
                                "val": "1|Lucas|4500|TI",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "expandido": "SELECT id,nome,setor FROM funcionario WHERE id=1"
                        },
                        "note": "Motor consulta o catalogo e reescreve a consulta sobre a tabela base.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "REQ",
                                "label": "Query",
                                "val": "vw_ramal",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "CAT",
                                "label": "Meta",
                                "val": "Expandida",
                                "active": True,
                                "ptrs": ["BASE"]
                            },
                            {
                                "idx": 2,
                                "addr": "BASE",
                                "label": "Tupla",
                                "val": "1|Lucas|4500|TI",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "retorno": "(1, 'Lucas', 'TI')",
                            "oculto": "salario"
                        },
                        "note": "Somente as colunas autorizadas pela view sao projetadas para o usuario.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "OUT",
                                "label": "Retorno",
                                "val": "1|Lucas|TI",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "CAT",
                                "label": "Meta",
                                "val": "OK",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "BASE",
                                "label": "Tupla",
                                "val": "salario oculto",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-1-3",
        "num": "1.3",
        "title": "Atores em Cena e Trabalhadores dos Bastidores (DBA, Projetista, Usuário Final)",
        "pdfRef": "Elmasri Cap. 1 (1.4-1.5, pp. 28-30)",
        "summary": "Diferencie quem projeta, administra e opera o banco diariamente (atores em cena) de quem desenvolve e mantem o proprio software do SGBD (bastidores).",
        "conceptHtml": "<p>Elmasri divide os profissionais ligados a bancos de dados em dois grandes grupos. Os <strong>Atores em Cena</strong> trabalham diretamente com um BD especifico: o <strong>DBA (Administrador de Banco de Dados)</strong> gerencia seguranca, autorizacoes, desempenho e backups; o <strong>Projetista de BD</strong> levanta requisitos e define o esquema conceitual/logico; os <strong>Usuários Finais</strong> consultam e atualizam dados (casuais, parametricos/enlatados, sofisticados e autonomos); e os <strong>Analistas/Programadores de Aplicacao</strong> constroem as transacoes pre-definidas.</p><p>Ja os <strong>Trabalhadores dos Bastidores</strong> nao operam os dados de uma empresa especifica: sao os projetistas do SGBD, implementadores de modulos de consulta/armazenamento, criadores de ferramentas CASE e equipe de manutencao de hardware/SO.</p><p><strong>Analogia:</strong> Em um teatro, os atores em cena sao o elenco que usa o palco todas as noites (DBA como diretor de palco, projetista como cenografo, usuarios como publico e bilheteria). Nos bastidores ficam os engenheiros que fabricaram as luzes, o som e a estrutura do proprio teatro.</p><p><strong>Ponte com ATP:</strong> Em programas simples de ATP, o mesmo desenvolvedor era usuario, projetista e administrador do arquivo. Em sistemas corporativos com SGBD, essas responsabilidades sao segregadas pelo principio do menor privilegio.</p>",
        "language": "sql",
        "code": "-- Papel do DBA: criar perfis e conceder privilegio minimo (DCL)\n-- Papel do Projetista: modelar estrutura e restricoes (DDL)\nCREATE TABLE cliente (\n    id_cliente INTEGER PRIMARY KEY,\n    nome       TEXT NOT NULL,\n    limite     REAL DEFAULT 1000.0\n);\n\n-- Usuario Parametrico (caixa/atendente) executa apenas transacao enlatada:\n-- Ex.: atualizar saldo ou consultar limite pelo ID sem escrever SQL livre:\nSELECT nome, limite FROM cliente WHERE id_cliente = 105;",
        "logicSteps": [
            "O DBA administra contas, permissoes (GRANT/REVOKE), tuning de indices e rotinas de backup/restore.",
            "O Projetista identifica entidades, relacionamentos, restricoes e visoes antes da implantacao.",
            "Usuarios parametricos executam transacoes pre-testadas; usuarios casuais usam SQL ad hoc; bastidores constroem o SGBD."
        ],
        "pitfall": "Confundir o <strong>Projetista de Banco de Dados</strong> com o <strong>Projetista/Implementador do SGBD</strong>. O primeiro cria o esquema de um sistema (ex.: hospitalar); o segundo desenvolve o motor interno do PostgreSQL ou Oracle.",
        "memoryDiagram": {
            "caption": "Separacao de papeis: Atores em Cena operam o BD corporativo; Bastidores constroem o motor do SGBD.",
            "cells": [
                {
                    "idx": 0,
                    "addr": "CENA-DBA",
                    "val": "Seguranca + Tuning",
                    "tag": "Administrador (DBA)"
                },
                {
                    "idx": 1,
                    "addr": "CENA-PRJ",
                    "val": "Esquema + Views",
                    "tag": "Projetista de BD"
                },
                {
                    "idx": 2,
                    "addr": "CENA-USR",
                    "val": "Consultas / Apps",
                    "tag": "Usuarios Finais"
                },
                {
                    "idx": 3,
                    "addr": "BAST-ENG",
                    "val": "Parser + B+Tree",
                    "tag": "Engenheiro do SGBD"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-3",
                "tabLabel": "Fluxo de Papeis",
                "badge": "1D • Governanca",
                "title": "Do projeto pelo Projetista ao uso pelo Usuario Parametrico",
                "desc": "Acompanhe como cada ator atua no ciclo de vida de uma tabela.",
                "kind": "1d",
                "codeLines": [
                    "-- 1. Projetista define tabela cliente",
                    "-- 2. DBA restringe acesso de escrita",
                    "-- 3. Usuario parametrico consulta limite"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "ator": "Projetista",
                            "acao": "DDL CREATE TABLE"
                        },
                        "note": "Projetista traduz requisitos do minimundo no esquema logico.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "P1",
                                "label": "Projetista",
                                "val": "Cria esquema",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "P2",
                                "label": "DBA",
                                "val": "Aguardando",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "P3",
                                "label": "Usuario",
                                "val": "Aguardando",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "ator": "DBA",
                            "acao": "GRANT SELECT / BACKUP"
                        },
                        "note": "DBA aplica politicas de acesso e ajusta recursos fisicos.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "P1",
                                "label": "Projetista",
                                "val": "Concluido",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "P2",
                                "label": "DBA",
                                "val": "Libera SELECT",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "P3",
                                "label": "Usuario",
                                "val": "Aguardando",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "ator": "Usuario Parametrico",
                            "acao": "Transacao Enlatada"
                        },
                        "note": "Atendente usa formulario que dispara consulta parametrizada.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "P1",
                                "label": "Projetista",
                                "val": "Concluido",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "P2",
                                "label": "DBA",
                                "val": "Monitora",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "P3",
                                "label": "Usuario",
                                "val": "Consulta ID=105",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-1-4",
        "num": "1.4",
        "title": "Quando NÃO Usar um SGBD",
        "pdfRef": "Elmasri Cap. 1 (1.8, pp. 36-37)",
        "summary": "Identifique os cenarios em que a sobrecarga de um SGBD completo e injustificada e arquivos simples ou sistemas embarcados dedicados sao melhores.",
        "conceptHtml": "<p>Embora um SGBD ofereca poder enorme, ele cobra um preco: <strong>investimento inicial</strong> em licencas/hardware, <strong>sobrecarga (overhead)</strong> de processamento para controle de concorrencia, seguranca e recuperacao, e necessidade de pessoal especializado. Por isso, Elmasri lista situacoes em que <strong>nao se deve usar um SGBD</strong>:</p><ul><li>Aplicacoes simples, bem definidas e que raramente mudam de estrutura;</li><li>Requisitos rigorosos de <strong>tempo real</strong> (sistemas embarcados/industriais) em que a latencia do SGBD e inaceitavel;</li><li>Sistemas embarcados com memoria e disco extremamente limitados;</li><li>Cenarios estritamente monousuario, sem acesso concorrente ou necessidade de consultas ad hoc.</li></ul><p><strong>Analogia:</strong> Voce nao contrata um caminhao-cegonha com rastreador e despacho aduaneiro apenas para levar uma mochila ate a padaria da esquina; o custo operacional superaria o beneficio.</p><p><strong>Ponte com ATP:</strong> Quando um microcontrolador ou programa C de ATP grava apenas um log sequencial de sensores em tempo real com <code>fwrite</code>, o arquivo direto e mais rapido, deterministico e leve do que qualquer motor SQL completo.</p>",
        "language": "sql",
        "code": "-- Cenario onde SGBD pode ser exagero vs. uso justificado:\n-- Se o sistema tem 1 unico arquivo de configuracao estatica (JSON/INI)\n-- ou loop de controle em tempo real < 1ms, evite SGBD pesado.\n-- Caso decida usar BD embarcado leve (ex.: SQLite em memoria/arquivo unico):\nCREATE TABLE leitura_sensor (\n    ts_ms INTEGER PRIMARY KEY,\n    valor REAL NOT NULL\n);\nINSERT INTO leitura_sensor VALUES (1000, 23.4);",
        "logicSteps": [
            "Avalie custo de overhead: controle de transacoes, locks e parser consomem CPU e RAM.",
            "Sistemas de tempo real critico (hard real-time) nao toleram atrasos imprevisiveis de buffer/locking do SGBD.",
            "Aplicacoes monousuario com dados simples e fixos funcionam melhor com arquivos diretos ou estruturas em memoria."
        ],
        "pitfall": "Achar que 'todo software precisa de um SGBD cliente-servidor'. Se nao ha compartilhamento, requisitos de seguranca complexos ou mudancas frequentes no esquema, um arquivo simples evita complexidade desnecessaria.",
        "memoryDiagram": {
            "caption": "Comparacao de latencia e camadas: Acesso direto em arquivo (ATP) vs. Pilha completa do SGBD.",
            "cells": [
                {
                    "idx": 0,
                    "addr": "DIRETO",
                    "val": "App -> SO -> Disco",
                    "tag": "Baixo overhead (Tempo Real)"
                },
                {
                    "idx": 1,
                    "addr": "SGBD-1",
                    "val": "Parser + Otimizador",
                    "tag": "Camada logica SQL"
                },
                {
                    "idx": 2,
                    "addr": "SGBD-2",
                    "val": "Lock + Log + Buffer",
                    "tag": "Overhead ACID"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-4",
                "tabLabel": "Decisao SGBD",
                "badge": "1D • Trade-off",
                "title": "Matriz de decisao: Arquivo Direto vs SGBD",
                "desc": "Avalie tres requisitos consecutivos para decidir se um SGBD e adequado.",
                "kind": "1d",
                "codeLines": [
                    "-- Req 1: Acesso monousuario e estrutura fixa?",
                    "-- Req 2: Latencia hard real-time (< 100 us)?",
                    "-- Req 3: Multiplos usuarios, ACID e consultas ad hoc?"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "monousuario": "Sim",
                            "esquema_fixo": "Sim"
                        },
                        "note": "Sem compartilhamento nem evolucao de esquema, o custo do SGBD pesa contra.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "CRIT-1",
                                "label": "Simples",
                                "val": "Arquivo OK",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "CRIT-2",
                                "label": "Real-Time",
                                "val": "-",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "CRIT-3",
                                "label": "ACID",
                                "val": "-",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "tempo_real": "Critico",
                            "overhead_sgbd": "Alto"
                        },
                        "note": "Locks e flushing de log podem violar prazos estritos de tempo real.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "CRIT-1",
                                "label": "Simples",
                                "val": "Arquivo OK",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "CRIT-2",
                                "label": "Real-Time",
                                "val": "Evite SGBD",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "CRIT-3",
                                "label": "ACID",
                                "val": "-",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "concorrencia": "Sim",
                            "recomendacao": "Usar SGBD"
                        },
                        "note": "Se ha concorrencia, seguranca e consultas complexas, o SGBD se torna essencial.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "CRIT-1",
                                "label": "Simples",
                                "val": "Nao",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "CRIT-2",
                                "label": "Real-Time",
                                "val": "Nao",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "CRIT-3",
                                "label": "ACID",
                                "val": "SGBD!",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-1-5",
        "num": "1.5",
        "title": "Modelos de Dados (Alto Nível, Representacional e Físico)",
        "pdfRef": "Elmasri Cap. 2 (2.1, pp. 38-40); Machado Cap. 1 (pp. 15-22)",
        "summary": "Compreenda a hierarquia dos modelos de dados: conceitual (alto nivel), logico/representacional (implementacao) e fisico (baixo nivel).",
        "conceptHtml": "<p>Um <strong>modelo de dados</strong> e uma colecao de conceitos usados para descrever a estrutura de um banco de dados (tipos de dados, relacionamentos, restricoes) e suas operacoes basicas. Elmasri classifica os modelos em tres categorias:</p><ul><li><strong>Modelos de Alto Nivel (Conceituais):</strong> Proximos de como usuarios humanos percebem o minimundo (ex.: <strong>Modelo Entidade-Relacionamento - MER</strong>, usando entidades, atributos e relacionamentos).</li><li><strong>Modelos Representacionais (de Implementacao / Logicos):</strong> Compreensiveis por usuarios, mas proximos de como o SGBD organiza os registros (ex.: <strong>Modelo Relacional</strong> com tabelas, Modelo em Rede, Modelo Hierarquico).</li><li><strong>Modelos de Baixo Nivel (Fisicos):</strong> Descrevem detalhes de armazenamento em disco: formatos de registro, ordenacao de arquivos, paginas e caminhos de acesso como indices e hashing.</li></ul><p><strong>Analogia:</strong> Na construcao de uma casa, o modelo conceitual e o croqui de necessidades da familia (quantos quartos e ligacoes); o modelo representacional e a planta baixa cotada; o modelo fisico e a especificacao de tijolos, vergalhoes e tubulacoes na parede.</p><p><strong>Ponte com ED/ATP:</strong> Em BD I, o modelo fisico conversa diretamente com registros de tamanho fixo/variavel (ATP) e estruturas de busca como arvores B+ e tabelas hash (ED).</p>",
        "language": "sql",
        "code": "-- Nivel Conceitual (MER): Entidade DEPARTAMENTO (1) --< EMPREGADO (N)\n-- Nivel Representacional (Relacional / SQL DDL):\nCREATE TABLE departamento (\n    cod_depto INTEGER PRIMARY KEY,\n    nome      TEXT NOT NULL UNIQUE\n);\n\nCREATE TABLE empregado (\n    matr      INTEGER PRIMARY KEY,\n    nome      TEXT NOT NULL,\n    cod_depto INTEGER NOT NULL,\n    FOREIGN KEY (cod_depto) REFERENCES departamento(cod_depto)\n);\n\n-- Nivel Fisico (caminho de acesso com indice):\nCREATE INDEX idx_emp_depto ON empregado(cod_depto);",
        "logicSteps": [
            "Modelos conceituais (MER/UML) focam o significado semantico dos dados sem se prender a um SGBD especifico.",
            "Modelos representacionais (Relacional) traduzem entidades e ligacoes em relacoes (tabelas), tuplas e chaves.",
            "Modelos fisicos definem organizacao de blocos em disco, ponteiros de pagina e indices (ex.: B+-Tree)."
        ],
        "pitfall": "Classificar o <strong>Modelo Relacional</strong> como modelo conceitual de alto nivel. Na taxonomia classica de Elmasri, o Relacional e um <strong>modelo representacional (ou de implementacao)</strong>; o MER e o modelo conceitual de alto nivel.",
        "memoryDiagram": {
            "caption": "Tres niveis de modelagem para o mesmo minimundo academico.",
            "cells": [
                {
                    "idx": 0,
                    "addr": "ALTO",
                    "val": "[Depto]--(1:N)--[Empregado]",
                    "tag": "Conceitual (MER)"
                },
                {
                    "idx": 1,
                    "addr": "REPR",
                    "val": "empregado(matr, nome, cod_depto*)",
                    "tag": "Relacional (Tabelas)"
                },
                {
                    "idx": 2,
                    "addr": "FISICO",
                    "val": "Heap File + B+Tree(cod_depto)",
                    "tag": "Fisico (Disco/Indice)"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-5",
                "tabLabel": "Niveis de Modelo",
                "badge": "1D • Abstracao",
                "title": "Refinamento Conceitual -> Representacional -> Fisico",
                "desc": "Observe a traducao progressiva de uma entidade ate o indice em disco.",
                "kind": "1d",
                "codeLines": [
                    "-- Conceitual: Entidade Empregado pertence a Departamento",
                    "CREATE TABLE empregado (... cod_depto INTEGER);",
                    "CREATE INDEX idx_emp_depto ON empregado(cod_depto);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "nivel": "Alto Nivel (MER)",
                            "foco": "Entidades e cardinalidade"
                        },
                        "note": "Identificamos objetos do negocio sem mencionar tipos SQL ou discos.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "M1",
                                "label": "MER",
                                "val": "Depto 1:N Emp",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "M2",
                                "label": "Rel",
                                "val": "-",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "M3",
                                "label": "Fis",
                                "val": "-",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "nivel": "Representacional",
                            "foco": "Tabelas e Foreign Key"
                        },
                        "note": "Relacionamento 1:N vira coluna cod_depto com FOREIGN KEY em empregado.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "M1",
                                "label": "MER",
                                "val": "Depto 1:N Emp",
                                "active": False,
                                "ptrs": ["M2"]
                            },
                            {
                                "idx": 1,
                                "addr": "M2",
                                "label": "Rel",
                                "val": "FK cod_depto",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "M3",
                                "label": "Fis",
                                "val": "-",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "nivel": "Fisico",
                            "foco": "Caminho de acesso B+-Tree"
                        },
                        "note": "Indice idx_emp_depto acelera buscas por departamento sem alterar a tabela logica.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "M1",
                                "label": "MER",
                                "val": "Depto 1:N Emp",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "M2",
                                "label": "Rel",
                                "val": "FK cod_depto",
                                "active": False,
                                "ptrs": ["M3"]
                            },
                            {
                                "idx": 2,
                                "addr": "M3",
                                "label": "Fis",
                                "val": "B+Tree(cod)",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-1-6",
        "num": "1.6",
        "title": "Esquemas, Instâncias e Estado do Banco de Dados",
        "pdfRef": "Elmasri Cap. 2 (2.1, pp. 38-41)",
        "summary": "Distinga a definicao estrutural estavel (esquema / intencao) dos dados armazenados em um instante especifico (instancia / extensao / estado).",
        "conceptHtml": "<p>A descricao estrutural de um banco de dados e chamada de <strong>esquema do banco de dados</strong> (ou <em>intencao</em>): ela especifica nomes das tabelas (constructos de esquema), colunas e restricoes, e muda com pouca frequencia. Ja os dados efetivamente gravados no banco em um momento particular formam o <strong>estado do banco de dados</strong> (ou <em>instancia</em> / <em>snapshot</em> / <em>extensao</em>), que muda continuamente a cada <code>INSERT</code>, <code>UPDATE</code> ou <code>DELETE</code>.</p><p>Quando criamos um BD vazio com <code>CREATE TABLE</code>, definimos apenas o esquema; o estado inicial e um <strong>estado vazio</strong>. Um <strong>estado valido</strong> e aquele que satisfaz todas as restricoes definidas no esquema (chaves, tipos e regras de negocio).</p><p><strong>Analogia:</strong> Em programacao, o esquema equivale a declaracao de um tipo (<code>struct Produto { int id; double preco; };</code>), enquanto o estado equivale ao conjunto de valores carregados na memoria enquanto o programa executa.</p><p><strong>Ponte com ATP:</strong> Em C/ATP, voce declarava a <code>struct</code> uma vez no topo do arquivo (esquema) e lia/gravava varias instancias em um vetor durante o runtime (estado).</p>",
        "language": "sql",
        "code": "-- DEFINICAO DO ESQUEMA (Intencao - estavel):\nCREATE TABLE produto (\n    cod   INTEGER PRIMARY KEY,\n    nome  TEXT NOT NULL,\n    preco REAL CHECK (preco > 0)\n);\n-- Neste ponto: Estado Inicial Vazio (0 tuplas).\n\n-- EVOLUCAO DE ESTADO (Extensao / Instancias - muda frequentemente):\nINSERT INTO produto VALUES (1, 'Teclado', 120.0); -- Estado S1 (1 tupla)\nINSERT INTO produto VALUES (2, 'Mouse', 80.0);    -- Estado S2 (2 tuplas)\nUPDATE produto SET preco = 135.0 WHERE cod = 1;   -- Estado S3 (valor alterado)",
        "logicSteps": [
            "Esquema (intencao) = estrutura e restricoes armazenadas no catalogo; raramente sofre evolucao.",
            "Estado ou instancia (extensao) = fotografia das tuplas armazenadas no banco em um instante t.",
            "O SGBD garante que cada transacao leve o BD de um estado valido para outro estado valido."
        ],
        "pitfall": "Inverter os termos em prova: <strong>esquema</strong> e a definicao das colunas/tipos (nao varia a cada compra); <strong>estado/instancia</strong> sao as linhas (tuplas) que mudam a cada segundo.",
        "memoryDiagram": {
            "caption": "Esquema permanece fixo no catalogo enquanto a instancia evolui de S0 (vazio) para S1 e S2.",
            "cells": [
                {
                    "idx": 0,
                    "addr": "ESQUEMA",
                    "val": "produto(cod PK, nome, preco>0)",
                    "tag": "Intencao (Catalogo)"
                },
                {
                    "idx": 1,
                    "addr": "ESTADO S0",
                    "val": "{ }",
                    "tag": "Estado vazio"
                },
                {
                    "idx": 2,
                    "addr": "ESTADO S1",
                    "val": "{ (1,'Teclado',120) }",
                    "tag": "Instancia apos INSERT"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-6",
                "tabLabel": "Esquema vs Estado",
                "badge": "1D • Instancias",
                "title": "Transicoes de estado sob um esquema fixo",
                "desc": "Veja que o esquema nao muda enquanto DML altera o estado do banco.",
                "kind": "1d",
                "codeLines": [
                    "CREATE TABLE produto (cod INT PK, preco REAL);",
                    "INSERT INTO produto VALUES (1, 120.0);",
                    "UPDATE produto SET preco = 135.0 WHERE cod = 1;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "esquema": "produto(cod,preco)",
                            "estado": "S0 (vazio)",
                            "tuplas": "0"
                        },
                        "note": "DDL cria o esquema no catalogo; instancia comeca vazia.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "CAT",
                                "label": "Esquema",
                                "val": "produto(cod,preco)",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "T[0]",
                                "label": "Tupla 0",
                                "val": "NULL",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "esquema": "produto(cod,preco)",
                            "estado": "S1",
                            "tuplas": "1"
                        },
                        "note": "INSERT valida preco > 0 e gera o estado valido S1.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "CAT",
                                "label": "Esquema",
                                "val": "produto(cod,preco)",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "T[0]",
                                "label": "Tupla 0",
                                "val": "(1, 120.0)",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "esquema": "produto(cod,preco)",
                            "estado": "S2",
                            "tuplas": "1"
                        },
                        "note": "UPDATE muda a instancia para S2 mantendo o mesmo esquema.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "CAT",
                                "label": "Esquema",
                                "val": "produto(cod,preco)",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "T[0]",
                                "label": "Tupla 0",
                                "val": "(1, 135.0)",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-1-7",
        "num": "1.7",
        "title": "Arquitetura de Três Esquemas (Externo, Conceitual e Interno)",
        "pdfRef": "Elmasri Cap. 2 (2.2, pp. 41-43)",
        "summary": "Domine os tres niveis da arquitetura ANSI/SPARC (Externo, Conceitual e Interno) e o papel dos mapeamentos entre camadas.",
        "conceptHtml": "<p>Proposta para alcancar a independencia de dados e separar aplicacoes do armazenamento fisico, a <strong>Arquitetura de Tres Esquemas</strong> organiza o SGBD em tres niveis:</p><ul><li><strong>Nivel Interno (Esquema Interno):</strong> Descreve o armazenamento fisico completo no disco (estruturas de arquivo, blocos, compressao e caminhos de acesso/indices).</li><li><strong>Nivel Conceitual (Esquema Conceitual):</strong> Descreve a estrutura global de todo o banco de dados para a comunidade de usuarios, ocultando detalhes fisicos e focando entidades, tipos, relacionamentos e restricoes.</li><li><strong>Nivel Externo / de Visao (Esquemas Externos):</strong> Define multiplas visoes personalizadas (<em>views</em>) para grupos especificos de usuarios, mostrando apenas o recorte pertinente e ocultando o restante.</li></ul><p><strong>Ponto crucial:</strong> Os tres esquemas sao apenas <strong>descricoes (metadados)</strong>; os dados reais residem fisicamente apenas no nivel fisico/armazenado. O SGBD traduz requisicoes de um nivel para outro usando <strong>mapeamentos</strong> (Externo/Conceitual e Conceitual/Interno).</p><p><strong>Analogia:</strong> Uma universidade tem um unico prontuario academico global (conceitual), armazenado em pastas e ficharios numerados no arquivo morto (interno), mas o professor so ve a lista de notas e o financeiro so ve os boletos (externo).</p>",
        "language": "sql",
        "code": "-- NIVEL CONCEITUAL: estrutura logica global da tabela\nCREATE TABLE aluno (\n    ra       INTEGER PRIMARY KEY,\n    nome     TEXT NOT NULL,\n    cpf      TEXT NOT NULL UNIQUE,\n    bolsa    REAL DEFAULT 0.0\n);\n\n-- NIVEL EXTERNO (Visao 1 - Secretaria Academica, oculta bolsa):\nCREATE VIEW vw_academico AS\nSELECT ra, nome FROM aluno;\n\n-- NIVEL INTERNO (Otimizacao fisica transparente ao usuario):\nCREATE INDEX idx_aluno_nome ON aluno(nome);",
        "logicSteps": [
            "Nivel Externo apresenta recortes customizados (views) e protege dados sensiveis de grupos especificos.",
            "Nivel Conceitual unifica todas as tabelas, chaves e regras do minimundo em um modelo logico unico.",
            "Nivel Interno especifica armazenamento fisico e indices; mapeamentos conectam as camadas sem expor o disco."
        ],
        "pitfall": "Pensar que cada nivel armazena uma copia separada dos dados. Na verdade, os dados existem apenas uma vez no armazenamento fisico; os niveis externo e conceitual sao descricoes estruturais mantidas no catalogo, ligadas por mapeamentos.",
        "memoryDiagram": {
            "caption": "Tres niveis ANSI/SPARC: usuarios acessam Visoes Externas que sao mapeadas ao Conceitual e ao Interno.",
            "cells": [
                {
                    "idx": 0,
                    "addr": "EXTERNO",
                    "val": "vw_academico(ra, nome)",
                    "tag": "Visoes por perfil"
                },
                {
                    "idx": 1,
                    "addr": "CONCEITUAL",
                    "val": "aluno(ra, nome, cpf, bolsa)",
                    "tag": "Esquema global"
                },
                {
                    "idx": 2,
                    "addr": "INTERNO",
                    "val": "Paginas 4KB + idx_aluno_nome",
                    "tag": "Armazenamento fisico"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-7",
                "tabLabel": "Mapeamento 3 Niveis",
                "badge": "1D • ANSI/SPARC",
                "title": "Traducao de consulta entre os 3 esquemas",
                "desc": "Acompanhe o caminho de uma consulta da Visao Externa ate o Nivel Interno.",
                "kind": "1d",
                "codeLines": [
                    "SELECT ra, nome FROM vw_academico WHERE nome = 'Lia';",
                    "-- Mapeamento Externo->Conceitual reescreve para tabela aluno",
                    "-- Mapeamento Conceitual->Interno usa idx_aluno_nome no disco"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "nivel": "Externo",
                            "objeto": "vw_academico"
                        },
                        "note": "Aplicacao solicita dados pela visao externa sem saber do resto da tabela.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "EXT",
                                "label": "Externo",
                                "val": "vw_academico",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "CON",
                                "label": "Conceitual",
                                "val": "aluno",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "INT",
                                "label": "Interno",
                                "val": "idx_nome",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "nivel": "Conceitual",
                            "objeto": "aluno(ra,nome)"
                        },
                        "note": "Mapeamento Externo/Conceitual traduz a view para atributos da tabela aluno.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "EXT",
                                "label": "Externo",
                                "val": "vw_academico",
                                "active": False,
                                "ptrs": ["CON"]
                            },
                            {
                                "idx": 1,
                                "addr": "CON",
                                "label": "Conceitual",
                                "val": "SELECT ra,nome",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "INT",
                                "label": "Interno",
                                "val": "idx_nome",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "nivel": "Interno",
                            "acesso": "B+-Tree idx_aluno_nome"
                        },
                        "note": "Mapeamento Conceitual/Interno escolhe o indice fisico para ler a pagina exata.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "EXT",
                                "label": "Externo",
                                "val": "vw_academico",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "CON",
                                "label": "Conceitual",
                                "val": "aluno",
                                "active": False,
                                "ptrs": ["INT"]
                            },
                            {
                                "idx": 2,
                                "addr": "INT",
                                "label": "Interno",
                                "val": "Page#12 -> Lia",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-1-8",
        "num": "1.8",
        "title": "Independência de Dados Lógica e Física",
        "pdfRef": "Elmasri Cap. 2 (2.2, pp. 41-43)",
        "summary": "Entenda como a independencia logica protege visoes contra mudancas conceituais e como a independencia fisica protege o esquema conceitual contra mudancas em disco.",
        "conceptHtml": "<p>A grande finalidade da arquitetura de tres esquemas e prover <strong>independencia de dados</strong> em dois niveis:</p><ul><li><strong>Independencia Logica de Dados:</strong> Capacidade de alterar o <strong>esquema conceitual</strong> (adicionar coluna, dividir tabela, incluir nova restricao) sem precisar alterar os <strong>esquemas externos</strong> nem os programas de aplicacao existentes. Basta ajustar o mapeamento Externo/Conceitual.</li><li><strong>Independencia Fisica de Dados:</strong> Capacidade de alterar o <strong>esquema interno</strong> (criar ou remover indices, mudar organizacao de arquivo de heap para hash, compactar blocos ou trocar SSD) sem alterar o <strong>esquema conceitual</strong> ou os externos. Basta ajustar o mapeamento Conceitual/Interno.</li></ul><p><strong>Analogia:</strong> Trocar o motor de um carro de combustao para eletrico mantendo exatamente o mesmo volante e pedais e <em>independencia fisica</em>; mudar a organizacao interna da oficina mantendo o mesmo balcao de atendimento para o cliente e <em>independencia logica</em>.</p><p><strong>Ponte com ATP:</strong> Em ATP, trocar um arquivo sequencial por um arquivo com indice exigia reescrever os <code>fseek</code> de toda a aplicacao (zero independencia fisica). No SGBD, um simples <code>CREATE INDEX</code> acelera todas as queries sem mudar uma linha do app.</p>",
        "language": "sql",
        "code": "-- INDEPENDENCIA FISICA: adicionar indice muda o nivel interno,\n-- mas nenhuma consulta ou view precisa ser alterada:\nCREATE TABLE pedido (\n    id_pedido INTEGER PRIMARY KEY,\n    cliente   TEXT NOT NULL,\n    total     REAL NOT NULL\n);\nCREATE INDEX idx_pedido_cliente ON pedido(cliente); -- Zero impacto no SQL do app\n\n-- INDEPENDENCIA LOGICA: tabela conceitual ganha nova coluna 'canal',\n-- mas a view legada continua entregando o contrato antigo:\nALTER TABLE pedido ADD COLUMN canal TEXT DEFAULT 'WEB';\nCREATE VIEW vw_pedido_legado AS SELECT id_pedido, cliente, total FROM pedido;",
        "logicSteps": [
            "Independencia Fisica isola o esquema conceitual de mudancas de armazenamento, particionamento e indices.",
            "Independencia Logica isola visoes externas e apps de evolucoes no esquema conceitual (ex.: novos campos).",
            "A independencia logica e mais dificil de atingir porque apps frequentemente dependem da estrutura logica das tabelas."
        ],
        "pitfall": "Trocar os conceitos em questoes de concurso: adicionar um <strong>indice</strong> ou mudar o arquivo de heap para arvore B+ e exemplo de <strong>independencia fisica</strong> (nao logica!), pois afeta apenas o esquema interno.",
        "memoryDiagram": {
            "caption": "Fronteiras de protecao: cada mapeamento absorve mudancas da camada imediatamente abaixo.",
            "cells": [
                {
                    "idx": 0,
                    "addr": "LOGICA",
                    "val": "Muda Conceitual -> View intacta",
                    "tag": "Independencia Logica"
                },
                {
                    "idx": 1,
                    "addr": "FISICA",
                    "val": "Muda Interno -> Conceitual intacto",
                    "tag": "Independencia Fisica"
                },
                {
                    "idx": 2,
                    "addr": "DIFICIL",
                    "val": "Logica > Fisica em complexidade",
                    "tag": "Regra pratica (Elmasri)"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-8",
                "tabLabel": "Logica vs Fisica",
                "badge": "1D • Isolamento",
                "title": "Testando mudancas nos niveis Interno e Conceitual",
                "desc": "Veja quais camadas permanecem intocadas em cada tipo de alteracao.",
                "kind": "1d",
                "codeLines": [
                    "CREATE INDEX idx_pedido_cliente ON pedido(cliente);",
                    "ALTER TABLE pedido ADD COLUMN canal TEXT;",
                    "SELECT id_pedido, cliente, total FROM vw_pedido_legado;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "mudanca": "Interno (Indice)",
                            "conceitual": "Intacto",
                            "externo": "Intacto"
                        },
                        "note": "Criar indice altera somente o nivel interno -> Independencia Fisica.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "EXT",
                                "label": "Externo",
                                "val": "Intacto",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "CON",
                                "label": "Conceitual",
                                "val": "Intacto",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "INT",
                                "label": "Interno",
                                "val": "+idx_cliente",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "mudanca": "Conceitual (+canal)",
                            "interno": "Ajustado",
                            "externo": "Intacto"
                        },
                        "note": "Nova coluna muda o conceitual; a visao antiga continua valida -> Independencia Logica.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "EXT",
                                "label": "Externo",
                                "val": "Intacto",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "CON",
                                "label": "Conceitual",
                                "val": "+col canal",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "INT",
                                "label": "Interno",
                                "val": "Ajustado",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "app_legado": "Compativel",
                            "colunas_retornadas": "3"
                        },
                        "note": "O aplicativo legado continua executando sua consulta sem modificacao.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "EXT",
                                "label": "Externo",
                                "val": "3 cols OK",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "CON",
                                "label": "Conceitual",
                                "val": "4 cols",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "INT",
                                "label": "Interno",
                                "val": "Indice ativo",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-1-9",
        "num": "1.9",
        "title": "Linguagens do SGBD: DDL, DML, DCL e TCL",
        "pdfRef": "Elmasri Cap. 2 (2.3, pp. 43-45); Machado Cap. 14 (pp. 308-314)",
        "summary": "Classifique corretamente os subconjuntos da linguagem SQL: DDL (estrutura), DML/DQL (dados), DCL (permissoes) e TCL (transacoes).",
        "conceptHtml": "<p>Para interagir com os diferentes niveis do SGBD, a SQL e dividida em sublinguagens funcionais:</p><ul><li><strong>DDL (Data Definition Language):</strong> Define e altera o <em>esquema</em> (<code>CREATE</code>, <code>ALTER</code>, <code>DROP</code>, <code>TRUNCATE</code>). Atualiza o catalogo do sistema.</li><li><strong>DML (Data Manipulation Language):</strong> Manipula os <em>dados</em> (<code>INSERT</code>, <code>UPDATE</code>, <code>DELETE</code> — e muitos autores incluem <code>SELECT</code> aqui ou em uma subcategoria <strong>DQL</strong>). Pode ser <strong>nao-procedural/declarativa</strong> (diz <em>o que</em> deseja, como SQL) ou procedural (diz <em>como</em> navegar).</li><li><strong>DCL (Data Control Language):</strong> Controla acesso e privilegios (<code>GRANT</code>, <code>REVOKE</code>).</li><li><strong>TCL (Transaction Control Language):</strong> Gerencia limites de transacao (<code>BEGIN</code>, <code>COMMIT</code>, <code>ROLLBACK</code>, <code>SAVEPOINT</code>).</li></ul><p><strong>Analogia:</strong> DDL constroi as prateleiras da loja; DML coloca, altera e retira produtos das prateleiras; DCL entrega chaves aos funcionarios; TCL funciona como o caixa fechando ou cancelando uma compra inteira.</p>",
        "language": "sql",
        "code": "-- DDL: define estrutura (esquema)\nCREATE TABLE conta (\n    id    INTEGER PRIMARY KEY,\n    saldo REAL NOT NULL CHECK (saldo >= 0)\n);\n\n-- TCL + DML: manipula instancias dentro de transacao atomica\nBEGIN TRANSACTION;\nINSERT INTO conta VALUES (1, 500.0);\nUPDATE conta SET saldo = saldo - 100.0 WHERE id = 1;\nCOMMIT;\n\n-- DCL (em SGBDs multiusuario como PostgreSQL):\n-- GRANT SELECT, UPDATE ON conta TO operador_caixa;\n-- REVOKE DELETE ON conta FROM operador_caixa;",
        "logicSteps": [
            "DDL atua sobre o esquema (CREATE, ALTER, DROP) e grava definicoes no catalogo.",
            "DML atua sobre as tuplas (INSERT, UPDATE, DELETE, SELECT) de forma declarativa (baseada em conjuntos).",
            "DCL controla autorizacao (GRANT/REVOKE) e TCL garante atomicidade de blocos DML (COMMIT/ROLLBACK)."
        ],
        "pitfall": "Confundir <code>DROP TABLE</code> (DDL — apaga a definicao e os dados da tabela) com <code>DELETE FROM tabela</code> (DML — remove apenas as linhas, mantendo o esquema intacto e sujeito a <code>ROLLBACK</code>).",
        "memoryDiagram": {
            "caption": "Sublinguagens SQL mapeadas aos alvos do SGBD.",
            "cells": [
                {
                    "idx": 0,
                    "addr": "DDL",
                    "val": "CREATE / ALTER / DROP",
                    "tag": "Alvo: Esquema (Catalogo)"
                },
                {
                    "idx": 1,
                    "addr": "DML/DQL",
                    "val": "INSERT / UPDATE / SELECT",
                    "tag": "Alvo: Instancias (Tuplas)"
                },
                {
                    "idx": 2,
                    "addr": "DCL",
                    "val": "GRANT / REVOKE",
                    "tag": "Alvo: Privilegios"
                },
                {
                    "idx": 3,
                    "addr": "TCL",
                    "val": "COMMIT / ROLLBACK",
                    "tag": "Alvo: Transacoes"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-9",
                "tabLabel": "DDL DML TCL",
                "badge": "1D • Sublinguagens",
                "title": "Efeito de DDL, DML e TCL no catalogo e nas tuplas",
                "desc": "Observe qual area do SGBD cada comando modifica.",
                "kind": "1d",
                "codeLines": [
                    "CREATE TABLE conta (id INT PK, saldo REAL);",
                    "BEGIN; INSERT INTO conta VALUES (1, 500.0);",
                    "ROLLBACK;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "sublinguagem": "DDL",
                            "catalogo": "conta criada",
                            "tuplas": "0"
                        },
                        "note": "CREATE TABLE registra o esquema no catalogo do SGBD.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "CAT",
                                "label": "Catalogo",
                                "val": "conta",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "LOG",
                                "label": "Tx Log",
                                "val": "-",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "DATA",
                                "label": "Dados",
                                "val": "0 linhas",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "sublinguagem": "TCL + DML",
                            "tx": "ativa",
                            "tuplas": "1 (pendente)"
                        },
                        "note": "BEGIN inicia transacao; INSERT cria tupla provisoria registrada no log.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "CAT",
                                "label": "Catalogo",
                                "val": "conta",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "LOG",
                                "label": "Tx Log",
                                "val": "INS(1,500)",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "DATA",
                                "label": "Dados",
                                "val": "(1,500)*",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "sublinguagem": "TCL",
                            "tx": "desfeita",
                            "tuplas": "0"
                        },
                        "note": "ROLLBACK desfaz o INSERT (DML), mas a tabela criada pelo DDL permanece.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "CAT",
                                "label": "Catalogo",
                                "val": "conta",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "LOG",
                                "label": "Tx Log",
                                "val": "ABORT",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "DATA",
                                "label": "Dados",
                                "val": "0 linhas",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-1-10",
        "num": "1.10",
        "title": "Ambiente e Módulos Internos do SGBD",
        "pdfRef": "Elmasri Cap. 2 (2.4, pp. 45-48)",
        "summary": "Acompanhe o caminho de uma consulta SQL dentro do motor do SGBD: compilador DDL, processador de consultas, otimizador e gerenciador de dados armazenados.",
        "conceptHtml": "<p>Um SGBD e um sistema modular complexo. Na parte superior, ele recebe comandos de usuarios, DBAs e programas de aplicacao. Os principais componentes internos sao:</p><ul><li><strong>Compilador DDL:</strong> Analisa definicoes de esquema e grava os metadados no catalogo do sistema.</li><li><strong>Compilador e Otimizador de Consultas:</strong> Faz analise lexica/sintatica (<em>parsing</em>), valida nomes no catalogo e escolhe o <strong>plano de execucao</strong> de menor custo (ex.: usar indice B+ ou varredura sequencial).</li><li><strong>Processador em Tempo de Execucao (Runtime):</strong> Executa planos compilados e acessa o <strong>Gerenciador de Dados Armazenados</strong>, que coordena buffer em RAM, chamadas ao SO para leitura de blocos em disco, controle de concorrencia e recuperacao via log.</li></ul><p><strong>Analogia:</strong> Quando voce faz um pedido complexo em um restaurante, o garcom anota (<em>parser</em>), o chef decide a ordem mais rapida de preparo (<em>otimizador</em>), e os cozinheiros pegam ingredientes na geladeira do dia (<em>buffer manager</em>) ou no estoque congelado (<em>disco</em>).</p>",
        "language": "sql",
        "code": "-- Inspecionando o plano escolhido pelo Otimizador de Consultas no SQLite:\nCREATE TABLE livro (\n    isbn   TEXT PRIMARY KEY,\n    titulo TEXT NOT NULL,\n    ano    INTEGER\n);\nCREATE INDEX idx_livro_ano ON livro(ano);\n\n-- O otimizador decide se usa idx_livro_ano (SEARCH) ou varredura (SCAN):\nEXPLAIN QUERY PLAN\nSELECT titulo FROM livro WHERE ano = 2024;",
        "logicSteps": [
            "O Parser valida sintaxe SQL e verifica no catalogo se tabelas e colunas realmente existem.",
            "O Otimizador estima custos (I/O e CPU) com estatisticas do catalogo para escolher o melhor plano fisico.",
            "O Gerenciador de Dados Armazenados conversa com o Buffer Manager e o Sistema Operacional para ler paginas do disco."
        ],
        "pitfall": "Acreditar que o SGBD escreve diretamente nos setores fisicos do disco ignorando o Sistema Operacional. Na arquitetura classica, o Gerenciador de Dados Armazenados normalmente solicita leitura/escrita de blocos ao <strong>Gerenciador de Arquivos do SO</strong> (embora alguns SGBDs de alta performance usem raw devices opcionalmente).",
        "memoryDiagram": {
            "caption": "Pipeline interno de uma consulta SQL ate os blocos em disco.",
            "cells": [
                {
                    "idx": 0,
                    "addr": "MOD-1",
                    "val": "Parser + Catalogo",
                    "tag": "Validacao sintatica/semantica"
                },
                {
                    "idx": 1,
                    "addr": "MOD-2",
                    "val": "Otimizador (Plano)",
                    "tag": "Escolha de indice/join"
                },
                {
                    "idx": 2,
                    "addr": "MOD-3",
                    "val": "Runtime + Buffer",
                    "tag": "Execucao em RAM"
                },
                {
                    "idx": 3,
                    "addr": "MOD-4",
                    "val": "SO / Disco",
                    "tag": "Leitura de paginas"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-10",
                "tabLabel": "Pipeline SGBD",
                "badge": "1D • Arquitetura Interna",
                "title": "Jornada de um SELECT dentro do SGBD",
                "desc": "Acompanhe cada modulo interno acionado por uma consulta SQL.",
                "kind": "1d",
                "codeLines": [
                    "SELECT titulo FROM livro WHERE ano = 2024;",
                    "-- 1) Parser + Catalogo | 2) Otimizador",
                    "-- 3) Runtime + Buffer Manager -> Resultado"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "fase": "Parsing",
                            "tabela_valida": "True",
                            "coluna": "ano"
                        },
                        "note": "Parser gera arvore sintatica e valida 'livro' e 'ano' no catalogo.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "PAR",
                                "label": "Parser",
                                "val": "AST OK",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "OPT",
                                "label": "Otimiz.",
                                "val": "Aguardando",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "BUF",
                                "label": "Buffer",
                                "val": "Aguardando",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "fase": "Otimizacao",
                            "plano": "SEARCH livro USING idx_livro_ano"
                        },
                        "note": "Otimizador consulta estatisticas e escolhe busca por indice em vez de Full Scan.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "PAR",
                                "label": "Parser",
                                "val": "AST OK",
                                "active": False,
                                "ptrs": ["OPT"]
                            },
                            {
                                "idx": 1,
                                "addr": "OPT",
                                "label": "Otimiz.",
                                "val": "Index Seek",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "BUF",
                                "label": "Buffer",
                                "val": "Aguardando",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "fase": "Execucao",
                            "cache_hit": "Pagina #7"
                        },
                        "note": "Runtime pede a pagina #7 ao Buffer Manager e retorna os titulos.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "PAR",
                                "label": "Parser",
                                "val": "AST OK",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "OPT",
                                "label": "Otimiz.",
                                "val": "Index Seek",
                                "active": False,
                                "ptrs": ["BUF"]
                            },
                            {
                                "idx": 2,
                                "addr": "BUF",
                                "label": "Buffer",
                                "val": "Page#7 -> RAM",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-1-11",
        "num": "1.11",
        "title": "Arquiteturas Centralizadas, Cliente/Servidor (2 e 3 Camadas)",
        "pdfRef": "Elmasri Cap. 2 (2.5, pp. 48-51)",
        "summary": "Compare arquiteturas centralizadas (mainframe), cliente/servidor em 2 camadas e aplicacoes web em 3 camadas (apresentacao, negocio e dados).",
        "conceptHtml": "<p>Historicamente, os SGBDs evoluiram de <strong>arquiteturas centralizadas</strong> (um mainframe executando terminais burros, SGBD e aplicacao na mesma maquina) para arquiteturas distribuidas em rede:</p><ul><li><strong>Cliente/Servidor em 2 Camadas:</strong> O <em>Cliente</em> roda a interface grafica e a logica da aplicacao, enviando comandos SQL pela rede (via ODBC/JDBC) ao <em>Servidor de BD</em>, que executa as consultas e devolve os resultados.</li><li><strong>Cliente/Servidor em 3 Camadas (Web/Corporativa):</strong> Introduz uma camada intermediaria — o <strong>Servidor de Aplicacao</strong> — entre o cliente (navegador/app leve) e o Servidor de BD. O cliente nunca fala SQL diretamente com o banco; ele envia requisicoes HTTP/API ao servidor de aplicacao, que aplica regras de negocio, gerencia pool de conexoes e envia SQL ao SGBD.</li></ul><p><strong>Analogia:</strong> Em 2 camadas, o cliente vai direto ao balcao da cozinha fazer seu pedido em codigo tecnico; em 3 camadas, ha um salao com garcons e sistema de pedidos (camada de negocio) que valida pagamentos antes de acionar a cozinha (BD).</p>",
        "language": "sql",
        "code": "-- Em 3 camadas, o cliente envia REST/JSON (ex.: POST /pedidos);\n-- O Servidor de Aplicacao valida regras e dispara SQL parametrizado ao SGBD:\nCREATE TABLE sessao_pool (\n    id_conn   INTEGER PRIMARY KEY,\n    camada    TEXT NOT NULL,\n    papel     TEXT NOT NULL\n);\nINSERT INTO sessao_pool VALUES\n    (1, 'Camada 1 (Cliente)', 'Interface Web / Mobile'),\n    (2, 'Camada 2 (App Server)', 'Regras de Negocio e Pool'),\n    (3, 'Camada 3 (SGBD)', 'Persistencia, SQL e ACID');\nSELECT * FROM sessao_pool ORDER BY id_conn;",
        "logicSteps": [
            "Centralizada concentra processamento, terminal e armazenamento em um unico computador.",
            "2 camadas acopla logica de negocio no cliente pesado e expoe conexoes SQL diretamente na rede.",
            "3 camadas isola regras de negocio e seguranca no Servidor de Aplicacao, aumentando escalabilidade web."
        ],
        "pitfall": "Confundir a <strong>Arquitetura de 3 Esquemas</strong> (abstracao interna do SGBD: Externo, Conceitual, Interno) com a <strong>Arquitetura Cliente/Servidor em 3 Camadas</strong> (topologia de rede: Cliente, Servidor de Aplicacao, Servidor de BD).",
        "memoryDiagram": {
            "caption": "Topologia em 3 Camadas: Cliente (Browser) <-> App Server (Regras/API) <-> SGBD (Dados).",
            "cells": [
                {
                    "idx": 0,
                    "addr": "TIER-1",
                    "val": "Browser / App UI",
                    "tag": "Camada 1: Apresentacao"
                },
                {
                    "idx": 1,
                    "addr": "TIER-2",
                    "val": "API / Regras / Auth",
                    "tag": "Camada 2: Logica de Negocio"
                },
                {
                    "idx": 2,
                    "addr": "TIER-3",
                    "val": "PostgreSQL / SGBD",
                    "tag": "Camada 3: Servidor de BD"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-11",
                "tabLabel": "3 Camadas Web",
                "badge": "1D • Topologia",
                "title": "Fluxo de requisicao em arquitetura de 3 camadas",
                "desc": "Veja como uma acao do usuario atravessa apresentacao, negocio e SGBD.",
                "kind": "1d",
                "codeLines": [
                    "// Browser envia HTTPS POST /matricula",
                    "// App Server valida token e pre-requisitos",
                    "INSERT INTO matricula VALUES (10, 'BD1', 0.0);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "tier": "1 (Cliente)",
                            "protocolo": "HTTPS"
                        },
                        "note": "Navegador nao conhece SQL nem credenciais do banco; envia JSON ao App Server.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "T1",
                                "label": "Cliente",
                                "val": "POST /mat",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "T2",
                                "label": "AppSrv",
                                "val": "Idle",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "T3",
                                "label": "SGBD",
                                "val": "Idle",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "tier": "2 (App Server)",
                            "validacao": "JWT + Regra OK"
                        },
                        "note": "Camada de negocio autentica usuario e monta comando parametrizado.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "T1",
                                "label": "Cliente",
                                "val": "Aguardando",
                                "active": False,
                                "ptrs": ["T2"]
                            },
                            {
                                "idx": 1,
                                "addr": "T2",
                                "label": "AppSrv",
                                "val": "Valida regra",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "T3",
                                "label": "SGBD",
                                "val": "Idle",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "tier": "3 (SGBD)",
                            "sql": "INSERT OK",
                            "commit": "True"
                        },
                        "note": "SGBD executa a transacao com ACID e devolve confirmacao para T2 -> T1.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "T1",
                                "label": "Cliente",
                                "val": "201 Created",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "T2",
                                "label": "AppSrv",
                                "val": "Repassa OK",
                                "active": False,
                                "ptrs": ["T3"]
                            },
                            {
                                "idx": 2,
                                "addr": "T3",
                                "label": "SGBD",
                                "val": "Commit BD",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-1-12",
        "num": "1.12",
        "title": "Classificação dos SGBDs (Relacional, Objeto-Relacional, NoSQL, Distribuídos)",
        "pdfRef": "Elmasri Cap. 2 (2.6, pp. 51-54); Cap. 11 (pp. 255-266)",
        "summary": "Reconheca os criterios de classificacao dos SGBDs: modelo de dados (Relacional, OO/OR, NoSQL), numero de usuarios, distribuicao de sites e proposito.",
        "conceptHtml": "<p>Elmasri classifica os SGBDs segundo quatro criterios principais:</p><ul><li><strong>Modelo de dados:</strong> <em>Relacionais</em> (tabelas e SQL, como PostgreSQL/MySQL/SQLite), <em>Objeto-Relacionais</em> (estendem tabelas com tipos complexos, arrays e heranca), <em>Orientados a Objetos</em> e <strong>NoSQL</strong> (chave-valor, documentos JSON, familias de colunas e grafos, voltados a escala horizontal e esquema flexivel).</li><li><strong>Numero de usuarios:</strong> Monousuario (desktop/embarcado) vs. Multiusuario (concorrencia).</li><li><strong>Numero de sites (distribuicao):</strong> Centralizado (1 servidor) vs. <strong>SGBD Distribuido</strong> (dados fragmentados ou replicados em varios nos geograficos, homogeneos ou heterogeneos).</li><li><strong>Proposito e custo:</strong> Proposito geral (OLTP/OLAP) vs. proposito especial (reservas aereas, tempo real).</li></ul><p><strong>Analogia:</strong> Escolher entre tipos de SGBD e escolher o veiculo certo: Relacional e um caminhao padrao versatil; NoSQL de grafos e uma moto agil para navegar conexoes sociais; SGBD distribuido e uma frota coordenada em varias cidades.</p>",
        "language": "sql",
        "code": "-- Exemplo comparativo de registro estruturado (Relacional) vs JSON (NoSQL/Hibrido):\nCREATE TABLE catalogo_sgbd (\n    nome      TEXT PRIMARY KEY,\n    modelo    TEXT NOT NULL,\n    esquema   TEXT NOT NULL\n);\nINSERT INTO catalogo_sgbd VALUES\n    ('PostgreSQL', 'Objeto-Relacional', 'Esquema rigido + suporte JSONB'),\n    ('SQLite',     'Relacional Embarcado', 'Arquivo unico / local'),\n    ('MongoDB',    'NoSQL Documentos', 'Schema-on-read (BSON/JSON)'),\n    ('Neo4j',      'NoSQL Grafos', 'Nos e arestas nativos');\nSELECT nome, modelo FROM catalogo_sgbd ORDER BY nome;",
        "logicSteps": [
            "SGBDs Relacionais impoem schema-on-write (esquema validado antes de gravar) e forte consistencia ACID.",
            "SGBDs NoSQL priorizam escalabilidade horizontal, baixa latencia ou modelos nao-tabulares (documentos, grafos, chave-valor).",
            "SGBDs Distribuidos dividem (fragmentacao) ou copiam (replicacao) dados entre multiplos nos de rede."
        ],
        "pitfall": "Dizer que 'NoSQL significa proibido usar SQL ou que substituiu totalmente os SGBDs relacionais'. Hoje NoSQL significa <em>Not Only SQL</em>: sistemas modernos combinam SGBDs relacionais (para transacoes financeiras/ACID) com NoSQL (para caches, logs, sessoes ou grafos).",
        "memoryDiagram": {
            "caption": "Espectro de modelos: rigidez estrutural e ACID (Relacional) vs. flexibilidade e escala horizontal (NoSQL).",
            "cells": [
                {
                    "idx": 0,
                    "addr": "REL",
                    "val": "Tuplas fixas + JOIN + ACID",
                    "tag": "Relacional / OR"
                },
                {
                    "idx": 1,
                    "addr": "DOC",
                    "val": "{id:1, tags:['a','b']}",
                    "tag": "NoSQL Documento"
                },
                {
                    "idx": 2,
                    "addr": "KV",
                    "val": "key -> blob opaco O(1)",
                    "tag": "NoSQL Chave-Valor"
                },
                {
                    "idx": 3,
                    "addr": "GRAPH",
                    "val": "(Ana)-[:SEGUE]->(Bia)",
                    "tag": "NoSQL Grafos"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-12",
                "tabLabel": "Escolha de SGBD",
                "badge": "1D • Taxonomia",
                "title": "Classificacao de cenarios por familia de SGBD",
                "desc": "Relacione o requisito principal do problema ao tipo de SGBD mais indicado.",
                "kind": "1d",
                "codeLines": [
                    "-- Cenario A: Transferencias bancarias com FK e ACID",
                    "-- Cenario B: Catalogo de produtos com atributos variaveis (JSON)",
                    "-- Cenario C: Recomendacao por rede de amigos (saltos em grafo)"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "cenario": "Bancario",
                            "sgbd": "Relacional",
                            "motivo": "ACID + Schema"
                        },
                        "note": "Integridade referencial estrita e transacoes atomicas apontam para SGBD Relacional.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "A",
                                "label": "Banco",
                                "val": "Relacional",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "B",
                                "label": "Catalogo",
                                "val": "-",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "C",
                                "label": "Rede",
                                "val": "-",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "cenario": "E-commerce variado",
                            "sgbd": "NoSQL Documentos",
                            "motivo": "Esquema flexivel"
                        },
                        "note": "Camiseta tem tamanho; notebook tem RAM e CPU -> documentos JSON acomodam bem.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "A",
                                "label": "Banco",
                                "val": "Relacional",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "B",
                                "label": "Catalogo",
                                "val": "Documentos",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "C",
                                "label": "Rede",
                                "val": "-",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "cenario": "Rede social",
                            "sgbd": "NoSQL Grafos",
                            "motivo": "Travessia O(grau)"
                        },
                        "note": "Amigos de amigos evitam multiplos JOINs pesados usando ponteiros nativos de grafo.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "A",
                                "label": "Banco",
                                "val": "Relacional",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "B",
                                "label": "Catalogo",
                                "val": "Documentos",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "C",
                                "label": "Rede",
                                "val": "Grafos",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-1-13",
        "num": "1.13",
        "title": "Visão Geral do Ciclo de Vida e Abstração de Projeto de BD",
        "pdfRef": "Machado Cap. 1 (pp. 22-27); Elmasri Cap. 10 (10.2, pp. 224-237)",
        "summary": "Siga o fluxo metodologico do projeto de banco de dados: levantamento de requisitos, projeto conceitual (MER), projeto logico (mapeamento) e projeto fisico.",
        "conceptHtml": "<p>Construir um banco de dados sem metodo gera tabelas redundantes e anomalias. Machado e Elmasri estruturam o ciclo de projeto de BD em quatro fases sequenciais e iterativas:</p><ol><li><strong>Analise e Levantamento de Requisitos:</strong> Entrevistar usuarios e documentar dados e transacoes necessarias do minimundo.</li><li><strong>Projeto Conceitual:</strong> Produzir o diagrama <strong>MER/DER</strong> independente de SGBD, capturando entidades, atributos e cardinalidades.</li><li><strong>Projeto Logico (Mapeamento):</strong> Converter o MER no modelo representacional do SGBD escolhido (tabelas relacionais, chaves primarias/estrangeiras e normalizacao).</li><li><strong>Projeto Fisico:</strong> Definir tipos exatos, particionamento, organizacao de arquivos e indices de desempenho em SQL DDL.</li></ol><p><strong>Analogia:</strong> Nao se compra cimento antes da planta arquitetonica: primeiro ouvimos o morador (requisitos), desenhamos o esboco dos comodos (conceitual), detalhamos medidas (logico) e escolhemos materiais e fundacoes (fisico).</p>",
        "language": "sql",
        "code": "-- Resultado da Fase 3 (Logica) + Fase 4 (Fisica) para o requisito:\n-- 'Cada medico atende varias consultas; cada paciente participa de varias consultas.'\nCREATE TABLE medico (\n    crm  INTEGER PRIMARY KEY,\n    nome TEXT NOT NULL\n);\n\nCREATE TABLE paciente (\n    cpf  TEXT PRIMARY KEY,\n    nome TEXT NOT NULL\n);\n\n-- Relacionamento N:M com atributo 'data_hora' mapeado para tabela associativa:\nCREATE TABLE consulta (\n    crm       INTEGER NOT NULL,\n    cpf       TEXT NOT NULL,\n    data_hora TEXT NOT NULL,\n    PRIMARY KEY (crm, cpf, data_hora),\n    FOREIGN KEY (crm) REFERENCES medico(crm),\n    FOREIGN KEY (cpf) REFERENCES paciente(cpf)\n);",
        "logicSteps": [
            "Requisitos respondem 'o que o negocio precisa guardar e consultar' antes de qualquer codigo SQL.",
            "Projeto Conceitual foca semantica (MER) e e independente de fabricante (Oracle, Postgres, MySQL).",
            "Projeto Logico aplica mapeamento MER->Relacional e normalizacao; Projeto Fisico gera DDL e indices."
        ],
        "pitfall": "Pular direto para o <code>CREATE TABLE</code> sem passar pela analise de requisitos e modelagem conceitual. Erros de cardinalidade descobertos apos o sistema em producao custam ordens de grandeza mais caro para corrigir.",
        "memoryDiagram": {
            "caption": "Pipeline de abstracao: cada fase reduz a abstracao semantica e aumenta o detalhamento tecnico.",
            "cells": [
                {
                    "idx": 0,
                    "addr": "FASE-1",
                    "val": "Requisitos (Texto/Entrevistas)",
                    "tag": "Minimundo"
                },
                {
                    "idx": 1,
                    "addr": "FASE-2",
                    "val": "Conceitual (MER / DER)",
                    "tag": "Independente de SGBD"
                },
                {
                    "idx": 2,
                    "addr": "FASE-3",
                    "val": "Logico (Tabelas + PK/FK)",
                    "tag": "Dependente do modelo"
                },
                {
                    "idx": 3,
                    "addr": "FASE-4",
                    "val": "Fisico (DDL + Indices)",
                    "tag": "Dependente do SGBD"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-13",
                "tabLabel": "Fases de Projeto",
                "badge": "1D • Engenharia BD",
                "title": "Do requisito ao DDL fisico de uma relacao N:M",
                "desc": "Acompanhe como um requisito N:M evolui pelas quatro etapas.",
                "kind": "1d",
                "codeLines": [
                    "-- Requisito: Medico atende N Pacientes em datas distintas",
                    "-- Conceitual: (Medico) --N:M-- (Paciente)",
                    "CREATE TABLE consulta (crm INT, cpf TEXT, data_hora TEXT, PK...);"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "fase": "1. Requisitos",
                            "artefato": "Especificacao funcional"
                        },
                        "note": "Identificam-se dois objetos principais e o evento de consulta.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "F1",
                                "label": "Req",
                                "val": "Atendimento",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "F2",
                                "label": "MER",
                                "val": "-",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "F3",
                                "label": "Log",
                                "val": "-",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "fase": "2. Conceitual",
                            "artefato": "DER N:M"
                        },
                        "note": "Desenha-se entidade Medico, Paciente e relacionamento N:M 'Consulta'.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "F1",
                                "label": "Req",
                                "val": "OK",
                                "active": False,
                                "ptrs": ["F2"]
                            },
                            {
                                "idx": 1,
                                "addr": "F2",
                                "label": "MER",
                                "val": "Med N:M Pac",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "F3",
                                "label": "Log",
                                "val": "-",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "fase": "3/4. Logico + Fisico",
                            "artefato": "Tabela associativa"
                        },
                        "note": "N:M vira 3a tabela com chaves estrangeiras e chave primaria composta.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "F1",
                                "label": "Req",
                                "val": "OK",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "F2",
                                "label": "MER",
                                "val": "Med N:M Pac",
                                "active": False,
                                "ptrs": ["F3"]
                            },
                            {
                                "idx": 2,
                                "addr": "F3",
                                "label": "Log/Fis",
                                "val": "TABLE consulta",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-1-14",
        "num": "1.14",
        "title": "Armazenamento em Disco, Buffering e Índices B+-Tree (Ponte ATP/ED)",
        "pdfRef": "Elmasri Cap. 17 (17.2-17.4, pp. 411-419) & Cap. 18 (18.3, pp. 454-463)",
        "summary": "Conecte ED e ATP ao SGBD: como paginas de disco sao trazidas ao Buffer Pool em RAM e como arvores B+ minimizam acessos de I/O.",
        "conceptHtml": "<p>A memoria principal (RAM) e rapida e volatil; o disco (HDD/SSD) e persistente, porem ordens de grandeza mais lento. Por isso, o SGBD le e grava dados em unidades chamadas <strong>blocos ou paginas</strong> (ex.: 4 KB ou 8 KB). O <strong>Buffer Manager</strong> mantem um <em>Buffer Pool</em> na RAM com as paginas mais usadas, usando politicas de substituicao como <strong>LRU</strong>.</p><p>Para nao varrer milhoes de blocos sequencialmente (<code>O(N)</code> leituras de disco), os SGBDs usam <strong>indices em Arvore B+ (B+-Tree)</strong>: cada no da arvore tem o tamanho exato de uma pagina de disco e possui alto fator de ramificacao (ex.: 100 a 500 filhos), mantendo a altura em 3 ou 4 niveis mesmo para centenas de milhoes de registros. Diferente da B-Tree classica, na B+-Tree <strong>todos os ponteiros para registros ficam nas folhas</strong>, e as folhas sao encadeadas entre si para consultas por intervalo (<code>BETWEEN</code>).</p><p><strong>Ponte com ATP e ED:</strong> Em ATP voce usava <code>fseek</code> e arquivos binarios; em ED voce estudou <strong>Arvores B</strong> e altura <code>O(log_B N)</code>. No SGBD, o Buffer Pool evita I/O repetido e a B+-Tree traduz cada chave SQL diretamente no endereco (RID: pagina + slot) do registro em disco!</p>",
        "language": "sql",
        "code": "-- Simulando o impacto de um indice B+-Tree em consultas pontuais e de faixa:\nCREATE TABLE transacao_cartao (\n    id_tx     INTEGER PRIMARY KEY, -- Indice B+-Tree automatico (rowid/PK)\n    data_tx   TEXT NOT NULL,\n    valor     REAL NOT NULL\n);\n\n-- Indice secundario B+-Tree sobre data_tx: acelera '=' e 'BETWEEN'\nCREATE INDEX idx_tx_data ON transacao_cartao(data_tx);\n\n-- Busca por faixa aproveita o encadeamento das folhas da B+-Tree:\nSELECT id_tx, valor\nFROM transacao_cartao\nWHERE data_tx BETWEEN '2026-01-01' AND '2026-01-31'\nORDER BY data_tx;",
        "logicSteps": [
            "O custo dominante em SGBDs e o numero de transferencias de blocos entre disco e Buffer Pool (I/O).",
            "Na B+-Tree, nos internos guardam apenas chaves de roteamento e ponteiros de pagina, maximizando o fator de ramificacao.",
            "Todas as chaves/RIDs estao nas folhas ligadas sequencialmente, tornando buscas de intervalo (BETWEEN, >=) muito eficientes."
        ],
        "pitfall": "Confundir <strong>Arvore Binaria de Busca (ABB/AVL)</strong> com <strong>Arvore B+</strong> em disco, ou achar que indices nao tem custo. Cada indice acelera <code>SELECT</code>, mas consome disco/RAM e torna <code>INSERT</code>, <code>UPDATE</code> e <code>DELETE</code> mais lentos porque todas as B+-Trees da tabela precisam ser atualizadas.",
        "memoryDiagram": {
            "caption": "Da chave na B+-Tree ate a pagina carregada no Buffer Pool (RAM).",
            "cells": [
                {
                    "idx": 0,
                    "addr": "RAIZ-B+",
                    "val": "[ 500 | 1000 ]",
                    "tag": "No Interno (Pagina 1)"
                },
                {
                    "idx": 1,
                    "addr": "FOLHA-B+",
                    "val": "2026-01-10 -> RID(P42,S3)",
                    "tag": "Folha encadeada"
                },
                {
                    "idx": 2,
                    "addr": "BUF-RAM",
                    "val": "Page#42 [Slot 3: R$ 250]",
                    "tag": "Buffer Pool (Cache Hit)"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-14",
                "tabLabel": "B+Tree & Buffer",
                "badge": "1D • I/O & ED",
                "title": "Busca por indice B+-Tree e leitura no Buffer Pool",
                "desc": "Veja quantos passos levam da raiz da arvore B+ ate o registro no Buffer Pool.",
                "kind": "1d",
                "codeLines": [
                    "-- Consulta: WHERE data_tx = '2026-01-10'",
                    "-- 1) Desce da Raiz ate a Folha B+-Tree",
                    "-- 2) Buffer Manager verifica Page#42 na RAM"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "chave": "2026-01-10",
                            "io_disco": "0"
                        },
                        "note": "Inicia busca na raiz da B+-Tree (mantida em cache no Buffer Pool).",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "RAIZ",
                                "label": "Raiz",
                                "val": "< 2026-02",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "FOLHA",
                                "label": "Folha",
                                "val": "Ponteiro",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "BUF",
                                "label": "RAM",
                                "val": "Livre",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "rid": "(Page#42, Slot#3)",
                            "io_disco": "0"
                        },
                        "note": "Folha da B+-Tree entrega o RID exacto (pagina 42, slot 3) sem ler a tabela inteira.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "RAIZ",
                                "label": "Raiz",
                                "val": "OK",
                                "active": False,
                                "ptrs": ["FOLHA"]
                            },
                            {
                                "idx": 1,
                                "addr": "FOLHA",
                                "label": "Folha",
                                "val": "RID(42,3)",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "BUF",
                                "label": "RAM",
                                "val": "Livre",
                                "active": False,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "pagina": "42",
                            "io_disco": "1 (Cache Miss -> Hit)"
                        },
                        "note": "Buffer Manager traz a Page#42 do disco para a RAM e extrai apenas o Slot#3.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "RAIZ",
                                "label": "Raiz",
                                "val": "OK",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "FOLHA",
                                "label": "Folha",
                                "val": "RID(42,3)",
                                "active": False,
                                "ptrs": ["BUF"]
                            },
                            {
                                "idx": 2,
                                "addr": "BUF",
                                "label": "RAM",
                                "val": "Page#42[3]",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    }
                ]
            }
        ]
    },
    {
        "id": "bd-1-15",
        "num": "1.15",
        "title": "Transações e Propriedades ACID",
        "pdfRef": "Elmasri Cap. 3 (3.3, pp. 69-71) & Cap. 2 (2.4, pp. 45-48)",
        "summary": "Compreenda o conceito de transacao como unidade logica de trabalho e as quatro garantias fundamentais: Atomicidade, Consistencia, Isolamento e Durabilidade.",
        "conceptHtml": "<p>Uma <strong>transacao</strong> e uma unidade logica de processamento de banco de dados que agrupa uma ou mais operacoes de leitura e escrita (ex.: debitar da conta A e creditar na conta B). Para manter o banco confiavel mesmo com concorrencia e quedas de energia, o SGBD garante as propriedades <strong>ACID</strong>:</p><ul><li><strong>A — Atomicidade (Tudo ou Nada):</strong> Ou todas as operacoes da transacao sao aplicadas (<code>COMMIT</code>), ou nenhuma tem efeito (<code>ROLLBACK</code>). Nunca fica pela metade.</li><li><strong>C — Consistência (Preservacao):</strong> Uma transacao executada do inicio ao fim leva o BD de um estado valido para outro estado valido, respeitando chaves, tipos e regras de integridade (<code>CHECK</code>, soma de saldos).</li><li><strong>I — Isolamento:</strong> Transacoes concorrentes nao devem interferir umas nas outras; o resultado deve equivaler a alguma execucao serial (sem leitura suja de dados nao confirmados).</li><li><strong>D — Durabilidade:</strong> Apos o <code>COMMIT</code> ser confirmado, as alteracoes sobrevivem a quedas de energia ou falhas de software (garantido pelo registro em <em>Write-Ahead Log</em> em disco).</li></ul><p><strong>Analogia:</strong> Numa transferencia bancaria via PIX, retirar R$ 200 da sua conta e depositar R$ 200 na conta do destino formam um unico pacote indivisivel (A), mantendo a soma total do banco igual (C), sem outro saque ver saldo parcial (I), e gravado com recibo definitivo apos a confirmacao (D).</p>",
        "language": "sql",
        "code": "-- Transferencia de R$ 200,00 da Conta 1 para Conta 2 garantindo ACID:\nCREATE TABLE conta_bancaria (\n    id      INTEGER PRIMARY KEY,\n    titular TEXT NOT NULL,\n    saldo   REAL NOT NULL CHECK (saldo >= 0.0)\n);\nINSERT INTO conta_bancaria VALUES (1, 'Joao', 500.0), (2, 'Maria', 300.0);\n\nBEGIN TRANSACTION;\nUPDATE conta_bancaria SET saldo = saldo - 200.0 WHERE id = 1;\nUPDATE conta_bancaria SET saldo = saldo + 200.0 WHERE id = 2;\n-- Se ocorresse falha antes do COMMIT ou violacao de CHECK (saldo < 0),\n-- um ROLLBACK restauraria (1: 500.0, 2: 300.0).\nCOMMIT;",
        "logicSteps": [
            "Atomicidade e garantida pelo Gerenciador de Recuperacao usando registros de UNDO no log.",
            "Consistência exige que restricoes de integridade (PK, FK, CHECK) e invariantes da aplicacao continuem verdadeiros.",
            "Isolamento e garantido pelo Controle de Concorrencia (locks/MVCC) e Durabilidade pelo REDO/WAL apos COMMIT."
        ],
        "pitfall": "Confundir <strong>Consistência</strong> do ACID com a consistencia de replicacao distribuida (Teorema CAP), ou achar que <strong>Durabilidade</strong> significa que o dado nunca pode ser alterado depois — na verdade significa que os efeitos de um <code>COMMIT</code> nao serao perdidos em uma falha de sistema.",
        "memoryDiagram": {
            "caption": "Ciclo ACID: transacao escreve no Log WAL e so torna efeitos visiveis e permanentes no COMMIT.",
            "cells": [
                {
                    "idx": 0,
                    "addr": "A-UNDO",
                    "val": "Debito -200 | Credito +200",
                    "tag": "Atomicidade (Tudo ou Nada)"
                },
                {
                    "idx": 1,
                    "addr": "C-CHK",
                    "val": "Soma = 500+300 = 800",
                    "tag": "Consistencia preservada"
                },
                {
                    "idx": 2,
                    "addr": "I-LOCK",
                    "val": "Lock exclusivo em C1, C2",
                    "tag": "Isolamento concorrente"
                },
                {
                    "idx": 3,
                    "addr": "D-WAL",
                    "val": "COMMIT gravado no Log",
                    "tag": "Durabilidade pos-queda"
                }
            ]
        },
        "tracers": [
            {
                "id": "tr-bd-1-15",
                "tabLabel": "Transferencia ACID",
                "badge": "1D • Transacoes",
                "title": "Execucao atomica de transferencia entre duas contas",
                "desc": "Acompanhe os saldos e o estado do log durante BEGIN, UPDATEs e COMMIT.",
                "kind": "1d",
                "codeLines": [
                    "BEGIN TRANSACTION;",
                    "UPDATE conta SET saldo = saldo - 200 WHERE id = 1;",
                    "UPDATE conta SET saldo = saldo + 200 WHERE id = 2; COMMIT;"
                ],
                "steps": [
                    {
                        "line": 0,
                        "vars": {
                            "tx": "ATIVA",
                            "c1": "500",
                            "c2": "300",
                            "soma": "800"
                        },
                        "note": "Transacao inicia; locks protegem contas 1 e 2 de outras transacoes.",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "C1",
                                "label": "Joao",
                                "val": "500",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "C2",
                                "label": "Maria",
                                "val": "300",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "LOG",
                                "label": "WAL",
                                "val": "BEGIN T1",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 1,
                        "vars": {
                            "tx": "EM_ANDAMENTO",
                            "c1": "300*",
                            "c2": "300",
                            "soma": "600 (temporario)"
                        },
                        "note": "Debito em C1 ainda nao e visivel fora de T1 (Isolamento); queda aqui acionaria ROLLBACK (Atomicidade).",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "C1",
                                "label": "Joao",
                                "val": "300*",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "C2",
                                "label": "Maria",
                                "val": "300",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "LOG",
                                "label": "WAL",
                                "val": "C1:500->300",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    },
                    {
                        "line": 2,
                        "vars": {
                            "tx": "COMMITTED",
                            "c1": "300",
                            "c2": "500",
                            "soma": "800"
                        },
                        "note": "Credito em C2 restaura a soma 800 (Consistencia) e COMMIT grava no WAL (Durabilidade).",
                        "cells": [
                            {
                                "idx": 0,
                                "addr": "C1",
                                "label": "Joao",
                                "val": "300",
                                "active": False,
                                "ptrs": []
                            },
                            {
                                "idx": 1,
                                "addr": "C2",
                                "label": "Maria",
                                "val": "500",
                                "active": True,
                                "ptrs": []
                            },
                            {
                                "idx": 2,
                                "addr": "LOG",
                                "label": "WAL",
                                "val": "COMMIT T1",
                                "active": True,
                                "ptrs": []
                            }
                        ]
                    }
                ]
            }
        ]
    }
]


MCQ_BD1 = [
    {
        "id": "bd-conc-q1",
        "category": "bd-conceitos",
        "subtopic": "1.1 Dado vs. Informação e SGBD",
        "level": "Básico",
        "title": "Distinção entre dado, informação e minimundo",
        "stem": "Em Sistemas de Banco de Dados (Elmasri & Navathe), um valor isolado como `19.85` representa apenas um dado bruto. Quando esse valor passa a representar uma informação útil e qual é o papel do minimundo?",
        "code": "",
        "options": [
            "Informação surge quando o dado ganha contexto, significado e relação semântica (ex.: saldo negativo do cliente X); minimundo é a parte do mundo real sobre a qual os dados são armazenados.",
            "Dado e informação são sinônimos exatos na literatura de bancos de dados; minimundo é o nome dado ao disco rígido onde o SGBD grava blocos.",
            "Informação existe apenas antes da criação do esquema SQL; minimundo refere-se exclusivamente a bancos de dados embarcados em dispositivos móveis.",
            "Um dado só vira informação depois de ser convertido para arquivo binário em C com fwrite; minimundo é o conjunto de tabelas do catálogo.",
            "Informação é qualquer registro armazenado sem chave primária; minimundo é o conjunto de usuários finais casuais."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: informação é dado dotado de contexto/semântica, e o minimundo (universo de discurso) é o recorte da realidade modelado no BD.",
        "steps": [
            "Dado = fato bruto registrado (números, textos, datas).",
            "Informação = dado interpretado com contexto para decisão.",
            "Minimundo = parte do mundo real representada no banco."
        ],
        "optionExplanations": [
            "Correta: define precisamente dado, informação e minimundo conforme Elmasri Cap. 1.",
            "Incorreta: dado e informação não são sinônimos, e minimundo é conceito semântico, não hardware.",
            "Incorreta: informação é produzida por consultas sobre o BD, não restrita a bancos móveis.",
            "Incorreta: formato físico em C não define o conceito de informação.",
            "Incorreta: ausência de PK não define informação, e minimundo não é conjunto de usuários."
        ]
    },
    {
        "id": "bd-conc-q2",
        "category": "bd-conceitos",
        "subtopic": "1.1 Sistemas de Arquivos vs. SGBD",
        "level": "Básico",
        "title": "Problemas da abordagem tradicional de arquivos",
        "stem": "Uma empresa mantém o cadastro de alunos replicado em três arquivos binários distintos para Secretaria, Biblioteca e Financeiro, manipulados por programas independentes em C. Qual anomalia clássica ocorre quando o aluno muda de telefone apenas no arquivo da Secretaria?",
        "code": "",
        "options": [
            "Independência física de dados.",
            "Redundância controlada e atomicidade total.",
            "Inconsistência de dados causada por redundância não controlada.",
            "Escalabilidade horizontal automática.",
            "Materialização de visão externa."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: duplicação sem controle centralizado gera divergência entre cópias (inconsistência).",
        "steps": [
            "Cada departamento possui uma cópia isolada do mesmo fato.",
            "Atualizar apenas uma cópia deixa as outras desatualizadas, produzindo inconsistência."
        ],
        "optionExplanations": [
            "Incorreta: independência física é vantagem do SGBD, não anomalia.",
            "Incorreta: arquivos isolados sofrem de redundância não controlada.",
            "Correta! Redundância descontrolada leva diretamente à inconsistência dos dados.",
            "Incorreta: arquivos locais isolados não trazem escalabilidade horizontal.",
            "Incorreta: não envolve views de SGBD."
        ]
    },
    {
        "id": "bd-conc-q3",
        "category": "bd-conceitos",
        "subtopic": "1.2 Características do SGBD",
        "level": "Básico",
        "title": "Natureza autodescritiva e catálogo do sistema",
        "stem": "Por que se afirma que um sistema de banco de dados possui natureza autodescritiva (self-describing), diferentemente de arquivos binários comuns em C?",
        "code": "",
        "options": [
            "Porque o SGBD cria automaticamente código-fonte em C sempre que uma tabela é consultada.",
            "Porque usuários finais não precisam de permissões para ler qualquer tabela do sistema.",
            "Porque os dados são gravados em texto puro CSV sem nenhuma definição de tipo ou tamanho.",
            "Porque toda tabela possui obrigatoriamente uma coluna com a descrição textual do projeto.",
            "Porque o SGBD armazena, além dos dados em si, a definição completa da estrutura e restrições (metadados) no catálogo do sistema."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: o catálogo do sistema guarda os metadados que descrevem tabelas, tipos e restrições.",
        "steps": [
            "Em arquivos comuns, o layout dos registros fica embutido apenas no programa.",
            "No SGBD, o catálogo armazena os metadados dentro do próprio ambiente do banco."
        ],
        "optionExplanations": [
            "Incorreta: SGBDs não geram código-fonte C para cada consulta.",
            "Incorreta: autodescrição não elimina controle de acesso.",
            "Incorreta: SGBDs possuem tipagem forte e formatos binários internos estruturados.",
            "Incorreta: autodescrição refere-se aos metadados do catálogo, não a uma coluna de texto.",
            "Correta: o catálogo (dicionário de dados) armazena os metadados do esquema."
        ]
    },
    {
        "id": "bd-conc-q4",
        "category": "bd-conceitos",
        "subtopic": "1.2 Múltiplas Visões",
        "level": "Intermediário",
        "title": "Uso de Views (Visões) para segurança e personalização",
        "stem": "Analise o comando SQL abaixo. Qual característica da abordagem de SGBD ele ilustra diretamente?",
        "code": "CREATE VIEW vw_boletim AS\nSELECT ra, nome, media_final\nFROM aluno\nWHERE ativo = 1;",
        "options": [
            "Eliminação da tabela base `aluno` do disco para economizar espaço de armazenamento.",
            "Suporte a múltiplas visões dos dados, permitindo apresentar um subconjunto virtual filtrado e ocultar colunas sensíveis como CPF ou endereço.",
            "Criação de uma cópia física independente que nunca reflete alterações feitas na tabela `aluno`.",
            "Conversão automática do banco relacional em um banco NoSQL orientado a grafos.",
            "Desativação do controle de concorrência para leituras na tabela `aluno`."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: uma VIEW define uma visão externa virtual que filtra linhas e projeta apenas colunas pertinentes.",
        "steps": [
            "CREATE VIEW registra uma consulta nomeada no catálogo.",
            "Ela oculta colunas não selecionadas e aplica filtro sem duplicar a tabela base."
        ],
        "optionExplanations": [
            "Incorreta: a tabela base continua existindo e armazenando os dados.",
            "Correta: views oferecem múltiplas perspectivas personalizadas e restringem acesso a colunas.",
            "Incorreta: views padrão são virtuais e refletem imediatamente mudanças da tabela base.",
            "Incorreta: continua sendo modelo relacional.",
            "Incorreta: views não desativam controle de concorrência."
        ]
    },
    {
        "id": "bd-conc-q5",
        "category": "bd-conceitos",
        "subtopic": "1.3 Atores e Trabalhadores",
        "level": "Básico",
        "title": "Responsabilidades do DBA vs. Projetista de BD",
        "stem": "Qual atividade é responsabilidade típica e primária do Administrador de Banco de Dados (DBA), distinguindo-o do Projetista de Banco de Dados?",
        "code": "",
        "options": [
            "Desenhar o Diagrama Entidade-Relacionamento inicial entrevistando os clientes antes de escolher o SGBD.",
            "Implementar o algoritmo interno da árvore B+ dentro do código-fonte do motor PostgreSQL.",
            "Operar diariamente o caixa de supermercado executando apenas transações enlatadas.",
            "Autorizar acesso ao BD, coordenar e monitorar seu uso, adquirir recursos de software/hardware e gerenciar backups e desempenho.",
            "Escrever a interface HTML/CSS do navegador do usuário final."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: o DBA administra segurança, autorização, monitoramento, desempenho e recursos operacionais do BD.",
        "steps": [
            "Projetista foca modelagem de requisitos e esquema.",
            "DBA foca administração, segurança (autorizações), monitoramento, tuning e recuperação."
        ],
        "optionExplanations": [
            "Incorreta: essa é tarefa do Projetista de BD.",
            "Incorreta: isso pertence aos Trabalhadores dos Bastidores (implementadores do SGBD).",
            "Incorreta: esse é o usuário final paramétrico.",
            "Correta: reflete fielmente as atribuições do DBA em Elmasri Seção 1.4.1.",
            "Incorreta: tarefa de desenvolvedor front-end."
        ]
    },
    {
        "id": "bd-conc-q6",
        "category": "bd-conceitos",
        "subtopic": "1.3 Usuários Finais",
        "level": "Intermediário",
        "title": "Perfis de usuários finais em cena",
        "stem": "Um atendente de banco utiliza uma tela pronta para consultar saldo e fazer saques sem jamais escrever um comando SQL, enquanto um analista de BI digita consultas SQL ad hoc esporádicas para relatórios gerenciais. Como Elmasri classifica respectivamente esses dois usuários?",
        "code": "",
        "options": [
            "Usuário casual e Trabalhador dos bastidores.",
            "DBA e Analista de sistemas.",
            "Usuário paramétrico (ou ingênuo) e Usuário casual.",
            "Usuário autônomo e Implementador de ferramentas.",
            "Projetista de BD e Usuário paramétrico."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: quem executa transações enlatadas repetitivas é usuário paramétrico; quem faz consultas esporádicas distintas é usuário casual.",
        "steps": [
            "Atendente usa interface fixa com transações pré-programadas -> paramétrico/ingênuo.",
            "Analista faz consultas não previstas e variadas ocasionalmente -> casual."
        ],
        "optionExplanations": [
            "Incorreta: o atendente não é casual, nem o analista é trabalhador dos bastidores.",
            "Incorreta: nenhum dos dois administra segurança ou projeta sistemas.",
            "Correta! Classificação exata de Elmasri Seção 1.4.3.",
            "Incorreta: usuário autônomo usa pacotes pessoais (ex.: planilha/BD local).",
            "Incorreta: ordem e papéis invertidos."
        ]
    },
    {
        "id": "bd-conc-q7",
        "category": "bd-conceitos",
        "subtopic": "1.4 Quando NÃO Usar um SGBD",
        "level": "Intermediário",
        "title": "Cenários em que arquivos diretos superam o SGBD",
        "stem": "Em qual das situações abaixo a adoção de um SGBD tradicional completo é geralmente DESACONSELHADA segundo Elmasri?",
        "code": "",
        "options": [
            "Controlador embarcado de freio ABS em tempo real crítico (hard real-time), com memória mínima e estrutura fixa de dados.",
            "Sistema acadêmico multiusuário com constantes novos relatórios e mudanças de regras.",
            "Sistema bancário com milhares de transferências concorrentes e exigência de auditoria.",
            "Plataforma de comércio eletrônico em 3 camadas acessada simultaneamente por clientes web.",
            "Hospital que precisa integrar prontuários, farmácia e faturamento com controle de acesso por perfil."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: sistemas embarcados de tempo real estrito e estrutura simples sofrem com o overhead do SGBD.",
        "steps": [
            "SGBDs trazem overhead de parsing, locking, buffer e log.",
            "Aplicações hard real-time embarcadas exigem latência determinística e memória reduzida."
        ],
        "optionExplanations": [
            "Correta: tempo real estrito, restrição severa de hardware e simplicidade justificam não usar SGBD.",
            "Incorreta: múltiplos usuários e mudanças frequentes favorecem o SGBD.",
            "Incorreta: sistema bancário é o caso clássico onde SGBD + ACID são obrigatórios.",
            "Incorreta: e-commerce requer concorrência, consistência e segurança de SGBD.",
            "Incorreta: integração de dados e perfis de segurança exigem SGBD."
        ]
    },
    {
        "id": "bd-conc-q8",
        "category": "bd-conceitos",
        "subtopic": "1.5 Modelos de Dados",
        "level": "Básico",
        "title": "Classificação dos modelos de dados",
        "stem": "Assinale a alternativa que associa corretamente um exemplo a cada categoria da taxonomia de modelos de dados (Alto Nível, Representacional e Físico):",
        "code": "",
        "options": [
            "Alto Nível: Relacional | Representacional: MER | Físico: SQL SELECT.",
            "Alto Nível: SQL DDL | Representacional: Arquivo Heap | Físico: Diagrama de Classes.",
            "Alto Nível: Árvore B+ | Representacional: XML | Físico: Modelo Hierárquico.",
            "Alto Nível: Modelo Entidade-Relacionamento (MER) | Representacional: Modelo Relacional | Físico: Formato de registros, blocos e índices B+.",
            "Alto Nível: Hashing | Representacional: MER | Físico: Tabelas e Foreign Keys."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: MER é conceitual (alto nível), Relacional é representacional (implementação) e organização de blocos/B+ é físico.",
        "steps": [
            "Alto nível/conceitual: próximo da percepção humana (MER).",
            "Representacional: próximo da organização lógica no SGBD (Relacional, Rede, Hierárquico).",
            "Físico: detalhes de disco e caminhos de acesso."
        ],
        "optionExplanations": [
            "Incorreta: inverte MER e Relacional e confunde SQL SELECT com nível físico.",
            "Incorreta: Heap é físico e Diagrama de Classes é conceitual/lógico.",
            "Incorreta: Árvore B+ é estrutura física, não modelo conceitual.",
            "Correta: mapeamento exato de Elmasri Seção 2.1.",
            "Incorreta: Hashing é físico e tabelas/FKs pertencem ao representacional."
        ]
    },
    {
        "id": "bd-conc-q9",
        "category": "bd-conceitos",
        "subtopic": "1.6 Esquemas e Instâncias",
        "level": "Básico",
        "title": "Diferença entre esquema (intenção) e estado (extensão)",
        "stem": "Durante o horário comercial, uma loja registra 3.400 vendas por meio de comandos `INSERT` e `UPDATE` na tabela `venda(id, data, total)`, sem executar nenhum `CREATE` ou `ALTER`. O que se alterou no banco de dados?",
        "code": "",
        "options": [
            "Apenas o esquema conceitual do banco de dados.",
            "Nenhuma alteração ocorreu, pois UPDATE não modifica instâncias.",
            "Tanto o nível interno quanto a definição de colunas no catálogo, pois todo INSERT altera o esquema.",
            "O modelo de dados de alto nível, passando de Relacional para NoSQL.",
            "O estado (instância ou extensão) do banco de dados, enquanto o esquema permaneceu o mesmo."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: operações DML alteram os dados armazenados (estado/instância), mantendo a definição estrutural (esquema) estável.",
        "steps": [
            "Esquema = definição estrutural das tabelas e restrições.",
            "Estado/Instância = conjunto atual de tuplas em um dado instante."
        ],
        "optionExplanations": [
            "Incorreta: o esquema conceitual só muda com comandos DDL como ALTER TABLE.",
            "Incorreta: UPDATE modifica valores de atributos na instância atual.",
            "Incorreta: INSERT insere tuplas na extensão, não altera colunas no catálogo.",
            "Incorreta: o modelo de dados não muda por comandos DML.",
            "Correta! Cada DML válido produz um novo estado/instância sobre o mesmo esquema."
        ]
    },
    {
        "id": "bd-conc-q10",
        "category": "bd-conceitos",
        "subtopic": "1.6 Estado Válido",
        "level": "Intermediário",
        "title": "Conceito de estado válido do banco de dados",
        "stem": "Considere a definição SQL abaixo. Se uma aplicação tentar executar `INSERT INTO item VALUES (1, -5.0);`, o SGBD rejeitará a operação para preservar qual conceito?",
        "code": "CREATE TABLE item (\n    id    INTEGER PRIMARY KEY,\n    preco REAL NOT NULL CHECK (preco >= 0.0)\n);",
        "options": [
            "A independência física dos arquivos no sistema operacional.",
            "O estado válido do banco de dados, impedindo que a instância viole uma restrição do esquema.",
            "O catálogo autodescritivo como modelo hierárquico.",
            "A redução automática da altura da árvore B+ para zero.",
            "A eliminação da necessidade de transações ACID."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: um estado válido deve satisfazer todas as restrições definidas no esquema (como CHECK preco >= 0).",
        "steps": [
            "O esquema define regras de integridade (constraints).",
            "Qualquer tentativa de gerar uma instância que viole essas regras é bloqueada para manter o estado válido."
        ],
        "optionExplanations": [
            "Incorreta: CHECK é restrição lógica de domínio/tupla, não independência física.",
            "Correta: o SGBD garante que apenas estados válidos sejam persistidos.",
            "Incorreta: não envolve modelo hierárquico.",
            "Incorreta: não tem relação com altura zero de árvore B+.",
            "Incorreta: restrições complementam, mas não eliminam transações."
        ]
    },
    {
        "id": "bd-conc-q11",
        "category": "bd-conceitos",
        "subtopic": "1.7 Arquitetura de Três Esquemas",
        "level": "Intermediário",
        "title": "Papel de cada nível na arquitetura ANSI/SPARC",
        "stem": "Na Arquitetura de Três Esquemas (Externo, Conceitual e Interno), qual afirmação descreve corretamente onde ficam os dados reais e como os níveis se comunicam?",
        "code": "",
        "options": [
            "Os dados são replicados em três cópias físicas distintas: uma para visões, outra para tabelas e outra para blocos.",
            "O esquema conceitual expõe detalhes de cilindros, páginas e ponteiros de disco para todos os programadores.",
            "Apenas o nível externo pode conter restrições de chave primária e integridade referencial.",
            "O nível externo comunica-se diretamente com os setores do SSD, ignorando o esquema conceitual.",
            "Os três esquemas são apenas descrições (metadados); os dados reais existem armazenados fisicamente no nível físico, acessados por meio de mapeamentos entre os níveis."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: os três esquemas são descrições no catálogo, ligadas por mapeamentos Externo/Conceitual e Conceitual/Interno.",
        "steps": [
            "Níveis são camadas de descrição, não cópias duplicadas dos dados.",
            "Mapeamentos traduzem requisições do Externo -> Conceitual -> Interno."
        ],
        "optionExplanations": [
            "Incorreta: não há triplicação física dos dados.",
            "Incorreta: o esquema conceitual oculta detalhes de armazenamento físico.",
            "Incorreta: PKs e FKs são definidas no esquema conceitual.",
            "Incorreta: o nível externo sempre passa pelo mapeamento conceitual.",
            "Correta! Descrição exata de Elmasri Seção 2.2.1."
        ]
    },
    {
        "id": "bd-conc-q12",
        "category": "bd-conceitos",
        "subtopic": "1.7 Arquitetura de Três Esquemas",
        "level": "Básico",
        "title": "Identificando o nível Interno",
        "stem": "Qual informação pertence exclusivamente ao **Esquema Interno** da arquitetura de três esquemas?",
        "code": "",
        "options": [
            "A decisão de ocultar a coluna `salario` para os estagiários de atendimento.",
            "A definição de que a entidade `Pedido` se relaciona com `Cliente` na cardinalidade N:1.",
            "A especificação de que a tabela `Pedido` será gravada em páginas de 8 KB organizadas em heap file com índice B+-Tree secundário em `data_pedido`.",
            "A escolha das cores e fontes da tela de login do sistema web.",
            "A lista de usuários finais casuais autorizados a emitir relatórios."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: tamanho de página, organização de arquivo e estruturas de índice definem o esquema interno.",
        "steps": [
            "Ocultar coluna por perfil = nível Externo.",
            "Entidades/cardinalidade = nível Conceitual.",
            "Organização física de arquivos e índices = nível Interno."
        ],
        "optionExplanations": [
            "Incorreta: pertence ao nível Externo (visão).",
            "Incorreta: pertence ao nível Conceitual.",
            "Correta: descreve exatamente o armazenamento físico e caminhos de acesso.",
            "Incorreta: UI pertence à aplicação cliente.",
            "Incorreta: controle de acesso é gerido via DCL/DBA."
        ]
    },
    {
        "id": "bd-conc-q13",
        "category": "bd-conceitos",
        "subtopic": "1.8 Independência de Dados",
        "level": "Intermediário",
        "title": "Independência Física na prática",
        "stem": "Um DBA percebeu lentidão em uma consulta frequente e executou `CREATE INDEX idx_cpf ON paciente(cpf);`, além de mover os arquivos do banco para um arranjo NVMe particionado. Nenhum comando SQL das aplicações precisou ser alterado. Esse episódio demonstra:",
        "code": "",
        "options": [
            "Independência Física de Dados.",
            "Independência Lógica de Dados.",
            "Violação da arquitetura de três esquemas.",
            "Perda da natureza autodescritiva.",
            "Degradação da atomicidade transacional."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: alterações no nível interno (índices/armazenamento) sem afetar o nível conceitual nem as aplicações caracterizam independência física.",
        "steps": [
            "Índices e disposição física em disco estão no nível Interno.",
            "Esquema conceitual e queries permanecem intactos -> Independência Física."
        ],
        "optionExplanations": [
            "Correta! Alteração puramente física absorvida pelo mapeamento Conceitual/Interno.",
            "Incorreta: independência lógica trata de mudanças no esquema conceitual sem quebrar visões externas.",
            "Incorreta: é justamente o cumprimento do objetivo da arquitetura.",
            "Incorreta: o catálogo registra o novo índice normalmente.",
            "Incorreta: índices não degradam atomicidade."
        ]
    },
    {
        "id": "bd-conc-q14",
        "category": "bd-conceitos",
        "subtopic": "1.8 Independência de Dados",
        "level": "Avançado",
        "title": "Independência Lógica vs. Independência Física",
        "stem": "Sobre a independência lógica de dados em comparação com a independência física, qual afirmação está correta segundo Elmasri?",
        "code": "",
        "options": [
            "Quando adicionamos um novo índice B+-Tree, estamos exercitando a independência lógica.",
            "A independência lógica significa trocar de SSD sem desligar o servidor, sendo mais fácil que a física.",
            "A independência lógica ocorre apenas em arquivos binários C quando usamos `#define`.",
            "A independência lógica permite alterar o esquema conceitual (ex.: incluir novo atributo ou reorganizar tabelas via mapeamento) sem alterar esquemas externos ou programas existentes, sendo geralmente mais difícil de alcançar que a independência física.",
            "Em um SGBD relacional moderno, a independência física exige recompilar todas as views do catálogo."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: independência lógica isola o nível externo das mudanças do conceitual e é mais difícil porque aplicações dependem fortemente da estrutura lógica.",
        "steps": [
            "Independência lógica = mudar Conceitual mantendo Externo/apps.",
            "Aplicações se apoiam na estrutura lógica, tornando esse isolamento mais complexo que o físico."
        ],
        "optionExplanations": [
            "Incorreta: criação de índice é independência física.",
            "Incorreta: troca de hardware/armazenamento é física, não lógica.",
            "Incorreta: arquivos C têm acoplamento forte entre programa e dados.",
            "Correta: definição e comparação exatas de Elmasri Seção 2.2.2.",
            "Incorreta: mudanças físicas não quebram views."
        ]
    },
    {
        "id": "bd-conc-q15",
        "category": "bd-conceitos",
        "subtopic": "1.9 Linguagens DDL, DML, DCL, TCL",
        "level": "Básico",
        "title": "Classificando comandos SQL nas sublinguagens",
        "stem": "Associe corretamente cada comando SQL abaixo à sua sublinguagem: `ALTER TABLE`, `UPDATE`, `GRANT`, `ROLLBACK`.",
        "code": "",
        "options": [
            "DML, DDL, TCL, DCL",
            "DDL, DML, DCL, TCL",
            "DCL, DML, DDL, TCL",
            "DDL, TCL, DCL, DML",
            "TCL, DDL, DML, DCL"
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: ALTER TABLE (DDL), UPDATE (DML), GRANT (DCL), ROLLBACK (TCL).",
        "steps": [
            "ALTER TABLE muda estrutura -> DDL.",
            "UPDATE altera tuplas -> DML.",
            "GRANT dá permissão -> DCL; ROLLBACK desfaz transação -> TCL."
        ],
        "optionExplanations": [
            "Incorreta: inverte DDL/DML e DCL/TCL.",
            "Correta! Ordem exata das quatro sublinguagens.",
            "Incorreta: ALTER TABLE não é DCL.",
            "Incorreta: UPDATE não é TCL e ROLLBACK não é DML.",
            "Incorreta: ALTER TABLE não é TCL."
        ]
    },
    {
        "id": "bd-conc-q16",
        "category": "bd-conceitos",
        "subtopic": "1.9 DML Declarativa vs. Procedural",
        "level": "Intermediário",
        "title": "Natureza declarativa da SQL",
        "stem": "Por que a DML da linguagem SQL (como `SELECT nome FROM aluno WHERE nota >= 7;`) é classificada como **não-procedural (ou declarativa)**?",
        "code": "",
        "options": [
            "Porque não permite uso de cláusula WHERE.",
            "Porque exige que o programador escreva manualmente laços `for` e ponteiros para percorrer blocos do disco.",
            "Porque só executa um registro por vez, exigindo cursores obrigatórios.",
            "Porque o usuário especifica *quais* dados deseja recuperar (em termos de conjuntos), deixando para o SGBD decidir *como* acessá-los.",
            "Porque não possui suporte a funções de agregação ou ordenação."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: em DML declarativa/orientada a conjuntos, informa-se o resultado desejado ('o quê') e o otimizador define o algoritmo ('como').",
        "steps": [
            "DML procedural: especifica passo a passo de navegação registro a registro.",
            "DML não-procedural (SQL): especifica propriedades do conjunto resultado; o otimizador escolhe o plano."
        ],
        "optionExplanations": [
            "Incorreta: WHERE é o coração dos filtros declarativos.",
            "Incorreta: escrever laços de disco descreveria uma abordagem procedural.",
            "Incorreta: DML declarativa opera sobre conjuntos inteiros de tuplas, não um registro por vez.",
            "Correta! Essência da DML de alto nível descrita em Elmasri Seção 2.3.",
            "Incorreta: SQL suporta agregações (COUNT, SUM) e ORDER BY."
        ]
    },
    {
        "id": "bd-conc-q17",
        "category": "bd-conceitos",
        "subtopic": "1.9 DDL vs DML (DROP vs DELETE)",
        "level": "Intermediário",
        "title": "Diferença crítica entre DELETE e DROP TABLE",
        "stem": "Um desenvolvedor deseja remover todas as linhas da tabela `log_temp`, mas precisa continuar inserindo novos registros logo depois usando a mesma estrutura de colunas. Qual comando NÃO deve ser usado, pois apagaria o próprio esquema da tabela?",
        "code": "",
        "options": [
            "DROP TABLE log_temp;",
            "DELETE FROM log_temp WHERE 1 = 1;",
            "DELETE FROM log_temp;",
            "BEGIN; DELETE FROM log_temp; COMMIT;",
            "DELETE FROM log_temp WHERE id > 0;"
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: DROP TABLE é DDL e destrói tanto os dados quanto a definição da tabela no catálogo.",
        "steps": [
            "DELETE (DML) esvazia tuplas mantendo o esquema intacto.",
            "DROP TABLE (DDL) remove a tabela inteira do catálogo."
        ],
        "optionExplanations": [
            "Correta: DROP TABLE destrói a estrutura no catálogo, impedindo novos INSERTs sem recriar a tabela.",
            "Incorreta: equivalente a apagar todas as linhas mantendo a tabela.",
            "Incorreta: DELETE sem WHERE remove linhas, mas preserva a tabela.",
            "Incorreta: DELETE dentro de transação mantém o esquema após COMMIT.",
            "Incorreta: DELETE condicional preserva o esquema."
        ]
    },
    {
        "id": "bd-conc-q18",
        "category": "bd-conceitos",
        "subtopic": "1.10 Módulos Internos do SGBD",
        "level": "Intermediário",
        "title": "Função do Otimizador de Consultas",
        "stem": "Dentro da arquitetura modular de um SGBD, qual é a responsabilidade específica do **Otimizador de Consultas**?",
        "code": "",
        "options": [
            "Desenhar o DER a partir dos requisitos do cliente.",
            "Criar senhas de usuários e aplicar políticas de firewall do sistema operacional.",
            "Converter código Java em instruções de montagem ARM.",
            "Formatar fisicamente os setores do disco rígido no momento da instalação.",
            "Reordenar operações e selecionar o plano de execução físico de menor custo estimado (ex.: escolher entre busca por índice B+ ou varredura sequencial) usando estatísticas do catálogo."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: o otimizador avalia planos equivalentes usando estatísticas do catálogo e escolhe a estratégia de menor custo de I/O e CPU.",
        "steps": [
            "Uma mesma consulta SQL pode ser executada por múltiplos caminhos físicos.",
            "O otimizador estima custos e seleciona índices e ordem de junções eficientes."
        ],
        "optionExplanations": [
            "Incorreta: modelagem conceitual é feita pelo projetista.",
            "Incorreta: segurança é gerida por módulos de autenticação e SO.",
            "Incorreta: função de compilador/JIT de linguagem geral.",
            "Incorreta: formatação pertence ao SO.",
            "Correta! Papel central do Query Optimizer em Elmasri Seção 2.4."
        ]
    },
    {
        "id": "bd-conc-q19",
        "category": "bd-conceitos",
        "subtopic": "1.10 Módulos Internos do SGBD",
        "level": "Avançado",
        "title": "Interação entre Gerenciador de Dados Armazenados e SO",
        "stem": "Por que o **Gerenciador de Dados Armazenados** (Stored Data Manager) de um SGBD utiliza um **Gerenciador de Buffers** em conjunto com o Sistema Operacional?",
        "code": "",
        "options": [
            "Para apagar automaticamente o log de transações a cada segundo.",
            "Para impedir que mais de um usuário faça login no sistema por dia.",
            "Para reduzir o número de transferências lentas de blocos de disco mantendo páginas frequentemente acessadas na memória principal (RAM).",
            "Para substituir o compilador DDL quando não houver memória RAM disponível.",
            "Para converter todas as tabelas relacionais em planilhas CSV na área de trabalho."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: o Buffer Manager gerencia páginas em RAM para minimizar custosas operações de I/O em disco.",
        "steps": [
            "Acesso à RAM é milhares de vezes mais rápido que acesso a disco.",
            "O buffer pool armazena blocos/páginas quentes e coordena flush com o log."
        ],
        "optionExplanations": [
            "Incorreta: apagar o log destruiria a durabilidade e recuperação.",
            "Incorreta: não tem relação com limite diário de logins.",
            "Correta: buffering em RAM é essencial para desempenho de leitura/escrita em SGBDs.",
            "Incorreta: buffer não substitui compilador DDL.",
            "Incorreta: SGBD não converte tabelas em CSV na área de trabalho."
        ]
    },
    {
        "id": "bd-conc-q20",
        "category": "bd-conceitos",
        "subtopic": "1.11 Arquitetura Cliente/Servidor",
        "level": "Básico",
        "title": "Arquitetura em 2 camadas vs. 3 camadas",
        "stem": "Qual é a principal diferença estrutural ao migrar uma aplicação de **2 camadas** para uma arquitetura web em **3 camadas**?",
        "code": "",
        "options": [
            "Na de 3 camadas, o navegador do usuário executa o servidor PostgreSQL localmente na máquina cliente.",
            "Na de 3 camadas, introduz-se um Servidor de Aplicação (camada de lógica de negócios) intermediário entre o cliente de apresentação e o Servidor de Banco de Dados.",
            "Na de 3 camadas, não existe mais controle de transações nem integridade referencial.",
            "Na de 2 camadas, o SGBD não aceita conexões via rede.",
            "A arquitetura em 3 camadas é idêntica à arquitetura de 3 esquemas ANSI/SPARC."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: a camada intermediária (App Server) concentra regras de negócio, autenticação e acesso ao SGBD.",
        "steps": [
            "2 camadas: Cliente (UI + Negócio) <-> Servidor de BD.",
            "3 camadas: Cliente (UI) <-> App Server (Negócio) <-> Servidor de BD."
        ],
        "optionExplanations": [
            "Incorreta: o navegador atua como cliente fino (apresentação).",
            "Correta! A camada intermediária desacopla interface do SGBD e melhora segurança e escalabilidade.",
            "Incorreta: o SGBD na 3ª camada mantém ACID e FKs.",
            "Incorreta: 2 camadas já usa rede (ex.: JDBC/ODBC).",
            "Incorreta: 3 camadas é topologia distribuída; 3 esquemas é abstração interna do SGBD."
        ]
    },
    {
        "id": "bd-conc-q21",
        "category": "bd-conceitos",
        "subtopic": "1.11 Arquitetura Centralizada",
        "level": "Intermediário",
        "title": "Evolução das arquiteturas centralizadas",
        "stem": "Em uma arquitetura de SGBD **centralizada** clássica (mainframe), como ocorre o processamento das aplicações e consultas?",
        "code": "",
        "options": [
            "Cada terminal possui um SGBD completo em seu disco local e sincroniza por Bluetooth.",
            "Todas as funções do SGBD, execução de programas de aplicação e interface com terminais são processadas no computador central.",
            "O armazenamento fica exclusivamente no navegador do cliente em `localStorage`.",
            "As tabelas são obrigatoriamente fragmentadas em diferentes continentes.",
            "Os usuários só podem rodar consultas em linguagem Assembly."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: na arquitetura centralizada, processamento de BD, aplicação e controle residem no sistema central.",
        "steps": [
            "Terminais antigos apenas exibiam telas e enviavam teclas.",
            "Todo o processamento de aplicação e SGBD ocorria no mainframe central."
        ],
        "optionExplanations": [
            "Incorreta: terminais eram burros, sem processamento de BD local.",
            "Correta: definição de arquitetura centralizada em Elmasri Seção 2.5.1.",
            "Incorreta: centralizada é anterior à web moderna.",
            "Incorreta: fragmentação geográfica define SGBD distribuído.",
            "Incorreta: sistemas centralizados rodavam COBOL, C, SQL, etc."
        ]
    },
    {
        "id": "bd-conc-q22",
        "category": "bd-conceitos",
        "subtopic": "1.12 Classificação dos SGBDs",
        "level": "Intermediário",
        "title": "SGBDs Relacionais vs. NoSQL",
        "stem": "Uma startup precisa armazenar perfis sociais com campos altamente variáveis por usuário e navegar rapidamente por conexões de amizade com até 4 saltos ('amigos de amigos de amigos'). Qual combinação de classificação descreve melhor a necessidade para essa rede de relacionamentos?",
        "code": "",
        "options": [
            "Planilha única com 256 colunas fixas.",
            "SGBD Hierárquico monousuario de 1968.",
            "Arquivo sequencial de texto sem indexação.",
            "SGBD Relacional em disquete sem suporte a chaves estrangeiras.",
            "SGBD NoSQL orientado a grafos, que representa nós e arestas nativamente para travessias sem múltiplos JOINs custosos."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: SGBDs NoSQL orientados a grafos otimizam travessias profundas de relacionamentos conectados.",
        "steps": [
            "Múltiplos saltos em SQL exigem autojunções repetidas.",
            "Bancos de grafos armazenam adjacências diretamente para travessia rápida."
        ],
        "optionExplanations": [
            "Incorreta: matriz fixa desperdiça espaço e não resolve travessia.",
            "Incorreta: hierárquico impõe árvore rígida 1:N e não lida bem com grafos M:N livres.",
            "Incorreta: varredura sequencial seria O(N) por salto.",
            "Incorreta: tecnicamente inviável.",
            "Correta: grafos (ex.: Neo4j) são a família NoSQL projetada para redes conectadas."
        ]
    },
    {
        "id": "bd-conc-q23",
        "category": "bd-conceitos",
        "subtopic": "1.12 SGBDs Objeto-Relacionais e Distribuídos",
        "level": "Avançado",
        "title": "SGBD Distribuído vs. Objeto-Relacional",
        "stem": "Sobre a classificação de SGBDs quanto à distribuição e ao modelo de dados, assinale a alternativa CORRETA:",
        "code": "",
        "options": [
            "Um SGBD Objeto-Relacional proíbe o uso de comandos SQL tradicionais como SELECT e JOIN.",
            "Um SGBD NoSQL Chave-Valor exige normalização até a 3ª Forma Normal antes de aceitar qualquer chave.",
            "Um SGBD Distribuído homogêneo utiliza o mesmo software de SGBD em múltiplos sites interligados em rede, apresentando uma visão integrada aos usuários.",
            "Todo SGBD multiusuário é obrigatoriamente distribuído geograficamente.",
            "SQLite é o principal exemplo de SGBD distribuído heterogêneo corporativo."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: SGBD distribuído homogêneo usa o mesmo SGBD em todos os nós da rede para gerenciar dados distribuídos de forma transparente.",
        "steps": [
            "Distribuído homogêneo = mesmo SGBD nos diferentes sites.",
            "Distribuído heterogêneo = SGBDs diferentes integrados."
        ],
        "optionExplanations": [
            "Incorreta: SGBDs Objeto-Relacionais (como PostgreSQL) mantêm SQL completo e adicionam tipos complexos.",
            "Incorreta: chave-valor trata o valor como blob opaco sem 3FN.",
            "Correta: definição exata de DDBMS homogêneo em Elmasri Seção 2.6.",
            "Incorreta: um único servidor centralizado pode atender centenas de usuários simultâneos.",
            "Incorreta: SQLite é um banco relacional embarcado local (monoprocesso/arquivo único)."
        ]
    },
    {
        "id": "bd-conc-q24",
        "category": "bd-conceitos",
        "subtopic": "1.13 Ciclo de Vida do Projeto de BD",
        "level": "Básico",
        "title": "Ordem das fases do projeto de banco de dados",
        "stem": "Qual sequência representa corretamente a ordem metodológica padrão das quatro fases principais do projeto de um banco de dados?",
        "code": "",
        "options": [
            "Levantamento e Análise de Requisitos -> Projeto Conceitual -> Projeto Lógico -> Projeto Físico.",
            "Projeto Físico -> Projeto Lógico -> Projeto Conceitual -> Levantamento de Requisitos.",
            "Projeto Lógico -> Criação de Índices -> Levantamento de Requisitos -> MER.",
            "Programação da UI -> Projeto Físico -> Levantamento de Requisitos -> Conceitual.",
            "Criação de Views -> MER -> Normalização -> Requisitos."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: primeiro entendemos os requisitos, depois modelamos conceitualmente (MER), mapeamos ao modelo lógico e por fim otimizamos o físico.",
        "steps": [
            "1. Requisitos -> entender o minimundo.",
            "2. Conceitual -> MER independente de SGBD.",
            "3. Lógico -> tabelas e normalização; 4. Físico -> DDL, tipos e índices."
        ],
        "optionExplanations": [
            "Correta! Fluxo clássico de Machado Cap. 1 e Elmasri Cap. 10.",
            "Incorreta: ordem completamente invertida.",
            "Incorreta: índices são do projeto físico e requisitos vêm primeiro.",
            "Incorreta: requisitos do BD precedem a física e a UI final.",
            "Incorreta: views e normalização dependem dos requisitos e do MER."
        ]
    },
    {
        "id": "bd-conc-q25",
        "category": "bd-conceitos",
        "subtopic": "1.13 Abstração de Projeto",
        "level": "Intermediário",
        "title": "Independência de SGBD no Projeto Conceitual",
        "stem": "Por que o **Projeto Conceitual** (MER) é construído antes da escolha definitiva dos tipos físicos como `VARCHAR(120)` ou `BIGINT` do SGBD alvo?",
        "code": "",
        "options": [
            "Porque o MER já gera automaticamente índices B+-Tree otimizados em hardware.",
            "Porque entidades do MER não podem ter atributos identificadores.",
            "Porque o projeto conceitual só funciona em bancos NoSQL chave-valor.",
            "Para capturar fielmente a semântica do negócio (entidades, relacionamentos e restrições) sem contaminar a análise com limitações de um SGBD específico.",
            "Para evitar que o projeto lógico tenha chaves estrangeiras."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: o modelo conceitual foca a semântica pura do minimundo com independência de implementação.",
        "steps": [
            "Separar 'o que o negócio precisa' de 'como o PostgreSQL/MySQL armazena' reduz erros.",
            "Tipos físicos e FKs aparecem nas fases lógica e física."
        ],
        "optionExplanations": [
            "Incorreta: índices são definidos no projeto físico.",
            "Incorreta: entidades fortes possuem atributos identificadores (chaves).",
            "Incorreta: MER aplica-se principalmente ao projeto de BDs relacionais.",
            "Correta: abstração semântica é o objetivo do projeto conceitual.",
            "Incorreta: chaves estrangeiras nascem justamente no mapeamento do MER para o modelo lógico."
        ]
    },
    {
        "id": "bd-conc-q26",
        "category": "bd-conceitos",
        "subtopic": "1.14 Disco, Buffering e B+-Tree",
        "level": "Intermediário",
        "title": "Vantagens da B+-Tree sobre B-Tree em SGBDs",
        "stem": "Em Estrutura de Dados você estudou árvores balanceadas multi-via. Por que SGBDs relacionais preferem **Árvores B+ (B+-Tree)** à B-Tree clássica para indexar grandes tabelas em disco?",
        "code": "",
        "options": [
            "Porque na B+-Tree cada nó guarda apenas 1 chave, igual a uma árvore binária AVL.",
            "Porque a B+-Tree dispensa completamente o uso de blocos ou páginas de disco.",
            "Porque na B+-Tree os nós internos guardam apenas chaves de roteamento (sem registros completos), aumentando o fator de ramificação e mantendo todas as folhas encadeadas para buscas por intervalo (`BETWEEN`).",
            "Porque a B+-Tree tem altura O(N) no caso médio, evitando divisões de nó.",
            "Porque a B+-Tree só permite buscas por igualdade exata (`=`), proibindo operadores `<` e `>`."
        ],
        "correct": 2,
        "gabaritoResumo": "Letra C: nós internos mais compactos reduzem a altura da árvore (menos I/O) e folhas encadeadas aceleram range scans.",
        "steps": [
            "Sem ponteiros de registro nos nós internos, cabem mais chaves por página de 4KB/8KB.",
            "Folhas contêm todas as chaves e formam lista ligada ordenada para consultas de faixa."
        ],
        "optionExplanations": [
            "Incorreta: B+-Tree tem centenas de chaves por nó, não 1 chave.",
            "Incorreta: cada nó da B+-Tree é dimensionado exatamente para o tamanho de uma página de disco.",
            "Correta! Duas vantagens clássicas de Elmasri Cap. 18 (18.3).",
            "Incorreta: a altura é O(log_B N), tipicamente 3 a 4 níveis.",
            "Incorreta: ao contrário, é excelente para `<`, `>` e `BETWEEN` graças ao encadeamento das folhas."
        ]
    },
    {
        "id": "bd-conc-q27",
        "category": "bd-conceitos",
        "subtopic": "1.14 Buffering e Custo de Índices",
        "level": "Avançado",
        "title": "Trade-off de índices em tabelas com alta escrita",
        "stem": "Um programador criou 12 índices B+-Tree em uma tabela que recebe 5.000 `INSERT`s por segundo e raramente sofre consultas complexas. Qual será o impacto esperado no SGBD?",
        "code": "",
        "options": [
            "Os `INSERT`s ficarão 12 vezes mais rápidos automaticamente.",
            "A tabela perderá sua chave primária.",
            "Os 12 índices serão ignorados no `INSERT` e atualizados apenas uma vez por ano.",
            "O Buffer Pool passará a gravar dados sem passar pela memória RAM.",
            "O consumo de Buffer Pool e o custo de escrita aumentarão drasticamente, pois cada `INSERT` terá de atualizar e balancear a tabela e todas as 12 B+-Trees."
        ],
        "correct": 4,
        "gabaritoResumo": "Letra E: todo índice precisa ser mantido sincronizado a cada INSERT/UPDATE/DELETE, penalizando cargas de escrita intensa.",
        "steps": [
            "Índice acelera leitura (SELECT), mas encarece escrita (INSERT/UPDATE/DELETE).",
            "12 índices exigem manutenção de 12 árvores B+ e mais páginas sujas no Buffer Pool."
        ],
        "optionExplanations": [
            "Incorreta: índices degradam, não aceleram, inserções puras.",
            "Incorreta: índices secundários não removem a PK.",
            "Incorreta: índices de SGBD são atualizados na própria transação para manter consistência.",
            "Incorreta: páginas modificadas passam pelo Buffer Pool e WAL.",
            "Correta! Equilíbrio leitura vs escrita é regra de ouro de projeto físico."
        ]
    },
    {
        "id": "bd-conc-q28",
        "category": "bd-conceitos",
        "subtopic": "1.15 Propriedades ACID",
        "level": "Básico",
        "title": "Significado de Atomicidade e Durabilidade",
        "stem": "Um cliente confirma uma transferência bancária (`COMMIT`). Um segundo depois, ocorre queda total de energia no servidor. Ao religar o SGBD, o valor transferido permanece devidamente gravado nas contas. Qual par de propriedades ACID explica respectivamente (1) o bloqueio de execuções pela metade e (2) a sobrevivência após o `COMMIT`?",
        "code": "",
        "options": [
            "Consistência e Isolamento.",
            "Atomicidade e Durabilidade.",
            "Isolamento e Atomicidade.",
            "Independência Lógica e Redundância.",
            "Durabilidade e Autodescrição."
        ],
        "correct": 1,
        "gabaritoResumo": "Letra B: Atomicidade garante 'tudo ou nada'; Durabilidade garante que efeitos confirmados por COMMIT resistem a falhas.",
        "steps": [
            "Não deixar operação pela metade = Atomicidade (A).",
            "Sobreviver a queda após COMMIT = Durabilidade (D)."
        ],
        "optionExplanations": [
            "Incorreta: Consistência trata de invariantes e Isolamento de concorrência.",
            "Correta! Mapeamento exato das propriedades A e D do ACID.",
            "Incorreta: ordem e definições trocadas.",
            "Incorreta: não são letras do acrônimo ACID.",
            "Incorreta: autodescrição é característica do catálogo, não do ACID."
        ]
    },
    {
        "id": "bd-conc-q29",
        "category": "bd-conceitos",
        "subtopic": "1.15 Propriedades ACID",
        "level": "Intermediário",
        "title": "Isolamento sob execução concorrente",
        "stem": "Duas transacoes `T1` (transferência) e `T2` (cálculo da soma total de saldos do banco) executam concorrentemente. Sem controle de isolamento, `T2` lê a conta A já debitada por `T1`, mas ainda lê a conta B antes de `T1` creditar (e `T1` sofre `ROLLBACK` depois). Qual propriedade ACID foi violada?",
        "code": "",
        "options": [
            "Durabilidade.",
            "Independência física.",
            "Autodescrição do catálogo.",
            "Isolamento (permitindo leitura suja / interferência entre transações não confirmadas).",
            "Normalização de esquema."
        ],
        "correct": 3,
        "gabaritoResumo": "Letra D: ler alterações intermediárias não confirmadas de outra transação viola o Isolamento (fenômeno de leitura suja / dirty read).",
        "steps": [
            "T1 ainda não havia executado COMMIT.",
            "T2 enxergou estado intermediário e inconsistente de T1 -> falha de Isolamento."
        ],
        "optionExplanations": [
            "Incorreta: Durabilidade trata da persistência após COMMIT.",
            "Incorreta: não envolve armazenamento em disco.",
            "Incorreta: não envolve metadados do catálogo.",
            "Correta! O isolamento impede que transações vejam estados intermediários sujos umas das outras.",
            "Incorreta: não é problema de modelagem de tabelas."
        ]
    },
    {
        "id": "bd-conc-q30",
        "category": "bd-conceitos",
        "subtopic": "1.15 Transações em SQL (TCL)",
        "level": "Avançado",
        "title": "Estado final após SAVEPOINT e ROLLBACK parcial",
        "stem": "Considere a sequência de comandos SQL abaixo executada em uma tabela `caixa(id INT PK, valor INT)` inicialmente vazia. Qual será o conteúdo final da tabela após o `COMMIT`?",
        "code": "BEGIN TRANSACTION;\nINSERT INTO caixa VALUES (1, 100);\nSAVEPOINT sp1;\nINSERT INTO caixa VALUES (2, 200);\nROLLBACK TO sp1;\nINSERT INTO caixa VALUES (3, 300);\nCOMMIT;",
        "options": [
            "(1, 100) e (3, 300).",
            "Apenas (1, 100).",
            "Nenhuma linha (0 tuplas), pois ROLLBACK sempre desfaz toda a transação.",
            "(1, 100), (2, 200) e (3, 300).",
            "(2, 200) e (3, 300)."
        ],
        "correct": 0,
        "gabaritoResumo": "Letra A: ROLLBACK TO sp1 desfaz apenas o INSERT de (2, 200), preservando (1, 100) e permitindo o INSERT de (3, 300) antes do COMMIT.",
        "steps": [
            "INSERT (1, 100) ocorre antes de sp1 -> preservado.",
            "ROLLBACK TO sp1 desfaz (2, 200) sem encerrar a transação.",
            "INSERT (3, 300) executa e COMMIT confirma (1, 100) e (3, 300)."
        ],
        "optionExplanations": [
            "Correta! Apenas o trecho entre sp1 e ROLLBACK TO sp1 é descartado.",
            "Incorreta: esquece o INSERT (3, 300) executado antes do COMMIT.",
            "Incorreta: ROLLBACK TO <savepoint> faz rollback parcial até o ponto marcado, mantendo a transação ativa.",
            "Incorreta: (2, 200) foi desfeito pelo ROLLBACK TO sp1.",
            "Incorreta: (1, 100) foi inserido antes de sp1 e (2, 200) foi desfeito."
        ],
        "solutionCode": "SELECT id, valor FROM caixa ORDER BY id; -- Retorna: (1, 100) e (3, 300)"
    }
]


CERTO_ERRADO_BD1 = [
    {
        "id": "bd-conc-ce1",
        "category": "bd-conceitos",
        "subtopic": "1.1 Sistemas de Arquivos vs. SGBD",
        "statement": "Em um sistema tradicional baseado em arquivos isolados (como arquivos binários em C/ATP), a estrutura dos registros fica fortemente acoplada ao código dos programas, gerando redundância não controlada e risco de inconsistência quando múltiplos setores mantêm cópias próprias.",
        "answer": True,
        "steps": [
            "Cada aplicação define sua própria struct e lê/grava arquivos específicos.",
            "Alterações de formato exigem recompilar programas e cópias duplicadas tendem a divergir."
        ],
        "keyPoint": "Sistemas de arquivos tradicionais sofrem de acoplamento programa-dados e redundância descontrolada."
    },
    {
        "id": "bd-conc-ce2",
        "category": "bd-conceitos",
        "subtopic": "1.2 Autodescrição",
        "statement": "A natureza autodescritiva de um SGBD significa que ele mantém no catálogo do sistema os metadados que descrevem tabelas, tipos, restrições e estruturas de armazenamento, permitindo que o próprio SGBD opere diferentes bancos de dados de maneira genérica.",
        "answer": True,
        "steps": [
            "O catálogo armazena o esquema (dados sobre os dados).",
            "O motor do SGBD consulta o catálogo em tempo de execução para validar e executar comandos."
        ],
        "keyPoint": "Catálogo do sistema = metadados armazenados junto ao SGBD (autodescrição)."
    },
    {
        "id": "bd-conc-ce3",
        "category": "bd-conceitos",
        "subtopic": "1.3 Atores vs. Bastidores",
        "statement": "Os engenheiros que implementam o otimizador de consultas e o módulo de gerenciamento de buffers do próprio software PostgreSQL são classificados por Elmasri como Atores em Cena, no mesmo grupo do DBA e dos usuários paramétricos.",
        "answer": False,
        "steps": [
            "Quem projeta e implementa o software do SGBD pertence aos Trabalhadores dos Bastidores.",
            "Atores em cena (DBA, Projetista de BD, Usuários Finais, Analistas) usam ou administram um BD específico."
        ],
        "keyPoint": "Fabricar/manter o motor do SGBD = Bastidores; modelar/operar o BD da empresa = Cena."
    },
    {
        "id": "bd-conc-ce4",
        "category": "bd-conceitos",
        "subtopic": "1.4 Quando NÃO Usar um SGBD",
        "statement": "Mesmo em um microcontrolador com restrições severas de memória e prazos estritos de tempo real crítico (hard real-time), é sempre obrigatório instalar um SGBD completo, pois arquivos diretos nunca devem ser utilizados em engenharia de software.",
        "answer": False,
        "steps": [
            "SGBDs adicionam sobrecarga de memória, CPU, locks e logs.",
            "Em tempo real crítico e aplicações embarcadas simples, arquivos diretos ou estruturas em memória são preferíveis."
        ],
        "keyPoint": "SGBD não é bala de prata: tempo real estrito e sistemas simples/monousuário podem dispensá-lo."
    },
    {
        "id": "bd-conc-ce5",
        "category": "bd-conceitos",
        "subtopic": "1.6 Esquema vs. Estado",
        "statement": "O esquema do banco de dados (intenção) altera-se a cada comando `INSERT` ou `DELETE`, enquanto o estado do banco de dados (extensão) permanece fixo durante toda a vida útil da aplicação.",
        "answer": False,
        "steps": [
            "A afirmação inverte os dois conceitos.",
            "O esquema (estrutura) é estável; o estado/instância (tuplas atuais) muda a cada INSERT, UPDATE ou DELETE."
        ],
        "keyPoint": "Esquema = estrutura estável (DDL); Estado/Instância = fotografia dos dados (DML)."
    },
    {
        "id": "bd-conc-ce6",
        "category": "bd-conceitos",
        "subtopic": "1.7 Arquitetura de Três Esquemas",
        "statement": "Na arquitetura de três esquemas (Externo, Conceitual e Interno), os dados reais são armazenados fisicamente apenas uma vez no nível físico/interno, enquanto os três esquemas funcionam como descrições conectadas por mapeamentos.",
        "answer": True,
        "steps": [
            "Não existem três cópias independentes dos registros para cada camada.",
            "Mapeamentos Externo/Conceitual e Conceitual/Interno traduzem consultas e resultados entre as descrições."
        ],
        "keyPoint": "Os três esquemas são camadas de metadados; os dados residem apenas no armazenamento físico."
    },
    {
        "id": "bd-conc-ce7",
        "category": "bd-conceitos",
        "subtopic": "1.8 Independência de Dados",
        "statement": "Criar ou remover um índice B+-Tree em uma tabela para melhorar o tempo de resposta das consultas, sem precisar alterar o esquema conceitual nem o código SQL das aplicações, é um exemplo direto de independência física de dados.",
        "answer": True,
        "steps": [
            "Índices e organização de arquivos pertencem ao nível Interno.",
            "Isolar o esquema conceitual e externo contra mudanças internas define a Independência Física."
        ],
        "keyPoint": "Mudança em índice/arquivo sem afetar nível conceitual = Independência Física."
    },
    {
        "id": "bd-conc-ce8",
        "category": "bd-conceitos",
        "subtopic": "1.9 Linguagens SQL",
        "statement": "Em SQL, o comando `DROP TABLE cliente;` pertence à sublinguagem DML (Data Manipulation Language), pois remove todas as linhas da tabela preservando sua definição estrutural intacta no catálogo.",
        "answer": False,
        "steps": [
            "DROP TABLE pertence à DDL (Data Definition Language), não à DML.",
            "Ele destrói a estrutura inteira da tabela no catálogo (quem remove apenas linhas preservando a estrutura é DELETE)."
        ],
        "keyPoint": "DROP TABLE é DDL (destrói estrutura); DELETE é DML (remove tuplas)."
    },
    {
        "id": "bd-conc-ce9",
        "category": "bd-conceitos",
        "subtopic": "1.14 B+-Tree e Buffer",
        "statement": "Na estrutura de índice em Árvore B+ (B+-Tree), todos os ponteiros para os registros de dados ficam concentrados nos nós folha, que são encadeados sequencialmente para acelerar consultas por faixa (`BETWEEN`), enquanto os nós internos armazenam apenas chaves de roteamento e ponteiros de filhos.",
        "answer": True,
        "steps": [
            "Omitir ponteiros de registros nos nós internos aumenta o fator de ramificação e reduz a altura da árvore.",
            "O encadeamento das folhas evita subir e descer a árvore durante varreduras ordenadas de intervalo."
        ],
        "keyPoint": "B+-Tree: nós internos roteiam; folhas concentram chaves/RIDs e formam lista encadeada ordenada."
    },
    {
        "id": "bd-conc-ce10",
        "category": "bd-conceitos",
        "subtopic": "1.15 Propriedades ACID",
        "statement": "Na sigla ACID, a letra I (Isolamento) garante que, após um comando `COMMIT` ser concluído com sucesso, os dados persistidos sobreviverão automaticamente a qualquer queda imediata de energia no servidor.",
        "answer": False,
        "steps": [
            "A sobrevivência dos efeitos confirmados após falhas/quedas de energia é garantida pela Durabilidade (D).",
            "Isolamento (I) trata da não interferência entre transações executadas concorrentemente."
        ],
        "keyPoint": "Durabilidade = persistência pós-COMMIT; Isolamento = execução concorrente sem interferência."
    }
]


CLASSICAL_BD1 = [
    {
        "id": "bd-conc-cl1",
        "module": "bd-conceitos",
        "source": "Elmasri & Navathe Cap. 2 (2.2) — Arquitetura de 3 Esquemas e Independência de Dados na Prática",
        "title": "Refatoração de Sistema Legado com Independência Lógica e Física via Views e Índices",
        "problem": "Uma clínica médica mantém uma tabela única `atendimento(id, paciente_nome, medico_crm, valor, data_atend)` consumida por um sistema legado de faturamento (`SELECT id, paciente_nome, valor FROM atendimento`). Agora a clínica precisa: (1) separar os dados cadastrais de `paciente` em tabela própria e adicionar a coluna `convenio` (evolução conceitual), sem quebrar a consulta do sistema legado; e (2) acelerar buscas por `data_atend` sem alterar nenhuma query.",
        "idea": "Aplique a Arquitetura de Três Esquemas: reestruture o nível conceitual (`paciente` + `atendimento`) mantendo uma `VIEW` no nível externo com o nome e colunas originais esperadas pelo legado (Independência Lógica via mapeamento Externo/Conceitual); no nível interno, crie um índice B+-Tree sobre `data_atend` (Independência Física via mapeamento Conceitual/Interno).",
        "code": "-- 1) Novo Nivel Conceitual (normalizado, com convenio):\nCREATE TABLE paciente (\n    id_pac   INTEGER PRIMARY KEY,\n    nome     TEXT NOT NULL,\n    convenio TEXT DEFAULT 'PARTICULAR'\n);\n\nCREATE TABLE atendimento_base (\n    id         INTEGER PRIMARY KEY,\n    id_pac     INTEGER NOT NULL,\n    medico_crm INTEGER NOT NULL,\n    valor      REAL NOT NULL,\n    data_atend TEXT NOT NULL,\n    FOREIGN KEY (id_pac) REFERENCES paciente(id_pac)\n);\n\n-- 2) Nivel Externo preservando contrato antigo (Independencia Logica):\nCREATE VIEW atendimento AS\nSELECT a.id, p.nome AS paciente_nome, a.valor\nFROM atendimento_base a\nJOIN paciente p ON p.id_pac = a.id_pac;\n\n-- 3) Nivel Interno acelerando buscas por data (Independencia Fisica):\nCREATE INDEX idx_atend_data ON atendimento_base(data_atend);",
        "trace": "O sistema legado continua executando `SELECT id, paciente_nome, valor FROM atendimento;` sem nenhuma modificação: o SGBD mapeia a visão `atendimento` para o JOIN conceitual entre `atendimento_base` e `paciente`, e o otimizador utiliza `idx_atend_data` no nível interno sempre que houver filtro por data."
    },
    {
        "id": "bd-conc-cl2",
        "module": "bd-conceitos",
        "source": "Elmasri Cap. 3 (3.3) & Cap. 2 (2.4) — Transação Bancária ACID com Restrição de Integridade",
        "title": "Transferência Bancária Atômica (ACID) com ROLLBACK Automático por Violação de Consistência",
        "problem": "Modele em SQL uma tabela de contas correntes em que nenhuma conta pode ficar com saldo negativo (`CHECK (saldo >= 0)`). Mostre como uma transferência de R$ 400,00 da Conta 1 (saldo R$ 250,00) para a Conta 2 (saldo R$ 100,00) deve preservar Atomicidade e Consistência quando ocorre violação ou erro no meio da transação.",
        "idea": "Envolva o débito e o crédito em um bloco transacional (`BEGIN TRANSACTION ... COMMIT/ROLLBACK`). Como o débito em Conta 1 violaria `saldo >= 0` (Consistência), o SGBD rejeita a atualização e a aplicação dispara `ROLLBACK`, garantindo Atomicidade (o crédito na Conta 2 também não é efetivado e a soma global dos saldos permanece R$ 350,00).",
        "code": "CREATE TABLE conta_corrente (\n    id_conta INTEGER PRIMARY KEY,\n    titular  TEXT NOT NULL,\n    saldo    REAL NOT NULL CHECK (saldo >= 0.0)\n);\n\nINSERT INTO conta_corrente VALUES (1, 'Carlos', 250.0), (2, 'Beatriz', 100.0);\n\n-- Tentativa de transferir 400.0 de Carlos -> Beatriz:\nBEGIN TRANSACTION;\n-- Passo 1: UPDATE conta_corrente SET saldo = saldo - 400.0 WHERE id_conta = 1;\n-- Erro: CHECK constraint failed (250 - 400 = -150 < 0)!\n-- Nao prosseguimos para o credito; desfazemos qualquer efeito pendente:\nROLLBACK;\n\n-- Transferencia valida de 150.0:\nBEGIN TRANSACTION;\nUPDATE conta_corrente SET saldo = saldo - 150.0 WHERE id_conta = 1;\nUPDATE conta_corrente SET saldo = saldo + 150.0 WHERE id_conta = 2;\nCOMMIT;\n\nSELECT id_conta, saldo FROM conta_corrente ORDER BY id_conta;",
        "trace": "Na primeira tentativa, a restrição `CHECK` impede o estado inválido (-150.0) e `ROLLBACK` mantém (1: 250.0, 2: 100.0). Na segunda tentativa, (1) passa de 250.0 para 100.0 e (2) passa de 100.0 para 250.0: após `COMMIT`, a soma total continua exatamente R$ 350,00 (Consistência) e os novos saldos são permanentes (Durabilidade)."
    }
]


SIMULADO_BD1 = {
    "id": "bd-sim-1",
    "title": "Simulado Oficial MPIBD 01 — Conceitos, Arquitetura 3 Esquemas e ACID",
    "subtitle": "Avaliação completa do Módulo 1: abordagem de BD vs. arquivos, arquitetura de 3 esquemas, independência de dados, DDL/DML/DCL/TCL, armazenamento/B+-Tree e transações ACID com SQLite.",
    "durationSec": 7200,
    "questions": [
        {
            "id": "bd-s1-q1",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Vantagens do SGBD frente a sistemas de arquivos",
            "prompt": "<p>Em comparação com programas em C que gravam registros diretamente via <code>fwrite</code>/<code>fread</code> em arquivos isolados, qual característica é exclusiva da abordagem de SGBD?</p>",
            "code": "",
            "options": [
                "Armazenamento de metadados autodescritivos no catálogo do sistema, permitindo isolamento programa-dados.",
                "Necessidade de recompilar todos os aplicativos sempre que uma nova coluna é adicionada ao final do registro.",
                "Duplicação proposital sem sincronismo dos mesmos dados em arquivos separados por departamento.",
                "Ausência completa de controle de concorrência entre dois usuários simultâneos.",
                "Impossibilidade de definir restrições declarativas como chaves estrangeiras."
            ],
            "correct": 0,
            "explanations": [
                "Correta! O catálogo autodescritivo e o isolamento programa-dados são marcas registradas do SGBD.",
                "Incorreta: isso ocorre justamente nos arquivos binários tradicionais (acoplamento forte).",
                "Incorreta: redundância descontrolada é defeito de arquivos isolados.",
                "Incorreta: o SGBD fornece controle de concorrência robusto.",
                "Incorreta: SGBDs impõem PK, FK, UNIQUE e CHECK declarativamente."
            ]
        },
        {
            "id": "bd-s1-q2",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Atores em cena vs. trabalhadores dos bastidores",
            "prompt": "<p>Segundo a classificação de Elmasri &amp; Navathe, quem é o profissional responsável por autorizar acessos ao banco de dados, monitorar seu desempenho e coordenar backups, pertencendo ao grupo dos <em>atores em cena</em>?</p>",
            "code": "",
            "options": [
                "O projetista do compilador SQL do motor do SGBD.",
                "O fabricante do disco NVMe.",
                "O usuário final casual.",
                "O Administrador de Banco de Dados (DBA).",
                "O implementador de ferramentas CASE nos bastidores."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: esse pertence aos trabalhadores dos bastidores.",
                "Incorreta: equipe de hardware atua nos bastidores.",
                "Incorreta: o usuário casual apenas faz consultas esporádicas.",
                "Correta! O DBA é o ator em cena encarregado de autorização, monitoramento, desempenho e recursos.",
                "Incorreta: implementador de ferramentas também fica nos bastidores."
            ]
        },
        {
            "id": "bd-s1-q3",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Quando NÃO utilizar um SGBD",
            "prompt": "<p>Em qual cenário o uso de um SGBD tradicional completo gera sobrecarga desnecessária e deve ser evitado?</p>",
            "code": "",
            "options": [
                "Sistema hospitalar com dezenas de clínicas acessando prontuários simultaneamente.",
                "Aplicação embarcada simples, monousuário, de tempo real crítico (hard real-time) e com estrutura de dados estática.",
                "Sistema universitário sujeito a constantes alterações de regras e consultas ad hoc.",
                "Plataforma financeira com necessidade de recuperação após falhas e transações ACID.",
                "Portal de vendas em 3 camadas com controle granular de permissões por perfil."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: concorrência e segurança exigem SGBD.",
                "Correta! Tempo real crítico, hardware limitado e estrutura simples/monousuário justificam evitar o overhead do SGBD.",
                "Incorreta: consultas ad hoc e evolução de esquema são razões para usar SGBD.",
                "Incorreta: ACID exige SGBD.",
                "Incorreta: controle de acesso por perfil e 3 camadas usam SGBD."
            ]
        },
        {
            "id": "bd-s1-q4",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Esquemas, instâncias e modelos de dados",
            "prompt": "<p>Sobre modelos de dados, esquemas e estados do banco de dados, assinale a alternativa correta:</p>",
            "code": "",
            "options": [
                "O Modelo Relacional é um modelo conceitual de alto nível, enquanto o MER é um modelo físico de disco.",
                "O esquema do banco é chamado de extensão e muda a cada operação INSERT.",
                "Modelos físicos não tratam de caminhos de acesso nem de organização de arquivos.",
                "Ao executar `CREATE TABLE`, o estado inicial já nasce preenchido com tuplas de exemplo aleatórias.",
                "O estado (instância) do banco de dados corresponde ao conjunto de dados atualmente armazenados em um instante específico, devendo satisfazer todas as restrições do esquema para ser um estado válido."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: MER é alto nível/conceitual; Relacional é representacional; disco é físico.",
                "Incorreta: esquema é a intenção (estável); extensão é a instância.",
                "Incorreta: modelos físicos descrevem exatamente caminhos de acesso e arquivos.",
                "Incorreta: após CREATE TABLE o estado inicial é vazio.",
                "Correta! Define com precisão estado/instância e estado válido."
            ]
        },
        {
            "id": "bd-s1-q5",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Arquitetura de Três Esquemas",
            "prompt": "<p>Na Arquitetura de Três Esquemas (ANSI/SPARC), qual é o papel do <strong>Nível Conceitual</strong>?</p>",
            "code": "",
            "options": [
                "Descrever detalhes físicos de blocos de 4 KB, ponteiros de disco e compressão.",
                "Expor apenas o código HTML das páginas web do servidor de aplicação.",
                "Descrever a estrutura global de todo o banco de dados para a comunidade de usuários, ocultando detalhes de armazenamento físico e focando entidades, tipos e restrições.",
                "Impedir que o SGBD realize qualquer mapeamento entre visões e armazenamento.",
                "Duplicar fisicamente os registros do nível interno em memória secundária."
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: isso pertence ao nível Interno.",
                "Incorreta: HTML é interface na arquitetura de aplicação.",
                "Correta! O esquema conceitual é a visão global lógica unificada, independente de armazenamento físico.",
                "Incorreta: o SGBD depende dos mapeamentos Externo/Conceitual e Conceitual/Interno.",
                "Incorreta: o nível conceitual é apenas descrição no catálogo."
            ]
        },
        {
            "id": "bd-s1-q6",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Independência lógica vs. independência física",
            "prompt": "<p>Um DBA adiciona uma nova coluna opcional `observacao` na tabela conceitual `pedido` e ajusta a view legada `vw_pedido_resumo` para manter as mesmas 3 colunas antigas, evitando que o aplicativo antigo pare de funcionar. Que propriedade foi garantida?</p>",
            "code": "",
            "options": [
                "Independência física de dados.",
                "Desnormalização física em disco.",
                "Redundância não controlada.",
                "Fragmentação horizontal distribuída.",
                "Independência lógica de dados."
            ],
            "correct": 4,
            "explanations": [
                "Incorreta: mudança ocorreu no esquema conceitual (nova coluna), não apenas no interno.",
                "Incorreta: é uma proteção de contrato lógico via view.",
                "Incorreta: não envolve cópias sem controle.",
                "Incorreta: não trata de distribuição em rede.",
                "Correta! Proteger esquemas externos/apps de mudanças no esquema conceitual é independência lógica."
            ]
        },
        {
            "id": "bd-s1-q7",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Sublinguagens SQL: DDL, DML, DCL e TCL",
            "prompt": "<p>Qual alternativa contém apenas comandos pertencentes às sublinguagens <strong>DCL</strong> e <strong>TCL</strong>, nessa ordem?</p>",
            "code": "",
            "options": [
                "CREATE TABLE e INSERT",
                "SELECT e ALTER TABLE",
                "GRANT e COMMIT",
                "UPDATE e DROP TABLE",
                "ROLLBACK e REVOKE"
            ],
            "correct": 2,
            "explanations": [
                "Incorreta: CREATE TABLE é DDL e INSERT é DML.",
                "Incorreta: SELECT é DML/DQL e ALTER TABLE é DDL.",
                "Correta! GRANT controla acesso (DCL) e COMMIT confirma transação (TCL).",
                "Incorreta: UPDATE é DML e DROP TABLE é DDL.",
                "Incorreta: a ordem está invertida (ROLLBACK é TCL e REVOKE é DCL)."
            ]
        },
        {
            "id": "bd-s1-q8",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Módulos do SGBD e Arquitetura 3 Camadas",
            "prompt": "<p>Em uma arquitetura cliente/servidor web em <strong>3 camadas</strong>, onde ficam tipicamente concentradas as regras de negócio e o envio de comandos SQL para o SGBD?</p>",
            "code": "",
            "options": [
                "Na camada intermediária (Servidor de Aplicação), que recebe requisições do cliente e interage com o Servidor de Banco de Dados.",
                "No navegador do usuário final (camada de apresentação), conectando diretamente via TCP na porta do SGBD.",
                "Dentro do compilador DDL no disco rígido do cliente.",
                "Exclusivamente em terminais burros sem acesso à rede.",
                "No catálogo do sistema operacional do roteador."
            ],
            "correct": 0,
            "explanations": [
                "Correta! O Servidor de Aplicação intermedia apresentação e SGBD.",
                "Incorreta: conectar o navegador direto ao SGBD exporia credenciais e violaria a separação em 3 camadas.",
                "Incorreta: compilador DDL pertence ao SGBD na 3ª camada.",
                "Incorreta: terminais burros caracterizam arquitetura centralizada.",
                "Incorreta: roteadores apenas encaminham pacotes de rede."
            ]
        },
        {
            "id": "bd-s1-q9",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Armazenamento em disco, Buffer Pool e B+-Tree",
            "prompt": "<p>Por que o uso de um índice <strong>B+-Tree</strong> combinado ao <strong>Buffer Pool</strong> reduz drasticamente o tempo de resposta de consultas por intervalo (<code>WHERE codigo BETWEEN 1000 AND 1500</code>)?</p>",
            "code": "",
            "options": [
                "Porque o SGBD transforma arquivos binários em arquivos JSON de texto a cada busca.",
                "Porque a B+-Tree armazena o banco inteiro em uma lista simplesmente encadeada de altura O(N).",
                "Porque o Buffer Pool apaga o índice do disco após cada SELECT.",
                "Porque a B+-Tree mantém todas as chaves ordenadas e encadeadas nas folhas, exigindo apenas poucos acessos a páginas de altura logarítmica para localizar o início da faixa e seguir sequencialmente pelas folhas.",
                "Porque nós internos da B+-Tree armazenam todos os dados completos das tuplas em duplicidade."
            ],
            "correct": 3,
            "explanations": [
                "Incorreta: SGBDs relacionais operam páginas binárias estruturadas.",
                "Incorreta: altura é O(log_B N), não O(N).",
                "Incorreta: o Buffer Pool cacheia páginas na RAM sem apagar o disco.",
                "Correta! Altura baixa (alto fan-out) + folhas encadeadas + cache de páginas no Buffer Pool minimizam I/O.",
                "Incorreta: nós internos guardam apenas chaves de roteamento e ponteiros de filhos."
            ]
        },
        {
            "id": "bd-s1-q10",
            "part": 1,
            "type": "mcq",
            "points": 0.5,
            "title": "Propriedades ACID das transações",
            "prompt": "<p>Uma transação de pagamento debita R$ 150,00 da conta de origem e falha antes de creditar na conta de destino. O gerenciador de recuperação desfaz o débito inicial para não deixar o sistema em estado parcial. Qual propriedade ACID foi assegurada por essa ação?</p>",
            "code": "",
            "options": [
                "Durabilidade.",
                "Atomicidade.",
                "Isolamento.",
                "Autodescrição.",
                "Independência física."
            ],
            "correct": 1,
            "explanations": [
                "Incorreta: Durabilidade trata da persistência após COMMIT bem-sucedido.",
                "Correta! Atomicidade ('tudo ou nada') garante o desfazimento completo via UNDO em caso de falha antes do COMMIT.",
                "Incorreta: Isolamento trata da visibilidade entre transações concorrentes.",
                "Incorreta: autodescrição refere-se ao catálogo.",
                "Incorreta: independência física refere-se a camadas de armazenamento."
            ]
        },
        {
            "id": "bd-s1-q11",
            "part": 2,
            "type": "model",
            "points": 1.0,
            "title": "Diagnóstico de Arquitetura de 3 Esquemas e Independência",
            "prompt": "<p>Um sistema corporativo usa um SGBD relacional com a tabela conceitual <code>funcionario(id, nome, cargo, salario)</code> e uma visão externa <code>vw_diretorio(id, nome, cargo)</code> utilizada pelo portal da intranet. O DBA realiza duas intervenções:</p><ol><li>Cria um índice B+-Tree <code>CREATE INDEX idx_func_nome ON funcionario(nome);</code> sem alterar <code>funcionario</code> nem <code>vw_diretorio</code>;</li><li>Adiciona a coluna <code>ramal</code> à tabela <code>funcionario</code> e preserva o contrato da visão <code>vw_diretorio</code> com as mesmas 3 colunas para o portal.</li></ol>",
            "partAPrompt": "Parte A (0,6 pt): Indique, na ordem (1 e 2), quais tipos de independência de dados foram exercitados (escreva exatamente no formato: `1: Fisica | 2: Logica`).",
            "partAPoints": 0.6,
            "expectedOutput": "1: Fisica | 2: Logica",
            "partBPrompt": "Parte B (0,4 pt): Explique quais níveis e mapeamentos da Arquitetura de Três Esquemas absorveram cada uma das duas alterações sem quebrar o portal.",
            "partBPoints": 0.4,
            "partBKeywords": [
                "interno",
                "conceitual",
                "externo",
                "mapeamento",
                "indice",
                "view"
            ],
            "partBModel": "Na intervenção 1, o índice altera apenas o nível interno, e o mapeamento Conceitual/Interno absorve a mudança mantendo o esquema conceitual intacto (Independência Física). Na intervenção 2, a nova coluna altera o esquema conceitual, mas o mapeamento Externo/Conceitual preserva a view vw_diretorio no nível externo sem quebrar a aplicação (Independência Lógica)."
        },
        {
            "id": "bd-s1-q12",
            "part": 2,
            "type": "bughunt",
            "points": 1.0,
            "title": "Caça aos Bugs: Script SQL DDL, Integridade e Transação TCL",
            "prompt": "<p>O script SQL abaixo (padrão SQLite) deveria criar uma tabela de contas com saldo não negativo, inserir duas contas e transferir R$ 100,00 de forma atômica. Encontre os <strong>4 bugs</strong> indicando o número da linha e a correção necessária.</p>",
            "numberedCode": [
                "CREATE TABLE conta (",
                "    id      INTEGER PRIMARY KEY,",
                "    titular TEXT NOT NULL,",
                "    saldo   REAL CHECK (saldo < 0)",
                ");",
                "INSERT INTO conta (id, titular, saldo) VALUES (1, 'Ana', 500.0);",
                "INSERT INTO conta (id, titular, saldo) VALUES (1, 'Bruno', 200.0);",
                "BEGIN TRANSACTION;",
                "UPDATE conta SET saldo = saldo - 100.0 WHERE id = 1;",
                "UPDATE conta SET saldo = saldo + 100.0;",
                "ROLLBACK;"
            ],
            "bugs": [
                {
                    "line": 4,
                    "altLines": [],
                    "problem": "A restrição CHECK (saldo < 0) exige saldo negativo e rejeitará saldos válidos >= 0.",
                    "fix": "Corrigir para CHECK (saldo >= 0) para impedir saldos negativos.",
                    "keywords": [">=", "check", "saldo >= 0", "negativo"]
                },
                {
                    "line": 7,
                    "altLines": [],
                    "problem": "Violação de chave primária (PRIMARY KEY): reutiliza id = 1 para Bruno após já ter sido usado por Ana.",
                    "fix": "Alterar o id de Bruno para um valor distinto, como id = 2.",
                    "keywords": [
                        "id = 2",
                        "primary key",
                        "duplicado",
                        "chave",
                        "bruno"
                    ]
                },
                {
                    "line": 10,
                    "altLines": [],
                    "problem": "UPDATE sem cláusula WHERE somará 100.0 em TODAS as linhas da tabela (inclusive na conta 1), quebrando a consistência dos saldos.",
                    "fix": "Adicionar WHERE id = 2 no segundo UPDATE para creditar apenas a conta de Bruno.",
                    "keywords": ["where", "id = 2", "filtro", "todas"]
                },
                {
                    "line": 11,
                    "altLines": [],
                    "problem": "ROLLBACK desfaz a transferência inteira em vez de persistir os novos saldos após as duas operações válidas.",
                    "fix": "Substituir ROLLBACK; por COMMIT; para efetivar a transação.",
                    "keywords": ["commit", "rollback", "confirmar", "efetivar"]
                }
            ]
        },
        {
            "id": "bd-s1-q13",
            "part": 2,
            "type": "sql",
            "points": 1.0,
            "title": "SQLite Prático: DDL, DML e Consulta Determinística",
            "prompt": "<p>Dada a tabela <code>livro(id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, categoria TEXT NOT NULL, exemplares INTEGER NOT NULL)</code> já criada e povoada, escreva comandos SQL no editor para:</p><ol><li>Inserir o novo livro <code>(4, 'Sistemas de BD', 'BD', 5)</code>;</li><li>Atualizar os exemplares do livro de <code>id = 2</code> somando <code>+2</code> unidades;</li><li>Selecionar <code>id, titulo, exemplares</code> dos livros com <code>exemplares &gt;= 4</code> ordenados por <code>id ASC</code>.</li></ol>",
            "schemaSql": "CREATE TABLE livro (\n    id         INTEGER PRIMARY KEY,\n    titulo     TEXT NOT NULL,\n    categoria  TEXT NOT NULL,\n    exemplares INTEGER NOT NULL CHECK (exemplares >= 0)\n);",
            "seedSql": "INSERT INTO livro VALUES\n    (1, 'Algoritmos em C', 'ATP', 6),\n    (2, 'Estruturas B+', 'ED', 2),\n    (3, 'Redes Basicas', 'SO', 3);",
            "starter": "-- 1) Insira (4, 'Sistemas de BD', 'BD', 5)\n-- 2) Some +2 exemplares no id = 2\n-- 3) Selecione id, titulo, exemplares com exemplares >= 4 ordenados por id ASC\n",
            "modelCode": "INSERT INTO livro (id, titulo, categoria, exemplares) VALUES (4, 'Sistemas de BD', 'BD', 5);\nUPDATE livro SET exemplares = exemplares + 2 WHERE id = 2;\nSELECT id, titulo, exemplares FROM livro WHERE exemplares >= 4 ORDER BY id ASC;",
            "expectedRows": [
                [1, "Algoritmos em C", 6],
                [2, "Estruturas B+", 4],
                [4, "Sistemas de BD", 5]
            ],
            "solutionNote": "O INSERT adiciona o id 4 (5 exemplares), o UPDATE eleva o id 2 de 2 para 4 exemplares, e o SELECT com ORDER BY id ASC retorna os ids 1, 2 e 4."
        },
        {
            "id": "bd-s1-q14",
            "part": 2,
            "type": "sql",
            "points": 2.0,
            "title": "SQLite Avançado: Transação ACID, Visão Externa e Auditoria",
            "prompt": "<p>Considere um banco com as tabelas <code>conta(id INTEGER PRIMARY KEY, titular TEXT, saldo REAL)</code> e <code>auditoria(id_evento INTEGER PRIMARY KEY, descricao TEXT)</code> já criadas e povoadas.</p><p>Escreva um bloco SQL que:</p><ol><li>Execute uma transação atômica (<code>BEGIN TRANSACTION ... COMMIT</code>) transferindo <code>250.0</code> da conta <code>id = 1</code> para a conta <code>id = 2</code> e registrando <code>(1, 'PIX_1_PARA_2')</code> em <code>auditoria</code>;</li><li>Crie a visão externa <code>vw_saldos_publicos</code> contendo apenas <code>id, saldo</code> da tabela <code>conta</code> (ocultando <code>titular</code>);</li><li>Consulte <code>SELECT id, saldo FROM vw_saldos_publicos ORDER BY id ASC;</code> ao final.</li></ol>",
            "schemaSql": "CREATE TABLE conta (\n    id      INTEGER PRIMARY KEY,\n    titular TEXT NOT NULL,\n    saldo   REAL NOT NULL CHECK (saldo >= 0.0)\n);\nCREATE TABLE auditoria (\n    id_evento INTEGER PRIMARY KEY,\n    descricao TEXT NOT NULL\n);",
            "seedSql": "INSERT INTO conta VALUES\n    (1, 'Marina', 900.0),\n    (2, 'Rafael', 150.0),\n    (3, 'Clara', 400.0);",
            "starter": "BEGIN TRANSACTION;\n-- Debite 250.0 de id=1, credite 250.0 em id=2 e registre em auditoria\nCOMMIT;\n\n-- Crie vw_saldos_publicos (id, saldo) e execute o SELECT final ordenado por id ASC\n",
            "modelCode": "BEGIN TRANSACTION;\nUPDATE conta SET saldo = saldo - 250.0 WHERE id = 1;\nUPDATE conta SET saldo = saldo + 250.0 WHERE id = 2;\nINSERT INTO auditoria (id_evento, descricao) VALUES (1, 'PIX_1_PARA_2');\nCOMMIT;\nCREATE VIEW vw_saldos_publicos AS SELECT id, saldo FROM conta;\nSELECT id, saldo FROM vw_saldos_publicos ORDER BY id ASC;",
            "expectedRows": [
                [1, 650.0],
                [2, 400.0],
                [3, 400.0]
            ],
            "solutionNote": "A transação atômica atualiza os saldos (900->650 e 150->400) mantendo a soma total em 1450.0 e registra o evento; a VIEW externa oculta o campo titular e devolve (1, 650.0), (2, 400.0), (3, 400.0)."
        }
    ]
}


def build_module() -> dict:
    """Retorna o pacote completo do módulo bd-conceitos."""
    return {
        "topics": TOPICS_BD1,
        "mcqs": MCQ_BD1,
        "certo_errado": CERTO_ERRADO_BD1,
        "classical": CLASSICAL_BD1,
        "simulado": SIMULADO_BD1,
    }
