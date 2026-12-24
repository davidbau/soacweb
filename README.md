# soacweb

Source for <https://soac.baulab.info/>: CS 4973 SOAC, Scalable Oversight of AI Code (Northeastern).

## Layout

Everything served by the website lives in `public/`, per the
[baulab.info website conventions](https://github.com/thebaulab/onramp/wiki/Websites-at-domain.baulab.info).

    public/index.html           redirect to the current semester
    public/.htaccess            force-download rules for documents, no-cache for index.html
    public/2027-Spring/         current semester (syllabus page and its stylesheet)

## Deployment

A GitHub push webhook to `https://soac.baulab.info/push` makes the server
re-checkout this repo. Apache serves the `public/` directory.

## Starting a new semester

1. `cp -r public/<last-semester> public/<new-semester>` and edit dates in `index.html`.
2. Point `public/index.html` at the new folder.

## Canvas

The Canvas course is <https://northeastern.instructure.com/courses/287465>
(CS4973.41523.202730: CS 4973, CRN 41523, Spring 2027). Scripts for it live in
`canvas/`, which is outside `public/` and so is not served by the website.

    python3 canvas/status.py                  what is in the Canvas course (read-only)
    python3 canvas/sync_syllabus.py           compare the website syllabus with Canvas
    python3 canvas/sync_syllabus.py --apply   copy the website syllabus into Canvas

`canvas/canvas.py` is the shared helper: `call(path)` for one request and
`paged(path)` for a full list, with the course id in `COURSE`.

Auth: the scripts read a Canvas access token from the `CANVAS_TOKEN` environment
variable, then `canvas/.canvas_token`, then `~/.canvas_token`. Create a token in
Canvas under Account > Settings > New Access Token and save it to
`~/.canvas_token` with `chmod 600`. `canvas/.canvas_token` is git-ignored. This
repository is public, so never commit a token.
