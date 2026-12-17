import { useMemo, useState } from 'react';
import { motion } from 'motion/react';
import { ArrowRight, BarChart3, GitBranch, Network, Play, Plus, RotateCcw, Search, StepForward, Trash2 } from 'lucide-react';
import type { CheatSheetPanel } from '../../types/study';
import { CodeBlock } from '../../components/ui/CodeBlock';

type EdLabTab = 'lista' | 'arvore' | 'ordenacao' | 'grafo' | 'cheatsheet';

interface EdLabSandboxesViewProps {
  cheatsheet: CheatSheetPanel[];
  onOpenInPlayground: (code: string) => void;
}

// ---------- BST / AVL helpers ----------
interface TreeNode {
  val: number;
  left: TreeNode | null;
  right: TreeNode | null;
  height: number;
}

function nodeHeight(n: TreeNode | null): number {
  return n ? n.height : 0;
}

function balanceFactor(n: TreeNode | null): number {
  return n ? nodeHeight(n.left) - nodeHeight(n.right) : 0;
}

function updateHeight(n: TreeNode): TreeNode {
  return { ...n, height: 1 + Math.max(nodeHeight(n.left), nodeHeight(n.right)) };
}

function rotateRight(y: TreeNode): TreeNode {
  const x = y.left!;
  const t2 = x.right;
  const newY = updateHeight({ ...y, left: t2 });
  return updateHeight({ ...x, right: newY });
}

function rotateLeft(x: TreeNode): TreeNode {
  const y = x.right!;
  const t2 = y.left;
  const newX = updateHeight({ ...x, right: t2 });
  return updateHeight({ ...y, left: newX });
}

function insertNode(root: TreeNode | null, val: number, avlMode: boolean): TreeNode {
  if (!root) return { val, left: null, right: null, height: 1 };
  let updated: TreeNode;
  if (val < root.val) {
    updated = updateHeight({ ...root, left: insertNode(root.left, val, avlMode) });
  } else if (val > root.val) {
    updated = updateHeight({ ...root, right: insertNode(root.right, val, avlMode) });
  } else {
    return root;
  }
  if (!avlMode) return updated;
  const fb = balanceFactor(updated);
  if (fb > 1 && val < updated.left!.val) return rotateRight(updated);
  if (fb < -1 && val > updated.right!.val) return rotateLeft(updated);
  if (fb > 1 && val > updated.left!.val) {
    const fixed = updateHeight({ ...updated, left: rotateLeft(updated.left!) });
    return rotateRight(fixed);
  }
  if (fb < -1 && val < updated.right!.val) {
    const fixed = updateHeight({ ...updated, right: rotateRight(updated.right!) });
    return rotateLeft(fixed);
  }
  return updated;
}

function buildTree(vals: number[], avlMode: boolean): TreeNode | null {
  let root: TreeNode | null = null;
  for (const v of vals) root = insertNode(root, v, avlMode);
  return root;
}

function traverseTree(root: TreeNode | null, mode: 'pre' | 'in' | 'post' | 'level'): number[] {
  if (!root) return [];
  if (mode === 'level') {
    const out: number[] = [];
    const q: TreeNode[] = [root];
    while (q.length > 0) {
      const cur = q.shift()!;
      out.push(cur.val);
      if (cur.left) q.push(cur.left);
      if (cur.right) q.push(cur.right);
    }
    return out;
  }
  const out: number[] = [];
  const walk = (n: TreeNode | null) => {
    if (!n) return;
    if (mode === 'pre') out.push(n.val);
    walk(n.left);
    if (mode === 'in') out.push(n.val);
    walk(n.right);
    if (mode === 'post') out.push(n.val);
  };
  walk(root);
  return out;
}

interface PositionedNode {
  val: number;
  fb: number;
  x: number;
  y: number;
  px?: number;
  py?: number;
}

function layoutTree(root: TreeNode | null): PositionedNode[] {
  const res: PositionedNode[] = [];
  const walk = (n: TreeNode | null, x: number, y: number, spread: number, px?: number, py?: number) => {
    if (!n) return;
    res.push({ val: n.val, fb: balanceFactor(n), x, y, px, py });
    walk(n.left, x - spread, y + 58, Math.max(24, spread * 0.54), x, y);
    walk(n.right, x + spread, y + 58, Math.max(24, spread * 0.54), x, y);
  };
  walk(root, 260, 32, 110);
  return res;
}

// ---------- Sorting trace generator ----------
interface SortStep {
  arr: number[];
  compare: number[];
  sorted: number[];
  comps: number;
  swaps: number;
  note: string;
}

type SortAlgo = 'bubble' | 'selection' | 'insertion' | 'quick' | 'merge';

