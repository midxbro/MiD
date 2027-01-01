# Publish MiD Client

## GitHub Pages

1. Extract the **project ZIP**. Merge its contents into the root of `midxbro/MiD` on a review branch. Include the hidden `.github` directory, root PNGs and generated `site/`. Keep unrelated existing files. Review the diff before merging into `main`. Avoid uploading the archive itself.
2. In **Settings → Pages**, select **GitHub Actions**. Enforce HTTPS. Restrict the **github-pages** environment to main and enable deployment approvals where available. Protect main and review changes to workflows, release.json and tools.
3. In **Actions → MiD website → Run workflow**, choose **main**. Pushes and pull requests only test. Manual deployment rebuilds from source, checks for differences, verifies both downloads and uploads only the generated site.
4. Open https://midxbro.github.io/MiD/ after the deployment succeeds. Check the two downloads, theme switch, guide, licence and file checker on the live host. A GitHub release is a separate action.

## Local checks and releases

Use Python 3.10+, Node.js 20+ and modern curl. No package installation or API keys are needed.

```sh
python3 tools/build.py
python3 tools/check.py
python3 -m http.server 8080 --bind 127.0.0.1 --directory site
```

Open http://localhost:8080/ for Web Crypto. Use HTTPS in production. Stop the server before running the optional remote check.

```sh
python3 tools/build.py --check-downloads
```

The remote check reads roughly 220 MiB per run. It streams both files without executing them. **Verify Windows downloads** runs Mondays at 06:17 UTC and on demand. Enable Actions failure notifications. Dropbox traffic limits, outages and GitHub scheduling limits still apply.

For a replacement build, obtain sizes and SHA-256 values from trusted local outputs. Update release.json and README links and sizes. For version changes also update the template, guide, licence and build metadata. Rebuild, test and review generated files before committing. Keep binaries, client source, private keys and credentials outside this repo.

## Hosting with additional response headers

For Cloudflare Pages direct upload, deploy the extracted **website ZIP** with index.html and _headers at its root. For a Git-connected build use `python3 tools/build.py` and output directory `site`. Set the canonical URL, social image URL and sitemap in src/index.template and tools/build.py to the actual production domain before rebuilding. Update README links too.

Check the production response with `curl -I https://midxbro.github.io/MiD/` using your actual hostname. On a host supporting _headers, verify the CSP includes frame-ancestors, check nosniff and HSTS, and disable automatic script injection or HTML rewriting. GitHub Pages does not apply _headers. Do not set long-lived HSTS on a domain that cannot maintain HTTPS.

Space Grotesk is distributed with its SIL Open Font License in site/SpaceGrotesk-OFL.txt.
