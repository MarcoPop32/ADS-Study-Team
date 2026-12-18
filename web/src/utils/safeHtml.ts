import katex from 'katex';

const ALLOWED_TAGS = new Set([
  'P',
  'STRONG',
  'B',
  'EM',
  'I',
  'CODE',
  'PRE',
  'UL',
  'OL',
  'LI',
  'BR',
  'SPAN',
  'TABLE',
  'THEAD',
  'TBODY',
  'TR',
  'TH',
  'TD',
  'SUB',
  'SUP',
]);

const MATH_RE =
  /\$\$([\s\S]+?)\$\$|\\\[([\s\S]+?)\\\]|\\\(([\s\S]+?)\\\)|\$(?!\s|\d[\d.,]*(?:$|\s|[,.;:!?\)]))(?!$)([^$\n]+?)(?<!\s)\$/g;

function escapeHtmlText(txt: string): string {
  return txt.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

function renderMathFragment(text: string, parser: DOMParser): Node | null {
  MATH_RE.lastIndex = 0;
  if (!MATH_RE.test(text)) {
    return document.createTextNode(text);
  }
  MATH_RE.lastIndex = 0;
  let html = '';
  let last = 0;
  let match: RegExpExecArray | null;
  while ((match = MATH_RE.exec(text)) !== null) {
    if (match.index > last) {
      html += escapeHtmlText(text.slice(last, match.index));
    }
    const displayExpr = match[1] ?? match[2];
    const inlineExpr = match[3] ?? match[4];
    const expr = (displayExpr ?? inlineExpr ?? '').trim();
    const displayMode = displayExpr !== undefined;
    try {
      const rendered = katex.renderToString(expr, {
        displayMode,
        throwOnError: false,
        strict: false,
        trust: false,
      });
      html += displayMode ? `<span class="my-1 block overflow-x-auto">${rendered}</span>` : rendered;
    } catch {
      html += escapeHtmlText(match[0]);
    }
    last = match.index + match[0].length;
  }
  if (last < text.length) {
    html += escapeHtmlText(text.slice(last));
  }
  const parsed = parser.parseFromString(`<span>${html}</span>`, 'text/html');
  const wrapper = parsed.body.firstElementChild;
  if (!wrapper) return document.createTextNode(text);
  const frag = document.createDocumentFragment();
  while (wrapper.firstChild) {
    frag.appendChild(document.importNode(wrapper.firstChild, true));
  }
  return frag;
}

/**
 * Sanitizes bundled educational HTML snippets via DOMParser using a strict tag allowlist
 * and renders embedded LaTeX formulas via KaTeX outside code blocks.
 */
export function sanitizeStudyHtml(raw: string): string {
  if (!raw) return '';
  if (typeof window === 'undefined' || typeof DOMParser === 'undefined') {
    return raw.replace(/<[^>]+>/g, '');
  }

  const parser = new DOMParser();
  const doc = parser.parseFromString(raw, 'text/html');

  const cleanNode = (node: Node, inCode = false): Node | null => {
    if (node.nodeType === Node.TEXT_NODE) {
      const text = node.textContent ?? '';
      return inCode ? document.createTextNode(text) : renderMathFragment(text, parser);
    }
    if (node.nodeType !== Node.ELEMENT_NODE) {
      return null;
    }

    const el = node as HTMLElement;
    const tag = el.tagName.toUpperCase();

    if (tag === 'SCRIPT' || tag === 'STYLE' || tag === 'IFRAME' || tag === 'OBJECT' || tag === 'EMBED') {
      return null;
    }

    const childInCode = inCode || tag === 'CODE' || tag === 'PRE';

    if (!ALLOWED_TAGS.has(tag)) {
      const frag = document.createDocumentFragment();
      el.childNodes.forEach((child) => {
        const cleaned = cleanNode(child, childInCode);
        if (cleaned) frag.appendChild(cleaned);
      });
      return frag;
    }

    const safeEl = document.createElement(tag.toLowerCase());
    el.childNodes.forEach((child) => {
      const cleaned = cleanNode(child, childInCode);
      if (cleaned) safeEl.appendChild(cleaned);
    });
    return safeEl;
  };

  const container = document.createElement('div');
  doc.body.childNodes.forEach((child) => {
    const cleaned = cleanNode(child, false);
    if (cleaned) container.appendChild(cleaned);
  });

  return container.innerHTML;
}

/** Strips HTML tags and LaTeX delimiters for plain-text search indexing or previews. */
export function stripHtml(raw: string): string {
  if (!raw) return '';
  return raw
    .replace(/<[^>]+>/g, ' ')
    .replace(/\$\$|\\\[|\\\]|\\\(|\\\)/g, ' ')
    .replace(/\$([^$\n]+)\$/g, '$1')
    .replace(/\s+/g, ' ')
    .trim();
}
