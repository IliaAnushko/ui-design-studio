'use client';
import {
  AnimatePresence,
  motion,
  type MotionProps,
  type Transition,
  type Variant,
} from 'motion/react';
import type { ReactNode } from 'react';
import { cn } from '../../lib/utils';

export type TransitionPanelProps = {
  children: ReactNode[];
  className?: string;
  transition?: Transition;
  activeIndex: number;
  variants?: { enter: Variant; center: Variant; exit: Variant };
} & MotionProps;

const DEFAULT_VARIANTS = {
  enter: { opacity: 0, y: 8, scale: 0.985, filter: 'blur(2px)' },
  center: { opacity: 1, y: 0, scale: 1, filter: 'blur(0px)' },
  exit: { opacity: 0, y: -6, scale: 0.985, filter: 'blur(2px)' },
};

const DEFAULT_TRANSITION: Transition = {
  duration: 0.24,
  ease: [0.23, 1, 0.32, 1],
};

export function TransitionPanel({
  children,
  className,
  transition = DEFAULT_TRANSITION,
  variants = DEFAULT_VARIANTS,
  activeIndex,
  ...motionProps
}: TransitionPanelProps) {
  return (
    <div className={cn('relative overflow-hidden', className)}>
      <AnimatePresence initial={false} mode="popLayout" custom={motionProps.custom}>
        <motion.div
          key={activeIndex}
          variants={variants}
          transition={transition}
          initial="enter"
          animate="center"
          exit="exit"
          {...motionProps}
        >
          {children[activeIndex]}
        </motion.div>
      </AnimatePresence>
    </div>
  );
}
