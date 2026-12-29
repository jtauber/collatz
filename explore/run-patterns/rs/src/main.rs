//! The run-pattern search of explore/run-patterns/dfs.py, in Rust. Python computes the bounds
//! (dfs.Search.bootstrap) and writes them to a parameter file; this program does the search.
use std::collections::HashSet;
use std::io::Read;

const W: usize = 12; // 768-bit integers

#[derive(Clone, Copy, PartialEq, Eq)]
struct U([u64; W]); // little-endian words

// Compare from the most significant word down (a derived Ord would start at word 0).
impl Ord for U {
    fn cmp(&self, o: &U) -> std::cmp::Ordering {
        for i in (0..W).rev() {
            match self.0[i].cmp(&o.0[i]) { std::cmp::Ordering::Equal => {}, c => return c }
        }
        std::cmp::Ordering::Equal
    }
}
impl PartialOrd for U { fn partial_cmp(&self, o: &U) -> Option<std::cmp::Ordering> { Some(self.cmp(o)) } }

impl U {
    fn zero() -> U { U([0; W]) }
    fn from_u128(v: u128) -> U { let mut a = [0; W]; a[0] = v as u64; a[1] = (v >> 64) as u64; U(a) }
    fn is_odd(&self) -> bool { self.0[0] & 1 == 1 }
    fn add(&mut self, o: &U) {
        let mut c = 0u128;
        for i in 0..W { let t = self.0[i] as u128 + o.0[i] as u128 + c; self.0[i] = t as u64; c = t >> 64; }
        assert!(c == 0, "overflow");
    }
    fn set_bit(&mut self, n: u32) { let w = (n / 64) as usize; assert!(w < W); self.0[w] |= 1u64 << (n % 64); }
    fn shr1(&mut self) {
        for i in 0..W { let hi = if i + 1 < W { self.0[i + 1] << 63 } else { 0 }; self.0[i] = (self.0[i] >> 1) | hi; }
    }
    // x = (3x + sig) / 2 for odd x
    fn odd_step(&mut self, sig: i64) {
        let mut c: u128 = 0;
        for i in 0..W { let t = self.0[i] as u128 * 3 + c; self.0[i] = t as u64; c = t >> 64; }
        assert!(c == 0, "overflow");
        if sig == 1 { self.add(&U::from_u128(1)); } else {
            // subtract 1 (x odd, 3x >= 3)
            let mut i = 0; loop { let (v, b) = self.0[i].overflowing_sub(1); self.0[i] = v; if !b { break; } i += 1; }
        }
        self.shr1();
    }
    fn fits_u128(&self) -> bool { self.0[2..].iter().all(|&w| w == 0) }
    fn low_u128(&self) -> u128 { self.0[0] as u128 | ((self.0[1] as u128) << 64) }
}

#[derive(Clone, Copy)]
struct St { n: u32, r: U, x: U, h: u32 }

struct S {
    k: f64, m: usize, sig: i64, lam: f64, s1lo: u128, s1hi: u128, eps: f64, y1hi: f64,
    g: Vec<f64>, near: Vec<f64>, far: Vec<f64>, pow3: Vec<U>,
    delta: f64, ystar: f64, a15: f64, limit: u128,
    nodes: u64, cands: u64, maxdepth: usize, survivors: Vec<u128>, unresolved: u64,
    checked: HashSet<u128>,
    split: usize, tasks: Vec<(usize, St, f64, f64, f64)>,
}

