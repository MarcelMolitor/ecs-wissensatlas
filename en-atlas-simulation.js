/* English atlas adapter. Simulation equations and configuration extracted from German index.html blob d8dc28717651215231aa29a47703db7f756f7467. Educational model; not measured pharmacology. */
(()=>{'use strict';
const $=id=>document.getElementById(id);if(!$('atlas-simulation'))return;
const configs={"aea":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true},
"2ag":{scene:'syn',endo:'2ag',enzyme:'MAGL'},
"thc":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'thc',max:6,every:.4,from:'edge'}},
"cbd":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,cbd:true,extra:{type:'cbd',max:5,every:.5,from:'post'}},
"zyn":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,cbd:true,extra:{type:'cbd',max:5,every:.5,from:'post'}},
"cbda":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'cbda',max:6,every:.55,from:'edge'}},
"cbc":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'cbc',max:6,every:.5,from:'edge'}},
"pet":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'pet',max:6,every:.45,from:'edge'}},
"bcp":{scene:'cb2'},
"pea":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'pea',max:6,every:.8,from:'post',cont:true}},
"oea":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'oea',max:6,every:.8,from:'post',cont:true}},
"inh":{scene:'syn',endo:'aea',enzyme:'FAAH',extra:{type:'inh',max:2,every:.8,from:'post'}},
"magl":{scene:'syn',endo:'2ag',enzyme:'MAGL',extra:{type:'maglh',max:2,every:.8,from:'edge'}},
"rim":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'rim',max:6,every:.6,from:'edge'}},
"cbg":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'cbg',max:10,every:.4,from:'edge'}},
"cbn":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'cbn',max:10,every:.4,from:'edge'}},
"thcv":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'thcv',max:8,every:.5,from:'edge'}},
"thcp":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'thc',max:6,every:.35,from:'edge'}},
"cbdv":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'cbdv',max:6,every:.5,from:'edge'}},
"mtz":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'mtz',max:6,every:.6,from:'post'}},
"prop":{scene:'syn',endo:'aea',enzyme:'FAAH',extra:{type:'inh',max:2,every:.8,from:'post'}},
"lena":{scene:'cb2'},
"olo":{scene:'cb2'},
"nab":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'nab',max:6,every:.45,from:'edge'}},
"dro":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'thc',max:6,every:.6,from:'edge'}},
"nbx":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'thc',max:6,every:.5,from:'edge'}},
"ver":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'thc',max:6,every:.6,from:'edge'}},
"flos":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'thc',max:6,every:.4,from:'edge'}},
"nim":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'nim',max:5,every:.7,from:'edge'}},
"mon":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'mon',max:6,every:.6,from:'edge'}},
"aef":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true},
"apap":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'apap',max:6,every:.6,from:'post'}},
"syn":{scene:'syn',endo:'aea',enzyme:'FAAH',gen:true,extra:{type:'syn',max:7,every:.3,from:'edge'}}};
const GEN = {CC:.9, CA:.62, AA:.38};
const AG = {aea:.7, '2ag':1, thc:.7, nab:.75, syn:1, cbn:.3, cbg:.3, thcv:0, rim:0, mon:0, am404:.35};
const BIND = {thc:[5,3], nab:[5,3], syn:[9,4], cbn:[1.1,.6], cbg:[1.1,.6], thcv:[2.5,1.2], am404:[1.2,.6]};
const PERM = {rim:1, mon:1, nim:1};
const DOSES = [['Low', .35], ['Medium', 1], ['High', 2]];
let doseIdx = 1;
const DOSE = () => DOSES[doseIdx][1];
const agw = t => t === 'thcv' ? (doseIdx === 2 ? .3 : 0) : (AG[t] || 0);

let cur={id:'aea',sim:configs.aea},genotype='CC',running=!matchMedia('(prefers-reduced-motion: reduce)').matches;
/* ---------- Synapse / cell simulation ---------- */
const cv = $('cv'); let ctx = cv.getContext('2d');
const W = 600, H = 380, CAP = 40;
let sim, C = {}, FONT = 12;
function readColors(){
  const cs = getComputedStyle(document.documentElement);
  ['bg','surface','ink','muted','line','cb1','cb2','endo','thc','cbd','block','pea','nt','enzyme','cyto','cbn','cbg','thcv','cbdv','apap','cbc','pet','cbda','oea','mtz','cell-pre','cell-post'].forEach(k => C[k] = cs.getPropertyValue('--' + k).trim());
}
readColors();
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', readColors);
new MutationObserver(readColors).observe(document.documentElement, {attributes:true, attributeFilter:['data-theme']});

function size(){
  const w = $('canvasWrap').clientWidth, h = w * H / W, dpr = window.devicePixelRatio || 1;
  cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); cv.style.height = h + 'px';
  ctx.setTransform(dpr * w / W, 0, 0, dpr * w / W, 0, 0);
  FONT = Math.round(Math.min(22, Math.max(12, 10.5 * W / Math.max(w, 1))));
  if(sim){if(cur.sim.scene==='cb2')drawCB2();else drawSyn()}
}
new ResizeObserver(size).observe($('canvasWrap'));

