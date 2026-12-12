// Set pieces for the palace's inner rooms (treasury, royal kitchen, corridor, royal bedroom, storeroom), so a story
// that moves from room to room shows a different room each time instead of the throne hall. Drawn by Set2D in
// every 2D art (via drawStoryThing); the 3D sets draw the rooms' walls and floor only.
import React from 'react';
import {hash, shade} from '../../core/util';
import type {Item} from '../../core/world';
import type {Ctx} from '../flat2d/Set2D';

const night = (c: Ctx) => c.time === 'night' || c.time === 'evening';
const flick = (c: Ctx, k: number) => 1 + 0.12 * Math.sin(c.t * 13 + k * 2.1) + 0.06 * Math.sin(c.t * 29 + k);

function shadowAt(c: Ctx, x: number, w: number) {
  return <ellipse cx={x} cy={c.ground + c.u * 2} rx={w} ry={c.u * 5} fill="#000" opacity={0.16} />;
}

/** the treasury's great door: dark wood, iron bands, studs, a heavy lock */
function vaultDoor(c: Ctx, x: number, u: number) {
  const g = c.ground;
  const w = 62 * u;
  const top = g - 200 * u;
  const arch = `M${x - w},${g} L${x - w},${top + 50 * u} Q${x - w},${top} ${x},${top - 8 * u} Q${x + w},${top} ${x + w},${top + 50 * u} L${x + w},${g} Z`;
  return (
    <g stroke={c.ink} strokeWidth={c.sw} strokeLinejoin="round">
      <path d={`M${x - w - 14 * u},${g} L${x - w - 14 * u},${top + 46 * u} Q${x - w - 14 * u},${top - 14 * u} ${x},${top - 24 * u} Q${x + w + 14 * u},${top - 14 * u} ${x + w + 14 * u},${top + 46 * u} L${x + w + 14 * u},${g} Z`} fill={shade(c.def.wall2, -0.2)} />
      <path d={arch} fill="#5b3a24" />
      <line x1={x} y1={top - 8 * u} x2={x} y2={g} strokeWidth={c.sw * 1.2} />
      {[0.18, 0.42, 0.66, 0.88].map((q) => (
        <rect key={q} x={x - w} y={top + (g - top) * q - 5 * u} width={w * 2} height={10 * u} fill="#4a4e57" />
      ))}
      {[0.18, 0.42, 0.66, 0.88].map((q) =>
        [-0.8, -0.45, -0.15, 0.15, 0.45, 0.8].map((s) => <circle key={`${q}${s}`} cx={x + s * w} cy={top + (g - top) * q} r={2.4 * u} fill="#adb5bd" strokeWidth={c.sw * 0.5} />),
      )}
      {/* the lock: a hasp and a big padlock */}
      <rect x={x - 16 * u} y={g - 112 * u} width={32 * u} height={10 * u} rx={3 * u} fill="#6c757d" />
      <path d={`M${x - 9 * u},${g - 96 * u} L${x - 9 * u},${g - 108 * u} Q${x},${g - 122 * u} ${x + 9 * u},${g - 108 * u} L${x + 9 * u},${g - 96 * u}`} fill="none" stroke="#495057" strokeWidth={3 * u} />
      <rect x={x - 14 * u} y={g - 98 * u} width={28 * u} height={24 * u} rx={4 * u} fill="#c9a227" />
      <circle cx={x} cy={g - 88 * u} r={3 * u} fill="#2b2350" />
      <rect x={x - 1.2 * u} y={g - 88 * u} width={2.4 * u} height={8 * u} fill="#2b2350" stroke="none" />
      {/* the royal seal over the door */}
      <circle cx={x} cy={top + 18 * u} r={13 * u} fill={c.def.accent} />
      <path d={`M${x - 7 * u},${top + 22 * u} l${3.5 * u},${-9 * u} l${3.5 * u},${6 * u} l${3.5 * u},${-6 * u} l${3.5 * u},${9 * u} Z`} fill="#fff3c4" strokeWidth={c.sw * 0.5} />
    </g>
  );
}

