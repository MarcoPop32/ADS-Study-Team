export interface JavaRunResult {
  ok: boolean;
  output: string;
  error?: string;
  durationMs: number;
}

export interface JavaPreset {
  id: string;
  title: string;
  category: string;
  stdin: string;
  code: string;
}

export const JAVA_PLAYGROUND_PRESETS: JavaPreset[] = [
  {
    id: 'poo-classes-heap',
    title: 'Classes, Heap e Aliasing de Referências',
    category: 'Classes & Heap',
    stdin: '',
    code: `class Conta {
    String titular;
    double saldo;

    Conta(String titular, double saldo) {
        this.titular = titular;
        this.saldo = saldo;
    }

    void depositar(double valor) {
        this.saldo += valor;
    }
}

public class Main {
    public static void main(String[] args) {
        Conta c1 = new Conta("Ana", 500.0);
        Conta c2 = c1; // aliasing: c2 aponta para o mesmo objeto na Heap
        c2.depositar(250.0);

        System.out.printf("Titular: %s | c1.saldo = %.2f | mesmo objeto? %b%n",
            c1.titular, c1.saldo, (c1 == c2));
    }
}`,
  },
  {
    id: 'poo-encapsulamento',
    title: 'Encapsulamento, private e Invariante',
    category: 'Encapsulamento',
    stdin: '',
    code: `class Produto {
    private String nome;
    private double preco;
    private int estoque;

    public Produto(String nome, double preco, int estoque) {
        this.nome = nome;
        setPreco(preco);
        this.estoque = estoque;
    }

    public void setPreco(double preco) {
        if (preco <= 0) {
            throw new IllegalArgumentException("Preco deve ser positivo");
        }
        this.preco = preco;
    }

    public boolean baixarEstoque(int qtd) {
        if (qtd <= 0 || qtd > this.estoque) return false;
        this.estoque -= qtd;
        return true;
    }

    public String resumo() {
        return String.format("%s: R$ %.2f (qtd=%d)", nome, preco, estoque);
    }
}

public class Main {
    public static void main(String[] args) {
        Produto p = new Produto("Teclado", 250.0, 5);
        System.out.println("Baixa 3: " + p.baixarEstoque(3));
        System.out.println("Baixa 4: " + p.baixarEstoque(4));
        System.out.println(p.resumo());
    }
}`,
  },
  {
    id: 'poo-heranca-poli',
    title: 'Herança, abstract, @Override e Polimorfismo',
    category: 'Herança & Poli.',
    stdin: '',
    code: `import java.util.ArrayList;

abstract class Funcionario {
    protected String nome;
    protected double salarioBase;

    public Funcionario(String nome, double salarioBase) {
        this.nome = nome;
        this.salarioBase = salarioBase;
    }

    public abstract double calcularBonus();

    public void exibir() {
        System.out.printf("%s -> Bonus: R$ %.2f%n", nome, calcularBonus());
    }
}

class Gerente extends Funcionario {
    public Gerente(String nome, double salarioBase) {
        super(nome, salarioBase);
    }

    @Override
    public double calcularBonus() {
        return salarioBase * 0.25;
    }
}

class Dev extends Funcionario {
    public Dev(String nome, double salarioBase) {
        super(nome, salarioBase);
    }

    @Override
    public double calcularBonus() {
        return salarioBase * 0.15;
    }
}

public class Main {
    public static void main(String[] args) {
        ArrayList<Funcionario> equipe = new ArrayList<>();
        equipe.add(new Gerente("Carla", 8000.0));
        equipe.add(new Dev("Lucas", 5000.0));

        for (Funcionario f : equipe) {
            f.exibir();
        }
    }
}`,
  },
  {
    id: 'poo-interface-excecao',
    title: 'Interface + try/catch + Scanner',
    category: 'Interfaces & Exc.',
    stdin: '1000 350 900',
    code: `import java.util.Scanner;

interface Tributavel {
    double calcularTaxa();
}

class ContaCorrente implements Tributavel {
    private double saldo;

    public ContaCorrente(double saldo) {
        this.saldo = saldo;
    }

    public void sacar(double valor) {
        if (valor <= 0 || valor > saldo) {
            throw new IllegalStateException("Saldo insuficiente para saque de " + valor);
        }
        saldo -= valor;
    }

    @Override
    public double calcularTaxa() {
        return saldo * 0.01;
    }

    public double getSaldo() {
        return saldo;
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double inicial = sc.nextDouble();
        double s1 = sc.nextDouble();
        double s2 = sc.nextDouble();

        ContaCorrente cc = new ContaCorrente(inicial);
        cc.sacar(s1);
        System.out.printf("Apos 1o saque: %.2f%n", cc.getSaldo());

        try {
            cc.sacar(s2);
        } catch (IllegalStateException e) {
            System.out.println("Excecao capturada: " + e.getMessage());
        }
        System.out.printf("Taxa final: %.2f%n", cc.calcularTaxa());
    }
}`,
  },
  {
    id: 'poo-hashmap',
    title: 'HashMap + Contagem de Frequências',
    category: 'Coleções',
    stdin: '',
    code: `import java.util.HashMap;

public class Main {
    public static void main(String[] args) {
        String[] disciplinas = {"ATP", "ED", "POO", "ED", "MPIBD", "ED", "POO"};
        HashMap<String, Integer> contagem = new HashMap<>();

        for (String d : disciplinas) {
            int atual = contagem.getOrDefault(d, 0);
            contagem.put(d, atual + 1);
        }

        System.out.println("ED: " + contagem.get("ED"));
        System.out.println("POO: " + contagem.get("POO"));
        System.out.println("Total chaves: " + contagem.size());
    }
}`,
  },
  {
    id: 'poo-strategy-projeto',
    title: 'Padrão Strategy (Desacoplamento SOLID)',
    category: 'Projeto & SOLID',
    stdin: '200',
    code: `import java.util.Scanner;

interface DescontoStrategy {
    double aplicar(double valor);
}

class SemDesconto implements DescontoStrategy {
    @Override
    public double aplicar(double valor) {
        return valor;
    }
}

class DescontoPix implements DescontoStrategy {
    @Override
    public double aplicar(double valor) {
        return valor * 0.90;
    }
}

class Checkout {
    private DescontoStrategy strategy;

    public Checkout(DescontoStrategy strategy) {
        this.strategy = strategy;
    }

    public void setStrategy(DescontoStrategy strategy) {
        this.strategy = strategy;
    }

    public double finalizar(double total) {
        return strategy.aplicar(total);
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double valor = sc.nextDouble();
        Checkout caixa = new Checkout(new SemDesconto());
        System.out.printf("Normal: %.2f%n", caixa.finalizar(valor));
        caixa.setStrategy(new DescontoPix());
        System.out.printf("PIX (-10%%): %.2f%n", caixa.finalizar(valor));
    }
}`,
  },
];

