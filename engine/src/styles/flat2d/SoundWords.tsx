// Comic sound-words for the beat's sound effects (छन… छन…, खन!, धड़ाम!): they pop in by the thing that made the
// sound, wobble, and fade, so a sound the narrator talks about is also seen.
import React from 'react';
import type {Beat, SfxId} from '../../core/types';
import type {Cam} from '../../core/camera2d';
import {bandXU} from '../../core/world';
import {clamp} from '../../core/util';
import {FONT} from '../../core/Overlays';

export const SFX_WORDS: Record<SfxId, string> = {
  anklet: 'छन… छन…',
  growl: 'गुर्र्र्र…',
  clink: 'खन!',
  coins: 'खन! खन! खन!',
  thud: 'धड़ाम!',
  creak: 'चर्र्र…',
  laugh: 'हा हा हा!',
  gasp: 'हैं?!',
  footsteps: '',
  chop: 'खट! खट!',
  knock: 'ठक! ठक!',
  lock: 'खटाक!',
  smash: 'छन्न!',
};

const COLORS: Partial<Record<SfxId, [string, string]>> = {
  anklet: ['#f1f3f5', '#5f3dc4'],
  growl: ['#ffd8a8', '#7c2d12'],
  clink: ['#ffe066', '#7a4a00'],
  coins: ['#ffe066', '#7a4a00'],
  thud: ['#ff8787', '#3b0d0d'],
  laugh: ['#e5dbff', '#2b1a5a'],
};

export const SoundWords: React.FC<{beat: Beat; t: number; cam: Cam; W: number; H: number; vertical: boolean; focusX?: number}> = ({beat, t, cam, W, H, vertical, focusX}) => {
  const list = (beat.sfx ?? []).filter((s) => t >= s.t && t < s.t + 1.5);
  if (!list.length) return null;
  return (
    <>
      {list.map((s, i) => {
        const word = s.word ?? SFX_WORDS[s.id];
        if (!word) return null;
        const age = t - s.t;
        const pop = age < 0.18 ? 0.4 + (age / 0.18) * 0.85 : age < 0.3 ? 1.25 - ((age - 0.18) / 0.12) * 0.25 : 1;
        const fade = clamp((1.5 - age) / 0.35);
        const bx = s.x ?? focusX ?? 0.5;
        const sx = clamp(W / 2 + (bandXU(bx, W, vertical) - cam.cx) * cam.z, W * 0.24, W * 0.76);
        const sy = H * (0.3 + (i % 2) * 0.08) - age * 18;
        const [fill, ink] = COLORS[s.id] ?? ['#ffd43b', '#2a1d17'];
        const rot = (i % 2 ? 6 : -7) + Math.sin(age * 18) * (s.id === 'anklet' ? 4 : 2) * fade;
        const size = (vertical ? 92 : 76) * (word.length > 9 ? 0.82 : 1);
        return (
          <div
            key={`${s.id}${i}`}
            style={{
              position: 'absolute',
              left: sx,
              top: sy,
              transform: `translate(-50%, -50%) rotate(${rot}deg) scale(${pop})`,
              opacity: fade,
              fontFamily: FONT,
              fontWeight: 900,
              fontSize: size,
              whiteSpace: 'nowrap',
              color: fill,
              WebkitTextStroke: `${vertical ? 9 : 7}px ${ink}`,
              paintOrder: 'stroke fill',
              textShadow: `0 8px 0 ${ink}`,
              letterSpacing: 2,
            }}
          >
            {word}
          </div>
        );
      })}
    </>
  );
};
