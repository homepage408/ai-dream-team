# Permission and logic holes

Only for the user's own application, locally or on staging, with test accounts. Prepare at least: two regular users (A and B), one admin, and two tenants if the application is multi-tenant.

## Permissions
Make a table of roles by actions, then try them directly against the API, not only through buttons.

| Try | What should happen |
|---|---|
| A opens B's object by changing the ID | 404 or 403, no data |
| A changes or deletes B's object | Rejected, data unchanged |
| A regular user calls an admin endpoint | 403 |
| No token, expired token, token after logout | 401 |
| Tenant 1 accesses tenant 2's data, including through search and export | Rejected |
| Sending extra fields `role`, `is_admin`, `user_id`, `status` | Ignored or rejected |
| Opening the URL of B's file without login | Rejected |

Also check the content of successful responses: do they carry fields that are not displayed, such as password hashes, other people's emails, or internal notes?

## Manipulating values
- Change the price, total, shipping, or discount in the request. The server must recalculate.
- Negative or fractional quantities. A different currency.
- Product A's ID with product B's price.

## Skipping steps
- Call "confirm" without "pay". Open the success page directly.
- Repeat a step that should happen only once.
- Move the status backwards: completed to pending.
- Cancel after shipping.

## Races
Send the same request concurrently: use a coupon, withdraw a balance, claim a reward, take the last item in stock, approve a submission. Use `scripts/race_check.py`, then **check the data**, not only the response codes.

## Rate limits
Repeated failed logins, OTP requests, OTP guesses, contact forms, heavy searches. A small number is enough to see whether a limit exists; this is not a load test.

## Input
- Simple XSS markers such as `<b>test</b>` and then `<img src=x onerror=alert(1)>` in every field, and look at every place they appear: admin panel, email, PDF.
- A single quote in search: does a database error appear?
- Uploads: files that are too large, changed extensions, strange names, SVG.

## Information leaks
Detailed error messages, different messages for registered and unregistered emails, open debug endpoints or API documentation, secrets in the JavaScript bundle, personal data in URLs.

## Abuse that is technically valid
Think of people who follow every rule yet hurt the business: many accounts for bonuses, holding stock without paying, ordering and cancelling endlessly, referring themselves, employees giving discounts to friends. Ask the user whether the risk is accepted or should be prevented.

These checks do not replace a professional penetration test. For systems with money or sensitive data, recommend one in the report.
