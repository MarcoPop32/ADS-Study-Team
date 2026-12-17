import { useEffect, useMemo, useState } from 'react';
import {
  Bookmark,
  CheckCircle2,
  Clock,
  Filter,
  Play,
  RotateCcw,
  Timer,
  XCircle,
} from 'lucide-react';
import type {
  McqQuestion,
  NormalizedSubjectData,
  StudyProgressState,
  SubjectMeta,
} from '../../types/study';
import { CodeBlock } from '../../components/ui/CodeBlock';

interface QuestoesViewProps {
  subject: SubjectMeta;
  data: NormalizedSubjectData;
  initialModuleKey: string;
  initialQuestionId?: string;
  initialFilter?: 'all' | 'pending' | 'wrong' | 'bookmarked';
  progress: StudyProgressState;
  onToggleBookmark: (mcqId: string) => void;
  onRecordMcq: (mcqId: string, idx: number, isCorrect?: boolean) => void;
  onClearMcq: (mcqId: string) => void;
  onRecordCe: (ceId: string, val: boolean) => void;
  onOpenInPlayground: (code: string) => void;
}

type StatusFilter = 'all' | 'pending' | 'wrong' | 'bookmarked';
type LevelFilter = 'all' | 'Básico' | 'Intermediário' | 'Avançado';
type McqStudyMode = 'treino' | 'simulado';

interface DrillQuestionItem {
  moduleKey: string;
  moduleTitle: string;
  question: McqQuestion;
}

