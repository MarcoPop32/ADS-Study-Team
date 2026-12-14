import { useState } from 'react';
import { motion } from 'motion/react';
import { AlertTriangle, CheckCircle2, Plus, Printer, Trash2 } from 'lucide-react';
import type { CheatSheetPanel } from '../../types/study';
import { CodeBlock } from '../../components/ui/CodeBlock';

type LabTab = 'heap' | 'struct' | 'file' | 'cheatsheet';

interface FieldSpec {
  id: string;
  type: 'char' | 'short' | 'int' | 'double';
  name: string;
}

const TYPE_SIZE: Record<FieldSpec['type'], number> = {
  char: 1,
  short: 2,
  int: 4,
  double: 8,
};

const FILE_MODES = [
  {
    mode: '"r"',
    kind: 'Texto · Somente leitura',
    ifExists: 'Abre no início (posição 0) preservando o conteúdo.',
    ifMissing: 'Falha e retorna NULL (não cria o arquivo).',
    cursorStart: 0,
    truncates: false,
    creates: false,
  },
  {
    mode: '"w"',
    kind: 'Texto · Escrita (sobrescreve)',
    ifExists: 'Apaga todo o conteúdo anterior (trunca para 0 bytes) e abre em 0.',
    ifMissing: 'Cria um arquivo vazio novo.',
    cursorStart: 0,
    truncates: true,
    creates: true,
  },
  {
    mode: '"a"',
    kind: 'Texto · Anexar (append)',
    ifExists: 'Preserva o conteúdo e grava sempre no final do arquivo.',
    ifMissing: 'Cria um arquivo vazio novo.',
    cursorStart: 11,
    truncates: false,
    creates: true,
  },
  {
    mode: '"r+"',
    kind: 'Texto · Leitura e escrita',
    ifExists: 'Abre em 0 sem apagar; exige fseek/fflush ao alternar leitura e escrita.',
    ifMissing: 'Falha e retorna NULL.',
    cursorStart: 0,
    truncates: false,
    creates: false,
  },
  {
    mode: '"rb"',
    kind: 'Binário · Somente leitura',
    ifExists: 'Lê bytes brutos sem traduzir \\r\\n (ideal para fread de structs).',
    ifMissing: 'Falha e retorna NULL.',
    cursorStart: 0,
    truncates: false,
    creates: false,
  },
  {
    mode: '"wb"',
    kind: 'Binário · Escrita',
    ifExists: 'Trunca para 0 bytes e grava bytes brutos com fwrite.',
    ifMissing: 'Cria arquivo binário novo.',
    cursorStart: 0,
    truncates: true,
    creates: true,
  },
];

interface LabSandboxesViewProps {
  cheatsheet: CheatSheetPanel[];
  onOpenInPlayground: (code: string) => void;
}

