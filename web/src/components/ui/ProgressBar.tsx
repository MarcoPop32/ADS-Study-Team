interface ProgressBarProps {
  value: number;
  barClassName?: string;
  height?: 'xs' | 'sm' | 'md';
  ariaLabel?: string;
}

const HEIGHT_CLASS = {
  xs: 'h-1',
  sm: 'h-1.5',
  md: 'h-2.5',
};

export function ProgressBar({
  value,
  barClassName = 'bg-blue-600 dark:bg-blue-500',
  height = 'sm',
  ariaLabel,
}: ProgressBarProps) {
  const clamped = Math.max(0, Math.min(100, value));
  return (
    <div
      role="progressbar"
      aria-valuenow={clamped}
      aria-valuemin={0}
      aria-valuemax={100}
      aria-label={ariaLabel}
      className={`w-full overflow-hidden rounded-full bg-slate-200 dark:bg-slate-800/90 ${HEIGHT_CLASS[height]}`}
    >
      <div
        className={`h-full rounded-full transition-all duration-300 ease-out ${barClassName}`}
        style={{ width: `${clamped}%` }}
      />
    </div>
  );
}
