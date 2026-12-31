"""Replay both independent finite calculations in isolated interpreters."""
from pathlib import Path
import difflib
import subprocess
import sys

BASE = Path(__file__).resolve().parent


def main():
    pieces = []
    for script in ('digits.py', 'passage.py'):
        run = subprocess.run([sys.executable, '-I', '-B', script], cwd=BASE,
                             stdout=subprocess.PIPE, check=True)
        pieces.append(run.stdout.replace(b'\r\n', b'\n'))
    actual = b''.join(pieces)
    reference = (BASE/'expected.txt').read_bytes().replace(b'\r\n', b'\n')
    if actual != reference:
        sys.stderr.writelines(difflib.unified_diff(reference.decode().splitlines(True),
                                                   actual.decode().splitlines(True),
                                                   fromfile='expected', tofile='actual'))
        raise SystemExit('Transcript mismatch')
    sys.stdout.buffer.write(actual + b'Transcript PASS\n')


if __name__ == '__main__':
    main()
