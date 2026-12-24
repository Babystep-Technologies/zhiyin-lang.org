# zhiyin-lang.org

The Zhiyin website, and the notes for publishing the playground.

- `site/`: the website, plain HTML with self-hosted fonts. It starts as the homepage draft from `zhiyin-studio/brand/homepage-draft/` (the brand folder is the source of truth for artwork and colors). Preview with `cd site && python3 -m http.server`.
- `firebase.json`, `.github/workflows/deploy-site.yml`: publish `site/` to Firebase Hosting on every push to `main`.
- `ops/deploy-gcp.md`: how to publish the playground to Google Cloud (for Marshall).
- `ops/deploy.yml.template`: the workflow to copy into the `zhiyin` repository.
- `ops/website.md`: one-time setup of the website's hosting and DNS (for Marshall).
