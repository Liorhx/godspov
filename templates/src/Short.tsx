// One Short from the plan: backdrop + puppets under one slow zoom, the title chip, the logo bug, the transitions.
// Everything is a pure function of the frame number (no Math.random, no Date).
import React from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Backdrop } from "./gp/Backdrop";
import { Logo, TitleChip, TransitionOverlay } from "./gp/Overlays";
import { Puppet } from "./gp/Puppet";
import { ZoomBox } from "./gp/Zoom";
import { blinkTimes, isBlinking, mouthIndex, sway } from "./gp/anim";
import { hash } from "./gp/rng";
import type { CharacterSpec } from "./gp/types";
import { CHIP, DURATION, LOGO, SHOTS, TURN_SPEAKER, WORDS } from "./plan.gen";

export type ShortProps = {
  cast: Record<string, CharacterSpec>;
  placeholder?: boolean;
  /** a file in public/, for example "audio/master.wav" (or leave empty and mux with ffmpeg) */
  audio?: string;
};

const turnsOf = (who: string): Set<number> =>
  new Set(Object.keys(TURN_SPEAKER).filter((k) => TURN_SPEAKER[Number(k)] === who).map(Number));

export const Short: React.FC<ShortProps> = ({ cast, placeholder = false, audio }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  let idx = SHOTS.findIndex((s) => t >= s.t && t < s.end);
  if (idx < 0) idx = SHOTS.length - 1;
  const shot = SHOTS[idx];
  const progress = (t - shot.t) / Math.max(1e-6, shot.end - shot.t);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <ZoomBox zoom={shot.zoom} progress={progress}>
        <Backdrop name={shot.bg} kind={shot.kind} placeholder={placeholder} />
        {shot.kind === "char" &&
          shot.cast.map((c) => {
            const spec = cast[c.who];
            if (!spec) throw new Error(`character "${c.who}" is not in src/cast.ts`);
            return (
              <Puppet
                key={c.who}
                spec={spec}
                pose={c.pose}
                x={c.x}
                scale={c.scale}
                frameW={width}
                mouth={mouthIndex(t, WORDS, turnsOf(c.who), spec.mouths.length, fps)}
                blinking={isBlinking(t, blinkTimes(hash(c.who), DURATION / fps), fps)}
                tilt={sway(t, hash(c.who) % 6)}
                placeholder={placeholder}
              />
            );
          })}
      </ZoomBox>
      <TitleChip t={t} chip={CHIP} width={width} height={height} placeholder={placeholder} />
      {LOGO ? <Logo width={width} height={height} placeholder={placeholder} /> : null}
      <TransitionOverlay t={t} shots={SHOTS} />
      {audio ? <Audio src={staticFile(audio)} /> : null}
    </AbsoluteFill>
  );
};
