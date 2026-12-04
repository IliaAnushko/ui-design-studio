'use client';
import { useSoundEffect, useSoundSetting } from '../../hooks/useSoundEffect';
import { cn } from '../../lib/utils';

export type SoundToggleProps = {
  className?: string;
  /** Optional local Openverse confirmation file (e.g. `/audio/click.mp3`) played when enabling sound */
  confirmSrc?: string;
  showLabel?: boolean;
  labelOn?: string;
  labelOff?: string;
  ariaLabelOn?: string;
  ariaLabelOff?: string;
};

export function SoundToggle({
  className,
  confirmSrc,
  showLabel = true,
  labelOn = 'Sound on',
  labelOff = 'Sound off',
  ariaLabelOn = 'Mute UI sounds',
  ariaLabelOff = 'Enable UI sounds',
}: SoundToggleProps) {
  const { enabled, setEnabled } = useSoundSetting();
  const { play } = useSoundEffect(confirmSrc ?? '', { volume: 0.22 });

  const handleToggle = () => {
    const next = !enabled;
    setEnabled(next);
    if (next && confirmSrc) {
      play();
    }
  };

  return (
    <button
      type="button"
      onClick={handleToggle}
      aria-pressed={enabled}
      aria-label={enabled ? ariaLabelOn : ariaLabelOff}
      className={cn(
        'tactile-press inline-flex cursor-pointer items-center gap-2 rounded-[var(--radius-sm)] border px-2.5 py-1.5 text-xs font-medium transition-colors',
        enabled
          ? 'border-[var(--color-accent-border)] bg-[var(--color-accent-soft)] text-[var(--color-foreground)]'
          : 'border-[var(--color-border-strong)] bg-[var(--color-surface-2)] text-[var(--color-muted-foreground)] hover:text-[var(--color-foreground)]',
        className
      )}
    >
      {enabled ? (
        <svg viewBox="0 0 16 16" fill="none" className="h-3.5 w-3.5 shrink-0" aria-hidden="true">
          <path
            d="M3 6.2H5.8L9.2 3.3V12.7L5.8 9.8H3V6.2Z"
            stroke="currentColor"
            strokeWidth="1.35"
            strokeLinejoin="round"
          />
          <path
            d="M11.6 5.4C12.4 6.2 12.8 7.1 12.8 8C12.8 8.9 12.4 9.8 11.6 10.6"
            stroke="currentColor"
            strokeWidth="1.35"
            strokeLinecap="round"
          />
        </svg>
      ) : (
        <svg viewBox="0 0 16 16" fill="none" className="h-3.5 w-3.5 shrink-0" aria-hidden="true">
          <path
            d="M3 6.2H5.8L9.2 3.3V12.7L5.8 9.8H3V6.2Z"
            stroke="currentColor"
            strokeWidth="1.35"
            strokeLinejoin="round"
          />
          <path
            d="M11.3 6.1L14.1 9.9M14.1 6.1L11.3 9.9"
            stroke="currentColor"
            strokeWidth="1.35"
            strokeLinecap="round"
          />
        </svg>
      )}
      {showLabel && <span>{enabled ? labelOn : labelOff}</span>}
    </button>
  );
}
