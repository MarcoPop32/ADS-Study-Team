import { useState } from 'react';
import { ArrowRight, CheckCircle2, Flame, Settings2, Target } from 'lucide-react';
import type { AtpModuleKey, DailyGoalState } from '../../types/study';
import type { RecommendedReviewItem } from '../../hooks/useStudyAnalytics';
import { ProgressBar } from '../../components/ui/ProgressBar';

interface DailyMissionCardProps {
  streakDays: number;
  dailyGoal: DailyGoalState;
  recommendedReviews: RecommendedReviewItem[];
  onUpdateTargets: (lessonsTarget: number, questionsTarget: number) => void;
  onOpenLesson: (moduleKey: AtpModuleKey, topicId: string) => void;
  onOpenQuestion: (moduleKey: AtpModuleKey, questionId: string) => void;
}

/**
 * Compact "Lock In" / daily mission card inspired by high-retention study dashboards.
 */
export function DailyMissionCard({
  streakDays,
  dailyGoal,
  recommendedReviews,
  onUpdateTargets,
  onOpenLesson,
  onOpenQuestion,
}: DailyMissionCardProps) {
  const [editing, setEditing] = useState(false);
  const [lessonsInput, setLessonsInput] = useState(dailyGoal.lessonsTarget);
  const [questionsInput, setQuestionsInput] = useState(dailyGoal.questionsTarget);

  const lessonsPct = Math.min(
    100,
    Math.round((dailyGoal.lessonsDoneToday / Math.max(1, dailyGoal.lessonsTarget)) * 100),
  );
  const questionsPct = Math.min(
    100,
    Math.round((dailyGoal.questionsDoneToday / Math.max(1, dailyGoal.questionsTarget)) * 100),
  );

  const dailyDone = lessonsPct >= 100 && questionsPct >= 100;

  return (
    <section className="flex h-full flex-col justify-between rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422]">
      <div>
        <div className="flex items-center justify-between gap-2">
          <div className="flex items-center gap-2">
            <Target className="h-4 w-4 text-blue-600 dark:text-blue-400" />
            <h2 className="text-base font-bold text-slate-900 dark:text-slate-50">
              Lock In · Meta Diária
            </h2>
          </div>

          <div className="flex items-center gap-2">
            <span className="inline-flex items-center gap-1 rounded-lg border border-amber-500/30 bg-amber-50 px-2.5 py-1 font-mono text-xs font-bold text-amber-700 dark:bg-amber-950/40 dark:text-amber-300">
              <Flame className="h-3.5 w-3.5" />
              {streakDays}d seguidos
            </span>
            <button
              type="button"
              onClick={() => {
                setLessonsInput(dailyGoal.lessonsTarget);
                setQuestionsInput(dailyGoal.questionsTarget);
                setEditing((v) => !v);
              }}
              aria-label="Ajustar meta diária"
              className="inline-flex h-8 w-8 items-center justify-center rounded-lg border border-slate-200 text-slate-500 hover:bg-slate-100 dark:border-slate-800 dark:text-slate-400 dark:hover:bg-slate-800"
            >
              <Settings2 className="h-3.5 w-3.5" />
            </button>
          </div>
        </div>

        {editing ? (
          <div className="mt-4 space-y-3 rounded-xl border border-slate-200 bg-slate-50 p-3.5 text-xs dark:border-slate-800 dark:bg-[#090D16]">
            <div className="grid grid-cols-2 gap-3">
              <label className="block">
                <span className="font-medium text-slate-600 dark:text-slate-300">Aulas / dia</span>
                <input
                  type="number"
                  min={1}
                  max={15}
                  value={lessonsInput}
                  onChange={(e) => setLessonsInput(Number(e.target.value) || 1)}
                  className="mt-1 w-full rounded-lg border border-slate-300 bg-white px-2.5 py-1.5 font-mono text-xs dark:border-slate-700 dark:bg-[#0E1422]"
                />
              </label>
              <label className="block">
                <span className="font-medium text-slate-600 dark:text-slate-300">Questões / dia</span>
                <input
                  type="number"
                  min={1}
                  max={50}
                  value={questionsInput}
                  onChange={(e) => setQuestionsInput(Number(e.target.value) || 1)}
                  className="mt-1 w-full rounded-lg border border-slate-300 bg-white px-2.5 py-1.5 font-mono text-xs dark:border-slate-700 dark:bg-[#0E1422]"
                />
              </label>
            </div>
            <div className="flex justify-end gap-2">
              <button
                type="button"
                onClick={() => setEditing(false)}
                className="rounded-md px-2.5 py-1 text-xs font-medium text-slate-500 hover:text-slate-800 dark:text-slate-400"
              >
                Cancelar
              </button>
              <button
                type="button"
                onClick={() => {
                  onUpdateTargets(lessonsInput, questionsInput);
                  setEditing(false);
                }}
                className="rounded-md bg-blue-600 px-3 py-1 text-xs font-semibold text-white hover:bg-blue-500"
              >
                Salvar meta
              </button>
            </div>
          </div>
        ) : (
          <div className="mt-4 space-y-3">
            <div>
              <div className="mb-1 flex items-center justify-between text-xs">
                <span className="text-slate-600 dark:text-slate-300">Aulas de hoje</span>
                <span className="font-mono font-semibold tabular-nums text-slate-900 dark:text-slate-100">
                  {dailyGoal.lessonsDoneToday}/{dailyGoal.lessonsTarget}
                </span>
              </div>
              <ProgressBar
                value={lessonsPct}
                barClassName={lessonsPct >= 100 ? 'bg-emerald-500' : 'bg-blue-600 dark:bg-blue-500'}
                height="sm"
              />
            </div>

            <div>
              <div className="mb-1 flex items-center justify-between text-xs">
                <span className="text-slate-600 dark:text-slate-300">Questões de hoje</span>
                <span className="font-mono font-semibold tabular-nums text-slate-900 dark:text-slate-100">
                  {dailyGoal.questionsDoneToday}/{dailyGoal.questionsTarget}
                </span>
              </div>
              <ProgressBar
                value={questionsPct}
                barClassName={questionsPct >= 100 ? 'bg-emerald-500' : 'bg-violet-500'}
                height="sm"
              />
            </div>

            {dailyDone && (
              <p className="inline-flex items-center gap-1.5 text-xs font-semibold text-emerald-600 dark:text-emerald-400">
                <CheckCircle2 className="h-3.5 w-3.5" />
                Meta diária batida! Excelente ritmo.
              </p>
            )}
          </div>
        )}
      </div>

      {/* Recommended Next Reviews */}
      <div className="mt-5 border-t border-slate-200 pt-4 dark:border-slate-800">
        <p className="text-[11px] font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
          Próximas revisões recomendadas
        </p>

        {recommendedReviews.length === 0 ? (
          <p className="mt-2 text-xs text-slate-500 dark:text-slate-400">
            Todas as revisões em dia. Continue avançando na trilha!
          </p>
        ) : (
          <div className="mt-2.5 space-y-1.5">
            {recommendedReviews.slice(0, 3).map((item) => (
              <button
                key={item.id}
                type="button"
                onClick={() => {
                  if (item.kind === 'next_lesson') {
                    onOpenLesson(item.moduleKey, item.targetId);
                  } else {
                    onOpenQuestion(item.moduleKey, item.targetId);
                  }
                }}
                className="flex w-full items-center justify-between gap-3 rounded-xl border border-slate-200/80 bg-slate-50/70 px-3 py-2 text-left hover:border-blue-500/50 hover:bg-blue-50/40 dark:border-slate-800 dark:bg-[#090D16] dark:hover:border-blue-500/50 transition-colors"
              >
                <div className="min-w-0 flex-1">
                  <p className="truncate text-xs font-semibold text-slate-900 dark:text-slate-100">
                    {item.title}
                  </p>
                  <p className="truncate text-[11px] text-slate-500 dark:text-slate-400">
                    {item.subtitle}
                  </p>
                </div>
                <ArrowRight className="h-3.5 w-3.5 shrink-0 text-slate-400" />
              </button>
            ))}
          </div>
        )}
      </div>
    </section>
  );
}
