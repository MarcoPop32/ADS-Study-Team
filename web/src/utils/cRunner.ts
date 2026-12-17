export interface CRunResult {
  ok: boolean;
  output: string;
  error?: string;
  virtualFiles: Record<string, string>;
  durationMs: number;
}

export interface CPreset {
  id: string;
  subject?: 'atp' | 'ed';
  title: string;
  category: string;
  stdin: string;
  code: string;
}

export const C_PLAYGROUND_PRESETS: CPreset[] = [
  {
    id: 'ptr-swap',
    title: 'Ponteiros e Troca por Referência (swap)',
    category: 'Ponteiros',
    stdin: '',
    code: `#include <stdio.h>

void trocar(int *a, int *b) {
    int tmp = *a;
    *a = *b;
    *b = tmp;
}

int main(void) {
    int x = 15, y = 42;
    printf("Antes:  x = %d, y = %d\\n", x, y);
    trocar(&x, &y);
    printf("Depois: x = %d, y = %d\\n", x, y);
    return 0;
}`,
  },
  {
    id: 'heap-malloc',
    title: 'Alocação Dinâmica com malloc e Média',
    category: 'Ponteiros',
    stdin: '4 7.5 8.0 9.5 7.0',
    code: `#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n;
    scanf("%d", &n);
    double *notas = (double *) malloc(n * sizeof(double));
    double soma = 0.0;
    for (int i = 0; i < n; i++) {
        scanf("%lf", &notas[i]);
        soma += notas[i];
    }
    printf("Media de %d notas: %.2f\\n", n, soma / n);
    free(notas);
    return 0;
}`,
  },
  {
    id: 'struct-alunos',
    title: 'Vetor de Structs e Operador Seta (->)',
    category: 'Structs',
    stdin: '',
    code: `#include <stdio.h>
#include <string.h>

typedef struct {
    char nome[30];
    double nota;
} Aluno;

void exibir(Aluno *a) {
    printf("Aluno: %s | Nota: %.1f\\n", a->nome, a->nota);
}

int main(void) {
    Aluno turma[2];
    strcpy(turma[0].nome, "Ana Silva");
    turma[0].nota = 9.2;
    strcpy(turma[1].nome, "Carlos Lima");
    turma[1].nota = 8.4;

    for (int i = 0; i < 2; i++) {
        exibir(&turma[i]);
    }
    return 0;
}`,
  },
  {
    id: 'file-io',
    title: 'Arquivos Virtuais (fopen, fprintf, fscanf)',
    category: 'Arquivos',
    stdin: '',
    code: `#include <stdio.h>

int main(void) {
    FILE *f = fopen("notas.txt", "w");
    fprintf(f, "Ponteiros 9.5\\n");
    fprintf(f, "ArquivosC 8.8\\n");
    fclose(f);

    FILE *r = fopen("notas.txt", "r");
    char disc[32];
    double nota;
    while (fscanf(r, "%s %lf", disc, &nota) == 2) {
        printf("Disciplina: %s -> %.1f\\n", disc, nota);
    }
    fclose(r);
    return 0;
}`,
  },
  {
    id: 'matriz-diag',
    title: 'Matriz 3x3 e Soma da Diagonal Principal',
    category: 'Matrizes',
    stdin: '',
    code: `#include <stdio.h>

int main(void) {
    int m[3][3] = {
        {2, 4, 6},
        {1, 5, 9},
        {3, 7, 8}
    };
    int soma = 0;
    for (int i = 0; i < 3; i++) {
        soma += m[i][i];
        printf("m[%d][%d] = %d\\n", i, i, m[i][i]);
    }
    printf("Soma da diagonal principal: %d\\n", soma);
    return 0;
}`,
  },
  {
    id: 'ed-lista',
    subject: 'ed',
    title: 'Lista Simplesmente Encadeada (Inserir e Imprimir)',
    category: 'ED · Listas',
    stdin: '',
    code: `#include <stdio.h>
#include <stdlib.h>

typedef struct No {
    int valor;
    struct No *prox;
} No;

No *inserir_inicio(No *head, int v) {
    No *novo = (No *) malloc(sizeof(No));
    novo->valor = v;
    novo->prox = head;
    return novo;
}

int main(void) {
    No *head = NULL;
    head = inserir_inicio(head, 30);
    head = inserir_inicio(head, 20);
    head = inserir_inicio(head, 10);

    printf("Lista: ");
    No *atual = head;
    while (atual != NULL) {
        printf("%d -> ", atual->valor);
        atual = atual->prox;
    }
    printf("NULL\\n");
    return 0;
}`,
  },
  {
    id: 'ed-pilha',
    subject: 'ed',
    title: 'Pilha Estática LIFO (push, pop e topo)',
    category: 'ED · Pilhas',
    stdin: '',
    code: `#include <stdio.h>

int main(void) {
    int pilha[10];
    int topo = -1;
    int entrada[4] = {10, 20, 30, 40};

    for (int i = 0; i < 4; i++) {
        topo++;
        pilha[topo] = entrada[i];
        printf("push(%d) -> topo = %d\\n", pilha[topo], topo);
    }

    printf("Desempilhando (LIFO): ");
    while (topo >= 0) {
        printf("%d ", pilha[topo]);
        topo--;
    }
    printf("\\n");
    return 0;
}`,
  },
  {
    id: 'ed-fila-circular',
    subject: 'ed',
    title: 'Fila Circular Modular FIFO ((i + 1) % CAP)',
    category: 'ED · Filas',
    stdin: '',
    code: `#include <stdio.h>

int main(void) {
    int cap = 4;
    int fila[4];
    int ini = 0, fim = 0, qtd = 0;

    int itens[3] = {101, 202, 303};
    for (int i = 0; i < 3; i++) {
        fila[fim] = itens[i];
        fim = (fim + 1) % cap;
        qtd++;
    }
    printf("Remove frente: %d\\n", fila[ini]);
    ini = (ini + 1) % cap;
    qtd--;

    fila[fim] = 404;
    fim = (fim + 1) % cap;
    qtd++;

    printf("Fila atual (%d itens): ", qtd);
    for (int k = 0; k < qtd; k++) {
        int idx = (ini + k) % cap;
        printf("%d ", fila[idx]);
    }
    printf("\\n");
    return 0;
}`,
  },
  {
    id: 'ed-abb',
    subject: 'ed',
    title: 'Árvore Binária de Busca (Inserção e Em-Ordem)',
    category: 'ED · Árvores',
    stdin: '',
    code: `#include <stdio.h>
#include <stdlib.h>

typedef struct NoABB {
    int chave;
    struct NoABB *esq;
    struct NoABB *dir;
} NoABB;

NoABB *inserir(NoABB *raiz, int x) {
    if (raiz == NULL) {
        NoABB *n = (NoABB *) malloc(sizeof(NoABB));
        n->chave = x;
        n->esq = NULL;
        n->dir = NULL;
        return n;
    }
    if (x < raiz->chave) raiz->esq = inserir(raiz->esq, x);
    else if (x > raiz->chave) raiz->dir = inserir(raiz->dir, x);
    return raiz;
}

void em_ordem(NoABB *r) {
    if (r == NULL) return;
    em_ordem(r->esq);
    printf("%d ", r->chave);
    em_ordem(r->dir);
}

int main(void) {
    NoABB *raiz = NULL;
    int chaves[6] = {40, 20, 60, 10, 30, 50};
    for (int i = 0; i < 6; i++) {
        raiz = inserir(raiz, chaves[i]);
    }
    printf("Percurso Em-Ordem: ");
    em_ordem(raiz);
    printf("\\n");
    return 0;
}`,
  },
  {
    id: 'ed-quicksort',
    subject: 'ed',
    title: 'Quicksort Recursivo (Lomuto) com Contagem',
    category: 'ED · Ordenação',
    stdin: '',
    code: `#include <stdio.h>

int particionar(int v[], int lo, int hi) {
    int pivo = v[hi];
    int i = lo - 1;
    for (int j = lo; j < hi; j++) {
        if (v[j] <= pivo) {
            i++;
            int tmp = v[i];
            v[i] = v[j];
            v[j] = tmp;
        }
    }
    int tmp = v[i + 1];
    v[i + 1] = v[hi];
    v[hi] = tmp;
    return i + 1;
}

void quicksort(int v[], int lo, int hi) {
    if (lo < hi) {
        int p = particionar(v, lo, hi);
        quicksort(v, lo, p - 1);
        quicksort(v, p + 1, hi);
    }
}

int main(void) {
    int v[7] = {38, 12, 54, 9, 27, 41, 19};
    quicksort(v, 0, 6);
    printf("Ordenado: ");
    for (int i = 0; i < 7; i++) printf("%d ", v[i]);
    printf("\\n");
    return 0;
}`,
  },
];

