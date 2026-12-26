# Stack audit before planning

A plan that guesses the project's versions or patterns wrong collapses in the first stage. Do the relevant parts, then write the results under Project state in the plan.

## 1. Read from files, do not guess

| Look for | Where |
|---|---|
| Language, framework, versions | `package.json`, `composer.json`, `pyproject.toml`, `go.mod`, `pom.xml`, `build.gradle(.kts)`, `*.csproj`, `Gemfile`, `Cargo.toml`, `mix.exs`, `pubspec.yaml`, `Package.swift` |
| Versions actually installed | Lockfile |
| Runtime version | `.nvmrc`, `.tool-versions`, `mise.toml`, `global.json`, `Dockerfile` |
| Test, lint, build commands | Manifest scripts, `Makefile`, `justfile`, CI configuration |
| Monorepo structure | `pnpm-workspace.yaml`, `turbo.json`, `nx.json`, `go.work`, `melos.yaml` |
| Database and migrations | Migrations folder, ORM configuration, `docker-compose.yml` |
| Deploy target | CI, `vercel.json`, `wrangler.toml`, `fly.toml`, Kubernetes manifests, Terraform |
| Team rules | `README`, `CONTRIBUTING`, `CLAUDE.md`, `AGENTS.md`, `.editorconfig` |

Read variable names from `.env.example`; do not open or copy the contents of `.env`.

## 2. Set a baseline

Run tests, lint, and build **before** changing anything, and record the results. Failures that already existed must not be confused with ones you caused. Look at `git status` and do not overwrite uncommitted changes.

## 3. Check version-dependent details

- Read the documentation for the installed version, not the latest.
- Record versions that are at or near end of support as a risk. Upgrading is a separate stage with its own approval.
- For every new package: make sure its name exists in the official registry, it is still maintained, its license fits, and it supports the project's framework version.

## 4. Often forgotten, by type of project

| Type | Put in the plan |
|---|---|
| Fullstack web | Migrations before new code, cache and CDN, old tabs at release, SEO and redirects |
| API with other clients | Backward compatibility, versioning, transition period |
| Mobile | Store review time, old versions still in use, forced updates, permissions, target SDK, certificates |
| Desktop | Code signing, automatic updates, every OS |
| Frontend only | API contract and mock data, empty and error states |
| Payments | Sandbox, webhooks, reconciliation, refunds, merchant approval time |
| Realtime | Reconnection, ordering, more than one instance |
| Data and ETL | Repeatability, backfills, quality checks |
| AI features | Evaluation set first, cost limits, behavior when the model fails |
| Infrastructure | Test environment, reading the `plan`, how to go back, monthly cost |
| IoT | OTA updates, offline devices, returning to old firmware |
| Library or package | Public API, semver, supported runtime versions, changelog |
| Legacy system | Behavior tests first, gradual replacement, running side by side |

## 5. Unfamiliar technology

Schedule a small experiment in the first stage with a clear question and a time limit. Do not write later stages as if the answer were already certain.
