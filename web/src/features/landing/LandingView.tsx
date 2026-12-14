import { ArrowRight, BookOpen, Code2, Cpu, FileCheck2, ListChecks } from 'lucide-react';
import {
  ATP_MODULES,
  type Atp1Dataset,
  type Atp2Dataset,
  type AtpModuleKey,
  type StudyProgressState,
} from '../../types/study';
import { PublicHeader } from '../../components/layout/PublicHeader';
import { HeroPointerStage } from './HeroPointerStage';

interface LandingViewProps {
  atp1: Atp1Dataset | null;
  atp2: Atp2Dataset | null;
  progress: StudyProgressState;
  onToggleTheme: () => void;
  onEnterStudentArea: () => void;
  onOpenModule: (moduleKey: AtpModuleKey) => void;
  onOpenPlayground: () => void;
  onOpenSimulados: () => void;
}

/**
 * High-conversion public showcase view separated from the internal Student Shell.
 */
export function LandingView({
  atp1,
  atp2,
  progress,
  onToggleTheme,
  onEnterStudentArea,
  onOpenModule,
  onOpenPlayground,
  onOpenSimulados,
}: LandingViewProps) {
  const totalTopics =
    atp1 && atp2
      ? atp1.vetores.length +
        atp1.matrizes.length +
        atp1.strings.length +
        atp2.ponteiros.length +
        atp2.structs.length +
        atp2.arquivos.length
      : 91;

  const totalMcqs =
    atp1 && atp2
      ? Object.values(atp1.categoryExercises).reduce((a, b) => a + b.length, 0) +
        Object.values(atp2.categoryExercises).reduce((a, b) => a + b.length, 0)
      : 180;

  const totalSimulados = atp1 && atp2 ? atp1.simulados.length + atp2.simulados.length : 6;

  const topicCountByMod: Record<AtpModuleKey, number> = {
    vetores: atp1?.vetores.length ?? 12,
    matrizes: atp1?.matrizes.length ?? 14,
    strings: atp1?.strings.length ?? 12,
    ponteiros: atp2?.ponteiros.length ?? 18,
    structs: atp2?.structs.length ?? 18,
    arquivos: atp2?.arquivos.length ?? 17,
  };

  const mcqCountByMod: Record<AtpModuleKey, number> = {
    vetores: atp1?.categoryExercises.vetores.length ?? 30,
    matrizes: atp1?.categoryExercises.matrizes.length ?? 30,
    strings: atp1?.categoryExercises.strings.length ?? 30,
    ponteiros: atp2?.categoryExercises.ponteiros.length ?? 30,
    structs: atp2?.categoryExercises.structs.length ?? 30,
    arquivos: atp2?.categoryExercises.arquivos.length ?? 30,
  };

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
        onEnterStudentArea={onEnterStudentArea}
        onOpenPlayground={onOpenPlayground}
      />

      <main className="mx-auto w-full max-w-7xl flex-1 space-y-16 px-4 py-10 sm:px-6 lg:px-8 lg:py-14">
        {/* Hero Split */}
        <section className="grid grid-cols-1 items-stretch gap-8 lg:grid-cols-12">
          <div className="flex flex-col justify-between rounded-2xl border border-slate-200 bg-white p-7 sm:p-10 lg:col-span-7 dark:border-slate-800 dark:bg-[#0E1422]">
            <div>
              <span className="inline-flex items-center gap-2 rounded-full border border-blue-500/30 bg-blue-50 px-3 py-1 text-xs font-semibold text-blue-700 dark:bg-blue-950/50 dark:text-blue-300">
                IFAM TADS · Algoritmos e Técnicas de Programação em C
              </span>

              <h1 className="mt-4 text-3xl font-bold tracking-tight text-slate-900 sm:text-4xl lg:text-[2.8rem] lg:leading-[1.1] dark:text-slate-50">
                Domine Linguagem C enxergando cada endereço de memória na prática
              </h1>

              <p className="mt-4 max-w-2xl text-base leading-relaxed text-slate-600 dark:text-slate-300">
                Uma plataforma preparatória completa — de Vetores, Matrizes e Strings até Ponteiros,
                Structs e Arquivos — com rastreio animado de RAM linha por linha, banco de questões
                comentadas, simulados cronometrados e Playground C local.
              </p>

              {/* Proof Metrics Grid */}
              <div className="mt-7 grid grid-cols-2 gap-3 sm:grid-cols-4">
                <div className="rounded-xl border border-slate-200 bg-slate-50/80 p-3.5 dark:border-slate-800 dark:bg-[#090D16]">
                  <p className="font-mono text-xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
                    {totalTopics}
                  </p>
                  <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
                    Aulas com rastreio
                  </p>
                </div>
                <div className="rounded-xl border border-slate-200 bg-slate-50/80 p-3.5 dark:border-slate-800 dark:bg-[#090D16]">
                  <p className="font-mono text-xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
                    {totalMcqs}
                  </p>
                  <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
                    Questões A–E
                  </p>
                </div>
                <div className="rounded-xl border border-slate-200 bg-slate-50/80 p-3.5 dark:border-slate-800 dark:bg-[#090D16]">
                  <p className="font-mono text-xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
                    {totalSimulados}
                  </p>
                  <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
                    Simulados oficiais
                  </p>
                </div>
                <div className="rounded-xl border border-slate-200 bg-slate-50/80 p-3.5 dark:border-slate-800 dark:bg-[#090D16]">
                  <p className="font-mono text-xl font-bold text-blue-600 dark:text-blue-400">
                    C99
                  </p>
                  <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
                    Playground local
                  </p>
                </div>
              </div>
            </div>

            <div className="mt-8 flex flex-wrap items-center gap-3">
              <button
                type="button"
                onClick={onEnterStudentArea}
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

        {/* Featured 6-Module Curriculum */}
        <section id="vitrine-trilha" className="space-y-6">
          <div className="flex flex-wrap items-end justify-between gap-4 border-b border-slate-200 pb-4 dark:border-slate-800">
            <div>
              <p className="text-xs font-semibold text-blue-600 dark:text-blue-400">
                Grade Estruturada · ATP I e ATP II
              </p>
              <h2 className="mt-1 text-2xl sm:text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
                Trilha Completa em 6 Módulos Progressivos
              </h2>
            </div>
            <button
              type="button"
              onClick={onEnterStudentArea}
              className="text-xs font-semibold text-blue-600 hover:underline dark:text-blue-400"
            >
              Ver dashboard completo do aluno →
            </button>
          </div>

          <div className="grid grid-cols-1 gap-5 md:grid-cols-2 lg:grid-cols-3">
            {ATP_MODULES.map((mod) => (
              <article
                key={mod.key}
                className="flex flex-col justify-between overflow-hidden rounded-2xl border border-slate-200 bg-white transition-colors hover:border-slate-300 dark:border-slate-800 dark:bg-[#0E1422] dark:hover:border-slate-700"
              >
                <div className={`h-1 w-full ${mod.accentBar}`} />
                <div className="flex flex-1 flex-col justify-between p-6">
                  <div>
                    <div className="flex items-center justify-between gap-2 text-xs">
                      <span className={`font-mono font-bold ${mod.accentText}`}>
                        Módulo {mod.order} · {mod.front.toUpperCase()}
                      </span>
                      <span className="font-mono text-slate-500 dark:text-slate-400 tabular-nums">
                        {topicCountByMod[mod.key]} aulas · {mcqCountByMod[mod.key]} Q
                      </span>
                    </div>
                    <h3 className="mt-2.5 text-lg font-bold text-slate-900 dark:text-slate-50">
                      {mod.title}
                    </h3>
                    <p className="mt-2 text-sm leading-relaxed text-slate-600 dark:text-slate-400">
                      {mod.subtitle}
                    </p>
                  </div>

                  <button
                    type="button"
                    onClick={() => onOpenModule(mod.key)}
                    className="mt-6 inline-flex min-h-[40px] w-full items-center justify-center gap-2 rounded-lg border border-slate-200 bg-slate-50 px-4 py-2 text-xs font-semibold text-slate-800 hover:border-blue-500/60 hover:bg-blue-50 hover:text-blue-700 dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-200 dark:hover:border-blue-500/60 dark:hover:text-blue-300 transition-colors"
                  >
                    <BookOpen className="h-3.5 w-3.5" />
                    <span>Explorar módulo</span>
                  </button>
                </div>
              </article>
            ))}
          </div>
        </section>

        {/* Platform Pillars */}
        <section id="vitrine-recursos" className="grid grid-cols-1 gap-4 md:grid-cols-3">
          <button
            type="button"
            onClick={onEnterStudentArea}
            className="flex flex-col items-start rounded-2xl border border-slate-200 bg-white p-6 text-left transition-colors hover:border-blue-500/60 dark:border-slate-800 dark:bg-[#0E1422]"
          >
            <ListChecks className="h-5 w-5 text-blue-600 dark:text-blue-400" />
            <h3 className="mt-3 text-base font-bold text-slate-900 dark:text-slate-50">
              Banco Comentado + Simulado Rápido
            </h3>
            <p className="mt-1.5 text-sm leading-relaxed text-slate-600 dark:text-slate-400">
              {totalMcqs} questões A–E com explicação alternativa por alternativa, 30 itens Certo/Errado
              e 12 problemas clássicos resolvidos.
            </p>
          </button>

          <button
            type="button"
            onClick={onOpenSimulados}
            className="flex flex-col items-start rounded-2xl border border-slate-200 bg-white p-6 text-left transition-colors hover:border-blue-500/60 dark:border-slate-800 dark:bg-[#0E1422]"
          >
            <FileCheck2 className="h-5 w-5 text-blue-600 dark:text-blue-400" />
            <h3 className="mt-3 text-base font-bold text-slate-900 dark:text-slate-50">
              6 Simulados Oficiais Cronometrados
            </h3>
            <p className="mt-1.5 text-sm leading-relaxed text-slate-600 dark:text-slate-400">
              Provas completas no padrão ATP com teste de mesa, caça aos bugs e código C avaliado por
              casos de teste automáticos.
            </p>
          </button>

          <button
            type="button"
            onClick={onOpenPlayground}
            className="flex flex-col items-start rounded-2xl border border-slate-200 bg-white p-6 text-left transition-colors hover:border-blue-500/60 dark:border-slate-800 dark:bg-[#0E1422]"
          >
            <Cpu className="h-5 w-5 text-blue-600 dark:text-blue-400" />
            <h3 className="mt-3 text-base font-bold text-slate-900 dark:text-slate-50">
              Sandboxes de Memória & FILE*
            </h3>
            <p className="mt-1.5 text-sm leading-relaxed text-slate-600 dark:text-slate-400">
              Visualize Heap, padding de Struct vs. Union, cursores de fseek e teste qualquer trecho em
              C direto no navegador.
            </p>
          </button>
        </section>
      </main>

      <footer className="border-t border-slate-200 bg-white py-7 dark:border-slate-800/90 dark:bg-[#090D16]">
        <div className="mx-auto flex max-w-7xl flex-col items-start justify-between gap-3 px-4 text-xs text-slate-500 sm:flex-row sm:items-center sm:px-6 lg:px-8 dark:text-slate-400">
          <p>ADS Study Hub · Plataforma de Algoritmos e Técnicas de Programação (IFAM TADS)</p>
          <button
            type="button"
            onClick={onEnterStudentArea}
            className="font-semibold text-blue-600 hover:underline dark:text-blue-400"
          >
            Acessar Área do Aluno →
          </button>
        </div>
      </footer>
    </div>
  );
}
