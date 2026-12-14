import { useEffect, useMemo, useRef, useState } from 'react';
import { ArrowRight, BookOpen, ListChecks, Search, X } from 'lucide-react';
import {
  ATP_MODULES,
  type Atp1Dataset,
  type Atp2Dataset,
  type AtpModuleKey,
  type CTopic,
  type McqQuestion,
} from '../../types/study';

interface SearchEntry {
  id: string;
  kind: 'lesson' | 'question';
  moduleKey: AtpModuleKey;
  targetId: string;
  moduleLabel: string;
  title: string;
  summary: string;
}

interface SearchModalProps {
  open: boolean;
  atp2: Atp2Dataset | null;
  atp1: Atp1Dataset | null;
  onClose: () => void;
  onSelectLesson: (moduleKey: AtpModuleKey, topicId: string) => void;
  onSelectQuestion: (moduleKey: AtpModuleKey, questionId: string) => void;
}

/**
 * Unified instant search across all 91 C lessons and 180 commented MCQ questions.
 */
export function SearchModal({
  open,
  atp2,
  atp1,
  onClose,
  onSelectLesson,
  onSelectQuestion,
}: SearchModalProps) {
  const [query, setQuery] = useState('');
  const [scope, setScope] = useState<'all' | 'lesson' | 'question'>('all');
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (open) {
      setQuery('');
      setScope('all');
      window.setTimeout(() => inputRef.current?.focus(), 40);
    }
  }, [open]);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [open, onClose]);

  const index = useMemo<SearchEntry[]>(() => {
    if (!atp1 || !atp2) return [];
    const topicMap: Record<AtpModuleKey, CTopic[]> = {
      vetores: atp1.vetores,
      matrizes: atp1.matrizes,
      strings: atp1.strings,
      ponteiros: atp2.ponteiros,
      structs: atp2.structs,
      arquivos: atp2.arquivos,
    };

    const mcqMap: Record<AtpModuleKey, McqQuestion[]> = {
      vetores: atp1.categoryExercises.vetores,
      matrizes: atp1.categoryExercises.matrizes,
      strings: atp1.categoryExercises.strings,
      ponteiros: atp2.categoryExercises.ponteiros,
      structs: atp2.categoryExercises.structs,
      arquivos: atp2.categoryExercises.arquivos,
    };

    const items: SearchEntry[] = [];
    for (const meta of ATP_MODULES) {
      for (const t of topicMap[meta.key]) {
        items.push({
          id: `lesson-${meta.key}-${t.id}`,
          kind: 'lesson',
          moduleKey: meta.key,
          targetId: t.id,
          moduleLabel: `Aula · ${meta.order} ${meta.shortTitle}`,
          title: `${t.num} ${t.title}`,
          summary: t.summary,
        });
      }
      for (const q of mcqMap[meta.key]) {
        items.push({
          id: `mcq-${meta.key}-${q.id}`,
          kind: 'question',
          moduleKey: meta.key,
          targetId: q.id,
          moduleLabel: `Questão · ${meta.shortTitle} · ${q.level}`,
          title: q.title,
          summary: q.stem,
        });
      }
    }
    return items;
  }, [atp2, atp1]);

  const results = useMemo(() => {
    const q = query.trim().toLowerCase();
    const scoped = scope === 'all' ? index : index.filter((item) => item.kind === scope);
    if (!q) return scoped.slice(0, 12);
    return scoped
      .filter(
        (it) =>
          it.title.toLowerCase().includes(q) ||
          it.summary.toLowerCase().includes(q) ||
          it.moduleLabel.toLowerCase().includes(q),
      )
      .slice(0, 20);
  }, [index, query, scope]);

  if (!open) return null;

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-label="Busca global de aulas e questões ATP"
      className="fixed inset-0 z-50 flex items-start justify-center bg-slate-950/75 px-4 pt-[8vh] backdrop-blur-xs"
      onClick={onClose}
    >
      <div
        className="w-full max-w-2xl overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-2xl dark:border-slate-800 dark:bg-[#0E1422]"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center gap-3 border-b border-slate-200 px-4 py-3.5 dark:border-slate-800">
          <Search className="h-4 w-4 text-slate-400 shrink-0" />
          <input
            ref={inputRef}
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Buscar em 91 aulas e 180 questões (ex.: malloc, struct, fseek, matriz)..."
            className="w-full bg-transparent text-sm text-slate-900 placeholder:text-slate-400 focus:outline-none dark:text-slate-100"
          />
          <button
            type="button"
            onClick={onClose}
            aria-label="Fechar busca"
            className="inline-flex h-8 w-8 items-center justify-center rounded-md text-slate-400 hover:bg-slate-100 hover:text-slate-700 dark:hover:bg-slate-800 dark:hover:text-slate-200"
          >
            <X className="h-4 w-4" />
          </button>
        </div>

        {/* Scope tabs */}
        <div className="flex items-center gap-1.5 border-b border-slate-200 bg-slate-50/80 px-4 py-2 dark:border-slate-800 dark:bg-[#090D16]">
          {(
            [
              { id: 'all', label: 'Tudo (271)' },
              { id: 'lesson', label: 'Aulas (91)' },
              { id: 'question', label: 'Questões (180)' },
            ] as const
          ).map((tab) => (
            <button
              key={tab.id}
              type="button"
              onClick={() => setScope(tab.id)}
              className={`rounded-md px-2.5 py-1 text-xs font-semibold transition-colors ${
                scope === tab.id
                  ? 'bg-slate-900 text-white dark:bg-blue-600 dark:text-white'
                  : 'text-slate-600 hover:text-slate-900 dark:text-slate-400 dark:hover:text-slate-100'
              }`}
            >
              {tab.label}
            </button>
          ))}
        </div>

        <div className="thin-scroll max-h-[58vh] overflow-y-auto divide-y divide-slate-100 dark:divide-slate-800/80">
          {results.length === 0 ? (
            <p className="px-6 py-10 text-center text-sm text-slate-500 dark:text-slate-400">
              Nenhum resultado encontrado para &ldquo;{query}&rdquo;.
            </p>
          ) : (
            results.map((item) => (
              <button
                key={item.id}
                type="button"
                onClick={() => {
                  if (item.kind === 'lesson') {
                    onSelectLesson(item.moduleKey, item.targetId);
                  } else {
                    onSelectQuestion(item.moduleKey, item.targetId);
                  }
                  onClose();
                }}
                className="flex w-full items-center justify-between gap-4 px-5 py-3.5 text-left hover:bg-slate-50 dark:hover:bg-slate-800/60 transition-colors"
              >
                <div className="flex min-w-0 flex-1 items-start gap-3">
                  <div className="mt-0.5 rounded-lg border border-slate-200 bg-slate-50 p-1.5 text-blue-600 dark:border-slate-800 dark:bg-[#090D16] dark:text-blue-400">
                    {item.kind === 'lesson' ? (
                      <BookOpen className="h-3.5 w-3.5" />
                    ) : (
                      <ListChecks className="h-3.5 w-3.5" />
                    )}
                  </div>
                  <div className="min-w-0 flex-1">
                    <p className="text-[11px] font-semibold text-blue-600 dark:text-blue-400">
                      {item.moduleLabel}
                    </p>
                    <p className="mt-0.5 truncate text-sm font-semibold text-slate-900 dark:text-slate-100">
                      {item.title}
                    </p>
                    <p className="mt-0.5 line-clamp-1 text-xs text-slate-500 dark:text-slate-400">
                      {item.summary}
                    </p>
                  </div>
                </div>
                <ArrowRight className="h-4 w-4 shrink-0 text-slate-400" />
              </button>
            ))
          )}
        </div>
      </div>
    </div>
  );
}