const R = Math.random;
function resetSim(){
  const cfg = cur.sim;
  sim = {t:0, cfg, mols:[], nts:[], fx:[], flash:[], fuse:[], cyto:[], relAcc:0, relRate:6, actS:0, spawnT:0, spawned:0, cytoAcc:0};
  if (cfg.scene === 'cb2'){
    sim.recs = Array.from({length:8}, (_, i) => { const a = i / 8 * Math.PI * 2 + .2; return {a, x:300 + Math.cos(a) * 104, y:195 + Math.sin(a) * 104, occ:null}; });
  } else {
    sim.recs = [190, 262, 338, 410].map(x => ({x, y:140, occ:null, block:false}));
    sim.enz = cfg.enzyme === 'MAGL' ? {x:455, y:78, busy:0, blocked:false} : {x:440, y:305, busy:0, blocked:false};
  }
}
function moveTo(m, tx, ty, dt, sp){
  const dx = tx - m.x, dy = ty - m.y, d = Math.hypot(dx, dy);
  if (d < 3) return true;
  const s = Math.min(d, sp * dt);
  m.x += dx / d * s + Math.sin(sim.t * 7 + m.ph) * .5;
  m.y += dy / d * s + Math.cos(sim.t * 6 + m.ph) * .5;
  return false;
}
function freeRec(){ const f = sim.recs.filter(r => !r.occ); return f.length ? f[Math.floor(R() * f.length)] : null; }
function wander(m, t){ m.state = 'wander'; m.wt = t || .5; m.tx = 130 + R() * 340; m.ty = 152 + R() * 46; }
function enzEff(){
  const c = sim.cfg;
  if (c.enzyme === 'MAGL') return .85;
  return (c.gen ? GEN[genotype] : GEN.CC) * (c.cbd && sim.spawned > 0 ? Math.max(.15, 1 - .5 * DOSE()) : 1);
}
function burst(x, y, col){ sim.fx.push({x, y, t:0, col}); }

