"""Generate the pass-11 audit files.
Helpers: pass-10 helpers (Helpers10.lean.txt, verbatim except the #closure probe list is extended)
plus Extra11.lean.txt (new commands). Expected statements are typed here from the task text,
not read from the audited sources."""
A = '/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit'
P11 = A + '/pass11'
h10 = open(P11 + '/audit/Helpers10.lean.txt').read()
old_probe = '''`Suffix.Wide.fast, `Suffix.Wide.sound, `Suffix.late28, `Suffix.late31, `Suffix.late34]'''
assert h10.count(old_probe) == 1
new_probe = '''`Suffix.Wide.fast, `Suffix.Wide.sound, `Suffix.late28, `Suffix.late31, `Suffix.late34,
    `Five74Cert.five74, `Suffix.donePair35A, `Suffix.donePair35B, `Suffix.donePair36,
    `Trade.combined, `Trade.stage29, `Trade.afterStride, `Trade.push, `Trade.stage30,
    `Trade.strideTarget, `Trade.first26, `Trade.stage26, `Suffix.ScalePair.sound,
    `Suffix.Stride.joint_sound, `Suffix.runs_ge_92_at_38, `Suffix.runs_ge_135_at_71,
    `Suffix.runs_ge_93_at_38, `Suffix.runs_ge_136_at_71, `Suffix.runs_ge_94_of_five74,
    `Suffix.runs_ge_137_of_five74, `FiveTile.certify_Five74_of_groups, `FiveTile.five74_g13,
    `FiveTile.certify_FiveCut_of_groups, `FiveTile.certify_Five123_of_groups, `FiveTile.cap2_74,
    `Five74Cert.cap3_74, `Local74.upper, `WindowTriple.upper77, `FullModulus.tight79,
    `FiveTile.five74_tail, `FiveTile.five74_headers_G14, `RunBridge.lands_of_five74]'''
h11 = h10.replace(old_probe, new_probe)
extra = open(P11 + '/audit/Extra11.lean.txt').read()
open(P11 + '/audit/Helpers11.lean.txt', 'w').write(h11 + '\n' + extra)

S92 = '''∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    %s ≤ Cycles.runs p x'''
S135 = '''∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x →
    (∀ m, 1 ≤ m → m ≤ 2 ^ %s - 1 → ∃ i, Terras.T^[i] m = 1) → (∀ i, Terras.T^[i] x ≠ 1) →
    %s ≤ Cycles.runs p x'''
def s92(n): return S92 % n
def s135(n, e=71): return S135 % (e, n)
F74 = '''(∀ x : ℕ, x % 2 = 1 → x < 2 ^ 74 → 90 < RunBridge.count 5 x → x ∈ [2545415607685411241983, 12083317783574928687103, 13133243776800984806031, 16375805296118719578111, 17973469459750926313471])'''
OK35A = 'Suffix.ok 601374787 919094643 3 1 = true'
OK35B = 'Suffix.ok 601374787 919094643 3 2 = true'
OK36 = 'Suffix.ok 1139015114 2041666041 2 1 = true'
EXCL = '''[RunBridge.Five74, RunBridge.highFive, RunBridge.Common, RunBridge.FiveCut, RunBridge.Five123,
  RunBridge.RevisedWith, RunBridge.Revised, RunBridge.CutData, RunBridge.outlier, RunBridge.Lands122,
  RunBridge.LandsOn, Suffix.NoWord76, Suffix.NoWord77, LandingFilter.wordHit, Trade.strideTarget]'''
EXCL_B = '''[RunBridge.Common, RunBridge.FiveCut, RunBridge.Five123, RunBridge.RevisedWith, RunBridge.Revised,
  RunBridge.CutData, RunBridge.outlier, RunBridge.Lands122, RunBridge.LandsOn, Suffix.NoWord76,
  Suffix.NoWord77, LandingFilter.wordHit, Trade.strideTarget]'''
FP = ['Terras.T', 'Cycles.runs', 'Cycles.start', 'Cycles.klen', 'Cycles.Unreachable', 'RunBridge.Cap',
      'RunBridge.count', 'RunBridge.rise', 'RunBridge.valley', 'RunBridge.Common', 'Cycles.reach_38']
FP2 = ['Trade.Plan', 'Suffix.tableOK', 'Suffix.row', 'Suffix.arcBound', 'Suffix.Wide.fast']
NEWMODS = ['ScalePair', 'Pair35A', 'Pair35B', 'StrideInverse', 'StridePair', 'StrideJoint', 'CombinedSteps',
           'StrideTarget', 'StrideReady', 'Pair36', 'FurtherBounds']
