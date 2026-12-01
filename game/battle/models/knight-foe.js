// knight-foe.js (Coven of the Moon Faire, the knight job; made new here): the knight of light, zone 3's big fight, in the
// new Halcyon from Envoi (Chris, November 30: "Yes this is the new model to use for the knight of light: Envoi (the newer
// doll, in the paladin outfit, with a glow)"). Defines makeKnightFoe(opts) only.
// Needs, loaded before it: game/witches/io/io_tex.js, then game/battle/models/doll/ (doll_tex.js, doll.js, doll_light.js,
// hair_bun.js, C8.js, C8_light.js) and game/battle/models/halcyon-paladin.js (all copied in as they are, but doll_tex.js:
// see its "Coven" note).
//
// The battle (game/battle/screen.js) plays the knight as Halcyon (her look's kind is 'halcyon', so her moves run through
// HALCYON_MOVES) and asks her model for motions by name: her moves' `act` (game/encounters/foes.js) and its own (appear,
// hurt, block, burn, stagger, kneel, retreat, die ...). halcyon-paladin.js already plays Halcyon's names with the doll's own
// moves (Io's): her blows are Io's crescent cut, her wide arc Io's sickle, her stance a kneel, her charge and her coming a
// hover. This file adds only what the battle needs that the paladin does not do itself:
//   burn      (a burning blow) is played as `hurt`
//   hurt      the paladin only changes her face, which the light over it hides; here she also rocks back a little, made in
//             code (0.45 s, about 5 degrees and 6 cm), so a blow can be seen to land
//   retreat   the paladin walks on the spot; here she turns her back, walks away (about 2 m) and fades into the dark, and is
//             gone, as the stand-in did ("she stops and walks back north")
//   her feet  the doll sets its own height so its soles stand on the ground; the battle sets every model's height to the
//             ground each frame, so the doll's own is put back
// Nothing here changes a rule or a number of the fight.
//
// opts: { detail: 0.5 to 1 (the doll's own; 1 as Envoi showed her), glow: 0 to 1 (1 as Envoi showed her) }
function makeKnightFoe(opts) {
  'use strict';
  opts = opts || {};
  const THREE = window.THREE;
  const H = makeHalcyonPaladin({ detail: opts.detail, glow: opts.glow });
  const GLOW = H.glow, Y0 = H.root.position.y;             // the doll's own height above the ground (its soles)
  const sm = (x) => { const t = Math.max(0, Math.min(1, x)); return t * t * (3 - 2 * t); };
  H.root.rotation.order = 'YXZ';                            // so rocking back is about her own side-to-side line, whichever way she faces
  // her light model keeps its skin weights as bytes (0 to 255, read as 0 to 1 by the graphics card). three.js r128 reads
  // them back on the page as 0 to 255, so anything that works out where her points are (the battle's boxes(), for the
  // checks) put her up to 400 m tall. The same weights as numbers from 0 to 1: she is drawn exactly as before.
  H.root.traverse((o) => {
    const w = o.isSkinnedMesh && o.geometry && o.geometry.attributes.skinWeight;
    if (!w || !w.normalized || w.coven) return;
    const a = new Float32Array(w.count * 4), s = w.array instanceof Uint8Array ? 255 : w.array instanceof Uint16Array ? 65535 : 1;
    for (let i = 0; i < a.length; i++) a[i] = w.array[i] / s;
    const f = new THREE.Float32BufferAttribute(a, 4); f.coven = true; o.geometry.setAttribute('skinWeight', f);
  });
  // the battle's names that the paladin does not have, as the paladin's own
  const AS = { burn: 'hurt' };
  const RETREAT = { dur: 3.0, turn: 0.6, walk: 1.1, fade: [1.0, 2.8] };   // seconds; walk in metres a second
  const ACTIONS = Object.assign({}, H.ACTIONS);
  ACTIONS.burn = H.ACTIONS.hurt;
  ACTIONS.retreat = Object.freeze({ dur: RETREAT.dur, hits: [], cues: [], hold: false, interrupt: false });
  Object.freeze(ACTIONS);
  // everything of hers that is drawn, to fade her out as she goes (the glow fades with H.glow)
  const mats = [];
  H.root.traverse((o) => { if (o.isMesh && o.material && o.name !== 'halcyonShell') for (const m of [].concat(o.material)) if (mats.indexOf(m) < 0) mats.push(m); });
  const was = mats.map((m) => ({ t: m.transparent, o: m.opacity, d: m.depthWrite }));
  let fadeNow = 1;
  function fade(f) {
    if (Math.abs(f - fadeNow) < 1e-4) return;
    const on = f < 0.999, changed = on !== fadeNow < 0.999; fadeNow = f;
    mats.forEach((m, i) => { m.transparent = on || was[i].t; m.opacity = on ? was[i].o * f : was[i].o; if (changed) m.needsUpdate = true; });
    H.glow = GLOW * f;
  }
  let away = null, rock = 0, gone = false, cur = '';
  function play(name, force) {
    if (gone && name !== 'appear') return false;
    if (name === 'retreat') {
      if (!H.play('retreat', true)) return false;
      away = { t: 0 }; cur = 'retreat'; return true;
    }
    const to = AS[name] || name;
    if (away && to !== 'appear') return false;              // she is going: nothing stops her
    const ok = H.play(to, force);
    if (ok) { cur = name; if (to === 'hurt') rock = 1; }
    if (to === 'appear' && ok) { away = null; gone = false; fade(1); H.root.visible = true; }
    return ok;
  }
  function animate(phase, wb, t, dt) {
    dt = dt > 0 ? dt : 0;
    const R = H.root, P = R.position;
    // where the battle stood her this frame (if it did not set her again, where it stood her last), then her own offsets on it
    if (!(P.x === out.x && P.y === out.y && P.z === out.z && R.rotation.y === out.yaw)) { base.x = P.x; base.y = P.y; base.z = P.z; base.yaw = R.rotation.y; }
    P.set(base.x, base.y + Y0, base.z); R.rotation.y = base.yaw;
    R.rotation.x = 0;
    if (away) {
      away.t += dt;
      const a = away.t, turn = sm(a / RETREAT.turn), yaw = R.rotation.y + Math.PI * turn;
      const d = RETREAT.walk * Math.max(0, a - RETREAT.turn * 0.6);
      R.rotation.y = yaw; R.position.x += Math.sin(yaw) * d; R.position.z += Math.cos(yaw) * d;
      fade(1 - sm((a - RETREAT.fade[0]) / (RETREAT.fade[1] - RETREAT.fade[0])));
      if (a >= RETREAT.dur) { away = null; gone = true; cur = ''; R.visible = false; }
      wb = 1;                                               // her legs walk while she goes
    }
    if (rock > 0) {
      rock = Math.max(0, rock - dt / 0.45);
      const k = Math.sin(Math.PI * (1 - rock)) * (rock > 0 ? 1 : 0);
      R.rotation.x = -0.09 * k;
      R.position.x -= Math.sin(R.rotation.y) * 0.06 * k; R.position.z -= Math.cos(R.rotation.y) * 0.06 * k;
    }
    H.animate(phase, wb, t, dt);
    if (gone) { R.visible = false; if (H.fx) H.fx.visible = false; }
    out.x = P.x; out.y = P.y; out.z = P.z; out.yaw = R.rotation.y;
  }
  const base = { x: 0, y: 0, z: 0, yaw: 0 }, out = { x: NaN, y: NaN, z: NaN, yaw: NaN };
  return {
    root: H.root, fx: H.fx, animate, play, ACTIONS, model: H.model, paladin: true,
    anchor: (name, out) => H.anchor(name, out),
    reset() { away = null; rock = 0; gone = false; cur = ''; fade(1); H.root.visible = true; H.root.rotation.x = 0; H.reset(); },
    guard(on) { H.guard(on); },
    get busy() { return !!away || H.busy; },
    get action() { return away ? 'retreat' : H.action ? (AS[cur] === H.action ? cur : H.action) : ''; },
    get progress() { return away ? Math.min(1, away.t / RETREAT.dur) : H.progress; },
    get gone() { return gone; },
    get state() { return H.state; }, set state(v) { if (v) Object.assign(H.state, v); },
    get dash() { return 0; }, get lift() { return 0; },
    get glow() { return H.glow; }, set glow(v) { H.glow = v; },
    ready: H.ready,
    stats: { triangles: Math.round(H.triangles || 50000) },
  };
}
