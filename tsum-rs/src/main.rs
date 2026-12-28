//! Rust port of `cycles/tsum.py`: automated proof that every nontrivial Collatz
//! cycle satisfies  sum_i T(n_i) <= c K / X0  (Hercher 2023, Thm 27 / Cor 29 method).
//!
//! See the Python module's docstring for the mathematics.  Every floating point
//! operation here mirrors the Python reference in the same order, so the two
//! produce identical node counts, evaluation counts and leaf hashes; the Python
//! version is the readable specification, this one is for the big runs.
//!
//! Usage: tsum --x0 <decimal> --c <p/q> [--threads N] [--frontier N] [--max-depth N] [--ncap N]
//!        tsum --selftest

use std::env;
use std::io::Write;
use std::sync::atomic::{AtomicBool, AtomicU64, AtomicUsize, Ordering};
use std::sync::Mutex;
use std::thread;
use std::time::{Duration, Instant};

const MARGIN: f64 = 1e-9;
const SHRINK: f64 = 1.0 - 1e-12;
const NCAP: u32 = 112;
const OCAP: u32 = 78;
const LBCAP: u128 = 1u128 << 120;
const KMAX: u32 = 400;
const LMAX: u32 = 400;

const KLUMP: u64 = 1;
const ANYL: u64 = 2;
const LMIN: u64 = 3;
const EXACT: u64 = 4;

struct Tables {
    p15: Vec<f64>,
    p23: Vec<f64>,
    inv2: Vec<f64>,
    a: Vec<f64>,
}

fn tables() -> Tables {
    let mut p15 = vec![1.0f64];
    let mut p23 = vec![1.0f64];
    for _ in 0..=KMAX {
        let x = *p15.last().unwrap() * 1.5;
        p15.push(x);
        let y = *p23.last().unwrap() * (2.0 / 3.0);
        p23.push(y);
    }
    let mut inv2 = vec![1.0f64];
    for _ in 0..(LMAX + 2) {
        let x = *inv2.last().unwrap() * 0.5;
        inv2.push(x);
    }
    let a = p23.iter().map(|p| 3.0 * (1.0 - p)).collect();
    Tables { p15, p23, inv2, a }
}

#[inline]
fn splitmix64(z: u64) -> u64 {
    let mut z = z.wrapping_add(0x9E3779B97F4A7C15);
    z = (z ^ (z >> 30)).wrapping_mul(0xBF58476D1CE4E5B9);
    z = (z ^ (z >> 27)).wrapping_mul(0x94D049BB133111EB);
    z ^ (z >> 31)
}

#[inline]
fn mix(h: u64, x: u64) -> u64 {
    splitmix64(h ^ x.wrapping_mul(0x9E3779B97F4A7C15))
}

#[derive(Clone, Copy)]
struct Node {
    r: u32,
    k: u32,
    al: f64,
    ga: f64,
    s: f64,
    rho: f64,
    lb: u128,
    n: u32,
    res: u128,
    v: u128,
    p3: u128,
    o: u32,
    h: u64,
    dev: bool,
    lost: bool,
}

#[derive(Clone)]
struct Stats {
    nodes: u64,
    evals: u64,
    leaves: u64,
    max_depth: u32,
    max_bits: u32,
    worst: f64,
    leaf_hash: u64,
    bits_hist: [u64; 128],
    flushed: u64,
}

impl Stats {
    fn new() -> Self {
        Stats { nodes: 0, evals: 0, leaves: 0, max_depth: 0, max_bits: 0, worst: 0.0, leaf_hash: 0, bits_hist: [0; 128], flushed: 0 }
    }
    fn merge(&mut self, o: &Stats) {
        self.nodes += o.nodes;
        self.evals += o.evals;
        self.leaves += o.leaves;
        self.max_depth = self.max_depth.max(o.max_depth);
        self.max_bits = self.max_bits.max(o.max_bits);
        if o.worst > self.worst {
            self.worst = o.worst;
        }
        self.leaf_hash ^= o.leaf_hash;
        for i in 0..128 {
            self.bits_hist[i] += o.bits_hist[i];
        }
    }
}

#[derive(Clone, Copy)]
struct Res {
    n: u32,
    res: u128,
    v: u128,
    p3: u128,
    o: u32,
    dev: bool,
    lost: bool,
}

