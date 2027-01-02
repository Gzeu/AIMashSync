# CI audit — AIMashSync

Last detected failure: deploy: Error: > Couldn't find any `pages` or `app` directory. Please create one under the project root · docker: #14 ERROR: failed to calculate checksum of ref gs48bw6kt2k8ku0tayb0ciket::qsx46uqugljiaa9qp1u9izojh: "/postcss.config.js": not found

## Verification checklist
- `permissions: contents: read` in workflow
- `cache:` only when a lockfile is committed (npm / pnpm / yarn / pip / Cargo.lock)
- Build and test commands match the detected stack (Python)
- No secrets in env; no dependency upgrade before CI is green

## Local reproduction
```
python -m venv .venv
```
