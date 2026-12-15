# Workbook Development — NirooFath Inventory Control

## Public and offline-first policy

- GitHub repository `arashmidoes/industrial-inventory-management` is the public source of truth for workbook specifications, source code, change history, and version decisions.
- No private Google Drive or private cloud storage is required for the core workflow.
- The operational workbook is designed to work locally in desktop Excel without ChatGPT, an AI service, or a permanent internet connection.
- When internet is available, users can download public releases from GitHub and reconcile versioned changes. GitHub itself is not a live multi-user database.
- A local working copy and dated backups are required for offline operation. Avoid simultaneous editing of multiple copies; reconcile changes before replacing the public release.

## Current artifact

- Artifact: `NirooFath_Inventory_Control_v0.1.xlsx`
- Version: 0.1 (initial prototype)
- Status: `PROTOTYPE_NOT_OPERATIONAL_BASELINE`
- Generated: 2026-12-15
- Workbook has eight sheets: Dashboard, Catalog & Stock, Operations, Stocktake Baseline, Guide, People, Locations, and Controlled Lists.
- It contains 19 structured rows from the 49-piece operator essential-tools baseline, 10 traceable circulation events, and separate scope-labeled summary figures from the December stocktake.

## Important boundaries

- The workbook is a first usable design prototype, not yet the complete company-wide inventory baseline.
- Temporary `TMP-OP-...` identifiers are workbook row identifiers, not approved permanent asset/product IDs.
- The summary figures in Stocktake Baseline are separate scopes. They must not be added together as a company-wide total.
- Historical movements with unresolved product identity are retained in the event log but intentionally not linked to catalog IDs and do not alter calculated item balances.
- The current calculated balance formula is intentionally limited to opening quantity plus confirmed receipts/positive adjustments minus confirmed consumption, scrap/recycling, and negative adjustments. Transfers and operator handovers do not reduce total company-owned quantity.
- This version does not yet provide full location-level balances, a Persian-calendar reporting engine, protected transaction forms, barcode support, role-based permissions, or audited VBA workflows.
- Excel formula strings and workbook structure were checked by reopening the generated file with a workbook library. Microsoft Excel calculation, macro execution, and end-user acceptance testing have not yet been performed.

## Next development stages

1. Complete canonical item catalog and baseline quantities for each independent inventory domain and location.
2. Resolve ambiguous product matches and migrate only owner-confirmed data.
3. Add location-level stock balances, operator custody views, consumable/regrind/recycle reconciliation, and independent workshop scopes.
4. Add Persian calendar reporting and clear monthly management reports.
5. Add controlled entry forms and error-proof workflows. Use VBA only where it materially improves the offline user experience; export VBA source modules as text for GitHub review.
6. Test the workbook in desktop Microsoft Excel with real operational scenarios before declaring an operational release.

## Versioning and working-file workflow

- Keep the initial sample workbooks unchanged as historical references.
- Every workbook revision receives a unique versioned filename. Never overwrite an earlier binary.
- The latest verified workbook version is the starting point for every future read, analysis, edit, and update. Do not edit an old local copy when a newer GitHub version exists.
- For each update: fetch the latest GitHub workbook; inspect its sheets, formulas, styles, validations, named ranges, and VBA/macros where applicable; make the requested change; reopen and validate the resulting file; publish a new version to staging; verify the uploaded bytes and metadata.
- Preserve existing workbook features unless a requested change explicitly requires modifying them. For macro-enabled workbooks, preserve VBA project content; if macro preservation cannot be guaranteed, stop and disclose the limitation rather than silently stripping macros.
- Keep a concise change log and record the source version, new version, validation results, file size, and Git commit in the version registry.
- Staging is for review only. Promotion to releases requires the owner's explicit approval.

## Retention policy

- Retain no more than **10 versioned binary workbook files per workbook artifact** across `workbooks/staging/` and `workbooks/releases/` combined. Count versions, not README or source/specification files.
- Keep the newest 10 version numbers by semantic version ordering; do not rely on upload timestamps or lexical filename order.
- Before pruning, verify that the newly uploaded version is readable and passes validation, and that at least one usable version remains.
- Never delete the only verified copy of the current workbook. If a new version fails validation, retain the previous known-good version and do not prune.
- When a version is promoted from staging to releases, move/relocate the same version rather than retaining duplicate binaries in both folders.
- When more than 10 versions exist, remove the oldest excess versioned binaries from the current repository tree and update the registry in the same commit. Git commit history may still retain older binary objects; this policy limits the active downloadable files, not Git's historical storage.
- Do not delete historical records or unrelated workbook artifacts. Retention is applied independently to each artifact family.
- Keep at least one current verified version and no more than 10 active version files.

## Public mirror and storage layout

- Governing policy: [FILE-OPS-001](../docs/FILE_STORAGE_AND_RELEASE_POLICY.md).
- Canonical staging path: `workbooks/staging/`; approved releases: `workbooks/releases/`; build sources: `workbooks/source/`.
- Google Drive is optional as a public mirror/distribution location. The actual Drive folder and URL remain pending because the ChatGPT Google Drive connector currently reports DISABLED_BY_ADMIN.
- Public links may be indexed or read by other AI systems. Do not promise invisibility to any provider.

## Current registry entry

| Artifact | Version | Status | GitHub path | Size | Verification |
|---|---:|---|---|---:|---|
| NirooFath_Inventory_Control | 0.1 | STAGED_VERIFIED | `workbooks/staging/NirooFath_Inventory_Control_v0.1.xlsx` | 28,741 bytes | GitHub read-back confirmed; Blob SHA `b7c9ca14325943c32c7fb43e7b8b82f06e3402a4`. Prototype only; not an approved operational release. |

See [WORKBOOK_VERSION_RETENTION.md](../docs/WORKBOOK_VERSION_RETENTION.md) for the version lifecycle, update procedure, validation gates, and 10-version retention controls.
