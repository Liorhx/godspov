// Deterministic helpers: every frame must be a pure function of the frame number (no Math.random, no Date).

/** 32-bit FNV-1a hash of a string */
export const hash = (s: string): number => {
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
};

/** a seeded generator returning numbers in [0, 1); create a fresh one per use so it is repeatable */
export const seeded = (seed: number): (() => number) => {
  let s = seed >>> 0;
  return () => {
    s = (Math.imul(s, 1664525) + 1013904223) >>> 0;
    return s / 4294967296;
  };
};
