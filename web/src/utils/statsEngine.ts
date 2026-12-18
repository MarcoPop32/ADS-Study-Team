export interface HistogramBin {
  label: string;
  start: number;
  end: number;
  count: number;
}

export interface DescriptiveStats {
  n: number;
  sorted: number[];
  min: number;
  max: number;
  range: number;
  sum: number;
  mean: number;
  median: number;
  modes: number[];
  q1: number;
  q2: number;
  q3: number;
  iqr: number;
  lowerFence: number;
  upperFence: number;
  outliers: number[];
  variancePop: number;
  varianceSample: number;
  stdPop: number;
  stdSample: number;
  cvPercent: number;
  skewness: number;
  bins: HistogramBin[];
}

export interface RegressionResult {
  n: number;
  meanX: number;
  meanY: number;
  covXY: number;
  beta: number;
  alpha: number;
  r: number;
  r2: number;
  sse: number;
}

export interface StatsPreset {
  id: string;
  category: string;
  title: string;
  description: string;
  dataText: string;
  sampleMeanInput?: { n: number; mean: number; sd: number; mu0: number };
}

export const STATS_PLAYGROUND_PRESETS: StatsPreset[] = [
  {
    id: 'latencia-api',
    category: 'Métricas ADS',
    title: 'Latência API REST (ms)',
    description: 'Tempos de resposta de 20 requisições HTTP com um outlier de cold start.',
    dataText: '42, 45, 48, 50, 44, 46, 51, 49, 43, 47, 52, 46, 45, 53, 48, 44, 50, 47, 46, 138',
  },
  {
    id: 'notas-turma',
    category: 'Descritiva',
    title: 'Notas Parciais de PE',
    description: 'Notas finais (0–10) de 16 estudantes do 2º período de TADS.',
    dataText: '5.5, 6.0, 6.5, 7.0, 7.0, 7.5, 7.5, 7.5, 8.0, 8.0, 8.5, 8.5, 9.0, 9.0, 9.5, 4.0',
  },
  {
    id: 'tempos-build',
    category: 'DevOps',
    title: 'Tempo de Build CI/CD (s)',
    description: 'Duração em segundos de 15 execuções da pipeline de testes.',
    dataText: '18.4, 19.1, 17.8, 20.2, 18.9, 19.5, 18.2, 21.0, 19.0, 18.7, 20.5, 18.6, 19.3, 17.9, 19.8',
  },
  {
    id: 'falhas-dia',
    category: 'Poisson',
    title: 'Alertas Diários no Servidor',
    description: 'Contagem diária de alertas em 14 dias consecutivos de monitoramento.',
    dataText: '0, 1, 2, 1, 3, 2, 0, 1, 2, 4, 1, 2, 1, 0',
  },
  {
    id: 'salario-junior',
    category: 'Assimetria',
    title: 'Remuneração Estágio & Jr (k)',
    description: 'Distribuição assimétrica positiva mostrando como a média excede a mediana.',
    dataText: '1.8, 2.0, 2.1, 2.2, 2.2, 2.4, 2.5, 2.8, 3.2, 4.5, 7.2, 9.5',
  },
  {
    id: 'amostra-ic',
    category: 'Inferência',
    title: 'Consumo de RAM por Pod (MB)',
    description: 'Amostra para estimar média populacional com intervalo t de 95%.',
    dataText: '248, 255, 262, 241, 259, 253, 247, 266, 251, 258, 244, 260',
  },
];

export function parseNumericList(raw: string): number[] {
  if (!raw.trim()) return [];
  const tokens = raw
    .replace(/\r\n/g, '\n')
    .split(/[\s;\n]+|,(?=\s|$|[+-]?\d)/)
    .flatMap((part) => part.split(/\s+/))
    .map((s) => s.trim())
    .filter(Boolean);

  const nums: number[] = [];
  for (const tok of tokens) {
    // Support comma decimals like "7,5" when no dot exists
    const normalized =
      tok.includes(',') && !tok.includes('.') ? tok.replace(',', '.') : tok.replace(/,$/, '');
    const val = Number(normalized);
    if (Number.isFinite(val)) nums.push(val);
  }
  return nums;
}

function quantile(sorted: number[], q: number): number {
  if (!sorted.length) return 0;
  if (sorted.length === 1) return sorted[0];
  const pos = (sorted.length - 1) * q;
  const lo = Math.floor(pos);
  const hi = Math.ceil(pos);
  const frac = pos - lo;
  return sorted[lo] + (sorted[hi] - sorted[lo]) * frac;
}

