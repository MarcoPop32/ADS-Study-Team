import {
  SUBJECT_MAP,
  SUBJECTS,
  getSubjectMeta,
  isSubjectKey,
  type ModuleMeta,
  type SubjectIconName,
  type SubjectKey,
  type SubjectLanguage,
  type SubjectMeta,
} from './subjects';

export {
  SUBJECTS,
  SUBJECT_MAP,
  getSubjectMeta,
  isSubjectKey,
  type ModuleMeta,
  type SubjectIconName,
  type SubjectKey,
  type SubjectLanguage,
  type SubjectMeta,
};

export type AtpModuleKey = string;
export type AtpFront = string;
export type AtpModuleMeta = ModuleMeta;

export const ATP_MODULES: ModuleMeta[] = SUBJECT_MAP.atp.modules;

export type AppSection =
  | 'landing'
  | 'dashboard'
  | 'aulas'
  | 'questoes'
  | 'simulados'
  | 'laboratorio'
  | 'playground'
  | 'desempenho';

export type CellVisualState = 'normal' | 'active' | 'modified' | 'eof';

export interface MemoryCell {
  idx?: number;
  addr?: string;
  label?: string;
  val: string;
  tag?: string;
  active?: boolean;
  changed?: boolean;
  ptr?: boolean;
  state?: CellVisualState;
  ptrs?: string[];
}

export interface MemoryDiagram {
  caption?: string;
  cells?: MemoryCell[];
  grid?: string[][];
}

export interface TracerStep {
  line: number;
  vars: Record<string, string>;
  note: string;
  cells?: Array<MemoryCell | string | number>;
  active?: number[];
  ptrs?: Record<string, string>;
  grid?: Array<Array<MemoryCell | string | number>>;
  active2d?: [number, number][];
}

export interface CodeTracer {
  id: string;
  tabLabel: string;
  badge: string;
  title: string;
  desc: string;
  kind: '1d' | '2d';
  codeLines: string[];
  steps: TracerStep[];
}

export interface TopicVisualPayload {
  kind:
    | 'memory'
    | 'heap'
    | 'list'
    | 'tree'
    | 'graph'
    | 'sort'
    | 'hash'
    | 'chart'
    | 'er'
    | 'algebra'
    | 'table';
  data: unknown;
}

export interface StudyTopic {
  id: string;
  num: string;
  title: string;
  pdfRef: string;
  summary: string;
  conceptHtml: string;
  language?: SubjectLanguage;
  code: string;
  logicSteps: string[];
  pitfall: string;
  memoryDiagram?: MemoryDiagram;
  visual?: TopicVisualPayload;
  tracers?: CodeTracer[];
}

/** Compatibility alias for legacy ATP components */
export type CTopic = StudyTopic;

export interface McqQuestion {
  id: string;
  category: string;
  subtopic: string;
  level: string;
  title: string;
  stem: string;
  code?: string;
  options: string[];
  correct: number;
  gabaritoResumo: string;
  steps: string[];
  optionExplanations: string[];
  solutionCode?: string;
}

export interface CertoErradoItem {
  id: string;
  category: string;
  subtopic: string;
  statement: string;
  answer: boolean;
  steps: string[];
  keyPoint: string;
}

export interface ClassicalProblem {
  id: string;
  module: string;
  source: string;
  title: string;
  problem: string;
  idea: string;
  code: string;
  trace?: string;
}

export interface SimuladoBug {
  line: number;
  desc?: string;
  fix?: string;
  keywords?: string[];
  explanation?: string;
}

export interface SimuladoTest {
  input?: string;
  expected?: string;
  stdin?: string;
  stdout?: string;
  in?: string;
  out?: string;
  desc?: string;
}

export type SimuladoQuestionType =
  | 'mcq'
  | 'trace'
  | 'bughunt'
  | 'step_code'
  | 'code'
  | 'calc'
  | 'interpret'
  | 'sql'
  | 'algebra'
  | 'model';

export interface SimuladoQuestion {
  id: string;
  part: number;
  type: SimuladoQuestionType;
  points: number;
  title: string;
  prompt: string;
  code?: string;
  numberedCode?: string[];
  options?: string[];
  correct?: number;
  explanations?: string[];
  partAPrompt?: string;
  partAPoints?: number;
  partAKeywords?: string[];
  partAModel?: string;
  expectedOutput?: string;
  partBPrompt?: string;
  partBPoints?: number;
  partBKeywords?: string[];
  partBModel?: string;
  traceSteps?: string[];
  bugs?: SimuladoBug[];
  ioExample?: string;
  starter?: string;
  tests?: SimuladoTest[];
  modelCode?: string;
  solutionNote?: string;
  numericAnswer?: number;
  tolerance?: number;
  schemaSql?: string;
  seedSql?: string;
  expectedRows?: unknown[];
}

