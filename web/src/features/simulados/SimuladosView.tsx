import { useEffect, useMemo, useState } from 'react';
import {
  ArrowLeft,
  CheckCircle2,
  Clock,
  Code2,
  Play,
  RotateCcw,
  XCircle,
} from 'lucide-react';
import type {
  NormalizedSubjectData,
  SimuladoAttemptRecord,
  SimuladoExam,
  SimuladoQuestion,
  SimuladoQuestionType,
  SubjectMeta,
} from '../../types/study';
import { sanitizeStudyHtml } from '../../utils/safeHtml';
import { runCCode } from '../../utils/cRunner';
import { runJavaCode } from '../../utils/javaRunner';
import { SQL_DATABASES, gradeSqlAnswer, runSqlScript, type SqlTableOutput } from '../../utils/sqlRunner';
import { CodeBlock, highlightCLine } from '../../components/ui/CodeBlock';

interface SimuladosViewProps {
  subject: SubjectMeta;
  data: NormalizedSubjectData;
  onRecordAttempt: (attempt: SimuladoAttemptRecord) => void;
  onOpenInPlayground: (code: string) => void;
}

const QUESTION_TYPE_LABELS: Record<SimuladoQuestionType, string> = {
  mcq: 'Objetiva A–E',
  trace: 'Teste de Mesa',
  bughunt: 'Caça aos Bugs',
  step_code: 'Raciocínio + Código',
  code: 'Implementação',
  calc: 'Cálculo Numérico',
  interpret: 'Interpretação',
  sql: 'Consulta SQL',
  algebra: 'Álgebra Relacional',
  model: 'Modelagem',
};

