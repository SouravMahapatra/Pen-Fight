// Shared shader pieces. The sun comes through three barred windows; every moving thing asks the same question: can the sun see me through the bars?
import * as THREE from 'three';
export const SUN = new THREE.Vector3(-1, .40, .33).normalize();
export const U = { uTime: { value: 0 }, uSunDir: { value: SUN }, uSunK: { value: 1 }, uFan: { value: 0 } };
export const NOISE = /* glsl */`
float h21(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float vn(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y); }
float fbm(vec2 p){ float a=.5,s=0.; for(int i=0;i<4;i++){ s+=a*vn(p); p=p*2.03+17.3; a*=.5; } return s; }`;
export const SUNMASK = /* glsl */`
uniform vec3 uSunDir; uniform float uSunK;
float sunAt(vec3 p){ if(uSunK>1.5) return 1.; float k=(-30.-p.x)/uSunDir.x; if(k<0.) return 0.; vec3 h=p+uSunDir*k; float s=.05+k*.011, m=0.;
  for(int i=0;i<3;i++){ float c=i==0?10.:i==1?-7.:-24.; float a=smoothstep(-s,s,6.-.45-abs(h.z-c)); a*=smoothstep(-s,s,abs(h.z-c)-.3); float q=fract((h.z-c+6.)/.857+.5)-.5; a*=1.-.62*smoothstep(.13+s*.5,0.,abs(q*.857)); m+=a; }
  return m*smoothstep(-s,s,h.y-2.5)*smoothstep(-s,s,17.-h.y)*smoothstep(-s,s,abs(h.y-12.45)-.25)*uSunK; }`;
