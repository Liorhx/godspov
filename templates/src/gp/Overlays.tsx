// Title chip, corner logo and the two soft transitions. Nothing here moves: the chip and the logo appear and
// disappear; the flash and the dark dip are the only fades the channel uses.
import React from "react";
import { Img, staticFile } from "remotion";
import type { Shot } from "./types";

export type Chip = { text: string; emoji: string; t0: number; t1: number };

/** White rounded box, bold black sans, one emoji, top left, shown from t0 to t1 (3-6 s). The emoji is an image
 *  (public/emoji/<name>.png, an open-licence set) so every machine renders it the same. */
export const TitleChip: React.FC<{ t: number; chip: Chip; width: number; height: number; placeholder?: boolean }> = ({ t, chip, width, height, placeholder = false }) => {
  if (t < chip.t0 || t >= chip.t1) return null;
  const k = width / 1080;
  return (
    <div
      style={{
        position: "absolute",
        left: 76 * k,
        top: height * 0.15,
        display: "flex",
        alignItems: "center",
        gap: 12 * k,
        background: "#ffffff",
        color: "#0b0b0b",
        borderRadius: 16 * k,
        padding: `${12 * k}px ${22 * k}px`,
        fontFamily: 'Poppins, Inter, "Segoe UI", sans-serif',
        fontWeight: 800,
        fontSize: 56 * k,
        lineHeight: 1.1,
        whiteSpace: "nowrap",
        boxShadow: `0 ${4 * k}px ${14 * k}px rgba(0,0,0,0.18)`,
      }}
    >
      <span>{chip.text}</span>
      {chip.emoji === "" ? null : placeholder ? (
        <span style={{ width: 50 * k, height: 50 * k, borderRadius: "50%", background: "#ffcf40", display: "inline-block" }} />
      ) : (
        <Img src={staticFile(`emoji/${chip.emoji}.png`)} style={{ height: 56 * k }} />
      )}
    </div>
  );
};

/** The corner logo bug, top right (public/brand/logo.png). */
export const Logo: React.FC<{ width: number; height: number; placeholder?: boolean }> = ({ width, height, placeholder = false }) => (
  <div style={{ position: "absolute", right: width * 0.06, top: height * 0.065, width: width * 0.12 }}>
    {placeholder ? (
      <div style={{ fontFamily: "sans-serif", fontWeight: 800, fontSize: width * 0.035, color: "#1c2a6b", textAlign: "center", lineHeight: 1 }}>GODs<br />POV</div>
    ) : (
      <Img src={staticFile("brand/logo.png")} style={{ width: "100%" }} />
    )}
  </div>
);

/** A divine-reveal glow ("flash", 0.4 s, peaks on the cut) or a dip through black ("dark", 0.5 s). */
export const TransitionOverlay: React.FC<{ t: number; shots: Shot[] }> = ({ t, shots }) => {
  for (let i = 1; i < shots.length; i++) {
    const s = shots[i];
    if (s.transition === "cut") continue;
    const half = s.transition === "flash" ? 0.2 : 0.25;
    const d = Math.abs(t - s.t);
    if (d >= half) continue;
    const o = 1 - d / half;
    const bg = s.transition === "flash" ? `radial-gradient(circle at 50% 40%, rgba(255,240,190,${o}) 0%, rgba(255,226,140,${o * 0.7}) 55%, rgba(255,226,140,${o * 0.35}) 100%)` : `rgba(0,0,0,${o})`;
    return <div style={{ position: "absolute", inset: 0, background: bg }} />;
  }
  return null;
};
