import { ArrowRight } from 'lucide-react';
import type { ModuleAnalytics } from '../../hooks/useStudyAnalytics';
import type { AppSection, SubjectMeta } from '../../types/study';
import { ProgressBar } from '../../components/ui/ProgressBar';

interface PerformanceStripProps {
  subject: SubjectMeta;
  completedCount: number;
  totalTopics: number;
  overallPct: number;
  totalAnsweredMcqs: number;
  totalMcqs: number;
  overallAccuracyPct: number;
  simuladosCount: number;
  simuladosDoneCount: number;
  simuladosAvgPct: number;
  level: number;
  xp: number;
  levelProgressPct: number;
  moduleStats: ModuleAnalytics[];
  onNavigate: (section: AppSection) => void;
  onOpenQuestions: (moduleKey: string) => void;
}

export function PerformanceStrip({
  subject,
  completedCount,
  totalTopics,
  overallPct,
  totalAnsweredMcqs,
  totalMcqs,
  overallAccuracyPct,
  simuladosCount,
  simuladosDoneCount,
  simuladosAvgPct,
  level,
  xp,
  levelProgressPct,
  moduleStats,
  onNavigate,
  onOpenQuestions,
}: PerformanceStripProps) {
  return (
    <section aria-label="Métricas de desempenho" className="space-y-4">
      <div className="grid grid-cols-2 gap-4 lg:grid-cols-4">
        <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]">
          <p className="text-xs font-medium text-slate-500 dark:text-slate-400">
            Aulas concluídas ({subject.code})
          </p>
          <p className="mt-1.5 font-mono text-2xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
            {completedCount}/{totalTopics}
          </p>
          <div className="mt-2.5">
            <ProgressBar value={overallPct} barClassName={subject.accent.bar} height="xs" />
          </div>
        </div>

        <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]">
          <p className="text-xs font-medium text-slate-500 dark:text-slate-400">
            Taxa de acerto (Banco)
          </p>
          <p className="mt-1.5 font-mono text-2xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
            {totalAnsweredMcqs > 0 ? `${overallAccuracyPct}%` : '—'}
          </p>
          <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
            {totalAnsweredMcqs}/{totalMcqs} questões A–E
          </p>
        </div>

        <button
          type="button"
          onClick={() => onNavigate('simulados')}
          className="rounded-2xl border border-slate-200 bg-white p-5 text-left transition-colors hover:border-blue-500/50 dark:border-slate-800 dark:bg-[#0E1422]"
        >
          <p className="text-xs font-medium text-slate-500 dark:text-slate-400">
            Evolução em simulados
          </p>
          <p className="mt-1.5 font-mono text-2xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
            {simuladosDoneCount > 0 ? `${simuladosAvgPct}%` : `${simuladosCount} provas`}
          </p>
          <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
            {simuladosDoneCount > 0
              ? `Média em ${simuladosDoneCount} tentativa(s)`
              : 'Iniciar primeiro simulado →'}
          </p>
        </button>

        <button
          type="button"
          onClick={() => onNavigate('desempenho')}
          className="rounded-2xl border border-slate-200 bg-white p-5 text-left transition-colors hover:border-blue-500/50 dark:border-slate-800 dark:bg-[#0E1422]"
        >
          <p className="text-xs font-medium text-slate-500 dark:text-slate-400">
            Nível & Experiência
          </p>
          <p className={`mt-1.5 font-mono text-2xl font-bold tabular-nums ${subject.accent.text}`}>
            Nv. {level} · {xp} XP
          </p>
          <div className="mt-2.5">
            <ProgressBar value={levelProgressPct} barClassName={subject.accent.bar} height="xs" />
          </div>
        </button>
      </div>

      {/* Topic Accuracy Strip */}
      <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]">
        <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-200 pb-3 dark:border-slate-800">
          <p className="text-xs font-bold uppercase tracking-wider text-slate-600 dark:text-slate-300">
            Acurácia por Tópico em {subject.code}
          </p>
          <button
            type="button"
            onClick={() => onNavigate('desempenho')}
            className="inline-flex items-center gap-1 text-xs font-semibold text-blue-600 hover:underline dark:text-blue-400"
          >
            <span>Ver relatório completo</span>
            <ArrowRight className="h-3 w-3" />
          </button>
        </div>

        <div className="mt-4 grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-6">
          {moduleStats.map((mod) => (
            <button
              key={mod.meta.key}
              type="button"
              onClick={() => onOpenQuestions(mod.meta.key)}
              className="rounded-xl border border-slate-200/80 bg-slate-50/70 p-3 text-left transition-colors hover:border-blue-500/50 dark:border-slate-800 dark:bg-[#090D16]"
            >
              <div className="flex items-center justify-between text-xs">
                <span className="truncate font-semibold text-slate-800 dark:text-slate-200">
                  {mod.meta.shortTitle}
                </span>
                <span className="font-mono font-bold tabular-nums text-slate-900 dark:text-slate-50">
                  {mod.answeredMcqs > 0 ? `${mod.accuracyPct}%` : '—'}
                </span>
              </div>
              <div className="mt-2">
                <ProgressBar
                  value={mod.answeredMcqs > 0 ? mod.accuracyPct : 0}
                  barClassName={mod.meta.accentBar}
                  height="xs"
                />
              </div>
              <p className="mt-1.5 font-mono text-[10px] tabular-nums text-slate-500 dark:text-slate-400">
                {mod.correctMcqs}/{mod.answeredMcqs} acertos
              </p>
            </button>
          ))}
        </div>
      </div>
    </section>
  );
}
