import { useEffect, useMemo, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import { FileText, Maximize2, Play, RotateCcw, Sigma, Terminal, X } from 'lucide-react';
import { C_PLAYGROUND_PRESETS, runCCode, type CRunResult } from '../../utils/cRunner';
import { JAVA_PLAYGROUND_PRESETS, runJavaCode } from '../../utils/javaRunner';
import { SQL_DATABASES, runSqlScript, type SqlRunResult } from '../../utils/sqlRunner';
import {
  STATS_PLAYGROUND_PRESETS,
  computeDescriptiveStats,
  normalCdf,
  parseNumericList,
} from '../../utils/statsEngine';
import type { SubjectMeta } from '../../types/subjects';

interface PlaygroundDrawerProps {
  open: boolean;
  initialCode?: string;
  language?: SubjectMeta['language'];
  onClose: () => void;
  onOpenFullPlayground: (code: string) => void;
}

/**
 * Slide-over quick Playground drawer so students can test C or SQL snippets from lessons,
 * questions, or simulados without leaving their current study flow.
 */
function pickSqlSeed(query: string): { label: string; seed: string } {
  const lower = query.toLowerCase();
  if (/\bcreate\s+table\b/.test(lower)) {
    return { label: 'Sessão DDL Limpa', seed: '' };
  }
  if (/\b(aluno|livro|emprestimo)\b/.test(lower)) {
    return { label: 'Base Biblioteca', seed: SQL_DATABASES[1].seedSql };
  }
  if (/\b(cliente|produto|pedido|item_pedido)\b/.test(lower)) {
    return { label: 'Base Loja & Estoque', seed: SQL_DATABASES[2].seedSql };
  }
  return { label: 'Base Empresa Elmasri', seed: SQL_DATABASES[0].seedSql };
}

export function PlaygroundDrawer({
  open,
  initialCode,
  language = 'c',
  onClose,
  onOpenFullPlayground,
}: PlaygroundDrawerProps) {
  const isSql = language === 'sql';
  const isJava = language === 'java';
  const isMath = language === 'math';
  const [code, setCode] = useState(
    initialCode ||
      (isSql
        ? SQL_DATABASES[0].presets[0].sql
        : isJava
          ? JAVA_PLAYGROUND_PRESETS[0].code
          : isMath
            ? STATS_PLAYGROUND_PRESETS[0].dataText
            : C_PLAYGROUND_PRESETS[0].code),
  );
  const [mathDataText, setMathDataText] = useState(STATS_PLAYGROUND_PRESETS[0].dataText);
  const [normZInput, setNormZInput] = useState('1.96');
  const [stdin, setStdin] = useState('');
  const [result, setResult] = useState<CRunResult | null>(null);
  const [sqlResult, setSqlResult] = useState<SqlRunResult | null>(null);
  const activeSqlContext = pickSqlSeed(code);
  const mathStats = useMemo(
    () => (isMath ? computeDescriptiveStats(parseNumericList(mathDataText)) : null),
    [isMath, mathDataText],
  );
  const normZVal = Number(normZInput.replace(',', '.'));
  const normZValid = Number.isFinite(normZVal);

  useEffect(() => {
    if (!open) return;
    if (isMath) {
      const parsedFromInitial = initialCode ? parseNumericList(initialCode) : [];
      if (parsedFromInitial.length >= 2 && initialCode && !initialCode.includes('Dados:')) {
        setMathDataText(initialCode);
      } else {
        setMathDataText(STATS_PLAYGROUND_PRESETS[0].dataText);
      }
      setCode(initialCode || '');
      setResult(null);
      setSqlResult(null);
      return;
    }
    if (isSql) {
      const nextSql = initialCode || SQL_DATABASES[0].presets[0].sql;
      setCode(nextSql);
      setResult(null);
      void runSqlScript(nextSql, pickSqlSeed(nextSql).seed).then(setSqlResult);
      return;
    }
    if (isJava) {
      const nextJava = initialCode || JAVA_PLAYGROUND_PRESETS[0].code;
      const nextStdin = initialCode ? '' : JAVA_PLAYGROUND_PRESETS[0].stdin;
      setCode(nextJava);
      setStdin(nextStdin);
      setSqlResult(null);
      const jr = runJavaCode(nextJava, nextStdin);
      setResult({ ...jr, virtualFiles: {} });
      return;
    }
    const nextCode = initialCode || C_PLAYGROUND_PRESETS[0].code;
    const nextStdin = initialCode ? '' : C_PLAYGROUND_PRESETS[0].stdin;
    setCode(nextCode);
    setStdin(nextStdin);
    setSqlResult(null);
    setResult(runCCode(nextCode, nextStdin));
  }, [open, initialCode, isSql, isJava, isMath]);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [open, onClose]);

  const virtualFiles = Object.entries(result?.virtualFiles ?? {});

  return (
    <AnimatePresence>
      {open && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label={isSql ? 'Playground SQL Rápido' : isJava ? 'Playground Java Rápido' : 'Playground C Rápido'}
          className="fixed inset-0 z-50 flex justify-end bg-slate-950/70 backdrop-blur-xs"
          onClick={onClose}
        >
          <motion.div
            initial={{ x: '100%' }}
            animate={{ x: 0 }}
            exit={{ x: '100%' }}
            transition={{ type: 'spring', stiffness: 380, damping: 36 }}
            onClick={(e) => e.stopPropagation()}
            className="flex h-full w-full max-w-2xl flex-col border-l border-slate-200 bg-white shadow-2xl dark:border-slate-800 dark:bg-[#090D16]"
          >
            {/* Header */}
            <div className="flex items-center justify-between gap-3 border-b border-slate-200 px-5 py-4 dark:border-slate-800">
              <div>
                <p className="text-[11px] font-semibold uppercase tracking-wider text-blue-600 dark:text-blue-400">
                  Execução Rápida no Contexto
                </p>
                <h2 className="text-base font-bold text-slate-900 dark:text-slate-50">
                  {isSql
                    ? 'Playground SQL Integrado'
                    : isJava
                      ? 'Playground Java Integrado'
                      : isMath
                        ? 'Calculadora Estatística Rápida'
                        : 'Playground C Integrado'}
                </h2>
              </div>

              <div className="flex items-center gap-2">
                <button
                  type="button"
                  onClick={() => {
                    onClose();
                    onOpenFullPlayground(code);
                  }}
                  className="inline-flex min-h-[36px] items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-50 dark:border-slate-700 dark:bg-[#0E1422] dark:text-slate-200 dark:hover:bg-slate-800 whitespace-nowrap"
                >
                  <Maximize2 className="h-3.5 w-3.5" />
                  Tela cheia
                </button>
                <button
                  type="button"
                  onClick={onClose}
                  aria-label="Fechar Playground rápido"
                  className="inline-flex h-9 w-9 items-center justify-center rounded-lg border border-slate-200 text-slate-500 hover:bg-slate-100 hover:text-slate-900 dark:border-slate-800 dark:text-slate-400 dark:hover:bg-slate-800 dark:hover:text-slate-100"
                >
                  <X className="h-4 w-4" />
                </button>
              </div>
            </div>

            {/* Body */}
            <div className="thin-scroll flex-1 space-y-4 overflow-y-auto p-5">
              {isMath ? (
                <div className="space-y-4">
                  <div className="rounded-xl border border-slate-200 bg-slate-50 p-4 dark:border-slate-800 dark:bg-[#0E1422] space-y-3">
                    <div className="flex items-center justify-between">
                      <span className="flex items-center gap-2 text-xs font-semibold text-slate-800 dark:text-slate-200">
                        <Sigma className="h-4 w-4 text-fuchsia-500" />
                        Dados da amostra (CSV ou espaço)
                      </span>
                      <button
                        type="button"
                        onClick={() => setMathDataText(STATS_PLAYGROUND_PRESETS[0].dataText)}
                        className="text-[11px] font-semibold text-fuchsia-600 hover:underline dark:text-fuchsia-400"
                      >
                        Carregar exemplo
                      </button>
                    </div>
                    <textarea
                      aria-label="Dados numéricos para cálculo estatístico"
                      rows={3}
                      value={mathDataText}
                      onChange={(e) => setMathDataText(e.target.value)}
                      className="w-full rounded-lg border border-slate-200 bg-white p-2.5 font-mono text-xs text-slate-900 focus:border-fuchsia-500 focus:outline-none dark:border-slate-700 dark:bg-[#080C15] dark:text-slate-100"
                    />
                    {mathStats && (
                      <div className="grid grid-cols-2 gap-2.5 font-mono text-xs">
                        <div className="rounded-lg bg-white p-2.5 dark:bg-[#080C15]">
                          n={mathStats.n} · x̄=<strong>{mathStats.mean.toFixed(3)}</strong>
                        </div>
                        <div className="rounded-lg bg-white p-2.5 dark:bg-[#080C15]">
                          Md=<strong>{mathStats.median.toFixed(3)}</strong> · IQR={mathStats.iqr.toFixed(2)}
                        </div>
                        <div className="rounded-lg bg-white p-2.5 dark:bg-[#080C15]">
                          s=<strong>{mathStats.stdSample.toFixed(3)}</strong>
                        </div>
                        <div className="rounded-lg bg-white p-2.5 dark:bg-[#080C15]">
                          CV=<strong>{mathStats.cvPercent.toFixed(1)}%</strong>
                        </div>
                      </div>
                    )}
                  </div>

                  <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422] space-y-2">
                    <label className="block text-xs font-semibold text-slate-800 dark:text-slate-200">
                      Consulta rápida Tabela Normal Φ(z):
                    </label>
                    <input
                      type="text"
                      value={normZInput}
                      onChange={(e) => setNormZInput(e.target.value)}
                      className="w-full rounded-lg border border-slate-200 bg-slate-50 px-3 py-2 font-mono text-xs dark:border-slate-700 dark:bg-[#080C15]"
                    />
                    <p className="font-mono text-xs text-fuchsia-700 dark:text-fuchsia-300">
                      {normZValid
                        ? `Φ(${normZVal.toFixed(2)}) = ${normalCdf(normZVal).toFixed(4)} · Cauda sup. = ${(1 - normalCdf(normZVal)).toFixed(4)}`
                        : 'Informe um valor numérico para z.'}
                    </p>
                  </div>
                </div>
              ) : (
                <>
              <div className="overflow-hidden rounded-xl border border-slate-800 bg-[#080C15]">
                <div className="flex items-center justify-between border-b border-slate-800 bg-[#101727] px-4 py-2 text-xs text-slate-400">
                  <span className="font-mono">
                    {isSql ? 'consulta.sql' : isJava ? 'Main.java' : 'sandbox.c'}
                  </span>
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      onClick={() => {
                        const baseCode =
                          initialCode ||
                          (isSql
                            ? SQL_DATABASES[0].presets[0].sql
                            : isJava
                              ? JAVA_PLAYGROUND_PRESETS[0].code
                              : C_PLAYGROUND_PRESETS[0].code);
                        setCode(baseCode);
                        setStdin('');
                        if (isSql) {
                          void runSqlScript(baseCode, pickSqlSeed(baseCode).seed).then(setSqlResult);
                        } else if (isJava) {
                          setResult({ ...runJavaCode(baseCode, ''), virtualFiles: {} });
                        } else {
                          setResult(runCCode(baseCode, ''));
                        }
                      }}
                      className="inline-flex items-center gap-1 rounded px-2 py-1 text-[11px] font-semibold text-slate-300 hover:bg-slate-800"
                    >
                      <RotateCcw className="h-3 w-3" />
                      Resetar
                    </button>
                    <button
                      type="button"
                      onClick={() => {
                        if (isSql) {
                          void runSqlScript(code, activeSqlContext.seed).then(setSqlResult);
                        } else if (isJava) {
                          setResult({ ...runJavaCode(code, stdin), virtualFiles: {} });
                        } else {
                          setResult(runCCode(code, stdin));
                        }
                      }}
                      className="inline-flex items-center gap-1.5 rounded-md bg-blue-600 px-3 py-1 text-xs font-semibold text-white hover:bg-blue-500"
                    >
                      <Play className="h-3 w-3" />
                      Executar
                    </button>
                  </div>
                </div>
                <textarea
                  aria-label={isSql ? 'Editor rápido SQL' : isJava ? 'Editor rápido Java' : 'Editor rápido em linguagem C'}
                  rows={13}
                  spellCheck={false}
                  value={code}
                  onChange={(e) => setCode(e.target.value)}
                  className="w-full resize-y bg-[#080C15] p-4 font-mono text-xs leading-relaxed text-slate-100 focus:outline-none"
                />
              </div>

              {!isSql && (
                <div>
                  <label
                    htmlFor="drawer-stdin"
                    className="block text-xs font-semibold text-slate-700 dark:text-slate-200"
                  >
                    {isJava ? 'Entrada padrão (stdin para Scanner)' : 'Entrada padrão (stdin para scanf)'}
                  </label>
                  <textarea
                    id="drawer-stdin"
                    rows={2}
                    value={stdin}
                    onChange={(e) => setStdin(e.target.value)}
                    placeholder="Ex.: 4 7.5 8.0 9.5 7.0"
                    className="mt-1.5 w-full rounded-lg border border-slate-200 bg-slate-50 p-2.5 font-mono text-xs text-slate-900 focus:border-blue-500 focus:bg-white focus:outline-none dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-100"
                  />
                </div>
              )}

              {isSql ? (
                <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422] space-y-3">
                  <div className="flex items-center justify-between border-b border-slate-200 pb-2 dark:border-slate-800">
                    <div className="flex items-center gap-2 text-xs font-semibold text-slate-900 dark:text-slate-100">
                      <Terminal className="h-4 w-4 text-cyan-600 dark:text-cyan-400" />
                      <span>Saída SQLite ({activeSqlContext.label})</span>
                    </div>
                    {sqlResult && (
                      <span className="font-mono text-[11px] tabular-nums text-slate-500 dark:text-slate-400">
                        {sqlResult.ok ? 'OK' : 'Erro'} · {sqlResult.durationMs}ms
                      </span>
                    )}
                  </div>
                  {sqlResult?.error && (
                    <div className="rounded-lg border border-rose-300 bg-rose-50 p-3 font-mono text-xs text-rose-800 dark:border-rose-800 dark:bg-rose-950/50 dark:text-rose-200">
                      {sqlResult.error}
                    </div>
                  )}
                  {sqlResult?.ok && (
                    <p className="text-xs text-emerald-700 dark:text-emerald-400">{sqlResult.message}</p>
                  )}
                  {sqlResult?.tables.map((t, ti) => (
                    <div key={ti} className="overflow-x-auto rounded border border-slate-200 dark:border-slate-800">
                      <table className="min-w-full text-left font-mono text-[11px]">
                        <thead>
                          <tr className="bg-slate-100 dark:bg-[#101727]">
                            {t.columns.map((c, ci) => (
                              <th key={ci} className="px-2.5 py-1.5 font-semibold">{c}</th>
                            ))}
                          </tr>
                        </thead>
                        <tbody>
                          {t.values.map((row, ri) => (
                            <tr key={ri} className="border-t border-slate-100 dark:border-slate-800">
                              {row.map((val, vi) => (
                                <td key={vi} className="px-2.5 py-1">{val === null ? 'NULL' : String(val)}</td>
                              ))}
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422]">
                  <div className="flex items-center justify-between border-b border-slate-200 pb-2 dark:border-slate-800">
                    <div className="flex items-center gap-2 text-xs font-semibold text-slate-900 dark:text-slate-100">
                      <Terminal className="h-4 w-4 text-blue-600 dark:text-blue-400" />
                      <span>Saída do Console (stdout)</span>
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
                  <pre className="mt-3 min-h-[100px] overflow-x-auto rounded-lg bg-[#080C15] p-3 font-mono text-xs leading-relaxed text-emerald-300 whitespace-pre-wrap">
                    {result?.output ?? 'Clique em "Executar" para ver a saída.'}
                  </pre>
                </div>
              )}

              {virtualFiles.length > 0 && (
                <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422]">
                  <div className="flex items-center gap-2 text-xs font-semibold text-slate-900 dark:text-slate-100">
                    <FileText className="h-4 w-4 text-blue-600 dark:text-blue-400" />
                    <span>Arquivos Virtuais (FILE*)</span>
                  </div>
                  <div className="mt-2.5 space-y-2">
                    {virtualFiles.map(([name, content]) => (
                      <div
                        key={name}
                        className="rounded-lg border border-slate-200 bg-slate-50 p-3 dark:border-slate-800 dark:bg-[#090D16]"
                      >
                        <p className="font-mono text-xs font-semibold text-blue-600 dark:text-blue-400">
                          {name}
                        </p>
                        <pre className="mt-1 overflow-x-auto font-mono text-xs text-slate-700 whitespace-pre-wrap dark:text-slate-300">
                          {content}
                        </pre>
                      </div>
                    ))}
                  </div>
                </div>
              )}
                </>
              )}
            </div>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
}