function stepSyn(dt){
  const s = sim, c = s.cfg, e = s.enz;
  s.t += dt;
  let ag = 0; s.recs.forEach(r => { if (r.occ) ag += agw(r.occ.type); });
  s.actS += (ag / s.recs.length - s.actS) * Math.min(1, dt * 2.5);

  // extra substance spawning
  if (c.extra){
    s.spawnT += dt;
    const present = s.mols.filter(m => m.type === c.extra.type).length;
    const mx = Math.max(1, Math.round(c.extra.max * DOSE()));
    const can = c.extra.cont ? present < mx : s.spawned < mx;
    if (can && s.spawnT >= c.extra.every){
      s.spawnT = 0; s.spawned++;
      const m = {type:c.extra.type, ph:R() * 6, state:'seek'};
      if (c.extra.from === 'edge'){ m.x = R() < .5 ? -6 : W + 6; m.y = 165 + R() * 25; }
      else { m.x = 470 + R() * 60; m.y = 372; }
      s.mols.push(m);
    }
  }
  if (e) e.busy = Math.max(0, e.busy - dt);

  // neurotransmitter release
  s.relRate = 6 * (1 - .85 * s.actS);
  s.relAcc += s.relRate * dt;
  while (s.relAcc >= 1){ s.relAcc -= 1; const x = 205 + R() * 210; s.nts.push({x, y:144, vy:70 + R() * 30}); s.fuse.push({x, t:0}); }
  const endoN = s.mols.filter(m => m.type === 'aea' || m.type === '2ag').length;
  s.nts.forEach(n => {
    n.y += n.vy * dt;
    if (n.y >= 206){
      n.dead = true; s.flash.push({x:n.x, t:0});
      if (endoN < CAP && R() < (c.endo === '2ag' ? .24 : .2)) s.mols.push({type:c.endo, x:n.x, y:216, ph:R() * 6, state:'seek'});
    }
  });

  s.mols.forEach(m => {
    const endo = m.type === 'aea' || m.type === '2ag';
    if (endo){
      if (m.state === 'seek'){
        if (!m.rec){ m.rec = freeRec(); if (!m.rec){ wander(m); return; } }
        if (moveTo(m, m.rec.x, 160, dt, 85)){
          if (!m.rec.occ){ m.rec.occ = m; m.state = 'bound'; m.bt = m.type === '2ag' ? 1 + R() * .4 : 1.4 + R() * .6; m.x = m.rec.x; m.y = 160; }
          else { m.rec = null; m.state = 'toEnz'; m.ox = (R() - .5) * 26; m.oy = (R() - .5) * 20; }
        }
      } else if (m.state === 'bound'){
        m.bt -= dt;
        if (m.bt <= 0){ m.rec.occ = null; m.rec = null; m.state = 'toEnz'; m.ox = (R() - .5) * 26; m.oy = (R() - .5) * 20; }
      } else if (m.state === 'wander'){
        moveTo(m, m.tx, m.ty, dt, 55); m.wt -= dt;
        if (m.wt <= 0){ m.rec = null; if (R() < .55) m.state = 'seek'; else { m.state = 'toEnz'; m.ox = (R() - .5) * 26; m.oy = (R() - .5) * 20; } }
      } else if (m.state === 'toEnz'){
        if (moveTo(m, e.x + m.ox, e.y + m.oy, dt, 75)){
          if (e.blocked || e.busy > 0) wander(m, .3);
          else if (R() < enzEff()){ m.dead = true; burst(m.x, m.y, C.endo); }
          else { m.state = 'seek'; m.rec = null; }
        }
      }
    } else if (BIND[m.type] || PERM[m.type]){
      if (m.state === 'seek'){
        if (!m.rec){ m.rec = freeRec(); if (!m.rec){ wander(m, .8); return; } }
        if (moveTo(m, m.rec.x, 160, dt, 80)){
          if (!m.rec.occ){ m.rec.occ = m; m.x = m.rec.x; m.y = 160; if (PERM[m.type]){ m.state = 'block'; m.rec.block = true; } else { m.state = 'bound'; m.bt = BIND[m.type][0] + R() * BIND[m.type][1]; } }
          else { m.rec = null; wander(m, .7); }
        }
      } else if (m.state === 'bound'){
        m.bt -= dt; if (m.bt <= 0){ m.rec.occ = null; m.rec = null; wander(m, .4); }
      } else if (m.state === 'wander'){
        moveTo(m, m.tx, m.ty, dt, 50); m.wt -= dt; if (m.wt <= 0){ m.state = 'seek'; m.rec = null; }
      }
    } else if (m.type === 'inh' || m.type === 'maglh'){
      if (m.state === 'seek'){ m.ox = m.ox ?? (sim.mols.indexOf(m) % 2 ? -7 : 7); if (moveTo(m, e.x + m.ox, e.y - 2, dt, 70)){ m.state = 'sit'; e.blocked = true; } }
    } else if (m.type === 'pea' || m.type === 'oea'){
      if (m.state === 'seek'){
        if (moveTo(m, e.x, e.y, dt, 60)){
          if (e.busy <= 0 && !e.blocked){ e.busy = 1.6; m.state = 'on'; m.hold = 1.6; }
          else { m.state = 'orbit'; m.oa = R() * 6.28; m.ot = .8 + R() * .6; }
        }
      } else if (m.state === 'on'){
        m.hold -= dt; m.x = e.x; m.y = e.y; if (m.hold <= 0){ m.dead = true; burst(m.x, m.y, C.pea); }
      } else if (m.state === 'orbit'){
        m.oa += dt * 1.6; m.ot -= dt; moveTo(m, e.x + Math.cos(m.oa) * 28, e.y + Math.sin(m.oa) * 22, dt, 80); if (m.ot <= 0) m.state = 'seek';
      }
    } else if (m.type === 'apap' || m.type === 'mtz'){
      if (moveTo(m, e.x, e.y, dt, 65)){ m.type = 'am404'; m.state = 'seek'; m.rec = null; e.busy = Math.max(e.busy, .5); burst(m.x, m.y, C.apap); }
    } else if (m.type === 'cbdv'){
      if (m.state !== 'wander') wander(m, 1 + R());
      moveTo(m, m.tx, m.ty, dt, 40); m.wt -= dt; if (m.wt <= 0) wander(m, 1 + R());
    } else if (m.type === 'cbd' || m.type === 'cbc' || m.type === 'cbda'){
      m.oa = (m.oa ?? R() * 6.28) + dt * .9;
      moveTo(m, e.x + Math.cos(m.oa) * 30, e.y + Math.sin(m.oa) * 24, dt, 70);
    }
  });
  s.mols = s.mols.filter(m => !m.dead);
  s.nts = s.nts.filter(n => !n.dead);
  s.fx.forEach(f => f.t += dt); s.fx = s.fx.filter(f => f.t < .6);
  s.flash.forEach(f => f.t += dt); s.flash = s.flash.filter(f => f.t < .35);
  s.fuse.forEach(f => f.t += dt); s.fuse = s.fuse.filter(f => f.t < .3);
}

function stepCB2(dt){
  const s = sim; s.t += dt;
  let ag = 0; s.recs.forEach(r => { if (r.occ) ag++; });
  s.actS += (ag / s.recs.length - s.actS) * Math.min(1, dt * 2);
  s.spawnT += dt;
  if (s.spawned < Math.max(1, Math.round(10 * DOSE())) && s.spawnT > .55){
    s.spawnT = 0; s.spawned++;
    const side = Math.floor(R() * 4), m = {type:'bcp', ph:R() * 6, state:'seek'};
    if (side === 0){ m.x = R() * W; m.y = -6; } else if (side === 1){ m.x = W + 6; m.y = R() * H; } else if (side === 2){ m.x = R() * W; m.y = H + 6; } else { m.x = -6; m.y = R() * H; }
    s.mols.push(m);
  }
  s.mols.forEach(m => {
    if (m.state === 'seek'){
      if (!m.rec){ m.rec = freeRec(); if (!m.rec){ m.state = 'drift'; m.wt = .8; m.tx = 60 + R() * 480; m.ty = 30 + R() * 320; return; } }
      const tx = 300 + Math.cos(m.rec.a) * 117, ty = 195 + Math.sin(m.rec.a) * 117;
      if (moveTo(m, tx, ty, dt, 75)){
        if (!m.rec.occ){ m.rec.occ = m; m.state = 'bound'; m.bt = 3.5 + R() * 2; }
        else { m.rec = null; m.state = 'drift'; m.wt = .6; m.tx = 60 + R() * 480; m.ty = 30 + R() * 320; }
      }
    } else if (m.state === 'bound'){
      m.bt -= dt; if (m.bt <= 0){ m.rec.occ = null; m.rec = null; m.state = 'drift'; m.wt = .5; m.tx = 60 + R() * 480; m.ty = 30 + R() * 320; }
    } else if (m.state === 'drift'){
      moveTo(m, m.tx, m.ty, dt, 50); m.wt -= dt; if (m.wt <= 0) m.state = 'seek';
    }
  });
  s.relRate = 5 * (1 - .8 * s.actS);
  s.cytoAcc += s.relRate * dt;
  while (s.cytoAcc >= 1){ s.cytoAcc -= 1; const a = R() * 6.28; s.cyto.push({x:300 + Math.cos(a) * 106, y:195 + Math.sin(a) * 106, vx:Math.cos(a) * 55, vy:Math.sin(a) * 55, rot:R() * 6}); }
  s.cyto.forEach(k => { k.x += k.vx * dt; k.y += k.vy * dt; k.rot += dt * 2; if (k.x < -10 || k.x > W + 10 || k.y < -10 || k.y > H + 10) k.dead = true; });
  s.cyto = s.cyto.filter(k => !k.dead);
}

