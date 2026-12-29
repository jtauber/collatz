/* Plays a derivation: its terms slide, multiply and cancel on a stage, one step at a time. This goes into a page once, and each
   derivation is a plan. Most are made by derive.js from a text file that says what the maths looks like after each step, as derive.py
   explains. One that needs more can be written as a plan itself, in a file of its own.

   Everything on the stage is worked out from one number, the time, so it can run forwards, backwards or under your finger.

   A plan is a function. It is given these tools:
     piece(html, where, cut)   puts something on the stage. where() says how it is now: { x, y, show, size, hot, dim, cut }, where x is
                               its left edge, y its middle, both in units of the type size, and show, size and cut go from 0 to 1.
                               hot is amber, dim is grey. stretch makes something that many times taller.
                               A rule, '<hr>', also needs wide, and '<hr class="down">' needs tall as well. Only a piece made with cut = true can be struck out.
                               The line through it is nearly flat, unless rise says how far up it goes.
     sign(html)                a + or − that hangs to the left of its term, so that terms line up by their letters
     during(step, from, to)    how far it is, from 0 to 1, between two moments of a step, in seconds, starting and ending gently
     busy(step, from, to)      whether it is between those moments
     mix(a, b, p)              the number that is p of the way from a to b
   and gives back:
     steps                     for each step, how long it takes and what it says; the first is how things start, and takes no time unless it has more to show
     high                      the height of the stage, once things have been laid out
     lay(long)                 works out where things go, and returns the width; long(html) is how wide something is */
