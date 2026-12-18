import initSqlJs, { type QueryExecResult, type SqlJsStatic, type SqlValue } from 'sql.js';

export interface SqlTableOutput {
  columns: string[];
  values: SqlValue[][];
}

export interface SqlRunResult {
  ok: boolean;
  tables: SqlTableOutput[];
  rowsModified: number;
  message: string;
  error?: string;
  durationMs: number;
}

export interface SqlGradeResult extends SqlRunResult {
  passed: boolean;
}

export interface SqlDatabaseSeed {
  id: 'empresa' | 'biblioteca' | 'loja';
  name: string;
  subtitle: string;
  schemaSummary: Array<{ table: string; columns: string }>;
  seedSql: string;
  presets: Array<{ id: string; title: string; sql: string }>;
}

export const SQL_DATABASES: SqlDatabaseSeed[] = [
  {
    id: 'empresa',
    name: 'Empresa (Elmasri)',
    subtitle: 'Base clássica DEPARTAMENTO, FUNCIONARIO, PROJETO e TRABALHA_EM.',
    schemaSummary: [
      { table: 'DEPARTAMENTO', columns: 'dnum (PK), dnome, gerente_cpf' },
      { table: 'FUNCIONARIO', columns: 'cpf (PK), nome, salario, dno (FK), sup_cpf (FK)' },
      { table: 'PROJETO', columns: 'pnum (PK), pnome, local, dnum (FK)' },
      { table: 'TRABALHA_EM', columns: 'fcpf (PK, FK), pnum (PK, FK), horas' },
    ],
    seedSql: `
CREATE TABLE DEPARTAMENTO (
  dnum INTEGER PRIMARY KEY,
  dnome TEXT NOT NULL UNIQUE,
  gerente_cpf TEXT
);
CREATE TABLE FUNCIONARIO (
  cpf TEXT PRIMARY KEY,
  nome TEXT NOT NULL,
  salario REAL NOT NULL,
  dno INTEGER REFERENCES DEPARTAMENTO(dnum),
  sup_cpf TEXT REFERENCES FUNCIONARIO(cpf)
);
CREATE TABLE PROJETO (
  pnum INTEGER PRIMARY KEY,
  pnome TEXT NOT NULL,
  local TEXT NOT NULL,
  dnum INTEGER NOT NULL REFERENCES DEPARTAMENTO(dnum)
);
CREATE TABLE TRABALHA_EM (
  fcpf TEXT NOT NULL REFERENCES FUNCIONARIO(cpf) ON DELETE CASCADE,
  pnum INTEGER NOT NULL REFERENCES PROJETO(pnum) ON DELETE CASCADE,
  horas REAL NOT NULL,
  PRIMARY KEY (fcpf, pnum)
);

INSERT INTO DEPARTAMENTO VALUES (5, 'Pesquisa', '33344555587');
INSERT INTO DEPARTAMENTO VALUES (4, 'Administracao', '98765432168');
INSERT INTO DEPARTAMENTO VALUES (1, 'Sede', '88866555576');

INSERT INTO FUNCIONARIO VALUES ('88866555576', 'Jorge E. Brito', 5500.0, 1, NULL);
INSERT INTO FUNCIONARIO VALUES ('33344555587', 'Fernando T. Wong', 4000.0, 5, '88866555576');
INSERT INTO FUNCIONARIO VALUES ('12345678966', 'Joao B. Silva', 3000.0, 5, '33344555587');
INSERT INTO FUNCIONARIO VALUES ('66688444476', 'Ronaldo K. Lima', 3800.0, 5, '33344555587');
INSERT INTO FUNCIONARIO VALUES ('98765432168', 'Jennifer S. Souza', 4300.0, 4, '88866555576');
INSERT INTO FUNCIONARIO VALUES ('99988777767', 'Alice J. Zelaya', 2500.0, 4, '98765432168');

INSERT INTO PROJETO VALUES (1, 'ProdutoX', 'Santo Andre', 5);
INSERT INTO PROJETO VALUES (2, 'ProdutoY', 'Itu', 5);
INSERT INTO PROJETO VALUES (10, 'Informatizacao', 'Maua', 4);
INSERT INTO PROJETO VALUES (20, 'Reorganizacao', 'Sao Paulo', 1);

INSERT INTO TRABALHA_EM VALUES ('12345678966', 1, 32.5);
INSERT INTO TRABALHA_EM VALUES ('12345678966', 2, 7.5);
INSERT INTO TRABALHA_EM VALUES ('33344555587', 1, 10.0);
INSERT INTO TRABALHA_EM VALUES ('33344555587', 2, 10.0);
INSERT INTO TRABALHA_EM VALUES ('33344555587', 10, 10.0);
INSERT INTO TRABALHA_EM VALUES ('33344555587', 20, 10.0);
INSERT INTO TRABALHA_EM VALUES ('66688444476', 1, 40.0);
INSERT INTO TRABALHA_EM VALUES ('98765432168', 10, 20.0);
INSERT INTO TRABALHA_EM VALUES ('99988777767', 10, 30.0);
`,
    presets: [
      {
        id: 'emp-join',
        title: 'JOIN + Filtro por Departamento',
        sql: `SELECT f.nome AS funcionario, f.salario, d.dnome AS departamento
FROM FUNCIONARIO f
INNER JOIN DEPARTAMENTO d ON f.dno = d.dnum
WHERE f.salario >= 3500
ORDER BY f.salario DESC;`,
      },
      {
        id: 'emp-groupby',
        title: 'GROUP BY + HAVING (Média Salarial)',
        sql: `SELECT d.dnome, COUNT(*) AS qtd_func, ROUND(AVG(f.salario), 2) AS media_sal
FROM DEPARTAMENTO d
INNER JOIN FUNCIONARIO f ON d.dnum = f.dno
GROUP BY d.dnum, d.dnome
HAVING COUNT(*) >= 2
ORDER BY media_sal DESC;`,
      },
      {
        id: 'emp-divisao',
        title: 'Divisão Relacional (NOT EXISTS)',
        sql: `-- Funcionários que trabalham em TODOS os projetos de Pesquisa (dnum = 5)
SELECT f.nome
FROM FUNCIONARIO f
WHERE NOT EXISTS (
  SELECT p.pnum
  FROM PROJETO p
  WHERE p.dnum = 5
    AND NOT EXISTS (
      SELECT 1
      FROM TRABALHA_EM t
      WHERE t.fcpf = f.cpf AND t.pnum = p.pnum
    )
)
ORDER BY f.nome;`,
      },
    ],
  },
  {
    id: 'biblioteca',
    name: 'Biblioteca Acadêmica',
    subtitle: 'Acervo de livros, alunos e empréstimos com FK e devolução.',
    schemaSummary: [
      { table: 'ALUNO', columns: 'matricula (PK), nome, curso' },
      { table: 'LIVRO', columns: 'isbn (PK), titulo, autor, ano' },
      { table: 'EMPRESTIMO', columns: 'id (PK), matricula (FK), isbn (FK), dias_atraso' },
    ],
    seedSql: `
CREATE TABLE ALUNO (
  matricula INTEGER PRIMARY KEY,
  nome TEXT NOT NULL,
  curso TEXT NOT NULL
);
CREATE TABLE LIVRO (
  isbn TEXT PRIMARY KEY,
  titulo TEXT NOT NULL,
  autor TEXT NOT NULL,
  ano INTEGER NOT NULL
);
CREATE TABLE EMPRESTIMO (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  matricula INTEGER NOT NULL REFERENCES ALUNO(matricula) ON DELETE CASCADE,
  isbn TEXT NOT NULL REFERENCES LIVRO(isbn),
  dias_atraso INTEGER NOT NULL DEFAULT 0
);

INSERT INTO ALUNO VALUES (202601, 'Ana Clara', 'ADS');
INSERT INTO ALUNO VALUES (202602, 'Bruno Souza', 'ADS');
INSERT INTO ALUNO VALUES (202603, 'Camila Dias', 'SI');

INSERT INTO LIVRO VALUES ('978-85', 'Sistemas de Banco de Dados', 'Elmasri & Navathe', 2019);
INSERT INTO LIVRO VALUES ('978-65', 'Projeto de Algoritmos', 'Nivio Ziviani', 2011);
INSERT INTO LIVRO VALUES ('978-32', 'Algoritmos: Teoria e Pratica', 'Thomas Cormen', 2012);

INSERT INTO EMPRESTIMO (matricula, isbn, dias_atraso) VALUES (202601, '978-85', 0);
INSERT INTO EMPRESTIMO (matricula, isbn, dias_atraso) VALUES (202601, '978-65', 3);
INSERT INTO EMPRESTIMO (matricula, isbn, dias_atraso) VALUES (202602, '978-32', 5);
`,
    presets: [
      {
        id: 'bib-atraso',
        title: 'Empréstimos com Atraso',
        sql: `SELECT a.nome, l.titulo, e.dias_atraso
FROM EMPRESTIMO e
JOIN ALUNO a ON e.matricula = a.matricula
JOIN LIVRO l ON e.isbn = l.isbn
WHERE e.dias_atraso > 0
ORDER BY e.dias_atraso DESC;`,
      },
      {
        id: 'bib-sem-emp',
        title: 'Alunos Sem Empréstimo (LEFT JOIN)',
        sql: `SELECT a.matricula, a.nome
FROM ALUNO a
LEFT JOIN EMPRESTIMO e ON a.matricula = e.matricula
WHERE e.id IS NULL;`,
      },
    ],
  },
  {
    id: 'loja',
    name: 'Loja & Estoque',
    subtitle: 'Clientes, pedidos, itens (N:M) e cálculo de faturamento.',
    schemaSummary: [
      { table: 'CLIENTE', columns: 'id (PK), nome, cidade' },
      { table: 'PRODUTO', columns: 'id (PK), nome, categoria, preco' },
      { table: 'PEDIDO', columns: 'id (PK), cliente_id (FK), data_pedido' },
      { table: 'ITEM_PEDIDO', columns: 'pedido_id (PK, FK), produto_id (PK, FK), qtd' },
    ],
    seedSql: `
CREATE TABLE CLIENTE (
  id INTEGER PRIMARY KEY,
  nome TEXT NOT NULL,
  cidade TEXT NOT NULL
);
CREATE TABLE PRODUTO (
  id INTEGER PRIMARY KEY,
  nome TEXT NOT NULL,
  categoria TEXT NOT NULL,
  preco REAL NOT NULL
);
CREATE TABLE PEDIDO (
  id INTEGER PRIMARY KEY,
  cliente_id INTEGER NOT NULL REFERENCES CLIENTE(id),
  data_pedido TEXT NOT NULL
);
CREATE TABLE ITEM_PEDIDO (
  pedido_id INTEGER NOT NULL REFERENCES PEDIDO(id) ON DELETE CASCADE,
  produto_id INTEGER NOT NULL REFERENCES PRODUTO(id),
  qtd INTEGER NOT NULL,
  PRIMARY KEY (pedido_id, produto_id)
);

INSERT INTO CLIENTE VALUES (1, 'Lucas Melo', 'Manaus');
INSERT INTO CLIENTE VALUES (2, 'Mariana Reis', 'Manacapuru');

INSERT INTO PRODUTO VALUES (10, 'Teclado Mecanico', 'Perifericos', 280.0);
INSERT INTO PRODUTO VALUES (20, 'Monitor 24 IPS', 'Video', 890.0);
INSERT INTO PRODUTO VALUES (30, 'SSD NVMe 1TB', 'Armazenamento', 420.0);

INSERT INTO PEDIDO VALUES (100, 1, '2026-10-12');
INSERT INTO PEDIDO VALUES (101, 2, '2026-10-15');

INSERT INTO ITEM_PEDIDO VALUES (100, 10, 2);
INSERT INTO ITEM_PEDIDO VALUES (100, 30, 1);
INSERT INTO ITEM_PEDIDO VALUES (101, 20, 1);
`,
    presets: [
      {
        id: 'loja-faturamento',
        title: 'Total por Pedido (SUM)',
        sql: `SELECT p.id AS pedido, c.nome AS cliente, SUM(i.qtd * pr.preco) AS total_brl
FROM PEDIDO p
JOIN CLIENTE c ON p.cliente_id = c.id
JOIN ITEM_PEDIDO i ON p.id = i.pedido_id
JOIN PRODUTO pr ON i.produto_id = pr.id
GROUP BY p.id, c.nome
ORDER BY total_brl DESC;`,
      },
    ],
  },
];

