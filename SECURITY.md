# Reporting a security issue

If a checksum differs, leave the file unopened. Record the time, file name, size, actual SHA-256 and page address. Compare with a trusted build or previously saved checksum if available.

Use **Security → Report a vulnerability** in the GitHub repository when private reporting is enabled. If unavailable, open an issue asking the maintainer for a private contact channel. Keep reproduction details private until a fix is ready. Never send account credentials, tokens or unredacted logs.

## What the site protects

- The page serves its own artwork, font and code. The content security policy permits only the exact embedded script and stylesheet and blocks network requests from scripts. Download links navigate to Dropbox. The browser hashes files locally.
- Checksums detect changed bytes relative to the reviewed manifest. Someone controlling both the site and manifest could replace both. Keep an independent record of build digests and sign Windows releases with Authenticode before wider distribution.
- The weekly check reports failures in GitHub Actions. It does not disable a link on the live site. If a file changes unexpectedly, revoke its Dropbox share immediately, investigate, and restore a trusted copy. Never accept a new hash just to clear an alert.
- Keep GitHub, Dropbox and domain accounts protected with passkeys or two-factor authentication. Restrict workflow changes and production deployments to trusted reviewers. Review dependency updates before merging.
- GitHub Pages ignores custom header files. The HTML policy remains active there. Frame protection, HSTS and other response headers require host support. See DEPLOY.md.