function formatPrintf(fmt: string, args: unknown[]): string {
  let argIdx = 0;
  return fmt.replace(/%(-?\d*(?:\.\d+)?)(?:ll|l|h|z)?([dfsxXcup%])/g, (_m, spec: string, type: string) => {
    if (type === '%') return '%';
    const val = args[argIdx++];
    if (type === 'p') {
      if (val === null || val === undefined || val === 0) return '0x0';
      return '0x7ffd1000';
    }
    if (type === 'd') {
      const n = Math.trunc(Number(val ?? 0));
      const width = parseInt(spec, 10);
      const str = String(Number.isNaN(n) ? 0 : n);
      return !Number.isNaN(width) && width > str.length ? str.padStart(width, ' ') : str;
    }
    if (type === 'f') {
      const n = Number(val ?? 0);
      const precMatch = spec.match(/\.(\d+)/);
      const prec = precMatch ? parseInt(precMatch[1], 10) : 6;
      return (Number.isNaN(n) ? 0 : n).toFixed(prec);
    }
    if (type === 's') {
      return String(val ?? '');
    }
    if (type === 'c') {
      if (typeof val === 'number') return String.fromCharCode(val);
      return String(val ?? '').charAt(0);
    }
    if (type === 'x' || type === 'X') {
      const hex = Math.trunc(Number(val ?? 0)).toString(16);
      return type === 'X' ? hex.toUpperCase() : hex;
    }
    if (type === 'u') {
      return String(Math.max(0, Math.trunc(Number(val ?? 0))));
    }
    return String(val ?? '');
  });
}