function formatJavaPrintf(fmt: string, args: unknown[]): string {
  let idx = 0;
  return fmt.replace(/%(-?\d*(?:\.\d+)?)([dfsxcb%n])/g, (_m, spec: string, type: string) => {
    if (type === '%') return '%';
    if (type === 'n') return '\n';
    const val = args[idx++];
    if (type === 'd') {
      const n = Math.trunc(Number(val ?? 0));
      const w = parseInt(spec, 10);
      const s = String(Number.isNaN(n) ? 0 : n);
      return !Number.isNaN(w) && w > s.length ? s.padStart(w, ' ') : s;
    }
    if (type === 'f') {
      const n = Number(val ?? 0);
      const pm = spec.match(/\.(\d+)/);
      const p = pm ? parseInt(pm[1], 10) : 6;
      return (Number.isNaN(n) ? 0 : n).toFixed(p);
    }
    if (type === 'b') return Boolean(val) ? 'true' : 'false';
    if (type === 's') return val === null || val === undefined ? 'null' : String(val);
    if (type === 'c') return String(val ?? '').charAt(0);
    return String(val ?? '');
  });
}

function findMatching(src: string, openIdx: number, openChar = '{', closeChar = '}'): number {
  let depth = 0;
  for (let i = openIdx; i < src.length; i++) {
    if (src[i] === openChar) depth++;
    else if (src[i] === closeChar) {
      depth--;
      if (depth === 0) return i;
    }
  }
  return -1;
}

function splitTopLevelParams(raw: string): string[] {
  const out: string[] = [];
  let cur = '';
  let angle = 0;
  let paren = 0;
  for (let i = 0; i < raw.length; i++) {
    const ch = raw[i];
    if (ch === '<') angle++;
    else if (ch === '>') angle = Math.max(0, angle - 1);
    else if (ch === '(') paren++;
    else if (ch === ')') paren = Math.max(0, paren - 1);
    if (ch === ',' && angle === 0 && paren === 0) {
      if (cur.trim()) out.push(cur.trim());
      cur = '';
    } else {
      cur += ch;
    }
  }
  if (cur.trim()) out.push(cur.trim());
  return out;
}

function stripGenerics(s: string): string {
  let res = s;
  while (/<[^<>]*>/.test(res)) {
    res = res.replace(/<[^<>]*>/g, '');
  }
  return res;
}

function rewriteMethodToHelper(
  code: string,
  methodName: string,
  helperName: string,
  zeroArg = true,
): string {
  const re = zeroArg
    ? new RegExp(`\\.${methodName}\\s*\\(\\s*\\)`)
    : new RegExp(`\\.${methodName}\\s*\\(`);
  let out = code;
  let offset = 0;
  while (true) {
    const slice = out.slice(offset);
    const m = re.exec(slice);
    if (!m) break;
    const dotIdx = offset + m.index;
    const callEnd = dotIdx + m[0].length;
    let p = dotIdx - 1;
    while (p >= 0 && /\s/.test(out[p])) p--;
    let startExpr = -1;
    while (p >= 0) {
      if (out[p] === ')' || out[p] === ']') {
        const closeCh = out[p];
        const openCh = closeCh === ')' ? '(' : '[';
        let depth = 0;
        while (p >= 0) {
          if (out[p] === closeCh) depth++;
          else if (out[p] === openCh) {
            depth--;
            if (depth === 0) {
              p--;
              break;
            }
          }
          p--;
        }
        while (p >= 0 && /\s/.test(out[p])) p--;
        continue;
      }
      if (/[A-Za-z0-9_$]/.test(out[p])) {
        while (p >= 0 && /[A-Za-z0-9_$]/.test(out[p])) p--;
        startExpr = p + 1;
        let q = p;
        while (q >= 0 && /\s/.test(out[q])) q--;
        if (q >= 0 && out[q] === '.' && !(q > 0 && out[q - 1] === '.')) {
          p = q - 1;
          while (p >= 0 && /\s/.test(out[p])) p--;
          continue;
        }
        break;
      }
      break;
    }
    const expr = startExpr >= 0 && startExpr < dotIdx ? out.slice(startExpr, dotIdx).trim() : '';
    if (expr && expr !== 'super' && expr !== 'Objects') {
      const replacement = zeroArg ? `${helperName}(${expr})` : `${helperName}(${expr}, `;
      out = out.slice(0, startExpr) + replacement + out.slice(callEnd);
      offset = startExpr + replacement.length;
    } else {
      offset = callEnd;
    }
  }
  return out;
}

