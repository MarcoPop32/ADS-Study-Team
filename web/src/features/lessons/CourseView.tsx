import { useEffect, useMemo, useState } from 'react';
import {
  AlertTriangle,
  ArrowLeft,
  ArrowRight,
  CheckCircle2,
  ListChecks,
  Maximize2,
  Minimize2,
  Search,
} from 'lucide-react';
import {
  isTopicDone,
  type NormalizedSubjectData,
  type StudyProgressState,
  type SubjectLanguage,
  type SubjectMeta,
} from '../../types/study';
import { sanitizeStudyHtml } from '../../utils/safeHtml';
import { CodeBlock } from '../../components/ui/CodeBlock';
import { ProgressBar } from '../../components/ui/ProgressBar';
import { MemoryTracer } from './MemoryTracer';

interface CourseViewProps {
  subject: SubjectMeta;
  data: NormalizedSubjectData;
  moduleKey: string;
  initialTopicId?: string;
  progress: StudyProgressState;
  onChangeModule: (moduleKey: string, topicId?: string) => void;
  onToggleComplete: (moduleKey: string, topicId: string) => void;
  onOpenInPlayground: (code: string) => void;
  onOpenQuestions: (moduleKey: string) => void;
  onTrackVisit: (moduleKey: string, topicId: string, label: string) => void;
}

const FILE_EXT_BY_LANG: Record<SubjectLanguage, string> = {
  c: 'c',
  java: 'java',
  sql: 'sql',
  math: 'txt',
};

