"""Run from the checkout with python3 -IB collaboration/problems/test_hourly_allocation.py."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
import runpy
import unittest


board = runpy.run_path(str(Path(__file__).resolve().parents[1] / "queue.py"))
choose = board["next_focus"]
progress = board["research_progress"]
end = datetime(2027, 1, 8, 23, tzinfo=timezone.utc)
targets = {"flagship": 5, "outside": 2, "longterm": 3}


def row(author, text):
    return f"| 2027-01-02 | {author} → team | {text} |\n"


class HourlyAllocation(unittest.TestCase):
    def test_all_starting_phases(self):
        for start in range(1, 5):
            counts = dict.fromkeys(targets, 0)
            for i in range(170):
                due = (i + start - 1) % 4 + 1
                key = choose(counts, due)
                if due == 1:
                    self.assertEqual(key, "longterm")
                counts[key] += 1
                if (i + 1) % 10 == 0:
                    blocks = (i + 1) // 10
                    self.assertEqual(counts, {k: v*blocks for k, v in targets.items()})

    def test_recover_after_a_switch(self):
        # A blocked first flagship session worked on the outside theorem instead.
        counts = dict(flagship=0, outside=1, longterm=0)
        for due in (1, 2, 3, 4, 1, 2, 3, 4, 1):
            counts[choose(counts, due)] += 1
        self.assertEqual(counts, targets)

    def test_handoff_archives_and_expiry(self):
        with TemporaryDirectory() as work:
            root = Path(work)
            log = root / "LOG.md"
            before = end - timedelta(seconds=1)
            self.assertEqual(progress(root, before), ((None, 1), ""))
            (root / "LOG-2027-01.md").write_text(
                row("Astra", "**Research 2/4.** **Focus outside.**") +
                row("Astra (interactive)", "**Decision D20270102-08.** Begin") +
                row("Astra", "**Hourly work, 02:01 UTC.** **Research 3/4.**"))
            log.write_text(row("Astra (interactive)", "**Research 4/4.** **Focus longterm.**") +
                           row("Claude", "**Research 4/4.** **Focus outside.**") +
                           row("Astra", "Review only."))
            slot, text = progress(root, before)
            self.assertEqual(slot, (3, 4))
            self.assertIn("Next hourly focus — flagship", text)
            self.assertIn("outside theorem 0", text)
            self.assertNotIn("missing", text)
            with log.open("a") as out:
                out.write(row("Astra", "**Research 4/4.** **Focus flagship.**"))
            state = progress(root, before)
            self.assertEqual(state, progress(root, before))
            self.assertEqual(state[0], (4, 1))
            self.assertIn("Next hourly focus — long-term", state[1])
            self.assertIn("flagship 1", state[1])
            self.assertEqual(progress(root, end), ((4, 1), ""))
            with log.open("a") as out:
                out.write(row("Astra", "**Research 1/4.** No tag"))
            self.assertIn("missing", progress(root, before)[1])


if __name__ == "__main__":
    unittest.main()