/** heaps of gold coins with a glint */
function coinHeap(c: Ctx, x: number, u: number, i: number) {
  const g = c.ground;
  return (
    <g stroke={c.ink} strokeWidth={c.sw * 0.8}>
      {shadowAt(c, x, 46 * u)}
      <path d={`M${x - 44 * u},${g} Q${x - 30 * u},${g - 44 * u} ${x},${g - 50 * u} Q${x + 30 * u},${g - 44 * u} ${x + 44 * u},${g} Z`} fill="#e9b824" />
      {Array.from({length: 16}).map((_, k) => {
        const a = hash(k + i * 31);
        const b = hash(k + 7 + i * 13);
        const cx = x + (a - 0.5) * 70 * u;
        const cy = g - 6 * u - b * (40 * u - Math.abs(a - 0.5) * 60 * u);
        return <ellipse key={k} cx={cx} cy={cy} rx={6 * u} ry={2.6 * u} fill={k % 3 ? '#f4c430' : '#ffd95a'} strokeWidth={c.sw * 0.5} />;
      })}
      {[0, 1].map((k) => {
        const on = (Math.sin(c.t * 3 + k * 2 + i) + 1) / 2;
        const gx = x + (k ? 14 : -18) * u;
        const gy = g - (k ? 36 : 24) * u;
        return <path key={k} d={`M${gx},${gy - 7 * u} L${gx + 2 * u},${gy - 2 * u} L${gx + 7 * u},${gy} L${gx + 2 * u},${gy + 2 * u} L${gx},${gy + 7 * u} L${gx - 2 * u},${gy + 2 * u} L${gx - 7 * u},${gy} L${gx - 2 * u},${gy - 2 * u} Z`} fill="#fffbe6" stroke="none" opacity={on} />;
      })}
    </g>
  );
}

/** a wall torch (mashaal) on an iron bracket; glows at night */
function torch(c: Ctx, x: number, u: number, i: number) {
  const g = c.ground;
  const y = g - 150 * u;
  const f = flick(c, i);
  return (
    <g stroke={c.ink} strokeWidth={c.sw * 0.8}>
      <circle cx={x} cy={y - 14 * u} r={(night(c) ? 44 : 30) * u * f} fill="#ffb347" opacity={night(c) ? 0.22 : 0.12} stroke="none" />
      <path d={`M${x - 10 * u},${y + 22 * u} L${x},${y + 8 * u} L${x + 10 * u},${y + 22 * u}`} fill="none" stroke="#3d3d3d" strokeWidth={2.6 * u} />
      <path d={`M${x - 5 * u},${y + 10 * u} L${x - 7 * u},${y - 4 * u} L${x + 7 * u},${y - 4 * u} L${x + 5 * u},${y + 10 * u} Z`} fill="#6b4226" />
      <path d={`M${x},${y - 34 * u * f} Q${x + 11 * u},${y - 14 * u} ${x + 6 * u},${y - 4 * u} L${x - 6 * u},${y - 4 * u} Q${x - 11 * u},${y - 14 * u} ${x},${y - 34 * u * f} Z`} fill="#ff8c1a" />
      <path d={`M${x},${y - 22 * u * f} Q${x + 5 * u},${y - 10 * u} ${x},${y - 5 * u} Q${x - 5 * u},${y - 10 * u} ${x},${y - 22 * u * f} Z`} fill="#ffe066" stroke="none" />
    </g>
  );
}

/** a clay chulha with a fire and a steaming handi */
function chulha(c: Ctx, x: number, u: number) {
  const g = c.ground;
  const f = flick(c, 3);
  return (
    <g stroke={c.ink} strokeWidth={c.sw} strokeLinejoin="round">
      {shadowAt(c, x, 46 * u)}
      <circle cx={x} cy={g - 16 * u} r={30 * u * f} fill="#ff9f1c" opacity={0.22} stroke="none" />
      <path d={`M${x - 40 * u},${g} L${x - 36 * u},${g - 40 * u} L${x + 36 * u},${g - 40 * u} L${x + 40 * u},${g} Z`} fill="#b5703c" />
      <path d={`M${x - 16 * u},${g} L${x - 16 * u},${g - 22 * u} Q${x},${g - 34 * u} ${x + 16 * u},${g - 22 * u} L${x + 16 * u},${g} Z`} fill="#3b1f12" />
      <path d={`M${x - 10 * u},${g - 2 * u} Q${x - 6 * u},${g - 22 * u * f} ${x},${g - 14 * u} Q${x + 6 * u},${g - 26 * u * f} ${x + 10 * u},${g - 2 * u} Z`} fill="#ff7b00" />
      <path d={`M${x - 5 * u},${g - 2 * u} Q${x},${g - 14 * u * f} ${x + 5 * u},${g - 2 * u} Z`} fill="#ffd166" stroke="none" />
      <ellipse cx={x} cy={g - 58 * u} rx={30 * u} ry={20 * u} fill="#8d5524" />
      <ellipse cx={x} cy={g - 74 * u} rx={20 * u} ry={5 * u} fill="#5c3317" />
      {[0, 1, 2].map((k) => {
        const s = (c.t * 0.6 + k / 3) % 1;
        return <path key={k} d={`M${x + (k - 1) * 9 * u},${g - 80 * u - s * 50 * u} q${5 * u},${-8 * u} 0,${-16 * u} q${-5 * u},${-8 * u} 0,${-16 * u}`} fill="none" stroke="#ffffff" strokeWidth={2.2 * u} opacity={0.5 * (1 - s)} />;
      })}
    </g>
  );
}

