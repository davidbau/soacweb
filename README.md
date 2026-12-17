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
