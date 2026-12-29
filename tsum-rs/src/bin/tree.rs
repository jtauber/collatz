//! The residue tree of `terras/Cycles/Reach.lean`, walked natively: how much work the kernel's
//! check that every n < 2^e reaches 1 does, and whether its fuel is enough.
//!
//! A node is a class r mod pw with T^j(r + pw m) = v + P m for every m. If v < r and P <= pw
//! every member drops at step j; otherwise the class splits into r and r + pw mod 2 pw, one
//! step further. At pw = 2^e (single numbers) each r with r <= v runs on from v, eight steps
//! at a time as `dropsJ` does, until a multiple of eight steps lands below r. The root is
//! (3, 4, 8, 9): the class 3 mod 4 after two steps.
//!
//!     cargo run --release --bin tree -- 28
//!
//! prints the nodes, the leaves that run on, the most single steps one of them needs to drop
//! below r, and the most jumps of eight (the Lean fuel must be at least this); then how many of
//! the leaves, and of their steps, have r = 2 (mod 3). Such an r is T((2r - 1)/3) of a smaller
//! odd number, so strong induction would not need to run it.

fn t(n: u128) -> u128 {
    if n % 2 == 0 { n / 2 } else { (3 * n + 1) / 2 }
}

#[derive(Default)]
struct Stats {
    nodes: u64,
    leaves: u64,
    steps: u64,
    max_steps: u64,
    max_steps_at: u128,
    max_jumps: u64,
    leaves_2mod3: u64,
    steps_2mod3: u64,
}

fn leaf(r: u128, v: u128, st: &mut Stats) {
    st.leaves += 1;
    // single steps until below r
    let (mut w, mut s) = (v, 0u64);
    while w >= r {
        w = t(w);
        s += 1;
    }
    st.steps += s;
    if r % 3 == 2 {
        st.leaves_2mod3 += 1;
        st.steps_2mod3 += s;
    }
    if s > st.max_steps {
        st.max_steps = s;
        st.max_steps_at = r;
    }
    // jumps of eight until a jump lands below r, as dropsJ checks
    let (mut w, mut j) = (v, 0u64);
    loop {
        for _ in 0..8 {
            w = t(w);
        }
        j += 1;
        if w < r {
            break;
        }
    }
    st.max_jumps = st.max_jumps.max(j);
}

fn walk(r: u128, pw: u128, v: u128, p: u128, bound: u128, st: &mut Stats) {
    st.nodes += 1;
    if pw == bound {
        if r <= v {
            leaf(r, v, st);
        }
        return;
    }
    if v < r && p <= pw {
        return;
    }
    let kid = |v: u128, p: u128| if v % 2 == 0 { (v / 2, p) } else { ((3 * v + 1) / 2, 3 * p) };
    let (v0, p0) = kid(v, p);
    walk(r, 2 * pw, v0, p0, bound, st);
    let (v1, p1) = kid(v + p, p);
    walk(r + pw, 2 * pw, v1, p1, bound, st);
}

fn main() {
    let e: u32 = std::env::args()
        .nth(1)
        .and_then(|a| a.parse().ok())
        .expect("usage: tree E (check every n < 2^E)");
    let mut st = Stats::default();
    walk(3, 4, 8, 9, 1u128 << e, &mut st);
    println!(
        "e={} nodes={} leaves={} steps={} max_steps={} (r={}) max_jumps={} \
         leaves_2mod3={} steps_2mod3={}",
        e,
        st.nodes,
        st.leaves,
        st.steps,
        st.max_steps,
        st.max_steps_at,
        st.max_jumps,
        st.leaves_2mod3,
        st.steps_2mod3
    );
}