export function patch(mat, o = {}) {
  mat.onBeforeCompile = s => {
    Object.assign(s.uniforms, U, o.uniforms);
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\nvarying vec3 vWp; varying vec3 vOp; varying vec3 vOn; uniform float uTime;\n${o.vpars || ''}`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>\nvOp=position; vOn=normal;\n${o.vert || ''}`)
      .replace('#include <project_vertex>', `#include <project_vertex>\n{ vec4 q=vec4(transformed,1.);\n#ifdef USE_INSTANCING\nq=instanceMatrix*q;\n#endif\nvWp=(modelMatrix*q).xyz; }`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec3 vWp; varying vec3 vOp; varying vec3 vOn; uniform float uTime;\n${NOISE}\n${SUNMASK}\n${o.fpars || ''}`)
      .replace('#include <color_fragment>', `#include <color_fragment>\n${o.col || ''}`)
      .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>\n${o.rough || ''}`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>\n${o.norm || ''}`)
      .replace('#include <lights_fragment_begin>', THREE.ShaderChunk.lights_fragment_begin.replace('getDirectionalLightInfo( directionalLight, directLight );', 'getDirectionalLightInfo( directionalLight, directLight ); if(UNROLLED_LOOP_INDEX==0) directLight.color*=sunAt(vWp);'))
      .replace('#include <opaque_fragment>', `${o.light || ''}\n#include <opaque_fragment>`);
  };
  mat.customProgramCacheKey = () => 'p' + ['vpars', 'vert', 'fpars', 'col', 'rough', 'norm', 'light'].map(k => o[k] || '').join('|');
  return mat;
}
export const lerp = (a, b, t) => a + (b - a) * t, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ss = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const rand = (a = 1, b) => b === undefined ? Math.random() * a : a + Math.random() * (b - a), pick = a => a[Math.random() * a.length | 0];
export const damp = (a, b, k, dt) => lerp(a, b, 1 - Math.exp(-k * dt));
export class Spring { constructor(x = 0, k = 90, c = 9) { this.x = this.to = x; this.v = 0; this.k = k; this.c = c; } step(dt) { const n = Math.max(1, Math.ceil(dt / .012)); dt /= n; for (let i = 0; i < n; i++) { this.v += ((this.to - this.x) * this.k - this.v * this.c) * dt; this.x += this.v * dt; } return this.x; } kick(v) { this.v += v; } }
export function canvas(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); draw(g, w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.g = g; return t; }
// The picture: scene with depth, then far-away blur, sun shafts in the dusty air, glow, and a gentle frame.
import { FullScreenQuad } from 'three/addons/postprocessing/Pass.js'; import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
const VS = 'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }', mk = (fs, u) => new FullScreenQuad(new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: fs, uniforms: u, depthTest: false, depthWrite: false }));
export class Post {
  constructor(R, small) {
    this.R = R; const T = (o = {}) => new THREE.WebGLRenderTarget(8, 8, { type: THREE.HalfFloatType, ...o }); this.a = T({ samples: small ? 2 : 4 }); this.a.depthTexture = new THREE.DepthTexture(8, 8, THREE.UnsignedIntType); this.h = T(); this.s = T(); this.b = T(); this.focus = 14; this.blur = 1; this.shaft = 1;
    const D = `uniform sampler2D tD; uniform vec2 uNF; float dist(vec2 p){ float z=texture2D(tD,p).x; return uNF.x*uNF.y/(uNF.y-z*(uNF.y-uNF.x)); } uniform float uF, uB; float coc(float d){ return clamp((abs(d-uF)-uF*.32)/d*1.7,0.,1.)*uB*(d<uF?.55:1.); }`;
    const base = { tD: { value: this.a.depthTexture }, uNF: { value: new THREE.Vector2(.3, 300) }, uF: { value: 14 }, uB: { value: 1 } };
    this.dof = mk(`varying vec2 v; uniform sampler2D tC; uniform vec2 uPx; ${D} void main(){ float d=dist(v), c=coc(d); vec3 s=min(texture2D(tC,v).rgb,vec3(6.)); float w=1.; for(int i=0;i<26;i++){ float f=float(i)+.5, r=sqrt(f/26.), a=f*2.39996; vec2 q=v+vec2(cos(a),sin(a))*r*c*uPx*15.; float dq=dist(q), k=dq>d-1.5?1.:coc(dq); k*=step(r*c*.8,coc(dq)+.12); s+=min(texture2D(tC,q).rgb,vec3(6.))*k; w+=k; } gl_FragColor=vec4(s/w,c); }`, { tC: { value: this.a.texture }, uPx: { value: new THREE.Vector2() }, ...base });
    this.shf = mk(`varying vec2 v; uniform mat4 uIV; uniform vec3 uE; uniform float uTime; ${D} ${SUNMASK} ${NOISE} void main(){ vec4 p=uIV*vec4(v*2.-1.,1.,1.); vec3 r=normalize(p.xyz/p.w-uE); float L=min(dist(v)*1.05,62.), j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))), s=0.; for(int i=0;i<18;i++){ vec3 q=uE+r*L*(float(i)+j)/18.; s+=sunAt(q)*(.55+.9*vn(q.xz*.16+q.y*.21+uTime*.03)); } gl_FragColor=vec4(vec3(s*L/18./62.),1.); }`, { uIV: { value: new THREE.Matrix4() }, uE: { value: new THREE.Vector3() }, uTime: U.uTime, uSunDir: U.uSunDir, uSunK: U.uSunK, ...base });
    this.mix = mk(`varying vec2 v; uniform sampler2D tC,tH,tS; uniform vec2 uPs; uniform float uSh; ${D} void main(){ vec3 a=texture2D(tC,v).rgb; vec4 h=texture2D(tH,v); a=mix(a,h.rgb,smoothstep(.06,.3,h.a)); float s=0.; for(int x=-2;x<=2;x++)for(int y=-2;y<=2;y++) s+=texture2D(tS,v+vec2(x,y)*uPs*1.5).r; a+=vec3(1.,.80,.52)*s/25.*uSh*.9; if(!(a.r+a.g+a.b<1e4)) a=vec3(0.); gl_FragColor=vec4(a,1.); }`, { tC: { value: this.a.texture }, tH: { value: this.h.texture }, tS: { value: this.s.texture }, uPs: { value: new THREE.Vector2() }, uSh: { value: 1 }, ...base });
    this.bloom = new UnrealBloomPass(new THREE.Vector2(256, 256), .26, .6, 1.0);
    this.out = mk(`varying vec2 v; uniform sampler2D tC; uniform float uVig; vec3 aces(vec3 x){ x*=.86; mat3 A=mat3(.59719,.076,.0284,.35458,.90834,.13383,.04823,.01566,.83777), B=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602); x=A*x; x=(x*(x+.0245786)-.000090537)/(x*(.983729*x+.432951)+.238081); return clamp(B*x,0.,1.); }
      void main(){ vec3 c=aces(texture2D(tC,v).rgb*1.42); vec2 q=v-.5; c*=1.-dot(q,q)*uVig; c=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c)); c+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5)-.5)/255.; gl_FragColor=vec4(c,1.); }`, { tC: { value: null }, uVig: { value: .5 } });
  }
  size(w, h) { const H = (x, k) => Math.max(8, x * k | 0); this.a.setSize(w, h); this.b.setSize(w, h); this.h.setSize(H(w, .5), H(h, .5)); this.s.setSize(H(w, .25), H(h, .25)); this.bloom.setSize(w / 2, h / 2); this.dof.material.uniforms.uPx.value.set(1 / 900 / (w / h), 1 / 900); this.mix.material.uniforms.uPs.value.set(4 / w, 4 / h); }
  render(scene, cam) {
    const R = this.R, go = (q, t) => { R.setRenderTarget(t); q.render(R); }; for (const m of [this.dof, this.shf, this.mix]) { const u = m.material.uniforms; u.uNF.value.set(cam.near, cam.far); u.uF.value = this.focus; u.uB.value = this.blur; }
    this.shf.material.uniforms.uIV.value.multiplyMatrices(cam.matrixWorld, cam.projectionMatrixInverse); this.shf.material.uniforms.uE.value.copy(cam.position); this.mix.material.uniforms.uSh.value = this.shaft;
    R.setRenderTarget(this.a); R.render(scene, cam); go(this.dof, this.h); go(this.shf, this.s); go(this.mix, this.b); this.bloom.render(R, null, this.b, 0, false); this.out.material.uniforms.tC.value = this.b.texture; go(this.out, null);
  }
}
