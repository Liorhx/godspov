import React from "react";
import { Img, staticFile } from "remotion";
import { hash } from "./rng";
import type { ShotKind } from "./types";

/** A backdrop, cutout or card: public/bg/<name>.jpg. Interiors are blurred in the image itself, not live. With
 *  `placeholder` it draws a flat tinted panel (white for cards) so the starter renders without art. */
export const Backdrop: React.FC<{ name: string; kind: ShotKind; placeholder?: boolean }> = ({ name, kind, placeholder = false }) => {
  if (!placeholder) {
    return <Img src={staticFile(`bg/${name}.jpg`)} style={{ position: "absolute", left: 0, top: 0, width: "100%", height: "100%", objectFit: "cover" }} />;
  }
  const hue = hash(name) % 360;
  const bg = kind === "card" ? "#ffffff" : `linear-gradient(180deg, hsl(${hue} 45% 78%), hsl(${(hue + 40) % 360} 40% 58%))`;
  return (
    <div style={{ position: "absolute", inset: 0, background: bg, display: "flex", alignItems: "flex-start", justifyContent: "center", paddingTop: 80 }}>
      <span style={{ fontFamily: "sans-serif", fontSize: 40, color: "rgba(0,0,0,0.45)" }}>{kind}: {name}</span>
    </div>
  );
};