function formatDrillClock(sec: number): string {
  const m = Math.floor(sec / 60);
  const s = sec % 60;
  return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

export function QuestoesView({
  subject,
  data,
  initialModuleKey,
  initialQuestionId,
  initialFilter,
  progress,
  onToggleBookmark,
  onRecordMcq,
  onClearMcq,
  onRecordCe,
  onOpenInPlayground,
}: QuestoesViewProps) {
  const fallbackModKey = subject.modules[0]?.key ?? '';
  const validInitialMod = subject.modules.some((m) => m.key === initialModuleKey)
    ? initialModuleKey
    : fallbackModKey;

  const [mode, setMode] = useState<'mcq' | 'ce' | 'classical'>('mcq');
  const [mcqStudyMode, setMcqStudyMode] = useState<McqStudyMode>('treino');
  const [cat, setCat] = useState<string>(validInitialMod);
  const [mcqIdx, setMcqIdx] = useState(0);
  const [filter, setFilter] = useState<StatusFilter>(initialFilter ?? 'all');
  const [levelFilter, setLevelFilter] = useState<LevelFilter>('all');
  const [ceCatFilter, setCeCatFilter] = useState<string>('all');

  // Quick Timed Simulado state
  const [drillScope, setDrillScope] = useState<'module' | 'mixed'>('module');
  const [drillActive, setDrillActive] = useState(false);
  const [drillItems, setDrillItems] = useState<DrillQuestionItem[]>([]);
  const [drillIdx, setDrillIdx] = useState(0);
  const [drillAnswers, setDrillAnswers] = useState<Record<string, number>>({});
  const [drillSubmitted, setDrillSubmitted] = useState(false);
  const [drillRemainingSec, setDrillRemainingSec] = useState(600);

  useEffect(() => {
    const nextCat = subject.modules.some((m) => m.key === initialModuleKey)
      ? initialModuleKey
      : subject.modules[0]?.key ?? '';
    setCat(nextCat);
    setCeCatFilter('all');
    setDrillActive(false);

    if (initialFilter) {
      setFilter(initialFilter);
      setLevelFilter('all');
    }
    if (initialQuestionId) {
      setMode('mcq');
      setMcqStudyMode('treino');
      setFilter('all');
      setLevelFilter('all');
      const targetList = data.categoryExercises[nextCat] ?? [];
      const foundIdx = targetList.findIndex((q) => q.id === initialQuestionId);
      setMcqIdx(foundIdx >= 0 ? foundIdx : 0);
    } else {
      setMcqIdx(0);
    }
  }, [subject.key, subject.modules, data.categoryExercises, initialModuleKey, initialQuestionId, initialFilter]);

  useEffect(() => {
    if (!drillActive || drillSubmitted) return;
    const id = window.setInterval(() => {
      setDrillRemainingSec((s) => (s > 0 ? s - 1 : 0));
    }, 1000);
    return () => window.clearInterval(id);
  }, [drillActive, drillSubmitted]);

  const totalSubjectMcqs = useMemo(
    () =>
      subject.modules.reduce(
        (acc, m) => acc + (data.categoryExercises[m.key]?.length ?? 0),
        0,
      ),
    [subject.modules, data.categoryExercises],
  );

  const rawMcqs = data.categoryExercises[cat] ?? [];

  const filteredMcqs = useMemo(() => {
    return rawMcqs.filter((q) => {
      if (levelFilter !== 'all' && q.level !== levelFilter) return false;
      if (filter === 'bookmarked' && !progress.bookmarkedMcqs.includes(q.id)) return false;
      if (filter === 'pending' && progress.answeredMcqs[q.id] !== undefined) return false;
      if (
        filter === 'wrong' &&
        !(progress.answeredMcqs[q.id] !== undefined && progress.answeredMcqs[q.id] !== q.correct)
      ) {
        return false;
      }
      return true;
    });
  }, [rawMcqs, filter, levelFilter, progress.bookmarkedMcqs, progress.answeredMcqs]);

  const activeMcq = filteredMcqs[mcqIdx] ?? filteredMcqs[0];

  const catAnswered = rawMcqs.filter((q) => progress.answeredMcqs[q.id] !== undefined);
  const catCorrect = catAnswered.filter((q) => progress.answeredMcqs[q.id] === q.correct);
  const catAccuracy =
    catAnswered.length > 0 ? Math.round((catCorrect.length / catAnswered.length) * 100) : 0;

  const ceCategories = useMemo(() => {
    const counts: Record<string, number> = {};
    for (const item of data.certoErrado) {
      counts[item.category] = (counts[item.category] ?? 0) + 1;
    }
    return Object.entries(counts);
  }, [data.certoErrado]);

  const filteredCe = useMemo(() => {
    if (ceCatFilter === 'all') return data.certoErrado;
    return data.certoErrado.filter((item) => item.category === ceCatFilter);
  }, [data.certoErrado, ceCatFilter]);

  const startQuickDrill = (scope: 'module' | 'mixed') => {
    const pool: DrillQuestionItem[] = [];
    if (scope === 'module') {
      const modMeta = subject.modules.find((m) => m.key === cat) ?? subject.modules[0];
      const baseList = filteredMcqs.length >= 5 ? filteredMcqs : rawMcqs;
      for (const q of baseList) {
        pool.push({
          moduleKey: cat,
          moduleTitle: modMeta?.shortTitle ?? cat,
          question: q,
        });
      }
    } else {
      for (const m of subject.modules) {
        for (const q of data.categoryExercises[m.key] ?? []) {
          if (levelFilter === 'all' || q.level === levelFilter) {
            pool.push({ moduleKey: m.key, moduleTitle: m.shortTitle, question: q });
          }
        }
      }
    }

    const shuffled = [...pool].sort(() => Math.random() - 0.5).slice(0, Math.min(10, pool.length));
    setDrillScope(scope);
    setDrillItems(shuffled);
    setDrillIdx(0);
    setDrillAnswers({});
    setDrillSubmitted(false);
    setDrillRemainingSec(shuffled.length * 90);
    setDrillActive(true);
  };

  const finishQuickDrill = () => {
    setDrillSubmitted(true);
    for (const item of drillItems) {
      const picked = drillAnswers[item.question.id];
      if (picked !== undefined) {
        onRecordMcq(item.question.id, picked, picked === item.question.correct);
      }
    }
  };

  const drillReport = useMemo(() => {
    if (!drillSubmitted || drillItems.length === 0) return null;
    let correct = 0;
    const byModule: Record<string, { label: string; correct: number; total: number }> = {};

    for (const item of drillItems) {
      const picked = drillAnswers[item.question.id];
      const hit = picked === item.question.correct;
      if (hit) correct++;

      if (!byModule[item.moduleKey]) {
        byModule[item.moduleKey] = { label: item.moduleTitle, correct: 0, total: 0 };
      }
      byModule[item.moduleKey].total++;
      if (hit) byModule[item.moduleKey].correct++;
    }

    return {
      correct,
      total: drillItems.length,
      pct: Math.round((correct / drillItems.length) * 100),
      byModule: Object.values(byModule),
    };
  }, [drillSubmitted, drillItems, drillAnswers]);

  const activeDrillItem = drillItems[drillIdx] ?? drillItems[0];

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-wrap items-end justify-between gap-4 border-b border-slate-200 pb-5 dark:border-slate-800">
        <div>
          <p className={`text-xs font-semibold ${subject.accent.text}`}>
            Banco Oficial {subject.code} · {totalSubjectMcqs} Questões A–E ·{' '}
            {data.certoErrado.length} Certo/Errado · {data.classical.length} Clássicos
          </p>
          <h1 className="mt-1 text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
            Central de Questões Comentadas
          </h1>
        </div>

        {/* Mode switcher */}
        <div className="inline-flex flex-wrap rounded-lg border border-slate-200 bg-white p-1 dark:border-slate-800 dark:bg-[#0E1422]">
          {(
            [
              { id: 'mcq', label: `Objetivas A–E (${totalSubjectMcqs})` },
              { id: 'ce', label: `Certo / Errado (${data.certoErrado.length})` },
              { id: 'classical', label: `Clássicos (${data.classical.length})` },
            ] as const
          ).map((tab) => (
            <button
              key={tab.id}
              type="button"
              onClick={() => setMode(tab.id)}
              className={`rounded-md px-3.5 py-2 text-xs font-semibold transition-colors whitespace-nowrap ${
                mode === tab.id
                  ? 'bg-slate-900 text-white dark:bg-blue-600 dark:text-white'
                  : 'text-slate-600 hover:text-slate-900 dark:text-slate-400 dark:hover:text-slate-100'
              }`}
            >
              {tab.label}
            </button>
          ))}
        </div>
      </div>

      {/* MODE 1: MCQ BANK */}
      {mode === 'mcq' && (
        <div className="space-y-5">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="flex flex-wrap gap-1.5">
              {subject.modules.map((m) => {
                const isCurr = cat === m.key;
                const list = data.categoryExercises[m.key] ?? [];
                const done = list.filter((q) => progress.answeredMcqs[q.id] !== undefined).length;
                return (
                  <button
                    key={m.key}
                    type="button"
                    onClick={() => {
                      setCat(m.key);
                      setMcqIdx(0);
                    }}
                    className={`inline-flex min-h-[38px] items-center gap-2 rounded-lg border px-3.5 py-1.5 text-xs font-semibold transition-colors whitespace-nowrap shrink-0 ${
                      isCurr
                        ? 'border-blue-600 bg-blue-600 text-white'
                        : 'border-slate-200 bg-white text-slate-700 hover:bg-slate-50 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300 dark:hover:bg-slate-800'
                    }`}
                  >
                    <span>{m.shortTitle}</span>
                    <span className="font-mono text-[11px] tabular-nums opacity-80">
                      {done}/{list.length}
                    </span>
                  </button>
                );
              })}
            </div>

            <div className="flex flex-wrap items-center gap-3">
              <div className="inline-flex rounded-lg border border-slate-200 bg-white p-0.5 dark:border-slate-800 dark:bg-[#0E1422]">
                <button
                  type="button"
                  onClick={() => setMcqStudyMode('treino')}
                  className={`rounded-md px-3 py-1.5 text-xs font-semibold transition-colors ${
                    mcqStudyMode === 'treino'
                      ? 'bg-slate-900 text-white dark:bg-blue-600 dark:text-white'
                      : 'text-slate-600 hover:text-slate-900 dark:text-slate-400 dark:hover:text-slate-100'
                  }`}
                >
                  Modo Treino
                </button>
                <button
                  type="button"
                  onClick={() => setMcqStudyMode('simulado')}
                  className={`inline-flex items-center gap-1.5 rounded-md px-3 py-1.5 text-xs font-semibold transition-colors ${
                    mcqStudyMode === 'simulado'
                      ? 'bg-slate-900 text-white dark:bg-blue-600 dark:text-white'
                      : 'text-slate-600 hover:text-slate-900 dark:text-slate-400 dark:hover:text-slate-100'
                  }`}
                >
                  <Timer className="h-3.5 w-3.5" />
                  Modo Simulado
                </button>
              </div>

              <div className="font-mono text-xs tabular-nums text-slate-500 dark:text-slate-400">
                Acertos no módulo:{' '}
                <strong className="text-slate-900 dark:text-slate-100">
                  {catCorrect.length}/{catAnswered.length}
                </strong>
                {catAnswered.length > 0 && ` (${catAccuracy}%)`}
              </div>
            </div>
          </div>

          {mcqStudyMode === 'treino' && (
            <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 items-start">
              {/* Minimap + Filters */}
              <aside className="lg:col-span-4 min-w-0 rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422] lg:sticky lg:top-20">
                <div className="space-y-3 border-b border-slate-200 pb-3.5 dark:border-slate-800">
                  <div className="flex items-center justify-between gap-2">
                    <span className="text-xs font-bold text-slate-900 dark:text-slate-100">
                      Caderno ({filteredMcqs.length}/{rawMcqs.length})
                    </span>
                    <div className="inline-flex items-center gap-1.5 text-xs">
                      <Filter className="h-3.5 w-3.5 text-slate-400" />
                      <select
                        aria-label="Filtrar questões por status"
                        value={filter}
                        onChange={(e) => {
                          setFilter(e.target.value as StatusFilter);
                          setMcqIdx(0);
                        }}
                        className="rounded bg-transparent text-xs font-medium text-slate-700 focus:outline-none dark:text-slate-300"
                      >
                        <option value="all" className="dark:bg-slate-900">
                          Todas
                        </option>
                        <option value="pending" className="dark:bg-slate-900">
                          Pendentes
                        </option>
                        <option value="wrong" className="dark:bg-slate-900">
                          Erradas
                        </option>
                        <option value="bookmarked" className="dark:bg-slate-900">
                          Favoritas
                        </option>
                      </select>
                    </div>
                  </div>

                  {/* Difficulty Filter */}
                  <div className="flex flex-wrap gap-1">
                    {(['all', 'Básico', 'Intermediário', 'Avançado'] as const).map((lvl) => (
                      <button
                        key={lvl}
                        type="button"
                        onClick={() => {
                          setLevelFilter(lvl);
                          setMcqIdx(0);
                        }}
                        className={`rounded-md px-2.5 py-1 text-[11px] font-semibold transition-colors ${
                          levelFilter === lvl
                            ? 'bg-blue-600 text-white'
                            : 'bg-slate-100 text-slate-600 hover:bg-slate-200 dark:bg-[#090D16] dark:text-slate-400 dark:hover:bg-slate-800'
                        }`}
                      >
                        {lvl === 'all' ? 'Todos níveis' : lvl}
                      </button>
                    ))}
                  </div>
                </div>

                {filteredMcqs.length === 0 ? (
                  <p className="py-8 text-center text-xs text-slate-500 dark:text-slate-400">
                    Nenhuma questão neste filtro.
                  </p>
                ) : (
                  <div className="mt-4 grid grid-cols-6 gap-1.5">
                    {filteredMcqs.map((q, idx) => {
                      const ans = progress.answeredMcqs[q.id];
                      const isSaved = progress.bookmarkedMcqs.includes(q.id);
                      const isCurr = activeMcq?.id === q.id;

                      let cls =
                        'border-slate-200 bg-slate-50 text-slate-700 hover:border-blue-400 dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-300';
                      if (ans !== undefined) {
                        cls =
                          ans === q.correct
                            ? 'border-emerald-500/70 bg-emerald-50 text-emerald-800 dark:bg-emerald-950/60 dark:text-emerald-300'
                            : 'border-rose-500/70 bg-rose-50 text-rose-800 dark:bg-rose-950/60 dark:text-rose-300';
                      }

                      return (
                        <button
                          key={q.id}
                          type="button"
                          onClick={() => setMcqIdx(idx)}
                          className={`relative flex h-9 items-center justify-center rounded-lg border font-mono text-xs font-semibold tabular-nums transition-colors ${cls} ${
                            isCurr
                              ? 'ring-2 ring-blue-600 ring-offset-1 dark:ring-offset-[#0E1422]'
                              : ''
                          }`}
                        >
                          {idx + 1}
                          {isSaved && (
                            <span
                              aria-label="Favorita"
                              className="absolute right-1 top-0.5 text-[9px] leading-none text-amber-400"
                            >
                              ★
                            </span>
                          )}
                        </button>
                      );
                    })}
                  </div>
                )}
              </aside>

              {/* Active Question Card */}
              <div className="lg:col-span-8 min-w-0">
                {activeMcq ? (
                  <article className="space-y-5 rounded-2xl border border-slate-200 bg-white p-6 sm:p-7 dark:border-slate-800 dark:bg-[#0E1422]">
                    <div className="flex flex-wrap items-start justify-between gap-3">
                      <div>
                        <p className="text-xs font-medium text-slate-500 dark:text-slate-400">
                          Questão {mcqIdx + 1} de {filteredMcqs.length} · {activeMcq.subtopic} · Nível{' '}
                          {activeMcq.level}
                        </p>
                        <h2 className="mt-1 text-xl font-bold text-slate-900 dark:text-slate-50">
                          {activeMcq.title}
                        </h2>
                      </div>

                      <button
                        type="button"
                        onClick={() => onToggleBookmark(activeMcq.id)}
                        className={`inline-flex min-h-[38px] items-center gap-1.5 rounded-lg border px-3 py-1.5 text-xs font-semibold transition-colors whitespace-nowrap shrink-0 ${
                          progress.bookmarkedMcqs.includes(activeMcq.id)
                            ? 'border-amber-400 bg-amber-50 text-amber-800 dark:border-amber-700 dark:bg-amber-950/50 dark:text-amber-300'
                            : 'border-slate-200 bg-white text-slate-600 hover:bg-slate-50 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-300'
                        }`}
                      >
                        <Bookmark className="h-3.5 w-3.5" />
                        {progress.bookmarkedMcqs.includes(activeMcq.id) ? 'Favoritada' : 'Favoritar'}
                      </button>
                    </div>

                    <p className="text-sm sm:text-base leading-relaxed text-slate-700 dark:text-slate-200">
                      {activeMcq.stem}
                    </p>

                    {activeMcq.code && (
                      <CodeBlock
                        code={activeMcq.code}
                        filename={`questao_${mcqIdx + 1}.${subject.language === 'math' ? 'txt' : subject.language}`}
                        onOpenPlayground={onOpenInPlayground}
                      />
                    )}

                    {(() => {
                      const picked = progress.answeredMcqs[activeMcq.id];
                      const hasAnswered = picked !== undefined;
                      const isCorrect = picked === activeMcq.correct;

                      return (
                        <>
                          <div className="space-y-2.5">
                            {activeMcq.options.map((opt, oi) => {
                              const letter = String.fromCharCode(65 + oi);
                              const selected = picked === oi;
                              const correctOpt = activeMcq.correct === oi;
                              let cls =
                                'border-slate-200 bg-slate-50/70 hover:border-blue-400 hover:bg-blue-50/40 text-slate-800 dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-200 dark:hover:border-blue-600';
                              if (hasAnswered) {
                                if (correctOpt) {
                                  cls =
                                    'border-emerald-500 bg-emerald-50 text-emerald-950 dark:border-emerald-500/80 dark:bg-emerald-950/45 dark:text-emerald-100';
                                } else if (selected) {
                                  cls =
                                    'border-rose-500 bg-rose-50 text-rose-950 dark:border-rose-500/80 dark:bg-rose-950/45 dark:text-rose-100';
                                }
                              }
                              return (
                                <button
                                  key={oi}
                                  type="button"
                                  onClick={() =>
                                    onRecordMcq(activeMcq.id, oi, oi === activeMcq.correct)
                                  }
                                  className={`flex w-full items-start gap-3 rounded-xl border px-4 py-3.5 text-left text-sm transition-colors ${cls}`}
                                >
                                  <span className="pt-0.5 font-mono text-xs font-bold shrink-0">
                                    {letter})
                                  </span>
                                  <span className="flex-1 leading-relaxed">{opt}</span>
                                </button>
                              );
                            })}
                          </div>

                          {hasAnswered && (
                            <div className="space-y-4 rounded-xl border border-slate-200 bg-slate-50 p-5 dark:border-slate-800 dark:bg-[#090D16]">
                              <div className="flex flex-wrap items-center justify-between gap-2">
                                <div className="flex items-center gap-2 text-sm font-bold">
                                  {isCorrect ? (
                                    <>
                                      <CheckCircle2 className="h-4 w-4 text-emerald-600 dark:text-emerald-400" />
                                      <span className="text-emerald-700 dark:text-emerald-400">
                                        Correto — Alternativa{' '}
                                        {String.fromCharCode(65 + activeMcq.correct)}
                                      </span>
                                    </>
                                  ) : (
                                    <>
                                      <XCircle className="h-4 w-4 text-rose-600 dark:text-rose-400" />
                                      <span className="text-rose-700 dark:text-rose-400">
                                        Incorreta — Gabarito: Alternativa{' '}
                                        {String.fromCharCode(65 + activeMcq.correct)}
                                      </span>
                                    </>
                                  )}
                                </div>
                                <button
                                  type="button"
                                  onClick={() => onClearMcq(activeMcq.id)}
                                  className="inline-flex items-center gap-1 text-xs font-semibold text-blue-600 hover:underline dark:text-blue-400"
                                >
                                  <RotateCcw className="h-3 w-3" />
                                  Refazer
                                </button>
                              </div>

                              <p className="text-sm leading-relaxed text-slate-700 dark:text-slate-300">
                                {activeMcq.gabaritoResumo}
                              </p>

                              <div className="space-y-1.5 border-t border-slate-200 pt-3.5 dark:border-slate-800">
                                <p className="text-xs font-semibold text-slate-500 dark:text-slate-400">
                                  Comentário de todas as alternativas
                                </p>
                                {activeMcq.optionExplanations.map((exp, ei) => (
                                  <p
                                    key={ei}
                                    className="text-xs leading-relaxed text-slate-600 dark:text-slate-300"
                                  >
                                    <span className="font-mono font-bold text-slate-900 dark:text-slate-100">
                                      {String.fromCharCode(65 + ei)}:{' '}
                                    </span>
                                    {exp}
                                  </p>
                                ))}
                              </div>

                              {activeMcq.solutionCode && (
                                <CodeBlock
                                  code={activeMcq.solutionCode}
                                  filename={`solucao.${subject.language === 'math' ? 'txt' : subject.language}`}
                                  onOpenPlayground={onOpenInPlayground}
                                />
                              )}
                            </div>
                          )}
                        </>
                      );
                    })()}

                    <div className="flex items-center justify-between border-t border-slate-200 pt-4 dark:border-slate-800">
                      <button
                        type="button"
                        disabled={mcqIdx <= 0}
                        onClick={() => setMcqIdx((i) => Math.max(0, i - 1))}
                        className="rounded-lg border border-slate-200 px-4 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 disabled:opacity-40 dark:border-slate-700 dark:text-slate-200 whitespace-nowrap"
                      >
                        ← Anterior
                      </button>
                      <button
                        type="button"
                        disabled={mcqIdx >= filteredMcqs.length - 1}
                        onClick={() => setMcqIdx((i) => Math.min(filteredMcqs.length - 1, i + 1))}
                        className="rounded-lg bg-blue-600 px-4 py-2 text-xs font-semibold text-white hover:bg-blue-500 disabled:opacity-40 whitespace-nowrap"
                      >
                        Próxima →
                      </button>
                    </div>
                  </article>
                ) : (
                  <div className="rounded-2xl border border-slate-200 bg-white p-10 text-center text-sm text-slate-500 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-400">
                    Selecione outro filtro para exibir questões.
                  </div>
                )}
              </div>
            </div>
          )}

          {mcqStudyMode === 'simulado' && (
            <div className="space-y-5">
              {!drillActive ? (
                <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
                  <div className="rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422]">
                    <p className="text-xs font-semibold text-blue-600 dark:text-blue-400">
                      Simulado Focado · 10 questões · 15 min
                    </p>
                    <h2 className="mt-1.5 text-xl font-bold text-slate-900 dark:text-slate-50">
                      Bateria do módulo atual (
                      {subject.modules.find((m) => m.key === cat)?.shortTitle})
                    </h2>
                    <p className="mt-2 text-sm text-slate-600 dark:text-slate-400">
                      Responda 10 questões cronometradas sem ver o gabarito imediato e receba o
                      relatório comentado ao concluir.
                    </p>
                    <button
                      type="button"
                      onClick={() => startQuickDrill('module')}
                      className="mt-5 inline-flex min-h-[42px] items-center gap-2 rounded-xl bg-blue-600 px-5 py-2 text-xs font-semibold text-white hover:bg-blue-500"
                    >
                      <Play className="h-3.5 w-3.5" />
                      Iniciar Simulado do Módulo
                    </button>
                  </div>

                  <div className="rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422]">
                    <p className="text-xs font-semibold text-violet-600 dark:text-violet-400">
                      Simulado Geral · 10 questões · 15 min
                    </p>
                    <h2 className="mt-1.5 text-xl font-bold text-slate-900 dark:text-slate-50">
                      Bateria Mista ({subject.modules.length} módulos de {subject.code})
                    </h2>
                    <p className="mt-2 text-sm text-slate-600 dark:text-slate-400">
                      Sorteia 10 questões entre todos os módulos de {subject.code} com relatório
                      final por assunto.
                    </p>
                    <button
                      type="button"
                      onClick={() => startQuickDrill('mixed')}
                      className="mt-5 inline-flex min-h-[42px] items-center gap-2 rounded-xl border border-slate-200 bg-slate-900 px-5 py-2 text-xs font-semibold text-white hover:bg-slate-800 dark:border-slate-700 dark:bg-[#111829]"
                    >
                      <Play className="h-3.5 w-3.5" />
                      Iniciar Simulado Misto
                    </button>
                  </div>
                </div>
              ) : (
                <div className="space-y-5">
                  <div className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422]">
                    <div className="flex items-center gap-3">
                      <button
                        type="button"
                        onClick={() => setDrillActive(false)}
                        className="rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-50 dark:border-slate-700 dark:text-slate-200"
                      >
                        Encerrar
                      </button>
                      <span className="text-xs font-semibold text-slate-700 dark:text-slate-200">
                        {drillScope === 'mixed'
                          ? `Simulado Rápido Misto (${subject.code})`
                          : 'Simulado Rápido do Módulo'}
                      </span>
                    </div>

                    <div className="flex items-center gap-3">
                      <div className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-slate-50 px-3 py-1.5 font-mono text-sm font-bold tabular-nums dark:border-slate-700 dark:bg-[#090D16]">
                        <Clock className="h-4 w-4 text-blue-500" />
                        {formatDrillClock(drillRemainingSec)}
                      </div>
                      {!drillSubmitted ? (
                        <button
                          type="button"
                          onClick={finishQuickDrill}
                          className="rounded-lg bg-blue-600 px-4 py-2 text-xs font-semibold text-white hover:bg-blue-500"
                        >
                          Finalizar e Corrigir
                        </button>
                      ) : (
                        <button
                          type="button"
                          onClick={() => startQuickDrill(drillScope)}
                          className="inline-flex items-center gap-1.5 rounded-lg bg-blue-600 px-4 py-2 text-xs font-semibold text-white hover:bg-blue-500"
                        >
                          <RotateCcw className="h-3.5 w-3.5" />
                          Nova Bateria
                        </button>
                      )}
                    </div>
                  </div>

                  {drillSubmitted && drillReport && (
                    <div className="space-y-4 rounded-2xl border border-blue-500/40 bg-blue-50/60 p-5 dark:bg-blue-950/30">
                      <div>
                        <p className="text-xs font-semibold text-blue-700 dark:text-blue-400">
                          Relatório Final por Assunto
                        </p>
                        <p className="mt-0.5 font-mono text-2xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
                          {drillReport.correct}/{drillReport.total} acertos ({drillReport.pct}%)
                        </p>
                      </div>

                      <div className="grid grid-cols-2 gap-2.5 sm:grid-cols-3 md:grid-cols-6">
                        {drillReport.byModule.map((m) => (
                          <div
                            key={m.label}
                            className="rounded-xl border border-slate-200 bg-white p-3 dark:border-slate-800 dark:bg-[#0E1422]"
                          >
                            <p className="text-xs font-semibold text-slate-700 dark:text-slate-200">
                              {m.label}
                            </p>
                            <p className="mt-1 font-mono text-sm font-bold tabular-nums text-blue-600 dark:text-blue-400">
                              {m.correct}/{m.total}
                            </p>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}

                  {activeDrillItem && (
                    <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 items-start">
                      <aside className="lg:col-span-3 rounded-2xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422]">
                        <p className="text-xs font-bold text-slate-900 dark:text-slate-100">
                          Questões ({drillItems.length})
                        </p>
                        <div className="mt-3 grid grid-cols-5 gap-1.5">
                          {drillItems.map((it, idx) => {
                            const picked = drillAnswers[it.question.id];
                            const hit = picked === it.question.correct;
                            let cls =
                              'border-slate-200 bg-slate-50 text-slate-700 dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-300';
                            if (drillSubmitted) {
                              cls = hit
                                ? 'border-emerald-500 bg-emerald-50 text-emerald-800 dark:bg-emerald-950/60 dark:text-emerald-300'
                                : 'border-rose-500 bg-rose-50 text-rose-800 dark:bg-rose-950/60 dark:text-rose-300';
                            } else if (picked !== undefined) {
                              cls =
                                'border-blue-500 bg-blue-50 text-blue-800 dark:bg-blue-950/60 dark:text-blue-300';
                            }
                            return (
                              <button
                                key={it.question.id}
                                type="button"
                                onClick={() => setDrillIdx(idx)}
                                className={`h-9 rounded-lg border font-mono text-xs font-semibold ${cls} ${
                                  idx === drillIdx ? 'ring-2 ring-blue-600' : ''
                                }`}
                              >
                                {idx + 1}
                              </button>
                            );
                          })}
                        </div>
                      </aside>

                      <article className="lg:col-span-9 min-w-0 space-y-5 rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422]">
                        <p className="text-xs font-medium text-slate-500 dark:text-slate-400">
                          Item {drillIdx + 1} de {drillItems.length} · {activeDrillItem.moduleTitle} ·{' '}
                          {activeDrillItem.question.level}
                        </p>
                        <h3 className="text-xl font-bold text-slate-900 dark:text-slate-50">
                          {activeDrillItem.question.title}
                        </h3>
                        <p className="text-sm sm:text-base leading-relaxed text-slate-700 dark:text-slate-200">
                          {activeDrillItem.question.stem}
                        </p>

                        {activeDrillItem.question.code && (
                          <CodeBlock
                            code={activeDrillItem.question.code}
                            filename={`simulado_rapido_${drillIdx + 1}.${subject.language === 'math' ? 'txt' : subject.language}`}
                            onOpenPlayground={onOpenInPlayground}
                          />
                        )}

                        <div className="space-y-2.5">
                          {activeDrillItem.question.options.map((opt, oi) => {
                            const picked = drillAnswers[activeDrillItem.question.id];
                            const selected = picked === oi;
                            const isCorr = activeDrillItem.question.correct === oi;
                            let cls =
                              'border-slate-200 bg-slate-50/70 hover:border-blue-400 text-slate-800 dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-200';
                            if (drillSubmitted) {
                              if (isCorr) {
                                cls =
                                  'border-emerald-500 bg-emerald-50 text-emerald-950 dark:bg-emerald-950/45 dark:text-emerald-100';
                              } else if (selected) {
                                cls =
                                  'border-rose-500 bg-rose-50 text-rose-950 dark:bg-rose-950/45 dark:text-rose-100';
                              }
                            } else if (selected) {
                              cls =
                                'border-blue-600 bg-blue-50 text-blue-950 dark:border-blue-500 dark:bg-blue-950/60 dark:text-blue-100';
                            }

                            return (
                              <button
                                key={oi}
                                type="button"
                                disabled={drillSubmitted}
                                onClick={() =>
                                  setDrillAnswers((prev) => ({
                                    ...prev,
                                    [activeDrillItem.question.id]: oi,
                                  }))
                                }
                                className={`flex w-full items-start gap-3 rounded-xl border px-4 py-3 text-left text-sm transition-colors ${cls}`}
                              >
                                <span className="pt-0.5 font-mono text-xs font-bold shrink-0">
                                  {String.fromCharCode(65 + oi)})
                                </span>
                                <span className="flex-1">{opt}</span>
                              </button>
                            );
                          })}
                        </div>

                        {drillSubmitted && (
                          <div className="rounded-xl border border-slate-200 bg-slate-50 p-4 text-sm dark:border-slate-800 dark:bg-[#090D16]">
                            <p className="font-bold text-slate-900 dark:text-slate-100">
                              Gabarito: Alternativa{' '}
                              {String.fromCharCode(65 + activeDrillItem.question.correct)}
                            </p>
                            <p className="mt-1 text-slate-700 dark:text-slate-300">
                              {activeDrillItem.question.gabaritoResumo}
                            </p>
                          </div>
                        )}

                        <div className="flex justify-between border-t border-slate-200 pt-4 dark:border-slate-800">
                          <button
                            type="button"
                            disabled={drillIdx === 0}
                            onClick={() => setDrillIdx((i) => Math.max(0, i - 1))}
                            className="rounded-lg border border-slate-200 px-4 py-2 text-xs font-semibold disabled:opacity-40 dark:border-slate-700"
                          >
                            ← Anterior
                          </button>
                          <button
                            type="button"
                            disabled={drillIdx >= drillItems.length - 1}
                            onClick={() =>
                              setDrillIdx((i) => Math.min(drillItems.length - 1, i + 1))
                            }
                            className="rounded-lg bg-blue-600 px-4 py-2 text-xs font-semibold text-white disabled:opacity-40"
                          >
                            Próxima →
                          </button>
                        </div>
                      </article>
                    </div>
                  )}
                </div>
              )}
            </div>
          )}
        </div>
      )}

      {/* MODE 2: CERTO / ERRADO */}
      {mode === 'ce' && (
        <div className="space-y-5">
          <div className="flex flex-wrap gap-2">
            <button
              type="button"
              onClick={() => setCeCatFilter('all')}
              className={`rounded-lg border px-3.5 py-1.5 text-xs font-semibold transition-colors whitespace-nowrap ${
                ceCatFilter === 'all'
                  ? 'border-blue-600 bg-blue-600 text-white'
                  : 'border-slate-200 bg-white text-slate-600 hover:bg-slate-50 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300'
              }`}
            >
              Todos ({data.certoErrado.length})
            </button>
            {ceCategories.map(([categoryName, count]) => (
              <button
                key={categoryName}
                type="button"
                onClick={() => setCeCatFilter(categoryName)}
                className={`rounded-lg border px-3.5 py-1.5 text-xs font-semibold capitalize transition-colors whitespace-nowrap ${
                  ceCatFilter === categoryName
                    ? 'border-blue-600 bg-blue-600 text-white'
                    : 'border-slate-200 bg-white text-slate-600 hover:bg-slate-50 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300'
                }`}
              >
                {categoryName} ({count})
              </button>
            ))}
          </div>

          <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
            {filteredCe.map((item, idx) => {
              const picked = progress.answeredCe[item.id];
              const answered = picked !== undefined;
              const isCorrect = picked === item.answer;

              return (
                <article
                  key={item.id}
                  className="flex flex-col justify-between rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]"
                >
                  <div>
                    <p className="text-xs font-medium text-slate-500 dark:text-slate-400">
                      Item {idx + 1} · {item.category} · {item.subtopic}
                    </p>
                    <p className="mt-2.5 text-sm font-medium leading-relaxed text-slate-900 dark:text-slate-100">
                      {item.statement}
                    </p>
                  </div>

                  <div className="mt-4 space-y-3">
                    <div className="grid grid-cols-2 gap-2.5">
                      {[
                        { val: true, label: 'Certo' },
                        { val: false, label: 'Errado' },
                      ].map((btn) => {
                        const isChosen = picked === btn.val;
                        return (
                          <button
                            key={btn.label}
                            type="button"
                            onClick={() => onRecordCe(item.id, btn.val)}
                            className={`min-h-[40px] rounded-lg border text-xs font-semibold transition-colors ${
                              isChosen
                                ? isCorrect
                                  ? 'border-emerald-500 bg-emerald-50 text-emerald-800 dark:bg-emerald-950/60 dark:text-emerald-300'
                                  : 'border-rose-500 bg-rose-50 text-rose-800 dark:bg-rose-950/60 dark:text-rose-300'
                                : 'border-slate-200 bg-slate-50 text-slate-700 hover:bg-slate-100 dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-300'
                            }`}
                          >
                            {btn.label}
                          </button>
                        );
                      })}
                    </div>

                    {answered && (
                      <div className="rounded-xl border border-slate-200 bg-slate-50 p-3.5 text-xs leading-relaxed text-slate-700 dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-300">
                        <p className="font-bold text-slate-900 dark:text-slate-100">
                          Gabarito: {item.answer ? 'Certo' : 'Errado'} ·{' '}
                          {isCorrect ? 'Você acertou' : 'Ponto de revisão'}
                        </p>
                        <p className="mt-1">{item.keyPoint}</p>
                      </div>
                    )}
                  </div>
                </article>
              );
            })}
          </div>
        </div>
      )}

      {/* MODE 3: CLASSICAL RESOLVED PROBLEMS */}
      {mode === 'classical' && (
        <div className="space-y-6">
          {data.classical.map((prob, idx) => (
            <article
              key={prob.id}
              className="space-y-4 rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422]"
            >
              <div>
                <p className="text-xs font-semibold text-blue-600 dark:text-blue-400">
                  Clássico {String(idx + 1).padStart(2, '0')} · {prob.module} · {prob.source}
                </p>
                <h2 className="mt-1 text-lg font-bold text-slate-900 dark:text-slate-50">
                  {prob.title}
                </h2>
                <p className="mt-2 text-sm leading-relaxed text-slate-700 dark:text-slate-300">
                  {prob.problem}
                </p>
              </div>

              <div className="rounded-xl border border-slate-200 bg-slate-50 p-4 text-sm text-slate-700 dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-300">
                <strong className="text-slate-900 dark:text-slate-100">Estratégia: </strong>
                {prob.idea}
              </div>

              <CodeBlock
                code={prob.code}
                filename={`classico_${idx + 1}.${subject.language === 'math' ? 'txt' : subject.language}`}
                onOpenPlayground={onOpenInPlayground}
              />

              {prob.trace && (
                <div className="rounded-xl border border-slate-200 bg-slate-50 p-4 font-mono text-xs leading-relaxed text-slate-700 whitespace-pre-wrap dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-300">
                  {prob.trace}
                </div>
              )}
            </article>
          ))}
        </div>
      )}
    </div>
  );
}