function transformJavaLambdas(code: string): string {
  let res = code;
  let searchFrom = 0;
  while (true) {
    const arrowIdx = res.indexOf('->', searchFrom);
    if (arrowIdx === -1) break;
    let lhsEnd = arrowIdx - 1;
    while (lhsEnd >= 0 && /\s/.test(res[lhsEnd])) lhsEnd--;
    let lhsStart = -1;
    let paramsList: string[] = [];

    if (lhsEnd >= 0 && res[lhsEnd] === ')') {
      let depth = 0;
      let p = lhsEnd;
      while (p >= 0) {
        if (res[p] === ')') depth++;
        else if (res[p] === '(') {
          depth--;
          if (depth === 0) {
            lhsStart = p;
            break;
          }
        }
        p--;
      }
      if (lhsStart !== -1) {
        paramsList = extractParamNames(res.slice(lhsStart + 1, lhsEnd));
      }
    } else if (lhsEnd >= 0 && /[A-Za-z0-9_$]/.test(res[lhsEnd])) {
      let p = lhsEnd;
      while (p >= 0 && /[A-Za-z0-9_$]/.test(res[p])) p--;
      lhsStart = p + 1;
      paramsList = [res.slice(lhsStart, lhsEnd + 1)];
    }

    if (lhsStart === -1) {
      searchFrom = arrowIdx + 2;
      continue;
    }

    let rhsStart = arrowIdx + 2;
    while (rhsStart < res.length && /\s/.test(res[rhsStart])) rhsStart++;
    let rhsEnd = -1;
    let bodyOut = '';

    if (res[rhsStart] === '{') {
      rhsEnd = findMatching(res, rhsStart, '{', '}');
      if (rhsEnd === -1) {
        searchFrom = arrowIdx + 2;
        continue;
      }
      const inner = transformJavaLambdas(res.slice(rhsStart + 1, rhsEnd));
      bodyOut = `{${inner}}`;
      rhsEnd += 1;
    } else {
      let p = 0;
      let b = 0;
      let c = 0;
      let j = rhsStart;
      while (j < res.length) {
        const ch = res[j];
        if (ch === '(') p++;
        else if (ch === ')') {
          if (p === 0) break;
          p--;
        } else if (ch === '[') b++;
        else if (ch === ']') {
          if (b === 0) break;
          b--;
        } else if (ch === '{') c++;
        else if (ch === '}') {
          if (c === 0) break;
          c--;
        } else if ((ch === ',' || ch === ';') && p === 0 && b === 0 && c === 0) {
          break;
        }
        j++;
      }
      rhsEnd = j;
      bodyOut = transformJavaLambdas(res.slice(rhsStart, rhsEnd).trim());
    }

    const wrapped = `__javaLambda((${paramsList.join(', ')}) => ${bodyOut})`;
    res = res.slice(0, lhsStart) + wrapped + res.slice(rhsEnd);
    searchFrom = lhsStart + wrapped.length;
  }
  return res;
}

function extractParamNames(rawParams: string): string[] {
  const trimmed = rawParams.trim();
  if (!trimmed) return [];
  return splitTopLevelParams(trimmed).map((p) => {
    const clean = stripGenerics(p).replace(/\.\.\./g, '').replace(/\[\s*\]/g, '').trim();
    const parts = clean.split(/\s+/);
    return parts[parts.length - 1] ?? 'arg';
  });
}

function defaultForJavaType(tp: string): string {
  const t = tp.trim();
  if (t === 'boolean') return 'false';
  if (/^(int|long|short|byte|double|float)$/.test(t)) return '0';
  return 'null';
}

const JAVA_TYPE_RE =
  '(?:byte|short|int|long|float|double|boolean|char|void|String|Object|Integer|Double|Boolean|Scanner|Exception|RuntimeException|IllegalArgumentException|IllegalStateException|ArrayList|LinkedList|HashMap|TreeMap|HashSet|TreeSet|List|Map|Set|Queue|[A-Z][A-Za-z0-9_]*)';

