# VisualForge — Power BI Design Intelligence

**Version 0.1.0 | Snapshot 2026-12-13 | Local-first Rayfin frontend starter**

Turn influencer research into a practical design decision and implementation workspace. The app includes 119 visual patterns, 153 techniques, 69 creators/teams, 84 inherited schematic thumbnails, 16 sandboxable browser labs, and 227 toolbox files with anonymized examples. None of these counts imply Power BI runtime approval.

![Actual screenshot of the frontend](docs/VisualForge_Preview.png)

## Run locally on Windows

Open the folder containing this README and package.json. Use Node.js 24 for Rayfin CLI compatibility. From a fresh clone run the following in PowerShell.

```powershell
npm.cmd ci
npm.cmd run dev
```

Open [VisualForge](http://127.0.0.1:5173). Press Ctrl+C to stop. For another port set `$env:PORT="5188"` before starting the server.

Both `npm run dev` and `npm run dev:local` build once and serve on loopback. Restart after source changes. Use `npm run preview` to serve an existing local build. The app uses a bundled snapshot. Local commands require no Fabric sign-in or Docker. Keep the separate `rayfin dev` command for an authorized Fabric workspace because it can provision a backend.

## Check a change

```powershell
npm.cmd run build
npm.cmd test
```

The tests include SHA-256 verification of all 227 files. Git preserves the published bytes of `public/library`, including Windows line endings. Generated `dist` files stay local.

## Workspaces

| Screen | Function |
|---|---|
| Visual library | Full-text search; filter by implementation family, analytical comparison, technique class, fit and project; isolate native visual transformations. |
| Recipe detail | Creator attribution, construction, risks, field contract, runtime status, technique links and related asset downloads. |
| Technique atoms | Capture reusable mechanisms and documented video links/timestamps; navigate to associated patterns. |
| Creator directory | Creator style, strengths, source links and visual search. |
| Visual labs | 16 sandboxed HTML examples with a restrictive CSP; no remote APIs. Older demos without explicit head tags remain available as downloads. |
| Component registry | Search and download code, JSON, DAX, data, research and test evidence from the anonymized snapshot. |
| Compare & export | Select up to four patterns, compare semantic and implementation trade-offs, and export an agent-readable JSON build brief. |

Project filtering is transparent keyword matching against best-use and project examples. It is not LLM ranking. Ratings and source assertions are inherited from the catalog, not re-verified. Browser comparison state is stored locally if storage is available, not in a shared account. No source video transcription or automated ingestion is running.

## Rayfin hosting

`rayfin/rayfin.yml` uses documented Rayfin configuration (CLI pinned to 2.1.0 in package.json): protected static hosting of `dist`, Fabric auth enabled, Data/Functions/Storage disabled. The Rayfin 2.1.0 configuration loader, service checks, and static packaging utilities passed offline on Node.js 24. Fabric deployment, SSO, access enforcement and platform URL routing remain untested. Keep hosting protected.

In a separately authorized Fabric workspace, after reviewing the file list and cloud cost, the usual deployment flow is:

```powershell
npm.cmd ci
npx.cmd rayfin login
npx.cmd rayfin up --workspace-uri "<approved Fabric workspace URL>"
npx.cmd rayfin up status
```

Do not run these as part of local preview. Check workspace permissions, tenant settings, capacity and current CLI syntax first. A deployment can create or change cloud resources. `rayfin up` builds and publishes the `dist` directory. Test protected hosting with an unauthorized account before sharing. Keep client data, PHI and PII out of the static snapshot. Static content is shared with everyone authorized to the app; it does not implement per-record access control. Review the source archive for redistribution rights before deployment.

The recommended next step for a truly shared registry is described in [backend design](docs/Backend_Design.md). Use the official Universal App template for the managed backend or Microsoft's experimental `todo-local-experimental` template for a Docker-only schema/auth/CRUD pilot. Neither was executed here. The supplied app is not a full experimental local Rayfin backend.

## Keep the research current

The public copy of the December 13 snapshot uses industry labels in place of client names. Five chart previews use captions from the anonymized demos. The registry field `snapshotSha256` identifies the original source ZIP. Each entry in `assets` records the size and SHA-256 of the published file. Historical manifests describe their original batches. Import a newer *trusted* cumulative archive after examining its contents and backing up the project:

```powershell
python scripts/import_toolbox.py C:\path\to\PowerBI_UX_Toolbox_new.zip
npm.cmd run build
```

The importer preserves source files, checks stable pattern and technique IDs, builds the searchable index, retains archive/file hashes and surfaces missing legacy references. It does not execute imported Python or code. Update `docs/pattern-assets.json` with reviewed pattern-to-asset mappings, regenerate/add previews separately, and update the snapshot-specific assertions in tests before a new release. Do not import arbitrary untrusted HTML: the existing labs are isolated but source files still need review. Four source-catalog asset references were absent in the supplied ZIP and remain explicitly listed; no missing content was fabricated. 60 patterns have manually mapped related files (some mappings are research-batch associations, not direct implementations).

## Repository layout

```
rayfin/rayfin.yml      Static-first Fabric hosting configuration
src/                  TypeScript application and typed registry selection logic
public/data/           Public catalog + derived index, preview IDs
public/library/        227 anonymized snapshot files
public/previews/       Inherited independent SVG schematics
public/labs/           Sandboxable copies of comparison labs
scripts/               Offline importer, build and loopback preview server
tests/                Node registry tests and Chromium smoke test
docs/                 Screenshots, backend architecture, source links, test evidence
dist/                 Generated frontend for preview and hosting
```

## Validation and limitations

See the [original starter test results](docs/Test_Results.txt). TypeScript build and five automated registry tests passed. All 227 original files matched their recorded SHA-256 hashes. UI filtering, comparison export, details, creator technique search, one isolated demo opening, and narrow viewport smoke tests passed using Chromium with a test-only in-memory transport shim because direct browser navigation was blocked in the execution environment. The preview HTTP server was tested using a loopback HTTP client. This does not establish end-to-end Fabric hosting, full demo behavior, Power BI execution, security or accessibility certification. The original starter test run did not provision a Fabric workspace.