FIVEMODS = ['FiveRuns', 'FiveTileCheck', 'FiveTileSound', 'FiveCutBridge'] + ['Five74.S%02d' % i for i in range(21)] + ['Five74']

# ------------------------------------------------------------------ Audit11a: FurtherBounds only
L = []; w = L.append
w('import FurtherBounds\n')
w('/-! Pass 11 audit A: FurtherBounds alone (93 / 136 and the two Five74 implications). -/\n')
w(open(P11 + '/audit/Helpers11.lean.txt').read())
w('''
set_option pp.fullNames true
set_option pp.funBinderTypes true

-- ===== 1. exact names, modules, binders =====''')
for nm in ['Suffix.runs_ge_93_at_38', 'Suffix.runs_ge_136_at_71', 'Suffix.runs_ge_94_of_five74',
           'Suffix.runs_ge_137_of_five74', 'Trade.stage29', 'Trade.oneMore', 'Trade.afterThree', 'Trade.combined',
           'Suffix.donePair35A', 'Suffix.donePair35B', 'Suffix.donePair36']:
    w('#check @%s\n#module_of %s\n#binders %s' % (nm, nm, nm))
w('#kinds Suffix.runs_ge_93_at_38 Suffix.runs_ge_136_at_71 Suffix.runs_ge_94_of_five74 Suffix.runs_ge_137_of_five74 Trade.stage29 Trade.oneMore Trade.afterThree Trade.combined Suffix.donePair35A Suffix.donePair35B Suffix.donePair36 Trade.stage12 Suffix.ScalePair.sound Suffix.ok')
w('\n-- ===== 1. statements against typed text =====')
w('#same_type Suffix.runs_ge_93_at_38 :\n  ' + s92(93))
w('#same_type Suffix.runs_ge_136_at_71 :\n  ' + s135(136))
w('#same_type Suffix.runs_ge_94_of_five74 :\n  RunBridge.Five74 → ' + s92(94))
w('#same_type Suffix.runs_ge_137_of_five74 :\n  RunBridge.Five74 → ' + s135(137))
w('#same_type_unfolding Suffix.runs_ge_94_of_five74 [RunBridge.Five74, RunBridge.highFive] :\n  ' + F74 + ' →\n  ' + s92(94))
w('#same_type_unfolding Suffix.runs_ge_137_of_five74 [RunBridge.Five74, RunBridge.highFive] :\n  ' + F74 + ' →\n  ' + s135(137))
w('#same_type Trade.stage29 : Trade.Plan 532742806 29 6319156047')
w('#same_type Suffix.donePair35A : ' + OK35A)
w('#same_type Suffix.donePair35B : ' + OK35B)
w('#same_type Suffix.donePair36 : ' + OK36)
w('#same_type Trade.oneMore :\n  %s → %s → %s → Trade.Plan 532742806 24 1025072341 → Trade.Plan 532742806 29 6319156047' % (OK35A, OK35B, OK36))
w('''#same_type Trade.afterThree :
  %s → %s → %s → Trade.Plan 532742806 24 1025072341 →
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    93 ≤ Cycles.runs p x ∧ ((∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → 136 ≤ Cycles.runs p x)''' % (OK35A, OK35B, OK36))
w('''#same_type Trade.combined :
  %s → %s → %s → RunBridge.Five74 →
  ∀ {x p : ℕ}, 0 < x → 0 < p → Terras.T^[p] x = x → (∀ i, Terras.T^[i] x ≠ 1) →
    94 ≤ Cycles.runs p x ∧ ((∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, Terras.T^[i] m = 1) → 137 ≤ Cycles.runs p x)''' % (OK35A, OK35B, OK36))
