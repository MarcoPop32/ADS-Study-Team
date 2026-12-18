import { useState, type ReactNode } from 'react';
import { Check, Code2, Copy } from 'lucide-react';

const C_KEYWORDS = new Set([
  'auto',
  'break',
  'case',
  'const',
  'continue',
  'default',
  'do',
  'else',
  'enum',
  'extern',
  'for',
  'goto',
  'if',
  'return',
  'sizeof',
  'static',
  'struct',
  'switch',
  'typedef',
  'union',
  'while',
  'NULL',
  'EOF',
  'SEEK_SET',
  'SEEK_CUR',
  'SEEK_END',
]);

const C_TYPES = new Set([
  'void',
  'char',
  'short',
  'int',
  'long',
  'float',
  'double',
  'unsigned',
  'signed',
  'size_t',
  'FILE',
  'bool',
]);

const SQL_KEYWORDS = new Set([
  'SELECT', 'FROM', 'WHERE', 'INSERT', 'INTO', 'VALUES', 'UPDATE', 'SET', 'DELETE',
  'CREATE', 'ALTER', 'DROP', 'TABLE', 'VIEW', 'INDEX', 'TRIGGER', 'PRIMARY', 'FOREIGN',
  'KEY', 'REFERENCES', 'ON', 'CASCADE', 'RESTRICT', 'DEFAULT', 'CHECK', 'UNIQUE', 'NOT',
  'NULL', 'AND', 'OR', 'IN', 'IS', 'LIKE', 'BETWEEN', 'EXISTS', 'DISTINCT', 'AS',
  'INNER', 'LEFT', 'RIGHT', 'FULL', 'OUTER', 'CROSS', 'JOIN', 'UNION', 'INTERSECT',
  'EXCEPT', 'GROUP', 'BY', 'HAVING', 'ORDER', 'ASC', 'DESC', 'LIMIT', 'OFFSET',
  'BEGIN', 'COMMIT', 'ROLLBACK', 'GRANT', 'REVOKE', 'PRAGMA', 'AUTOINCREMENT',
]);

const SQL_TYPES_AGG = new Set([
  'INTEGER', 'INT', 'TEXT', 'VARCHAR', 'CHAR', 'REAL', 'FLOAT', 'DOUBLE', 'NUMERIC',
  'DECIMAL', 'BOOLEAN', 'DATE', 'COUNT', 'SUM', 'AVG', 'MIN', 'MAX', 'ROUND', 'COALESCE',
]);

const JAVA_KEYWORDS = new Set([
  'abstract', 'boolean', 'break', 'byte', 'case', 'catch', 'char', 'class', 'const',
  'continue', 'default', 'do', 'double', 'else', 'enum', 'extends', 'final', 'finally',
  'float', 'for', 'if', 'implements', 'import', 'instanceof', 'int', 'interface', 'long',
  'new', 'null', 'package', 'private', 'protected', 'public', 'return', 'short', 'static',
  'super', 'switch', 'this', 'throw', 'throws', 'try', 'void', 'while', 'true', 'false',
  'Override',
]);

const JAVA_TYPES = new Set([
  'String', 'Object', 'Integer', 'Double', 'Boolean', 'ArrayList', 'LinkedList', 'HashMap',
  'TreeMap', 'HashSet', 'TreeSet', 'List', 'Map', 'Set', 'Queue', 'Scanner', 'System',
  'Collections', 'Arrays', 'Exception', 'RuntimeException', 'IllegalArgumentException',
  'IllegalStateException', 'Math',
]);

const MATH_SECTION_KEYS = new Set([
  'Dados',
  'Formula',
  'Fórmula',
  'Substituicao',
  'Substituição',
  'Resultado',
  'Interpretacao',
  'Interpretação',
  'Conclusao',
  'Conclusão',
]);

