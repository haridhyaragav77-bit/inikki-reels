// BULLETIN — Movie Updates look (AGENT.md 6.6): the film's still edge to edge, big numbers, bold type,
// no small floating card. Often music-only: numbers and stills tell the story. Teal series colour, yellow numbers.
import { W, H, clamp, lerp, prog, ep, E, rng, cue, beatPulse, nearestBeat, shake, fill, grad, radial, cover, framed, rrect,
  txt, setFont, fitSize, slam, wordsIn, pill, dust, tint, sweep, ring, streak, flash, vignette, grain, rgba, filtered, safeRoom, newGroup } from '../_shared/runtime.js';
import { endCard, chipsRow, subtitles, soundOn } from '../_shared/motion.js';

const TEAL = '#78E0D0', YEL = '#F8C028', NAVY = '#0A0F18';
const SUB_Y = 1462;                                   // subtitles' own band when the reel has a voice (just above the bottom safe line)
// A voiced reel (Harish, 4 Dec: subtitles never on anything): every playful scene is drawn a little smaller from the top
// (LIFT_K around LIFT_TOP), so it ends above the subtitle band; the background stays full size.
const LIFT = new Set(['number', 'bars', 'ladder', 'match', 'fight', 'tug', 'race', 'rocket', 'speedo', 'levelup']), LIFT_K = .86, LIFT_TOP = 330;

// OUR OWN BACKDROP (plan "backdrop": "ours", Harish 1 Dec 2026, Instagram's original-content rule): every screen is
// drawn by us; the film's still appears only as a small framed piece of evidence for a few seconds, never edge to edge,
// and the end card has no poster.
const ours = env => env.plan.backdrop === 'ours';
const voicedPlan = env => !!(env.plan.voice && env.plan.voice.on && env.plan.subtitles !== false);
function ownBg(env, ctx, lt, o = {}) {
  if (!env._lifted) ownBase(env, ctx, lt);   // a lifted scene's base is drawn once, full size, by build()
  if (o.word) {
    const size = fitSize(env, ctx, o.word, 'Anton', 400, W * 1.1, o.wordSize || 560, 200);
    ctx.save(); ctx.translate(W / 2 + Math.sin(lt * .4) * 18, o.wordY ?? 1250); ctx.rotate(-.06);
    txt(ctx, o.word, 0, 0, { size, family: 'Anton', weight: 400, color: rgba(TEAL, .075 * ep(lt, 0, .6)), free: true });
    ctx.restore();
  }
  if (!env._lifted) dust(env, ctx, lt + 3, { n: 8, color: TEAL, alpha: .14, min: 2, max: 5, seed: 7 });
}
function ownBase(env, ctx, lt) {
  fill(ctx, NAVY);
  radial(ctx, W * .18, H * .22, 950, [[0, 'rgba(120,224,208,.20)'], [1, 'rgba(10,15,24,0)']]);
  radial(ctx, W * .9, H * .74, 900, [[0, 'rgba(248,192,40,.11)'], [1, 'rgba(10,15,24,0)']]);
  ctx.save(); ctx.fillStyle = 'rgba(120,224,208,.09)';
  const off = (lt * 5) % 64;                       // slow drift: a calm backdrop (Harish, 1 Dec: fewer things moving)
  for (let y = -64; y < H + 64; y += 64) for (let x = 32; x < W; x += 64) ctx.fillRect(x, y + off, 4, 4);
  ctx.restore();
}
// the film's still as a small framed tile, in for a moment and then away (o.show seconds, at most 3)
function evidence(env, ctx, img, lt, o = {}) {
  if (!img) return;
  const show = Math.min(3, o.show ?? 2.4);
  if (lt > show) return;
  const inn = ep(lt, .08, .45, E.outBack), out = o.stay ? 0 : ep(lt, show - .4, show, E.inCubic);
  const w = o.w ?? 340, h = o.h ?? 210, x = (o.x ?? 780) + out * 520, y = o.y ?? 520;
  const ff = faceFit(img, w, h, o.face) || {};
  framed(ctx, img, x, y, w, h, { rot: (o.rot ?? .05) + Math.sin(lt * .7) * .01, zoom: ff.zoom ?? 1.1, fx: ff.fx ?? o.fx ?? .5, fy: ff.fy ?? o.fy ?? .4, edge: rgba(TEAL, .85), scale: Math.max(.01, inn) });
  if (o.label) pill(ctx, o.label, x, y + h / 2 + 34, lt - .3 - out * 9, { size: 24, bg: 'rgba(10,15,24,.85)', color: '#fff', border: rgba(TEAL, .6), ls: .1 });
}

// The stars' faces big on the cover (Harish, 2 Dec): with o.face (the share of the card's height the faces fill, e.g. .45)
// and faces found in the picture (engine/faces.py), zoom 1.1-2.2 times (still sharp) and centre the card on them.
function faceFit(img, w, h, share) {
  const f = share && img.faces;
  if (!f || !f.length) return null;
  const x0 = Math.min(...f.map(a => a[0])), y0 = Math.min(...f.map(a => a[1]));
  const x1 = Math.max(...f.map(a => a[0] + a[2])), y1 = Math.max(...f.map(a => a[1] + a[3]));
  const s = Math.max(w / img.width, h / img.height);
  const z = Math.min(share * h / Math.max(1, (y1 - y0) * img.height * s), .85 * w / Math.max(1, (x1 - x0) * img.width * s));
  return { zoom: Math.min(2.2, Math.max(1.1, z)), fx: (x0 + x1) / 2, fy: (y0 + y1) / 2 };
}

// THE PROOF BADGE (Harish, 3 Dec; Instagram's original-content and recommendation rules): the film's face is a small
// round badge (about 5% of the frame) from a trailer frame or official still, never a poster or YouTube thumbnail, on
// screen for at most 3 s; our own number is the hero. A dashed ring turns around it; it pops in and out.
function badge(env, ctx, img, lt, o = {}) {
  if (!img) return 0;
  const show = Math.min(3, o.show ?? 2.8), d = o.d ?? 380, x = o.x ?? W / 2, y = o.y ?? 590;
  if (lt > show) return 0;
  const inn = ep(lt, .05, .45, E.outBack), out = ep(lt, show - .35, show, E.inCubic), sc = Math.max(.01, inn * (1 - out));
  const ff = faceFit(img, d, d, o.face ?? .5) || {};
  const lit = env.memo('badge:' + (o.key || ''), () => { const c = filtered(img, 'brightness(1.3) contrast(1.12) saturate(1.15)'); c.faces = img.faces; return c; });   // trailer frames are dark
  img = lit;
  ctx.save(); ctx.translate(x, y + Math.sin(lt * 1.6) * 6); ctx.scale(sc, sc);
  ctx.shadowColor = rgba(TEAL, .75); ctx.shadowBlur = 50; ctx.beginPath(); ctx.arc(0, 0, d / 2 + 8, 0, 7); ctx.fillStyle = NAVY; ctx.fill(); ctx.shadowBlur = 0; ctx.shadowColor = 'transparent';
  ctx.save(); ctx.beginPath(); ctx.arc(0, 0, d / 2, 0, 7); ctx.clip();
  cover(ctx, img, -d / 2, -d / 2, d, d, { zoom: (ff.zoom ?? o.zoom ?? 1.25) + .05 * lt, fx: ff.fx ?? o.fx ?? .5, fy: ff.fy ?? o.fy ?? .4 });
  ctx.restore();
  ctx.lineWidth = 10; ctx.strokeStyle = o.edge || TEAL; ctx.beginPath(); ctx.arc(0, 0, d / 2 + 4, 0, 7); ctx.stroke();
  ctx.setLineDash([22, 16]); ctx.lineDashOffset = -lt * 70; ctx.lineWidth = 5; ctx.strokeStyle = rgba(YEL, .85);
  ctx.beginPath(); ctx.arc(0, 0, d / 2 + 30, 0, 7); ctx.stroke(); ctx.setLineDash([]);
  ctx.restore();
  return sc;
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
  let total = 0; let ws = parts.map(([s, z]) => { setFont(ctx, z, 'Anton', 400, 0); const w = ctx.measureText(s).width; total += w; return w; });
  const room = safeRoom(ctx, x, 'center', y), f = isFinite(room) && total > room ? room / total : 1;   // the whole line fits as one
  if (f < 1) { parts.forEach(pt => { pt[1] *= f; }); ws = ws.map(w => w * f); total *= f; }
  let cx = x - total / 2; const grp = newGroup();
  parts.forEach(([s, z, c], k) => { txt(ctx, s, cx + ws[k] / 2, y, { size: z, family: 'Anton', weight: 400, color: c, free: true, grp, glow: k === 1 ? rgba(YEL, .35 + .3 * (lt > d ? 1 : 0)) : null, glowBlur: 50 }); cx += ws[k]; });
  return p;
}