w('-- the new headlines differ from the audited 92 / 135 headlines only in the number')
w('#same_type_mod_lit Suffix.runs_ge_92_at_38 Suffix.runs_ge_93_at_38 92 93')
w('#same_type_mod_lit Suffix.runs_ge_135_at_71 Suffix.runs_ge_136_at_71 135 136')
w('\n-- ===== 1b. negative controls (each must print false/false/false, or a type mismatch) =====')
w('-- 94 with no hypothesis from FurtherBounds alone')
w('#same_type Suffix.runs_ge_93_at_38 :\n  ' + s92(94))
w('#check_failure (Suffix.runs_ge_93_at_38 :\n  ' + s92(94) + ')')
w('#find_type ' + s92(94))
w('#find_type ' + s135(137))
w('-- 137 with the reach binder from FurtherBounds alone')
w('#same_type Suffix.runs_ge_136_at_71 :\n  ' + s135(137))
w('-- 136 without the reach binder')
w('#same_type Suffix.runs_ge_136_at_71 :\n  ' + s92(136))
w('-- 2^72 in place of 2^71')
w('#same_type Suffix.runs_ge_136_at_71 :\n  ' + s135(136, 72))
w('-- 93 with an extra reach binder')
w('#same_type Suffix.runs_ge_93_at_38 :\n  ' + s135(93))
w('-- the Five74 implications without the Five74 binder, and with 95 / 138')
w('#same_type Suffix.runs_ge_94_of_five74 :\n  ' + s92(94))
w('#same_type Suffix.runs_ge_94_of_five74 :\n  RunBridge.Five74 → ' + s92(95))
w('#same_type Suffix.runs_ge_137_of_five74 :\n  RunBridge.Five74 → ' + s135(138))
w('#same_type Suffix.runs_ge_137_of_five74 :\n  RunBridge.Five74 → ' + s135(137, 72))
w('-- positive find_type (which constants in this environment have each headline type)')
w('#find_type ' + s92(93))
w('#find_type ' + s135(136))
w('#find_type ' + s92(92))
w('#find_type ' + s135(135))
w('\n-- ===== 5d. the audited 92 / 135 headlines and the reach fact, re-matched in this build =====')
w('#same_type Suffix.runs_ge_92_at_38 :\n  ' + s92(92))
w('#same_type Suffix.runs_ge_135_at_71 :\n  ' + s135(135))
w('#same_type Suffix.runs_ge_90_at_38 :\n  ' + s92(90))
w('#same_type Suffix.runs_ge_133_at_71 :\n  ' + s135(133))
w('#same_type Cycles.reach_38 : ∀ n, 1 ≤ n → n ≤ 2 ^ 38 - 1 → ∃ i, Terras.T^[i] n = 1')
w('#module_of Suffix.runs_ge_92_at_38\n#module_of Suffix.runs_ge_135_at_71\n#module_of Cycles.reach_38\n#module_of Terras.T\n#module_of Cycles.runs\n#module_of RunBridge.Five74\n#module_of RunBridge.highFive\n#module_of Suffix.ok')
w('''#same_value RunBridge.Five74 : ∀ x : ℕ, x % 2 = 1 → x < 2 ^ 74 → 90 < RunBridge.count 5 x → x ∈ RunBridge.highFive
#same_value RunBridge.highFive : ([2545415607685411241983, 12083317783574928687103, 13133243776800984806031, 16375805296118719578111, 17973469459750926313471] : List ℕ)
#same_last_names
#foreign_check

-- ===== 6. how the three certificates enter =====
set_option pp.explicit true in
#print Suffix.runs_ge_93_at_38
set_option pp.explicit true in
#print Suffix.runs_ge_136_at_71
set_option pp.explicit true in
#print Suffix.runs_ge_94_of_five74
set_option pp.explicit true in
#print Suffix.runs_ge_137_of_five74
set_option pp.explicit true in
#print Trade.stage29
#print Suffix.donePair35A
#print Suffix.donePair35B
#print Suffix.donePair36
#print Suffix.ScalePair.fast
#print Suffix.ScalePair.power
#check @Suffix.ScalePair.sound

-- ===== 6. constant closures =====
#closure Suffix.runs_ge_93_at_38 type
#closure Suffix.runs_ge_93_at_38 proof
#closure Suffix.runs_ge_136_at_71 type
#closure Suffix.runs_ge_136_at_71 proof
#closure Suffix.runs_ge_94_of_five74 proof
#closure Suffix.runs_ge_137_of_five74 proof
#cap_facts Suffix.runs_ge_93_at_38
#cap_facts Suffix.runs_ge_136_at_71''')
for t in ['Suffix.runs_ge_93_at_38', 'Suffix.runs_ge_136_at_71', 'Suffix.runs_ge_94_of_five74', 'Suffix.runs_ge_137_of_five74']:
    w('#facts_mentioning_opt %s %s' % (t, EXCL))
    w('#reach_producers %s' % t)
