// BULLETIN — Movie Updates look (AGENT.md 6.6): the film's still edge to edge, big numbers, bold type,
// no small floating card. Often music-only: numbers and stills tell the story. Teal series colour, yellow numbers.
import { W, H, clamp, lerp, prog, ep, E, rng, cue, beatPulse, nearestBeat, shake, fill, grad, radial, cover, framed, rrect,
  txt, setFont, fitSize, slam, wordsIn, pill, dust, tint, sweep, ring, streak, flash, vignette, grain, rgba, filtered } from '../_shared/runtime.js';
import { endCard, chipsRow, subtitles, soundOn } from '../_shared/motion.js';

const TEAL = '#78E0D0', YEL = '#F8C028', NAVY = '#0A0F18';
const SUB_Y = 1415;                                   // subtitles' own band when the reel has a voice

// OUR OWN BACKDROP (plan "backdrop": "ours", Harish 1 Dec 2026, Instagram's original-content rule): every screen is
// drawn by us; the film's still appears only as a small framed piece of evidence for a few seconds, never edge to edge,
// and the end card has no poster.
const ours = env => env.plan.backdrop === 'ours';
function ownBg(env, ctx, lt, o = {}) {
  fill(ctx, NAVY);
  radial(ctx, W * .18, H * .22, 950, [[0, 'rgba(120,224,208,.20)'], [1, 'rgba(10,15,24,0)']]);
  radial(ctx, W * .9, H * .74, 900, [[0, 'rgba(248,192,40,.11)'], [1, 'rgba(10,15,24,0)']]);
  ctx.save(); ctx.fillStyle = 'rgba(120,224,208,.09)';
  const off = (lt * 5) % 64;                       // slow drift: a calm backdrop (Harish, 1 Dec: fewer things moving)
  for (let y = -64; y < H + 64; y += 64) for (let x = 32; x < W; x += 64) ctx.fillRect(x, y + off, 4, 4);
  ctx.restore();
  if (o.word) {
    const size = fitSize(env, ctx, o.word, 'Anton', 400, W * 1.1, o.wordSize || 560, 200);
    ctx.save(); ctx.translate(W / 2 + Math.sin(lt * .4) * 18, o.wordY ?? 1250); ctx.rotate(-.06);
    txt(ctx, o.word, 0, 0, { size, family: 'Anton', weight: 400, color: rgba(TEAL, .075 * ep(lt, 0, .6)) });
    ctx.restore();
  }
  dust(env, ctx, lt + 3, { n: 8, color: TEAL, alpha: .14, min: 2, max: 5, seed: 7 });
}
// the film's still as a small framed tile, in for a moment and then away (o.show seconds, at most 3)
function evidence(env, ctx, img, lt, o = {}) {
  if (!img) return;
  const show = Math.min(3, o.show ?? 2.4);
  if (lt > show) return;
  const inn = ep(lt, .08, .45, E.outBack), out = o.stay ? 0 : ep(lt, show - .4, show, E.inCubic);
  const w = o.w ?? 340, h = o.h ?? 210, x = (o.x ?? 780) + out * 520, y = o.y ?? 520;
  framed(ctx, img, x, y, w, h, { rot: (o.rot ?? .05) + Math.sin(lt * .7) * .01, zoom: 1.1, fx: o.fx ?? .5, fy: o.fy ?? .4, edge: rgba(TEAL, .85), scale: Math.max(.01, inn) });
  if (o.label) pill(ctx, o.label, x, y + h / 2 + 34, lt - .3 - out * 9, { size: 24, bg: 'rgba(10,15,24,.85)', color: '#fff', border: rgba(TEAL, .6), ls: .1 });
}

