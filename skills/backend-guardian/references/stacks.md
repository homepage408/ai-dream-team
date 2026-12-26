# Backend guide by technology

Read only the section that matches the project. It lists pitfalls that often slip past review, not a tutorial. Checked December 2026; behavior depends on the version, so compare with the lockfile.

Contents: 1. Identify the stack, 2. Node.js and TypeScript, 3. PHP, 4. Python, 5. Go, 6. Java and Kotlin, 7. .NET, 8. Ruby, 9. Rust, 10. Elixir, 11. Databases, 12. BaaS, 13. GraphQL, gRPC, realtime, 14. Serverless, containers, cloud, 15. Technology not listed here

## 1. Identify the stack

| File | Ecosystem | Common checks |
|---|---|---|
| `package.json` and lockfile | Node, Bun | scripts in `package.json`; `tsc --noEmit`; the package manager's built-in audit |
| `deno.json` | Deno | `deno check`, `deno lint`, `deno test` |
| `composer.json` | PHP | `php artisan test` or `vendor/bin/phpunit`, Pint, PHPStan/Larastan, `composer audit` |
| `pyproject.toml`, `requirements.txt` | Python | `pytest`, `ruff check`, `mypy` or `pyright`, `pip-audit` |
| `go.mod` | Go | `go vet ./...`, `go test -race ./...`, `govulncheck ./...` |
| `pom.xml`, `build.gradle(.kts)` | JVM | `./mvnw verify` or `./gradlew check` |
| `*.csproj`, `*.sln` | .NET | `dotnet build`, `dotnet test`, `dotnet list package --vulnerable` |
| `Gemfile` | Ruby | `bin/rails test` or `rspec`, `rubocop`, `brakeman`, `bundle audit` |
| `Cargo.toml` | Rust | `cargo clippy`, `cargo test`, `cargo audit` |
| `mix.exs` | Elixir | `mix test`, `mix credo`, `mix sobelow` |

Prefer commands the project already uses (scripts, Makefile, CI). Do not install new tools without approval. The lockfile decides the package manager; do not mix npm, pnpm, yarn, and bun.

## 2. Node.js and TypeScript

**General**
- TypeScript types disappear at runtime. Still validate input with a schema (Zod, Valibot, class-validator, JSON Schema).
- A promise without `await` loses errors and lets the transaction finish first. Enable the `no-floating-promises` rule.
- `Promise.all` over thousands of items exhausts connections; limit the concurrency.
- CPU-heavy work blocks every request; move it to a worker or queue.
- Merging user-supplied objects can lead to prototype pollution. A complex regex on long input can hang the process.

**Express**: version 4 does not catch errors from async handlers; version 5 does. A wrong `trust proxy` lets clients fool per-IP rate limits. Webhooks need the raw body before the JSON parser.
**Fastify**: response schemas drop fields that are not listed; take advantage of it. Mind plugin encapsulation when attaching auth hooks.
**NestJS**: a global `ValidationPipe` with `whitelist` and `forbidNonWhitelisted`; without it DTO decorators reject nothing. A global guard with explicit exceptions is safer than attaching guards one by one. Request-scoped providers spread to their consumers.
**Hono and edge runtimes**: not every Node API and TCP driver is available; check the target runtime before choosing a library.
**Next.js, Nuxt, SvelteKit, Remix/React Router**: route handlers, server actions, and loaders are public endpoints; check the session and ownership inside them. In Next.js 16 `middleware.ts` was replaced by `proxy.ts`; neither is a sole guard.

**ORM**
- Prisma: `$queryRawUnsafe` is open to injection; `$queryRaw` with a template is safe. Create one `PrismaClient` instance per process. `findUnique` followed by `update` is not atomic; put the condition in `updateMany` and check `count`.
- Drizzle: `sql.raw()` does not escape. TypeORM: `synchronize: true` is forbidden in production. Sequelize: check `literal()`.
- Mongoose: `{ email: req.body.email }` can receive the object `{ "$ne": null }`; make sure it is a string.

## 3. PHP