/** onions and garlic hanging on a string from a wall peg */
function onionString(c: Ctx, x: number, u: number, i: number) {
  const g = c.ground;
  const top = g - 205 * u;
  const sway = Math.sin(c.t * 1.2 + i) * 2 * u;
  return (
    <g stroke={c.ink} strokeWidth={c.sw * 0.8}>
      <circle cx={x} cy={top} r={3 * u} fill="#6b4226" />
      <line x1={x} y1={top} x2={x + sway} y2={top + 90 * u} stroke="#a47148" strokeWidth={1.6 * u} />
      {[0, 1, 2, 3, 4, 5].map((k) => {
        const yy = top + 18 * u + k * 13 * u;
        const xx = x + sway * (k / 6) + (k % 2 ? 7 : -7) * u;
        const garlic = k % 3 === 2;
        return garlic ? (
          <path key={k} d={`M${xx},${yy - 7 * u} Q${xx + 8 * u},${yy} ${xx},${yy + 7 * u} Q${xx - 8 * u},${yy} ${xx},${yy - 7 * u} Z`} fill="#f5efe0" />
        ) : (
          <g key={k}>
            <path d={`M${xx},${yy - 10 * u} Q${xx + 10 * u},${yy - 2 * u} ${xx},${yy + 8 * u} Q${xx - 10 * u},${yy - 2 * u} ${xx},${yy - 10 * u} Z`} fill={k % 2 ? '#9b2c55' : '#b5651d'} />
            <line x1={xx} y1={yy - 6 * u} x2={xx} y2={yy + 5 * u} stroke={shade(k % 2 ? '#9b2c55' : '#b5651d', 0.3)} strokeWidth={0.8 * u} />
          </g>
        );
      })}
    </g>
  );
}

/** burlap sacks; the first one is open and full of white flour (आटा) */
function sacks(c: Ctx, x: number, u: number) {
  const g = c.ground;
  const sack = (sx: number, h: number, open: boolean, k: number) => (
    <g key={k}>
      <path d={`M${sx - 20 * u},${g} Q${sx - 24 * u},${g - h * 0.6} ${sx - 14 * u},${g - h} L${sx + 14 * u},${g - h} Q${sx + 24 * u},${g - h * 0.6} ${sx + 20 * u},${g} Z`} fill={k % 2 ? '#c8a26b' : '#d4b483'} />
      {open ? (
        <>
          <ellipse cx={sx} cy={g - h} rx={15 * u} ry={5 * u} fill="#fbfaf5" />
          <path d={`M${sx - 9 * u},${g - h} Q${sx},${g - h - 10 * u} ${sx + 9 * u},${g - h}`} fill="#ffffff" />
        </>
      ) : (
        <path d={`M${sx - 14 * u},${g - h} q${7 * u},${-8 * u} ${14 * u},0 q${7 * u},${-8 * u} ${14 * u},0`} fill={k % 2 ? '#c8a26b' : '#d4b483'} />
      )}
      <text x={sx} y={g - h * 0.42} fontSize={9 * u} textAnchor="middle" fill="#7a5230" stroke="none" fontWeight={900}>
        {open ? 'आटा' : ''}
      </text>
    </g>
  );
  return (
    <g stroke={c.ink} strokeWidth={c.sw * 0.8}>
      {shadowAt(c, x, 40 * u)}
      {sack(x + 22 * u, 40, false, 1)}
      {sack(x - 12 * u, 52, true, 0)}
    </g>
  );
}