// edge-to-edge still with a moving colour wash and diagonal light bands
function fullStill(env, ctx, img, lt, o = {}) {
  fill(ctx, NAVY);
  cover(ctx, img, 0, 0, W, H, { zoom: (o.zoom || 1.08) + .07 * ep(lt, 0, o.dur || 5, E.linear), fx: o.fx ?? .5, fy: o.fy ?? .5, px: Math.sin(lt * .5) * .01 });
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = o.wash || 'rgba(20,60,72,.55)'; ctx.fillRect(0, 0, W, H); ctx.restore();
  grad(ctx, 0, 0, 0, H, [[0, 'rgba(10,15,24,.85)'], [.28, 'rgba(10,15,24,0)'], [.55, 'rgba(10,15,24,.15)'], [1, 'rgba(10,15,24,.96)']]);
  bands(ctx, lt);
}
function bands(ctx, lt) {
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.rotate(-.5);
  for (let k = 0; k < 5; k++) {
    const x = ((k * 520 + lt * 160) % 2600) - 900;
    ctx.fillStyle = `rgba(120,224,208,${.035 + .02 * (k % 2)})`; ctx.fillRect(x, -400, 70 + 40 * (k % 3), 3200);
  }
  ctx.restore();
}
// still on the top part, a slanted edge, a solid panel below for big type
function splitStill(env, ctx, img, lt, o = {}) {
  fill(ctx, NAVY);
  radial(ctx, W / 2, H * .82, 900, [[0, 'rgba(120,224,208,.14)'], [1, 'rgba(10,15,24,0)']]);
  const edge = o.edge ?? 1060, slant = 120, rise = (1 - ep(lt, 0, .55, E.outCubic)) * 260;
  ctx.save(); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(W, 0); ctx.lineTo(W, edge - slant + rise); ctx.lineTo(0, edge + slant + rise); ctx.closePath(); ctx.clip();
  cover(ctx, img, 0, 0, W, edge + slant + 40, { zoom: 1.06 + .08 * ep(lt, 0, o.dur || 5, E.linear), fx: o.fx ?? .5, fy: o.fy ?? .45, px: Math.sin(lt * .6) * .012 });
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgba(30,70,80,.35)'; ctx.fillRect(0, 0, W, H); ctx.restore();
  grad(ctx, 0, 0, 0, 520, [[0, 'rgba(10,15,24,.85)'], [1, 'rgba(10,15,24,0)']], [0, 0, W, 520]);
  ctx.restore();
  ctx.save(); ctx.strokeStyle = TEAL; ctx.lineWidth = 8; ctx.shadowColor = TEAL; ctx.shadowBlur = 25;
  ctx.beginPath(); ctx.moveTo(0, edge + slant + rise); ctx.lineTo(W, edge - slant + rise); ctx.stroke(); ctx.restore();
  bands(ctx, lt);
  dust(env, ctx, lt + 3, { n: 26, color: TEAL, alpha: .25, min: 2, max: 6, seed: 4 });
}
// the ₹ sign only for money (Harish, 19 and 29 Nov): a money unit (crore, lakh, thousand, million) or money: true
const MONEY_UNIT = /^\s*(CR|CRORE|CRORES|L|LAKH|LAKHS|K|M|MN|B|BN)\b\+?/i;
const isMoneyUnit = (unit, money) => money ?? MONEY_UNIT.test(unit);
const amount = (v, unit, money) => (isMoneyUnit(unit, money) ? '₹' : '') + v + unit;
function money(ctx, value, lt, d, x, y, o = {}) {
  const p = E.outExpo(prog(lt, 0, d)), v = value * p, dec = o.decimals || 0;
  const num = v.toFixed(dec), big = o.size || 300;
  // the ₹ sign only for money (Harish, 19 Nov: a date showed "₹20 NOV"): crore, lakh, thousand, million, or money: true
  const unit = o.unit ?? ' CR', isMoney = o.money ?? /^\s*(CR|CRORE|CRORES|L|LAKH|LAKHS|K|M|MN|B|BN)\b\+?/i.test(unit);
  const parts = [...(isMoney ? [['₹', big * .62, YEL]] : []), [num, big, o.color || '#fff'], [unit, big * .42, YEL]];
  let total = 0; const ws = parts.map(([s, z]) => { setFont(ctx, z, 'Anton', 400, 0); const w = ctx.measureText(s).width; total += w; return w; });
  let cx = x - total / 2;
  parts.forEach(([s, z, c], k) => { txt(ctx, s, cx + ws[k] / 2, y, { size: z, family: 'Anton', weight: 400, color: c, glow: k === 1 ? rgba(YEL, .35 + .3 * (lt > d ? 1 : 0)) : null, glowBlur: 50 }); cx += ws[k]; });
  return p;
}