/* ---------- Drawing ---------- */
const COL = {aea:'endo', '2ag':'endo', thc:'thc', nab:'thc', syn:'block', rim:'block', mon:'block', inh:'block', pea:'pea', cbd:'cbd', bcp:'cb2', cbn:'cbn', cbg:'cbg', thcv:'thcv', maglh:'block', nim:'block', cbdv:'cbdv', apap:'apap', am404:'apap', cbc:'cbc', pet:'pet', cbda:'cbda', oea:'oea', mtz:'mtz'};
function mol(m){
  const col = C[COL[m.type]];
  ctx.fillStyle = col; ctx.strokeStyle = col; ctx.lineWidth = 2;
  ctx.beginPath();
  if (m.type === 'thc' || m.type === 'nab' || m.type === 'syn' || m.type === 'pet'){ ctx.moveTo(m.x, m.y - 6); ctx.lineTo(m.x + 6, m.y); ctx.lineTo(m.x, m.y + 6); ctx.lineTo(m.x - 6, m.y); ctx.closePath(); ctx.fill(); }
  else if (m.type === 'rim' || m.type === 'mon' || m.type === 'inh' || m.type === 'maglh' || m.type === 'thcv'){ ctx.rect(m.x - 5, m.y - 5, 10, 10); ctx.fill(); }
  else if (m.type === 'pea' || m.type === 'oea'){ ctx.moveTo(m.x, m.y - 6); ctx.lineTo(m.x + 6, m.y + 5); ctx.lineTo(m.x - 6, m.y + 5); ctx.closePath(); ctx.fill(); }
  else if (m.type === 'cbd' || m.type === 'cbc' || m.type === 'cbda'){ ctx.arc(m.x, m.y, 5, 0, 6.29); ctx.stroke(); }
  else if (m.type === 'cbdv'){ ctx.rect(m.x - 4.5, m.y - 4.5, 9, 9); ctx.stroke(); }
  else if (m.type === 'apap' || m.type === 'mtz'){ ctx.moveTo(m.x, m.y + 6); ctx.lineTo(m.x + 6, m.y - 5); ctx.lineTo(m.x - 6, m.y - 5); ctx.closePath(); ctx.fill(); }
  else if (m.type === 'bcp'){ for (let i = 0; i < 6; i++){ const a = i / 6 * 6.283; ctx.lineTo(m.x + Math.cos(a) * 6, m.y + Math.sin(a) * 6); } ctx.closePath(); ctx.fill(); }
  else { ctx.arc(m.x, m.y, 4.5, 0, 6.29); ctx.fill(); }
}
function text(t, x, y, col, al){ ctx.fillStyle = col || C.muted; ctx.font = '500 ' + FONT + 'px "IBM Plex Mono", ui-monospace, monospace'; ctx.textAlign = al || 'left'; ctx.fillText(t, x, y); }

