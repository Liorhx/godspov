// A layered 2D puppet: body (a pose) + head (tilts about the neck) + eyes + brows + mouth. Poses are swapped, never
// tweened; the mouth swaps drawings; a blink swaps the eyes to an arc. With `placeholder` it draws plain shapes so the
// starter renders before any art exists. Layers: public/chars/<id>/<pose>/{body,head}.png and
// public/chars/<id>/parts/{eyes,brows,mouths}/<name>.png (references/asset-prep.md).
import React from "react";
import { Img, staticFile } from "remotion";
import type { CharacterSpec } from "./types";

export type PuppetProps = {
  spec: CharacterSpec;
  pose: string;
  /** figure centre as a fraction of the frame width */
  x: number;
  /** figure width relative to the frame width (about 1.0 for a waist-up close-up) */
  scale: number;
  frameW: number;
  /** mouth drawing index, 0 = closed */
  mouth: number;
  blinking: boolean;
  /** head tilt in degrees */
  tilt: number;
  /** brow drawing index */
  brows?: number;
  placeholder?: boolean;
};

const INK = "#171319";

export const Puppet: React.FC<PuppetProps> = ({ spec, pose, x, scale, frameW, mouth, blinking, tilt, brows = 0, placeholder = false }) => {
  const pm = spec.poses[pose];
  if (!pm) throw new Error(`pose "${pose}" is not in the spec of "${spec.id}" (src/cast.ts)`);
  const k = (frameW * scale) / spec.w;
  const W = spec.w * k;
  const H = spec.h * k;
  const box: React.CSSProperties = { position: "absolute", left: `${x * 100}%`, bottom: 0, width: W, height: H, transform: "translateX(-50%)" };

  if (placeholder) {
    const hd = W * 0.46;
    const mh = [4, 14, 22, 34, 42][Math.min(mouth, 4)] * (W / 1000);
    return (
      <div style={box}>
        <div style={{ position: "absolute", left: "50%", bottom: 0, width: W * 0.7, height: H * 0.56, transform: "translateX(-50%)", background: spec.color, border: `${W * 0.008}px solid ${INK}`, borderRadius: `${W * 0.2}px ${W * 0.2}px 0 0` }} />
        <div style={{ position: "absolute", left: "50%", top: H * 0.1, width: hd, height: hd, marginLeft: -hd / 2, borderRadius: "50%", background: spec.skin, border: `${W * 0.008}px solid ${INK}`, transform: `rotate(${tilt}deg)`, transformOrigin: "50% 100%" }}>
          {[0.3, 0.7].map((fx) => (
            <div key={fx} style={{ position: "absolute", left: `${fx * 100}%`, top: "42%", width: hd * 0.07, height: blinking ? hd * 0.012 : hd * 0.07, marginLeft: -hd * 0.035, background: INK, borderRadius: hd }} />
          ))}
          <div style={{ position: "absolute", left: "50%", top: "62%", width: hd * 0.16, height: mh, marginLeft: -hd * 0.08, background: mouth === 0 ? INK : "#7a1f2b", borderRadius: `${hd * 0.05}px`, border: mouth === 0 ? "none" : `${W * 0.004}px solid ${INK}` }} />
        </div>
        <div style={{ position: "absolute", left: 8, bottom: 8, fontFamily: "sans-serif", fontSize: W * 0.04, color: "#fff", background: "rgba(0,0,0,0.45)", padding: "2px 8px", borderRadius: 6 }}>
          {spec.id}: {pose}
        </div>
      </div>
    );
  }

  const part = (kind: "eyes" | "brows" | "mouths", name: string, at: { x: number; y: number }) => (
    <Img
      key={`${kind}-${name}`}
      src={staticFile(`chars/${spec.id}/parts/${kind}/${name}.png`)}
      style={{ position: "absolute", left: at.x * k, top: at.y * k, transform: `translate(-50%, -50%) scale(${k})` }}
    />
  );
  return (
    <div style={box}>
      <Img src={staticFile(`chars/${spec.id}/${pose}/body.png`)} style={{ position: "absolute", left: 0, top: 0, width: W, height: H }} />
      <div
        style={{
          position: "absolute",
          left: (pm.neck.x - pm.headAttach.x) * k,
          top: (pm.neck.y - pm.headAttach.y) * k,
          width: spec.head.w * k,
          height: spec.head.h * k,
          transformOrigin: `${pm.headAttach.x * k}px ${pm.headAttach.y * k}px`,
          transform: `rotate(${tilt}deg)`,
        }}
      >
        <Img src={staticFile(`chars/${spec.id}/${pose}/head.png`)} style={{ position: "absolute", left: 0, top: 0, width: "100%", height: "100%" }} />
        {part("eyes", blinking ? spec.eyes.closed : spec.eyes.open, pm.eyes)}
        {part("brows", spec.brows[Math.min(brows, spec.brows.length - 1)], pm.brows)}
        {part("mouths", spec.mouths[Math.min(mouth, spec.mouths.length - 1)], pm.mouth)}
      </div>
    </div>
  );
};
