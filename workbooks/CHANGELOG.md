# Workbook changelog

## v0.2.0 — 2026-12-19 — STAGING prototype
- Rebuilt the user-facing workbook independently from legacy samples; v0.1 remains unchanged.
- Added Persian RTL guide/dashboard, catalog, location register, people/machine register, event ledger, location-level balances, monthly movement report and controlled lists.
- Added formula-driven receipt/issue/transfer calculations; confirmed transactions only affect balances.
- Added row checks for duplicate event IDs, unknown products, non-positive quantities and missing movement locations.
- Added dropdown validation for event type, status, condition, product, location, person and machine.
- Added synthetic DEMO scenarios for consumable issue and durable-tool handover. No real inventory was migrated.
- Automated structure and formula-result tests passed using openpyxl and LibreOffice Calc.
- Microsoft Excel behavioral acceptance was not performed. File is .xlsx and contains no VBA/macros.
- Local workbook binary generated successfully (204,592 bytes; SHA-256 c83b7ddb6f34bbc65b936eb0f39ff397cb88960ceeec29f5355d94313b5d84ee). GitHub binary upload remains UPLOAD_BLOCKED; do not treat it as uploaded until its actual GitHub blob is read back.

## v0.1 — 2026-12-15 — Initial prototype
- Historical prototype retained unchanged at staging/NirooFath_Inventory_Control_v0.1.xlsx.


## v0.4.0 — 2026-12-22 — full-project-domain staging snapshot
- Build ID `NF-EXCEL-20261222-004`; base main `62951b5c4cb1a36e1c6a7fa538b2a48500991186`.
- 22 sheets: project architecture/status, catalog, workshop balance, events, deliveries, SK40 and insert-holder assets, collet holders, screws, machines, snapshots, data quality, change queue, sources, Locker Z and reporting scaffold.
- Read-back, ZIP integrity and local JSON rebuild/all-cell comparison tests PASS.
- Main workshop total remains NOT RECONCILED; no local snapshot totals were combined.
- Excel Desktop/VBA UNTESTED; local-only staging; no binary upload or release.
- Historical line-item stocktake and full production/material lifecycle imports remain open.


### v0.4.0 final build correction — 2026-12-22
- Added 41-heading historical event index, duplicate-event conflict control and mounted-insert observations (observation-only).
- Final size 72,797 bytes; SHA-256 `d215d64da24c45142ba8591fb932cab6f8030bcc15add679f2ca78f282d9f915`; 22 sheets; rebuild/all-cell tests PASS.


## v0.4.2 — 2026-12-23 — full-project snapshot with historical raw-material import
- Build ID `NF-EXCEL-20261223-006`; base main `62951b5c4cb1a36e1c6a7fa538b2a48500991186`.
- 25 sheets; 87,508 bytes; SHA-256 `23e20d8ff379fc5f88e1bd42a00f3e82c3d12e16417dd047c9ff3bb0b58f855f`.
- Added `مواد_اولیه_خام` with 11 historical source rows and `محاسبات_مواد_خام` with 133 raw numeric values from canonical RAW_MATERIAL_REGISTER; units and current-balance meaning remain UNKNOWN.
- Expanded `پوشش_پروژه_و_منابع` to 36 coverage entries with exact source hashes where verified and explicit partial/pending scope.
- openpyxl read-back, all-sheet RTL, key insert counts, raw-material counts/totals and ZIP integrity PASS.
- Workshop total NOT RECONCILED; Excel Desktop/VBA UNTESTED; local STAGING only; no binary upload or Release.


## v0.4.3 — 2026-12-23 — literal source-formula preservation correction
- Build ID `NF-EXCEL-20261223-007`; supersedes local v0.4.2 (retained, not deleted).
- 25 sheets; 87,514 bytes; SHA-256 `984eec195fab2bb456ed03edb4269e75c2928b6e5d7f4a88b9755b95572078fa`.
- Corrected four legacy formula cells in `مواد_اولیه_خام` to literal text so they cannot recalculate against a missing legacy sheet.
- All-sheet RTL, read-back, raw-material counts/totals, literal-text preservation, key values and ZIP integrity PASS.
- Local STAGING only; no binary upload/Release; workshop total NOT RECONCILED; Excel Desktop/VBA UNTESTED.