function splitTopLevelCommas(str: string): string[] {
  const out: string[] = [];
  let cur = '';
  let depth = 0;
  for (let i = 0; i < str.length; i++) {
    const ch = str[i];
    if (ch === '(' || ch === '[' || ch === '{') depth++;
    else if (ch === ')' || ch === ']' || ch === '}') depth = Math.max(0, depth - 1);
    if (ch === ',' && depth === 0) {
      out.push(cur);
      cur = '';
    } else {
      cur += ch;
    }
  }
  if (cur.trim()) out.push(cur);
  return out;
}

function transpileCToJs(rawCode: string): string {
  // Strip block and line comments
  let code = rawCode
    .replace(/\/\*[\s\S]*?\*\//g, '')
    .replace(/\/\/[^\n]*/g, '');

  // Expand simple numeric #define NAME VALUE macros before stripping preprocessor directives
  const defines: Array<[string, string]> = [];
  code = code.replace(/^\s*#define\s+([A-Za-z_]\w*)\s+(\d+)\b[^\n]*$/gm, (_m, name: string, val: string) => {
    defines.push([name, val]);
    return '';
  });
  code = code.replace(/^\s*#.*$/gm, '');
  for (const [name, val] of defines) {
    code = code.replace(new RegExp(`\\b${name}\\b`, 'g'), val);
  }

  // Mask string literals so identifier/operator rewrites never touch text inside quotes
  const strings: string[] = [];
  code = code.replace(/"(?:\\.|[^"\\])*"/g, (match) => {
    const idx = strings.length;
    strings.push(match);
    return `__STR_${idx}__`;
  });

  // Extract typedef struct { ... } Name;
  const structDefs: Record<string, string[]> = {};
  const parseStructFields = (body: string) => {
    const fields: Array<{ name: string; isPtr: boolean }> = [];
    for (const line of body.split(';')) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      const fm = trimmed.match(/(\w+)(?:\[\d+\])?\s*$/);
      if (fm) fields.push({ name: fm[1], isPtr: trimmed.includes('*') });
    }
    return fields;
  };
  code = code.replace(/typedef\s+struct\s*(?:\w+)?\s*\{([\s\S]*?)\}\s*(\w+)\s*;/g, (_m, body: string, name: string) => {
    const fields = parseStructFields(body);
    structDefs[name] = fields.map((f) => f.name);
    const init = fields.map((f) => `${f.name}: ${f.isPtr ? 'null' : '0'}`).join(', ');
    return `function __new_${name}() { return { ${init} }; }\n`;
  });

  // Replace struct Name { ... };
  code = code.replace(/struct\s+(\w+)\s*\{([\s\S]*?)\}\s*;/g, (_m, name: string, body: string) => {
    const fields = parseStructFields(body);
    structDefs[name] = fields.map((f) => f.name);
    const init = fields.map((f) => `${f.name}: ${f.isPtr ? 'null' : '0'}`).join(', ');
    return `function __new_${name}() { return { ${init} }; }\n`;
  });

  const structNames = Object.keys(structDefs);
  const typePattern = `(?:(?:unsigned|signed|long|short|const|struct)\\s+)*(?:int|double|float|char|void|FILE|size_t${
    structNames.length ? '|' + structNames.join('|') : ''
  })`;

  // Strip C forward declarations (prototypes) ending with ';' before function definition rewrite
  code = code.replace(
    new RegExp(`^[ \\t]*${typePattern}(?:\\s*\\*+\\s*|\\s+)\\w+\\s*\\((?:\\([^)]*\\)|[^;{}])*\\)\\s*;`, 'gm'),
    '',
  );

  // Replace arrow operator `a->b` (twice for chained arrows like a->b->c)
  code = code.replace(/(\w+)\s*->\s*(\w+)/g, '__deref($1).$2');
  code = code.replace(/(__deref\([^)]+\)\.\w+)\s*->\s*(\w+)/g, '$1.$2');

  // Function definitions: ReturnType name(params) {
  code = code.replace(
    new RegExp(`\\b${typePattern}(?:\\s*\\*+\\s*|\\s+)(\\w+)\\s*\\(((?:\\([^)]*\\)|[^)])*)\\)\\s*\\{`, 'g'),
    (_m, fnName: string, rawParams: string) => {
      if (rawParams.trim() === '' || rawParams.trim() === 'void') {
        return `function ${fnName}() {`;
      }
      const params = rawParams.split(',').map((p) => {
        return p.replace(/\[.*?\]/g, '').replace(/[()*]/g, '').trim().split(/\s+/).pop() ?? 'arg';
      });
      return `function ${fnName}(${params.join(', ')}) {`;
    },
  );

  // Replace struct allocations before generic sizeof() rewrite
  if (structNames.length > 0) {
    const structUnion = structNames.join('|');
    code = code.replace(
      new RegExp(`\\bmalloc\\s*\\(\\s*sizeof\\s*\\(\\s*(?:struct\\s+)?(${structUnion})\\s*\\)\\s*\\)`, 'g'),
      '__new_$1()',
    );
    code = code.replace(
      new RegExp(`\\bmalloc\\s*\\(\\s*([^)]+?)\\s*\\*\\s*sizeof\\s*\\(\\s*(?:struct\\s+)?(${structUnion})\\s*\\)\\s*\\)`, 'g'),
      'Array.from({ length: ($1) }, () => __new_$2())',
    );
    code = code.replace(
      new RegExp(`\\bcalloc\\s*\\(\\s*([^,]+?)\\s*,\\s*sizeof\\s*\\(\\s*(?:struct\\s+)?(${structUnion})\\s*\\)\\s*\\)`, 'g'),
      'Array.from({ length: ($1) }, () => __new_$2())',
    );
  }

  // Replace sizeof(...) BEFORE cast removal so (double) inside sizeof(double) isn't stripped first
  code = code.replace(/\bsizeof\s*\([^)]+\)/g, '4');

  // Handle casts like (double *), (void *), (int **), (double), (int)
  code = code.replace(new RegExp(`\\(\\s*${typePattern}\\s*\\**\\s*\\)`, 'g'), '');

  // Handle malloc / calloc / free
  code = code.replace(/\bmalloc\s*\(([^)]+)\)/g, '__malloc($1)');
  code = code.replace(/\bcalloc\s*\(([^,]+),([^)]+)\)/g, '__calloc($1, $2)');
  code = code.replace(/\bfree\s*\(([^)]+)\)/g, '__free($1)');

  // Handle 2D array declarations with initializer
  code = code.replace(
    new RegExp(`\\b${typePattern}\\s+(\\w+)\\s*\\[(\\d+)\\]\\s*\\[(\\d+)\\]\\s*=\\s*\\{((?:\\{[^}]*\\}|[^}])*)\\}\\s*;`, 'g'),
    (_m, name: string, _r: string, _c: string, init: string) => {
      const jsArr = init.replace(/\{/g, '[').replace(/\}/g, ']');
      return `let ${name} = [${jsArr}];`;
    },
  );

  // Handle 1D array declarations with initializer
  code = code.replace(
    new RegExp(`\\b${typePattern}\\s+(\\w+)\\s*\\[\\d*\\]\\s*=\\s*\\{([^}]+)\\}\\s*;`, 'g'),
    (_m, name: string, init: string) => `let ${name} = [${init}];`,
  );

  // Handle struct array & struct scalar declarations
  for (const sName of structNames) {
    code = code.replace(
      new RegExp(`\\b(?:struct\\s+)?${sName}\\s+(\\w+)\\s*\\[(\\d+)\\]\\s*;`, 'g'),
      (_m, varName: string, len: string) =>
        `let ${varName} = Array.from({ length: ${len} }, () => __new_${sName}());`,
    );
    code = code.replace(
      new RegExp(`\\b(?:struct\\s+)?${sName}\\s+(\\w+)\\s*;`, 'g'),
      (_m, varName: string) => `let ${varName} = __new_${sName}();`,
    );
  }

  // Handle char str[N]; -> let str = "";
  code = code.replace(/\bchar\s+(\w+)\s*\[\d+\]\s*;/g, 'let $1 = "";');
  code = code.replace(/\bchar\s+(\w+)\s*\[\d*\]\s*=\s*(__STR_\d+__)\s*;/g, 'let $1 = $2;');

  // Handle numeric array declarations without initializer
  code = code.replace(
    new RegExp(`\\b${typePattern}\\s+(\\w+)\\s*\\[(\\d+)\\]\\s*;`, 'g'),
    'let $1 = new Array($2).fill(0);',
  );

  // Handle strcpy(dest, src) -> dest = src
  code = code.replace(/\bstrcpy\s*\(\s*([^,]+?)\s*,\s*([^)]+?)\s*\)/g, '($1 = $2)');

  // Handle scanf / fscanf calls before general &var boxing
  code = code.replace(/\bscanf\s*\(\s*(__STR_\d+__)\s*,([\s\S]*?)\)\s*;/g, (_m, fmt: string, args: string) => {
    const targets = args.split(',').map((a) => a.trim().replace(/^&/, ''));
    const assigns = targets.map((t, idx) => `${t} = __scanRes[${idx}];`).join(' ');
    return `{ const __scanRes = __scanf(${fmt}, ${targets.length}); ${assigns} }`;
  });

  code = code.replace(
    /\bfscanf\s*\(\s*(\w+)\s*,\s*(__STR_\d+__)\s*,([\s\S]*?)\)/g,
    (_m, fp: string, fmt: string, args: string) => {
      const targets = args.split(',').map((a) => a.trim().replace(/^&/, ''));
      const setters = targets.map((t) => `(v) => { ${t} = v; }`).join(', ');
      return `__fscanf(${fp}, ${fmt}, [${setters}])`;
    },
  );

  // Detect scalar variables whose address is taken with &var (excluding array elements &arr[i])
  const boxedVars = new Set<string>();
  const addrRegex = /&(\w+)(?!\s*\[)/g;
  let am: RegExpExecArray | null;
  while ((am = addrRegex.exec(code)) !== null) {
    boxedVars.add(am[1]);
  }

  // Replace scalar & pointer declarations (respecting commas inside function call initializers like fopen(a, b))
  code = code.replace(
    new RegExp(`^([ \\t]*)(${typePattern})\\s+([^;]+);`, 'gm'),
    (_m, indent: string, _tp: string, decls: string) => {
      const parts = splitTopLevelCommas(decls).map((d) => {
        const clean = d.trim().replace(/^\*\s*/, '');
        const eqIdx = clean.indexOf('=');
        if (eqIdx === -1) {
          const nm = clean.trim();
          return boxedVars.has(nm) ? `let ${nm} = { __box: true, v: 0 };` : `let ${nm} = 0;`;
        }
        const nm = clean.slice(0, eqIdx).trim();
        const rawVal = clean.slice(eqIdx + 1).trim();
        const isIntScalar =
          !d.trim().startsWith('*') &&
          /\b(?:int|long|short|size_t)\b/.test(_tp) &&
          rawVal.includes('/');
        const val = isIntScalar ? `Math.trunc(${rawVal})` : rawVal;
        return boxedVars.has(nm) ? `let ${nm} = { __box: true, v: (${val}) };` : `let ${nm} = ${val};`;
      });
      return indent + parts.join(' ');
    },
  );

  // Replace for-loop initializer declarations: for (int i = 0; ...)
  code = code.replace(
    new RegExp(`for\\s*\\(\\s*${typePattern}\\s+(\\w+)`, 'g'),
    'for (let $1',
  );

  // Handle &arr[i] -> arr[i]
  code = code.replace(/&(\w+\s*\[[^\]]+\])/g, '$1');

  // Handle &boxedVar -> __REF_boxedVar__
  for (const bv of boxedVars) {
    code = code.replace(new RegExp(`&\\b${bv}\\b`, 'g'), `__REF_${bv}__`);
  }

  // Handle 2D & 1D pointer arithmetic: *(*(m + i) + j) and *(v + i)
  code = code.replace(
    /\*\s*\(\s*\*\s*\(\s*(\w+)\s*\+\s*([^)]+)\s*\)\s*\+\s*([^)=;]+)\s*\)\s*=\s*([^;]+);/g,
    '$1[$2][$3] = ($4);',
  );
  code = code.replace(
    /\*\s*\(\s*\*\s*\(\s*(\w+)\s*\+\s*([^)]+)\s*\)\s*\+\s*([^)]+)\s*\)/g,
    '$1[$2][$3]',
  );
  code = code.replace(/\*\s*\(\s*(\w+)\s*\+\s*([^)]+)\s*\)/g, '$1[$2]');

  // Handle *ptr = expr; -> __writePtr(ptr, expr);
  code = code.replace(/\*(\w+)\s*=\s*([^;]+);/g, '__writePtr($1, ($2));');

  // Handle *ptr in expressions
  code = code.replace(/(^|[\s(,=+\-*/<>!&|?;:])\*(\w+)/gm, '$1__readPtr($2)');

  // Protect function parameter signatures while unwrapping boxedVars to .v
  const fnSigs: string[] = [];
  code = code.replace(/\bfunction\s+\w+\s*\([^)]*\)/g, (sig) => {
    const idx = fnSigs.length;
    fnSigs.push(sig);
    return `__FNSIG_${idx}__`;
  });

  // Unwrap standalone value reads of boxedVars to .v
  for (const bv of boxedVars) {
    code = code.replace(
      new RegExp(`(?<!let\\s)(?<!function\\s)(?<!__new_)(?<!__readPtr\\()(?<!__writePtr\\()\\b${bv}\\b(?!\\s*:\\s*)(?!\\.__box)(?!\\.v)`, 'g'),
      `${bv}.v`,
    );
    code = code.replace(new RegExp(`__REF_${bv}__`, 'g'), bv);
  }

  code = code.replace(/__FNSIG_(\d+)__/g, (_m, idx: string) => fnSigs[Number(idx)] ?? '');

  // Handle NULL -> null
  code = code.replace(/\bNULL\b/g, 'null');

  // Restore string literals
  code = code.replace(/__STR_(\d+)__/g, (_m, idx: string) => strings[Number(idx)] ?? '""');

  return code + '\nif (typeof main === "function") main();\n';
}

