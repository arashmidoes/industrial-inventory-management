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
