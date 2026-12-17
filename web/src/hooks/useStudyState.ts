import { useCallback, useEffect, useRef, useState } from 'react';
import {
  SUBJECT_MAP,
  SUBJECTS,
  isSubjectKey,
  makeTopicProgressKey,
  type LastVisitedEntry,
  type NormalizedSubjectData,
  type SimuladoAttemptRecord,
  type StudyProgressState,
  type SubjectKey,
  type DailyGoalState,
} from '../types/study';
import { adaptSubjectDatasets } from '../utils/datasetAdapter';

const STORAGE_KEY = 'ads_atp_platform_v2';

const LEGACY_ATP_PREFIX_MAP: Array<[string, string]> = [
  ['vet-', 'vetores'],
  ['mat-', 'matrizes'],
  ['str-', 'strings'],
  ['ptr-', 'ponteiros'],
  ['strc-', 'structs'],
  ['arq-', 'arquivos'],
];

function getLocalDateIso(date = new Date()): string {
  const y = date.getFullYear();
  const m = String(date.getMonth() + 1).padStart(2, '0');
  const d = String(date.getDate()).padStart(2, '0');
  return `${y}-${m}-${d}`;
}

function getYesterdayIso(): string {
  const d = new Date();
  d.setDate(d.getDate() - 1);
  return getLocalDateIso(d);
}

function buildDefaultDailyGoal(today = getLocalDateIso()): DailyGoalState {
  return {
    lessonsTarget: 2,
    questionsTarget: 5,
    date: today,
    lessonsDoneToday: 0,
    questionsDoneToday: 0,
  };
}

const DEFAULT_STATE: StudyProgressState = {
  activeSubject: 'atp',
  completedTopics: [],
  bookmarkedMcqs: [],
  answeredMcqs: {},
  answeredCe: {},
  theme: 'dark',
  fontScale: 'base',
  streakDays: 0,
  dailyGoal: buildDefaultDailyGoal(),
  xp: 0,
  simuladoHistory: [],
  sidebarCollapsed: false,
  lastVisitedBySubject: {},
};

function migrateLegacyCompletedTopics(rawList: string[]): string[] {
  const seen = new Set<string>();
  const migrated: string[] = [];

  for (const entry of rawList) {
    if (typeof entry !== 'string' || !entry) continue;
    let normalized = entry;
    if (!entry.includes(':')) {
      const match = LEGACY_ATP_PREFIX_MAP.find(([prefix]) => entry.startsWith(prefix));
      if (match) {
        normalized = makeTopicProgressKey('atp', match[1], entry);
      }
    }
    if (!seen.has(normalized)) {
      seen.add(normalized);
      migrated.push(normalized);
    }
  }

  return migrated;
}

function normalizeDailyGoal(raw?: Partial<DailyGoalState>): DailyGoalState {
  const today = getLocalDateIso();
  const lessonsTarget =
    typeof raw?.lessonsTarget === 'number' && raw.lessonsTarget >= 1 ? raw.lessonsTarget : 2;
  const questionsTarget =
    typeof raw?.questionsTarget === 'number' && raw.questionsTarget >= 1 ? raw.questionsTarget : 5;

  if (!raw || raw.date !== today) {
    return {
      lessonsTarget,
      questionsTarget,
      date: today,
      lessonsDoneToday: 0,
      questionsDoneToday: 0,
    };
  }
  return {
    lessonsTarget,
    questionsTarget,
    date: today,
    lessonsDoneToday: typeof raw.lessonsDoneToday === 'number' ? raw.lessonsDoneToday : 0,
    questionsDoneToday: typeof raw.questionsDoneToday === 'number' ? raw.questionsDoneToday : 0,
  };
}