**Laravel**
- Keep `$fillable` strict and use `$request->validated()`, not `$request->all()`. `$guarded = []` plus `all()` opens mass assignment.
- Authorize through Policies. Route model binding only looks up the ID and does not check the owner; use scoped bindings or query through the relation (`$user->orders()->findOrFail($id)`).
- `DB::raw`, `whereRaw`, and `orderByRaw` must use bindings. `{!! !!}` in Blade is not escaped.
- N+1: enable `Model::preventLazyLoading()` outside production, use `with()`.
- `env()` only in config files; after `config:cache` it returns null elsewhere.
- Jobs inside transactions: use `afterCommit`, otherwise the worker may read data that does not exist yet. `retry_after` must be longer than the job's `timeout`, otherwise the job runs twice.
- `APP_DEBUG=false` in production, `APP_KEY` not leaked, Telescope and Horizon behind a gate. `lockForUpdate()` only means something inside a transaction.
- Octane: do not keep request data in statics or singletons.
- Livewire: public properties can be changed by the client; use `#[Locked]` or check again. Filament: check the Policy of every resource and action.

**Symfony**: Voters for objects, forms or DTOs with the Validator, profiler off in production.
**CodeIgniter**: check that the CSRF filter is active and that queries use bindings.
**WordPress**: `current_user_can()` for permissions and nonces for CSRF; both are needed. `$wpdb->prepare()`, `sanitize_*` on the way in, `esc_*` on the way out. REST routes need a real `permission_callback`. Change things through a plugin or child theme, not core.
**Plain PHP**: PDO with prepared statements, `password_hash`, `session_regenerate_id(true)`, `declare(strict_types=1)`. Never `unserialize` user data.

## 4. Python

- **Django**: query from `request.user`, not `Model.objects.get(pk=...)`. ModelForms and serializers list fields one by one, not `__all__`. `select_related`/`prefetch_related` for N+1. `F()` and `select_for_update()` for stock and balances. `transaction.on_commit` to trigger Celery. Run `manage.py check --deploy`.
- **DRF**: set `DEFAULT_PERMISSION_CLASSES`; the default allows everyone. `get_object()` runs object permissions, manual queries do not.
- **FastAPI**: `response_model` prevents leaked fields. A blocking call inside `async def` stops every request; use `def` or an async library. Pydantic ignores unknown fields by default; use `extra="forbid"`. BackgroundTasks are lost if the process dies, so they are not a queue.
- **Flask**: no built-in CSRF protection. Debug mode opens a console that can run code.
- **SQLAlchemy**: one session per request, not shared between threads or tasks. Do not use f-strings in `text()`.
- **Celery**: assume a task can run twice; send IDs, not objects. Do not use the pickle serializer.
- Avoid `pickle`, `yaml.load` without SafeLoader, `eval`, and `subprocess` with `shell=True`. Use `Decimal` created from a string for money. Mutable default arguments (`def f(x=[])`) are shared between calls.

## 5. Go

- The default `http.Client` and `http.Server` have no timeouts; set them yourself. Pass `context` to queries and outbound calls.
- Always `defer resp.Body.Close()` and `rows.Close()`, then check `rows.Err()`.
- A goroutine must have a way to stop. Limit their number with `errgroup` and `SetLimit`. Plain maps are not safe for concurrent writes.
- `defer tx.Rollback()` right after `Begin`; use `tx`, not `db`, inside the transaction.
- An interface holding a nil pointer is not equal to nil. Wrap errors with `%w`.
- JSON: `DisallowUnknownFields` and `http.MaxBytesReader`. Missing fields become zero values; use pointers when you need to tell them apart.
- GORM: `Updates` with a struct skips zero values; `First(&x, input)` with string input can become an injection. Use `html/template`, not `text/template`, for HTML.
- Set `SetMaxOpenConns` and `SetConnMaxLifetime`.

## 6. Java and Kotlin