let sqlJsPromise: Promise<SqlJsStatic> | null = null;

export async function getSqlJs(): Promise<SqlJsStatic> {
  if (!sqlJsPromise) {
    sqlJsPromise = (async () => {
      const fn =
        typeof initSqlJs === 'function'
          ? initSqlJs
          : (initSqlJs as unknown as { default: typeof initSqlJs }).default;
      const isNode = typeof process !== 'undefined' && Boolean(process.versions?.node);
      return fn(isNode ? undefined : { locateFile: () => './wasm/sql-wasm.wasm' });
    })();
  }
  return sqlJsPromise;
}

function mapExecResults(results: QueryExecResult[]): SqlTableOutput[] {
  return results.map((r) => ({ columns: r.columns, values: r.values }));
}

export async function runSqlScript(sql: string, seedSql = ''): Promise<SqlRunResult> {
  const start = performance.now();
  let db: InstanceType<SqlJsStatic['Database']> | null = null;
  try {
    const SQL = await getSqlJs();
    db = new SQL.Database();
    db.run('PRAGMA foreign_keys = ON;');
    if (seedSql.trim()) {
      db.run(seedSql);
    }
    const trimmed = sql.trim();
    const tables = trimmed ? mapExecResults(db.exec(trimmed)) : [];
    const rowsModified = db.getRowsModified();
    return {
      ok: true,
      tables,
      rowsModified,
      message:
        tables.length > 0
          ? `${tables[tables.length - 1].values.length} linha(s) retornada(s).`
          : `Comando executado com sucesso (${rowsModified} registro(s) afetado(s)).`,
      durationMs: Math.max(1, Math.round(performance.now() - start)),
    };
  } catch (err) {
    return {
      ok: false,
      tables: [],
      rowsModified: 0,
      message: 'Erro ao executar SQL.',
      error: err instanceof Error ? err.message : String(err),
      durationMs: Math.max(1, Math.round(performance.now() - start)),
    };
  } finally {
    db?.close();
  }
}