for t in ['Suffix.runs_ge_93_at_38', 'Suffix.runs_ge_136_at_71']:
    for lit in ['71', '72', '74', '2361183241434822606848', '2361183241434822606847', '18889465931478580854784']:
        w('#literal_scan %s %s' % (t, lit))
w('#facts_mentioning_opt Suffix.runs_ge_93_at_38 [Suffix.ok]')
w('#facts_mentioning_opt Suffix.runs_ge_136_at_71 [Suffix.ok]')
w('#facts_mentioning_opt Suffix.runs_ge_93_at_38 [Trade.Plan]')
w('#facts_mentioning_opt Suffix.runs_ge_93_at_38 [Suffix.ScalePair.fast]')
w('#check @Continuation.reaches_one\n#print axioms Continuation.reaches_one')
w('\n-- ===== fingerprints (pp.all and structural hashes), same layout as pass 10 =====')
w('set_option pp.all true')
for n in FP[:-1]: w('#print ' + n)
w('#check @Cycles.reach_38')
for n in FP + FP2 + ['Suffix.ok', 'RunBridge.Five74', 'RunBridge.highFive']: w('#fingerprint ' + n)
w('set_option pp.all false')
w('\n-- ===== 5c. axioms =====')
for m in NEWMODS: w('#axioms_of_module ' + m)
for a in ['Suffix.runs_ge_93_at_38', 'Suffix.runs_ge_136_at_71', 'Suffix.runs_ge_94_of_five74',
          'Suffix.runs_ge_137_of_five74', 'Trade.stage29', 'Suffix.donePair35A', 'Suffix.donePair35B',
          'Suffix.donePair36', 'Trade.combined', 'Trade.oneMore', 'Trade.afterThree', 'Suffix.ScalePair.sound',
          'Suffix.runs_ge_92_at_38', 'Suffix.runs_ge_135_at_71', 'Cycles.reach_38']:
    w('#print axioms ' + a)
open(P11 + '/audit/Audit11a.lean', 'w').write('\n'.join(L) + '\n')

# ------------------------------------------------------------------ Audit11b: FurtherBounds + Five74
L = []; w = L.append
w('import FurtherBounds\nimport Five74\n')
w('/-! Pass 11 audit B: Five74Cert.five74, and the composed theorems t94 / t137 written here. -/\n')
w(open(P11 + '/audit/Helpers11.lean.txt').read())
w('''
namespace Suffix
open Trade Cycles Terras RunBridge

theorem t94 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 94 ≤ runs p x :=
  Suffix.runs_ge_94_of_five74 Five74Cert.five74 hx hp hc hnt

theorem t137 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 137 ≤ runs p x :=
  Suffix.runs_ge_137_of_five74 Five74Cert.five74 hx hp hc hreach hnt

end Suffix

set_option pp.fullNames true
set_option pp.funBinderTypes true
''')
for nm in ['Suffix.t94', 'Suffix.t137', 'Five74Cert.five74']:
    w('#check @%s\n#module_of %s\n#binders %s' % (nm, nm, nm))
