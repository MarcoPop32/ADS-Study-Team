import {
  BarChart3,
  BookOpen,
  ChevronLeft,
  ChevronRight,
  Code2,
  Cpu,
  ExternalLink,
  FileCheck2,
  Home,
  LayoutDashboard,
  ListChecks,
  Menu,
  X,
} from 'lucide-react';
import type { AppSection } from '../../types/study';
import { ProgressBar } from '../ui/ProgressBar';

interface AppSidebarProps {
  activeSection: AppSection;
  collapsed: boolean;
  mobileOpen: boolean;
  completedTopics: number;
  totalTopics: number;
  totalMcqs: number;
  onNavigate: (section: AppSection) => void;
  onToggleCollapse: () => void;
  onCloseMobile: () => void;
  onOpenMobileMenu: () => void;
}

interface NavItemConfig {
  id: AppSection;
  label: string;
  shortLabel: string;
  badge?: string;
  icon: typeof LayoutDashboard;
}

export function AppSidebar({
  activeSection,
  collapsed,
  mobileOpen,
  completedTopics,
  totalTopics,
  totalMcqs,
  onNavigate,
  onToggleCollapse,
  onCloseMobile,
  onOpenMobileMenu,
}: AppSidebarProps) {
  const navItems: NavItemConfig[] = [
    { id: 'dashboard', label: 'Dashboard', shortLabel: 'Painel', icon: LayoutDashboard },
    {
      id: 'aulas',
      label: 'Trilha de Aulas',
      shortLabel: 'Aulas',
      badge: `${completedTopics}/${totalTopics}`,
      icon: BookOpen,
    },
    {
      id: 'questoes',
      label: 'Banco de Questões',
      shortLabel: 'Questões',
      badge: `${totalMcqs}`,
      icon: ListChecks,
    },
    { id: 'simulados', label: 'Simulados', shortLabel: 'Simulados', badge: '6', icon: FileCheck2 },
    { id: 'laboratorio', label: 'Laboratório C', shortLabel: 'Lab', icon: Cpu },
    { id: 'playground', label: 'Playground C', shortLabel: 'Código', icon: Code2 },
    { id: 'desempenho', label: 'Meu Desempenho', shortLabel: 'Desempenho', icon: BarChart3 },
  ];

  const overallPct = totalTopics > 0 ? Math.round((completedTopics / totalTopics) * 100) : 0;

  const handleSelect = (id: AppSection) => {
    onNavigate(id);
    onCloseMobile();
  };

  return (
    <>
      {/* Desktop Collapsible Sidebar */}
      <aside
        aria-label="Navegação da Área do Aluno"
        className={`hidden lg:flex lg:flex-col lg:shrink-0 lg:sticky lg:top-0 lg:h-screen border-r border-slate-200 bg-white dark:border-slate-800/90 dark:bg-[#0B101D] transition-[width] duration-200 ${
          collapsed ? 'w-[76px]' : 'w-64'
        }`}
      >
        {/* Brand Row */}
        <div className="flex h-16 items-center justify-between gap-2 border-b border-slate-200 px-4 dark:border-slate-800/90">
          <button
            type="button"
            onClick={() => handleSelect('dashboard')}
            title="ADS Study Hub — Dashboard"
            className="flex items-center gap-2.5 overflow-hidden text-left"
          >
            <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-blue-600 font-mono text-xs font-bold text-white">
              C*
            </div>
            {!collapsed && (
              <div className="min-w-0">
                <p className="truncate font-display text-sm font-bold text-slate-900 dark:text-slate-50">
                  ADS Study Hub
                </p>
                <p className="truncate font-mono text-[10px] text-slate-500 dark:text-slate-400">
                  Ambiente do Aluno
                </p>
              </div>
            )}
          </button>

          <button
            type="button"
            onClick={onToggleCollapse}
            aria-label={collapsed ? 'Expandir barra lateral' : 'Recolher barra lateral'}
            className="inline-flex h-7 w-7 shrink-0 items-center justify-center rounded-md border border-slate-200 text-slate-500 hover:bg-slate-100 hover:text-slate-900 dark:border-slate-800 dark:text-slate-400 dark:hover:bg-slate-800 dark:hover:text-slate-100"
          >
            {collapsed ? <ChevronRight className="h-3.5 w-3.5" /> : <ChevronLeft className="h-3.5 w-3.5" />}
          </button>
        </div>

        {/* Navigation Links */}
        <nav className="thin-scroll flex-1 space-y-1 overflow-y-auto p-3">
          {navItems.map((item) => {
            const Icon = item.icon;
            const isActive = activeSection === item.id;
            return (
              <button
                key={item.id}
                type="button"
                onClick={() => handleSelect(item.id)}
                title={collapsed ? item.label : undefined}
                className={`group flex w-full items-center justify-between gap-2.5 rounded-xl px-3 py-2.5 text-sm font-medium transition-colors ${
                  isActive
                    ? 'bg-blue-50 text-blue-700 dark:bg-blue-600/15 dark:text-blue-300'
                    : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900 dark:text-slate-400 dark:hover:bg-slate-800/60 dark:hover:text-slate-100'
                } ${collapsed ? 'justify-center px-2' : ''}`}
              >
                <span className="flex items-center gap-3 min-w-0">
                  <Icon
                    className={`h-4 w-4 shrink-0 ${
                      isActive
                        ? 'text-blue-600 dark:text-blue-400'
                        : 'text-slate-400 group-hover:text-slate-700 dark:group-hover:text-slate-200'
                    }`}
                  />
                  {!collapsed && <span className="truncate">{item.label}</span>}
                </span>
                {!collapsed && item.badge && (
                  <span
                    className={`rounded-md px-1.5 py-0.5 font-mono text-[10px] font-semibold tabular-nums ${
                      isActive
                        ? 'bg-blue-100 text-blue-700 dark:bg-blue-500/20 dark:text-blue-300'
                        : 'bg-slate-100 text-slate-500 dark:bg-slate-800 dark:text-slate-400'
                    }`}
                  >
                    {item.badge}
                  </span>
                )}
              </button>
            );
          })}
        </nav>

        {/* Footer Progress & Showcase Switch */}
        <div className="border-t border-slate-200 p-3 dark:border-slate-800/90 space-y-2.5">
          {!collapsed && (
            <div className="rounded-xl border border-slate-200/80 bg-slate-50/80 p-3 dark:border-slate-800 dark:bg-[#0E1422]">
              <div className="flex items-center justify-between text-xs">
                <span className="font-medium text-slate-600 dark:text-slate-300">Curso ATP</span>
                <span className="font-mono font-bold tabular-nums text-slate-900 dark:text-slate-100">
                  {overallPct}%
                </span>
              </div>
              <div className="mt-2">
                <ProgressBar value={overallPct} height="xs" ariaLabel="Progresso total do curso" />
              </div>
              <p className="mt-1.5 font-mono text-[10px] tabular-nums text-slate-500 dark:text-slate-400">
                {completedTopics} de {totalTopics} aulas concluídas
              </p>
            </div>
          )}

          <button
            type="button"
            onClick={() => handleSelect('landing')}
            title="Voltar para a Vitrine Inicial"
            className={`flex w-full items-center gap-2.5 rounded-lg px-3 py-2 text-xs font-medium text-slate-500 hover:bg-slate-100 hover:text-slate-900 dark:text-slate-400 dark:hover:bg-slate-800/70 dark:hover:text-slate-200 transition-colors ${
              collapsed ? 'justify-center px-2' : ''
            }`}
          >
            <Home className="h-3.5 w-3.5 shrink-0" />
            {!collapsed && (
              <span className="flex flex-1 items-center justify-between">
                <span>Vitrine Inicial</span>
                <ExternalLink className="h-3 w-3 opacity-60" />
              </span>
            )}
          </button>
        </div>
      </aside>

      {/* Mobile Slide-Over Drawer */}
      {mobileOpen && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label="Menu de navegação móvel"
          className="fixed inset-0 z-50 flex lg:hidden bg-slate-950/70 backdrop-blur-xs"
          onClick={onCloseMobile}
        >
          <div
            onClick={(e) => e.stopPropagation()}
            className="flex h-full w-72 max-w-[82vw] flex-col border-r border-slate-200 bg-white dark:border-slate-800 dark:bg-[#0B101D]"
          >
            <div className="flex h-16 items-center justify-between border-b border-slate-200 px-4 dark:border-slate-800">
              <div className="flex items-center gap-2.5">
                <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-blue-600 font-mono text-xs font-bold text-white">
                  C*
                </div>
                <span className="font-display text-base font-bold text-slate-900 dark:text-slate-50">
                  ADS Study Hub
                </span>
              </div>
              <button
                type="button"
                onClick={onCloseMobile}
                aria-label="Fechar menu"
                className="inline-flex h-9 w-9 items-center justify-center rounded-lg border border-slate-200 text-slate-600 dark:border-slate-800 dark:text-slate-300"
              >
                <X className="h-4 w-4" />
              </button>
            </div>

            <nav className="flex-1 space-y-1 overflow-y-auto p-3">
              {navItems.map((item) => {
                const Icon = item.icon;
                const isActive = activeSection === item.id;
                return (
                  <button
                    key={item.id}
                    type="button"
                    onClick={() => handleSelect(item.id)}
                    className={`flex min-h-[44px] w-full items-center justify-between rounded-xl px-3.5 text-sm font-medium ${
                      isActive
                        ? 'bg-blue-50 text-blue-700 dark:bg-blue-600/15 dark:text-blue-300'
                        : 'text-slate-700 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-slate-800/70'
                    }`}
                  >
                    <span className="flex items-center gap-3">
                      <Icon className="h-4 w-4" />
                      <span>{item.label}</span>
                    </span>
                    {item.badge && (
                      <span className="font-mono text-xs tabular-nums text-slate-400">
                        {item.badge}
                      </span>
                    )}
                  </button>
                );
              })}
            </nav>

            <div className="border-t border-slate-200 p-3 dark:border-slate-800">
              <button
                type="button"
                onClick={() => handleSelect('landing')}
                className="flex min-h-[42px] w-full items-center gap-2.5 rounded-lg px-3 text-xs font-medium text-slate-600 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-slate-800"
              >
                <Home className="h-4 w-4" />
                <span>Voltar para Vitrine Inicial</span>
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Mobile Fixed Bottom Navigation */}
      <nav
        aria-label="Atalhos rápidos móveis"
        className="fixed inset-x-0 bottom-0 z-40 grid grid-cols-5 border-t border-slate-200 bg-white/95 backdrop-blur-md lg:hidden dark:border-slate-800 dark:bg-[#0B101D]/95"
      >
        {(
          [
            { id: 'dashboard', label: 'Painel', icon: LayoutDashboard },
            { id: 'aulas', label: 'Aulas', icon: BookOpen },
            { id: 'questoes', label: 'Questões', icon: ListChecks },
            { id: 'simulados', label: 'Simulados', icon: FileCheck2 },
          ] as const
        ).map((tab) => {
          const Icon = tab.icon;
          const isActive = activeSection === tab.id;
          return (
            <button
              key={tab.id}
              type="button"
              onClick={() => handleSelect(tab.id)}
              className={`flex flex-col items-center justify-center gap-0.5 py-2 text-[11px] font-medium transition-colors ${
                isActive
                  ? 'text-blue-600 dark:text-blue-400'
                  : 'text-slate-500 dark:text-slate-400'
              }`}
            >
              <Icon className="h-4 w-4" />
              <span>{tab.label}</span>
            </button>
          );
        })}

        <button
          type="button"
          onClick={onOpenMobileMenu}
          className={`flex flex-col items-center justify-center gap-0.5 py-2 text-[11px] font-medium transition-colors ${
            ['laboratorio', 'playground', 'desempenho'].includes(activeSection)
              ? 'text-blue-600 dark:text-blue-400'
              : 'text-slate-500 dark:text-slate-400'
          }`}
        >
          <Menu className="h-4 w-4" />
          <span>Mais</span>
        </button>
      </nav>
    </>
  );
}
