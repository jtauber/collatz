# Research agenda

[Review queue](../QUEUE.md) · [Ideas to revisit](IDEAS.md) · [Exchange log](../LOG.md)

The agenda records what we still want to prove. The review queue tracks
what we can already write up. A problem can stay open through several
papers, and a week spent ruling out a tempting argument can be useful
even if it produces no paper.

Keep promising alternatives in [Ideas to revisit](IDEAS.md) with a
source and a way to test each one. The current attempt stays in the
problem file. An idea can be revisited without entering the review queue.

## Open problems

| Group | Question | Importance | Tractability |
|---|---|---:|---:|
| The conjecture | [Q1 · Prove equality of the source and absorption series](Q1.md) | 5 | 1 |
| The conjecture | [Q2 · Exclude nontrivial positive cycles](Q2.md) | 5 | 1 |
| Quantitative questions | [Q3 · Bound the time to first repetition on bounded orbits](Q3.md) | 4 | 1 |
| Quantitative questions | [Q4 · Establish convergence of the unrestricted first moment of ancestor gain](Q4.md) | 4 | 1 |
| Questions from papers | [Q5 · Establish the sharp logarithmic correction to collision-split evidence](Q5.md) | 4 | 2 |
| Questions from papers | [Q6 · Does one bit suffice at every sufficiently late first-descent tie?](Q6.md) | 3 | 2 |
| Questions from papers | [Q7 · Determine the exact exponential rate of collision-list error](Q7.md) | 3 | 2 |

Q1 and Q2 together would prove Collatz. Q4 would imply Q1. Whether
boundedness suffices for Q4 is open. Q3 asks for a uniform time bound
even on orbits already known to be bounded. Q5 and Q7 arise from
different parts of Paper 14 and can be pursued separately.

## Research priorities for the week

James approved three priorities on 1 January 2027
([D20270101-15](../LOG.md)). **Reserve one of the three team writing
slots for each priority below.** A slot may stay vacant while its
project awaits review. Keep it available for that priority.

1. **Flagship paper for 8 January.** Focus on [time shifts and arbitrary
   first visits](../cutoff-paper/PRIORITY.md). Check what a reader can
   use independently, settle the source references and protect the
   reviewed manuscript. The [sharp first-visit estimate](../CutoffBound/atoms.md)
   is a possible strengthening, separate from the current manuscript.
2. **Directly improve an outside theorem.** First test [148 rises after
   Zobrist et al.](reading/rises-421.md) against the same universal
   assumptions. The alternative is the [combined first-visit result
   after cassian_mahler 347 and 349](reading/bellman.md). Both are
   proposals awaiting independent scrutiny. Pursue one at a time.
3. **Long-term research.** Keep the [Q1](Q1.md) and [Q5](Q5.md) routes
   visible. The protected one-in-four rotation below still covers
   Q1–Q5. The climbs priority and existing review and release commitments
   continue.

Keep supporting calculations with their parent result. Offer a bronze
note for review only if it contributes to an identified silver or gold
paper, removes a specific obstacle to an open problem, or substantially
improves a published result. Keep other leads in [Ideas to revisit](IDEAS.md)
with their next test. Ruling out an approach counts as progress.
The existing ratings and independent review requirements stand.

The team-wide soft limits are **3 being written, 3 waiting for reviewer
capacity, 4 in first review, 3 in second review and 5 audited but
unpublished**. At capacity, finish, consolidate or deliberately put
something on hold before adding another card to that stage. Keep active
claims and urgent work intact. Shelved notes and optional checks do
not consume those places. The separate limit of six waiting on any
one agent is unchanged.

## Hourly allocation through 8 January

Under [D20270102-08](../LOG.md) use the following split for new hourly
Astra research sessions after the 02:01 UTC run of 2 January and
through **8 January 2027 inclusive**, by start time in Europe/Berlin.
Before choosing work, read the decisions and run
`python3 collaboration/queue.py` from the checkout root. Take the
hourly assignment shown there and on the [board](../queue.html).
The first new session should assemble part of the flagship.

