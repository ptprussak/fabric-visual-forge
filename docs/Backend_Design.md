# Next phase: turn the frontend into a shared Rayfin data application

## Intended architecture

```
Research sources -> reviewed import / extraction -> evidence staging
                                                 |
                                          versioned registry
                                                 |
    Fabric SSO -> protected Rayfin UI -> typed Rayfin data API -> SQL in Fabric
                       |                  |                    |
                       |              review / approvals   validation evidence
                       +-- sandboxed prototypes                |
                       +-- compare / agent export       typed OneLake storage
```

This is a proposed backend, not active in the starter. The v0.1 client reads a bundled snapshot; the architecture below becomes useful once multiple authors need to maintain it.

### Data model

Stable business IDs are retained from the catalog. Use Rayfin UUID entity primary keys and stable unique business IDs, not composite primary keys. Version changes explicitly rather than overwriting historical source evidence. Maintain explicit permission decorators on every entity; do not assume an undecorated entity is read-only. Keep roles/claims validation server-side.

| Entity | Grain and suggested fields | Purpose |
|---|---|---|
| Creator | Creator UUID; canonical name; canonical profile URL; style summary | Watchlist and attribution |
| SourceEvidence | Evidence UUID; URL; title; publication date; observed date; timestamp range; transcript status; license status; source hash | Distinguish source claims from observations and unverified inference |
| Pattern | UUID; PBI-UX-nnn; name; purpose; best use; risk; lifecycle; owner | Analytical grammar independent of renderer |
| PatternVersion | UUID; Pattern FK; version; build notes; field contract; review status; source refs | Immutable, reproducible revision |
| Technique | UUID; PBI-TIP-nnn; name; mechanism; starts-from; effect; risk | Native transformations and transferable tricks |
| TechniqueEvidence | UUID; Technique FK; SourceEvidence FK; timestamp start/end; verification method | Video-to-atom many-to-many mapping |
| PatternTechnique | UUID; PatternVersion FK; Technique FK; role | Reuse and composition |
| TaxonomyTerm / PatternTag | UUID; axis; label / version FK + term FK | Keep implementation family, analytical comparison and technique class independent |
| Implementation | UUID; PatternVersion FK; renderer; platform/version; recipe; compatibility; maturity | Multiple native, Deneb, HTML, SVG, PBIR alternatives for one pattern |
| Artifact | UUID; Implementation FK; file type; URI; hash; version; license decision | OneLake/approved code repository pointers rather than binary content in entity text |
| ProjectFit | UUID; PatternVersion FK; project/domain; decision; expected value; rationale | Validated mappings, with client-specific records protected |
| ValidationRun | UUID; Implementation FK; runtime; dataset hash; test name; result; evidence ref; runner/date | Evidence-driven component promotion |
| Review | UUID; version/implementation FK; reviewer; decision; reason; date | Approval trail |
| Collection / CollectionItem | UUID; owner subject; purpose / collection FK + pattern version FK | Personal or approved shared shortlists |
| IngestionRun | UUID; snapshot hash; source version; import counts; errors; started/completed | Reproducible, idempotent migration from prior JSON |

### Permission model to implement and test

* Reader: approved/published records only. Reviewer: read candidates and evidence; approve within assigned scope. Curator: create/update drafts and attach sources. Import service: write staging only. Admin: manage policy/roles, not implicit content approval.
* Personal collections and client-scoped mappings must check trusted signed-in user and project membership at server/API level. Never trust a role passed in frontend data. Generated REST/GraphQL APIs must have identical effective access restrictions.
* Static assets and shared catalog are not row-level secured; move private artifacts into typed Storage only when explicit folder policies and tenant access are tested. Never put customer data into public or broadly protected assets.
* Use immutable revisions, content hashes and unique source keys for idempotency. Repeated imports should not erase review status or duplicate source evidence. Never fetch arbitrary user URLs from a privileged function without allowlisting and validation.

### Workflow

1. Import candidate sources (manual/reviewed JSON first; automation later). Preserve source publication and discovery dates separately. Ingest links and original summaries, not unlicensed videos or paid course materials.
2. Extract analytical pattern versus technique atom. For a video, retain source URL, verified segment times, original starting visual, settings, helper measures, result, limitations and reuse relationships. Unavailable transcript/timestamps stay unknown.
3. Attach independent implementation variants. Define renderer minimum version, license status, prerequisites, data grain, visual bindings and tests. Source claims do not become approval.
4. Review analytical correctness, rights, accessibility, interactions, data security, RLS/OLS and performance. Record test evidence. Only an approved version may be published to the agent registry.
5. User enters business question and selects candidate comparison types. Start with explicit filters; later use retrieval/LLM re-ranking of approved records with citations and human override.
6. Export an agent build contract: pattern/implementation/version IDs, measures and grain, rendering assets + hashes, design tokens, security requirements, expected test outputs. The authoring tool (Fabricator, Codex, Claude Code, GitHub Copilot, etc.) reads it and builds a PBIP component separately. VisualForge does not author or deploy a PBIX by itself.

### Suggested implementation increments

| Increment | Deliverable | Acceptance |
|---|---|---|
| 0 (included) | Local-first snapshot, search, labs, comparative selection, JSON export, static Rayfin config | Local tests pass; no cloud calls |
| 1 | Scaffold official experimental Docker-local template for CRUD/auth prototype; use the above entities and version rules | Import idempotency; two-user access denial; revision history; delete policy; no cloud |
| 2 | Managed Fabric app using official Universal App scaffold and Rayfin Data/Auth (MSSQL on eligible capacity) | Generated schema + APIs, least privilege, shared collections, review workflow, no anonymous assets; explicitly authorized deployment |
| 3 | Typed Storage for approved artifacts + optional Functions for vetted ingestion and export | Asset hashes, audit logs, per-scope authorization, retry/idempotency, rate limits and secret handling |
| 4 | Agent integration and runtime acceptance harness | Valid PBIR in Desktop, correct visual results, test against native alternative, RLS/OLS, Embedded/export and regression evidence |

Keep VisualForge separate from the Fabric feature-readiness tracker at first: share a source-evidence schema and validation run conventions, not deployment state or permissions. Fabricator can be used for scaffolding and iterative UI work; the current ZIP is a plain TypeScript static frontend and can be opened in VS Code or used as a migration reference in a freshly scaffolded Fabricator project. There is no verified one-click import into the user's Fabricator fork.

### Current official references (reviewed December 14, 2026)

- https://learn.microsoft.com/en-us/fabric/apps/rayfin-overview
- https://rayfin.ai/docs/reference/agent-rules.md (2.1.0; check current version and keep packages aligned)
- https://rayfin.ai/docs/reference/config/rayfin-yml
- https://rayfin.ai/docs/hosting (protected static hosting and build output)
- https://rayfin.ai/docs/start/develop-locally (ordinary dev uses managed Fabric)
- https://rayfin.ai/docs/data/modeling (Stage 3 decorators; UUID PK; explicit permissions)
- https://github.com/microsoft/awesome-rayfin/blob/main/templates/todo-local-experimental/README.md (experimental local backend)
- https://github.com/microsoft/awesome-rayfin (Universal App and Semantic Directory references)
- https://github.com/ptprussak/rayfin-fabricator (user fork; not changed)