function generateSortTrace(initial: number[], algo: SortAlgo): SortStep[] {
  const a = [...initial];
  const steps: SortStep[] = [
    { arr: [...a], compare: [], sorted: [], comps: 0, swaps: 0, note: 'Estado inicial do vetor.' },
  ];
  let comps = 0;
  let swaps = 0;

  if (algo === 'bubble') {
    const done: number[] = [];
    for (let i = 0; i < a.length - 1; i++) {
      for (let j = 0; j < a.length - 1 - i; j++) {
        comps++;
        steps.push({ arr: [...a], compare: [j, j + 1], sorted: [...done], comps, swaps, note: `Compara a[${j}]=${a[j]} e a[${j + 1}]=${a[j + 1]}.` });
        if (a[j] > a[j + 1]) {
          [a[j], a[j + 1]] = [a[j + 1], a[j]];
          swaps++;
          steps.push({ arr: [...a], compare: [j, j + 1], sorted: [...done], comps, swaps, note: `Troca ${a[j + 1]} <-> ${a[j]}.` });
        }
      }
      done.push(a.length - 1 - i);
    }
    done.push(0);
    steps.push({ arr: [...a], compare: [], sorted: done, comps, swaps, note: 'Bubble Sort concluído.' });
  } else if (algo === 'selection') {
    const done: number[] = [];
    for (let i = 0; i < a.length - 1; i++) {
      let minIdx = i;
      for (let j = i + 1; j < a.length; j++) {
        comps++;
        steps.push({ arr: [...a], compare: [minIdx, j], sorted: [...done], comps, swaps, note: `Busca menor a partir de ${i}: testa índice ${j} (${a[j]}).` });
        if (a[j] < a[minIdx]) minIdx = j;
      }
      if (minIdx !== i) {
        [a[i], a[minIdx]] = [a[minIdx], a[i]];
        swaps++;
      }
      done.push(i);
      steps.push({ arr: [...a], compare: [i, minIdx], sorted: [...done], comps, swaps, note: `Fixa menor elemento ${a[i]} na posição ${i}.` });
    }
    done.push(a.length - 1);
    steps.push({ arr: [...a], compare: [], sorted: done, comps, swaps, note: 'Selection Sort concluído.' });
  } else if (algo === 'insertion') {
    for (let i = 1; i < a.length; i++) {
      const key = a[i];
      let j = i - 1;
      while (j >= 0) {
        comps++;
        steps.push({ arr: [...a], compare: [j, j + 1], sorted: Array.from({ length: i }, (_, k) => k), comps, swaps, note: `Compara chave ${key} com a[${j}]=${a[j]}.` });
        if (a[j] > key) {
          a[j + 1] = a[j];
          swaps++;
          j--;
        } else break;
      }
      a[j + 1] = key;
      steps.push({ arr: [...a], compare: [j + 1], sorted: Array.from({ length: i + 1 }, (_, k) => k), comps, swaps, note: `Insere ${key} na posição ${j + 1}.` });
    }
    steps.push({ arr: [...a], compare: [], sorted: a.map((_, i) => i), comps, swaps, note: 'Insertion Sort concluído.' });
  } else if (algo === 'quick') {
    const qs = (l: number, r: number) => {
      if (l >= r) return;
      const pivot = a[r];
      let i = l - 1;
      for (let j = l; j < r; j++) {
        comps++;
        steps.push({ arr: [...a], compare: [j, r], sorted: [], comps, swaps, note: `Particiona [${l}..${r}] com pivô=${pivot}: testa a[${j}]=${a[j]}.` });
        if (a[j] <= pivot) {
          i++;
          if (i !== j) {
            [a[i], a[j]] = [a[j], a[i]];
            swaps++;
          }
        }
      }
      [a[i + 1], a[r]] = [a[r], a[i + 1]];
      swaps++;
      const p = i + 1;
      steps.push({ arr: [...a], compare: [p], sorted: [p], comps, swaps, note: `Pivô ${pivot} fixado na posição ${p}.` });
      qs(l, p - 1);
      qs(p + 1, r);
    };
    qs(0, a.length - 1);
    steps.push({ arr: [...a], compare: [], sorted: a.map((_, i) => i), comps, swaps, note: 'Quicksort concluído.' });
  } else {
    const ms = (l: number, r: number) => {
      if (l >= r) return;
      const m = Math.floor((l + r) / 2);
      ms(l, m);
      ms(m + 1, r);
      const tmp: number[] = [];
      let i = l;
      let j = m + 1;
      while (i <= m && j <= r) {
        comps++;
        if (a[i] <= a[j]) tmp.push(a[i++]);
        else tmp.push(a[j++]);
      }
      while (i <= m) tmp.push(a[i++]);
      while (j <= r) tmp.push(a[j++]);
      for (let k = 0; k < tmp.length; k++) {
        a[l + k] = tmp[k];
        swaps++;
      }
      steps.push({ arr: [...a], compare: [l, r], sorted: [], comps, swaps, note: `Intercala subvetores [${l}..${m}] e [${m + 1}..${r}].` });
    };
    ms(0, a.length - 1);
    steps.push({ arr: [...a], compare: [], sorted: a.map((_, i) => i), comps, swaps, note: 'Merge Sort concluído.' });
  }
  return steps;
}

// ---------- Graph trace generator ----------
const GRAPH_NODES = [
  { id: 'A', x: 70, y: 95 },
  { id: 'B', x: 185, y: 40 },
  { id: 'C', x: 185, y: 150 },
  { id: 'D', x: 320, y: 40 },
  { id: 'E', x: 320, y: 150 },
  { id: 'F', x: 435, y: 95 },
] as const;

const GRAPH_EDGES: Array<{ u: string; v: string; w: number }> = [
  { u: 'A', v: 'B', w: 4 },
  { u: 'A', v: 'C', w: 2 },
  { u: 'B', v: 'C', w: 1 },
  { u: 'B', v: 'D', w: 5 },
  { u: 'C', v: 'E', w: 3 },
  { u: 'D', v: 'E', w: 2 },
  { u: 'D', v: 'F', w: 3 },
  { u: 'E', v: 'F', w: 4 },
];

