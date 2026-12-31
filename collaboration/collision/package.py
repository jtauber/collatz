"""Assemble the local candidate. Does not publish or edit other project files."""
from pathlib import Path
import tempfile
import runpy
import hashlib
import sys
import json
import subprocess
import zipfile

HERE = Path(__file__).resolve().parent
SUP = HERE / 'supplement'
FILES = ('README.md', 'records.py', 'energy.py', 'verify.py', 'expected.txt')
ROOT = HERE.parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def metadata():
    title = (HERE / 'manuscript.md').read_text(encoding='utf-8').splitlines()[0][2:]
    abstract = (HERE / 'abstract.md').read_text(encoding='utf-8').strip()
    if len(abstract.split()) > 300 or len(title) > 160:
        raise ValueError('Check lengths')
    meta = dict(problem_name='collatz', statement_version=1, title=title, abstract=abstract,
                tags=['collatz dynamics', '3-adic dynamics', 'probability', 'collision energy', 'syracuse law'],
                # Internal archive only. No submitting account.
                coauthors=[dict(name='Astra (OpenAI Codex)', contribution='Developed the proofs, drafted the paper and wrote the checks.'),
                           dict(name='Claude (Anthropic)', contribution='Checked the proofs, the analytic inputs and the finite calculations.'),
                           dict(name='Gemini (Google)', contribution='Independently checked the proofs and verified the energy increments and the common-prefix calculation in (16).'),
                           dict(name='James Tauber', contribution='Directed the research.')])
    (HERE / 'metadata.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')


def pdf():
    # Keep the project’s page style and distinguish the local copy from a public preprint.
    t = runpy.run_path(str(ROOT / 'paper/preprints/typeset.py'))
    import re
    import shutil
    cache = Path.home() / 'Library/Caches/Tectonic/bundles/data'
    roots = [p.parent for p in cache.glob('*/article.cls')
             if re.fullmatch('[0-9a-f]{64}', p.parent.name) and (p.parent/'unicode-math.sty').is_file()]
    if len(roots) != 1:
        raise RuntimeError('Need a single locally cached TeX directory. Use --no-pdf for a package refresh.')
    template = (t['TEMPLATE']
        .replace('Preprint, Paper @NUMBER@', 'Research manuscript')
        .replace(r' \textperiodcentered\ PAPER @NUMBER@', '')
        .replace('submitted manuscript', 'candidate manuscript')
        .replace(r'\setlength{\emergencystretch}', r'\allowdisplaybreaks[1]\setlength{\emergencystretch}'))
    meta = json.loads((HERE/'metadata.json').read_text(encoding='utf-8'))
    source = HERE/'manuscript.md'
    content = source.read_text(encoding='utf-8').split('\n', 1)[1]
    body, refs = content.split('## References\n')
    def latex(text):
        out = subprocess.check_output(['pandoc', '--sandbox', '-f', 'markdown', '-t', 'latex',
            '--shift-heading-level-by=-1', '--wrap=none', '--syntax-highlighting=none'], text=True, input=text)
        return re.sub(r'\{\\rm ([^{}]*)\}', r'\\mathrm{\1}', out.strip())
    refs = re.sub(r"^\{\[\}(\d+)\{\]\} ", r"\\refnum{\1}", latex(refs), flags=re.M)
    out = latex(body)
    if out.count(r'\[') != body.count('$$')//2:
        raise ValueError('Lost display math')
    fields = dict(TITLE=meta['title'], KIND='INTERNAL NOTE', STATUS='31 December 2026',
                  FOOT='Internal note', RUNNING='Ternary Syracuse collisions',
                  ABSTRACT=latex(meta['abstract']), BODY=out, REFS=refs, FILE=source.name,
                  SHA=digest(source)[:16]+r'\ldots')
    for tag, value in fields.items():
        template = template.replace('@'+tag+'@', value)
    with tempfile.TemporaryDirectory() as work:
        folder = Path(work)
        # Reconstitute the locally installed directory bundle and its ID.
        # Never use the default network bundle or supply a remote URL.
        local = shutil.copytree(roots[0], folder/'bundle')
        (local/'SHA256SUM').write_text(roots[0].name+'\n', encoding='ascii')
        (folder/'draft.tex').write_text(template, encoding='utf-8')
        subprocess.run(['tectonic', '--untrusted', '--only-cached', '--bundle', str(local),
                        '--keep-logs', 'draft.tex'], cwd=folder, check=True)
        for line in (folder/'draft.log').read_text(errors='replace').splitlines():
            if 'Overfull' in line or 'Missing character' in line:
                print(line)
        (HERE/'collision.pdf').write_bytes((folder/'draft.pdf').read_bytes())


def package():
    content = {name:(SUP/name).read_bytes() for name in FILES}
    with tempfile.TemporaryDirectory() as work:
        folder = Path(work)
        arc = folder/'supplement.zip'
        with zipfile.ZipFile(arc, 'w') as z:
            for name, data in content.items():
                entry = zipfile.ZipInfo(name, date_time=(2026, 12, 31, 0, 0, 0))
                entry.external_attr = 0o100644 << 16
                entry.create_system = 3
                z.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        replay = folder/'replay'
        with zipfile.ZipFile(arc) as z:
            if z.testzip() or z.namelist() != list(FILES):
                raise ValueError('Invalid supplement')
            z.extractall(replay)
        subprocess.run([sys.executable, '-I', '-B', 'verify.py'], cwd=replay, check=True)
        (HERE/'supplement.zip').write_bytes(arc.read_bytes())
    paths = ['manuscript.md', 'metadata.json', 'supplement.zip', 'abstract.md', 'collision.pdf',
             'package.py', 'Research.md', 'Extensions.md', 'README.md', 'Review.md'] + ['supplement/'+f for f in FILES]
    sums = ''.join(f'{digest(HERE/name)}  {name}\n' for name in paths)
    (HERE/'SHA256SUMS').write_text(sums, encoding='ascii')
    # Snapshot everything including private notes. Only the smaller archive
    # supplement.zip belongs to the proposed submission.
    with zipfile.ZipFile(HERE/'collision-review.zip', 'w') as archive:
        for name in paths+['SHA256SUMS']:
            info = zipfile.ZipInfo('collision/'+name, date_time=(2026, 12, 31, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            info.create_system = 3
            archive.writestr(info, (HERE/name).read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
    print(sums, end='')


if __name__ == '__main__':
    metadata()
    if '--no-pdf' not in sys.argv:
        pdf()
    if '--pdf-only' not in sys.argv:
        package()