export interface SimuladoExam {
  id: string;
  title: string;
  subtitle: string;
  durationSec: number;
  questions: SimuladoQuestion[];
}

export interface CheatSheetCard {
  title: string;
  badge?: string;
  summary: string;
  items?: string[];
  code?: string;
}

export interface CheatSheetPanel {
  id: string;
  tabLabel: string;
  title: string;
  cards: CheatSheetCard[];
}

export interface Atp2Dataset {
  ponteiros: StudyTopic[];
  structs: StudyTopic[];
  arquivos: StudyTopic[];
  categoryExercises: {
    ponteiros: McqQuestion[];
    structs: McqQuestion[];
    arquivos: McqQuestion[];
  };
  certoErrado: CertoErradoItem[];
  classical: ClassicalProblem[];
  simulados: SimuladoExam[];
  cheatsheet: CheatSheetPanel[];
}

export interface Atp1Dataset {
  vetores: StudyTopic[];
  matrizes: StudyTopic[];
  strings: StudyTopic[];
  exercises: ClassicalProblem[];
  simulados: SimuladoExam[];
  categoryExercises: {
    vetores: McqQuestion[];
    matrizes: McqQuestion[];
    strings: McqQuestion[];
  };
}

export interface GenericFrontDataset {
  subject: SubjectKey;
  front: string;
  modules: Record<string, StudyTopic[]>;
  categoryExercises: Record<string, McqQuestion[]>;
  certoErrado: CertoErradoItem[];
  classical: ClassicalProblem[];
  simulados: SimuladoExam[];
  cheatsheet: CheatSheetPanel[];
}

export interface NormalizedSimuladoEntry {
  frontId: string;
  groupLabel: string;
  exam: SimuladoExam;
}

export interface NormalizedSubjectData {
  subject: SubjectKey;
  modules: Record<string, StudyTopic[]>;
  categoryExercises: Record<string, McqQuestion[]>;
  certoErrado: CertoErradoItem[];
  classical: ClassicalProblem[];
  simulados: NormalizedSimuladoEntry[];
  cheatsheet: CheatSheetPanel[];
}

export interface DailyGoalState {
  lessonsTarget: number;
  questionsTarget: number;
  date: string;
  lessonsDoneToday: number;
  questionsDoneToday: number;
}

export interface SimuladoTopicBreakdown {
  label: string;
  earned: number;
  max: number;
}

export interface SimuladoAttemptRecord {
  id: string;
  subject?: SubjectKey;
  examId: string;
  title: string;
  groupLabel: string;
  earned: number;
  max: number;
  pct: number;
  finishedAt: string;
  topicBreakdown?: SimuladoTopicBreakdown[];
}

export interface LastVisitedEntry {
  subject?: SubjectKey;
  moduleKey: string;
  topicId: string;
  label: string;
}

export interface StudyProgressState {
  activeSubject: SubjectKey;
  completedTopics: string[];
  bookmarkedMcqs: string[];
  answeredMcqs: Record<string, number>;
  answeredCe: Record<string, boolean>;
  theme: 'light' | 'dark';
  fontScale: 'sm' | 'base' | 'lg';
  lastVisited?: LastVisitedEntry;
  lastVisitedBySubject?: Partial<Record<SubjectKey, LastVisitedEntry>>;
  streakDays: number;
  lastStudyDate?: string;
  dailyGoal: DailyGoalState;
  xp: number;
  simuladoHistory: SimuladoAttemptRecord[];
  sidebarCollapsed: boolean;
}

/**
 * Generates the normalized progress storage key for a topic inside a subject/module.
 */
export function makeTopicProgressKey(
  subject: SubjectKey,
  moduleKey: string,
  topicId: string,
): string {
  return `${subject}:${moduleKey}:${topicId}`;
}

/**
 * Checks whether a topic is marked as completed, supporting both namespaced keys
 * (`subject:module:topicId`) and legacy ATP bare IDs (`ptr-1`).
 */
export function isTopicDone(
  completedTopics: string[],
  subject: SubjectKey,
  moduleKey: string,
  topicId: string,
): boolean {
  const key = makeTopicProgressKey(subject, moduleKey, topicId);
  if (completedTopics.includes(key)) return true;
  if (subject === 'atp' && completedTopics.includes(topicId)) return true;
  return false;
}