function transformBodyStatements(body: string): string {
  let code = body;

  // Strip @Override and generic annotations inside code
  code = code.replace(/@\w+(?:\([^)]*\))?\s*/g, '');

  // Enhanced for-each: for (Type item : col)
  code = code.replace(
    new RegExp(`\\bfor\\s*\\(\\s*(?:final\\s+)?${JAVA_TYPE_RE}(?:\\s*<[^>]+>)?(?:\\s*\\[\\])*\\s+(\\w+)\\s*:\\s*([^)]+)\\)`, 'g'),
    'for (const $1 of $2)',
  );

  // try/catch rewriting: catch (SomeException e) -> catch (e)
  // Support consecutive catch clauses cleanly
  code = code.replace(
    /\bcatch\s*\(\s*([A-Za-z_]\w*(?:\s*\|\s*[A-Za-z_]\w*)*)\s+(\w+)\s*\)/g,
    'catch ($2)',
  );

  // Collections & Scanner instantiations: new ArrayList<Foo>(...) -> new __JavaList(...)
  code = code.replace(/\bnew\s+(?:ArrayList|LinkedList)\s*(?:<(?:[^<>]|<[^<>]*>)*>)?\s*\(/g, 'new __JavaList(');
  code = code.replace(/\bnew\s+(?:HashMap|TreeMap)\s*(?:<(?:[^<>]|<[^<>]*>)*>)?\s*\(/g, 'new __JavaMap(');
  code = code.replace(/\bnew\s+(?:HashSet|TreeSet)\s*(?:<(?:[^<>]|<[^<>]*>)*>)?\s*\(/g, 'new __JavaSet(');
  code = code.replace(/\bnew\s+Scanner\s*\(\s*System\.in\s*\)/g, 'new __JavaScanner(__stdinTokens)');

  // Generic class instantiation with diamond: new Box<String>(...) -> new Box(...)
  code = code.replace(/\bnew\s+([A-Z]\w*)\s*<(?:[^<>]|<[^<>]*>)*>\s*\(/g, 'new $1(');

  // Array creation literals and sized arrays
  code = code.replace(
    new RegExp(`\\bnew\\s+${JAVA_TYPE_RE}\\s*\\[\\s*\\]\\s*\\{([^}]*)\\}`, 'g'),
    '[$1]',
  );
  code = code.replace(
    /\bnew\s+(?:byte|short|int|long|float|double)\s*\[\s*([^\]]+)\s*\]\s*\[\s*([^\]]+)\s*\]/g,
    'Array.from({ length: ($1) }, () => new Array($2).fill(0))',
  );
  code = code.replace(
    /\bnew\s+(?:byte|short|int|long|float|double)\s*\[\s*([^\]]+)\s*\]/g,
    'new Array($1).fill(0)',
  );
  code = code.replace(
    /\bnew\s+boolean\s*\[\s*([^\]]+)\s*\]/g,
    'new Array($1).fill(false)',
  );
  code = code.replace(
    new RegExp(`\\bnew\\s+${JAVA_TYPE_RE}\\s*\\[\\s*([^\\]]+)\\s*\\]`, 'g'),
    'new Array($1).fill(null)',
  );

  // 2D & 1D array variable declarations with initializer: int[][] m = {{1,2},{3,4}};
  code = code.replace(
    new RegExp(`\\b${JAVA_TYPE_RE}(?:\\s*\\[\\s*\\]){2}\\s+(\\w+)\\s*=\\s*\\{((?:\\{[^}]*\\}|[^}])*)\\}\\s*;`, 'g'),
    (_m, name: string, init: string) => {
      const jsArr = init.replace(/\{/g, '[').replace(/\}/g, ']');
      return `let ${name} = [${jsArr}];`;
    },
  );
  code = code.replace(
    new RegExp(`\\b${JAVA_TYPE_RE}\\s*\\[\\s*\\]\\s+(\\w+)\\s*=\\s*\\{([^}]*)\\}\\s*;`, 'g'),
    'let $1 = [$2];',
  );

  // for-loop variable declaration
  code = code.replace(
    new RegExp(`for\\s*\\(\\s*(?:final\\s+)?${JAVA_TYPE_RE}(?:<[^>]+>)?(?:\\[\\])*\\s+(\\w+)`, 'g'),
    'for (let $1',
  );

  // Casts like (int) x or (int) c.getSaldo() or (double) y or (Gerente) f -> remove cast (wrap integer cast truncation if int/long)
  code = code.replace(
    /\(\s*(?:int|long)\s*\)\s*([A-Za-z_]\w*(?:\.[A-Za-z_]\w*|\([^)]*\)|\[[^\]]*\])*)/g,
    'Math.trunc($1)',
  );
  code = code.replace(new RegExp(`\\(\\s*${JAVA_TYPE_RE}(?:<(?:[^<>]|<[^<>]*>)*>)?(?:\\[\\])*\\s*\\)`, 'g'), '');

  // Variable declarations inside statements (multiline-safe with leading indent)
  code = code.replace(
    new RegExp(`^([ \\t]*)(?:final\\s+)?(${JAVA_TYPE_RE})(?:\\s*<(?:[^<>]|<[^<>]*>)+>)?(?:\\s*\\[\\s*\\])*\\s+([A-Za-z_]\\w*(?:\\s*=\\s*[^;]+|\\s*,\\s*[A-Za-z_]\\w*(?:\\s*=\\s*[^;]+)*)*)\\s*;`, 'gm'),
    (full, indent: string, tp: string, decls: string) => {
      if (tp === 'return' || tp === 'throw') return full;
      const parts = splitTopLevelParams(decls).map((d) => {
        const eq = d.indexOf('=');
        if (eq === -1) {
          return `let ${d.trim()} = ${defaultForJavaType(tp)};`;
        }
        const nm = d.slice(0, eq).trim();
        let rhs = d.slice(eq + 1).trim();
        if (/^(?:int|long|short|byte)$/.test(tp) && rhs.includes('/') && !rhs.includes('Math.trunc')) {
          rhs = `Math.trunc(${rhs})`;
        }
        return `let ${nm} = ${rhs};`;
      });
      return indent + parts.join(' ');
    },
  );

  // `.length()` method calls on Strings -> `.length`
  code = code.replace(/\.length\s*\(\s*\)/g, '.length');

  // `.isEmpty()` on String or collection -> `__javaIsEmpty(...)`
  code = rewriteMethodToHelper(code, 'isEmpty', '__javaIsEmpty');

  // Java lambdas `(a, b) -> expr` or `x -> { ... }`
  code = transformJavaLambdas(code);

  // `.equals(rhs)` / `.equalsIgnoreCase(rhs)` helpers (safe for strings, arrays and objects)
  code = rewriteMethodToHelper(code, 'equals', '__javaEquals', false);
  code = rewriteMethodToHelper(code, 'equalsIgnoreCase', '__javaEqualsIgnoreCase', false);

  // Number suffixes: 10.5f / 100L -> 10.5 / 100
  code = code.replace(/\b(\d+(?:\.\d+)?)[fFlL]\b/g, '$1');

  return code;
}