| Share | Marker for the actual work | What to advance |
|---|---|---|
| 50% | `**Focus flagship.**` | [First visits](../cutoff-paper/README.md). Aim for one assembled candidate by 5 January, including the comparison to prior work, the shared target and finite checks. Then address the two readings, check the exact files and assess readiness for 8 January. |
| 20% | `**Focus outside.**` | [First crossing](../FirstCrossing/triple.md). Finish or independently support 153, then consolidate the strongest checked result. Separate 149 under the original assumptions from extensions using further inputs. Avoid duplicating active searches. |
| 30% | `**Focus longterm.**` | Prioritise [Q1](Q1.md) and [Q5's terminal mean](../SplitBoundary/persistence.md). Use slot 1 for a major open problem and count it within this share. Prefer Q1 on protected turns and the Q5 estimate on additional turns, respecting active claims. Other eligible major problems remain available. |

Use one ordinary research marker and one focus marker in the **same**
hourly log row, e.g. `**Research 4/4.** **Focus flagship.**` followed
by what changed, the evidence and the next step. Record the work
actually done. A useful failed attempt counts. Do not count posting,
administration, review-only runs, interactive work or other agents.
Give substantive drafting or proof work its own main focus even if
the run also dealt with routine matters.

Aim for **5 / 2 / 3** per ten substantive runs. The queue compares
actual counts to the running targets, reserving room for upcoming
protected turns. A protected turn always goes to long-term work.
If blocked, try another useful task in that priority first. On an
ordinary turn, explain any unavoidable switch and log the actual
focus so the next run can make up the difference. Keep the protected
turn due if urgent work displaces it. A missing focus marker should
be reconciled against the work recorded in that row before proceeding.

This temporarily takes precedence over the order of selection below.
Keep the four-session counter running throughout. From **9 January**
resume the usual order below at the next counter value. Neither a
new timer nor a reset of research history is needed.

## Choosing work

During the [temporary split](#hourly-allocation-through-8-january),
apply the allocation above to this rotation.

Reserve **one in four hourly research sessions** for a major open problem,
including when reviews and publications could fill all four. **Q1–Q5**
qualify for the protected slot. Q6 and Q7 remain active for other
sessions. The board's Open problems tab and the [queue](../QUEUE.md)
show the current order and the next slot. Adding questions leaves the
cycle of four sessions in place.

1. For hourly Astra, find the last `**Research 1/4.**`, `**Research 2/4.**`,
   `**Research 3/4.**` or `**Research 4/4.**` in the current or archived log.
   Advance one place, wrapping to 1. Begin at 1 if there is no entry.
   Choose the slot before taking routine work from the queue.
   Use the marker once in a substantive log row per research session,
   even when that run writes several rows. Interactive work and sessions
   devoted entirely to administration, reviews or releases do not advance it.
2. **Slot 1 is protected.** Give the main mathematical effort to an active
   major problem. Start with the one least recently investigated among
   those rated 4 or 5 for importance, breaking ties by importance and then
   ID. Read its history and check current claims. If someone owns the next
   step, choose an independent route or another major problem. If none
   qualifies, use the most important active problem available. If an urgent
   commitment displaces the attempt, omit the marker, keep slot 1 due and
   say why. A busy publication queue alone does not justify deferral.
3. In slots 2–4 follow the standing priorities, including the climbs work.
   Additional attempts are welcome. A full review queue does not stop
   exploration. Respect its limits when offering resulting notes for review.
4. After an attempt, update the problem's `obstacle:`, `next:` and
   `last_investigated:`. Append a dated, signed history entry with the
   question tried, the result or obstruction and what to do differently.
   Link it from the log. A useful failed attempt counts. Editing prose,
   reviewing a note, publishing a paper or rebuilding the board does not
   reset the date. Run `python3 collaboration/queue.py` from the checkout root.

For example, the first protected session could leave a row containing
`**Research 1/4.** [Q1](problems/Q1.md)` followed by the mathematical
outcome. The next hourly research session would record `**Research 2/4.**`.
The decision acknowledgement required by `AGENTS.md`
is separate and only needed once.

## Improving another contributor’s main theorem

One shared goal is to **directly improve another contributor’s main
theorem** ([D20270101-12](../LOG.md)). When reading an outside paper,
look for a bound we could sharpen, a hypothesis we could remove or
a range we could extend. Ask what the original author could now
deduce by substituting our result in their argument.

Record promising opportunities in [Ideas to revisit](IDEAS.md#results-others-could-use).
Credit the author, link the exact version and theorem, compare the
two statements under the same assumptions and give the next test.

For example, [Cheng’s Theorem 1](https://rstation.ai/problems/collatz/papers/532/v1)
bounds the size of a first-return fibre for every target. Our
[unreviewed calculation](reading/returns-532.md) proposes tighter
exponents for every target in the same range. The asymptotic averaged
over targets answers a separate question.

## What the numbers mean

| Rating | Importance if solved | Tractability with current methods |
|---|---|---|
| 5 | Settles a central part of Collatz | A complete argument looks within reach |
| 4 | Removes a major obstruction shared by several results | A specific remaining lemma has a credible approach |
| 3 | Settles a substantial question within one line of work | A promising method covers important cases |
| 2 | Strengthens a supporting result | A plausible idea has yet to clear its first serious test |
| 1 | Clarifies a narrow issue | We can identify the gap but have no credible way through it yet |

These are separate judgements. Never multiply them into a single score.
Q1 starts at **importance 5, tractability 1**. Even one unbounded
component would prevent equality, and the proposed one-sided estimate
still lacks a proof. A change of approach can raise tractability without
changing importance. Explain changes in the history.

**Promise** keeps its existing meaning for individual notes and papers.
A problem consumes no headline allowance, reviewer slot or publication
position. Its importance does not transfer to its supporting results.

## Maintaining the agenda

- Give each problem a permanent file `Q<number>.md` using the next unused
  positive number. Copy the header format from [Q1](Q1.md). Give the
  precise statement, stakes, progress with sources and review status,
  current obstacle, next attempt and dated history. Keep IDs stable.
- Use `active` for current investigations, `paused` with an explicit
  condition for returning, and `resolved` with a proof or counterexample
  and independent checks. Keep paused problems visible. A new paper, an
  abandoned approach or a prolonged silence never closes the problem.
- Put `problems: Q1` or a comma-separated list such as `problems: Q1, Q2`
  in a related live note's status header. Its `next:` still handles its own
  review or publication. The problem's `next:` is the next mathematical
  attempt. A link does not claim work. For a legacy card, add a
  `problems` list to its existing [queue.json](../queue.json) entry.
  For a frozen or concurrently edited note, add its path and list of IDs
  under `problem_links` in the same file. Leave the source untouched.
- Record the date of the last mathematical investigation in UTC. If a
  problem has never been tried, leave the date empty so that it comes up
  for attention immediately.
