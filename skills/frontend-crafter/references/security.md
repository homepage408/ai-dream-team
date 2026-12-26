# Frontend security

The frontend cannot keep secrets or decide permissions. Its job: do not be the way in, do not leak data, and limit the damage when there is a hole.

## XSS
- Rely on the framework's built-in escaping. Find and question every `dangerouslySetInnerHTML`, `v-html`, `{@html}`, `innerHTML`, `document.write`, `eval`.
- HTML from users or a CMS: sanitize with DOMPurify or an equivalent, right before rendering. Do not write your own regex filter.
- URLs from users: allow only `https:`, `http:`, `mailto:`. `javascript:` in `href` is still dangerous in React.
- Data embedded in a `<script>` during SSR must be serialized safely; `JSON.stringify` alone does not escape `</script>`.
- Treat AI output and markdown the same as user input, including images that can leak data through their URL.

## Sessions and tokens
- First choice: HttpOnly cookies set by the server, or the BFF (backend for frontend) pattern that holds the tokens.
- localStorage can be read by any script on the page, including a compromised dependency.
- If a token must live in the client, keep it in memory and short-lived.
- CSRF: SameSite plus a CSRF token or an Origin check on the server for requests that change data.
- Logout clears the server session and cached data, and notifies other tabs.
- Mobile: Keychain or Keystore, not AsyncStorage or plain SharedPreferences. Secrets inside an APK can be extracted.

## Headers (set on the server or edge)
```
Content-Security-Policy: default-src 'self'; script-src 'nonce-{random}' 'strict-dynamic'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=()
```
This is a starting point. Adjust the image, font, and API sources, run `Content-Security-Policy-Report-Only` first, then enforce. The nonce is new for every response, so be careful with cached pages. `includeSubDomains` only when every subdomain already uses HTTPS. Consider Trusted Types.

## Server components, server actions, SSR
- A server action is a public endpoint. Check login, ownership, and input inside it, even if the button is only shown to admins.
- Middleware alone is not a sufficient guard; check again close to the data.
- Send only the fields that are used to client components; all props are visible in the payload.
- Do not cache pages containing personal data in a shared cache.
- Patch the framework promptly. CVE-2025-55182 (React Server Components) allowed code execution on the server.

## Third parties and dependencies
- Every analytics, chat, and ad script has full access to the page. Reduce them, and do not load them on login or payment pages.
- Static CDN files use Subresource Integrity.
- Lockfile, a delay for new versions (npm's `min-release-age` in days, pnpm's `minimumReleaseAge` in minutes), install scripts disabled except where needed.
- iframes use `sandbox`. `postMessage`: check `origin` when receiving, specify the target when sending.

## Data leaks
- Personal data and tokens do not go in URLs, console logs, analytics, or error trackers. Enable masking in session recording tools.
- Do not publish production source maps if they contain code you do not want exposed.
- Show sensitive data masked; mask it on the server so the original value is never sent.
- Post-login redirects (`?next=`) accept only internal paths; reject `//other-site`.

## Quick checks
1. Search for keys and secrets in the build output, not only in the source.
2. Paste `<img src=x onerror=alert(1)>` into every text field of your own app and see whether it runs.
3. Open the Network tab: do responses carry fields that are not displayed?
4. Call the API directly without the UI: does the server still refuse?
