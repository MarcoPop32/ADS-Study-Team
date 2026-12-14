import { useMemo } from 'react';
import {
  ATP_MODULES,
  type Atp1Dataset,
  type Atp2Dataset,
  type AtpModuleKey,
  type AtpModuleMeta,
  type CTopic,
  type McqQuestion,
  type StudyProgressState,
} from '../types/study';

export interface ModuleAnalytics {
  meta: AtpModuleMeta;
  topics: CTopic[];
  mcqs: McqQuestion[];
  doneTopics: number;
  totalTopics: number;
  topicPct: number;
  answeredMcqs: number;
  correctMcqs: number;
  wrongMcqs: number;
  totalMcqs: number;
  accuracyPct: number;
  nextPendingTopic: CTopic | null;
}

export interface RecommendedReviewItem {
  id: string;
  kind: 'wrong_mcq' | 'bookmarked_mcq' | 'next_lesson';
  moduleKey: AtpModuleKey;
  moduleLabel: string;
  title: string;
  subtitle: string;
  targetId: string;
}

const XP_PER_LEVEL = 250;

/**
 * Derives module-by-module progress, accuracy rates, XP/level metrics,
 * and prioritized review recommendations from the bundled ATP datasets.
 */
export function useStudyAnalytics(
  atp1: Atp1Dataset | null,
  atp2: Atp2Dataset | null,
  progress: StudyProgressState,
) {
  return useMemo(() => {
    if (!atp1 || !atp2) {
      return {
        totalTopics: 91,
        completedCount: 0,
        overallPct: 0,
        totalMcqs: 180,
        totalAnsweredMcqs: 0,
        totalCorrectMcqs: 0,
        totalWrongMcqs: 0,
        overallAccuracyPct: 0,
        ceAnsweredCount: 0,
        ceCorrectCount: 0,
        level: 1,
        currentLevelXp: 0,
        nextLevelXp: XP_PER_LEVEL,
        levelProgressPct: 0,
        moduleStats: [] as ModuleAnalytics[],
        recommendedReviews: [] as RecommendedReviewItem[],
        simuladosSummary: {
          count: 0,
          avgPct: 0,
          bestPct: 0,
          history: progress.simuladoHistory ?? [],
        },
      };
    }

    const topicsByMod: Record<AtpModuleKey, CTopic[]> = {
      vetores: atp1.vetores,
      matrizes: atp1.matrizes,
      strings: atp1.strings,
      ponteiros: atp2.ponteiros,
      structs: atp2.structs,
      arquivos: atp2.arquivos,
    };

    const mcqsByMod: Record<AtpModuleKey, McqQuestion[]> = {
      vetores: atp1.categoryExercises.vetores,
      matrizes: atp1.categoryExercises.matrizes,
      strings: atp1.categoryExercises.strings,
      ponteiros: atp2.categoryExercises.ponteiros,
      structs: atp2.categoryExercises.structs,
      arquivos: atp2.categoryExercises.arquivos,
    };

    const doneSet = new Set(progress.completedTopics);

    const moduleStats: ModuleAnalytics[] = ATP_MODULES.map((meta) => {
      const topics = topicsByMod[meta.key] ?? [];
      const mcqs = mcqsByMod[meta.key] ?? [];
      const doneTopics = topics.filter((t) => doneSet.has(t.id)).length;
      const topicPct = topics.length > 0 ? Math.round((doneTopics / topics.length) * 100) : 0;

      const answeredList = mcqs.filter((q) => progress.answeredMcqs[q.id] !== undefined);
      const correctCount = answeredList.filter(
        (q) => progress.answeredMcqs[q.id] === q.correct,
      ).length;
      const wrongCount = answeredList.length - correctCount;
      const accuracyPct =
        answeredList.length > 0 ? Math.round((correctCount / answeredList.length) * 100) : 0;

      const nextPendingTopic = topics.find((t) => !doneSet.has(t.id)) ?? topics[0] ?? null;

      return {
        meta,
        topics,
        mcqs,
        doneTopics,
        totalTopics: topics.length,
        topicPct,
        answeredMcqs: answeredList.length,
        correctMcqs: correctCount,
        wrongMcqs: wrongCount,
        totalMcqs: mcqs.length,
        accuracyPct,
        nextPendingTopic,
      };
    });

    const totalTopics = moduleStats.reduce((acc, m) => acc + m.totalTopics, 0);
    const completedCount = moduleStats.reduce((acc, m) => acc + m.doneTopics, 0);
    const overallPct = totalTopics > 0 ? Math.round((completedCount / totalTopics) * 100) : 0;

    const totalMcqs = moduleStats.reduce((acc, m) => acc + m.totalMcqs, 0);
    const totalAnsweredMcqs = moduleStats.reduce((acc, m) => acc + m.answeredMcqs, 0);
    const totalCorrectMcqs = moduleStats.reduce((acc, m) => acc + m.correctMcqs, 0);
    const totalWrongMcqs = totalAnsweredMcqs - totalCorrectMcqs;
    const overallAccuracyPct =
      totalAnsweredMcqs > 0 ? Math.round((totalCorrectMcqs / totalAnsweredMcqs) * 100) : 0;

    const ceAnsweredList = atp2.certoErrado.filter((item) => progress.answeredCe[item.id] !== undefined);
    const ceCorrectCount = ceAnsweredList.filter(
      (item) => progress.answeredCe[item.id] === item.answer,
    ).length;

    const xp = progress.xp || 0;
    const level = Math.floor(xp / XP_PER_LEVEL) + 1;
    const currentLevelXp = xp % XP_PER_LEVEL;
    const levelProgressPct = Math.round((currentLevelXp / XP_PER_LEVEL) * 100);

    // Build prioritized next reviews: wrong MCQs -> bookmarked MCQs -> next pending lesson
    const recommendedReviews: RecommendedReviewItem[] = [];

    for (const mod of moduleStats) {
      for (const q of mod.mcqs) {
        const picked = progress.answeredMcqs[q.id];
        if (picked !== undefined && picked !== q.correct) {
          recommendedReviews.push({
            id: `rev-wrong-${q.id}`,
            kind: 'wrong_mcq',
            moduleKey: mod.meta.key,
            moduleLabel: mod.meta.shortTitle,
            title: q.title,
            subtitle: `Revisar erro · ${q.subtopic} (${q.level})`,
            targetId: q.id,
          });
        }
        if (recommendedReviews.length >= 2) break;
      }
      if (recommendedReviews.length >= 2) break;
    }

    for (const mod of moduleStats) {
      for (const q of mod.mcqs) {
        if (
          progress.bookmarkedMcqs.includes(q.id) &&
          !recommendedReviews.some((r) => r.targetId === q.id)
        ) {
          recommendedReviews.push({
            id: `rev-fav-${q.id}`,
            kind: 'bookmarked_mcq',
            moduleKey: mod.meta.key,
            moduleLabel: mod.meta.shortTitle,
            title: q.title,
            subtitle: `Favorita · ${q.subtopic}`,
            targetId: q.id,
          });
        }
        if (recommendedReviews.length >= 3) break;
      }
      if (recommendedReviews.length >= 3) break;
    }

    const focusModKey = progress.lastVisited?.moduleKey ?? 'ponteiros';
    const orderedMods = [
      ...moduleStats.filter((m) => m.meta.key === focusModKey),
      ...moduleStats.filter((m) => m.meta.key !== focusModKey),
    ];
    for (const mod of orderedMods) {
      const candidate = mod.topics.find((t) => !doneSet.has(t.id));
      if (candidate) {
        recommendedReviews.push({
          id: `rev-lesson-${candidate.id}`,
          kind: 'next_lesson',
          moduleKey: mod.meta.key,
          moduleLabel: mod.meta.shortTitle,
          title: `${candidate.num} ${candidate.title}`,
          subtitle: `Próxima aula pendente em ${mod.meta.shortTitle}`,
          targetId: candidate.id,
        });
      }
      if (recommendedReviews.length >= 4) break;
    }

    const history = progress.simuladoHistory ?? [];
    const avgPct =
      history.length > 0
        ? Math.round(history.reduce((acc, h) => acc + h.pct, 0) / history.length)
        : 0;
    const bestPct =
      history.length > 0 ? Math.max(...history.map((h) => h.pct)) : 0;

    return {
      totalTopics,
      completedCount,
      overallPct,
      totalMcqs,
      totalAnsweredMcqs,
      totalCorrectMcqs,
      totalWrongMcqs,
      overallAccuracyPct,
      ceAnsweredCount: ceAnsweredList.length,
      ceCorrectCount,
      level,
      currentLevelXp,
      nextLevelXp: XP_PER_LEVEL,
      levelProgressPct,
      moduleStats,
      recommendedReviews,
      simuladosSummary: {
        count: history.length,
        avgPct,
        bestPct,
        history,
      },
    };
  }, [atp1, atp2, progress]);
}
