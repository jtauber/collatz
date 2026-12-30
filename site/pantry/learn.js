// The tutorial's "try a number" boxes. Each <form class="widget" data-widget="…"> follows a
// start to 1 and reports what happened: data-widget="trajectory" uses the 3n + 1 rule as it
// is usually stated, and "shortcut" uses the shortcut map T, which halves 3n + 1 at once and
// records which steps were odd. Numbers are BigInts, so any size of start works.
(() => {
  const NS = "http://www.w3.org/2000/svg";
  const LIMIT = 100000; // steps before giving up (no start is known to need anywhere near this many)
  const SHOWN = 400; // terms listed in full
  const group = v => v.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
  const bits = v => v.toString(2).length;

  const svg = (name, attrs, parent) => {
    const e = document.createElementNS(NS, name);
    for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
    if (parent) parent.appendChild(e);
    return e;
  };

  // The values against the step number. Small values are drawn as they are; once any value
  // passes 2^900 the chart switches to binary length, which a Number can always hold.
  const plot = (values, top) => {
    const W = 640, H = 200, L = 52, R = 8, T = 10, B = 24;
    const byBits = bits(top) > 900;
    const y = byBits ? values.map(bits) : values.map(Number);
    const most = Math.max(...y), x = i => L + (W - L - R) * i / Math.max(1, values.length - 1);
    const fig = svg("svg", { viewBox: `0 0 ${W} ${H}`, role: "img",
      "aria-label": `The values plotted against the step number, peaking at ${group(top)}` });
    svg("line", { x1: L, y1: H - B, x2: W - R, y2: H - B, class: "axis" }, fig);
    svg("line", { x1: L, y1: T, x2: L, y2: H - B, class: "axis" }, fig);
    const at = v => H - B - (H - B - T) * v / most;
    svg("polyline", { class: "line", points: y.map((v, i) => `${x(i).toFixed(1)},${at(v).toFixed(1)}`).join(" ") }, fig);
    const label = (tx, ty, words, anchor) => { const t = svg("text", { x: tx, y: ty, class: "tick", "text-anchor": anchor }, fig); t.textContent = words; };
    label(L - 6, at(most) + 4, byBits ? `${most} bits` : most >= 1e6 ? most.toExponential(1) : group(BigInt(Math.round(most))), "end");
    label(L - 6, H - B + 4, "0", "end");
    label(L, H - 6, "step 0", "start");
    label(W - R, H - 6, `step ${values.length - 1}`, "end");
    return fig;
  };

  const follow = (n, shortcut) => {
    const values = [n];
    let odd = 0, parity = "";
    while (n !== 1n && values.length <= LIMIT) {
      const isOdd = n % 2n === 1n;
      if (isOdd) odd++;
      if (shortcut) parity += isOdd ? "1" : "0";
      n = isOdd ? (shortcut ? (3n * n + 1n) / 2n : 3n * n + 1n) : n / 2n;
      values.push(n);
    }
    return { values, odd, parity, reached: n === 1n };
  };

  const para = (out, html) => { const p = document.createElement("p"); p.innerHTML = html; out.appendChild(p); return p; };

  const run = form => {
    const out = form.querySelector(".widget-out"), shortcut = form.dataset.widget === "shortcut";
    const text = form.elements.n.value.replace(/[\s,_]/g, "");
    out.replaceChildren();
    if (!/^[0-9]+$/.test(text) || BigInt(text) < 1n) { para(out, "Type a whole number, 1 or more."); return; }
    if (text.length > 2000) { para(out, "Try a number with fewer than 2,000 digits."); return; }
    const start = BigInt(text), { values, odd, parity, reached } = follow(start, shortcut);
    const steps = values.length - 1, top = values.reduce((a, b) => (b > a ? b : a));
    if (!reached) { para(out, `No 1 after ${group(LIMIT)} steps. That would be a remarkable discovery; check the number.`); return; }
    if (steps === 0) { para(out, shortcut ? "1 is already 1. Under the shortcut map it goes 1 → 2 → 1 for ever: that is the cycle every start is believed to fall into." : "1 is already 1. Under the rule it goes 1 → 4 → 2 → 1 for ever: that is the cycle every start is believed to fall into."); return; }
    const height = top === start ? "It never rises above where it started." : `Its highest value is <b>${group(top)}</b>, ${top / start >= 2n ? `about ${group(top / start)} times` : "a little more than"} the start.`;
    para(out, `<b>${group(start)}</b> reaches 1 after ${steps === 1 ? "<b>one</b> step, a halving." : `<b>${group(steps)}</b> steps, ${group(odd)} of them odd and ${group(steps - odd)} even.`} ${height}`);
    out.appendChild(plot(values, top));
    const seq = document.createElement("div");
    seq.className = "seq";
    const listed = values.slice(0, SHOWN).map(v => (v % 2n === 1n ? `<b>${group(v)}</b>` : group(v))).join(" → ");
    seq.innerHTML = listed + (values.length > SHOWN ? ` → … (${group(values.length - SHOWN)} more)` : "");
    out.appendChild(seq);
    const key = para(out, "Odd values are in bold.");
    key.className = "fine";
    if (shortcut) {
      const p = para(out, "Parity vector, 1 for each odd step and 0 for each even one:");
      const b = document.createElement("div");
      b.className = "bits";
      b.textContent = parity.length > 2000 ? parity.slice(0, 2000) + "…" : parity;
      p.after(b);
    }
  };

  for (const form of document.querySelectorAll("form.widget")) {
    form.addEventListener("submit", e => { e.preventDefault(); run(form); });
    run(form);
  }
})();
