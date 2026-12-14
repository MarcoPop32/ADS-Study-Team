import type {
  AppSection,
  Atp1Dataset,
  Atp2Dataset,
  AtpModuleKey,
  StudyProgressState,
} from '../../types/study';
import { useStudyAnalytics } from '../../hooks/useStudyAnalytics';
import { ContinueCard } from './ContinueCard';
import { DailyMissionCard } from './DailyMissionCard';
import { PerformanceStrip } from './PerformanceStrip';
import { ModuleTrackGrid } from './ModuleTrackGrid';

interface DashboardViewProps {
  atp1: Atp1Dataset;
  atp2: Atp2Dataset;
  progress: StudyProgressState;
  onOpenModule: (moduleKey: AtpModuleKey, topicId?: string) => void;
  onOpenQuestions: (moduleKey: AtpModuleKey, questionId?: string) => void;
  onNavigate: (section: AppSection) => void;
  onUpdateDailyGoalTargets: (lessonsTarget: number, questionsTarget: number) => void;
}

export function DashboardView({
  atp1,
  atp2,
  progress,
  onOpenModule,
  onOpenQuestions,
  onNavigate,
  onUpdateDailyGoalTargets,
}: DashboardViewProps) {
  const analytics = useStudyAnalytics(atp1, atp2, progress);

  return (
    <div className="space-y-9">
      {/* Top Hero Row: Continue Card + Daily Lock In / Mission */}
      <div className="grid grid-cols-1 items-stretch gap-5 lg:grid-cols-12">
        <div className="lg:col-span-7">
          <ContinueCard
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
        completedCount={analytics.completedCount}
        totalTopics={analytics.totalTopics}
        overallPct={analytics.overallPct}
        totalAnsweredMcqs={analytics.totalAnsweredMcqs}
        totalMcqs={analytics.totalMcqs}
        overallAccuracyPct={analytics.overallAccuracyPct}
        simuladosCount={analytics.simuladosSummary.count}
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
        moduleStats={analytics.moduleStats}
        onOpenModule={onOpenModule}
        onOpenQuestions={(modKey) => onOpenQuestions(modKey)}
      />
    </div>
  );
}
