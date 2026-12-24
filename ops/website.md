# Publishing the website (Firebase Hosting)

The site is the plain HTML in `site/`. It is served by Firebase Hosting, site `zhiyin-lang-org`, in the same Google Cloud project (`zhiyin-lang`) as the playground, and `.github/workflows/deploy-site.yml` publishes it on every push to `main` that touches `site/`. Free (Spark plan limits are far above what a static site needs).

## One-time setup (for Marshall)

1. Create the site:
   `npx firebase-tools@13.29.1 hosting:sites:create zhiyin-lang-org --project zhiyin-lang`
2. Let this repository deploy. The existing workload identity pool only trusts the `zhiyin` repository, so add a binding for this one (same service account, `zhiyin-deploy@zhiyin-lang.iam.gserviceaccount.com`):
   `gcloud iam service-accounts add-iam-policy-binding zhiyin-deploy@zhiyin-lang.iam.gserviceaccount.com --project zhiyin-lang --role roles/iam.workloadIdentityUser --member "principalSet://iam.googleapis.com/projects/<PROJECT_NUMBER>/locations/global/workloadIdentityPools/<POOL>/attribute.repository/Babystep-Technologies/zhiyin-lang.org"`
   If the pool's attribute condition names only `zhiyin`, widen it to include `zhiyin-lang.org`. The pool and provider names are in `GCP_WORKLOAD_IDENTITY_PROVIDER` in the `zhiyin` repository.
3. Copy the three repository variables `GCP_SERVICE_ACCOUNT`, `GCP_WORKLOAD_IDENTITY_PROVIDER` (bucket not needed) into this repository's Settings → Variables.
4. Firebase console → Hosting → site `zhiyin-lang-org` → Add custom domain `zhiyin-lang.org`. It shows the DNS records to add at GoDaddy (an A record for `@` and a TXT record to prove ownership). Do not touch the `playground` records. Remove any GoDaddy parking or forwarding on `@` first. Optionally add `www` as a redirect to the bare domain.
5. Push to `main` (or run the workflow by hand). The first certificate can take up to a day.

Until step 4, the site is live at `https://zhiyin-lang-org.web.app/`.

## Notes

- Preview locally: `cd site && python3 -m http.server`.
- The page carries `noindex` until the public launch; remove it from `site/index.html` then.
- Artwork, colors and the homepage draft come from `zhiyin-studio/brand/`, which stays the source of truth. After a brand change, copy the files here.
- Fonts (Figtree, JetBrains Mono, variable, Latin subset) are served from `site/fonts/`, as brand step W1 asks.
