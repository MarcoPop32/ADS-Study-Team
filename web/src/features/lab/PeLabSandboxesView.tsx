import { useMemo, useState, type MouseEvent } from 'react';
import { BarChart3, Calculator, RefreshCw, ScatterChart, Sigma, Table2 } from 'lucide-react';
import type { CheatSheetPanel } from '../../types/study';
import { sanitizeStudyHtml } from '../../utils/safeHtml';
import {
  binomialCdf,
  binomialPmf,
  exponentialCdf,
  exponentialPdf,
  hypothesisTestMean,
  linearRegression,
  normalCdf,
  normalPdf,
  normalQuantile,
  poissonCdf,
  poissonPmf,
  studentTCritical,
  T_TABLE_CONFIDENCES,
  T_TABLE_DFS,
  Z_TABLE_HUNDREDTHS,
  Z_TABLE_TENTHS,
} from '../../utils/statsEngine';

interface PeLabSandboxesViewProps {
  cheatsheet: CheatSheetPanel[];
  onOpenInPlayground: (data: string) => void;
}

type PeLabTab = 'dist' | 'tcl' | 'ic' | 'reg' | 'tabelas' | 'cheatsheet';

interface Point2D {
  x: number;
  y: number;
}

const DEFAULT_REG_POINTS: Point2D[] = [
  { x: 1, y: 18 },
  { x: 2, y: 24 },
  { x: 3, y: 29 },
  { x: 4, y: 38 },
  { x: 5, y: 44 },
  { x: 6, y: 52 },
  { x: 7, y: 59 },
  { x: 8, y: 67 },
];

