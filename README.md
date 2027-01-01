# zhiyin-lang.org

The zhiyin website, and the notes for publishing the playground.

- `site/`: the website, plain HTML with self-hosted fonts. It starts as the homepage draft from `zhiyin-studio/brand/homepage-draft/` (the brand folder is the source of truth for artwork and colors). Preview with `cd site && python3 -m http.server`.
- `docs/`: the source of the docs and the thesis, in Markdown. `python3 docs/build.py --zy <path to zy> --spec <path to zhiyin/spec>` writes `site/docs/` and `site/thesis.html`; it compiles every example and stops if one fails. Use the released `zy` and the spec of its tag, not of `main`. It needs `verovio` on the PATH. A concept is written once, as a ` ```concept Name | Area ` box on the page that teaches it (see `docs/pages/31-notes.md`); `concepts.html` collects them all, and the build stops if its two sides are not the same music. Commit the output, and run it again after changing the header, footer or colors in `site/index.html`.
- `docs/next/X.Y/`: drafts for a version that is not released yet, which are not published. A file there replaces the page of the same name. An example marked `soon F111` waits for that feature of `zhiyin/loops/X.Y/`. Preview with `python3 docs/build.py --next X.Y --out <empty folder> --zy … --spec …`. At the release, change each `soon` to `play`, move the files to `docs/pages/` and build as usual.
- `firebase.json`, `.github/workflows/deploy-site.yml`: publish `site/` to Firebase Hosting on every push to `main`. `/install.sh` and `/install.ps1` redirect to the installers of the latest `zhiyin` release.
- `ops/deploy-gcp.md`: how to publish the playground to Google Cloud (for Marshall).
- `ops/deploy.yml.template`: the workflow to copy into the `zhiyin` repository.
- `ops/website.md`: one-time setup of the website's hosting and DNS (for Marshall).
