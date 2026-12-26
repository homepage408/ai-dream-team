# Frontend guide by technology

Read only the section that matches the project. It lists pitfalls that often slip through, not a tutorial. Checked December 2026; compare with the version in the lockfile.

Contents: 1. Identify the stack, 2. React, 3. Next.js, 4. Vue and Nuxt, 5. Svelte, 6. Angular, 7. Others on the web, 8. Styling, 9. Data and forms, 10. React Native, 11. Flutter, 12. Native iOS, 13. Native Android, 14. Desktop and extensions, 15. Technology not listed here

## 1. Identify the stack

1. Read `package.json`, the lockfile, `pubspec.yaml`, `Podfile`, `Package.swift`, or `build.gradle(.kts)`. Note the major versions of the framework, router, styling, state, and test tools.
2. Look at two finished components and one page. The patterns there outweigh personal taste.
3. Find the dev, build, lint, typecheck, and test scripts. Follow the package manager from the lockfile.
4. If old and new syntax are mixed, ask which direction to take. Do not migrate silently.

## 2. React

- `useEffect` is for synchronizing with external systems, not for computing values from props or handling clicks. Clean up subscriptions and timers.
- Keep effect dependencies complete; disabling the lint rule usually hides a stale-value bug.
- `key` from a stable ID, not the index, for lists whose order can change.
- State is not mutated. Use the function form (`setN(n => n + 1)`) when it depends on the previous value.
- Do not create components inside components; their state is lost on every render.
- `{count && <X/>}` displays `0`.
- React Compiler: when enabled, manual `useMemo` and `useCallback` are generally unnecessary. When not, measure with the Profiler first.
- React 19: `ref` can be a regular prop; `useActionState` and `useOptimistic` for forms. Do not use them in a React 18 project.
- Put error boundaries around parts that can fail; they do not catch errors in event handlers.

## 3. Next.js

- First determine App Router or Pages Router; their APIs differ and should not be mixed.
- Place `"use client"` as low as possible. Everything imported beneath it goes into the bundle. Mark secret modules with `server-only`.
- `params`, `searchParams`, `cookies()`, and `headers()` are async in recent versions; synchronous access was removed in version 16.
- Next.js 16 replaced `middleware.ts` with `proxy.ts`. Do not rely on it as the only login check.
- Caching behavior changes between major versions. Read the documentation for the installed version, state what is cached, and make sure personal data does not enter a shared cache.
- `redirect()` works by throwing; do not swallow it with `try/catch`.
- Hydration mismatch: time, random numbers, `window`, and locale formatting. Fix the cause instead of adding `suppressHydrationWarning`.
- `next/image`: set `sizes` for responsive images; restrict `remotePatterns`. `NEXT_PUBLIC_` variables are baked in at build time.
- Test with a production build; caching and prerendering differ in dev mode.

## 4. Vue and Nuxt

- Destructuring `reactive()` breaks reactivity; use `toRefs`. Destructured props are reactive only since Vue 3.5.
- `computed` for derived values, without side effects. `watch` for effects. Do not put `v-if` and `v-for` on the same element.
- Use the Composition API or Options API to match the project. Vue 2 is out of support; do not use Vue 3 syntax there.
- Pinia: `storeToRefs` when destructuring.
- Nuxt: `useFetch` or `useAsyncData` for initial data; a direct `$fetch` in setup runs twice. Global module state on the server leaks between users; use `useState`. Secrets go in `runtimeConfig`, not `runtimeConfig.public`.

## 5. Svelte

- Svelte 5 uses runes (`$state`, `$derived`, `$effect`, `$props`); Svelte 4 uses `export let` and `$:`. Follow what the project uses.
- `$derived` for derived values, not `$effect`.
- SvelteKit: `+page.server.ts` for secrets and the database; `+page.ts` also runs in the browser. Layout loads are not always rerun on navigation, so check auth in every load and action. Global stores on the server are shared between users.

## 6. Angular