const moving = (() => {
  const clamp = x => Math.max(0, Math.min(1, x)), ease = x => x < .5 ? 4 * x ** 3 : 1 - (2 - 2 * x) ** 3 / 2, mix = (a, b, p) => a + (b - a) * p;
  const calm = matchMedia('(prefers-reduced-motion:reduce)'), tiny = 1e-6, LARGEST = 38;

  return (figure, plan) => {
    figure.innerHTML = '<div class="room"><div class="stage" aria-hidden="true"></div></div><p class="says" aria-live="polite"></p><div class="play"><button type="button">Back</button><div class="track"><input type="range" min="0" step=".02" value="0" aria-label="Drag through the steps"></div><button type="button">Next</button></div>';
    figure.setAttribute('role', 'group'); figure.setAttribute('aria-label', 'The same thing, one step at a time'); figure.hidden = false;
    const [room, says] = figure.children, stage = room.firstChild, slider = figure.querySelector('input'), [back, next] = figure.querySelectorAll('button');
    let now = 0, target = null, before = 0, said = -1, size = 0;

    const ends = [], pieces = [];
    const since = step => now - (ends[step - 1] ?? 0); // the first step has none before it
    const script = plan({ mix, sign: x => `<u>${x}</u>`,
      during: (step, from, to) => ease(clamp((since(step) - from) / (to - from))),
      busy: (step, from, to) => since(step) > from && since(step) < to,
      piece(html, where, cut) {
        const e = Object.assign(document.createElement('span'), { className: 't', innerHTML: html + (cut ? '<i></i>' : '') });
        stage.append(e); pieces.push([e, where, cut && e.lastChild, 24]);
      } });
    const { steps, lay } = script;
    steps.reduce((sum, [seconds]) => (ends.push(sum + seconds), sum + seconds), 0);
    const total = ends.at(-1);

    const draw = () => {
      for (const [e, where, line, slope] of pieces) {
        const { x, y, show = 1, size: k = 1, stretch = 1, hot = false, dim = false, cut = 0, wide, tall, rise } = where();
        if (wide !== undefined) e.style.width = wide * size + 'px';
        if (tall !== undefined) e.style.height = tall * size + 'px';
        e.style.opacity = show; e.style.visibility = show > .004 ? '' : 'hidden';
        e.style.transform = `translate(${x * size}px,${y * size}px) translate(0,-50%) scale(${k},${k * stretch})`;
        e.classList.toggle('hot', hot); e.classList.toggle('dim', dim && !hot);
        if (line) line.style.transform = `rotate(${-slope}deg) scaleX(${cut * (rise ? 1 / Math.cos(slope * Math.PI / 180) : 1)})`;
      }
      const step = ends.findIndex(e => now <= e + tiny);
      if (step !== said) { said = step; says.innerHTML = steps[step][1]; }
      slider.value = now; slider.setAttribute('aria-valuetext', `Step ${step} of ${steps.length - 1}`);
      back.disabled = now <= 0; next.textContent = now >= total - tiny ? 'Again' : 'Next';
    };
    const fit = () => { // the letters are measured in the page's own type, so this waits until they are showing
      if (!room.clientWidth) return;
      const probe = Object.assign(document.createElement('span'), { className: 't' });
      probe.style.fontSize = '100px'; stage.append(probe);
      const wide = lay(html => { probe.innerHTML = html; return probe.offsetWidth / 100; });
      probe.remove();
      size = Math.min(LARGEST, room.clientWidth / wide);
      Object.assign(stage.style, { width: wide * size + 'px', height: script.high * size + 'px', fontSize: size + 'px' });
      draw();
      for (const p of pieces) if (p[2] && (!p[0].querySelector('u') || p[0].offsetWidth > 1.2 * size)) { // the line through something wide is flatter, so that it stays off the lines above and below
        const long = p[2].offsetWidth / size, rise = p[1]().rise ?? Math.min(.8, long / 2);
        p[3] = Math.atan2(rise, long) * 180 / Math.PI; p[2].style.top = `calc(50% + ${rise / 2}em)`;
      }
      draw();
    };

    const run = t => {
      if (target === null) return;
      const gap = Math.min(.05, Math.max(0, t - before) / 1000); before = t;
      now = target > now ? Math.min(target, now + gap) : Math.max(target, now - gap * 2.5); // going back is quicker
      if (now === target) target = null; else requestAnimationFrame(run);
      draw();
    };
    const go = to => { // a second press the same way finishes the move, and a press the other way turns it round
      if (calm.matches) { target = null; now = to; return draw(); }
      if (now === to) return;
      if (target !== null) { if (target > now === to > now) { now = target; target = null; draw(); } else target = to; return; }
      target = to; before = performance.now(); requestAnimationFrame(run);
    };
    next.onclick = () => { if (now >= total - tiny) { target = null; now = 0; draw(); } else go(ends.find(e => e > now + tiny)); };
    back.onclick = () => go(ends.findLast(e => e < now - tiny) ?? 0);
    slider.max = total; slider.oninput = () => { target = null; now = total - slider.value < .02 ? total : +slider.value; draw(); };
    figure.addEventListener('keydown', e => { const button = { ArrowRight: next, ArrowLeft: back }[e.key]; if (button) { e.preventDefault(); button.click(); } });
    for (const e of new Set([0, ...ends])) { const dot = document.createElement('b'); dot.style.left = `calc(10px + (100% - 20px) * ${e / total})`; slider.before(dot); }
    says.innerHTML = steps[0][1];
    let width = 0; // the height changes too, but only because fit() sets it
    new ResizeObserver(() => { if (room.clientWidth !== width) { width = room.clientWidth; requestAnimationFrame(fit); } }).observe(room);
    document.fonts.addEventListener('loadingdone', fit);
    return { ends, pieces, stage, at: t => { target = null; now = t; draw(); }, time: () => now }; // for testing
  };
})();
/* Turns a derivation that derive.py has read into a plan for animate.js: it lays out each stage, and works out how to get from one to the next. */
const derivation = ({ size: big, lines: align, steps }) => ({ piece, during, busy, mix }) => {
  const TALL = .58, CLEAR = .1, GAP = .2, LEAD = .3; // half the height of a letter; between a fraction's line and what is above or below it; on each side of a sign; between lines
  const SMALL = .72, RAISED = .273, NOTE = .72, FAINT = .42; // the size of a power and how far up its middle is; the size of a note; how much a faint piece shows
  const HOLD = .7, READ = 1.2; // in seconds, how long what is struck out stays before it goes, and how long there is to read one stage before the next in the same step
  const stages = steps.flatMap(({ stages }, step) => stages.map(stage => ({ ...stage, step }))), last = stages.length - 1;
  const alike = (a, b) => a.html === b.html && a.kind === b.kind, sum = list => list.reduce((x, y) => x + y, 0);

  /* WHO IS ON THE STAGE. Each actor is one piece, for as long as it looks the same. A link is the number of a piece before a stage, the number it has
     after it, whether it is lit, and whether it is the same piece all along. Otherwise a piece turns into another (into), or comes out of one (from),
     or is made by several that come to it. A piece that stays where it is but also goes into another sends a visitor. */
  const actors = [], playing = stages.map(() => []), visits = stages.map(() => []);
  stages.forEach((stage, k) => stage.pieces.forEach((it, j) => {
    if (it.kind === 'nothing' || it.hidden) return;
    const coming = stage.links.filter(link => link[1] === j), same = coming.find(link => link[3]);
    let actor = same && playing[k - 1][same[0]];
    if (!actor) actors.push(actor = { it, born: k, places: [], lit: [], fades: new Set() }); else if (same[2]) actor.lit.push(k);
    actor.places.push(j); playing[k][j] = actor;
    const others = coming.filter(link => link !== same);
    for (const [i] of others) {
      const old = playing[k - 1][i], stays = stage.links.some(link => link[0] === i && link[3]), only = others.length === 1 && !same;
      if (!stays && old.into === undefined) { old.into = j; if (only) actor.from = i; }
      else if (only) { actor.from = i; actor.close = !alike(old.it, it); } // something else that comes out of it
      else { const visitor = { it: old.it, visitor: true, born: k, from: i, into: j, places: [], lit: [], fades: new Set() }; actors.push(visitor); visits[k].push(visitor); }
    }
    actor.made ??= !same && others.length > 0 && actor.from === undefined;
  }));
  for (const actor of actors) actor.gone = actor.visitor ? actor.born : actor.born + actor.places.length; // the stage at which it goes

  stages.forEach((stage, k) => { stage.cancel = stage.cancel.map(group => group.filter(i => playing[k - 1][i])); }); // a group's name is also on things that are never seen

  /* WHEN. A stage strikes things out, takes away what goes, moves what stays, and then brings in what is new. Things that go in turn do all that one after another. */
  const line = (k, j) => { const find = (row, n) => Array.isArray(row) ? row.some(x => find(x, n)) : row === n; return stages[k].layout.slice(1).findIndex(row => find(row, j)); };
  const starts = []; let now = 0;
  const times = stages.map((stage, k) => {
    if (!k || stage.step !== stages[k - 1].step) now = 0;
    starts.push(now);
    if (!k) return { long: 0 };
    let t = .1; const { turns } = stage;
    const strike = stage.cancel.map(group => {
      const apart = new Set(group.map(i => line(k - 1, i))).size > 1, from = t;
      t += apart ? .7 + HOLD : .45;
      return apart ? { meet: [from, from + .4], cut: [from + .4, from + .7], gone: [from + .7 + HOLD, from + 1.1 + HOLD] } : { cut: [from, from + .35] };
    });
    if (strike.some(s => s.meet)) t += .4;
    if (strike.length && !strike.at(-1).meet) t += HOLD - .1;
    const here = actors.filter(a => a.born === k || a.gone === k), goes = here.some(a => a.gone === k && a.into === undefined && !a.visitor), comes = here.some(a => a.born === k && a.from === undefined && !a.made), made = here.some(a => a.made && a.born === k);
    const leave = [t, t + .35]; if (goes) t += .3;
    const move = [t, t + (made ? .8 : .7)]; if (here.length || turns.length) t = move[1] - .1;
    const enter = [t, t + .4]; if (comes) t += .4; else if (made) t += .2;
    const wait = made ? [1, .85, .7, .6] : [.45], late = [0]; turns.forEach((_, g) => late.push(late[g] + (wait[g] ?? wait.at(-1)))); // later ones are a little quicker
    const fresh = stage.each ? actors.filter(a => a.born === k && a.from === undefined && !a.made && !a.visitor) : [], order = new Map(); let n = -1;
    fresh.forEach((a, m) => { if (!(m && fresh[m - 1].it.sign && !fresh[m - 1].it.kind)) n++; order.set(a, n); }); const apart = Math.min(.35, 2.4 / Math.max(1, n)); // the time between one and the next
    for (const [a, m] of order) order.set(a, m * apart); // a sign comes in with what follows it
    const ends = t + (turns.length ? late[turns.length - 1] : 0) + Math.max(0, n) * apart, nothing = !here.length && !turns.length && !strike.length;
    const long = nothing ? 1.4 : Math.ceil(ends * 10 + (k < last && stages[k + 1].step === stage.step ? READ * 10 : 7)) / 10; now += long; // in tenths, so that the slider can reach the end
    return { strike, leave, move, enter, long, late, order };
  });
  const says = steps.map(({ says }, n) => [Math.round(10 * sum(times.filter((_, k) => stages[k].step === n).map(t => t.long))) / 10, says]);
  const turnOf = (k, i, j) => { const { turns } = stages[k]; return turns.findIndex(([before, after]) => i !== undefined && before.includes(i) || j !== undefined && after.includes(j)); };
  const wait = (k, g, comes, kind) => g >= 0 ? times[k].late[g] : comes && !kind && stages[k].turns.length ? times[k].late[stages[k].turns.length - 1] : 0; // what is new and has no turn comes in with the last one, but a line that is drawn comes first
  const go = (k, [from, to], late = 0) => during(stages[k].step, starts[k] + from + late, starts[k] + to + late);
  const isOn = (k, from, to) => k > 0 && k <= last && busy(stages[k].step, starts[k] + from, starts[k] + to);

  let places; // for each stage, where each piece is: its middle, its size, how wide it is before it is made that size, and how tall if it is a line
  for (const actor of actors) {
    const { it, born, gone, visitor } = actor, final = actor.places.at(-1), bornTurn = born ? turnOf(born, visitor ? actor.from : undefined, visitor ? actor.into : actor.places[0]) : -1, goneTurn = gone <= last && !visitor ? turnOf(gone, final, actor.into) : bornTurn;
    const group = gone <= last && !visitor ? stages[gone].cancel.findIndex(group => group.includes(final)) : -1, struck = group < 0 ? null : times[gone].strike[group];
    const copy = !visitor && actor.from !== undefined && alike(stages[born - 1].pieces[actor.from], it);
    const place = (k, j) => places[k][j], between = (a, b, p) => Object.fromEntries(Object.keys(b).map(key => [key, typeof b[key] === 'number' ? mix(a[key] ?? b[key], b[key], p) : b[key]]));
    const kind = { across: '<hr>', down: '<hr class="down">', brace: '<hr class="brace">', overline: '<hr class="over">', area: '<hr class="area">' }[it.kind];

    piece(kind ?? it.html, () => {
      let here, show = 1, hot = false;
      if (visitor) { // it comes to what it helps to make, and turns into it
        const { move } = times[born], late = wait(born, bornTurn), p = go(born, move, late);
        here = between(actor.near ?? place(born - 1, actor.from), actor.slot, p);
        show = (actor.near ? go(born, [move[0], move[0] + .25], late) : +isOn(born, move[0] + late, 1e9)) * (1 - go(born, [move[1] - .15, move[1] + .1], late)); hot = true;
      } else {
        here = place(born, actor.places[0]); show = stages[born].pieces[actor.places[0]].faint ? FAINT : 1;
        if (born) { // how it comes
          const { move, enter, order } = times[born], late = wait(born, bornTurn, true, kind) + (order.get(actor) ?? 0);
          if (actor.from !== undefined && !actor.still) { here = between(actor.start ?? actor.cut?.[born] ?? place(born - 1, actor.from), here, go(born, move, late)); show *= copy ? +isOn(born, move[0] + late, 1e9) : go(born, [move[0] + (actor.close ? .15 : .35), move[1]], late); }
          else if (actor.from !== undefined) show *= go(born, [move[1] - .35, move[1] + .05], late);
          else if (actor.made) { const p = go(born, [move[1] - .15, move[1] + .15], late); show *= p; if (!kind) here = { ...here, size: here.size * (1 + .16 * Math.sin(Math.PI * p)) }; }
          else show *= go(born, enter, late);
          if (bornTurn >= 0 ? isOn(born, late, late + 1.2) : isOn(born, 0, times[born].long - .2)) hot = true;
        }
        actor.places.slice(1).forEach((j, n) => { // how it moves while it is there
          const k = born + n + 1, turn = turnOf(k, actor.places[n], j), late = wait(k, turn), { move } = times[k], next = place(k, j), was = stages[k - 1].pieces[actor.places[n]].faint ? FAINT : 1, is = stages[k].pieces[j].faint ? FAINT : 1, p = go(k, move, late);
          if (was !== is) show *= mix(1, is / was, p);
          if (actor.fades.has(k)) { show *= 1 - go(k, [move[0], move[0] + .3], late) + go(k, [move[1] - .3, move[1]], late); if (isOn(k, (move[0] + move[1]) / 2 + late, 1e9)) here = next; }
          else here = between(p > 0 && actor.cut?.[k] || here, next, p);
          if (actor.lit.includes(k) && (turn >= 0 ? isOn(k, late, late + 1.2) : isOn(k, 0, times[k].long - .2))) hot = true;
        });
        if (gone <= last) { // how it goes
          const { move, leave } = times[gone], late = wait(gone, goneTurn);
          if (struck) {
            hot ||= isOn(gone, struck.meet?.[0] ?? 0, 1e9);
            if (struck.meet) { here = between(here, { ...here, ...actor.meet }, go(gone, struck.meet)); const p = go(gone, struck.gone); show *= 1 - p; here = { ...here, size: here.size * (1 - .25 * p) }; }
          } else hot ||= goneTurn >= 0 ? isOn(gone, late, 1e9) : isOn(gone, 0, 1e9);
          if (!struck?.meet) {
            if (actor.into !== undefined && !actor.stuck) { here = between(here, actor.slot, go(gone, move, late)); show *= 1 - (actor.slot.shared ? go(gone, [move[1] - .15, move[1] + .1], late) : go(gone, [move[0], move[1] - .3], late)); }
            else show *= 1 - go(gone, actor.into === undefined ? leave : [move[0], move[0] + .35], late);
          }
        }
      }
      if (it.kind === 'area') hot = false; // a shape is only lit when it is asked for
      actor.places.forEach((j, n) => { const k = born + n; if (stages[k].light.includes(j) && isOn(k, 0, times[k].long - (k < last && stages[k + 1].step === stages[k].step ? 0 : .2))) hot = true; });
      let at = 0; actor.places.forEach((_, n) => { if (n && isOn(born + n, .3, 1e9)) at = n; });
      return { x: here.x - here.wide / 2, y: here.y, show, hot: hot && (!kind || it.kind === 'area'), dim: !visitor && !!stages[born + at].pieces[actor.places[at]].label, ...(kind ? { wide: here.wide, tall: here.tall } : { size: here.size, stretch: here.stretch }) };
    });
  }

  /* What is side by side. A fraction or a power is beside its neighbours if all of it is struck out. If only some of it is, each of its rows is looked at by itself,
     because the top of a fraction isn't beside the bottom. A note is never beside what it is on. A line that goes across something as tall as a fraction would miss
     either its top or its bottom, so a whole fraction has a line of its own that goes up through both, and so has a pair of brackets with a fraction in it. */
  const flat = cells => cells.flatMap(([, items, rule]) => rule === undefined ? items : [...items, rule]).flatMap(item => item[0] === 'lines' && item.length === 2 ? flat(item[1]) : [item]);
  const rows = item => item[0] === 'pair' ? [item[1]] : item[0] === 'power' ? [flat([['', item[1]]])] : item[0] === 'lines' ? item.slice(1).filter(Array.isArray).map(flat) : Array.isArray(item) ? item.filter(part => part[0] === 'lines').flatMap(rows) : [];
  const within = item => typeof item === 'number' ? [item] : [...(typeof item[1] === 'number' ? [item[1]] : []), ...rows(item).flat().flatMap(within)];
  const tall = (item, k) => within(item).some(i => stages[k].pieces[i].kind === 'across');
  const paired = (row, k, group) => { // brackets that are struck out with a fraction in them, and a power on them, become one item
    const out = [], open = [];
    for (const item of row) {
      const bracket = typeof item === 'number' && stages[k].pieces[item].bracket;
      if (item[0] === 'power' && out.at(-1)?.[0] === 'pair' && within(item).every(i => group.includes(i))) { out.at(-1)[1].push(item); continue; }
      if (bracket === '(') open.push(out.length);
      out.push(item);
      if (bracket === ')' && open.length) { const inside = out.slice(open.at(-1)); if (inside.some(item => tall(item, k)) && inside.flatMap(within).every(i => group.includes(i) || !playing[k][i])) out.splice(open.at(-1), inside.length, ['pair', inside]); open.pop(); }
    }
    return out;
  };
  const beside = (item, k, group) => rows(item).flatMap(row => {
    const runs = []; let run;
    for (const item of paired(row, k, group)) if (item[0] !== 'gap') {
      const seen = within(item).filter(i => playing[k][i]);
      if (!seen.length || ['above', 'under', 'bracing'].includes(item[0]) || seen.some(i => !group.includes(i))) { runs.push(...beside(item, k, group)); run = null; }
      else if (tall(item, k)) { const [above, below] = item[0] === 'over' ? rows(item).map(row => row.flatMap(within).filter(i => playing[k][i])) : []; runs.push(Object.assign(seen, { up: { above: above?.length ? above : seen, below: below?.length ? below : seen } })); run = null; }
      else if (run) run.push(...seen);
      else { runs.push(seen); run = item[0] === 'power' ? null : seen; } // what comes after a power is beside what the power is on
    }
    return runs;
  });
  const left = p => p.x - p.wide * p.size / 2, right = p => p.x + p.wide * p.size / 2, reach = at => at.ready ? 0 : .36 * at.size * (at.stretch ?? 1); // how far a piece goes above and below its middle
  stages.forEach((stage, k) => stage.cancel.forEach((group, g) => { // one line goes through things that are struck out side by side
    const { meet, cut, gone } = times[k].strike[g], { leave } = times[k];
    for (const run of beside(stages[k - 1].layout, k - 1, group)) piece('', () => {
      const find = list => list.map(i => places[k - 1][i]), at = find(run), size = Math.max(...at.filter(p => !run.up || !p.ready).map(p => p.size)), p = gone ? go(k, gone) : 0;
      const from = Math.min(...find(run.up?.below ?? run).map(left)), to = Math.max(...find(run.up?.above ?? run).map(right)), low = Math.max(...at.map(p => p.y + reach(p))), high = Math.min(...at.map(p => p.y - reach(p))); // up through a fraction, from the left of the bottom to the right of the top
      let x = (from + to) / 2, y = run.up ? (low + high) / 2 : sum(at.map(p => p.y)) / at.length;
      if (meet) { const to = playing[k - 1][run[0]].meet, q = go(k, meet); x += (to.x - at[0].x) * q; y += (to.y - at[0].y) * q; }
      const scale = size * (1 - .25 * p), wide = (to - from) / size;
      return { x: x - wide / 2, y, wide, size: scale, show: isOn(k, 0, 1e9) ? 1 - (gone ? p : go(k, leave)) : 0, cut: go(k, cut), ...(run.up ? { rise: (low - high) / size } : {}) };
    }, true);
  }));

  /* WHERE. Everything is measured in letters. A box says how wide something is, how far it goes above and below the height of a sign, and how to put it somewhere at some size. */
  const layout = (stage, wide) => {
    const { pieces } = stage, out = [];
    const letters = (j, size = 1, stretch = 1, drop = 0) => ({ wide: wide[pieces[j].html] * size, up: TALL * size * stretch - drop, down: TALL * size * stretch + drop, put: (x, y, s) => { out[j] = { x: x + wide[pieces[j].html] * size * s / 2, y: y + drop * s, size: size * s, stretch, wide: wide[pieces[j].html] }; } });
    const draw = (j, x, y, wide, tall) => { out[j] = { x: (x + wide / 2) * big, y: y * big, size: 1, wide: wide * big, tall: tall === undefined ? undefined : tall * big, ready: true }; };

    const area = item => Array.isArray(item) && item[0] === 'area', shaded = row => row.cells.some(cell => cell.items.some(area));
    const groups = {
      over: ([, rule, above, below]) => { const a = lines(above), b = lines(below), w = Math.max(a.wide, b.wide) + .16; return { wide: w, up: a.up + a.down + CLEAR, down: b.up + b.down + CLEAR, side: .06, put: (x, y, s) => { draw(rule, x, y, w * s); a.put(x + (w - a.wide) * s / 2, y - (CLEAR + a.down) * s, s); b.put(x + (w - b.wide) * s / 2, y + (CLEAR + b.up) * s, s); } }; },
      note: ([where, rule, first, second], row) => {
        const note = lines(first), thing = { ...lines(second) }, side = where === 'under' ? 'down' : 'up', level = row.filter(item => item[0] === where).map(item => lines(item[3])[side]); // notes on the same line are level
        thing[side] = Math.max(...level, where === 'bracing' ? RAISED + TALL * SMALL : 0); const small = pieces.some((it, j) => it.words && inside(first, j)) ? 1 : NOTE, w = thing.wide, brace = where === 'bracing' ? .3 : 0, below = where === 'under', far = (below ? thing.down + note.up * small : thing.up + brace + note.down * small) - (brace ? .05 : 0);
        return { wide: w, over: Math.max(0, (note.wide * small - w) / 2), up: below ? thing.up : far + note.up * small, down: below ? far + note.down * small : thing.down, put: (x, y, s) => {
          thing.put(x + (w - thing.wide) * s / 2, y, s); note.put(x + (w - note.wide * small) * s / 2, y + (below ? far : -far) * s, small * s);
          if (brace) draw(rule, x + (w - thing.wide) * s / 2, y - (thing.up + .12) * s, thing.wide * s, .2 * s);
        } };
      },
      overline: ([, rule, thing]) => { const a = lines(thing); return { wide: a.wide, up: a.up + .2, down: a.down, put: (x, y, s) => { a.put(x, y, s); draw(rule, x, y - (a.up + .02) * s, a.wide * s); } }; },
      area: ([, box, w, h, thing]) => { const a = thing.length > 1 ? lines(thing) : { wide: 0, up: 0, down: 0, put() {} }, small = Math.min(.85, w * .86 / Math.max(a.wide, .1)); return { wide: w, up: h / 2, down: h / 2, put: (x, y, s) => { draw(box, x, y, w * s, h * s); a.put(x + (w - a.wide * small) * s / 2, y + (a.up - a.down) / 2 * small * s, small * s); } }; },
      lines: group => lines(group, true)
    };
    groups.above = groups.under = groups.bracing = groups.note;
    const inside = (row, j) => Array.isArray(row) ? row.some(x => inside(x, j)) : row === j;

    const tip = (item, end) => Array.isArray(item) && item[0] === 'lines' && item.length === 2 ? tip(item[1].at(end)[1].at(end), end) : item; // what a row that is a group of its own starts (0) or ends (-1) with
    const sign = item => typeof item === 'number' && !pieces[item].kind ? pieces[item].sign : 0, bracket = item => typeof item === 'number' ? pieces[item].bracket : undefined;
    const line = (row, later) => { // later is for a cell after the first, where a sign in front has something before it
      const parts = [], open = []; let x = 0, up = TALL, down = TALL;
      row.forEach((item, n) => {
        const before = row[n - 1], after = row[n + 1];
        if (item[0] === 'gap') { x += .16; return; }
        if (item[0] === 'power') {
          const [, power, raised] = item, a = line(power), base = parts.at(-1), size = raised ? 1 : SMALL, lift = (raised ? 0 : RAISED) + (base ? Math.max(0, base.box.up - TALL) : 0); x += raised ? 0 : .04; // ² is small and raised as it is
          parts.push({ x, size, lift, box: a }); x += a.wide * size + (raised ? 0 : .02); up = Math.max(up, lift + a.up * size); return;
        }
        const mark = sign(item), unary = mark === 2 && (n ? sign(before) || bracket(before) === '(' : !later && row.length > 1), room = mark && !unary ? GAP : 0, lead = pieces[item]?.func && n && !sign(before) && !['(', '|'].includes(bracket(before)) && before[0] !== 'gap' ? .17 : 0;
        const box = Array.isArray(item) ? groups[item[0]](item, row) : letters(item), side = box.side ?? 0; if (!n) x += box.over ?? 0;
        x += (n ? room : 0) + lead + (n && !sign(before) && before[0] !== 'gap' ? side : 0);
        parts.push({ x, size: 1, lift: 0, box, item }); x += box.wide + (after === undefined ? box.over ?? 0 : room + (sign(after) ? 0 : side) + (pieces[item]?.func === 1 && after !== undefined && bracket(after) !== '(' ? .17 : 0));
        if (bracket(item) === '(') open.push(parts.length - 1);
        if (bracket(item) === ')' && open.length) { // brackets are as tall as what is in them
          const first = open.pop(), within = parts.slice(first + 1, -1), high = Math.max(TALL, ...within.map(p => p.box.up * p.size + p.lift)), low = Math.max(TALL, ...within.map(p => p.box.down * p.size - p.lift)), tall = (high + low) / 2 / TALL;
          if (tall > 1.25) {
            const size = Math.min(1.3, 1 + .2 * (tall - 1)), // most of the height comes from stretching, because a bracket that is only made larger gets thicker as well
               closing = parts.at(-1), more = box.wide * (size - 1), ahead = row[row.indexOf(parts[first].item) - 1],
               clear = ahead === undefined || ahead[0] === 'gap' || sign(ahead) || bracket(ahead) ? 0 : .17, // it bulges towards what is in front of it
               lean = within.at(-1)?.lift > RAISED ? .12 : 0; // the other one leans in at the top, where a power on something tall is
            parts[first].box = letters(parts[first].item, size, tall / size, (low - high) / 2); closing.box = letters(item, size, tall / size, (low - high) / 2);
            parts[first].x += clear; for (const p of parts.slice(first + 1)) p.x += clear + more; closing.x += lean; x += clear + 2 * more + lean;
          }
        }
        up = Math.max(up, parts.at(-1).box.up); down = Math.max(down, parts.at(-1).box.down);
      });
      return { wide: x, up, down, put: (x0, y, s) => parts.forEach(p => p.box.put(x0 + p.x * s, y - p.lift * s, p.size * s)) };
    };

    function lines([, ...rows], nested) {
      const laid = rows.map(row => typeof row === 'number' ? { rule: row, up: .06, down: .06, cells: [] } : { cells: row.map(([mark, items, rule], c) => { const before = row[c - 1]?.[1].at(-1), later = c > 0 && (before === undefined || !sign(before) && !pieces[before]?.words); return { mark, items, rule, later, box: line(items, later) }; }) });
      const marked = laid.some(row => row.cells.length > 1), columns = Math.max(...laid.map(row => row.cells.length)), at = [0], room = [];
      for (let c = 0; c < columns; c++) {
        room[c] = Math.max(0, ...laid.map(({ cells }) => cells[c]?.mark === ':' ? cells[c].box.wide : 0)); // how wide a column with things in the middle of it is
        const snug = laid.some(({ cells }) => cells.length > c + 1 && cells[c].items.some(area) && cells[c + 1].items.some(area)); // the parts of a shape that has been cut up are close together
        if (c + 1 < columns) at[c + 1] = Math.max(...laid.filter(row => row.cells.length > c + 1).map(({ cells }) => {
          const a = cells[c].items, b = cells[c + 1].items, end = tip(a.at(-1), -1), start = tip(b[0], 0);
          const gap = snug ? .08 : cells[c + 1].mark === '||' ? .7 : !a.length ? .02 : !b.length && cells[c + 2] && !sign(end) ? .14 : bracket(end) === '(' || bracket(start) === ')' ? .03 : bracket(start) === '(' ? .08 : sign(end) || sign(start) && cells[c + 1].later ? GAP : .55;
          return at[c] + Math.max(cells[c].box.wide, room[c]) + gap;
        }));
      }
      for (const row of laid) if (row.rule === undefined) {
        const filled = row.cells.filter(cell => cell.items.length).map(cell => cell.box);
        const blank = row.cells.every(cell => cell.items.every(item => item[0] === 'gap')); // a line with only a gap in it is a gap between lines
        row.up = blank ? .08 : Math.max(...filled.map(box => box.up)); row.down = blank ? .08 : Math.max(...filled.map(box => box.down));
        row.cells.forEach((cell, c) => { cell.x = at[c] + (cell.mark === ':' ? (room[c] - cell.box.wide) / 2 : 0); }); row.wide = Math.max(...row.cells.map(cell => cell.x + cell.box.wide));
      }
      const w = Math.max(...laid.map(row => row.wide ?? 0)); let y = 0;
      laid.forEach((row, n) => { if (n) y += laid[n - 1].down + row.up + LEAD * (shaded(laid[n - 1]) && shaded(row) ? .27 : laid[n - 1].rule === undefined && row.rule === undefined ? 1 : .6); row.y = y; });
      const top = laid[0].up, bottom = laid.at(-1).y + laid.at(-1).down, middle = nested && laid.length > 1 ? (bottom - top) / 2 : 0;
      return { wide: w, up: top + middle, down: bottom - middle, put: (x, y, s) => {
        for (const row of laid) {
          const height = y + (row.y - middle) * s;
          if (row.rule !== undefined) { draw(row.rule, x, height, w * s); continue; }
          const inset = marked || align === 'left' ? 0 : (w - row.wide) / 2;
          for (const cell of row.cells) if (cell.items.length) cell.box.put(x + (cell.x + inset) * s, height, s);
        }
        laid.forEach((row, n) => row.cells.forEach((cell, c) => { if (cell.mark === '||') { // each line has its own piece of the line that is drawn down
          const from = !n ? -top : laid[n - 1].rule === undefined ? (laid[n - 1].y + laid[n - 1].down + row.y - row.up) / 2 : laid[n - 1].y, to = n === laid.length - 1 ? bottom : laid[n + 1].rule === undefined ? (row.y + row.down + laid[n + 1].y - laid[n + 1].up) / 2 : laid[n + 1].y;
          draw(cell.rule, x + (at[c] - .35) * s, y + ((from + to) / 2 - middle) * s, .03, (to - from) * s);
        } }));
      } };
    }
    const box = lines(stage.layout);
    return { ...box, out, set: (x, y) => { box.put(x, y, 1); for (const at of out) if (at && !at.ready) { at.x *= big; at.y *= big; at.size *= big; } return out; } };
  };

  /* Would two things that move run into each other on the way? A piece that would is marked, so that it fades instead of sliding. */
  const half = at => at.ready ? null : [at.wide * at.size / 2, .36 * at.size * (at.stretch ?? 1)];
  const collide = (a, b, c, d, pace) => { // a goes to b while c goes to d
    const A = half(b), C = half(d); if (!A || !C) return false;
    for (let p = 0; p <= 1.001; p += .05) {
      const q = pace(p), x = Math.abs(mix(a.x, b.x, p) - mix(c.x, d.x, q)), y = Math.abs(mix(a.y, b.y, p) - mix(c.y, d.y, q));
      if (A[0] + C[0] - x > .14 * big && A[1] + C[1] - y > .12 * big) return true;
    }
    return false;
  };
  const choose = () => stages.forEach((stage, k) => {
    if (!k) return;
    const staying = actors.filter(a => a.born < k && a.gone > k).map(actor => { const i = actor.places[k - 1 - actor.born], j = actor.places[k - actor.born]; return { actor, i, j, a: places[k - 1][i], b: places[k][j], late: Math.max(0, turnOf(k, i, j)) }; });
    const pace = (one, other) => one.late === other.late ? p => p : one.late > other.late ? () => 1 : () => 0;
    const hits = new Map(staying.map(one => [one, new Set()]));
    staying.forEach((one, n) => { one.actor.fades.delete(k); staying.slice(n + 1).forEach(two => { if (collide(one.a, one.b, two.a, two.b, pace(one, two))) { hits.get(one).add(two); hits.get(two).add(one); } }); });
    const far = one => Math.hypot(one.a.x - one.b.x, one.a.y - one.b.y);
    for (;;) {
      const worst = [...hits.keys()].reduce((x, y) => hits.get(y).size > hits.get(x).size || hits.get(y).size === hits.get(x).size && far(y) > far(x) ? y : x, staying[0]);
      if (!worst || !hits.get(worst).size) break;
      worst.actor.fades.add(k); for (const other of hits.get(worst)) hits.get(other).delete(worst); hits.get(worst).clear();
    }
    const within = (group, j) => Array.isArray(group) ? group.some(x => within(x, j)) : group === j;
    const find = (row, rule) => { if (!Array.isArray(row)) return; if (row[1] === rule && typeof row[0] === 'string') return row; for (const x of row) { const found = find(x, rule); if (found) return found; } };
    for (const rule of staying) if (rule.actor.it.kind) { // the parts of a fraction that go the same way as each other all slide or all fade
      const group = find(stage.layout, rule.j), whole = group ? staying.filter(s => s === rule || !s.actor.it.kind && within(group, s.j) && Math.hypot(s.b.x - s.a.x - rule.b.x + rule.a.x, s.b.y - s.a.y - rule.b.y + rule.a.y) < .3 * big) : [];
      if (whole.length > 1 && far(rule) > .05 * big && whole.some(s => s.actor.fades.has(k))) whole.forEach(s => s.actor.fades.add(k));
    }

    // things that come together sit side by side when they get there
    const teams = []; // pieces that go the same way as each other, such as the parts of a fraction. If one of them has something in its way, none of them slides
    const join = (a, b, i, j, done) => { const dx = b.x - a.x, dy = b.y - a.y, one = { a, b, i, j, done }, team = teams.find(team => Math.hypot(team.dx - dx, team.dy - dy) < .12 * big); if (team) team.push(one); else teams.push(Object.assign([one], { dx, dy })); };
    const guests = {};
    for (const actor of actors) if (actor.gone === k && actor.into !== undefined) { const i = actor.visitor ? actor.from : actor.places.at(-1); (guests[actor.into] ??= []).push({ actor, i, a: places[k - 1][i] }); }
    for (const [target, list] of Object.entries(guests)) {
      const j = +target, there = places[k][j], shared = list.length > 1 || list[0].actor.visitor, size = there.size, W = one => one.a.ready ? 0 : one.a.wide * size, joining = !playing[k][j].made;
      list.sort((p, q) => p.a.x - q.a.x); let x = there.x - sum(list.map(W)) / 2;
      for (const one of list) {
        const w = W(one), slot = { ...one.a, x: joining || list.length === 1 || list.every(one => one.actor.it.html === stage.pieces[j].html) ? there.x : x + w / 2, y: there.y, shared }; if (!one.a.ready) slot.size = size; else { slot.wide = there.wide; if (there.tall !== undefined) slot.tall = there.tall; }
        x += w; one.actor.slot = slot;
        const d = Math.hypot(one.a.x - slot.x, one.a.y - slot.y) || 1, near = Math.min(1, .75 * big / d);
        join(one.a, slot, one.i, j, free => { if (one.actor.visitor) one.actor.near = free ? undefined : { ...slot, x: mix(slot.x, one.a.x, near), y: mix(slot.y, one.a.y, near) }; else one.actor.stuck = !free; });
      }
    }
    for (const actor of actors) if (actor.close && actor.born === k) { // it only comes a little way, because it doesn't look like what it comes out of
      const from = places[k - 1][actor.from], to = places[k][actor.places[0]], near = Math.min(1, .75 * big / (Math.hypot(from.x - to.x, from.y - to.y) || 1)); actor.start = { ...to, x: mix(to.x, from.x, near), y: mix(to.y, from.y, near) };
    }
    for (const actor of actors) if (actor.born === k && !actor.visitor && actor.from !== undefined) join(actor.start ?? places[k - 1][actor.from], places[k][actor.places[0]], actor.from, actor.places[0], free => { actor.still = !free; });
    for (const team of teams) {
      const from = new Set(team.map(one => one.i)), to = new Set(team.map(one => one.j));
      const free = stage.far || !team.some(({ a, b, i, j }) => staying.some(one => !from.has(one.i) && !to.has(one.j) && !one.actor.fades.has(k) && collide(a, b, one.a, one.b, pace({ late: Math.max(0, turnOf(k, i, j)) }, one))));
      team.forEach(one => one.done(free));
    }
    for (const i of new Set(stage.links.map(link => link[0]))) if (stages[k - 1].pieces[i].kind === 'area') { // a shape that is cut up starts as its parts, where they are in the whole
      const parts = stage.links.filter(link => link[0] === i).map(link => link[1]), whole = places[k - 1][i]; if (parts.length < 2) continue;
      const all = parts.map(j => places[k][j]), low = (at, size) => Math.min(...all.map(p => p[at] - p[size] / 2)), high = (at, size) => Math.max(...all.map(p => p[at] + p[size] / 2)), wide = whole.wide / (high('x', 'wide') - low('x', 'wide')), tall = whole.tall / (high('y', 'tall') - low('y', 'tall'));
      for (const j of parts) { const p = places[k][j]; (playing[k][j].cut ??= {})[k] = { ...p, x: whole.x - whole.wide / 2 + (p.x - low('x', 'wide')) * wide, y: whole.y - whole.tall / 2 + (p.y - low('y', 'tall')) * tall, wide: p.wide * wide, tall: p.tall * tall }; }
    }
    stage.cancel.forEach((group, g) => { if (!times[k].strike[g].meet) return; // two that cancel come together, one over the other
      const rows = {}; for (const i of group) (rows[line(k - 1, i)] ??= []).push(places[k - 1][i]);
      const all = Object.values(rows).map(row => { const xs = row.flatMap(p => [p.x - p.wide * p.size / 2, p.x + p.wide * p.size / 2]); return { row, x: (Math.min(...xs) + Math.max(...xs)) / 2, y: sum(row.map(p => p.y)) / row.length }; }).sort((p, q) => p.y - q.y);
      const x = sum(all.map(p => p.x)) / all.length, y = sum(all.map(p => p.y)) / all.length;
      for (const i of group) { const p = places[k - 1][i], n = all.findIndex(({ row }) => row.includes(p)); playing[k - 1][i].meet = { x: p.x + x - all[n].x, y: p.y + y - all[n].y + (n - (all.length - 1) / 2) * big }; } });
  });

  const plan = { steps: says, high: 0, lay(long) {
    const wide = {}; for (const { pieces } of stages) for (const it of pieces) if (!it.kind) wide[it.html] ??= long(it.html);
    const boxes = stages.map(stage => layout(stage, wide)), W = Math.max(...boxes.map(box => box.wide)) + .04, up = Math.max(...boxes.map(box => box.up)) + .05, down = Math.max(...boxes.map(box => box.down));
    plan.high = (up + down) * big;
    places = boxes.map(box => box.set(align === 'left' ? 0 : (W - box.wide) / 2, up)); choose();
    return W * big;
  } };
  return plan;
};
/* Shows one derivation in somebody else's page, where the script tag is. It has its own shadow tree, so that the page's styles and
   these leave each other alone. The words take the page's typeface and colour, and the maths is light or dark to suit them. */
