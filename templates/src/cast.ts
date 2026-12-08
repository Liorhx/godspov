// The cast specs. THE NUMBERS BELOW ARE PLACEHOLDERS for the placeholder drawing: replace them with the exported
// layer sizes and anchor points of your own art (references/asset-prep.md) and keep one spec per character.
import type { CharacterSpec } from "./gp/types";

const eyes = { open: "open", closed: "closed" };
const mouths = ["closed", "dash", "small-o", "open", "wide"];

export const CAST: Record<string, CharacterSpec> = {
  boy: {
    id: "boy",
    w: 1600,
    h: 2000,
    head: { w: 900, h: 900 },
    color: "#E2B64A", // mustard tee
    skin: "#FBB996",
    poses: {
      "palm-open": { neck: { x: 800, y: 700 }, headAttach: { x: 450, y: 820 }, eyes: { x: 450, y: 470 }, brows: { x: 450, y: 400 }, mouth: { x: 450, y: 640 } },
      "hand-on-chin": { neck: { x: 800, y: 700 }, headAttach: { x: 450, y: 820 }, eyes: { x: 450, y: 470 }, brows: { x: 450, y: 400 }, mouth: { x: 450, y: 640 } },
    },
    mouths,
    eyes,
    brows: ["neutral", "worried", "angry"],
  },
  krishna: {
    id: "krishna",
    w: 1600,
    h: 2000,
    head: { w: 800, h: 1000 },
    color: "#1F2760", // navy shawl
    skin: "#939DE9", // lavender-blue
    poses: {
      lounge: { neck: { x: 800, y: 620 }, headAttach: { x: 400, y: 900 }, eyes: { x: 400, y: 520 }, brows: { x: 400, y: 450 }, mouth: { x: 400, y: 720 } },
      "arms-crossed": { neck: { x: 800, y: 620 }, headAttach: { x: 400, y: 900 }, eyes: { x: 400, y: 520 }, brows: { x: 400, y: 450 }, mouth: { x: 400, y: 720 } },
      "finger-up": { neck: { x: 800, y: 620 }, headAttach: { x: 400, y: 900 }, eyes: { x: 400, y: 520 }, brows: { x: 400, y: 450 }, mouth: { x: 400, y: 720 } },
    },
    mouths,
    eyes,
    brows: ["neutral", "raised", "half"],
  },
};
