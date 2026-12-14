import { useEffect, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import { FileText, Maximize2, Play, RotateCcw, Terminal, X } from 'lucide-react';
import { C_PLAYGROUND_PRESETS, runCCode, type CRunResult } from '../../utils/cRunner';

interface PlaygroundDrawerProps {
  open: boolean;
  initialCode?: string;
  onClose: () => void;
  onOpenFullPlayground: (code: string) => void;
}

/**
 * Slide-over quick C Playground drawer so students can test snippets from lessons,
 * questions, or simulados without leaving their current study flow.
 */
export function PlaygroundDrawer({
  open,
  initialCode,
  onClose,
  onOpenFullPlayground,
}: PlaygroundDrawerProps) {
  const [code, setCode] = useState(initialCode || C_PLAYGROUND_PRESETS[0].code);
  const [stdin, setStdin] = useState('');
  const [result, setResult] = useState<CRunResult | null>(null);

  useEffect(() => {
    if (!open) return;
    const nextCode = initialCode || C_PLAYGROUND_PRESETS[0].code;
    const nextStdin = initialCode ? '' : C_PLAYGROUND_PRESETS[0].stdin;
    setCode(nextCode);
    setStdin(nextStdin);
    setResult(runCCode(nextCode, nextStdin));
  }, [open, initialCode]);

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
          aria-label="Playground C Rápido"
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
                  Playground C Integrado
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
              <div className="overflow-hidden rounded-xl border border-slate-800 bg-[#080C15]">
                <div className="flex items-center justify-between border-b border-slate-800 bg-[#101727] px-4 py-2 text-xs text-slate-400">
                  <span className="font-mono">sandbox.c</span>
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      onClick={() => {
                        const baseCode = initialCode || C_PLAYGROUND_PRESETS[0].code;
                        setCode(baseCode);
                        setStdin('');
                        setResult(runCCode(baseCode, ''));
                      }}
                      className="inline-flex items-center gap-1 rounded px-2 py-1 text-[11px] font-semibold text-slate-300 hover:bg-slate-800"
                    >
                      <RotateCcw className="h-3 w-3" />
                      Resetar
                    </button>
                    <button
                      type="button"
                      onClick={() => setResult(runCCode(code, stdin))}
                      className="inline-flex items-center gap-1.5 rounded-md bg-blue-600 px-3 py-1 text-xs font-semibold text-white hover:bg-blue-500"
                    >
                      <Play className="h-3 w-3" />
                      Executar
                    </button>
                  </div>
                </div>
                <textarea
                  aria-label="Editor rápido em linguagem C"
                  rows={13}
                  spellCheck={false}
                  value={code}
                  onChange={(e) => setCode(e.target.value)}
                  className="w-full resize-y bg-[#080C15] p-4 font-mono text-xs leading-relaxed text-slate-100 focus:outline-none"
                />
              </div>

              <div>
                <label
                  htmlFor="drawer-stdin"
                  className="block text-xs font-semibold text-slate-700 dark:text-slate-200"
                >
                  Entrada padrão (stdin para scanf)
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
            </div>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
}