const embed = (plan, label) => { // STYLES, DARK and LIGHT come from build.py, out of the page's own styles
  const tag = document.currentScript;
  if (!tag || !document.body?.contains(tag)) throw new Error('A euleri derivation is shown where its script tag is, so the tag belongs in the body of the page, and can’t have type="module".');
  const place = document.createElement('euleri-derivation'), inside = place.attachShadow({ mode: 'open' }), sheet = new CSSStyleSheet(), figure = document.createElement('figure');
  sheet.replaceSync(STYLES); inside.adoptedStyleSheets = [sheet];
  figure.className = 'moving'; inside.append(figure); tag.after(place);

  const FONT = 'STIX Two Text';
  if (tag.dataset.fonts !== 'none' && ![...document.fonts].some(face => face.family.includes(FONT)) && !document.getElementById('euleri-fonts'))
    document.head.append(Object.assign(document.createElement('link'), { id: 'euleri-fonts', rel: 'stylesheet', href: 'https://fonts.googleapis.com/css2?family=STIX+Two+Text:ital,wght@0,400;0,500;1,400;1,500&display=swap' }));

  const dot = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true });
  const suit = () => { // light words mean a dark page
    const { color, fontFamily } = getComputedStyle(place);
    dot.fillStyle = color; dot.fillRect(0, 0, 1, 1);
    const [r, g, b] = dot.getImageData(0, 0, 1, 1).data, on = r * .3 + g * .59 + b * .11 > 128;
    for (const [name, value] of Object.entries(on ? DARK : LIGHT)) figure.style.setProperty('--' + name, value);
    figure.style.setProperty('--words', fontFamily); figure.style.colorScheme = on ? 'dark' : 'light';
  };
  suit();
  figure.addEventListener('transitionend', e => { if (e.target === figure) suit(); }); // the styles give the words' colour a very short transition, so this happens when the page changes its theme
  moving(figure, plan);
  figure.setAttribute('aria-label', label);
};
const STYLES = "p{margin:0;text-wrap:pretty}sup{font-size:.8em;line-height:0;white-space:nowrap;margin-right:.09em}sup sup{font-size:.9em}:host{--maths:\"STIX Two Text\",\"STIX Two Math\",\"Cambria Math\",Cambria,Georgia,serif}.m{font-family:var(--maths);font-size:1.12em;line-height:1;color:var(--maths-ink)}var{font-style:italic;font-weight:500}var.in{color:var(--rose)}var.f{padding:0 .16em 0 .1em}.nw{white-space:nowrap}.eq{display:block;margin:.2em 0 0;font-weight:500;line-height:1.45}button{font:500 .875em Inter,system-ui,sans-serif;color:var(--ink);background:transparent;border:1px solid rgb(var(--tint) / .4);border-radius:999px;min-height:40px;padding:0 16px;cursor:pointer}button:hover{background:rgb(var(--tint) / .2)}button:disabled{opacity:.45;cursor:default;background:none}:focus-visible{outline:2px solid var(--rose);outline-offset:2px}figure.moving{max-width:33em}.stage{position:relative;margin:0 auto;font-size:0;user-select:none;-webkit-user-select:none}.t{position:absolute;left:0;top:0;white-space:pre;line-height:1;font-family:var(--maths);color:var(--maths-ink)}.t .m{font-size:1em}.t sup{font-size:.72em;margin:0 0 0 .04em}.t.hot,.t.hot *{color:var(--amber)}.t.dim,.t.dim *{color:var(--dusk)}.t u{position:absolute;right:calc(100% + .22em);text-decoration:none}.t u~i{left:-1.02em}.t i{position:absolute;left:-.06em;right:-.06em;top:50%;height:2px;border-radius:2px;background:var(--amber);transform-origin:0 50%}.t hr{height:1px;margin:0;border:0;background:rgb(var(--tint) / .8)}.t hr.down{width:1px;height:100%}.t hr.brace{box-sizing:border-box;border:.045em solid;border-bottom:0;border-radius:.12em .12em 0 0;opacity:.8;background:none}.t hr.over{height:2px;background:var(--teal)}.t hr.area{height:100%;color:inherit;background:currentColor;opacity:.2}.t .words{font:500 .54em/1 Inter,system-ui,sans-serif}.says{min-height:3.1em;margin:.7em 0 .5em;font-size:1em;color:var(--ink)}.play{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:12px}.play button{min-width:4.8em}.play button:last-child{background:rgb(var(--tint) / .35)}.track{position:relative}.track input{appearance:none;-webkit-appearance:none;position:relative;display:block;width:100%;height:44px;margin:0;background:none;cursor:pointer}.track input::-webkit-slider-runnable-track{height:2px;background:rgb(var(--tint) / .6)}.track input::-moz-range-track{height:2px;background:rgb(var(--tint) / .6)}.track input::-webkit-slider-thumb{-webkit-appearance:none;width:20px;height:20px;margin-top:-9px;border:0;border-radius:50%;background:var(--amber)}.track input::-moz-range-thumb{width:20px;height:20px;border:0;border-radius:50%;background:var(--amber)}.track b{position:absolute;top:50%;width:8px;height:8px;margin:-4px;border-radius:50%;background:var(--dusk)}@media (max-width:640px){.play{gap:8px}.play button{min-width:4.2em}}*{box-sizing:border-box;min-width:0}:host{display:block;margin:1.5em 0}figure{--ink:currentColor;margin:0 auto;font-size:1em;font-weight:400;font-style:normal;line-height:1.55;letter-spacing:normal;word-spacing:normal;text-align:left;text-indent:0;text-transform:none;white-space:normal;direction:ltr;transition:color .01s}button{font-family:inherit}.t .words{font-family:var(--words)}",
  DARK = {"rose": "#ff8fa3", "amber": "#f4be7a", "teal": "#5cbeba", "maths-ink": "#a9cbff", "dusk": "#a08bb9", "tint": "143 122 168"},
  LIGHT = {"rose": "#c42450", "amber": "#b26a08", "teal": "#00827e", "maths-ink": "#1d52b8", "dusk": "#6f5a8a", "tint": "111 84 144"};
