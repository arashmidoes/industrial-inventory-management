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


## v0.4.4 — 2026-12-29 — STAGING_PENDING_UPLOAD_VERIFICATION
- Applied canonical changes from PR #35/#36/#37 and 2026-12-29 audit.
- Added IHD-MOD-057..058; holder sample subtotal 57.
- Added EVT-20261227-001/002 as Manual Workshop only; no Main Workshop stock impact.
- Added DLV-20261229-001 only to delivery history; no EVT/circulation/stock effect.
- Locker Z updated to 163 after one D10 left for Manual Workshop.
- Local checks passed; Excel Desktop/VBA UNTESTED; publication/read-back pending; no Release.


## v0.4.5 — 2026-12-29 — STAGING_UPLOAD_BLOCKED
- Added EVT-20261226-001 (+4 Ball Nose End Mill D8) from Main Warehouse to Hemmati; limited roll-forward 262→266.
- Ball Nose D8 identifier subtotal updated from 2 to 6; event appears once in event, delivery and historical views.
- Preserved Main Workshop NOT RECONCILED; Manual Workshop events remain separate; FLAP DISC remains delivery-only; Locker Z=163 outside cycle.
- Build ID NF-EXCEL-20261229-009; 91,299 bytes; SHA-256 06a8aac0db7bb999109e842a166cbde568861495ad0a11bdd6b932bb4c860365.
- Local tests PASS; Excel Desktop/VBA UNTESTED; upload blocked; not a Release.


## v0.4.6 — 2026-12-29 — STAGING_UPLOAD_BLOCKED
- Corrected provenance: EXR-015/EXQ-018 belong to open PR #29, not main; marked pending branch-only in workbook.
- Explicitly recorded that this is a data/status snapshot, not a finished operational Excel system; no EXR/EXQ marked DONE.
- Build ID NF-EXCEL-20261229-010; 92,028 bytes; SHA-256 75116455dfb17dffda718ab80837114b5094b8cc19404db3195304728ad35a09.
- Local tests PASS; Excel Desktop/VBA UNTESTED; upload blocked; not a Release.
