import React from "react";
import { Composition } from "remotion";
import { CAST } from "./cast";
import { DURATION, FPS } from "./plan.gen";
import { Short } from "./Short";

// DemoShort: the plan drawn with placeholder shapes (no art needed): render its still first.
// Short: the real build, reading layers from public/chars and public/bg. Both use src/plan.gen.ts.
export const Root: React.FC = () => (
  <>
    <Composition id="DemoShort" component={Short} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} defaultProps={{ cast: CAST, placeholder: true }} />
    <Composition id="Short" component={Short} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} defaultProps={{ cast: CAST, placeholder: false }} />
  </>
);
