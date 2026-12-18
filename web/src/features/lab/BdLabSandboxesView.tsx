import { useMemo, useState } from 'react';
import { AlertTriangle, CheckCircle2, Database, GitMerge, Layers, ShieldAlert, StepForward } from 'lucide-react';
import type { CheatSheetPanel } from '../../types/study';
import { CodeBlock } from '../../components/ui/CodeBlock';

type BdLabTab = 'er_map' | 'algebra' | 'integridade' | 'cheatsheet';

interface BdLabSandboxesViewProps {
  cheatsheet: CheatSheetPanel[];
  onOpenInPlayground: (code: string) => void;
}

// ---------- Tab 1: ER -> Relacional ----------
const ER_PATTERNS = [
  {
    id: 'forte',
    label: '1 · Entidade Forte',
    regra: 'Passo 1 (Elmasri 9.1): Crie uma tabela R contendo todos os atributos simples e os componentes dos atributos compostos; escolha uma chave primária (PK).',
    erSummary: 'Entidade [FUNCIONARIO] com atributos CPF (chave), Nome e Salário.',
    tables: [{ name: 'FUNCIONARIO', pk: 'cpf', fks: [], cols: ['cpf (PK)', 'nome', 'salario'] }],
    ddl: `CREATE TABLE FUNCIONARIO (\n  cpf TEXT PRIMARY KEY,\n  nome TEXT NOT NULL,\n  salario REAL NOT NULL\n);`,
  },
  {
    id: 'fraca',
    label: '2 · Entidade Fraca',
    regra: 'Passo 2 (Elmasri 9.1): Inclua como FK a PK da entidade proprietária; a PK da fraca é a combinação (PK proprietária + chave parcial).',
    erSummary: 'Entidade Fraca [DEPENDENTE] identificada por [FUNCIONARIO] (1:N).',
    tables: [
      { name: 'FUNCIONARIO', pk: 'cpf', fks: [], cols: ['cpf (PK)', 'nome'] },
      { name: 'DEPENDENTE', pk: '(fcpf, nome_dep)', fks: ['fcpf -> FUNCIONARIO(cpf)'], cols: ['fcpf (PK, FK)', 'nome_dep (PK)', 'parentesco'] },
    ],
    ddl: `CREATE TABLE DEPENDENTE (\n  fcpf TEXT NOT NULL REFERENCES FUNCIONARIO(cpf) ON DELETE CASCADE,\n  nome_dep TEXT NOT NULL,\n  parentesco TEXT,\n  PRIMARY KEY (fcpf, nome_dep)\n);`,
  },
  {
    id: '1_n',
    label: '3 · Relacionamento 1:N',
    regra: 'Passo 4 (Elmasri 9.1): Propague a PK do lado 1 como chave estrangeira (FK) na tabela do lado N.',
    erSummary: 'DEPARTAMENTO (1) —〈trabalha_em〉— (N) FUNCIONARIO.',
    tables: [
      { name: 'DEPARTAMENTO', pk: 'dnum', fks: [], cols: ['dnum (PK)', 'dnome'] },
      { name: 'FUNCIONARIO', pk: 'cpf', fks: ['dno -> DEPARTAMENTO(dnum)'], cols: ['cpf (PK)', 'nome', 'dno (FK)'] },
    ],
    ddl: `CREATE TABLE FUNCIONARIO (\n  cpf TEXT PRIMARY KEY,\n  nome TEXT NOT NULL,\n  dno INTEGER NOT NULL REFERENCES DEPARTAMENTO(dnum)\n);`,
  },
  {
    id: 'n_m',
    label: '4 · Relacionamento N:M',
    regra: 'Passo 5 (Elmasri 9.1): Crie uma nova tabela associativa com as PKs das duas entidades como FKs + atributos próprios do relacionamento.',
    erSummary: 'FUNCIONARIO (N) —〈trabalha_em [horas]〉— (M) PROJETO.',
    tables: [
      { name: 'TRABALHA_EM', pk: '(fcpf, pnum)', fks: ['fcpf -> FUNCIONARIO', 'pnum -> PROJETO'], cols: ['fcpf (PK, FK)', 'pnum (PK, FK)', 'horas'] },
    ],
    ddl: `CREATE TABLE TRABALHA_EM (\n  fcpf TEXT NOT NULL REFERENCES FUNCIONARIO(cpf),\n  pnum INTEGER NOT NULL REFERENCES PROJETO(pnum),\n  horas REAL NOT NULL,\n  PRIMARY KEY (fcpf, pnum)\n);`,
  },
  {
    id: 'eer',
    label: '5 · Especialização EER',
    regra: 'Passo 8A/8C (Elmasri 9.2): Crie superclasse VEICULO(id, placa) e subclasses CARRO(id PK/FK, portas) + CAMINHAO(id PK/FK, eixos) para disjunta/parcial.',
    erSummary: 'Superclasse VEICULO {d} -> Subclasses CARRO e CAMINHAO.',
    tables: [
      { name: 'VEICULO', pk: 'id', fks: [], cols: ['id (PK)', 'placa', 'tipo'] },
      { name: 'CARRO', pk: 'veiculo_id', fks: ['veiculo_id -> VEICULO(id)'], cols: ['veiculo_id (PK, FK)', 'num_portas'] },
      { name: 'CAMINHAO', pk: 'veiculo_id', fks: ['veiculo_id -> VEICULO(id)'], cols: ['veiculo_id (PK, FK)', 'eixos'] },
    ],
    ddl: `CREATE TABLE CARRO (\n  veiculo_id INTEGER PRIMARY KEY REFERENCES VEICULO(id) ON DELETE CASCADE,\n  num_portas INTEGER NOT NULL\n);`,
  },
] as const;

