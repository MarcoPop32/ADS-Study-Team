import { ArrowRight, Moon, Sun } from 'lucide-react';

interface PublicHeaderProps {
  theme: 'light' | 'dark';
  hasSessionProgress: boolean;
  onToggleTheme: () => void;
  onEnterStudentArea: () => void;
  onOpenPlayground: () => void;
}

/**
 * Clean public landing header separating the showcase context from the student shell.
 */
export function PublicHeader({
  theme,
  hasSessionProgress,
  onToggleTheme,
  onEnterStudentArea,
  onOpenPlayground,
}: PublicHeaderProps) {
  return (
    <header className="sticky top-0 z-40 border-b border-slate-200/80 bg-white/90 backdrop-blur-md dark:border-slate-800/80 dark:bg-[#090D16]/90">
      <div className="mx-auto flex h-16 max-w-7xl items-center justify-between gap-6 px-4 sm:px-6 lg:px-8">
        <div className="flex items-center gap-3">
          <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-blue-600 font-mono text-xs font-bold text-white">
            C*
          </div>
          <div>
            <span className="font-display text-base sm:text-lg font-bold tracking-tight text-slate-900 dark:text-slate-50">
              ADS Study Hub
            </span>
            <span className="ml-2 hidden sm:inline-block rounded-full border border-slate-200 bg-slate-100 px-2 py-0.5 font-mono text-[10px] font-semibold text-slate-600 dark:border-slate-800 dark:bg-[#111829] dark:text-slate-300">
              ATP em C
            </span>
          </div>
        </div>

        <nav aria-label="Navegação da vitrine" className="hidden md:flex items-center gap-7 text-sm font-medium">
          <a
            href="#vitrine-trilha"
            className="text-slate-600 transition-colors hover:text-slate-900 dark:text-slate-400 dark:hover:text-slate-100"
          >
            Trilha de Módulos
          </a>
          <a
            href="#vitrine-recursos"
            className="text-slate-600 transition-colors hover:text-slate-900 dark:text-slate-400 dark:hover:text-slate-100"
          >
            Recursos
          </a>
          <button
            type="button"
            onClick={onOpenPlayground}
            className="text-slate-600 transition-colors hover:text-slate-900 dark:text-slate-400 dark:hover:text-slate-100"
          >
            Playground C
          </button>
        </nav>

        <div className="flex items-center gap-2.5 shrink-0">
          <button
            type="button"
            onClick={onToggleTheme}
            aria-label={theme === 'dark' ? 'Ativar modo claro' : 'Ativar modo escuro'}
            className="inline-flex h-10 w-10 items-center justify-center rounded-lg border border-slate-200 bg-white text-slate-700 hover:bg-slate-100 dark:border-slate-800 dark:bg-[#0E1422] dark:text-slate-200 dark:hover:bg-slate-800 transition-colors"
          >
            {theme === 'dark' ? <Sun className="h-4 w-4" /> : <Moon className="h-4 w-4" />}
          </button>

          <button
            type="button"
            onClick={onEnterStudentArea}
            className="inline-flex min-h-[40px] items-center gap-2 rounded-lg bg-blue-600 px-4 py-2 text-xs sm:text-sm font-semibold text-white hover:bg-blue-500 transition-colors whitespace-nowrap shrink-0"
          >
            <span>{hasSessionProgress ? 'Área do Aluno' : 'Começar a Estudar'}</span>
            <ArrowRight className="h-4 w-4" />
          </button>
        </div>
      </div>
    </header>
  );
}