const TOKEN_RE =
  /(\/\*[\s\S]*?\*\/|(?:\/\/|--)[^\n]*|^\s*#\w+(?:[^\n]*)|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|\b0x[0-9a-fA-F]+\b|\b\d+(?:\.\d+)?\b|\b[A-Za-z_À-ÿ]\w*\b)/gm;

export function highlightCLine(line: string, lang: 'c' | 'sql' | 'java' | 'math' = 'c'): ReactNode[] {
  const nodes: ReactNode[] = [];
  let lastIndex = 0;
  let match: RegExpExecArray | null;
  const re = new RegExp(TOKEN_RE.source, 'gm');

  while ((match = re.exec(line)) !== null) {
    if (match.index > lastIndex) {
      nodes.push(line.slice(lastIndex, match.index));
    }
    const tok = match[0];
    const key = `${match.index}-${tok.length}`;

    if (tok.startsWith('//') || tok.startsWith('/*') || tok.startsWith('--')) {
      nodes.push(
        <span key={key} className="italic text-slate-500">
          {tok}
        </span>,
      );
    } else if (tok.trimStart().startsWith('#')) {
      nodes.push(
        <span key={key} className="text-violet-400">
          {tok}
        </span>,
      );
    } else if (tok.startsWith('"') || tok.startsWith("'")) {
      nodes.push(
        <span key={key} className="text-emerald-400">
          {tok}
        </span>,
      );
    } else if (/^(0x|\d)/.test(tok)) {
      nodes.push(
        <span key={key} className="text-amber-300">
          {tok}
        </span>,
      );
    } else if (
      lang === 'math'
        ? MATH_SECTION_KEYS.has(tok)
        : lang === 'sql'
          ? SQL_KEYWORDS.has(tok.toUpperCase())
          : lang === 'java'
            ? JAVA_KEYWORDS.has(tok)
            : C_KEYWORDS.has(tok)
    ) {
      nodes.push(
        <span key={key} className="font-medium text-sky-400">
          {tok}
        </span>,
      );
    } else if (
      lang !== 'math' &&
      (lang === 'sql'
        ? SQL_TYPES_AGG.has(tok.toUpperCase())
        : lang === 'java'
          ? JAVA_TYPES.has(tok)
          : C_TYPES.has(tok))
    ) {
      nodes.push(
        <span key={key} className="text-cyan-300">
          {tok}
        </span>,
      );
    } else {
      // Check if followed by '(' for function call styling
      const after = line.slice(re.lastIndex).trimStart();
      if (lang !== 'math' && after.startsWith('(')) {
        nodes.push(
          <span key={key} className="text-blue-300">
            {tok}
          </span>,
        );
      } else {
        nodes.push(
          <span key={key} className="text-slate-200">
            {tok}
          </span>,
        );
      }
    }

    lastIndex = re.lastIndex;
  }

  if (lastIndex < line.length) {
    nodes.push(line.slice(lastIndex));
  }
  return nodes;
}

interface CodeBlockProps {
  code: string;
  filename?: string;
  onOpenPlayground?: (code: string) => void;
}

export function CodeBlock({
  code,
  filename = 'exemplo.c',
  onOpenPlayground,
}: CodeBlockProps) {
  const [copied, setCopied] = useState(false);
  const lines = code.replace(/\n$/, '').split('\n');
  const lowerName = filename.toLowerCase();
  const lang: 'c' | 'sql' | 'java' | 'math' = lowerName.endsWith('.sql')
    ? 'sql'
    : lowerName.endsWith('.java')
      ? 'java'
      : lowerName.endsWith('.txt') || lowerName.endsWith('.math')
        ? 'math'
        : 'c';

  const handleCopy = () => {
    void navigator.clipboard?.writeText(code);
    setCopied(true);
    window.setTimeout(() => setCopied(false), 1600);
  };

  return (
    <div className="min-w-0 max-w-full overflow-hidden rounded-xl border border-slate-800 bg-[#0B101D]">
      <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800/90 bg-[#101727] px-4 py-2.5 text-xs">
        <span className="font-mono text-slate-400">{filename}</span>
        <div className="flex flex-wrap items-center gap-2">
          {onOpenPlayground && (
            <button
              type="button"
              onClick={() => onOpenPlayground(code)}
              className="inline-flex items-center gap-1.5 rounded-md bg-blue-600/20 px-2.5 py-1 text-xs font-medium text-blue-300 hover:bg-blue-600/35 transition-colors whitespace-nowrap shrink-0"
            >
              <Code2 className="h-3.5 w-3.5" />
              {lang === 'math' ? 'Abrir na Calculadora' : 'Testar no Playground'}
            </button>
          )}
          <button
            type="button"
            onClick={handleCopy}
            className="inline-flex items-center gap-1 rounded-md px-2.5 py-1 text-xs font-medium text-slate-300 hover:bg-slate-800 transition-colors whitespace-nowrap shrink-0"
          >
            {copied ? (
              <Check className="h-3.5 w-3.5 text-emerald-400" />
            ) : (
              <Copy className="h-3.5 w-3.5" />
            )}
            {copied ? 'Copiado' : 'Copiar'}
          </button>
        </div>
      </div>

      <div className="overflow-x-auto p-4 font-mono text-xs sm:text-[13px] leading-relaxed">
        {lines.map((line, i) => (
          <div key={i} className="flex items-baseline gap-4">
            <span className="w-6 shrink-0 select-none text-right text-[11px] tabular-nums text-slate-600">
              {i + 1}
            </span>
            <span className="whitespace-pre text-slate-200">{highlightCLine(line, lang)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
