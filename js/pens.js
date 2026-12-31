// The six pens. m: weight, J: how hard a finger can hit it, mu: grip on wood, roll: 0 rolls freely sideways, 1 never rolls, e: bounce.
export const PENS = [
  { id: 'ball', name: 'Old Faithful', what: 'Ballpoint, half chewed', L: .9, r: .105, m: 1, J: 9.4, mu: 0.92, roll: .72, e: .55, ink: '#1f46b8', tone: 'plastic', power: 'One More', does: 'Flick twice in one turn.', key: 'again' },
  { id: 'gel', name: 'Slick Rani', what: 'Glitter gel, smells of guava', L: 1.02, r: .085, m: 0.74, J: 8.9, mu: 0.78, roll: .85, e: .5, ink: '#7a35c9', tone: 'light', power: 'Ink Spill', does: 'Leaves a slippery trail for the whole round.', key: 'spill' },
  { id: 'fountain', name: 'The Principal', what: 'Fountain pen, belongs to Papa', L: .9, r: .145, m: 1.75, J: 10.2, mu: 0.85, roll: .9, e: .32, ink: '#141c4a', tone: 'metal', power: 'Stand Up Straight', does: 'Cannot be budged until your next turn.', key: 'anchor' },
  { id: 'click', name: 'Tik-Tok Raja', what: 'Four colours, one loud click', L: .84, r: .14, m: 1.3, J: 9.4, mu: 0.9, roll: .95, e: .5, ink: '#c2263a', tone: 'plastic', power: 'Spring Shot', does: 'Click! The first hit lands with extra force.', key: 'spring' },
  { id: 'marker', name: 'Neon Bhai', what: 'Highlighter, very bouncy', L: .72, r: .175, m: 1.55, J: 10.45, mu: 0.98, roll: .55, e: .95, ink: '#a8c400', tone: 'hollow', power: 'Clip Save', does: 'The clip catches the edge once if you slip.', key: 'clip' },
  { id: 'pencil', name: 'HB Hero', what: 'Pencil, six sides, never rolls', L: .9, r: .085, m: 0.7, J: 8.2, mu: 1.15, roll: 1, e: .42, ink: '#3c3d42', tone: 'wood', power: 'Sharpen', does: 'Next flick is much harder, but the pencil gets shorter.', key: 'sharp' },
];
export const pen = id => PENS.find(p => p.id === id);
// what the report card shows, out of ten
export const marks = p => ({ Weight: Math.round(p.m / 1.75 * 10), Speed: Math.round(p.J / p.m / 12.4 * 10), Grip: Math.round((p.mu * .6 + p.roll * .4) / 1.2 * 10), Bounce: Math.round(p.e * 10) });
