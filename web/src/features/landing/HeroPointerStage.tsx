import { useEffect, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import { Pause, Play } from 'lucide-react';
import { highlightCLine } from '../../components/ui/CodeBlock';

const HERO_CODE = [
  'int x = 42;',
  'int *p = &x;',
  '*p = *p + 18;',
  'printf("%d\\n", x); // 60',
];

const HERO_STEPS = [
  {
    line: 0,
    xVal: '42',
    pVal: 'LIXO',
    activeCell: 'x',
    linked: false,
    caption: 'Variável x alocada na Stack no endereço 0x1000 com valor 42.',
  },
  {
    line: 1,
    xVal: '42',
    pVal: '0x1000',
    activeCell: 'p',
    linked: true,
    caption: 'Ponteiro p recebe o endereço de x (&x = 0x1000) e passa a apontar para ele.',
  },
  {
    line: 2,
    xVal: '60',
    pVal: '0x1000',
    activeCell: 'x',
    linked: true,
    caption: 'Desreferência *p acessa 0x1000 indiretamente e atualiza x para 60.',
  },
  {
    line: 3,
    xVal: '60',
    pVal: '0x1000',
    activeCell: 'x',
    linked: true,
    caption: 'printf lê o novo valor 60 diretamente da célula 0x1000.',
  },
];

export function HeroPointerStage() {
  const [step, setStep] = useState(0);
  const [autoPlay, setAutoPlay] = useState(true);

  useEffect(() => {
    if (!autoPlay) return;
    const id = window.setInterval(() => {
      setStep((s) => (s + 1) % HERO_STEPS.length);
    }, 2200);
    return () => window.clearInterval(id);
  }, [autoPlay]);

  const current = HERO_STEPS[step];

  return (
    <div className="flex h-full flex-col justify-between rounded-2xl border border-slate-200 bg-white p-5 sm:p-6 dark:border-slate-800 dark:bg-[#0E1422]">
      <div className="flex items-center justify-between gap-3 border-b border-slate-200 pb-3.5 dark:border-slate-800">
        <div>
          <p className="text-xs font-semibold text-blue-600 dark:text-blue-400">
            Demonstração ao vivo · Rastreio na Stack
          </p>
          <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
            Clique nos passos ou acompanhe a execução automática
          </p>
        </div>
        <button
          type="button"
          onClick={() => setAutoPlay((v) => !v)}
          aria-label={autoPlay ? 'Pausar demonstração' : 'Reproduzir demonstração'}
          className="inline-flex h-8 w-8 items-center justify-center rounded-lg border border-slate-200 text-slate-600 hover:bg-slate-100 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800"
        >
          {autoPlay ? <Pause className="h-3.5 w-3.5" /> : <Play className="h-3.5 w-3.5" />}
        </button>
      </div>

      {/* Live Code Block */}
      <div className="mt-4 rounded-xl border border-slate-800 bg-[#080C15] p-3 font-mono text-xs text-slate-200">
        {HERO_CODE.map((ln, idx) => {
          const isCurr = idx === current.line;
          return (
            <button
              key={idx}
              type="button"
              onClick={() => {
                setAutoPlay(false);
                setStep(idx);
              }}
              className="relative flex w-full items-baseline gap-2.5 rounded px-2 py-1 text-left"
            >
              {isCurr && (
                <motion.div
                  layoutId="hero-code-line"
                  transition={{ type: 'spring', stiffness: 460, damping: 35 }}
                  className="pointer-events-none absolute inset-0 rounded border border-blue-500/50 bg-blue-600/20"
                />
              )}
              <span className="relative z-10 w-3 text-blue-400 font-bold">
                {isCurr ? '▸' : ''}
              </span>
              <span className="relative z-10 w-4 text-right text-[11px] tabular-nums text-slate-600">
                {idx + 1}
              </span>
              <span className={`relative z-10 ${isCurr ? 'opacity-100' : 'opacity-60'}`}>
                {highlightCLine(ln)}
              </span>
            </button>
          );
        })}
      </div>

      {/* Live RAM Cells */}
      <div className="mt-4 grid grid-cols-2 gap-3">
        <motion.div
          animate={{ scale: current.activeCell === 'x' ? 1.02 : 1 }}
          transition={{ type: 'spring', stiffness: 420, damping: 30 }}
          className={`rounded-xl border p-3.5 transition-colors ${
            current.activeCell === 'x'
              ? 'border-blue-500 bg-blue-50/80 dark:border-blue-400/80 dark:bg-blue-950/45'
              : 'border-slate-200 bg-slate-50 dark:border-slate-800 dark:bg-[#111829]'
          }`}
        >
          <div className="flex justify-between font-mono text-[11px] text-slate-500 dark:text-slate-400">
            <span>int x</span>
            <span className="tabular-nums">0x1000</span>
          </div>
          <div className="mt-1.5 overflow-hidden">
            <AnimatePresence mode="popLayout" initial={false}>
              <motion.p
                key={current.xVal}
                initial={{ opacity: 0, y: 8 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -8 }}
                transition={{ duration: 0.18 }}
                className="font-mono text-xl font-bold tabular-nums text-slate-900 dark:text-slate-50"
              >
                {current.xVal}
              </motion.p>
            </AnimatePresence>
          </div>
          <p className="mt-1 min-h-[16px] font-mono text-[11px] text-blue-600 dark:text-blue-400">
            {current.linked ? '← apontado por p' : '4 bytes (Stack)'}
          </p>
        </motion.div>

        <motion.div
          animate={{ scale: current.activeCell === 'p' ? 1.02 : 1 }}
          transition={{ type: 'spring', stiffness: 420, damping: 30 }}
          className={`rounded-xl border p-3.5 transition-colors ${
            current.activeCell === 'p'
              ? 'border-blue-500 bg-blue-50/80 dark:border-blue-400/80 dark:bg-blue-950/45'
              : 'border-slate-200 bg-slate-50 dark:border-slate-800 dark:bg-[#111829]'
          }`}
        >
          <div className="flex justify-between font-mono text-[11px] text-slate-500 dark:text-slate-400">
            <span>int *p</span>
            <span className="tabular-nums">0x1008</span>
          </div>
          <div className="mt-1.5 overflow-hidden">
            <AnimatePresence mode="popLayout" initial={false}>
              <motion.p
                key={current.pVal}
                initial={{ opacity: 0, y: 8 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -8 }}
                transition={{ duration: 0.18 }}
                className="font-mono text-xl font-bold tabular-nums text-slate-900 dark:text-slate-50"
              >
                {current.pVal}
              </motion.p>
            </AnimatePresence>
          </div>
          <p className="mt-1 font-mono text-[11px] text-slate-500 dark:text-slate-400">
            {current.linked ? 'endereço de x' : 'não inicializado'}
          </p>
        </motion.div>
      </div>

      {/* Caption & step dots */}
      <div className="mt-4 flex items-center justify-between gap-3 border-t border-slate-200 pt-3 dark:border-slate-800">
        <p className="text-xs leading-relaxed text-slate-600 dark:text-slate-300">
          {current.caption}
        </p>
        <span className="shrink-0 font-mono text-[11px] tabular-nums text-slate-400">
          {step + 1}/{HERO_STEPS.length}
        </span>
      </div>
    </div>
  );
}
