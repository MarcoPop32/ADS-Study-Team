export type AtpModuleKey =
  | 'vetores'
  | 'matrizes'
  | 'strings'
  | 'ponteiros'
  | 'structs'
  | 'arquivos';

export type AtpFront = 'atp1' | 'atp2';

export type AppSection =
  | 'landing'
  | 'dashboard'
  | 'aulas'
  | 'questoes'
  | 'simulados'
  | 'laboratorio'
  | 'playground'
  | 'desempenho';

export interface AtpModuleMeta {
  key: AtpModuleKey;
  order: string;
  front: AtpFront;
  frontLabel: string;
  title: string;
  shortTitle: string;
  subtitle: string;
  accentBar: string;
  accentText: string;
  accentSoft: string;
  accentBorder: string;
}

export const ATP_MODULES: AtpModuleMeta[] = [
  {
    key: 'vetores',
    order: '01',
    front: 'atp1',
    frontLabel: 'ATP I · Estruturas Lineares',
    title: 'Vetores em C',
    shortTitle: 'Vetores',
    subtitle: 'Declaração, indexação contígua na RAM, percurso, busca e passagem para funções.',
    accentBar: 'bg-sky-500',
    accentText: 'text-sky-600 dark:text-sky-400',
    accentSoft: 'bg-sky-50 dark:bg-sky-950/50',
    accentBorder: 'border-sky-500/40',
  },
  {
    key: 'matrizes',
    order: '02',
    front: 'atp1',
    frontLabel: 'ATP I · Estruturas Bidimensionais',
    title: 'Matrizes em C',
    shortTitle: 'Matrizes',
    subtitle: 'Layout row-major, diagonais, transposição, laços aninhados e matrizes dinâmicas.',
    accentBar: 'bg-indigo-500',
    accentText: 'text-indigo-600 dark:text-indigo-400',
    accentSoft: 'bg-indigo-50 dark:bg-indigo-950/50',
    accentBorder: 'border-indigo-500/40',
  },
  {
    key: 'strings',
    order: '03',
    front: 'atp1',
    frontLabel: 'ATP I · Manipulação de Texto',
    title: 'Strings em C',
    shortTitle: 'Strings',
    subtitle: 'Vetores de char terminados em \\0, fgets seguro, string.h e buffers sem overflow.',
    accentBar: 'bg-teal-500',
    accentText: 'text-teal-600 dark:text-teal-400',
    accentSoft: 'bg-teal-50 dark:bg-teal-950/50',
    accentBorder: 'border-teal-500/40',
  },
  {
    key: 'ponteiros',
    order: '04',
    front: 'atp2',
    frontLabel: 'ATP II · Memória & Endereçamento',
    title: 'Ponteiros e Alocação Dinâmica',
    shortTitle: 'Ponteiros',
    subtitle: 'Operadores & e *, aritmética de endereços, Stack vs. Heap, malloc, realloc e free.',
    accentBar: 'bg-blue-500',
    accentText: 'text-blue-600 dark:text-blue-400',
    accentSoft: 'bg-blue-50 dark:bg-blue-950/50',
    accentBorder: 'border-blue-500/40',
  },
  {
    key: 'structs',
    order: '05',
    front: 'atp2',
    frontLabel: 'ATP II · Tipos Compostos',
    title: 'Structs, Unions e Enums',
    shortTitle: 'Structs',
    subtitle: 'typedef, operador seta (->), alinhamento/padding na RAM e vetores dinâmicos de registros.',
    accentBar: 'bg-violet-500',
    accentText: 'text-violet-600 dark:text-violet-400',
    accentSoft: 'bg-violet-50 dark:bg-violet-950/50',
    accentBorder: 'border-violet-500/40',
  },
  {
    key: 'arquivos',
    order: '06',
    front: 'atp2',
    frontLabel: 'ATP II · Persistência em Disco',
    title: 'Arquivos Texto e Binário',
    shortTitle: 'Arquivos',
    subtitle: 'FILE*, modos fopen, fprintf/fscanf, serialização binária fwrite/fread e cursor fseek.',
    accentBar: 'bg-emerald-500',
    accentText: 'text-emerald-600 dark:text-emerald-400',
    accentSoft: 'bg-emerald-50 dark:bg-emerald-950/50',
    accentBorder: 'border-emerald-500/40',
  },
];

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

export interface CTopic {
  id: string;
  num: string;
  title: string;
  pdfRef: string;
  summary: string;
  conceptHtml: string;
  code: string;
  logicSteps: string[];
  pitfall: string;
  memoryDiagram?: MemoryDiagram;
  tracers?: CodeTracer[];
}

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
  desc?: string;
}

export interface SimuladoQuestion {
  id: string;
  part: number;
  type: 'mcq' | 'trace' | 'bughunt' | 'step_code' | 'code';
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
  ponteiros: CTopic[];
  structs: CTopic[];
  arquivos: CTopic[];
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
  vetores: CTopic[];
  matrizes: CTopic[];
  strings: CTopic[];
  exercises: ClassicalProblem[];
  simulados: SimuladoExam[];
  categoryExercises: {
    vetores: McqQuestion[];
    matrizes: McqQuestion[];
    strings: McqQuestion[];
  };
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
  examId: string;
  title: string;
  groupLabel: string;
  earned: number;
  max: number;
  pct: number;
  finishedAt: string;
  topicBreakdown?: SimuladoTopicBreakdown[];
}

export interface StudyProgressState {
  completedTopics: string[];
  bookmarkedMcqs: string[];
  answeredMcqs: Record<string, number>;
  answeredCe: Record<string, boolean>;
  theme: 'light' | 'dark';
  fontScale: 'sm' | 'base' | 'lg';
  lastVisited?: {
    moduleKey: AtpModuleKey;
    topicId: string;
    label: string;
  };
  streakDays: number;
  lastStudyDate?: string;
  dailyGoal: DailyGoalState;
  xp: number;
  simuladoHistory: SimuladoAttemptRecord[];
  sidebarCollapsed: boolean;
}