export function computeDescriptiveStats(values: number[]): DescriptiveStats | null {
  if (!values.length) return null;
  const sorted = [...values].sort((a, b) => a - b);
  const n = sorted.length;
  const min = sorted[0];
  const max = sorted[n - 1];
  const range = max - min;
  const sum = sorted.reduce((acc, v) => acc + v, 0);
  const mean = sum / n;
  const median = quantile(sorted, 0.5);
  const q1 = quantile(sorted, 0.25);
  const q2 = median;
  const q3 = quantile(sorted, 0.75);
  const iqr = q3 - q1;
  const lowerFence = q1 - 1.5 * iqr;
  const upperFence = q3 + 1.5 * iqr;
  const outliers = sorted.filter((v) => v < lowerFence || v > upperFence);

  const freq = new Map<number, number>();
  let maxFreq = 0;
  for (const v of sorted) {
    const f = (freq.get(v) ?? 0) + 1;
    freq.set(v, f);
    if (f > maxFreq) maxFreq = f;
  }
  const modes =
    maxFreq > 1 ? [...freq.entries()].filter(([, f]) => f === maxFreq).map(([k]) => k) : [];

  const ss = sorted.reduce((acc, v) => acc + (v - mean) ** 2, 0);
  const variancePop = ss / n;
  const varianceSample = n > 1 ? ss / (n - 1) : 0;
  const stdPop = Math.sqrt(variancePop);
  const stdSample = Math.sqrt(varianceSample);
  const cvPercent = mean !== 0 ? (stdSample / Math.abs(mean)) * 100 : 0;

  const skewness =
    stdPop > 0
      ? sorted.reduce((acc, v) => acc + ((v - mean) / stdPop) ** 3, 0) / n
      : 0;

  const binCount = Math.min(8, Math.max(4, Math.ceil(1 + 3.322 * Math.log10(Math.max(n, 2)))));
  const bins: HistogramBin[] = [];
  if (range === 0) {
    bins.push({ label: `${min.toFixed(1)}`, start: min, end: max, count: n });
  } else {
    const width = range / binCount;
    for (let i = 0; i < binCount; i++) {
      const start = min + i * width;
      const end = i === binCount - 1 ? max : min + (i + 1) * width;
      const count = sorted.filter((v) =>
        i === binCount - 1 ? v >= start && v <= end : v >= start && v < end,
      ).length;
      bins.push({
        label: `${start.toFixed(1)}–${end.toFixed(1)}`,
        start,
        end,
        count,
      });
    }
  }

  return {
    n,
    sorted,
    min,
    max,
    range,
    sum,
    mean,
    median,
    modes,
    q1,
    q2,
    q3,
    iqr,
    lowerFence,
    upperFence,
    outliers,
    variancePop,
    varianceSample,
    stdPop,
    stdSample,
    cvPercent,
    skewness,
    bins,
  };
}

export function erf(x: number): number {
  const sign = x < 0 ? -1 : 1;
  const ax = Math.abs(x);
  const a1 = 0.254829592;
  const a2 = -0.284496736;
  const a3 = 1.421413741;
  const a4 = -1.453152027;
  const a5 = 1.061405429;
  const p = 0.3275911;
  const t = 1 / (1 + p * ax);
  const y = 1 - (((((a5 * t + a4) * t + a3) * t + a2) * t + a1) * t) * Math.exp(-ax * ax);
  return sign * y;
}

export function normalPdf(x: number, mu = 0, sigma = 1): number {
  if (sigma <= 0) return 0;
  const z = (x - mu) / sigma;
  return Math.exp(-0.5 * z * z) / (sigma * Math.sqrt(2 * Math.PI));
}

export function normalCdf(x: number, mu = 0, sigma = 1): number {
  if (sigma <= 0) return x >= mu ? 1 : 0;
  return 0.5 * (1 + erf((x - mu) / (sigma * Math.SQRT2)));
}

export function normalQuantile(p: number): number {
  if (p <= 0) return -Infinity;
  if (p >= 1) return Infinity;
  let lo = -6;
  let hi = 6;
  for (let i = 0; i < 60; i++) {
    const mid = 0.5 * (lo + hi);
    if (normalCdf(mid) < p) lo = mid;
    else hi = mid;
  }
  return 0.5 * (lo + hi);
}