// ---------------------------------------------------------------- shared by the playful scenes (Harish, 1-2 Dec)
// a round scene (match, fight, tug): a short bit of action per round, then the numbers hold long enough to read
function roundsSetup(T, rounds) {
  const n = Math.max(1, rounds.length), t0 = .7, tail = 1.8;
  const per = Math.max(2.2, ((T.end - T.start) - t0 - tail) / n);
  return { n, t0, per, doneAt: m => t0 + m * per + per * .45, endAt: t0 + n * per };
}
// the running tally, big and simple: NAME 2 – 1 NAME
function tallyBoard(env, ctx, lt, s, rounds, doneAt, lc, rc, by0 = 390) {
  const L = s.left || {}, R = s.right || {};
  let sl = 0, sr = 0; rounds.forEach((ro, m) => { if (lt >= doneAt(m)) ((ro.win || 'left') === 'left' ? sl++ : sr++); });
  const bx0 = 70, bw = 940, bh = 220;
  ctx.save(); ctx.globalAlpha = ep(lt, .15, .5);
  rrect(ctx, bx0, by0, bw, bh, 28); ctx.fillStyle = 'rgba(6,10,16,.92)'; ctx.fill(); ctx.strokeStyle = rgba(TEAL, .8); ctx.lineWidth = 5; ctx.stroke();
  const nameSize = nm => fitSize(env, ctx, nm, 'Inter', 900, 300, 46, 30);
  txt(ctx, L.name || 'A', bx0 + 170, by0 + 62, { size: nameSize(L.name || 'A'), weight: 900, color: lc, ls: .04 });
  txt(ctx, R.name || 'B', bx0 + bw - 170, by0 + 62, { size: nameSize(R.name || 'B'), weight: 900, color: rc, ls: .04 });
  const lastDone = rounds.reduce((k, ro, m) => lt >= doneAt(m) ? m : k, -1), pop = lastDone < 0 ? 1 : 1 + .3 * Math.exp(-(lt - doneAt(lastDone)) * 8);
  [[sl, bx0 + 170, lc], [sr, bx0 + bw - 170, rc]].forEach(([v, x, col]) => { ctx.save(); ctx.translate(x, by0 + 196); ctx.scale(pop, pop); txt(ctx, String(v), 0, 0, { size: 112, family: 'Anton', weight: 400, color: col, free: true }); ctx.restore(); });
  txt(ctx, '–', W / 2, by0 + 180, { size: 110, family: 'Anton', weight: 400, color: 'rgba(255,255,255,.7)' });
  ctx.restore();
}
// the round being played: its label, then its two numbers, the winner's in colour
function roundPanel(env, ctx, lt, rounds, k, rl, doneAt, lc, rc, cy) {
  const cur = rounds[k];
  if (!cur || rl < 0) return;
  const lw = (cur.win || 'left') === 'left', shown = lt >= doneAt(k);
  ctx.save(); ctx.globalAlpha = ep(rl, 0, .25);
  rrect(ctx, 160, cy, 760, 134, 24); ctx.fillStyle = 'rgba(6,10,16,.85)'; ctx.fill();
  txt(ctx, cur.label || `ROUND ${k + 1}`, W / 2, cy + 50, { size: fitSize(env, ctx, cur.label || 'ROUND', 'Inter', 900, 700, 46, 30), weight: 900, color: '#fff', ls: .06 });
  if (shown) {
    txt(ctx, String(cur.left ?? ''), W / 2 - 210, cy + 116, { size: fitSize(env, ctx, String(cur.left ?? ''), 'Anton', 400, 300, 62, 40), family: 'Anton', weight: 400, color: lw ? lc : 'rgba(255,255,255,.5)' });
    txt(ctx, 'vs', W / 2, cy + 110, { size: 40, weight: 800, color: 'rgba(255,255,255,.6)' });
    txt(ctx, String(cur.right ?? ''), W / 2 + 210, cy + 116, { size: fitSize(env, ctx, String(cur.right ?? ''), 'Anton', 400, 300, 62, 40), family: 'Anton', weight: 400, color: !lw ? rc : 'rgba(255,255,255,.5)' });
  }
  ctx.restore();
}
// a round number above a value for a gauge's scale (e.g. 1.4 -> 2, 17 -> 20)
function niceMax(v) {
  if (!(v > 0)) return 1;
  const p = Math.pow(10, Math.floor(Math.log10(v))), f = v / p;
  return (f <= 1 ? 1 : f <= 2 ? 2 : f <= 2.5 ? 2.5 : f <= 5 ? 5 : 10) * p;
}
const strHash = str => { let h = 7; for (const c of String(str)) h = (h * 31 + c.codePointAt(0)) | 0; return h >>> 0; };
// the crazy hook (Harish, 2 Dec: "TAMIL SONG WAR" and then many fire signs appear): emojis pop in one after another,
// a row under the hook and one at each top corner, then float gently. Placed inside the safe zone, never on the words.
function burst(env, ctx, lt, s, hit) {
  const b = typeof s.burst === 'string' ? { emoji: s.burst } : (s.burst || {});
  const list = Array.isArray(b.emoji) ? b.emoji : [b.emoji || '🔥'];
  const n = Math.max(3, Math.min(9, b.n || 7)), r = rng(strHash(env.plan.id || env.plan.reel_id || 'x'));
  const voiced = env.plan.voice && env.plan.voice.on && env.plan.subtitles !== false;   // the subtitles own the band below the lines (4 Dec)
  const lastY = s.lines[s.lines.length - 1].y, rowY = voiced ? (s.vs ? 470 : 770) : Math.min(1490, lastY + 125);
  const corners = Math.min(2, n - 3), row = n - corners, spots = [];
  const flank = voiced && s.hook === 'badge' && !s.vs && env.img[s.image];   // a VS title keeps its row above the badges (470)   // a face in the badge (face test, 4 Dec): the emojis flank it, never on it
  // once the badge leaves, the film's name fills the width where the flank stood (5 Dec: 3 updates held for emojis on the name):
  // the flank emojis glide down into a row under the name, clear of it and of the hero number
  const leave = flank ? ep(lt, Math.min(3, s.still_s ?? 2.8) - .6, Math.min(3, s.still_s ?? 2.8) - .3, E.outCubic) : 0;
  for (let j = 0; j < row; j++) {
    const line = [150 + (760 - 40) * (row === 1 ? .5 : j / (row - 1)) + (r() - .5) * 30, (flank ? 790 : rowY) + (r() - .5) * 26];
    const side = [j % 2 ? 965 : 115, 500 + 300 * (row < 3 ? .5 : Math.floor(j / 2) / Math.max(1, Math.ceil(row / 2) - 1))];
    spots.push(flank ? [side[0] + (line[0] - side[0]) * leave, side[1] + (line[1] - side[1]) * leave, leave] : line);
  }
  if (corners > 0) spots.push([140, 330]);
  if (corners > 1) spots.push([940, 330]);
  spots.forEach(([x, y, lv], j) => {
    const at = hit + .3 + j * .12, p = ep(lt, at, at + .35, E.outBack);
    if (p <= 0) return;
    const sz = Math.round((b.size || 92) * (.85 + r() * .3) * (lv ? 1 - .3 * lv : 1)), fl = Math.sin(lt * 2.2 + j) * 6, rot = (r() - .5) * .5;
    ctx.save(); ctx.translate(x, y + fl); ctx.rotate(rot * (1 - p * .5)); ctx.scale(p, p);
    txt(ctx, list[j % list.length], 0, sz * .35, { size: sz, free: true }); ctx.restore();
  });
}

