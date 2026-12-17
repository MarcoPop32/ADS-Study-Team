export type SubjectKey = 'atp' | 'ed' | 'bd' | 'poo' | 'pe';
export type SubjectLanguage = 'c' | 'java' | 'sql' | 'math';
export type SubjectIconName = 'Code2' | 'Network' | 'Database' | 'Boxes' | 'Sigma';

export interface SubjectFrontMeta {
  id: string;
  label: string;
  shortLabel: string;
}

export interface ModuleMeta {
  key: string;
  subject: SubjectKey;
  order: string;
  front: string;
  frontLabel: string;
  title: string;
  shortTitle: string;
  subtitle: string;
  accentBar: string;
  accentText: string;
  accentSoft: string;
  accentBorder: string;
}

export interface SubjectAccentTokens {
  bar: string;
  text: string;
  soft: string;
  border: string;
  badge: string;
  pillActive: string;
}

export interface SubjectMeta {
  key: SubjectKey;
  code: string;
  title: string;
  shortTitle: string;
  period: '1º' | '2º';
  teacher: string;
  workload: { theory: number; practice: number };
  prerequisite?: string;
  ementa: string;
  objective: string;
  bibliography: string[];
  language: SubjectLanguage;
  icon: SubjectIconName;
  accent: SubjectAccentTokens;
  labLabel: string;
  playgroundLabel: string;
  ready: boolean;
  plannedCounts: {
    topics: number;
    mcqs: number;
    simulados: number;
  };
  fronts: SubjectFrontMeta[];
  modules: ModuleMeta[];
  dataFiles: string[];
}

