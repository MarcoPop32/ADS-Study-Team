import { AlertCircle, Award, BarChart3, Flame, PlayCircle, RotateCcw } from 'lucide-react';
import type {
  AppSection,
  NormalizedSubjectData,
  StudyProgressState,
  SubjectKey,
  SubjectMeta,
} from '../../types/study';
import { useStudyAnalytics } from '../../hooks/useStudyAnalytics';
import { ProgressBar } from '../../components/ui/ProgressBar';

interface PerformanceViewProps {
  subject: SubjectMeta;
  data: NormalizedSubjectData;
  subjectDataMap: Partial<Record<SubjectKey, NormalizedSubjectData>>;
  progress: StudyProgressState;
  onOpenModule: (moduleKey: string, topicId?: string) => void;
  onOpenWrongQuestions: (moduleKey: string) => void;
  onNavigate: (section: AppSection) => void;
}

export function PerformanceView({
  subject,
  data,
  subjectDataMap,
  progress,
  onOpenModule,
  onOpenWrongQuestions,
  onNavigate,
}: PerformanceViewProps) {
  const analytics = useStudyAnalytics(subject.key, data, subjectDataMap, progress);

  return (
    <div className="space-y-8">
      <div className="border-b border-slate-200 pb-5 dark:border-slate-800">
        <p className={`text-xs font-semibold ${subject.accent.text}`}>
          Diagnóstico Individual · Estatísticas e Revisão ({subject.code})
        </p>
        <h1 className="mt-1 text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
          Meu Desempenho em {subject.shortTitle}
        </h1>
        <p className="mt-2 max-w-2xl text-sm text-slate-600 dark:text-slate-400">
          Acompanhe sua evolução aula a aula, taxa de acerto por módulo em {subject.code} e
          histórico de simulados oficiais.
        </p>
      </div>

      {/* Summary KPIs */}
      <div className="grid grid-cols-2 gap-4 lg:grid-cols-4">
        <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]">
          <div className="flex items-center justify-between text-xs text-slate-500 dark:text-slate-400">
            <span>Ofensiva atual</span>
            <Flame className="h-4 w-4 text-amber-500" />
          </div>
          <p className="mt-2 font-mono text-2xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
            {progress.streakDays} dia(s)
          </p>
          <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
            Nível {analytics.level} · {progress.xp} XP
          </p>
        </div>

        <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]">
          <div className="flex items-center justify-between text-xs text-slate-500 dark:text-slate-400">
            <span>Trilha {subject.code}</span>
            <BarChart3 className="h-4 w-4 text-blue-500" />
          </div>
          <p className="mt-2 font-mono text-2xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
            {analytics.overallPct}%
          </p>
          <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
            {analytics.completedCount} de {analytics.totalTopics} aulas
          </p>
        </div>

        <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]">
          <div className="flex items-center justify-between text-xs text-slate-500 dark:text-slate-400">
            <span>Precisão nas A–E</span>
            <Award className="h-4 w-4 text-emerald-500" />
          </div>
          <p className="mt-2 font-mono text-2xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
            {analytics.totalAnsweredMcqs > 0 ? `${analytics.overallAccuracyPct}%` : '—'}
          </p>
          <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
            {analytics.totalCorrectMcqs} acertos · {analytics.totalWrongMcqs} erros
          </p>
        </div>

        <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]">
          <div className="flex items-center justify-between text-xs text-slate-500 dark:text-slate-400">
            <span>Certo / Errado</span>
            <AlertCircle className="h-4 w-4 text-violet-500" />
          </div>
          <p className="mt-2 font-mono text-2xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
            {analytics.ceCorrectCount}/{analytics.ceAnsweredCount}
          </p>
          <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
            de {analytics.ceTotalCount} itens oficiais
          </p>
        </div>
      </div>

      {/* Accuracy Breakdown by Module */}
      <section className="rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422]">
        <h2 className="text-lg font-bold text-slate-900 dark:text-slate-50">
          Desempenho Detalhado por Tópico ({subject.code})
        </h2>
        <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
          Identifique onde concentrar revisões antes das provas.
        </p>

        <div className="mt-5 grid grid-cols-1 gap-4 md:grid-cols-2">
          {analytics.moduleStats.map((mod) => (
            <div
              key={mod.meta.key}
              className="rounded-xl border border-slate-200 bg-slate-50/70 p-4 dark:border-slate-800 dark:bg-[#090D16]"
            >
              <div className="flex items-center justify-between gap-2">
                <div>
                  <span className={`font-mono text-[11px] font-bold ${mod.meta.accentText}`}>
                    Módulo {mod.meta.order}
                  </span>
                  <h3 className="text-sm font-bold text-slate-900 dark:text-slate-100">
                    {mod.meta.title}
                  </h3>
                </div>
                <span className="font-mono text-sm font-bold tabular-nums text-slate-900 dark:text-slate-50">
                  {mod.answeredMcqs > 0 ? `${mod.accuracyPct}%` : 'Sem dados'}
                </span>
              </div>

              <div className="mt-3 space-y-2 text-xs">
                <div>
                  <div className="mb-1 flex justify-between text-slate-500 dark:text-slate-400">
                    <span>Aulas assistidas</span>
                    <span className="font-mono tabular-nums">
                      {mod.doneTopics}/{mod.totalTopics} ({mod.topicPct}%)
                    </span>
                  </div>
                  <ProgressBar value={mod.topicPct} barClassName={mod.meta.accentBar} height="xs" />
                </div>

                <div>
                  <div className="mb-1 flex justify-between text-slate-500 dark:text-slate-400">
                    <span>Acertos em questões</span>
                    <span className="font-mono tabular-nums">
                      {mod.correctMcqs}/{mod.answeredMcqs} respondidas
                    </span>
                  </div>
                  <ProgressBar
                    value={mod.answeredMcqs > 0 ? mod.accuracyPct : 0}
                    barClassName={
                      mod.accuracyPct >= 70
                        ? 'bg-emerald-500'
                        : mod.answeredMcqs > 0
                          ? 'bg-amber-500'
                          : 'bg-slate-400'
                    }
                    height="xs"
                  />
                </div>
              </div>

              <div className="mt-3.5 flex flex-wrap gap-2">
                <button
                  type="button"
                  onClick={() => onOpenModule(mod.meta.key, mod.nextPendingTopic?.id)}
                  className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-100 dark:border-slate-700 dark:bg-[#0E1422] dark:text-slate-200"
                >
                  <PlayCircle className="h-3.5 w-3.5" />
                  Estudar módulo
                </button>
                {mod.wrongMcqs > 0 && (
                  <button
                    type="button"
                    onClick={() => onOpenWrongQuestions(mod.meta.key)}
                    className="inline-flex items-center gap-1.5 rounded-lg border border-rose-300 bg-rose-50 px-3 py-1.5 text-xs font-semibold text-rose-700 hover:bg-rose-100 dark:border-rose-800 dark:bg-rose-950/40 dark:text-rose-300"
                  >
                    <RotateCcw className="h-3.5 w-3.5" />
                    Revisar {mod.wrongMcqs} erro(s)
                  </button>
                )}
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Simulados History */}
      <section className="rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-[#0E1422]">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="text-lg font-bold text-slate-900 dark:text-slate-50">
              Histórico e Evolução nos Simulados ({subject.code})
            </h2>
            <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
              {analytics.simuladosSummary.count > 0
                ? `${analytics.simuladosSummary.count} tentativa(s) · Média ${analytics.simuladosSummary.avgPct}% · Melhor nota ${analytics.simuladosSummary.bestPct}%`
                : `Seus resultados dos ${analytics.simuladosCount} simulados oficiais ficarão registrados aqui.`}
            </p>
          </div>
          <button
            type="button"
            onClick={() => onNavigate('simulados')}
            className="rounded-lg bg-blue-600 px-4 py-2 text-xs font-semibold text-white hover:bg-blue-500"
          >
            Ir para Simulados
          </button>
        </div>

        {analytics.simuladosSummary.history.length > 0 && (
          <div className="mt-5 space-y-2.5">
            {analytics.simuladosSummary.history.map((att) => (
              <div
                key={att.id}
                className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50/70 px-4 py-3 dark:border-slate-800 dark:bg-[#090D16]"
              >
                <div>
                  <p className="text-[11px] font-semibold text-blue-600 dark:text-blue-400">
                    {att.groupLabel} · {new Date(att.finishedAt).toLocaleDateString('pt-BR')}
                  </p>
                  <p className="text-sm font-bold text-slate-900 dark:text-slate-100">
                    {att.title}
                  </p>
                </div>
                <div className="text-right font-mono">
                  <p className="text-sm font-bold tabular-nums text-slate-900 dark:text-slate-50">
                    {att.earned.toFixed(2).replace('.', ',')} / {att.max.toFixed(1).replace('.', ',')} pts
                  </p>
                  <p
                    className={`text-xs font-semibold tabular-nums ${
                      att.pct >= 70
                        ? 'text-emerald-600 dark:text-emerald-400'
                        : 'text-amber-600 dark:text-amber-400'
                    }`}
                  >
                    {att.pct}% de aproveitamento
                  </p>
                </div>
              </div>
            ))}
          </div>
        )}
      </section>
    </div>
  );
}
