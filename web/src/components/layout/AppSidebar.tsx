import { useState } from 'react';
import {
  BarChart3,
  BookOpen,
  ChevronDown,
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
import {
  SUBJECTS,
  type AppSection,
  type SubjectKey,
  type SubjectMeta,
} from '../../types/study';
import { ProgressBar } from '../ui/ProgressBar';
import { SubjectIcon } from '../ui/SubjectIcon';

interface AppSidebarProps {
  activeSubject: SubjectMeta;
  activeSection: AppSection;
  collapsed: boolean;
  mobileOpen: boolean;
  completedTopics: number;
  totalTopics: number;
  totalMcqs: number;
  totalSimulados: number;
  onSelectSubject: (subjectKey: SubjectKey) => void;
  onNavigate: (section: AppSection) => void;
  onToggleCollapse: () => void;
  onCloseMobile: () => void;
  onOpenMobileMenu: () => void;
}

interface NavItemConfig {
  id: AppSection;
  label: string;
  badge?: string;
  icon: typeof LayoutDashboard;
}

function SubjectSelector({
  activeSubject,
  collapsed,
  onSelectSubject,
}: {
  activeSubject: SubjectMeta;
  collapsed: boolean;
  onSelectSubject: (key: SubjectKey) => void;
}) {
  const [open, setOpen] = useState(false);

  return (
    <div className="relative border-b border-slate-200 p-3 dark:border-slate-800/90">
      <button
        type="button"
        onClick={() => setOpen((v) => !v)}
        aria-expanded={open}
        aria-label="Selecionar matéria ativa"
        className={`flex w-full items-center justify-between gap-2 rounded-xl border border-slate-200 bg-slate-50/80 px-2.5 py-2 text-left transition-colors hover:border-slate-300 dark:border-slate-800 dark:bg-[#0E1422] dark:hover:border-slate-700 ${
          collapsed ? 'justify-center px-2' : ''
        }`}
      >
        <div className="flex min-w-0 items-center gap-2.5">
          <div
            className={`flex h-7 w-7 shrink-0 items-center justify-center rounded-lg border ${activeSubject.accent.badge}`}
          >
            <SubjectIcon name={activeSubject.icon} className="h-3.5 w-3.5" />
          </div>
          {!collapsed && (
            <div className="min-w-0">
              <p className="truncate font-mono text-[11px] font-bold text-slate-900 dark:text-slate-100">
                {activeSubject.code} · {activeSubject.period} Período
              </p>
              <p className="truncate text-[11px] text-slate-500 dark:text-slate-400">
                {activeSubject.shortTitle}
              </p>
            </div>
          )}
        </div>
        {!collapsed && <ChevronDown className="h-3.5 w-3.5 shrink-0 text-slate-400" />}
      </button>

      {open && (
        <div
          role="listbox"
          aria-label="Matérias do curso ADS"
          className="absolute left-3 right-3 top-full z-40 mt-1.5 w-60 rounded-xl border border-slate-200 bg-white p-1.5 shadow-xl dark:border-slate-800 dark:bg-[#0E1422]"
        >
          {SUBJECTS.map((subj) => {
            const isCurr = subj.key === activeSubject.key;
            return (
              <button
                key={subj.key}
                type="button"
                role="option"
                aria-selected={isCurr}
                onClick={() => {
                  onSelectSubject(subj.key);
                  setOpen(false);
                }}
                className={`flex w-full items-center justify-between gap-2 rounded-lg px-2.5 py-2 text-left text-xs transition-colors ${
                  isCurr
                    ? subj.accent.pillActive
                    : 'text-slate-700 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-slate-800/70'
                }`}
              >
                <div className="flex min-w-0 items-center gap-2">
                  <span
                    className={`flex h-6 w-6 shrink-0 items-center justify-center rounded-md border ${subj.accent.badge}`}
                  >
                    <SubjectIcon name={subj.icon} className="h-3 w-3" />
                  </span>
                  <div className="min-w-0">
                    <p className="truncate font-mono font-bold">{subj.code}</p>
                    <p className="truncate text-[11px] opacity-80">{subj.shortTitle}</p>
                  </div>
                </div>
                <span className="shrink-0 font-mono text-[10px] opacity-75">
                  {subj.ready ? `${subj.period}` : 'Em breve'}
                </span>
              </button>
            );
          })}
        </div>
      )}
    </div>
  );
}

export function AppSidebar({
  activeSubject,
  activeSection,
  collapsed,
  mobileOpen,
  completedTopics,
  totalTopics,
  totalMcqs,
  totalSimulados,
  onSelectSubject,
  onNavigate,
  onToggleCollapse,
  onCloseMobile,
  onOpenMobileMenu,
}: AppSidebarProps) {
  const navItems: NavItemConfig[] = [
    { id: 'dashboard', label: 'Dashboard', icon: LayoutDashboard },
    {
      id: 'aulas',
      label: 'Trilha de Aulas',
      badge: `${completedTopics}/${totalTopics}`,
      icon: BookOpen,
    },
    {
      id: 'questoes',
      label: 'Banco de Questões',
      badge: `${totalMcqs}`,
      icon: ListChecks,
    },
    {
      id: 'simulados',
      label: 'Simulados',
      badge: `${totalSimulados}`,
      icon: FileCheck2,
    },
    { id: 'laboratorio', label: activeSubject.labLabel, icon: Cpu },
    { id: 'playground', label: activeSubject.playgroundLabel, icon: Code2 },
    { id: 'desempenho', label: 'Meu Desempenho', icon: BarChart3 },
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
            className="flex min-w-0 items-center gap-2.5 overflow-hidden text-left"
          >
            <div
              className={`flex h-8 w-8 shrink-0 items-center justify-center rounded-lg text-white font-mono text-xs font-bold ${activeSubject.accent.bar}`}
            >
              {activeSubject.code.slice(0, 3)}
            </div>
            {!collapsed && (
              <div className="min-w-0">
                <p className="truncate font-display text-sm font-bold text-slate-900 dark:text-slate-50">
                  ADS Study Hub
                </p>
                <p className="truncate font-mono text-[10px] text-slate-500 dark:text-slate-400">
                  IFAM · Hub Multimateria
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

        {/* Active Subject Selector */}
        <SubjectSelector
          activeSubject={activeSubject}
          collapsed={collapsed}
          onSelectSubject={onSelectSubject}
        />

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
                    ? activeSubject.accent.pillActive
                    : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900 dark:text-slate-400 dark:hover:bg-slate-800/60 dark:hover:text-slate-100'
                } ${collapsed ? 'justify-center px-2' : ''}`}
              >
                <span className="flex min-w-0 items-center gap-3">
                  <Icon
                    className={`h-4 w-4 shrink-0 ${
                      isActive
                        ? activeSubject.accent.text
                        : 'text-slate-400 group-hover:text-slate-700 dark:group-hover:text-slate-200'
                    }`}
                  />
                  {!collapsed && <span className="truncate">{item.label}</span>}
                </span>
                {!collapsed && item.badge && (
                  <span
                    className={`rounded-md px-1.5 py-0.5 font-mono text-[10px] font-semibold tabular-nums ${
                      isActive
                        ? activeSubject.accent.badge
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
        <div className="space-y-2.5 border-t border-slate-200 p-3 dark:border-slate-800/90">
          {!collapsed && (
            <div className="rounded-xl border border-slate-200/80 bg-slate-50/80 p-3 dark:border-slate-800 dark:bg-[#0E1422]">
              <div className="flex items-center justify-between text-xs">
                <span className="font-medium text-slate-600 dark:text-slate-300">
                  {activeSubject.code}
                </span>
                <span className="font-mono font-bold tabular-nums text-slate-900 dark:text-slate-100">
                  {overallPct}%
                </span>
              </div>
              <div className="mt-2">
                <ProgressBar
                  value={overallPct}
                  barClassName={activeSubject.accent.bar}
                  height="xs"
                  ariaLabel={`Progresso em ${activeSubject.code}`}
                />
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
                <span>Vitrine do Hub</span>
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
                <div
                  className={`flex h-8 w-8 items-center justify-center rounded-lg font-mono text-xs font-bold text-white ${activeSubject.accent.bar}`}
                >
                  {activeSubject.code.slice(0, 3)}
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

            <SubjectSelector
              activeSubject={activeSubject}
              collapsed={false}
              onSelectSubject={(key) => {
                onSelectSubject(key);
                onCloseMobile();
              }}
            />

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
                        ? activeSubject.accent.pillActive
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
                isActive ? activeSubject.accent.text : 'text-slate-500 dark:text-slate-400'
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
              ? activeSubject.accent.text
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
