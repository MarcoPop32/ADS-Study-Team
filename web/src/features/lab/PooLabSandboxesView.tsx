import { useMemo, useState } from 'react';
import { Boxes, Cpu, Layers, Plus, RotateCcw, StepForward, Trash2 } from 'lucide-react';
import type { CheatSheetPanel } from '../../types/study';
import { CodeBlock } from '../../components/ui/CodeBlock';

type PooLabTab = 'heap' | 'dispatch' | 'uml' | 'cheatsheet';

interface PooLabSandboxesViewProps {
  cheatsheet: CheatSheetPanel[];
  onOpenInPlayground: (code: string) => void;
}

// ---------- Tab 1: Heap & Referências ----------
interface HeapStep {
  line: string;
  stack: Array<{ varName: string; target: string | null }>;
  heap: Array<{ addr: string; type: string; fields: string; reachable: boolean }>;
  note: string;
}

const HEAP_STEPS: HeapStep[] = [
  {
    line: 'Conta c1 = new Conta("Ana", 500);',
    stack: [{ varName: 'c1', target: '@H1' }],
    heap: [{ addr: '@H1', type: 'Conta', fields: 'titular="Ana", saldo=500', reachable: true }],
    note: 'new aloca o objeto na Heap em @H1 e guarda a referência (endereço) em c1 na Stack.',
  },
  {
    line: 'Conta c2 = c1; // Aliasing',
    stack: [
      { varName: 'c1', target: '@H1' },
      { varName: 'c2', target: '@H1' },
    ],
    heap: [{ addr: '@H1', type: 'Conta', fields: 'titular="Ana", saldo=500', reachable: true }],
    note: 'c2 = c1 copia o endereço @H1, NÃO cria um segundo objeto! Ambos apontam para o mesmo local.',
  },
  {
    line: 'c2.depositar(200);',
    stack: [
      { varName: 'c1', target: '@H1' },
      { varName: 'c2', target: '@H1' },
    ],
    heap: [{ addr: '@H1', type: 'Conta', fields: 'titular="Ana", saldo=700', reachable: true }],
    note: 'Alterar via c2 muda @H1 na Heap; portanto c1.saldo também passa a ler 700!',
  },
  {
    line: 'c1 = new Conta("Bruno", 300);',
    stack: [
      { varName: 'c1', target: '@H2' },
      { varName: 'c2', target: '@H1' },
    ],
    heap: [
      { addr: '@H1', type: 'Conta', fields: 'titular="Ana", saldo=700', reachable: true },
      { addr: '@H2', type: 'Conta', fields: 'titular="Bruno", saldo=300', reachable: true },
    ],
    note: 'c1 agora aponta para um novo objeto @H2; @H1 continua vivo porque c2 ainda aponta para ele.',
  },
  {
    line: 'c2 = null; // Elegível ao Garbage Collector',
    stack: [
      { varName: 'c1', target: '@H2' },
      { varName: 'c2', target: 'null' },
    ],
    heap: [
      { addr: '@H1', type: 'Conta (LIXO)', fields: 'titular="Ana", saldo=700', reachable: false },
      { addr: '@H2', type: 'Conta', fields: 'titular="Bruno", saldo=300', reachable: true },
    ],
    note: 'Sem nenhuma referência na Stack apontando para @H1, o Garbage Collector pode coletar @H1!',
  },
];

// ---------- Tab 2: Despacho Dinâmico ----------
const DISPATCH_CASES = [
  {
    id: 'gerente',
    declared: 'Funcionario f',
    actual: 'new Gerente("Carla", 8000)',
    resolvedClass: 'Gerente',
    methodOut: 'salario * 0.25 -> R$ 2000.00',
    rule: 'Em compilação, o compilador verifica se Funcionario declara calcularBonus(). Em execução, a JVM olha o tipo REAL (Gerente) na Heap e despacha Gerente.calcularBonus().',
  },
  {
    id: 'dev',
    declared: 'Funcionario f',
    actual: 'new Dev("Lucas", 5000)',
    resolvedClass: 'Dev',
    methodOut: 'salario * 0.15 -> R$ 750.00',
    rule: 'Mesma chamada polimórfica f.calcularBonus() executa a versão @Override de Dev porque o objeto na Heap é Dev.',
  },
  {
    id: 'estagiario',
    declared: 'Funcionario f',
    actual: 'new Estagiario("Bia", 1800)',
    resolvedClass: 'Funcionario (base)',
    methodOut: 'salario * 0.05 -> R$ 90.00',
    rule: 'Como Estagiario não sobrescreveu calcularBonus(), a JVM sobe na cadeia de herança e executa o método da superclasse Funcionario.',
  },
] as const;

