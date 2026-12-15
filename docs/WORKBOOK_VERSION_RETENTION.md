# WORKBOOK-VERSION-001 — Workbook Update and Retention Standard

**Status:** Active project procedure  
**Scope:** Versioned Excel workbooks maintained in this repository  
**Storage:** Public GitHub repository `arashmidoes/industrial-inventory-management`

## 1. Source of truth

The latest verified version in the repository is the canonical starting point for future workbook work. A conversation attachment or local copy is not authoritative when a newer verified repository version exists.

## 2. Version naming

Use immutable, versioned filenames:

`<ArtifactName>_v<MAJOR>.<MINOR>[.<PATCH>].xlsx`

- MAJOR: incompatible structural or workflow change.
- MINOR: backward-compatible feature or sheet/data-model addition.
- PATCH: correction that does not change the workbook's intended data model.
- Never replace an existing versioned binary with different bytes.

## 3. Standard update sequence

1. Read the registry and inspect the repository's staging and releases directories.
2. Identify and fetch the newest verified version for the requested artifact.
3. Read the workbook structure before editing: sheet names, dimensions, formulas, tables, styles, validations, named ranges, external links, and macros/VBA where present.
4. Apply only the requested change; preserve unrelated content and features.
5. Reopen the output and run structural checks. Verify formulas, sheet inventory, critical data, file integrity, and macro preservation where applicable.
6. Increment the version and save under a new filename.
7. Upload the new file to `workbooks/staging/` and read it back from GitHub. Verify the Git blob, size, and integrity.
8. Update the version registry and change log.
9. Apply the retention rule only after the new version is verified.
10. Promote to `workbooks/releases/` only after explicit owner approval.

If any validation or macro-preservation step cannot be performed reliably, stop before publication and explain what remains unverified.

## 4. Ten-version retention

- Maximum active versioned binary files per artifact: **10**, counting staging and releases together.
- Retain the newest 10 semantic versions, not merely the newest upload timestamps.
- Apply the cap per artifact, not across unrelated workbook families.
- Do not count README files, source code, schemas, documentation, or change logs as workbook versions.
- Do not keep duplicate copies of one version in both staging and releases; promotion relocates that version.
- After a newly uploaded version passes validation and GitHub read-back, remove only the oldest excess versioned binary files from the current repository tree.
- Update the registry and deletion record in the same repository change as pruning.
- Never prune if the new version is invalid or if doing so would leave no verified usable version.
- Git history may retain old blobs. The cap applies to active files in the current repository tree, not historical Git objects.

## 5. Directory contract

- `workbooks/staging/`: review-pending versions.
- `workbooks/releases/`: owner-approved releases.
- `workbooks/source/`: source code, VBA exports, schemas, and reproducible build assets.
- `workbooks/README.md`: global workbook index, workflow, and artifact registry.
- Each artifact may maintain a concise changelog alongside its source/specification.

## 6. Safety and integrity

- GitHub is public. Do not place credentials, personal secrets, or private employee data in public workbook files.
- Never claim a workbook was updated until the new binary has been committed and read back.
- Keep the prior verified version if an update fails.
- Avoid destructive bulk deletion. Prune only exact, registry-confirmed old version paths.
- For macro-enabled workbooks, preserve the VBA project. If the available editing library cannot preserve macros, do not save over or replace the macro-enabled source; use a macro-safe workflow or request a suitable source/export.

## 7. Current implementation status

This document defines the required process. Retention is enforced during each workbook publication/update operation; it is not an autonomous background cleanup job.
