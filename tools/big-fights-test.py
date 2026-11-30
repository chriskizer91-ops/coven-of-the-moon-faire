#!/usr/bin/env python3
"""big-fights-test.py: the big fights, each played to its end on its own zone page, with no screen (the tidy job).

    python3 tools/big-fights-test.py builds/zone-2.html <out folder> [--only stone-road,nodeNight] [--style expert]
                                     [--turbo 60] [--size 1280x720] [--play-size 320x180] [--setting easy]

The big fights are read from the game's own data (window.__fights on the page): the zone's gate and its other big
fights (game/encounters/zone-N.js `gate` and `big`), and its road stones (`things`). Each is started the way the land
starts it (__fights.bigFight, or __fights.thing for a stone), with the coven at that fight's level (a stone: --stone-level,
7 by default, as the lab page has it) and full Life. Then, for each battle of it (the fire has two forms):
  1. at --size (1280x720 by default), the resting shot: the menu waits for the coven's first move, the camera is sent
     to its resting shot (window.__battle.shot('rest'), before any move begins), and every fighter is measured on the screen (window.__battle.boxes(): lowest to highest point, in pixels). A picture.
  2. the coven is handed to the battle's own player (--style, expert by default) and the clock stopped at the first
     close-up of a move (the camera's 'act' beat). A picture of it, and the one acting measured.
  3. the window is small (--play-size) but for those two pictures (with no graphics card a big window takes most of an
     hour a fight; the battle's clock goes by frames drawn), and the battle plays itself to its end, sped up (--turbo). Its end card is left when it comes.
It prints, for each battle: won or lost, at what level, how many turns, the smallest and biggest fighter on the screen,
and the page errors. The last fight's card is answered with --setting (easy: level 20, as the land's check does).
Slow here: a witch's model moves at most 0.05 s of its own motion a call (io_lod.js caps it, which is right on a real
screen), and this browser draws one to four frames a second, so --turbo alone does not speed up her moves. While a
battle plays itself (not while it is measured) the check hands each fighter's model the clock's step in pieces of
0.05 s: the check's own speed-up, the game is not changed. Each battle may run four hours before the check gives up.
It checks only that each fight started, came to an end, and made no page error: who wins is reported, not judged
(the fire with its four helpers is Chris's call, E1). It cannot see motion, measure a frame rate or hear sound.
"""
import json, os, sys, time
from playwright.sync_api import sync_playwright

args = sys.argv[1:]
page_file, out = os.path.abspath(args[0]), os.path.abspath(args[1])
opt = lambda k, d: args[args.index(k) + 1] if k in args else d
ONLY = [x for x in opt('--only', '').split(',') if x]
STYLE, TURBO, SETTING = opt('--style', 'expert'), float(opt('--turbo', '60')), opt('--setting', 'easy')
SIZE = [int(v) for v in opt('--size', '1280x720').split('x')]
PLAY = [int(v) for v in opt('--play-size', '320x180').split('x')]
STONE_LEVEL = int(opt('--stone-level', '7'))
os.makedirs(out, exist_ok=True)
FLAGS = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--enable-webgl']
fails, rows, t0 = [], [], time.time()
def log(s): print('%5.0fs  %s' % (time.time() - t0, s), flush=True)
def check(ok, text):
    print(('  ok    ' if ok else '  FAIL  ') + text, flush=True)
    if not ok: fails.append(text)

# the page's big fights, from its own data: [{ id, kind: 'big' | 'thing', level, forms }]
LIST = """(stoneLevel) => { const F = window.__fights, D = window.COVEN_ENCOUNTERS[F.zone], out = [];
  for (const g of F.bigs) out.push({ id: g.id, kind: 'big', level: g.level, forms: (g.forms || [null]).length, stage: g.stage == null ? null : g.stage });
  for (const t of D.things || []) out.push({ id: t.id, thing: t.thing, kind: 'thing', level: stoneLevel, forms: 1 });
  return { zone: F.zone, list: out }; }"""

