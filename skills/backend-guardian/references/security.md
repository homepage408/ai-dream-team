# Backend security

Based on: OWASP Top 10:2025, OWASP API Security Top 10 (2023), OWASP ASVS 5.0.0. Checked December 2026. If a search tool is available, check for newer editions.

Contents: 1. Risk map, 2. Authorization, 3. Authentication and sessions, 4. Input and files, 5. Secrets and cryptography, 6. Supply chain, 7. Exceptional conditions, 8. Logging and incident response, 9. AI features, 10. Depth level

## 1. OWASP Top 10:2025

| Code | Risk | Review question |
|---|---|---|
| A01 | Broken Access Control (including SSRF) | Can A read B's data by changing the ID? |
| A02 | Security Misconfiguration | Debug mode, CORS, buckets, admin panels, headers? |
| A03 | Software Supply Chain Failures | Where does third-party code come from and what can it run? |
| A04 | Cryptographic Failures | Which sensitive data is not encrypted yet? |
| A05 | Injection | Which input reaches SQL, shell, templates, HTML? |
| A06 | Insecure Design | Can the business flow itself be abused? |
| A07 | Authentication Failures | Does it withstand credential stuffing and session theft? |
| A08 | Software or Data Integrity Failures | Are webhooks, updates, and serialized data verified? |
| A09 | Security Logging and Alerting Failures | If it is breached tonight, who will know? |
| A10 | Mishandling of Exceptional Conditions | When the auth service is down, are requests denied or let through? |

## 2. Authorization
- Deny by default; allow explicitly. Keep policy in one place.
- Check three layers: function (may they call it?), object (is it theirs?), field (may they see or change this column?).
- Safe pattern: `WHERE id = $1 AND tenant_id = $session`. Return 404 for objects that belong to others.
- Multi-tenancy: the tenant comes from the session, not from the body or a client header. Row-Level Security is a second layer; make sure the application's database role does not own the tables and cannot bypass RLS.
- UUIDs make guessing harder but do not replace authorization.
- Check side paths too: exports, file downloads, websockets, background jobs, nested GraphQL, old endpoint versions.
- SSRF: for user-supplied URLs, use an allowlist of hosts, reject private and cloud metadata IPs after DNS resolution, and do not follow redirects automatically.

## 3. Authentication and sessions
- Prefer a mature provider or library. Offer passkeys (WebAuthn); require phishing-resistant MFA for admins.
- Passwords: Argon2id (starting point: 19 MiB memory, 2 iterations, parallelism 1, increase to suit the server). Favor length and reject breached passwords; do not force periodic changes or symbol rules.
- Web sessions: `HttpOnly; Secure; SameSite=Lax` or `Strict` cookies, with the `__Host-` prefix when possible. Rotate the session ID after login. Cookies need CSRF protection.
- API tokens: short-lived access tokens, rotated refresh tokens with reuse detection. Verify algorithm, issuer, audience, and expiry. There must be a way to revoke.
- OAuth/OIDC: authorization code with PKCE, exact redirect URI match, check state and nonce.
- Password reset: single-use random token, short-lived, stored hashed. Same response whether or not the email is registered. Revoke old sessions after a reset.
- Rate limit per account and per IP. Limit OTP attempts and sends; SMS also drains money.
- Require re-authentication to change email, bank account, or MFA.

## 4. Input and files
- Shell: avoid it; if unavoidable, pass arguments as an array.
- Do not deserialize formats that can execute objects from untrusted data.
- Uploads: size limit, inspect content and not just the extension, server-generated name, store outside the web root or in private object storage, serve through short-lived signed URLs from a separate domain. SVG and HTML can carry scripts.
- CORS: fixed list of origins. Do not reflect the Origin header together with credentials.
- Incoming webhooks: verify the signature over the raw body, check the timestamp, store the event ID so it is not processed twice.

## 5. Secrets and cryptography
- Keep secrets in a secret manager or injected environment variables, not in the repo. Enable secret scanning. A secret that ever entered git is considered leaked: rotate the key, do not just delete the commit.
- TLS on every path, including to the database. Encrypt disks and backups; use column-level encryption (AES-256-GCM, keys in a KMS) for highly sensitive data such as identity or bank account numbers. To search an encrypted column, store an HMAC as an index.
- Do not design your own cryptography. Compare tokens in constant time.
- For data that must stay secret for decades, ask providers about hybrid post-quantum TLS support.

## 6. Supply chain
Attacks on npm packages happened repeatedly during 2025-2026, often through scripts that run at install time.
- Commit the lockfile; CI uses `npm ci` or its equivalent.
- Delay new versions: `min-release-age` in npm (in days) or `minimumReleaseAge` in pnpm (in minutes). Make exceptions for urgent security patches.
- Disable install scripts by default and allow only the packages that need them.
- Before adding a package: is it really needed? Is the name right? Is it still maintained?
- CI: tokens as narrow as possible, pin GitHub Actions to a commit SHA, do not expose secrets to code from forks, separate the job that installs dependencies from the job that holds release rights, use short-lived OIDC credentials. Provenance proves where a build came from, not that its content is safe.
- Patch frameworks quickly. CVE-2025-55182 in React Server Components allowed code execution without login.

## 7. Exceptional conditions
- Fail closed: an error while checking permissions means denied.
- Do not swallow exceptions. Roll back the whole transaction; do not leave it half done.
- Define behavior for third-party timeouts: mark the status "unknown", then reconcile, rather than assuming failure.
- Bound resources: connections, memory, result size, GraphQL query depth.

## 8. Logging and incident response
- Log failed logins, permission changes, bulk data access, money transactions, and admin actions: who, what, when, from where.
- Store logs separately so an attacker cannot delete them. Set up alerts that reach a human.
- Prepare before you need them: how to revoke all sessions, rotate keys, and restore a backup that has been tested.

## 9. AI features
- Prompt injection: text from users, documents, or the web can contain instructions. Instructions in the system prompt are not a security boundary; access control in code is.
- Tools used by the model run with the user's permissions, not an admin's.
- Validate model output before it reaches SQL, HTML, or a shell.
- Limit cost and number of calls per user. Do not send personal data that is not needed.

## 10. Depth level (ASVS 5.0.0)
- **L1**: the floor for every application.
- **L2**: applications that store personal data or transactions. Use this as the default.
- **L3**: finance, health, critical infrastructure.

For high-risk systems, recommend a penetration test by an independent party. An AI review does not replace it.
