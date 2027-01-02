"""Layout and drawing for the citation graph built by citegraph.py.

place(graph) gives every node a position with a seeded force-directed layout, so the same data always
gives the same picture. draw(graph) returns a page that shows the graph by itself.
"""
import json, math, random

ORDER = ["ours", "rstation", "ai", "preprint", "journal", "other"]


def place(graph: dict, width: float = 1400.0, height: float = 1000.0, rounds: int = 320) -> None:
    """Fruchterman and Reingold's layout with a pull to the centre. Sets x, y, cites and cited on each node."""
    ids = [n["id"] for n in graph["nodes"]]
    at = {k: i for i, k in enumerate(ids)}
    links = [(at[a], at[b]) for a, b in graph["edges"]]
    n = len(ids)
    rnd = random.Random(65)
    xs = [rnd.uniform(0, width) for _ in ids]
    ys = [rnd.uniform(0, height) for _ in ids]
    k = 0.85 * math.sqrt(width * height / max(n, 1))
    kk = k * k
    heat = width / 7
    for _ in range(rounds):
        dx = [0.0] * n
        dy = [0.0] * n
        for i in range(n):
            xi, yi = xs[i], ys[i]
            fx = fy = 0.0
            for j in range(i + 1, n):
                ax = xi - xs[j]
                ay = yi - ys[j]
                f = kk / (ax * ax + ay * ay + 0.01)
                ax *= f
                ay *= f
                fx += ax
                fy += ay
                dx[j] -= ax
                dy[j] -= ay
            dx[i] += fx
            dy[i] += fy
        for a, b in links:
            ax = xs[a] - xs[b]
            ay = ys[a] - ys[b]
            f = math.sqrt(ax * ax + ay * ay) / k
            dx[a] -= ax * f
            dy[a] -= ay * f
            dx[b] += ax * f
            dy[b] += ay * f
        for i in range(n):
            gx = dx[i] - 0.9 * (xs[i] - width / 2) * (height / width)
            gy = dy[i] - 0.9 * (ys[i] - height / 2)
            size = math.sqrt(gx * gx + gy * gy) + 1e-9
            step = min(size, heat)
            xs[i] += gx / size * step
            ys[i] += gy / size * step
        heat = max(heat * 0.985, 1.5)
    lo_x, hi_x, lo_y, hi_y = min(xs), max(xs), min(ys), max(ys)
    cites = [0] * n
    cited = [0] * n
    for a, b in links:
        cites[a] += 1
        cited[b] += 1
    for i, node in enumerate(graph["nodes"]):
        node["x"] = round(40 + (xs[i] - lo_x) / (hi_x - lo_x or 1) * (width - 190), 1)  # room for a name on the right
        node["y"] = round(40 + (ys[i] - lo_y) / (hi_y - lo_y or 1) * (height - 80), 1)
        node["cites"], node["cited"] = cites[i], cited[i]


def draw(graph: dict) -> str:
    at = {n["id"]: i for i, n in enumerate(graph["nodes"])}
    data = {"n": [[n["id"], ORDER.index(n["kind"]), n.get("label", ""), n.get("title", ""), n.get("author", ""), n.get("url", ""),
                   n["x"], n["y"], n["cites"], n["cited"]] for n in graph["nodes"]],
            "e": [[at[a], at[b]] for a, b in graph["edges"]]}
    return PAGE.replace("@DATA@", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))


PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Citation graph (draft)</title>
<style>
:root{--surface:#fff;--ink:#1d1a22;--soft:#5d5866;--line:#d9d5de;--edge:rgba(60,50,80,.16);
--k0:#0072b2;--k1:#e69f00;--k2:#d55e00;--k3:#009e73;--k4:#cc79a7;--k5:#8a8a8a}
body{margin:0;background:var(--surface);color:var(--ink);font:15px/1.45 Inter,system-ui,sans-serif}
main{max-width:1180px;margin:0 auto;padding:18px 16px 40px}
h1{font-size:1.35rem;margin:0 0 4px}p.lead{margin:0 0 12px;color:var(--soft);max-width:60rem}
.legend{display:flex;flex-wrap:wrap;gap:6px 8px;margin:0 0 8px}
.legend button{font:inherit;font-size:.86rem;color:var(--ink);background:none;border:1px solid var(--line);border-radius:14px;padding:3px 10px 3px 6px;cursor:pointer;display:flex;align-items:center;gap:6px}
.legend button[aria-pressed=false]{opacity:.38}
.legend svg{width:16px;height:16px}.legend b{font-weight:500;color:var(--soft)}
.stage{position:relative;border:1px solid var(--line);border-radius:8px;overflow:hidden}
#g{display:block;width:100%;height:auto;touch-action:none;cursor:grab}
#g line{stroke:var(--edge);stroke-width:1}
#g .node{stroke:var(--surface);stroke-width:1.5;cursor:pointer}
#g .node.ring{stroke:var(--k5)}
#g text{font-size:11px;fill:var(--ink);paint-order:stroke;stroke:var(--surface);stroke-width:3px;pointer-events:none}
#g text.mine{font-size:13px;font-weight:600}
#g.focus line{stroke:rgba(60,50,80,.05)}#g.focus .node{opacity:.13}#g.focus text{opacity:.12}
#g.focus line.out{stroke:#1d1a22;stroke-width:1.4;opacity:.75}#g.focus line.in{stroke:#1d1a22;stroke-width:1.4;opacity:.75;stroke-dasharray:4 3}
#g.focus .node.on,#g.focus text.on{opacity:1}
#tip{position:absolute;pointer-events:none;background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:6px 9px;font-size:.84rem;max-width:22rem;box-shadow:0 2px 10px rgba(0,0,0,.12);display:none}
#tip div{color:var(--soft)}
#panel{margin-top:12px;font-size:.92rem;min-height:4.5rem}#panel h2{font-size:1.02rem;margin:0 0 2px}#panel p{margin:2px 0;color:var(--soft)}
#panel ul{margin:4px 0 0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:4px 6px}
#panel li button{font:inherit;font-size:.82rem;border:1px solid var(--line);background:none;border-radius:10px;padding:1px 8px;cursor:pointer;color:var(--ink)}
.hint{color:var(--soft);font-size:.84rem;margin:6px 0 0}
table{border-collapse:collapse;font-size:.86rem;margin-top:8px}td,th{padding:3px 10px 3px 0;text-align:left;border-bottom:1px solid var(--line)}td.num,th.num{text-align:right}
</style></head><body><main>
<h1>Who cites whom</h1>
<p class="lead" id="lead"></p>
<div class="legend" id="legend"></div>
<div class="stage"><svg id="g" viewBox="0 0 1400 1000" role="img" aria-label="Citation graph of our papers and the works they cite"></svg><div id="tip"></div></div>
<p class="hint">Point at a work to see what it cites (solid lines) and what cites it (dashed). Click to keep it selected; scroll to zoom, drag to move.</p>
<div id="panel"></div>
<details><summary>The most cited works, as a table</summary><table id="top"></table></details>
</main>
<script>
const D=@DATA@;
const K=["Our papers","Other work on rStation","AI-written work elsewhere","Preprints","Refereed journals and books","Software, data and web pages"];
const NS="http://www.w3.org/2000/svg",g=document.getElementById("g"),tip=document.getElementById("tip"),panel=document.getElementById("panel");
const el=(t,a,p)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e};
const rad=n=>Math.min(17,(n[1]==0?7:3.2)+1.7*Math.sqrt(n[9]));
function poly(m,o,r){return "M"+Array.from({length:m},(_,i)=>{const a=o+i*2*Math.PI/m;return (r*Math.cos(a)).toFixed(1)+","+(r*Math.sin(a)).toFixed(1)}).join("L")+"Z"}
function shape(k,r){if(k==1){const s=(r*.89).toFixed(1);return `M-${s},-${s}H${s}V${s}H-${s}Z`}if(k==2)return poly(4,0,r*1.25);if(k==3)return poly(3,-Math.PI/2,r*1.3);if(k==4)return poly(6,0,r*1.08);
 return `M${r},0A${r},${r} 0 1,0 ${-r},0A${r},${r} 0 1,0 ${r},0Z`}
