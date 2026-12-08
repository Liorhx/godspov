import { hash, seeded } from "./rng";
import type { Word } from "./types";

/** smoothstep ease-in-out, p in 0..1 */
export const smooth = (p: number): number => {
  const q = Math.min(1, Math.max(0, p));
  return q * q * (3 - 2 * q);
};

/**
 * Mouth drawing index for time t (seconds). 0 = closed. While a word of the speaker's turns is being said, cycle the
 * open shapes every `hold` frames starting from a shape picked by a hash of the word (deterministic). The last
 * 1.5 frames of each word close the mouth so consecutive words read as separate.
 */
export const mouthIndex = (t: number, words: Word[], turns: Set<number>, shapes: number, fps: number, hold = 3): number => {
  if (shapes < 2) return 0;
  for (const w of words) {
    if (!turns.has(w[3])) continue;
    if (t >= w[1] && t < w[2]) {
      if (w[2] - t < 1.5 / fps) return 0;
      const step = Math.floor(((t - w[1]) * fps) / hold);
      return 1 + ((hash(w[0]) + step) % (shapes - 1));
    }
  }
  return 0;
};

/** blink start times for one character: a blink every 3.0-4.2 s, none in the first 0.5 s */
export const blinkTimes = (seed: number, duration: number): number[] => {
  const r = seeded(seed);
  const out: number[] = [];
  let t = 0.6 + r() * 2.5;
  while (t < duration) {
    out.push(t);
    t += 3.0 + r() * 1.2;
  }
  return out;
};

/** true while a blink (3 frames long) is under way at time t */
export const isBlinking = (t: number, times: number[], fps: number): boolean =>
  times.some((b) => t >= b && t < b + 3 / fps);

/** slow head sway in degrees: +-1.5, period 5 s, a phase per character so two heads never move together */
export const sway = (t: number, phase: number): number => 1.5 * Math.sin((2 * Math.PI * t) / 5 + phase);