// ---------- Tab 2: Álgebra Relacional Rastreio ----------
const ALGEBRA_TRACES = [
  {
    id: 'sel-proj',
    title: 'π_{nome, salario}(σ_{dno = 5 ∧ salario >= 3500}(FUNCIONARIO))',
    sqlEquiv: 'SELECT nome, salario FROM FUNCIONARIO WHERE dno = 5 AND salario >= 3500;',
    steps: [
      {
        op: 'Relação Base: FUNCIONARIO (6 tuplas)',
        cols: ['cpf', 'nome', 'salario', 'dno'],
        rows: [
          ['888..', 'Jorge', '5500', '1'],
          ['333..', 'Fernando', '4000', '5'],
          ['123..', 'Joao', '3000', '5'],
          ['666..', 'Ronaldo', '3800', '5'],
          ['987..', 'Jennifer', '4300', '4'],
          ['999..', 'Alice', '2500', '4'],
        ],
        note: 'Entrada completa da tabela FUNCIONARIO antes da seleção σ.',
      },
      {
        op: '1º Passo: σ_{dno = 5 ∧ salario >= 3500}(FUNCIONARIO)',
        cols: ['cpf', 'nome', 'salario', 'dno'],
        rows: [
          ['333..', 'Fernando', '4000', '5'],
          ['666..', 'Ronaldo', '3800', '5'],
        ],
        note: 'Seleção σ filtra linhas (tuplas) preservando todas as colunas.',
      },
      {
        op: '2º Passo: π_{nome, salario}(...)',
        cols: ['nome', 'salario'],
        rows: [
          ['Fernando', '4000'],
          ['Ronaldo', '3800'],
        ],
        note: 'Projeção π escolhe apenas as colunas solicitadas e elimina duplicatas (semântica de conjunto).',
      },
    ],
  },
  {
    id: 'join-dep',
    title: 'π_{nome, dnome}(FUNCIONARIO ⋈_{dno=dnum} σ_{dnome="Pesquisa"}(DEPARTAMENTO))',
    sqlEquiv: 'SELECT f.nome, d.dnome FROM FUNCIONARIO f JOIN DEPARTAMENTO d ON f.dno = d.dnum WHERE d.dnome = "Pesquisa";',
    steps: [
      {
        op: '1º Passo: σ_{dnome="Pesquisa"}(DEPARTAMENTO)',
        cols: ['dnum', 'dnome'],
        rows: [['5', 'Pesquisa']],
        note: 'Heurística de otimização (Elmasri 19.7): aplicar σ antes da junção reduz cardinalidade intermediária.',
      },
      {
        op: '2º Passo: FUNCIONARIO ⋈_{dno=dnum} Pesquisa',
        cols: ['nome', 'dno', 'dnum', 'dnome'],
        rows: [
          ['Fernando', '5', '5', 'Pesquisa'],
          ['Joao', '5', '5', 'Pesquisa'],
          ['Ronaldo', '5', '5', 'Pesquisa'],
        ],
        note: 'Equijunção combina apenas tuplas cuja FK dno casa com PK dnum = 5.',
      },
      {
        op: '3º Passo: π_{nome, dnome}(...)',
        cols: ['nome', 'dnome'],
        rows: [
          ['Fernando', 'Pesquisa'],
          ['Joao', 'Pesquisa'],
          ['Ronaldo', 'Pesquisa'],
        ],
        note: 'Resultado final com os nomes dos lotados em Pesquisa.',
      },
    ],
  },
] as const;