const KINDS = {
  title(env, s, i, T) {
    const img = env.img[s.image], hit = s.slam_at ?? .1;
    return (ctx, lt, t) => {
      const [sx, sy] = shake(lt, [hit, hit + .35], 12);
      ctx.save(); ctx.translate(sx, sy);
      if (ours(env) && s.vs) {
        // VERSUS opener (Harish, 1 Dec): the two films' stills as cards on each side, squaring up, a huge VS in the middle
        ownBg(env, ctx, lt, {});                                           // no faint word: the VS leaves with the faces
        const show = Math.min(3, s.still_s ?? 3), cy = s.vs_y ?? 760, out = 1 - ep(lt, show - .3, show);
        ctx.save(); ctx.globalAlpha = Math.max(0, out);                    // faces and VS go together (Harish, 1 Dec)
        if (out > 0) [['left', -1], ['right', 1]].forEach(([k, dir], m) => {
          const c = s.vs[k] || {}, im = env.img[c.image];
          if (!im) return;
          const ent = ep(lt, .05 + m * .08, .5 + m * .08, E.outBack), lunge = Math.pow(Math.max(0, Math.sin(lt * 4 + m * Math.PI)), 3) * 50;
          const x = W / 2 + dir * (290 - lunge) + dir * (1 - ent) * 600, y = cy + Math.sin(lt * 5 + m * 2) * 16;
          framed(ctx, im, x, y, 360, 500, { rot: dir * (.07 - .03 * Math.sin(lt * 4 + m * Math.PI)), zoom: c.zoom ?? 1.15, fx: c.fx ?? .5, fy: c.fy ?? .35, edge: c.color || (m ? YEL : TEAL), edgeW: 8, r: 30 });
          pill(ctx, c.name || '', x, y + 300, lt - .35 - m * .1, { size: 32, bg: c.color || (m ? YEL : TEAL), color: NAVY, ls: .08 });
        });
        const hitT = .45, vsz = s.vs_size || 320;
        if (out > 0) ring(ctx, W / 2, cy, lt - hitT, { color: YEL, r1: 700, w: 18 });
        if (out > 0) slam(ctx, 'VS', W / 2, cy + vsz * .35, lt - hitT, { size: vsz, family: 'Anton', weight: 400, color: YEL, glow: rgba(YEL, .7), glowBlur: 60, from: 3 });
        ctx.restore();
        flash(ctx, lt, hitT, { alpha: .35, color: '#F8C028' });
      } else if (ours(env)) {
        ownBg(env, ctx, lt, { word: s.bg_word, wordY: s.bg_word_y });
        evidence(env, ctx, img, lt, { x: s.still_x ?? 540, y: s.still_y ?? 610, w: 480, h: 290, rot: -.03, fx: s.fx, fy: s.fy, show: s.still_s ?? 3, label: s.still_label, stay: (T.end - T.start) <= 3.05 });
      } else if (s.band) {
        const bg = env.memo('blur:' + s.image, () => filtered(img, 'blur(16px) brightness(.55) saturate(1.2)', .5));
        fill(ctx, NAVY); cover(ctx, bg, 0, 0, W, H, { zoom: 1.3 + .05 * Math.sin(lt * .5), fx: s.fx });
        const ent = ep(lt, 0, .5, E.outCubic);
        cover(ctx, img, 0, s.band[0] + (1 - ent) * 80, W, s.band[1], { zoom: 1.04 + .06 * ep(lt, 0, T.end - T.start, E.linear), fx: s.fx ?? .5, fy: s.fy ?? .5 });
        grad(ctx, 0, s.band[0], 0, s.band[0] + 200, [[0, 'rgba(10,15,24,.9)'], [1, 'rgba(10,15,24,0)']], [0, s.band[0], W, 200]);
        grad(ctx, 0, s.band[0] + s.band[1] - 260, 0, s.band[0] + s.band[1], [[0, 'rgba(10,15,24,0)'], [1, 'rgba(10,15,24,1)']], [0, s.band[0] + s.band[1] - 260, W, 262]);
        grad(ctx, 0, s.band[0] + s.band[1], 0, H, [[0, 'rgba(10,15,24,1)'], [1, 'rgba(10,15,24,.92)']], [0, s.band[0] + s.band[1] - 1, W, H]);
        bands(ctx, lt);
      } else fullStill(env, ctx, img, lt, { fx: s.fx, fy: s.fy, zoom: 1.12, dur: T.end - T.start });
      flash(ctx, lt, hit, { alpha: .45 });
      s.lines.forEach((ln, k) => {
        const size = fitSize(env, ctx, ln.text, 'Anton', 400, 980, ln.size, 80);
        slam(ctx, ln.text, W / 2, ln.y, lt - hit - k * .35, { size, family: 'Anton', weight: 400, color: ln.color || '#fff', glow: ln.glow, glowBlur: 45, from: 2.3 });
      });
      ring(ctx, W / 2, s.lines[0].y - 90, lt - hit, { color: TEAL, r1: 800, w: 16 });
      streak(ctx, W / 2, s.lines[s.lines.length - 1].y + 30, lt - hit - .4, { color: 'rgba(120,224,208,1)', len: 1000 });
      sweep(ctx, lt, .9, 1.1, { alpha: .2 });
      ctx.restore();
    };
  },
  number(env, s, i, T) {
    const img = env.img[s.image];
    const land = nearestBeat(env, T.start + (s.land ?? 1.6)) - T.start;
    return (ctx, lt, t) => {
      const [sx, sy] = shake(lt, [land], 14);
      ctx.save(); ctx.translate(sx, sy);
      const own = ours(env), ky = own ? 700 : 1065, ny = own ? 990 : 1400;
      if (own) { ownBg(env, ctx, lt, { word: s.bg_word, wordY: 1180 }); evidence(env, ctx, img, lt, { y: 470, fx: s.fx, fy: s.fy, show: s.still_s, label: s.still_label }); }
      else splitStill(env, ctx, img, lt, { fx: s.fx, fy: s.fy, dur: T.end - T.start, edge: 980 });
      pill(ctx, s.kicker, W / 2, ky, lt - .2, { size: 38, bg: TEAL, color: NAVY, ls: .1 });
      const bp = 1 + beatPulse(env, t, 6) * .03 * (lt > land ? 1 : 0);
      ctx.save(); ctx.translate(W / 2, ny); ctx.scale(bp, bp);
      money(ctx, s.value, lt - .3, land - .3, 0, 0, { size: 300, unit: s.unit, money: s.money });
      ctx.restore();
      ring(ctx, W / 2, ny - 100, lt - land, { color: YEL, r1: 820, w: 18 });
      flash(ctx, lt, land, { alpha: .3, color: '#F8C028' });
      sweep(ctx, lt, land + .1, .9, { alpha: .28, width: 200 });
      if (s.tag) chipsRow(ctx, s.tag, W / 2, own ? 1110 : 1500, lt - land - .25, { size: 30, bg: 'rgba(255,255,255,.12)', color: '#fff', border: 'rgba(255,255,255,.35)', stagger: .12 });
      ctx.restore();
    };
  },
  bars(env, s, i, T) {
    const img = env.img[s.image], max = Math.max(...s.items.map(b => b.value));
    return (ctx, lt, t) => {
      const own = ours(env), y0 = own ? 820 : 1150, gap = own ? 140 : 190;
      if (own) { ownBg(env, ctx, lt, { word: s.bg_word, wordY: 1500 }); evidence(env, ctx, img, lt, { y: 470, w: 300, h: 190, fx: s.fx, fy: s.fy, show: s.still_s, label: s.still_label }); }
      else splitStill(env, ctx, img, lt, { fx: s.fx, fy: s.fy, dur: T.end - T.start, edge: 860 });
      pill(ctx, s.kicker, W / 2, own ? 660 : 1010, lt - .15, { size: 38, bg: TEAL, color: NAVY, ls: .1 });
      s.items.forEach((b, k) => {
        const y = y0 + k * gap, st = .35 + k * .35, p = E.outExpo(prog(lt, st, st + 1.2)), w = 860 * b.value / max * p;
        if (lt < st) return;
        txt(ctx, b.label, 110, y - 26, { size: 40, weight: 900, ls: .12, color: rgba('#ffffff', clamp((lt - st) * 4)), align: 'left' });
        rrect(ctx, 110, y, 860, 70, 35); ctx.fillStyle = 'rgba(255,255,255,.08)'; ctx.fill();
        ctx.save(); ctx.shadowColor = b.color || YEL; ctx.shadowBlur = 30 + 20 * beatPulse(env, t);
        rrect(ctx, 110, y, Math.max(70, w), 70, 35); ctx.fillStyle = b.color || YEL; ctx.fill(); ctx.restore();
        txt(ctx, amount((b.value * p).toFixed(b.decimals || 0), b.unit ?? s.unit ?? ' CR', b.money ?? s.money), 110 + Math.max(70, w) - 24, y + 52, { size: 46, family: 'Anton', weight: 400, color: NAVY, align: 'right' });
        sweep(ctx, lt, st + 1.1, .7, { alpha: .18, width: 120 });
      });
      if (s.note) txt(ctx, s.note, W / 2, own ? 728 : 1520, { size: 28, weight: 700, color: rgba('#ffffff', .6 * ep(lt, 1.6, 2.2)) });
    };
  },
  ladder(env, s, i, T) {
    const img = env.img[s.image];
    const stops = s.stops.map(st => ({ ...st, t: nearestBeat(env, T.start + st.at) - T.start }));
    return (ctx, lt, t) => {
      fill(ctx, NAVY);
      radial(ctx, W * .3, H * .6, 1000, [[0, 'rgba(120,224,208,.16)'], [1, 'rgba(10,15,24,0)']]);
      bands(ctx, lt);
      const ent = ep(lt, 0, .6, E.outBack);
      framed(ctx, img, 760 + (1 - ent) * 400, 760, 560, 760, { rot: .05 + Math.sin(lt * .7) * .012, zoom: 1.1 + .08 * ep(lt, 0, 5, E.linear), fx: s.fx ?? .5, fy: s.fy ?? .4, edge: rgba(TEAL, .7) });
      wordsIn(ctx, s.heading, 70, 420, lt - .1, { size: 76, family: 'Anton', weight: 400, color: '#fff', align: 'left', stagger: .08 });
      const x = 290, y0 = 1460, y1 = 560, top = s.max;
      ctx.strokeStyle = 'rgba(255,255,255,.25)'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(x, y0); ctx.lineTo(x, y0 - (y0 - y1) * ep(lt, .1, .7)); ctx.stroke();
      for (let v = s.step; v <= top; v += s.step) {
        const y = y0 - (y0 - y1) * v / top; const hitStop = stops.find(st => st.value === v), lit = hitStop && lt >= hitStop.t;
        ctx.fillStyle = lit ? YEL : 'rgba(255,255,255,.3)'; ctx.fillRect(x - 60, y - 4, 120, 8);
        txt(ctx, amount(v, s.unit ?? ' CR', s.money), x - 80, y + 14, { size: 40, family: 'Anton', weight: 400, color: lit ? YEL : 'rgba(255,255,255,.45)', align: 'right' });
        if (hitStop) {
          ring(ctx, x, y, lt - hitStop.t, { color: YEL, r0: 30, r1: 260, w: 10 });
          pill(ctx, hitStop.label, x + 210, y, lt - hitStop.t - .05, { size: 34, bg: YEL, color: NAVY });
        }
      }
      let v = 0;
      for (let k = 0; k < stops.length; k++) { const st0 = k ? stops[k - 1].t : .35, from = k ? stops[k - 1].value : 0; if (lt >= st0) v = lerp(from, stops[k].value, E.inOutCubic(prog(lt, st0, stops[k].t))); }
      const ty = y0 - (y0 - y1) * v / top;
      ctx.save(); ctx.shadowColor = YEL; ctx.shadowBlur = 40 + 30 * beatPulse(env, t);
      ctx.beginPath(); ctx.arc(x, ty, 34, 0, 7); ctx.fillStyle = YEL; ctx.fill(); ctx.restore();
      if (isMoneyUnit(s.unit ?? ' CR', s.money)) txt(ctx, '₹', x, ty + 15, { size: 42, family: 'Anton', weight: 400, color: NAVY });
      if (s.footer) wordsIn(ctx, s.footer, W / 2, 1520, lt - (stops[stops.length - 1].t + .5), { size: 44, weight: 900, color: '#fff', stagger: .06 });
    };
  },
  // MATCH (Harish, 1 Dec: a playful scene that makes a comparison a game): two cartoon players on a court drawn by us, a
  // rally per round, and a broadcast scoreboard that lights the winner of each round. Names only, never real faces.
  match(env, s, i, T) {
    const L = s.left || {}, R = s.right || {}, rounds = s.rounds || [], n = Math.max(1, rounds.length);
    const lc = L.color || TEAL, rc = R.color || YEL, t0 = .7, tail = 1.8, per = Math.max(2.2, ((T.end - T.start) - t0 - tail) / n);
    // reading pace (Harish, 1 Dec): each round = a short rally (first 45%), then the ball rests and the numbers hold
    const fy = 975, ny = 1470, fw = 560, nw = 980;                     // court: far and near baselines
    const at = (u, v) => [W / 2 + (u - .5) * lerp(fw, nw, v), lerp(fy, ny, v)];   // u across 0-1, v far 0 → near 1
    function player(ctx, x, y, sc, col, name, swing, lt) {
      ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc);
      ctx.fillStyle = 'rgba(0,0,0,.35)'; ctx.beginPath(); ctx.ellipse(0, 0, 70, 18, 0, 0, 7); ctx.fill();
      const bob = Math.sin(lt * 4) * 3;
      ctx.fillStyle = col; rrect(ctx, -26, -170 + bob, 52, 120, 26); ctx.fill();                  // body
      ctx.strokeStyle = col; ctx.lineWidth = 14; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(-14, -60 + bob); ctx.lineTo(-24, 0); ctx.moveTo(14, -60 + bob); ctx.lineTo(24, 0); ctx.stroke();  // legs
      ctx.save(); ctx.translate(22, -140 + bob); ctx.rotate(-1.1 + swing * 2.2);                      // arm + racket
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -70); ctx.stroke();
      ctx.strokeStyle = '#fff'; ctx.lineWidth = 6; ctx.beginPath(); ctx.ellipse(0, -112, 26, 36, 0, 0, 7); ctx.stroke(); ctx.restore();
      ctx.fillStyle = '#F2D2B6'; ctx.beginPath(); ctx.arc(0, -205 + bob, 34, 0, 7); ctx.fill();      // head
      ctx.fillStyle = col; ctx.beginPath(); ctx.arc(0, -214 + bob, 35, Math.PI, 0); ctx.fill();       // cap
      ctx.restore();
      pill(ctx, name, x, y - 280 * sc, lt - .1, { size: Math.round(34 * Math.max(.8, sc)), bg: col, color: NAVY, ls: .08 });
    }
    return (ctx, lt, t) => {
      ownBg(env, ctx, lt, { word: s.bg_word || 'VS', wordY: 1250 });
      // the court
      const c = [at(0, 0), at(1, 0), at(1, 1), at(0, 1)], ent = ep(lt, 0, .5, E.outCubic);
      ctx.save(); ctx.globalAlpha = ent;
      ctx.beginPath(); c.forEach(([x, y], k) => k ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.closePath();
      ctx.fillStyle = 'rgba(32,120,110,.55)'; ctx.fill(); ctx.strokeStyle = 'rgba(255,255,255,.85)'; ctx.lineWidth = 5; ctx.stroke();
      ctx.beginPath(); for (const v of [.5]) { const [a1, b1] = at(0, v), [a2, b2] = at(1, v); ctx.moveTo(a1, b1); ctx.lineTo(a2, b2); }
      const [m1, m2] = [at(.5, .22), at(.5, .78)]; ctx.moveTo(m1[0], m1[1]); ctx.lineTo(m2[0], m2[1]); ctx.stroke();
      const [nl, ny2] = at(-.04, .5), [nr] = at(1.04, .5);                 // the net
      ctx.fillStyle = 'rgba(255,255,255,.18)'; ctx.fillRect(nl, ny2 - 46, nr - nl, 46); ctx.fillStyle = '#fff'; ctx.fillRect(nl, ny2 - 50, nr - nl, 6);
      ctx.restore();
      // the rally: round k, hits go near → far → near ..., the last shot passes the loser
      const k = Math.min(n - 1, Math.max(0, Math.floor((lt - t0) / per))), rl = lt - t0 - k * per, r = rounds[k] || {};
      const shots = 2, sd = per * .45 / shots, j = Math.min(shots, Math.floor(Math.max(0, rl) / sd)), q = clamp((rl - j * sd) / sd);
      const leftWins = (r.win || 'left') === 'left';
      const u0 = j % 2 ? .62 : .38, u1 = j % 2 ? .38 : .62;
      let v0 = j % 2 ? .06 : .94, v1 = j % 2 ? .94 : .06;
      if (j >= shots - 1) v1 = leftWins ? -.25 : 1.25;                    // the winning shot flies past the other player
      const v = lerp(v0, v1, q), u = lerp(u0, u1, q), hgt = Math.sin(Math.PI * q) * 170 * lerp(.7, 1.1, v);
      const near = at(.42, .96), far = at(.58, .04);
      const sw = side => { const hitT = side === 'near' ? (j % 2 === 0) : (j % 2 === 1); return hitT ? E.outCubic(clamp(q * 4)) : 0; };
      player(ctx, far[0], far[1], .72, rc, R.name || 'B', sw('far'), lt);
      if (lt > t0 && rl >= 0 && j < shots) {                          // the ball rests once the point is won
        const [bx, by] = at(u, clamp(v, -.3, 1.3));
        ctx.fillStyle = 'rgba(0,0,0,.35)'; ctx.beginPath(); ctx.ellipse(bx, by, 16, 6, 0, 0, 7); ctx.fill();
        ctx.save(); ctx.shadowColor = '#E8FF60'; ctx.shadowBlur = 30; ctx.fillStyle = '#E8FF60'; ctx.beginPath(); ctx.arc(bx, by - hgt, 16 * lerp(.75, 1.15, v), 0, 7); ctx.fill(); ctx.restore();
      }
      player(ctx, near[0], near[1], 1.05, lc, L.name || 'A', sw('near'), lt);
      // the scoreboard: kept big and simple so it reads at a glance (rule: legible first)
      // one running tally (NAME  2 – 1  NAME) and, under it, only the round being played
      if (s.heading) wordsIn(ctx, s.heading, W / 2, 365, lt - .05, { size: fitSize(env, ctx, s.heading, 'Anton', 400, 940, 66, 48), family: 'Anton', weight: 400, color: '#fff', stagger: .07 });
      const doneAt = m => t0 + m * per + per * .45;
      let sl = 0, sr = 0; rounds.forEach((ro, m) => { if (lt >= doneAt(m)) ((ro.win || 'left') === 'left' ? sl++ : sr++); });
      const bx0 = 50, bw = 980, by0 = 390, bh = 220;
      ctx.save(); ctx.globalAlpha = ep(lt, .15, .5);
      rrect(ctx, bx0, by0, bw, bh, 28); ctx.fillStyle = 'rgba(6,10,16,.92)'; ctx.fill(); ctx.strokeStyle = rgba(TEAL, .8); ctx.lineWidth = 5; ctx.stroke();
      const nameSize = (nm) => fitSize(env, ctx, nm, 'Inter', 900, 300, 46, 30);
      txt(ctx, L.name || 'A', bx0 + 170, by0 + 62, { size: nameSize(L.name || 'A'), weight: 900, color: lc, ls: .04 });
      txt(ctx, R.name || 'B', bx0 + bw - 170, by0 + 62, { size: nameSize(R.name || 'B'), weight: 900, color: rc, ls: .04 });
      const lastDone = rounds.reduce((k, ro, m) => lt >= doneAt(m) ? m : k, -1), pop = lastDone < 0 ? 1 : 1 + .3 * Math.exp(-(lt - doneAt(lastDone)) * 8);
      [[sl, bx0 + 170, lc], [sr, bx0 + bw - 170, rc]].forEach(([v, x, col]) => { ctx.save(); ctx.translate(x, by0 + 196); ctx.scale(pop, pop); txt(ctx, String(v), 0, 0, { size: 112, family: 'Anton', weight: 400, color: col }); ctx.restore(); });
      txt(ctx, '–', W / 2, by0 + 180, { size: 110, family: 'Anton', weight: 400, color: 'rgba(255,255,255,.7)' });
      ctx.restore();
      // the round being played: label, then its two numbers, the winner's in colour
      const cur = rounds[k];
      if (cur && lt > t0) {
        const cy = by0 + bh + 14, lw = (cur.win || 'left') === 'left', shown = lt >= doneAt(k);
        ctx.save(); ctx.globalAlpha = ep(rl, 0, .25);
        rrect(ctx, bx0 + 90, cy, bw - 180, 134, 24); ctx.fillStyle = 'rgba(6,10,16,.85)'; ctx.fill();
        txt(ctx, cur.label || `ROUND ${k + 1}`, W / 2, cy + 50, { size: fitSize(env, ctx, cur.label || 'ROUND', 'Inter', 900, 760, 46, 30), weight: 900, color: '#fff', ls: .06 });
        if (shown) {
          txt(ctx, String(cur.left ?? ''), W / 2 - 210, cy + 116, { size: fitSize(env, ctx, String(cur.left ?? ''), 'Anton', 400, 300, 62, 40), family: 'Anton', weight: 400, color: lw ? lc : 'rgba(255,255,255,.5)' });
          txt(ctx, 'vs', W / 2, cy + 110, { size: 40, weight: 800, color: 'rgba(255,255,255,.6)' });
          txt(ctx, String(cur.right ?? ''), W / 2 + 210, cy + 116, { size: fitSize(env, ctx, String(cur.right ?? ''), 'Anton', 400, 300, 62, 40), family: 'Anton', weight: 400, color: !lw ? rc : 'rgba(255,255,255,.5)' });
        }
        ctx.restore();
      }
      if (s.result && lt > t0 + n * per) slam(ctx, s.result, W / 2, 1560, lt - (t0 + n * per), { size: fitSize(env, ctx, s.result, 'Anton', 400, 900, 96, 50), family: 'Anton', weight: 400, color: YEL, glow: rgba(YEL, .5), glowBlur: 40, from: 2 });
    };
  },
  end(env, s, i, T) {
    const own = ours(env), bg = own ? null : env.memo('blur:' + s.bg, () => filtered(env.img[s.bg], 'blur(12px) brightness(.5)', .5));
    const voiced = env.plan.voice && env.plan.voice.on && env.plan.subtitles !== false;
    return (ctx, lt, t) => {
      if (own) ownBg(env, ctx, lt, { word: s.bg_word, wordY: 1000 });
      else {
        fill(ctx, NAVY); cover(ctx, bg, 0, 0, W, H, { zoom: 1.2 + .05 * Math.sin(lt * .6) });
        grad(ctx, 0, 0, 0, H, [[0, 'rgba(10,15,24,.85)'], [.5, 'rgba(10,15,24,.45)'], [1, 'rgba(10,15,24,.92)']]);
        bands(ctx, lt);
      }
      endCard(env, ctx, lt, t, { echo: s.echo, question: s.question, cta: s.cta, sub: voiced ? null : s.sub, accent: TEAL });
    };
  },
};

export async function build(env, plan, tl) {
  const screens = plan.screens.map((s, i) => {
    const T = tl.screens[i];
    return { start: T.start, end: T.end, tin: s.in ? { type: s.in, d: s.in_d || .34 } : null, draw: KINDS[s.kind](env, s, i, T) };
  });
  const lastStart = tl.screens[tl.screens.length - 1].start;
  return {
    screens,
    overlay: (ctx, t) => {
      if (t < lastStart && plan.dateline) pill(ctx, plan.dateline, W / 2, 300, t - .05, { size: 30, bg: 'rgba(10,15,24,.7)', color: TEAL, border: rgba(TEAL, .6), ls: .14 });
      if (plan.voice && plan.voice.on) {
        soundOn(ctx, t, W / 2, 390, { until: Math.min(2.8, tl.screens[0].end), accent: TEAL });
        if (plan.subtitles !== false) subtitles(env, ctx, t, { cx: W / 2, y: SUB_Y, maxW: 840, accent: YEL });
      }
    },
    post: (ctx) => { vignette(env, ctx, .6); grain(env, ctx, .07); },
  };
}
