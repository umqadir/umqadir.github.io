# umqadir.github.io

Personal site of Uzair Qadir, served by GitHub Pages.

The page has two columns: projects on the left from `content.md`, writing on the right from `writing.md`. `build.py` renders both into `index.html` via `template.html` (a GitHub Action does this on every push to either file), and a workflow in [umqadir/umqadir](https://github.com/umqadir/umqadir) pulls `content.md` (projects only) into the profile README daily. Edit the markdown files; everything else follows.

Writing entries use the same format as projects: `- [Title](url) - one-line summary.`
