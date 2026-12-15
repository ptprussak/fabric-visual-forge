# VisualForge development rules

Read README.md and docs/Backend_Design.md first. This release is an offline-first TypeScript UI, not a configured Fabric data backend. Never run Rayfin login/dev/up, create a workspace, start a capacity, deploy, edit the user's repositories or incur charges without explicit authorization. `npm run preview` uses local files. Do not treat inherited production-fit ratings as approvals.

Preserve PBI-UX and PBI-TIP IDs, source URLs, archive hashes, missing-source warnings and existing recipes. Separate analytical purpose, renderer, technique and validation status. No client secrets or real client records in public assets. Keep external creator material as links unless rights permit copying. Import reviewed snapshots only; do not execute imported files. Run npm run build and npm test after edits. Preserve uncertainty and the status of validation.

Before implementing Rayfin data entities, read https://rayfin.ai/docs/reference/agent-rules.md; scaffold the appropriate supported template, use aligned SDK versions and TC39 decorators, explicit permissions, and server-side authorization. Test the Docker-local experimental route separately from managed Fabric. See backend design for staged migration.