function formatClock(sec: number): string {
  const h = Math.floor(sec / 3600);
  const m = Math.floor((sec % 3600) / 60);
  const s = sec % 60;
  return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

export function SimuladosView({
  subject,
  data,
  onRecordAttempt,
  onOpenInPlayground,
}: SimuladosViewProps) {
  const [activeExam, setActiveExam] = useState<SimuladoExam | null>(null);
  const [examGroupLabel, setExamGroupLabel] = useState('');

  const [qIdx, setQIdx] = useState(0);
  const [remainingSec, setRemainingSec] = useState(7200);
  const [submitted, setSubmitted] = useState(false);
  const [mcqAnswers, setMcqAnswers] = useState<Record<string, number>>({});
  const [textAnswers, setTextAnswers] = useState<Record<string, { a: string; b: string }>>({});
  const [codeAnswers, setCodeAnswers] = useState<Record<string, string>>({});
  const [codeOutputs, setCodeOutputs] = useState<Record<string, string>>({});
  const [sqlPassMap, setSqlPassMap] = useState<Record<string, boolean>>({});
  const [sqlTablesMap, setSqlTablesMap] = useState<Record<string, SqlTableOutput[]>>({});

  useEffect(() => {
    setActiveExam(null);
  }, [subject.key]);

  useEffect(() => {
    if (!activeExam || submitted) return;
    const id = window.setInterval(() => {
      setRemainingSec((s) => (s > 0 ? s - 1 : 0));
    }, 1000);
    return () => window.clearInterval(id);
  }, [activeExam, submitted]);

  const startExam = (exam: SimuladoExam, groupLabel: string) => {
    setActiveExam(exam);
    setExamGroupLabel(groupLabel);
    setQIdx(0);
    setRemainingSec(exam.durationSec || 7200);
    setSubmitted(false);
    setMcqAnswers({});
    setTextAnswers({});
    const initialCodes: Record<string, string> = {};
    for (const q of exam.questions) {
      if (q.starter) initialCodes[q.id] = q.starter;
    }
    setCodeAnswers(initialCodes);
    setCodeOutputs({});
    setSqlPassMap({});
    setSqlTablesMap({});
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const examGroups = useMemo(() => {
    const map = new Map<string, { frontId: string; groupLabel: string; exams: SimuladoExam[] }>();
    for (const entry of data.simulados) {
      const existing = map.get(entry.groupLabel);
      if (existing) {
        existing.exams.push(entry.exam);
      } else {
        map.set(entry.groupLabel, {
          frontId: entry.frontId,
          groupLabel: entry.groupLabel,
          exams: [entry.exam],
        });
      }
    }
    return Array.from(map.values());
  }, [data.simulados]);

  const gradeExam = useMemo(() => {
    if (!activeExam) {
      return {
        earned: 0,
        max: 0,
        perQuestion: {} as Record<string, number>,
        byPart: [] as Array<{ label: string; earned: number; max: number }>,
      };
    }
    let earned = 0;
    let max = 0;
    const perQuestion: Record<string, number> = {};
    const partMap: Record<number, { earned: number; max: number }> = {};

    for (const q of activeExam.questions) {
      max += q.points;
      let pts = 0;
      if (q.type === 'mcq') {
        if (mcqAnswers[q.id] === q.correct) pts = q.points;
      } else if (q.type === 'calc' && typeof q.numericAnswer === 'number') {
        const raw = (textAnswers[q.id]?.a ?? '').replace(',', '.').trim();
        const parsed = Number(raw);
        const tol = q.tolerance ?? 0.01;
        if (raw !== '' && !Number.isNaN(parsed) && Math.abs(parsed - q.numericAnswer) <= tol) {
          pts = q.points;
        }
      } else if (q.type === 'trace' || q.type === 'interpret' || q.type === 'model' || q.type === 'algebra') {
        const ans = textAnswers[q.id] ?? { a: '', b: '' };
        const normA = ans.a.trim().replace(/\s+/g, ' ');
        const normExp = (q.expectedOutput ?? '').trim().replace(/\s+/g, ' ');
        if (normExp && normA.includes(normExp)) {
          pts += q.partAPoints ?? q.points * 0.6;
        }
        const kw = q.partBKeywords ?? q.partAKeywords ?? [];
        const targetTxt = `${ans.a} ${ans.b}`.toLowerCase();
        const hits = kw.filter((k) => targetTxt.includes(k.toLowerCase())).length;
        if (kw.length > 0 && hits >= Math.max(1, Math.ceil(kw.length * 0.35))) {
          pts += normExp ? q.partBPoints ?? q.points * 0.4 : q.points;
        }
      } else if (q.type === 'bughunt') {
        const ans = (textAnswers[q.id]?.a ?? '').toLowerCase();
        const bugs = q.bugs ?? [];
        if (bugs.length > 0) {
          const matched = bugs.filter(
            (b) =>
              ans.includes(String(b.line)) ||
              (b.keywords ?? []).some((k) => ans.includes(k.toLowerCase())),
          ).length;
          pts = Number(((matched / bugs.length) * q.points).toFixed(2));
        }
      } else if (q.type === 'step_code' || q.type === 'code' || q.type === 'sql') {
        const ansA = (textAnswers[q.id]?.a ?? '').toLowerCase();
        if (q.type === 'step_code' && q.partAKeywords?.length) {
          const hits = q.partAKeywords.filter((k) => ansA.includes(k.toLowerCase())).length;
          if (hits >= Math.max(1, Math.ceil(q.partAKeywords.length * 0.35))) {
            pts += q.partAPoints ?? 0.4;
          }
        }
        const userCode = codeAnswers[q.id] ?? '';
        const tests = q.tests ?? [];
        const codeBudget = q.type === 'step_code' ? q.partBPoints ?? q.points * 0.6 : q.points;
        if (tests.length > 0 && userCode.trim().length > 25 && (subject.language === 'c' || subject.language === 'java')) {
          let passed = 0;
          for (const t of tests) {
            const stdin = t.stdin ?? t.input ?? t.in ?? '';
            const expected = (t.stdout ?? t.expected ?? t.out ?? '').trim();
            const res = subject.language === 'java' ? runJavaCode(userCode, stdin) : runCCode(userCode, stdin);
            if (res.ok && expected && res.output.trim().includes(expected)) {
              passed++;
            }
          }
          pts += Number(((passed / tests.length) * codeBudget).toFixed(2));
        } else if (q.type === 'sql' && sqlPassMap[q.id]) {
          pts += codeBudget;
        }
      }

      const roundedPts = Number(pts.toFixed(2));
      perQuestion[q.id] = roundedPts;
      earned += roundedPts;

      if (!partMap[q.part]) {
        partMap[q.part] = { earned: 0, max: 0 };
      }
      partMap[q.part].earned += roundedPts;
      partMap[q.part].max += q.points;
    }

    const byPart = Object.entries(partMap)
      .sort(([a], [b]) => Number(a) - Number(b))
      .map(([partNum, stats]) => ({
        label: `Parte ${partNum}`,
        earned: Number(stats.earned.toFixed(2)),
        max: Number(stats.max.toFixed(2)),
      }));

    return {
      earned: Number(earned.toFixed(2)),
      max: Number(max.toFixed(2)),
      perQuestion,
      byPart,
    };
  }, [activeExam, mcqAnswers, textAnswers, codeAnswers, sqlPassMap, subject.language]);

  const handleSubmitExam = async () => {
    if (!activeExam || submitted) return;

    // Auto-grade any untested SQL questions synchronously via sql.js before locking submission
    const nextPass: Record<string, boolean> = { ...sqlPassMap };
    let extraSqlEarned = 0;
    for (const q of activeExam.questions) {
      if (q.type === 'sql' && Array.isArray(q.expectedRows)) {
        const sql = codeAnswers[q.id] ?? '';
        if (sql.trim().length > 5 && nextPass[q.id] === undefined) {
          const grade = await gradeSqlAnswer(
            q.schemaSql ?? '',
            q.seedSql ?? SQL_DATABASES[0].seedSql,
            sql,
            q.expectedRows as unknown[][],
          );
          nextPass[q.id] = grade.passed;
          setSqlTablesMap((p) => ({ ...p, [q.id]: grade.tables }));
          setCodeOutputs((p) => ({ ...p, [q.id]: grade.ok ? grade.message : `Erro SQL: ${grade.error}` }));
          if (grade.passed) {
            extraSqlEarned += q.partBPoints ?? q.points;
          }
        }
      }
    }
    setSqlPassMap(nextPass);

    const finalEarned = Number((gradeExam.earned + extraSqlEarned).toFixed(2));
    setSubmitted(true);
    const pct = gradeExam.max > 0 ? Math.round((finalEarned / gradeExam.max) * 100) : 0;
    onRecordAttempt({
      id: `sim-${Date.now()}`,
      subject: subject.key,
      examId: activeExam.id,
      title: activeExam.title,
      groupLabel: examGroupLabel,
      earned: finalEarned,
      max: gradeExam.max,
      pct,
      finishedAt: new Date().toISOString(),
      topicBreakdown: gradeExam.byPart,
    });
  };

  const handleTestCode = async (q: SimuladoQuestion) => {
    const code = codeAnswers[q.id] ?? '';
    if (q.type === 'sql') {
      if (Array.isArray(q.expectedRows)) {
        const grade = await gradeSqlAnswer(
          q.schemaSql ?? '',
          q.seedSql ?? SQL_DATABASES[0].seedSql,
          code,
          q.expectedRows as unknown[][],
        );
        setSqlPassMap((p) => ({ ...p, [q.id]: grade.passed }));
        setSqlTablesMap((p) => ({ ...p, [q.id]: grade.tables }));
        setCodeOutputs((p) => ({
          ...p,
          [q.id]: grade.ok ? grade.message : `Erro SQL: ${grade.error ?? 'Falha'}`,
        }));
      } else {
        const res = await runSqlScript(code, `${q.schemaSql ?? ''}\n${q.seedSql ?? ''}`);
        setSqlTablesMap((p) => ({ ...p, [q.id]: res.tables }));
        setCodeOutputs((p) => ({
          ...p,
          [q.id]: res.ok ? res.message : `Erro SQL: ${res.error ?? 'Falha'}`,
        }));
      }
      return;
    }
    const firstTest = q.tests?.[0];
    const stdin = firstTest?.stdin ?? firstTest?.input ?? firstTest?.in ?? '';
    const res = subject.language === 'java' ? runJavaCode(code, stdin) : runCCode(code, stdin);
    setCodeOutputs((p) => ({
      ...p,
      [q.id]: res.ok ? res.output : `Erro: ${res.error ?? 'Falha de execução'}`,
    }));
  };

  if (!activeExam) {
    return (
      <div className="space-y-10">
        <div className="border-b border-slate-200 pb-5 dark:border-slate-800">
          <p className={`text-xs font-semibold ${subject.accent.text}`}>
            Provas Cronometradas · Padrão Oficial IFAM TADS
          </p>
          <h1 className="mt-1.5 text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
            Central de Simulados — {subject.code}
          </h1>
          <p className="mt-2 max-w-2xl text-sm sm:text-base text-slate-600 dark:text-slate-400">
            Escolha uma das {data.simulados.length} provas completas no formato oficial de{' '}
            {subject.title}: questões objetivas A–E, rastreio/análise, caça aos bugs e resolução
            com corretor automático.
          </p>
        </div>

        {examGroups.map((group, gi) => {
          const frontMeta = subject.fronts.find((f) => f.id === group.frontId);
          return (
            <section key={group.groupLabel} className="space-y-4">
              <div>
                <p className={`text-xs font-semibold ${subject.accent.text}`}>
                  {group.groupLabel}
                </p>
                <h2 className="mt-0.5 text-xl font-bold text-slate-900 dark:text-slate-50">
                  {frontMeta?.label ?? group.groupLabel}
                </h2>
              </div>

              <div className="grid grid-cols-1 gap-5 md:grid-cols-3">
                {group.exams.map((sim, idx) => (
                  <article
                    key={sim.id}
                    className="flex flex-col justify-between overflow-hidden rounded-2xl border border-slate-200 bg-white dark:border-slate-800 dark:bg-[#0E1422]"
                  >
                    <div className={`h-1 w-full ${gi === 0 ? 'bg-blue-500' : 'bg-sky-500'}`} />
                    <div className="flex flex-1 flex-col justify-between p-6">
                      <div>
                        <p className="font-mono text-xs text-slate-500 dark:text-slate-400">
                          Prova 0{idx + 1} · {sim.questions.length} questões ·{' '}
                          {Math.round(sim.durationSec / 60)} min
                        </p>
                        <h3 className="mt-2 text-base font-bold text-slate-900 dark:text-slate-50">
                          {sim.title}
                        </h3>
                        <p className="mt-2 text-sm leading-relaxed text-slate-600 dark:text-slate-400">
                          {sim.subtitle}
                        </p>
                      </div>
                      <button
                        type="button"
                        onClick={() => startExam(sim, group.groupLabel)}
                        className={`mt-6 inline-flex min-h-[42px] w-full items-center justify-center rounded-lg px-4 py-2 text-xs font-semibold transition-colors ${
                          gi === 0
                            ? 'bg-blue-600 text-white hover:bg-blue-500'
                            : 'border border-slate-300 bg-white text-slate-900 hover:bg-slate-50 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-100 dark:hover:bg-slate-800'
                        }`}
                      >
                        Iniciar simulado
                      </button>
                    </div>
                  </article>
                ))}
              </div>
            </section>
          );
        })}
      </div>
    );
  }

  const currentQ = activeExam.questions[qIdx] ?? activeExam.questions[0];

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4 border-b border-slate-200 pb-4 dark:border-slate-800">
        <div className="flex items-center gap-3">
          <button
            type="button"
            onClick={() => setActiveExam(null)}
            className="inline-flex min-h-[38px] items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-50 dark:border-slate-700 dark:bg-[#0E1422] dark:text-slate-200 whitespace-nowrap"
          >
            <ArrowLeft className="h-3.5 w-3.5" />
            Voltar ao Lobby
          </button>
          <div>
            <p className="text-xs text-slate-500 dark:text-slate-400">
              {subject.code} · {examGroupLabel}
            </p>
            <h1 className="text-base sm:text-lg font-bold text-slate-900 dark:text-slate-50">
              {activeExam.title}
            </h1>
          </div>
        </div>

        <div className="flex items-center gap-3">
          <div className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3 py-1.5 font-mono text-sm font-semibold tabular-nums text-slate-900 dark:border-slate-700 dark:bg-[#0E1422] dark:text-slate-100">
            <Clock className="h-4 w-4 text-blue-600 dark:text-blue-400" />
            {formatClock(remainingSec)}
          </div>
          {!submitted ? (
            <button
              type="button"
              onClick={handleSubmitExam}
              className="min-h-[38px] rounded-lg bg-blue-600 px-4 py-1.5 text-xs font-semibold text-white hover:bg-blue-500 whitespace-nowrap"
            >
              Entregar Simulado
            </button>
          ) : (
            <button
              type="button"
              onClick={() => startExam(activeExam, examGroupLabel)}
              className="inline-flex min-h-[38px] items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3.5 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-50 dark:border-slate-700 dark:bg-[#0E1422] dark:text-slate-200 whitespace-nowrap"
            >
              <RotateCcw className="h-3.5 w-3.5" />
              Refazer
            </button>
          )}
        </div>
      </div>

      {submitted && (
        <div className="space-y-4 rounded-2xl border border-blue-500/40 bg-blue-50/70 p-5 dark:bg-blue-950/35">
          <div>
            <p className="text-xs font-semibold text-blue-700 dark:text-blue-400">
              Correção Automática Concluída · Resultado registrado em Meu Desempenho
            </p>
            <p className="mt-1 font-mono text-2xl font-bold tabular-nums text-slate-900 dark:text-slate-50">
              {gradeExam.earned.toFixed(2).replace('.', ',')} /{' '}
              {gradeExam.max.toFixed(1).replace('.', ',')} pontos
            </p>
          </div>

          <div className="grid grid-cols-2 gap-2.5 sm:grid-cols-4">
            {gradeExam.byPart.map((p) => (
              <div
                key={p.label}
                className="rounded-xl border border-slate-200 bg-white p-3 dark:border-slate-800 dark:bg-[#0E1422]"
              >
                <p className="text-xs font-semibold text-slate-500 dark:text-slate-400">
                  {p.label}
                </p>
                <p className="mt-1 font-mono text-sm font-bold tabular-nums text-slate-900 dark:text-slate-100">
                  {p.earned.toFixed(2).replace('.', ',')} / {p.max.toFixed(1).replace('.', ',')}
                </p>
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 items-start">
        <aside className="lg:col-span-3 rounded-2xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422] lg:sticky lg:top-20">
          <p className="text-xs font-bold text-slate-900 dark:text-slate-100">
            Questões da Prova ({activeExam.questions.length})
          </p>
          <div className="mt-3 grid grid-cols-5 gap-1.5 lg:grid-cols-4">
            {activeExam.questions.map((q, idx) => {
              const isCurr = idx === qIdx;
              const isAnswered =
                mcqAnswers[q.id] !== undefined ||
                Boolean(textAnswers[q.id]?.a?.trim()) ||
                (Boolean(codeAnswers[q.id]) && codeAnswers[q.id] !== q.starter);
              const pts = gradeExam.perQuestion[q.id] ?? 0;

              let cls =
                'border-slate-200 bg-slate-50 text-slate-700 dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-300';
              if (submitted) {
                cls =
                  pts >= q.points * 0.7
                    ? 'border-emerald-500 bg-emerald-50 text-emerald-800 dark:bg-emerald-950/50 dark:text-emerald-300'
                    : 'border-rose-400 bg-rose-50 text-rose-800 dark:bg-rose-950/50 dark:text-rose-300';
              } else if (isAnswered) {
                cls =
                  'border-blue-400 bg-blue-50 text-blue-800 dark:border-blue-700 dark:bg-blue-950/60 dark:text-blue-300';
              }

              return (
                <button
                  key={q.id}
                  type="button"
                  onClick={() => setQIdx(idx)}
                  className={`h-9 rounded-lg border font-mono text-xs font-semibold tabular-nums transition-colors ${cls} ${
                    isCurr ? 'ring-2 ring-blue-600 ring-offset-1 dark:ring-offset-[#0E1422]' : ''
                  }`}
                >
                  {idx + 1}
                </button>
              );
            })}
          </div>
        </aside>

        <article className="lg:col-span-9 min-w-0 space-y-5 rounded-2xl border border-slate-200 bg-white p-6 sm:p-7 dark:border-slate-800 dark:bg-[#0E1422]">
          <div className="flex flex-wrap items-center justify-between gap-2 text-xs text-slate-500 dark:text-slate-400">
            <span>
              Questão {qIdx + 1} de {activeExam.questions.length} · Parte {currentQ.part} (
              {QUESTION_TYPE_LABELS[currentQ.type] ?? currentQ.type}) ·{' '}
              <span className="font-mono tabular-nums">{currentQ.points.toFixed(1)} pt</span>
            </span>
            {submitted && (
              <span className="font-mono font-semibold text-blue-600 dark:text-blue-400">
                Nota: {(gradeExam.perQuestion[currentQ.id] ?? 0).toFixed(2)} /{' '}
                {currentQ.points.toFixed(1)}
              </span>
            )}
          </div>

          <h2 className="text-xl font-bold text-slate-900 dark:text-slate-50">{currentQ.title}</h2>

          <div
            className="study-prose text-sm sm:text-base text-slate-700 dark:text-slate-300"
            dangerouslySetInnerHTML={{ __html: sanitizeStudyHtml(currentQ.prompt) }}
          />

          {currentQ.code && (
            <CodeBlock
              code={currentQ.code}
              filename={`simulado_q${qIdx + 1}.${subject.language === 'math' ? 'txt' : subject.language}`}
              onOpenPlayground={onOpenInPlayground}
            />
          )}

          {currentQ.numberedCode && (
            <div className="overflow-x-auto rounded-xl border border-slate-800 bg-[#080C15] p-4 font-mono text-xs sm:text-[13px] text-slate-200">
              {currentQ.numberedCode.map((ln, i) => (
                <div key={i} className="flex gap-3">
                  <span className="w-6 shrink-0 select-none text-right tabular-nums text-slate-600">
                    {i + 1}
                  </span>
                  <span className="whitespace-pre text-slate-200">{highlightCLine(ln)}</span>
                </div>
              ))}
            </div>
          )}

          {/* Type: MCQ */}
          {currentQ.type === 'mcq' && currentQ.options && (
            <div className="space-y-2.5">
              {currentQ.options.map((opt, oi) => {
                const selected = mcqAnswers[currentQ.id] === oi;
                const isCorr = currentQ.correct === oi;
                let cls =
                  'border-slate-200 bg-slate-50/70 hover:border-blue-400 text-slate-800 dark:border-slate-800 dark:bg-[#090D16] dark:text-slate-200';
                if (submitted) {
                  if (isCorr) {
                    cls =
                      'border-emerald-500 bg-emerald-50 text-emerald-950 dark:bg-emerald-950/45 dark:text-emerald-100';
                  } else if (selected) {
                    cls =
                      'border-rose-500 bg-rose-50 text-rose-950 dark:bg-rose-950/45 dark:text-rose-100';
                  }
                } else if (selected) {
                  cls =
                    'border-blue-600 bg-blue-50 text-blue-950 dark:border-blue-500 dark:bg-blue-950/60 dark:text-blue-100';
                }

                return (
                  <button
                    key={oi}
                    type="button"
                    disabled={submitted}
                    onClick={() => setMcqAnswers((p) => ({ ...p, [currentQ.id]: oi }))}
                    className={`flex w-full items-start gap-3 rounded-xl border px-4 py-3.5 text-left text-sm transition-colors ${cls}`}
                  >
                    <span className="pt-0.5 font-mono text-xs font-bold">
                      {String.fromCharCode(65 + oi)})
                    </span>
                    <span className="flex-1 leading-relaxed">{opt}</span>
                  </button>
                );
              })}

              {submitted && currentQ.explanations && currentQ.correct !== undefined && (
                <div className="mt-4 rounded-xl border border-slate-200 bg-slate-50 p-4 text-sm dark:border-slate-800 dark:bg-[#090D16]">
                  <div className="flex items-center gap-2 font-bold">
                    {mcqAnswers[currentQ.id] === currentQ.correct ? (
                      <>
                        <CheckCircle2 className="h-4 w-4 text-emerald-600 dark:text-emerald-400" />
                        <span className="text-emerald-700 dark:text-emerald-400">Correto</span>
                      </>
                    ) : (
                      <>
                        <XCircle className="h-4 w-4 text-rose-600 dark:text-rose-400" />
                        <span className="text-rose-700 dark:text-rose-400">
                          Gabarito: Alternativa {String.fromCharCode(65 + currentQ.correct)}
                        </span>
                      </>
                    )}
                  </div>
                  <p className="mt-2 text-slate-700 dark:text-slate-300">
                    {currentQ.explanations[currentQ.correct]}
                  </p>
                </div>
              )}
            </div>
          )}

          {/* Type: Numeric / Calc */}
          {currentQ.type === 'calc' && (
            <div className="space-y-4">
              <div>
                <label className="block text-xs font-semibold text-slate-700 dark:text-slate-200">
                  Resposta numérica (use ponto ou vírgula):
                </label>
                <input
                  type="text"
                  disabled={submitted}
                  value={textAnswers[currentQ.id]?.a ?? ''}
                  onChange={(e) =>
                    setTextAnswers((p) => ({
                      ...p,
                      [currentQ.id]: { a: e.target.value, b: p[currentQ.id]?.b ?? '' },
                    }))
                  }
                  placeholder="Ex.: 0.8413"
                  className="mt-1.5 w-full rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 font-mono text-sm text-slate-900 focus:border-blue-500 focus:outline-none dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-100"
                />
              </div>
              {submitted && (
                <div className="space-y-2 rounded-xl border border-slate-200 bg-slate-50 p-4 text-sm dark:border-slate-800 dark:bg-[#090D16]">
                  <p>
                    <strong>Valor esperado: </strong>
                    <code className="font-mono">{currentQ.numericAnswer}</code> (±
                    {currentQ.tolerance ?? 0.01})
                  </p>
                  {currentQ.solutionNote && (
                    <div
                      className="study-prose text-xs leading-relaxed text-slate-700 dark:text-slate-300"
                      dangerouslySetInnerHTML={{
                        __html: sanitizeStudyHtml(currentQ.solutionNote),
                      }}
                    />
                  )}
                </div>
              )}
            </div>
          )}

          {/* Type: Trace / Interpret / Model / Algebra */}
          {(currentQ.type === 'trace' ||
            currentQ.type === 'interpret' ||
            currentQ.type === 'model' ||
            currentQ.type === 'algebra') && (
            <div className="space-y-4">
              <div>
                <label className="block text-xs font-semibold text-slate-700 dark:text-slate-200">
                  {currentQ.partAPrompt ?? 'Resposta:'}
                </label>
                <input
                  type="text"
                  disabled={submitted}
                  value={textAnswers[currentQ.id]?.a ?? ''}
                  onChange={(e) =>
                    setTextAnswers((p) => ({
                      ...p,
                      [currentQ.id]: { a: e.target.value, b: p[currentQ.id]?.b ?? '' },
                    }))
                  }
                  placeholder="Digite sua resposta..."
                  className="mt-1.5 w-full rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 font-mono text-sm text-slate-900 focus:border-blue-500 focus:outline-none dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-100"
                />
              </div>

              {currentQ.partBPrompt && (
                <div>
                  <label className="block text-xs font-semibold text-slate-700 dark:text-slate-200">
                    {currentQ.partBPrompt}
                  </label>
                  <textarea
                    rows={3}
                    disabled={submitted}
                    value={textAnswers[currentQ.id]?.b ?? ''}
                    onChange={(e) =>
                      setTextAnswers((p) => ({
                        ...p,
                        [currentQ.id]: { a: p[currentQ.id]?.a ?? '', b: e.target.value },
                      }))
                    }
                    placeholder="Explique o motivo conceitual..."
                    className="mt-1.5 w-full rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 focus:border-blue-500 focus:outline-none dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-100"
                  />
                </div>
              )}

              {submitted && (
                <div className="space-y-2 rounded-xl border border-slate-200 bg-slate-50 p-4 text-sm dark:border-slate-800 dark:bg-[#090D16]">
                  {currentQ.expectedOutput && (
                    <p>
                      <strong className="text-slate-900 dark:text-slate-100">
                        Saída esperada:{' '}
                      </strong>
                      <code className="font-mono">{currentQ.expectedOutput}</code>
                    </p>
                  )}
                  {currentQ.partAModel && (
                    <p className="text-slate-700 dark:text-slate-300">
                      <strong className="text-slate-900 dark:text-slate-100">
                        Modelo Parte A:{' '}
                      </strong>
                      {currentQ.partAModel}
                    </p>
                  )}
                  {currentQ.partBModel && (
                    <p className="text-slate-700 dark:text-slate-300">
                      <strong className="text-slate-900 dark:text-slate-100">
                        Explicação modelo:{' '}
                      </strong>
                      {currentQ.partBModel}
                    </p>
                  )}
                </div>
              )}
            </div>
          )}

          {/* Type: Bug Hunt */}
          {currentQ.type === 'bughunt' && (
            <div className="space-y-4">
              <div>
                <label className="block text-xs font-semibold text-slate-700 dark:text-slate-200">
                  Indique as linhas com erro e descreva cada correção:
                </label>
                <textarea
                  rows={5}
                  disabled={submitted}
                  value={textAnswers[currentQ.id]?.a ?? ''}
                  onChange={(e) =>
                    setTextAnswers((p) => ({
                      ...p,
                      [currentQ.id]: { a: e.target.value, b: '' },
                    }))
                  }
                  placeholder="Ex.: Linha 5: corrigir condição..."
                  className="mt-1.5 w-full rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 focus:border-blue-500 focus:outline-none dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-100"
                />
              </div>

              {submitted && currentQ.bugs && (
                <div className="space-y-2 rounded-xl border border-slate-200 bg-slate-50 p-4 text-sm dark:border-slate-800 dark:bg-[#090D16]">
                  <p className="font-bold text-slate-900 dark:text-slate-100">
                    Gabarito de Bugs ({currentQ.bugs.length}):
                  </p>
                  {currentQ.bugs.map((b, bi) => (
                    <p key={bi} className="text-xs leading-relaxed text-slate-700 dark:text-slate-300">
                      <span className="font-mono font-bold text-blue-600 dark:text-blue-400">
                        Linha {b.line}:{' '}
                      </span>
                      {b.explanation ?? b.desc ?? b.fix}
                    </p>
                  ))}
                </div>
              )}
            </div>
          )}

          {/* Type: Step Code, Full Code or SQL */}
          {(currentQ.type === 'step_code' || currentQ.type === 'code' || currentQ.type === 'sql') && (
            <div className="space-y-4">
              {currentQ.partAPrompt && (
                <div>
                  <label className="block text-xs font-semibold text-slate-700 dark:text-slate-200">
                    {currentQ.partAPrompt}
                  </label>
                  <textarea
                    rows={3}
                    disabled={submitted}
                    value={textAnswers[currentQ.id]?.a ?? ''}
                    onChange={(e) =>
                      setTextAnswers((p) => ({
                        ...p,
                        [currentQ.id]: { a: e.target.value, b: '' },
                      }))
                    }
                    className="mt-1.5 w-full rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 focus:border-blue-500 focus:outline-none dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-100"
                  />
                </div>
              )}

              {currentQ.partBPrompt && (
                <p className="text-xs font-semibold text-slate-700 dark:text-slate-200">
                  {currentQ.partBPrompt}
                </p>
              )}

              <div>
                <div className="mb-1.5 flex flex-wrap items-center justify-between gap-2">
                  <span className="text-xs font-semibold text-slate-600 dark:text-slate-400">
                    Editor {subject.language.toUpperCase()}
                  </span>
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      onClick={() => onOpenInPlayground(codeAnswers[currentQ.id] ?? '')}
                      className="inline-flex items-center gap-1.5 rounded-md border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-50 dark:border-slate-700 dark:bg-[#090D16] dark:text-slate-200"
                    >
                      <Code2 className="h-3 w-3" />
                      Abrir no Playground
                    </button>
                    {(subject.language === 'c' || subject.language === 'java' || currentQ.type === 'sql') && (
                      <button
                        type="button"
                        onClick={() => void handleTestCode(currentQ)}
                        className="inline-flex items-center gap-1.5 rounded-md bg-blue-600 px-3 py-1.5 text-xs font-semibold text-white hover:bg-blue-500"
                      >
                        <Play className="h-3 w-3" />
                        {currentQ.type === 'sql'
                          ? 'Executar SQL'
                          : subject.language === 'java'
                            ? 'Executar Java'
                            : 'Testar execução'}
                      </button>
                    )}
                  </div>
                </div>
                <textarea
                  rows={12}
                  spellCheck={false}
                  disabled={submitted}
                  value={codeAnswers[currentQ.id] ?? ''}
                  onChange={(e) =>
                    setCodeAnswers((p) => ({ ...p, [currentQ.id]: e.target.value }))
                  }
                  className="w-full rounded-xl border border-slate-800 bg-[#080C15] p-4 font-mono text-xs sm:text-[13px] text-slate-100 focus:border-blue-500 focus:outline-none"
                />
              </div>

              {codeOutputs[currentQ.id] && (
                <div className="space-y-2 rounded-lg border border-slate-200 bg-slate-50 p-3 font-mono text-xs text-slate-800 whitespace-pre-wrap dark:border-slate-800 dark:bg-[#090D16] dark:text-emerald-300">
                  <div>{codeOutputs[currentQ.id]}</div>
                  {(sqlTablesMap[currentQ.id] ?? []).slice(-1).map((t, ti) => (
                    <div key={ti} className="overflow-x-auto rounded border border-slate-200 dark:border-slate-700">
                      <table className="min-w-full text-left font-mono text-[11px] text-slate-200">
                        <thead>
                          <tr className="bg-slate-800/80">
                            {t.columns.map((c, ci) => (
                              <th key={ci} className="px-2.5 py-1.5">{c}</th>
                            ))}
                          </tr>
                        </thead>
                        <tbody>
                          {t.values.map((r, ri) => (
                            <tr key={ri} className="border-t border-slate-800">
                              {r.map((val, vi) => (
                                <td key={vi} className="px-2.5 py-1">{val === null ? 'NULL' : String(val)}</td>
                              ))}
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>
                  ))}
                </div>
              )}

              {submitted && (
                <div className="space-y-3 rounded-xl border border-slate-200 bg-slate-50 p-4 text-sm dark:border-slate-800 dark:bg-[#090D16]">
                  {currentQ.partAModel && (
                    <p className="text-slate-700 dark:text-slate-300">
                      <strong className="text-slate-900 dark:text-slate-100">
                        Gabarito Parte A:{' '}
                      </strong>
                      {currentQ.partAModel}
                    </p>
                  )}
                  {currentQ.modelCode && (
                    <CodeBlock
                      code={currentQ.modelCode}
                      filename={`solucao_modelo.${subject.language === 'math' ? 'txt' : subject.language}`}
                      onOpenPlayground={onOpenInPlayground}
                    />
                  )}
                </div>
              )}
            </div>
          )}

          {/* Prev/Next Controls */}
          <div className="flex items-center justify-between border-t border-slate-200 pt-4 dark:border-slate-800">
            <button
              type="button"
              disabled={qIdx === 0}
              onClick={() => setQIdx((i) => Math.max(0, i - 1))}
              className="rounded-lg border border-slate-200 px-4 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 disabled:opacity-40 dark:border-slate-700 dark:text-slate-200 whitespace-nowrap"
            >
              ← Anterior
            </button>
            <button
              type="button"
              disabled={qIdx >= activeExam.questions.length - 1}
              onClick={() => setQIdx((i) => Math.min(activeExam.questions.length - 1, i + 1))}
              className="rounded-lg bg-blue-600 px-4 py-2 text-xs font-semibold text-white hover:bg-blue-500 disabled:opacity-40 whitespace-nowrap"
            >
              Próxima →
            </button>
          </div>
        </article>
      </div>
    </div>
  );
}