impl S {
    fn step(&self, y: f64) -> f64 {
        if y > 60.0 { self.delta * y - 1.0 + 1e-15 * y } else {
            (3f64.powf(y) / 2.0 + (1.0 + self.sig as f64) / 4.0).log2() + 1e-12
        }
    }
    fn mf(&self, mut y: f64, mut r: i64) -> f64 {
        let mut t = 0.0;
        while r > 0 && y <= 60.0 { t += y; y = self.step(y); r -= 1; }
        if r <= 0 { return t; }
        let rf = r as f64;
        t + (rf * self.ystar + (y - self.ystar) * (self.delta.powf(rf) - 1.0) / (self.delta - 1.0))
            * (1.0 + 1e-12) + rf * 1e-9
    }
    fn fix(&self, st: &St, b: u64) -> St {
        let mut s = *st;
        if ((b ^ s.x.0[0]) & 1) == 1 { s.r.set_bit(s.n); s.x.add(&self.pow3[s.h as usize]); }
        if b == 1 { s.x.odd_step(self.sig); s.h += 1; } else { s.x.shr1(); }
        s.n += 1;
        s
    }
    fn interval(&self, jk: usize, pin: f64, extra: f64) -> (u128, u128) {
        let lo = if pin > 0.0 { (self.s1lo).max((pin / self.lam * (1.0 - self.eps)) as u128) } else { self.s1lo };
        let den = self.lam - self.far[jk + 1];
        let hi = if den > 0.0 { (pin + extra + self.near[jk + 1]) / den * (1.0 + self.eps) + 1.0 } else { 1e300 };
        (lo, self.s1hi.min((hi.min(1e300)) as u128 + 1))
    }
    fn concrete(&mut self, st: &St, lo: u128, hi: u128) {
        // members of r mod 2^n in [lo, hi]
        let mut s: u128;
        let n = st.n;
        if n >= 127 {
            if !st.r.fits_u128() { return; }
            s = st.r.low_u128();
            if s < lo || s > hi { return; }
            self.check(s);
            return;
        }
        let md: u128 = 1u128 << n;
        let r = st.r.low_u128();
        s = lo + ((r + md - lo % md) % md);
        if s > hi { return; }
        if (hi - s) / md > self.limit { self.unresolved += 1; return; }
        while s <= hi { self.check(s); match s.checked_add(md) { Some(v) => s = v, None => break } }
    }
    fn check(&mut self, s: u128) {
        if s % 2 == 0 || self.checked.contains(&s) { return; }
        self.checked.insert(s);
        self.cands += 1;
        if let Ok(t) = std::env::var("TARGET") { if t.parse::<u128>().ok() == Some(s) { println!("TARGET CHECKED"); } }
        let start = U::from_u128(s);
        let mut x = start;
        for _ in 0..1_000_000 {
            if x.is_odd() { x.odd_step(self.sig) } else { x.shr1() }
            if x <= start { break; }
        }
        if x == start { self.survivors.push(s); } else if x > start { self.unresolved += 1; }
    }
    fn node(&mut self, j: usize, st: St, ksum: f64, pin: f64, logmu: f64) {
        if j == self.split { self.tasks.push((j, st, ksum, pin, logmu)); return; }
        self.nodes += 1;
        if j > self.maxdepth { self.maxdepth = j; }
        let m = self.m;
        let le = (1.0 + self.eps).log2();
        let mu = 2f64.powf(logmu);
        let sigf = self.sig as f64;
        if j > m { let (a, b) = (self.s1lo, self.s1hi); self.concrete(&st, a, b); return; }
        let (lo, hi) = self.interval(j - 1, pin, if j > 1 { (1.0 / mu) * (1.0 + self.eps) } else { 1.0 });
        if lo > hi { return; }
        if st.n >= 127 || (1u128 << st.n) > hi - lo { self.concrete(&st, lo, hi); return; }
        let yj = logmu + (hi as f64 + sigf).log2() + le + 1e-9;
        if j >= 2 && (yj < self.g[j] || logmu < -le - 1e-9) { return; }
        if ksum + self.mf(yj, (m - j + 1) as i64) < self.k { return; }
        let mut ones = st;
        let kmax = yj.floor() as i64;
        for k in 1..=kmax {
            ones = self.fix(&ones, 1);
            let kf = k as f64;
            let ynext = logmu + kf * self.a15 - 1.0 + (hi as f64 + sigf).log2() + 2.0 * le + 1e-9;
            if j + 1 <= m && ynext < self.g[j + 1] { continue; }
            if ksum + kf + self.mf(ynext, (m - j) as i64) < self.k { continue; }
            let ex = self.fix(&ones, 0);
            let u = (2.0f64 / 3.0).powi(k as i32);
            let pin2 = pin + (1.0 - u) / mu;
            let mut extra = if j + 1 <= m { 1.0 } else { 0.0 };
            if j + 1 <= m && self.g[j + 1] > self.y1hi + 1.0 { extra = 2f64.powf(1.0 - self.g[j + 1]) * hi as f64; }
            let (lo2, hi2) = self.interval(j, pin2, extra);
            let (lo2, hi2) = (lo2.max(lo), hi2.min(hi));
            if lo2 > hi2 { continue; }
            if ex.n >= 127 || (1u128 << ex.n) > hi2 - lo2 { self.concrete(&ex, lo2, hi2); continue; }
            let mut zs = ex;
            let mut l: i64 = 1;
            loop {
                if l > 1 { zs = self.fix(&zs, 0); }
                let lm = logmu + kf * self.a15 - l as f64;
                if lm < -2.0 * le - 1e-9 { break; }
                let y2 = lm + (hi2 as f64 + sigf).log2() + 2.0 * le + 1e-9;
                if j + 1 <= m && y2 < self.g[j + 1] { break; }
                if ksum + kf + self.mf(y2, (m - j) as i64) < self.k { break; }
                self.node(j + 1, zs, ksum + kf, pin2, lm);
                l += 1;
            }
        }
    }
}