interface ParsedClass {
  clsName: string;
  superCls?: string;
  fields: Array<{ isStatic: boolean; name: string; initExpr: string }>;
  constructors: Array<{ params: string[]; body: string }>;
  methods: Array<{ isStatic: boolean; name: string; params: string[]; body: string }>;
  abstractMethods: string[];
}

function bindImplicitMembers(
  jsBody: string,
  params: string[],
  instanceMembers: Set<string>,
  staticMembers: Set<string>,
  ownerClass: string,
): string {
  const localNames = new Set<string>(params);
  for (const m of jsBody.matchAll(/\b(?:let|const|catch\s*\()\s*([A-Za-z_]\w*)/g)) {
    localNames.add(m[1]);
  }
  let res = jsBody;
  for (const mem of instanceMembers) {
    if (localNames.has(mem)) continue;
    res = res.replace(new RegExp(`(?<!\\.)(?<!new\\s)\\b${mem}\\b(?!\\s*:)`, 'g'), `this.${mem}`);
  }
  for (const smem of staticMembers) {
    if (localNames.has(smem) || instanceMembers.has(smem)) continue;
    res = res.replace(new RegExp(`(?<!\\.)(?<!new\\s)\\b${smem}\\b(?!\\s*:)`, 'g'), `${ownerClass}.${smem}`);
  }
  return res;
}

function parseClassMembers(clsName: string, body: string, superCls?: string): ParsedClass {
  const fields: ParsedClass['fields'] = [];
  const constructors: ParsedClass['constructors'] = [];
  const methods: ParsedClass['methods'] = [];
  const abstractMethods: string[] = [];

  let i = 0;
  const n = body.length;
  while (i < n) {
    while (i < n && /\s/.test(body[i])) i++;
    if (i >= n) break;

    const start = i;
    let angle = 0;
    let paren = 0;
    while (i < n) {
      const ch = body[i];
      if (ch === '<') angle++;
      else if (ch === '>') angle = Math.max(0, angle - 1);
      else if (ch === '(') paren++;
      else if (ch === ')') paren = Math.max(0, paren - 1);
      else if ((ch === '{' || ch === ';') && angle === 0 && paren === 0) break;
      i++;
    }
    const header = body.slice(start, i).trim();

    if (i >= n || body[i] === ';') {
      i++;
      if (!header || header.startsWith('@')) continue;
      if (/\babstract\b/.test(header)) {
        const am = header.slice(0, header.indexOf('(')).trim().split(/\s+/).pop();
        if (am) abstractMethods.push(am);
        continue;
      }
      const isStatic = /\bstatic\b/.test(header);
      const cleanHdr = header
        .replace(/@\w+(?:\([^)]*\))?/g, '')
        .replace(/\b(?:public|private|protected|static|final|volatile|transient)\b/g, '')
        .trim();
      const eqIdx = cleanHdr.indexOf('=');
      if (eqIdx !== -1) {
        const left = stripGenerics(cleanHdr.slice(0, eqIdx)).trim();
        const rhs = cleanHdr.slice(eqIdx + 1).trim();
        const parts = left.split(/\s+/);
        const fNames = parts.slice(1).join(' ').replace(/\[\s*\]/g, '').trim();
        for (const fn of fNames.split(',')) {
          const nm = fn.trim();
          if (nm) fields.push({ isStatic, name: nm, initExpr: transformBodyStatements(rhs) });
        }
      } else {
        const cleanNoGen = stripGenerics(cleanHdr).trim();
        const parts = cleanNoGen.split(/\s+/);
        const fType = (parts[0] ?? 'Object').replace(/\[\s*\]/g, '');
        const fNames = parts.slice(1).join(' ').replace(/\[\s*\]/g, '');
        for (const fn of fNames.split(',')) {
          const nm = fn.trim();
          if (nm) fields.push({ isStatic, name: nm, initExpr: defaultForJavaType(fType) });
        }
      }
      continue;
    }

    const close = findMatching(body, i, '{', '}');
    if (close === -1) break;
    const blockBody = body.slice(i + 1, close);
    i = close + 1;

    if (!header) continue;
    const cleanHdr = header
      .replace(/@\w+(?:\([^)]*\))?/g, '')
      .replace(/\bthrows\s+[\w\s,]+$/g, '')
      .trim();

    const pOpen = cleanHdr.indexOf('(');
    const pClose = cleanHdr.lastIndexOf(')');
    if (pOpen === -1 || pClose === -1) continue;

    const beforeParen = cleanHdr.slice(0, pOpen).trim();
    const rawParams = cleanHdr.slice(pOpen + 1, pClose);
    const paramNames = extractParamNames(rawParams);
    const isStatic = /\bstatic\b/.test(beforeParen);

    const tokens = beforeParen
      .replace(/\b(?:public|private|protected|static|final|abstract|synchronized)\b/g, '')
      .replace(/<[^>]*>/g, '')
      .trim()
      .split(/\s+/);
    const memberName = tokens[tokens.length - 1] ?? '';

    if (memberName === clsName && tokens.length === 1) {
      constructors.push({ params: paramNames, body: blockBody });
    } else if (memberName) {
      methods.push({ isStatic, name: memberName, params: paramNames, body: blockBody });
    }
  }

  return { clsName, superCls, fields, constructors, methods, abstractMethods };
}