function drawSyn(){
  const s = sim, e = s.enz;
  ctx.clearRect(0, 0, W, H);
  // presynaptic
  ctx.fillStyle = C['cell-pre']; ctx.strokeStyle = C.line; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(90, -4); ctx.lineTo(90, 90); ctx.quadraticCurveTo(90, 140, 140, 140); ctx.lineTo(460, 140); ctx.quadraticCurveTo(510, 140, 510, 90); ctx.lineTo(510, -4); ctx.fill(); ctx.stroke();
  // postsynaptic
  ctx.fillStyle = C['cell-post'];
  ctx.beginPath(); ctx.moveTo(60, 384); ctx.lineTo(60, 260); ctx.quadraticCurveTo(60, 210, 110, 210); ctx.lineTo(490, 210); ctx.quadraticCurveTo(540, 210, 540, 260); ctx.lineTo(540, 384); ctx.fill(); ctx.stroke();
  text('Presynaptic neuron', 108, 26);
  text('Postsynaptic neuron', 80, 368);
  text('Cleft', 16, 180);
  // vesicles
  [[230,62],[272,90],[312,56],[352,88],[392,62]].forEach(([x, y]) => {
    ctx.fillStyle = C.surface; ctx.strokeStyle = C.nt; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.arc(x, y, 13, 0, 6.29); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.nt; for (let i = 0; i < 4; i++){ ctx.beginPath(); ctx.arc(x + Math.cos(i * 1.6) * 6, y + Math.sin(i * 1.6) * 6, 2, 0, 6.29); ctx.fill(); }
  });
  s.fuse.forEach(f => { ctx.strokeStyle = C.nt; ctx.globalAlpha = 1 - f.t / .3; ctx.beginPath(); ctx.arc(f.x, 140, 6 + f.t * 20, Math.PI, 0); ctx.stroke(); ctx.globalAlpha = 1; });
  // glutamate receptors
  for (let x = 205; x <= 415; x += 30){
    const hit = s.flash.some(f => Math.abs(f.x - x) < 15);
    ctx.fillStyle = hit ? C.ink : C.nt; ctx.fillRect(x - 5, 211, 10, 7);
  }
  // CB1
  s.recs.forEach((r, i) => {
    const w = r.occ ? agw(r.occ.type) : 0, agon = w > 0;
    ctx.fillStyle = C.line; ctx.beginPath(); ctx.roundRect ? ctx.roundRect(r.x - 8, 136, 16, 18, 4) : ctx.rect(r.x - 8, 136, 16, 18); ctx.fill();
    if (r.occ){
      ctx.globalAlpha = agon ? .35 + .65 * w : (r.block ? 1 : .6);
      ctx.fillStyle = agon ? C.cb1 : C.block;
      ctx.beginPath(); ctx.roundRect ? ctx.roundRect(r.x - 8, 136, 16, 18, 4) : ctx.rect(r.x - 8, 136, 16, 18); ctx.fill();
      ctx.globalAlpha = 1;
    }
    if (agon){ ctx.strokeStyle = C.cb1; ctx.globalAlpha = .35; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(r.x, 145, 12 + w * 6 + Math.sin(s.t * 6) * 2, 0, 6.29); ctx.stroke(); ctx.globalAlpha = 1; }
    if (i === 0) text('CB1', r.x - 30, 128, C.cb1, 'left');
  });
  // enzyme
  ctx.fillStyle = e.blocked ? C.line : C.enzyme;
  const open = e.blocked ? .15 : .35 + Math.abs(Math.sin(s.t * 4)) * .25;
  ctx.beginPath(); ctx.moveTo(e.x, e.y); ctx.arc(e.x, e.y, 15, -Math.PI / 2 + open, -Math.PI / 2 - open + 6.283); ctx.closePath(); ctx.fill();
  if (e.busy > 0){ ctx.strokeStyle = C.pea; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(e.x, e.y, 20, 0, 6.29); ctx.stroke(); }
  text(sim.cfg.enzyme, e.x, e.y + 32, C.enzyme, 'center');
  // molecules
  s.nts.forEach(n => { ctx.fillStyle = C.nt; ctx.beginPath(); ctx.arc(n.x, n.y, 2.6, 0, 6.29); ctx.fill(); });
  s.mols.forEach(mol);
  if (e.blocked){ ctx.strokeStyle = C.block; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(e.x - 10, e.y - 10); ctx.lineTo(e.x + 10, e.y + 10); ctx.moveTo(e.x + 10, e.y - 10); ctx.lineTo(e.x - 10, e.y + 10); ctx.stroke(); }
  s.recs.forEach(r => { if (r.block){ ctx.strokeStyle = C.surface; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(r.x - 4, 141); ctx.lineTo(r.x + 4, 149); ctx.moveTo(r.x + 4, 141); ctx.lineTo(r.x - 4, 149); ctx.stroke(); } });
  s.fx.forEach(f => { ctx.fillStyle = f.col; ctx.globalAlpha = 1 - f.t / .6; const d = 4 + f.t * 26; ctx.beginPath(); ctx.arc(f.x - d, f.y + d * .3, 2.4, 0, 6.29); ctx.arc(f.x + d, f.y - d * .3, 2.4, 0, 6.29); ctx.fill(); ctx.globalAlpha = 1; });
}

