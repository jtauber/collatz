---
title: How the searches work
nav: About this series
section: Searches
order: 0
description: A second series of eight lessons on the machinery behind the newest cycle bounds, from numbers with infinitely many binary digits to a search that runs backwards.
highlight: n
---

[The first tutorial](../) ends with the ideas behind the newest bounds on this site: caps on blocks of climbs, heights, and a fair-share argument. This series opens those ideas up. It explains how the computer searches find their answers, why the answers can be trusted, and how the answers fit together into a proof.

The lessons assume the first tutorial, especially lessons 2, 6, 8 and 12. Each has exercises with answers you can open, and ends with a pointer to the papers or research pages where the idea is used in full. Where a lesson describes work that Lean has not yet checked, it says so.

## The lessons

<ol class="lessons">
<li><a href="../two-adic/">Numbers with infinitely many binary digits</a><span class="what">Running the rule backwards, arithmetic on the last digits, and why every pattern of odd and even steps has a start.</span></li>
<li><a href="../telescoping/">Rebuilding a start from its climbs and falls</a><span class="what">One formula gives the last digits of a start from the places where its steps switch between odd and even.</span></li>
<li><a href="../meet-in-the-middle/">Meet in the middle</a><span class="what">Split the formula in two, sort one half, and look up the other, so that hundreds of trillions of pairs are never tried.</span></li>
<li><a href="../envelopes/">Heights and envelopes</a><span class="what">How a search about a few climbs becomes a bound on any number of climbs, measured in 306ths of a bit.</span></li>
<li><a href="../cost/">What a cycle costs</a><span class="what">Each climb spends part of the gap between a power of 2 and a power of 3. A careful bill shows that a cycle cannot pay.</span></li>
<li><a href="../small-gap/">From a small gap to a big cycle</a><span class="what">Two neighbouring fractions turn a small gap into a large number of odd steps, one convergent at a time.</span></li>
<li><a href="../high-arcs/">Pigeonholes and high arcs</a><span class="what">A point where every stretch carries its fair share, and two cuts that keep the low starts together.</span></li>
<li><a href="../backwards/">Searching backwards</a><span class="what">A climb that lands low leaves a fingerprint, and one residue per stride checks billions of possible falls.</span></li>
</ol>

## How the lessons fit together

Lessons 1 to 3 are about finding starts: a pattern of steps fixes the last digits of its start, and a search can list the patterns cheaply. Lesson 4 turns the results of such searches into envelopes, bounds on the odd steps in any number of climbs. Lessons 5 to 8 are the proof itself. A cycle must pay for its gap (lesson 5). A small gap forces a large cycle (lesson 6). A large cycle forces most starts to be high and the low ones to sit together (lesson 7), with the climbs into low starts bounded backwards (lesson 8). Then the bill comes in under the gap, and the cycle cannot exist.