type FkPolicy = 'RESTRICT' | 'CASCADE' | 'SET NULL';

export function BdLabSandboxesView({ cheatsheet, onOpenInPlayground }: BdLabSandboxesViewProps) {
  const [tab, setTab] = useState<BdLabTab>('er_map');
  const [csTab, setCsTab] = useState(0);

  // Tab 1 state
  const [patternId, setPatternId] = useState<string>('n_m');
  const activePattern = ER_PATTERNS.find((p) => p.id === patternId) ?? ER_PATTERNS[0];

  // Tab 2 state
  const [algIdx, setAlgIdx] = useState(0);
  const [algStepIdx, setAlgStepIdx] = useState(0);
  const activeAlg = ALGEBRA_TRACES[algIdx] ?? ALGEBRA_TRACES[0];
  const activeAlgStep = activeAlg.steps[Math.min(algStepIdx, activeAlg.steps.length - 1)];

  // Tab 3 state (Referential Integrity Simulator)
  const [policy, setPolicy] = useState<FkPolicy>('RESTRICT');
  const [depts, setDepts] = useState<Array<{ dnum: number; dnome: string }>>([
    { dnum: 1, dnome: 'Sede' },
    { dnum: 4, dnome: 'Administracao' },
    { dnum: 5, dnome: 'Pesquisa' },
  ]);
  const [funcs, setFuncs] = useState<Array<{ id: number; nome: string; dno: number | null }>>([
    { id: 101, nome: 'Jorge Brito', dno: 1 },
    { id: 102, nome: 'Fernando Wong', dno: 5 },
    { id: 103, nome: 'Joao Silva', dno: 5 },
    { id: 104, nome: 'Jennifer Souza', dno: 4 },
  ]);
  const [intLog, setIntLog] = useState<{ ok: boolean; msg: string }>({
    ok: true,
    msg: 'Escolha uma política FK e tente excluir um departamento pai em DEPARTAMENTO.',
  });

  const handleDeleteDept = (dnum: number) => {
    const children = funcs.filter((f) => f.dno === dnum);
    if (children.length > 0 && policy === 'RESTRICT') {
      setIntLog({
        ok: false,
        msg: `BLOQUEADO (RESTRICT): Existem ${children.length} funcionário(s) com dno=${dnum} em FUNCIONARIO. Violação de integridade referencial!`,
      });
      return;
    }
    setDepts((prev) => prev.filter((d) => d.dnum !== dnum));
    if (policy === 'CASCADE') {
      setFuncs((prev) => prev.filter((f) => f.dno !== dnum));
      setIntLog({
        ok: true,
        msg: `CASCADE aplicado: Departamento ${dnum} removido e ${children.length} filho(s) removidos em cascata.`,
      });
    } else if (policy === 'SET NULL') {
      setFuncs((prev) => prev.map((f) => (f.dno === dnum ? { ...f, dno: null } : f)));
      setIntLog({
        ok: true,
        msg: `SET NULL aplicado: Departamento ${dnum} removido e ${children.length} FK(s) ajustada(s) para NULL.`,
      });
    } else {
      setIntLog({ ok: true, msg: `Departamento ${dnum} removido (não possuía filhos).` });
    }
  };

  const handleResetIntegrity = () => {
    setDepts([
      { dnum: 1, dnome: 'Sede' },
      { dnum: 4, dnome: 'Administracao' },
      { dnum: 5, dnome: 'Pesquisa' },
    ]);
    setFuncs([
      { id: 101, nome: 'Jorge Brito', dno: 1 },
      { id: 102, nome: 'Fernando Wong', dno: 5 },
      { id: 103, nome: 'Joao Silva', dno: 5 },
      { id: 104, nome: 'Jennifer Souza', dno: 4 },
    ]);
    setIntLog({ ok: true, msg: 'Tabelas DEPARTAMENTO e FUNCIONARIO restauradas.' });
  };

  const activeCsPanel = cheatsheet[csTab] ?? cheatsheet[0];

  const tabs: { id: BdLabTab; label: string }[] = [
    { id: 'er_map', label: '1 · ER → Relacional' },
    { id: 'algebra', label: '2 · Álgebra Relacional' },
    { id: 'integridade', label: '3 · Integridade Referencial' },
    { id: 'cheatsheet', label: `4 · Cheat Sheet SQL (${cheatsheet.length} Abas)` },
  ];

  const referencedDnums = useMemo(() => new Set(funcs.map((f) => f.dno).filter((x) => x !== null)), [funcs]);

  return (
    <div className="space-y-8 min-w-0">
      <div>
        <p className="text-xs font-medium text-cyan-700 dark:text-cyan-400">
          Laboratório MPIBD · Modelagem Conceitual, Álgebra e Integridade
        </p>
        <h1 className="mt-1.5 text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
          Laboratório Interativo de Banco de Dados
        </h1>
        <p className="mt-2 max-w-2xl text-sm sm:text-base text-slate-600 dark:text-slate-400">
          Simule mapeamento ER/EER para tabelas DDL, acompanhe operadores de Álgebra Relacional e teste
          políticas de integridade referencial.
        </p>
      </div>

      {/* Tabs */}
      <div className="flex flex-wrap gap-2 border-b border-slate-200 pb-3 dark:border-slate-800">
        {tabs.map((t) => (
          <button
            key={t.id}
            type="button"
            onClick={() => setTab(t.id)}
            className={`rounded-lg px-3.5 py-2 text-xs font-semibold transition-colors whitespace-nowrap shrink-0 ${
              tab === t.id
                ? 'bg-cyan-700 text-white dark:bg-cyan-600'
                : 'border border-slate-200 bg-white text-slate-600 hover:bg-slate-50 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300'
            }`}
          >
            {t.label}
          </button>
        ))}
      </div>

      {/* TAB 1: ER -> RELACIONAL */}
      {tab === 'er_map' && (
        <div className="space-y-6 min-w-0">
          <div className="flex flex-wrap gap-2">
            {ER_PATTERNS.map((p) => (
              <button
                key={p.id}
                type="button"
                onClick={() => setPatternId(p.id)}
                className={`rounded-lg px-3 py-1.5 text-xs font-semibold whitespace-nowrap ${
                  patternId === p.id
                    ? 'bg-cyan-700 text-white'
                    : 'border border-slate-200 bg-white text-slate-700 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300'
                }`}
              >
                {p.label}
              </button>
            ))}
          </div>

          <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
            <div className="lg:col-span-5 min-w-0 rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422] space-y-4">
              <div className="flex items-center gap-2 text-sm font-bold text-slate-900 dark:text-slate-100">
                <GitMerge className="h-4 w-4 text-cyan-600 dark:text-cyan-400" />
                Regra de Mapeamento
              </div>
              <div className="rounded-xl border border-cyan-500/30 bg-cyan-50/70 p-3.5 text-xs font-medium text-cyan-900 dark:bg-cyan-950/30 dark:text-cyan-200">
                {activePattern.erSummary}
              </div>
              <p className="text-sm leading-relaxed text-slate-600 dark:text-slate-300">
                {activePattern.regra}
              </p>

              <div className="space-y-2.5 pt-2">
                {activePattern.tables.map((t) => (
                  <div
                    key={t.name}
                    className="rounded-xl border border-slate-200 bg-slate-50 p-3 font-mono text-xs dark:border-slate-800 dark:bg-[#090D16]"
                  >
                    <div className="font-bold text-cyan-700 dark:text-cyan-300">{t.name}</div>
                    <div className="mt-1 flex flex-wrap gap-1.5">
                      {t.cols.map((c) => (
                        <span
                          key={c}
                          className="rounded bg-white px-2 py-0.5 text-[11px] text-slate-700 border border-slate-200 dark:bg-slate-900 dark:border-slate-700 dark:text-slate-300"
                        >
                          {c}
                        </span>
                      ))}
                    </div>
                  </div>
                ))}
              </div>
            </div>

            <div className="lg:col-span-7 min-w-0">
              <CodeBlock
                code={activePattern.ddl}
                filename={`mapeamento_${activePattern.id}.sql`}
                onOpenPlayground={onOpenInPlayground}
              />
            </div>
          </div>
        </div>
      )}

      {/* TAB 2: ÁLGEBRA RELACIONAL */}
      {tab === 'algebra' && (
        <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422] space-y-5 min-w-0">
          <div className="flex flex-wrap gap-2">
            {ALGEBRA_TRACES.map((alg, i) => (
              <button
                key={alg.id}
                type="button"
                onClick={() => {
                  setAlgIdx(i);
                  setAlgStepIdx(0);
                }}
                className={`rounded-lg px-3 py-1.5 text-xs font-mono font-semibold ${
                  algIdx === i
                    ? 'bg-cyan-700 text-white'
                    : 'border border-slate-200 text-slate-700 dark:border-slate-700 dark:text-slate-300'
                }`}
              >
                Consulta {i + 1}
              </button>
            ))}
          </div>

          <div className="rounded-xl bg-[#080C15] p-3.5 font-mono text-xs text-cyan-300 overflow-x-auto">
            {activeAlg.title}
          </div>

          <div className="flex flex-wrap items-center justify-between gap-2">
            <span className="inline-flex items-center gap-1.5 text-xs font-bold text-slate-800 dark:text-slate-100">
              <Layers className="h-4 w-4 text-cyan-600 dark:text-cyan-400" />
              {activeAlgStep.op}
            </span>
            <div className="flex gap-2">
              <button
                type="button"
                onClick={() => setAlgStepIdx(0)}
                className="rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-semibold text-slate-700 dark:border-slate-700 dark:text-slate-200"
              >
                Reiniciar
              </button>
              <button
                type="button"
                disabled={algStepIdx >= activeAlg.steps.length - 1}
                onClick={() => setAlgStepIdx((s) => Math.min(activeAlg.steps.length - 1, s + 1))}
                className="inline-flex items-center gap-1 rounded-lg bg-cyan-700 px-3.5 py-1.5 text-xs font-semibold text-white disabled:opacity-40"
              >
                <StepForward className="h-3.5 w-3.5" /> Passo ({algStepIdx + 1}/{activeAlg.steps.length})
              </button>
            </div>
          </div>

          <p className="text-xs text-slate-600 dark:text-slate-400">{activeAlgStep.note}</p>

          <div className="overflow-x-auto rounded-lg border border-slate-200 dark:border-slate-800">
            <table className="min-w-full border-collapse text-left font-mono text-xs">
              <thead>
                <tr className="bg-slate-100 dark:bg-[#101727] text-cyan-700 dark:text-cyan-300">
                  {activeAlgStep.cols.map((c) => (
                    <th key={c} className="px-3 py-2 border-b border-slate-200 dark:border-slate-800">
                      {c}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {activeAlgStep.rows.map((r, ri) => (
                  <tr key={ri} className="border-b border-slate-100 dark:border-slate-800">
                    {r.map((cell, ci) => (
                      <td key={ci} className="px-3 py-1.5 text-slate-800 dark:text-slate-200">
                        {cell}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <CodeBlock code={activeAlg.sqlEquiv} filename="equivalente.sql" onOpenPlayground={onOpenInPlayground} />
        </div>
      )}

      {/* TAB 3: INTEGRIDADE REFERENCIAL */}
      {tab === 'integridade' && (
        <div className="space-y-5 min-w-0">
          <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422] space-y-4">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div className="flex flex-wrap items-center gap-2">
                <span className="inline-flex items-center gap-1.5 text-xs font-bold text-slate-800 dark:text-slate-100">
                  <ShieldAlert className="h-4 w-4 text-cyan-600 dark:text-cyan-400" />
                  Política ON DELETE:
                </span>
                {(['RESTRICT', 'CASCADE', 'SET NULL'] as const).map((p) => (
                  <button
                    key={p}
                    type="button"
                    onClick={() => setPolicy(p)}
                    className={`rounded-lg px-3 py-1.5 font-mono text-xs font-semibold ${
                      policy === p
                        ? 'bg-cyan-700 text-white'
                        : 'border border-slate-200 text-slate-700 dark:border-slate-700 dark:text-slate-300'
                    }`}
                  >
                    {p}
                  </button>
                ))}
              </div>
              <button
                type="button"
                onClick={handleResetIntegrity}
                className="rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-semibold text-slate-700 dark:border-slate-700 dark:text-slate-200"
              >
                Restaurar Tuplas
              </button>
            </div>

            <div
              className={`flex items-start gap-2 rounded-xl border p-3 text-xs ${
                intLog.ok
                  ? 'border-emerald-300 bg-emerald-50 text-emerald-900 dark:border-emerald-800 dark:bg-emerald-950/30 dark:text-emerald-200'
                  : 'border-rose-300 bg-rose-50 text-rose-900 dark:border-rose-800 dark:bg-rose-950/40 dark:text-rose-200'
              }`}
            >
              {intLog.ok ? <CheckCircle2 className="h-4 w-4 shrink-0" /> : <AlertTriangle className="h-4 w-4 shrink-0" />}
              <span>{intLog.msg}</span>
            </div>

            <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
              <div className="rounded-xl border border-slate-200 p-4 dark:border-slate-800 min-w-0">
                <p className="font-mono text-xs font-bold text-cyan-700 dark:text-cyan-300 mb-2">
                  PAI: DEPARTAMENTO (dnum PK)
                </p>
                <div className="space-y-2">
                  {depts.map((d) => (
                    <div
                      key={d.dnum}
                      className="flex items-center justify-between rounded-lg bg-slate-50 px-3 py-2 text-xs dark:bg-[#090D16]"
                    >
                      <span className="font-mono text-slate-800 dark:text-slate-200">
                        dnum={d.dnum} · {d.dnome}{' '}
                        {referencedDnums.has(d.dnum) && (
                          <span className="text-[10px] text-amber-600 dark:text-amber-400">(referenciado)</span>
                        )}
                      </span>
                      <button
                        type="button"
                        onClick={() => handleDeleteDept(d.dnum)}
                        className="rounded bg-rose-600 px-2 py-1 text-[11px] font-semibold text-white hover:bg-rose-500"
                      >
                        DELETE
                      </button>
                    </div>
                  ))}
                </div>
              </div>

              <div className="rounded-xl border border-slate-200 p-4 dark:border-slate-800 min-w-0">
                <p className="font-mono text-xs font-bold text-indigo-700 dark:text-indigo-300 mb-2">
                  FILHA: FUNCIONARIO (dno FK → DEPARTAMENTO)
                </p>
                <div className="space-y-2">
                  {funcs.map((f) => (
                    <div
                      key={f.id}
                      className="flex items-center justify-between rounded-lg bg-slate-50 px-3 py-2 font-mono text-xs dark:bg-[#090D16]"
                    >
                      <span className="text-slate-800 dark:text-slate-200">{f.nome}</span>
                      <span
                        className={`rounded px-2 py-0.5 text-[11px] font-bold ${
                          f.dno === null
                            ? 'bg-slate-200 text-slate-600 dark:bg-slate-800 dark:text-slate-400'
                            : 'bg-cyan-100 text-cyan-800 dark:bg-cyan-950/60 dark:text-cyan-300'
                        }`}
                      >
                        dno = {f.dno === null ? 'NULL' : f.dno}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* TAB 4: CHEAT SHEET MPIBD */}
      {tab === 'cheatsheet' && activeCsPanel && (
        <div className="space-y-6 min-w-0">
          <div className="flex flex-wrap gap-2">
            {cheatsheet.map((panel, i) => (
              <button
                key={panel.id}
                type="button"
                onClick={() => setCsTab(i)}
                className={`rounded-lg border px-3.5 py-2 text-xs font-semibold transition-colors whitespace-nowrap shrink-0 ${
                  csTab === i
                    ? 'border-cyan-600 bg-cyan-50 text-cyan-800 dark:border-cyan-500 dark:bg-cyan-950/60 dark:text-cyan-300'
                    : 'border-slate-200 bg-white text-slate-600 hover:bg-slate-50 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-400'
                }`}
              >
                {panel.tabLabel}
              </button>
            ))}
          </div>

          <h2 className="text-xl font-bold text-slate-900 dark:text-slate-50 flex items-center gap-2">
            <Database className="h-5 w-5 text-cyan-600 dark:text-cyan-400" />
            {activeCsPanel.title}
          </h2>

          <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
            {activeCsPanel.cards.map((card, idx) => (
              <article
                key={idx}
                className="flex flex-col justify-between space-y-4 rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422] min-w-0 overflow-hidden"
              >
                <div className="space-y-3 min-w-0">
                  {card.badge && (
                    <p className="text-xs font-semibold text-cyan-600 dark:text-cyan-400">
                      {card.badge}
                    </p>
                  )}
                  <h3 className="text-base font-bold text-slate-900 dark:text-slate-50">{card.title}</h3>
                  <p className="text-sm leading-relaxed text-slate-600 dark:text-slate-300">{card.summary}</p>
                  {card.items && card.items.length > 0 && (
                    <ul className="space-y-1.5 border-t border-slate-200 pt-3 text-xs leading-relaxed text-slate-700 dark:border-slate-800 dark:text-slate-300">
                      {card.items.map((it, ii) => (
                        <li key={ii} className="flex items-start gap-2">
                          <span className="font-mono text-cyan-600 dark:text-cyan-400">·</span>
                          <span>{it}</span>
                        </li>
                      ))}
                    </ul>
                  )}
                </div>
                {card.code && (
                  <CodeBlock
                    code={card.code}
                    filename="consulta.sql"
                    onOpenPlayground={onOpenInPlayground}
                  />
                )}
              </article>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