export const SUBJECTS: SubjectMeta[] = [
  {
    key: 'atp',
    code: 'ATP',
    title: 'Algoritmos e Técnicas de Programação',
    shortTitle: 'ATP em C',
    period: '1º',
    teacher: 'IFAM TADS',
    workload: { theory: 48, practice: 32 },
    ementa:
      'Estruturas lineares e bidimensionais em C (vetores, matrizes e strings); endereçamento e ponteiros; alocação dinâmica na Heap; tipos compostos (structs, unions, enums) e persistência em arquivos texto e binário.',
    objective:
      'Dominar lógica imperativa em C com visualização direta de memória Stack/Heap, manipulação de arquivos e resolução de problemas estruturados.',
    bibliography: [
      'DEITEL, P. J.; DEITEL, H. M. C: Como Programar. 6. ed.',
      'SCHILDT, H. C Completo e Total. 3. ed.',
    ],
    language: 'c',
    icon: 'Code2',
    accent: {
      bar: 'bg-blue-500',
      text: 'text-blue-600 dark:text-blue-400',
      soft: 'bg-blue-50 dark:bg-blue-950/50',
      border: 'border-blue-500/40',
      badge: 'border-blue-500/30 bg-blue-50 text-blue-700 dark:bg-blue-950/50 dark:text-blue-300',
      pillActive: 'bg-blue-50 text-blue-700 dark:bg-blue-600/15 dark:text-blue-300',
    },
    labLabel: 'Laboratório C',
    playgroundLabel: 'Playground C',
    ready: true,
    plannedCounts: { topics: 91, mcqs: 180, simulados: 6 },
    fronts: [
      {
        id: 'atp1',
        label: 'Frente 1 · ATP I — Estruturas Lineares, Matrizes e Strings',
        shortLabel: 'ATP I',
      },
      {
        id: 'atp2',
        label: 'Frente 2 · ATP II — Ponteiros, Structs e Arquivos',
        shortLabel: 'ATP II',
      },
    ],
    dataFiles: ['data/atp1.json', 'data/atp2.json'],
    modules: [
      {
        key: 'vetores',
        subject: 'atp',
        order: '01',
        front: 'atp1',
        frontLabel: 'ATP I · Estruturas Lineares',
        title: 'Vetores em C',
        shortTitle: 'Vetores',
        subtitle:
          'Declaração, indexação contígua na RAM, percurso, busca e passagem para funções.',
        accentBar: 'bg-sky-500',
        accentText: 'text-sky-600 dark:text-sky-400',
        accentSoft: 'bg-sky-50 dark:bg-sky-950/50',
        accentBorder: 'border-sky-500/40',
      },
      {
        key: 'matrizes',
        subject: 'atp',
        order: '02',
        front: 'atp1',
        frontLabel: 'ATP I · Estruturas Bidimensionais',
        title: 'Matrizes em C',
        shortTitle: 'Matrizes',
        subtitle:
          'Layout row-major, diagonais, transposição, laços aninhados e matrizes dinâmicas.',
        accentBar: 'bg-indigo-500',
        accentText: 'text-indigo-600 dark:text-indigo-400',
        accentSoft: 'bg-indigo-50 dark:bg-indigo-950/50',
        accentBorder: 'border-indigo-500/40',
      },
      {
        key: 'strings',
        subject: 'atp',
        order: '03',
        front: 'atp1',
        frontLabel: 'ATP I · Manipulação de Texto',
        title: 'Strings em C',
        shortTitle: 'Strings',
        subtitle:
          'Vetores de char terminados em \\0, fgets seguro, string.h e buffers sem overflow.',
        accentBar: 'bg-teal-500',
        accentText: 'text-teal-600 dark:text-teal-400',
        accentSoft: 'bg-teal-50 dark:bg-teal-950/50',
        accentBorder: 'border-teal-500/40',
      },
      {
        key: 'ponteiros',
        subject: 'atp',
        order: '04',
        front: 'atp2',
        frontLabel: 'ATP II · Memória & Endereçamento',
        title: 'Ponteiros e Alocação Dinâmica',
        shortTitle: 'Ponteiros',
        subtitle:
          'Operadores & e *, aritmética de endereços, Stack vs. Heap, malloc, realloc e free.',
        accentBar: 'bg-blue-500',
        accentText: 'text-blue-600 dark:text-blue-400',
        accentSoft: 'bg-blue-50 dark:bg-blue-950/50',
        accentBorder: 'border-blue-500/40',
      },
      {
        key: 'structs',
        subject: 'atp',
        order: '05',
        front: 'atp2',
        frontLabel: 'ATP II · Tipos Compostos',
        title: 'Structs, Unions e Enums',
        shortTitle: 'Structs',
        subtitle:
          'typedef, operador seta (->), alinhamento/padding na RAM e vetores dinâmicos de registros.',
        accentBar: 'bg-violet-500',
        accentText: 'text-violet-600 dark:text-violet-400',
        accentSoft: 'bg-violet-50 dark:bg-violet-950/50',
        accentBorder: 'border-violet-500/40',
      },
      {
        key: 'arquivos',
        subject: 'atp',
        order: '06',
        front: 'atp2',
        frontLabel: 'ATP II · Persistência em Disco',
        title: 'Arquivos Texto e Binário',
        shortTitle: 'Arquivos',
        subtitle:
          'FILE*, modos fopen, fprintf/fscanf, serialização binária fwrite/fread e cursor fseek.',
        accentBar: 'bg-emerald-500',
        accentText: 'text-emerald-600 dark:text-emerald-400',
        accentSoft: 'bg-emerald-50 dark:bg-emerald-950/50',
        accentBorder: 'border-emerald-500/40',
      },
    ],
  },
  {
    key: 'ed',
    code: 'ED',
    title: 'Estrutura de Dados',
    shortTitle: 'Estruturas em C',
    period: '2º',
    teacher: 'Sergio Augusto C. Bezerra',
    workload: { theory: 48, practice: 32 },
    prerequisite: 'ATP',
    ementa:
      'TADs e alocação dinâmica; Arquivos; Listas; Pilhas; Filas; Hashing; Árvores binárias; Algoritmos de classificação; Grafos; Compressão de dados.',
    objective:
      'Projetar, analisar assintoticamente e implementar estruturas de dados lineares e não lineares em C sobre ponteiros e alocação dinâmica.',
    bibliography: [
      'ZIVIANI, N. Projeto de Algoritmos com Implementações em Java e C++.',
      'CORMEN, T. H. et al. Algoritmos: Teoria e Prática. 3. ed.',
      'DROZDEK, A. Data Structures and Algorithms in C++. 4. ed.',
    ],
    language: 'c',
    icon: 'Network',
    accent: {
      bar: 'bg-emerald-500',
      text: 'text-emerald-600 dark:text-emerald-400',
      soft: 'bg-emerald-50 dark:bg-emerald-950/50',
      border: 'border-emerald-500/40',
      badge:
        'border-emerald-500/30 bg-emerald-50 text-emerald-700 dark:bg-emerald-950/50 dark:text-emerald-300',
      pillActive: 'bg-emerald-50 text-emerald-700 dark:bg-emerald-600/15 dark:text-emerald-300',
    },
    labLabel: 'Laboratório ED',
    playgroundLabel: 'Playground C',
    ready: false,
    plannedCounts: { topics: 96, mcqs: 180, simulados: 6 },
    fronts: [
      { id: 'ed1', label: 'Frente ED I · Estruturas Lineares e Complexidade', shortLabel: 'ED I' },
      { id: 'ed2', label: 'Frente ED II · Não Lineares, Ordenação e Grafos', shortLabel: 'ED II' },
    ],
    dataFiles: ['data/ed1.json', 'data/ed2.json'],
    modules: [
      {
        key: 'ed-tad',
        subject: 'ed',
        order: '01',
        front: 'ed1',
        frontLabel: 'ED I · Fundamentos e Análise',
        title: 'TAD, Alocação Dinâmica e Complexidade',
        shortTitle: 'TAD & Big-O',
        subtitle: 'TADs (.h/.c), notação O/Ω/Θ, análise de casos e arquivos de registros.',
        accentBar: 'bg-emerald-500',
        accentText: 'text-emerald-600 dark:text-emerald-400',
        accentSoft: 'bg-emerald-50 dark:bg-emerald-950/50',
        accentBorder: 'border-emerald-500/40',
      },
      {
        key: 'ed-listas',
        subject: 'ed',
        order: '02',
        front: 'ed1',
        frontLabel: 'ED I · Encadeamento',
        title: 'Listas Sequenciais e Encadeadas',
        shortTitle: 'Listas',
        subtitle: 'Lista contígua, simplesmente/duplamente encadeada, circular, sentinela e void*.',
        accentBar: 'bg-teal-500',
        accentText: 'text-teal-600 dark:text-teal-400',
        accentSoft: 'bg-teal-50 dark:bg-teal-950/50',
        accentBorder: 'border-teal-500/40',
      },
      {
        key: 'ed-pilhas-filas',
        subject: 'ed',
        order: '03',
        front: 'ed1',
        frontLabel: 'ED I · Disciplinas LIFO e FIFO',
        title: 'Pilhas, Filas e Deques',
        shortTitle: 'Pilhas & Filas',
        subtitle: 'Pilha estática/dinâmica, pós-fixa, fila circular, deque e fila de prioridade.',
        accentBar: 'bg-cyan-500',
        accentText: 'text-cyan-600 dark:text-cyan-400',
        accentSoft: 'bg-cyan-50 dark:bg-cyan-950/50',
        accentBorder: 'border-cyan-500/40',
      },
      {
        key: 'ed-hashing',
        subject: 'ed',
        order: '04',
        front: 'ed2',
        frontLabel: 'ED II · Acesso em Tempo Constante',
        title: 'Tabelas Hash e Tratamento de Colisões',
        shortTitle: 'Hashing',
        subtitle: 'Divisão/multiplicação, encadeamento separado, endereçamento aberto e rehash.',
        accentBar: 'bg-emerald-500',
        accentText: 'text-emerald-600 dark:text-emerald-400',
        accentSoft: 'bg-emerald-50 dark:bg-emerald-950/50',
        accentBorder: 'border-emerald-500/40',
      },
      {
        key: 'ed-arvores',
        subject: 'ed',
        order: '05',
        front: 'ed2',
        frontLabel: 'ED II · Hierarquias',
        title: 'Árvores Binárias, ABB, AVL e Heaps',
        shortTitle: 'Árvores',
        subtitle: 'Percursos, busca/inserção/remoção em ABB, rotações AVL e heap binário.',
        accentBar: 'bg-green-500',
        accentText: 'text-green-600 dark:text-green-400',
        accentSoft: 'bg-green-50 dark:bg-green-950/50',
        accentBorder: 'border-green-500/40',
      },
      {
        key: 'ed-ordenacao-grafos',
        subject: 'ed',
        order: '06',
        front: 'ed2',
        frontLabel: 'ED II · Algoritmos Clássicos',
        title: 'Ordenação, Grafos e Compressão',
        shortTitle: 'Grafos & Sort',
        subtitle: 'Quick/Merge/Heap/Radix sort, BFS/DFS/Dijkstra/MST, RLE e Huffman.',
        accentBar: 'bg-teal-500',
        accentText: 'text-teal-600 dark:text-teal-400',
        accentSoft: 'bg-teal-50 dark:bg-teal-950/50',
        accentBorder: 'border-teal-500/40',
      },
    ],
  },
  {
    key: 'bd',
    code: 'MPIBD',
    title: 'Modelagem, Projeto e Implementação de Banco de Dados',
    shortTitle: 'Banco de Dados',
    period: '2º',
    teacher: 'Marcelo Chamy',
    workload: { theory: 48, practice: 32 },
    ementa:
      'Conceitos de BD e SGBDs; MER e MER Estendido; operações de atualização e tratamento de violações de integridade; Álgebra Relacional; Linguagem SQL.',
    objective:
      'Modelar bancos de dados conceituais e relacionais normalizados, aplicar álgebra relacional e implementar consultas e restrições em SQL.',
    bibliography: [
      'ELMASRI, R.; NAVATHE, S. B. Sistemas de Banco de Dados.',
      'MACHADO, F. N. R. Banco de Dados: Projeto e Implementação.',
    ],
    language: 'sql',
    icon: 'Database',
    accent: {
      bar: 'bg-cyan-500',
      text: 'text-cyan-600 dark:text-cyan-400',
      soft: 'bg-cyan-50 dark:bg-cyan-950/50',
      border: 'border-cyan-500/40',
      badge: 'border-cyan-500/30 bg-cyan-50 text-cyan-700 dark:bg-cyan-950/50 dark:text-cyan-300',
      pillActive: 'bg-cyan-50 text-cyan-700 dark:bg-cyan-600/15 dark:text-cyan-300',
    },
    labLabel: 'Laboratório SQL',
    playgroundLabel: 'Playground SQL',
    ready: false,
    plannedCounts: { topics: 90, mcqs: 180, simulados: 6 },
    fronts: [
      { id: 'bd1', label: 'Frente BD I · Conceitos, MER e EER', shortLabel: 'BD I' },
      { id: 'bd2', label: 'Frente BD II · Relacional, Álgebra e SQL', shortLabel: 'BD II' },
    ],
    dataFiles: ['data/bd1.json', 'data/bd2.json'],
    modules: [
      {
        key: 'bd-conceitos',
        subject: 'bd',
        order: '01',
        front: 'bd1',
        frontLabel: 'BD I · Arquitetura',
        title: 'Conceitos de BD e SGBDs',
        shortTitle: 'Conceitos SGBD',
        subtitle: 'Arquitetura 3 esquemas, independência de dados, DDL/DML e propriedades ACID.',
        accentBar: 'bg-cyan-500',
        accentText: 'text-cyan-600 dark:text-cyan-400',
        accentSoft: 'bg-cyan-50 dark:bg-cyan-950/50',
        accentBorder: 'border-cyan-500/40',
      },
      {
        key: 'bd-mer',
        subject: 'bd',
        order: '02',
        front: 'bd1',
        frontLabel: 'BD I · Modelagem Conceitual',
        title: 'Modelo Entidade-Relacionamento (MER)',
        shortTitle: 'MER',
        subtitle: 'Entidades fracas, atributos, cardinalidades, Chen vs. Pé-de-Galinha.',
        accentBar: 'bg-sky-500',
        accentText: 'text-sky-600 dark:text-sky-400',
        accentSoft: 'bg-sky-50 dark:bg-sky-950/50',
        accentBorder: 'border-sky-500/40',
      },
      {
        key: 'bd-eer-mapeamento',
        subject: 'bd',
        order: '03',
        front: 'bd1',
        frontLabel: 'BD I · Projeto Lógico',
        title: 'MER Estendido, Mapeamento e Normalização',
        shortTitle: 'EER & 1FN–BCNF',
        subtitle: 'Generalização/especialização, categorias, mapeamento ER → relacional e formas normais.',
        accentBar: 'bg-indigo-500',
        accentText: 'text-indigo-600 dark:text-indigo-400',
        accentSoft: 'bg-indigo-50 dark:bg-indigo-950/50',
        accentBorder: 'border-indigo-500/40',
      },
      {
        key: 'bd-relacional',
        subject: 'bd',
        order: '04',
        front: 'bd2',
        frontLabel: 'BD II · Integridade',
        title: 'Modelo Relacional e Violações',
        shortTitle: 'Relacional',
        subtitle: 'Chaves, restrições referenciais e políticas RESTRICT, CASCADE e SET NULL.',
        accentBar: 'bg-cyan-500',
        accentText: 'text-cyan-600 dark:text-cyan-400',
        accentSoft: 'bg-cyan-50 dark:bg-cyan-950/50',
        accentBorder: 'border-cyan-500/40',
      },
      {
        key: 'bd-algebra',
        subject: 'bd',
        order: '05',
        front: 'bd2',
        frontLabel: 'BD II · Fundamento Formal',
        title: 'Álgebra Relacional',
        shortTitle: 'Álgebra Rel.',
        subtitle: 'Operadores σ, π, ρ, conjuntos, produto cartesiano, junções, divisão e árvores.',
        accentBar: 'bg-indigo-500',
        accentText: 'text-indigo-600 dark:text-indigo-400',
        accentSoft: 'bg-indigo-50 dark:bg-indigo-950/50',
        accentBorder: 'border-indigo-500/40',
      },
      {
        key: 'bd-sql',
        subject: 'bd',
        order: '06',
        front: 'bd2',
        frontLabel: 'BD II · Implementação',
        title: 'Linguagem SQL Completa',
        shortTitle: 'SQL',
        subtitle: 'DDL, DML, JOINs, GROUP BY/HAVING, subconsultas, views, índices e transações.',
        accentBar: 'bg-blue-500',
        accentText: 'text-blue-600 dark:text-blue-400',
        accentSoft: 'bg-blue-50 dark:bg-blue-950/50',
        accentBorder: 'border-blue-500/40',
      },
    ],
  },
  {
    key: 'poo',
    code: 'POO',
    title: 'Programação Orientada a Objetos',
    shortTitle: 'POO em Java',
    period: '2º',
    teacher: 'Joyce Miranda dos Santos',
    workload: { theory: 48, practice: 32 },
    prerequisite: 'ATP',
    ementa:
      'Fundamentos do paradigma OO; aplicação dos conceitos OO usando uma linguagem de programação; projeto de soluções computacionais usando POO.',
    objective:
      'Projetar e implementar sistemas modulares aplicando abstração, encapsulamento, herança, polimorfismo, interfaces, coleções e persistência em Java.',
    bibliography: [
      'DEITEL, P. J.; DEITEL, H. M. Java: Como Programar.',
      'CAELUM. Java e Orientação a Objetos (FJ-11).',
      'ECK, D. J. Introduction to Programming Using Java (Javanotes 7).',
    ],
    language: 'java',
    icon: 'Boxes',
    accent: {
      bar: 'bg-amber-500',
      text: 'text-amber-600 dark:text-amber-400',
      soft: 'bg-amber-50 dark:bg-amber-950/50',
      border: 'border-amber-500/40',
      badge:
        'border-amber-500/30 bg-amber-50 text-amber-700 dark:bg-amber-950/50 dark:text-amber-300',
      pillActive: 'bg-amber-50 text-amber-700 dark:bg-amber-600/15 dark:text-amber-300',
    },
    labLabel: 'Laboratório Java',
    playgroundLabel: 'Playground Java',
    ready: false,
    plannedCounts: { topics: 90, mcqs: 180, simulados: 6 },
    fronts: [
      { id: 'poo1', label: 'Frente POO I · Fundamentos do Paradigma', shortLabel: 'POO I' },
      { id: 'poo2', label: 'Frente POO II · Aplicação e Projeto', shortLabel: 'POO II' },
    ],
    dataFiles: ['data/poo1.json', 'data/poo2.json'],
    modules: [
      {
        key: 'poo-paradigma',
        subject: 'poo',
        order: '01',
        front: 'poo1',
        frontLabel: 'POO I · Transição do C',
        title: 'Do Estruturado ao OO + Java Básico',
        shortTitle: 'Java Básico',
        subtitle: 'JVM/bytecode, tipos primitivos vs. referência, Scanner, arrays e Strings.',
        accentBar: 'bg-amber-500',
        accentText: 'text-amber-600 dark:text-amber-400',
        accentSoft: 'bg-amber-50 dark:bg-amber-950/50',
        accentBorder: 'border-amber-500/40',
      },
      {
        key: 'poo-classes',
        subject: 'poo',
        order: '02',
        front: 'poo1',
        frontLabel: 'POO I · Instanciação',
        title: 'Classes, Objetos e Referências na Heap',
        shortTitle: 'Classes & Heap',
        subtitle: 'new, aliasing, this, construtores, static/final, GC e equals/hashCode.',
        accentBar: 'bg-orange-500',
        accentText: 'text-orange-600 dark:text-orange-400',
        accentSoft: 'bg-orange-50 dark:bg-orange-950/50',
        accentBorder: 'border-orange-500/40',
      },
      {
        key: 'poo-encapsulamento',
        subject: 'poo',
        order: '03',
        front: 'poo1',
        frontLabel: 'POO I · Contratos',
        title: 'Encapsulamento e Relacionamentos UML',
        shortTitle: 'Encapsulamento',
        subtitle: 'Modificadores de acesso, invariantes, associação, agregação e composição.',
        accentBar: 'bg-yellow-500',
        accentText: 'text-yellow-600 dark:text-yellow-400',
        accentSoft: 'bg-yellow-50 dark:bg-yellow-950/50',
        accentBorder: 'border-yellow-500/40',
      },
      {
        key: 'poo-heranca',
        subject: 'poo',
        order: '04',
        front: 'poo2',
        frontLabel: 'POO II · Hierarquia',
        title: 'Herança e Polimorfismo',
        shortTitle: 'Herança & Poli.',
        subtitle: 'extends, super, @Override, ligação dinâmica, classes abstratas e Liskov.',
        accentBar: 'bg-orange-500',
        accentText: 'text-orange-600 dark:text-orange-400',
        accentSoft: 'bg-orange-50 dark:bg-orange-950/50',
        accentBorder: 'border-orange-500/40',
      },
      {
        key: 'poo-interfaces-colecoes',
        subject: 'poo',
        order: '05',
        front: 'poo2',
        frontLabel: 'POO II · Estruturas e Erros',
        title: 'Interfaces, Exceções e Coleções',
        shortTitle: 'Coleções & Exc.',
        subtitle: 'Comparable, try/catch/finally, ArrayList, HashMap, HashSet e generics.',
        accentBar: 'bg-amber-500',
        accentText: 'text-amber-600 dark:text-amber-400',
        accentSoft: 'bg-amber-50 dark:bg-amber-950/50',
        accentBorder: 'border-amber-500/40',
      },
      {
        key: 'poo-projeto',
        subject: 'poo',
        order: '06',
        front: 'poo2',
        frontLabel: 'POO II · Arquitetura',
        title: 'Projeto OO, SOLID, Arquivos e JDBC',
        shortTitle: 'Projeto & SOLID',
        subtitle: 'SOLID, padrões básicos, MVC, arquivos Java e ponte JDBC com SQL.',
        accentBar: 'bg-red-500',
        accentText: 'text-red-600 dark:text-red-400',
        accentSoft: 'bg-red-50 dark:bg-red-950/50',
        accentBorder: 'border-red-500/40',
      },
    ],
  },
  {
    key: 'pe',
    code: 'PE',
    title: 'Probabilidade e Estatística',
    shortTitle: 'Prob. e Estatística',
    period: '2º',
    teacher: 'Yana Miranda Borges',
    workload: { theory: 48, practice: 12 },
    ementa:
      'Probabilidade, variáveis aleatórias discretas e contínuas e suas distribuições teóricas; amostragem, análise exploratória, estimação, intervalos de confiança, testes de hipóteses, correlação e regressão.',
    objective:
      'Aplicar modelos probabilísticos e inferência estatística com rigor matemático e visualização interativa em problemas de computação e análise de dados.',
    bibliography: [
      'BUSSAB, W. O.; MORETTIN, P. A. Estatística Básica.',
      'FONSECA, J. S.; MARTINS, G. A. Curso de Estatística. 6. ed.',
    ],
    language: 'math',
    icon: 'Sigma',
    accent: {
      bar: 'bg-fuchsia-500',
      text: 'text-fuchsia-600 dark:text-fuchsia-400',
      soft: 'bg-fuchsia-50 dark:bg-fuchsia-950/50',
      border: 'border-fuchsia-500/40',
      badge:
        'border-fuchsia-500/30 bg-fuchsia-50 text-fuchsia-700 dark:bg-fuchsia-950/50 dark:text-fuchsia-300',
      pillActive: 'bg-fuchsia-50 text-fuchsia-700 dark:bg-fuchsia-600/15 dark:text-fuchsia-300',
    },
    labLabel: 'Laboratório Estatístico',
    playgroundLabel: 'Calculadora Estatística',
    ready: false,
    plannedCounts: { topics: 90, mcqs: 180, simulados: 6 },
    fronts: [
      { id: 'pe1', label: 'Frente PE I · Descritiva e Probabilidade', shortLabel: 'PE I' },
      { id: 'pe2', label: 'Frente PE II · Contínuas e Inferência', shortLabel: 'PE II' },
    ],
    dataFiles: ['data/pe1.json', 'data/pe2.json'],
    modules: [
      {
        key: 'pe-descritiva',
        subject: 'pe',
        order: '01',
        front: 'pe1',
        frontLabel: 'PE I · Análise Exploratória',
        title: 'Análise Exploratória e Medidas Descritivas',
        shortTitle: 'Descritiva',
        subtitle: 'Frequências, histogramas, média/mediana/quartis, boxplot, variância e outliers.',
        accentBar: 'bg-fuchsia-500',
        accentText: 'text-fuchsia-600 dark:text-fuchsia-400',
        accentSoft: 'bg-fuchsia-50 dark:bg-fuchsia-950/50',
        accentBorder: 'border-fuchsia-500/40',
      },
      {
        key: 'pe-probabilidade',
        subject: 'pe',
        order: '02',
        front: 'pe1',
        frontLabel: 'PE I · Modelos de Incerteza',
        title: 'Probabilidade e Teorema de Bayes',
        shortTitle: 'Probabilidade',
        subtitle: 'Axiomas, combinatória, condicional, independência e probabilidade total.',
        accentBar: 'bg-pink-500',
        accentText: 'text-pink-600 dark:text-pink-400',
        accentSoft: 'bg-pink-50 dark:bg-pink-950/50',
        accentBorder: 'border-pink-500/40',
      },
      {
        key: 'pe-discretas',
        subject: 'pe',
        order: '03',
        front: 'pe1',
        frontLabel: 'PE I · Modelos Discretos',
        title: 'Variáveis Aleatórias Discretas',
        shortTitle: 'VAs Discretas',
        subtitle: 'Esperança, variância, Bernoulli, Binomial, Geométrica, Hipergeométrica e Poisson.',
        accentBar: 'bg-purple-500',
        accentText: 'text-purple-600 dark:text-purple-400',
        accentSoft: 'bg-purple-50 dark:bg-purple-950/50',
        accentBorder: 'border-purple-500/40',
      },
      {
        key: 'pe-continuas',
        subject: 'pe',
        order: '04',
        front: 'pe2',
        frontLabel: 'PE II · Modelos Contínuos',
        title: 'Variáveis Aleatórias Contínuas e Normal',
        shortTitle: 'VAs Contínuas',
        subtitle: 'Densidade, Uniforme, Exponencial, Normal (Z), t de Student e Qui-quadrado.',
        accentBar: 'bg-fuchsia-500',
        accentText: 'text-fuchsia-600 dark:text-fuchsia-400',
        accentSoft: 'bg-fuchsia-50 dark:bg-fuchsia-950/50',
        accentBorder: 'border-fuchsia-500/40',
      },
      {
        key: 'pe-amostragem-ic',
        subject: 'pe',
        order: '05',
        front: 'pe2',
        frontLabel: 'PE II · Estimação',
        title: 'Amostragem, TCL e Intervalos de Confiança',
        shortTitle: 'Amostragem & IC',
        subtitle: 'Amostragens, Teorema Central do Limite, IC para média/proporção e tamanho n.',
        accentBar: 'bg-pink-500',
        accentText: 'text-pink-600 dark:text-pink-400',
        accentSoft: 'bg-pink-50 dark:bg-pink-950/50',
        accentBorder: 'border-pink-500/40',
      },
      {
        key: 'pe-testes-regressao',
        subject: 'pe',
        order: '06',
        front: 'pe2',
        frontLabel: 'PE II · Decisão e Relação Linear',
        title: 'Testes de Hipóteses, Correlação e Regressão',
        shortTitle: 'Testes & Regressão',
        subtitle: 'H0/H1, erros I/II, p-valor, Pearson, mínimos quadrados, R² e testes A/B.',
        accentBar: 'bg-rose-500',
        accentText: 'text-rose-600 dark:text-rose-400',
        accentSoft: 'bg-rose-50 dark:bg-rose-950/50',
        accentBorder: 'border-rose-500/40',
      },
    ],
  },
];

export const SUBJECT_MAP: Record<SubjectKey, SubjectMeta> = {
  atp: SUBJECTS[0],
  ed: SUBJECTS[1],
  bd: SUBJECTS[2],
  poo: SUBJECTS[3],
  pe: SUBJECTS[4],
};

export function isSubjectKey(value: unknown): value is SubjectKey {
  return typeof value === 'string' && value in SUBJECT_MAP;
}

export function getSubjectMeta(key: SubjectKey): SubjectMeta {
  return SUBJECT_MAP[key] ?? SUBJECT_MAP.atp;
}
