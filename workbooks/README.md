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

## Versioning

- Keep the initial sample workbooks unchanged as historical references.
- Never overwrite the public sample files with the new system.
- Every release must have a version number, change log, source/specification, test evidence, and a clearly stated operational status.

## Artifact publication status

- The generated workbook is currently delivered as a conversation attachment for immediate review and local use.
- The current GitHub connector can commit UTF-8 source/specification files, but does not provide a direct binary workbook upload action in this workflow. Therefore the `.xlsx` binary has **not** yet been committed to the public repository.
- To make the exact binary publicly downloadable from GitHub, upload the attached `NirooFath_Inventory_Control_v0.1.xlsx` through the repository web interface into `workbooks/releases/` and commit it. Do not treat the conversation attachment as a permanent public GitHub release.


## Mandatory versioned publication and public mirror policy

- Governing policy: [FILE-OPS-001](../docs/FILE_STORAGE_AND_RELEASE_POLICY.md).
- Every generated workbook gets a unique version and is first published as a separate staging artifact; never overwrite a previous binary.
- The owner approves promotion from staging to release. Previous releases remain available unless the owner explicitly orders removal.
- Canonical staging path: `workbooks/staging/`; approved releases: `workbooks/releases/`; build sources: `workbooks/source/`.
- Google Drive is planned as a public mirror/distribution location, with folder structure `NirooFath-Project/10_Workbooks/{Staging,Releases}`. The actual Drive folder and URL remain pending because the ChatGPT Google Drive connector currently reports DISABLED_BY_ADMIN.
- Public links may be indexed or read by other AI systems. Do not promise invisibility to any provider.

## Current registry entry

| Artifact | Version | Status | Intended GitHub path | Public Drive URL | Verification |
|---|---:|---|---|---|---|
| NirooFath_Inventory_Control | 0.1 | UPLOAD_BLOCKED | `workbooks/staging/NirooFath_Inventory_Control_v0.1.xlsx` | Pending connector activation and folder creation | Prior conversation attachment was linked, but binary is not present in the current runtime; no GitHub binary upload/read-back occurred. |
