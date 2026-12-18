import { useCallback, useEffect, useMemo, useState } from 'react';
import { RefreshCw } from 'lucide-react';
import { getSubjectMeta, type AppSection, type SubjectKey } from './types/study';
import { useStudyState } from './hooks/useStudyState';
import { useStudyAnalytics } from './hooks/useStudyAnalytics';
import { useHashRoute } from './hooks/useHashRoute';
import { AppShell } from './components/layout/AppShell';
import { SearchModal } from './components/layout/SearchModal';
import { PlaygroundDrawer } from './components/ui/PlaygroundDrawer';
import { ErrorBoundary } from './components/ui/ErrorBoundary';
import { SubjectComingSoon } from './components/ui/SubjectComingSoon';
import { DashboardSkeleton, LessonSkeleton } from './components/ui/Skeletons';
import { LandingView } from './features/landing/LandingView';
import { DashboardView } from './features/dashboard/DashboardView';
import { CourseView } from './features/lessons/CourseView';
import { QuestoesView } from './features/questions/QuestoesView';
import { SimuladosView } from './features/simulados/SimuladosView';
import { LabSandboxesView } from './features/lab/LabSandboxesView';
import { EdLabSandboxesView } from './features/lab/EdLabSandboxesView';
import { BdLabSandboxesView } from './features/lab/BdLabSandboxesView';
import { PooLabSandboxesView } from './features/lab/PooLabSandboxesView';
import { PeLabSandboxesView } from './features/lab/PeLabSandboxesView';
import { PlaygroundView } from './features/playground/PlaygroundView';
import { SqlPlaygroundView } from './features/playground/SqlPlaygroundView';
import { JavaPlaygroundView } from './features/playground/JavaPlaygroundView';
import { StatsPlaygroundView } from './features/playground/StatsPlaygroundView';
import { PerformanceView } from './features/performance/PerformanceView';