function logGamma(z: number): number {
  const coeffs = [
    76.18009172947146, -86.50532032941677, 24.01409824083091,
    -1.231739572450155, 0.001208650973866179, -0.000005395239384953,
  ];
  let y = z;
  let tmp = z + 5.5;
  tmp -= (z + 0.5) * Math.log(tmp);
  let ser = 1.000000000190015;
  for (let j = 0; j < coeffs.length; j++) {
    y += 1;
    ser += coeffs[j] / y;
  }
  return -tmp + Math.log((2.5066282746310005 * ser) / z);
}

export function studentTPdf(t: number, df: number): number {
  if (df <= 0) return 0;
  const num = Math.exp(logGamma((df + 1) / 2) - logGamma(df / 2));
  const den = Math.sqrt(df * Math.PI);
  return (num / den) * (1 + (t * t) / df) ** (-(df + 1) / 2);
}

export function studentTCdf(t: number, df: number): number {
  if (df <= 0) return normalCdf(t);
  if (df > 200) return normalCdf(t);
  const absT = Math.abs(t);
  if (absT === 0) return 0.5;
  // Composite Simpson's rule on [0, min(absT, 40)]
  const b = Math.min(absT, 40);
  const steps = 200;
  const h = b / steps;
  let sum = studentTPdf(0, df) + studentTPdf(b, df);
  for (let i = 1; i < steps; i++) {
    sum += (i % 2 === 0 ? 2 : 4) * studentTPdf(i * h, df);
  }
  const area = Math.min(0.5, (h / 3) * sum);
  return t >= 0 ? 0.5 + area : 0.5 - area;
}

export function studentTCritical(df: number, twoTailConfidence: number): number {
  const target = 0.5 + twoTailConfidence / 2;
  let lo = 0;
  let hi = 40;
  for (let i = 0; i < 60; i++) {
    const mid = 0.5 * (lo + hi);
    if (studentTCdf(mid, df) < target) lo = mid;
    else hi = mid;
  }
  return 0.5 * (lo + hi);
}

export function chiSquarePdf(x: number, k: number): number {
  if (x <= 0 || k <= 0) return 0;
  const logVal = (k / 2 - 1) * Math.log(x) - x / 2 - (k / 2) * Math.LN2 - logGamma(k / 2);
  return Math.exp(logVal);
}

export function comb(n: number, k: number): number {
  if (k < 0 || k > n) return 0;
  const m = Math.min(k, n - k);
  let res = 1;
  for (let i = 1; i <= m; i++) {
    res = (res * (n - m + i)) / i;
  }
  return res;
}

export function binomialPmf(k: number, n: number, p: number): number {
  if (k < 0 || k > n || p < 0 || p > 1) return 0;
  if (p === 0) return k === 0 ? 1 : 0;
  if (p === 1) return k === n ? 1 : 0;
  return comb(n, k) * p ** k * (1 - p) ** (n - k);
}

export function binomialCdf(k: number, n: number, p: number): number {
  let sum = 0;
  for (let i = 0; i <= Math.floor(k); i++) sum += binomialPmf(i, n, p);
  return Math.min(1, sum);
}

export function poissonPmf(k: number, lambda: number): number {
  if (k < 0 || lambda < 0) return 0;
  if (lambda === 0) return k === 0 ? 1 : 0;
  let logFact = 0;
  for (let i = 2; i <= k; i++) logFact += Math.log(i);
  return Math.exp(k * Math.log(lambda) - lambda - logFact);
}

export function poissonCdf(k: number, lambda: number): number {
  let sum = 0;
  for (let i = 0; i <= Math.floor(k); i++) sum += poissonPmf(i, lambda);
  return Math.min(1, sum);
}

export function exponentialPdf(x: number, lambda: number): number {
  if (x < 0 || lambda <= 0) return 0;
  return lambda * Math.exp(-lambda * x);
}

export function exponentialCdf(x: number, lambda: number): number {
  if (x < 0 || lambda <= 0) return 0;
  return 1 - Math.exp(-lambda * x);
}

export function confidenceIntervalMean(
  mean: number,
  sd: number,
  n: number,
  confidence: number,
  sigmaKnown: boolean,
) {
  const safeN = Math.max(2, Math.floor(n));
  const critValue = sigmaKnown
    ? normalQuantile(0.5 + confidence / 2)
    : studentTCritical(safeN - 1, confidence);
  const se = sd / Math.sqrt(safeN);
  const marginError = critValue * se;
  return {
    lower: mean - marginError,
    upper: mean + marginError,
    marginError,
    se,
    critValue,
    critLabel: sigmaKnown ? 'z' : `t(${safeN - 1})`,
  };
}