const KINDS = {
  title(env, s, i, T) {
    const img = env.img[s.image], hit = s.slam_at ?? .1;
    if (ours(env) && s.hook === 'badge' && s.lines) {          // lines under the hero number, one row each (Harish, 3 Dec)
      s = { ...s, lines: s.lines.slice(0, 2).map((l, k) => ({ ...l, size: Math.min(l.size || 90, k ? 74 : 96), y: (voicedPlan(env) ? 1200 : 1230) + k * (voicedPlan(env) ? 100 : 112) })) };   // voiced: clear of the subtitles (4 Dec)
    }
    if (ours(env) && s.vs && s.lines && s.lines.length) {      // the lines start below the cards' name pills (Harish, 3 Dec: no words on words)
      const pills = (s.vs_y ?? 720) + 250 + 40, top = s.lines[0].y - .82 * (s.lines[0].size || 100), dy = Math.max(0, pills - top);
      if (dy) s = { ...s, lines: s.lines.map(l => ({ ...l, y: l.y + dy })) };
      const over = voicedPlan(env) ? s.lines[s.lines.length - 1].y - 1300 : 0;   // voiced: the lines end above the subtitles
      if (over > 0) s = { ...s, lines: s.lines.map((l, k) => ({ ...l, y: l.y - over * (k + 1) / s.lines.length, size: Math.min(l.size || 100, k ? 74 : 92) })) };
    }
    if (voicedPlan(env) && !s.vs && s.lines && s.lines.length) {   // any other title: its lines end above the subtitles (4 Dec)
      const over = s.lines[s.lines.length - 1].y - 1300;
      if (over > 0) s = { ...s, lines: s.lines.map(l => ({ ...l, y: l.y - over })) };
    }
    return (ctx, lt, t) => {
      const [sx, sy] = shake(lt, [hit, hit + .35], 12);
      ctx.save(); ctx.translate(sx, sy);
      if (ours(env) && s.vs) {
        // VERSUS opener (Harish, 1 Dec): the two films' stills as cards on each side, squaring up, a huge VS in the middle
        ownBg(env, ctx, lt, {});                                           // no faint word: the VS leaves with the faces
        const show = Math.min(3, s.still_s ?? 3), cy = s.vs_y ?? 720, out = 1 - ep(lt, show - .3, show);
        ctx.save(); ctx.globalAlpha = Math.max(0, out);                    // faces and VS go together (Harish, 1 Dec)
        if (out > 0) [['left', -1], ['right', 1]].forEach(([k, dir], m) => {
          const c = s.vs[k] || {}, im = env.img[c.image];
          if (!im) return;
          const ent = ep(lt, .05 + m * .08, .5 + m * .08, E.outBack), lunge = Math.pow(Math.max(0, Math.sin(lt * 4 + m * Math.PI)), 3) * 50;
          const x = W / 2 + dir * (256 - lunge) + dir * (1 - ent) * 600, y = cy + Math.sin(lt * 3 + m * 2) * 12;
          // round badges, not big cards (Harish, 3 Dec: the film's picture small, our design the hero)
          badge(env, ctx, im, lt, { x: W / 2 + dir * (295 - lunge) + dir * (1 - ent) * 600, y, d: 330, face: c.face ?? .6, fx: c.fx, fy: c.fy, show: 99, edge: c.color || (m ? YEL : TEAL), key: c.image });
          pill(ctx, c.name || '', x, y + 250, lt - .35 - m * .1, { size: 32, bg: c.color || (m ? YEL : TEAL), color: NAVY, ls: .08 });
        });
        const hitT = .45, vsz = s.vs_size || 210;                         // the VS sits between the badges, not on the faces
        if (out > 0) ring(ctx, W / 2, cy, lt - hitT, { color: YEL, r1: 700, w: 18 });
        if (out > 0) slam(ctx, 'VS', W / 2, cy + vsz * .35, lt - hitT, { size: vsz, family: 'Anton', weight: 400, color: YEL, glow: rgba(YEL, .7), glowBlur: 60, from: 3 });
        ctx.restore();
        flash(ctx, lt, hitT, { alpha: .35, color: '#F8C028' });
        if (s.film_name && lt > show - .25)                                  // once the faces leave, the film's name takes their place
          slam(ctx, s.film_name, W / 2, cy + 40, lt - show + .25, { size: fitSize(env, ctx, s.film_name, 'Anton', 400, 860, 150, 60), family: 'Anton', weight: 400, color: '#fff', from: 1.6, glow: rgba(TEAL, .5), glowBlur: 40 });
      } else if (ours(env) && s.hook === 'badge') {
        // badge (top) -> the film's name (stays) -> our number, huge, in the middle -> what it means -> emoji row
        ownBg(env, ctx, lt, { word: s.bg_word, wordY: s.bg_word_y ?? 1250 });
        const show = img ? Math.min(3, s.still_s ?? 2.8) : .25, by = img && voicedPlan(env) ? 640 : 590;   // voiced: clear of TURN SOUND ON   // no picture (4 Dec): the name at once
        badge(env, ctx, img, lt, { y: by, d: s.badge_d ?? (voicedPlan(env) ? 340 : 430), face: s.still_face ?? .6, fx: s.fx, fy: s.fy, show, key: s.image });
        if (lt > .15) ring(ctx, W / 2, by, lt - .2, { color: TEAL, r0: 200, r1: 520, w: 8, alpha: .5 });
        // the film's name: a pill under the badge, then, once the badge leaves, big in its place
        const nm = s.film_name || '', grow = ep(lt, show - .25, show + .25, E.outBack);
        if (nm && grow <= 0 && !(img && voicedPlan(env))) pill(ctx, nm, W / 2, by + 275, lt - .35, { size: 38, bg: TEAL, color: NAVY, ls: .1 });
        if (nm && grow > 0) slam(ctx, nm, W / 2, by + 40, lt - show + .25, { size: fitSize(env, ctx, nm, 'Anton', 400, 860, 140, 60), family: 'Anton', weight: 400, color: '#fff', from: 1.6, glow: rgba(TEAL, .5), glowBlur: 40 });
        const hero = s.number || {}, land = s.land ?? 1.5, ny = 1060;
        if (hero.value != null) {
          const bp = 1 + beatPulse(env, t, 6) * .03 * (lt > land ? 1 : 0);
          ctx.save(); ctx.translate(W / 2, ny); ctx.scale(bp, bp);
          money(ctx, +hero.value, lt - .25, land - .25, 0, 0, { size: hero.size || 250, unit: hero.unit ?? '', money: hero.money, decimals: hero.decimals ?? ((+hero.value) % 1 ? 2 : 0) });
          ctx.restore();
          ring(ctx, W / 2, ny - 90, lt - land, { color: YEL, r1: 760, w: 16 });
          flash(ctx, lt, land, { alpha: .28, color: '#F8C028' });
        }
      } else if (ours(env)) {
        ownBg(env, ctx, lt, { word: s.bg_word, wordY: s.bg_word_y });
        evidence(env, ctx, img, lt, { x: s.still_x ?? 540, y: s.still_y ?? 660, w: s.still_w ?? 760, h: s.still_h ?? 520, rot: -.03, fx: s.fx, fy: s.fy, face: s.still_face, show: s.still_s ?? 3, label: s.still_label, stay: (T.end - T.start) <= 3.05 });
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
      const lineAt = s.hook === 'badge' ? (s.land ?? 1.5) - .2 : hit;
      s.lines.forEach((ln, k) => {
        const size = fitSize(env, ctx, ln.text, 'Anton', 400, 840, ln.size, 60);
        slam(ctx, ln.text, W / 2, ln.y, lt - lineAt - k * .35, { size, family: 'Anton', weight: 400, color: ln.color || '#fff', glow: ln.glow, glowBlur: 45, from: 2.3 });
      });
      if (s.burst) burst(env, ctx, lt, s, lineAt);
      if (s.hook !== 'badge') ring(ctx, W / 2, s.lines[0].y - 90, lt - hit, { color: TEAL, r1: 800, w: 16 });
      streak(ctx, W / 2, s.lines[s.lines.length - 1].y + 30, lt - lineAt - .4, { color: 'rgba(120,224,208,1)', len: 1000 });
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
      const own = ours(env), ky = own ? 640 : 1065, ny = own ? 990 : 1400;   // the kicker clears the number's top (3 Dec)
      if (own) { ownBg(env, ctx, lt, { word: s.bg_word, wordY: 1180 }); evidence(env, ctx, img, lt, { y: 470, fx: s.fx, fy: s.fy, show: s.still_s, label: s.still_label }); }
      else splitStill(env, ctx, img, lt, { fx: s.fx, fy: s.fy, dur: T.end - T.start, edge: 980 });
      pill(ctx, s.kicker, W / 2, ky, lt - .2, { size: 38, bg: TEAL, color: NAVY, ls: .1 });
      const bp = 1 + beatPulse(env, t, 6) * .03 * (lt > land ? 1 : 0);
      ctx.save(); ctx.translate(W / 2, ny); ctx.scale(bp, bp);
      money(ctx, s.value, lt - .3, land - .3, 0, 0, { size: 300, unit: s.unit, money: s.money, decimals: s.decimals ?? (String(s.value).split('.')[1] || '').length });   // 6.8 stays 6.8, never rounded to 7 (3 Dec)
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
      if (s.result && lt > t0 + n * per) slam(ctx, s.result, W / 2, 1490, lt - (t0 + n * per), { size: fitSize(env, ctx, s.result, 'Anton', 400, 840, 96, 50), family: 'Anton', weight: 400, color: YEL, glow: rgba(YEL, .5), glowBlur: 40, from: 2 });
    };
  },
  // ---------------------------------------------------------------- playful scenes (Harish, 1-2 Dec)
  // Every update turns its numbers into a scene people stop for, a different one each time: match, fight, tug, race,
  // rocket, speedo, levelup. Drawn by us, names on tags only, never a real face on a drawn body. Big, simple, calm.
  fight(env, s, i, T) {
    const L = s.left || {}, R = s.right || {}, rounds = s.rounds || [], lc = L.color || TEAL, rc = R.color || YEL;
    const { n, t0, per, doneAt, endAt } = roundsSetup(T, rounds), fy = 1400, SC = 1.2;
    const health = (lt, side) => rounds.reduce((h, ro, m) => h - ((ro.win || 'left') !== side ? E.outCubic(prog(lt, doneAt(m), doneAt(m) + .45)) / n : 0), 1);
    function boxer(ctx, x, dir, col, name, punch, hurt, ko, lt) {
      ctx.save(); ctx.translate(x - dir * hurt * 46 - dir * ko * 40, fy); ctx.rotate(-dir * ko * .55); ctx.scale(SC, SC * (1 - .22 * ko));
      ctx.fillStyle = 'rgba(0,0,0,.35)'; ctx.beginPath(); ctx.ellipse(0, 6, 95, 20, 0, 0, 7); ctx.fill();
      const bob = Math.sin(lt * 3 + (dir > 0 ? 0 : 1.6)) * 6 * (1 - ko);
      ctx.strokeStyle = col; ctx.lineCap = 'round'; ctx.lineWidth = 24;
      ctx.beginPath(); ctx.moveTo(-dir * 10, -110 + bob); ctx.lineTo(-dir * 42, 0); ctx.moveTo(dir * 14, -110 + bob); ctx.lineTo(dir * 40, 0); ctx.stroke();
      ctx.fillStyle = col; rrect(ctx, -40, -270 + bob, 80, 170, 36); ctx.fill();
      ctx.fillStyle = '#F2D2B6'; ctx.beginPath(); ctx.arc(dir * 6, -318 + bob, 44, 0, 7); ctx.fill();
      ctx.fillStyle = col; ctx.fillRect(dir * 6 - 46, -342 + bob, 92, 16);                                  // headband
      ctx.strokeStyle = col; ctx.lineWidth = 18;
      const back = [dir * 30, -235 + bob], front = [dir * (70 + punch * 170), -238 + bob - punch * 10];
      ctx.beginPath(); ctx.moveTo(dir * 18, -240 + bob); ctx.lineTo(back[0], back[1] + 22); ctx.moveTo(dir * 22, -246 + bob); ctx.lineTo(front[0] - dir * 30, front[1]); ctx.stroke();
      [[back, 34], [front, 42]].forEach(([g, rr]) => { ctx.fillStyle = '#E8473C'; ctx.beginPath(); ctx.arc(g[0], g[1], rr, 0, 7); ctx.fill();
        ctx.strokeStyle = '#fff'; ctx.lineWidth = 5; ctx.stroke(); });
      ctx.restore();
      pill(ctx, name, x - dir * hurt * 46, fy - 500, lt - .2, { size: 34, bg: col, color: NAVY, ls: .06 });
    }
    return (ctx, lt, t) => {
      ownBg(env, ctx, lt, { word: s.bg_word || 'FIGHT', wordY: 1180 });
      // the ring: posts and ropes behind the boxers
      const ent = ep(lt, 0, .5, E.outCubic);
      ctx.save(); ctx.globalAlpha = ent;
      ctx.fillStyle = 'rgba(32,120,110,.45)'; ctx.fillRect(70, fy, 940, 46); ctx.fillStyle = 'rgba(255,255,255,.8)'; ctx.fillRect(70, fy, 940, 6);
      [[90, TEAL], [990, YEL]].forEach(([x, c]) => { ctx.fillStyle = c; rrect(ctx, x - 12, fy - 390, 24, 390, 10); ctx.fill(); });
      ctx.strokeStyle = 'rgba(255,255,255,.35)'; ctx.lineWidth = 6;
      [130, 240, 350].forEach(h => { ctx.beginPath(); ctx.moveTo(90, fy - h); ctx.lineTo(990, fy - h); ctx.stroke(); });
      ctx.restore();
      // the round being fought: the winner lands one punch, the other recoils; after the last round the loser goes down
      const k = Math.min(n - 1, Math.max(0, Math.floor((lt - t0) / per))), r = rounds[k] || {}, rl = lt - t0 - k * per, lw = (r.win || 'left') === 'left';
      const hit = doneAt(k), punch = lt > t0 ? Math.max(0, 1 - Math.abs(lt - hit) / .28) : 0, hurt = lt > hit ? Math.exp(-(lt - hit) * 5) : 0;
      const hl = health(lt, 'left'), hr = health(lt, 'right'), over = lt > endAt, koL = over && hl < hr ? E.outCubic(prog(lt, endAt, endAt + .6)) : 0, koR = over && hr < hl ? E.outCubic(prog(lt, endAt, endAt + .6)) : 0;
      boxer(ctx, 380, 1, lc, L.name || 'A', lw && !over ? punch : 0, !lw && !over ? hurt : 0, koL, lt);
      boxer(ctx, 700, -1, rc, R.name || 'B', !lw && !over ? punch : 0, lw && !over ? hurt : 0, koR, lt);
      if (lt > t0 && lt < endAt && lt >= hit && lt < hit + .7) {                 // POW at the hit
        const p = ep(lt, hit, hit + .25, E.outBack);
        ctx.save(); ctx.translate(lw ? 650 : 430, fy - 380); ctx.rotate(lw ? .12 : -.12); ctx.scale(p, p); ctx.globalAlpha = 1 - prog(lt, hit + .45, hit + .7);
        txt(ctx, 'POW! 💥', 0, 0, { size: 72, family: 'Anton', weight: 400, color: YEL, stroke: NAVY, strokeW: 10, free: true }); ctx.restore();
      }
      // the health bars: big, simple; each lost round takes a share
      ctx.save(); ctx.globalAlpha = ep(lt, .1, .45);
      [[L, hl, lc, 70, 1], [R, hr, rc, 1010, -1]].forEach(([P, h, col, x, dir]) => {
        const bw = 420, x0 = dir > 0 ? x : x - bw;
        txt(ctx, P.name || '', x, 395, { size: fitSize(env, ctx, P.name || '', 'Anton', 400, 210, 56, 30), family: 'Anton', weight: 400, color: col, align: dir > 0 ? 'left' : 'right' });
        rrect(ctx, x0, 416, bw, 52, 14); ctx.fillStyle = 'rgba(255,255,255,.12)'; ctx.fill();
        const w = Math.max(0, bw * h); rrect(ctx, dir > 0 ? x0 + bw - w : x0, 416, Math.max(1, w), 52, 14); ctx.fillStyle = h > .34 ? col : '#E8473C'; ctx.fill();
      });
      ctx.restore();
      if (!over || !s.result) roundPanel(env, ctx, lt, rounds, k, rl, doneAt, lc, rc, 500);
      if (over && s.result) slam(ctx, s.result, W / 2, 610, lt - endAt - .2, { size: fitSize(env, ctx, s.result, 'Anton', 400, 840, 96, 50), family: 'Anton', weight: 400, color: YEL, glow: rgba(YEL, .5), glowBlur: 40, from: 2 });
    };
  },
  tug(env, s, i, T) {
    const L = s.left || {}, R = s.right || {}, rounds = s.rounds || [], lc = L.color || TEAL, rc = R.color || YEL;
    const { n, t0, per, doneAt, endAt } = roundsSetup(T, rounds), gy = 1400, ry = gy - 205, step = Math.min(60, 180 / n);
    const shift = lt => rounds.reduce((o, ro, m) => o + ((ro.win || 'left') === 'left' ? -1 : 1) * step * E.inOutCubic(prog(lt, doneAt(m) - .25, doneAt(m) + .35)), 0);
    function puller(ctx, x, dir, col, lean, fall, lt, ph) {
      ctx.save(); ctx.translate(x, gy); ctx.rotate(dir * (lean * .45) - dir * fall * .6); ctx.scale(1.05, 1.05);
      const bob = Math.sin(lt * 3 + ph) * 3;
      ctx.strokeStyle = col; ctx.lineCap = 'round'; ctx.lineWidth = 20;
      ctx.beginPath(); ctx.moveTo(0, -100 + bob); ctx.lineTo(dir * 34, 0); ctx.moveTo(0, -100 + bob); ctx.lineTo(-dir * 22, 0); ctx.stroke();
      ctx.fillStyle = col; rrect(ctx, -30, -230 + bob, 60, 140, 28); ctx.fill();
      ctx.fillStyle = '#F2D2B6'; ctx.beginPath(); ctx.arc(0, -268 + bob, 36, 0, 7); ctx.fill();
      ctx.fillStyle = col; ctx.beginPath(); ctx.arc(0, -276 + bob, 37, Math.PI, 0); ctx.fill();
      ctx.strokeStyle = '#F2D2B6'; ctx.lineWidth = 14; ctx.beginPath(); ctx.moveTo(0, -200 + bob); ctx.lineTo(-dir * 70, -170 + bob); ctx.stroke();   // arms to the rope
      ctx.restore();
    }
    return (ctx, lt, t) => {
      ownBg(env, ctx, lt, { word: s.bg_word || 'PULL', wordY: 1180 });
      const off = shift(lt) * .5, over = lt > endAt, k = Math.min(n - 1, Math.max(0, Math.floor((lt - t0) / per))), r = rounds[k] || {}, rl = lt - t0 - k * per;
      const lw = (r.win || 'left') === 'left', pulling = lt > t0 && !over ? Math.max(0, 1 - Math.abs(lt - doneAt(k)) / .6) : 0;
      const sl = rounds.filter((ro, m) => lt >= doneAt(m) && (ro.win || 'left') === 'left').length, sr = rounds.filter((ro, m) => lt >= doneAt(m) && (ro.win || 'left') !== 'left').length;
      const fallL = over && sl < sr ? E.outCubic(prog(lt, endAt, endAt + .6)) : 0, fallR = over && sr < sl ? E.outCubic(prog(lt, endAt, endAt + .6)) : 0;
      // ground and the middle line
      ctx.fillStyle = 'rgba(32,120,110,.45)'; ctx.fillRect(60, gy, 960, 40); ctx.fillStyle = 'rgba(255,255,255,.8)'; ctx.fillRect(60, gy, 960, 6);
      ctx.fillStyle = '#fff'; ctx.fillRect(W / 2 - 4, gy - 40, 8, 80);
      // the rope (moves with the score) and the flag on it
      ctx.strokeStyle = '#D9B26B'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(230 + off, ry); ctx.quadraticCurveTo(W / 2 + off, ry + 18, 850 + off, ry); ctx.stroke();
      ctx.save(); ctx.translate(W / 2 + off, ry + 8); ctx.fillStyle = '#E8473C'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-22, 70); ctx.lineTo(22, 70); ctx.closePath(); ctx.fill(); ctx.restore();
      [[350, 455], [730, 625]].forEach((xs, side) => xs.forEach((x, j) => {         // kept inside the frame at full lean
        const isL = side === 0, lean = .55 + .3 * (isL === lw ? pulling : 0);
        puller(ctx, x + off, isL ? -1 : 1, isL ? lc : rc, lean, isL ? fallL : fallR, lt, j * 1.3 + side);
      }));
      pill(ctx, L.name || 'A', 400 + off, gy - 400, lt - .2, { size: 34, bg: lc, color: NAVY });
      pill(ctx, R.name || 'B', 680 + off, gy - 400, lt - .3, { size: 34, bg: rc, color: NAVY });
      tallyBoard(env, ctx, lt, s, rounds, doneAt, lc, rc, 330);
      if (!over || !s.result) roundPanel(env, ctx, lt, rounds, k, rl, doneAt, lc, rc, 330 + 220 + 14);
      if (over && s.result) slam(ctx, s.result, W / 2, 660, lt - endAt - .2, { size: fitSize(env, ctx, s.result, 'Anton', 400, 840, 96, 50), family: 'Anton', weight: 400, color: YEL, glow: rgba(YEL, .5), glowBlur: 40, from: 2 });
    };
  },
  race(env, s, i, T) {
    const lanes = (s.lanes || []).slice(0, 4), n = Math.max(1, lanes.length), max = Math.max(1e-9, ...lanes.map(l => +l.value || 0));
    const x0 = 120, x1 = 880, yTop = s.heading ? 600 : 480, laneH = Math.min(230, 820 / n), dur = T.end - T.start, go = 1.1, fin = Math.max(go + 2, dur - 2.2);
    const lead = lanes.reduce((b, l, k) => (+l.value > +lanes[b].value ? k : b), 0);
    function car(ctx, x, y, col, spin) {
      ctx.save(); ctx.translate(x, y);
      ctx.fillStyle = 'rgba(0,0,0,.35)'; ctx.beginPath(); ctx.ellipse(0, 46, 100, 14, 0, 0, 7); ctx.fill();
      ctx.fillStyle = col; rrect(ctx, -95, -10, 190, 52, 20); ctx.fill();
      ctx.beginPath(); ctx.moveTo(-50, -10); ctx.lineTo(-25, -48); ctx.lineTo(35, -48); ctx.lineTo(60, -10); ctx.closePath(); ctx.fill();
      ctx.fillStyle = 'rgba(10,15,24,.7)'; ctx.beginPath(); ctx.moveTo(-36, -14); ctx.lineTo(-20, -40); ctx.lineTo(28, -40); ctx.lineTo(44, -14); ctx.closePath(); ctx.fill();
      [-55, 58].forEach(wx => { ctx.fillStyle = '#111'; ctx.beginPath(); ctx.arc(wx, 42, 24, 0, 7); ctx.fill();
        ctx.strokeStyle = '#bbb'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(wx + Math.cos(spin) * 16, 42 + Math.sin(spin) * 16); ctx.lineTo(wx - Math.cos(spin) * 16, 42 - Math.sin(spin) * 16); ctx.stroke(); });
      ctx.restore();
    }
    return (ctx, lt, t) => {
      ownBg(env, ctx, lt, { word: s.bg_word || 'RACE', wordY: 1250 });
      if (s.heading) wordsIn(ctx, s.heading, W / 2, 440, lt - .05, { size: fitSize(env, ctx, s.heading, 'Anton', 400, 900, 80, 50), family: 'Anton', weight: 400, color: '#fff', stagger: .07 });
      // start lights, then GO
      if (lt < go + .5) { [0, 1, 2].forEach(j => { const on = lt > .25 + j * .22; ctx.fillStyle = on ? (lt > go ? '#3BD16F' : '#E8473C') : 'rgba(255,255,255,.15)'; ctx.beginPath(); ctx.arc(W / 2 - 90 + j * 90, yTop - 60, 30, 0, 7); ctx.fill(); }); }
      if (lt > go && lt < go + .9) slam(ctx, 'GO! 🏁', W / 2, yTop - 40, lt - go, { size: 80, family: 'Anton', weight: 400, color: '#3BD16F', from: 1.6, alpha: 1 - prog(lt, go + .6, go + .9) });
      // the finish line
      for (let y = yTop; y < yTop + laneH * n; y += 30) for (let c = 0; c < 2; c++) { ctx.fillStyle = ((y - yTop) / 30 + c) % 2 ? '#fff' : '#111'; ctx.fillRect(x1 + 70 + c * 30, y, 30, 30); }
      const p = E.inOutCubic(prog(lt, go, fin));
      lanes.forEach((l, k) => {
        const y = yTop + laneH * k + laneH * .62, col = l.color || [TEAL, YEL, '#FF7A59', '#B78CFF'][k % 4], frac = (+l.value || 0) / max;
        ctx.fillStyle = 'rgba(255,255,255,.07)'; ctx.fillRect(x0 - 70, yTop + laneH * k + 8, x1 - x0 + 210, laneH - 16);
        const x = x0 + (x1 - x0) * frac * p;
        car(ctx, x, y - 20, col, lt * 14 * (p < 1 ? 1 : 0));
        const v = (+l.value || 0) * p, label = amount(v.toFixed(l.decimals ?? s.decimals ?? 1), l.unit ?? s.unit ?? '', l.money ?? s.money);
        pill(ctx, l.name || '', Math.max(200, Math.min(820, x)), y - 100, lt - .3 - k * .1, { size: 32, bg: col, color: NAVY });
        txt(ctx, label, Math.max(230, Math.min(790, x)), y + 92, { size: 54, family: 'Anton', weight: 400, color: '#fff' });
        if (k === lead && lt > fin) pill(ctx, 'WINNER 🏆', Math.max(200, Math.min(820, x)), y - 160, lt - fin, { size: 34, bg: '#fff', color: NAVY });
      });
      if (s.result && lt > fin + .3) slam(ctx, s.result, W / 2, 1490, lt - fin - .3, { size: fitSize(env, ctx, s.result, 'Anton', 400, 840, 92, 50), family: 'Anton', weight: 400, color: YEL, glow: rgba(YEL, .5), glowBlur: 40, from: 2 });
    };
  },
  rocket(env, s, i, T) {
    const stops = s.stops || [], top = s.max || Math.max(1e-9, ...stops.map(x => +x.value || 0)) * 1.12, dur = T.end - T.start;
    const y0 = 1290, y1 = 600, rx = 760, lift = .7, last = Math.max(lift + 1.2, dur - 2.3);
    const at = stops.map((st, k) => lift + (last - lift) * (k + 1) / stops.length);
    const alt = lt => { let v = 0; stops.forEach((st, k) => { const a = k ? at[k - 1] : lift, from = k ? +stops[k - 1].value : 0; if (lt >= a) v = lerp(from, +st.value, E.inOutCubic(prog(lt, a, at[k]))); }); return v; };
    const Y = v => y0 - (y0 - y1) * v / top;
    // each stop's words (date pill over the number) get their own room: close values push their labels apart and a
    // thin line joins the label to its mark (Harish, 3 Dec: 2.03 LAKH sat on 1.66 LAKH)
    const GAP = 150, ly = []; stops.map((st, k) => [Y(+st.value), k]).sort((a, b) => b[0] - a[0])
      .forEach(([y, k], j, arr) => { ly[k] = j ? Math.min(y, ly[arr[j - 1][1]] - GAP) : y; });
    return (ctx, lt, t) => {
      ownBg(env, ctx, lt, { word: s.bg_word || 'UP', wordY: 1150 });
      if (s.kicker) pill(ctx, s.kicker, W / 2, 400, lt - .1, { size: 40, bg: TEAL, color: NAVY, ls: .08 });
      // the altitude ruler and the marks
      ctx.strokeStyle = 'rgba(255,255,255,.3)'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(150, y0); ctx.lineTo(150, y1 - 20); ctx.stroke();
      const v = alt(lt), ry = Y(v);
      stops.forEach((st, k) => {
        const y = Y(+st.value), lit = lt >= at[k] - .05;
        ctx.setLineDash([14, 12]); ctx.strokeStyle = lit ? rgba(YEL, .8) : 'rgba(255,255,255,.18)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(150, y); ctx.lineTo(980, y); ctx.stroke(); ctx.setLineDash([]);
        ctx.fillStyle = lit ? YEL : 'rgba(255,255,255,.35)'; ctx.fillRect(130, y - 5, 40, 10);
        if (lit) {
          const yl = ly[k];
          if (Math.abs(yl - y) > 4) { ctx.strokeStyle = rgba(YEL, .6); ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(172, y); ctx.lineTo(205, yl - 20); ctx.stroke(); }
          pill(ctx, st.label || '', 330, yl - 58, lt - at[k] + .05, { size: 30, bg: YEL, color: NAVY });
          slam(ctx, amount(st.value, st.unit ?? s.unit ?? '', st.money ?? s.money), 330, yl + 40, lt - at[k] + .05, { size: 70, family: 'Anton', weight: 400, color: '#fff', from: 1.4 });
          ring(ctx, rx, y, lt - at[k], { color: YEL, r0: 40, r1: 300, w: 10 });
        }
      });
      // launch pad, smoke and the rocket
      ctx.fillStyle = 'rgba(255,255,255,.25)'; ctx.fillRect(rx - 120, y0 + 10, 240, 16);
      if (lt > lift - .2) for (let j = 0; j < 7; j++) { const a = prog(lt, lift - .2 + j * .05, lift + 1.6 + j * .05); if (a <= 0 || a >= 1) continue;
        ctx.fillStyle = `rgba(255,255,255,${.28 * (1 - a)})`; ctx.beginPath(); ctx.arc(rx + (j - 3) * 34 * (1 + a), y0 + 10 - a * 30, 30 + a * 50, 0, 7); ctx.fill(); }
      ctx.save(); ctx.translate(rx, ry - 110); const wob = lt > lift ? Math.sin(lt * 6) * .02 : 0; ctx.rotate(wob);
      if (lt > lift - .15) { const f = 1 + .18 * Math.sin(lt * 22); ctx.fillStyle = '#FF7A3D'; ctx.beginPath(); ctx.moveTo(-28, 110); ctx.lineTo(0, 110 + 110 * f); ctx.lineTo(28, 110); ctx.closePath(); ctx.fill();
        ctx.fillStyle = YEL; ctx.beginPath(); ctx.moveTo(-16, 110); ctx.lineTo(0, 110 + 70 * f); ctx.lineTo(16, 110); ctx.closePath(); ctx.fill(); }
      ctx.fillStyle = TEAL; ctx.beginPath(); ctx.moveTo(-45, 60); ctx.lineTo(-80, 120); ctx.lineTo(-45, 110); ctx.closePath(); ctx.fill(); ctx.beginPath(); ctx.moveTo(45, 60); ctx.lineTo(80, 120); ctx.lineTo(45, 110); ctx.closePath(); ctx.fill();
      ctx.fillStyle = '#F4F6FA'; rrect(ctx, -45, -70, 90, 185, 30); ctx.fill();
      ctx.fillStyle = YEL; ctx.beginPath(); ctx.moveTo(-45, -50); ctx.quadraticCurveTo(0, -170, 45, -50); ctx.closePath(); ctx.fill();
      ctx.fillStyle = NAVY; ctx.beginPath(); ctx.arc(0, 0, 24, 0, 7); ctx.fill(); ctx.strokeStyle = TEAL; ctx.lineWidth = 6; ctx.stroke();
      ctx.restore();
      if (s.result && lt > last + .2) slam(ctx, s.result, W / 2, 1495, lt - last - .2, { size: fitSize(env, ctx, s.result, 'Anton', 400, 840, 96, 50), family: 'Anton', weight: 400, color: YEL, glow: rgba(YEL, .5), glowBlur: 40, from: 2 });
    };
  },
  speedo(env, s, i, T) {
    const val = +s.value || 0, max = s.max || niceMax(val * 1.25), cx = W / 2, cy = 960, r = 350, a0 = Math.PI * .8, a1 = Math.PI * 2.2;
    const sweepT = [.6, 2.4], ang = v => a0 + (a1 - a0) * clamp(v / max);
    return (ctx, lt, t) => {
      ownBg(env, ctx, lt, { word: s.bg_word || 'SPEED', wordY: 1250 });
      if (s.kicker) pill(ctx, s.kicker, W / 2, 400, lt - .1, { size: 40, bg: TEAL, color: NAVY, ls: .08 });
      const ent = ep(lt, 0, .5, E.outCubic);
      ctx.save(); ctx.globalAlpha = ent; ctx.lineCap = 'round';
      ctx.lineWidth = 46; ctx.strokeStyle = 'rgba(255,255,255,.08)'; ctx.beginPath(); ctx.arc(cx, cy, r, a0, a1); ctx.stroke();
      [[0, .6, TEAL], [.6, .85, YEL], [.85, 1, '#FF5A4E']].forEach(([f0, f1, c]) => { ctx.strokeStyle = rgba(c, .85); ctx.lineWidth = 30; ctx.beginPath(); ctx.arc(cx, cy, r, a0 + (a1 - a0) * f0 + .01, a0 + (a1 - a0) * f1 - .01); ctx.stroke(); });
      for (let j = 0; j <= 5; j++) { const a = a0 + (a1 - a0) * j / 5, x = cx + Math.cos(a) * (r - 80), y = cy + Math.sin(a) * (r - 80);
        ctx.strokeStyle = 'rgba(255,255,255,.7)'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(cx + Math.cos(a) * (r - 40), cy + Math.sin(a) * (r - 40)); ctx.lineTo(cx + Math.cos(a) * (r - 10), cy + Math.sin(a) * (r - 10)); ctx.stroke();
        if (j === 0 || j === 5) txt(ctx, String(j ? max : 0), x, y + 14, { size: 40, family: 'Anton', weight: 400, color: 'rgba(255,255,255,.75)' }); }
      ctx.restore();
      const p = prog(lt, sweepT[0], sweepT[1]), v = val * E.outBack(p) + (p >= 1 ? val * .004 * Math.sin(lt * 9) : 0), a = ang(Math.max(0, v));
      ctx.save(); ctx.shadowColor = YEL; ctx.shadowBlur = 30; ctx.strokeStyle = '#fff'; ctx.lineWidth = 14; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(cx - Math.cos(a) * 40, cy - Math.sin(a) * 40); ctx.lineTo(cx + Math.cos(a) * (r - 60), cy + Math.sin(a) * (r - 60)); ctx.stroke(); ctx.restore();
      ctx.fillStyle = YEL; ctx.beginPath(); ctx.arc(cx, cy, 34, 0, 7); ctx.fill();
      const shown = val * E.outCubic(p);
      slam(ctx, amount(shown.toFixed(s.decimals ?? (val % 1 ? 1 : 0)), s.unit ?? '', s.money), cx, cy + 330, lt - sweepT[0], { size: 150, family: 'Anton', weight: 400, color: '#fff', from: 1.3, glow: rgba(YEL, .35), glowBlur: 40 });
      if (s.label) pill(ctx, s.label, cx, cy + 420, lt - sweepT[1] + .3, { size: 38, bg: YEL, color: NAVY, ls: .06 });
      if (val / max > .85 && lt > sweepT[1]) pill(ctx, s.redline || 'REDLINE 🔥', cx, cy - 150, lt - sweepT[1], { size: 40, bg: '#FF5A4E', color: '#fff' });
      if (s.note) wordsIn(ctx, s.note, W / 2, 1505, lt - sweepT[1] - .4, { size: 44, weight: 900, color: '#fff', stagger: .06 });
    };
  },
  levelup(env, s, i, T) {
    const lvl = +s.level || 1, col = s.color || TEAL, fillT = [.6, 2.3];
    return (ctx, lt, t) => {
      ownBg(env, ctx, lt, { word: s.bg_word || 'LEVEL', wordY: 1250 });
      if (s.kicker) pill(ctx, s.kicker, W / 2, 400, lt - .1, { size: 38, bg: TEAL, color: NAVY, ls: .08 });
      if (s.name) slam(ctx, s.name, W / 2, 540, lt - .2, { size: fitSize(env, ctx, s.name, 'Anton', 400, 900, 110, 60), family: 'Anton', weight: 400, color: '#fff', from: 1.5 });
      // the badge with the level counting up
      const cx = W / 2, cy = 830, rr = 215, pop = ep(lt, .15, .6, E.outBack), up = lt > fillT[1] ? 1 + .12 * Math.exp(-(lt - fillT[1]) * 6) : 1;
      ctx.save(); ctx.translate(cx, cy); ctx.scale(pop * up, pop * up);
      ctx.beginPath(); for (let j = 0; j < 6; j++) { const a = Math.PI / 6 + j * Math.PI / 3; ctx[j ? 'lineTo' : 'moveTo'](Math.cos(a) * rr, Math.sin(a) * rr); } ctx.closePath();
      ctx.fillStyle = 'rgba(6,10,16,.92)'; ctx.fill(); ctx.shadowColor = col; ctx.shadowBlur = 40; ctx.strokeStyle = col; ctx.lineWidth = 14; ctx.stroke(); ctx.shadowBlur = 0;
      txt(ctx, s.label || 'LEVEL', 0, -118, { size: 42, weight: 900, color: col, ls: .12 });
      const shown = Math.max(1, Math.round(lvl * E.outExpo(prog(lt, fillT[0], fillT[1]))));
      txt(ctx, String(shown), 0, 112, { size: 200, family: 'Anton', weight: 400, color: '#fff' });
      ctx.restore();
      // the XP bar, then LEVEL UP
      const bx = 140, bw = 800, by = 1110, f = E.inOutCubic(prog(lt, fillT[0], fillT[1]));
      rrect(ctx, bx, by, bw, 50, 25); ctx.fillStyle = 'rgba(255,255,255,.1)'; ctx.fill();
      ctx.save(); ctx.shadowColor = YEL; ctx.shadowBlur = 25; rrect(ctx, bx, by, Math.max(50, bw * f), 50, 25); ctx.fillStyle = YEL; ctx.fill(); ctx.restore();
      txt(ctx, 'XP', bx - 40, by + 38, { size: 34, weight: 900, color: 'rgba(255,255,255,.7)' });
      if (lt > fillT[1]) { ring(ctx, cx, cy, lt - fillT[1], { color: YEL, r1: 700, w: 16 }); flash(ctx, lt, fillT[1], { alpha: .25, color: '#F8C028' }); }
      slam(ctx, s.shout || 'LEVEL UP! 🎮', W / 2, 1270, lt - fillT[1], { size: 110, family: 'Anton', weight: 400, color: YEL, glow: rgba(YEL, .5), glowBlur: 40, from: 1.8 });
      // achievement unlocked
      const ua = lt - fillT[1] - .6;
      if (ua > 0 && (s.unlocks || []).length) {
        const a = ep(ua, 0, .35, E.outBack);
        ctx.save(); ctx.globalAlpha = clamp(ua * 3); ctx.translate(W / 2, 1410); ctx.scale(a, a);
        rrect(ctx, -400, -70, 800, 150, 26); ctx.fillStyle = 'rgba(6,10,16,.9)'; ctx.fill(); ctx.strokeStyle = rgba(YEL, .7); ctx.lineWidth = 4; ctx.stroke();
        txt(ctx, '🏆 ACHIEVEMENT UNLOCKED', 0, -18, { size: 38, weight: 900, color: YEL, ls: .04 });
        ctx.restore();
        chipsRow(ctx, s.unlocks, W / 2, 1450, ua - .15, { size: 30, bg: 'rgba(255,255,255,.14)', color: '#fff', border: 'rgba(255,255,255,.35)', stagger: .12 });
      }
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
      endCard(env, ctx, lt, t, { echo: s.echo, question: s.question, cta: s.cta, note: s.note, sub: voiced ? null : s.sub, accent: TEAL, mascot: voiced ? [930, 500, .5] : undefined });
    };
  },
};