/// extend what is known about n_0 by the parity bits 1^k 0^l [1]
#[inline]
fn push_bits(mut r: Res, k: u32, l: u32, tail: u32, ncap: u32) -> Res {
    for i in 0..(k + l + tail) {
        let b: u128 = if i < k || i == k + l { 1 } else { 0 };
        if r.dev || r.lost {
            break;
        }
        if r.n < ncap && r.o < OCAP {
            // refine the residue
            if (r.v & 1) != b {
                r.res += 1u128 << r.n;
                r.v += r.p3;
            }
            if b == 1 {
                r.v = (3 * r.v + 1) >> 1;
                r.p3 *= 3;
                r.o += 1;
            } else {
                r.v >>= 1;
            }
            r.n += 1;
        } else if (r.v & 1) != b {
            // n_0 = res exactly, or n_0 >= res + 2^N
            r.dev = true;
        } else if b == 1 {
            match r.v.checked_mul(3).and_then(|x| x.checked_add(1)) {
                Some(x) => r.v = x >> 1,
                None => r.lost = true,
            }
        } else {
            r.v >>= 1;
        }
    }
    r
}

impl Node {
    #[inline]
    fn resid(&self) -> Res {
        Res { n: self.n, res: self.res, v: self.v, p3: self.p3, o: self.o, dev: self.dev, lost: self.lost }
    }
}

/// a valid lower bound for n_0 from  al n_0 + ga >= bound
#[inline]
fn need(bound: f64, al: f64, ga: f64) -> u128 {
    let y = (bound - ga) / al * SHRINK;
    if !(y >= 1.0) {
        return 0;
    }
    if y >= LBCAP as f64 {
        return LBCAP;
    }
    (y as u128) - 1
}

#[inline]
fn n0_min(lb: u128, n: u32, res: u128) -> u128 {
    if res >= lb {
        return res;
    }
    let m = 1u128 << n;
    res + m * ((lb - res + m - 1) / m)
}

struct Prover {
    x0: u128,
    xf: f64,
    cf: f64,
    max_depth: u32,
    ncap: u32,
    t: Tables,
    progress: AtomicU64,
}

impl Prover {
    fn root(&self) -> Node {
        Node { r: 0, k: 0, al: 1.0, ga: 0.0, s: 0.0, rho: f64::INFINITY, lb: self.x0 + 1, n: 0, res: 0, v: 0, p3: 1, o: 0, h: 0, dev: false, lost: false }
    }

    #[inline]
    fn evaluate(&self, st: &Node, k: u32, kind: u64, l: u32, s: &mut Stats) -> bool {
        s.evals += 1;
        let (xf, cf) = (self.xf, self.cf);
        let (al, ga) = (st.al, st.ga);
        let mut lb = st.lb;
        let r;
        if kind == KLUMP {
            lb = lb.max(need(xf + 1.0, al, ga));
            r = push_bits(st.resid(), k, 0, 0, self.ncap);
        } else {
            let bound = if l >= 2 { 2.0 * xf + 3.0 } else { xf + 1.0 };
            lb = lb.max(need(bound, al, ga));
            let f = self.t.p15[k as usize] * self.t.inv2[l as usize];
            let al2 = al * f;
            let ga2 = (ga + 1.0) * f - self.t.inv2[l as usize];
            lb = lb.max(need(xf + 1.0, al2, ga2));
            r = push_bits(st.resid(), k, l, if kind == EXACT { 1 } else { 0 }, self.ncap);
        }
        let (n, res) = (r.n, r.res);
        if r.dev {
            lb = lb.max(res + (1u128 << n));
        }
        if n > s.max_bits {
            s.max_bits = n;
        }
        let n0 = n0_min(lb, n, res);
        let u = xf / (n0 as f64);
        let ratio: f64;
        if st.rho * u * (1.0 + MARGIN) <= cf {
            ratio = st.rho * u;
        } else {
            let s2 = st.s + self.t.a[k as usize] / al;
            let k2 = st.k + k;
            if s2 * u * (1.0 + MARGIN) - cf * (k2 as f64) <= 0.0 {
                let mut r = s2 * u / (k2 as f64);
                if kind == KLUMP {
                    let tail = self.t.p23[k as usize] / al * u;
                    if tail * (1.0 + MARGIN) <= cf {
                        if tail > r {
                            r = tail;
                        }
                    } else {
                        return false;
                    }
                }
                ratio = r;
            } else {
                return false;
            }
        }
        s.leaves += 1;
        s.leaf_hash ^= mix(st.h, ((k as u64) << 20) | ((l as u64) << 4) | kind);
        if ratio > s.worst {
            s.worst = ratio;
        }
        true
    }

