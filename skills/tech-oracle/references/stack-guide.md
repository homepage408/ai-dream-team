# Stack selection guide

This is a starting point, not a rule. Team skills and systems already running matter more. Check current versions and support status at the official source before recommending a specific version.

## Form of the application

| Need | Starting point | Consider something else when |
|---|---|---|
| Content site, company profile | Static site (Astro) or CMS | A non-technical team edits often: managed CMS |
| Dashboard and internal admin | A fullstack framework the team knows | Simple needs: low-code |
| Web app with SEO | SSR framework (Next.js, Nuxt, SvelteKit) | Little interaction: plain server rendering |
| Point of sale or field app | Offline-first PWA | Special devices, Bluetooth, or background work: native or Flutter/React Native |
| Consumer mobile app | Flutter or React Native | Heavy graphics or deep OS features: Swift and Kotlin |

## Backend

| Choice | Strong at | Watch out for |
|---|---|---|
| Laravel (PHP) | Fast delivery, CRUD, queues, complete ecosystem | Massive realtime connections |
| NestJS, Hono, Fastify (TypeScript) | One language with the frontend, realtime | CPU-heavy work, npm dependency risk |
| Go | Concurrency, network services, simple deployment | Large CRUD takes more code |
| Spring Boot (Java/Kotlin), .NET | Enterprise, complex transactions, long life | Small teams chasing early speed |
| Django, FastAPI (Python) | Data, AI, Django's built-in admin | Very high throughput |
| Ruby on Rails | Fast product delivery with a small team | Talent availability varies by region |
| Elixir/Phoenix | Realtime and many connections | Scarce talent |
| Rust (Axum, Actix) | Tight performance and memory | Slower early development |
| Supabase, Firebase | Prototypes and apps without their own backend | Data access rules must be right, vendor lock-in |

## Data
- **PostgreSQL** by default: transactions, JSON, basic text search, geospatial, and vectors through extensions.
- **Redis/Valkey** for cache, rate limits, light queues. Never the only home for important data.
- **Document databases** when the data really varies in shape and is rarely joined, not because the schema has not been thought through.
- **A separate search engine** once built-in search has proven insufficient.
- **Brokers (Kafka, RabbitMQ)** when there are several independent consumers or large volume. For ordinary background work, a database-backed queue is enough.

## Hosting
- Start with a managed platform or a VPS with containers. Kubernetes pays off only with many services and people to look after it.
- Check data location, backups with restore tests, and automatic cost limits.

## AI features in a product
- First decide how a result is judged right or wrong.
- Treat model output as untrusted input. High-impact actions (money, deletion, sending) need rules in code and human approval.
- Calculate cost per user, not per call.

## Signs of over-engineering
Microservices for a team under about 10 people, Kafka for hundreds of messages per day, many kinds of database in the first version, or a design for millions of users before there are a hundred.
