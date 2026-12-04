'use client';
import { useEffect, useRef, useState, type ReactNode } from 'react';
import useMeasure from 'react-use-measure';
import { AnimatePresence, MotionConfig, motion, type Transition } from 'motion/react';
import useClickOutside from '../../hooks/useClickOutside';
import { cn } from '../../lib/utils';

export type ToolbarExpandableItem = {
  id: string;
  label: string;
  icon: ReactNode;
  content: ReactNode;
};

export type ToolbarExpandableProps = {
  items: ToolbarExpandableItem[];
  className?: string;
  transition?: Transition;
};

const DEFAULT_TRANSITION: Transition = {
  type: 'spring',
  bounce: 0.1,
  duration: 0.24,
};

export function ToolbarExpandable({
  items,
  className,
  transition = DEFAULT_TRANSITION,
}: ToolbarExpandableProps) {
  const [activeId, setActiveId] = useState<string | null>(null);
  const [contentRef, { height: heightContent }] = useMeasure();
  const [menuRef, { width: widthContainer }] = useMeasure();
  const ref = useRef<HTMLDivElement | null>(null);
  const [isOpen, setIsOpen] = useState(false);
  const [maxWidth, setMaxWidth] = useState(0);

  useClickOutside(ref, () => {
    setIsOpen(false);
    setActiveId(null);
  });

  useEffect(() => {
    if (!widthContainer || maxWidth > 0) return;
    setMaxWidth(widthContainer);
  }, [widthContainer, maxWidth]);

  return (
    <MotionConfig transition={transition} reducedMotion="user">
      <div className={cn('relative inline-block', className)} ref={ref}>
        <div className="w-full rounded-[var(--radius-md)] border border-[var(--color-border-strong)] bg-[var(--color-surface-glass)] text-[var(--color-foreground)] shadow-[var(--shadow-panel)] backdrop-blur-md">
          <div className="overflow-hidden">
            <AnimatePresence initial={false} mode="sync">
              {isOpen && (
                <motion.div
                  key="content"
                  initial={{ height: 0, opacity: 0 }}
                  animate={{ height: heightContent || 0, opacity: 1 }}
                  exit={{ height: 0, opacity: 0 }}
                  style={{ width: maxWidth || 'auto' }}
                >
                  <div ref={contentRef} className="border-b border-[var(--color-border)] p-3">
                    {items.map((item) => {
                      const isSelected = activeId === item.id;
                      if (!isSelected) return null;

                      return (
                        <motion.div
                          key={item.id}
                          initial={{ opacity: 0 }}
                          animate={{ opacity: 1 }}
                          exit={{ opacity: 0 }}
                          className="text-sm text-[var(--color-foreground)]"
                        >
                          {item.content}
                        </motion.div>
                      );
                    })}
                  </div>
                </motion.div>
              )}
            </AnimatePresence>
          </div>

          <div className="flex items-center gap-1.5 p-1.5" ref={menuRef}>
            {items.map((item) => {
              const isSelected = activeId === item.id;
              return (
                <button
                  key={item.id}
                  type="button"
                  aria-label={item.label}
                  aria-pressed={isSelected}
                  onClick={() => {
                    if (!isOpen) setIsOpen(true);
                    if (isSelected) {
                      setIsOpen(false);
                      setActiveId(null);
                      return;
                    }
                    setActiveId(item.id);
                  }}
                  className={cn(
                    'tactile-press flex h-9 w-9 shrink-0 cursor-pointer items-center justify-center rounded-[var(--radius-sm)] transition-colors',
                    isSelected
                      ? 'border border-[var(--color-accent-border)] bg-[var(--color-accent-soft)] text-[var(--color-foreground)]'
                      : 'text-[var(--color-muted-foreground)] hover:bg-[var(--color-surface-2)] hover:text-[var(--color-foreground)]'
                  )}
                >
                  {item.icon}
                </button>
              );
            })}
          </div>
        </div>
      </div>
    </MotionConfig>
  );
}