fn selftest() {
    let a = U::from_u128((1u128 << 65) + 1);
    let b = U::from_u128((1u128 << 64) + 5);
    assert!(a > b && b < a && a != b, "U order");
    // 2^73 - 1 first drops below itself after 268 steps
    let s = U::from_u128((1u128 << 73) - 1);
    let mut x = s; let mut t = 0;
    loop { if x.is_odd() { x.odd_step(1) } else { x.shr1() } t += 1; if x < s { break; } }
    assert!(t == 268, "stopping time of 2^73 - 1: {}", t);
}

fn main() {
    selftest();
    let mut txt = String::new();
    std::io::stdin().read_to_string(&mut txt).unwrap();
    let mut it = txt.split_whitespace();
    let mut f = || it.next().unwrap().to_string();
    let k: f64 = f().parse().unwrap();
    let m: usize = f().parse().unwrap();
    let sig: i64 = f().parse().unwrap();
    let lam: f64 = f().parse().unwrap();
    let s1lo: u128 = f().parse().unwrap();
    let s1hi: u128 = f().parse().unwrap();
    let eps: f64 = f().parse().unwrap();
    let y1hi: f64 = f().parse().unwrap();
    let delta: f64 = f().parse().unwrap();
    let a15: f64 = f().parse().unwrap();
    let mut g = vec![0.0; m + 2];
    for j in 2..=m { g[j] = f().parse().unwrap(); }
    let mut near = vec![0.0; m + 3];
    let mut far = vec![0.0; m + 3];
    for j in 0..=m + 1 { near[j] = f().parse().unwrap(); far[j] = f().parse().unwrap(); }
    let mut pow3 = vec![U::from_u128(1)];
    for _ in 0..480 { let mut v = *pow3.last().unwrap(); let c = v; v.add(&c); v.add(&c); pow3.push(v); }
    let split: usize = std::env::args().nth(1).map(|a| a.parse().unwrap()).unwrap_or(3);
    let threads: usize = std::env::args().nth(2).map(|a| a.parse().unwrap()).unwrap_or(18);
    let mk = |split: usize| S { k, m, sig, lam, s1lo, s1hi, eps, y1hi, g: g.clone(), near: near.clone(),
        far: far.clone(), pow3: pow3.clone(), delta, ystar: 1.0 / (delta - 1.0), a15, limit: 10_000_000,
        nodes: 0, cands: 0, maxdepth: 0, survivors: vec![], unresolved: 0, checked: HashSet::new(),
        split, tasks: vec![] };
    let t0 = std::time::Instant::now();
    let mut top = mk(split);
    let st = St { n: 0, r: U::zero(), x: U::zero(), h: 0 };
    top.node(1, st, 0.0, 0.0, 0.0);
    let tasks = std::sync::Arc::new(std::mem::take(&mut top.tasks));
    let next = std::sync::Arc::new(std::sync::atomic::AtomicUsize::new(0));
    let mut handles = vec![];
    for _ in 0..threads {
        let tasks = tasks.clone(); let next = next.clone();
        let mut w = mk(usize::MAX);
        handles.push(std::thread::spawn(move || {
            loop {
                let i = next.fetch_add(1, std::sync::atomic::Ordering::Relaxed);
                if i >= tasks.len() { break; }
                let (j, st, ksum, pin, logmu) = tasks[i];
                w.node(j, st, ksum, pin, logmu);
            }
            (w.nodes, w.cands, w.maxdepth, w.survivors, w.unresolved)
        }));
    }
    let (mut nodes, mut cands, mut depth, mut surv, mut unres) =
        (top.nodes, top.cands, top.maxdepth, top.survivors.clone(), top.unresolved);
    for h in handles {
        let (a, b, c, d, e) = h.join().unwrap();
        nodes += a; cands += b; depth = depth.max(c); surv.extend(d); unres += e;
    }
    surv.sort(); surv.dedup();
    println!("nodes {} depth {} checked {} survivors {:?} unresolved {} ({:.1} s, {} tasks)",
        nodes, depth, cands, surv, unres, t0.elapsed().as_secs_f64(), tasks.len());
}
