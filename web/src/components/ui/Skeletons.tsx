export function DashboardSkeleton() {
  return (
    <div className="space-y-6 animate-pulse">
      <div className="grid grid-cols-1 gap-5 lg:grid-cols-12">
        <div className="h-52 rounded-2xl bg-slate-200/80 dark:bg-slate-800/50 lg:col-span-7" />
        <div className="h-52 rounded-2xl bg-slate-200/80 dark:bg-slate-800/50 lg:col-span-5" />
      </div>
      <div className="grid grid-cols-2 gap-4 lg:grid-cols-4">
        <div className="h-28 rounded-2xl bg-slate-200/80 dark:bg-slate-800/50" />
        <div className="h-28 rounded-2xl bg-slate-200/80 dark:bg-slate-800/50" />
        <div className="h-28 rounded-2xl bg-slate-200/80 dark:bg-slate-800/50" />
        <div className="h-28 rounded-2xl bg-slate-200/80 dark:bg-slate-800/50" />
      </div>
      <div className="grid grid-cols-1 gap-5 md:grid-cols-3">
        <div className="h-56 rounded-2xl bg-slate-200/80 dark:bg-slate-800/50" />
        <div className="h-56 rounded-2xl bg-slate-200/80 dark:bg-slate-800/50" />
        <div className="h-56 rounded-2xl bg-slate-200/80 dark:bg-slate-800/50" />
      </div>
    </div>
  );
}

export function LessonSkeleton() {
  return (
    <div className="grid grid-cols-1 gap-6 lg:grid-cols-12 animate-pulse">
      <div className="h-[460px] rounded-2xl bg-slate-200/80 dark:bg-slate-800/50 lg:col-span-4 xl:col-span-3" />
      <div className="space-y-4 lg:col-span-8 xl:col-span-9">
        <div className="h-36 rounded-2xl bg-slate-200/80 dark:bg-slate-800/50" />
        <div className="h-80 rounded-2xl bg-slate-200/80 dark:bg-slate-800/50" />
      </div>
    </div>
  );
}