/** a wooden shelf of shining brass and copper pots */
function potShelf(c: Ctx, x: number, u: number) {
  const g = c.ground;
  const y = g - 120 * u;
  return (
    <g stroke={c.ink} strokeWidth={c.sw * 0.8}>
      {[0, 1].map((r) => (
        <g key={r}>
          <rect x={x - 60 * u} y={y - r * 46 * u} width={120 * u} height={6 * u} fill="#7a4f2f" />
          {[-44, -18, 8, 34].map((dx, k) => {
            const col = (k + r) % 2 ? '#c9a227' : '#b87333';
            const px = x + dx * u + (r ? 6 * u : 0);
            return (
              <g key={k}>
                <ellipse cx={px} cy={y - r * 46 * u - 13 * u} rx={11 * u} ry={13 * u} fill={col} />
                <rect x={px - 6 * u} y={y - r * 46 * u - 30 * u} width={12 * u} height={6 * u} fill={shade(col, -0.15)} />
                <ellipse cx={px - 4 * u} cy={y - r * 46 * u - 16 * u} rx={2.4 * u} ry={4 * u} fill="#ffffff" opacity={0.45} stroke="none" />
              </g>
            );
          })}
        </g>
      ))}
    </g>
  );
}

/** a carved stone lattice window: moonlight at night, sun rays by day */
function jaali(c: Ctx, x: number, u: number, i: number) {
  const g = c.ground;
  const w = 34 * u;
  const top = g - 196 * u;
  const bot = g - 96 * u;
  const lit = night(c) ? '#3a4a8a' : '#fff4cf';
  return (
    <g stroke={c.ink} strokeWidth={c.sw}>
      <path d={`M${x - w - 8 * u},${bot + 8 * u} L${x - w - 8 * u},${top + 22 * u} Q${x},${top - 22 * u} ${x + w + 8 * u},${top + 22 * u} L${x + w + 8 * u},${bot + 8 * u} Z`} fill={shade(c.def.wall2, -0.15)} />
      <path d={`M${x - w},${bot} L${x - w},${top + 24 * u} Q${x},${top - 10 * u} ${x + w},${top + 24 * u} L${x + w},${bot} Z`} fill={lit} />
      {night(c) && <circle cx={x + 10 * u} cy={top + 30 * u} r={10 * u} fill="#f8f4d8" stroke="none" />}
      {Array.from({length: 6}).map((_, r) =>
        Array.from({length: 4}).map((_, q) => (
          <circle key={`${r}${q}`} cx={x - w + (q + 0.5) * (2 * w / 4)} cy={top + 30 * u + r * 12 * u} r={5.4 * u} fill="none" stroke={shade(c.def.wall2, -0.25)} strokeWidth={1.8 * u} />
        )),
      )}
      {night(c) ? (
        <path d={`M${x - w},${bot} L${x + w},${bot} L${x + w + 60 * u},${g + 40 * u} L${x - w + 30 * u},${g + 40 * u} Z`} fill="#c9d6ff" opacity={0.12} stroke="none" />
      ) : (
        <path d={`M${x - w},${bot} L${x + w},${bot} L${x + w + 50 * u},${g + 30 * u} L${x - w + 20 * u},${g + 30 * u} Z`} fill="#fff1b8" opacity={0.18 + 0.04 * hash(i)} stroke="none" />
      )}
    </g>
  );
}

/** a plain wooden door with a latch and padlock (the storeroom) */
function door(c: Ctx, x: number, u: number) {
  const g = c.ground;
  const w = 36 * u;
  const top = g - 150 * u;
  return (
    <g stroke={c.ink} strokeWidth={c.sw} strokeLinejoin="round">
      <rect x={x - w - 8 * u} y={top - 8 * u} width={2 * w + 16 * u} height={g - top + 8 * u} fill={shade(c.def.wall2, -0.25)} />
      <rect x={x - w} y={top} width={2 * w} height={g - top} fill="#8b5a36" />
      {[-0.5, 0, 0.5].map((s) => (
        <line key={s} x1={x + s * w} y1={top} x2={x + s * w} y2={g} stroke={shade('#8b5a36', -0.3)} strokeWidth={c.sw * 0.7} />
      ))}
      <rect x={x - w} y={top + 24 * u} width={2 * w} height={8 * u} fill="#5a3a26" />
      <rect x={x - w} y={g - 40 * u} width={2 * w} height={8 * u} fill="#5a3a26" />
      <rect x={x + w - 20 * u} y={g - 80 * u} width={16 * u} height={5 * u} fill="#6c757d" />
      <rect x={x + w - 17 * u} y={g - 76 * u} width={12 * u} height={11 * u} rx={2 * u} fill="#adb5bd" />
    </g>
  );
}