export async function build(env, plan, tl) {
  const screens = plan.screens.map((s, i) => {
    const T = tl.screens[i];
    const inner = KINDS[s.kind](env, s, i, T);
    const draw = voicedPlan(env) && LIFT.has(s.kind) ? (ctx, lt, t) => {
      ownBase(env, ctx, lt); dust(env, ctx, lt + 3, { n: 8, color: TEAL, alpha: .14, min: 2, max: 5, seed: 7 });
      env._lifted = true; ctx.save();
      ctx.translate(W / 2, LIFT_TOP); ctx.scale(LIFT_K, LIFT_K); ctx.translate(-W / 2, -LIFT_TOP);
      try { inner(ctx, lt, t); } finally { ctx.restore(); env._lifted = false; }
    } : inner;
    return { start: T.start, end: T.end, tin: s.in ? { type: s.in, d: s.in_d || .34 } : null, draw };
  });
  const lastStart = tl.screens[tl.screens.length - 1].start;
  return {
    screens,
    overlay: (ctx, t) => {
      const si = tl.screens.findIndex(x => t >= x.start && t < x.end), sc = plan.screens[si] || {};
      const ownTop = sc.heading && ['match', 'fight', 'tug'].includes(sc.kind);   // its heading sits where the dateline would
      if (plan.source_line && si > 0 && t < lastStart && !ownTop)
        txt(ctx, plan.source_line, W / 2, 352, { size: 22, weight: 700, ls: .08, color: 'rgba(255,255,255,.72)', alpha: ep(t - tl.screens[si].start, .2, .6) });
      if (t < lastStart && plan.dateline && !ownTop) pill(ctx, plan.dateline, W / 2, 300, t - .05, { size: 30, bg: 'rgba(10,15,24,.7)', color: TEAL, border: rgba(TEAL, .6), ls: .14 });
      if (plan.voice && plan.voice.on) {
        soundOn(ctx, t, W / 2, 390, { until: Math.min(2.8, tl.screens[0].end), accent: TEAL });
        if (plan.subtitles !== false) subtitles(env, ctx, t, { cx: W / 2, y: SUB_Y, maxW: 840, accent: YEL });
      }
    },
    post: (ctx) => { vignette(env, ctx, .6); grain(env, ctx, .07); },
  };
}