interface GraphStep {
  visited: string[];
  active: string | null;
  frontier: string[];
  dist: Record<string, number | string>;
  note: string;
}

function generateGraphTrace(algo: 'bfs' | 'dfs' | 'dijkstra', start: string): GraphStep[] {
  const adj: Record<string, Array<{ to: string; w: number }>> = {};
  for (const n of GRAPH_NODES) adj[n.id] = [];
  for (const e of GRAPH_EDGES) {
    adj[e.u].push({ to: e.v, w: e.w });
    adj[e.v].push({ to: e.u, w: e.w });
  }
  for (const k of Object.keys(adj)) adj[k].sort((x, y) => x.to.localeCompare(y.to));

  const steps: GraphStep[] = [];
  if (algo === 'bfs') {
    const q = [start];
    const seen = new Set<string>([start]);
    const visited: string[] = [];
    const dist: Record<string, number | string> = Object.fromEntries(GRAPH_NODES.map((n) => [n.id, n.id === start ? 0 : '∞']));
    steps.push({ visited: [], active: start, frontier: [...q], dist: { ...dist }, note: `Enfileira origem ${start} com dist=0.` });
    while (q.length > 0) {
      const u = q.shift()!;
      visited.push(u);
      for (const edge of adj[u]) {
        if (!seen.has(edge.to)) {
          seen.add(edge.to);
          dist[edge.to] = Number(dist[u]) + 1;
          q.push(edge.to);
        }
      }
      steps.push({ visited: [...visited], active: u, frontier: [...q], dist: { ...dist }, note: `Visita ${u} (em camadas) e enfileira vizinhos não visitados.` });
    }
    return steps;
  }

  if (algo === 'dfs') {
    const stack = [start];
    const seen = new Set<string>();
    const visited: string[] = [];
    const dist: Record<string, number | string> = Object.fromEntries(GRAPH_NODES.map((n) => [n.id, '-']));
    let order = 0;
    while (stack.length > 0) {
      const u = stack.pop()!;
      if (seen.has(u)) continue;
      seen.add(u);
      visited.push(u);
      dist[u] = ++order;
      const neighbors = [...adj[u]].reverse();
      for (const edge of neighbors) {
        if (!seen.has(edge.to)) stack.push(edge.to);
      }
      steps.push({ visited: [...visited], active: u, frontier: [...stack], dist: { ...dist }, note: `Desempilha e visita ${u} (ordem #${order}); empilha adjacentes.` });
    }
    return steps;
  }

  // Dijkstra
  const distNum: Record<string, number> = Object.fromEntries(GRAPH_NODES.map((n) => [n.id, n.id === start ? 0 : 999]));
  const closed = new Set<string>();
  const visited: string[] = [];
  const fmtDist = () => Object.fromEntries(Object.entries(distNum).map(([k, v]) => [k, v >= 999 ? '∞' : v]));
  steps.push({ visited: [], active: start, frontier: [start], dist: fmtDist(), note: `Inicializa dist[${start}]=0 e demais vértices com ∞.` });
  while (closed.size < GRAPH_NODES.length) {
    let best: string | null = null;
    for (const n of GRAPH_NODES) {
      if (!closed.has(n.id) && (best === null || distNum[n.id] < distNum[best])) best = n.id;
    }
    if (!best || distNum[best] >= 999) break;
    closed.add(best);
    visited.push(best);
    for (const edge of adj[best]) {
      if (!closed.has(edge.to) && distNum[best] + edge.w < distNum[edge.to]) {
        distNum[edge.to] = distNum[best] + edge.w;
      }
    }
    const openList = GRAPH_NODES.filter((n) => !closed.has(n.id) && distNum[n.id] < 999).map((n) => `${n.id}:${distNum[n.id]}`);
    steps.push({ visited: [...visited], active: best, frontier: openList, dist: fmtDist(), note: `Fecha vértice mínimo ${best} (dist=${distNum[best]}) e relaxa arestas vizinhas.` });
  }
  return steps;
}