function drawCB2(){
  const s = sim; ctx.clearRect(0, 0, W, H);
  s.cyto.forEach(k => { ctx.fillStyle = C.cyto; ctx.save(); ctx.translate(k.x, k.y); ctx.rotate(k.rot); ctx.beginPath(); ctx.moveTo(0, -5); ctx.lineTo(5, 4); ctx.lineTo(-5, 4); ctx.closePath(); ctx.fill(); ctx.restore(); });
  ctx.fillStyle = C['cell-post']; ctx.strokeStyle = C.line; ctx.lineWidth = 2;
  ctx.beginPath(); for (let i = 0; i <= 60; i++){ const a = i / 60 * 6.283, rr = 104 + Math.sin(a * 5 + s.t * .8) * 3; ctx.lineTo(300 + Math.cos(a) * rr, 195 + Math.sin(a) * rr); } ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.line; ctx.beginPath(); ctx.ellipse(292, 200, 36, 28, .3, 0, 6.29); ctx.fill();
  text('Immune cell', 300, 160, C.muted, 'center');
  text('e.g. macrophage', 300, 252, C.muted, 'center');
  s.recs.forEach((r, i) => {
    ctx.save(); ctx.translate(300 + Math.cos(r.a) * 106, 195 + Math.sin(r.a) * 106); ctx.rotate(r.a + Math.PI / 2);
    ctx.fillStyle = r.occ ? C.cb2 : C.line; ctx.beginPath(); ctx.roundRect ? ctx.roundRect(-7, -12, 14, 14, 3) : ctx.rect(-7, -12, 14, 14); ctx.fill(); ctx.restore();
    if (r.occ){ ctx.strokeStyle = C.cb2; ctx.globalAlpha = .35; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(300 + Math.cos(r.a) * 110, 195 + Math.sin(r.a) * 110, 14 + Math.sin(s.t * 6) * 2, 0, 6.29); ctx.stroke(); ctx.globalAlpha = 1; }
  });
  text('CB2', 300 + Math.cos(s.recs[0].a) * 140, 195 + Math.sin(s.recs[0].a) * 140 + 4, C.cb2, 'center');
  s.mols.forEach(mol);
}


