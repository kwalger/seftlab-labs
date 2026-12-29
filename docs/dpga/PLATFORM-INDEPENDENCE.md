# Platform independence — SEFT Lab

The open labs are designed so the learning core can run without a single proprietary vendor.

## Open core
- Python exercises can run with standard Python or in the browser through Pyodide.
- SQL exercises use SQLite and standard SQL concepts.
- Accounting exercises use plain structured data and deterministic checks.
- Open content is exported as JSON and CSV under CC BY 4.0.
- Open code templates are MIT licensed and tested with Python unittest.

## Hosted platform dependencies and open alternatives
| Function | Current hosted use | Open alternative or exit path |
|---|---|---|
| Static hosting and CDN | Cloudflare Pages | Any static host or self-hosted web server; build output is portable |
| Authentication | Hosted account provider | Keycloak, Supabase Auth self-hosted, or standard OIDC provider |
| Database and progress | Hosted document database | PostgreSQL or SQLite with exported JSON/CSV progress schema |
| Error tracking | Sentry technical support | GlitchTip or self-hosted Sentry-compatible tooling |
| Analytics | PostHog when enabled | Self-hosted PostHog, Matomo, or aggregate server logs |
| Search | Site search or hosted search when enabled | Local index, Meilisearch, Typesense, or OpenSearch |

No student must buy a proprietary product to start learning. Closed hosted services are operational choices, not license restrictions on the open code or open content. Migration requires configuration and data export, not rewriting the educational content.

## Verification before submission
Publish the current dependency list from the live platform, remove any service not actually used, and link the open export files and repository tests as evidence.
