import { useEffect, useMemo, useState } from 'react';
import { Calculator, RotateCcw, Sigma } from 'lucide-react';
import {
  binomialPmf,
  computeDescriptiveStats,
  confidenceIntervalMean,
  normalCdf,
  parseNumericList,
  poissonPmf,
  STATS_PLAYGROUND_PRESETS,
} from '../../utils/statsEngine';

interface StatsPlaygroundViewProps {
  initialData?: string;
}

export function StatsPlaygroundView({ initialData }: StatsPlaygroundViewProps) {
  const [rawInput, setRawInput] = useState(
    initialData && parseNumericList(initialData).length >= 2
      ? initialData
      : STATS_PLAYGROUND_PRESETS[0].dataText,
  );
  const [confidence, setConfidence] = useState<number>(0.95);
  const [distKind, setDistKind] = useState<'binomial' | 'poisson' | 'normal'>('normal');
  const [binN, setBinN] = useState(10);
  const [binP, setBinP] = useState(0.5);
  const [binK, setBinK] = useState(5);
  const [poisLambda, setPoisLambda] = useState(3);
  const [poisK, setPoisK] = useState(2);
  const [normMu, setNormMu] = useState(50);
  const [normSigma, setNormSigma] = useState(10);
  const [normX, setNormX] = useState(65);

  useEffect(() => {
    if (initialData && parseNumericList(initialData).length >= 2) {
      setRawInput(initialData);
    }
  }, [initialData]);

  const values = useMemo(() => parseNumericList(rawInput), [rawInput]);
  const stats = useMemo(() => computeDescriptiveStats(values), [values]);
  const ic = useMemo(() => {
    if (!stats || stats.n < 2) return null;
    return confidenceIntervalMean(stats.mean, stats.stdSample, stats.n, confidence, false);
  }, [stats, confidence]);

  const quickDistResult = useMemo(() => {
    if (distKind === 'binomial') {
      const p = binomialPmf(binK, binN, binP);
      return `P(X = ${binK}) = ${p.toFixed(4)} (${(p * 100).toFixed(2)}%) · E(X) = ${(binN * binP).toFixed(2)}`;
    }
    if (distKind === 'poisson') {
      const p = poissonPmf(poisK, poisLambda);
      return `P(X = ${poisK}) = ${p.toFixed(4)} (${(p * 100).toFixed(2)}%) · E(X) = Var(X) = ${poisLambda.toFixed(2)}`;
    }
    const z = normSigma > 0 ? (normX - normMu) / normSigma : 0;
    const cdf = normalCdf(normX, normMu, normSigma);
    return `Z = ${z.toFixed(2)} · P(X ≤ ${normX}) = ${cdf.toFixed(4)} · P(X > ${normX}) = ${(1 - cdf).toFixed(4)}`;
  }, [distKind, binK, binN, binP, poisK, poisLambda, normX, normMu, normSigma]);

  const maxBinCount = useMemo(
    () => (stats ? Math.max(1, ...stats.bins.map((b) => b.count)) : 1),
    [stats],
  );

  // Boxplot SVG coordinate mapper
  const mapBoxX = (val: number) => {
    if (!stats || stats.range === 0) return 160;
    return 24 + ((val - stats.min) / stats.range) * 272;
  };

  return (
    <div className="space-y-6 min-w-0">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <p className="text-xs font-medium text-fuchsia-700 dark:text-fuchsia-400">
            Cálculo Estatístico Local · Descritiva, Boxplot, Histograma, IC e Distribuições
          </p>
          <h1 className="mt-1.5 text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
            Calculadora Estatística Interativa
          </h1>
          <p className="mt-2 max-w-2xl text-sm sm:text-base text-slate-600 dark:text-slate-400">
            Cole conjuntos de dados (CSV, espaços ou quebras de linha) para calcular média,
            mediana, quartis, outliers pela regra de Tukey, histograma e intervalo de confiança t.
          </p>
        </div>

        <button
          type="button"
          onClick={() => setRawInput(STATS_PLAYGROUND_PRESETS[0].dataText)}
          className="inline-flex min-h-[40px] items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3.5 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200 whitespace-nowrap"
        >
          <RotateCcw className="h-3.5 w-3.5" />
          Restaurar exemplo
        </button>
      </div>

      {/* Presets bar */}
      <div className="flex flex-wrap gap-2">
        {STATS_PLAYGROUND_PRESETS.map((p) => (
          <button
            key={p.id}
            type="button"
            onClick={() => setRawInput(p.dataText)}
            className="max-w-full rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-left text-xs font-medium text-slate-700 hover:border-fuchsia-400 hover:bg-fuchsia-50/60 hover:text-fuchsia-800 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300 dark:hover:border-fuchsia-600 dark:hover:text-fuchsia-300 whitespace-normal sm:whitespace-nowrap transition-colors"
          >
            {p.category} · {p.title}
          </button>
        ))}
      </div>

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 items-start min-w-0">
        {/* Left: Data editor + Quick Distribution Calculator */}
        <div className="lg:col-span-5 space-y-5 min-w-0">
          <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]">
            <div className="flex items-center justify-between gap-2">
              <label
                htmlFor="pe-csv-input"
                className="flex items-center gap-2 text-xs font-semibold text-slate-800 dark:text-slate-200"
              >
                <Sigma className="h-4 w-4 text-fuchsia-600 dark:text-fuchsia-400" />
                Dados numéricos (CSV, espaço ou Enter)
              </label>
              <span className="font-mono text-xs tabular-nums text-slate-500 dark:text-slate-400">
                n = {values.length}
              </span>
            </div>
            <textarea
              id="pe-csv-input"
              rows={5}
              value={rawInput}
              onChange={(e) => setRawInput(e.target.value)}
              placeholder="Ex.: 10, 12, 15, 18, 20, 42"
              className="mt-2.5 w-full rounded-xl border border-slate-200 bg-slate-50 p-3 font-mono text-xs leading-relaxed text-slate-900 focus:border-fuchsia-500 focus:bg-white focus:outline-none dark:border-slate-700 dark:bg-[#080C15] dark:text-slate-100"
            />
            <div className="mt-3 flex flex-wrap items-center justify-between gap-2 text-xs">
              <span className="text-slate-500 dark:text-slate-400">
                Confiança para IC da média:
              </span>
              <div className="flex gap-1.5">
                {[0.9, 0.95, 0.99].map((c) => (
                  <button
                    key={c}
                    type="button"
                    onClick={() => setConfidence(c)}
                    className={`rounded-md px-2.5 py-1 font-mono text-xs font-semibold transition-colors ${
                      confidence === c
                        ? 'bg-fuchsia-600 text-white'
                        : 'border border-slate-200 text-slate-600 hover:bg-slate-50 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800'
                    }`}
                  >
                    {Math.round(c * 100)}%
                  </button>
                ))}
              </div>
            </div>
          </div>

          {/* Quick Distribution Calculator */}
          <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422] space-y-4">
            <div className="flex items-center justify-between gap-2">
              <h2 className="flex items-center gap-2 text-sm font-bold text-slate-900 dark:text-slate-100">
                <Calculator className="h-4 w-4 text-fuchsia-600 dark:text-fuchsia-400" />
                Calculadora de Probabilidade
              </h2>
            </div>

            <div className="flex flex-wrap gap-1.5">
              {(
                [
                  { id: 'normal', label: 'Normal Z' },
                  { id: 'binomial', label: 'Binomial' },
                  { id: 'poisson', label: 'Poisson' },
                ] as const
              ).map((t) => (
                <button
                  key={t.id}
                  type="button"
                  onClick={() => setDistKind(t.id)}
                  className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-colors ${
                    distKind === t.id
                      ? 'bg-fuchsia-600 text-white'
                      : 'border border-slate-200 text-slate-600 hover:bg-slate-50 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800'
                  }`}
                >
                  {t.label}
                </button>
              ))}
            </div>

            {distKind === 'normal' && (
              <div className="grid grid-cols-3 gap-2.5 text-xs">
                <label className="block">
                  <span className="text-slate-500 dark:text-slate-400">μ</span>
                  <input
                    type="number"
                    value={normMu}
                    onChange={(e) => setNormMu(Number(e.target.value))}
                    className="mt-1 w-full rounded-lg border border-slate-200 bg-slate-50 px-2.5 py-1.5 font-mono dark:border-slate-700 dark:bg-[#080C15]"
                  />
                </label>
                <label className="block">
                  <span className="text-slate-500 dark:text-slate-400">σ (&gt;0)</span>
                  <input
                    type="number"
                    min={0.1}
                    step={0.5}
                    value={normSigma}
                    onChange={(e) => setNormSigma(Math.max(0.01, Number(e.target.value)))}
                    className="mt-1 w-full rounded-lg border border-slate-200 bg-slate-50 px-2.5 py-1.5 font-mono dark:border-slate-700 dark:bg-[#080C15]"
                  />
                </label>
                <label className="block">
                  <span className="text-slate-500 dark:text-slate-400">x</span>
                  <input
                    type="number"
                    value={normX}
                    onChange={(e) => setNormX(Number(e.target.value))}
                    className="mt-1 w-full rounded-lg border border-slate-200 bg-slate-50 px-2.5 py-1.5 font-mono dark:border-slate-700 dark:bg-[#080C15]"
                  />
                </label>
              </div>
            )}

            {distKind === 'binomial' && (
              <div className="grid grid-cols-3 gap-2.5 text-xs">
                <label className="block">
                  <span className="text-slate-500 dark:text-slate-400">n</span>
                  <input
                    type="number"
                    min={1}
                    max={60}
                    value={binN}
                    onChange={(e) => setBinN(Math.max(1, Math.min(60, Math.round(Number(e.target.value)))))}
                    className="mt-1 w-full rounded-lg border border-slate-200 bg-slate-50 px-2.5 py-1.5 font-mono dark:border-slate-700 dark:bg-[#080C15]"
                  />
                </label>
                <label className="block">
                  <span className="text-slate-500 dark:text-slate-400">p (0–1)</span>
                  <input
                    type="number"
                    min={0}
                    max={1}
                    step={0.05}
                    value={binP}
                    onChange={(e) => setBinP(Math.max(0, Math.min(1, Number(e.target.value))))}
                    className="mt-1 w-full rounded-lg border border-slate-200 bg-slate-50 px-2.5 py-1.5 font-mono dark:border-slate-700 dark:bg-[#080C15]"
                  />
                </label>
                <label className="block">
                  <span className="text-slate-500 dark:text-slate-400">k</span>
                  <input
                    type="number"
                    min={0}
                    max={binN}
                    value={binK}
                    onChange={(e) => setBinK(Math.max(0, Math.min(binN, Math.round(Number(e.target.value)))))}
                    className="mt-1 w-full rounded-lg border border-slate-200 bg-slate-50 px-2.5 py-1.5 font-mono dark:border-slate-700 dark:bg-[#080C15]"
                  />
                </label>
              </div>
            )}

            {distKind === 'poisson' && (
              <div className="grid grid-cols-2 gap-2.5 text-xs">
                <label className="block">
                  <span className="text-slate-500 dark:text-slate-400">λ (taxa média)</span>
                  <input
                    type="number"
                    min={0.1}
                    step={0.5}
                    value={poisLambda}
                    onChange={(e) => setPoisLambda(Math.max(0.1, Number(e.target.value)))}
                    className="mt-1 w-full rounded-lg border border-slate-200 bg-slate-50 px-2.5 py-1.5 font-mono dark:border-slate-700 dark:bg-[#080C15]"
                  />
                </label>
                <label className="block">
                  <span className="text-slate-500 dark:text-slate-400">k ocorrências</span>
                  <input
                    type="number"
                    min={0}
                    max={50}
                    value={poisK}
                    onChange={(e) => setPoisK(Math.max(0, Math.round(Number(e.target.value))))}
                    className="mt-1 w-full rounded-lg border border-slate-200 bg-slate-50 px-2.5 py-1.5 font-mono dark:border-slate-700 dark:bg-[#080C15]"
                  />
                </label>
              </div>
            )}

            <div className="rounded-xl border border-fuchsia-200 bg-fuchsia-50/70 p-3 font-mono text-xs text-fuchsia-950 dark:border-fuchsia-900/60 dark:bg-fuchsia-950/30 dark:text-fuchsia-200">
              {quickDistResult}
            </div>
          </div>
        </div>

        {/* Right: Metrics, IC, Boxplot & Histogram */}
        <div className="lg:col-span-7 space-y-5 min-w-0">
          {!stats ? (
            <div className="rounded-2xl border border-dashed border-slate-300 bg-white p-8 text-center text-sm text-slate-500 dark:border-slate-700 dark:bg-[#0E1422] dark:text-slate-400">
              Digite pelo menos 1 número válido à esquerda para visualizar as métricas e gráficos.
            </div>
          ) : (
            <>
              {/* Metrics Grid */}
              <div className="grid grid-cols-2 gap-3 sm:grid-cols-3">
                {[
                  { label: 'Média (x̄)', value: stats.mean.toFixed(3) },
                  { label: 'Mediana (Q2)', value: stats.median.toFixed(3) },
                  {
                    label: 'Moda(s)',
                    value: stats.modes.length ? stats.modes.slice(0, 3).join(', ') : 'Amodal',
                  },
                  { label: 'Desvio-padrão (s)', value: stats.stdSample.toFixed(3) },
                  { label: 'Variância (s²)', value: stats.varianceSample.toFixed(3) },
                  { label: 'CV (%)', value: `${stats.cvPercent.toFixed(1)}%` },
                  { label: 'Q1 / Q3', value: `${stats.q1.toFixed(2)} / ${stats.q3.toFixed(2)}` },
                  { label: 'IQR (Q3 − Q1)', value: stats.iqr.toFixed(3) },
                  { label: 'Min / Max', value: `${stats.min} / ${stats.max}` },
                ].map((m) => (
                  <div
                    key={m.label}
                    className="rounded-xl border border-slate-200 bg-white p-3.5 dark:border-slate-800 dark:bg-[#0E1422]"
                  >
                    <p className="text-[11px] font-medium text-slate-500 dark:text-slate-400">
                      {m.label}
                    </p>
                    <p className="mt-1 font-mono text-sm font-bold tabular-nums text-slate-900 dark:text-slate-50 truncate">
                      {m.value}
                    </p>
                  </div>
                ))}
              </div>

              {/* IC & Outliers */}
              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
                <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422]">
                  <p className="text-xs font-semibold text-slate-800 dark:text-slate-200">
                    IC {Math.round(confidence * 100)}% para μ ({ic ? ic.critLabel : '—'})
                  </p>
                  {ic ? (
                    <div className="mt-2 space-y-1 font-mono text-xs">
                      <p className="text-sm font-bold text-fuchsia-700 dark:text-fuchsia-300">
                        [{ic.lower.toFixed(3)}, {ic.upper.toFixed(3)}]
                      </p>
                      <p className="text-slate-500 dark:text-slate-400">
                        Erro-padrão = {ic.se.toFixed(3)} · Margem = ±{ic.marginError.toFixed(3)}
                      </p>
                    </div>
                  ) : (
                    <p className="mt-2 text-xs text-slate-500">Requer n ≥ 2 observações.</p>
                  )}
                </div>

                <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-[#0E1422]">
                  <p className="text-xs font-semibold text-slate-800 dark:text-slate-200">
                    Outliers (Regra de Tukey 1,5·IQR)
                  </p>
                  <p className="mt-2 font-mono text-xs text-slate-600 dark:text-slate-300">
                    Limites: [{stats.lowerFence.toFixed(2)}, {stats.upperFence.toFixed(2)}]
                  </p>
                  <p className="mt-1 font-mono text-xs font-semibold text-amber-700 dark:text-amber-300">
                    {stats.outliers.length
                      ? `Outliers detectados: ${stats.outliers.join(', ')}`
                      : 'Nenhum outlier fora das cercas.'}
                  </p>
                </div>
              </div>

              {/* Boxplot SVG */}
              <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]">
                <h2 className="text-xs font-semibold text-slate-700 dark:text-slate-200">
                  Boxplot (Resumo dos 5 Números + Outliers)
                </h2>
                <svg viewBox="0 0 320 90" className="mt-3 w-full h-24">
                  <line x1="24" y1="72" x2="296" y2="72" stroke="currentColor" strokeOpacity="0.2" />
                  <line
                    x1={mapBoxX(stats.min)}
                    y1="40"
                    x2={mapBoxX(stats.q1)}
                    y2="40"
                    stroke="#d946ef"
                    strokeWidth="2"
                  />
                  <line
                    x1={mapBoxX(stats.q3)}
                    y1="40"
                    x2={mapBoxX(stats.max)}
                    y2="40"
                    stroke="#d946ef"
                    strokeWidth="2"
                  />
                  <line
                    x1={mapBoxX(stats.min)}
                    y1="30"
                    x2={mapBoxX(stats.min)}
                    y2="50"
                    stroke="#d946ef"
                    strokeWidth="2"
                  />
                  <line
                    x1={mapBoxX(stats.max)}
                    y1="30"
                    x2={mapBoxX(stats.max)}
                    y2="50"
                    stroke="#d946ef"
                    strokeWidth="2"
                  />
                  <rect
                    x={mapBoxX(stats.q1)}
                    y="22"
                    width={Math.max(2, mapBoxX(stats.q3) - mapBoxX(stats.q1))}
                    height="36"
                    rx="4"
                    fill="#d946ef"
                    fillOpacity="0.2"
                    stroke="#d946ef"
                    strokeWidth="2"
                  />
                  <line
                    x1={mapBoxX(stats.median)}
                    y1="22"
                    x2={mapBoxX(stats.median)}
                    y2="58"
                    stroke="#ec4899"
                    strokeWidth="3"
                  />
                  {stats.outliers.map((outVal, i) => (
                    <circle
                      key={i}
                      cx={mapBoxX(outVal)}
                      cy="40"
                      r="4"
                      fill="#f59e0b"
                    />
                  ))}
                  <text x="24" y="85" fontSize="9" fill="currentColor" opacity="0.65">
                    {stats.min.toFixed(1)}
                  </text>
                  <text
                    x={mapBoxX(stats.median)}
                    y="15"
                    textAnchor="middle"
                    fontSize="9"
                    fill="#ec4899"
                  >
                    Md={stats.median.toFixed(1)}
                  </text>
                  <text
                    x="296"
                    y="85"
                    textAnchor="end"
                    fontSize="9"
                    fill="currentColor"
                    opacity="0.65"
                  >
                    {stats.max.toFixed(1)}
                  </text>
                </svg>
              </div>

              {/* Histogram SVG */}
              <div className="rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]">
                <h2 className="text-xs font-semibold text-slate-700 dark:text-slate-200">
                  Histograma de Frequências ({stats.bins.length} classes)
                </h2>
                <div className="mt-4 grid grid-cols-1 gap-2">
                  {stats.bins.map((b) => (
                    <div key={b.label} className="flex items-center gap-3 text-xs">
                      <span className="w-24 shrink-0 font-mono text-[11px] tabular-nums text-slate-500 dark:text-slate-400">
                        {b.label}
                      </span>
                      <div className="flex-1 h-5 rounded-md bg-slate-100 dark:bg-slate-800/80 overflow-hidden">
                        <div
                          className="h-full rounded-md bg-gradient-to-r from-fuchsia-500 to-pink-500 transition-all duration-300"
                          style={{ width: `${(b.count / maxBinCount) * 100}%` }}
                        />
                      </div>
                      <span className="w-8 shrink-0 text-right font-mono font-semibold tabular-nums text-slate-700 dark:text-slate-200">
                        {b.count}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