const out=D.n.map(()=>[]),inn=D.n.map(()=>[]);
const eg=el("g",{},g),ng=el("g",{},g),tg=el("g",{},g);
const lines=D.e.map(([a,b])=>{out[a].push(b);inn[b].push(a);return el("line",{x1:D.n[a][6],y1:D.n[a][7],x2:D.n[b][6],y2:D.n[b][7]},eg)});
const idx=D.n.map((_,i)=>i).sort((a,b)=>rad(D.n[b])-rad(D.n[a]));
const marks=[],labels=[];let pin=-1;const hidden=new Set();
for(const i of idx){const n=D.n[i],r=rad(n);
 const m=el("path",{d:shape(n[1],r),transform:`translate(${n[6]},${n[7]})`,class:n[1]==5?"node ring":"node",fill:n[1]==5?"var(--surface)":`var(--k${n[1]})`,tabindex:0},ng);
 m.addEventListener("mouseenter",ev=>{if(pin<0)focus(i);show(i,ev)});m.addEventListener("mousemove",ev=>show(i,ev));
 m.addEventListener("mouseleave",()=>{tip.style.display="none";if(pin<0)focus(-1)});
 m.addEventListener("click",ev=>{ev.stopPropagation();select(pin==i?-1:i)});m.addEventListener("keydown",ev=>{if(ev.key=="Enter")select(pin==i?-1:i)});
 marks[i]=m;
 if(/^P\d/.test(n[0])||n[9]>=7){const t=el("text",{x:n[6]+r+3,y:n[7]+4,class:n[1]==0?"mine":""},tg);t.textContent=n[2];labels[i]=t}}
function focus(i){g.classList.toggle("focus",i>=0);marks.forEach(m=>m.classList.remove("on"));labels.forEach(t=>t&&t.classList.remove("on"));
 lines.forEach(l=>l.removeAttribute("class"));if(i<0)return;
 new Set([i,...out[i],...inn[i]]).forEach(j=>{marks[j].classList.add("on");labels[j]&&labels[j].classList.add("on")});
 D.e.forEach(([a,b],k)=>{if(a==i)lines[k].setAttribute("class","out");else if(b==i)lines[k].setAttribute("class","in")})}
function show(i,ev){const n=D.n[i],b=g.parentNode.getBoundingClientRect();tip.textContent="";const s=document.createElement("strong");s.textContent=n[3]||n[2];tip.appendChild(s);
 const d=document.createElement("div");d.textContent=(n[4]?n[4]+" · ":"")+K[n[1]]+" · cites "+n[8]+", cited by "+n[9];tip.appendChild(d);
 tip.style.display="block";const x=ev.clientX-b.left,y=ev.clientY-b.top;tip.style.left=Math.max(4,Math.min(x+14,b.width-tip.offsetWidth-6))+"px";tip.style.top=(y+16+tip.offsetHeight>b.height?y-tip.offsetHeight-10:y+16)+"px"}
function chips(title,list){const f=document.createDocumentFragment();if(!list.length)return f;const p=document.createElement("p");p.textContent=title+" ("+list.length+")";f.appendChild(p);const ul=document.createElement("ul");
 list.slice().sort((a,b)=>D.n[b][9]-D.n[a][9]).forEach(j=>{const li=document.createElement("li"),bt=document.createElement("button");
 bt.textContent=D.n[j][2]||D.n[j][3].slice(0,28);bt.title=D.n[j][3];bt.onclick=()=>select(j);li.appendChild(bt);ul.appendChild(li)});f.appendChild(ul);return f}