- **Spring**: `@Transactional`, `@Async`, and `@Cacheable` do not work when called from the same class. Checked exceptions do not roll back by default; set `rollbackFor`.
- Spring Security: rule order matters; end with `anyRequest().authenticated()` or `denyAll()`. `@PreAuthorize` must be enabled. Disabling CSRF is only correct when cookies are not used for authentication.
- Actuator: expose only `health`; `env` and `heapdump` leak secrets.
- JPA: do not return entities from controllers. Watch for N+1, `LazyInitializationException`, and `open-in-view`. `@Version` for optimistic locking. Pagination combined with a collection fetch join happens in memory.
- Create `BigDecimal` from a string and compare with `compareTo`. No `ObjectInputStream` for external data; disable external entities in XML parsers.
- Virtual threads do not add database connections; the pool is still the limit.
- **Kotlin/Ktor**: do not block in coroutines; use `Dispatchers.IO`. Do not swallow `CancellationException`. Platform types from Java can be null.
- **Quarkus and Micronaut**: reflection must be registered for native images; test the native binary, not only JVM mode.

## 7. .NET

- Use DTOs, not direct binding to EF entities. Authorize objects through `IAuthorizationService` or a query condition. Set a fallback policy that requires login.
- Middleware order: `UseAuthentication` before `UseAuthorization`.
- `DbContext` is scoped and not safe for concurrent use; do not inject it into a singleton. Avoid `.Result` and `.Wait()`. Pass `CancellationToken` along.
- EF Core: `FromSqlInterpolated` is safe, `FromSqlRaw` with a concatenated string is not. `AsNoTracking` for reads. Rowversion for concurrency. `HttpClient` through `IHttpClientFactory`.
- Use `decimal` with an explicit column precision for money. Use `DateTimeOffset` for time. The developer exception page is for Development only.
- Old .NET Framework projects: do not assume ASP.NET Core APIs are available.

## 8. Ruby

- **Rails**: strong parameters, no `permit!`. Query from `current_user.orders.find(id)`. Pundit or CanCanCan, with a check that authorization was actually called.
- `where("name = '#{x}'")` and `order(params[:sort])` are open to injection. `html_safe` and `raw` open XSS.
- Enqueue jobs after commit (`after_commit`). Jobs must be idempotent.
- The `uniqueness` validation loses to concurrent requests; add a unique index. `update_column` and `update_all` skip validations and callbacks.
- `includes` for N+1; `strict_loading` helps find it.

## 9. Rust

- Axum, Actix, Rocket: do not block the async runtime; use `spawn_blocking`. Do not hold a `std::sync::Mutex` across an `.await`.
- No `unwrap()` or `expect()` on user input paths. Turn errors into generic responses through a single error type.
- `serde(deny_unknown_fields)` for input. SQLx uses `query!` or binds. Use `checked_*` for money operations; in release builds, integer overflow wraps by default.
- Every `unsafe` block needs a written reason.

## 10. Elixir

- Changeset `cast` only for allowed fields. `String.to_atom` on user input exhausts memory.
- LiveView: check authorization in `mount` and in every `handle_event`; events can be sent without the button.
- Oban for work that must not be lost. `Ecto.Multi` or a transaction for steps that belong together. A single GenServer can become a bottleneck.

## 11. Databases

- **PostgreSQL** (more in `postgres.md`): foreign key indexes are not created automatically. `CREATE INDEX CONCURRENTLY` cannot run inside a transaction and can leave an invalid index. Use `timestamptz`. PgBouncer in transaction mode breaks session state; use `SET LOCAL` for RLS. Views run with their owner's rights unless `security_invoker` is set.
- **MySQL/MariaDB**: `utf8mb4`, strict mode on, InnoDB. DDL commits implicitly. The default REPEATABLE READ isolation with gap locks can cause deadlocks; be ready to retry. The default collation is usually case-insensitive.
- **SQLite**: enable `foreign_keys` on every connection, WAL mode, `busy_timeout`. One writer at a time. Not on network filesystems.
- **SQL Server**: consider `READ_COMMITTED_SNAPSHOT`. `NOLOCK` can read wrong data. Use `SCOPE_IDENTITY()`, not `@@IDENTITY`.
- **Oracle**: an empty string equals NULL. Use bind variables.
- **MongoDB**: unique indexes are still needed, atomic updates with the condition in the filter, `majority` write concern for important data, transactions need a replica set. Arrays that grow without bound will hit the document size limit.
- **DynamoDB**: design from access patterns. `ConditionExpression` for stock and idempotency. Avoid `Scan`. Handle `UnprocessedItems`.
- **Redis/Valkey**: set TTLs. The wrong eviction policy can delete queues. Distributed locks need an owner token and an expiry, and are not an absolute guarantee for money. Avoid `KEYS` in production.
- **Elasticsearch/OpenSearch**: not a source of truth; be ready to reindex. Apply tenant filters on the server.
- **Vector databases**: filter by permission in the query, not after results reach the model.

