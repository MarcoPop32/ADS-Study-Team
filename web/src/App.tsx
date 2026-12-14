import { useCallback, useEffect, useMemo, useState } from 'react';
import { RefreshCw } from 'lucide-react';
import { ATP_MODULES, type AppSection, type AtpModuleKey } from './types/study';
import { useStudyState } from './hooks/useStudyState';
import { useStudyAnalytics } from './hooks/useStudyAnalytics';
import { AppShell } from './components/layout/AppShell';
import { SearchModal } from './components/layout/SearchModal';
import { PlaygroundDrawer } from './components/ui/PlaygroundDrawer';
import { ErrorBoundary } from './components/ui/ErrorBoundary';
import { DashboardSkeleton, LessonSkeleton } from './components/ui/Skeletons';
import { LandingView } from './features/landing/LandingView';
import { DashboardView } from './features/dashboard/DashboardView';
import { CourseView } from './features/lessons/CourseView';
import { QuestoesView } from './features/questions/QuestoesView';
import { SimuladosView } from './features/simulados/SimuladosView';
import { LabSandboxesView } from './features/lab/LabSandboxesView';
import { PlaygroundView } from './features/playground/PlaygroundView';
import { PerformanceView } from './features/performance/PerformanceView';

export default function App() {
  const {
    progress,
    datasets,
    reloadDatasets,
    toggleTopicCompleted,
    toggleBookmark,
    recordMcqAnswer,
    clearMcqAnswer,
    recordCeAnswer,
    recordSimuladoAttempt,
    updateDailyGoalTargets,
    toggleTheme,
    setFontScale,
    setLastVisited,
    toggleSidebar,
    pomodoro,
  } = useStudyState();

  const analytics = useStudyAnalytics(datasets.atp1, datasets.atp2, progress);

  const [section, setSection] = useState<AppSection>('landing');
  const [activeModule, setActiveModule] = useState<AtpModuleKey>('ponteiros');
  const [questionsModule, setQuestionsModule] = useState<AtpModuleKey>('ponteiros');
  const [selectedQuestionId, setSelectedQuestionId] = useState<string | undefined>(undefined);
  const [questionsFilter, setQuestionsFilter] = useState<
    'all' | 'pending' | 'wrong' | 'bookmarked' | undefined
  >(undefined);
  const [selectedTopicId, setSelectedTopicId] = useState<string | undefined>(undefined);
  const [playgroundCode, setPlaygroundCode] = useState<string | undefined>(undefined);
  const [drawerOpen, setDrawerOpen] = useState(false);
  const [drawerCode, setDrawerCode] = useState<string | undefined>(undefined);
  const [searchOpen, setSearchOpen] = useState(false);

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        setSearchOpen((v) => !v);
      } else if (
        e.key === '/' &&
        !(
          document.activeElement instanceof HTMLInputElement ||
          document.activeElement instanceof HTMLTextAreaElement ||
          document.activeElement instanceof HTMLSelectElement
        )
      ) {
        e.preventDefault();
        setSearchOpen(true);
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, []);

  const handleOpenModule = useCallback((moduleKey: AtpModuleKey, topicId?: string) => {
    setActiveModule(moduleKey);
    setSelectedTopicId(topicId);
    setSection('aulas');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }, []);

  const handleOpenQuestions = useCallback(
    (
      moduleKey?: AtpModuleKey,
      questionId?: string,
      statusFilter?: 'all' | 'pending' | 'wrong' | 'bookmarked',
    ) => {
      if (moduleKey) setQuestionsModule(moduleKey);
      setSelectedQuestionId(questionId);
      setQuestionsFilter(statusFilter);
      setSection('questoes');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    },
    [],
  );

  const handleOpenQuickPlayground = useCallback((code: string) => {
    setDrawerCode(code);
    setDrawerOpen(true);
  }, []);

  const handleOpenFullPlayground = useCallback((code: string) => {
    setPlaygroundCode(code);
    setSection('playground');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }, []);

  const handleNavigate = useCallback((next: AppSection) => {
    setSection(next);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }, []);

  const breadcrumbs = useMemo(() => {
    const activeModMeta = ATP_MODULES.find((m) => m.key === activeModule) ?? ATP_MODULES[3];
    if (section === 'dashboard') return ['Dashboard'];
    if (section === 'aulas') {
      if (progress.lastVisited && progress.lastVisited.moduleKey === activeModule) {
        return ['Trilha de Aulas', progress.lastVisited.label];
      }
      return ['Trilha de Aulas', activeModMeta.shortTitle];
    }
    if (section === 'questoes') return ['Banco de Questões'];
    if (section === 'simulados') return ['Simulados Oficiais'];
    if (section === 'laboratorio') return ['Laboratório C'];
    if (section === 'playground') return ['Playground C'];
    if (section === 'desempenho') return ['Meu Desempenho'];
    return ['Início'];
  }, [section, activeModule, progress.lastVisited]);

  if (section === 'landing') {
    return (
      <>
        <LandingView
          atp1={datasets.atp1}
          atp2={datasets.atp2}
          progress={progress}
          onToggleTheme={toggleTheme}
          onEnterStudentArea={() => handleNavigate('dashboard')}
          onOpenModule={(modKey) => handleOpenModule(modKey)}
          onOpenPlayground={() => handleNavigate('playground')}
          onOpenSimulados={() => handleNavigate('simulados')}
        />
        <SearchModal
          open={searchOpen}
          atp2={datasets.atp2}
          atp1={datasets.atp1}
          onClose={() => setSearchOpen(false)}
          onSelectLesson={(modKey, topicId) => handleOpenModule(modKey, topicId)}
          onSelectQuestion={(modKey, qId) => handleOpenQuestions(modKey, qId)}
        />
      </>
    );
  }

  return (
    <>
      <AppShell
        activeSection={section}
        breadcrumbs={breadcrumbs}
        sidebarCollapsed={progress.sidebarCollapsed}
        completedTopics={analytics.completedCount}
        totalTopics={analytics.totalTopics}
        totalMcqs={analytics.totalMcqs}
        theme={progress.theme}
        fontScale={progress.fontScale}
        streakDays={progress.streakDays}
        xp={progress.xp}
        level={analytics.level}
        pomodoro={pomodoro}
        onNavigate={handleNavigate}
        onToggleSidebar={toggleSidebar}
        onOpenSearch={() => setSearchOpen(true)}
        onToggleTheme={toggleTheme}
        onChangeFontScale={setFontScale}
      >
        {datasets.loading && (section === 'aulas' ? <LessonSkeleton /> : <DashboardSkeleton />)}

        {!datasets.loading && datasets.error && (
          <div className="mx-auto max-w-lg rounded-2xl border border-rose-200 bg-white p-8 text-center dark:border-rose-900/70 dark:bg-[#0E1422]">
            <h1 className="text-lg font-bold text-slate-900 dark:text-slate-100">
              Erro ao carregar os módulos de ATP
            </h1>
            <p className="mt-2 text-sm text-slate-600 dark:text-slate-400">{datasets.error}</p>
            <button
              type="button"
              onClick={() => void reloadDatasets()}
              className="mt-5 inline-flex items-center gap-2 rounded-lg bg-blue-600 px-4 py-2 text-xs font-semibold text-white hover:bg-blue-500"
            >
              <RefreshCw className="h-3.5 w-3.5" />
              Tentar novamente
            </button>
          </div>
        )}

        {!datasets.loading && !datasets.error && datasets.atp2 && datasets.atp1 && (
          <ErrorBoundary
            key={section}
            onResetToDashboard={() => handleNavigate('dashboard')}
          >
            {section === 'dashboard' && (
              <DashboardView
                atp1={datasets.atp1}
                atp2={datasets.atp2}
                progress={progress}
                onOpenModule={handleOpenModule}
                onOpenQuestions={(modKey, qId) => handleOpenQuestions(modKey, qId)}
                onNavigate={handleNavigate}
                onUpdateDailyGoalTargets={updateDailyGoalTargets}
              />
            )}

            {section === 'aulas' && (
              <CourseView
                moduleKey={activeModule}
                initialTopicId={selectedTopicId}
                atp2={datasets.atp2}
                atp1={datasets.atp1}
                progress={progress}
                onChangeModule={(m, tid) => {
                  setActiveModule(m);
                  setSelectedTopicId(tid);
                }}
                onToggleComplete={toggleTopicCompleted}
                onOpenInPlayground={handleOpenQuickPlayground}
                onOpenQuestions={(m) => handleOpenQuestions(m)}
                onTrackVisit={setLastVisited}
              />
            )}

            {section === 'questoes' && (
              <QuestoesView
                initialModuleKey={questionsModule}
                initialQuestionId={selectedQuestionId}
                initialFilter={questionsFilter}
                atp2={datasets.atp2}
                atp1={datasets.atp1}
                progress={progress}
                onToggleBookmark={toggleBookmark}
                onRecordMcq={recordMcqAnswer}
                onClearMcq={clearMcqAnswer}
                onRecordCe={recordCeAnswer}
                onOpenInPlayground={handleOpenQuickPlayground}
              />
            )}

            {section === 'simulados' && (
              <SimuladosView
                atp2={datasets.atp2}
                atp1={datasets.atp1}
                onRecordAttempt={recordSimuladoAttempt}
                onOpenInPlayground={handleOpenQuickPlayground}
              />
            )}

            {section === 'laboratorio' && (
              <LabSandboxesView
                cheatsheet={datasets.atp2.cheatsheet}
                onOpenInPlayground={handleOpenQuickPlayground}
              />
            )}

            {section === 'playground' && <PlaygroundView initialCode={playgroundCode} />}

            {section === 'desempenho' && (
              <PerformanceView
                atp1={datasets.atp1}
                atp2={datasets.atp2}
                progress={progress}
                onOpenModule={handleOpenModule}
                onOpenWrongQuestions={(m) => handleOpenQuestions(m, undefined, 'wrong')}
                onNavigate={handleNavigate}
              />
            )}
          </ErrorBoundary>
        )}
      </AppShell>

      <SearchModal
        open={searchOpen}
        atp2={datasets.atp2}
        atp1={datasets.atp1}
        onClose={() => setSearchOpen(false)}
        onSelectLesson={(modKey, topicId) => handleOpenModule(modKey, topicId)}
        onSelectQuestion={(modKey, qId) => handleOpenQuestions(modKey, qId)}
      />

      <PlaygroundDrawer
        open={drawerOpen}
        initialCode={drawerCode}
        onClose={() => setDrawerOpen(false)}
        onOpenFullPlayground={handleOpenFullPlayground}
      />
    </>
  );
}