export function CourseView({
  subject,
  data,
  moduleKey,
  initialTopicId,
  progress,
  onChangeModule,
  onToggleComplete,
  onOpenInPlayground,
  onOpenQuestions,
  onTrackVisit,
}: CourseViewProps) {
  const [sidebarQuery, setSidebarQuery] = useState('');
  const [onlyPending, setOnlyPending] = useState(false);
  const [focusMode, setFocusMode] = useState(false);
  const [lessonTab, setLessonTab] = useState<'completa' | 'codigo' | 'rastreio'>('completa');
  const [selectedTopicId, setSelectedTopicId] = useState<string | undefined>(initialTopicId);

  useEffect(() => {
    setSelectedTopicId(initialTopicId);
  }, [initialTopicId, moduleKey, subject.key]);

  const activeModMeta =
    subject.modules.find((m) => m.key === moduleKey) ?? subject.modules[0];
  const resolvedModKey = activeModMeta?.key ?? moduleKey;
  const topics = data.modules[resolvedModKey] ?? [];

  const filteredTopics = useMemo(() => {
    const q = sidebarQuery.trim().toLowerCase();
    return topics.filter((t) => {
      if (onlyPending && isTopicDone(progress.completedTopics, subject.key, resolvedModKey, t.id)) {
        return false;
      }
      if (!q) return true;
      return (
        t.title.toLowerCase().includes(q) ||
        t.num.toLowerCase().includes(q) ||
        t.summary.toLowerCase().includes(q)
      );
    });
  }, [topics, sidebarQuery, onlyPending, progress.completedTopics, subject.key, resolvedModKey]);

  const activeTopic = useMemo(() => {
    if (!topics.length) return null;
    return topics.find((t) => t.id === selectedTopicId) ?? topics[0];
  }, [topics, selectedTopicId]);

  const activeIndex = activeTopic ? topics.findIndex((t) => t.id === activeTopic.id) : -1;

  const doneInModule = topics.filter((t) =>
    isTopicDone(progress.completedTopics, subject.key, resolvedModKey, t.id),
  ).length;
  const modPct = topics.length > 0 ? Math.round((doneInModule / topics.length) * 100) : 0;

  useEffect(() => {
    if (activeTopic && activeModMeta) {
      onTrackVisit(
        resolvedModKey,
        activeTopic.id,
        `${activeModMeta.shortTitle} · ${activeTopic.num} ${activeTopic.title}`,
      );
    }
  }, [activeTopic, resolvedModKey, activeModMeta, onTrackVisit]);

  const handleSelectTopic = (id: string) => {
    setSelectedTopicId(id);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const ext = FILE_EXT_BY_LANG[activeTopic?.language ?? subject.language] ?? 'c';

  return (
    <div className="space-y-6">
      {/* Top Module Curriculum Ribbon */}
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-200 pb-4 dark:border-slate-800">
        <div className="flex flex-wrap items-center gap-1.5">
          {subject.modules.map((m) => {
            const isCurr = m.key === resolvedModKey;
            return (
              <button
                key={m.key}
                type="button"
                onClick={() => {
                  onChangeModule(m.key);
                  setSidebarQuery('');
                  setLessonTab('completa');
                }}
                className={`inline-flex min-h-[38px] items-center gap-2 rounded-lg px-3.5 py-1.5 text-xs font-semibold transition-colors whitespace-nowrap shrink-0 ${
                  isCurr
                    ? 'bg-slate-900 text-white dark:bg-blue-600 dark:text-white'
                    : 'border border-slate-200 bg-white text-slate-600 hover:bg-slate-100 hover:text-slate-900 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300 dark:hover:bg-slate-800'
                }`}
              >
                <span className="font-mono text-[11px] opacity-75">{m.order}</span>
                <span>{m.shortTitle}</span>
              </button>
            );
          })}
        </div>

        {activeModMeta && (
          <button
            type="button"
            onClick={() => onOpenQuestions(resolvedModKey)}
            className="inline-flex min-h-[38px] items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3.5 py-1.5 text-xs font-semibold text-slate-700 hover:border-blue-500/60 hover:text-blue-600 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-200 dark:hover:text-blue-400 whitespace-nowrap shrink-0 transition-colors"
          >
            <ListChecks className="h-3.5 w-3.5" />
            Praticar questões de {activeModMeta.shortTitle}
          </button>
        )}
      </div>

      {/* Focused Classroom Split Layout */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 items-start">
        {/* Module Playlist Sidebar */}
        {!focusMode && activeModMeta && (
          <aside className="lg:col-span-4 xl:col-span-3 lg:sticky lg:top-20 min-w-0 overflow-hidden rounded-2xl border border-slate-200 bg-white dark:border-slate-800 dark:bg-[#0E1422]">
            <div className={`h-1 w-full ${activeModMeta.accentBar}`} />
            <div className="p-4">
              <div className="flex items-start justify-between gap-2">
                <div className="min-w-0">
                  <p className={`font-mono text-[11px] font-bold ${activeModMeta.accentText}`}>
                    Módulo {activeModMeta.order} · {activeModMeta.front.toUpperCase()}
                  </p>
                  <h2 className="mt-0.5 text-base font-bold text-slate-900 dark:text-slate-50">
                    {activeModMeta.title}
                  </h2>
                </div>
                <span className="font-mono text-xs font-semibold tabular-nums text-slate-500 dark:text-slate-400">
                  {modPct}%
                </span>
              </div>

              <div className="mt-3">
                <ProgressBar value={modPct} barClassName={activeModMeta.accentBar} height="sm" />
              </div>
              <p className="mt-1.5 font-mono text-[11px] tabular-nums text-slate-500 dark:text-slate-400">
                {doneInModule} de {topics.length} aulas concluídas
              </p>

              {/* Search + Pending filter */}
              <div className="mt-4 space-y-2.5 border-t border-slate-200 pt-3.5 dark:border-slate-800">
                <div className="relative">
                  <Search className="pointer-events-none absolute left-3 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-slate-400" />
                  <input
                    type="text"
                    value={sidebarQuery}
                    onChange={(e) => setSidebarQuery(e.target.value)}
                    placeholder="Filtrar aulas do módulo..."
                    className="w-full rounded-lg border border-slate-200 bg-slate-50 py-2 pl-8 pr-3 text-xs text-slate-900 placeholder:text-slate-400 focus:border-blue-500 focus:bg-white focus:outline-none dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-100"
                  />
                </div>

                <label className="flex cursor-pointer items-center gap-2 text-xs text-slate-600 dark:text-slate-400">
                  <input
                    type="checkbox"
                    checked={onlyPending}
                    onChange={(e) => setOnlyPending(e.target.checked)}
                    className="h-4 w-4 rounded border-slate-300 text-blue-600 focus:ring-blue-500"
                  />
                  <span>Mostrar apenas pendentes</span>
                </label>
              </div>

              {/* Lesson Playlist */}
              <nav
                aria-label="Lista de aulas do módulo"
                className="thin-scroll mt-3 max-h-[58vh] space-y-1 overflow-y-auto pr-1"
              >
                {filteredTopics.length === 0 ? (
                  <p className="py-6 text-center text-xs text-slate-500 dark:text-slate-400">
                    Nenhuma aula encontrada com este filtro.
                  </p>
                ) : (
                  filteredTopics.map((item) => {
                    const isCurr = activeTopic?.id === item.id;
                    const isDone = isTopicDone(
                      progress.completedTopics,
                      subject.key,
                      resolvedModKey,
                      item.id,
                    );
                    return (
                      <button
                        key={item.id}
                        type="button"
                        onClick={() => handleSelectTopic(item.id)}
                        className={`flex w-full items-start gap-2.5 rounded-lg px-3 py-2.5 text-left text-xs transition-colors ${
                          isCurr
                            ? 'bg-blue-50 font-semibold text-blue-900 dark:bg-blue-950/60 dark:text-blue-200'
                            : 'text-slate-700 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-slate-800/70'
                        }`}
                      >
                        <span
                          className={`mt-0.5 shrink-0 font-mono text-[11px] tabular-nums ${
                            isDone
                              ? 'font-bold text-emerald-600 dark:text-emerald-400'
                              : isCurr
                                ? 'font-bold text-blue-600 dark:text-blue-400'
                                : 'text-slate-400 dark:text-slate-500'
                          }`}
                        >
                          {isDone ? '✓' : item.num}
                        </span>
                        <span className="line-clamp-2 leading-snug">{item.title}</span>
                      </button>
                    );
                  })
                )}
              </nav>
            </div>
          </aside>
        )}

        {/* Main Lesson Content Stage */}
        <div className={`${focusMode ? 'lg:col-span-12' : 'lg:col-span-8 xl:col-span-9'} min-w-0`}>
          {activeTopic && activeModMeta && (
            <article className="min-w-0 max-w-full overflow-hidden space-y-7 rounded-2xl border border-slate-200 bg-white p-6 sm:p-8 dark:border-slate-800 dark:bg-[#0E1422]">
              {/* Lesson Header */}
              <div className="space-y-4 border-b border-slate-200 pb-6 dark:border-slate-800">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <p className="text-xs font-medium text-slate-500 dark:text-slate-400">
                    {activeModMeta.frontLabel} · Aula {activeTopic.num} · {activeTopic.pdfRef}
                  </p>
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      onClick={() => setFocusMode((f) => !f)}
                      className="hidden lg:inline-flex min-h-[36px] items-center gap-1.5 rounded-lg border border-slate-200 bg-slate-50 px-3 py-1.5 text-xs font-medium text-slate-700 hover:bg-slate-100 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-300 dark:hover:bg-slate-800 whitespace-nowrap"
                    >
                      {focusMode ? (
                        <>
                          <Minimize2 className="h-3.5 w-3.5" />
                          Mostrar índice
                        </>
                      ) : (
                        <>
                          <Maximize2 className="h-3.5 w-3.5" />
                          Foco total
                        </>
                      )}
                    </button>

                    <button
                      type="button"
                      onClick={() => onToggleComplete(resolvedModKey, activeTopic.id)}
                      className={`inline-flex min-h-[36px] items-center gap-1.5 rounded-lg border px-3.5 py-1.5 text-xs font-semibold transition-colors whitespace-nowrap shrink-0 ${
                        isTopicDone(
                          progress.completedTopics,
                          subject.key,
                          resolvedModKey,
                          activeTopic.id,
                        )
                          ? 'border-emerald-500/60 bg-emerald-50 text-emerald-800 dark:border-emerald-700 dark:bg-emerald-950/50 dark:text-emerald-300'
                          : 'border-slate-200 bg-white text-slate-700 hover:bg-slate-50 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200 dark:hover:bg-slate-800'
                      }`}
                    >
                      <CheckCircle2 className="h-4 w-4" />
                      {isTopicDone(
                        progress.completedTopics,
                        subject.key,
                        resolvedModKey,
                        activeTopic.id,
                      )
                        ? 'Aula concluída'
                        : 'Concluir aula'}
                    </button>
                  </div>
                </div>

                <div>
                  <h1 className="text-2xl font-bold tracking-tight text-slate-900 sm:text-3xl dark:text-slate-50">
                    {activeTopic.title}
                  </h1>
                  <p
                    className="study-prose mt-2.5 text-base leading-relaxed text-slate-600 dark:text-slate-300"
                    dangerouslySetInnerHTML={{ __html: sanitizeStudyHtml(activeTopic.summary) }}
                  />
                </div>

                {/* Lesson View Switcher */}
                <div className="flex max-w-full flex-wrap sm:inline-flex rounded-lg border border-slate-200 bg-slate-50 p-1 dark:border-slate-800 dark:bg-[#090D16]">
                  {(
                    [
                      { id: 'completa', label: 'Aula completa' },
                      { id: 'codigo', label: 'Código & síntese' },
                      { id: 'rastreio', label: 'Rastreio animado' },
                    ] as const
                  ).map((tb) => (
                    <button
                      key={tb.id}
                      type="button"
                      onClick={() => setLessonTab(tb.id)}
                      className={`rounded-md px-3.5 py-1.5 text-xs font-semibold transition-colors whitespace-nowrap ${
                        lessonTab === tb.id
                          ? 'bg-white text-slate-900 shadow-xs dark:bg-blue-600 dark:text-white'
                          : 'text-slate-600 hover:text-slate-900 dark:text-slate-400 dark:hover:text-slate-100'
                      }`}
                    >
                      {tb.label}
                    </button>
                  ))}
                </div>
              </div>

              {/* 1. Conteúdo da aula (Teoria + Diagrama Estrutural da RAM) */}
              {lessonTab === 'completa' && (
                <>
                  <div
                    className="study-prose text-slate-700 dark:text-slate-300"
                    dangerouslySetInnerHTML={{
                      __html: sanitizeStudyHtml(activeTopic.conceptHtml),
                    }}
                  />

                  {activeTopic.memoryDiagram && activeTopic.memoryDiagram.cells && (
                    <div className="rounded-xl border border-slate-200 bg-slate-50/70 p-5 dark:border-slate-800 dark:bg-[#0A0F1C]">
                      <p className="text-xs font-semibold text-slate-700 dark:text-slate-200">
                        Diagrama Estrutural da Memória RAM
                      </p>
                      {activeTopic.memoryDiagram.caption && (
                        <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
                          {activeTopic.memoryDiagram.caption}
                        </p>
                      )}
                      <div className="mt-3.5 grid grid-cols-1 gap-2.5 sm:grid-cols-2 md:grid-cols-3">
                        {activeTopic.memoryDiagram.cells.map((cell, idx) => (
                          <div
                            key={idx}
                            className="rounded-lg border border-slate-200 bg-white p-3 dark:border-slate-800 dark:bg-[#111829]"
                          >
                            <div className="flex items-center justify-between font-mono text-[11px] text-slate-500 dark:text-slate-400">
                              <span>{cell.tag ?? cell.label ?? `Célula ${idx}`}</span>
                              {cell.addr && <span className="tabular-nums">{cell.addr}</span>}
                            </div>
                            <p className="mt-1 font-mono text-sm font-bold tabular-nums text-slate-900 dark:text-slate-50">
                              {String(cell.val ?? '')}
                            </p>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </>
              )}

              {/* 2. Código / Resolução para demonstração */}
              {(lessonTab === 'completa' || lessonTab === 'codigo') && (
                <div className="space-y-2.5">
                  <h3 className="text-base font-bold text-slate-900 dark:text-slate-50">
                    {subject.language === 'math'
                      ? 'Resolução Estruturada Passo a Passo'
                      : `Implementação Comentada em ${subject.language.toUpperCase()}`}
                  </h3>
                  <CodeBlock
                    code={activeTopic.code}
                    filename={`aula_${activeTopic.num.replace('.', '_')}.${ext}`}
                    onOpenPlayground={onOpenInPlayground}
                  />
                </div>
              )}

              {/* 3. Rastreio animado na memória */}
              {(lessonTab === 'completa' || lessonTab === 'rastreio') &&
                (activeTopic.tracers && activeTopic.tracers.length > 0 ? (
                  <MemoryTracer key={activeTopic.id} tracers={activeTopic.tracers} />
                ) : (
                  lessonTab === 'rastreio' && (
                    <div className="rounded-xl border border-dashed border-slate-300 bg-slate-50/70 p-6 text-center text-sm text-slate-500 dark:border-slate-700 dark:bg-[#0A0F1C] dark:text-slate-400">
                      Esta aula não possui rastreio animado interativo. Consulte o conteúdo e o
                      código na aba &ldquo;Aula completa&rdquo;.
                    </div>
                  )
                ))}

              {/* 4. Síntese e alerta (Lógica Passo a Passo + Pegadinha de Prova) */}
              {(lessonTab === 'completa' || lessonTab === 'codigo') && (
                <>
                  {activeTopic.logicSteps.length > 0 && (
                    <div className="space-y-3">
                      <h3 className="text-base font-bold text-slate-900 dark:text-slate-50">
                        Raciocínio Passo a Passo
                      </h3>
                      <ol className="space-y-2">
                        {activeTopic.logicSteps.map((st, idx) => (
                          <li
                            key={idx}
                            className="flex items-start gap-3 rounded-xl border border-slate-200/80 bg-slate-50/70 p-4 text-sm leading-relaxed text-slate-700 dark:border-slate-800 dark:bg-[#0A0F1C] dark:text-slate-300"
                          >
                            <span className="pt-0.5 font-mono text-xs font-bold tabular-nums text-blue-600 dark:text-blue-400">
                              {String(idx + 1).padStart(2, '0')}.
                            </span>
                            <span
                              className="study-prose flex-1"
                              dangerouslySetInnerHTML={{ __html: sanitizeStudyHtml(st) }}
                            />
                          </li>
                        ))}
                      </ol>
                    </div>
                  )}

                  {activeTopic.pitfall && (
                    <div className="rounded-xl border border-amber-300/80 bg-amber-50/70 p-5 dark:border-amber-800/70 dark:bg-amber-950/25">
                      <div className="flex items-center gap-2 text-xs font-bold text-amber-800 dark:text-amber-300">
                        <AlertTriangle className="h-4 w-4 shrink-0" />
                        <span>Atenção — Pegadinha de Prova {subject.code}</span>
                      </div>
                      <div
                        className="study-prose mt-2 text-sm leading-relaxed text-amber-950 dark:text-amber-100/90"
                        dangerouslySetInnerHTML={{
                          __html: sanitizeStudyHtml(activeTopic.pitfall),
                        }}
                      />
                    </div>
                  )}
                </>
              )}

              {/* Bottom Lesson Progression Footer */}
              <div className="flex flex-wrap items-center justify-between gap-3 border-t border-slate-200 pt-5 dark:border-slate-800">
                <button
                  type="button"
                  disabled={activeIndex <= 0}
                  onClick={() => activeIndex > 0 && handleSelectTopic(topics[activeIndex - 1].id)}
                  className="inline-flex min-h-[42px] items-center gap-2 rounded-lg border border-slate-200 bg-white px-4 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 disabled:opacity-40 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200 dark:hover:bg-slate-800 whitespace-nowrap"
                >
                  <ArrowLeft className="h-3.5 w-3.5" />
                  Anterior
                </button>

                <button
                  type="button"
                  onClick={() => {
                    if (
                      !isTopicDone(
                        progress.completedTopics,
                        subject.key,
                        resolvedModKey,
                        activeTopic.id,
                      )
                    ) {
                      onToggleComplete(resolvedModKey, activeTopic.id);
                    }
                    if (activeIndex < topics.length - 1) {
                      handleSelectTopic(topics[activeIndex + 1].id);
                    }
                  }}
                  className="inline-flex min-h-[42px] items-center gap-2 rounded-lg bg-blue-600 px-5 py-2 text-xs font-semibold text-white hover:bg-blue-500 whitespace-nowrap transition-colors"
                >
                  {activeIndex < topics.length - 1 ? (
                    <>
                      Concluir e ir para próxima aula
                      <ArrowRight className="h-3.5 w-3.5" />
                    </>
                  ) : (
                    <>
                      <CheckCircle2 className="h-4 w-4" />
                      Finalizar módulo
                    </>
                  )}
                </button>
              </div>
            </article>
          )}
        </div>
      </div>
    </div>
  );
}
