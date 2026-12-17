import { ArrowLeft, BookMarked, Clock, GraduationCap } from 'lucide-react';
import type { SubjectKey, SubjectMeta } from '../../types/study';
import { SubjectIcon } from './SubjectIcon';

interface SubjectComingSoonProps {
  subject: SubjectMeta;
  onSwitchSubject: (key: SubjectKey) => void;
}

/**
 * Displays the official IFAM syllabus, bibliography, and planned module roadmap
 * for 2nd-semester subjects whose JSON content packs are queued for authoring.
 */
export function SubjectComingSoon({ subject, onSwitchSubject }: SubjectComingSoonProps) {
  return (
    <div className="space-y-6">
      <section className="relative overflow-hidden rounded-2xl border border-slate-200 bg-white p-6 sm:p-8 dark:border-slate-800 dark:bg-[#0E1422]">
        <div className={`absolute inset-x-0 top-0 h-1 ${subject.accent.bar}`} />

        <div className="flex flex-wrap items-start justify-between gap-4">
          <div className="min-w-0 flex-1">
            <div className="flex flex-wrap items-center gap-2">
              <span
                className={`inline-flex items-center gap-1.5 rounded-full border px-2.5 py-1 font-mono text-xs font-bold ${subject.accent.badge}`}
              >
                <SubjectIcon name={subject.icon} className="h-3.5 w-3.5" />
                {subject.code} · {subject.period} Período
              </span>
              <span className="rounded-full border border-slate-200 bg-slate-50 px-2.5 py-1 text-[11px] font-semibold text-slate-600 dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-300">
                Grade estruturada · Conteúdo em preparação
              </span>
            </div>

            <h1 className="mt-3 text-2xl sm:text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
              {subject.title}
            </h1>

            <div className="mt-3 flex flex-wrap items-center gap-x-5 gap-y-1.5 text-xs text-slate-600 dark:text-slate-400">
              <span className="inline-flex items-center gap-1.5">
                <GraduationCap className="h-3.5 w-3.5" />
                Docente: <strong className="text-slate-800 dark:text-slate-200">{subject.teacher}</strong>
              </span>
              <span className="inline-flex items-center gap-1.5">
                <Clock className="h-3.5 w-3.5" />
                CH: <strong className="font-mono text-slate-800 dark:text-slate-200">{subject.workload.theory}h T / {subject.workload.practice}h P</strong>
              </span>
              {subject.prerequisite && (
                <span>
                  Pré-requisito:{' '}
                  <strong className="font-mono text-slate-800 dark:text-slate-200">
                    {subject.prerequisite}
                  </strong>
                </span>
              )}
            </div>
          </div>

          <button
            type="button"
            onClick={() => onSwitchSubject('atp')}
            className="inline-flex min-h-[38px] items-center gap-2 rounded-lg border border-slate-200 bg-white px-4 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-200 dark:hover:bg-slate-800 whitespace-nowrap"
          >
            <ArrowLeft className="h-3.5 w-3.5" />
            Voltar para ATP em C
          </button>
        </div>

        <div className="mt-6 grid grid-cols-1 gap-4 lg:grid-cols-2">
          <div className="rounded-xl border border-slate-200 bg-slate-50/70 p-4 dark:border-slate-800 dark:bg-[#090D16]">
            <p className="text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              Ementa Oficial (IFAM TADS)
            </p>
            <p className="mt-2 text-sm leading-relaxed text-slate-700 dark:text-slate-300">
              {subject.ementa}
            </p>
          </div>

          <div className="rounded-xl border border-slate-200 bg-slate-50/70 p-4 dark:border-slate-800 dark:bg-[#090D16]">
            <p className="text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              Objetivo Geral & Bibliografia Base
            </p>
            <p className="mt-2 text-sm leading-relaxed text-slate-700 dark:text-slate-300">
              {subject.objective}
            </p>
            <ul className="mt-3 space-y-1 border-t border-slate-200 pt-2.5 text-xs text-slate-600 dark:border-slate-800 dark:text-slate-400">
              {subject.bibliography.map((bib, i) => (
                <li key={i} className="flex items-start gap-2">
                  <BookMarked className="mt-0.5 h-3.5 w-3.5 shrink-0 text-slate-400" />
                  <span>{bib}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </section>

      <section className="space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <h2 className="text-lg font-bold text-slate-900 dark:text-slate-50">
            Estrutura Planejada (6 Módulos · {subject.plannedCounts.topics}+ tópicos ·{' '}
            {subject.plannedCounts.mcqs} MCQs · {subject.plannedCounts.simulados} simulados)
          </h2>
        </div>

        <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
          {subject.modules.map((mod) => (
            <article
              key={mod.key}
              className="overflow-hidden rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]"
            >
              <p className={`font-mono text-xs font-bold ${mod.accentText}`}>
                Módulo {mod.order} · {mod.frontLabel}
              </p>
              <h3 className="mt-2 text-base font-bold text-slate-900 dark:text-slate-50">
                {mod.title}
              </h3>
              <p className="mt-1.5 text-sm leading-relaxed text-slate-600 dark:text-slate-400">
                {mod.subtitle}
              </p>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
}
