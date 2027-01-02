"""Assemble the exploratory §§12–51 in memory. --show prints the complete reading text."""
import argparse
import hashlib
from pathlib import Path
import re
import runpy
import subprocess
import sys


HERE = Path(__file__).resolve().parent
V2 = HERE.parent / "v2"
ROOT = HERE.parents[2]


def digest(data):
    return hashlib.sha256(data).hexdigest()[:12]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", action="store_true")
    earlier = parser.add_mutually_exclusive_group()
    earlier.add_argument("--all-suffixes", action="store_true",
                         help="reconstruct the reviewed §50 on counting all suffixes")
    earlier.add_argument("--gap-lists", action="store_true",
                         help="reconstruct the reviewed §49 on prediction across several blocks")
    earlier.add_argument("--canonical", action="store_true",
                         help="reconstruct the reviewed §48 on the relative suffix test")
    earlier.add_argument("--power-pairs", action="store_true",
                         help="reconstruct the reviewed §47 on disagreements on long suffixes")
    earlier.add_argument("--nested", action="store_true",
                         help="reconstruct the reviewed §46 on recursive recovery below real drift")
    earlier.add_argument("--chain-cost", action="store_true",
                         help="reconstruct the reviewed §45 on disjoint groups")
    earlier.add_argument("--masks", action="store_true",
                         help="reconstruct the reviewed §44 on the cost of the forward mask")
    earlier.add_argument("--sparse-mergers", action="store_true",
                         help="reconstruct the reviewed §43 on sparse pairs at the entropy slope")
    earlier.add_argument("--scales", action="store_true",
                         help="reconstruct the reviewed §42 on shrinking observations and decoding")
    earlier.add_argument("--front", action="store_true",
                         help="reconstruct the reviewed §41 on the single-step test")
    earlier.add_argument("--restarts", action="store_true",
                         help="reconstruct the reviewed §40 on repeated gap determination")
    earlier.add_argument("--entrances", action="store_true",
                         help="reconstruct the reviewed §39 on the inner walk and the dyadic loss test")
    earlier.add_argument("--decoding", action="store_true",
                         help="reconstruct the reviewed §38 on early-letter recovery")
    earlier.add_argument("--expanding", action="store_true",
                         help="reconstruct the reviewed §37 on overlaps at high odd density")
    earlier.add_argument("--sublinear", action="store_true",
                         help="reconstruct the reviewed §36 on sublinear prefix tests")
    earlier.add_argument("--budgets", action="store_true",
                         help="reconstruct the reviewed §35 on fixed budgets")
    earlier.add_argument("--early", action="store_true",
                         help="reconstruct the reviewed §34 on early losses")
    earlier.add_argument("--classes", action="store_true",
                         help="reconstruct the reviewed §33 on distinct continuations")
    earlier.add_argument("--ordinary", action="store_true",
                         help="reconstruct the reviewed §32 on ordinary intervals")
    earlier.add_argument("--absorption", action="store_true",
                         help="reconstruct the reviewed §31 on tilted mergers")
    earlier.add_argument("--disagreements", action="store_true",
                         help="reconstruct the reviewed §30 on competing words")
    earlier.add_argument("--incidence", action="store_true",
                         help="reconstruct the reviewed §29 on sparse affine inputs")
    earlier.add_argument("--transport", action="store_true",
                         help="reconstruct the reviewed §28 on conditional distances")
    earlier.add_argument("--pair-moments", action="store_true",
                         help="reconstruct the reviewed §27 on two high costs")
    earlier.add_argument("--word", action="store_true",
                         help="reconstruct the reviewed §26 on sparse words")
    earlier.add_argument("--trials", action="store_true",
                         help="reconstruct the reviewed §25 on weighted lists and sharpness")
    earlier.add_argument("--averages", action="store_true",
                         help="reconstruct the reviewed §24 on one height per block")
    earlier.add_argument("--last-visits", action="store_true",
                         help="reconstruct the reviewed §23 on last visits")
    earlier.add_argument("--reversal", action="store_true",
                         help="reconstruct the reviewed §22 on gaps in reversed order")
    earlier.add_argument("--distances", action="store_true",
                         help="reconstruct the reviewed §21 on gaps in ordinary order")
    earlier.add_argument("--walk", action="store_true",
                         help="reconstruct the reviewed §20 with the affine walk")
    earlier.add_argument("--minima", action="store_true",
                         help="reconstruct the reviewed first §20 using the restricted count")
    earlier.add_argument("--fibres", action="store_true",
                         help="reconstruct the reviewed §§12–19 with the byline")
    earlier.add_argument("--pairing", action="store_true",
                         help="reconstruct the reviewed §§12–18 with the byline")
    earlier.add_argument("--discount", action="store_true",
                         help="reconstruct the reviewed §§12–17 with the byline")
    earlier.add_argument("--mesh", action="store_true",
                         help="reconstruct the reviewed §§12–16 with the byline")
    earlier.add_argument("--persistence", action="store_true",
                         help="reconstruct the reviewed §§12–15 with the byline")
    earlier.add_argument("--excursions", action="store_true",
                         help="reconstruct the reviewed §§12–14 with the byline")
    earlier.add_argument("--continuation", action="store_true",
                         help="reconstruct the reviewed §§12–13 before the byline")
    earlier.add_argument("--logarithmic", action="store_true",
                         help="reconstruct the reviewed logarithmic §12 alone")
    earlier.add_argument("--short-range", action="store_true",
                        help="reconstruct the earlier §12 with dyadic cuts")
    args = parser.parse_args()
    base = subprocess.check_output(
        [sys.executable, "-IB", str(V2 / "presentation.py"), "--show", "manuscript"])
    assert digest(base) == "f3136611b1a7"
    release = ROOT / "paper/submission/split-v2/manuscript.md"
    rendering = runpy.run_path(str(HERE.parents[1] / "release_text.py"))
    signed = lambda data: rendering["signed"](data.decode()).encode()
    assert digest(signed(base)) == "50482ab53b44"
    if release.exists():
        assert release.read_bytes() in (base, signed(base))
    # note, reviewed note body, paper section, section digest, resulting manuscript, ref count
    chain = [
        ("logcut", "634d883c8b39", "logarithmic", "dc13962d5f90", "fb3dfe82c7e1", 218),
        ("cube", "5ddb18782498", "continuation", "e37de0004289", "fff1ba049a92", 218),
        ("excursions", "6ce0a8d6df91", "excursions", "ff1d30ae8119", "fc6382a3a5d8", 224),
        ("persistence", "cff5d0aa7638", "persistence", "6f66e7128537", "de72419288ff", 234),
        ("mesh", "fe26ed12ec92", "mesh", "077ab2c6fcc1", "0be1efa95d47", 237),
        ("discount", "6fc9b8ca8593", "discount", "87dc5ef386d8", "459fcbedaf17", 244),
        ("pairing", "cc9ced59cfd9", "pairing", "35b36d62f342", "7a11c833c7ed", 244),
        ("fibres", "812af84420d9", "fibres", "8af931fc3622", "341b4d18271e", 244),
        ("walk", "288a26fe522f", "walk", "fbeeced10f12", "8aaa6a3588d2", 244),
        ("distances", "4bf9b1bd7b6d", "distances", "69d570e6d428", "f913a128a213", 244),
        ("reversal", "0a2a8b38f24d", "reversal", "98754766600f", "09d5dc8eb011", 246),
        ("last_visits", "a01de0febd37", "last-visits", "c8a2e2bc3b9e", "f27c0eb88c53", 246),
        ("Q5", "d784ea44739c", "averages", "3837190e9b16", "b5620ae88f06", 248),
        ("trials", "2cfb02356a93", "trials", "f44699411928", "4e583dc2f64d", 248),
        ("binary", "caee0a8c002c", "word", "a5b01b3fba87", "f98582497de9", 248),
        ("pair_moments", "72c9d1aceb32", "pair-moments", "99033f7f85c8", "5d2ffac13aa2", 249),
        ("transport", "d097e6ac2454", "transport", "7640223d5d2c", "9f3193f96d2f", 249),
        ("incidence", "e0db42c8cfb2", "incidence", "84992dcfb5a8", "4f48d761461b", 250),
        ("disagreements", "d7bd48d49122", "disagreements", "69a7c37d52fd", "bc4af67ea59b", 250),
        ("absorption", "c9202c4e39ac", "absorption", "c55f23e04da5", "96b143a9e96c", 250),
        ("ordinary", "bac408878b75", "ordinary", "931ce15a6cee", "c3d07e7ef8ba", 250),
        ("continuations", "8a172bf7f49a", "classes", "f28146d925bc", "b94ecd9211c9", 250),
        ("Q5", "69cc013bae92", "early", "55dd99352c65", "505ba0329fe7", 250),
        ("budgets", "6e4c37ba8f01", "budgets", "e9540ce5caad", "0ec6555557c9", 250),
        ("sublinear", "7ce2b95571b9", "sublinear", "de83ce181fe7", "3ea5b3d7942f", 250),
        ("expanding", "7b310801c4fe", "expanding", "affd63403c9d", "77f79881a168", 250),
        ("decoding", "94af8f1c9345", "decoding", "8665f9acb3f6", "582b0e7d8663", 250),
        ("entrances", "0533bef8cbbd", "entrances", "18c591fb1f27", "f9800879d8a9", 250),
        ("restarts", "cf1dd04396c7", "restarts", "5642134a807d", "4ad652220c2f", 250),
        ("entrances", "0533bef8cbbd", "front", "66a8c61bcfce", "cf09e03b0af1", 250),
        ("scales", "0a2894a7ac30", "scales", "b2e90c638330", "de00b9724a0c", 250),
        ("sparse_mergers", "55241ea626ef", "sparse-mergers", "1180e3c15e46", "866306cfc2d6", 250),
        ("masks", "305f0f1616fb", "masks", "f384a4575c7a", "9df947c86901", 250),
        ("chain_cost", "929704c51166", "chain-cost", "cda215cdc793", "f14384240a1d", 250),
        ("nested", "11058c26d526", "nested", "753ec4823cda", "7d57bdac0e37", 250),
        ("power_pairs", "14c1a5176ee9", "power-pairs", "846f27aa80e3", "cfda684b093d", 250),
        ("canonical", "42ce038351f4", "canonical", "d18385abe67a", "9a3090c42df1", 250),
        ("gap_lists", "baa9962265a7", "gap-lists", "a9e91d424eef", "eb7e53ee01c8", 250),
        ("all_suffixes", "6bf5788e8232", "all-suffixes", "fe417069a0ad", "74e5eb2e52e9", 250),
        ("isolation", "1b421c15c71e", "isolation", "e2cd85168552", "4a066f186a9a", 250),
    ]
    if args.minima:
        assert chain[-1][2] == "isolation"
        chain.pop()
        assert chain[-1][2] == "all-suffixes"
        chain.pop()
        assert chain[-1][2] == "gap-lists"
        chain.pop()
        assert chain[-1][2] == "canonical"
        chain.pop()
        assert chain[-1][2] == "power-pairs"
        chain.pop()
        assert chain[-1][2] == "nested"
        chain.pop()
        assert chain[-1][2] == "chain-cost"
        chain.pop()
        assert chain[-1][2] == "masks"
        chain.pop()
        assert chain[-1][2] == "sparse-mergers"
        chain.pop()
        assert chain[-1][2] == "scales"
        chain.pop()
        assert chain[-1][2] == "front"
        chain.pop()
        assert chain[-1][2] == "restarts"
        chain.pop()
        assert chain[-1][2] == "entrances"
        chain.pop()
        assert chain[-1][2] == "decoding"
        chain.pop()
        assert chain[-1][2] == "expanding"
        chain.pop()
        assert chain[-1][2] == "sublinear"
        chain.pop()
        assert chain[-1][2] == "budgets"
        chain.pop()
        assert chain[-1][2] == "early"
        chain.pop()
        assert chain[-1][2] == "classes"
        chain.pop()
        assert chain[-1][2] == "ordinary"
        chain.pop()
        assert chain[-1][2] == "absorption"
        chain.pop()
        assert chain[-1][2] == "disagreements"
        chain.pop()
        assert chain[-1][2] == "incidence"
        chain.pop()
        assert chain[-1][2] == "transport"
        chain.pop()
        assert chain[-1][2] == "pair-moments"
        chain.pop()
        assert chain[-1][2] == "word"
        chain.pop()
        assert chain[-1][2] == "trials"
        chain.pop()
        assert chain[-1][2] == "averages"
        chain.pop()
        assert chain[-1][2] == "last-visits"
        chain.pop()
        assert chain[-1][2] == "reversal"
        chain.pop()
        assert chain[-1][2] == "distances"
        chain.pop()
        assert chain[-1][2] == "walk"
        chain[-1] = ("minima", "4135dbad553d", "minima", "de983bd77ca6", "9b3a27156397", 244)
    if args.short_range:
        chain = [("shortrange", "c43de2ea5e8c", "short-range", "4db70ed0cb97", "a24471f628c9", 218)]
    anchor = b"## Open questions\n"
    assert base.count(anchor) == 1
    full = base
    inserted = b""
    for number, (note, reviewed, section, added, assembled, ref_count) in enumerate(chain, 12):
        if note == "Q5":
            source = (HERE.parents[1] / "problems" / "Q5.md").read_bytes()
            heading = (b"## The early part of the binary loss" if section == "early"
                       else b"## Averages at one height per block")
            start = source.index(heading)
            stop = source.index(b"\n## ", start) + 1
            assert digest(source[start:stop]) == reviewed, note
        else:
            source = (HERE.parents[1] / "SplitBoundary" / (note + ".md")).read_bytes()
            assert digest(source.split(b"-->\n\n", 1)[1]) == reviewed, note
        if section in ("minima", "walk"):
            fixed = (HERE.parents[1] / "SplitBoundary" / "minima.md").read_bytes()
            assert digest(fixed.split(b"-->\n\n", 1)[1]) == "4135dbad553d"
            layers = (HERE.parents[1] / "SplitBoundary" / "local_minima.md").read_bytes()
            assert digest(layers.split(b"-->\n\n", 1)[1]) == "df5cd200b591"
        if section == "sparse-mergers":
            proof = (HERE.parents[1] / "SplitBoundary" / "boundary.md").read_bytes()
            assert digest(proof.split(b"-->\n\n", 1)[1]) == "60b39d5adbb1"
        if section == "front":
            folder = HERE.parents[1] / "SplitBoundary"
            for filename, tag in (("front_panel.py", "324e7a501afc"),
                                  ("front_panel.txt", "736bb7a8a8dc"),
                                  ("counts_17_20.txt", "49be1469423e"),
                                  ("../SplitConverse/counts.txt", "6784b6486b66")):
                assert digest((folder / filename).read_bytes()) == tag, filename
            assert subprocess.check_output(
                [sys.executable, "-IB", str(folder / "front_panel.py")]
            ) == (folder / "front_panel.txt").read_bytes()
        if section == "expanding":
            fixed = (HERE.parents[1] / "SplitBoundary" / "zero_gaps.md").read_bytes()
            assert digest(fixed.split(b"-->\n\n", 1)[1]) == "526a92729a79"
        if section == "sublinear":
            for support, pin in (("branches", "3f0d10fac724"), ("boundary", "60b39d5adbb1"), ("derivative", "07f327c9e5a1")):
                proof = (HERE.parents[1] / "SplitBoundary" / (support + ".md")).read_bytes()
                assert digest(proof.split(b"-->\n\n", 1)[1]) == pin, support
        if section == "pair-moments":
            other = (HERE.parents[1] / "SplitBoundary" / "exceptional.md").read_bytes()
            assert digest(other.split(b"-->\n\n", 1)[1]) == "993357b28bcb"
        if section == "transport":
            other = (HERE.parents[1] / "SplitBoundary" / "revealed.md").read_bytes()
            assert digest(other.split(b"-->\n\n", 1)[1]) == "5b28576c0b01"
        if section == "walk":
            problem = (HERE.parents[1] / "problems" / "Q5.md").read_bytes()
            start = problem.index(b"## Exact offsets for the interval minimum")
            # Pin only the reviewed section, independent of later insertions.
            stop = problem.index(b"\n## ", start) + 1
            assert digest(problem[start:stop]) == "94d6f102d07b"
        addition = (HERE / (section + ".md")).read_bytes()
        assert digest(addition) == added, section
        assert addition.startswith(f"### {number}. ".encode()) and addition.endswith(b"\n")
        assert anchor not in addition
        # The byline first appeared in the §14 reading copy.
        prev = signed(full) if number == 14 else full
        full = prev.replace(anchor, addition + b"\n" + anchor)
        assert digest(full) == assembled and full.replace(addition + b"\n", b"") == prev
        inserted += addition + b"\n"
        assert full.replace(inserted, b"") == (signed(base) if number >= 14 else base)
        if number >= 14:
            assert not rendering["GATE"]["byline"](full.decode())
        print(f"§{number} {added}, assembled {assembled}", file=sys.stderr)
        if getattr(args, section.replace("-", "_"), False):
            break
    expected = 14 + (number - 11)
    text = full.decode()
    check = runpy.run_path(str(V2 / "prepare.py"))["check_inheritance"]
    check(base.decode(), text, expected_results=expected)
    tags = re.findall(r"\\tag\{([^}]+)\}", text)
    refs = re.findall(r"\(([IV]+\.[\dAB]+[a-z]?)\)", text)
    assert len(set(tags)) == len(tags) == 79
    assert len(refs) == ref_count and set(refs) <= set(tags)
    assert text.count("$$") % 2 == 0
    assert all(line.count("$") % 2 == 0 for line in text.splitlines())
    print(f"Final {digest(full)}, "
          f"{len(tags)} tags, {len(refs)} references, exact removal", file=sys.stderr)
    if args.show:
        sys.stdout.buffer.write(full)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