w('#kinds Five74Cert.five74 Five74Cert.cap3_74 FiveTile.cap2_74 Local74.upper FiveTile.certify_Five74_of_groups FiveTile.five74_tail FiveTile.five74_headers_G14 FiveTile.fiveM1Cleared_of_m2_slices FiveTile.fiveM1Cleared_of_m1_slice FiveTile.fiveGroupCleared_of_m1')
w('-- ===== statements =====')
w('#same_type Suffix.t94 :\n  ' + s92(94))
w('#same_type Suffix.t137 :\n  ' + s135(137))
w('#same_type_mod_lit Suffix.runs_ge_92_at_38 Suffix.t94 92 94')
w('#same_type_mod_lit Suffix.runs_ge_135_at_71 Suffix.t137 135 137')
w('#same_type Five74Cert.five74 : RunBridge.Five74')
w('#same_type_unfolding Five74Cert.five74 [RunBridge.Five74, RunBridge.highFive] :\n  ' + F74[1:-1])
w('''#same_value RunBridge.Five74 : ∀ x : ℕ, x % 2 = 1 → x < 2 ^ 74 → 90 < RunBridge.count 5 x → x ∈ RunBridge.highFive
#same_value RunBridge.highFive : ([2545415607685411241983, 12083317783574928687103, 13133243776800984806031, 16375805296118719578111, 17973469459750926313471] : List ℕ)''')
w('-- ===== negative controls =====')
w('#same_type Suffix.t94 :\n  ' + s92(95))
w('#check_failure (Suffix.runs_ge_94_of_five74 Five74Cert.five74 :\n  ' + s92(95) + ')')
w('#same_type Suffix.t137 :\n  ' + s135(138))
w('#check_failure (Suffix.runs_ge_137_of_five74 Five74Cert.five74 :\n  ' + s135(138) + ')')
w('#same_type Suffix.t137 :\n  ' + s92(137))
w('#check_failure (Suffix.runs_ge_137_of_five74 Five74Cert.five74 :\n  ' + s92(137) + ')')
w('#same_type Suffix.t137 :\n  ' + s135(137, 72))
w('#same_type Suffix.t94 :\n  ' + s135(94))
w('#same_type Five74Cert.five74 : (∀ x : ℕ, x % 2 = 1 → x < 2 ^ 74 → 89 < RunBridge.count 5 x → x ∈ RunBridge.highFive)')
w('#same_type Five74Cert.five74 : (∀ x : ℕ, x % 2 = 1 → x < 2 ^ 75 → 90 < RunBridge.count 5 x → x ∈ RunBridge.highFive)')
w('#find_type ' + s92(94))
w('#find_type ' + s92(95))
w('#find_type ' + s135(137))
w('#find_type ' + s135(138))
w('-- ===== the audited headlines, again in this environment =====')
w('#same_type Suffix.runs_ge_92_at_38 :\n  ' + s92(92))
w('#same_type Suffix.runs_ge_135_at_71 :\n  ' + s135(135))
w('#same_type Cycles.reach_38 : ∀ n, 1 ≤ n → n ≤ 2 ^ 38 - 1 → ∃ i, Terras.T^[i] n = 1')
w('#same_last_names\n#foreign_check')
w('''
-- ===== how five74 is assembled =====
set_option pp.explicit true in
#print Suffix.t94
set_option pp.explicit true in
#print Suffix.t137
#print Five74Cert.five74
#check @FiveTile.certify_Five74_of_groups
#check @FiveTile.fiveGroupCleared_of_m1
#check @FiveTile.fiveM1Cleared_of_m1_slice
#check @FiveTile.fiveM1Cleared_of_m2_slices
#print FiveTile.FiveGroupCleared
#print FiveTile.FiveM1Cleared
#check @Five74Cert.cap3_74
#check @FiveTile.cap2_74
#check @Local74.upper
#check @FiveTile.five74_tail
#check @FiveTile.five74_headers_G14''')
for g in range(14):
    w('#check @Five74Cert.cleared_g%02d' % g if g >= 8 else '#check @Five74Cert.cleared_g%02d' % g)
w('#shard_summary ' + ' '.join('Five74.S%02d' % i for i in range(21)))
w('''
-- ===== closures =====
#closure Suffix.t94 proof
#closure Suffix.t137 proof
#closure Five74Cert.five74 type
#closure Five74Cert.five74 proof
#cap_facts Five74Cert.five74
#cap_facts Suffix.t94''')
for t in ['Suffix.t94', 'Suffix.t137', 'Five74Cert.five74']:
    w('#facts_mentioning_opt %s [RunBridge.Five74]' % t)
    w('#facts_mentioning_opt %s %s' % (t, EXCL_B))
    w('#reach_producers %s' % t)
w('#literal_scan Five74Cert.five74 71')
w('#literal_scan Five74Cert.five74 38')
w('#literal_scan Suffix.t94 2361183241434822606848')
w('#literal_scan Suffix.t94 2361183241434822606847')
w('\n-- ===== axioms =====')
for m in NEWMODS + FIVEMODS: w('#axioms_of_module ' + m)
for a in ['Suffix.t94', 'Suffix.t137', 'Five74Cert.five74', 'Five74Cert.cap3_74'] + ['Five74Cert.cleared_g%02d' % g for g in range(14)] + \
         ['Suffix.runs_ge_93_at_38', 'Suffix.runs_ge_136_at_71', 'Suffix.runs_ge_94_of_five74', 'Suffix.runs_ge_137_of_five74', 'Trade.stage29',
          'FiveTile.certify_Five74_of_groups', 'FiveTile.five74_tail', 'FiveTile.five74_headers_G14', 'FiveTile.cap2_74', 'Local74.upper']:
    w('#print axioms ' + a)
open(P11 + '/audit/Audit11b.lean', 'w').write('\n'.join(L) + '\n')
print('written')
