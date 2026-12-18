import { useEffect, useState } from 'react';
import { Coffee, Play, RotateCcw, Terminal } from 'lucide-react';
import { JAVA_PLAYGROUND_PRESETS, runJavaCode, type JavaRunResult } from '../../utils/javaRunner';

interface JavaPlaygroundViewProps {
  initialCode?: string;
}

export function JavaPlaygroundView({ initialCode }: JavaPlaygroundViewProps) {
  const [code, setCode] = useState(initialCode || JAVA_PLAYGROUND_PRESETS[0].code);
  const [stdin, setStdin] = useState(initialCode ? '' : JAVA_PLAYGROUND_PRESETS[0].stdin);
  const [result, setResult] = useState<JavaRunResult | null>(() =>
    runJavaCode(
      initialCode || JAVA_PLAYGROUND_PRESETS[0].code,
      initialCode ? '' : JAVA_PLAYGROUND_PRESETS[0].stdin,
    ),
  );

  useEffect(() => {
    if (initialCode) {
      setCode(initialCode);
      setStdin('');
      setResult(runJavaCode(initialCode, ''));
    }
  }, [initialCode]);

  const handleRun = () => {
    setResult(runJavaCode(code, stdin));
  };

  const handleSelectPreset = (presetId: string) => {
    const p = JAVA_PLAYGROUND_PRESETS.find((x) => x.id === presetId);
    if (!p) return;
    setCode(p.code);
    setStdin(p.stdin);
    setResult(runJavaCode(p.code, p.stdin));
  };

  return (
    <div className="space-y-6 min-w-0">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <p className="text-xs font-medium text-amber-700 dark:text-amber-400">
            Execução Local no Navegador · Classes, Herança, @Override, Coleções e Scanner
          </p>
          <h1 className="mt-1.5 text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
            Playground Java Interativo
          </h1>
          <p className="mt-2 max-w-2xl text-sm sm:text-base text-slate-600 dark:text-slate-400">
            Teste exemplos de POO em Java com classes, encapsulamento, polimorfismo, <code>ArrayList</code>,{' '}
            <code>HashMap</code>, exceções <code>try/catch</code> e entrada via <code>Scanner</code>.
          </p>
        </div>

        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={() => handleSelectPreset(JAVA_PLAYGROUND_PRESETS[0].id)}
            className="inline-flex min-h-[40px] items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3.5 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200 whitespace-nowrap"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            Resetar
          </button>
          <button
            type="button"
            onClick={handleRun}
            className="inline-flex min-h-[40px] items-center gap-1.5 rounded-lg bg-amber-600 px-5 py-2 text-xs font-semibold text-white hover:bg-amber-500 whitespace-nowrap"
          >
            <Play className="h-3.5 w-3.5" />
            Executar Java
          </button>
        </div>
      </div>

      {/* Presets bar */}
      <div className="flex flex-wrap gap-2">
        {JAVA_PLAYGROUND_PRESETS.map((p) => (
          <button
            key={p.id}
            type="button"
            onClick={() => handleSelectPreset(p.id)}
            className="max-w-full rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-left text-xs font-medium text-slate-700 hover:border-amber-400 hover:bg-amber-50/60 hover:text-amber-800 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300 dark:hover:border-amber-600 dark:hover:text-amber-300 whitespace-normal sm:whitespace-nowrap transition-colors"
          >
            {p.category} · {p.title}
          </button>
        ))}
      </div>

      {/* Editor + Output */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 items-start">
        <div className="lg:col-span-7 min-w-0 overflow-hidden rounded-2xl border border-slate-800 bg-[#080C15]">
          <div className="flex items-center justify-between border-b border-slate-800 bg-[#101727] px-4 py-2.5 text-xs text-slate-400">
            <span className="font-mono flex items-center gap-1.5">
              <Coffee className="h-3.5 w-3.5 text-amber-400" />
              Main.java
            </span>
            <span className="font-mono tabular-nums">{code.split('\n').length} linhas</span>
          </div>
          <textarea
            aria-label="Editor de código em linguagem Java"
            rows={18}
            spellCheck={false}
            value={code}
            onChange={(e) => setCode(e.target.value)}
            onKeyDown={(e) => {
              if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
                e.preventDefault();
                handleRun();
              }
            }}
            className="w-full resize-y bg-[#080C15] p-4 font-mono text-xs sm:text-[13px] leading-relaxed text-slate-100 focus:outline-none"
          />
        </div>

        <div className="lg:col-span-5 min-w-0 space-y-4">
          <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422]">
            <label
              htmlFor="java-stdin"
              className="block text-xs font-semibold text-slate-700 dark:text-slate-200"
            >
              Entrada padrão (stdin para Scanner)
            </label>
            <textarea
              id="java-stdin"
              rows={2}
              value={stdin}
              onChange={(e) => setStdin(e.target.value)}
              placeholder="Ex.: 1000 350 900"
              className="mt-2 w-full rounded-lg border border-slate-200 bg-slate-50 p-2.5 font-mono text-xs text-slate-900 focus:border-amber-500 focus:bg-white focus:outline-none dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-100"
            />
          </div>

          <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422]">
            <div className="flex items-center justify-between border-b border-slate-200 pb-2.5 dark:border-slate-800">
              <div className="flex items-center gap-2 text-xs font-semibold text-slate-900 dark:text-slate-100">
                <Terminal className="h-4 w-4 text-amber-600 dark:text-amber-400" />
                <span>Saída da JVM Simulada (stdout)</span>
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

            <pre className="mt-3 min-h-[160px] overflow-x-auto rounded-lg bg-[#080C15] p-3.5 font-mono text-xs leading-relaxed text-amber-200 whitespace-pre-wrap">
              {result?.output ?? 'Clique em "Executar Java" para ver a saída.'}
            </pre>
          </div>
        </div>
      </div>
    </div>
  );
}