function renderParsedClass(
  parsed: ParsedClass,
  instanceMembers: Set<string>,
  staticMembers: Set<string>,
): string {
  const { clsName, superCls, fields, constructors, methods } = parsed;
  const hasSuper = Boolean(superCls);
  const lines: string[] = [];

  for (const f of fields) {
    lines.push(`  ${f.isStatic ? 'static ' : ''}${f.name} = ${f.initExpr};`);
  }

  if (constructors.length === 1) {
    const c = constructors[0];
    const cBody = c.body.trim();
    const superLine = hasSuper && !/\bsuper\s*\(/.test(cBody) ? '    super();\n' : '';
    const transformed = bindImplicitMembers(
      transformBodyStatements(cBody),
      c.params,
      instanceMembers,
      staticMembers,
      clsName,
    );
    lines.push(`  constructor(${c.params.join(', ')}) {`);
    if (superLine) lines.push(superLine.trimEnd());
    lines.push(transformed);
    lines.push('  }');
  } else if (constructors.length > 1) {
    lines.push('  constructor(...__args) {');
    if (hasSuper) lines.push('    super(...(__args.length ? [] : []));');
    for (let ci = 0; ci < constructors.length; ci++) {
      const c = constructors[ci];
      const cond = ci === 0 ? 'if' : 'else if';
      lines.push(`    ${cond} (__args.length === ${c.params.length}) {`);
      c.params.forEach((p, idx) => lines.push(`      let ${p} = __args[${idx}];`));
      const tbody = bindImplicitMembers(
        transformBodyStatements(c.body).replace(/\bsuper\s*\([^)]*\)\s*;/g, ''),
        c.params,
        instanceMembers,
        staticMembers,
        clsName,
      );
      lines.push(tbody);
      lines.push('    }');
    }
    lines.push('  }');
  }

  const grouped = new Map<string, typeof methods>();
  for (const m of methods) {
    const key = `${m.isStatic ? 'S' : 'I'}:${m.name}`;
    const list = grouped.get(key) ?? [];
    list.push(m);
    grouped.set(key, list);
  }

  for (const [, list] of grouped) {
    if (list.length === 1) {
      const m = list[0];
      const transformed = bindImplicitMembers(
        transformBodyStatements(m.body),
        m.params,
        m.isStatic ? new Set<string>() : instanceMembers,
        staticMembers,
        clsName,
      );
      lines.push(
        `  ${m.isStatic ? 'static ' : ''}${m.name}(${m.params.join(', ')}) {\n${transformed}\n  }`,
      );
    } else {
      const first = list[0];
      lines.push(`  ${first.isStatic ? 'static ' : ''}${first.name}(...__args) {`);
      for (let mi = 0; mi < list.length; mi++) {
        const m = list[mi];
        const cond = mi === 0 ? 'if' : 'else if';
        lines.push(`    ${cond} (__args.length === ${m.params.length}) {`);
        m.params.forEach((p, idx) => lines.push(`      let ${p} = __args[${idx}];`));
        const transformed = bindImplicitMembers(
          transformBodyStatements(m.body),
          m.params,
          m.isStatic ? new Set<string>() : instanceMembers,
          staticMembers,
          clsName,
        );
        lines.push(transformed);
        lines.push('    }');
      }
      lines.push('  }');
    }
  }

  const extClause = superCls ? ` extends ${superCls}` : '';
  return `class ${clsName}${extClause} {\n${lines.join('\n')}\n}`;
}

