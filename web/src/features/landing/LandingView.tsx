import { ArrowRight, BookOpen, Code2, Cpu, FileCheck2, GraduationCap, ListChecks } from 'lucide-react';
import type { SubjectHubProgress } from '../../hooks/useStudyAnalytics';
import type { StudyProgressState, SubjectKey } from '../../types/study';
import { PublicHeader } from '../../components/layout/PublicHeader';
import { ProgressBar } from '../../components/ui/ProgressBar';
import { SubjectIcon } from '../../components/ui/SubjectIcon';
import { HeroPointerStage } from './HeroPointerStage';

interface LandingViewProps {
  hubProgress: SubjectHubProgress[];
  progress: StudyProgressState;
  onToggleTheme: () => void;
  onEnterStudentArea: (subjectKey?: SubjectKey) => void;
  onOpenPlayground: () => void;
  onOpenSimulados: () => void;
}

/**
 * Public Hub showcase featuring all 5 ADS subjects across 1st and 2nd semesters.
 */
export function LandingView({
  hubProgress,
  progress,
  onToggleTheme,
  onEnterStudentArea,
  onOpenPlayground,
  onOpenSimulados,
}: LandingViewProps) {
  const readySubjects = hubProgress.filter((s) => s.meta.ready);
  const totalTopicsReady = readySubjects.reduce((acc, s) => acc + s.totalTopics, 0);
  const totalMcqsReady = readySubjects.reduce((acc, s) => acc + s.totalMcqs, 0);
  const totalSimuladosReady = readySubjects.reduce((acc, s) => acc + s.simuladosCount, 0);

  const hasSessionProgress =
    progress.completedTopics.length > 0 ||
    Object.keys(progress.answeredMcqs).length > 0 ||
    Boolean(progress.lastVisited);

  return (
    <div className="flex min-h-screen flex-col bg-slate-50 text-slate-900 dark:bg-[#090D16] dark:text-slate-100">
      <PublicHeader
        theme={progress.theme}
        hasSessionProgress={hasSessionProgress}
        onToggleTheme={onToggleTheme}
        onEnterStudentArea={() => onEnterStudentArea(progress.activeSubject)}
        onOpenPlayground={onOpenPlayground}
      />

      <main className="mx-auto w-full max-w-7xl flex-1 space-y-16 px-4 py-10 sm:px-6 lg:px-8 lg:py-14">
        {/* Hero Split */}
        <section className="grid grid-cols-1 items-stretch gap-8 lg:grid-cols-12">
          <div className="flex flex-col justify-between rounded-2xl border border-slate-200 bg-white p-7 sm:p-10 lg:col-span-7 dark:border-slate-800 dark:bg-[#0E1422]">
            <div>
              <span className="inline-flex items-center gap-2 rounded-full border border-blue-500/30 bg-blue-50 px-3 py-1 text-xs font-semibold text-blue-700 dark:bg-blue-950/50 dark:text-blue-300">
                IFAM TADS · Plataforma Multimateria (1º & 2º Período)
              </span>

              <h1 className="mt-4 text-3xl font-bold tracking-tight text-slate-900 sm:text-4xl lg:text-[2.8rem] lg:leading-[1.1] dark:text-slate-50">
                Domine computação enxergando memória, estruturas, dados e modelos na prática
              </h1>

              <p className="mt-4 max-w-2xl text-base leading-relaxed text-slate-600 dark:text-slate-300">
                Um hub preparatório estruturado por matéria — começando com ATP completo em C e
                expandindo para o 2º período (ED, MPIBD, POO e PE) com rastreio animado, questões
                comentadas, simulados cronometrados e playgrounds locais.
              </p>

              {/* Proof Metrics Grid */}
              <div className="mt-7 grid grid-cols-2 gap-3 sm:grid-cols-4">
                <div className="rounded-xl border border-slate-200 bg-slate-50/80 p-3.5 dark:border-slate-800 dark:bg-[#090D16]">
                  <p className="font-mono text-xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
                    {totalTopicsReady}
                  </p>
                  <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
                    Aulas publicadas
                  </p>
                </div>
                <div className="rounded-xl border border-slate-200 bg-slate-50/80 p-3.5 dark:border-slate-800 dark:bg-[#090D16]">
                  <p className="font-mono text-xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
                    {totalMcqsReady}
                  </p>
                  <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
                    Questões A–E
                  </p>
                </div>
                <div className="rounded-xl border border-slate-200 bg-slate-50/80 p-3.5 dark:border-slate-800 dark:bg-[#090D16]">
                  <p className="font-mono text-xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
                    {totalSimuladosReady}
                  </p>
                  <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
                    Simulados oficiais
                  </p>
                </div>
                <div className="rounded-xl border border-slate-200 bg-slate-50/80 p-3.5 dark:border-slate-800 dark:bg-[#090D16]">
                  <p className="font-mono text-xl font-bold text-blue-600 dark:text-blue-400">
                    5 matérias
                  </p>
                  <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
                    Hub 1º & 2º Período
                  </p>
                </div>
              </div>
            </div>

            <div className="mt-8 flex flex-wrap items-center gap-3">
              <button
                type="button"
                onClick={() => onEnterStudentArea(progress.activeSubject)}
                className="inline-flex min-h-[46px] items-center gap-2 rounded-xl bg-blue-600 px-6 py-3 text-sm font-semibold text-white hover:bg-blue-500 transition-colors whitespace-nowrap"
              >
                <span>{hasSessionProgress ? 'Entrar na Área do Aluno' : 'Acessar Área de Estudos'}</span>
                <ArrowRight className="h-4 w-4" />
              </button>

              <button
                type="button"
                onClick={onOpenPlayground}
                className="inline-flex min-h-[46px] items-center gap-2 rounded-xl border border-slate-200 bg-white px-5 py-3 text-sm font-semibold text-slate-800 hover:bg-slate-50 dark:border-slate-700 dark:bg-[#111829] dark:text-slate-100 dark:hover:bg-slate-800 transition-colors whitespace-nowrap"
              >
                <Code2 className="h-4 w-4 text-blue-600 dark:text-blue-400" />
                <span>Testar no Playground C</span>
              </button>
            </div>
          </div>

          <div className="lg:col-span-5">
            <HeroPointerStage />
          </div>
        </section>

        {/* 5-Subject Hub Grid */}
        <section id="vitrine-trilha" className="space-y-6">
          <div className="flex flex-wrap items-end justify-between gap-4 border-b border-slate-200 pb-4 dark:border-slate-800">
            <div>
              <p className="text-xs font-semibold text-blue-600 dark:text-blue-400">
                Catálogo de Disciplinas · Tecnologia em ADS (IFAM)
              </p>
              <h2 className="mt-1 text-2xl sm:text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
                5 Matérias em Trilha Progressiva
              </h2>
            </div>
            <button
              type="button"
              onClick={() => onEnterStudentArea('atp')}
              className="text-xs font-semibold text-blue-600 hover:underline dark:text-blue-400"
            >
              Entrar na área do aluno →
            </button>
          </div>

          <div className="grid grid-cols-1 gap-5 md:grid-cols-2 lg:grid-cols-3">
            {hubProgress.map(({ meta, totalTopics, completedTopics, topicPct, totalMcqs }) => (
              <article
                key={meta.key}
                className="flex flex-col justify-between overflow-hidden rounded-2xl border border-slate-200 bg-white transition-colors hover:border-slate-300 dark:border-slate-800 dark:bg-[#0E1422] dark:hover:border-slate-700"
              >
                <div className={`h-1 w-full ${meta.accent.bar}`} />
                <div className="flex flex-1 flex-col justify-between p-6">
                  <div>
                    <div className="flex items-center justify-between gap-2 text-xs">
                      <span
                        className={`inline-flex items-center gap-1.5 rounded-md border px-2 py-0.5 font-mono font-bold ${meta.accent.badge}`}
                      >
                        <SubjectIcon name={meta.icon} className="h-3.5 w-3.5" />
                        {meta.code} · {meta.period} Período
                      </span>
                      <span className="font-mono text-[11px] text-slate-500 dark:text-slate-400 tabular-nums">
                        {meta.ready ? 'Disponível' : 'Ementa & Grade'}
                      </span>
                    </div>

                    <h3 className="mt-3 text-lg font-bold text-slate-900 dark:text-slate-50">
                      {meta.title}
                    </h3>

                    <p className="mt-1.5 flex items-center gap-1.5 text-xs text-slate-500 dark:text-slate-400">
                      <GraduationCap className="h-3.5 w-3.5 shrink-0" />
                      <span className="truncate">{meta.teacher}</span>
                    </p>

                    <p className="mt-2.5 line-clamp-2 text-sm leading-relaxed text-slate-600 dark:text-slate-400">
                      {meta.objective}
                    </p>
                  </div>

                  <div className="mt-5 space-y-3.5">
                    <div className="space-y-1.5">
                      <div className="flex items-center justify-between font-mono text-[11px] text-slate-500 dark:text-slate-400">
                        <span>
                          {totalTopics} aulas · {totalMcqs} questões
                        </span>
                        <span className="font-bold text-slate-800 dark:text-slate-200 tabular-nums">
                          {meta.ready ? `${completedTopics}/${totalTopics} (${topicPct}%)` : '6 módulos'}
                        </span>
                      </div>
                      <ProgressBar
                        value={meta.ready ? topicPct : 0}
                        barClassName={meta.accent.bar}
                        height="xs"
                      />
                    </div>

                    <button
                      type="button"
                      onClick={() => onEnterStudentArea(meta.key)}
                      className="inline-flex min-h-[40px] w-full items-center justify-center gap-2 rounded-lg border border-slate-200 bg-slate-50 px-4 py-2 text-xs font-semibold text-slate-800 hover:border-blue-500/60 hover:bg-blue-50 hover:text-blue-700 dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-200 dark:hover:border-blue-500/60 dark:hover:text-blue-300 transition-colors"
                    >
                      <BookOpen className="h-3.5 w-3.5" />
                      <span>{meta.ready ? `Estudar ${meta.code}` : `Ver grade de ${meta.code}`}</span>
                    </button>
                  </div>
                </div>
              </article>
            ))}
          </div>
        </section>

        {/* Platform Pillars */}
        <section id="vitrine-recursos" className="grid grid-cols-1 gap-4 md:grid-cols-3">
          <button
            type="button"
            onClick={() => onEnterStudentArea('atp')}
            className="flex flex-col items-start rounded-2xl border border-slate-200 bg-white p-6 text-left transition-colors hover:border-blue-500/60 dark:border-slate-800 dark:bg-[#0E1422]"
          >
            <ListChecks className="h-5 w-5 text-blue-600 dark:text-blue-400" />
            <h3 className="mt-3 text-base font-bold text-slate-900 dark:text-slate-50">
              Banco Comentado + Simulado Rápido
            </h3>
            <p className="mt-1.5 text-sm leading-relaxed text-slate-600 dark:text-slate-400">
              Questões A–E comentadas alternativa por alternativa, itens Certo/Errado e problemas
              clássicos resolvidos passo a passo.
            </p>
          </button>

          <button
            type="button"
            onClick={onOpenSimulados}
            className="flex flex-col items-start rounded-2xl border border-slate-200 bg-white p-6 text-left transition-colors hover:border-blue-500/60 dark:border-slate-800 dark:bg-[#0E1422]"
          >
            <FileCheck2 className="h-5 w-5 text-blue-600 dark:text-blue-400" />
            <h3 className="mt-3 text-base font-bold text-slate-900 dark:text-slate-50">
              Simulados Oficiais Cronometrados
            </h3>
            <p className="mt-1.5 text-sm leading-relaxed text-slate-600 dark:text-slate-400">
              Provas completas com cronômetro de 2 horas, teste de mesa, caça aos bugs e corretor
              automático integrado.
            </p>
          </button>

          <button
            type="button"
            onClick={onOpenPlayground}
            className="flex flex-col items-start rounded-2xl border border-slate-200 bg-white p-6 text-left transition-colors hover:border-blue-500/60 dark:border-slate-800 dark:bg-[#0E1422]"
          >
            <Cpu className="h-5 w-5 text-blue-600 dark:text-blue-400" />
            <h3 className="mt-3 text-base font-bold text-slate-900 dark:text-slate-50">
              Sandboxes Interativos & Rastreio
            </h3>
            <p className="mt-1.5 text-sm leading-relaxed text-slate-600 dark:text-slate-400">
              Visualize Stack/Heap, padding de Struct vs. Union, cursores de fseek e execute código
              diretamente no navegador.
            </p>
          </button>
        </section>
      </main>

      <footer className="border-t border-slate-200 bg-white py-7 dark:border-slate-800/90 dark:bg-[#090D16]">
        <div className="mx-auto flex max-w-7xl flex-col items-start justify-between gap-3 px-4 text-xs text-slate-500 sm:flex-row sm:items-center sm:px-6 lg:px-8 dark:text-slate-400">
          <p>ADS Study Hub · Plataforma Multimateria de Estudos (IFAM TADS)</p>
          <button
            type="button"
            onClick={() => onEnterStudentArea(progress.activeSubject)}
            className="font-semibold text-blue-600 hover:underline dark:text-blue-400"
          >
            Acessar Área do Aluno →
          </button>
        </div>
      </footer>
    </div>
  );
}