function normalizeCell(v: SqlValue | unknown): string {
  if (v === null || v === undefined) return 'NULL';
  if (typeof v === 'number') {
    return Number.isInteger(v) ? String(v) : String(Number(v.toFixed(4)));
  }
  return String(v).trim();
}

export function rowsMatchExpected(actual: SqlValue[][], expected: unknown[][]): boolean {
  if (actual.length !== expected.length) return false;
  for (let r = 0; r < actual.length; r++) {
    const rowA = actual[r];
    const rowE = expected[r];
    if (!Array.isArray(rowE) || rowA.length !== rowE.length) return false;
    for (let c = 0; c < rowA.length; c++) {
      if (normalizeCell(rowA[c]) !== normalizeCell(rowE[c])) {
        return false;
      }
    }
  }
  return true;
}

export async function gradeSqlAnswer(
  schemaSql: string,
  seedSql: string,
  userSql: string,
  expectedRows: unknown[][],
): Promise<SqlGradeResult> {
  const combinedSeed = `${schemaSql}\n${seedSql}`.trim();
  const res = await runSqlScript(userSql, combinedSeed);
  if (!res.ok) {
    return { ...res, passed: false };
  }
  const lastTable = res.tables[res.tables.length - 1];
  const passed = Boolean(lastTable && rowsMatchExpected(lastTable.values, expectedRows));
  return {
    ...res,
    passed,
    message: passed
      ? `Correto! ${lastTable.values.length} linha(s) conferem com o gabarito.`
      : lastTable
        ? `A consulta executou (${lastTable.values.length} linha(s)), mas o resultado não bate com as ${expectedRows.length} linha(s) esperadas.`
        : 'A consulta não retornou nenhuma tabela SELECT para correção.',
  };
}