- Check the version: standalone components, signals, `@if`/`@for` control flow, and zoneless arrived gradually. Since Angular 21 new projects do not use zone.js; since 22 OnPush is the default. Mutating a plain object does not trigger a view update there; use signals.
- End subscriptions with `takeUntilDestroyed` or the `async` pipe. `switchMap` for search, `exhaustMap` for submit buttons, `concatMap` for sequential work.
- `@for` requires `track` with a stable ID.
- `bypassSecurityTrust*` needs a written reason. Route guards are for user experience, not security.
- Upgrade through `ng update`, one major at a time.

## 7. Others on the web

- **Astro**: ship JavaScript only for islands that need it; choose `client:visible` or `client:idle` before `client:load`.
- **SolidJS**: components run once; destructuring props breaks reactivity. Use `<Show>` and `<For>`.
- **Qwik**: everything crossing a `$` boundary must be serializable.
- **React Router/Remix and TanStack Start**: fetch data in loaders and change it through actions; loaders run in parallel and each needs its own auth check.
- **HTMX**: responses are escaped HTML fragments; CSRF protection is still needed; manage focus after a swap.
- **Blade, Livewire, Inertia**: Inertia props are fully visible in the page. Livewire needs `wire:key` on lists and a debounce on inputs.
- **Alpine.js**: for small interactions. **Stimulus/Turbo**: clean up on `disconnect`.
- **jQuery and legacy sites**: use `.text()`, not `.html()`, for user data. Improve gradually; do not bring in a framework for one button.
- **Web Components**: styles are isolated in the shadow DOM; make sure labels and forms stay connected.
- **WordPress, Shopify, Webflow**: follow their template and block systems. Shopify Liquid needs `escape` for free-form data.
- **HTML email**: tables and inline CSS, test in Outlook and Gmail. Modern CSS cannot be relied on.
- **Canvas, WebGL, Three.js**: dispose of geometry and textures, cap the pixel ratio, provide a text alternative.
- **Charts (Chart.js, ECharts, D3)**: provide a text summary or table, and destroy the instance when the component unmounts.

## 8. Styling

- **Tailwind**: v4 is configured in CSS through `@theme`, v3 through `tailwind.config.js`. Dynamic class names such as `bg-${color}-500` are not detected; use a map of complete classes. Prefer tokens over arbitrary values.
- **shadcn/ui**: the code belongs to the project; check the local version before adding more. Its primitives may be Radix or something else.
- **MUI, Ant Design, Chakra, Vuetify, PrimeNG, Bootstrap**: change things through the theme, not by overriding internal classes or using `!important`.
- **Runtime CSS-in-JS**: not suited to server components; check its support.
- **CSS Modules, Sass, BEM**: follow the existing naming. Avoid deepening specificity.
- New CSS features (`:has()`, container queries, `@layer`, anchor positioning, view transitions): check support in the target browsers and provide a fallback.

## 9. Data and forms

- **TanStack Query/SWR**: the key contains every parameter, including the user or tenant. Invalidate after mutations, clear on logout. Optimistic updates come with a rollback.
- **Redux Toolkit, Zustand, Jotai, MobX**: only for client state. A Zustand selector that creates a new object triggers endless renders; use `useShallow`.
- **React Hook Form, VeeValidate, Formik**: one validation schema, server errors mapped to fields.
- **GraphQL (Apollo, urql, Relay)**: objects need an `id` for a correct cache; handle `errors` even when the status is 200.
- **WebSocket/SSE**: reconnect with backoff and jitter, refetch missed data, clean up when the component unmounts.
- `fetch` does not reject on 4xx or 5xx; check `res.ok`. Set a time limit with `AbortSignal`.
- Dates: `new Date("2026-01-31")` is read as UTC and can shift by a day. Format money with `Intl.NumberFormat(locale, { style: "currency", currency })`; locale and currency are separate things, and the number of decimals differs per currency.

## 10. React Native

