import { useState, type ReactNode } from 'react';
import type { AppSection } from '../../types/study';
import { AppSidebar } from './AppSidebar';
import { AppTopbar } from './AppTopbar';

interface AppShellProps {
  activeSection: AppSection;
  breadcrumbs: string[];
  sidebarCollapsed: boolean;
  completedTopics: number;
  totalTopics: number;
  totalMcqs: number;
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
  onNavigate: (section: AppSection) => void;
  onToggleSidebar: () => void;
  onOpenSearch: () => void;
  onToggleTheme: () => void;
  onChangeFontScale: (scale: 'sm' | 'base' | 'lg') => void;
  children: ReactNode;
}

export function AppShell({
  activeSection,
  breadcrumbs,
  sidebarCollapsed,
  completedTopics,
  totalTopics,
  totalMcqs,
  theme,
  fontScale,
  streakDays,
  xp,
  level,
  pomodoro,
  onNavigate,
  onToggleSidebar,
  onOpenSearch,
  onToggleTheme,
  onChangeFontScale,
  children,
}: AppShellProps) {
  const [mobileOpen, setMobileOpen] = useState(false);

  const fontScaleClass =
    fontScale === 'sm' ? 'text-[14px]' : fontScale === 'lg' ? 'text-[17px]' : 'text-[15.5px]';

  return (
    <div className="flex min-h-screen bg-slate-50 text-slate-900 dark:bg-[#090D16] dark:text-slate-100">
      <AppSidebar
        activeSection={activeSection}
        collapsed={sidebarCollapsed}
        mobileOpen={mobileOpen}
        completedTopics={completedTopics}
        totalTopics={totalTopics}
        totalMcqs={totalMcqs}
        onNavigate={onNavigate}
        onToggleCollapse={onToggleSidebar}
        onCloseMobile={() => setMobileOpen(false)}
        onOpenMobileMenu={() => setMobileOpen(true)}
      />

      <div className="flex min-w-0 flex-1 flex-col">
        <AppTopbar
          breadcrumbs={breadcrumbs}
          theme={theme}
          fontScale={fontScale}
          streakDays={streakDays}
          xp={xp}
          level={level}
          pomodoro={pomodoro}
          onOpenMobileMenu={() => setMobileOpen(true)}
          onOpenSearch={onOpenSearch}
          onToggleTheme={onToggleTheme}
          onChangeFontScale={onChangeFontScale}
          onNavigate={onNavigate}
        />

        <main
          className={`mx-auto w-full max-w-7xl flex-1 px-4 py-7 pb-24 sm:px-6 lg:px-8 lg:pb-10 ${fontScaleClass}`}
        >
          {children}
        </main>
      </div>
    </div>
  );
}
