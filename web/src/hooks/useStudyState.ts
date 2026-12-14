import { useCallback, useEffect, useState } from 'react';
import type {
  Atp1Dataset,
  Atp2Dataset,
  AtpModuleKey,
  DailyGoalState,
  SimuladoAttemptRecord,
  StudyProgressState,
} from '../types/study';

const STORAGE_KEY = 'ads_atp_platform_v2';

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
};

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
    const completedTopics = Array.isArray(parsed.completedTopics) ? parsed.completedTopics : [];
    const answeredMcqs =
      parsed.answeredMcqs && typeof parsed.answeredMcqs === 'object' ? parsed.answeredMcqs : {};
    const answeredCe =
      parsed.answeredCe && typeof parsed.answeredCe === 'object' ? parsed.answeredCe : {};

    // Retroactive XP seed for users migrating from v2 prior to XP field
    const legacyXp =
      completedTopics.length * 25 +
      Object.keys(answeredMcqs).length * 10 +
      Object.keys(answeredCe).length * 5;

    return {
      ...DEFAULT_STATE,
      ...parsed,
      completedTopics,
      bookmarkedMcqs: Array.isArray(parsed.bookmarkedMcqs) ? parsed.bookmarkedMcqs : [],
      answeredMcqs,
      answeredCe,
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

export interface AtpDatasets {
  atp2: Atp2Dataset | null;
  atp1: Atp1Dataset | null;
  loading: boolean;
  error: string | null;
}

export function useStudyState() {
  const [progress, setProgress] = useState<StudyProgressState>(loadInitialState);
  const [datasets, setDatasets] = useState<AtpDatasets>({
    atp2: null,
    atp1: null,
    loading: true,
    error: null,
  });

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

  const loadDatasets = useCallback(async () => {
    setDatasets((d) => ({ ...d, loading: true, error: null }));
    try {
      const base = import.meta.env.BASE_URL || './';
      const [resAtp2, resAtp1] = await Promise.all([
        fetch(`${base}data/atp2.json`),
        fetch(`${base}data/atp1.json`),
      ]);
      if (!resAtp2.ok || !resAtp1.ok) {
        throw new Error('Não foi possível carregar os módulos de ATP.');
      }
      const [atp2, atp1] = await Promise.all([
        resAtp2.json() as Promise<Atp2Dataset>,
        resAtp1.json() as Promise<Atp1Dataset>,
      ]);
      setDatasets({
        atp2,
        atp1,
        loading: false,
        error: null,
      });
    } catch (err) {
      setDatasets((d) => ({
        ...d,
        loading: false,
        error: err instanceof Error ? err.message : 'Erro ao carregar o acervo de ATP.',
      }));
    }
  }, []);

  useEffect(() => {
    void loadDatasets();
  }, [loadDatasets]);

  const toggleTopicCompleted = useCallback((topicId: string) => {
    setProgress((prev) => {
      const exists = prev.completedTopics.includes(topicId);
      const nextCompleted = exists
        ? prev.completedTopics.filter((id) => id !== topicId)
        : [...prev.completedTopics, topicId];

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
  }, []);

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
    (moduleKey: AtpModuleKey, topicId: string, label: string) => {
      setProgress((prev) => ({
        ...prev,
        lastVisited: { moduleKey, topicId, label },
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
    datasets,
    reloadDatasets: loadDatasets,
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