const translatedSteps={"aea":["The receiving neuron is excited as glutamate arrives.","It then produces anandamide from its membrane.","Anandamide travels backwards to the sending neuron and activates CB1 [[11279497]].","CB1 reduces the release of further neurotransmitters.","Anandamide is taken back up and broken down by FAAH."],"2ag":["Strong excitation of the receiving neuron.","It produces 2-AG from membrane lipids.","2-AG fully activates CB1 on the sending neuron.","Neurotransmitter release is briefly and strongly reduced.","MAGL in the sending neuron breaks down 2-AG."],"thc":["THC reaches the synaptic cleft via the bloodstream.","It occupies CB1 for a long time and at many sites simultaneously.","Neurotransmitter release is persistently reduced in the model.","Anandamide finds few free receptors.","FAAH cannot break down THC; the liver handles its metabolism."],"inh":["The inhibitor binds tightly to the active site of FAAH.","FAAH can no longer cleave anandamide.","Anandamide accumulates at active synapses.","CB1 signalling increases without all synapses being activated simultaneously."],"magl":["The inhibitor binds tightly to MAGL in the sending neuron.","MAGL can no longer cleave 2-AG.","2-AG accumulates at active synapses and reduces release for longer.","Because MAGL also releases arachidonic acid from 2-AG, less precursor is available for inflammatory mediators (not illustrated) [[32322464]]."],"cbd":["CBD hardly binds to CB1 or CB2.","It inhibits FAAH and anandamide transport [[11606325]][[25666611]].","Anandamide therefore remains active for longer.","It also slightly dampens CB1 [[26218440]] and blocks GPR55, 5-HT1A and TRPV1 according to the original atlas (not illustrated)."],"zyn":["The gel is applied to the skin rather than swallowed, bypassing first-pass metabolism in the liver.","In fragile X syndrome, the FMRP protein is missing. The manufacturer's hypothesis is that CB1 feedback becomes disrupted, overstimulating the receptor and causing its internalisation [[36624400]].","CBD is proposed to act as a negative allosteric modulator: it neither activates nor blocks CB1 directly but reduces its responsiveness.","This is an explanation, not proof. See the status section of the original atlas for human outcomes."],"cbda":["In fresh glandular secretions of the plant, almost all of the compound is present as the acid: the CBD-to-CBDA ratio is about 1:99 [[39013926]].","Drying and heating remove carbon dioxide, converting CBDA into CBD. After 15 days of air drying the ratio is about 1:20 [[39013926]].","CBDA itself hardly binds to CB1 or CB2.","It acts strongly at the serotonin receptor 5-HT1A and was substantially more effective than CBD against nausea and vomiting in animal experiments [[34115951]].","Heating converts CBDA, which explains why it is absent from many products."],"cbc":["CBC is produced in the plant from the same precursor as THC and CBD.","It binds only minimally to CB1 and CB2, so the cannabinoid receptor route is largely absent [[42464425]].","Instead, it strongly activates several TRP channels: TRPV1, TRPA1, TRPV3 and TRPV4 [[42464425]][[38158562]].","It indirectly raises endocannabinoid levels by slowing anandamide reuptake [[42464425]].","Oral absorption is poor [[42464425]]."],"pet":["Perrottetinene resembles THC structurally but is produced by a different pathway in the liverwort.","It enters the brain and occupies CB1 [[30397641]].","In mice it produces the same typical four responses as THC: lower body temperature, immobility, reduced movement and reduced pain; these disappear with a CB1 blocker.","Unlike THC, it reduces brain prostaglandin levels in a CB1-dependent manner, similarly to 2-AG. The same prostaglandins are associated with THC adverse effects [[30397641]]."],"bcp":["β-Caryophyllene enters the bloodstream through food.","It selectively binds to CB2 on immune cells [[18574142]].","The cell releases fewer inflammatory mediators in this model.","Brain CB1 is unaffected in this model, so no intoxication is represented."],"pea":["Like anandamide, PEA is broken down by FAAH.","It temporarily occupies FAAH.","During this period less anandamide is broken down (entourage effect).","Its principal action is through PPAR-α in immune cells (not illustrated)."],"oea":["In the small intestine, OEA is formed from the same precursor as anandamide via NAPE-PLD.","It practically does not bind to CB1 or CB2.","Instead it activates PPAR-α in the intestinal wall; a satiety signal travels from there to the brain via the vagus nerve.","Like PEA it is broken down by FAAH and keeps the enzyme occupied, temporarily sparing some anandamide.","In humans, effects have mainly been observed in blood measurements, with little effect on weight itself."],"rim":["Rimonabant occupies CB1 without activating it.","Anandamide and 2-AG are prevented from binding.","The brake is removed and more neurotransmitter is released.","The satiety and relaxation signal is absent, affecting appetite and mood."],"cbg":["CBG is formed in the plant as a precursor to THC and CBD.","It activates CB1 and CB2 only weakly and briefly.","It acts more strongly at other targets, such as α2-adrenoceptors.","The original atlas describes no intoxicating effect."],"cbn":["CBN forms from THC in stored cannabis.","It binds CB1 only briefly and activates it weakly.","The inhibitory effect at the synapse remains small.","The advertised sleep effect has been examined in three randomised human studies and remains unproven [[41698831]]."],"thcv":["At low model amounts THCV occupies CB1 without activating it.","Anandamide is temporarily displaced.","At high model amounts it can also weakly activate CB1 (not illustrated in the original guided step).","It acts as a weak activator at CB2."],"thcp":["THCP is formed in the plant like THC but has a longer side chain.","The longer chain extends deeper into the CB1 binding pocket.","Binding is therefore much stronger than that of THC.","The implications for humans have not been investigated."],"cbdv":["CBDV reaches the bloodstream and brain after oral administration.","It hardly binds CB1 or CB2; the synapse continues almost unchanged [[28120231]].","Instead, it activates TRPV1 channels and then desensitises them [[25029033]].","This is proposed to dampen overexcited neurons; anticonvulsant effects were observed in animals [[22970845]]."],"mtz":["Metamizole breaks down into 4-methylaminoantipyrine and 4-aminoantipyrine.","Both form arachidonic acid conjugates, following the same structural principle as AM404 from paracetamol [[25557763]].","In the brainstem these compounds enhance endogenous pain inhibition: pain-promoting cells become less active and pain-inhibiting cells more active [[25557763]].","Blocking CB1 or TRPV1 abolishes the effect, implicating both receptors [[25557763]].","These findings were measured in mice; this contribution has not been quantified in humans."],"prop":["Intravenous propofol rapidly reaches the brain.","There it inhibits FAAH, the enzyme that breaks down anandamide [[12839875]].","Anandamide is broken down more slowly and remains at the receptor for longer.","CB1 therefore contributes to anaesthetic depth: fewer mice lost their righting reflex with a CB1 blocker, and more with a CB1 activator [[12839875]].","Most of the effect still operates through GABA receptors (not illustrated)."],"lena":["Lenabasum enters the bloodstream after oral administration.","It activates CB2 on immune cells without affecting brain CB1 in the original model.","The cells are intended to switch from attack to repair mode.","This was expected to reduce connective tissue formation and scarring.","This final step did not occur in patients."],"olo":["Olorinab is taken orally and largely remains outside the brain.","It fully activates CB2 rather than partially activating it like THC.","Hypersensitivity of intestinal pain fibres decreases.","In animals it acts only on sensitised nerves; it had no effect in healthy animals [[33863856]].","It nevertheless missed its primary endpoint in patients."],"nab":["Nabilone is taken as a capsule and reaches the brain via the bloodstream.","It occupies CB1 for a similar duration to THC.","Nausea is reduced at the vomiting centre in the brainstem.","Adverse effects resemble those of THC: fatigue, dizziness and dry mouth."],"dro":["Dronabinol is taken as a capsule or oily solution and absorbed through the intestine.","Much is metabolised during the first pass through the liver: only about 4–12% reaches the blood unchanged, compared with about 30% on average after inhalation [[16237477]].","Substantial amounts of active 11-OH-THC form: after oral administration about as much as THC itself, compared with one fifth after inhalation [[16237477]].","THC and 11-OH-THC occupy CB1 as partial agonists, with slower onset and longer duration than after inhalation.","Exposure varies substantially between individuals, making effects difficult to predict [[16237477]]."],"nbx":["The spray is applied to and absorbed through the oral mucosa.","THC occupies CB1 and CB2 as usual, with a slower rise than after inhalation.","CBD also acts at FAAH, GPR55 and 5-HT1A and dampens part of the THC effect according to the original atlas.","Excessive muscle tone decreases in the spinal cord; this is the approved therapeutic effect described by the original atlas.","The authorisation described in the original atlas requires reassessment after four weeks and discontinuation if there is no improvement [[34731865]]."],"ver":["The oil is swallowed and absorbed through the intestine, as with dronabinol.","In the studies, the amount was increased gradually over three weeks until the effect was sufficient or adverse effects interfered [[41023483]].","THC is the main active compound: it occupies CB1 and CB2 as a partial agonist; the liver produces active 11-OH-THC [[16237477]].","The contribution of the other plant compounds was not tested: the studies compared the extract only with placebo and opioids, not pure THC."],"flos":["When vaporised, THC reaches the blood rapidly through the lungs, with a peak after about ten minutes [[16237477]].","On average about 30% reaches the blood after inhalation, more than after oral administration; exposure varies substantially between people [[16237477]].","THC occupies CB1 and CB2 as a partial agonist; the liver produces less 11-OH-THC than after oral administration [[16237477]].","Effects therefore begin rapidly. Other compounds in the flower depend on the variety."],"nim":["Nimacimab is administered by weekly subcutaneous injection in the original description.","As an antibody, the molecule is too large to cross the blood–brain barrier according to the original atlas.","It binds peripheral CB1 and inactivates the receptor.","The aim is to dampen hunger and storage signals without affecting mood."],"mon":["Monlunabant occupies CB1 without activating it.","It is intended primarily to target CB1 in adipose tissue, liver and intestine.","Hunger and storage signals are dampened.","Some of the compound nevertheless reaches the brain."],"aef":["THC binds CB1 as usual; AEF0117 does not prevent this.","An intracellular cascade runs from CB1 through β-arrestin1, Akt and GSK-3β. AEF0117 inhibits this particular cascade [[42909990]].","Other CB1 functions remain intact according to the original model, rather than removing the basic function as with rimonabant.","The body provides a template: under THC the brain produces more pregnenolone, which inhibits CB1 in this manner. AEF0117 is a derivative developed for clinical use [[24385629]]."],"apap":["Paracetamol is converted in the body to 4-aminophenol, which reaches the nervous system.","There FAAH attaches arachidonic acid, producing AM404 [[15987694]].","AM404 activates TRPV1 channels in the midbrain pain centre [[20862299]][[31734950]].","It also indirectly enhances CB1 signalling, in part by slowing anandamide uptake [[17196940]]; without CB1, paracetamol loses its analgesic effect in mice [[18485596]]."],"syn":["They bind CB1 as full agonists, much more tightly than THC in the original model.","All receptors are activated maximally for a long time in the simulation.","Neurotransmitter release falls almost completely in the simulation.","Unlike partial agonist THC, the model has no corresponding natural limit on the effect."]};
let stepIndex=0;
function renderSteps(){const list=translatedSteps[cur.id]||[];const out=$('atlas-step-text');if(!out)return;const prev=$('atlas-step-prev'),next=$('atlas-step-next');out.replaceChildren();if(!list.length){out.textContent='English step-by-step translation pending.';prev.disabled=true;next.disabled=true;$('atlas-step-count').textContent='';return}stepIndex=Math.max(0,Math.min(stepIndex,list.length-1));$('atlas-step-count').textContent='Step '+(stepIndex+1)+' / '+list.length;const parts=list[stepIndex].split(/(\[\[\d+\]\])/g);for(const p of parts){const m=p.match(/^\[\[(\d+)\]\]$/);if(m){const a=document.createElement('a');a.href='https://pubmed.ncbi.nlm.nih.gov/'+m[1]+'/';a.textContent='PubMed '+m[1];out.append(a)}else out.append(document.createTextNode(p))}prev.disabled=stepIndex===0;next.disabled=stepIndex===list.length-1;}
const toggle=$('atlas-sim-toggle'),reset=$('atlas-sim-reset'),select=$('atlas-sim-substance');
function refreshControls(){const amount=$('atlas-model-amount'),gene=$('atlas-model-genotype');if(amount){amount.disabled=!(cur.sim.extra||cur.sim.scene==='cb2');amount.value=String(doseIdx)}if(gene){gene.disabled=!cur.sim.gen;gene.value=genotype}}
function redraw(){if(cur.sim.scene==='cb2')drawCB2();else drawSyn()}
function choose(id){if(!configs[id])return;cur={id,sim:configs[id]};select.value=id;stepIndex=0;renderSteps();refreshControls();resetSim();$('atlas-sim-scene').textContent=cur.sim.scene==='cb2'?'CB2 immune-cell model':'CB1 synapse model';if(cur.sim.scene==='cb2')drawCB2();else drawSyn()}
function label(){toggle.textContent=running?'Pause':'Play';toggle.setAttribute('aria-pressed',String(running))}
select.addEventListener('change',()=>choose(select.value));toggle.addEventListener('click',()=>{running=!running;label()});reset.addEventListener('click',()=>choose(cur.id));document.querySelectorAll('.atlas-chip').forEach(b=>b.addEventListener('click',()=>choose(b.dataset.id)));
$('atlas-step-prev').addEventListener('click',()=>{stepIndex--;renderSteps()});$('atlas-step-next').addEventListener('click',()=>{stepIndex++;renderSteps()});
const amount=$('atlas-model-amount'),gene=$('atlas-model-genotype');if(amount)amount.addEventListener('change',()=>{doseIdx=Number(amount.value);resetSim();redraw()});if(gene)gene.addEventListener('change',()=>{genotype=gene.value;resetSim();redraw()});
size();choose('aea');label();let last=0;function frame(t){const dt=last?Math.min(.04,(t-last)/1000):0;last=t;if(running&&!document.hidden){if(cur.sim.scene==='cb2'){stepCB2(dt);drawCB2()}else{stepSyn(dt);drawSyn()}}requestAnimationFrame(frame)}requestAnimationFrame(frame);
})();
