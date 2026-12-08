import React from "react";
import { smooth } from "./anim";
import type { Zoom } from "./types";

/** The slow whole-picture zoom: one uniform scale for backdrop and characters together (no parallax). */
export const ZoomBox: React.FC<{ zoom: Zoom; progress: number; children?: React.ReactNode }> = ({ zoom, progress, children }) => {
  const s = zoom.from + (zoom.to - zoom.from) * smooth(progress);
  return (
    <div style={{ position: "absolute", inset: 0, overflow: "hidden" }}>
      <div style={{ position: "absolute", inset: 0, transformOrigin: `${zoom.fx * 100}% ${zoom.fy * 100}%`, transform: `scale(${s})` }}>
        {children}
      </div>
    </div>
  );
};
