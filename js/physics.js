// A desk seen from above. Pens are long rounded sticks that slide, spin, roll and knock each other about.
export const DESK = { x: 5.95, z: 3.05 }, G = 10, DT = 1 / 240;
const { hypot, cos, sin, abs, min, max, sqrt, sign } = Math, cl = (v, a, b) => v < a ? a : v > b ? b : v;
export const body = (p, x, z, a, who) => ({ id: p.id, who, x, z, a, vx: 0, vz: 0, w: 0, L: p.L, r: p.r, m: p.m, I: p.m * (p.L * p.L / 3 + p.r * p.r), mu: p.mu, roll: p.roll, e: p.e, J: p.J, y: 0, vy: 0, spin: 0, on: true, mm: 1, gm: 1, clip: false, spring: false, spill: false });
export const lump = (id, x, z, a, L, r, m, mu = 1.1) => ({ ...body({ id, L, r, m, J: 0, mu, roll: 1, e: .3 }, x, z, a, 0) });
export class World {
  constructor() { this.b = []; this.ink = []; this.on = {}; this.quiet = false; this.t = 0; }
  clone() { const w = new World(); w.b = this.b.map(b => ({ ...b })); w.ink = this.ink.slice(); w.quiet = true; return w; }
  emit(k, ...a) { if (!this.quiet) this.on[k]?.(...a); }
  // hit a pen at t (-1 tail, 0 middle, 1 nib) in direction dx,dz
  flick(b, t, dx, dz, power) {
    const l = hypot(dx, dz) || 1, J = b.J * power * (b.sharp ? 1.5 : 1) / 1, jx = dx / l * J, jz = dz / l * J, rx = cos(b.a) * b.L * t, rz = sin(b.a) * b.L * t;
    if (b.sharp) { b.sharp = false; b.L *= .93; } b.mm = b.gm = 1; b.vx += jx / b.m; b.vz += jz / b.m; b.w += (rx * jz - rz * jx) / b.I * .62; this.last = b;
  }
  inInk(x, z) { for (const i of this.ink) if ((i.x - x) ** 2 + (i.z - z) ** 2 < i.r * i.r) return true; return false; }
  step(dt = DT) {
    this.t += dt; const B = this.b;
    for (const b of B) {
      if (!b.on) continue; const v = hypot(b.vx, b.vz), ax = cos(b.a), az = sin(b.a);
      if (b.y > 0 || b.vy > 0) { b.vy -= 32 * dt; b.y += b.vy * dt; if (b.y <= 0) { b.y = 0; if (b.vy < -1.1) { this.emit('land', b, -b.vy); b.vy *= -.32; } else b.vy = 0; } }
      if (v > 1e-4 || abs(b.w) > 1e-4) {
        const P = []; for (let i = -2; i <= 2; i++) { const s = i / 2 * b.L, px = b.x + ax * s, pz = b.z + az * s; if (abs(px) <= DESK.x && abs(pz) <= DESK.z) P.push(s); }
        if (b.y < .02 && P.length) { let fx = 0, fz = 0, tq = 0; const N = G / P.length;   // forces per unit of mass
          for (const s of P) { const rx = ax * s, rz = az * s, vx = b.vx - b.w * rz, vz = b.vz + b.w * rx, u = vx * ax + vz * az, q = -vx * az + vz * ax, sp = hypot(u, q), k = N * b.mu * b.gm * (this.ink.length && this.inInk(b.x + rx, b.z + rz) ? .22 : 1) / max(sp, .12), fu = -k * u, fq = -k * q * b.roll, X = fu * ax - fq * az, Z = fu * az + fq * ax; fx += X; fz += Z; tq += rx * Z - rz * X; }
          b.vx += fx * dt; b.vz += fz * dt; b.w += tq * dt * b.m / b.I; }
        b.w *= 1 - .25 * dt; b.x += b.vx * dt; b.z += b.vz * dt; b.a += b.w * dt; b.spin += (-b.vx * az + b.vz * ax) / b.r * dt * (b.roll < 1 ? 1.15 - b.roll * .6 : 0);
        if (hypot(b.vx, b.vz) < .035 && abs(b.w) < .05) b.vx = b.vz = b.w = 0;
        if (b.spill) { const p = this.ink[this.ink.length - 1]; if (!p || hypot(p.x - b.x, p.z - b.z) > .3) { this.ink.push({ x: b.x, z: b.z, r: .46 }); this.emit('ink', b.x, b.z); } }
      }
      const ox = abs(b.x) - DESK.x, oz = abs(b.z) - DESK.z;
      if (ox > 0 || oz > 0) {
        if (b.clip) { b.clip = false; b.x = cl(b.x, -DESK.x + .05, DESK.x - .05); b.z = cl(b.z, -DESK.z + .05, DESK.z - .05); b.vx = b.vz = b.w = 0; this.emit('clip', b); }
        else { b.on = false; b.fell = ox > oz ? [sign(b.x), 0] : [0, sign(b.z)]; this.emit('fall', b); }
      }
    }
    for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++) if (B[i].on && B[j].on) this.hit(B[i], B[j]);
  }
  hit(a, b) {
    const dx = b.x - a.x, dz = b.z - a.z, R = a.r + b.r; if (dx * dx + dz * dz > (a.L + b.L + R) ** 2) return;
    const ux = cos(a.a), uz = sin(a.a), vx = cos(b.a), vz = sin(b.a), d = ux * vx + uz * vz, e = ux * dx + uz * dz, f = vx * dx + vz * dz, den = 1 - d * d;   // closest points of two segments
    let s = den > 1e-5 ? cl((e - d * f) / den, -a.L, a.L) : cl(e / 2, -a.L, a.L), t = cl(d * s - f, -b.L, b.L); s = cl(d * t + e, -a.L, a.L);
    const ax = ux * s, az = uz * s, bx = vx * t, bz = vz * t; let nx = dx + bx - ax, nz = dz + bz - az, q = hypot(nx, nz); if (q >= R) return;
    if (q < 1e-5) { nx = -uz; nz = ux; q = 1; if (nx * dx + nz * dz < 0) { nx = -nx; nz = -nz; } q = 1e-5; const l = hypot(nx, nz); nx /= l; nz /= l; } else { nx /= q; nz /= q; }
    const ma = a.m * a.mm, mb = b.m * b.mm, Ia = a.I * a.mm, Ib = b.I * b.mm, pen = R - q, sh = pen / (1 / ma + 1 / mb) * .8; a.x -= nx * sh / ma; a.z -= nz * sh / ma; b.x += nx * sh / mb; b.z += nz * sh / mb;
    const rx = b.vx - b.w * bz - a.vx + a.w * az, rz = b.vz + b.w * bx - a.vz - a.w * ax, vn = rx * nx + rz * nz; if (vn >= 0) return;
    const ca = ax * nz - az * nx, cb = bx * nz - bz * nx, k = 1 / ma + 1 / mb + ca * ca / Ia + cb * cb / Ib, rest = vn < -.5 ? sqrt(a.e * b.e) : 0; let j = -(1 + rest) * vn / k;
    const push = (o, M, I, px, pz, X, Z) => { o.vx += X / M; o.vz += Z / M; o.w += (px * Z - pz * X) / I; };
    const sp = a.spring && b.who ? a : b.spring && a.who ? b : null; if (sp) { sp.spring = false; j += 6.2; this.emit('spring', a.x + ax, a.z + az, sp); }
    push(a, ma, Ia, ax, az, -nx * j, -nz * j); push(b, mb, Ib, bx, bz, nx * j, nz * j);
    const tx = -nz, tz = nx, vt = rx * tx + rz * tz, ta = ax * tz - az * tx, tb = bx * tz - bz * tx, jt = cl(-vt / (1 / ma + 1 / mb + ta * ta / Ia + tb * tb / Ib), -.22 * j, .22 * j); push(a, ma, Ia, ax, az, -tx * jt, -tz * jt); push(b, mb, Ib, bx, bz, tx * jt, tz * jt);
    if (j > 1.6) { const h = min(3.4, j * .22); if (a.y === 0) a.vy = h / sqrt(ma) * .8; if (b.y === 0) b.vy = h / sqrt(mb); }
    if (j > .12) this.emit('hit', a, b, j, a.x + ax + nx * a.r, a.z + az + nz * a.r);
  }
  still() { return this.b.every(b => !b.on || (b.vx === 0 && b.vz === 0 && b.w === 0 && b.y <= 0)); }
  run(T = 4, dt = 1 / 120) { const n = T / dt; for (let i = 0; i < n; i++) { this.step(dt); if (i % 6 === 0 && this.still()) break; } return this; }
}
export const edge = b => min(DESK.x - abs(b.x), DESK.z - abs(b.z));