export function PeLabSandboxesView({ cheatsheet, onOpenInPlayground }: PeLabSandboxesViewProps) {
  const [tab, setTab] = useState<PeLabTab>('dist');

  // 1. Distributions
  const [distType, setDistType] = useState<'binomial' | 'poisson' | 'normal' | 'exponencial'>('normal');
  const [binN, setBinN] = useState(12);
  const [binP, setBinP] = useState(0.4);
  const [binK, setBinK] = useState(5);
  const [poisL, setPoisL] = useState(4.0);
  const [poisK, setPoisK] = useState(4);
  const [normMu, setNormMu] = useState(100);
  const [normSigma, setNormSigma] = useState(15);
  const [normCutoff, setNormCutoff] = useState(120);
  const [expL, setExpL] = useState(0.5);
  const [expCutoff, setExpCutoff] = useState(2.0);

  // 2. LGN & TCL
  const [lgnProb, setLgnProb] = useState(0.5);
  const [lgnSeed, setLgnSeed] = useState(1);
  const [tclPop, setTclPop] = useState<'uniform' | 'exp'>('exp');
  const [tclN, setTclN] = useState(30);
  const [tclSeed, setTclSeed] = useState(1);

  // 3. IC 100 Intervalos & Testes de Hipóteses
  const [icConf, setIcConf] = useState(0.95);
  const [icN, setIcN] = useState(25);
  const [icSeed, setIcSeed] = useState(1);
  const [testMean, setTestMean] = useState(52.8);
  const [testMu0, setTestMu0] = useState(50);
  const [testSd, setTestSd] = useState(8);
  const [testN, setTestN] = useState(36);
  const [testAlpha, setTestAlpha] = useState(0.05);
  const [testAlt, setTestAlt] = useState<'two' | 'left' | 'right'>('two');

  // 4. Regressão Linear
  const [regPoints, setRegPoints] = useState<Point2D[]>(DEFAULT_REG_POINTS);

  // 5. Tabelas Z & t
  const [tableTab, setTableTab] = useState<'z' | 't'>('z');

  // 6. Cheat Sheet
  const [csTab, setCsTab] = useState(0);

  // Deterministic pseudo-random helper per seed so interactions are reproducible & instant
  const makeRng = (seed: number) => {
    let s = (seed * 9301 + 49297) % 233280;
    return () => {
      s = (s * 9301 + 49297) % 233280;
      return s / 233280;
    };
  };

  // --- Computed: Distributions ---
  const discreteBars = useMemo(() => {
    if (distType === 'binomial') {
      const items = [];
      for (let k = 0; k <= binN; k++) {
        items.push({ k, p: binomialPmf(k, binN, binP), highlighted: k <= binK });
      }
      return items;
    }
    if (distType === 'poisson') {
      const maxK = Math.max(12, Math.ceil(poisL + 4 * Math.sqrt(poisL + 1)));
      const items = [];
      for (let k = 0; k <= maxK; k++) {
        items.push({ k, p: poissonPmf(k, poisL), highlighted: k <= poisK });
      }
      return items;
    }
    return [];
  }, [distType, binN, binP, binK, poisL, poisK]);

  const continuousPath = useMemo(() => {
    if (distType === 'normal') {
      const minX = normMu - 4 * normSigma;
      const maxX = normMu + 4 * normSigma;
      const pts: string[] = [];
      const fillPts: string[] = ['M 24 132'];
      let maxY = 0;
      const samples = [];
      for (let i = 0; i <= 80; i++) {
        const x = minX + (i / 80) * (maxX - minX);
        const y = normalPdf(x, normMu, normSigma);
        if (y > maxY) maxY = y;
        samples.push({ x, y });
      }
      for (let i = 0; i < samples.length; i++) {
        const sx = 24 + (i / 80) * 352;
        const sy = 132 - (samples[i].y / (maxY || 1)) * 106;
        pts.push(`${i === 0 ? 'M' : 'L'} ${sx.toFixed(1)} ${sy.toFixed(1)}`);
        if (samples[i].x <= normCutoff) {
          fillPts.push(`L ${sx.toFixed(1)} ${sy.toFixed(1)}`);
        }
      }
      const cutRatio = Math.min(1, Math.max(0, (normCutoff - minX) / (maxX - minX)));
      const cutSvgX = 24 + cutRatio * 352;
      fillPts.push(`L ${cutSvgX.toFixed(1)} 132 Z`);
      const probLe = normalCdf(normCutoff, normMu, normSigma);
      return { stroke: pts.join(' '), fill: fillPts.join(' '), probLe, cutSvgX, minX, maxX };
    }
    if (distType === 'exponencial') {
      const maxX = Math.max(6, 5 / expL);
      const pts: string[] = [];
      const fillPts: string[] = ['M 24 132'];
      const maxY = exponentialPdf(0, expL);
      const samples = [];
      for (let i = 0; i <= 80; i++) {
        const x = (i / 80) * maxX;
        const y = exponentialPdf(x, expL);
        samples.push({ x, y });
      }
      for (let i = 0; i < samples.length; i++) {
        const sx = 24 + (i / 80) * 352;
        const sy = 132 - (samples[i].y / (maxY || 1)) * 106;
        pts.push(`${i === 0 ? 'M' : 'L'} ${sx.toFixed(1)} ${sy.toFixed(1)}`);
        if (samples[i].x <= expCutoff) {
          fillPts.push(`L ${sx.toFixed(1)} ${sy.toFixed(1)}`);
        }
      }
      const cutRatio = Math.min(1, Math.max(0, expCutoff / maxX));
      const cutSvgX = 24 + cutRatio * 352;
      fillPts.push(`L ${cutSvgX.toFixed(1)} 132 Z`);
      const probLe = exponentialCdf(expCutoff, expL);
      return { stroke: pts.join(' '), fill: fillPts.join(' '), probLe, cutSvgX, minX: 0, maxX };
    }
    return null;
  }, [distType, normMu, normSigma, normCutoff, expL, expCutoff]);

  // --- Computed: LGN & TCL ---
  const lgnTrace = useMemo(() => {
    const rng = makeRng(lgnSeed * 17);
    let hits = 0;
    const points: string[] = [];
    for (let i = 1; i <= 120; i++) {
      if (rng() < lgnProb) hits++;
      const freq = hits / i;
      const x = 20 + ((i - 1) / 119) * 340;
      const y = 120 - freq * 96;
      points.push(`${i === 1 ? 'M' : 'L'} ${x.toFixed(1)} ${y.toFixed(1)}`);
    }
    return { path: points.join(' '), finalFreq: hits / 120 };
  }, [lgnProb, lgnSeed]);

  const tclHistogram = useMemo(() => {
    const rng = makeRng(tclSeed * 31 + tclN);
    const reps = 400;
    const means: number[] = [];
    for (let r = 0; r < reps; r++) {
      let sum = 0;
      for (let i = 0; i < tclN; i++) {
        const u = Math.max(1e-6, rng());
        sum += tclPop === 'uniform' ? u : -Math.log(1 - u); // Exp(1) mean = 1
      }
      means.push(sum / tclN);
    }
    const min = Math.min(...means);
    const max = Math.max(...means);
    const span = Math.max(0.01, max - min);
    const bins = Array.from({ length: 12 }, () => 0);
    for (const m of means) {
      const idx = Math.min(11, Math.floor(((m - min) / span) * 12));
      bins[idx]++;
    }
    const avg = means.reduce((a, b) => a + b, 0) / reps;
    return { bins, maxBin: Math.max(1, ...bins), avg, min, max };
  }, [tclPop, tclN, tclSeed]);

  // --- Computed: 100 Confidence Intervals ---
  const icIntervals = useMemo(() => {
    const rng = makeRng(icSeed * 53 + icN);
    const zCrit = normalQuantile(0.5 + icConf / 2);
    const trueMu = 50;
    const sigma = 10;
    const me = zCrit * (sigma / Math.sqrt(icN));
    const list: Array<{ lower: number; upper: number; hits: boolean }> = [];
    for (let k = 0; k < 100; k++) {
      // Box-Muller normal sample mean ~ N(50, (10/sqrt(n))^2)
      const u1 = Math.max(1e-6, rng());
      const u2 = rng();
      const z = Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
      const xBar = trueMu + z * (sigma / Math.sqrt(icN));
      const lower = xBar - me;
      const upper = xBar + me;
      list.push({ lower, upper, hits: lower <= trueMu && trueMu <= upper });
    }
    const hitCount = list.filter((it) => it.hits).length;
    return { list, hitCount, me };
  }, [icConf, icN, icSeed]);

  const hypResult = useMemo(
    () =>
      hypothesisTestMean({
        sampleMean: testMean,
        mu0: testMu0,
        sd: testSd,
        n: testN,
        sigmaKnown: true,
        alpha: testAlpha,
        alternative: testAlt,
      }),
    [testMean, testMu0, testSd, testN, testAlpha, testAlt],
  );

  // --- Computed: Linear Regression ---
  const regResult = useMemo(() => linearRegression(regPoints), [regPoints]);

  const handleScatterClick = (e: MouseEvent<SVGSVGElement>) => {
    const rect = e.currentTarget.getBoundingClientRect();
    const relX = (e.clientX - rect.left) / rect.width;
    const relY = (e.clientY - rect.top) / rect.height;
    const xVal = Math.max(0.2, Math.min(9.8, ((relX * 360 - 32) / 308) * 10));
    const yVal = Math.max(2, Math.min(98, ((180 - relY * 200) / 160) * 100));
    setRegPoints((prev) => [...prev, { x: Number(xVal.toFixed(2)), y: Number(yVal.toFixed(1)) }]);
  };

  return (
    <div className="space-y-6 min-w-0">
      <div>
        <p className="text-xs font-medium text-fuchsia-700 dark:text-fuchsia-400">
          Simuladores Estatísticos Interativos · Distribuições, TCL, IC, Testes e Regressão
        </p>
        <h1 className="mt-1.5 text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">
          Laboratório Estatístico (PE)
        </h1>
        <p className="mt-2 max-w-2xl text-sm sm:text-base text-slate-600 dark:text-slate-400">
          Explore distribuições de probabilidade com área sombreada, convergência da Lei dos Grandes
          Números, Teorema Central do Limite, 100 intervalos de confiança, p-valor, regressão linear e
          tabelas Z/t.
        </p>
      </div>

      {/* Tabs */}
      <div className="flex flex-wrap gap-2">
        {(
          [
            { id: 'dist', label: '1 · Distribuições', icon: BarChart3 },
            { id: 'tcl', label: '2 · LGN & TCL', icon: RefreshCw },
            { id: 'ic', label: '3 · IC & Testes p-valor', icon: Sigma },
            { id: 'reg', label: '4 · Regressão Linear', icon: ScatterChart },
            { id: 'tabelas', label: '5 · Tabelas Z & t', icon: Table2 },
            { id: 'cheatsheet', label: '6 · Cheat Sheet PE', icon: Calculator },
          ] as const
        ).map((t) => {
          const Icon = t.icon;
          return (
            <button
              key={t.id}
              type="button"
              onClick={() => setTab(t.id)}
              className={`inline-flex min-h-[38px] items-center gap-1.5 rounded-lg border px-3 py-1.5 text-xs font-semibold transition-colors ${
                tab === t.id
                  ? 'border-fuchsia-500 bg-fuchsia-600 text-white'
                  : 'border-slate-200 bg-white text-slate-700 hover:bg-slate-50 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300 dark:hover:bg-slate-800'
              }`}
            >
              <Icon className="h-3.5 w-3.5" />
              {t.label}
            </button>
          );
        })}
      </div>

      {/* 1. DISTRIBUIÇÕES */}
      {tab === 'dist' && (
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 min-w-0">
          <div className="lg:col-span-5 rounded-2xl border border-slate-200 bg-white p-5 space-y-4 dark:border-slate-800 dark:bg-[#0E1422]">
            <div className="flex flex-wrap gap-1.5">
              {(
                [
                  { id: 'normal', label: 'Normal N(μ,σ²)' },
                  { id: 'binomial', label: 'Binomial(n,p)' },
                  { id: 'poisson', label: 'Poisson(λ)' },
                  { id: 'exponencial', label: 'Exponencial(λ)' },
                ] as const
              ).map((d) => (
                <button
                  key={d.id}
                  type="button"
                  onClick={() => setDistType(d.id)}
                  className={`rounded-lg px-2.5 py-1.5 text-xs font-semibold transition-colors ${
                    distType === d.id
                      ? 'bg-fuchsia-600 text-white'
                      : 'border border-slate-200 text-slate-600 dark:border-slate-700 dark:text-slate-300'
                  }`}
                >
                  {d.label}
                </button>
              ))}
            </div>

            {distType === 'normal' && (
              <div className="space-y-3 text-xs">
                <label className="block">
                  <span>Média μ: <strong>{normMu}</strong></span>
                  <input type="range" min={50} max={150} value={normMu} onChange={(e) => setNormMu(Number(e.target.value))} className="mt-1 w-full accent-fuchsia-600" />
                </label>
                <label className="block">
                  <span>Desvio-padrão σ: <strong>{normSigma}</strong></span>
                  <input type="range" min={5} max={35} value={normSigma} onChange={(e) => setNormSigma(Number(e.target.value))} className="mt-1 w-full accent-fuchsia-600" />
                </label>
                <label className="block">
                  <span>Corte x (área ≤ x): <strong>{normCutoff}</strong></span>
                  <input type="range" min={normMu - 4 * normSigma} max={normMu + 4 * normSigma} value={normCutoff} onChange={(e) => setNormCutoff(Number(e.target.value))} className="mt-1 w-full accent-fuchsia-600" />
                </label>
                <div className="rounded-xl bg-fuchsia-50 p-3 font-mono text-fuchsia-950 dark:bg-fuchsia-950/40 dark:text-fuchsia-200">
                  Z = {((normCutoff - normMu) / normSigma).toFixed(2)} · P(X ≤ {normCutoff}) ={' '}
                  <strong>{normalCdf(normCutoff, normMu, normSigma).toFixed(4)}</strong>
                </div>
              </div>
            )}

            {distType === 'binomial' && (
              <div className="space-y-3 text-xs">
                <label className="block">
                  <span>Tentativas n: <strong>{binN}</strong></span>
                  <input type="range" min={3} max={25} value={binN} onChange={(e) => setBinN(Number(e.target.value))} className="mt-1 w-full accent-fuchsia-600" />
                </label>
                <label className="block">
                  <span>Probabilidade p: <strong>{binP.toFixed(2)}</strong></span>
                  <input type="range" min={0.05} max={0.95} step={0.05} value={binP} onChange={(e) => setBinP(Number(e.target.value))} className="mt-1 w-full accent-fuchsia-600" />
                </label>
                <label className="block">
                  <span>Corte k (destacar ≤ k): <strong>{binK}</strong></span>
                  <input type="range" min={0} max={binN} value={binK} onChange={(e) => setBinK(Number(e.target.value))} className="mt-1 w-full accent-fuchsia-600" />
                </label>
                <div className="rounded-xl bg-fuchsia-50 p-3 font-mono text-fuchsia-950 dark:bg-fuchsia-950/40 dark:text-fuchsia-200">
                  P(X = {binK}) = {binomialPmf(binK, binN, binP).toFixed(4)} · P(X ≤ {binK}) ={' '}
                  <strong>{binomialCdf(binK, binN, binP).toFixed(4)}</strong>
                </div>
              </div>
            )}

            {distType === 'poisson' && (
              <div className="space-y-3 text-xs">
                <label className="block">
                  <span>Taxa média λ: <strong>{poisL.toFixed(1)}</strong></span>
                  <input type="range" min={0.5} max={12} step={0.5} value={poisL} onChange={(e) => setPoisL(Number(e.target.value))} className="mt-1 w-full accent-fuchsia-600" />
                </label>
                <label className="block">
                  <span>Corte k (destacar ≤ k): <strong>{poisK}</strong></span>
                  <input type="range" min={0} max={18} value={poisK} onChange={(e) => setPoisK(Number(e.target.value))} className="mt-1 w-full accent-fuchsia-600" />
                </label>
                <div className="rounded-xl bg-fuchsia-50 p-3 font-mono text-fuchsia-950 dark:bg-fuchsia-950/40 dark:text-fuchsia-200">
                  P(X = {poisK}) = {poissonPmf(poisK, poisL).toFixed(4)} · P(X ≤ {poisK}) ={' '}
                  <strong>{poissonCdf(poisK, poisL).toFixed(4)}</strong>
                </div>
              </div>
            )}

            {distType === 'exponencial' && (
              <div className="space-y-3 text-xs">
                <label className="block">
                  <span>Taxa λ (eventos/unid): <strong>{expL.toFixed(2)}</strong> (E[X]={(1 / expL).toFixed(2)})</span>
                  <input type="range" min={0.1} max={2.0} step={0.1} value={expL} onChange={(e) => setExpL(Number(e.target.value))} className="mt-1 w-full accent-fuchsia-600" />
                </label>
                <label className="block">
                  <span>Tempo limite t: <strong>{expCutoff.toFixed(1)}</strong></span>
                  <input type="range" min={0.2} max={10} step={0.2} value={expCutoff} onChange={(e) => setExpCutoff(Number(e.target.value))} className="mt-1 w-full accent-fuchsia-600" />
                </label>
                <div className="rounded-xl bg-fuchsia-50 p-3 font-mono text-fuchsia-950 dark:bg-fuchsia-950/40 dark:text-fuchsia-200">
                  P(X ≤ {expCutoff.toFixed(1)}) = 1 − e^(−λt) ={' '}
                  <strong>{exponentialCdf(expCutoff, expL).toFixed(4)}</strong>
                </div>
              </div>
            )}
          </div>

          <div className="lg:col-span-7 rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422] min-w-0">
            <h2 className="text-sm font-bold text-slate-900 dark:text-slate-100">
              Visualização da Probabilidade / Densidade
            </h2>
            {continuousPath ? (
              <svg viewBox="0 0 400 155" className="mt-3 w-full h-48">
                <path d={continuousPath.fill} fill="#d946ef" fillOpacity="0.28" />
                <path d={continuousPath.stroke} fill="none" stroke="#d946ef" strokeWidth="2.5" />
                <line x1={continuousPath.cutSvgX} y1="22" x2={continuousPath.cutSvgX} y2="132" stroke="#ec4899" strokeDasharray="4 3" strokeWidth="2" />
                <line x1="24" y1="132" x2="376" y2="132" stroke="currentColor" strokeOpacity="0.3" />
                <text x="24" y="147" fontSize="10" fill="currentColor" opacity="0.65">
                  {continuousPath.minX.toFixed(1)}
                </text>
                <text x={continuousPath.cutSvgX} y="16" textAnchor="middle" fontSize="10" fill="#ec4899">
                  P≤ = {(continuousPath.probLe * 100).toFixed(1)}%
                </text>
                <text x="376" y="147" textAnchor="end" fontSize="10" fill="currentColor" opacity="0.65">
                  {continuousPath.maxX.toFixed(1)}
                </text>
              </svg>
            ) : (
              <svg viewBox="0 0 400 155" className="mt-3 w-full h-48">
                {(() => {
                  const maxP = Math.max(0.05, ...discreteBars.map((b) => b.p));
                  const slot = 352 / Math.max(1, discreteBars.length);
                  return discreteBars.map((b, i) => {
                    const h = (b.p / maxP) * 104;
                    const x = 24 + i * slot + 2;
                    const w = Math.max(4, slot - 4);
                    return (
                      <g key={b.k}>
                        <rect
                          x={x}
                          y={132 - h}
                          width={w}
                          height={h}
                          rx="3"
                          fill={b.highlighted ? '#d946ef' : '#64748b'}
                          fillOpacity={b.highlighted ? 0.85 : 0.3}
                        />
                        {discreteBars.length <= 16 && (
                          <text x={x + w / 2} y="146" textAnchor="middle" fontSize="9" fill="currentColor" opacity="0.7">
                            {b.k}
                          </text>
                        )}
                      </g>
                    );
                  });
                })()}
                <line x1="24" y1="132" x2="376" y2="132" stroke="currentColor" strokeOpacity="0.3" />
              </svg>
            )}
          </div>
        </div>
      )}

      {/* 2. LGN & TCL */}
      {tab === 'tcl' && (
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-2 min-w-0">
          <div className="rounded-2xl border border-slate-200 bg-white p-5 space-y-4 dark:border-slate-800 dark:bg-[#0E1422]">
            <div className="flex items-center justify-between gap-2">
              <h2 className="text-sm font-bold text-slate-900 dark:text-slate-100">
                Lei dos Grandes Números (LGN · 120 ensaios)
              </h2>
              <button
                type="button"
                onClick={() => setLgnSeed((s) => s + 1)}
                className="inline-flex items-center gap-1 rounded-lg bg-fuchsia-600 px-3 py-1.5 text-xs font-semibold text-white hover:bg-fuchsia-500"
              >
                <RefreshCw className="h-3.5 w-3.5" />
                Simular novamente
              </button>
            </div>
            <label className="block text-xs">
              <span>Probabilidade real p da moeda/evento: <strong>{lgnProb.toFixed(2)}</strong></span>
              <input type="range" min={0.1} max={0.9} step={0.05} value={lgnProb} onChange={(e) => setLgnProb(Number(e.target.value))} className="mt-1 w-full accent-fuchsia-600" />
            </label>
            <svg viewBox="0 0 380 140" className="w-full h-40">
              <line x1="20" y1={120 - lgnProb * 96} x2="360" y2={120 - lgnProb * 96} stroke="#10b981" strokeDasharray="5 3" strokeWidth="2" />
              <path d={lgnTrace.path} fill="none" stroke="#d946ef" strokeWidth="2.2" />
              <line x1="20" y1="120" x2="360" y2="120" stroke="currentColor" strokeOpacity="0.25" />
              <text x="24" y={115 - lgnProb * 96} fontSize="10" fill="#10b981">
                Alvo teórico p = {lgnProb.toFixed(2)}
              </text>
              <text x="356" y="135" textAnchor="end" fontSize="10" fill="currentColor" opacity="0.7">
                Frequência em n=120: {lgnTrace.finalFreq.toFixed(3)}
              </text>
            </svg>
          </div>

          <div className="rounded-2xl border border-slate-200 bg-white p-5 space-y-4 dark:border-slate-800 dark:bg-[#0E1422]">
            <div className="flex items-center justify-between gap-2">
              <h2 className="text-sm font-bold text-slate-900 dark:text-slate-100">
                Teorema Central do Limite (400 médias X̄)
              </h2>
              <button
                type="button"
                onClick={() => setTclSeed((s) => s + 1)}
                className="inline-flex items-center gap-1 rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-semibold dark:border-slate-700"
              >
                Reamostrar
              </button>
            </div>
            <div className="flex flex-wrap items-center gap-2 text-xs">
              <button
                type="button"
                onClick={() => setTclPop('exp')}
                className={`rounded-md px-2.5 py-1 font-semibold ${tclPop === 'exp' ? 'bg-fuchsia-600 text-white' : 'border border-slate-200 dark:border-slate-700'}`}
              >
                População Exponencial (assimétrica)
              </button>
              <button
                type="button"
                onClick={() => setTclPop('uniform')}
                className={`rounded-md px-2.5 py-1 font-semibold ${tclPop === 'uniform' ? 'bg-fuchsia-600 text-white' : 'border border-slate-200 dark:border-slate-700'}`}
              >
                População Uniforme U(0,1)
              </button>
            </div>
            <div className="flex items-center gap-2 text-xs">
              <span>Tamanho amostral n:</span>
              {[1, 5, 15, 30, 50].map((nVal) => (
                <button
                  key={nVal}
                  type="button"
                  onClick={() => setTclN(nVal)}
                  className={`rounded px-2.5 py-1 font-mono font-semibold ${tclN === nVal ? 'bg-fuchsia-600 text-white' : 'border border-slate-200 dark:border-slate-700'}`}
                >
                  n={nVal}
                </button>
              ))}
            </div>
            <svg viewBox="0 0 380 140" className="w-full h-40">
              {tclHistogram.bins.map((cnt, i) => {
                const h = (cnt / tclHistogram.maxBin) * 102;
                const x = 20 + i * 28.3;
                return (
                  <rect
                    key={i}
                    x={x}
                    y={122 - h}
                    width="24"
                    height={h}
                    rx="3"
                    fill="#ec4899"
                    fillOpacity="0.8"
                  />
                );
              })}
              <line x1="20" y1="122" x2="360" y2="122" stroke="currentColor" strokeOpacity="0.25" />
              <text x="20" y="136" fontSize="9.5" fill="currentColor" opacity="0.7">
                Média das X̄: {tclHistogram.avg.toFixed(3)} (quanto maior n, mais próxima da Normal)
              </text>
            </svg>
          </div>
        </div>
      )}

      {/* 3. IC (100 INTERVALOS) & TESTES DE HIPÓTESES */}
      {tab === 'ic' && (
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-2 min-w-0">
          <div className="rounded-2xl border border-slate-200 bg-white p-5 space-y-4 dark:border-slate-800 dark:bg-[#0E1422]">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 className="text-sm font-bold text-slate-900 dark:text-slate-100">
                Simulador de 100 Intervalos de Confiança (μ = 50)
              </h2>
              <button
                type="button"
                onClick={() => setIcSeed((s) => s + 1)}
                className="rounded-lg bg-fuchsia-600 px-3 py-1.5 text-xs font-semibold text-white hover:bg-fuchsia-500"
              >
                Gerar 100 ICs
              </button>
            </div>
            <div className="flex flex-wrap items-center gap-3 text-xs">
              {[0.9, 0.95, 0.99].map((c) => (
                <button
                  key={c}
                  type="button"
                  onClick={() => setIcConf(c)}
                  className={`rounded-md px-2.5 py-1 font-mono font-semibold ${icConf === c ? 'bg-fuchsia-600 text-white' : 'border border-slate-200 dark:border-slate-700'}`}
                >
                  {Math.round(c * 100)}%
                </button>
              ))}
              <label className="flex items-center gap-2">
                <span>n={icN}</span>
                <input type="range" min={10} max={80} step={5} value={icN} onChange={(e) => setIcN(Number(e.target.value))} className="w-24 accent-fuchsia-600" />
              </label>
            </div>
            <div className="rounded-xl bg-slate-50 p-3 text-xs font-mono dark:bg-[#080C15]">
              Cobertura observada: <strong className="text-emerald-600 dark:text-emerald-400">{icIntervals.hitCount}/100</strong> ICs contêm μ = 50 (±{icIntervals.me.toFixed(2)})
            </div>
            <svg viewBox="0 0 360 220" className="w-full h-56 rounded-lg bg-slate-50/70 dark:bg-[#080C15]">
              <line x1="180" y1="6" x2="180" y2="214" stroke="#94a3b8" strokeDasharray="3 3" />
              {icIntervals.list.map((it, idx) => {
                const mapX = (v: number) => 180 + (v - 50) * 14;
                const y = 8 + idx * 2.02;
                return (
                  <line
                    key={idx}
                    x1={Math.max(4, mapX(it.lower))}
                    y1={y}
                    x2={Math.min(356, mapX(it.upper))}
                    y2={y}
                    stroke={it.hits ? '#10b981' : '#f59e0b'}
                    strokeWidth={it.hits ? 1.4 : 2.1}
                  />
                );
              })}
            </svg>
          </div>

          <div className="rounded-2xl border border-slate-200 bg-white p-5 space-y-4 dark:border-slate-800 dark:bg-[#0E1422]">
            <h2 className="text-sm font-bold text-slate-900 dark:text-slate-100">
              Teste de Hipóteses Z & Decisão via p-valor
            </h2>
            <div className="grid grid-cols-2 gap-3 text-xs">
              <label className="block">
                <span>H₀: μ₀</span>
                <input type="number" value={testMu0} onChange={(e) => setTestMu0(Number(e.target.value))} className="mt-1 w-full rounded-lg border border-slate-200 bg-slate-50 px-2.5 py-1.5 font-mono dark:border-slate-700 dark:bg-[#080C15]" />
              </label>
              <label className="block">
                <span>Média amostral x̄</span>
                <input type="number" step={0.2} value={testMean} onChange={(e) => setTestMean(Number(e.target.value))} className="mt-1 w-full rounded-lg border border-slate-200 bg-slate-50 px-2.5 py-1.5 font-mono dark:border-slate-700 dark:bg-[#080C15]" />
              </label>
              <label className="block">
                <span>Desvio σ</span>
                <input type="number" min={0.1} value={testSd} onChange={(e) => setTestSd(Math.max(0.1, Number(e.target.value)))} className="mt-1 w-full rounded-lg border border-slate-200 bg-slate-50 px-2.5 py-1.5 font-mono dark:border-slate-700 dark:bg-[#080C15]" />
              </label>
              <label className="block">
                <span>Amostra n</span>
                <input type="number" min={2} value={testN} onChange={(e) => setTestN(Math.max(2, Math.round(Number(e.target.value))))} className="mt-1 w-full rounded-lg border border-slate-200 bg-slate-50 px-2.5 py-1.5 font-mono dark:border-slate-700 dark:bg-[#080C15]" />
              </label>
            </div>
            <div className="flex flex-wrap gap-2 text-xs">
              {(
                [
                  { id: 'two', label: 'Bilateral (μ ≠ μ₀)' },
                  { id: 'right', label: 'Unilateral Dir. (μ > μ₀)' },
                  { id: 'left', label: 'Unilateral Esq. (μ < μ₀)' },
                ] as const
              ).map((a) => (
                <button
                  key={a.id}
                  type="button"
                  onClick={() => setTestAlt(a.id)}
                  className={`rounded-md px-2.5 py-1 font-semibold ${testAlt === a.id ? 'bg-fuchsia-600 text-white' : 'border border-slate-200 dark:border-slate-700'}`}
                >
                  {a.label}
                </button>
              ))}
              <select
                aria-label="Nível de significância alfa"
                value={testAlpha}
                onChange={(e) => setTestAlpha(Number(e.target.value))}
                className="rounded-md border border-slate-200 bg-white px-2.5 py-1 font-mono dark:border-slate-700 dark:bg-[#080C15]"
              >
                <option value={0.1}>α = 0.10</option>
                <option value={0.05}>α = 0.05</option>
                <option value={0.01}>α = 0.01</option>
              </select>
            </div>
            <div
              className={`rounded-xl border p-4 text-xs font-mono space-y-1.5 ${
                hypResult.rejectH0
                  ? 'border-amber-400/50 bg-amber-50/70 text-amber-950 dark:border-amber-700 dark:bg-amber-950/30 dark:text-amber-200'
                  : 'border-emerald-400/50 bg-emerald-50/70 text-emerald-950 dark:border-emerald-700 dark:bg-emerald-950/30 dark:text-emerald-200'
              }`}
            >
              <p>
                Estatística {hypResult.statLabel} = <strong>{hypResult.stat.toFixed(3)}</strong>
              </p>
              <p>
                p-valor = <strong>{hypResult.pValue.toFixed(4)}</strong> (α = {testAlpha})
              </p>
              <p className="font-sans font-semibold text-sm pt-1">
                {hypResult.rejectH0
                  ? 'Decisão: Rejeita H₀ (p-valor ≤ α; evidência estatística favorável a H₁).'
                  : 'Decisão: Não rejeita H₀ (p-valor > α; evidência insuficiente contra H₀).'}
              </p>
            </div>
          </div>
        </div>
      )}

      {/* 4. REGRESSÃO LINEAR INTERATIVA */}
      {tab === 'reg' && (
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 min-w-0">
          <div className="lg:col-span-7 rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-[#0E1422]">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 className="text-sm font-bold text-slate-900 dark:text-slate-100">
                Diagrama de Dispersão & Reta MQO (clique no gráfico para adicionar pontos)
              </h2>
              <button
                type="button"
                onClick={() => setRegPoints(DEFAULT_REG_POINTS)}
                className="rounded-lg border border-slate-200 px-2.5 py-1 text-xs font-semibold dark:border-slate-700"
              >
                Resetar pontos
              </button>
            </div>
            <svg
              viewBox="0 0 360 200"
              onClick={handleScatterClick}
              className="mt-3 w-full h-60 cursor-crosshair rounded-xl border border-slate-200 bg-slate-50/80 dark:border-slate-800 dark:bg-[#080C15]"
            >
              <line x1="32" y1="180" x2="340" y2="180" stroke="currentColor" strokeOpacity="0.3" />
              <line x1="32" y1="20" x2="32" y2="180" stroke="currentColor" strokeOpacity="0.3" />
              {regResult && (
                <line
                  x1={32}
                  y1={Math.max(10, Math.min(190, 180 - ((regResult.alpha + regResult.beta * 0) / 100) * 160))}
                  x2={340}
                  y2={Math.max(10, Math.min(190, 180 - ((regResult.alpha + regResult.beta * 10) / 100) * 160))}
                  stroke="#ec4899"
                  strokeWidth="2.5"
                />
              )}
              {regPoints.map((pt, i) => (
                <circle
                  key={i}
                  cx={32 + (pt.x / 10) * 308}
                  cy={180 - (pt.y / 100) * 160}
                  r="4.5"
                  fill="#d946ef"
                />
              ))}
            </svg>
          </div>

          <div className="lg:col-span-5 rounded-2xl border border-slate-200 bg-white p-5 space-y-4 dark:border-slate-800 dark:bg-[#0E1422]">
            <h2 className="text-sm font-bold text-slate-900 dark:text-slate-100">
              Coeficientes Ajustados ({regPoints.length} pontos)
            </h2>
            {regResult ? (
              <div className="space-y-3 font-mono text-xs">
                <div className="rounded-xl bg-fuchsia-50 p-3.5 text-fuchsia-950 dark:bg-fuchsia-950/40 dark:text-fuchsia-200">
                  ŷ = {regResult.alpha.toFixed(2)} + ({regResult.beta.toFixed(2)}) · x
                </div>
                <div className="grid grid-cols-2 gap-2.5">
                  <div className="rounded-lg border border-slate-200 p-3 dark:border-slate-800">
                    <span className="text-slate-500">Pearson (r)</span>
                    <p className="mt-1 text-base font-bold text-slate-900 dark:text-slate-50">{regResult.r.toFixed(4)}</p>
                  </div>
                  <div className="rounded-lg border border-slate-200 p-3 dark:border-slate-800">
                    <span className="text-slate-500">Determinação (R²)</span>
                    <p className="mt-1 text-base font-bold text-fuchsia-700 dark:text-fuchsia-300">{(regResult.r2 * 100).toFixed(1)}%</p>
                  </div>
                  <div className="rounded-lg border border-slate-200 p-3 dark:border-slate-800">
                    <span className="text-slate-500">Cov(X, Y)</span>
                    <p className="mt-1 text-sm font-bold">{regResult.covXY.toFixed(2)}</p>
                  </div>
                  <div className="rounded-lg border border-slate-200 p-3 dark:border-slate-800">
                    <span className="text-slate-500">SQE (Resíduos)</span>
                    <p className="mt-1 text-sm font-bold">{regResult.sse.toFixed(1)}</p>
                  </div>
                </div>
              </div>
            ) : (
              <p className="text-xs text-slate-500">Adicione pelo menos 2 pontos.</p>
            )}
          </div>
        </div>
      )}

      {/* 5. TABELAS Z & t */}
      {tab === 'tabelas' && (
        <div className="rounded-2xl border border-slate-200 bg-white p-5 space-y-4 dark:border-slate-800 dark:bg-[#0E1422]">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <h2 className="text-sm font-bold text-slate-900 dark:text-slate-100">
              Tabelas de Referência Rápida (BM6 p. 507+)
            </h2>
            <div className="flex gap-1.5">
              <button
                type="button"
                onClick={() => setTableTab('z')}
                className={`rounded-lg px-3 py-1.5 text-xs font-semibold ${tableTab === 'z' ? 'bg-fuchsia-600 text-white' : 'border border-slate-200 dark:border-slate-700'}`}
              >
                Normal Padrão Φ(z)
              </button>
              <button
                type="button"
                onClick={() => setTableTab('t')}
                className={`rounded-lg px-3 py-1.5 text-xs font-semibold ${tableTab === 't' ? 'bg-fuchsia-600 text-white' : 'border border-slate-200 dark:border-slate-700'}`}
              >
                t de Student (gl)
              </button>
            </div>
          </div>

          {tableTab === 'z' ? (
            <div className="overflow-x-auto max-w-full">
              <table className="min-w-full border-collapse font-mono text-[11px]">
                <thead>
                  <tr className="border-b border-slate-200 dark:border-slate-800">
                    <th className="px-2 py-1.5 text-left text-fuchsia-600 dark:text-fuchsia-400">z</th>
                    {Z_TABLE_HUNDREDTHS.map((h) => (
                      <th key={h} className="px-2 py-1.5 text-right text-slate-500">
                        .{String(Math.round(h * 100)).padStart(2, '0')}
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {Z_TABLE_TENTHS.slice(0, 31).map((rowZ) => (
                    <tr key={rowZ} className="border-b border-slate-100 dark:border-slate-800/60">
                      <td className="px-2 py-1 font-bold text-slate-800 dark:text-slate-200">
                        {rowZ.toFixed(1)}
                      </td>
                      {Z_TABLE_HUNDREDTHS.map((colZ) => {
                        const z = Number((rowZ + colZ).toFixed(2));
                        return (
                          <td key={colZ} className="px-2 py-1 text-right tabular-nums text-slate-600 dark:text-slate-300">
                            {normalCdf(z).toFixed(4)}
                          </td>
                        );
                      })}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          ) : (
            <div className="overflow-x-auto max-w-full">
              <table className="min-w-full border-collapse font-mono text-xs">
                <thead>
                  <tr className="border-b border-slate-200 dark:border-slate-800">
                    <th className="px-3 py-2 text-left text-fuchsia-600 dark:text-fuchsia-400">gl (n−1)</th>
                    {T_TABLE_CONFIDENCES.map((c) => (
                      <th key={c} className="px-3 py-2 text-right">
                        {Math.round(c * 100)}% (α bi={(1 - c).toFixed(2)})
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {T_TABLE_DFS.map((df) => (
                    <tr key={String(df)} className="border-b border-slate-100 dark:border-slate-800/60">
                      <td className="px-3 py-1.5 font-bold">{df === Infinity ? '∞ (Z)' : df}</td>
                      {T_TABLE_CONFIDENCES.map((conf) => {
                        const crit =
                          df === Infinity
                            ? normalQuantile(0.5 + conf / 2)
                            : studentTCritical(df, conf);
                        return (
                          <td key={conf} className="px-3 py-1.5 text-right tabular-nums">
                            {crit.toFixed(3)}
                          </td>
                        );
                      })}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      )}

      {/* 6. CHEAT SHEET PE */}
      {tab === 'cheatsheet' && (
        <div className="space-y-4">
          <div className="flex flex-wrap gap-2">
            {cheatsheet.map((panel, idx) => (
              <button
                key={panel.id}
                type="button"
                onClick={() => setCsTab(idx)}
                className={`rounded-lg px-3.5 py-2 text-xs font-semibold transition-colors ${
                  csTab === idx
                    ? 'bg-fuchsia-600 text-white'
                    : 'border border-slate-200 bg-white text-slate-700 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300'
                }`}
              >
                {panel.tabLabel}
              </button>
            ))}
          </div>

          {cheatsheet[csTab] && (
            <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
              {cheatsheet[csTab].cards.map((card, i) => (
                <div
                  key={i}
                  className="rounded-2xl border border-slate-200 bg-white p-5 space-y-3 dark:border-slate-800 dark:bg-[#0E1422]"
                >
                  <div className="flex items-center justify-between gap-2">
                    <h3 className="text-sm font-bold text-slate-900 dark:text-slate-50">{card.title}</h3>
                    {card.badge && (
                      <span className="rounded-full bg-fuchsia-50 px-2.5 py-0.5 text-[11px] font-semibold text-fuchsia-700 dark:bg-fuchsia-950/60 dark:text-fuchsia-300">
                        {card.badge}
                      </span>
                    )}
                  </div>
                  <p
                    className="text-xs leading-relaxed text-slate-600 dark:text-slate-300"
                    dangerouslySetInnerHTML={{ __html: sanitizeStudyHtml(card.summary) }}
                  />
                  {card.items && (
                    <ul className="space-y-1.5 text-xs text-slate-700 dark:text-slate-300 list-disc pl-4">
                      {card.items.map((it, k) => (
                        <li key={k} dangerouslySetInnerHTML={{ __html: sanitizeStudyHtml(it) }} />
                      ))}
                    </ul>
                  )}
                  {card.code && (
                    <div className="space-y-2">
                      <pre className="overflow-x-auto rounded-lg bg-[#080C15] p-3 font-mono text-[11px] text-slate-200">
                        {card.code}
                      </pre>
                      <button
                        type="button"
                        onClick={() => onOpenInPlayground(card.code!)}
                        className="text-xs font-semibold text-fuchsia-600 hover:underline dark:text-fuchsia-400"
                      >
                        Abrir na Calculadora Estatística →
                      </button>
                    </div>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