export function LabSandboxesView({
  cheatsheet,
  onOpenInPlayground,
}: LabSandboxesViewProps) {
  const [tab, setTab] = useState<LabTab>('heap');
  const [csTab, setCsTab] = useState(0);

  // 1. Stack/Heap Allocator State
  const [allocCount, setAllocCount] = useState(4);
  const [allocType, setAllocType] = useState<'int' | 'double'>('int');
  const [heapStatus, setHeapStatus] = useState<
    'unallocated' | 'allocated' | 'freed_dangling' | 'freed_null'
  >('allocated');
  const [heapValues, setHeapValues] = useState<number[]>([10, 20, 30, 40]);

  // 2. Struct Padding vs Union State
  const [fields, setFields] = useState<FieldSpec[]>([
    { id: 'f1', type: 'char', name: 'ativo' },
    { id: 'f2', type: 'int', name: 'id' },
    { id: 'f3', type: 'char', name: 'turma' },
    { id: 'f4', type: 'double', name: 'media' },
  ]);

  // 3. fopen / fseek State
  const [selectedModeIdx, setSelectedModeIdx] = useState(0);
  const [fileExists, setFileExists] = useState(true);
  const [cursorPos, setCursorPos] = useState(0);
  const sampleBytes = 'IFAM_TADS_C!';

  const computeStructLayout = () => {
    const slots: Array<{ byte: number; owner: string; isPadding: boolean }> = [];
    let offset = 0;
    let maxAlign = 1;

    for (const f of fields) {
      const sz = TYPE_SIZE[f.type];
      maxAlign = Math.max(maxAlign, sz);
      while (offset % sz !== 0) {
        slots.push({ byte: offset, owner: 'padding', isPadding: true });
        offset++;
      }
      for (let i = 0; i < sz; i++) {
        slots.push({ byte: offset, owner: `${f.name} (${f.type})`, isPadding: false });
        offset++;
      }
    }
    while (offset % maxAlign !== 0) {
      slots.push({ byte: offset, owner: 'padding final', isPadding: true });
      offset++;
    }
    const rawSum = fields.reduce((acc, f) => acc + TYPE_SIZE[f.type], 0);
    const unionSize = fields.reduce((acc, f) => Math.max(acc, TYPE_SIZE[f.type]), 0);
    return { slots, structSize: offset, rawSum, paddingBytes: offset - rawSum, unionSize };
  };

  const structLayout = computeStructLayout();
  const activeFileMode = FILE_MODES[selectedModeIdx];
  const fileOpenOk = fileExists || activeFileMode.creates;
  const activeBytes = activeFileMode.truncates ? '' : sampleBytes;
  const activeCsPanel = cheatsheet[csTab] ?? cheatsheet[0];

  return (
    <div className="space-y-8">
      <div className="flex flex-wrap items-end justify-between gap-4 border-b border-slate-200 pb-5 dark:border-slate-800">
        <div>
          <p className="text-xs font-semibold text-blue-600 dark:text-blue-400">
            Laboratório Prático ATP · Linguagem C
          </p>
          <h1 className="mt-1.5 text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
            Sandboxes de Memória & Cheat Sheet C
          </h1>
          <p className="mt-2 max-w-2xl text-sm sm:text-base text-slate-600 dark:text-slate-400">
            Simule alocação dinâmica na Heap, alinhamento de Struct vs. Union, cursores de arquivo
            com fseek e consulte o guia de referência pré-prova em 4 abas.
          </p>
        </div>

        {tab === 'cheatsheet' && (
          <button
            type="button"
            onClick={() => window.print()}
            className="inline-flex min-h-[40px] items-center gap-2 rounded-lg border border-slate-200 bg-white px-4 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 dark:border-slate-700 dark:bg-[#0E1422] dark:text-slate-200 whitespace-nowrap"
          >
            <Printer className="h-4 w-4" />
            Imprimir / PDF
          </button>
        )}
      </div>

      {/* Lab Switcher */}
      <div className="flex flex-wrap gap-2">
        {(
          [
            { id: 'heap', label: '01. Stack vs. Heap (malloc/free)' },
            { id: 'struct', label: '02. Struct Padding vs. Union' },
            { id: 'file', label: '03. Modos fopen e Cursor fseek' },
            { id: 'cheatsheet', label: '04. Cheat Sheet Pré-Prova (4 abas)' },
          ] as const
        ).map((s) => (
          <button
            key={s.id}
            type="button"
            onClick={() => setTab(s.id)}
            className={`min-h-[40px] rounded-lg px-4 py-2 text-xs sm:text-sm font-semibold transition-colors whitespace-nowrap shrink-0 ${
              tab === s.id
                ? 'bg-blue-600 text-white'
                : 'border border-slate-200 bg-white text-slate-700 hover:bg-slate-50 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300 dark:hover:bg-slate-800'
            }`}
          >
            {s.label}
          </button>
        ))}
      </div>

      {/* SANDBOX 1: STACK VS HEAP */}
      {tab === 'heap' && (
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
          <div className="lg:col-span-7 space-y-5 rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422]">
            <div className="flex items-center justify-between">
              <h2 className="text-lg font-bold text-slate-900 dark:text-slate-50">
                Mapa Stack & Heap em Tempo Real
              </h2>
              <span className="font-mono text-xs tabular-nums text-slate-500 dark:text-slate-400">
                {allocCount * (allocType === 'int' ? 4 : 8)} bytes solicitados
              </span>
            </div>

            <div className="rounded-xl border border-slate-200 bg-slate-50/80 p-4 dark:border-slate-800 dark:bg-[#090D16]">
              <p className="text-xs font-semibold text-slate-500 dark:text-slate-400">
                Memória Stack (quadro de main)
              </p>
              <div className="mt-2.5 grid grid-cols-2 gap-3 font-mono text-xs">
                <div className="rounded-lg border border-slate-200 bg-white p-3 dark:border-slate-800 dark:bg-[#111829]">
                  <div className="flex justify-between text-slate-500">
                    <span>{allocType} *p</span>
                    <span>0x7FFC10</span>
                  </div>
                  <div className="mt-1 text-sm font-bold text-blue-600 dark:text-blue-400">
                    {heapStatus === 'allocated' || heapStatus === 'freed_dangling'
                      ? '0x55A000'
                      : 'NULL (0x0)'}
                  </div>
                </div>
                <div className="rounded-lg border border-slate-200 bg-white p-3 dark:border-slate-800 dark:bg-[#111829]">
                  <div className="flex justify-between text-slate-500">
                    <span>int n</span>
                    <span>0x7FFC18</span>
                  </div>
                  <div className="mt-1 text-sm font-bold tabular-nums text-slate-900 dark:text-slate-100">
                    {allocCount}
                  </div>
                </div>
              </div>
            </div>

            <div className="rounded-xl border border-slate-200 bg-slate-50/80 p-4 dark:border-slate-800 dark:bg-[#090D16]">
              <div className="flex items-center justify-between gap-2">
                <p className="text-xs font-semibold text-slate-500 dark:text-slate-400">
                  Memória Heap (bloco dinâmico)
                </p>
                {heapStatus === 'allocated' && (
                  <span className="inline-flex items-center gap-1 text-xs font-semibold text-emerald-700 dark:text-emerald-400">
                    <CheckCircle2 className="h-3.5 w-3.5" />
                    Alocado e válido
                  </span>
                )}
                {heapStatus === 'freed_dangling' && (
                  <span className="inline-flex items-center gap-1 text-xs font-semibold text-rose-700 dark:text-rose-400">
                    <AlertTriangle className="h-3.5 w-3.5" />
                    Ponteiro Pendente (Dangling)
                  </span>
                )}
                {heapStatus === 'freed_null' && (
                  <span className="inline-flex items-center gap-1 text-xs font-semibold text-emerald-700 dark:text-emerald-400">
                    <CheckCircle2 className="h-3.5 w-3.5" />
                    Liberado com segurança (NULL)
                  </span>
                )}
              </div>

              {heapStatus === 'unallocated' || heapStatus === 'freed_null' ? (
                <p className="mt-3 rounded-lg border border-dashed border-slate-300 p-5 text-center text-xs text-slate-500 dark:border-slate-700 dark:text-slate-400">
                  Nenhum bloco ativo na Heap. Clique em &ldquo;Alocar malloc&rdquo; ou &ldquo;calloc&rdquo;.
                </p>
              ) : (
                <div className="mt-3 grid grid-cols-2 gap-2.5 sm:grid-cols-4">
                  {Array.from({ length: allocCount }).map((_, idx) => {
                    const stepBytes = allocType === 'int' ? 4 : 8;
                    const addr = '0x' + (0x55a000 + idx * stepBytes).toString(16).toUpperCase();
                    return (
                      <motion.div
                        key={`${idx}-${heapStatus}`}
                        initial={{ opacity: 0, scale: 0.96 }}
                        animate={{ opacity: 1, scale: 1 }}
                        transition={{ duration: 0.18 }}
                        className={`rounded-lg border p-2.5 font-mono text-xs ${
                          heapStatus === 'freed_dangling'
                            ? 'border-rose-400 bg-rose-50/70 text-rose-900 dark:border-rose-700 dark:bg-rose-950/40 dark:text-rose-200'
                            : 'border-blue-400/60 bg-white text-slate-900 dark:border-blue-800 dark:bg-[#111829] dark:text-slate-100'
                        }`}
                      >
                        <div className="flex justify-between text-[11px] text-slate-500">
                          <span>p[{idx}]</span>
                          <span>{addr}</span>
                        </div>
                        <div className="mt-1 text-sm font-bold tabular-nums">
                          {heapStatus === 'freed_dangling' ? 'LIXO' : heapValues[idx] ?? 0}
                        </div>
                      </motion.div>
                    );
                  })}
                </div>
              )}
            </div>
          </div>

          <div className="lg:col-span-5 space-y-5 rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422]">
            <h3 className="text-base font-bold text-slate-900 dark:text-slate-50">
              Controles de Alocação
            </h3>

            <div className="space-y-4">
              <div>
                <div className="flex justify-between text-xs font-medium text-slate-700 dark:text-slate-300">
                  <span>Quantidade de elementos (n)</span>
                  <span className="font-mono font-bold tabular-nums">{allocCount} elementos</span>
                </div>
                <input
                  type="range"
                  min={1}
                  max={8}
                  value={allocCount}
                  onChange={(e) => {
                    const n = Number(e.target.value);
                    setAllocCount(n);
                    setHeapValues(Array.from({ length: n }, (_, i) => (i + 1) * 10));
                  }}
                  className="mt-2 w-full accent-blue-600"
                />
              </div>

              <div className="flex gap-2">
                {(['int', 'double'] as const).map((tp) => (
                  <button
                    key={tp}
                    type="button"
                    onClick={() => setAllocType(tp)}
                    className={`flex-1 rounded-lg border py-2 font-mono text-xs font-semibold transition-colors ${
                      allocType === tp
                        ? 'border-blue-600 bg-blue-50 text-blue-800 dark:bg-blue-950/60 dark:text-blue-300'
                        : 'border-slate-200 bg-white text-slate-600 dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-400'
                    }`}
                  >
                    {tp} ({tp === 'int' ? '4 bytes' : '8 bytes'})
                  </button>
                ))}
              </div>

              <div className="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  onClick={() => {
                    setHeapValues(
                      Array.from({ length: allocCount }, () => Math.floor(Math.random() * 90 + 10)),
                    );
                    setHeapStatus('allocated');
                  }}
                  className="rounded-lg bg-blue-600 px-3 py-2.5 text-xs font-semibold text-white hover:bg-blue-500"
                >
                  Alocar malloc
                </button>
                <button
                  type="button"
                  onClick={() => {
                    setHeapValues(Array.from({ length: allocCount }, () => 0));
                    setHeapStatus('allocated');
                  }}
                  className="rounded-lg border border-slate-300 bg-white px-3 py-2.5 text-xs font-semibold text-slate-800 hover:bg-slate-50 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-100"
                >
                  Alocar calloc (0)
                </button>
                <button
                  type="button"
                  onClick={() => setHeapStatus('freed_dangling')}
                  className="rounded-lg border border-amber-300 bg-amber-50 px-3 py-2.5 text-xs font-semibold text-amber-900 hover:bg-amber-100 dark:border-amber-800 dark:bg-amber-950/40 dark:text-amber-200"
                >
                  free(p) sem NULL
                </button>
                <button
                  type="button"
                  onClick={() => setHeapStatus('freed_null')}
                  className="rounded-lg border border-emerald-300 bg-emerald-50 px-3 py-2.5 text-xs font-semibold text-emerald-900 hover:bg-emerald-100 dark:border-emerald-800 dark:bg-emerald-950/40 dark:text-emerald-200"
                >
                  free(p); p = NULL;
                </button>
              </div>
            </div>

            <div className="rounded-xl border border-slate-200 bg-slate-50 p-4 text-xs leading-relaxed text-slate-700 dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-300">
              <strong className="text-slate-900 dark:text-slate-100">Regra de ouro: </strong>
              <code>calloc</code> inicializa todos os bytes com zero; <code>malloc</code> preserva
              lixo de memória. Após <code>free(p)</code>, atribua sempre <code>p = NULL</code> para
              evitar ponteiros pendentes.
            </div>
          </div>
        </div>
      )}

      {/* SANDBOX 2: STRUCT PADDING VS UNION */}
      {tab === 'struct' && (
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
          <div className="lg:col-span-7 space-y-5 rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422]">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 className="text-lg font-bold text-slate-900 dark:text-slate-50">
                Alinhamento Byte a Byte na Memória
              </h2>
              <div className="flex gap-4 font-mono text-xs tabular-nums">
                <span className="font-semibold text-blue-600 dark:text-blue-400">
                  sizeof(struct) = {structLayout.structSize}B
                </span>
                <span className="font-semibold text-emerald-600 dark:text-emerald-400">
                  sizeof(union) = {structLayout.unionSize}B
                </span>
              </div>
            </div>

            <div className="grid grid-cols-4 gap-2 sm:grid-cols-8">
              {structLayout.slots.map((s) => (
                <motion.div
                  key={`${s.byte}-${s.owner}`}
                  layout
                  className={`rounded-lg border p-2 text-center font-mono text-[11px] ${
                    s.isPadding
                      ? 'border-amber-300 bg-amber-50/70 text-amber-800 dark:border-amber-800 dark:bg-amber-950/40 dark:text-amber-300'
                      : 'border-blue-400/60 bg-blue-50/60 text-blue-950 dark:border-blue-800 dark:bg-blue-950/50 dark:text-blue-100'
                  }`}
                >
                  <div className="text-[10px] tabular-nums opacity-70">+{s.byte}</div>
                  <div className="mt-0.5 truncate font-semibold">
                    {s.isPadding ? 'PAD' : s.owner.split(' ')[0]}
                  </div>
                </motion.div>
              ))}
            </div>

            <div className="grid grid-cols-3 gap-3 border-t border-slate-200 pt-4 text-xs dark:border-slate-800">
              <div>
                <p className="text-slate-500 dark:text-slate-400">Bytes úteis</p>
                <p className="mt-0.5 font-mono text-lg font-bold tabular-nums text-slate-900 dark:text-slate-50">
                  {structLayout.rawSum} B
                </p>
              </div>
              <div>
                <p className="text-slate-500 dark:text-slate-400">Bytes de padding</p>
                <p className="mt-0.5 font-mono text-lg font-bold tabular-nums text-amber-600 dark:text-amber-400">
                  {structLayout.paddingBytes} B
                </p>
              </div>
              <div>
                <p className="text-slate-500 dark:text-slate-400">Tamanho em union</p>
                <p className="mt-0.5 font-mono text-lg font-bold tabular-nums text-emerald-600 dark:text-emerald-400">
                  {structLayout.unionSize} B
                </p>
              </div>
            </div>
          </div>

          <div className="lg:col-span-5 space-y-4 rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422]">
            <div className="flex items-center justify-between">
              <h3 className="text-base font-bold text-slate-900 dark:text-slate-50">
                Campos da Struct
              </h3>
              <button
                type="button"
                onClick={() =>
                  setFields([...fields].sort((a, b) => TYPE_SIZE[b.type] - TYPE_SIZE[a.type]))
                }
                className="text-xs font-semibold text-blue-600 hover:underline dark:text-blue-400"
              >
                Otimizar ordem (maior → menor)
              </button>
            </div>

            <div className="space-y-2">
              {fields.map((f, idx) => (
                <div
                  key={f.id}
                  className="flex items-center justify-between rounded-lg border border-slate-200 bg-slate-50 px-3 py-2 font-mono text-xs dark:border-slate-800 dark:bg-[#090D16]"
                >
                  <span>
                    <strong className="text-blue-600 dark:text-blue-400">{f.type}</strong> {f.name};{' '}
                    <span className="text-slate-400">({TYPE_SIZE[f.type]}B)</span>
                  </span>
                  <button
                    type="button"
                    aria-label={`Remover ${f.name}`}
                    disabled={fields.length <= 1}
                    onClick={() => setFields(fields.filter((_, i) => i !== idx))}
                    className="text-slate-400 hover:text-rose-600 disabled:opacity-30"
                  >
                    <Trash2 className="h-3.5 w-3.5" />
                  </button>
                </div>
              ))}
            </div>

            <div className="flex flex-wrap gap-2 pt-2">
              {(['char', 'short', 'int', 'double'] as const).map((tp) => (
                <button
                  key={tp}
                  type="button"
                  disabled={fields.length >= 8}
                  onClick={() =>
                    setFields([
                      ...fields,
                      { id: `f-${Date.now()}-${tp}`, type: tp, name: `c${fields.length + 1}` },
                    ])
                  }
                  className="inline-flex items-center gap-1 rounded-lg border border-slate-200 bg-white px-3 py-1.5 font-mono text-xs font-semibold text-slate-700 hover:bg-slate-50 disabled:opacity-40 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200"
                >
                  <Plus className="h-3 w-3" />
                  {tp}
                </button>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* SANDBOX 3: FOPEN & FSEEK */}
      {tab === 'file' && (
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
          <div className="lg:col-span-7 space-y-5 rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422]">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 className="text-lg font-bold text-slate-900 dark:text-slate-50">
                Estado do Ponteiro FILE* e Cursor de Bytes
              </h2>
              <span
                className={`font-mono text-xs font-semibold ${
                  fileOpenOk
                    ? 'text-emerald-600 dark:text-emerald-400'
                    : 'text-rose-600 dark:text-rose-400'
                }`}
              >
                {fileOpenOk ? 'Retorno: FILE* válido' : 'Retorno: NULL (erro ao abrir)'}
              </span>
            </div>

            <div className="rounded-xl border border-slate-200 bg-slate-50 p-4 dark:border-slate-800 dark:bg-[#090D16]">
              <p className="text-xs font-semibold text-slate-700 dark:text-slate-200">
                Modo {activeFileMode.mode} · {activeFileMode.kind}
              </p>
              <p className="mt-1.5 text-sm text-slate-600 dark:text-slate-300">
                {fileExists ? activeFileMode.ifExists : activeFileMode.ifMissing}
              </p>
            </div>

            <div className="space-y-2">
              <div className="flex items-center justify-between text-xs text-slate-500 dark:text-slate-400">
                <span>Fita de bytes do arquivo</span>
                <span className="font-mono tabular-nums">
                  ftell(fp) = {fileOpenOk ? cursorPos : 'N/A'}
                </span>
              </div>
              {!fileOpenOk ? (
                <div className="rounded-lg border border-rose-300 bg-rose-50/70 p-4 text-xs text-rose-800 dark:border-rose-800 dark:bg-rose-950/40 dark:text-rose-200">
                  Arquivo inexistente para o modo {activeFileMode.mode}. Sempre teste{' '}
                  <code>if (fp == NULL)</code> antes de ler ou mover o cursor.
                </div>
              ) : activeBytes.length === 0 ? (
                <div className="rounded-lg border border-dashed border-slate-300 p-4 text-center font-mono text-xs text-slate-500 dark:border-slate-700">
                  Arquivo truncado (0 bytes) — cursor em 0
                </div>
              ) : (
                <div className="grid grid-cols-6 gap-1.5 sm:grid-cols-12">
                  {activeBytes.split('').map((ch, idx) => {
                    const isCursor = cursorPos === idx;
                    return (
                      <motion.button
                        key={idx}
                        type="button"
                        animate={{ scale: isCursor ? 1.06 : 1 }}
                        transition={{ type: 'spring', stiffness: 450, damping: 28 }}
                        onClick={() => setCursorPos(idx)}
                        className={`rounded-lg border p-2 text-center font-mono transition-colors ${
                          isCursor
                            ? 'border-blue-500 bg-blue-50 text-blue-900 dark:border-blue-400 dark:bg-blue-950/70 dark:text-blue-200'
                            : 'border-slate-200 bg-white text-slate-800 dark:border-slate-800 dark:bg-[#111829] dark:text-slate-200'
                        }`}
                      >
                        <div className="text-[10px] tabular-nums text-slate-400">{idx}</div>
                        <div className="text-sm font-bold">{ch}</div>
                      </motion.button>
                    );
                  })}
                </div>
              )}
            </div>
          </div>

          <div className="lg:col-span-5 space-y-5 rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422]">
            <h3 className="text-base font-bold text-slate-900 dark:text-slate-50">
              Selecionar Modo e Movimentar fseek
            </h3>

            <div className="grid grid-cols-3 gap-2">
              {FILE_MODES.map((fm, idx) => (
                <button
                  key={fm.mode}
                  type="button"
                  onClick={() => {
                    setSelectedModeIdx(idx);
                    setCursorPos(Math.min(fm.cursorStart, sampleBytes.length - 1));
                  }}
                  className={`rounded-lg border py-2 font-mono text-xs font-semibold transition-colors ${
                    selectedModeIdx === idx
                      ? 'border-blue-600 bg-blue-50 text-blue-800 dark:bg-blue-950/60 dark:text-blue-300'
                      : 'border-slate-200 bg-white text-slate-700 dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-300'
                  }`}
                >
                  {fm.mode}
                </button>
              ))}
            </div>

            <label className="flex cursor-pointer items-center gap-2.5 text-sm text-slate-700 dark:text-slate-300">
              <input
                type="checkbox"
                checked={fileExists}
                onChange={(e) => setFileExists(e.target.checked)}
                className="h-4 w-4 rounded border-slate-300 text-blue-600"
              />
              <span>O arquivo já existe no disco antes de fopen()</span>
            </label>

            <div className="space-y-2 border-t border-slate-200 pt-4 dark:border-slate-800">
              <p className="text-xs font-semibold text-slate-600 dark:text-slate-400">
                Operações fseek(fp, offset, origem)
              </p>
              <div className="grid grid-cols-1 gap-2">
                <button
                  type="button"
                  disabled={!fileOpenOk || !activeBytes}
                  onClick={() => setCursorPos(0)}
                  className="rounded-lg border border-slate-200 px-3 py-2 text-left font-mono text-xs text-slate-700 hover:bg-slate-50 disabled:opacity-40 dark:border-slate-700 dark:text-slate-200 dark:hover:bg-slate-800"
                >
                  fseek(fp, 0, SEEK_SET) → início (0)
                </button>
                <button
                  type="button"
                  disabled={!fileOpenOk || !activeBytes}
                  onClick={() => setCursorPos((p) => Math.min(sampleBytes.length - 1, p + 2))}
                  className="rounded-lg border border-slate-200 px-3 py-2 text-left font-mono text-xs text-slate-700 hover:bg-slate-50 disabled:opacity-40 dark:border-slate-700 dark:text-slate-200 dark:hover:bg-slate-800"
                >
                  fseek(fp, +2, SEEK_CUR) → avança 2 bytes
                </button>
                <button
                  type="button"
                  disabled={!fileOpenOk || !activeBytes}
                  onClick={() => setCursorPos(sampleBytes.length - 1)}
                  className="rounded-lg border border-slate-200 px-3 py-2 text-left font-mono text-xs text-slate-700 hover:bg-slate-50 disabled:opacity-40 dark:border-slate-700 dark:text-slate-200 dark:hover:bg-slate-800"
                >
                  fseek(fp, -1, SEEK_END) → último byte
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* TAB 4: CHEAT SHEET PRÉ-PROVA C (4 ABAS) */}
      {tab === 'cheatsheet' && activeCsPanel && (
        <div className="space-y-6">
          <div className="flex flex-wrap gap-2">
            {cheatsheet.map((panel, i) => (
              <button
                key={panel.id}
                type="button"
                onClick={() => setCsTab(i)}
                className={`rounded-lg border px-3.5 py-2 text-xs font-semibold transition-colors whitespace-nowrap shrink-0 ${
                  csTab === i
                    ? 'border-blue-600 bg-blue-50 text-blue-800 dark:border-blue-500 dark:bg-blue-950/60 dark:text-blue-300'
                    : 'border-slate-200 bg-white text-slate-600 hover:bg-slate-50 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-400'
                }`}
              >
                {panel.tabLabel}
              </button>
            ))}
          </div>

          <h2 className="text-xl font-bold text-slate-900 dark:text-slate-50">
            {activeCsPanel.title}
          </h2>

          <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
            {activeCsPanel.cards.map((card, idx) => (
              <article
                key={idx}
                className="flex flex-col justify-between space-y-4 rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422]"
              >
                <div className="space-y-3">
                  {card.badge && (
                    <p className="text-xs font-semibold text-blue-600 dark:text-blue-400">
                      {card.badge}
                    </p>
                  )}
                  <h3 className="text-base font-bold text-slate-900 dark:text-slate-50">
                    {card.title}
                  </h3>
                  <p className="text-sm leading-relaxed text-slate-600 dark:text-slate-300">
                    {card.summary}
                  </p>

                  {card.items && card.items.length > 0 && (
                    <ul className="space-y-1.5 border-t border-slate-200 pt-3 text-xs leading-relaxed text-slate-700 dark:border-slate-800 dark:text-slate-300">
                      {card.items.map((it, ii) => (
                        <li key={ii} className="flex items-start gap-2">
                          <span className="font-mono text-blue-600 dark:text-blue-400">·</span>
                          <span>{it}</span>
                        </li>
                      ))}
                    </ul>
                  )}
                </div>

                {card.code && (
                  <CodeBlock
                    code={card.code}
                    filename="referencia.c"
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
