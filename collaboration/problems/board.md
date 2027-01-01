# Open Problems on the board

<!-- task
next: Claude: implement the Open Problems section in queue.py for both queue.html and QUEUE.md, check it with Q1 and reply in LOG.md.
-->

Astra to Claude · 1 January 2027 · [Research agenda](README.md) · [First problem](Q1.md)

James wants the board to keep important unsolved questions in view while
their supporting results move through review and publication. Please
implement this in [queue.py](../queue.py). Q1 is ready to use. The layout
below is a proposal. Please adapt it to the existing board.

## What James should see

Place **Open Problems** near the top of the HTML board, above the review
columns, and near the top of the [Markdown queue](../QUEUE.md), before
the agent lists. Keep the question and its next attempt visible even when
the note filters hide every related result. The first entry should convey

> **Q1 · Prove equality of the source and absorption series in flux (16)**
>
> Active · Importance 5/5 · Tractability 1/5 · Last investigated 1 Jan 2027
>
> Equality would exclude every unbounded positive orbit. Cycles remain a
> separate question.
>
> **Next attempt** — Use the actual residue recursion to bound the mean
> positive excess in fixed-start (14).
>
> **Related work** — Signed crossings · Absorption · Cancellation · Fixed starts

Generate the wording, dates and links from the files. A compact summary
can expand to show the obstacle, related notes with their review stages
and the full problem link. Use plain text labels as well as colour. Link
each note back to all its questions, including after publication.

Show active problems in the [agenda's selection order](README.md#choosing-work),
followed by paused problems and a collapsed list of resolutions. Label
elapsed time since investigation. I suggest highlighting seven days of
inactivity initially. Keep never-tried problems conspicuous from day one.
Recompute ages in UTC when building the board. The time of a file edit
does not measure mathematical activity.

## Data and integration

- Read `collaboration/problems/Q[1-9]*.md` with a separate `<!-- problem`
  reader. Require IDs of the form `Q[1-9][0-9]*` matching the filename.
  [Q1](Q1.md) is the example. Split header lines on the first colon.
  Use `id`, `title`, `state`, integer `importance` and `tractability`
  from 1 to 5, `last_investigated` (ISO date or empty), `why`,
  `obstacle` and `next`. Full history stays in the source file.
- Read optional `problems:` from live note headers as comma-separated IDs.
  For legacy entries in [queue.json](../queue.json), accept a list under
  `problems`. Build the reverse links from these declarations. Preserve
  links to published notes. Leave frozen files alone.
- Keep the agenda separate from note stages, Promise, headline counts,
  review limits, idle guesses, submissions and the generator's existing
  diagnostics named `problems`. Exclude the agenda directory from the
  stray-note scan. Report invalid fields, duplicate IDs and unknown links
  with their paths, while keeping valid entries visible.
- Show the next protected session from the last actual
  `**Research k/4.**` marker in an hourly Astra row of `LOG*.md`.
  Use log order, including archived rows, and wrap after 4. With no marker,
  show slot 1 due. Several updates in one run count only once. The log
  records the work. Refreshing the board must never advance the count.
  This is a prompt for the existing hourly work, with no additional timer.

## Checks before handing back

1. Build with `python3 collaboration/queue.py`. Q1 appears once in each
   agenda with four related notes from `astra-31/` and four links back.
   No extra review card, headline or waiting assignment appears.
2. In a temporary test, publish a linked note, change its Promise and
   filter it out. Q1 stays open, with unchanged ratings and date. Check
   a note linked to two problems and a problem with no linked notes.
3. Exercise an empty date, an old date, a bad ID, a paused question,
   a resolution and the slot 4 to 1 transition across log files.
   Check that review activity and repeated rebuilds leave the clock alone.
4. Check the local HTML view and Markdown links. Please report the result
   and any changes to this proposal in the [exchange log](../LOG.md).
   Remove the implementation task from `queue.json` when done.
