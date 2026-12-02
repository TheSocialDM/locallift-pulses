#!/usr/bin/env python3
"""
Pre-ship guard for thesocialdm/locallift-pulses.

Run from the repo root BEFORE any push or upload:

    python3 preship-check.py             # every report
    python3 preship-check.py village     # one folder

Exit 0 = SHIP.  Exit 1 = BLOCK, with the exact text and its surrounding context.

BLOCK  = never goes to a client: a tool or vendor name anywhere in the file
         (including HTML and JS comments), or another property's name inside
         a Weekly Pulse.
note   = worth fixing on the next rebuild, does not stop a ship: legacy
         em dashes, missing Section 1 card classes.

Base64 image data is stripped before scanning, so image blobs never trigger
a false alarm. That matters: raw base64 contains strings like "GA4".
"""
import re, sys, os, glob

VENDORS = (r'semrush|hello ?data|hello-data|costar|co-star|metricool|yardi|'
           r'google business|business\.google|search console|\bGA4\b|'
           r'google analytics|looker studio')

PROPERTIES = [
    'Pillar Lago', 'Soren', 'Circa on Central', 'Elevation SanTan', '2nd and John',
    'Helix Ellipse', 'Decibel', 'Reverb', 'Huxley', 'Elevation on Central', '56 North',
    'The View at Cascade', 'Cuvee', 'Village of Chandler', 'Coya', 'Fora', 'Lura',
    'Montage', 'Stillwater', 'Haven',
]

OWN = {
    'village': ['Village of Chandler'], 'home-finder-voc': ['Village of Chandler'], 'coya': ['Coya'], 'fora': ['Fora'], 'lura': ['Lura'],
    'montage': ['Montage'], 'stillwater': ['Stillwater'], 'haven': ['Haven'],
    'pillar-lago': ['Pillar Lago'], 'soren': ['Soren'], 'circa-on-central': ['Circa on Central'],
    'elevation-santan': ['Elevation SanTan'], '2nd-and-john': ['2nd and John'],
    'helix-ellipse': ['Helix Ellipse'], 'decibel': ['Decibel', 'Reverb'],
    'decibel-reverb': ['Decibel', 'Reverb'], 'huxley-scottsdale': ['Huxley'],
    'elevation-on-central': ['Elevation on Central'], '56-north': ['56 North'],
    'the-view-at-cascade': ['The View at Cascade'], 'cuvee': ['Cuvee'],
}

# Comp intelligence reports legitimately name competitors in the comp set, so
# cross-property names are only a hard block in the Weekly Pulses and socials.
STRICT_PREFIXES = ('coya/', 'fora/', 'lura/', 'montage/', 'stillwater/', 'village/', 'social/')


def strip_b64(t):
    return re.sub(r'data:image/[^"\')]+', '', t)


# Product names Michael approved that contain a guarded word (Oct 28 2026):
# "Google Business & Reputation Report" is the name of the $300 plan's monthly report.
ALLOWED_NAMES = r'Google Business (?:&amp;|&|and) Reputation Report'


def strip_allowed(t):
    return re.sub(ALLOWED_NAMES, '', t)


def check(path):
    raw = open(path, encoding='utf-8', errors='replace').read()
    t = strip_allowed(strip_b64(raw))
    rel = path.replace('./', '')
    slug = os.path.basename(os.path.dirname(path))
    problems, notes = [], []

    for m in re.finditer(VENDORS, t, re.I):
        s = max(0, m.start() - 60)
        ctx = ' '.join(t[s:m.end() + 60].split())
        problems.append(f'VENDOR NAME "{m.group(0)}"   ...{ctx[:130]}...')

    dashes = len(re.findall(r'[—–−]', t))
    if dashes:
        notes.append(f'{dashes} em/en dash(es), legacy copy, fix on next rebuild')

    # Adjudicated Oct 10 2026, re-confirmed Oct 31 and Nov 2: Village of Chandler is a
    # Pillar Communities property. One referral sentence in village/index.html lists the
    # other Pillar websites that sent visits. That is Pillar's own portfolio described to
    # Pillar, not a cross-property leak. Scoped to that one file only.
    ALLOWED_CROSS = {
        'village/index.html': ('Pillar Lago', 'Elevation SanTan', 'Circa on Central'),
    }

    own = list(OWN.get(slug, [])) + list(ALLOWED_CROSS.get(rel, ()))
    strict = any(rel.startswith(p) for p in STRICT_PREFIXES)
    for name in PROPERTIES:
        if name in own:
            continue
        if re.search(r'\b' + re.escape(name) + r'\b', t):
            (problems if strict else notes).append(f'OTHER PROPERTY "{name}"')

    # ---- PRODUCT / PATH HAZARD GUARD ----------------------------------------
    # market-intel/<slug>/ is Comp Intelligence. Root <slug>/ is the Weekly Pulse.
    # Two different products one path segment apart. Writing one to the other's path
    # destroys a live client report and breaks an already shared link. This check
    # fails loudly instead of relying on someone remembering. Added Nov 2 2026 after
    # the hazard was hand checked on twelve consecutive guard runs.
    PULSE_SLUGS = ('coya', 'fora', 'lura', 'montage', 'stillwater', 'village')
    first_title = re.search(r'<title>(.*?)</title>', raw, re.S)
    first_title = first_title.group(1).strip() if first_title else ''
    looks_pulse = 'class="srcbar"' in raw or first_title.endswith('Pulse')
    looks_comp = 'Comp Intelligence' in first_title or ('wc u' in raw and 'class="srcbar"' not in raw)

    if rel in tuple(f'{s}/index.html' for s in PULSE_SLUGS) and looks_comp:
        problems.append(
            f'PATH HAZARD: {rel} is the Weekly Pulse path but this file reads as a '
            f'Comp Intelligence report (title "{first_title}"). It belongs at '
            f'market-intel/{slug}/index.html. Deploying this destroys the live Pulse.')

    if rel.startswith('market-intel/') and rel.endswith('/index.html') and looks_pulse:
        problems.append(
            f'PATH HAZARD: {rel} is the Comp Intelligence path but this file reads as a '
            f'Weekly Pulse (title "{first_title}"). It belongs at {slug}/index.html. '
            f'Deploying this destroys the live Comp Intelligence report.')
    # -------------------------------------------------------------------------

    if rel.startswith('market-intel'):
        missing = [c for c in ('wc u', 'wc w', 'wc p', 'wh') if c not in raw]
        if missing:
            notes.append(f'section 1 card classes missing {missing}, would render as flat text')

    return problems, notes


def main():
    targets = sys.argv[1:]
    files = [f for f in sorted(glob.glob('**/index.html', recursive=True))
             if not targets or any(t in f for t in targets)]
    if not files:
        print('No index.html found. Run this from the repo root.')
        return 1

    fails = 0
    for f in files:
        problems, notes = check(f)
        if problems:
            fails += 1
            print(f'\nBLOCK  {f}')
            for p in dict.fromkeys(problems):
                print('       ' + p)
        else:
            warn = '  |  ' + '; '.join(dict.fromkeys(notes)) if notes else ''
            print(f'ok     {f}{warn}')

    print('\n' + '=' * 62)
    if fails:
        print(f'BLOCK  {fails} of {len(files)} file(s) must not ship.')
        return 1
    print(f'SHIP   all {len(files)} file(s) clear of vendor names and cross-property leaks.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