# start one big fight; a watcher keeps a record of every battle it brings, reads the coven's words between two forms
# through, and leaves each end card
START = """([f, setting, second]) => { const F = window.__fights, S = window.__story, P = window.__people;
  try { localStorage.setItem('envoi.sharp', '0.5'); localStorage.setItem('mfw.flipbook', '0'); } catch (e) {}
  if (window.CovenLastFight) window.CovenLastFight.preset = setting;
  F.auto = null; F.party.setLevel(f.level);
  if (second) F.party.gates[f.id + '.1'] = true;               // (the fire's second form alone: its first seen through)
  if (S && f.stage != null) { try { S.set({ stage: f.stage }); } catch (e) {} }
  const R = window.__run = { battles: [], done: false, result: null, err: null };
  let lastB = null;
  clearInterval(window.__watch);
  window.__watch = setInterval(() => { const B = window.__battle;
    // (the check's own speed-up, not the game's: a model moves at most 0.05 s of its motion a call, so a sped-up clock's
    // big step is handed to it in pieces of 0.05 s, as many frames would on a real screen)
    if (B && B.F && R.letGo) for (const k in B.F) { const m = B.F[k] && B.F[k].m; if (m && m.animate && !m.__split) { const o = m.animate; m.__split = true;
      m.animate = (p, w, t, dt) => { let left = dt || 0; while (left > 0.05) { o.call(m, p, w, t, 0.05); left -= 0.05; } return o.call(m, p, w, t, left); }; } }
    if (B && B.engine && B !== lastB) { lastB = B; R.battles.push({ turns: 0, over: null, foes: B.engine.foes.map((u) => u.id + ' ' + u.level), heroes: B.engine.heroes.map((u) => u.id + ' ' + u.level) }); }
    const cur = R.battles[R.battles.length - 1];
    if (B && B.engine && cur && B === lastB) { cur.turns = B.engine.turns; cur.over = B.engine.over || cur.over; cur.left = B.engine.foes.map((u) => Math.round(100 * u.hp / u.maxHp)); }
    if (B && B.state === 'over' && !document.getElementById('end').hidden && R.letGo) B.again();
    if ((!B || B.state === 'over') && P && P.say && P.say()) P.talk();
  }, 300);
  window.__battle = null;
  const fin = (r) => { R.done = true; R.result = r ? r.result : null; };
  if (f.kind === 'thing') {
    const began = F.thing(f.thing, () => {});
    if (!began) { R.err = 'the stone would not start a fight'; R.done = true; return R; }
    const k = setInterval(() => { if (!F.busy && R.battles.length) { clearInterval(k); fin(F.last); } }, 400);
  } else {
    const g = F.bigs.find((b) => b.id === f.id);
    F.bigFight(g).then(fin, (e) => { R.err = String(e && e.stack || e); R.done = true; });
  }
  return { started: true }; }"""

# the resting shot: wait (in the small window) for the menu, let the foes rise; then the big window, the camera sent
# straight to its resting shot, measured and pictured
# (the camera frames a shot for the window it is in: the panels at the bottom are so many pixels tall, so a shot framed
# in the small window is framed again, the same kind on the same fighters, once the window is big)
def big(pg, again):
    pg.set_viewport_size({'width': SIZE[0], 'height': SIZE[1]})
    pg.wait_for_timeout(1500); pg.evaluate(again)
    n = pg.evaluate("() => window.__battle.drawn ? window.__battle.drawn.frame : 0")
    try: pg.wait_for_function("(n) => (window.__battle.drawn ? window.__battle.drawn.frame : 0) >= n + 3", arg=n, timeout=120000, polling=300)
    except Exception: pass
    pg.wait_for_timeout(1200)

def rest_shot(pg, name):
    pg.wait_for_function("() => window.__run.done || (window.__battle && window.__battle.state === 'battle' && window.__battle.menuOpen)", timeout=900000, polling=300)
    if pg.evaluate("() => window.__run.done"): return None
    t1 = pg.evaluate("() => { window.__battle.turbo = 4; return window.__battle.t; }")
    pg.wait_for_function("(t) => window.__battle.t >= t + 4.5", arg=t1, timeout=300000, polling=300)
    pg.evaluate("() => { window.__battle.turbo = 0; }")
    big(pg, "() => window.__battle.shot('rest')")
    m = pg.evaluate("() => window.__battle.boxes()")
    pg.screenshot(path=os.path.join(out, name + '-rest.png'))
    return m