function registerStudyActivity(
  prev: StudyProgressState,
  deltas: { xpDelta?: number; lessonsDelta?: number; questionsDelta?: number },
): StudyProgressState {
  const today = getLocalDateIso();
  const yesterday = getYesterdayIso();
  const goal = normalizeDailyGoal(prev.dailyGoal);

  let nextStreak = prev.streakDays || 0;
  if (prev.lastStudyDate === today) {
    nextStreak = Math.max(1, nextStreak);
  } else if (prev.lastStudyDate === yesterday) {
    nextStreak = nextStreak + 1;
  } else {
    nextStreak = 1;
  }

  return {
    ...prev,
    streakDays: nextStreak,
    lastStudyDate: today,
    xp: Math.max(0, (prev.xp || 0) + (deltas.xpDelta ?? 0)),
    dailyGoal: {
      ...goal,
      lessonsDoneToday: Math.max(0, goal.lessonsDoneToday + (deltas.lessonsDelta ?? 0)),
      questionsDoneToday: Math.max(0, goal.questionsDoneToday + (deltas.questionsDelta ?? 0)),
    },
  };
}

function loadInitialState(): StudyProgressState {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return DEFAULT_STATE;
    const parsed = JSON.parse(raw) as Partial<StudyProgressState>;
    const rawCompleted = Array.isArray(parsed.completedTopics) ? parsed.completedTopics : [];
    const completedTopics = migrateLegacyCompletedTopics(rawCompleted);

    const answeredMcqs =
      parsed.answeredMcqs && typeof parsed.answeredMcqs === 'object' ? parsed.answeredMcqs : {};
    const answeredCe =
      parsed.answeredCe && typeof parsed.answeredCe === 'object' ? parsed.answeredCe : {};

    const legacyXp =
      completedTopics.length * 25 +
      Object.keys(answeredMcqs).length * 10 +
      Object.keys(answeredCe).length * 5;

    const activeSubject: SubjectKey = isSubjectKey(parsed.activeSubject)
      ? parsed.activeSubject
      : 'atp';

    const lastVisitedBySubject: Partial<Record<SubjectKey, LastVisitedEntry>> =
      parsed.lastVisitedBySubject && typeof parsed.lastVisitedBySubject === 'object'
        ? { ...parsed.lastVisitedBySubject }
        : {};

    if (parsed.lastVisited && !lastVisitedBySubject.atp && !parsed.lastVisited.subject) {
      lastVisitedBySubject.atp = { ...parsed.lastVisited, subject: 'atp' };
    }

    return {
      ...DEFAULT_STATE,
      ...parsed,
      activeSubject,
      completedTopics,
      bookmarkedMcqs: Array.isArray(parsed.bookmarkedMcqs) ? parsed.bookmarkedMcqs : [],
      answeredMcqs,
      answeredCe,
      lastVisitedBySubject,
      streakDays: typeof parsed.streakDays === 'number' ? parsed.streakDays : 0,
      dailyGoal: normalizeDailyGoal(parsed.dailyGoal),
      xp: typeof parsed.xp === 'number' ? parsed.xp : legacyXp,
      simuladoHistory: Array.isArray(parsed.simuladoHistory) ? parsed.simuladoHistory : [],
      sidebarCollapsed: Boolean(parsed.sidebarCollapsed),
    };
  } catch {
    return DEFAULT_STATE;
  }
}