function select(i){pin=i;focus(i);panel.textContent="";if(i<0)return;const n=D.n[i],h=document.createElement("h2");
 if(n[5]){const a=document.createElement("a");a.href=n[5];a.textContent=n[3]||n[2];h.appendChild(a)}else h.textContent=n[3]||n[2];panel.appendChild(h);
 const p=document.createElement("p");p.textContent=(n[4]?n[4]+" · ":"")+K[n[1]];panel.appendChild(p);
 panel.appendChild(chips("Cites",out[i]));panel.appendChild(chips("Cited by",inn[i]))}
g.addEventListener("click",()=>select(-1));
const lg=document.getElementById("legend");K.forEach((k,i)=>{const c=D.n.filter(n=>n[1]==i).length;if(!c)return;const b=document.createElement("button");b.setAttribute("aria-pressed","true");
 const s=el("svg",{viewBox:"-10 -10 20 20"},b);el("path",{d:shape(i,6.5),fill:i==5?"none":`var(--k${i})`,stroke:i==5?"var(--k5)":"none","stroke-width":1.5},s);
 b.appendChild(document.createTextNode(k+" "));const n=document.createElement("b");n.textContent=c;b.appendChild(n);
 b.onclick=()=>{const off=b.getAttribute("aria-pressed")=="true";b.setAttribute("aria-pressed",off?"false":"true");off?hidden.add(i):hidden.delete(i);
  D.n.forEach((n,j)=>{const h=hidden.has(n[1]);marks[j].style.display=h?"none":"";if(labels[j])labels[j].style.display=h?"none":""});
  D.e.forEach(([a,b2],j)=>{lines[j].style.display=hidden.has(D.n[a][1])||hidden.has(D.n[b2][1])?"none":""})};lg.appendChild(b)});
document.getElementById("lead").textContent=`${D.n.length} works and ${D.e.length} citations: our papers, everything they cite, the papers on rStation that cite them, and what those rStation papers cite in turn.`;
const tb=document.getElementById("top");{const r=tb.insertRow();["Work","Kind","Cited by"].forEach((h,i)=>{const c=document.createElement("th");c.textContent=h;if(i==2)c.className="num";r.appendChild(c)})}
D.n.map((n,i)=>i).sort((a,b)=>D.n[b][9]-D.n[a][9]).slice(0,30).forEach(i=>{const n=D.n[i],r=tb.insertRow();r.insertCell().textContent=(n[4]?n[4]+". ":"")+(n[3]||n[2]);r.insertCell().textContent=K[n[1]];const c=r.insertCell();c.className="num";c.textContent=n[9]});
let vb=[0,0,1400,1000],drag=null;const setvb=()=>g.setAttribute("viewBox",vb.join(" "));
g.addEventListener("wheel",ev=>{ev.preventDefault();const b=g.getBoundingClientRect(),px=(ev.clientX-b.left)/b.width,py=(ev.clientY-b.top)/b.height,f=ev.deltaY>0?1.15:1/1.15,w=Math.min(1400,Math.max(140,vb[2]*f)),h=w/1.4;
 vb=[vb[0]+px*(vb[2]-w),vb[1]+py*(vb[3]-h),w,h];setvb()},{passive:false});
g.addEventListener("pointerdown",ev=>{if(ev.target.classList.contains("node"))return;drag=[ev.clientX,ev.clientY,vb[0],vb[1]];g.setPointerCapture(ev.pointerId);g.style.cursor="grabbing"});
g.addEventListener("pointermove",ev=>{if(!drag)return;const b=g.getBoundingClientRect();vb[0]=drag[2]-(ev.clientX-drag[0])*vb[2]/b.width;vb[1]=drag[3]-(ev.clientY-drag[1])*vb[3]/b.height;setvb()});
g.addEventListener("pointerup",()=>{drag=null;g.style.cursor="grab"});
</script></body></html>
"""
