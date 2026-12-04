// Shared motion graphics (motion library: niches/tamil-cinema/motion_library.md).
// Every function draws from time only. lt = seconds since the graphic's screen started.
import { W, H, clamp, lerp, prog, ep, E, life, rng, txt, setFont, pill, wordsIn, slam, ring, makeCanvas, rgba, beatPulse, tint, rrect } from './runtime.js';

// ---------------------------------------------------------------- the ticket mascot (brand sign-off)
export function mascot(ctx, x, y, s, t, enter = 1) {
  if (enter <= 0) return;
  ctx.save();
  ctx.translate(x, y + Math.sin(t * 3) * 8 * s + (1 - enter) * 300);
  ctx.rotate(-.14 + Math.sin(t * 2.2) * .06); ctx.scale(s * enter, s * enter);
  const w = 230, h = 146, r = 24, n = 22;
  ctx.beginPath();
  ctx.moveTo(-w / 2 + r, -h / 2); ctx.lineTo(w / 2 - r, -h / 2); ctx.quadraticCurveTo(w / 2, -h / 2, w / 2, -h / 2 + r);
  ctx.lineTo(w / 2, -n); ctx.arc(w / 2, 0, n, -Math.PI / 2, Math.PI / 2, true); ctx.lineTo(w / 2, h / 2 - r);
  ctx.quadraticCurveTo(w / 2, h / 2, w / 2 - r, h / 2); ctx.lineTo(-w / 2 + r, h / 2); ctx.quadraticCurveTo(-w / 2, h / 2, -w / 2, h / 2 - r);
  ctx.lineTo(-w / 2, n); ctx.arc(-w / 2, 0, n, Math.PI / 2, -Math.PI / 2, true); ctx.lineTo(-w / 2, -h / 2 + r);
  ctx.quadraticCurveTo(-w / 2, -h / 2, -w / 2 + r, -h / 2); ctx.closePath();
  ctx.shadowColor = 'rgba(248,192,40,.65)'; ctx.shadowBlur = 50; ctx.fillStyle = '#F8C028'; ctx.fill(); ctx.shadowBlur = 0; ctx.shadowColor = 'transparent';
  ctx.setLineDash([10, 10]); ctx.strokeStyle = 'rgba(10,15,24,.35)'; ctx.lineWidth = 4;
  ctx.beginPath(); ctx.moveTo(w / 2 - 58, -h / 2 + 14); ctx.lineTo(w / 2 - 58, h / 2 - 14); ctx.stroke(); ctx.setLineDash([]);
  const blink = (t % 3.3) > 3.12 ? .15 : 1;
  ctx.fillStyle = '#0A0F18';
  ctx.beginPath(); ctx.ellipse(-52, -16, 11, 15 * blink, 0, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.ellipse(6, -16, 11, 15 * blink, 0, 0, 7); ctx.fill();
  ctx.lineWidth = 8; ctx.lineCap = 'round'; ctx.strokeStyle = '#0A0F18';
  ctx.beginPath(); ctx.arc(-23, 6, 32, .18 * Math.PI, .82 * Math.PI); ctx.stroke();
  ctx.restore();
}

// ---------------------------------------------------------------- end card: question + send prompt + mascot + echo of the title
export function endCard(env, ctx, lt, t, o) {
  const acc = o.accent || '#F8C028', cx = o.cx ?? W / 2;
  const ey = o.echoY ?? 330, qy = o.qy ?? 760, cy = o.ctaY ?? 1180, sy = o.subY ?? 1385;
  let [mx, my, ms] = o.mascot || [860, 1440, .85];
  if (o.sub && !o.mascot) {                     // a long sub line: the ticket steps down and shrinks, never over the words (Harish, 2 Dec)
    ctx.save(); setFont(ctx, o.subSize || 44, o.subFamily || 'Inter', 700); const sw = ctx.measureText(o.sub).width; ctx.restore();
    if (cx + sw / 2 > mx - ms * 125 - 16) { ms = .7; my = sy + (o.subSize || 44) / 2 + 14 + ms * 80 + 8; }
  }
  if (o.echo) {
    const a = ep(lt, .05, .5);
    txt(ctx, o.echo, cx, ey - (1 - a) * 30, { size: o.echoSize || 34, weight: 800, ls: .14, color: rgba('#ffffff', .75 * a) });
    ctx.fillStyle = rgba(acc, .9 * a); ctx.fillRect(cx - 60 * a, ey + 30, 120 * a, 5);
  }
  (o.question || []).forEach((line, k) => {
    wordsIn(ctx, line.text, cx, qy + k * 132, lt - .25 - k * .22, { size: line.size || 112, family: 'Anton', weight: 400, color: line.color || '#fff', stagger: .07, rise: 70, glow: line.glow });
  });
  const pt = .95 + (o.question || []).length * .2, bp = beatPulse(env, t, 5);
  // No ask (Harish, 3 Dec; Meta's recommendation rules: asking for tags, shares, comments or votes keeps a reel from
  // non-followers). The pill carries information (o.note: "IN CINEMAS 4 DEC"); an old plan's o.cta still draws, and
  // the plan check refuses one with an ask in it.
  const chip = o.note || o.cta;
  if (lt > pt && chip) {
    ctx.save(); ctx.translate(cx, cy); const s = 1 + bp * .06; ctx.scale(s, s);
    pill(ctx, chip, 0, 0, lt - pt, { size: 44, bg: acc, color: '#0A0F18', glow: rgba(acc, .8), ls: .08 });
    ctx.restore();
    ring(ctx, cx, cy, lt - pt - .05, { color: acc, r0: 60, r1: 460, w: 10, alpha: .6 });
  }
  if (o.sub) wordsIn(ctx, o.sub, cx, sy, lt - pt - .3, { size: o.subSize || 44, weight: 700, family: o.subFamily || 'Inter', color: rgba('#ffffff', .88), stagger: .05, rise: 30 });
  handle(env, ctx, lt - pt - .45, cx, o.handleY ?? cy + 100, acc);
  mascot(ctx, mx, my, ms, t, ep(lt, pt + .2, pt + .8, E.outBack));
}

// ---------------------------------------------------------------- the page name on every reel's end (brand sign-off)
export function handle(env, ctx, lt, x, y, acc = '#F8C028', size = 48) {
  if (lt < 0) return;
  const name = (env.plan.brand && env.plan.brand.handle) || '@inikki_reels';
  const chars = [...name], n = Math.max(1, Math.floor(chars.length * clamp(lt / .5)));
  const shown = chars.slice(0, n).join('');
  setFont(ctx, size, 'Inter', 900, .02); const full = ctx.measureText(name).width;
  ctx.save();
  ctx.shadowColor = rgba(acc, .6); ctx.shadowBlur = 24;
  txt(ctx, shown, x - full / 2, y, { size, weight: 900, ls: .02, color: '#fff', align: 'left' });
  ctx.shadowBlur = 0; ctx.shadowColor = 'transparent';
  const u = ep(lt, .35, .8, E.inOutCubic);
  ctx.fillStyle = acc; ctx.fillRect(x - full / 2, y + 14, full * u, 5);
  ctx.restore();
}

// ---------------------------------------------------------------- "TURN SOUND ON": for reels with a voice, so no one misses it
export function soundOn(ctx, lt, x, y, o = {}) {
  const at = o.at ?? .05, until = o.until ?? 3.0;
  const a = life(lt, at, until, .25, .35);
  if (a <= 0) return;
  const p = ep(lt, at, at + .4, E.outBack), acc = o.accent || '#F8C868';
  const label = o.label || 'TURN SOUND ON';
  setFont(ctx, 36, 'Inter', 900, .12); const tw = ctx.measureText(label).width;
  const w = tw + 140, h = 80;
  ctx.save(); ctx.translate(x, y); ctx.scale(p, p); ctx.globalAlpha = a;
  ctx.shadowColor = 'rgba(0,0,0,.55)'; ctx.shadowBlur = 30;
  rrect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.fillStyle = o.bg || 'rgba(8,9,12,.86)'; ctx.fill();
  ctx.shadowBlur = 0; ctx.shadowColor = 'transparent';
  ctx.lineWidth = 3; ctx.strokeStyle = acc; ctx.stroke();
  const sx = -w / 2 + 50; ctx.fillStyle = acc;
  ctx.beginPath(); ctx.moveTo(sx - 18, -10); ctx.lineTo(sx - 7, -10); ctx.lineTo(sx + 7, -23); ctx.lineTo(sx + 7, 23); ctx.lineTo(sx - 7, 10); ctx.lineTo(sx - 18, 10); ctx.closePath(); ctx.fill();
  ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.strokeStyle = acc;
  for (let k = 0; k < 3; k++) {
    const ph = ((lt * 1.7 - k * .24) % 1 + 1) % 1;
    ctx.globalAlpha = a * (1 - ph * .85);
    ctx.beginPath(); ctx.arc(sx + 9, 0, 12 + k * 9 + ph * 5, -.85, .85); ctx.stroke();
  }
  ctx.globalAlpha = a;
  txt(ctx, label, sx + 44 + tw / 2, 13, { size: 36, weight: 900, ls: .12, color: '#fff' });
  ctx.restore(); ctx.globalAlpha = 1;
}

// ---------------------------------------------------------------- subtitles: Tamil + Tanglish, synced to the voice
// Two lines on a soft plate; the word being spoken lights up. Chunks break at sentence marks or every 4 words.
function chunks(words, ta, tg) {
  const out = []; let cur = null;
  words.forEach((w, k) => {
    if (!cur) cur = { idx: [], start: w.t };
    cur.idx.push(k);
    const raw = (ta[k] || w.w), endMark = /[.?!]$/.test(raw) || (/,$/.test(raw) && cur.idx.length >= 2);
    if (endMark || cur.idx.length >= 4 || k === words.length - 1) {
      const last = words[cur.idx[cur.idx.length - 1]];
      out.push({ ...cur, end: last.t + last.d });
      cur = null;
    }
  });
  const clean = x => (x || '').replace(/[.,]+$/, '');
  return out.map(c => ({ ...c, ta: c.idx.map(k => clean(ta[k] || words[k].w)), tg: c.idx.map(k => clean(tg[k] || '')) }));
}
// Harish, 3 Dec: an ask said in an older take is cut out of the sound (engine/render/audio.py drop_words, "voice_drop");
// the subtitles drop the same words, from the Tamil and the Tanglish line alike (they run word for word).
function heard(ps) {
  const ta = (ps.voice || '').split(/\s+/), tg = (ps.voice_tg || '').split(/\s+/), gone = new Set();
  for (const d of ps.voice_drop || []) {
    const P = String(d.ta || '').split(/\s+/).filter(Boolean);
    for (let a = 0; P.length && a + P.length <= ta.length; a++)
      if (P.every((w, k) => ta[a + k] === w)) { for (let k = 0; k < P.length; k++) gone.add(a + k); break; }
  }
  const keep = (arr) => arr.filter((_, k) => !gone.has(k));
  return [keep(ta), keep(tg)];
}
export function subtitles(env, ctx, t, o) {
  const S = env.tl.screens;
  for (let si = 0; si < S.length; si++) {
    const sc = S[si], words = sc.words || [];
    if (!words.length || t < words[0].t - .1 || t > (sc.voice_end ?? sc.end) + .3) continue;
    const ps = env.plan.screens[si];
    const list = env.memo('subs:' + si, () => { const [ta, tg] = heard(ps); return chunks(words, ta, tg); });
    let c = null; for (const ch of list) if (t >= ch.start - .08) c = ch;
    if (!c) return;
    const cx = o.cx ?? W / 2, y = o.y ?? 1415, maxW = o.maxW ?? 840;
    const p = ep(t, c.start - .08, c.start + .12, E.outCubic);
    let taS = o.taSize || 50, tgS = o.tgSize || 39;
    const measure = (arr, size, fam, wt, ls) => { setFont(ctx, size, fam, wt, ls); const sp = size * .42; return { ws: arr.map(w => ctx.measureText(w).width), sp }; };
    let A = measure(c.ta, taS, 'Noto Sans Tamil', 700, 0), B = measure(c.tg, tgS, 'Inter', 800, .01);
    const total = m => m.ws.reduce((a, b) => a + b, 0) + m.sp * (m.ws.length - 1);
    const scale = Math.min(1, (maxW - 64) / Math.max(total(A), total(B)));
    if (scale < 1) { taS *= scale; tgS *= scale; A = measure(c.ta, taS, 'Noto Sans Tamil', 700, 0); B = measure(c.tg, tgS, 'Inter', 800, .01); }
    const pw = Math.max(total(A), total(B)) + 70, ph = taS + tgS + 70;
    ctx.save(); ctx.translate(0, (1 - p) * 18); ctx.globalAlpha = p;
    ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 30;
    rrect(ctx, cx - pw / 2, y - ph / 2, pw, ph, 24); ctx.fillStyle = 'rgba(6,7,10,.72)'; ctx.fill();
    ctx.shadowBlur = 0; ctx.shadowColor = 'transparent';
    ctx.lineWidth = 2; ctx.strokeStyle = rgba(o.accent || '#F8C868', .35); ctx.stroke();
    const lineY = [y - ph / 2 + 32 + taS * .78, y + ph / 2 - 30];
    [[c.ta, A, taS, 'Noto Sans Tamil', 700, 0], [c.tg, B, tgS, 'Inter', 800, .01]].forEach(([arr, m, size, fam, wt, ls], li) => {
      let x = cx - total(m) / 2;
      arr.forEach((w, k) => {
        const wd = words[c.idx[k]], on = t >= wd.t - .03 && t < wd.t + wd.d + .06, done = t >= wd.t + wd.d;
        const col = on ? (o.accent || '#F8C868') : (done || li === 1 ? '#FFFFFF' : 'rgba(255,255,255,.72)');
        const bump = on ? 1 + .035 * Math.exp(-(t - wd.t) * 9) : 1;
        ctx.save(); ctx.translate(x + m.ws[k] / 2, lineY[li]); ctx.scale(bump, bump);
        txt(ctx, w, 0, 0, { size, family: fam, weight: wt, ls, color: col, alpha: li === 1 && !on ? .9 : 1 });
        ctx.restore();
        x += m.ws[k] + m.sp;
      });
    });
    ctx.restore(); ctx.globalAlpha = 1;
    return;
  }
}

// ---------------------------------------------------------------- label pin: a dot on the picture + a drawn line + a label
export function labelPin(ctx, lt, px, py, lx, ly, text, o = {}) {
  if (lt < 0) return;
  const acc = o.color || '#F8C868';
  const pd = ep(lt, 0, .25, E.outBack), pl = ep(lt, .1, .55, E.inOutCubic), pt = ep(lt, .45, .8, E.outBack);
  const pulse = .5 + .5 * Math.sin(lt * 6);
  ctx.save();
  ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = .5 * pulse * pd;
  ctx.fillStyle = acc; ctx.beginPath(); ctx.arc(px, py, 26 + 10 * pulse, 0, 7); ctx.fill();
  ctx.restore();
  ctx.fillStyle = acc; ctx.beginPath(); ctx.arc(px, py, 12 * pd, 0, 7); ctx.fill();
  ctx.strokeStyle = acc; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(px, py);
  const mx = lerp(px, lx, .0), my = ly; ctx.lineTo(lerp(px, mx, pl), lerp(py, my, pl));
  if (pl >= 1) ctx.lineTo(lerp(mx, lx, ep(lt, .55, .7)), my);
  ctx.stroke();
  if (pt > 0) {
    setFont(ctx, o.size || 44, 'Inter', 900, .06); const tw = ctx.measureText(text).width, bw = tw + 48, bh = (o.size || 44) * 1.6;
    const bx = o.align === 'right' ? lx - bw : lx;
    ctx.save(); ctx.translate(bx + bw / 2, ly); ctx.scale(pt, pt);
    ctx.fillStyle = o.bg || 'rgba(8,9,12,.82)'; ctx.beginPath(); ctx.roundRect(-bw / 2, -bh / 2, bw, bh, 12); ctx.fill();
    ctx.strokeStyle = acc; ctx.lineWidth = 3; ctx.stroke();
    txt(ctx, text, 0, (o.size || 44) * .36, { size: o.size || 44, weight: 900, ls: .06, color: '#fff' });
    ctx.restore();
  }
}

// ---------------------------------------------------------------- particles that gather into a shape (text or symbol)
export function shapePoints(env, key, text, size, family = 'Anton', step = 12) {
  return env.memo('pts:' + key, () => {
    const c = makeCanvas(W, H), x = c.getContext('2d');
    x.fillStyle = '#fff'; x.font = `400 ${size}px "${family}"`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(text, W / 2, H / 2);
    const d = x.getImageData(0, 0, W, H).data, pts = [];
    for (let y = 0; y < H; y += step) for (let xx = 0; xx < W; xx += step) if (d[(y * W + xx) * 4 + 3] > 140) pts.push([xx - W / 2, y - H / 2]);
    return pts;
  });
}
export function assemble(env, ctx, lt, pts, cx, cy, o = {}) {
  if (lt < 0) return;
  const r = rng(o.seed || 5), col = o.color || '#F8C868', spr = tint(env, col);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const flip = o.flip ? Math.cos(Math.PI * ep(lt, o.flip, o.flip + .6, E.inOutCubic) * 2) : 1;
  for (const [tx, ty] of pts) {
    const sx = (o.from ? o.from[0] : cx) + (r() - .5) * (o.spread || 1600), sy = (o.from ? o.from[1] : cy) + (r() - .5) * (o.spread || 1600) * .8;
    const delay = r() * (o.stagger ?? .6), p = E.outExpo(prog(lt, delay, delay + (o.d || 1.1)));
    const jit = Math.sin(lt * 3 + tx * .05) * 2;
    const x = lerp(sx, cx + tx * flip, p) + jit, y = lerp(sy, cy + ty, p);
    const s = (o.size || 9) * (0.7 + .6 * r());
    ctx.globalAlpha = clamp(p * 1.5) * (o.alpha ?? .9);
    ctx.drawImage(spr, x - s, y - s, s * 2, s * 2);
  }
  ctx.restore(); ctx.globalAlpha = 1;
}

// ---------------------------------------------------------------- number that rolls up (counter_rollup)
export function rollNumber(ctx, value, lt, d, x, y, o = {}) {
  const p = E.outExpo(prog(lt, 0, d)), v = value * p;
  const dec = o.decimals || 0, s = (o.prefix || '') + v.toFixed(dec) + (o.suffix || '');
  txt(ctx, s, x, y, { size: o.size || 220, family: o.family || 'Anton', weight: 400, color: o.color || '#fff', glow: o.glow, glowBlur: 40, align: o.align || 'center', ls: o.ls || 0 });
  return p;
}

// ---------------------------------------------------------------- chips that pop in one after another
export function chipsRow(ctx, items, x, y, lt, o = {}) {
  setFont(ctx, o.size || 36, 'Inter', 800, .06);
  const gap = o.gap || 20, ws = items.map(s => ctx.measureText(s).width + (o.size || 36) * 1.4);
  const total = ws.reduce((a, b) => a + b, 0) + gap * (items.length - 1);
  let cx = x - total / 2;
  items.forEach((s, k) => { pill(ctx, s, cx + ws[k] / 2, y, lt - k * (o.stagger ?? .12), o); cx += ws[k] + gap; });
}

// ---------------------------------------------------------------- the subtitle band (Harish, 4 Dec: every reel speaks)
// A voiced reel keeps the bottom band (about y 1383 to 1541) for its subtitles only. lifted() wraps a screen's draw so its
// content shrinks toward the top (LIFT_K around LIFT_TOP) and ends above the band; fullFrame() draws a background inside a
// lifted screen at full size. Same numbers as the bulletin look (AGENT.md 5.10 #15).
export const SUB_BAND_Y = 1462;
const LIFT_K = .86, LIFT_TOP = 330;
export const voiced = env => !!(env.plan.voice && env.plan.voice.on && env.plan.subtitles !== false);
export function lifted(env, draw) {
  if (!voiced(env)) return draw;
  return (ctx, lt, t) => {
    env._lift = true; ctx.save();
    ctx.translate(W / 2, LIFT_TOP); ctx.scale(LIFT_K, LIFT_K); ctx.translate(-W / 2, -LIFT_TOP);
    try { draw(ctx, lt, t); } finally { ctx.restore(); env._lift = false; }
  };
}
export function fullFrame(env, ctx, fn) {
  if (!env._lift) return fn();
  ctx.save(); ctx.translate(W / 2, LIFT_TOP); ctx.scale(1 / LIFT_K, 1 / LIFT_K); ctx.translate(-W / 2, -LIFT_TOP);
  try { return fn(); } finally { ctx.restore(); }
}
