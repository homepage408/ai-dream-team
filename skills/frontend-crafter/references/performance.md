# Frontend performance

Read this when a page is slow, before optimizing anything, or when reviewing data loading. Work from the top: the first two sections usually matter far more than the rest.

## 0. Measure
- Use a production build, a throttled phone profile, and the same page each time. Record the number before and after.
- Field data (real users) decides whether there is a problem; lab tools help find the cause.
- Match the metric to the cause: LCP is server time, late discovery, or a heavy main image; INP is long tasks and large renders; CLS is missing dimensions, late fonts, and injected content.
- If a change does not improve the number, undo it.

## 1. Requests waiting for each other
The most common cause of slow pages is one request that starts only after another finishes, although it does not need its result.

```ts
// WRONG: 3 independent requests, total time is the sum
const user = await getUser(id);
const orders = await getOrders(id);
const promos = await getPromos();

// RIGHT: total time is the slowest one
const [user, orders, promos] = await Promise.all([
  getUser(id), getOrders(id), getPromos(),
]);
```

- `Promise.all` fails when one fails. For optional parts use `Promise.allSettled` or a separate error boundary.
- Do cheap checks (validation, flags, session) before starting expensive work.
- Do not start protected requests before the permission check just to save time.
- Components that fetch, then render children that fetch, form a hidden chain. Fetch at the route level, or start the requests together.
- Stream or load slow, secondary parts separately so they do not hold up the main content.

## 2. JavaScript sent
- Look at a bundle report before removing anything.
- Load heavy, rarely used parts (editors, maps, charts) when they are needed, preferably starting on hover or focus.
- Import from the specific module when a package's index file drags everything in.
- Chat widgets, analytics, and tag managers load after the page is usable. Each one needs an owner and a reason.
- Do not ship libraries for what the browser does already: dates and numbers with `Intl`, dialogs, simple animation.

## 3. Server rendering
- Never keep request data in module-level variables; the module is shared between users.
- Pass only the fields the client uses. Everything passed is serialized into the page and readable by the visitor.
- Every server action and route handler checks login, permission, and input itself, even when the page that calls it is protected.
- Work the visitor does not wait for, such as logging and emails, runs after the response or in a queue.

## 4. Rendering
- Split state so typing in one field does not render the whole page. Keep state near where it is used.
- Virtualize lists of hundreds of rows, or paginate. `content-visibility: auto` helps long pages.
- Mark expensive updates as low priority (`startTransition`, `useDeferredValue` in React) so input stays responsive.
- Break up tasks longer than 50 ms or move them to a worker.
- Batch DOM reads before writes. Animate `transform` and `opacity` first; check anything else on a slow phone.
- Memoize after the profiler shows a need, not everywhere.

## 5. Images and fonts
- The main image is in the HTML, is not lazy-loaded, and has `fetchpriority="high"`. Images below the fold are lazy.
- Correct `sizes`, modern formats, width and height always set.
- Preload only the font files used above the fold. Subset them and keep the number of weights low.

## Finding a visual or behavior bug
1. Get steps that repeat it, with browser, width, and data.
2. Read the first console error and the failed request, not only the last message.
3. Decide which layer is wrong: response, state, rendered HTML, or CSS. Check them in that order and stop at the first wrong one.
4. For CSS, find the ancestor that constrains it: overflow, stacking context, fixed height, `min-width: auto`.
5. Change one thing at a time. Fix the cause, not with `!important`, a timeout, or a forced remount.
6. Add a test that fails without the fix. After three failed attempts, question the structure instead of guessing again.
