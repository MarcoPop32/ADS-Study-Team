import { useEffect, useMemo, useRef, useState } from 'react';
import { ArrowRight, BookOpen, ListChecks, Search, X } from 'lucide-react';
import {
  SUBJECTS,
  type NormalizedSubjectData,
  type SubjectKey,
} from '../../types/study';

interface SearchEntry {
  id: string;
  kind: 'lesson' | 'question';
  subjectKey: SubjectKey;
  subjectCode: string;
  subjectBadgeClass: string;
  moduleKey: string;
  targetId: string;
  moduleLabel: string;
  title: string;
  summary: string;
  searchBlob: string;
}

function stripHtml(text: string): string {
  return text.replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').trim();
}

function normalizeSearch(text: string): string {
  return text
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase();
}

interface SearchModalProps {
  open: boolean;
  subjectDataMap: Partial<Record<SubjectKey, NormalizedSubjectData>>;
  onClose: () => void;
  onSelectLesson: (subjectKey: SubjectKey, moduleKey: string, topicId: string) => void;
  onSelectQuestion: (subjectKey: SubjectKey, moduleKey: string, questionId: string) => void;
}

/**
 * Unified instant search across all loaded subjects, lessons, and commented MCQ questions.
 */
export function SearchModal({
  open,
  subjectDataMap,
  onClose,
  onSelectLesson,
  onSelectQuestion,
}: SearchModalProps) {
  const [query, setQuery] = useState('');
  const [scope, setScope] = useState<'all' | 'lesson' | 'question'>('all');
  const [subjectFilter, setSubjectFilter] = useState<SubjectKey | 'all'>('all');
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (open) {
      setQuery('');
      setScope('all');
      setSubjectFilter('all');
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
    const items: SearchEntry[] = [];
    for (const subj of SUBJECTS) {
      const data = subjectDataMap[subj.key];
      if (!data) continue;

      for (const mod of subj.modules) {
        for (const t of data.modules[mod.key] ?? []) {
          const title = `${t.num} ${t.title}`;
          const summary = stripHtml(t.summary);
          const moduleLabel = `Aula · ${mod.order} ${mod.shortTitle}`;
          items.push({
            id: `${subj.key}-lesson-${mod.key}-${t.id}`,
            kind: 'lesson',
            subjectKey: subj.key,
            subjectCode: subj.code,
            subjectBadgeClass: subj.accent.badge,
            moduleKey: mod.key,
            targetId: t.id,
            moduleLabel,
            title,
            summary,
            searchBlob: normalizeSearch(`${title} ${summary} ${moduleLabel} ${subj.code}`),
          });
        }

        for (const q of data.categoryExercises[mod.key] ?? []) {
          const summary = stripHtml(q.stem);
          const moduleLabel = `Questão · ${mod.shortTitle} · ${q.level}`;
          items.push({
            id: `${subj.key}-mcq-${mod.key}-${q.id}`,
            kind: 'question',
            subjectKey: subj.key,
            subjectCode: subj.code,
            subjectBadgeClass: subj.accent.badge,
            moduleKey: mod.key,
            targetId: q.id,
            moduleLabel,
            title: q.title,
            summary,
            searchBlob: normalizeSearch(`${q.title} ${summary} ${moduleLabel} ${subj.code}`),
          });
        }
      }
    }
    return items;
  }, [subjectDataMap]);

  const loadedSubjects = useMemo(
    () => SUBJECTS.filter((s) => Boolean(subjectDataMap[s.key])),
    [subjectDataMap],
  );

  const counts = useMemo(() => {
    const bySubj =
      subjectFilter === 'all' ? index : index.filter((i) => i.subjectKey === subjectFilter);
    return {
      all: bySubj.length,
      lesson: bySubj.filter((i) => i.kind === 'lesson').length,
      question: bySubj.filter((i) => i.kind === 'question').length,
    };
  }, [index, subjectFilter]);

  const results = useMemo(() => {
    const q = normalizeSearch(query.trim());
    const bySubj =
      subjectFilter === 'all' ? index : index.filter((it) => it.subjectKey === subjectFilter);
    const scoped = scope === 'all' ? bySubj : bySubj.filter((it) => it.kind === scope);
    if (!q) return scoped.slice(0, 14);
    return scoped.filter((it) => it.searchBlob.includes(q)).slice(0, 24);
  }, [index, query, scope, subjectFilter]);

  if (!open) return null;

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-label="Busca global no ADS Study Hub"
      className="fixed inset-0 z-50 flex items-start justify-center bg-slate-950/75 px-4 pt-[8vh] backdrop-blur-xs"
      onClick={onClose}
    >
      <div
        className="w-full max-w-2xl overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-2xl dark:border-slate-800 dark:bg-[#0E1422]"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center gap-3 border-b border-slate-200 px-4 py-3.5 dark:border-slate-800">
          <Search className="h-4 w-4 shrink-0 text-slate-400" />
          <input
            ref={inputRef}
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Buscar aulas e questões em todas as matérias..."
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

        {/* Scope + Subject Filters */}
        <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-200 bg-slate-50/80 px-4 py-2 dark:border-slate-800 dark:bg-[#090D16]">
          <div className="flex items-center gap-1.5">
            {(
              [
                { id: 'all', label: `Tudo (${counts.all})` },
                { id: 'lesson', label: `Aulas (${counts.lesson})` },
                { id: 'question', label: `Questões (${counts.question})` },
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

          {loadedSubjects.length > 1 && (
            <div className="flex flex-wrap items-center gap-1">
              <button
                type="button"
                onClick={() => setSubjectFilter('all')}
                className={`rounded px-2 py-0.5 font-mono text-[11px] font-semibold ${
                  subjectFilter === 'all'
                    ? 'bg-slate-800 text-white dark:bg-slate-700'
                    : 'text-slate-500 hover:text-slate-800 dark:text-slate-400'
                }`}
              >
                Todas
              </button>
              {loadedSubjects.map((s) => (
                <button
                  key={s.key}
                  type="button"
                  onClick={() => setSubjectFilter(s.key)}
                  className={`rounded border px-2 py-0.5 font-mono text-[11px] font-bold ${
                    subjectFilter === s.key
                      ? s.accent.badge
                      : 'border-transparent text-slate-500 hover:text-slate-800 dark:text-slate-400'
                  }`}
                >
                  {s.code}
                </button>
              ))}
            </div>
          )}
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
                    onSelectLesson(item.subjectKey, item.moduleKey, item.targetId);
                  } else {
                    onSelectQuestion(item.subjectKey, item.moduleKey, item.targetId);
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
                    <div className="flex flex-wrap items-center gap-1.5">
                      <span
                        className={`rounded border px-1.5 py-0.5 font-mono text-[10px] font-bold ${item.subjectBadgeClass}`}
                      >
                        {item.subjectCode}
                      </span>
                      <span className="text-[11px] font-semibold text-blue-600 dark:text-blue-400">
                        {item.moduleLabel}
                      </span>
                    </div>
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
