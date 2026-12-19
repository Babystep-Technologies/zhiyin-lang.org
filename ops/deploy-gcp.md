# Publishing the playground (Google Cloud and Firebase Hosting)

What is set up, as of 2026-12-19. This lives in the website repository because hosting is outside the language's development plan. The playground is built and published by `.github/workflows/deploy.yml` in `Babystep-Technologies/zhiyin`.

## How it works

- A tag `vX.Y.Z` (or a manual run of the workflow with a tag name) builds the playground and copies its `vX.Y/` folder into the **private** bucket `gs://zhiyin-lang-playground`, which keeps every version.
- The workflow then copies the whole bucket and publishes it on **Firebase Hosting**, site `zhiyin-playground`, which serves `https://playground.zhiyin-lang.org/` (and `https://zhiyin-playground.web.app/`) over HTTPS. Firebase serves one site at a time, which is why every version is published together.
- No login: the addresses are public but unlisted. Nothing sensitive is in the files. Share links keep the piece after `#`, so the server never receives it.
- The workflow signs in with workload identity (no stored key): service account `zhiyin-deploy@zhiyin-lang.iam.gserviceaccount.com`, allowed only from the `zhiyin` repository. Its three settings are repository variables `GCP_BUCKET`, `GCP_SERVICE_ACCOUNT` and `GCP_WORKLOAD_IDENTITY_PROVIDER`.
- DNS at GoDaddy: `playground` CNAME `zhiyin-playground.web.app`, and a TXT record `_acme-challenge.playground` that was used to issue the certificate.

## State today

`/v0.1/` was taken offline on 2026-12-19 because it contained a feedback email address (0.2 Q2). The site shows a plain placeholder until 0.2 ships; the tag `v0.1.0` can still rebuild 0.1. The first tag of 0.2 publishes `/v0.2/`.

## Before the address is shared

Confirm the Verovio licence notice (LGPL-3.0), served at `/vX.Y/verovio/NOTICE.txt` (0.1 Q8, point 1).

## Your domain, zhiyin-lang.org

The marketing site is planned for the bare domain, in this repository. The playground stays on `playground.zhiyin-lang.org`. Do not change the bare domain's DNS records until the site exists.