export function transpileJavaToJs(rawCode: string): string {
  // Mask strings first so comment stripping doesn't corrupt strings
  const strings: string[] = [];
  let code = rawCode.replace(/"(?:\\.|[^"\\])*"/g, (m) => {
    const idx = strings.length;
    strings.push(m);
    return `__STR_${idx}__`;
  });

  // Strip block and line comments
  code = code.replace(/\/\*[\s\S]*?\*\//g, '').replace(/\/\/[^\n]*/g, '');

  // Strip package & import declarations
  code = code.replace(/^\s*(?:package|import)\s+[^;]+;\s*$/gm, '');

  const jsPieces: string[] = [];
  const parsedClasses: ParsedClass[] = [];
  const classMap = new Map<string, ParsedClass>();
  let entryClass = 'Main';
  let idx = 0;

  while (idx < code.length) {
    while (idx < code.length && /\s/.test(code[idx])) idx++;
    if (idx >= code.length) break;

    const braceIdx = code.indexOf('{', idx);
    if (braceIdx === -1) break;
    const declHdr = code.slice(idx, braceIdx).trim();
    const closeIdx = findMatching(code, braceIdx, '{', '}');
    if (closeIdx === -1) break;
    const body = code.slice(braceIdx + 1, closeIdx);
    idx = closeIdx + 1;

    if (/\binterface\s+([A-Za-z_]\w*)/.test(declHdr)) {
      const m = declHdr.match(/\binterface\s+([A-Za-z_]\w*)/);
      if (m) jsPieces.push(`class ${m[1]} {}`);
      continue;
    }

    if (/\benum\s+([A-Za-z_]\w*)/.test(declHdr)) {
      const m = declHdr.match(/\benum\s+([A-Za-z_]\w*)/);
      if (m) {
        const enumName = m[1];
        const constants = body
          .split(';')[0]
          .split(',')
          .map((c) => c.trim().replace(/\(.*\)/, '').trim())
          .filter(Boolean);
        jsPieces.push(
          `const ${enumName} = { ${constants.map((c) => `${c}: "${c}"`).join(', ')} };`,
        );
      }
      continue;
    }

    const clsMatch = declHdr.match(
      /\bclass\s+([A-Za-z_]\w*)(?:<[^>]*>)?(?:\s+extends\s+([A-Za-z_]\w*)(?:<[^>]*>)?)?/,
    );
    if (clsMatch) {
      const clsName = clsMatch[1];
      const superCls = clsMatch[2];
      if (/\bpublic\s+static\s+void\s+main\s*\(/.test(body)) {
        entryClass = clsName;
      }
      const parsed = parseClassMembers(clsName, body, superCls);
      parsedClasses.push(parsed);
      classMap.set(clsName, parsed);
    }
  }

  // Inherit instance & static member names along extends chain
  const collectMembers = (clsName: string) => {
    const inst = new Set<string>();
    const stat = new Set<string>();
    let cur: ParsedClass | undefined = classMap.get(clsName);
    const guard = new Set<string>();
    while (cur && !guard.has(cur.clsName)) {
      guard.add(cur.clsName);
      for (const f of cur.fields) (f.isStatic ? stat : inst).add(f.name);
      for (const m of cur.methods) (m.isStatic ? stat : inst).add(m.name);
      for (const am of cur.abstractMethods) inst.add(am);
      cur = cur.superCls ? classMap.get(cur.superCls) : undefined;
    }
    return { inst, stat };
  };

  for (const parsed of parsedClasses) {
    const { inst, stat } = collectMembers(parsed.clsName);
    jsPieces.push(renderParsedClass(parsed, inst, stat));
  }

  let out = jsPieces.join('\n\n');
  out = out.replace(/__STR_(\d+)__/g, (_m, k: string) => strings[Number(k)] ?? '""');
  out += `\nif (typeof ${entryClass} === "function" && typeof ${entryClass}.main === "function") { ${entryClass}.main([]); }\n`;
  return out;
}

export function runJavaCode(code: string, stdin = ''): JavaRunResult {
  const start = performance.now();
  const outputChunks: string[] = [];
  const stdinTokens = stdin.trim() ? stdin.trim().split(/\s+/) : [];

  class __JavaList extends Array<unknown> {
    constructor(arg?: unknown) {
      super();
      if (arg !== undefined && arg !== null && typeof arg !== 'number' && typeof (arg as Iterable<unknown>)[Symbol.iterator] === 'function') {
        for (const item of arg as Iterable<unknown>) {
          this.push(item);
        }
      }
    }
    static fromIterable(it: Iterable<unknown>): __JavaList {
      const list = new __JavaList();
      for (const item of it) list.push(item);
      return list;
    }
    add(x: unknown): boolean {
      this.push(x);
      return true;
    }
    get(i: number): unknown {
      return this[i];
    }
    set(i: number, v: unknown): unknown {
      const prev = this[i];
      this[i] = v;
      return prev;
    }
    size(): number {
      return this.length;
    }
    contains(x: unknown): boolean {
      return this.includes(x);
    }
    isEmpty(): boolean {
      return this.length === 0;
    }
    clear(): void {
      this.length = 0;
    }
    remove(arg: unknown): unknown {
      if (typeof arg === 'number') {
        return this.splice(arg, 1)[0];
      }
      const i = this.indexOf(arg);
      if (i >= 0) {
        this.splice(i, 1);
        return true;
      }
      return false;
    }
  }

  class __JavaMap {
    private m = new Map<unknown, unknown>();
    put(k: unknown, v: unknown): unknown {
      const prev = this.m.get(k) ?? null;
      this.m.set(k, v);
      return prev;
    }
    get(k: unknown): unknown {
      return this.m.has(k) ? this.m.get(k) : null;
    }
    getOrDefault(k: unknown, defVal: unknown): unknown {
      return this.m.has(k) ? this.m.get(k) : defVal;
    }
    containsKey(k: unknown): boolean {
      return this.m.has(k);
    }
    remove(k: unknown): unknown {
      const prev = this.m.get(k) ?? null;
      this.m.delete(k);
      return prev;
    }
    size(): number {
      return this.m.size;
    }
    isEmpty(): boolean {
      return this.m.size === 0;
    }
    clear(): void {
      this.m.clear();
    }
    keySet(): __JavaList {
      return __JavaList.fromIterable(this.m.keys());
    }
    values(): __JavaList {
      return __JavaList.fromIterable(this.m.values());
    }
  }

  class __JavaSet {
    private s = new Set<unknown>();
    add(v: unknown): boolean {
      const had = this.s.has(v);
      this.s.add(v);
      return !had;
    }
    contains(v: unknown): boolean {
      return this.s.has(v);
    }
    remove(v: unknown): boolean {
      return this.s.delete(v);
    }
    size(): number {
      return this.s.size;
    }
    isEmpty(): boolean {
      return this.s.size === 0;
    }
    clear(): void {
      this.s.clear();
    }
    [Symbol.iterator]() {
      return this.s.values();
    }
  }

  class __JavaScanner {
    private pos = 0;
    private tokens: string[];
    constructor(tokens: string[]) {
      this.tokens = tokens;
    }
    useLocale(_loc?: unknown): this {
      return this;
    }
    hasNext(): boolean {
      return this.pos < this.tokens.length;
    }
    next(): string {
      return this.tokens[this.pos++] ?? '';
    }
    nextLine(): string {
      return this.tokens[this.pos++] ?? '';
    }
    nextInt(): number {
      return parseInt(this.tokens[this.pos++] ?? '0', 10) || 0;
    }
    nextDouble(): number {
      return parseFloat(this.tokens[this.pos++] ?? '0') || 0;
    }
    close(): void {
      // no-op
    }
  }

  class JavaException extends Error {
    getMessage(): string {
      return this.message;
    }
    toString(): string {
      return `${this.name}: ${this.message}`;
    }
  }

  class RuntimeException extends JavaException {}
  class IllegalArgumentException extends RuntimeException {}
  class IllegalStateException extends RuntimeException {}
  class ArithmeticException extends RuntimeException {}
  class NumberFormatException extends IllegalArgumentException {}

  class __JavaStringBuilder {
    private buf = '';
    constructor(init = '') {
      this.buf = init === undefined || init === null ? '' : String(init);
    }
    append(v: unknown): this {
      this.buf += v === null || v === undefined ? 'null' : String(v);
      return this;
    }
    get length(): number {
      return this.buf.length;
    }
    reverse(): this {
      this.buf = this.buf.split('').reverse().join('');
      return this;
    }
    toString(): string {
      return this.buf;
    }
  }

  const LocaleObj = {
    US: '__LOCALE_US__',
    ROOT: '__LOCALE_US__',
    getDefault: () => '__LOCALE_US__',
  };

  const formatWithOptionalLocale = (first: unknown, rest: unknown[]) => {
    if (first === '__LOCALE_US__' || (typeof first === 'object' && first !== null)) {
      return formatJavaPrintf(String(rest[0] ?? ''), rest.slice(1));
    }
    return formatJavaPrintf(String(first ?? ''), rest);
  };

  const SystemObj = {
    out: {
      println: (v: unknown = '') => {
        outputChunks.push((v === null || v === undefined ? 'null' : String(v)) + '\n');
      },
      print: (v: unknown = '') => {
        outputChunks.push(v === null || v === undefined ? 'null' : String(v));
      },
      printf: (first: unknown, ...args: unknown[]) => {
        outputChunks.push(formatWithOptionalLocale(first, args));
      },
    },
  };

  const JavaStringHelper = Object.assign(
    (v: unknown) => String(v),
    {
      format: (first: unknown, ...args: unknown[]) => formatWithOptionalLocale(first, args),
      valueOf: (v: unknown) => String(v),
    },
  );

  const IntegerHelper = {
    parseInt: (s: string) => {
      const raw = String(s).trim();
      if (!/^[+-]?\d+$/.test(raw)) {
        throw new NumberFormatException(`For input string: "${raw}"`);
      }
      return parseInt(raw, 10);
    },
    valueOf: (s: unknown) => Number(s),
    MAX_VALUE: 2147483647,
    MIN_VALUE: -2147483648,
  };

  const DoubleHelper = {
    parseDouble: (s: string) => {
      const raw = String(s).trim();
      if (!/^[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?$/.test(raw)) {
        throw new NumberFormatException(`For input string: "${raw}"`);
      }
      const n = Number(raw);
      if (Number.isNaN(n)) {
        throw new NumberFormatException(`For input string: "${raw}"`);
      }
      return n;
    },
    valueOf: (s: unknown) => Number(s),
  };

  const CollectionsHelper = {
    sort: (list: unknown[], cmp?: (a: unknown, b: unknown) => number) => {
      if (Array.isArray(list)) {
        if (typeof cmp === 'function') {
          list.sort(cmp);
        } else {
          list.sort((a, b) => {
            if (typeof a === 'number' && typeof b === 'number') return a - b;
            return String(a).localeCompare(String(b));
          });
        }
      }
    },
    reverse: (list: unknown[]) => {
      if (Array.isArray(list)) list.reverse();
    },
  };

  const ArraysHelper = {
    sort: (arr: unknown[], cmp?: (a: unknown, b: unknown) => number) => CollectionsHelper.sort(arr, cmp),
    toString: (arr: unknown[]) => `[${(arr ?? []).join(', ')}]`,
    asList: (...items: unknown[]) =>
      __JavaList.fromIterable(items.length === 1 && Array.isArray(items[0]) ? (items[0] as unknown[]) : items),
  };

  const runtime: Record<string, unknown> = {
    __stdinTokens: stdinTokens,
    __JavaList,
    __JavaMap,
    __JavaSet,
    __JavaScanner,
    __javaEquals: (a: unknown, b: unknown) => {
      if (a && typeof (a as { equals?: (x: unknown) => boolean }).equals === 'function') {
        return (a as { equals: (x: unknown) => boolean }).equals(b);
      }
      return a === b;
    },
    __javaEqualsIgnoreCase: (a: unknown, b: unknown) =>
      String(a ?? '').toLowerCase() === String(b ?? '').toLowerCase(),
    __javaIsEmpty: (x: unknown) => {
      if (typeof x === 'string') return x.length === 0;
      if (x && typeof (x as { isEmpty?: () => boolean }).isEmpty === 'function') {
        return (x as { isEmpty: () => boolean }).isEmpty();
      }
      if (Array.isArray(x)) return x.length === 0;
      return true;
    },
    __javaLambda: (fn: (...args: unknown[]) => unknown) =>
      new Proxy(fn, {
        get(target, prop, receiver) {
          if (prop in target) return Reflect.get(target, prop, receiver);
          if (typeof prop === 'string') {
            return (...args: unknown[]) => target(...args);
          }
          return undefined;
        },
      }),
    System: SystemObj,
    Locale: LocaleObj,
    String: JavaStringHelper,
    Integer: IntegerHelper,
    Double: DoubleHelper,
    Collections: CollectionsHelper,
    Arrays: ArraysHelper,
    Exception: JavaException,
    RuntimeException,
    IllegalArgumentException,
    IllegalStateException,
    ArithmeticException,
    NumberFormatException,
    StringBuilder: __JavaStringBuilder,
  };

  try {
    const jsCode = transpileJavaToJs(code);
    const fn = new Function(...Object.keys(runtime), `"use strict";\n${jsCode}`);
    fn(...Object.values(runtime));
    return {
      ok: true,
      output: outputChunks.join('') || '(Programa Java finalizado sem saída no console)',
      durationMs: Math.max(1, Math.round(performance.now() - start)),
    };
  } catch (err) {
    return {
      ok: false,
      output: outputChunks.join(''),
      error: err instanceof Error ? err.message : 'Erro ao executar código Java.',
      durationMs: Math.max(1, Math.round(performance.now() - start)),
    };
  }
}
