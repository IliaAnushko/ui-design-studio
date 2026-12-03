import { useCallback, useEffect, useRef, useSyncExternalStore } from 'react';

const STORAGE_KEY = 'ui-sound-enabled';
const listeners = new Set<() => void>();

let cachedEnabled: boolean | null = null;
let userOverrodeReducedMotion = false;
const audioCache = new Map<string, HTMLAudioElement>();

function prefersReducedMotion(): boolean {
  if (typeof window === 'undefined' || !window.matchMedia) return false;
  return window.matchMedia('(prefers-reduced-motion: reduce)').matches;
}

function readSnapshot(): boolean {
  if (typeof window === 'undefined') return false;
  if (cachedEnabled === null) {
    try {
      const saved = window.localStorage.getItem(STORAGE_KEY);
      if (saved === 'true' || saved === 'false') {
        cachedEnabled = saved === 'true';
        userOverrodeReducedMotion = true;
      } else {
        cachedEnabled = !prefersReducedMotion();
      }
    } catch {
      cachedEnabled = !prefersReducedMotion();
    }
  }
  return cachedEnabled;
}

function getServerSnapshot(): boolean {
  return false;
}

function subscribe(listener: () => void): () => void {
  listeners.add(listener);
  return () => listeners.delete(listener);
}

export function setSoundEnabled(next: boolean): void {
  cachedEnabled = next;
  userOverrodeReducedMotion = true;
  if (typeof window !== 'undefined') {
    try {
      window.localStorage.setItem(STORAGE_KEY, String(next));
    } catch {
      // Ignore storage quota / privacy mode errors
    }
  }
  for (const listener of listeners) {
    listener();
  }
}

export function useSoundSetting() {
  const enabled = useSyncExternalStore(subscribe, readSnapshot, getServerSnapshot);

  const toggle = useCallback(() => {
    setSoundEnabled(!readSnapshot());
  }, []);

  return { enabled, toggle, setEnabled: setSoundEnabled };
}

export type UseSoundEffectOptions = {
  volume?: number;
  cooldownMs?: number;
  preload?: boolean;
};

/**
 * Plays a local UI sound effect downloaded into `public/audio/` (Openverse CC0/CC-BY),
 * respecting user mute toggle and `prefers-reduced-motion`.
 */
export function useSoundEffect(
  src: string,
  { volume = 0.25, cooldownMs = 45, preload = true }: UseSoundEffectOptions = {}
) {
  const { enabled } = useSoundSetting();
  const lastPlayedAtRef = useRef<number>(0);

  useEffect(() => {
    if (!preload || typeof Audio === 'undefined' || !src) return;
    if (!audioCache.has(src)) {
      const audio = new Audio(src);
      audio.preload = 'auto';
      audioCache.set(src, audio);
    }
  }, [preload, src]);

  const play = useCallback(() => {
    if (typeof Audio === 'undefined' || !src) return;
    if (!readSnapshot()) return;
    if (prefersReducedMotion() && !userOverrodeReducedMotion) return;

    const now = typeof performance !== 'undefined' ? performance.now() : Date.now();
    if (now - lastPlayedAtRef.current < cooldownMs) return;
    lastPlayedAtRef.current = now;

    let base = audioCache.get(src);
    if (!base) {
      base = new Audio(src);
      audioCache.set(src, base);
    }

    const instance = base.cloneNode(true) as HTMLAudioElement;
    instance.volume = Math.min(1, Math.max(0, volume));
    void instance.play().catch(() => {
      // Browser autoplay gate before user gesture — fail silently
    });
  }, [cooldownMs, src, volume]);

  return { play, enabled };
}

export default useSoundEffect;