export default function App() {
  const {
    progress,
    subjectDataMap,
    loadingSubjects,
    errorBySubject,
    reloadSubject,
    ensureSubjectLoaded,
    setActiveSubject,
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

  const { route, navigateHash } = useHashRoute();

  const activeSubjectKey: SubjectKey = route.subject ?? progress.activeSubject ?? 'atp';
  const activeSubject = getSubjectMeta(activeSubjectKey);
  const activeData = subjectDataMap[activeSubjectKey];
  const isSubjectLoading = Boolean(loadingSubjects[activeSubjectKey]);
  const subjectError = errorBySubject[activeSubjectKey] ?? null;

  const analytics = useStudyAnalytics(
    activeSubjectKey,
    activeData,
    subjectDataMap,
    progress,
  );

  const section: AppSection = route.section;

  // Dynamic browser tab title aligned with the active context
  useEffect(() => {
    document.title =
      section === 'landing'
        ? 'ADS Study Hub — IFAM (ATP · ED · MPIBD · POO · PE)'
        : `ADS Study Hub — ${activeSubject.code} (${activeSubject.shortTitle})`;
  }, [section, activeSubject.code, activeSubject.shortTitle]);

  const defaultModForActive =
    activeSubject.key === 'atp' ? 'ponteiros' : activeSubject.modules[0]?.key ?? '';

  const [activeModuleBySubject, setActiveModuleBySubject] = useState<Record<string, string>>({
    atp: 'ponteiros',
  });
  const [questionsModuleBySubject, setQuestionsModuleBySubject] = useState<Record<string, string>>({
    atp: 'ponteiros',
  });
  const [selectedQuestionId, setSelectedQuestionId] = useState<string | undefined>(undefined);
  const [questionsFilter, setQuestionsFilter] = useState<
    'all' | 'pending' | 'wrong' | 'bookmarked' | undefined
  >(undefined);
  const [selectedTopicId, setSelectedTopicId] = useState<string | undefined>(undefined);
  const [playgroundCode, setPlaygroundCode] = useState<string | undefined>(undefined);
  const [drawerOpen, setDrawerOpen] = useState(false);
  const [drawerCode, setDrawerCode] = useState<string | undefined>(undefined);
  const [searchOpen, setSearchOpen] = useState(false);

  // Sync incoming hash route parameters with subject/module/topic state
  useEffect(() => {
    if (route.subject && route.subject !== progress.activeSubject) {
      setActiveSubject(route.subject);
    } else if (route.subject) {
      void ensureSubjectLoaded(route.subject);
    }

    if (route.section === 'aulas' && route.moduleKey) {
      setActiveModuleBySubject((prev) => ({
        ...prev,
        [activeSubjectKey]: route.moduleKey!,
      }));
      setSelectedTopicId(route.targetId);
    } else if (route.section === 'questoes' && route.moduleKey) {
      setQuestionsModuleBySubject((prev) => ({
        ...prev,
        [activeSubjectKey]: route.moduleKey!,
      }));
      setSelectedQuestionId(route.targetId);
    }
  }, [
    route.subject,
    route.section,
    route.moduleKey,
    route.targetId,
    activeSubjectKey,
    progress.activeSubject,
    setActiveSubject,
    ensureSubjectLoaded,
  ]);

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

  const activeModule = activeModuleBySubject[activeSubjectKey] ?? defaultModForActive;
  const questionsModule = questionsModuleBySubject[activeSubjectKey] ?? defaultModForActive;

  const handleSelectSubject = useCallback(
    (subjectKey: SubjectKey) => {
      setActiveSubject(subjectKey);
      const nextSection = section === 'landing' ? 'dashboard' : section;
      navigateHash({ section: nextSection, subject: subjectKey });
      window.scrollTo({ top: 0, behavior: 'smooth' });
    },
    [section, setActiveSubject, navigateHash],
  );

  const handleOpenModule = useCallback(
    (moduleKey: string, topicId?: string, targetSubject: SubjectKey = activeSubjectKey) => {
      setActiveSubject(targetSubject);
      setActiveModuleBySubject((prev) => ({ ...prev, [targetSubject]: moduleKey }));
      setSelectedTopicId(topicId);
      navigateHash({
        section: 'aulas',
        subject: targetSubject,
        moduleKey,
        targetId: topicId,
      });
      window.scrollTo({ top: 0, behavior: 'smooth' });
    },
    [activeSubjectKey, setActiveSubject, navigateHash],
  );

  const handleOpenQuestions = useCallback(
    (
      moduleKey?: string,
      questionId?: string,
      statusFilter?: 'all' | 'pending' | 'wrong' | 'bookmarked',
      targetSubject: SubjectKey = activeSubjectKey,
    ) => {
      setActiveSubject(targetSubject);
      if (moduleKey) {
        setQuestionsModuleBySubject((prev) => ({ ...prev, [targetSubject]: moduleKey }));
      }
      setSelectedQuestionId(questionId);
      setQuestionsFilter(statusFilter);
      navigateHash({
        section: 'questoes',
        subject: targetSubject,
        moduleKey,
        targetId: questionId,
      });
      window.scrollTo({ top: 0, behavior: 'smooth' });
    },
    [activeSubjectKey, setActiveSubject, navigateHash],
  );

  const handleOpenQuickPlayground = useCallback((code: string) => {
    setDrawerCode(code);
    setDrawerOpen(true);
  }, []);

  const handleOpenFullPlayground = useCallback(
    (code: string) => {
      setPlaygroundCode(code);
      navigateHash({ section: 'playground', subject: activeSubjectKey });
      window.scrollTo({ top: 0, behavior: 'smooth' });
    },
    [activeSubjectKey, navigateHash],
  );

  const handleNavigate = useCallback(
    (next: AppSection, targetSubject: SubjectKey = activeSubjectKey) => {
      if (next === 'landing') {
        navigateHash({ section: 'landing' });
      } else {
        setActiveSubject(targetSubject);
        navigateHash({ section: next, subject: targetSubject });
      }
      window.scrollTo({ top: 0, behavior: 'smooth' });
    },
    [activeSubjectKey, setActiveSubject, navigateHash],
  );

  const breadcrumbs = useMemo(() => {
    const modMeta =
      activeSubject.modules.find((m) => m.key === activeModule) ?? activeSubject.modules[0];
    const lastVisitedForSubj =
      progress.lastVisitedBySubject?.[activeSubjectKey] ??
      (activeSubjectKey === 'atp' ? progress.lastVisited : undefined);

    if (section === 'dashboard') return ['Dashboard'];
    if (section === 'aulas') {
      if (lastVisitedForSubj && lastVisitedForSubj.moduleKey === activeModule) {
        return ['Trilha de Aulas', lastVisitedForSubj.label];
      }
      return ['Trilha de Aulas', modMeta?.shortTitle ?? activeSubject.shortTitle];
    }
    if (section === 'questoes') return ['Banco de Questões'];
    if (section === 'simulados') return ['Simulados Oficiais'];
    if (section === 'laboratorio') return [activeSubject.labLabel];
    if (section === 'playground') return [activeSubject.playgroundLabel];
    if (section === 'desempenho') return ['Meu Desempenho'];
    return ['Início'];
  }, [
    section,
    activeSubject,
    activeSubjectKey,
    activeModule,
    progress.lastVisited,
    progress.lastVisitedBySubject,
  ]);

  if (section === 'landing') {
    return (
      <>
        <LandingView
          hubProgress={analytics.hubProgress}
          progress={progress}
          onToggleTheme={toggleTheme}
          onEnterStudentArea={(subjKey) => handleNavigate('dashboard', subjKey ?? 'atp')}
          onOpenPlayground={() => handleNavigate('playground', 'atp')}
          onOpenSimulados={() => handleNavigate('simulados', 'atp')}
        />
        <SearchModal
          open={searchOpen}
          subjectDataMap={subjectDataMap}
          onClose={() => setSearchOpen(false)}
          onSelectLesson={(subjKey, modKey, topicId) =>
            handleOpenModule(modKey, topicId, subjKey)
          }
          onSelectQuestion={(subjKey, modKey, qId) =>
            handleOpenQuestions(modKey, qId, undefined, subjKey)
          }
        />
      </>
    );
  }

  return (
    <>
      <AppShell
        activeSubject={activeSubject}
        activeSection={section}
        breadcrumbs={breadcrumbs}
        sidebarCollapsed={progress.sidebarCollapsed}
        completedTopics={analytics.completedCount}
        totalTopics={analytics.totalTopics}
        totalMcqs={analytics.totalMcqs}
        totalSimulados={analytics.simuladosCount}
        theme={progress.theme}
        fontScale={progress.fontScale}
        streakDays={progress.streakDays}
        xp={progress.xp}
        level={analytics.level}
        pomodoro={pomodoro}
        onSelectSubject={handleSelectSubject}
        onNavigate={(next) => handleNavigate(next)}
        onToggleSidebar={toggleSidebar}
        onOpenSearch={() => setSearchOpen(true)}
        onToggleTheme={toggleTheme}
        onChangeFontScale={setFontScale}
      >
        {activeSubject.ready && isSubjectLoading && (section === 'aulas' ? <LessonSkeleton /> : <DashboardSkeleton />)}

        {activeSubject.ready && !isSubjectLoading && subjectError && (
          <div className="mx-auto max-w-lg rounded-2xl border border-rose-200 bg-white p-8 text-center dark:border-rose-900/70 dark:bg-[#0E1422]">
            <h1 className="text-lg font-bold text-slate-900 dark:text-slate-100">
              Erro ao carregar os módulos de {activeSubject.code}
            </h1>
            <p className="mt-2 text-sm text-slate-600 dark:text-slate-400">{subjectError}</p>
            <button
              type="button"
              onClick={() => void reloadSubject(activeSubjectKey)}
              className="mt-5 inline-flex items-center gap-2 rounded-lg bg-blue-600 px-4 py-2 text-xs font-semibold text-white hover:bg-blue-500"
            >
              <RefreshCw className="h-3.5 w-3.5" />
              Tentar novamente
            </button>
          </div>
        )}

        {(!activeSubject.ready || (!isSubjectLoading && !subjectError && activeData)) && (
          <ErrorBoundary
            key={`${activeSubjectKey}-${section}`}
            onResetToDashboard={() => handleNavigate('dashboard')}
          >
            {section === 'dashboard' && (
              <DashboardView
                subject={activeSubject}
                data={activeData}
                subjectDataMap={subjectDataMap}
                progress={progress}
                onSelectSubject={handleSelectSubject}
                onOpenModule={(modKey, tid) => handleOpenModule(modKey, tid)}
                onOpenQuestions={(modKey, qId) => handleOpenQuestions(modKey, qId)}
                onNavigate={(next) => handleNavigate(next)}
                onUpdateDailyGoalTargets={updateDailyGoalTargets}
              />
            )}

            {section !== 'dashboard' && (!activeSubject.ready || !activeData) && (
              <SubjectComingSoon subject={activeSubject} onSwitchSubject={handleSelectSubject} />
            )}

            {activeSubject.ready && activeData && (
              <>
                {section === 'aulas' && (
                  <CourseView
                    subject={activeSubject}
                    data={activeData}
                    moduleKey={activeModule}
                    initialTopicId={selectedTopicId}
                    progress={progress}
                    onChangeModule={(m, tid) => handleOpenModule(m, tid)}
                    onToggleComplete={(modKey, tid) =>
                      toggleTopicCompleted(activeSubjectKey, modKey, tid)
                    }
                    onOpenInPlayground={handleOpenQuickPlayground}
                    onOpenQuestions={(m) => handleOpenQuestions(m)}
                    onTrackVisit={(modKey, tid, label) =>
                      setLastVisited(activeSubjectKey, modKey, tid, label)
                    }
                  />
                )}

                {section === 'questoes' && (
                  <QuestoesView
                    subject={activeSubject}
                    data={activeData}
                    initialModuleKey={questionsModule}
                    initialQuestionId={selectedQuestionId}
                    initialFilter={questionsFilter}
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
                    subject={activeSubject}
                    data={activeData}
                    onRecordAttempt={recordSimuladoAttempt}
                    onOpenInPlayground={handleOpenQuickPlayground}
                  />
                )}

                {section === 'laboratorio' &&
                  (activeSubjectKey === 'ed' ? (
                    <EdLabSandboxesView
                      cheatsheet={activeData.cheatsheet}
                      onOpenInPlayground={handleOpenQuickPlayground}
                    />
                  ) : activeSubjectKey === 'bd' ? (
                    <BdLabSandboxesView
                      cheatsheet={activeData.cheatsheet}
                      onOpenInPlayground={handleOpenQuickPlayground}
                    />
                  ) : activeSubjectKey === 'poo' ? (
                    <PooLabSandboxesView
                      cheatsheet={activeData.cheatsheet}
                      onOpenInPlayground={handleOpenQuickPlayground}
                    />
                  ) : activeSubjectKey === 'pe' ? (
                    <PeLabSandboxesView
                      cheatsheet={activeData.cheatsheet}
                      onOpenInPlayground={handleOpenQuickPlayground}
                    />
                  ) : (
                    <LabSandboxesView
                      cheatsheet={activeData.cheatsheet}
                      onOpenInPlayground={handleOpenQuickPlayground}
                    />
                  ))}

                {section === 'playground' &&
                  (activeSubjectKey === 'bd' ? (
                    <SqlPlaygroundView initialSql={playgroundCode} />
                  ) : activeSubjectKey === 'poo' ? (
                    <JavaPlaygroundView initialCode={playgroundCode} />
                  ) : activeSubjectKey === 'pe' ? (
                    <StatsPlaygroundView initialData={playgroundCode} />
                  ) : (
                    <PlaygroundView initialCode={playgroundCode} subjectKey={activeSubjectKey} />
                  ))}

                {section === 'desempenho' && (
                  <PerformanceView
                    subject={activeSubject}
                    data={activeData}
                    subjectDataMap={subjectDataMap}
                    progress={progress}
                    onOpenModule={(modKey, tid) => handleOpenModule(modKey, tid)}
                    onOpenWrongQuestions={(m) => handleOpenQuestions(m, undefined, 'wrong')}
                    onNavigate={(next) => handleNavigate(next)}
                  />
                )}
              </>
            )}
          </ErrorBoundary>
        )}
      </AppShell>

      <SearchModal
        open={searchOpen}
        subjectDataMap={subjectDataMap}
        onClose={() => setSearchOpen(false)}
        onSelectLesson={(subjKey, modKey, topicId) =>
          handleOpenModule(modKey, topicId, subjKey)
        }
        onSelectQuestion={(subjKey, modKey, qId) =>
          handleOpenQuestions(modKey, qId, undefined, subjKey)
        }
      />

      <PlaygroundDrawer
        open={drawerOpen}
        initialCode={drawerCode}
        language={activeSubject.language}
        onClose={() => setDrawerOpen(false)}
        onOpenFullPlayground={handleOpenFullPlayground}
      />
    </>
  );
}