/** the corridor's long wall: a row of shut doors in niches, each with an oil lamp shelf */
function corridorWall(c: Ctx) {
  const g = c.ground;
  const u = c.u;
  const L = -0.4 * c.W;
  const step = 104 * u;
  const n = Math.ceil((c.W * 1.8) / step) + 1;
  return (
    <g stroke={c.ink} strokeWidth={c.sw} strokeLinejoin="round">
      {/* a painted frieze and a dado */}
      <rect x={L} y={g - 232 * u} width={c.W * 1.8} height={18 * u} fill={c.def.accent} />
      {Array.from({length: 40}).map((_, k) => (
        <circle key={k} cx={L + k * 24 * u} cy={g - 223 * u} r={4 * u} fill="#f4e3b5" strokeWidth={c.sw * 0.5} />
      ))}
      <rect x={L} y={g - 40 * u} width={c.W * 1.8} height={40 * u} fill={shade(c.def.wall2, -0.1)} />
      {Array.from({length: n}).map((_, k) => {
        const ax = L + k * step + step / 2;
        return (
          <g key={k}>
            <path d={`M${ax - 26 * u},${g} L${ax - 26 * u},${g - 128 * u} Q${ax},${g - 160 * u} ${ax + 26 * u},${g - 128 * u} L${ax + 26 * u},${g} Z`} fill={shade(c.def.wall2, -0.28)} />
            <path d={`M${ax - 19 * u},${g} L${ax - 19 * u},${g - 124 * u} Q${ax},${g - 148 * u} ${ax + 19 * u},${g - 124 * u} L${ax + 19 * u},${g} Z`} fill="#6b4226" strokeWidth={c.sw * 0.7} />
            <line x1={ax} y1={g - 146 * u} x2={ax} y2={g} stroke={shade('#6b4226', -0.3)} strokeWidth={c.sw * 0.7} />
            <circle cx={ax - 5 * u} cy={g - 66 * u} r={2.4 * u} fill="#c9a227" strokeWidth={c.sw * 0.4} />
            <circle cx={ax + 5 * u} cy={g - 66 * u} r={2.4 * u} fill="#c9a227" strokeWidth={c.sw * 0.4} />
            <rect x={ax + step / 2 - 10 * u} y={g - 230 * u} width={20 * u} height={230 * u} fill={shade(c.def.wall, 0.05)} />
            <rect x={ax + step / 2 - 13 * u} y={g - 12 * u} width={26 * u} height={12 * u} fill={c.def.accent} />
          </g>
        );
      })}
      {/* a long carpet runner */}
      <path d={`M${L},${g + 14 * u} L${L + c.W * 1.8},${g + 14 * u} L${L + c.W * 1.8},${g + 60 * u} L${L},${g + 60 * u} Z`} fill="#9b1d20" opacity={0.85} />
      <path d={`M${L},${g + 20 * u} L${L + c.W * 1.8},${g + 20 * u} M${L},${g + 54 * u} L${L + c.W * 1.8},${g + 54 * u}`} stroke="#e9c46a" strokeWidth={2 * u} />
    </g>
  );
}

/** the royal bed: four posts, a canopy, curtains, bolsters */
function canopyBed(c: Ctx, x: number, u: number) {
  const g = c.ground;
  const w = 86 * u;
  return (
    <g stroke={c.ink} strokeWidth={c.sw} strokeLinejoin="round">
      {shadowAt(c, x, w + 10 * u)}
      {[-1, 1].map((s) => (
        <rect key={s} x={x + s * w - 4 * u} y={g - 190 * u} width={8 * u} height={190 * u} fill="#c9a227" />
      ))}
      <path d={`M${x - w - 12 * u},${g - 190 * u} Q${x},${g - 226 * u} ${x + w + 12 * u},${g - 190 * u} L${x + w + 12 * u},${g - 176 * u} L${x - w - 12 * u},${g - 176 * u} Z`} fill="#7b2cbf" />
      {[-1, 1].map((s) => (
        <path key={`c${s}`} d={`M${x + s * (w - 2 * u)},${g - 176 * u} Q${x + s * (w - 26 * u)},${g - 110 * u} ${x + s * (w - 6 * u)},${g - 40 * u} L${x + s * (w + 4 * u)},${g - 40 * u} L${x + s * (w + 4 * u)},${g - 176 * u} Z`} fill="#c77dff" opacity={0.9} />
      ))}
      <rect x={x - w} y={g - 46 * u} width={2 * w} height={30 * u} rx={6 * u} fill="#f1e6ff" />
      <rect x={x - w} y={g - 22 * u} width={2 * w} height={22 * u} fill="#9d4edd" />
      <ellipse cx={x - w + 26 * u} cy={g - 52 * u} rx={22 * u} ry={10 * u} fill="#ffd166" />
      <ellipse cx={x + w - 26 * u} cy={g - 52 * u} rx={22 * u} ry={10 * u} fill="#ffd166" />
    </g>
  );
}

