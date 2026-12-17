import type {
  AppSection,
  NormalizedSubjectData,
  StudyProgressState,
  SubjectKey,
  SubjectMeta,
} from '../../types/study';
import { useStudyAnalytics } from '../../hooks/useStudyAnalytics';
import { ProgressBar } from '../../components/ui/ProgressBar';
import { SubjectComingSoon } from '../../components/ui/SubjectComingSoon';
import { SubjectIcon } from '../../components/ui/SubjectIcon';
import { ContinueCard } from './ContinueCard';
import { DailyMissionCard } from './DailyMissionCard';
import { PerformanceStrip } from './PerformanceStrip';
import { ModuleTrackGrid } from './ModuleTrackGrid';

interface DashboardViewProps {
  subject: SubjectMeta;
  data: NormalizedSubjectData | undefined;
  subjectDataMap: Partial<Record<SubjectKey, NormalizedSubjectData>>;
  progress: StudyProgressState;
  onSelectSubject: (subjectKey: SubjectKey) => void;
  onOpenModule: (moduleKey: string, topicId?: string) => void;
  onOpenQuestions: (moduleKey: string, questionId?: string) => void;
  onNavigate: (section: AppSection) => void;
  onUpdateDailyGoalTargets: (lessonsTarget: number, questionsTarget: number) => void;
}

export function DashboardView({
  subject,
  data,
  subjectDataMap,
  progress,
  onSelectSubject,
  onOpenModule,
  onOpenQuestions,
  onNavigate,
  onUpdateDailyGoalTargets,
}: DashboardViewProps) {
  const analytics = useStudyAnalytics(subject.key, data, subjectDataMap, progress);

  return (
    <div className="space-y-8">
      {/* Compact Hub Subject Switcher & Aggregate Overview */}
      <section
        aria-label="Matérias do ADS Study Hub"
        className="rounded-2xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422]"
      >
        <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
          <p className="text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
            Hub Multimateria · 1º e 2º Período
          </p>
          <span className="font-mono text-[11px] text-slate-500 dark:text-slate-400">
            Matéria ativa: <strong className={subject.accent.text}>{subject.code}</strong>
          </span>
        </div>

        <div className="grid grid-cols-2 gap-2.5 sm:grid-cols-3 lg:grid-cols-5">
          {analytics.hubProgress.map(({ meta, completedTopics, totalTopics, topicPct }) => {
            const isCurr = meta.key === subject.key;
            return (
              <button
                key={meta.key}
                type="button"
                onClick={() => onSelectSubject(meta.key)}
                className={`flex flex-col justify-between rounded-xl border p-3 text-left transition-colors ${
                  isCurr
                    ? `${meta.accent.border} bg-slate-50/90 dark:bg-[#131C30]`
                    : 'border-slate-200/80 bg-slate-50/50 hover:border-slate-300 dark:border-slate-800 dark:bg-[#090D16] dark:hover:border-slate-700'
                }`}
              >
                <div className="flex items-center justify-between gap-1.5">
                  <span
                    className={`inline-flex items-center gap-1 rounded border px-1.5 py-0.5 font-mono text-[10px] font-bold ${meta.accent.badge}`}
                  >
                    <SubjectIcon name={meta.icon} className="h-3 w-3" />
                    {meta.code}
                  </span>
                  <span className="font-mono text-[10px] text-slate-400">{meta.period}</span>
                </div>

                <p className="mt-2 truncate text-xs font-semibold text-slate-800 dark:text-slate-100">
                  {meta.shortTitle}
                </p>

                <div className="mt-2 space-y-1">
                  <ProgressBar
                    value={meta.ready ? topicPct : 0}
                    barClassName={meta.accent.bar}
                    height="xs"
                  />
                  <p className="font-mono text-[10px] tabular-nums text-slate-500 dark:text-slate-400">
                    {meta.ready ? `${completedTopics}/${totalTopics} aulas` : 'Ementa pronta'}
                  </p>
                </div>
              </button>
            );
          })}
        </div>
      </section>

      {!subject.ready || !data ? (
        <SubjectComingSoon subject={subject} onSwitchSubject={onSelectSubject} />
      ) : (
        <>
          {/* Top Hero Row: Continue Card + Daily Lock In / Mission */}
          <div className="grid grid-cols-1 items-stretch gap-5 lg:grid-cols-12">
            <div className="lg:col-span-7">
              <ContinueCard
                subject={subject}
                progress={progress}
                moduleStats={analytics.moduleStats}
                onOpenModule={onOpenModule}
                onOpenQuestions={(modKey) => onOpenQuestions(modKey)}
              />
            </div>
            <div className="lg:col-span-5">
              <DailyMissionCard
                streakDays={progress.streakDays}
                dailyGoal={progress.dailyGoal}
                recommendedReviews={analytics.recommendedReviews}
                onUpdateTargets={onUpdateDailyGoalTargets}
                onOpenLesson={onOpenModule}
                onOpenQuestion={(modKey, qId) => onOpenQuestions(modKey, qId)}
              />
            </div>
          </div>

          {/* KPIs + Module Accuracy Strip */}
          <PerformanceStrip
            subject={subject}
            completedCount={analytics.completedCount}
            totalTopics={analytics.totalTopics}
            overallPct={analytics.overallPct}
            totalAnsweredMcqs={analytics.totalAnsweredMcqs}
            totalMcqs={analytics.totalMcqs}
            overallAccuracyPct={analytics.overallAccuracyPct}
            simuladosCount={analytics.simuladosCount}
            simuladosDoneCount={analytics.simuladosSummary.count}
            simuladosAvgPct={analytics.simuladosSummary.avgPct}
            level={analytics.level}
            xp={progress.xp}
            levelProgressPct={analytics.levelProgressPct}
            moduleStats={analytics.moduleStats}
            onNavigate={onNavigate}
            onOpenQuestions={(modKey) => onOpenQuestions(modKey)}
          />

          {/* Full 6-Module Curriculum Grid */}
          <ModuleTrackGrid
            subject={subject}
            moduleStats={analytics.moduleStats}
            onOpenModule={onOpenModule}
            onOpenQuestions={(modKey) => onOpenQuestions(modKey)}
          />
        </>
      )}
    </div>
  );
}