// ---------- Tab 3: UML Builder ----------
type UmlRel = 'associacao' | 'agregacao' | 'composicao' | 'heranca';

const REL_LABELS: Record<UmlRel, { label: string; symbol: string; desc: string }> = {
  associacao: { label: 'Associação (───>)', symbol: '───>', desc: 'A conhece B e usa seus serviços.' },
  agregacao: { label: 'Agregação (◇───)', symbol: '◇───', desc: '"Tem-um" onde B pode existir sem A.' },
  composicao: { label: 'Composição (◆───)', symbol: '◆───', desc: '"Parte-de": se A for destruído, B também é.' },
  heranca: { label: 'Herança (◁───)', symbol: '◁───', desc: '"É-um": B estende A (extends).' },
};

export function PooLabSandboxesView({ cheatsheet, onOpenInPlayground }: PooLabSandboxesViewProps) {
  const [tab, setTab] = useState<PooLabTab>('heap');
  const [csTab, setCsTab] = useState(0);

  // Tab 1 state
  const [heapIdx, setHeapIdx] = useState(0);
  const activeHeap = HEAP_STEPS[heapIdx] ?? HEAP_STEPS[0];

  // Tab 2 state
  const [dispId, setDispId] = useState<string>('gerente');
  const activeDisp = DISPATCH_CASES.find((d) => d.id === dispId) ?? DISPATCH_CASES[0];

  // Tab 3 state
  const [classA, setClassA] = useState('Pedido');
  const [classB, setClassB] = useState('ItemPedido');
  const [rel, setRel] = useState<UmlRel>('composicao');
  const [fieldsA, setFieldsA] = useState<string[]>(['- id: int', '- data: String']);
  const [newField, setNewField] = useState('- status: String');

  const generatedUmlJava = useMemo(() => {
    const cleanA = classA.replace(/\W/g, '') || 'ClasseA';
    const cleanB = classB.replace(/\W/g, '') || 'ClasseB';
    if (rel === 'heranca') {
      return `class ${cleanA} {\n    protected String id;\n}\n\nclass ${cleanB} extends ${cleanA} {\n    private String detalhe;\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        ${cleanA} obj = new ${cleanB}();\n        System.out.println("Heranca ativa: " + (obj instanceof ${cleanA}));\n    }\n}`;
    }
    if (rel === 'composicao') {
      return `import java.util.ArrayList;\n\nclass ${cleanB} {\n    private String nome;\n    public ${cleanB}(String nome) { this.nome = nome; }\n    public String getNome() { return nome; }\n}\n\nclass ${cleanA} {\n    private ArrayList<${cleanB}> itens = new ArrayList<>();\n    public void adicionarItem(String nome) {\n        itens.add(new ${cleanB}(nome)); // criado dentro do todo\n    }\n    public int totalItens() { return itens.size(); }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        ${cleanA} a = new ${cleanA}();\n        a.adicionarItem("Monitor");\n        System.out.println("Composicao -> itens: " + a.totalItens());\n    }\n}`;
    }
    return `class ${cleanB} {\n    private String nome;\n    public ${cleanB}(String nome) { this.nome = nome; }\n    public String getNome() { return nome; }\n}\n\nclass ${cleanA} {\n    private ${cleanB} ref;\n    public ${cleanA}(${cleanB} ref) { this.ref = ref; }\n    public String info() { return ref.getNome(); }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        ${cleanB} b = new ${cleanB}("Recurso Independente");\n        ${cleanA} a = new ${cleanA}(b);\n        System.out.println("${REL_LABELS[rel].label}: " + a.info());\n    }\n}`;
  }, [classA, classB, rel]);

  const activeCsPanel = cheatsheet[csTab] ?? cheatsheet[0];

  const tabs: { id: PooLabTab; label: string }[] = [
    { id: 'heap', label: '1 · Stack vs. Heap & GC' },
    { id: 'dispatch', label: '2 · Despacho Dinâmico' },
    { id: 'uml', label: '3 · Diagrama UML → Java' },
    { id: 'cheatsheet', label: `4 · Cheat Sheet POO (${cheatsheet.length} Abas)` },
  ];

  return (
    <div className="space-y-8 min-w-0">
      <div>
        <p className="text-xs font-medium text-amber-700 dark:text-amber-400">
          Laboratório Java · Memória na Heap, Polimorfismo e Modelagem UML
        </p>
        <h1 className="mt-1.5 text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
          Laboratório Interativo de POO
        </h1>
        <p className="mt-2 max-w-2xl text-sm sm:text-base text-slate-600 dark:text-slate-400">
          Visualize referências Stack × Heap, acompanhe despacho dinâmico na hierarquia e monte diagramas de classes UML com código Java pronto.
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
                ? 'bg-amber-600 text-white'
                : 'border border-slate-200 bg-white text-slate-600 hover:bg-slate-50 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300'
            }`}
          >
            {t.label}
          </button>
        ))}
      </div>

      {/* TAB 1: STACK VS HEAP */}
      {tab === 'heap' && (
        <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422] space-y-5 min-w-0">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="rounded-lg bg-[#080C15] px-3.5 py-2 font-mono text-xs text-amber-300">
              {activeHeap.line}
            </div>
            <div className="flex gap-2">
              <button
                type="button"
                onClick={() => setHeapIdx(0)}
                className="inline-flex items-center gap-1 rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-semibold text-slate-700 dark:border-slate-700 dark:text-slate-200"
              >
                <RotateCcw className="h-3.5 w-3.5" /> Reiniciar
              </button>
              <button
                type="button"
                disabled={heapIdx >= HEAP_STEPS.length - 1}
                onClick={() => setHeapIdx((i) => Math.min(HEAP_STEPS.length - 1, i + 1))}
                className="inline-flex items-center gap-1 rounded-lg bg-amber-600 px-3.5 py-1.5 text-xs font-semibold text-white disabled:opacity-40"
              >
                <StepForward className="h-3.5 w-3.5" /> Próximo Passo ({heapIdx + 1}/{HEAP_STEPS.length})
              </button>
            </div>
          </div>

          <p className="text-xs sm:text-sm text-slate-700 dark:text-slate-300">{activeHeap.note}</p>

          <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
            <div className="rounded-xl border border-slate-200 p-4 dark:border-slate-800 space-y-2">
              <p className="font-mono text-xs font-bold text-amber-700 dark:text-amber-400">
                STACK (Variáveis de Referência)
              </p>
              {activeHeap.stack.map((s) => (
                <div
                  key={s.varName}
                  className="flex items-center justify-between rounded-lg bg-slate-50 px-3 py-2 font-mono text-xs dark:bg-[#090D16]"
                >
                  <span className="font-bold text-slate-800 dark:text-slate-100">{s.varName}</span>
                  <span className="rounded bg-amber-100 px-2 py-0.5 text-amber-900 dark:bg-amber-950/60 dark:text-amber-300">
                    → {s.target}
                  </span>
                </div>
              ))}
            </div>

            <div className="rounded-xl border border-slate-200 p-4 dark:border-slate-800 space-y-2">
              <p className="font-mono text-xs font-bold text-orange-700 dark:text-orange-400">
                HEAP (Objetos Alocados com new)
              </p>
              {activeHeap.heap.map((h) => (
                <div
                  key={h.addr}
                  className={`rounded-lg border p-3 font-mono text-xs ${
                    h.reachable
                      ? 'border-amber-500/40 bg-amber-50/40 dark:bg-amber-950/20'
                      : 'border-rose-500/40 bg-rose-50/50 dark:bg-rose-950/20 opacity-80'
                  }`}
                >
                  <div className="flex items-center justify-between font-bold">
                    <span className="text-slate-900 dark:text-slate-100">
                      {h.addr} · {h.type}
                    </span>
                    <span className={h.reachable ? 'text-emerald-600 dark:text-emerald-400' : 'text-rose-600 dark:text-rose-400'}>
                      {h.reachable ? 'Alcançável' : 'GC elegível'}
                    </span>
                  </div>
                  <div className="mt-1 text-slate-600 dark:text-slate-300">{`{ ${h.fields} }`}</div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB 2: DESPACHO DINÂMICO */}
      {tab === 'dispatch' && (
        <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422] space-y-5 min-w-0">
          <div className="flex flex-wrap gap-2">
            {DISPATCH_CASES.map((c) => (
              <button
                key={c.id}
                type="button"
                onClick={() => setDispId(c.id)}
                className={`rounded-lg px-3.5 py-2 font-mono text-xs font-semibold ${
                  dispId === c.id
                    ? 'bg-amber-600 text-white'
                    : 'border border-slate-200 text-slate-700 dark:border-slate-700 dark:text-slate-300'
                }`}
              >
                {c.actual}
              </button>
            ))}
          </div>

          <div className="grid grid-cols-1 gap-4 md:grid-cols-3 font-mono text-xs">
            <div className="rounded-xl border border-slate-200 p-4 dark:border-slate-800">
              <div className="text-slate-500 dark:text-slate-400">1. Tipo Declarado (Compilação)</div>
              <div className="mt-1 text-sm font-bold text-slate-900 dark:text-slate-100">{activeDisp.declared}</div>
            </div>
            <div className="rounded-xl border border-amber-500/40 bg-amber-50/40 p-4 dark:bg-amber-950/20">
              <div className="text-amber-700 dark:text-amber-400 flex items-center gap-1">
                <Cpu className="h-3.5 w-3.5" /> 2. Tipo Real na Heap (JVM)
              </div>
              <div className="mt-1 text-sm font-bold text-amber-800 dark:text-amber-200">{activeDisp.resolvedClass}</div>
            </div>
            <div className="rounded-xl border border-emerald-500/40 bg-emerald-50/40 p-4 dark:bg-emerald-950/20">
              <div className="text-emerald-700 dark:text-emerald-400">3. Retorno Despachado</div>
              <div className="mt-1 text-sm font-bold text-emerald-800 dark:text-emerald-200">{activeDisp.methodOut}</div>
            </div>
          </div>

          <p className="text-sm text-slate-700 dark:text-slate-300 leading-relaxed">{activeDisp.rule}</p>
        </div>
      )}

      {/* TAB 3: DIAGRAMA UML -> JAVA */}
      {tab === 'uml' && (
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
          <div className="lg:col-span-5 min-w-0 rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422] space-y-4">
            <h2 className="text-sm font-bold text-slate-900 dark:text-slate-100 flex items-center gap-2">
              <Layers className="h-4 w-4 text-amber-600 dark:text-amber-400" />
              Montador de Relacionamento UML
            </h2>

            <div className="grid grid-cols-2 gap-2">
              <input
                type="text"
                value={classA}
                onChange={(e) => setClassA(e.target.value)}
                aria-label="Nome da Classe A"
                className="rounded-lg border border-slate-200 bg-slate-50 px-3 py-2 font-mono text-xs dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-100"
              />
              <input
                type="text"
                value={classB}
                onChange={(e) => setClassB(e.target.value)}
                aria-label="Nome da Classe B"
                className="rounded-lg border border-slate-200 bg-slate-50 px-3 py-2 font-mono text-xs dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-100"
              />
            </div>

            <div className="flex flex-wrap gap-1.5">
              {(['associacao', 'agregacao', 'composicao', 'heranca'] as const).map((r) => (
                <button
                  key={r}
                  type="button"
                  onClick={() => setRel(r)}
                  className={`rounded-lg px-2.5 py-1.5 text-xs font-semibold ${
                    rel === r
                      ? 'bg-amber-600 text-white'
                      : 'border border-slate-200 text-slate-700 dark:border-slate-700 dark:text-slate-300'
                  }`}
                >
                  {REL_LABELS[r].label}
                </button>
              ))}
            </div>

            <p className="text-xs text-slate-600 dark:text-slate-400">{REL_LABELS[rel].desc}</p>

            {/* Mini preview UML card */}
            <div className="rounded-xl border border-slate-300 bg-slate-50 p-3 font-mono text-xs dark:border-slate-700 dark:bg-[#090D16] space-y-2">
              <div className="flex items-center justify-between text-slate-800 dark:text-slate-100">
                <span className="rounded border border-amber-500/40 bg-white px-2.5 py-1 font-bold dark:bg-slate-900">
                  {classA || 'ClasseA'}
                </span>
                <span className="text-amber-600 dark:text-amber-400 font-bold">{REL_LABELS[rel].symbol}</span>
                <span className="rounded border border-amber-500/40 bg-white px-2.5 py-1 font-bold dark:bg-slate-900">
                  {classB || 'ClasseB'}
                </span>
              </div>
              <div className="border-t border-slate-200 pt-2 dark:border-slate-800 space-y-1">
                {fieldsA.map((f, fi) => (
                  <div key={fi} className="flex items-center justify-between text-[11px] text-slate-600 dark:text-slate-400">
                    <span>{f}</span>
                    <button
                      type="button"
                      onClick={() => setFieldsA((prev) => prev.filter((_, i) => i !== fi))}
                      aria-label={`Remover atributo ${f}`}
                      className="text-rose-500 hover:text-rose-400"
                    >
                      <Trash2 className="h-3 w-3" />
                    </button>
                  </div>
                ))}
              </div>
              <div className="flex gap-2 pt-1">
                <input
                  type="text"
                  value={newField}
                  onChange={(e) => setNewField(e.target.value)}
                  className="flex-1 min-w-0 rounded border border-slate-200 bg-white px-2 py-1 text-[11px] dark:border-slate-700 dark:bg-slate-900"
                />
                <button
                  type="button"
                  onClick={() => {
                    if (newField.trim()) setFieldsA((p) => [...p, newField.trim()]);
                  }}
                  className="inline-flex items-center gap-1 rounded bg-amber-600 px-2.5 py-1 text-[11px] font-semibold text-white"
                >
                  <Plus className="h-3 w-3" /> Atributo
                </button>
              </div>
            </div>
          </div>

          <div className="lg:col-span-7 min-w-0">
            <CodeBlock
              code={generatedUmlJava}
              filename="Main.java"
              onOpenPlayground={onOpenInPlayground}
            />
          </div>
        </div>
      )}

      {/* TAB 4: CHEAT SHEET POO */}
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
                    ? 'border-amber-600 bg-amber-50 text-amber-800 dark:border-amber-500 dark:bg-amber-950/60 dark:text-amber-300'
                    : 'border-slate-200 bg-white text-slate-600 hover:bg-slate-50 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-400'
                }`}
              >
                {panel.tabLabel}
              </button>
            ))}
          </div>

          <h2 className="text-xl font-bold text-slate-900 dark:text-slate-50 flex items-center gap-2">
            <Boxes className="h-5 w-5 text-amber-600 dark:text-amber-400" />
            {activeCsPanel.title}
          </h2>

          <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
            {activeCsPanel.cards.map((card, idx) => (
              <article
                key={idx}
                className="flex flex-col justify-between space-y-4 rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422] min-w-0 overflow-hidden"
              >
                <div className="space-y-3 min-w-0">
                  {card.badge && (
                    <p className="text-xs font-semibold text-amber-600 dark:text-amber-400">
                      {card.badge}
                    </p>
                  )}
                  <h3 className="text-base font-bold text-slate-900 dark:text-slate-50">{card.title}</h3>
                  <p className="text-sm leading-relaxed text-slate-600 dark:text-slate-300">{card.summary}</p>
                  {card.items && card.items.length > 0 && (
                    <ul className="space-y-1.5 border-t border-slate-200 pt-3 text-xs leading-relaxed text-slate-700 dark:border-slate-800 dark:text-slate-300">
                      {card.items.map((it, ii) => (
                        <li key={ii} className="flex items-start gap-2">
                          <span className="font-mono text-amber-600 dark:text-amber-400">·</span>
                          <span>{it}</span>
                        </li>
                      ))}
                    </ul>
                  )}
                </div>
                {card.code && (
                  <CodeBlock
                    code={card.code}
                    filename="Exemplo.java"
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
