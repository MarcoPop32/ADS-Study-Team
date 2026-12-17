import {
  ChevronRight,
  Flame,
  Menu,
  Moon,
  Pause,
  Play,
  RotateCcw,
  Search,
  Sparkles,
  Sun,
} from 'lucide-react';
import type { AppSection, SubjectMeta } from '../../types/study';

interface AppTopbarProps {
  activeSubject: SubjectMeta;
  breadcrumbs: string[];
  theme: 'light' | 'dark';
  fontScale: 'sm' | 'base' | 'lg';
  streakDays: number;
  xp: number;
  level: number;
  pomodoro: {
    mode: 'focus' | 'break';
    seconds: number;
    running: boolean;
    toggle: () => void;
    reset: (mode?: 'focus' | 'break') => void;
  };
  onOpenMobileMenu: () => void;
  onOpenSearch: () => void;
  onToggleTheme: () => void;
  onChangeFontScale: (scale: 'sm' | 'base' | 'lg') => void;
  onNavigate: (section: AppSection) => void;
}

function formatTimer(sec: number): string {
  const m = Math.floor(sec / 60);
  const s = sec % 60;
  return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

export function AppTopbar({
  activeSubject,
  breadcrumbs,
  theme,
  fontScale,
  streakDays,
  xp,
  level,
  pomodoro,
  onOpenMobileMenu,
  onOpenSearch,
  onToggleTheme,
  onChangeFontScale,
  onNavigate,
}: AppTopbarProps) {
  return (
    <header className="sticky top-0 z-30 border-b border-slate-200 bg-white/95 backdrop-blur-md dark:border-slate-800/90 dark:bg-[#090D16]/95">
      <div className="mx-auto flex max-w-7xl flex-wrap items-center justify-between gap-2.5 px-4 py-2.5 sm:px-6 lg:px-8">
        {/* Left: Mobile drawer button + Subject Pill + Contextual Breadcrumb */}
        <div className="flex min-w-0 flex-1 items-center gap-2">
          <button
            type="button"
            onClick={onOpenMobileMenu}
            aria-label="Abrir navegação"
            className="lg:hidden inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-lg border border-slate-200 bg-white text-slate-700 hover:bg-slate-100 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-200"
          >
            <Menu className="h-4 w-4" />
          </button>

          <nav aria-label="Localização atual" className="flex min-w-0 items-center gap-1.5 text-xs">
            <button
              type="button"
              onClick={() => onNavigate('dashboard')}
              className={`inline-flex shrink-0 items-center rounded-md border px-2 py-0.5 font-mono text-[11px] font-bold ${activeSubject.accent.badge}`}
            >
              {activeSubject.code}
            </button>
            {breadcrumbs.map((crumb, idx) => (
              <span key={idx} className="flex min-w-0 items-center gap-1.5">
                <ChevronRight className="hidden sm:inline h-3.5 w-3.5 shrink-0 text-slate-400" />
                <span
                  className={`truncate ${
                    idx === breadcrumbs.length - 1
                      ? 'font-semibold text-slate-900 dark:text-slate-100'
                      : 'hidden md:inline text-slate-500 dark:text-slate-400'
                  }`}
                >
                  {crumb}
                </span>
              </span>
            ))}
          </nav>
        </div>

        {/* Right: Quick Search + Streak + XP + Pomodoro + Font + Theme */}
        <div className="flex flex-wrap items-center gap-2 text-xs">
          <button
            type="button"
            onClick={onOpenSearch}
            className="inline-flex min-h-[36px] items-center gap-2 rounded-lg border border-slate-200 bg-slate-50 px-3 py-1.5 text-xs text-slate-600 transition-colors hover:border-slate-300 hover:text-slate-900 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-300 dark:hover:border-slate-700 dark:hover:text-slate-100 whitespace-nowrap shrink-0"
          >
            <Search className="h-3.5 w-3.5 text-slate-400" />
            <span className="hidden sm:inline">Buscar no hub</span>
            <span className="sm:hidden">Buscar</span>
            <kbd className="hidden md:inline-block font-mono text-[10px] text-slate-400 dark:text-slate-500">
              Ctrl+K
            </kbd>
          </button>

          {/* Streak & XP Pills */}
          <button
            type="button"
            onClick={() => onNavigate('desempenho')}
            title="Ofensiva diária e experiência acumulada — ver Meu Desempenho"
            className="hidden sm:inline-flex min-h-[36px] items-center gap-2.5 rounded-lg border border-slate-200 bg-white px-2.5 py-1 text-xs font-semibold text-slate-700 hover:border-blue-500/50 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-200 whitespace-nowrap shrink-0 transition-colors"
          >
            <span className="inline-flex items-center gap-1 font-mono tabular-nums text-amber-600 dark:text-amber-400">
              <Flame className="h-3.5 w-3.5" />
              {streakDays}d
            </span>
            <span aria-hidden="true" className="h-3.5 w-px bg-slate-200 dark:bg-slate-800" />
            <span className={`inline-flex items-center gap-1 font-mono tabular-nums ${activeSubject.accent.text}`}>
              <Sparkles className="h-3 w-3" />
              Nv.{level} · {xp} XP
            </span>
          </button>

          {/* Pomodoro */}
          <div className="hidden xl:flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-2 py-1 dark:border-slate-800 dark:bg-[#0E1422] whitespace-nowrap shrink-0">
            <button
              type="button"
              onClick={() => pomodoro.reset(pomodoro.mode === 'focus' ? 'break' : 'focus')}
              title="Alternar entre foco (25 min) e pausa (5 min)"
              className="rounded px-1.5 py-0.5 text-[11px] font-semibold text-slate-600 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-slate-800"
            >
              {pomodoro.mode === 'focus' ? 'Foco' : 'Pausa'}
            </button>
            <span className="font-mono text-xs font-bold tabular-nums text-slate-900 dark:text-slate-100">
              {formatTimer(pomodoro.seconds)}
            </span>
            <button
              type="button"
              onClick={pomodoro.toggle}
              aria-label={pomodoro.running ? 'Pausar Pomodoro' : 'Iniciar Pomodoro'}
              className="inline-flex h-6 w-6 items-center justify-center rounded bg-slate-100 text-slate-700 hover:bg-slate-200 dark:bg-slate-800 dark:text-slate-200 dark:hover:bg-slate-700"
            >
              {pomodoro.running ? <Pause className="h-3 w-3" /> : <Play className="h-3 w-3" />}
            </button>
            <button
              type="button"
              onClick={() => pomodoro.reset()}
              aria-label="Reiniciar Pomodoro"
              className="inline-flex h-6 w-6 items-center justify-center rounded text-slate-500 hover:bg-slate-100 dark:text-slate-400 dark:hover:bg-slate-800"
            >
              <RotateCcw className="h-3 w-3" />
            </button>
          </div>

          {/* Font scale */}
          <div
            role="group"
            aria-label="Tamanho da fonte de leitura"
            className="hidden md:inline-flex items-center rounded-lg border border-slate-200 bg-white p-0.5 dark:border-slate-800 dark:bg-[#0E1422] shrink-0"
          >
            {(
              [
                { id: 'sm', label: 'A−' },
                { id: 'base', label: 'A' },
                { id: 'lg', label: 'A+' },
              ] as const
            ).map((opt) => (
              <button
                key={opt.id}
                type="button"
                onClick={() => onChangeFontScale(opt.id)}
                className={`rounded-md px-2 py-1 text-[11px] font-semibold transition-colors whitespace-nowrap ${
                  fontScale === opt.id
                    ? 'bg-slate-900 text-white dark:bg-blue-600 dark:text-white'
                    : 'text-slate-600 hover:text-slate-900 dark:text-slate-400 dark:hover:text-slate-100'
                }`}
              >
                {opt.label}
              </button>
            ))}
          </div>

          {/* Theme toggle */}
          <button
            type="button"
            onClick={onToggleTheme}
            aria-label={theme === 'dark' ? 'Ativar modo claro' : 'Ativar modo escuro'}
            className="inline-flex h-9 items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-2.5 text-xs font-medium text-slate-700 hover:bg-slate-100 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-200 dark:hover:bg-slate-800 whitespace-nowrap shrink-0 transition-colors"
          >
            {theme === 'dark' ? <Sun className="h-3.5 w-3.5" /> : <Moon className="h-3.5 w-3.5" />}
            <span className="hidden sm:inline">{theme === 'dark' ? 'Claro' : 'Escuro'}</span>
          </button>
        </div>
      </div>
    </header>
  );
}