export function confidenceIntervalProp(successes: number, n: number, confidence: number) {
  const safeN = Math.max(1, Math.floor(n));
  const pHat = Math.min(1, Math.max(0, successes / safeN));
  const critValue = normalQuantile(0.5 + confidence / 2);
  const se = Math.sqrt((pHat * (1 - pHat)) / safeN);
  const marginError = critValue * se;
  return {
    pHat,
    lower: Math.max(0, pHat - marginError),
    upper: Math.min(1, pHat + marginError),
    marginError,
    critValue,
  };
}

export function sampleSizeMean(sigma: number, marginError: number, confidence: number): number {
  if (marginError <= 0) return 0;
  const z = normalQuantile(0.5 + confidence / 2);
  return Math.ceil(((z * sigma) / marginError) ** 2);
}

export function sampleSizeProp(marginError: number, confidence: number, pEst = 0.5): number {
  if (marginError <= 0) return 0;
  const z = normalQuantile(0.5 + confidence / 2);
  return Math.ceil((z ** 2 * pEst * (1 - pEst)) / marginError ** 2);
}

export function hypothesisTestMean(params: {
  sampleMean: number;
  mu0: number;
  sd: number;
  n: number;
  sigmaKnown: boolean;
  alpha: number;
  alternative: 'two' | 'left' | 'right';
}) {
  const { sampleMean, mu0, sd, n, sigmaKnown, alpha, alternative } = params;
  const safeN = Math.max(2, Math.floor(n));
  const se = sd / Math.sqrt(safeN);
  const stat = se > 0 ? (sampleMean - mu0) / se : 0;
  const cdf = sigmaKnown ? normalCdf(stat) : studentTCdf(stat, safeN - 1);
  let pValue = 1;
  if (alternative === 'two') pValue = Math.min(1, 2 * (stat >= 0 ? 1 - cdf : cdf));
  else if (alternative === 'right') pValue = 1 - cdf;
  else pValue = cdf;

  const critForTail = (tailProb: number) =>
    sigmaKnown ? normalQuantile(1 - tailProb) : studentTCritical(safeN - 1, 1 - 2 * tailProb);

  let critLeft: number | null = null;
  let critRight: number | null = null;
  if (alternative === 'two') {
    const c = critForTail(alpha / 2);
    critLeft = -c;
    critRight = c;
  } else if (alternative === 'right') {
    critRight = critForTail(alpha);
  } else {
    critLeft = -critForTail(alpha);
  }

  return {
    stat,
    statLabel: sigmaKnown ? 'Z' : `t(${safeN - 1})`,
    pValue,
    critLeft,
    critRight,
    rejectH0: pValue <= alpha,
  };
}

export function linearRegression(points: Array<{ x: number; y: number }>): RegressionResult | null {
  if (points.length < 2) return null;
  const n = points.length;
  const meanX = points.reduce((s, p) => s + p.x, 0) / n;
  const meanY = points.reduce((s, p) => s + p.y, 0) / n;
  let sxx = 0;
  let syy = 0;
  let sxy = 0;
  for (const p of points) {
    const dx = p.x - meanX;
    const dy = p.y - meanY;
    sxx += dx * dx;
    syy += dy * dy;
    sxy += dx * dy;
  }
  const covXY = n > 1 ? sxy / (n - 1) : 0;
  const beta = sxx > 0 ? sxy / sxx : 0;
  const alpha = meanY - beta * meanX;
  const r = sxx > 0 && syy > 0 ? sxy / Math.sqrt(sxx * syy) : 0;
  const r2 = r * r;
  const sse = points.reduce((s, p) => s + (p.y - (alpha + beta * p.x)) ** 2, 0);
  return { n, meanX, meanY, covXY, beta, alpha, r, r2, sse };
}

export const Z_TABLE_TENTHS = Array.from({ length: 35 }, (_, i) => Number((i * 0.1).toFixed(1)));
export const Z_TABLE_HUNDREDTHS = Array.from({ length: 10 }, (_, j) => Number((j * 0.01).toFixed(2)));

export const T_TABLE_DFS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 20, 25, 30, 40, 60, 120, Infinity];
export const T_TABLE_CONFIDENCES = [0.9, 0.95, 0.98, 0.99];