export function useStudyState() {
  const [progress, setProgress] = useState<StudyProgressState>(loadInitialState);
  const [subjectDataMap, setSubjectDataMap] = useState<
    Partial<Record<SubjectKey, NormalizedSubjectData>>
  >({});
  const [loadingSubjects, setLoadingSubjects] = useState<Partial<Record<SubjectKey, boolean>>>({
    atp: true,
  });
  const [errorBySubject, setErrorBySubject] = useState<Partial<Record<SubjectKey, string | null>>>(
    {},
  );
  const inFlightRef = useRef<Set<SubjectKey>>(new Set());

  // Pomodoro state
  const [pomoMode, setPomoMode] = useState<'focus' | 'break'>('focus');
  const [pomoSeconds, setPomoSeconds] = useState(25 * 60);
  const [pomoRunning, setPomoRunning] = useState(false);

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(progress));
    } catch {
      // ignore storage quota errors
    }
  }, [progress]);

  useEffect(() => {
    const root = document.documentElement;
    if (progress.theme === 'dark') {
      root.classList.add('dark');
    } else {
      root.classList.remove('dark');
    }
  }, [progress.theme]);

  useEffect(() => {
    if (!pomoRunning) return;
    const id = window.setInterval(() => {
      setPomoSeconds((prev) => {
        if (prev <= 1) {
          const nextMode = pomoMode === 'focus' ? 'break' : 'focus';
          setPomoMode(nextMode);
          setPomoRunning(false);
          return nextMode === 'focus' ? 25 * 60 : 5 * 60;
        }
        return prev - 1;
      });
    }, 1000);
    return () => window.clearInterval(id);
  }, [pomoRunning, pomoMode]);

  const loadSubject = useCallback(
    async (subjectKey: SubjectKey, force = false) => {
      const meta = SUBJECT_MAP[subjectKey];
      if (!meta || !meta.ready) return;
      if (!force && (subjectDataMap[subjectKey] || inFlightRef.current.has(subjectKey))) {
        return;
      }

      inFlightRef.current.add(subjectKey);
      setLoadingSubjects((prev) => ({ ...prev, [subjectKey]: true }));
      setErrorBySubject((prev) => ({ ...prev, [subjectKey]: null }));

      try {
        const base = import.meta.env.BASE_URL || './';
        const responses = await Promise.all(
          meta.dataFiles.map((file) => fetch(`${base}${file}`)),
        );
        if (responses.some((r) => !r.ok)) {
          throw new Error(`Não foi possível carregar os módulos de ${meta.code}.`);
        }
        const rawPayloads = await Promise.all(responses.map((r) => r.json() as Promise<unknown>));
        const normalized = adaptSubjectDatasets(subjectKey, rawPayloads);

        setSubjectDataMap((prev) => ({ ...prev, [subjectKey]: normalized }));
        setLoadingSubjects((prev) => ({ ...prev, [subjectKey]: false }));
      } catch (err) {
        setLoadingSubjects((prev) => ({ ...prev, [subjectKey]: false }));
        setErrorBySubject((prev) => ({
          ...prev,
          [subjectKey]:
            err instanceof Error ? err.message : `Erro ao carregar o acervo de ${meta.code}.`,
        }));
      } finally {
        inFlightRef.current.delete(subjectKey);
      }
    },
    [subjectDataMap],
  );

  // Preload all ready subjects lazily on mount / readiness
  useEffect(() => {
    for (const subj of SUBJECTS) {
      if (subj.ready) {
        void loadSubject(subj.key);
      }
    }
  }, [loadSubject]);

  const setActiveSubject = useCallback(
    (subjectKey: SubjectKey) => {
      setProgress((prev) =>
        prev.activeSubject === subjectKey ? prev : { ...prev, activeSubject: subjectKey },
      );
      void loadSubject(subjectKey);
    },
    [loadSubject],
  );

  const toggleTopicCompleted = useCallback(
    (subject: SubjectKey, moduleKey: string, topicId: string) => {
      const storageId = makeTopicProgressKey(subject, moduleKey, topicId);
      setProgress((prev) => {
        const hasNamespaced = prev.completedTopics.includes(storageId);
        const hasLegacy = subject === 'atp' && prev.completedTopics.includes(topicId);
        const exists = hasNamespaced || hasLegacy;

        const nextCompleted = exists
          ? prev.completedTopics.filter(
              (id) => id !== storageId && !(subject === 'atp' && id === topicId),
            )
          : [...prev.completedTopics, storageId];

        if (exists) {
          return {
            ...prev,
            completedTopics: nextCompleted,
          };
        }

        return registerStudyActivity(
          {
            ...prev,
            completedTopics: nextCompleted,
          },
          { xpDelta: 25, lessonsDelta: 1 },
        );
      });
    },
    [],
  );

  const toggleBookmark = useCallback((mcqId: string) => {
    setProgress((prev) => {
      const exists = prev.bookmarkedMcqs.includes(mcqId);
      return {
        ...prev,
        bookmarkedMcqs: exists
          ? prev.bookmarkedMcqs.filter((id) => id !== mcqId)
          : [...prev.bookmarkedMcqs, mcqId],
      };
    });
  }, []);

  const recordMcqAnswer = useCallback(
    (mcqId: string, optionIndex: number, isCorrect?: boolean) => {
      setProgress((prev) => {
        const alreadyAnswered = prev.answeredMcqs[mcqId] !== undefined;
        const nextState: StudyProgressState = {
          ...prev,
          answeredMcqs: { ...prev.answeredMcqs, [mcqId]: optionIndex },
        };
        if (alreadyAnswered) return nextState;
        return registerStudyActivity(nextState, {
          xpDelta: isCorrect ? 15 : 10,
          questionsDelta: 1,
        });
      });
    },
    [],
  );

  const clearMcqAnswer = useCallback((mcqId: string) => {
    setProgress((prev) => {
      const next = { ...prev.answeredMcqs };
      delete next[mcqId];
      return { ...prev, answeredMcqs: next };
    });
  }, []);

  const recordCeAnswer = useCallback((ceId: string, value: boolean) => {
    setProgress((prev) => {
      const alreadyAnswered = prev.answeredCe[ceId] !== undefined;
      const nextState: StudyProgressState = {
        ...prev,
        answeredCe: { ...prev.answeredCe, [ceId]: value },
      };
      if (alreadyAnswered) return nextState;
      return registerStudyActivity(nextState, {
        xpDelta: 5,
        questionsDelta: 1,
      });
    });
  }, []);

  const recordSimuladoAttempt = useCallback((attempt: SimuladoAttemptRecord) => {
    setProgress((prev) => {
      const bonusXp = 50 + Math.round(attempt.pct * 0.5);
      const nextHistory = [attempt, ...(prev.simuladoHistory ?? [])].slice(0, 30);
      return registerStudyActivity(
        {
          ...prev,
          simuladoHistory: nextHistory,
        },
        { xpDelta: bonusXp },
      );
    });
  }, []);

  const updateDailyGoalTargets = useCallback(
    (lessonsTarget: number, questionsTarget: number) => {
      setProgress((prev) => {
        const current = normalizeDailyGoal(prev.dailyGoal);
        return {
          ...prev,
          dailyGoal: {
            ...current,
            lessonsTarget: Math.max(1, Math.min(15, lessonsTarget)),
            questionsTarget: Math.max(1, Math.min(50, questionsTarget)),
          },
        };
      });
    },
    [],
  );

  const toggleTheme = useCallback(() => {
    setProgress((prev) => ({
      ...prev,
      theme: prev.theme === 'dark' ? 'light' : 'dark',
    }));
  }, []);

  const setFontScale = useCallback((scale: 'sm' | 'base' | 'lg') => {
    setProgress((prev) => ({ ...prev, fontScale: scale }));
  }, []);

  const setLastVisited = useCallback(
    (subject: SubjectKey, moduleKey: string, topicId: string, label: string) => {
      const entry: LastVisitedEntry = { subject, moduleKey, topicId, label };
      setProgress((prev) => ({
        ...prev,
        lastVisited: entry,
        lastVisitedBySubject: {
          ...(prev.lastVisitedBySubject ?? {}),
          [subject]: entry,
        },
      }));
    },
    [],
  );

  const toggleSidebar = useCallback(() => {
    setProgress((prev) => ({
      ...prev,
      sidebarCollapsed: !prev.sidebarCollapsed,
    }));
  }, []);

  const togglePomodoro = useCallback(() => {
    setPomoRunning((r) => !r);
  }, []);

  const resetPomodoro = useCallback(
    (mode?: 'focus' | 'break') => {
      const target = mode ?? pomoMode;
      setPomoMode(target);
      setPomoRunning(false);
      setPomoSeconds(target === 'focus' ? 25 * 60 : 5 * 60);
    },
    [pomoMode],
  );

  return {
    progress,
    subjectDataMap,
    loadingSubjects,
    errorBySubject,
    reloadSubject: (s: SubjectKey) => loadSubject(s, true),
    ensureSubjectLoaded: (s: SubjectKey) => loadSubject(s, false),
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
    pomodoro: {
      mode: pomoMode,
      seconds: pomoSeconds,
      running: pomoRunning,
      toggle: togglePomodoro,
      reset: resetPomodoro,
    },
  };
}