# the first close-up of a move: the coven's first command picked (the first one offered, at the first target), the
# battle's own player from then on, the clock stopped at the first close-up ('act'), still in the big window
def close_up(pg, name):
    pg.evaluate("""async (style) => { const B = window.__battle; B.freezeOn(['act']); B.auto = style; B.turbo = 4;
      for (let i = 0; i < 6 && B.menuOpen; i++) { const btn = document.querySelector('#cmd button:not([disabled])'); if (btn) btn.click(); await new Promise((r) => setTimeout(r, 400)); } }""", STYLE)
    try: pg.wait_for_function("() => window.__run.done || !window.__battle || window.__battle.state === 'over' || window.__battle.frozen", timeout=600000, polling=200)
    except Exception as e: print('  (no close-up came: %s)' % str(e).splitlines()[0]); return None
    fz = pg.evaluate("() => window.__battle && window.__battle.frozen")
    if not fz: return None
    # (in the big window all along: a shot set by hand in the middle of a move drops the move's own camera calls, and the
    # move then waits on them, so the close-up is not framed again)
    pg.wait_for_timeout(2500)
    info = pg.evaluate("() => Object.assign({}, window.__battle.beat)")
    m = pg.evaluate("() => window.__battle.boxes()")
    pg.screenshot(path=os.path.join(out, name + '-close.png'))
    return { 'beat': info, 'boxes': m }

def heights(m):
    fs = [f for f in (m or {}).get('fighters', [])]
    return sorted(((f['hpx'], f['key']) for f in fs), key=lambda x: x[0])

