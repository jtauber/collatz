// The drawing on the Citation graph page. build.py puts the data in the figure as JSON:
//   n: one row per work, [id, kind, label, title, author, url, x, y, cites, cited]
//   e: one pair per citation, [index of the citing work, index of the cited work]
// The layout is computed when the data is built (citegraph_draw.py); this script only draws it.
// Marks and labels keep their size on screen while the view zooms, so zooming in spreads a crowd out.
(function () {
  "use strict";
  const KINDS = ["Our papers", "Other work on rStation", "AI-written work elsewhere", "Preprints",
                 "Refereed journals and books", "Software, data and web pages"];
  const NS = "http://www.w3.org/2000/svg", W = 1400, H = 1000, CLOSEST = 140;
  const el = (tag, attrs, parent) => {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  };
  const add = (tag, parent, text, cls) => {
    const e = document.createElement(tag);
    if (text != null) e.textContent = text;
    if (cls) e.className = cls;
    parent.appendChild(e);
    return e;
  };
  const poly = (m, turn, r) => "M" + Array.from({length: m}, (_, i) => {
    const a = turn + i * 2 * Math.PI / m;
    return (r * Math.cos(a)).toFixed(1) + "," + (r * Math.sin(a)).toFixed(1);
  }).join("L") + "Z";
  // one shape per kind, so that a kind never rests on colour alone
  function shape(kind, r) {
    if (kind == 1) { const s = (r * .89).toFixed(1); return `M-${s},-${s}H${s}V${s}H-${s}Z`; }
    if (kind == 2) return poly(4, 0, r * 1.25);
    if (kind == 3) return poly(3, -Math.PI / 2, r * 1.3);
    if (kind == 4) return poly(6, 0, r * 1.08);
    return `M${r},0A${r},${r} 0 1,0 ${-r},0A${r},${r} 0 1,0 ${r},0Z`;
  }

  function start(fig) {
    const D = JSON.parse(fig.querySelector('script[type="application/json"]').textContent);
    const g = fig.querySelector("svg"), stage = fig.querySelector(".cites-stage"), tip = fig.querySelector(".cites-tip"),
          panel = fig.querySelector(".cites-panel"), legend = fig.querySelector(".cites-legend");
    const idle = panel.textContent;
    const ours = n => /^P\d/.test(n[0]);
    const rad = n => Math.min(14, (n[1] == 0 ? (ours(n) ? 6 : 4) : 2.8) + 1.5 * Math.sqrt(n[9]));
    const out = D.n.map(() => []), inn = D.n.map(() => []);
    const edges = el("g", {}, g), nodes = el("g", {}, g), names = el("g", {}, g);
    const lines = D.e.map(([a, b]) => {
      out[a].push(b); inn[b].push(a);
      return el("line", {x1: D.n[a][6], y1: D.n[a][7], x2: D.n[b][6], y2: D.n[b][7]}, edges);
    });
    const marks = [], labels = [], hidden = new Set();
    let pin = -1, focal = -1, near = new Set(), vb = [0, 0, W, H], drag = null, dragged = 0;

    // larger marks first, so that small ones stay on top and can be reached
    D.n.map((_, i) => i).sort((a, b) => rad(D.n[b]) - rad(D.n[a])).forEach(i => {
      const n = D.n[i];
      const m = el("path", {d: shape(n[1], rad(n)), class: "node k" + n[1]}, nodes);
      if (ours(n)) { m.setAttribute("tabindex", "0"); m.setAttribute("role", "button"); m.setAttribute("aria-label", n[2] + ": " + n[3]); }
      m.addEventListener("mouseenter", ev => { if (pin < 0) focus(i); show(i, ev); });
      m.addEventListener("mousemove", ev => show(i, ev));
      m.addEventListener("mouseleave", () => { tip.style.display = "none"; if (pin < 0) focus(-1); });
      m.addEventListener("click", ev => { ev.stopPropagation(); select(pin == i ? -1 : i); });
      m.addEventListener("keydown", ev => { if (ev.key == "Enter" || ev.key == " ") { ev.preventDefault(); select(pin == i ? -1 : i); } });
      marks[i] = m;
      if (n[2]) { labels[i] = el("text", ours(n) ? {class: "mine"} : {}, names); labels[i].textContent = n[2]; }
    });

    const byWeight = D.n.map((_, i) => i).filter(i => labels[i]).sort((a, b) => (ours(D.n[b]) - ours(D.n[a])) || D.n[b][9] - D.n[a][9]);

    // place everything for the present view: u is the number of drawing units in one pixel
    function layout() {
      const u = vb[2] / (g.clientWidth || W), zoom = W / vb[2];
      const least = zoom >= 3 ? 1 : zoom >= 2 ? 2 : zoom >= 1.4 ? 3 : 5, taken = [];
      g.setAttribute("viewBox", vb.map(v => +v.toFixed(2)).join(" "));
      g.style.setProperty("--u", u.toFixed(4));
      g.style.touchAction = zoom > 1.001 ? "none" : "pan-y";
      D.n.forEach((n, i) => {
        marks[i].style.display = hidden.has(n[1]) ? "none" : "";
        marks[i].setAttribute("transform", `translate(${n[6]},${n[7]}) scale(${u.toFixed(4)})`);
      });
      // names: our papers always; then the selected work's neighbours and the most cited, as far as they fit without overlapping
      const name = i => {
        const n = D.n[i], t = labels[i], must = ours(n) || i == focal;
        let seen = !hidden.has(n[1]) && (must || near.has(i) || n[9] >= least);
        if (seen) {
          const x = n[6] + (rad(n) + 3) * u, y = n[7] + 4 * u, wide = n[2].length * (ours(n) ? 7.6 : 6.1) * u;
          const box = [x - 2 * u, y - 11 * u, x + wide, y + 4 * u];
          if (!must && taken.some(b => box[0] < b[2] && box[2] > b[0] && box[1] < b[3] && box[3] > b[1])) seen = false;
          else { taken.push(box); t.setAttribute("x", x.toFixed(1)); t.setAttribute("y", y.toFixed(1)); }
        }
        t.style.display = seen ? "" : "none";
      };
      byWeight.filter(i => near.has(i)).forEach(name);
      byWeight.filter(i => !near.has(i)).forEach(name);
      D.e.forEach(([a, b], k) => { lines[k].style.display = hidden.has(D.n[a][1]) || hidden.has(D.n[b][1]) ? "none" : ""; });
    }

    function focus(i) {
      g.classList.toggle("focus", i >= 0);
      near.forEach(j => { marks[j].classList.remove("on"); if (labels[j]) labels[j].classList.remove("on"); });
      lines.forEach(l => l.removeAttribute("class"));
      focal = i;
      near = new Set(i < 0 ? [] : [i, ...out[i], ...inn[i]]);
      near.forEach(j => { marks[j].classList.add("on"); if (labels[j]) labels[j].classList.add("on"); });
      if (i >= 0) D.e.forEach(([a, b], k) => { if (a == i) lines[k].setAttribute("class", "out"); else if (b == i) lines[k].setAttribute("class", "in"); });
      layout();
    }

    const about = n => (n[4] ? n[4] + " · " : "") + KINDS[n[1]];
    function show(i, ev) {
      const n = D.n[i], box = stage.getBoundingClientRect();
      tip.textContent = "";
      add("strong", tip, n[3] || n[2]);
      add("div", tip, about(n) + (n[8] ? " · cites " + n[8] : "") + " · cited by " + n[9]);
      tip.style.display = "block";
      const x = ev.clientX - box.left, y = ev.clientY - box.top;
      tip.style.left = Math.max(4, Math.min(x + 14, box.width - tip.offsetWidth - 6)) + "px";
      tip.style.top = (y + 16 + tip.offsetHeight > box.height ? Math.max(4, y - tip.offsetHeight - 10) : y + 16) + "px";
    }

    function chips(title, list) {
      if (!list.length) return;
      add("p", panel, title + " (" + list.length + ")");
      const ul = add("ul", panel);
      list.slice().sort((a, b) => D.n[b][9] - D.n[a][9]).forEach(j => {
        const b = add("button", add("li", ul), D.n[j][2] || D.n[j][3].slice(0, 28));
        b.type = "button"; b.title = D.n[j][3];
        b.addEventListener("click", () => select(j));
      });
    }
    function select(i) {
      pin = i; focus(i); panel.textContent = "";
      if (i < 0) { panel.textContent = idle; return; }
      const n = D.n[i], h = add("h3", panel);
      if (/^(https:\/\/|\/)/.test(n[5])) { const a = add("a", h, n[3] || n[2]); a.href = n[5]; } else h.textContent = n[3] || n[2];
      add("p", panel, about(n));
      chips("Cites", out[i]); chips("Cited by", inn[i]);
    }
    g.addEventListener("click", () => { if (pin >= 0 && performance.now() - dragged > 300) select(-1); });

    KINDS.forEach((name, k) => {
      const count = D.n.filter(n => n[1] == k).length;
      if (!count) return;
      const b = add("button", legend); b.type = "button"; b.setAttribute("aria-pressed", "true");
      el("path", {d: shape(k, 6.5), class: "node k" + k}, el("svg", {viewBox: "-10 -10 20 20", "aria-hidden": "true"}, b));
      b.appendChild(document.createTextNode(name + " ")); add("b", b, count);
      b.addEventListener("click", () => {
        const off = b.getAttribute("aria-pressed") == "true";
        b.setAttribute("aria-pressed", off ? "false" : "true");
        if (off) hidden.add(k); else hidden.delete(k);
        layout();
      });
    });

    // zoom about a point given as fractions of the drawing's width and height
    function zoomAt(px, py, by) {
      const w = Math.min(W, Math.max(CLOSEST, vb[2] * by)), h = w * H / W;
      move(vb[0] + px * (vb[2] - w), vb[1] + py * (vb[3] - h), w, h);
    }
    function move(x, y, w, h) {
      vb = [Math.max(0, Math.min(x, W - w)), Math.max(0, Math.min(y, H - h)), w, h];
      layout();
    }
    const zoom = add("div", stage, null, "cites-zoom");
    [["+", "Zoom in", () => zoomAt(.5, .5, 1 / 1.5)], ["−", "Zoom out", () => zoomAt(.5, .5, 1.5)],
     ["Reset", "Show the whole drawing", () => move(0, 0, W, H)]].forEach(([text, label, act]) => {
      const b = add("button", zoom, text); b.type = "button"; b.setAttribute("aria-label", label); b.addEventListener("click", act);
    });
    g.addEventListener("wheel", ev => {
      if (!ev.ctrlKey && !ev.metaKey) return;  // a plain scroll moves the page
      ev.preventDefault();
      const box = g.getBoundingClientRect();
      zoomAt((ev.clientX - box.left) / box.width, (ev.clientY - box.top) / box.height, ev.deltaY > 0 ? 1.15 : 1 / 1.15);
    }, {passive: false});
    g.addEventListener("pointerdown", ev => {
      if (ev.target.classList.contains("node") || vb[2] > W - 1) return;
      drag = [ev.clientX, ev.clientY, vb[0], vb[1], false];
      g.setPointerCapture(ev.pointerId); g.style.cursor = "grabbing";
    });
    g.addEventListener("pointermove", ev => {
      if (!drag) return;
      const box = g.getBoundingClientRect();
      if (Math.abs(ev.clientX - drag[0]) + Math.abs(ev.clientY - drag[1]) > 4) drag[4] = true;
      move(drag[2] - (ev.clientX - drag[0]) * vb[2] / box.width, drag[3] - (ev.clientY - drag[1]) * vb[3] / box.height, vb[2], vb[3]);
    });
    const drop = () => { if (drag && drag[4]) dragged = performance.now(); drag = null; g.style.cursor = ""; };
    g.addEventListener("pointerup", drop);
    g.addEventListener("pointercancel", () => { drag = null; g.style.cursor = ""; });
    if (window.ResizeObserver) new ResizeObserver(layout).observe(g);
    layout();
  }

  document.querySelectorAll("figure.cites").forEach(start);
})();
