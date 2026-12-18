import { useEffect, useState } from 'react';
import { ChevronDown, ChevronUp, Database, Play, RotateCcw, Table2 } from 'lucide-react';
import { SQL_DATABASES, runSqlScript, type SqlDatabaseSeed, type SqlRunResult } from '../../utils/sqlRunner';

interface SqlPlaygroundViewProps {
  initialSql?: string;
}

export function SqlPlaygroundView({ initialSql }: SqlPlaygroundViewProps) {
  const [selectedDbId, setSelectedDbId] = useState<SqlDatabaseSeed['id']>('empresa');
  const activeDb = SQL_DATABASES.find((d) => d.id === selectedDbId) ?? SQL_DATABASES[0];

  const [sql, setSql] = useState(initialSql || activeDb.presets[0].sql);
  const [showSchema, setShowSchema] = useState(true);
  const [running, setRunning] = useState(false);
  const [result, setResult] = useState<SqlRunResult | null>(null);

  const execute = async (query: string, seedSql: string) => {
    setRunning(true);
    const res = await runSqlScript(query, seedSql);
    setResult(res);
    setRunning(false);
  };

  useEffect(() => {
    if (initialSql) {
      setSql(initialSql);
      void execute(initialSql, activeDb.seedSql);
    } else {
      void execute(activeDb.presets[0].sql, activeDb.seedSql);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [initialSql]);

  const handleSelectDb = (dbId: SqlDatabaseSeed['id']) => {
    const nextDb = SQL_DATABASES.find((d) => d.id === dbId) ?? SQL_DATABASES[0];
    setSelectedDbId(dbId);
    const nextSql = nextDb.presets[0].sql;
    setSql(nextSql);
    void execute(nextSql, nextDb.seedSql);
  };

  const handleReset = () => {
    const nextSql = activeDb.presets[0].sql;
    setSql(nextSql);
    void execute(nextSql, activeDb.seedSql);
  };

  return (
    <div className="space-y-6 min-w-0">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <p className="text-xs font-medium text-cyan-700 dark:text-cyan-400">
            SQLite WASM (sql.js) Local no Navegador · FK Ativas (<code>PRAGMA foreign_keys = ON</code>)
          </p>
          <h1 className="mt-1.5 text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
            Playground SQL Interativo
          </h1>
          <p className="mt-2 max-w-2xl text-sm sm:text-base text-slate-600 dark:text-slate-400">
            Execute DDL, DML, <code>JOIN</code>s, agregações e subconsultas reais diretamente sobre bases
            acadêmicas pré-carregadas sem servidor externo.
          </p>
        </div>

        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={handleReset}
            className="inline-flex min-h-[40px] items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3.5 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200 whitespace-nowrap"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            Resetar Banco
          </button>
          <button
            type="button"
            disabled={running}
            onClick={() => void execute(sql, activeDb.seedSql)}
            className="inline-flex min-h-[40px] items-center gap-1.5 rounded-lg bg-cyan-700 px-5 py-2 text-xs font-semibold text-white hover:bg-cyan-600 disabled:opacity-50 dark:bg-cyan-600 whitespace-nowrap"
          >
            <Play className="h-3.5 w-3.5" />
            {running ? 'Executando...' : 'Executar SQL'}
          </button>
        </div>
      </div>

      {/* Base selector & Schema drawer */}
      <div className="rounded-2xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422] space-y-3 min-w-0">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="flex flex-wrap items-center gap-2">
            <span className="inline-flex items-center gap-1.5 text-xs font-semibold text-slate-700 dark:text-slate-300">
              <Database className="h-3.5 w-3.5 text-cyan-600 dark:text-cyan-400" />
              Base de dados:
            </span>
            {SQL_DATABASES.map((d) => (
              <button
                key={d.id}
                type="button"
                onClick={() => handleSelectDb(d.id)}
                className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-colors whitespace-nowrap ${
                  selectedDbId === d.id
                    ? 'bg-cyan-700 text-white dark:bg-cyan-600'
                    : 'border border-slate-200 bg-slate-50 text-slate-700 hover:bg-slate-100 dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-300'
                }`}
              >
                {d.name}
              </button>
            ))}
          </div>

          <button
            type="button"
            onClick={() => setShowSchema((s) => !s)}
            className="inline-flex items-center gap-1 text-xs font-semibold text-cyan-700 dark:text-cyan-400"
          >
            {showSchema ? <ChevronUp className="h-3.5 w-3.5" /> : <ChevronDown className="h-3.5 w-3.5" />}
            {showSchema ? 'Ocultar esquema' : 'Ver tabelas'}
          </button>
        </div>

        {showSchema && (
          <div className="grid grid-cols-1 gap-2 sm:grid-cols-2">
            {activeDb.schemaSummary.map((tbl) => (
              <div
                key={tbl.table}
                className="rounded-lg border border-slate-200 bg-slate-50 px-3 py-2 font-mono text-[11px] dark:border-slate-800 dark:bg-[#090D16] min-w-0"
              >
                <span className="font-bold text-cyan-700 dark:text-cyan-300">{tbl.table}</span>
                <span className="text-slate-500 dark:text-slate-400"> ({tbl.columns})</span>
              </div>
            ))}
          </div>
        )}

        <div className="flex flex-wrap gap-2 pt-1">
          {activeDb.presets.map((p) => (
            <button
              key={p.id}
              type="button"
              onClick={() => {
                setSql(p.sql);
                void execute(p.sql, activeDb.seedSql);
              }}
              className="rounded-lg border border-slate-200 bg-slate-50 px-3 py-1.5 text-xs font-medium text-slate-700 hover:border-cyan-400 hover:text-cyan-800 dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-300 dark:hover:border-cyan-600 dark:hover:text-cyan-300 whitespace-nowrap"
            >
              {p.title}
            </button>
          ))}
        </div>
      </div>

      {/* Editor + Output Tables */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 items-start">
        <div className="lg:col-span-6 min-w-0 overflow-hidden rounded-2xl border border-slate-800 bg-[#080C15]">
          <div className="flex items-center justify-between border-b border-slate-800 bg-[#101727] px-4 py-2.5 text-xs text-slate-400">
            <span className="font-mono">consulta.sql · {activeDb.name}</span>
            <span className="font-mono text-[11px]">Ctrl+Enter para rodar</span>
          </div>
          <textarea
            aria-label="Editor de consultas SQL"
            rows={14}
            spellCheck={false}
            value={sql}
            onChange={(e) => setSql(e.target.value)}
            onKeyDown={(e) => {
              if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
                e.preventDefault();
                void execute(sql, activeDb.seedSql);
              }
            }}
            className="w-full resize-y bg-[#080C15] p-4 font-mono text-xs sm:text-[13px] leading-relaxed text-slate-100 focus:outline-none"
          />
        </div>

        <div className="lg:col-span-6 min-w-0 space-y-4">
          <div className="rounded-2xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422] min-w-0">
            <div className="flex items-center justify-between border-b border-slate-200 pb-2.5 dark:border-slate-800">
              <div className="flex items-center gap-2 text-xs font-semibold text-slate-900 dark:text-slate-100">
                <Table2 className="h-4 w-4 text-cyan-600 dark:text-cyan-400" />
                <span>Resultado da Execução</span>
              </div>
              {result && (
                <span className="font-mono text-[11px] tabular-nums text-slate-500 dark:text-slate-400">
                  {result.ok ? 'OK' : 'Erro'} · {result.durationMs}ms
                </span>
              )}
            </div>

            {result?.error && (
              <div className="mt-3 rounded-lg border border-rose-300 bg-rose-50 p-3 font-mono text-xs text-rose-800 dark:border-rose-800 dark:bg-rose-950/50 dark:text-rose-200">
                {result.error}
              </div>
            )}

            {result?.ok && (
              <p className="mt-3 text-xs font-medium text-emerald-700 dark:text-emerald-400">
                {result.message}
              </p>
            )}

            {result?.tables.map((tbl, idx) => (
              <div key={idx} className="mt-3 overflow-x-auto rounded-lg border border-slate-200 dark:border-slate-800">
                <table className="min-w-full border-collapse text-left font-mono text-xs">
                  <thead>
                    <tr className="bg-slate-100 text-slate-700 dark:bg-[#101727] dark:text-cyan-300">
                      {tbl.columns.map((col, ci) => (
                        <th key={ci} className="border-b border-slate-200 px-3 py-2 font-semibold dark:border-slate-800 whitespace-nowrap">
                          {col}
                        </th>
                      ))}
                    </tr>
                  </thead>
                  <tbody>
                    {tbl.values.length === 0 ? (
                      <tr>
                        <td
                          colSpan={tbl.columns.length}
                          className="px-3 py-3 text-center text-slate-500 dark:text-slate-400"
                        >
                          (0 linhas)
                        </td>
                      </tr>
                    ) : (
                      tbl.values.map((row, ri) => (
                        <tr
                          key={ri}
                          className="border-b border-slate-100 last:border-0 odd:bg-white even:bg-slate-50/70 dark:border-slate-800/80 dark:odd:bg-[#090D16] dark:even:bg-[#0D1320]"
                        >
                          {row.map((cell, ci) => (
                            <td
                              key={ci}
                              className="px-3 py-1.5 text-slate-800 dark:text-slate-200 whitespace-nowrap"
                            >
                              {cell === null ? (
                                <span className="italic text-slate-400">NULL</span>
                              ) : (
                                String(cell)
                              )}
                            </td>
                          ))}
                        </tr>
                      ))
                    )}
                  </tbody>
                </table>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