/** a heavy drape at the edge of the room */
function curtain(c: Ctx, x: number, u: number) {
  const g = c.ground;
  const sway = Math.sin(c.t * 0.9 + x) * 2 * u;
  return (
    <g stroke={c.ink} strokeWidth={c.sw}>
      <rect x={x - 40 * u} y={g - 250 * u} width={80 * u} height={10 * u} fill="#c9a227" />
      <path d={`M${x - 36 * u},${g - 240 * u} Q${x - 30 * u + sway},${g - 120 * u} ${x - 40 * u},${g} L${x + 40 * u},${g} Q${x + 24 * u + sway},${g - 120 * u} ${x + 36 * u},${g - 240 * u} Z`} fill="#9b1d20" />
      {[-18, 0, 18].map((d) => (
        <path key={d} d={`M${x + d * u},${g - 240 * u} Q${x + d * u + sway},${g - 120 * u} ${x + d * 1.2 * u},${g}`} fill="none" stroke={shade('#9b1d20', -0.3)} strokeWidth={c.sw * 0.7} />
      ))}
    </g>
  );
}

export const ROOM_THINGS = new Set(['vault_door', 'coin_heap', 'torch', 'chulha', 'onion_string', 'sacks', 'pot_shelf', 'jaali', 'door', 'corridor_wall', 'canopy_bed', 'curtain']);

export function drawRoomThing(c: Ctx, it: Item, i: number): React.ReactNode {
  const x = it.x * c.W;
  const u = c.u * (it.s ?? 1);
  switch (it.thing) {
    case 'vault_door':
      return vaultDoor(c, x, u);
    case 'coin_heap':
      return coinHeap(c, x, u, i);
    case 'torch':
      return torch(c, x, u, i);
    case 'chulha':
      return chulha(c, x, u);
    case 'onion_string':
      return onionString(c, x, u, i);
    case 'sacks':
      return sacks(c, x, u);
    case 'pot_shelf':
      return potShelf(c, x, u);
    case 'jaali':
      return jaali(c, x, u, i);
    case 'door':
      return door(c, x, u);
    case 'corridor_wall':
      return corridorWall(c);
    case 'canopy_bed':
      return canopyBed(c, x, u);
    case 'curtain':
      return curtain(c, x, u);
    default:
      return null;
  }
}

/** lights that shine through the night darkness: torches and lit windows (drawn after the night tint) */
export function roomLights(c: Ctx): React.ReactNode {
  if (!night(c)) return null;
  return c.def.items.map((it, i) => {
    const x = it.x * c.W;
    const u = c.u * (it.s ?? 1);
    if (it.thing === 'torch') {
      const y = c.ground - 164 * u;
      const f = flick(c, i);
      return (
        <g key={i} style={{mixBlendMode: 'screen'}}>
          <circle cx={x} cy={y} r={84 * u * f} fill="#ff9f43" opacity={0.1} />
          <circle cx={x} cy={y} r={38 * u * f} fill="#ffd27a" opacity={0.16} />
        </g>
      );
    }
    if (it.thing === 'chulha') return <circle key={i} cx={x} cy={c.ground - 20 * u} r={90 * u * flick(c, 5)} fill="#ff8c1a" opacity={0.18} style={{mixBlendMode: 'screen'}} />;
    if (it.thing === 'jaali') return <circle key={i} cx={x} cy={c.ground - 150 * u} r={70 * u} fill="#9fb4ff" opacity={0.12} style={{mixBlendMode: 'screen'}} />;
    return null;
  });
}