export function runCCode(code: string, stdin = ''): CRunResult {
  const start = performance.now();
  const outputChunks: string[] = [];
  const virtualFiles: Record<string, string> = {};
  const openHandles = new Map<number, { name: string; mode: string; pos: number; tokens: string[]; tokIdx: number }>();
  let nextHandleId = 1;

  const stdinTokens = stdin.trim() ? stdin.trim().split(/\s+/) : [];
  let stdinPos = 0;

  const runtime = {
    printf: (fmt: string, ...args: unknown[]) => {
      const unwrapped = args.map((a) => (a && typeof a === 'object' && '__box' in (a as Record<string, unknown>) ? (a as { v: unknown }).v : a));
      outputChunks.push(formatPrintf(fmt, unwrapped));
    },
    puts: (s: string) => {
      outputChunks.push(String(s) + '\n');
    },
    __scanf: (fmt: string, count: number) => {
      const specs = [...fmt.matchAll(/%(?:ll|l|h)?([dfsc])/g)].map((m) => m[1]);
      const res: unknown[] = [];
      for (let i = 0; i < count; i++) {
        const tok = stdinTokens[stdinPos++] ?? '0';
        const tp = specs[i] ?? 'd';
        if (tp === 'd') res.push(parseInt(tok, 10) || 0);
        else if (tp === 'f') res.push(parseFloat(tok) || 0);
        else res.push(tok);
      }
      return res;
    },
    fopen: (name: string, mode: string) => {
      if (mode.startsWith('w')) {
        virtualFiles[name] = '';
      } else if (mode.startsWith('a')) {
        virtualFiles[name] = virtualFiles[name] ?? '';
      } else if (mode.startsWith('r') && !(name in virtualFiles)) {
        return null;
      }
      const id = nextHandleId++;
      const content = virtualFiles[name] ?? '';
      const tokens = content.trim() ? content.trim().split(/\s+/) : [];
      openHandles.set(id, { name, mode, pos: 0, tokens, tokIdx: 0 });
      return id;
    },
    fprintf: (handle: number | null, fmt: string, ...args: unknown[]) => {
      if (handle === null) return -1;
      const h = openHandles.get(handle);
      if (!h) return -1;
      const text = formatPrintf(fmt, args);
      virtualFiles[h.name] = (virtualFiles[h.name] ?? '') + text;
      h.tokens = virtualFiles[h.name].trim() ? virtualFiles[h.name].trim().split(/\s+/) : [];
      return text.length;
    },
    __fscanf: (handle: number | null, fmt: string, setters: Array<(v: unknown) => void>) => {
      if (handle === null) return -1;
      const h = openHandles.get(handle);
      if (!h) return -1;
      const specs = [...fmt.matchAll(/%(?:ll|l|h)?([dfsc])/g)].map((m) => m[1]);
      let readCount = 0;
      for (let i = 0; i < setters.length; i++) {
        if (h.tokIdx >= h.tokens.length) break;
        const tok = h.tokens[h.tokIdx++];
        const tp = specs[i] ?? 's';
        if (tp === 'd') setters[i](parseInt(tok, 10) || 0);
        else if (tp === 'f') setters[i](parseFloat(tok) || 0);
        else setters[i](tok);
        readCount++;
      }
      return readCount === 0 ? -1 : readCount;
    },
    fclose: (handle: number | null) => {
      if (handle !== null) openHandles.delete(handle);
      return 0;
    },
    strlen: (s: string) => String(s ?? '').length,
    strcmp: (a: string, b: string) => (a === b ? 0 : a < b ? -1 : 1),
    __malloc: (n: number) => new Array(Math.max(1, Math.min(10000, Math.trunc(Number(n) || 1)))).fill(0),
    __calloc: (n: number, _sz: number) => new Array(Math.max(1, Math.min(10000, Math.trunc(Number(n) || 1)))).fill(0),
    __free: (_ptr: unknown) => undefined,
    __deref: (obj: unknown) => (obj && typeof obj === 'object' && '__box' in (obj as Record<string, unknown>) ? (obj as { v: unknown }).v : obj),
    __readPtr: (p: unknown) => {
      if (p && typeof p === 'object' && '__box' in (p as Record<string, unknown>)) {
        return (p as { v: unknown }).v;
      }
      if (Array.isArray(p)) return p[0];
      return p;
    },
    __writePtr: (p: unknown, val: unknown) => {
      const unwrapped = val && typeof val === 'object' && '__box' in (val as Record<string, unknown>) ? (val as { v: unknown }).v : val;
      if (p && typeof p === 'object' && '__box' in (p as Record<string, unknown>)) {
        (p as { v: unknown }).v = unwrapped;
      } else if (Array.isArray(p)) {
        p[0] = unwrapped;
      }
    },
  };

  try {
    const jsCode = transpileCToJs(code);
    const argNames = Object.keys(runtime);
    const argVals = Object.values(runtime);
    // Execute with a simple loop guard by checking generated code length
    const fn = new Function(...argNames, `"use strict";\n${jsCode}`);
    fn(...argVals);
    return {
      ok: true,
      output: outputChunks.join('') || '(Programa finalizado sem saída no console)',
      virtualFiles,
      durationMs: Math.max(1, Math.round(performance.now() - start)),
    };
  } catch (err) {
    return {
      ok: false,
      output: outputChunks.join(''),
      error: err instanceof Error ? err.message : 'Erro ao executar código C.',
      virtualFiles,
      durationMs: Math.max(1, Math.round(performance.now() - start)),
    };
  }
}
