import { useMemo } from 'react';
import {
  SUBJECTS,
  getSubjectMeta,
  isTopicDone,
  type McqQuestion,
  type ModuleMeta,
  type NormalizedSubjectData,
  type StudyProgressState,
  type StudyTopic,
  type SubjectKey,
  type SubjectMeta,
} from '../types/study';

export interface ModuleAnalytics {
  meta: ModuleMeta;
  topics: StudyTopic[];
  mcqs: McqQuestion[];
  doneTopics: number;
  totalTopics: number;
  topicPct: number;
  answeredMcqs: number;
  correctMcqs: number;
  wrongMcqs: number;
  totalMcqs: number;
  accuracyPct: number;
  nextPendingTopic: StudyTopic | null;
}

export interface RecommendedReviewItem {
  id: string;
  kind: 'wrong_mcq' | 'bookmarked_mcq' | 'next_lesson';
  moduleKey: string;
  moduleLabel: string;
  title: string;
  subtitle: string;
  targetId: string;
}

export interface SubjectHubProgress {
  meta: SubjectMeta;
  totalTopics: number;
  completedTopics: number;
  topicPct: number;
  totalMcqs: number;
  answeredMcqs: number;
  simuladosCount: number;
}

const XP_PER_LEVEL = 250;

export function computeHubProgress(
  subjectDataMap: Partial<Record<SubjectKey, NormalizedSubjectData>>,
  progress: StudyProgressState,
): SubjectHubProgress[] {
  return SUBJECTS.map((meta) => {
    const data = subjectDataMap[meta.key];
    if (!data) {
      return {
        meta,
        totalTopics: meta.plannedCounts.topics,
        completedTopics: 0,
        topicPct: 0,
        totalMcqs: meta.plannedCounts.mcqs,
        answeredMcqs: 0,
        simuladosCount: meta.plannedCounts.simulados,
      };
    }

    let totalTopics = 0;
    let completedTopics = 0;
    let totalMcqs = 0;
    let answeredMcqs = 0;

    for (const mod of meta.modules) {
      const topics = data.modules[mod.key] ?? [];
      totalTopics += topics.length;
      completedTopics += topics.filter((t) =>
        isTopicDone(progress.completedTopics, meta.key, mod.key, t.id),
      ).length;

      const mcqs = data.categoryExercises[mod.key] ?? [];
      totalMcqs += mcqs.length;
      answeredMcqs += mcqs.filter((q) => progress.answeredMcqs[q.id] !== undefined).length;
    }

    const topicPct = totalTopics > 0 ? Math.round((completedTopics / totalTopics) * 100) : 0;

    return {
      meta,
      totalTopics,
      completedTopics,
      topicPct,
      totalMcqs,
      answeredMcqs,
      simuladosCount: data.simulados.length,
    };
  });
}

/**
 * Derives module-by-module progress, accuracy rates, XP/level metrics,
 * and prioritized review recommendations for the active subject.
 */
export function useStudyAnalytics(
  subjectKey: SubjectKey,
  data: NormalizedSubjectData | undefined,
  subjectDataMap: Partial<Record<SubjectKey, NormalizedSubjectData>>,
  progress: StudyProgressState,
) {
  return useMemo(() => {
    const subjectMeta = getSubjectMeta(subjectKey);
    const hubProgress = computeHubProgress(subjectDataMap, progress);

    const xp = progress.xp || 0;
    const level = Math.floor(xp / XP_PER_LEVEL) + 1;
    const currentLevelXp = xp % XP_PER_LEVEL;
    const levelProgressPct = Math.round((currentLevelXp / XP_PER_LEVEL) * 100);

    const history = (progress.simuladoHistory ?? []).filter(
      (h) => (h.subject ?? 'atp') === subjectKey,
    );
    const avgPct =
      history.length > 0
        ? Math.round(history.reduce((acc, h) => acc + h.pct, 0) / history.length)
        : 0;
    const bestPct = history.length > 0 ? Math.max(...history.map((h) => h.pct)) : 0;

    if (!data) {
      return {
        subjectMeta,
        totalTopics: subjectMeta.plannedCounts.topics,
        completedCount: 0,
        overallPct: 0,
        totalMcqs: subjectMeta.plannedCounts.mcqs,
        totalAnsweredMcqs: 0,
        totalCorrectMcqs: 0,
        totalWrongMcqs: 0,
        overallAccuracyPct: 0,
        ceAnsweredCount: 0,
        ceCorrectCount: 0,
        ceTotalCount: 0,
        simuladosCount: subjectMeta.plannedCounts.simulados,
        level,
        currentLevelXp,
        nextLevelXp: XP_PER_LEVEL,
        levelProgressPct,
        moduleStats: [] as ModuleAnalytics[],
        recommendedReviews: [] as RecommendedReviewItem[],
        simuladosSummary: {
          count: history.length,
          avgPct,
          bestPct,
          history,
        },
        hubProgress,
      };
    }

    const moduleStats: ModuleAnalytics[] = subjectMeta.modules.map((meta) => {
      const topics = data.modules[meta.key] ?? [];
      const mcqs = data.categoryExercises[meta.key] ?? [];
      const doneTopics = topics.filter((t) =>
        isTopicDone(progress.completedTopics, subjectKey, modKeyOrMeta(meta.key), t.id),
      ).length;
      const topicPct = topics.length > 0 ? Math.round((doneTopics / topics.length) * 100) : 0;

      const answeredList = mcqs.filter((q) => progress.answeredMcqs[q.id] !== undefined);
      const correctCount = answeredList.filter(
        (q) => progress.answeredMcqs[q.id] === q.correct,
      ).length;
      const wrongCount = answeredList.length - correctCount;
      const accuracyPct =
        answeredList.length > 0 ? Math.round((correctCount / answeredList.length) * 100) : 0;

      const nextPendingTopic =
        topics.find((t) => !isTopicDone(progress.completedTopics, subjectKey, meta.key, t.id)) ??
        topics[0] ??
        null;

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

    const ceAnsweredList = data.certoErrado.filter(
      (item) => progress.answeredCe[item.id] !== undefined,
    );
    const ceCorrectCount = ceAnsweredList.filter(
      (item) => progress.answeredCe[item.id] === item.answer,
    ).length;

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

    const lastVisitedForSubj =
      progress.lastVisitedBySubject?.[subjectKey] ??
      (subjectKey === 'atp' ? progress.lastVisited : undefined);
    const focusModKey = lastVisitedForSubj?.moduleKey ?? subjectMeta.modules[0]?.key ?? '';
    const orderedMods = [
      ...moduleStats.filter((m) => m.meta.key === focusModKey),
      ...moduleStats.filter((m) => m.meta.key !== focusModKey),
    ];
    for (const mod of orderedMods) {
      const candidate = mod.topics.find(
        (t) => !isTopicDone(progress.completedTopics, subjectKey, mod.meta.key, t.id),
      );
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

    return {
      subjectMeta,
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
      ceTotalCount: data.certoErrado.length,
      simuladosCount: data.simulados.length,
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
      hubProgress,
    };
  }, [subjectKey, data, subjectDataMap, progress]);
}

function modKeyOrMeta(key: string): string {
  return key;
}
