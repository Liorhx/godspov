export type Vec = { x: number; y: number };

/** Anchor points of one pose, in PIXELS of the exported layers (see references/asset-prep.md). */
export type PoseMeta = {
  /** where the neck joins the body.png */
  neck: Vec;
  /** where the head attaches, in head.png */
  headAttach: Vec;
  /** centres of the face parts, in head.png */
  eyes: Vec;
  brows: Vec;
  mouth: Vec;
};

export type CharacterSpec = {
  id: string;
  /** canvas size of body.png (every pose of the character shares it) */
  w: number;
  h: number;
  /** size of head.png */
  head: { w: number; h: number };
  /** colours used by the placeholder drawing */
  color: string;
  skin: string;
  poses: Record<string, PoseMeta>;
  /** mouth drawings, index 0 = closed */
  mouths: string[];
  /** eye drawings: open and the blink arc */
  eyes: { open: string; closed: string };
  brows: string[];
};

/** [text, onset s, end s, turn] */
export type Word = [string, number, number, number];

export type ShotKind = "char" | "card" | "cutout";
export type Zoom = { from: number; to: number; fx: number; fy: number };
export type CastEntry = { who: string; pose: string; x: number; scale: number };
export type Shot = {
  id: string;
  t: number;
  end: number;
  kind: ShotKind;
  bg: string;
  cast: CastEntry[];
  zoom: Zoom;
  transition: "cut" | "flash" | "dark";
  note: string;
};
