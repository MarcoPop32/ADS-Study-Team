import { useEffect, useState } from 'react';
import { FileText, Play, RotateCcw, Terminal } from 'lucide-react';
import { C_PLAYGROUND_PRESETS, runCCode, type CRunResult } from '../../utils/cRunner';

import type { SubjectKey } from '../../types/subjects';

interface PlaygroundViewProps {
  initialCode?: string;
  subjectKey?: SubjectKey;
}

export function PlaygroundView({ initialCode, subjectKey = 'atp' }: PlaygroundViewProps) {
  const defaultPreset =
    C_PLAYGROUND_PRESETS.find((p) => (p.subject ?? 'atp') === subjectKey) ??
    C_PLAYGROUND_PRESETS[0];
  const [presetFilter, setPresetFilter] = useState<'all' | 'atp' | 'ed'>(
    subjectKey === 'ed' ? 'ed' : 'atp',
  );
  const [code, setCode] = useState(initialCode || defaultPreset.code);
  const [stdin, setStdin] = useState(initialCode ? '' : defaultPreset.stdin);
  const [result, setResult] = useState<CRunResult | null>(() =>
    runCCode(initialCode || defaultPreset.code, initialCode ? '' : defaultPreset.stdin),
  );

  useEffect(() => {
    if (subjectKey === 'ed' || subjectKey === 'atp') {
      setPresetFilter(subjectKey);
    }
  }, [subjectKey]);

  const visiblePresets = C_PLAYGROUND_PRESETS.filter(
    (p) => presetFilter === 'all' || (p.subject ?? 'atp') === presetFilter,
  );

  useEffect(() => {
    if (initialCode) {
      setCode(initialCode);
      setStdin('');
      setResult(runCCode(initialCode, ''));
    }
  }, [initialCode]);

  const handleRun = () => {
    setResult(runCCode(code, stdin));
  };

  const handleSelectPreset = (presetId: string) => {
    const p = C_PLAYGROUND_PRESETS.find((x) => x.id === presetId);
    if (!p) return;
    setCode(p.code);
    setStdin(p.stdin);
    setResult(runCCode(p.code, p.stdin));
  };

  const virtualFileEntries = Object.entries(result?.virtualFiles ?? {});

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <p className="text-xs font-medium text-blue-700 dark:text-blue-400">
            Execução Local no Navegador · Ponteiros, Structs, malloc e FILE*
          </p>
          <h1 className="mt-1.5 text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
            Playground C Interativo
          </h1>
          <p className="mt-2 max-w-2xl text-sm sm:text-base text-slate-600 dark:text-slate-400">
            Experimente exemplos das aulas de ATP ou escreva seus próprios programas em C com
            suporte a <code>printf</code>, <code>scanf</code>, ponteiros, structs, vetores, matrizes
            e sistema de arquivos virtual.
          </p>
        </div>

        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={() => handleSelectPreset(C_PLAYGROUND_PRESETS[0].id)}
            className="inline-flex min-h-[40px] items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3.5 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200 whitespace-nowrap"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            Resetar
          </button>
          <button
            type="button"
            onClick={handleRun}
            className="inline-flex min-h-[40px] items-center gap-1.5 rounded-lg bg-blue-700 px-5 py-2 text-xs font-semibold text-white hover:bg-blue-600 dark:bg-blue-600 whitespace-nowrap"
          >
            <Play className="h-3.5 w-3.5" />
            Executar Código
          </button>
        </div>
      </div>

      {/* Presets bar */}
      <div className="space-y-2.5">
        <div className="flex flex-wrap items-center gap-1.5">
          {(
            [
              ['atp', 'ATP (1º Período)'],
              ['ed', 'ED (2º Período)'],
              ['all', 'Todos os Presets'],
            ] as const
          ).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => setPresetFilter(key)}
              className={`rounded-md px-2.5 py-1 text-[11px] font-semibold transition-colors ${
                presetFilter === key
                  ? 'bg-blue-700 text-white dark:bg-blue-600'
                  : 'border border-slate-200 bg-white text-slate-600 hover:bg-slate-50 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300'
              }`}
            >
              {label}
            </button>
          ))}
        </div>
        <div className="flex flex-wrap gap-2">
          {visiblePresets.map((p) => (
            <button
              key={p.id}
              type="button"
              onClick={() => handleSelectPreset(p.id)}
              className="rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-medium text-slate-700 hover:border-blue-400 hover:bg-blue-50/60 hover:text-blue-800 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300 dark:hover:border-blue-600 dark:hover:text-blue-300 whitespace-nowrap shrink-0 transition-colors"
            >
              {p.category} · {p.title}
            </button>
          ))}
        </div>
      </div>

      {/* Two-Zone Editor + Output */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 items-start">
        <div className="lg:col-span-7 overflow-hidden rounded-2xl border border-slate-800 bg-[#080C15]">
          <div className="flex items-center justify-between border-b border-slate-800 bg-[#101727] px-4 py-2.5 text-xs text-slate-400">
            <span className="font-mono">main.c</span>
            <span className="font-mono tabular-nums">{code.split('\n').length} linhas</span>
          </div>
          <textarea
            aria-label="Editor de código em linguagem C"
            rows={18}
            spellCheck={false}
            value={code}
            onChange={(e) => setCode(e.target.value)}
            className="w-full resize-y bg-[#080C15] p-4 font-mono text-xs sm:text-[13px] leading-relaxed text-slate-100 focus:outline-none"
          />
        </div>

        <div className="lg:col-span-5 space-y-4">
          <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422]">
            <label
              htmlFor="c-stdin"
              className="block text-xs font-semibold text-slate-700 dark:text-slate-200"
            >
              Entrada padrão (stdin para scanf)
            </label>
            <textarea
              id="c-stdin"
              rows={2}
              value={stdin}
              onChange={(e) => setStdin(e.target.value)}
              placeholder="Ex.: 4 7.5 8.0 9.5 7.0"
              className="mt-2 w-full rounded-lg border border-slate-200 bg-slate-50 p-2.5 font-mono text-xs text-slate-900 focus:border-blue-500 focus:bg-white focus:outline-none dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-100"
            />
          </div>

          <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422]">
            <div className="flex items-center justify-between border-b border-slate-200 pb-2.5 dark:border-slate-800">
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

            <pre className="mt-3 min-h-[140px] overflow-x-auto rounded-lg bg-[#080C15] p-3.5 font-mono text-xs leading-relaxed text-emerald-300 whitespace-pre-wrap">
              {result?.output ?? 'Clique em "Executar Código" para ver a saída.'}
            </pre>
          </div>

          {virtualFileEntries.length > 0 && (
            <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422]">
              <div className="flex items-center gap-2 text-xs font-semibold text-slate-900 dark:text-slate-100">
                <FileText className="h-4 w-4 text-blue-600 dark:text-blue-400" />
                <span>Sistema de Arquivos Virtual (FILE*)</span>
              </div>
              <div className="mt-3 space-y-2.5">
                {virtualFileEntries.map(([name, content]) => (
                  <div
                    key={name}
                    className="rounded-lg border border-slate-200 bg-slate-50 p-3 dark:border-slate-800 dark:bg-[#090D16]"
                  >
                    <p className="font-mono text-xs font-semibold text-blue-600 dark:text-blue-400">
                      {name}
                    </p>
                    <pre className="mt-1.5 overflow-x-auto font-mono text-xs text-slate-700 whitespace-pre-wrap dark:text-slate-300">
                      {content}
                    </pre>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