    #[inline]
    fn child(&self, st: &Node, k: u32, l: u32) -> Node {
        let xf = self.xf;
        let bound = if l >= 2 { 2.0 * xf + 3.0 } else { xf + 1.0 };
        let mut lb = st.lb.max(need(bound, st.al, st.ga));
        let f = self.t.p15[k as usize] * self.t.inv2[l as usize];
        let s2 = st.s + self.t.a[k as usize] / st.al;
        let k2 = st.k + k;
        let al2 = st.al * f;
        let ga2 = (st.ga + 1.0) * f - self.t.inv2[l as usize];
        lb = lb.max(need(xf + 1.0, al2, ga2));
        let q = s2 / (k2 as f64);
        let rho2 = if q < st.rho { q } else { st.rho };
        let r = push_bits(st.resid(), k, l, 0, self.ncap);
        if r.dev {
            lb = lb.max(r.res + (1u128 << r.n));
        }
        let h = mix(st.h, ((k as u64) << 20) | ((l as u64) << 4));
        Node { r: st.r + 1, k: k2, al: al2, ga: ga2, s: s2, rho: rho2, lb, n: r.n, res: r.res, v: r.v, p3: r.p3, o: r.o, h, dev: r.dev, lost: r.lost }
    }

    fn count_node(&self, st: &Node, s: &mut Stats) -> bool {
        s.nodes += 1;
        let depth = st.r + 1;
        if depth > s.max_depth {
            s.max_depth = depth;
        }
        s.bits_hist[st.n as usize] += 1;
        if s.nodes - s.flushed >= (1 << 20) {
            self.progress.fetch_add(s.nodes - s.flushed, Ordering::Relaxed);
            s.flushed = s.nodes;
        }
        depth <= self.max_depth
    }

    /// The case analysis at `st`, collecting the open children (None on failure).
    fn expand(&self, st: &Node, s: &mut Stats) -> Option<Vec<Node>> {
        if !self.count_node(st, s) {
            return None;
        }
        let mut out = Vec::new();
        for k in 1..KMAX {
            if self.evaluate(st, k, KLUMP, 1, s) {
                return Some(out);
            }
            if self.evaluate(st, k, ANYL, 1, s) {
                continue;
            }
            let mut closed = false;
            for l in 1..LMAX {
                if l >= 2 && self.evaluate(st, k, LMIN, l, s) {
                    closed = true;
                    break;
                }
                if self.evaluate(st, k, EXACT, l, s) {
                    continue;
                }
                out.push(self.child(st, k, l));
            }
            if !closed {
                return None;
            }
        }
        None
    }

    /// Same case analysis, recursing into open children depth-first.
    fn cover(&self, st: &Node, s: &mut Stats) -> bool {
        if !self.count_node(st, s) {
            return false;
        }
        for k in 1..KMAX {
            if self.evaluate(st, k, KLUMP, 1, s) {
                return true;
            }
            if self.evaluate(st, k, ANYL, 1, s) {
                continue;
            }
            let mut closed = false;
            for l in 1..LMAX {
                if l >= 2 && self.evaluate(st, k, LMIN, l, s) {
                    closed = true;
                    break;
                }
                if self.evaluate(st, k, EXACT, l, s) {
                    continue;
                }
                let ch = self.child(st, k, l);
                if !self.cover(&ch, s) {
                    return false;
                }
            }
            if !closed {
                return false;
            }
        }
        false
    }
}

fn parse_frac(s: &str) -> (u64, u64) {
    match s.split_once('/') {
        Some((p, q)) => (p.trim().parse().unwrap(), q.trim().parse().unwrap()),
        None => panic!("--c must be p/q"),
    }
}

fn selftest() {
    // residues against brute-force parity vectors of C(n) = n/2, (3n+1)/2
    let mut seed = 12345u64;
    for _ in 0..20000 {
        seed = splitmix64(seed);
        let k = (seed % 7) as u32 + 1;
        let l = ((seed >> 8) % 7) as u32 + 1;
        let t = ((seed >> 16) % 2) as u32;
        let r0 = Res { n: 0, res: 0, v: 0, p3: 1, o: 0, dev: false, lost: false };
        let Res { n, res, .. } = push_bits(r0, k, l, t, NCAP);
        assert_eq!(n, k + l + t);
        let mut x = res;
        for i in 0..n {
            let want: u128 = if i < k || i == k + l { 1 } else { 0 };
            assert_eq!(x & 1, want);
            x = if x & 1 == 1 { (3 * x + 1) / 2 } else { x / 2 };
        }
        assert!(res < (1u128 << n));
    }
    let t = tables();
    assert_eq!(t.inv2[3], 0.125);
    println!("selftest ok");
}

