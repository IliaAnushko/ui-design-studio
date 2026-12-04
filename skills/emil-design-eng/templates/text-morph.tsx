'use client';
import {
  AnimatePresence,
  motion,
  type Transition,
  type Variants,
} from 'motion/react';
import { useId, useMemo, type CSSProperties, type ElementType } from 'react';
import { cn } from '../../lib/utils';

export type TextMorphProps = {
  children: string;
  as?: ElementType;
  className?: string;
  style?: CSSProperties;
  variants?: Variants;
  transition?: Transition;
};

const DEFAULT_VARIANTS: Variants = {
  initial: { opacity: 0, filter: 'blur(1.5px)' },
  animate: { opacity: 1, filter: 'blur(0px)' },
  exit: { opacity: 0, filter: 'blur(1.5px)' },
};

const DEFAULT_TRANSITION: Transition = {
  type: 'spring',
  stiffness: 300,
  damping: 24,
  mass: 0.3,
};

export function TextMorph({
  children,
  as: Component = 'span',
  className,
  style,
  variants = DEFAULT_VARIANTS,
  transition = DEFAULT_TRANSITION,
}: TextMorphProps) {
  const uniqueId = useId();

  const characters = useMemo(() => {
    const charCounts: Record<string, number> = {};

    return children.split('').map((char) => {
      const lowerChar = char.toLowerCase();
      charCounts[lowerChar] = (charCounts[lowerChar] || 0) + 1;

      return {
        id: `${uniqueId}-${lowerChar}${charCounts[lowerChar]}`,
        label: char === ' ' ? '\u00A0' : char,
      };
    });
  }, [children, uniqueId]);

  return (
    <Component
      className={cn('inline-flex items-center whitespace-nowrap', className)}
      aria-label={children}
      style={style}
    >
      <AnimatePresence mode="popLayout" initial={false}>
        {characters.map((character) => (
          <motion.span
            key={character.id}
            layoutId={character.id}
            className="inline-block"
            aria-hidden="true"
            initial="initial"
            animate="animate"
            exit="exit"
            variants={variants}
            transition={transition}
          >
            {character.label}
          </motion.span>
        ))}
      </AnimatePresence>
    </Component>
  );
}
