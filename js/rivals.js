// Who sits in front of you, and how they think: they picture a number of flicks, play each one out in their head, then their hand shakes a little.
import { edge } from './physics.js';
export const RIVALS = [
  { id: 'chintu', name: 'Chintu', line: 'Is it lunch yet?', bio: 'Always hungry', pen: 'ball', tries: 9, shake: .2, rash: .5, special: .2, win: 'Even my tiffin is happy!', lose: 'I was thinking about samosas.', look: { skin: 2, hair: 'messy', hc: 0, shirt: 0, tie: 0, extra: 'plaster' } },
  { id: 'meena', name: 'Meena', line: 'I drew you losing.', bio: 'Draws on every desk', pen: 'gel', tries: 22, shake: .12, rash: .3, special: .5, win: 'I am drawing this moment.', lose: 'My ink got tired.', look: { skin: 3, hair: 'braids', hc: 0, shirt: 0, tie: 0, extra: 'bindi' } },
  { id: 'happy', name: 'Harpreet', line: 'Full toss, straight at you.', bio: 'Captain of 7-B cricket', pen: 'marker', tries: 48, shake: .065, rash: .35, special: .7, win: 'Sixer! Out of the ground!', lose: 'Good length, yaar.', look: { skin: 1, hair: 'patka', hc: 0, shirt: 0, tie: 0, cloth: 2, extra: 'none' } },
  { id: 'zoya', name: 'Zoya', line: 'I worked out the angles.', bio: 'Rank one, every term', pen: 'click', tries: 80, shake: .035, rash: .05, special: .9, win: 'As calculated.', lose: 'Recheck my paper, please.', look: { skin: 1, hair: 'hijab', hc: 0, shirt: 0, tie: 0, cloth: 0, extra: 'glasses' } },
  { id: 'sir', name: 'Sharma Sir', line: 'So this is what happens on the last bench.', bio: 'Undefeated since 1989', pen: 'fountain', tries: 150, shake: .018, rash: 0, special: 1, win: 'Now, homework. Two pages.', lose: 'Hm. Full marks.', look: { skin: 2, hair: 'short', hc: 5, shirt: 3, tie: -1, extra: 'sir' } },
];
export function score(w, me, foe) {
  const a = w.b.find(b => b.who === me), b = w.b.find(q => q.who === foe); let s = 0;
  if (!b.on) s += 100; if (!a.on) s -= 90; if (b.on) s += 9 * Math.exp(-edge(b) * 1.1); if (a.on) s += 2.6 * Math.min(1.6, edge(a)); return s;
}
// a generator, so the thinking can be spread over several frames
export function* think(world, me, R, rng = Math.random) {
  const foe = 3 - me, w0 = world.clone(), a = w0.b.find(b => b.who === me), b = w0.b.find(q => q.who === foe); let best = null; const g = () => (rng() + rng() + rng() - 1.5) * 1.15;
  for (let i = 0; i < R.tries; i++) {
    const t = i % 3 === 0 ? 0 : (rng() * 1.5 - .75), fx = a.x + Math.cos(a.a) * a.L * t, fz = a.z + Math.sin(a.a) * a.L * t, u = (rng() * 2 - 1) * .8 * b.L, tx = b.x + Math.cos(b.a) * u, tz = b.z + Math.sin(b.a) * u;
    const an = Math.atan2(tz - fz, tx - fx) + (rng() - .5) * .22, p = .42 + .58 * rng(), w = w0.clone(), m = w.b.find(q => q.who === me); w.flick(m, t, Math.cos(an), Math.sin(an), p); w.run(3); const s = score(w, me, foe) + rng() * .4;
    if (!best || s > best.s) best = { s, t, an, p }; if (i % 4 === 3) yield null;
  }
  yield { t: Math.max(-1, Math.min(1, best.t + g() * R.shake)), an: best.an + g() * R.shake, p: Math.max(.2, Math.min(1, best.p * (1 + g() * R.shake * 1.2))), s: best.s };
}
