'use client';
import { useEffect } from 'react';
import {
  motion,
  useSpring,
  useTransform,
  type MotionValue,
} from 'motion/react';
import useMeasure from 'react-use-measure';
import { cn } from '../../lib/utils';

const TRANSITION = {
  type: 'spring' as const,
  stiffness: 290,
  damping: 26,
  mass: 0.35,
};

function NumberCell({
  mv,
  number,
  height,
}: {
  mv: MotionValue<number>;
  number: number;
  height: number;
}) {
  const y = useTransform(mv, (latest) => {
    if (!height) return 0;
    const placeValue = latest % 10;
    const offset = (10 + number - placeValue) % 10;
    let memo = offset * height;

    if (offset > 5) {
      memo -= 10 * height;
    }

    return memo;
  });

  return (
    <motion.span
      style={{ y }}
      className="absolute inset-0 flex items-center justify-center"
      transition={TRANSITION}
    >
      {number}
    </motion.span>
  );
}

function Digit({ value, place }: { value: number; place: number }) {
  const [measureRef, bounds] = useMeasure();
  const valueRoundedToPlace = Math.floor(value / place) % 10;
  const animatedValue = useSpring(valueRoundedToPlace, TRANSITION);

  useEffect(() => {
    animatedValue.set(valueRoundedToPlace);
  }, [animatedValue, valueRoundedToPlace]);

  return (
    <span className="relative inline-flex w-[1ch] justify-center overflow-x-visible overflow-y-clip leading-none tabular-nums">
      <span ref={measureRef} className="invisible select-none" aria-hidden="true">
        0
      </span>
      {bounds.height > 0 ? (
        Array.from({ length: 10 }, (_, digit) => (
          <NumberCell
            key={digit}
            mv={animatedValue}
            number={digit}
            height={bounds.height}
          />
        ))
      ) : (
        <span className="absolute inset-0 flex items-center justify-center">
          {valueRoundedToPlace}
        </span>
      )}
    </span>
  );
}

export type SlidingNumberProps = {
  value: number;
  padStart?: boolean;
  decimalSeparator?: string;
  className?: string;
};

export function SlidingNumber({
  value,
  padStart = false,
  decimalSeparator = '.',
  className,
}: SlidingNumberProps) {
  const absValue = Math.abs(value);
  const [integerPart, decimalPart] = absValue.toString().split('.');
  const integerValue = parseInt(integerPart, 10) || 0;
  const paddedInteger =
    padStart && integerValue < 10 ? `0${integerPart}` : integerPart;
  const integerDigits = paddedInteger.split('');
  const integerPlaces = integerDigits.map((_, i) =>
    Math.pow(10, integerDigits.length - i - 1)
  );

  return (
    <span
      className={cn(
        'inline-flex items-center font-mono leading-none tabular-nums',
        className
      )}
      aria-label={String(value)}
    >
      {value < 0 && '-'}
      {integerDigits.map((_, index) => (
        <Digit
          key={`pos-${integerPlaces[index]}`}
          value={integerValue}
          place={integerPlaces[index]}
        />
      ))}
      {decimalPart && (
        <>
          <span>{decimalSeparator}</span>
          {decimalPart.split('').map((_, index) => (
            <Digit
              key={`decimal-${index}`}
              value={parseInt(decimalPart, 10) || 0}
              place={Math.pow(10, decimalPart.length - index - 1)}
            />
          ))}
        </>
      )}
    </span>
  );
}
