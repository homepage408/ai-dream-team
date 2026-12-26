# Technology landscape by field

Complements `stack-guide.md` for needs beyond the ordinary web. These are starting points for comparison, not a ranking. Checked December 2026; versions, prices, licenses, and support status must be rechecked.

## How to compare carefully

1. Write down the **disqualifying** requirements first: platform, regulation, data location, offline use, budget, team skills.
2. Keep 2-3 candidates, including what the user already has.
3. Check the official source for each candidate:
   - Latest release and end-of-support schedule (`endoflife.date` helps).
   - License and changes to it, especially for commercial use.
   - Price at the user's estimated usage, including egress and per-seat costs.
   - Hard limits: size, quota, region, features only in expensive plans.
   - Recent vulnerabilities and how fast they were fixed.
   - The way out: how data is exported if they move.
4. For decisions that are hard to reverse, suggest a 1-3 day experiment on the riskiest part.
5. State the date checked, and separate what was checked from what was remembered.

## Mobile and desktop

| Need | Starting point | Watch out for |
|---|---|---|
| One team for iOS and Android | Flutter, or React Native with Expo if the team knows React | Unmaintained native plugins |
| Shared logic, native UI | Kotlin Multiplatform | Needs skills in two platforms |
| Deep OS features, widgets, watches | Swift/SwiftUI, Kotlin/Compose | Two codebases |
| An app from an existing site | PWA, then Capacitor if app stores are needed | PWA limits on iOS, store rules for web wrappers |
| Cross-OS desktop | Tauri (light) or Electron (mature ecosystem) | Tauri's webview differs per OS; Electron is heavy |
| Internal Windows desktop | .NET (WPF, WinUI) | Tied to Windows |

## Web and content

| Need | Starting point | Watch out for |
|---|---|---|
| Content site | Astro, or WordPress if editors are non-technical | WordPress plugin updates |
| Ordinary online store | Shopify, WooCommerce, or a marketplace in the target market | Transaction fees, local payment support |
| Internal tools | Retool, Appsmith, Filament, Django Admin | Permissions and per-seat cost |
| Light interaction on top of a server | HTMX, Livewire, Hotwire, LiveView | Offline or very rich interaction |
| Quick prototype | Supabase, Firebase, Convex | Data access rules and vendor lock-in |

## Realtime, integration, automation

- **One-way updates** (status, notifications): SSE. **Two-way** (chat, collaboration): WebSocket or a managed service. **Voice and video calls**: WebRTC through a provider; building your own is expensive.
- **Document collaboration**: CRDTs (Yjs, Automerge).
- **Long multi-step flows**: Temporal, Inngest, or a state machine in the database.
- **Connecting SaaS**: n8n, Make, Zapier before writing code. Store secrets properly and monitor failures.
- **Messaging apps (WhatsApp, Telegram, LINE, and others)**: use the official API or its partners. Unofficial libraries risk getting the account blocked.
- **Payments**: start from the methods customers use in the target country (cards, bank transfer, digital wallets, QR), then compare gateways on fees, payout time, currencies, and business entity requirements.

## Data and analytics

- Start with a PostgreSQL read replica and a BI tool (Metabase, Superset, Looker Studio).
- DuckDB for analyzing files on one machine. ClickHouse or BigQuery when aggregation gets heavy; watch the cost per query.
- dbt for testable transformations. Airflow or Dagster once cron schedules are no longer enough.
- Time series and sensors: TimescaleDB or PostgreSQL partitioning first. Graphs: Neo4j only when multi-level relationships are the core of the product.

## AI in products

Choose the simplest option that passes evaluation:
1. Rules or ordinary search.
2. A model through an API with a prompt and structured output.
3. RAG when the answers are in your own documents; improve retrieval before changing models. pgvector is enough for many cases.
4. Tool calling or agents when the steps cannot be determined in advance. MCP to connect tools to many clients.
5. Fine-tuning for style or narrow tasks, not for adding knowledge that changes often.
6. Your own model when data may not leave or the volume justifies the GPU cost.

Model names, prices, and context limits change very quickly; always check the official page. Prepare 30-100 real examples for evaluation before choosing. Ask about the provider's data retention policy.

For tabular data (prediction, scoring, anomaly detection), classic models such as gradient boosting are often cheaper and easier to explain than an LLM.

## Infrastructure

| Stage | Starting point |
|---|---|
| Just starting | A managed platform, or one VPS with Docker Compose and a managed database |
| Fluctuating load, rarely used | Serverless or containers that scale to zero |
| Many services and a platform team | Managed Kubernetes |
| Global users, light logic | Edge (Cloudflare Workers and similar) |

- CI/CD: follow where the repo lives. Infrastructure as code (Terraform, OpenTofu, Pulumi) once there is more than one environment.
- Identity: Keycloak if it must be self-hosted; Auth0, Clerk, Cognito, or the framework's own depending on cost per user.
- Minimum monitoring: error tracker, uptime, centralized logs, cost alerts.

## Specialized fields

- **IoT**: ESP32 and MQTT to start. Plan per-device identity, signed OTA updates, and offline behavior.
- **Games**: Godot (light, open), Unity (mobile, large ecosystem), Unreal (heavy graphics). Check license terms. The server decides outcomes in multiplayer.
- **Maps**: PostGIS for data; compare prices of Google Maps, Mapbox, and OpenStreetMap-based services.
- **Blockchain**: ask which parties do not trust each other. If there is a single operator, a database with an audit trail is enough. Smart contracts need an independent audit.
- **Legacy systems** (COBOL, VB6, Delphi, .NET Framework, old PHP): wrap with an API and replace gradually (strangler fig). Write behavior tests before changing anything.
- **ERP and regulated fields**: evaluate Odoo, ERPNext, or a specialized product before building your own accounting, payroll, or medical records.

## Technology not listed here

Read its official documentation, support schedule, and open issues, then judge it by the criteria above. Say so if you do not have enough basis to recommend it.