with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', headless=True, args=FLAGS)
    ctx = b.new_context(viewport={'width': SIZE[0], 'height': SIZE[1]}); pg = ctx.new_page()
    errors = []
    pg.on('pageerror', lambda e: errors.append('pageerror: ' + str(e)))
    pg.add_init_script("window.addEventListener('coven-fights', (e) => { const d = e.detail; if (d.what === 'first-meeting') { d.wait(); setTimeout(() => d.done(), 1200); } });")
    pg.goto('file://' + page_file + '?test&fights', timeout=900000)
    pg.wait_for_function('(window.__ready && (window.__fights || window.__fightsErr)) || window.__err', timeout=900000)
    pg.evaluate("() => { try { localStorage.setItem('envoi.sharp', '0.5'); localStorage.setItem('mfw.flipbook', '0'); } catch (e) {} }")
    L = pg.evaluate(LIST, STONE_LEVEL); zone = L['zone']
    # (--only theFire-2: the fire's second form alone, its first counted as seen through)
    todo = [(f, False) for f in L['list'] if not ONLY or f['id'] in ONLY] + [(f, True) for f in L['list'] if f['forms'] > 1 and (f['id'] + '-2') in ONLY]
    log('%s: the big fights here: %s; playing %s' % (zone, ', '.join(f['id'] for f in L['list']), ', '.join(f['id'] + ('-2' if s2 else '') for f, s2 in todo)))
    for f, second in todo:
        if second and any(r.get('fight') == f['id'] and r.get('form') == 2 for r in rows):
            log('%s-2: its second form was played already, after the first' % f['id']); continue
        e0 = len(errors); tag = f['id'] + ('-2' if second else '')
        log('%s (level %d)%s' % (tag, f['level'], ' the second form alone' if second else ''))
        pg.set_viewport_size({'width': PLAY[0], 'height': PLAY[1]})
        pg.evaluate(START, [f, SETTING, second])
        seen = 0
        while True:
            name = '%s-%s-form%d' % (zone, f['id'], seen + (2 if second else 1)) if f['forms'] > 1 else '%s-%s' % (zone, f['id'])
            pg.set_viewport_size({'width': PLAY[0], 'height': PLAY[1]})
            m = rest_shot(pg, name)
            if m is None: break
            c = close_up(pg, name)
            hs = heights(m)
            log('  resting shot at %dx%d: %s' % (SIZE[0], SIZE[1], ', '.join('%s %d px' % (k, h) for h, k in hs)))
            if c: log('  close-up: %s acts (%s): %s' % (c['beat'].get('actor'), c['beat'].get('last'), ', '.join('%s %d px' % (k, h) for h, k in heights(c['boxes']))))
            # now let it play itself, small and fast, to its end
            pg.set_viewport_size({'width': PLAY[0], 'height': PLAY[1]})
            pg.evaluate("(t) => { const B = window.__battle; if (B) { B.freezeOn(null); B.auto = '%s'; B.turbo = t; } window.__run.letGo = true; }" % STYLE, TURBO)
            n0 = pg.evaluate("() => window.__run.battles.length")
            # until this battle is over and gone, and either the whole fight is done or the next form's battle is up
            WAIT = """(n) => { const R = window.__run, B = window.__battle;
              if (B && B.engine && B.state === 'battle' && !B.menuOpen && R.letGo) B.turbo = %f;
              return R.done || (R.battles.length > n && B && B.engine && B.state === 'battle'); }""" % TURBO
            t_end = time.time() + 4 * 3600
            while True:
                try: pg.wait_for_function(WAIT, arg=n0, timeout=120000, polling=1000); break
                except Exception:
                    st = pg.evaluate("""() => { const B = window.__battle, R = window.__run; return B ? { state: B.state, menu: B.menuOpen, frozen: B.frozen, t: +B.t.toFixed(1), turns: B.engine ? B.engine.turns : null,
                      acting: B.acting, end: !document.getElementById('end').hidden, msg: (document.getElementById('msg') || {}).textContent, say: !!(window.__people && window.__people.say && window.__people.say()), cardUp: !!(window.CovenLastFight && window.CovenLastFight.shown), battles: R.battles.length,
                      beat: B.beat, fps: B.pace && B.pace.fps ? Math.round(B.pace.fps.n * 1000 / Math.max(1, B.pace.fps.t)) : null,
                      who: Object.keys(B.F).map((k) => { const f = B.F[k]; return k + ':' + (f.m && f.m.action) + '@' + (f.m && f.m.progress != null ? f.m.progress.toFixed(2) : '-') + (f.out ? ' out' : ''); }).join(' ') } : { none: true, battles: R.battles.length }; }""")
                    pg.screenshot(path=os.path.join(out, 'going-%s.png' % f['id']))
                    log('    (still going: %s)' % json.dumps(st)[:400])
                    if time.time() > t_end: raise
            bt = pg.evaluate("(n) => window.__run.battles[n - 1]", n0)
            rows.append({ 'page': os.path.basename(page_file), 'fight': f['id'], 'form': seen + (2 if second else 1), 'level': f['level'], 'battle': bt,
                          'rest': hs, 'close': heights(c['boxes']) if c else None, 'closeBeat': c['beat'] if c else None, 'pics': [name + '-rest.png'] + ([name + '-close.png'] if c else []) })
            log('  ended: %s after %d turns; foes %s; foes left (%% of Life): %s' % (bt['over'], bt['turns'], ', '.join(bt['foes']), bt.get('left')))
            seen += 1
            pg.evaluate("() => { window.__run.letGo = false; }")
            if pg.evaluate("() => window.__run.done"): break
        R = pg.evaluate("() => window.__run")
        errs = errors[e0:]
        rows.append({ 'page': os.path.basename(page_file), 'fight': f['id'], 'summary': True, 'result': R['result'], 'err': R['err'], 'battles': len(R['battles']), 'errors': errs })
        log('  %s: %s (%d battle%s), %d page error%s' % (tag, R['result'], len(R['battles']), '' if len(R['battles']) == 1 else 's', len(errs), '' if len(errs) == 1 else 's'))
        for e in errs[:5]: print('    ' + e[:300])
        check(not R['err'] and len(R['battles']) >= 1, '%s: started and came to its end (%s)' % (tag, R['err'] or R['result']))
        check(not errs, '%s: no page errors (%d)' % (tag, len(errs)))
        pg.wait_for_timeout(1500)
        json.dump(rows, open(os.path.join(out, 'big-fights-%s.json' % zone), 'w'), indent=1)
    b.close()
print('%s: %d good, %d failed' % (os.path.basename(page_file), sum(1 for r in rows if r.get('summary')) * 2 - len(fails), len(fails)))
sys.exit(1 if fails else 0)
