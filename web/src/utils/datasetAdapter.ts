import {
  getSubjectMeta,
  type Atp1Dataset,
  type Atp2Dataset,
  type CertoErradoItem,
  type CheatSheetPanel,
  type ClassicalProblem,
  type GenericFrontDataset,
  type McqQuestion,
  type NormalizedSimuladoEntry,
  type NormalizedSubjectData,
  type StudyTopic,
  type SubjectKey,
} from '../types/study';

function adaptAtpDatasets(rawFiles: unknown[]): NormalizedSubjectData {
  const atp1 = rawFiles[0] as Atp1Dataset;
  const atp2 = rawFiles[1] as Atp2Dataset;

  const modules: Record<string, StudyTopic[]> = {
    vetores: atp1?.vetores ?? [],
    matrizes: atp1?.matrizes ?? [],
    strings: atp1?.strings ?? [],
    ponteiros: atp2?.ponteiros ?? [],
    structs: atp2?.structs ?? [],
    arquivos: atp2?.arquivos ?? [],
  };

  const categoryExercises: Record<string, McqQuestion[]> = {
    vetores: atp1?.categoryExercises?.vetores ?? [],
    matrizes: atp1?.categoryExercises?.matrizes ?? [],
    strings: atp1?.categoryExercises?.strings ?? [],
    ponteiros: atp2?.categoryExercises?.ponteiros ?? [],
    structs: atp2?.categoryExercises?.structs ?? [],
    arquivos: atp2?.categoryExercises?.arquivos ?? [],
  };

  const simulados: NormalizedSimuladoEntry[] = [
    ...(atp2?.simulados ?? []).map((exam) => ({
      frontId: 'atp2',
      groupLabel: 'ATP II',
      exam,
    })),
    ...(atp1?.simulados ?? []).map((exam) => ({
      frontId: 'atp1',
      groupLabel: 'ATP I',
      exam,
    })),
  ];

  return {
    subject: 'atp',
    modules,
    categoryExercises,
    certoErrado: atp2?.certoErrado ?? [],
    classical: [...(atp1?.exercises ?? []), ...(atp2?.classical ?? [])],
    simulados,
    cheatsheet: atp2?.cheatsheet ?? [],
  };
}

/**
 * Adapts raw JSON front files for any subject (legacy ATP format or GenericFrontDataset)
 * into a unified NormalizedSubjectData shape consumed by all UI views.
 */
export function adaptSubjectDatasets(
  subject: SubjectKey,
  rawFiles: unknown[],
): NormalizedSubjectData {
  if (subject === 'atp') {
    return adaptAtpDatasets(rawFiles);
  }

  const meta = getSubjectMeta(subject);
  const frontLabels = new Map(meta.fronts.map((f) => [f.id, f.shortLabel]));

  const modules: Record<string, StudyTopic[]> = {};
  const categoryExercises: Record<string, McqQuestion[]> = {};
  const certoErrado: CertoErradoItem[] = [];
  const classical: ClassicalProblem[] = [];
  const simulados: NormalizedSimuladoEntry[] = [];
  const cheatsheet: CheatSheetPanel[] = [];

  for (const raw of rawFiles) {
    const frontData = raw as GenericFrontDataset;
    if (!frontData) continue;

    for (const [modKey, topics] of Object.entries(frontData.modules ?? {})) {
      modules[modKey] = [...(modules[modKey] ?? []), ...topics];
    }

    for (const [modKey, mcqs] of Object.entries(frontData.categoryExercises ?? {})) {
      categoryExercises[modKey] = [...(categoryExercises[modKey] ?? []), ...mcqs];
    }

    if (Array.isArray(frontData.certoErrado)) {
      certoErrado.push(...frontData.certoErrado);
    }
    if (Array.isArray(frontData.classical)) {
      classical.push(...frontData.classical);
    }
    if (Array.isArray(frontData.simulados)) {
      const groupLabel = frontLabels.get(frontData.front) ?? frontData.front.toUpperCase();
      for (const exam of frontData.simulados) {
        simulados.push({
          frontId: frontData.front,
          groupLabel,
          exam,
        });
      }
    }
    if (Array.isArray(frontData.cheatsheet)) {
      cheatsheet.push(...frontData.cheatsheet);
    }
  }

  return {
    subject,
    modules,
    categoryExercises,
    certoErrado,
    classical,
    simulados,
    cheatsheet,
  };
}
