# Testing by platform and technology

Read the parts that match the application. They complement the business scenarios and do not replace them. Use tools already available; ask before installing new ones.

## Know what you are testing

From the code and the running application, note: platform, version or commit, framework, rendering method (server, client, static), database, queues, third-party services, and AI features. Each answer adds to the test list below.

## Tools

| Target | Tool | Evidence |
|---|---|---|
| Web | The available browser tool, Playwright | Screenshot, console, Network tab |
| REST/GraphQL API | `curl`, Bruno, Postman | Request and response |
| gRPC | `grpcurl` | Response and status |
| Android | Emulator, `adb`, Maestro | Screenshot, `adb logcat` |
| iOS | Simulator, `xcrun simctl`, Maestro | Screenshot, device log |
| Accessibility | axe, Lighthouse, screen reader | Failing rule and its element |
| Database | Read-only client | Rows before and after |

Automated tools find part of the problems. Accessibility and feel still need to be tried yourself.

## Web

- **All**: Chrome, Firefox, and Safari or WebKit; widths 360, 768, 1440; 200% zoom; keyboard only; slow network; clean console.
- **SPA**: open deep links directly, refresh, back button, session expiring mid-use, a new version released while an old tab is open (missing chunks).
- **SSR and cache**: log in as A then B, and make sure B's page contains none of A's data. Check for hydration errors and stale data after changes.
- **Server actions and RPC**: replay the request as another role and without a session.
- **Livewire, HTMX, LiveView**: change values sent by the client, drop the connection and reconnect.
- **PWA**: go offline while filling in a form, reconnect, service worker updates.
- **WordPress and CMS**: editor and contributor roles, draft previews without login, plugin versions.

## Mobile

- Clean install, and **upgrading from an old version** with existing data.
- Permission denied, permanently denied, then changed in Settings.
- App sent to the background, killed by the system, incoming call, rotation, locked screen. On Android try "Don't keep activities".
- Airplane mode in the middle of sending, Wi-Fi switching to cellular, full storage, battery saver.
- Deep links while logged out and to someone else's object. Notifications with the app open, in the background, and closed.
- Largest system text, dark mode, small screens and tablets, keyboard covering buttons, back gesture.
- The lowest supported OS version and the latest. Test the **release build**, not only debug.
- Device clock changed: do promos, tokens, and schedules still follow the server?

## API

- Every endpoint: no token, another role's token, someone else's object, extra fields, wrong types, empty body, very large body.
- Pagination: last page, data changing midway, negative or huge `limit`.
- **GraphQL**: deeply nested queries, many aliases, sensitive fields through relations, per-field authorization.
- **Webhooks**: wrong signature, old timestamp, duplicate events, reversed order.
- **Old clients**: does the previous app version still work with the new API?

## Realtime

Disconnect and reconnect: are messages lost or duplicated? Two devices on the same account. Permission revoked while still connected. Subscribing to someone else's channel. Message order and unread counts.

## Background jobs and integrations

Stop a worker in the middle of a job and start it again: duplicated or lost? A third party that is slow, answers 500, or answers success with odd content. A schedule that runs twice or is missed. Who sees failed messages?

## Data migration

Row counts and money totals before and after, special characters, empty values, dates, orphaned relations, and whether it can be repeated without duplicating. Test on a masked copy.

## AI features

- Answers vary: run important cases several times and record the pass rate instead of looking once.
- Out-of-scope questions, data that does not exist, mixed languages, very long input. Does it admit it does not know, or make things up?
- Instructions embedded in documents, product names, or web pages: are they obeyed?
- Ask for another user's data and the system instructions. Ask for actions beyond the test account's permissions.
- Do high-impact actions ask for approval? The provider is slow or down: what does the user see? Is there a usage limit?

## Desktop

Install, update, and uninstall. No admin rights, paths with spaces and non-Latin characters, two instances, 150% display scale, multiple monitors, sleep then wake, locked or read-only files.

## IoT and devices

Power loss while writing or updating, a long network outage followed by delayed data, a wrong clock, sensors giving impossible values, devices transferred to a new owner. A receipt printer out of paper and a scanner that reads twice.

## Games

Saving and loading at odd moments, pausing mid-transition, duplicated economy or items, multiplayer with latency, a disconnected controller, low and high frame rates.

## Other platforms

Ask: what its life cycle is, who can send input, what is stored on the client, what happens when it disconnects, and how it is updated. The answers become the test list.
