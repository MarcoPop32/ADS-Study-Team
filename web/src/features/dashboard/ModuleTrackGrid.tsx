import { BookOpen, CheckCircle2, ListChecks } from 'lucide-react';
import type { ModuleAnalytics } from '../../hooks/useStudyAnalytics';
import type { SubjectMeta } from '../../types/study';
import { ProgressBar } from '../../components/ui/ProgressBar';

interface ModuleTrackGridProps {
  subject: SubjectMeta;
  moduleStats: ModuleAnalytics[];
  onOpenModule: (moduleKey: string, topicId?: string) => void;
  onOpenQuestions: (moduleKey: string) => void;
}

export function ModuleTrackGrid({
  subject,
  moduleStats,
  onOpenModule,
  onOpenQuestions,
}: ModuleTrackGridProps) {
  return (
    <div className="space-y-10">
      {subject.fronts.map((front) => {
        const frontModules = moduleStats.filter((m) => m.meta.front === front.id);
        return (
          <section key={front.id} className="space-y-4">
            <div className="border-b border-slate-200 pb-3.5 dark:border-slate-800">
              <p className={`text-xs font-semibold ${subject.accent.text}`}>{front.shortLabel}</p>
              <h2 className="mt-0.5 text-xl sm:text-2xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
                {front.label}
              </h2>
            </div>

            <div className="grid grid-cols-1 gap-5 md:grid-cols-3">
              {frontModules.map((mod) => {
                const { meta, doneTopics, totalTopics, topicPct, mcqs } = mod;
                return (
                  <article
                    key={meta.key}
                    className="flex flex-col justify-between overflow-hidden rounded-2xl border border-slate-200 bg-white transition-colors hover:border-slate-300 dark:border-slate-800 dark:bg-[#0E1422] dark:hover:border-slate-700"
                  >
                    <div className={`h-1 w-full ${meta.accentBar}`} />
                    <div className="flex flex-1 flex-col justify-between p-5 sm:p-6">
                      <div>
                        <div className="flex items-center justify-between text-xs">
                          <span className={`font-mono font-bold ${meta.accentText}`}>
                            Módulo {meta.order}
                          </span>
                          <span className="font-mono text-slate-500 dark:text-slate-400 tabular-nums">
                            {totalTopics} aulas · {mcqs.length} Q
                          </span>
                        </div>

                        <h3 className="mt-2 text-lg font-bold text-slate-900 dark:text-slate-50">
                          {meta.title}
                        </h3>
                        <p className="mt-1.5 text-sm leading-relaxed text-slate-600 dark:text-slate-400">
                          {meta.subtitle}
                        </p>
                      </div>

                      <div className="mt-5 space-y-4">
                        <div>
                          <div className="mb-1.5 flex items-center justify-between text-xs">
                            <span className="text-slate-500 dark:text-slate-400">
                              {doneTopics === totalTopics && totalTopics > 0 ? (
                                <span className="inline-flex items-center gap-1 font-semibold text-emerald-600 dark:text-emerald-400">
                                  <CheckCircle2 className="h-3.5 w-3.5" />
                                  Módulo concluído
                                </span>
                              ) : (
                                'Progresso das aulas'
                              )}
                            </span>
                            <span className="font-mono font-semibold tabular-nums text-slate-700 dark:text-slate-200">
                              {doneTopics}/{totalTopics} ({topicPct}%)
                            </span>
                          </div>
                          <ProgressBar value={topicPct} barClassName={meta.accentBar} height="sm" />
                        </div>

                        <div className="grid grid-cols-2 gap-2.5">
                          <button
                            type="button"
                            onClick={() => onOpenModule(meta.key)}
                            className="inline-flex min-h-[40px] items-center justify-center gap-1.5 rounded-lg bg-slate-900 px-3 py-2 text-xs font-semibold text-white hover:bg-slate-800 dark:bg-blue-600 dark:hover:bg-blue-500 transition-colors whitespace-nowrap"
                          >
                            <BookOpen className="h-3.5 w-3.5" />
                            Aulas
                          </button>
                          <button
                            type="button"
                            onClick={() => onOpenQuestions(meta.key)}
                            className="inline-flex min-h-[40px] items-center justify-center gap-1.5 rounded-lg border border-slate-200 bg-slate-50 px-3 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-100 dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-200 dark:hover:bg-slate-800 transition-colors whitespace-nowrap"
                          >
                            <ListChecks className="h-3.5 w-3.5" />
                            Questões
                          </button>
                        </div>
                      </div>
                    </div>
                  </article>
                );
              })}
            </div>
          </section>
        );
      })}
    </div>
  );
}
