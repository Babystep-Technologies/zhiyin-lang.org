# Publishing the playground on Google Cloud

For Marshall. This lives in the website repository because it is not part of the language's development plan: nothing in the `zhiyin` repository's `./verify` or contracts depends on it. It publishes the playground built in `Babystep-Technologies/zhiyin`. It publishes `playground/dist/vX.Y/` to a public Cloud Storage bucket whenever you push a version tag, and leaves older versions in place. There is no login (0.2 Q1). I have not run these commands; the first tag is the test.

**Before you start.**

- The Verovio notice (LGPL-3.0) is served at `/vX.Y/verovio/NOTICE.txt`. Confirm you are comfortable with it before the address is shared (0.1 Q8, point 1).
- A public address means anyone can open every version and read the playground's code. Share links keep the piece after `#`, so the server never receives it.
- Replace `PROJECT`, `BUCKET` (a globally unique name, e.g. `zhiyin-playground-<something>`) and `NUMBER` (the project number, `gcloud projects describe PROJECT --format='value(projectNumber)'`) below. The GitHub repository is `Babystep-Technologies/zhiyin`.

## 1. The bucket

```bash
gcloud config set project PROJECT
gcloud services enable storage.googleapis.com iamcredentials.googleapis.com sts.googleapis.com
gcloud storage buckets create gs://BUCKET --location=US --uniform-bucket-level-access
gcloud storage buckets add-iam-policy-binding gs://BUCKET \
  --member=allUsers --role=roles/storage.objectViewer
```

If the last command is refused, an organisation policy ("public access prevention") forbids public buckets; tell me and we pick another way. The address is then `https://storage.googleapis.com/BUCKET/index.html`, which redirects to the newest version.

## 2. A deploy account that GitHub can use without a key

```bash
gcloud iam service-accounts create zhiyin-deploy
gcloud storage buckets add-iam-policy-binding gs://BUCKET \
  --member=serviceAccount:zhiyin-deploy@PROJECT.iam.gserviceaccount.com --role=roles/storage.objectAdmin
gcloud iam workload-identity-pools create github --location=global
gcloud iam workload-identity-pools providers create-oidc github-provider \
  --location=global --workload-identity-pool=github \
  --issuer-uri=https://token.actions.githubusercontent.com \
  --attribute-mapping="google.subject=assertion.sub,attribute.repository=assertion.repository" \
  --attribute-condition="assertion.repository=='Babystep-Technologies/zhiyin'"
gcloud iam service-accounts add-iam-policy-binding zhiyin-deploy@PROJECT.iam.gserviceaccount.com \
  --role=roles/iam.workloadIdentityUser \
  --member="principalSet://iam.googleapis.com/projects/NUMBER/locations/global/workloadIdentityPools/github/attribute.repository/Babystep-Technologies/zhiyin"
```

## 3. Tell GitHub

In the repository's Settings, Secrets and variables, Actions, Variables, add:

| Name | Value |
| --- | --- |
| `GCP_BUCKET` | `BUCKET` |
| `GCP_SERVICE_ACCOUNT` | `zhiyin-deploy@PROJECT.iam.gserviceaccount.com` |
| `GCP_WORKLOAD_IDENTITY_PROVIDER` | `projects/NUMBER/locations/global/workloadIdentityPools/github/providers/github-provider` |

## 4. The workflow

Copy `ops/deploy.yml.template` from this repository to `.github/workflows/deploy.yml` **in the `zhiyin` repository**, and commit it there with `approved-by: Marshall` in the message (the folder is protected). It runs on any tag that starts with `v`.

## 5. First publish

Tag `v0.1.0` already exists, so run the workflow by hand for it (Actions, deploy, Run workflow, ref `v0.1.0`), then open the address and try `melody: C4/4 D E F`. Later versions publish themselves when their tag is pushed. To republish an old version, run the workflow for its tag again.

## 6. Your domain, zhiyin-lang.org

Suggested layout: the marketing site at `zhiyin-lang.org` (built from this repository), and the playground at `play.zhiyin-lang.org`, so the site's root never collides with the playground's root redirect, and `/v0.1/`, `/v0.2/` stay stable. `storage.googleapis.com/BUCKET` works with no extra cost until the domain is wired. To serve a bucket on its own domain, choose one: a Google load balancer in front of the bucket (about 18 US dollars a month), or a free service such as Cloudflare in front of it. Decide when you are ready; nothing above changes.
