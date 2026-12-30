// Draws each <figure class="chart"> from the JSON inside it: a step chart of milestones,
// one line per series, dashed reference lines for other people's results, a crosshair
// with a tooltip, and arrow keys to move it. The table under the chart has the same data.
(() => {
  const NS = "http://www.w3.org/2000/svg";
  const el = (name, attrs = {}, parent) => {
    const e = document.createElementNS(NS, name);
    for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
    if (parent) parent.appendChild(e);
    return e;
  };
  // Unicode superscript digits come from different blocks and fonts draw them at
  // different sizes, so runs of them are set as real superscripts instead.
  const SUP = /[\u2070\u00b9\u00b2\u00b3\u2074-\u2079]+/g;
  const digits = run => run.replace(/./g, c => "\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079".indexOf(c));
  const pieces = words => {
    const out = []; let last = 0;
    for (const m of words.matchAll(SUP)) {
      if (m.index > last) out.push([words.slice(last, m.index), false]);
      out.push([digits(m[0]), true]);
      last = m.index + m[0].length;
    }
    if (last < words.length) out.push([words.slice(last), false]);
    return out;
  };
  const text = (parent, x, y, words, cls, anchor = "start") => {
    const t = el("text", { x, y, class: cls, "text-anchor": anchor }, parent);
    let raised = false;
    for (const [part, up] of pieces(words)) {
      const span = el("tspan", {}, t);
      if (up !== raised) span.setAttribute("dy", up ? "-0.4em" : "0.4em");
      if (up) span.setAttribute("font-size", "75%");
      span.textContent = part;
      raised = up;
    }
    return t;
  };
  const html = (node, words) => {
    for (const [part, up] of pieces(words)) {
      if (!up) { node.appendChild(document.createTextNode(part)); continue; }
      const s = document.createElement("sup"); s.textContent = part; node.appendChild(s);
    }
    return node;
  };

  function draw(figure, data) {
    const plot = figure.querySelector(".plot");
    const tip = figure.querySelector(".tip");
    const width = plot.clientWidth;
    if (!width) return;
    const narrow = width < 520;
    const m = { top: 18, right: narrow ? 36 : 40, bottom: 34, left: 34 };
    const height = narrow ? 300 : 340;
    const w = width - m.left - m.right, h = height - m.top - m.bottom;
    const n = data.milestones.length;
    const x = i => m.left + (n === 1 ? w / 2 : (i * w) / (n - 1));
    const y = v => m.top + h - ((v - data.y.min) / (data.y.max - data.y.min)) * h;

    plot.textContent = "";
    const svg = el("svg", { width, height, viewBox: `0 0 ${width} ${height}`, role: "img",
      "aria-label": `${data.title}. ${data.subtitle} The table below the chart has every value.` }, plot);

    // grid and y ticks
    for (let v = Math.ceil(data.y.min / data.y.step) * data.y.step; v <= data.y.max; v += data.y.step) {
      el("line", { x1: m.left, x2: m.left + w, y1: y(v), y2: y(v), class: "grid" }, svg);
      text(svg, m.left - 8, y(v) + 4, String(v), "tick", "end");
    }

    // x ticks: every milestone's name if they fit side by side, otherwise the first and the
    // last with a caption between them (the tooltip and the table name the rest)
    const slot = n > 1 ? w / (n - 1) : w;
    const ticks = data.milestones.map((d, i) => {
      const anchor = i === 0 ? "start" : i === n - 1 ? "end" : "middle";
      return text(svg, x(i) + (i === 0 ? -4 : i === n - 1 ? 4 : 0), m.top + h + 20, d.label, "tick", anchor);
    });
    const boxes = ticks.map(t => t.getBBox());
    const fits = boxes.every((b, i) => i === 0 || boxes[i - 1].x + boxes[i - 1].width + 6 <= b.x);
    if (!fits) {
      ticks.forEach((t, i) => { if (i > 0 && i < n - 1) t.remove(); });
      text(svg, m.left + w / 2, m.top + h + 20, "Lean milestones, in order", "tick", "middle");
    }

    // reference lines, under the data. Wide: named above the right end. Narrow: only the
    // number, in the right margin (the legend names them), unless a line's end label is near.
    const ends = data.series.map(s => data.milestones[n - 1][s.key]);
    for (const r of data.records) {
      el("line", { x1: m.left, x2: m.left + w, y1: y(r.value), y2: y(r.value), class: "ref" }, svg);
      const series = data.series.find(s => s.key === r.series);
      // keep clear of the end-point dot when a series ends just above or below the line
      const crowded = ends.some(v => Math.abs(y(v) - y(r.value)) < 14);
      if (!narrow) {
        const label = text(svg, m.left + w - (crowded ? 12 : 0), y(r.value) - 5, `${r.who}, ${series.name.toLowerCase()} · ${r.value}`, "ref-label", "end");
        // a repository name (owner/repo) is set in monospace, as in the text
        const first = label.firstChild;
        if (r.who.includes("/") && first && first.textContent.startsWith(r.who)) {
          const rest = el("tspan", {}, label);
          rest.textContent = first.textContent.slice(r.who.length);
          label.insertBefore(rest, first.nextSibling);
          first.textContent = r.who;
          first.setAttribute("class", "mono");
        }
        // keep the label off the series: try above the line, then below, sliding left until no step crosses it
        const len = (label.getComputedTextLength() || 6.6 * label.textContent.length) + 4, yr = y(r.value);
        const hits = (lo, hi, top, bottom) => data.series.some(s => data.milestones.some((d, i) => {
          const yi = y(d[s.key]);
          if ((i + 1 < n ? x(i + 1) : x(i)) >= lo && x(i) <= hi && yi > top && yi < bottom) return true; // flat part
          if (i === 0 || x(i) < lo || x(i) > hi) return false;
          const yp = y(data.milestones[i - 1][s.key]);                                           // rise at x(i)
          return Math.min(yp, yi) < bottom && Math.max(yp, yi) > top;
        }));
        const start = m.left + w - (crowded ? 12 : 0);
        search: for (let shift = 0; shift <= w / 2; shift += 8) {
          for (const below of [false, true]) {
            const right = start - shift;
            if (hits(right - len, right, below ? yr + 1 : yr - 16, below ? yr + 16 : yr - 1)) continue;
            label.setAttribute("x", right);
            label.setAttribute("y", below ? yr + 13 : yr - 5);
            break search;
          }
        }
      }
      else if (ends.every(v => Math.abs(y(v) - y(r.value)) >= 14)) text(svg, m.left + w + 9, y(r.value) + 4, String(r.value), "ref-label");
    }

    // the series as steps: each bound holds until the next milestone raises it
    data.series.forEach((s, k) => {
      let path = "";
      data.milestones.forEach((d, i) => {
        path += i === 0 ? `M${x(i)},${y(d[s.key])}` : `H${x(i)}V${y(d[s.key])}`;
      });
      el("path", { d: path, class: `line s${k + 1}` }, svg);
      const last = data.milestones[n - 1];
      const done = last.checked === "yes";
      el("circle", { cx: x(n - 1), cy: y(last[s.key]), r: 4.5, class: `dot s${k + 1}${done ? "" : " open"}` }, svg);
      text(svg, x(n - 1) + 9, y(last[s.key]) + 4, String(last[s.key]), "end-label");
    });

    // crosshair and tooltip
    const cross = el("line", { y1: m.top, y2: m.top + h, class: "cross", visibility: "hidden" }, svg);
    const hits = el("rect", { x: m.left - slot / 2, y: 0, width: w + slot, height, fill: "transparent" }, svg);
    let at = -1;
    const show = i => {
      at = Math.max(0, Math.min(n - 1, i));
      const d = data.milestones[at];
      cross.setAttribute("x1", x(at)); cross.setAttribute("x2", x(at));
      cross.setAttribute("visibility", "visible");
      tip.textContent = "";
      const head = document.createElement("div"); head.className = "tip-head";
      html(head, `${d.label} · ${d.file}`); tip.appendChild(head);
      data.series.forEach((s, k) => {
        const row = document.createElement("div"); row.className = "tip-row";
        const key = document.createElement("span"); key.className = `key s${k + 1}`;
        const v = document.createElement("b"); v.textContent = d[s.key];
        row.append(key, v); html(row, ` ${s.name.toLowerCase()}`);
        tip.appendChild(row);
      });
      const note = document.createElement("div"); note.className = "tip-note";
      html(note, `${d.note}. Checked independently: ${d.checked}.`); tip.appendChild(note);
      tip.hidden = false;
      const left = Math.min(Math.max(x(at) - tip.offsetWidth / 2, 0), width - tip.offsetWidth);
      tip.style.left = `${left}px`;
    };
    const hide = () => { cross.setAttribute("visibility", "hidden"); tip.hidden = true; at = -1; };
    hits.addEventListener("pointermove", e => {
      const box = svg.getBoundingClientRect();
      show(Math.round(((e.clientX - box.left - m.left) / w) * (n - 1)));
    });
    hits.addEventListener("pointerleave", hide);
    svg.setAttribute("tabindex", "0");
    svg.addEventListener("focus", () => show(n - 1));
    svg.addEventListener("blur", hide);
    svg.addEventListener("keydown", e => {
      if (e.key === "ArrowLeft" || e.key === "ArrowRight") {
        show((at < 0 ? n - 1 : at) + (e.key === "ArrowLeft" ? -1 : 1));
        e.preventDefault();
      } else if (e.key === "Escape") hide();
    });
  }

  function start() {
    for (const figure of document.querySelectorAll("figure.chart")) {
      const data = JSON.parse(figure.querySelector("script[type='application/json']").textContent);
      const again = () => draw(figure, data);
      again();
      new ResizeObserver(again).observe(figure.querySelector(".plot"));
    }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