## 12. BaaS

- **Supabase**: RLS enabled on every table in an exposed schema, with a policy per operation. `USING` controls which rows are visible, `WITH CHECK` controls which rows can be written. The publishable key (replacing `anon`) may be in the client; the secret key (replacing `service_role`) bypasses RLS and stays on the server. The old keys are being retired; check the schedule in the documentation. Check `security definer` functions, views, and Storage policies. Do not use `user_metadata` for permissions because users can change it.
- **Firebase**: Security Rules are your backend; test them with the emulator. Rules are not filters: the query must already satisfy them. Roles through custom claims. App Check reduces abuse but does not replace rules. The web API key is not a secret; the service account key is.
- **Appwrite, PocketBase, Convex**: check permissions per collection or function. Public Convex functions are public endpoints.
- **Headless CMS**: check the public role, draft content, and preview tokens.

## 13. GraphQL, gRPC, realtime

- **GraphQL**: authorize in resolvers or the domain layer, not only at the gateway. Limit depth, complexity, aliases, and batches. Create DataLoaders per request so the cache does not leak between users.
- **gRPC**: a deadline on every call, auth through interceptors, TLS. Never reuse Protobuf field numbers; mark them `reserved`.
- **tRPC**: separate public and protected procedures; input still uses a schema.
- **WebSocket**: check Origin and session on connect, authorize every subscription and message, limit size, close when the session is revoked. Multiple instances need pub/sub.
- **SSE**: configure the proxy not to buffer; support `Last-Event-ID`.
- **MQTT and IoT**: credentials per device, ACLs per topic, TLS. QoS 1 messages can be duplicated.
- **Kafka**: ordering only within a partition; commit the offset after processing finishes. **RabbitMQ**: manual ack, set prefetch, dead-letter. **SQS**: visibility timeout longer than the processing time.

## 14. Serverless, containers, cloud

- **Serverless**: pool connections through a proxy or HTTP driver. Work after the response may be frozen; use the platform's official mechanism or a queue. Global memory survives between requests, so do not store user data there.
- **Cloudflare Workers**: CPU limits and incomplete Node API support. KV is eventually consistent; do not use it for stock or balances.
- **Docker**: multi-stage, non-root user, `.dockerignore`, specific tag or digest, no secrets through `ARG` or `ENV`. Ports published by Docker can bypass `ufw` rules.
- **Kubernetes**: requests and limits, separate probes, strict `securityContext`, NetworkPolicy. Secrets are only base64 unless encryption is enabled.
- **Terraform/OpenTofu**: state contains secrets; keep it in an encrypted backend with locking. Read the `plan` and look for `destroy` or `replace` before `apply`.
- **IAM**: avoid wildcards, use roles and temporary credentials, private buckets, cost alerts.
- **Nginx and reverse proxies**: body size limit, timeouts, trust `X-Forwarded-*` headers only from your own proxy.

## 15. Technology not listed here

Do not guess from a similar ecosystem. Look in the official documentation for the installed version, then answer:
1. How is input validated and how are unknown fields rejected?
2. Where does per-object authorization go?
3. How are queries parameterized, and which functions are raw?
4. How do transactions and locks work, and when does a rollback not happen?
5. What is shared between requests (globals, singletons, pools)?
6. What are the default timeouts and limits?
7. How are errors handled, and what leaks in debug mode?
8. Which commands run tests, lint, and dependency audits?

Compare with the patterns already in the code. State which parts you could not confirm.
