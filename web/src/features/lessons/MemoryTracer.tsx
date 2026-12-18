import { useEffect, useId, useMemo, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import { ChevronLeft, ChevronRight, Pause, Play, RotateCcw } from 'lucide-react';
import type { CodeTracer, MemoryCell, TracerStep } from '../../types/study';
import { highlightCLine } from '../../components/ui/CodeBlock';

interface MemoryTracerProps {
  tracers: CodeTracer[];
}

type CellTone = 'normal' | 'active' | 'modified' | 'eof' | 'ptr';

interface NormalizedCell {
  key: string;
  label?: string;
  addr?: string;
  val: string;
  tone: CellTone;
  active: boolean;
  ptrs?: string[];
  isPtr?: boolean;
}

const SPEED_OPTIONS = [
  { label: '0.5×', ms: 2400 },
  { label: '1×', ms: 1450 },
  { label: '1.5×', ms: 950 },
  { label: '2×', ms: 650 },
];

const TONE_CLASS: Record<CellTone, string> = {
  active:
    'border-blue-500 bg-blue-50/90 shadow-sm shadow-blue-500/10 dark:border-blue-400/80 dark:bg-blue-950/45',
  modified:
    'border-amber-500/80 bg-amber-50/80 shadow-sm shadow-amber-500/10 dark:border-amber-400/80 dark:bg-amber-950/35',
  eof:
    'border-rose-500/70 bg-rose-50/80 dark:border-rose-500/70 dark:bg-rose-950/35',
  ptr:
    'border-violet-500/70 bg-violet-50/75 dark:border-violet-400/70 dark:bg-violet-950/35',
  normal:
    'border-slate-200 bg-white dark:border-slate-800 dark:bg-[#111829]',
};

function resolveObjectTone(cell: MemoryCell, forceActive = false): CellTone {
  if (cell.state === 'eof') return 'eof';
  if (cell.state === 'modified' || cell.changed) return 'modified';
  if (cell.active || cell.state === 'active' || forceActive) return 'active';
  if (cell.ptr) return 'ptr';
  return 'normal';
}

function normalize1dCell(
  raw: MemoryCell | string | number,
  idx: number,
  step: TracerStep,
): NormalizedCell {
  if (raw === null || typeof raw !== 'object') {
    const isActive = Boolean(step.active?.includes(idx));
    const ptrText = step.ptrs?.[String(idx)];
    return {
      key: `idx-${idx}`,
      label: `[${idx}]`,
      val: String(raw ?? ''),
      tone: isActive ? 'active' : ptrText ? 'ptr' : 'normal',
      active: isActive,
      ptrs: ptrText ? [String(ptrText)] : undefined,
    };
  }

  const tone = resolveObjectTone(raw);
  return {
    key: raw.addr ? `${raw.addr}-${raw.label ?? idx}` : raw.label ? `${raw.label}-${idx}` : `idx-${idx}`,
    label: raw.label ?? raw.tag ?? `[${raw.idx ?? idx}]`,
    addr: raw.addr ? String(raw.addr) : undefined,
    val: String(raw.val ?? ''),
    tone,
    active: tone !== 'normal',
    ptrs: Array.isArray(raw.ptrs) && raw.ptrs.length > 0 ? raw.ptrs.map(String) : undefined,
    isPtr: Boolean(raw.ptr),
  };
}

function normalize2dCell(
  raw: MemoryCell | string | number,
  r: number,
  c: number,
  active2dHit: boolean,
): NormalizedCell {
  if (raw === null || typeof raw !== 'object') {
    const tone: CellTone = active2dHit ? 'active' : 'normal';
    return {
      key: `${r}-${c}`,
      val: String(raw ?? ''),
      tone,
      active: active2dHit,
    };
  }

  const tone = resolveObjectTone(raw, active2dHit);
  return {
    key: `${r}-${c}-${raw.label ?? ''}`,
    label: raw.label ? String(raw.label) : undefined,
    addr: raw.addr ? String(raw.addr) : undefined,
    val: String(raw.val ?? ''),
    tone,
    active: tone !== 'normal',
  };
}

export function MemoryTracer({ tracers }: MemoryTracerProps) {
  const uid = useId();
  const [activeIdx, setActiveIdx] = useState(0);
  const [stepIdx, setStepIdx] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [speedIdx, setSpeedIdx] = useState(1);

  const safeActiveIdx = activeIdx < tracers.length ? activeIdx : 0;
  const tracer = tracers[safeActiveIdx] ?? tracers[0];
  const stepsCount = tracer?.steps?.length ?? 0;
  const safeStepIdx = stepsCount > 0 ? Math.min(stepIdx, stepsCount - 1) : 0;

  useEffect(() => {
    setStepIdx(0);
    setPlaying(false);
  }, [activeIdx, tracers]);

  useEffect(() => {
    if (!playing || !tracer || stepsCount === 0) return;
    const ms = SPEED_OPTIONS[speedIdx]?.ms ?? 1450;
    const id = window.setInterval(() => {
      setStepIdx((prev) => {
        if (prev >= stepsCount - 1) {
          setPlaying(false);
          return prev;
        }
        return prev + 1;
      });
    }, ms);
    return () => window.clearInterval(id);
  }, [playing, tracer, stepsCount, speedIdx]);

  const step = tracer?.steps?.[safeStepIdx] ?? tracer?.steps?.[0];
  const prevStep = safeStepIdx > 0 ? tracer?.steps?.[safeStepIdx - 1] ?? null : null;

  const changedVarKeys = useMemo(() => {
    const changed = new Set<string>();
    if (!step || !prevStep) return changed;
    for (const [k, v] of Object.entries(step.vars ?? {})) {
      if (String(prevStep.vars?.[k] ?? '') !== String(v ?? '')) changed.add(k);
    }
    return changed;
  }, [step, prevStep]);

  const normalized1dCells = useMemo(() => {
    if (!step?.cells) return [];
    return step.cells.map((raw, ci) => normalize1dCell(raw, ci, step));
  }, [step]);

  const prev1dValues = useMemo(() => {
    if (!prevStep?.cells) return [];
    return prevStep.cells.map((raw, ci) => normalize1dCell(raw, ci, prevStep).val);
  }, [prevStep]);

  if (!tracer || !step) return null;

  const varEntries = Object.entries(step.vars ?? {}).map(
    ([k, v]) => [String(k), typeof v === 'object' && v !== null ? JSON.stringify(v) : String(v ?? '')] as const,
  );

  const isActive2d = (r: number, c: number) =>
    Boolean(
      Array.isArray(step.active2d) &&
        step.active2d.some((pair) => Array.isArray(pair) && pair[0] === r && pair[1] === c),
    );

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'ArrowRight') {
      e.preventDefault();
      setPlaying(false);
      setStepIdx((p) => Math.min(stepsCount - 1, p + 1));
    } else if (e.key === 'ArrowLeft') {
      e.preventDefault();
      setPlaying(false);
      setStepIdx((p) => Math.max(0, p - 1));
    }
  };

  return (
    <div
      tabIndex={0}
      onKeyDown={handleKeyDown}
      className="rounded-2xl border border-slate-200 bg-white p-5 sm:p-6 dark:border-slate-800 dark:bg-[#0E1422] focus:outline-none focus-visible:ring-2 focus-visible:ring-blue-600"
    >
      {/* Header + Multi-tracer switcher + Speed */}
      <div className="mb-5 flex flex-wrap items-start justify-between gap-4 border-b border-slate-200 pb-4 dark:border-slate-800/90">
        <div className="min-w-0 flex-1">
          <p className="text-xs font-medium text-blue-600 dark:text-blue-400">
            Rastreio animado na memória · {tracer.badge}
          </p>
          <h4 className="mt-1 text-lg font-bold text-slate-900 dark:text-slate-50">
            {tracer.title}
          </h4>
          <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">{tracer.desc}</p>
        </div>

        <div className="flex flex-wrap items-center gap-2 shrink-0">
          {tracers.length > 1 && (
            <div className="flex flex-wrap gap-1 rounded-lg bg-slate-100 p-1 dark:bg-slate-900">
              {tracers.map((tr, i) => (
                <button
                  key={tr.id}
                  type="button"
                  onClick={() => setActiveIdx(i)}
                  className={`rounded-md px-3 py-1.5 text-xs font-semibold whitespace-nowrap shrink-0 transition-colors ${
                    i === safeActiveIdx
                      ? 'bg-white text-slate-900 shadow-xs dark:bg-blue-600 dark:text-white'
                      : 'text-slate-600 hover:text-slate-900 dark:text-slate-400 dark:hover:text-slate-100'
                  }`}
                >
                  {tr.tabLabel}
                </button>
              ))}
            </div>
          )}

          {/* Speed selector */}
          <div
            role="group"
            aria-label="Velocidade da animação"
            className="inline-flex items-center rounded-lg border border-slate-200 bg-slate-50 p-0.5 dark:border-slate-800 dark:bg-slate-950"
          >
            {SPEED_OPTIONS.map((sp, i) => (
              <button
                key={sp.label}
                type="button"
                onClick={() => setSpeedIdx(i)}
                className={`rounded-md px-2 py-1 font-mono text-[11px] font-semibold transition-colors ${
                  speedIdx === i
                    ? 'bg-slate-900 text-white dark:bg-blue-600 dark:text-white'
                    : 'text-slate-500 hover:text-slate-900 dark:text-slate-400 dark:hover:text-slate-100'
                }`}
              >
                {sp.label}
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* Two-Zone Animated Stage */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 min-w-0">
        {/* Left Stage (7 cols): Code with sliding instruction pointer + Live Animated RAM */}
        <div className="lg:col-span-7 flex flex-col gap-5 min-w-0">
          {/* Code Monitor with Spring Active-Line Highlight */}
          <div className="min-w-0 max-w-full overflow-x-auto rounded-xl border border-slate-800 bg-[#080C15] p-3.5 font-mono text-xs sm:text-[13px] text-slate-200">
            {tracer.codeLines.map((line, idx) => {
              const isCurrent = idx === step.line;
              return (
                <div
                  key={idx}
                  className="relative flex items-baseline gap-3 rounded-md px-2.5 py-1"
                >
                  {isCurrent && (
                    <motion.div
                      layoutId={`code-cursor-${uid}`}
                      transition={{ type: 'spring', stiffness: 460, damping: 36 }}
                      className="pointer-events-none absolute inset-0 rounded-md border border-blue-500/50 bg-blue-600/20"
                    />
                  )}
                  <span
                    className={`relative z-10 w-4 shrink-0 select-none text-xs ${
                      isCurrent ? 'font-bold text-blue-400' : 'text-transparent'
                    }`}
                  >
                    ▸
                  </span>
                  <span className="relative z-10 w-5 shrink-0 select-none text-right text-[11px] tabular-nums text-slate-600">
                    {idx + 1}
                  </span>
                  <span
                    className={`relative z-10 whitespace-pre transition-opacity duration-150 ${
                      isCurrent ? 'opacity-100' : 'opacity-65'
                    }`}
                  >
                    {highlightCLine(line)}
                  </span>
                </div>
              );
            })}
          </div>

          {/* Animated Memory Blocks (1D or 2D) */}
          <div className="rounded-xl border border-slate-200 bg-slate-50/70 p-4 dark:border-slate-800 dark:bg-[#0A0F1C]">
            <div className="mb-3 flex items-center justify-between text-xs text-slate-500 dark:text-slate-400">
              <span className="font-semibold text-slate-700 dark:text-slate-200">
                Estado da Memória RAM
              </span>
              <span className="font-mono tabular-nums">
                Passo {safeStepIdx + 1} de {stepsCount}
              </span>
            </div>

            {step.cells && normalized1dCells.length === 0 && (
              <div className="rounded-lg border border-dashed border-slate-300 bg-white/60 px-4 py-5 text-center text-xs text-slate-500 dark:border-slate-700 dark:bg-[#111829]/50 dark:text-slate-400">
                Nenhuma variável ou bloco alocado na memória ainda neste passo.
              </div>
            )}

            {normalized1dCells.length > 0 && (
              <div className="grid grid-cols-2 gap-3 sm:grid-cols-3">
                {normalized1dCells.map((cell, ci) => {
                  const prevVal = prev1dValues[ci];
                  const valMutated = prevStep !== null && prevVal !== undefined && prevVal !== cell.val;
                  return (
                    <motion.div
                      key={cell.key}
                      layout
                      animate={{
                        scale: cell.active ? 1.02 : 1,
                      }}
                      transition={{ type: 'spring', stiffness: 420, damping: 30 }}
                      className={`relative overflow-hidden rounded-xl border p-3 transition-colors duration-200 ${TONE_CLASS[cell.tone]}`}
                    >
                      <div className="flex items-center justify-between gap-2 font-mono text-[11px] text-slate-500 dark:text-slate-400">
                        <span className="truncate font-semibold text-slate-700 dark:text-slate-300">
                          {cell.label}
                        </span>
                        {cell.addr && <span className="tabular-nums opacity-80">{cell.addr}</span>}
                      </div>

                      <div className="mt-1.5 min-h-[26px] overflow-hidden">
                        <AnimatePresence mode="popLayout" initial={false}>
                          <motion.div
                            key={`${ci}-${cell.val}`}
                            initial={{ opacity: 0, y: 8 }}
                            animate={{ opacity: 1, y: 0 }}
                            exit={{ opacity: 0, y: -8 }}
                            transition={{ duration: 0.18, ease: [0.16, 1, 0.3, 1] }}
                            className={`font-mono text-base font-bold tabular-nums break-all ${
                              valMutated
                                ? 'text-blue-700 dark:text-blue-300'
                                : 'text-slate-900 dark:text-slate-50'
                            }`}
                          >
                            {cell.val}
                          </motion.div>
                        </AnimatePresence>
                      </div>

                      {cell.ptrs && cell.ptrs.length > 0 && (
                        <motion.div
                          initial={{ opacity: 0, x: -6 }}
                          animate={{ opacity: 1, x: 0 }}
                          transition={{ duration: 0.18 }}
                          className="mt-1.5 border-t border-slate-200/80 pt-1.5 font-mono text-[11px] font-semibold text-blue-600 dark:border-slate-800 dark:text-blue-400"
                        >
                          ← {cell.ptrs.join(', ')}
                        </motion.div>
                      )}
                      {cell.isPtr && !cell.ptrs && (
                        <p className="mt-1 font-mono text-[10px] font-semibold text-violet-600 dark:text-violet-400">
                          ponteiro (endereço)
                        </p>
                      )}
                    </motion.div>
                  );
                })}
              </div>
            )}

            {step.grid && step.grid.length > 0 && (
              <div className="overflow-x-auto">
                <table className="w-full border-separate border-spacing-1.5 font-mono text-xs tabular-nums">
                  <tbody>
                    {step.grid.map((row, r) => (
                      <tr key={r}>
                        <td className="pr-2 text-[11px] text-slate-500">L{r}</td>
                        {row.map((rawCell, c) => {
                          const cell = normalize2dCell(rawCell, r, c, isActive2d(r, c));
                          const prevRaw = prevStep?.grid?.[r]?.[c];
                          const prevVal =
                            prevRaw !== undefined ? normalize2dCell(prevRaw, r, c, false).val : undefined;
                          const mutated = prevStep !== null && prevVal !== undefined && prevVal !== cell.val;

                          return (
                            <td key={c} className="p-0 align-top">
                              <motion.div
                                animate={{ scale: cell.active ? 1.03 : 1 }}
                                transition={{ type: 'spring', stiffness: 450, damping: 28 }}
                                className={`rounded-lg border px-3 py-2 text-center transition-colors duration-200 ${TONE_CLASS[cell.tone]}`}
                              >
                                {(cell.label || cell.addr) && (
                                  <div className="mb-1 flex items-center justify-between gap-2 text-[10px] font-medium text-slate-500 dark:text-slate-400">
                                    <span className="truncate">{cell.label ?? ''}</span>
                                    {cell.addr && <span className="shrink-0 opacity-80">{cell.addr}</span>}
                                  </div>
                                )}

                                <AnimatePresence mode="popLayout" initial={false}>
                                  <motion.div
                                    key={`${r}-${c}-${cell.val}`}
                                    initial={mutated ? { opacity: 0, y: 6 } : false}
                                    animate={{ opacity: 1, y: 0 }}
                                    exit={{ opacity: 0, y: -6 }}
                                    transition={{ duration: 0.16 }}
                                    className="font-bold text-slate-900 dark:text-slate-100 break-words"
                                  >
                                    {cell.val}
                                  </motion.div>
                                </AnimatePresence>
                              </motion.div>
                            </td>
                          );
                        })}
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </div>
        </div>

        {/* Right Stage (5 cols): Playback Controls + Animated Step Explanation + Variable Watch */}
        <div className="lg:col-span-5 flex flex-col justify-between gap-5 min-w-0 rounded-xl border border-slate-200 bg-slate-50/70 p-4 sm:p-5 dark:border-slate-800 dark:bg-[#0A0F1C]">
          <div className="space-y-4">
            {/* Playback Controls */}
            <div className="flex flex-wrap items-center gap-2">
              <button
                type="button"
                onClick={() => {
                  setPlaying(false);
                  setStepIdx((p) => Math.max(0, p - 1));
                }}
                disabled={safeStepIdx === 0}
                className="inline-flex min-h-[40px] items-center gap-1 rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-100 disabled:opacity-40 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200 dark:hover:bg-slate-800 whitespace-nowrap shrink-0 transition-colors"
              >
                <ChevronLeft className="h-4 w-4" />
                Anterior
              </button>
              <button
                type="button"
                onClick={() => {
                  if (safeStepIdx >= stepsCount - 1) setStepIdx(0);
                  setPlaying((p) => !p);
                }}
                className="inline-flex min-h-[40px] items-center gap-1.5 rounded-lg bg-blue-600 px-4 py-1.5 text-xs font-semibold text-white hover:bg-blue-500 whitespace-nowrap shrink-0 transition-colors"
              >
                {playing ? <Pause className="h-3.5 w-3.5" /> : <Play className="h-3.5 w-3.5" />}
                {playing ? 'Pausar' : 'Reproduzir'}
              </button>
              <button
                type="button"
                onClick={() => {
                  setPlaying(false);
                  setStepIdx((p) => Math.min(stepsCount - 1, p + 1));
                }}
                disabled={safeStepIdx >= stepsCount - 1}
                className="inline-flex min-h-[40px] items-center gap-1 rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-100 disabled:opacity-40 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200 dark:hover:bg-slate-800 whitespace-nowrap shrink-0 transition-colors"
              >
                Próximo
                <ChevronRight className="h-4 w-4" />
              </button>
              <button
                type="button"
                onClick={() => {
                  setPlaying(false);
                  setStepIdx(0);
                }}
                aria-label="Reiniciar rastreio"
                className="inline-flex h-10 w-10 items-center justify-center rounded-lg border border-slate-200 bg-white text-slate-600 hover:bg-slate-100 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-300 dark:hover:bg-slate-800 transition-colors"
              >
                <RotateCcw className="h-3.5 w-3.5" />
              </button>
            </div>

            {/* Interactive Timeline Bar */}
            <div className="space-y-1.5">
              <div className="flex items-center gap-1.5">
                {tracer.steps.map((_, i) => (
                  <button
                    key={i}
                    type="button"
                    onClick={() => {
                      setPlaying(false);
                      setStepIdx(i);
                    }}
                    aria-label={`Ir para passo ${i + 1}`}
                    className={`h-2 flex-1 rounded-full transition-all duration-200 ${
                      i === safeStepIdx
                        ? 'bg-blue-600 dark:bg-blue-400'
                        : i < safeStepIdx
                          ? 'bg-blue-300 dark:bg-blue-800'
                          : 'bg-slate-200 dark:bg-slate-800'
                    }`}
                  />
                ))}
              </div>
              <p className="text-[11px] text-slate-500 dark:text-slate-500">
                Dica: use as setas ← e → do teclado para avançar linha por linha.
              </p>
            </div>

            {/* Animated Step Explanation */}
            <div className="min-h-[96px] rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#111829]">
              <p className="text-[11px] font-semibold text-blue-600 dark:text-blue-400">
                O que acontece na linha {step.line + 1}
              </p>
              <AnimatePresence mode="wait">
                <motion.p
                  key={`${tracer.id}-note-${safeStepIdx}`}
                  initial={{ opacity: 0, y: 5 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: -5 }}
                  transition={{ duration: 0.16, ease: [0.16, 1, 0.3, 1] }}
                  className="mt-1.5 text-sm leading-relaxed text-slate-700 dark:text-slate-200"
                >
                  {step.note}
                </motion.p>
              </AnimatePresence>
            </div>
          </div>

          {/* Live Variable Watch Table */}
          {varEntries.length > 0 && (
            <div className="border-t border-slate-200 pt-4 dark:border-slate-800">
              <p className="mb-2.5 text-xs font-semibold text-slate-600 dark:text-slate-400">
                Inspeção de Variáveis
              </p>
              <div className="grid grid-cols-2 gap-2">
                {varEntries.map(([k, v]) => {
                  const mutated = changedVarKeys.has(k);
                  return (
                    <motion.div
                      key={k}
                      animate={{ scale: mutated ? [1, 1.03, 1] : 1 }}
                      transition={{ duration: 0.2 }}
                      className={`flex items-center justify-between gap-2 rounded-lg border px-3 py-2 font-mono text-xs transition-colors ${
                        mutated
                          ? 'border-blue-500/70 bg-blue-50 text-blue-900 dark:border-blue-500/60 dark:bg-blue-950/50 dark:text-blue-200'
                          : 'border-slate-200 bg-white text-slate-800 dark:border-slate-800 dark:bg-[#111829] dark:text-slate-200'
                      }`}
                    >
                      <span className="truncate text-slate-500 dark:text-slate-400">{k}</span>
                      <span className="truncate font-bold tabular-nums">{v}</span>
                    </motion.div>
                  );
                })}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
