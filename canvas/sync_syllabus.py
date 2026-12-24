#!/usr/bin/env python3
"""Copy the website syllabus into the Canvas Syllabus page.

    python3 canvas/sync_syllabus.py            # dry run: show what would change
    python3 canvas/sync_syllabus.py --apply    # write it to Canvas

The website (public/<semester>/index.html) is the source of truth. This sends the
contents of its <div class="user_content enhanced"> to Canvas as the syllabus body.
It does not publish the course or change who can see it.
"""
import difflib, re, sys

from canvas import COURSE, SYLLABUS, call

OPEN = '<div class="user_content enhanced">'


def local_body():
    page = open(SYLLABUS, encoding='utf-8').read()
    start = page.index(OPEN) + len(OPEN)
    end = page.rindex('</div>', 0, page.index('</body>'))
    return page[start:end].strip() + '\n'


def lines(markup):
    """Text lines for comparing: tags dropped, whitespace collapsed."""
    text = re.sub(r'<[^>]+>', '\n', markup)
    return [s for s in (re.sub(r'\s+', ' ', l).strip() for l in text.split('\n')) if s]


new = local_body()
old = call(f'/courses/{COURSE}', params={'include[]': 'syllabus_body'}).get('syllabus_body') or ''
diff = list(difflib.unified_diff(lines(old), lines(new), 'canvas', 'website', lineterm='', n=0))

print(f'Canvas syllabus: {len(old)} characters. Website syllabus: {len(new)} characters.')
if not diff:
    print('Text is the same. Nothing to do.')
    sys.exit(0)
print(f'{sum(1 for d in diff if d[:1] in "+-" and d[:3] not in ("+++", "---"))} text lines differ:')
for d in diff[:60]:
    print('  ' + d[:160])
if len(diff) > 60:
    print(f'  ... and {len(diff) - 60} more')

if '--apply' in sys.argv:
    call(f'/courses/{COURSE}', method='PUT', data={'course': {'syllabus_body': new}})
    print('Written to Canvas.')
else:
    print('Dry run. Re-run with --apply to write this to Canvas.')