fn main() {
    let args: Vec<String> = env::args().collect();
    let get = |name: &str| args.iter().position(|a| a == name).map(|i| args[i + 1].clone());
    if args.iter().any(|a| a == "--selftest") {
        selftest();
        return;
    }
    let x0: u128 = get("--x0").expect("--x0").parse().unwrap();
    let (cp, cq) = parse_frac(&get("--c").expect("--c"));
    let threads: usize = get("--threads").map(|s| s.parse().unwrap()).unwrap_or_else(|| thread::available_parallelism().map(|n| n.get()).unwrap_or(1));
    let frontier_target: usize = get("--frontier").map(|s| s.parse().unwrap()).unwrap_or(200_000);
    let max_depth: u32 = get("--max-depth").map(|s| s.parse().unwrap()).unwrap_or(400);
    let quiet = args.iter().any(|a| a == "--quiet");
    // a lower residue cap only serves to test the past-the-cap mode against the Python reference
    let ncap: u32 = get("--ncap").map(|s| s.parse().unwrap()).unwrap_or(NCAP);
    assert!(ncap <= NCAP);

    let p = Prover { x0, xf: x0 as f64, cf: cp as f64 / cq as f64, max_depth, ncap, t: tables(), progress: AtomicU64::new(0) };
    let t0 = Instant::now();
    let mut total = Stats::new();

    // 1. breadth-first expansion of the top of the tree into independent tasks
    let mut frontier = vec![p.root()];
    let mut ok = true;
    while !frontier.is_empty() && frontier.len() < frontier_target {
        let mut next = Vec::new();
        for st in &frontier {
            match p.expand(st, &mut total) {
                Some(kids) => next.extend(kids),
                None => {
                    ok = false;
                    break;
                }
            }
        }
        if !ok {
            break;
        }
        frontier = next;
    }
    let ntasks = frontier.len();
    if !quiet {
        eprintln!("[{:.1}s] {} tasks after expanding {} nodes; {} threads", t0.elapsed().as_secs_f64(), ntasks, total.nodes, threads);
    }

    // 2. depth-first search of every task, dynamically scheduled
    let next_task = AtomicUsize::new(0);
    let failed = AtomicBool::new(false);
    let done = AtomicBool::new(false);
    let merged = Mutex::new(Stats::new());
    let fail_info = Mutex::new(None::<(u32, u32, u32)>);
    if ok {
        thread::scope(|sc| {
            for _ in 0..threads {
                sc.spawn(|| {
                    let mut s = Stats::new();
                    loop {
                        if failed.load(Ordering::Relaxed) {
                            break;
                        }
                        let i = next_task.fetch_add(1, Ordering::Relaxed);
                        if i >= ntasks {
                            break;
                        }
                        let st = frontier[i];
                        if !p.cover(&st, &mut s) {
                            failed.store(true, Ordering::Relaxed);
                            *fail_info.lock().unwrap() = Some((i as u32, st.r, st.n));
                            break;
                        }
                    }
                    merged.lock().unwrap().merge(&s);
                });
            }
            if !quiet {
                sc.spawn(|| {
                    let mut last = Instant::now();
                    while !done.load(Ordering::Relaxed) {
                        thread::sleep(Duration::from_millis(200));
                        if last.elapsed() >= Duration::from_secs(60) {
                            last = Instant::now();
                            let t = next_task.load(Ordering::Relaxed).min(ntasks);
                            let nn = p.progress.load(Ordering::Relaxed);
                            let el = t0.elapsed().as_secs_f64();
                            eprintln!("[{:.0}s] tasks started {}/{}  nodes ~{:.3e}  ({:.2e}/s)", el, t, ntasks, nn as f64, nn as f64 / el);
                            let _ = std::io::stderr().flush();
                        }
                    }
                });
            }
            // wait for the workers: scope joins them; signal the monitor when the task index is exhausted
            while next_task.load(Ordering::Relaxed) < ntasks && !failed.load(Ordering::Relaxed) {
                thread::sleep(Duration::from_millis(100));
            }
            // workers may still be finishing their last tasks; the monitor keeps reporting until then
            let workers_done = || merged.lock().map(|_| ()).is_ok();
            let _ = workers_done;
            done.store(true, Ordering::Relaxed);
        });
        total.merge(&merged.lock().unwrap());
        ok = !failed.load(Ordering::Relaxed);
    }
    let secs = t0.elapsed().as_secs_f64();
    let hist: Vec<String> = total.bits_hist.iter().map(|x| x.to_string()).collect();
    println!(
        "{{\"x0\": \"{}\", \"c\": \"{}/{}\", \"proved\": {}, \"nodes\": {}, \"evals\": {}, \"leaves\": {}, \"max_depth\": {}, \"max_bits\": {}, \"worst\": {:.12}, \"leaf_hash\": \"{:#018x}\", \"tasks\": {}, \"threads\": {}, \"seconds\": {:.1}, \"fail\": {:?}, \"bits_hist\": [{}]}}",
        x0, cp, cq, ok, total.nodes, total.evals, total.leaves, total.max_depth, total.max_bits, total.worst, total.leaf_hash, ntasks, threads, secs,
        fail_info.lock().unwrap().map(|f| format!("{:?}", f)).unwrap_or_default(),
        hist.join(", ")
    );
}
