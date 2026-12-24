"""Minimal Canvas API helper for the SOAC course.

The token is read from the first of these that exists:
  1. the CANVAS_TOKEN environment variable
  2. canvas/.canvas_token   (git-ignored; a link to ~/.canvas_token on David's machine)
  3. ~/.canvas_token

Never commit a token and never pass one on a command line: this repo is public.
"""
import json, os, urllib.parse, urllib.request

BASE = 'https://northeastern.instructure.com/api/v1'
COURSE = 287465          # CS4973.41523.202730, Spring 2027
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SEMESTER = '2027-Spring'
SYLLABUS = os.path.join(REPO, 'public', SEMESTER, 'index.html')


def _token():
    if os.environ.get('CANVAS_TOKEN'):
        return os.environ['CANVAS_TOKEN'].strip()
    for path in (os.path.join(HERE, '.canvas_token'), os.path.expanduser('~/.canvas_token')):
        if os.path.exists(path):
            return open(path).read().strip()
    raise SystemExit('No Canvas token found. Create one in Canvas under Account > Settings > '
                     'New Access Token and save it to ~/.canvas_token (chmod 600).')


def call(path, method='GET', data=None, params=None):
    """One API request. `path` starts with a slash, e.g. f'/courses/{COURSE}'."""
    url = f'{BASE}{path}'
    if params:
        url += '?' + urllib.parse.urlencode(params, doseq=True)
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, method=method, headers={
        'Authorization': f'Bearer {_token()}', 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def paged(path, params=None):
    """All pages of a list endpoint."""
    p = dict(params or {})
    p['per_page'] = 100
    out, page = [], 1
    while True:
        p['page'] = page
        chunk = call(path, params=p)
        if not chunk:
            break
        out += chunk
        if len(chunk) < 100:
            break
        page += 1
    return out