- The New Architecture is mandatory since RN 0.82 and Expo SDK 55. Check native library compatibility before adding or upgrading.
- Expo: install packages with `npx expo install` so versions match; run `npx expo-doctor`. Expo Go does not include custom native modules; use a development build. With prebuild, make changes through config plugins, not the `ios/` and `android/` folders.
- Long lists: FlatList or FlashList, not `ScrollView` with `map`. Run animations on the UI thread through Reanimated.
- Text must be inside `<Text>`. Shadows, fonts, and keyboards differ between platforms. Handle the Android back button and the safe area.
- Tokens in SecureStore or Keychain. Anyone can read `EXPO_PUBLIC_` variables. OTA updates cannot carry native changes.

## 11. Flutter

- Split widgets into classes, not helper functions, to limit rebuilds. Use `const`.
- Do not create Futures inside `build`. Check `mounted` or `context.mounted` after `await`. `dispose` every controller.
- `ListView.builder` for long lists. Understand the cause of "RenderFlex overflowed" and "unbounded height"; do not cover it up with a fixed height.
- Follow the project's state management (Riverpod, Bloc, Provider, GetX). Do not add a second one.
- `--dart-define` values and assets can still be extracted; they are no place for secrets. Tokens go in `flutter_secure_storage`.
- Check with `flutter analyze` and `flutter test`; measure performance in profile mode on a real device. Support `TextScaler` and `Semantics`.

## 12. Native iOS

- SwiftUI: `@State` for what the view owns, `@Observable` or `@StateObject` for owned models, depending on the iOS target. Stable IDs in `ForEach`. Async work in `.task` so it cancels automatically.
- Swift Concurrency: UI on the `@MainActor`; enable strict concurrency checking gradually. `[weak self]` in stored closures.
- Keychain for tokens, Dynamic Type, VoiceOver. Provide `#available` checks for new APIs, including the Liquid Glass look in iOS 26.
- Prepare permission descriptions and the privacy manifest. Check the App Store Connect minimum SDK on Apple's site before release.

## 13. Native Android

- Compose: hoist state to the caller, `remember` for what survives recomposition, `rememberSaveable` for rotation. `key` in `LazyColumn`. Collect Flows with `collectAsStateWithLifecycle`.
- Survive process death: `SavedStateHandle` and local storage. Guaranteed work goes through WorkManager.
- Edge-to-edge: handle `WindowInsets`; it cannot be disabled on the latest target SDK.
- Google Play requires target API 36 for new apps and updates since August 31, 2026. This limit rises every year; check again.
- `exported` components and deep links validate their input. Keys through Keystore. Test the release build because R8 can strip classes used by reflection.
- **Kotlin Multiplatform**: shared logic in `commonMain`; test on every platform.

## 14. Desktop and extensions

- **Electron**: `contextIsolation` and `sandbox` on, `nodeIntegration` off, preload exposes narrow functions. Validate the sender and content of IPC, restrict navigation and `shell.openExternal`. Sign the app and its updates.
- **Tauri**: capabilities as narrow as possible; Rust commands validate input and paths. The webview differs per OS, so test on all of them.
- **WPF, WinUI, MAUI, Avalonia, Qt**: do not block the UI thread, use data binding, test at 150% display scale, detach event handlers.
- **Browser extensions**: Manifest V3, the service worker can die at any time so keep state in `storage`, request the narrowest permissions, treat messages from pages as untrusted.
- **PWA**: a cache strategy per data type, do not casually cache private responses, provide a service worker update flow, test on iOS because support differs.
- **Smart TV, kiosk**: remote navigation, very clear focus, limited memory.

## 15. Technology not listed here

Do not guess from a similar framework. Look in the official documentation for the installed version, then answer:
1. What triggers a re-render, and what breaks reactivity?
2. Which code runs on the server, the client, or both?
3. What is escaped automatically, and what are the dangerous escape hatches?
4. How are subscriptions, timers, and requests cleaned up?
5. Which environment variables end up in the bundle?
6. How are accessibility, tests, and production builds run?

State which parts you could not confirm.
