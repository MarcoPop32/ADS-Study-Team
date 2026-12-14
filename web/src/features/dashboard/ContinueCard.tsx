import { ArrowRight, BookOpen, ListChecks, PlayCircle } from 'lucide-react';
import {
  ATP_MODULES,
  type AtpModuleKey,
  type StudyProgressState,
} from '../../types/study';
import type { ModuleAnalytics } from '../../hooks/useStudyAnalytics';
import { ProgressBar } from '../../components/ui/ProgressBar';

interface ContinueCardProps {
  progress: StudyProgressState;
  moduleStats: ModuleAnalytics[];
  onOpenModule: (moduleKey: AtpModuleKey, topicId?: string) => void;
  onOpenQuestions: (moduleKey: AtpModuleKey) => void;
}

/**
 * Primary hero card inside the Student Dashboard ("Continuar de onde parei").
 */
export function ContinueCard({
  progress,
  moduleStats,
  onOpenModule,
  onOpenQuestions,
}: ContinueCardProps) {
  const targetKey: AtpModuleKey = progress.lastVisited?.moduleKey ?? 'ponteiros';
  const modStat = moduleStats.find((m) => m.meta.key === targetKey) ?? moduleStats[0];
  const modMeta = modStat?.meta ?? ATP_MODULES[3];

  const resumeTopicId =
    progress.lastVisited?.topicId ?? modStat?.nextPendingTopic?.id ?? modStat?.topics[0]?.id;
  const resumeLabel = progress.lastVisited?.label
    ? progress.lastVisited.label
    : modStat?.nextPendingTopic
      ? `${modMeta.shortTitle} · ${modStat.nextPendingTopic.num} ${modStat.nextPendingTopic.title}`
      : modMeta.title;

  const pct = modStat?.topicPct ?? 0;
  const doneCount = modStat?.doneTopics ?? 0;
  const totalCount = modStat?.totalTopics ?? 0;

  return (
    <section className="relative overflow-hidden rounded-2xl border border-slate-200 bg-white p-6 sm:p-7 dark:border-slate-800 dark:bg-[#0E1422]">
      <div className={`absolute inset-x-0 top-0 h-1 ${modMeta.accentBar}`} />

      <div className="flex flex-wrap items-center justify-between gap-2">
        <span className="inline-flex items-center gap-1.5 rounded-full border border-blue-500/30 bg-blue-50 px-2.5 py-1 text-[11px] font-semibold text-blue-700 dark:bg-blue-950/50 dark:text-blue-300">
          <PlayCircle className="h-3.5 w-3.5" />
          {progress.lastVisited ? 'Continuar de onde parei' : 'Próximo passo recomendado'}
        </span>
        <span className={`font-mono text-xs font-bold ${modMeta.accentText}`}>
          {modMeta.frontLabel}
        </span>
      </div>

      <h1 className="mt-4 text-xl sm:text-2xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
        {resumeLabel}
      </h1>
      <p className="mt-1.5 text-sm text-slate-600 dark:text-slate-400">
        {modMeta.subtitle}
      </p>

      <div className="mt-5 rounded-xl border border-slate-200/80 bg-slate-50/80 p-4 dark:border-slate-800 dark:bg-[#090D16]">
        <div className="mb-2 flex items-center justify-between text-xs">
          <span className="font-medium text-slate-600 dark:text-slate-300">
            Progresso em {modMeta.title}
          </span>
          <span className="font-mono font-bold tabular-nums text-slate-900 dark:text-slate-100">
            {doneCount}/{totalCount} aulas ({pct}%)
          </span>
        </div>
        <ProgressBar value={pct} barClassName={modMeta.accentBar} height="md" />
      </div>

      <div className="mt-5 flex flex-wrap items-center gap-3">
        <button
          type="button"
          onClick={() => onOpenModule(targetKey, resumeTopicId)}
          className="inline-flex min-h-[42px] items-center gap-2 rounded-xl bg-blue-600 px-5 py-2.5 text-xs sm:text-sm font-semibold text-white hover:bg-blue-500 transition-colors whitespace-nowrap"
        >
          <BookOpen className="h-4 w-4" />
          <span>{progress.lastVisited ? 'Retomar aula em 1 clique' : 'Iniciar módulo agora'}</span>
          <ArrowRight className="h-4 w-4" />
        </button>

        <button
          type="button"
          onClick={() => onOpenQuestions(targetKey)}
          className="inline-flex min-h-[42px] items-center gap-2 rounded-xl border border-slate-200 bg-white px-4 py-2.5 text-xs sm:text-sm font-semibold text-slate-700 hover:bg-slate-50 dark:border-slate-700 dark:bg-[#111829] dark:text-slate-200 dark:hover:bg-slate-800 transition-colors whitespace-nowrap"
        >
          <ListChecks className="h-4 w-4 text-blue-600 dark:text-blue-400" />
          <span>Questões de {modMeta.shortTitle}</span>
        </button>
      </div>
    </section>
  );
}