export function EdLabSandboxesView({ cheatsheet, onOpenInPlayground }: EdLabSandboxesViewProps) {
  const [tab, setTab] = useState<EdLabTab>('lista');
  const [csTab, setCsTab] = useState(0);

  // Tab 1: Linked list state
  const [listItems, setListItems] = useState<number[]>([12, 27, 45, 68]);
  const [listInput, setListInput] = useState('33');
  const [searchTarget, setSearchTarget] = useState<number | null>(null);
  const [listMsg, setListMsg] = useState('Lista encadeada inicial com 4 nós na Heap (head -> 12 -> 27 -> 45 -> 68 -> NULL).');

  // Tab 2: BST / AVL state
  const [avlMode, setAvlMode] = useState(true);
  const [treeInput, setTreeInput] = useState('25');
  const [treeValues, setTreeValues] = useState<number[]>([30, 15, 45, 10, 22, 38, 55]);
  const [traversalMode, setTraversalMode] = useState<'pre' | 'in' | 'post' | 'level'>('in');
  const treeRoot = useMemo(() => buildTree(treeValues, avlMode), [treeValues, avlMode]);
  const positionedNodes = useMemo(() => layoutTree(treeRoot), [treeRoot]);
  const traversalSeq = useMemo(() => traverseTree(treeRoot, traversalMode), [treeRoot, traversalMode]);

  // Tab 3: Sorting Race
  const [sortAlgo, setSortAlgo] = useState<SortAlgo>('quick');
  const [sortBase, setSortBase] = useState<number[]>([38, 14, 52, 9, 44, 21, 63, 17]);
  const sortSteps = useMemo(() => generateSortTrace(sortBase, sortAlgo), [sortBase, sortAlgo]);
  const [sortIdx, setSortIdx] = useState(0);
  const activeSort = sortSteps[Math.min(sortIdx, sortSteps.length - 1)];

  // Tab 4: Graph Traversals
  const [graphAlgo, setGraphAlgo] = useState<'bfs' | 'dfs' | 'dijkstra'>('dijkstra');
  const [graphStart, setGraphStart] = useState('A');
  const graphSteps = useMemo(() => generateGraphTrace(graphAlgo, graphStart), [graphAlgo, graphStart]);
  const [graphIdx, setGraphIdx] = useState(0);
  const activeGraph = graphSteps[Math.min(graphIdx, graphSteps.length - 1)];

  const activeCsPanel = cheatsheet[csTab] ?? cheatsheet[0];

  const tabs: { id: EdLabTab; label: string }[] = [
    { id: 'lista', label: '1 · Lista Encadeada (LSE/LDE)' },
    { id: 'arvore', label: '2 · Árvore ABB & AVL (SVG)' },
    { id: 'ordenacao', label: '3 · Corrida de Ordenação' },
    { id: 'grafo', label: '4 · Grafo BFS / DFS / Dijkstra' },
    { id: 'cheatsheet', label: `5 · Cheat Sheet ED (${cheatsheet.length} Abas)` },
  ];

  const handleInsertHead = () => {
    const val = parseInt(listInput, 10);
    if (Number.isNaN(val)) return;
    setListItems((prev) => [val, ...prev.slice(0, 7)]);
    setSearchTarget(val);
    setListMsg(`Inserção no início em O(1): novo nó ${val} aponta para o antigo head.`);
  };

  const handleInsertTail = () => {
    const val = parseInt(listInput, 10);
    if (Number.isNaN(val)) return;
    setListItems((prev) => [...prev.slice(0, 7), val]);
    setSearchTarget(val);
    setListMsg(`Inserção no fim: O(n) percorrendo até prox == NULL (ou O(1) com ponteiro tail).`);
  };

  const handleRemoveValue = () => {
    const val = parseInt(listInput, 10);
    if (Number.isNaN(val)) return;
    const idx = listItems.indexOf(val);
    if (idx === -1) {
      setSearchTarget(null);
      setListMsg(`Valor ${val} não encontrado após percorrer toda a lista em O(n).`);
      return;
    }
    setListItems((prev) => prev.filter((_, i) => i !== idx));
    setSearchTarget(null);
    setListMsg(`Nó ${val} removido na posição ${idx}: anterior->prox religado e free(atual) chamado.`);
  };

  const handleSearchList = () => {
    const val = parseInt(listInput, 10);
    if (Number.isNaN(val)) return;
    const idx = listItems.indexOf(val);
    setSearchTarget(idx >= 0 ? val : null);
    setListMsg(
      idx >= 0
        ? `Busca sequencial encontrou ${val} no nó #${idx} (${idx + 1} comparações).`
        : `Busca sequencial percorreu ${listItems.length} nós até NULL e retornou -1.`,
    );
  };

  const handleAddTreeVal = () => {
    const val = parseInt(treeInput, 10);
    if (Number.isNaN(val) || treeValues.includes(val) || treeValues.length >= 13) return;
    setTreeValues((prev) => [...prev, val]);
  };

  const applySortPreset = (kind: 'random' | 'nearly' | 'reversed') => {
    if (kind === 'nearly') setSortBase([10, 18, 15, 27, 34, 31, 48, 56]);
    else if (kind === 'reversed') setSortBase([64, 55, 47, 39, 31, 22, 14, 7]);
    else setSortBase(Array.from({ length: 8 }, () => Math.floor(Math.random() * 60) + 8));
    setSortIdx(0);
  };

  return (
    <div className="space-y-8 min-w-0">
      <div>
        <p className="text-xs font-medium text-emerald-700 dark:text-emerald-400">
          Laboratório Interativo ED · Estruturas em Tempo Real
        </p>
        <h1 className="mt-1.5 text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
          Visualizador de Estruturas &amp; Algoritmos
        </h1>
        <p className="mt-2 max-w-2xl text-sm sm:text-base text-slate-600 dark:text-slate-400">
          Manipule nós encadeados, rotações AVL em SVG, comparações de ordenação, percursos em grafos e consulte o Cheat Sheet pré-prova.
        </p>
      </div>

      {/* Tabs */}
      <div className="flex flex-wrap gap-2 border-b border-slate-200 pb-3 dark:border-slate-800">
        {tabs.map((t) => (
          <button
            key={t.id}
            type="button"
            onClick={() => setTab(t.id)}
            className={`rounded-lg px-3.5 py-2 text-xs font-semibold transition-colors whitespace-nowrap shrink-0 ${
              tab === t.id
                ? 'bg-emerald-700 text-white dark:bg-emerald-600'
                : 'border border-slate-200 bg-white text-slate-600 hover:bg-slate-50 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300'
            }`}
          >
            {t.label}
          </button>
        ))}
      </div>

      {/* TAB 1: LISTA ENCADEADA */}
      {tab === 'lista' && (
        <div className="space-y-6 min-w-0">
          <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422] space-y-4">
            <div className="flex flex-wrap items-center gap-2.5">
              <input
                type="number"
                value={listInput}
                onChange={(e) => setListInput(e.target.value)}
                aria-label="Valor do nó"
                className="w-24 rounded-lg border border-slate-200 bg-slate-50 px-3 py-2 font-mono text-xs text-slate-900 dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-100"
              />
              <button
                type="button"
                onClick={handleInsertHead}
                className="inline-flex items-center gap-1.5 rounded-lg bg-emerald-700 px-3 py-2 text-xs font-semibold text-white hover:bg-emerald-600"
              >
                <Plus className="h-3.5 w-3.5" /> Inserir Início O(1)
              </button>
              <button
                type="button"
                onClick={handleInsertTail}
                className="inline-flex items-center gap-1.5 rounded-lg border border-emerald-500/40 bg-emerald-50 px-3 py-2 text-xs font-semibold text-emerald-800 hover:bg-emerald-100 dark:bg-emerald-950/40 dark:text-emerald-300"
              >
                <Plus className="h-3.5 w-3.5" /> Inserir Fim
              </button>
              <button
                type="button"
                onClick={handleSearchList}
                className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 px-3 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 dark:border-slate-700 dark:text-slate-200"
              >
                <Search className="h-3.5 w-3.5" /> Buscar O(n)
              </button>
              <button
                type="button"
                onClick={handleRemoveValue}
                className="inline-flex items-center gap-1.5 rounded-lg border border-rose-300 px-3 py-2 text-xs font-semibold text-rose-700 hover:bg-rose-50 dark:border-rose-800 dark:text-rose-300 dark:hover:bg-rose-950/30"
              >
                <Trash2 className="h-3.5 w-3.5" /> Remover Valor
              </button>
            </div>

            <p className="rounded-lg bg-slate-50 px-3.5 py-2.5 text-xs text-slate-700 dark:bg-[#090D16] dark:text-slate-300">
              {listMsg}
            </p>

            {/* Cadeia visual de nós */}
            <div className="flex flex-wrap items-center gap-2 pt-2">
              <div className="rounded-lg border border-emerald-500/40 bg-emerald-50 px-2.5 py-1.5 font-mono text-xs font-bold text-emerald-800 dark:bg-emerald-950/40 dark:text-emerald-300">
                head
              </div>
              <ArrowRight className="h-4 w-4 text-slate-400" />
              {listItems.map((val, idx) => {
                const isMatch = searchTarget === val;
                const addr = `0x${(0x4100 + idx * 16).toString(16)}`;
                return (
                  <motion.div
                    layout
                    key={`${idx}-${val}`}
                    className="flex items-center gap-2"
                  >
                    <div
                      className={`flex overflow-hidden rounded-xl border ${
                        isMatch
                          ? 'border-amber-500 ring-2 ring-amber-400/40'
                          : 'border-slate-300 dark:border-slate-700'
                      }`}
                    >
                      <div className="bg-white px-3 py-2 dark:bg-[#11192B]">
                        <div className="font-mono text-[10px] text-slate-400">{addr}</div>
                        <div className="font-mono text-sm font-bold text-slate-900 dark:text-slate-100">
                          {val}
                        </div>
                      </div>
                      <div className="border-l border-slate-200 bg-slate-50 px-2.5 py-2 font-mono text-[11px] text-emerald-700 dark:border-slate-700 dark:bg-[#090D16] dark:text-emerald-400">
                        prox
                      </div>
                    </div>
                    <ArrowRight className="h-4 w-4 text-emerald-500" />
                  </motion.div>
                );
              })}
              <div className="rounded-lg border border-slate-300 bg-slate-100 px-2.5 py-1.5 font-mono text-xs font-semibold text-slate-600 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-400">
                NULL
              </div>
            </div>
          </div>
        </div>
      )}

      {/* TAB 2: ÁRVORE ABB & AVL */}
      {tab === 'arvore' && (
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
          <div className="lg:col-span-5 min-w-0 space-y-4 rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]">
            <div className="flex items-center justify-between">
              <h2 className="text-sm font-bold text-slate-900 dark:text-slate-100 flex items-center gap-2">
                <GitBranch className="h-4 w-4 text-emerald-600 dark:text-emerald-400" />
                Controles da Árvore
              </h2>
              <button
                type="button"
                onClick={() => setAvlMode((v) => !v)}
                className={`rounded-lg px-2.5 py-1 text-xs font-semibold ${
                  avlMode
                    ? 'bg-emerald-700 text-white'
                    : 'bg-slate-200 text-slate-700 dark:bg-slate-800 dark:text-slate-300'
                }`}
              >
                {avlMode ? 'Modo AVL (Auto-Balanceia)' : 'Modo ABB Simples'}
              </button>
            </div>

            <div className="flex gap-2">
              <input
                type="number"
                value={treeInput}
                onChange={(e) => setTreeInput(e.target.value)}
                aria-label="Valor para inserir na árvore"
                className="w-24 rounded-lg border border-slate-200 bg-slate-50 px-3 py-2 font-mono text-xs dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-100"
              />
              <button
                type="button"
                onClick={handleAddTreeVal}
                className="rounded-lg bg-emerald-700 px-3.5 py-2 text-xs font-semibold text-white hover:bg-emerald-600"
              >
                Inserir Nó
              </button>
              <button
                type="button"
                onClick={() => setTreeValues([30, 15, 45, 10, 22, 38, 55])}
                className="rounded-lg border border-slate-200 px-3 py-2 text-xs font-semibold text-slate-600 dark:border-slate-700 dark:text-slate-300"
              >
                Reset
              </button>
            </div>

            <div className="flex flex-wrap gap-1.5">
              <button
                type="button"
                onClick={() => {
                  setAvlMode(false);
                  setTreeValues([10, 20, 30, 40, 50]);
                }}
                className="rounded border border-slate-200 px-2.5 py-1 text-[11px] font-medium text-slate-600 hover:bg-slate-50 dark:border-slate-700 dark:text-slate-300"
              >
                Preset ABB Degenerada (10..50)
              </button>
              <button
                type="button"
                onClick={() => {
                  setAvlMode(true);
                  setTreeValues([30, 10, 20]);
                }}
                className="rounded border border-slate-200 px-2.5 py-1 text-[11px] font-medium text-slate-600 hover:bg-slate-50 dark:border-slate-700 dark:text-slate-300"
              >
                Preset Rotação Dupla LR (30,10,20)
              </button>
            </div>

            <div className="space-y-2 border-t border-slate-200 pt-3 dark:border-slate-800">
              <p className="text-xs font-semibold text-slate-700 dark:text-slate-300">Percurso selecionado:</p>
              <div className="flex flex-wrap gap-1.5">
                {(
                  [
                    ['pre', 'Pré-Ordem'],
                    ['in', 'Em-Ordem (Ordenado)'],
                    ['post', 'Pós-Ordem'],
                    ['level', 'Largura (Nível)'],
                  ] as const
                ).map(([m, label]) => (
                  <button
                    key={m}
                    type="button"
                    onClick={() => setTraversalMode(m)}
                    className={`rounded-md px-2.5 py-1 text-[11px] font-semibold ${
                      traversalMode === m
                        ? 'bg-emerald-700 text-white'
                        : 'bg-slate-100 text-slate-600 dark:bg-slate-800 dark:text-slate-300'
                    }`}
                  >
                    {label}
                  </button>
                ))}
              </div>
              <div className="rounded-lg bg-slate-950 p-3 font-mono text-xs text-emerald-300">
                [{traversalSeq.join(' -> ')}]
              </div>
            </div>
          </div>

          <div className="lg:col-span-7 min-w-0 rounded-2xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422]">
            <svg viewBox="0 0 520 270" className="w-full h-auto max-h-[300px]" role="img" aria-label="Diagrama SVG da árvore binária">
              {positionedNodes.map((n) =>
                n.px !== undefined && n.py !== undefined ? (
                  <line
                    key={`edge-${n.val}`}
                    x1={n.px}
                    y1={n.py}
                    x2={n.x}
                    y2={n.y}
                    stroke="#10b981"
                    strokeOpacity={0.45}
                    strokeWidth={2}
                  />
                ) : null,
              )}
              {positionedNodes.map((n) => (
                <g key={`node-${n.val}`}>
                  <circle
                    cx={n.x}
                    cy={n.y}
                    r={18}
                    fill="#0f172a"
                    stroke={Math.abs(n.fb) > 1 ? '#f43f5e' : '#10b981'}
                    strokeWidth={2.2}
                  />
                  <text x={n.x} y={n.y + 4} textAnchor="middle" fill="#f8fafc" fontSize={12} fontWeight="bold" fontFamily="monospace">
                    {n.val}
                  </text>
                  <text x={n.x + 22} y={n.y - 8} fill="#94a3b8" fontSize={9} fontFamily="monospace">
                    FB={n.fb >= 0 ? `+${n.fb}` : n.fb}
                  </text>
                </g>
              ))}
            </svg>
          </div>
        </div>
      )}

      {/* TAB 3: CORRIDA DE ORDENAÇÃO */}
      {tab === 'ordenacao' && (
        <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422] space-y-5 min-w-0">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="flex flex-wrap gap-1.5">
              {(
                [
                  ['bubble', 'Bubble O(n²)'],
                  ['selection', 'Selection O(n²)'],
                  ['insertion', 'Insertion O(n²)'],
                  ['merge', 'Merge O(n log n)'],
                  ['quick', 'Quicksort O(n log n)'],
                ] as const
              ).map(([algo, label]) => (
                <button
                  key={algo}
                  type="button"
                  onClick={() => {
                    setSortAlgo(algo);
                    setSortIdx(0);
                  }}
                  className={`rounded-lg px-3 py-1.5 text-xs font-semibold ${
                    sortAlgo === algo
                      ? 'bg-emerald-700 text-white'
                      : 'border border-slate-200 bg-slate-50 text-slate-700 dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-300'
                  }`}
                >
                  {label}
                </button>
              ))}
            </div>

            <div className="flex flex-wrap gap-2">
              <button
                type="button"
                onClick={() => applySortPreset('random')}
                className="rounded-lg border border-slate-200 px-2.5 py-1.5 text-xs text-slate-700 dark:border-slate-700 dark:text-slate-300"
              >
                Aleatório
              </button>
              <button
                type="button"
                onClick={() => applySortPreset('nearly')}
                className="rounded-lg border border-slate-200 px-2.5 py-1.5 text-xs text-slate-700 dark:border-slate-700 dark:text-slate-300"
              >
                Quase Ordenado
              </button>
              <button
                type="button"
                onClick={() => applySortPreset('reversed')}
                className="rounded-lg border border-slate-200 px-2.5 py-1.5 text-xs text-slate-700 dark:border-slate-700 dark:text-slate-300"
              >
                Invertido
              </button>
            </div>
          </div>

          {/* Barras */}
          <div className="flex h-44 items-end gap-2 rounded-xl bg-[#080C15] p-4">
            {activeSort.arr.map((val, i) => {
              const isCompare = activeSort.compare.includes(i);
              const isSorted = activeSort.sorted.includes(i);
              return (
                <div key={i} className="flex-1 flex flex-col items-center gap-1 min-w-0">
                  <span className="font-mono text-[11px] text-slate-300">{val}</span>
                  <div
                    style={{ height: `${Math.max(18, Math.round((val / 70) * 120))}px` }}
                    className={`w-full rounded-t-md transition-all ${
                      isCompare
                        ? 'bg-amber-400'
                        : isSorted
                          ? 'bg-emerald-500'
                          : 'bg-sky-500/80'
                    }`}
                  />
                </div>
              );
            })}
          </div>

          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="flex items-center gap-4 text-xs font-mono text-slate-600 dark:text-slate-300">
              <span>Passo: {sortIdx + 1}/{sortSteps.length}</span>
              <span>Comparações: <strong>{activeSort.comps}</strong></span>
              <span>Trocas/Movs: <strong>{activeSort.swaps}</strong></span>
            </div>
            <div className="flex gap-2">
              <button
                type="button"
                onClick={() => setSortIdx(0)}
                className="inline-flex items-center gap-1 rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-semibold text-slate-700 dark:border-slate-700 dark:text-slate-200"
              >
                <RotateCcw className="h-3.5 w-3.5" /> Início
              </button>
              <button
                type="button"
                disabled={sortIdx >= sortSteps.length - 1}
                onClick={() => setSortIdx((i) => Math.min(sortSteps.length - 1, i + 1))}
                className="inline-flex items-center gap-1 rounded-lg bg-emerald-700 px-3.5 py-1.5 text-xs font-semibold text-white disabled:opacity-40"
              >
                <StepForward className="h-3.5 w-3.5" /> Próximo Passo
              </button>
              <button
                type="button"
                onClick={() => setSortIdx(sortSteps.length - 1)}
                className="inline-flex items-center gap-1 rounded-lg border border-emerald-500/40 px-3 py-1.5 text-xs font-semibold text-emerald-700 dark:text-emerald-300"
              >
                <BarChart3 className="h-3.5 w-3.5" /> Resultado Final
              </button>
            </div>
          </div>
          <p className="text-xs text-slate-600 dark:text-slate-400">{activeSort.note}</p>
        </div>
      )}

      {/* TAB 4: GRAFO BFS / DFS / DIJKSTRA */}
      {tab === 'grafo' && (
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
          <div className="lg:col-span-5 min-w-0 space-y-4 rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]">
            <h2 className="text-sm font-bold text-slate-900 dark:text-slate-100 flex items-center gap-2">
              <Network className="h-4 w-4 text-emerald-600 dark:text-emerald-400" />
              Algoritmo em Grafo
            </h2>
            <div className="flex flex-wrap gap-1.5">
              {(
                [
                  ['bfs', 'BFS (Largura)'],
                  ['dfs', 'DFS (Profundidade)'],
                  ['dijkstra', 'Dijkstra (Ponderado)'],
                ] as const
              ).map(([a, label]) => (
                <button
                  key={a}
                  type="button"
                  onClick={() => {
                    setGraphAlgo(a);
                    setGraphIdx(0);
                  }}
                  className={`rounded-lg px-3 py-1.5 text-xs font-semibold ${
                    graphAlgo === a
                      ? 'bg-emerald-700 text-white'
                      : 'border border-slate-200 text-slate-700 dark:border-slate-700 dark:text-slate-300'
                  }`}
                >
                  {label}
                </button>
              ))}
            </div>

            <div className="flex items-center gap-2 text-xs">
              <span className="text-slate-600 dark:text-slate-400">Origem:</span>
              {GRAPH_NODES.map((n) => (
                <button
                  key={n.id}
                  type="button"
                  onClick={() => {
                    setGraphStart(n.id);
                    setGraphIdx(0);
                  }}
                  className={`h-7 w-7 rounded-md font-mono font-bold ${
                    graphStart === n.id
                      ? 'bg-emerald-700 text-white'
                      : 'border border-slate-200 text-slate-700 dark:border-slate-700 dark:text-slate-300'
                  }`}
                >
                  {n.id}
                </button>
              ))}
            </div>

            <div className="rounded-xl bg-slate-50 p-3 dark:bg-[#090D16] space-y-2 text-xs">
              <p className="font-semibold text-slate-800 dark:text-slate-200">{activeGraph.note}</p>
              <p className="font-mono text-slate-600 dark:text-slate-400">
                Visitados: [{activeGraph.visited.join(' -> ')}]
              </p>
              <p className="font-mono text-slate-600 dark:text-slate-400">
                Fronteira: [{activeGraph.frontier.join(', ')}]
              </p>
            </div>

            <div className="grid grid-cols-6 gap-1.5 font-mono text-xs">
              {Object.entries(activeGraph.dist).map(([v, d]) => (
                <div
                  key={v}
                  className="rounded-lg border border-slate-200 bg-slate-50 p-1.5 text-center dark:border-slate-800 dark:bg-[#090D16]"
                >
                  <div className="text-[10px] text-slate-400">{v}</div>
                  <div className="font-bold text-emerald-600 dark:text-emerald-400">{d}</div>
                </div>
              ))}
            </div>

            <div className="flex gap-2">
              <button
                type="button"
                onClick={() => setGraphIdx(0)}
                className="inline-flex items-center gap-1 rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-semibold text-slate-700 dark:border-slate-700 dark:text-slate-200"
              >
                <RotateCcw className="h-3.5 w-3.5" /> Resetar
              </button>
              <button
                type="button"
                disabled={graphIdx >= graphSteps.length - 1}
                onClick={() => setGraphIdx((i) => Math.min(graphSteps.length - 1, i + 1))}
                className="inline-flex items-center gap-1 rounded-lg bg-emerald-700 px-3.5 py-1.5 text-xs font-semibold text-white disabled:opacity-40"
              >
                <Play className="h-3.5 w-3.5" /> Próximo Passo ({graphIdx + 1}/{graphSteps.length})
              </button>
            </div>
          </div>

          <div className="lg:col-span-7 min-w-0 rounded-2xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422]">
            <svg viewBox="0 0 500 195" className="w-full h-auto max-h-[260px]" role="img" aria-label="Grafo ponderado interativo">
              {GRAPH_EDGES.map((e) => {
                const u = GRAPH_NODES.find((n) => n.id === e.u)!;
                const v = GRAPH_NODES.find((n) => n.id === e.v)!;
                const mx = (u.x + v.x) / 2;
                const my = (u.y + v.y) / 2;
                return (
                  <g key={`${e.u}-${e.v}`}>
                    <line x1={u.x} y1={u.y} x2={v.x} y2={v.y} stroke="#475569" strokeWidth={2} />
                    <circle cx={mx} cy={my} r={9} fill="#090D16" />
                    <text x={mx} y={my + 3} textAnchor="middle" fill="#cbd5e1" fontSize={10} fontFamily="monospace">
                      {e.w}
                    </text>
                  </g>
                );
              })}
              {GRAPH_NODES.map((n) => {
                const isActive = activeGraph.active === n.id;
                const isVisited = activeGraph.visited.includes(n.id);
                return (
                  <g key={n.id}>
                    <circle
                      cx={n.x}
                      cy={n.y}
                      r={20}
                      fill={isActive ? '#059669' : isVisited ? '#064e3b' : '#0f172a'}
                      stroke={isActive ? '#fbbf24' : '#10b981'}
                      strokeWidth={isActive ? 3 : 2}
                    />
                    <text x={n.x} y={n.y + 4} textAnchor="middle" fill="#f8fafc" fontSize={13} fontWeight="bold" fontFamily="monospace">
                      {n.id}
                    </text>
                  </g>
                );
              })}
            </svg>
          </div>
        </div>
      )}

      {/* TAB 5: CHEAT SHEET ED (4 ABAS) */}
      {tab === 'cheatsheet' && activeCsPanel && (
        <div className="space-y-6 min-w-0">
          <div className="flex flex-wrap gap-2">
            {cheatsheet.map((panel, i) => (
              <button
                key={panel.id}
                type="button"
                onClick={() => setCsTab(i)}
                className={`rounded-lg border px-3.5 py-2 text-xs font-semibold transition-colors whitespace-nowrap shrink-0 ${
                  csTab === i
                    ? 'border-emerald-600 bg-emerald-50 text-emerald-800 dark:border-emerald-500 dark:bg-emerald-950/60 dark:text-emerald-300'
                    : 'border-slate-200 bg-white text-slate-600 hover:bg-slate-50 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-400'
                }`}
              >
                {panel.tabLabel}
              </button>
            ))}
          </div>

          <h2 className="text-xl font-bold text-slate-900 dark:text-slate-50">{activeCsPanel.title}</h2>

          <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
            {activeCsPanel.cards.map((card, idx) => (
              <article
                key={idx}
                className="flex flex-col justify-between space-y-4 rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422] min-w-0 overflow-hidden"
              >
                <div className="space-y-3 min-w-0">
                  {card.badge && (
                    <p className="text-xs font-semibold text-emerald-600 dark:text-emerald-400">
                      {card.badge}
                    </p>
                  )}
                  <h3 className="text-base font-bold text-slate-900 dark:text-slate-50">{card.title}</h3>
                  <p className="text-sm leading-relaxed text-slate-600 dark:text-slate-300">{card.summary}</p>
                  {card.items && card.items.length > 0 && (
                    <ul className="space-y-1.5 border-t border-slate-200 pt-3 text-xs leading-relaxed text-slate-700 dark:border-slate-800 dark:text-slate-300">
                      {card.items.map((it, ii) => (
                        <li key={ii} className="flex items-start gap-2">
                          <span className="font-mono text-emerald-600 dark:text-emerald-400">·</span>
                          <span>{it}</span>
                        </li>
                      ))}
                    </ul>
                  )}
                </div>
                {card.code && (
                  <CodeBlock
                    code={card.code}
                    filename="ed_referencia.c"
                    onOpenPlayground={onOpenInPlayground}
                  />
                )}
              </article>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
